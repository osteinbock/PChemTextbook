"""Write a skeleton German string module for a section: every English string that needs German.

Usage: python -I translations/de/tools/figure_skeleton.py chNN_SS [chNN_SS ...]
           [--force] [--out DIR] [--report] [--trust-english-out]
Runs book/compute/chNN/chNN_SS.py unchanged with its output redirected to translations/de/build
(compute/de_harness.py) and writes translations/de/strings/chNN_SS.py (or DIR/chNN_SS.py) with:
  FIG     figure texts with English words, exactly as matplotlib receives them, numbers as #n;
  CSV     CSV headings and cells with English words (numbers as #n);
  VALUES  alt texts, long descriptions and word values, the English as a comment with its
          numbers marked #0, #1, ...; word values prefilled from common.auto_value where it knows
          them (check the grammar in context);
  TIKZ    the labels of the section's TikZ sources, as (English, German[, count]) pairs.
Every string still to be written is TODO. Strings that common.py already translates are listed
as comments. An existing module is not overwritten without --force.
--report prints one line per section (counts, problems) and is meant for testing all sections.
--trust-english-out: see compute/run_de.py (only ch01_04 needs it, while book/compute/out is older
than book/registry/data.json).
"""
import csv
import json
import os
import re
import shutil
import sys
import textwrap
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
DE = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(DE, "compute"))
sys.path.insert(0, os.path.join(DE, "strings"))
import de_harness as H  # noqa: E402
import common as C  # noqa: E402


def lit(s):
    return json.dumps(s, ensure_ascii=False)


def comment(text, width=96, prefix="    # "):
    out = []
    for para in text.split("\n"):
        out += textwrap.wrap(para, width - len(prefix), break_long_words=False,
                             break_on_hyphens=False) or [""]
    return [prefix + x for x in out]


def is_tick(s):
    """A string with no letters that matter: numbers, signs, mathtext number markup."""
    t = s.replace("\\mathdefault", "").replace("\\times", "").replace("\\cdot", "")
    return not any(c.isalpha() for c in C.strip_math(t)) and not any(
        c.isalpha() for c in t.replace("$", ""))


def collect(section, trust=False):
    """Run the English script into a scratch folder under build/ (removed afterwards)."""
    stage = os.path.join(H.BUILD, "_skel_" + section)
    shutil.rmtree(stage, ignore_errors=True)
    try:
        return _collect(section, stage, trust)
    finally:
        shutil.rmtree(stage, ignore_errors=True)


