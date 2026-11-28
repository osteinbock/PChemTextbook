"""Compare an edited source tree against the version 1 regression inventory.

Usage:
  python -I compare.py <v1-inventory-dir> <src-root> [--chapters 2[,5]]
                       [--changelog work/v2/changelog/ch02.md ...] [--out report.md]

<src-root> holds src/, compute/ (with compute/out/) and registry/ (book/ or a sandbox).
Reports per chapter, one line per difference: labels removed or added; equations whose body
changed; unlabeled displays removed or added; \\val values changed (old -> new), removed or
added; boxes, practice items, challenges, solutions and answers removed, added or changed;
figures and tables whose caption, image, alt text or long description changed; Key ideas and
opener fields changed; registry citations dropped or added; refs that dangle in the new tree;
items without a solution.

With --changelog, each difference is marked "traced" when a changelog row covers it (the row
names its label, key, title or image, or names its file with a line inside the changed span),
else "UNTRACED". Changelog rows: | item IDs | file:line (v1) | change | kind |.
"""
import argparse
import glob
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("inventory", os.path.join(HERE, "inventory.py"))
inv = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(inv)

TOL = 5   # lines of slack when matching a changelog file:line to a difference


def short(s, n=70):
    s = s or ""
    return s if len(s) <= n else s[:n - 1] + "…"


def delta(o, n, width=45, ctx=12):
    """'old' → 'new', cut to the part that differs (with a little context)."""
    o, n = o or "", n or ""
    i = 0
    while i < min(len(o), len(n)) and o[i] == n[i]:
        i += 1
    j = 0
    while j < min(len(o), len(n)) - i and o[-1 - j] == n[-1 - j]:
        j += 1
    s = i - ctx if i - ctx > 8 else 0

    def cut(x):
        mid = x[s:len(x) - j + min(j, ctx)]
        mid = short(mid, width)
        return ("…" if s > 0 else "") + mid + ("…" if len(x) - j + min(j, ctx) < len(x) and not mid.endswith("…") else "")
    a, b = cut(o), cut(n)
    if a == b:
        return "(the change lies beyond the first 200 characters)"
    return "'%s' → '%s'" % (a, b)


class Diff:
    def __init__(self, ch, kind, text, ids=(), old=None, new=None, values=()):
        self.ch, self.kind, self.text = ch, kind, text
        self.ids = [i for i in ids if i]
        self.old = old      # (file, line, end_line) in v1
        self.new = new      # (file, line, end_line) in the edited tree
        self.values = [v for v in values if v not in (None, "")]
        self.mark = None

    def where(self):
        p = []
        if self.old:
            p.append("v1 %s:%s" % (self.old[0], self.old[1]))
        if self.new and (not self.old or self.new[:2] != self.old[:2]):
            p.append("now %s:%s" % (self.new[0], self.new[1]))
        return "; ".join(p)

    def line(self):
        m = "" if self.mark is None else "[%s] " % self.mark
        w = self.where()
        return "- %s%s: %s%s" % (m, self.kind, self.text, " (%s)" % w if w else "")


def loc(r):
    if r is None:
        return None
    return (r.get("file"), r.get("line"), r.get("end_line") or r.get("line"))


# ------------------------------------------------------------------------------- matching
def match(old, new, key=None):
    """Pair old and new records: by key (if given and not None), then identical hash, then in
    order within the same file. Returns (pairs, removed, added)."""
    old, new = list(old), list(new)
    pairs = []
    if key:
        nk = {}
        for j, n in enumerate(new):
            k = key(n)
            if k is not None:
                nk.setdefault(k, []).append(j)
        used = set()
        rest = []
        for o in old:
            k = key(o)
            js = [j for j in nk.get(k, []) if j not in used] if k is not None else []
            if js:
                used.add(js[0])
                pairs.append((o, new[js[0]]))
            else:
                rest.append(o)
        old = rest
        new = [n for j, n in enumerate(new) if j not in used]
    # identical content
    nh = {}
    for j, n in enumerate(new):
        nh.setdefault(n.get("hash"), []).append(j)
    used, rest = set(), []
    for o in old:
        js = [j for j in nh.get(o.get("hash"), []) if j not in used]
        if js:
            used.add(js[0])
            pairs.append((o, new[js[0]]))
        else:
            rest.append(o)
    old, new = rest, [n for j, n in enumerate(new) if j not in used]
    # remaining, in order within a file
    removed, added = [], []
    byfile = {}
    for n in new:
        byfile.setdefault(n.get("file"), []).append(n)
    for o in old:
        lst = byfile.get(o.get("file"), [])
        if lst:
            pairs.append((o, lst.pop(0)))
        else:
            removed.append(o)
    for lst in byfile.values():
        added.extend(lst)
    return pairs, removed, added


