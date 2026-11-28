"""Reflow check (WCAG 1.4.10) of the HTML edition at a 320 CSS px viewport.

Usage:
    python -I tools/v2_reflow_check.py <html-dir> [pages...] [--timeout S] [--json OUT] [--css RULES]

Pages are named with or without ".html" (default: every *.html in the folder); a named page that
does not exist is skipped with a note. Each page is opened as a file:// URL in headless Chrome
(one browser, one tab, page to page) with the layout viewport set to 320 x 640 px, device scale 1,
overlay scrollbars (window.innerWidth == documentElement.clientWidth == 320, checked per page),
after the load event and document.fonts.ready. Every page is measured twice: <details> closed,
then all <details> opened (long descriptions, figure data tables).

What it checks, per page and state:
  1. Page-level overflow: documentElement.scrollWidth > innerWidth + 1. The outermost elements
     past the right edge (outside any scroll region) are listed as "widened by".
  2. Every display equation (table.ltx_equation, table.ltx_equationgroup, math[display=block],
     .ltx_eqn_cell and its children), table (table.ltx_tabular, table.figdata, .table-scroll,
     figure.ltx_table), figure (figure.ltx_figure, its img/svg, .fig-scroll) and pre: a hit is
     an element whose scrollWidth exceeds its clientWidth, or whose right edge passes the
     content edge of its containing block or the viewport. Only the outermost hit is reported
     (a figure, not also its img).
Each hit is classified:
  OK-SCROLL  the overflow is inside an ancestor (or the element) with overflow-x auto|scroll and
             tabindex >= 0, a keyboard-focusable scroll region (WCAG allows this for tables,
             figures and code).
  FAIL       it widens the page (passes the viewport with no scroll region), or it is clipped
             (overflow-x hidden|clip), or it scrolls in a region without tabindex, or a table
             cell's content spills over the next non-empty cell of its row (a display squeezed by
             the table layout runs into its equation number), or a \text{} in math (mtext) is
             narrower than its unwrapped width: Chrome wraps it and hides the later lines, so
             words go missing (found by a second layout with mtext set to nowrap).
  OVERHANG   it sticks out of its containing block but stays inside the viewport (into a margin
             or padding); reported, not counted as a failure.
Output: one block per page with problems, then a summary line. Exit code 1 if any page-level
overflow, FAIL or page error; 0 otherwise. --json writes the raw measurements; --css injects
extra rules into every page (to try a book-level CSS fix before editing opchem.css).

The browser work is done by tools/v2_reflow_check.mjs (Node 22, built-in WebSocket), which this
script runs and reads line by line. Chrome runs with a temporary profile on a random debugging
port, and is killed at the end.
"""
import argparse
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
HELPER = os.path.join(HERE, "v2_reflow_check.mjs")


def classify(h):
    """Return (class, reason) for one hit."""
    if h.get("squeezed"):
        return "FAIL", f"\\text \"{h['text']}\" wraps and its later lines are hidden"
    sc = h.get("scroller")
    if sc:
        where = sc["desc"] + (f" #{sc['id']}" if sc["id"] else "")
        if sc["mode"] in ("hidden", "clip"):
            return "FAIL", f"clipped by overflow-x:{sc['mode']} in {where}"
        if sc["focusable"]:
            return "OK-SCROLL", f"scrolls in focusable {where} ({sc['scroll']} in {sc['client']} px)"
        return "FAIL", f"scrolls in {where} without tabindex ({sc['scroll']} in {sc['client']} px)"
    if h["pastViewport"]:
        return "FAIL", "widens the page"
    if h.get("overlap"):
        return "FAIL", f"a cell's content spills over the next cell (\"{h['overlap']}\")"
    return "OVERHANG", f"sticks out of {h['container']} but stays inside the viewport"


def hit_line(h, states, cls, reason, vw):
    ident = f"#{h['id']}" if h["id"] else "(no id)"
    eq = f" {h['eqno']}" if h.get("eqno") else ""
    if h.get("squeezed"):
        s = (f"  {cls:9s} [{'+'.join(states)}] {h['kind']} {ident}{eq}: {reason}; "
             f"has {h['elWidth']} px, needs {h['needWidth']} px, viewport {vw} px")
        return s + (f"\n            alttext: {h['alttext']}" if h.get("alttext") else "")
    s = (f"  {cls:9s} [{'+'.join(states)}] {h['kind']} {h['desc']} {ident}{eq}: {reason}; "
         f"element {h['elWidth']} px (scroll {h['elScroll']}, client {h['elClient']}, right edge {h['right']}), "
         f"container {h['containerWidth']} px (right edge {h['containerRight']}), viewport {vw} px")
    if h.get("alttext"):
        s += f"\n            alttext: {h['alttext']}"
    return s