def _collect(section, stage, trust=False):
    run = H.run_english(section, root=stage, trust_out=trust)
    info = {"run": run, "problems": []}
    diff = H.english_out_differs(section, root=stage)
    if diff:
        info["problems"].append(diff)
    # figure texts
    where = {}
    for fname, texts in run.figures:
        for t in texts:
            where.setdefault(t, [])
            if fname not in where[t]:
                where[t].append(fname)
    fig, figkeep, seen = {}, [], set()
    for raw in run.texts:
        if not raw or raw in seen:
            continue
        seen.add(raw)
        key, nums = C.templ(raw)
        if C.needs_german(raw):
            e = fig.setdefault(key, {"raws": [], "files": []})
            e["raws"].append(raw)
            for f in where.get(raw, []):
                if f not in e["files"]:
                    e["files"].append(f)
        elif not is_tick(raw) and raw not in figkeep:
            figkeep.append(raw)
    info["fig"], info["figkeep"] = fig, figkeep
    # CSV
    csvs = {}
    for p in run.written:
        if p.lower().endswith(".csv"):
            rows = list(csv.reader(H._real_open(p, newline="", encoding="utf-8")))
            name = os.path.basename(p)
            for r, row in enumerate(rows):
                for cell in row:
                    if C.needs_german(cell):
                        key, nums = C.templ(cell)
                        e = csvs.setdefault(key, {"raws": [], "files": [], "head": r == 0})
                        if cell not in e["raws"]:
                            e["raws"].append(cell)
                        if name not in e["files"]:
                            e["files"].append(name)
    info["csv"] = csvs
    info["other_files"] = [os.path.relpath(p, stage) for p in run.written
                           if not p.lower().endswith((".csv", ".pdf", ".svg", ".png"))
                           and not p.endswith(os.path.join("compute", "out", section + ".tex"))]
    # values
    vals = []
    for key, text in run.values:
        if C.needs_german(text):
            vals.append((key, text))
    info["values"] = vals
    # TikZ (labels with English words, decimal points, or a script value with a decimal point)
    vm = {}
    for p in run.written:
        if p.endswith("_values.tex"):
            vm.update({k: v for k, v in H.values_macros(p).items() if H.DECIMAL.match(v)})
    tikz = {}
    for name in H.section_tikz(section):
        src = H._real_open(os.path.join(H.BOOK, "figures", "src", name + ".tex"),
                           encoding="utf-8").read()
        items, keep = [], []
        nodes = set(H.tikz_labels(src, lists=False))
        for a, b in H.tikz_labels(src):
            lab = src[a:b]
            decimal = (a, b) in nodes and (re.search(r"\d\.\d", lab) or any(
                m in vm for m in re.findall(r"\\([A-Za-z]+)", lab)))
            if C.needs_german(lab) or decimal:
                if lab not in [x[0] for x in items]:
                    items.append((lab, src.count(lab)))
            elif any(c.isalpha() for c in C.strip_math(lab)) and lab not in keep:
                keep.append(lab)
        tikz[name] = {"items": items, "keep": keep}
    info["tikz"] = tikz
    info["decimal_macros"] = vm
    return info


def module_text(section, info):
    run = info["run"]
    L = ['"""German strings for Section %d.%d: figures, figure texts, CSV cells, TikZ labels.'
         % (int(section[2:4]), int(section[5:7])), "",
         "Skeleton written by translations/de/tools/figure_skeleton.py on %s from"
         % time.strftime("%Y-%m-%d"),
         "book/compute/%s/%s.py. Replace every TODO with German; see strings/README.md." %
         (section[:4], section),
         "Check: python -I translations/de/compute/run_de.py %s" % section, '"""',
         "from common import TODO  # noqa: F401", ""]
    for p in info["problems"]:
        L += ["# NOTE: " + p[:300]]
    # FIG
    L += ["# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th",
          "# number. A value may be a pair (German, {\"dx\": .., \"dy\": .., \"fontsize\": .., \"ha\": ..})",
          "# to move or resize the text (dx, dy in the text's own coordinates). ----",
          "FIG = {"]
    last = None
    for key, e in info["fig"].items():
        files = ", ".join(e["files"]) or "(not in a saved figure)"
        if files != last:
            L.append("    # " + files)
            last = files
        if key != e["raws"][0]:
            L.append("    #   as received: %s" % lit(e["raws"][0])[:150])
        if key in C.FIG:
            L.append("    # %s: %s,  (common.py)" % (lit(key), lit(C.FIG[key])))
        else:
            L.append("    %s: TODO," % lit(key))
    L.append("}")
    if info["figkeep"]:
        L.append("# Figure texts without English words: kept, numbers in German form (2,5); add one to")
        L.append("# FIG to change it:")
        L += comment(", ".join(lit(x) for x in info["figkeep"]), prefix="#   ")
    L.append("")
    # CSV
    L += ["# ---- CSV cells with English words (headings and text cells; numbers stay in the file",
          "# as they are, stil_de.md D2). Unicode, no mathtext. ----", "CSV = {"]
    last = None
    for key, e in info["csv"].items():
        files = ", ".join(e["files"]) + ("" if e["head"] else " (body)")
        if files != last:
            L.append("    # " + files)
            last = files
        if key in C.CSV:
            L.append("    # %s: %s,  (common.py)" % (lit(key), lit(C.CSV[key])))
        else:
            L.append("    %s: TODO," % lit(key))
    L += ["}", ""]
    # VALUES
    L += ["# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)",
          "# and word values: key -> German template; #n = the n-th number of the English text, each",
          "# used exactly once; no other number. ----", "VALUES = {"]
    for key, text in info["values"]:
        t, nums = C.templ(text)
        auto = C.auto_value(text)
        L.append("    # %s (%d characters)" % (key, len(text)))
        if nums:
            L += comment("numbers: " + ", ".join("#%d=%s" % (i, n) for i, n in enumerate(nums)))
        if auto is not None:
            L.append("    %s: %s,  # auto from %s: check the grammar in context" % (lit(key), lit(auto),
                                                                               lit(text)))
        else:
            L += comment(t)
            L.append("    %s: TODO," % lit(key))
    L += ["}", ""]
    # TIKZ
    L += ["# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each",
          "# English text must occur exactly once in the source, or give the count as a third item.",
          "# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----"]
    if info["decimal_macros"]:
        L.append("# German number forms of the script's value macros, for labels: " +
                 ", ".join("\\DE%s (%s)" % (k, v) for k, v in info["decimal_macros"].items()))
    L.append("TIKZ = {")
    for name, e in info["tikz"].items():
        if not e["items"] and not e["keep"]:
            continue
        L.append("    %s: [" % lit(name))
        for lab, n in e["items"]:
            if n == 1:
                L.append("        (%s, TODO)," % lit(lab))
            else:
                L.append("        (%s, TODO, %d)," % (lit(lab), n))
        if e["keep"]:
            L.append("        # no English words (stay unless you add them):")
            L += comment(", ".join(lit(x) for x in e["keep"]), prefix="        #   ")
        L.append("    ],")
    L += ["}", "TIKZ_KEEP = []   # English words that are also correct German in a TikZ label", ""]
    if info["other_files"]:
        L.append("# Other files the script writes (not translated): " + ", ".join(info["other_files"]))
    return "\n".join(L) + "\n"