# ------------------------------------------------------------------------------- diffs
def diff_chapter(ch, a, b, newbook):
    D = []
    if b is None:
        D.append(Diff(ch, "chapter", "chapter missing from the edited tree"))
        return D

    # labels (items are reported under items)
    la = {l["label"]: l for l in a["labels"] if l["kind"] not in ("prc", "chl")}
    lb = {l["label"]: l for l in b["labels"] if l["kind"] not in ("prc", "chl")}
    for k in sorted(set(la) - set(lb)):
        D.append(Diff(ch, "label removed", k, [k], old=loc(la[k])))
    for k in sorted(set(lb) - set(la)):
        D.append(Diff(ch, "label added", k, [k], new=loc(lb[k])))
    for k in sorted(set(la) & set(lb)):
        if la[k]["file"] != lb[k]["file"]:
            D.append(Diff(ch, "label moved", "%s to %s" % (k, lb[k]["file"]), [k],
                          old=loc(la[k]), new=loc(lb[k])))

    # labeled equations
    ea = {e["label"]: e for e in a["equations"]}
    eb = {e["label"]: e for e in b["equations"]}
    for k in sorted(set(ea) & set(eb)):
        if ea[k]["hash"] != eb[k]["hash"]:
            D.append(Diff(ch, "equation changed", "%s: %s" % (
                k, delta(ea[k]["body"], eb[k]["body"], 60)), [k],
                old=loc(ea[k]), new=loc(eb[k])))
    # unlabeled displays (labeled ones are covered above)
    da = [d for d in a["displays"] if not d["labels"]]
    db = [d for d in b["displays"] if not d["labels"]]
    hb = {}
    for d in db:
        hb[d["hash"]] = hb.get(d["hash"], 0) + 1
    ha = {}
    for d in da:
        ha[d["hash"]] = ha.get(d["hash"], 0) + 1
    seen = {}
    for d in da:
        seen[d["hash"]] = seen.get(d["hash"], 0) + 1
        if seen[d["hash"]] > hb.get(d["hash"], 0):
            D.append(Diff(ch, "display removed", "`%s`" % short(d["body"], 80), old=loc(d)))
    seen = {}
    for d in db:
        seen[d["hash"]] = seen.get(d["hash"], 0) + 1
        if seen[d["hash"]] > ha.get(d["hash"], 0):
            D.append(Diff(ch, "display added", "`%s`" % short(d["body"], 80), new=loc(d)))

    # values
    va, vb = a["values"], b["values"]
    first_use_a = {}
    for u in a["vals_used"]:
        first_use_a.setdefault(u["key"], u)
    first_use_b = {}
    for u in b["vals_used"]:
        first_use_b.setdefault(u["key"], u)
    for k in sorted(set(va) & set(vb)):
        if va[k] != vb[k]:
            D.append(Diff(ch, "value changed", "%s: %s → %s" % (k, short(va[k], 40), short(vb[k], 40)),
                          [k], old=loc(first_use_a.get(k)), new=loc(first_use_b.get(k)),
                          values=[va[k], vb[k]]))
    for k in sorted(set(va) - set(vb)):
        D.append(Diff(ch, "value removed", "%s (was %s)" % (k, short(va[k], 40)), [k],
                      old=loc(first_use_a.get(k)), values=[va[k]]))
    for k in sorted(set(vb) - set(va)):
        D.append(Diff(ch, "value added", "%s = %s" % (k, short(vb[k], 40)), [k],
                      new=loc(first_use_b.get(k)), values=[vb[k]]))
    ua = {u["key"] for u in a["vals_used"]}
    ub = {u["key"] for u in b["vals_used"]}
    for k in sorted(ua - ub):
        D.append(Diff(ch, "value no longer used", k, [k], old=loc(first_use_a[k])))
    for k in sorted(ub - ua):
        if k in va:   # a key new to the text but already computed in v1
            D.append(Diff(ch, "value newly used", k, [k], new=loc(first_use_b[k])))

    # boxes
    for kind in inv.BOX_KINDS:
        ba = [x for x in a["boxes"] if x["kind"] == kind]
        bb = [x for x in b["boxes"] if x["kind"] == kind]
        key = (lambda x: x["label"] or x["title"]) if kind in inv.TITLED else None
        pairs, rem, add = match(ba, bb, key)
        name = lambda x: "%s%s" % (kind, " '%s'" % short(x["title"], 50) if x["title"] else "")
        for o, n in pairs:
            ch_ = []
            if o["hash"] != n["hash"]:
                ch_.append("content")
            if o["title"] != n["title"]:
                ch_.append("title '%s' → '%s'" % (short(o["title"], 40), short(n["title"], 40)))
            if ch_:
                D.append(Diff(ch, "box changed", "%s%s: %s" % (
                    name(o), " [%s]" % o["label"] if o["label"] else "", ", ".join(ch_)),
                    [o["label"], o["title"]], old=loc(o), new=loc(n)))
        for o in rem:
            D.append(Diff(ch, "box removed", "%s: %s" % (name(o), short(o["text120"], 60)),
                          [o["label"], o["title"]], old=loc(o)))
        for n in add:
            D.append(Diff(ch, "box added", "%s: %s" % (name(n), short(n["text120"], 60)),
                          [n["label"], n["title"]], new=loc(n)))

    # practice items, challenges, solutions, answers
    ia = {i["label"]: i for i in a["items"]}
    ib = {i["label"]: i for i in b["items"]}
    nm = {"prc": "practice item", "chl": "challenge"}
    for k in sorted(set(ia) - set(ib)):
        D.append(Diff(ch, nm[ia[k]["kind"]] + " removed", k, [k], old=loc(ia[k])))
    for k in sorted(set(ib) - set(ia)):
        D.append(Diff(ch, nm[ib[k]["kind"]] + " added", k, [k], new=loc(ib[k])))
    for k in sorted(set(ia) & set(ib)):
        o, n = ia[k], ib[k]
        if o["kind"] != n["kind"]:
            D.append(Diff(ch, "item kind changed", "%s: %s → %s" % (k, o["kind"], n["kind"]), [k],
                          old=loc(o), new=loc(n)))
        if o["group"] != n["group"]:
            D.append(Diff(ch, "item moved", "%s: %s → %s" % (k, o["group"], n["group"]), [k],
                          old=loc(o), new=loc(n)))
        if o["hash"] != n["hash"]:
            D.append(Diff(ch, "item text changed", k, [k], old=loc(o), new=loc(n)))
        so, sn = o.get("solution"), n.get("solution")
        if so and not sn:
            D.append(Diff(ch, "solution removed", k, [k], old=loc(so)))
        elif sn and not so:
            D.append(Diff(ch, "solution added", k, [k], new=loc(sn)))
        elif so and sn and so["hash"] != sn["hash"]:
            D.append(Diff(ch, "solution changed", k, [k], old=loc(so), new=loc(sn)))
        if (o.get("answer") or "") != (n.get("answer") or ""):
            D.append(Diff(ch, "answer changed" if o.get("answer") and n.get("answer") else
                          ("answer added" if n.get("answer") else "answer removed"),
                          "%s: %s → %s" % (k, short(o.get("answer"), 40) or "none",
                                           short(n.get("answer"), 40) or "none"), [k],
                          old=loc(so), new=loc(sn)))

    # figures and tables
    def fkey(f):
        if f.get("label"):
            return f["label"]
        ims = f.get("images") or []
        return "img:" + ims[0]["image"] if ims else None

    for what in ("figures", "tables"):
        pairs, rem, add = match(a[what], b[what], fkey)
        sing = what[:-1]
        for o, n in pairs:
            ident = fkey(o)
            if o["caption_hash"] != n["caption_hash"]:
                if o["caption_first"] != n["caption_first"]:
                    t = "%s: %s" % (ident, delta(o["caption_first"], n["caption_first"]))
                else:
                    t = "%s (first sentence unchanged)" % ident
                D.append(Diff(ch, sing + " caption changed", t, [o.get("label")], old=loc(o), new=loc(n)))
            if what == "figures":
                ims_o, ims_n = o.get("images") or [], n.get("images") or []
                if [i["image"] for i in ims_o] != [i["image"] for i in ims_n]:
                    D.append(Diff(ch, "figure image changed", "%s: %s → %s" % (
                        ident, ",".join(i["image"] for i in ims_o), ",".join(i["image"] for i in ims_n)),
                        [o.get("label")] + [i["image"] for i in ims_o], old=loc(o), new=loc(n)))
                for io, in_ in zip(ims_o, ims_n):
                    for fld, lab in (("alt", "alt text"), ("long", "long description")):
                        if io[fld + "_hash"] != in_[fld + "_hash"]:
                            D.append(Diff(ch, "figure %s changed" % lab, "%s: %s" % (
                                ident, delta(io[fld + "200"], in_[fld + "200"])),
                                [o.get("label"), io["image"]], old=(o["file"], io["line"], o["end_line"]),
                                new=(n["file"], in_["line"], n["end_line"])))
                        elif io[fld + "_resolved_hash"] != in_[fld + "_resolved_hash"]:
                            D.append(Diff(ch, "figure %s changed (through \\val)" % lab, ident,
                                          [o.get("label"), io["image"]],
                                          old=(o["file"], io["line"], o["end_line"]),
                                          new=(n["file"], in_["line"], n["end_line"])))
        for o in rem:
            D.append(Diff(ch, sing + " removed", "%s: %s" % (fkey(o), short(o["caption_first"], 60)),
                          [o.get("label")], old=loc(o)))
        for n in add:
            D.append(Diff(ch, sing + " added", "%s: %s" % (fkey(n), short(n["caption_first"], 60)),
                          [n.get("label")], new=loc(n)))

    # Key ideas and opener
    ka = {k["section"]: k for k in a["keyideas"]}
    kb = {k["section"]: k for k in b["keyideas"]}
    for s in sorted(set(ka) | set(kb), key=str):
        o, n = ka.get(s), kb.get(s)
        if o and not n:
            D.append(Diff(ch, "Key idea removed", "%s" % s, [s], old=loc(o)))
        elif n and not o:
            D.append(Diff(ch, "Key idea added", "%s: %s" % (s, short(n["text"], 60)), [s], new=loc(n)))
        elif o["text"] != n["text"]:
            D.append(Diff(ch, "Key idea changed", "%s: %s" % (
                s, delta(o["text"], n["text"])), [s], old=loc(o), new=loc(n)))
    oa, ob = a.get("opener"), b.get("opener")
    if oa or ob:
        if not ob:
            D.append(Diff(ch, "opener removed", "", old=loc(oa)))
        elif not oa:
            D.append(Diff(ch, "opener added", "", new=loc(ob)))
        else:
            for f in ("number", "title", "why_it_matters", "before_you_start"):
                if oa.get(f) != ob.get(f):
                    D.append(Diff(ch, "opener changed", "%s: %s" % (
                        f, delta(oa.get(f), ob.get(f))), [f], old=loc(oa), new=loc(ob)))

    # registry citations
    ra, rb = a.get("registry", {}), b.get("registry", {})
    for script in sorted(set(ra) | set(rb)):
        sa, sb = set(ra.get(script, [])), set(rb.get(script, []))
        for c in sorted(sa - sb):
            D.append(Diff(ch, "registry citation dropped", "%s in %s" % (c, script),
                          [c, c.split("/")[1] if "/" in c else c], old=(script, None, None)))
        for c in sorted(sb - sa):
            D.append(Diff(ch, "registry citation added", "%s in %s" % (c, script),
                          [c, c.split("/")[1] if "/" in c else c], new=(script, None, None)))
    ima = {(i["file"], i["src"]) for i in a.get("images", [])}
    imb = {(i["file"], i["src"]) for i in b.get("images", [])}
    for f, s in sorted(ima - imb):
        D.append(Diff(ch, "images.json entry no longer used", "%s (was in %s)" % (f, s), [f], old=(s, None, None)))
    for f, s in sorted(imb - ima):
        D.append(Diff(ch, "images.json entry newly used", "%s in %s" % (f, s), [f], new=(s, None, None)))

    # global checks in the edited tree, for this chapter
    for r in newbook["dangling_refs"]:
        if r["chapter"] == ch:
            D.append(Diff(ch, "DANGLING ref", r["label"], [r["label"]], new=loc(r)))
    for u in newbook["undefined_vals"]:
        if u["chapter"] == ch:
            D.append(Diff(ch, "UNDEFINED value", u["key"], [u["key"]], new=loc(u)))
    for it in b["items"]:
        if it.get("solution") is None:
            D.append(Diff(ch, "ITEM WITHOUT SOLUTION", it["label"], [it["label"]], new=loc(it)))
    return D