def resolve_pages(folder, names):
    if not names:
        return sorted(os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(".html")), []
    found, missing = [], []
    for n in names:
        p = os.path.join(folder, n if n.endswith(".html") else n + ".html")
        (found if os.path.isfile(p) else missing).append(os.path.abspath(p) if os.path.isfile(p) else n)
    return found, missing


def main():
    ap = argparse.ArgumentParser(description="320 px reflow check of an HTML folder (see the module docstring).")
    ap.add_argument("folder")
    ap.add_argument("pages", nargs="*")
    ap.add_argument("--timeout", type=float, default=30, help="seconds per browser step (default 30)")
    ap.add_argument("--json", help="write the raw measurements to this file")
    ap.add_argument("--css", help="extra CSS rules injected into every page, to try a fix before editing opchem.css")
    a = ap.parse_args()
    folder = os.path.abspath(a.folder)
    if not os.path.isdir(folder):
        sys.exit(f"no such folder: {folder}")
    pages, missing = resolve_pages(folder, a.pages)
    for m in missing:
        print(f"{m}: skipped (missing)")
    if not pages:
        print("no pages to check")
        return 0

    t0 = time.time()
    proc = subprocess.Popen(["node", HELPER], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            text=True, encoding="utf-8", cwd=HERE)
    proc.stdin.write(json.dumps({"pages": pages, "timeout": a.timeout, "css": a.css}))
    proc.stdin.close()

    raw, n_pages, n_overflow, n_errors = {}, 0, 0, 0
    counts = {"FAIL": 0, "OK-SCROLL": 0, "OVERHANG": 0}
    try:
        for line in proc.stdout:
            msg = json.loads(line)
            if msg.get("done"):
                break
            if "fatal" in msg:
                print("browser error:", msg["fatal"])
                n_errors += 1
                break
            name = os.path.basename(msg["page"])[:-5]
            n_pages += 1
            if n_pages % 25 == 0:
                print(f"... {n_pages}/{len(pages)} pages, {time.time() - t0:.0f} s", file=sys.stderr)
            if "error" in msg:
                print(f"{name}: ERROR {msg['error']}")
                n_errors += 1
                continue
            res = msg["result"]
            raw[name] = res
            lines = []
            for st, r in res.items():
                if r["innerWidth"] != 320 or r["clientWidth"] != 320:
                    lines.append(f"  WARNING [{st}] viewport innerWidth {r['innerWidth']}, clientWidth {r['clientWidth']} (expected 320)")
            ov = [st for st, r in res.items() if r["pageOverflow"]]
            if ov:
                n_overflow += 1
                sw = max(res[st]["scrollWidth"] for st in ov)
                lines.append(f"  PAGE OVERFLOW [{'+'.join(ov)}] scrollWidth {sw} > {res[ov[0]]['innerWidth']}")
                seen = set()
                for st in ov:
                    for c in res[st]["culprits"]:
                        k = (c["desc"], c["id"], c["alttext"])
                        if k in seen:
                            continue
                        seen.add(k)
                        ident = f"#{c['id']}" if c["id"] else "(no id)"
                        lines.append(f"    widened by {c['desc']} {ident} (right edge {c['right']}, width {c['elWidth']})"
                                     + (f" alttext: {c['alttext']}" if c["alttext"] else ""))
            merged = {}
            for st, r in res.items():
                for h in r["hits"]:
                    k = (h["kind"], h["desc"], h["id"], h["alttext"], h.get("text"))
                    merged.setdefault(k, (h, []))[1].append(st)
            order = {"FAIL": 0, "OVERHANG": 1, "OK-SCROLL": 2}
            rows = []
            for h, states in merged.values():
                cls, reason = classify(h)
                counts[cls] += 1
                rows.append((order[cls], hit_line(h, states, cls, reason, res[states[0]]["innerWidth"])))
            lines += [s for _, s in sorted(rows, key=lambda x: x[0])]
            if lines:
                print(f"{name}:")
                print("\n".join(lines))
    finally:
        if proc.poll() is None:
            try:
                proc.wait(timeout=30)
            except subprocess.TimeoutExpired:
                proc.kill()

    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(raw, f, indent=1)
    dt = time.time() - t0
    print(f"SUMMARY: {n_pages} pages checked in {dt:.0f} s ({len(missing)} missing, {n_errors} errors); "
          f"{n_overflow} with page-level overflow; FAIL {counts['FAIL']}, OVERHANG {counts['OVERHANG']}, "
          f"OK-SCROLL {counts['OK-SCROLL']}")
    return 1 if (n_overflow or counts["FAIL"] or n_errors) else 0


if __name__ == "__main__":
    sys.exit(main())