def main(argv):
    for stream in (sys.stdout, sys.stderr):        # the Windows console is cp1252
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    force = "--force" in argv
    report = "--report" in argv
    out = os.path.join(DE, "strings")
    if "--out" in argv:
        i = argv.index("--out") + 1
        if i >= len(argv) or argv[i].startswith("--"):
            raise SystemExit("--out needs a folder")
        out = argv[i]
    sections = [a for a in argv if H.SECTION_RE.match(a)]
    if not sections:
        print(__doc__)
        return 2
    status = 0
    for s in sections:
        dest = os.path.join(out, s + ".py")
        if os.path.exists(dest) and not force:
            print("%s exists; not overwritten (use --force)" % dest)
            status = 1
            continue
        try:
            info = collect(s, "--trust-english-out" in argv)
        except BaseException as e:   # noqa: BLE001  (a script's own SystemExit included)
            print("%s: FAILED %s: %s" % (s, type(e).__name__, str(e)[:300]))
            if not report:
                traceback.print_exc()
            status = 1
            continue
        os.makedirs(out, exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(module_text(s, info))
        n_todo = sum(1 for e in info["fig"] if e not in C.FIG) + \
            sum(1 for e in info["csv"] if e not in C.CSV) + \
            sum(1 for k, t in info["values"] if C.auto_value(t) is None) + \
            sum(len(e["items"]) for e in info["tikz"].values())
        line = ("%s: %.1f s, FIG %d, CSV %d, VALUES %d, TIKZ %d labels in %d sources, TODO %d"
                % (s, info["run"].seconds, len(info["fig"]), len(info["csv"]), len(info["values"]),
                   sum(len(e["items"]) for e in info["tikz"].values()), len(info["tikz"]), n_todo))
        if info["problems"]:
            line += "; PROBLEM: " + " | ".join(p[:200] for p in info["problems"])
        if info["other_files"]:
            line += "; other files: " + ", ".join(info["other_files"])
        print(line)
        if not report:
            print("written", dest)
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