# ------------------------------------------------------------------------------- changelog
FILE_RE = re.compile(r"([\w./\\-]+\.(?:tex|py|json|csv|md))(?::(\d+)(?:\s*[-–]\s*(\d+))?)?")


def read_changelog(paths):
    rows = []
    for p in paths:
        for line in open(p, encoding="utf-8"):
            if not line.lstrip().startswith("|") or re.match(r"^\s*\|[\s:|-]+\|\s*$", line):
                continue
            refs = []
            for m in FILE_RE.finditer(line):
                f = os.path.basename(m.group(1).replace("\\", "/"))
                a = int(m.group(2)) if m.group(2) else None
                b = int(m.group(3)) if m.group(3) else a
                refs.append((f, a, b))
            rows.append({"text": line.strip(), "low": line.lower(), "refs": refs})
    return rows


def covers(row, d):
    low = row["low"]
    for i in d.ids:
        if len(str(i)) >= 4 and str(i).lower() in low:
            return True
    # a value change is also covered by a row naming its compute script and the old or new value
    script = getattr(d, "script", None) if d.kind.startswith("value") else None
    for f, a, b in row["refs"]:
        for spot in (d.old, d.new):
            if not spot or not spot[0]:
                continue
            if os.path.basename(spot[0]) != f:
                continue
            if a is None or spot[1] is None:
                if not d.kind.startswith("value"):
                    return True
                continue
            lo, hi = spot[1], spot[2] or spot[1]
            if a - TOL <= hi and (b or a) + TOL >= lo:
                return True
        if script and f == script and any(v in row["text"] for v in d.values):
            return True
    return False


# ------------------------------------------------------------------------------- main
def load_v1(d, chapters):
    out = {}
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        ch = os.path.basename(f)[:-5]
        if ch == "book" or (chapters and ch not in chapters):
            continue
        out[ch] = json.load(open(f, encoding="utf-8"))
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("v1_dir")
    ap.add_argument("src_root")
    ap.add_argument("--chapters", default=None, help="comma list, e.g. 2,5")
    ap.add_argument("--changelog", nargs="*", default=[])
    ap.add_argument("--out", default=None, help="write the markdown report here")
    a = ap.parse_args(argv)
    chs = ["ch%02d" % int(x) for x in a.chapters.split(",")] if a.chapters else None
    v1 = load_v1(a.v1_dir, chs)
    new, newbook = inv.build(a.src_root)
    # value keys belong to the compute script that writes them
    vwhere = inv.read_values(os.path.abspath(a.src_root))[1]
    rows = read_changelog(a.changelog) if a.changelog else None
    allD = []
    for ch in sorted(v1):
        D = diff_chapter(ch, v1[ch], new.get(ch), newbook)
        for d in D:
            if d.kind.startswith("value") and d.ids:
                w = vwhere.get(d.ids[0])
                d.script = (w + ".py") if w else None
        if rows is not None:
            for d in D:
                if d.kind.isupper() or d.kind.startswith("DANGLING") or d.kind.startswith("UNDEFINED") \
                        or d.kind.startswith("ITEM WITHOUT"):
                    d.mark = "CHECK"
                else:
                    d.mark = "traced" if any(covers(r, d) for r in rows) else "UNTRACED"
        allD.append((ch, D))
    extra = sorted(set(new) - set(v1) - ({"other"} if chs else set()))
    if chs:
        extra = [c for c in extra if c in chs]

    out = []
    total = sum(len(D) for _, D in allD)
    unt = sum(1 for _, D in allD for d in D if d.mark == "UNTRACED")
    out.append("# Regression report: %s against v1.0" % a.src_root)
    out.append("")
    out.append("Inventory: `%s`. Chapters: %s. Differences: %d%s." % (
        a.v1_dir, ", ".join(sorted(v1)) or "none", total,
        "; untraced: %d" % unt if rows is not None else ""))
    if a.changelog:
        out.append("Changelog: %s." % ", ".join("`%s`" % c for c in a.changelog))
    for c in extra:
        out.append("New chapter file group not in v1: %s." % c)
    clean = [ch for ch, D in allD if not D]
    if clean:
        out.append("No differences: %s." % ", ".join(clean))
    for ch, D in allD:
        if not D:
            continue
        out.append("")
        out.append("## %s (%d)" % (ch, len(D)))
        for d in D:
            out.append(d.line())
    text = "\n".join(out) + "\n"
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
    sys.stdout.write(text if total < 400 or not a.out else
                     "\n".join(out[:3]) + "\n(full report in %s)\n" % a.out)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
