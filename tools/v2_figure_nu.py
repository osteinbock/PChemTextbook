"""D30 in the figures: the Greek nu from STIX Two Math, as in the text (OS, 2026-11-21).

Usage:
  python -I tools/v2_figure_nu.py [TREE] [--apply]

TREE is a book tree (default: book). The script
1. TikZ (figures/src/*.tex, the setup of spec/figures_and_accessibility.md section 3: Fira Math,
   then TeX Gyre Heros for Latin letters and digits): replaces the v1 line that took the math italic
   nu from NewCM Sans Math (tools/tikz_nu.py, 22.1 B5, 2026-11-15) by
       \\setmathfont[range={"03BD,"1D708}]{STIXTwoMath-Regular.otf}% D30 ...
   and adds that line after the last \\setmathfont of any Fira Math setup that has none; with
   --apply it writes the files (refuses book/), otherwise it lists them. A source that uses \\nu or
   ν needs its figure rebuilt (build_figures.ps1); the others change only their setup.
2. matplotlib (compute/chNN/*.py): lists every figure text (axis labels, text, annotations,
   legends, tick labels built from strings) that contains a nu, written as ν, \\nu or "nu" helper
   names; these scripts need the edit below and a rerun. Arial's ν reads as v (OS [069]), and
   matplotlib cannot take one glyph from a second font for plain text with a working Unicode map
   (a fallback font's math italic nu U+1D708 was embedded with an empty ToUnicode; tested
   2026-11-21), so the scripts set the nu through mathtext's calligraphic slot:

       from matplotlib import font_manager
       font_manager.fontManager.addfont(os.path.join(BOOK, "fonts", "STIXTwoMath-Regular.otf"))
       plt.rcParams["mathtext.cal"] = "STIX Two Math"   # D30: only \\mathcal is STIX, for the nu
       NU = r"\\mathcal{\\nu}"                             # in labels: rf"Frequency, ${NU}$/Hz"

   and write $\\mathcal{\\nu}$ for every nu in figure text: $\\tilde{\\mathcal{\\nu}}$ for the
   wavenumber, $\\Delta\\tilde{\\mathcal{\\nu}}$, $\\mathcal{\\nu}_3$. The PDF then embeds the STIX
   glyph with ToUnicode U+03BD (checked with PyMuPDF), and the SVG keeps it as text in
   font-family "STIX Two Math". CSV headers and long descriptions keep the plain ν.
"""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
TREE = next((a for a in sys.argv[1:] if not a.startswith("--")), "book")
APPLY = "--apply" in sys.argv
if APPLY and os.path.normpath(os.path.abspath(TREE)) == os.path.normpath(os.path.abspath("book")):
    raise SystemExit("--apply refuses to write into book/; run it on a sandbox")

LINE = ('\\setmathfont[range={"03BD,"1D708}]{STIXTwoMath-Regular.otf}% D30: the Greek nu from STIX Two '
        'Math, as in the text (OS, 2026-11-21)')
OLD = re.compile(r"^\\setmathfont\[range=\"1D708\]\{NewCMSansMath-Regular\.otf\}.*$", flags=re.M)
NU_TEX = re.compile(r"\\nu(?![A-Za-z])|ν")

print("## TikZ sources (figures/src)\n")
n_rebuild = n_setup = 0
for f in sorted(glob.glob(os.path.join(TREE, "figures", "src", "*.tex"))):
    if f.endswith(("_svg.tex", "_values.tex")):
        continue
    raw = open(f, "rb").read().decode("utf-8")
    if "FiraMath" not in raw or "STIXTwoMath" in raw:
        continue
    eol = "\r\n" if "\r\n" in raw else "\n"
    body = "\n".join(re.sub(r"(?<!\\)%.*", "", ln) for ln in raw.split(eol))
    uses = bool(NU_TEX.search(body.split("\\begin{document}", 1)[-1]))
    if OLD.search(raw):
        new = OLD.sub(lambda m: LINE, raw)
        how = "replace NewCM Sans line"
    else:
        lines = raw.split(eol)
        idx = [i for i, x in enumerate(lines) if x.lstrip().startswith("\\setmathfont")]
        if not idx:
            print("- %s: Fira Math but no \\setmathfont line; check by hand" % os.path.basename(f))
            continue
        lines.insert(idx[-1] + 1, LINE)
        new = eol.join(lines)
        how = "add line"
    if uses:
        n_rebuild += 1
    else:
        n_setup += 1
    print("- %s: %s; %s" % (os.path.basename(f), how, "uses nu, rebuild" if uses else "setup only"))
    if APPLY:
        open(f, "wb").write(new.encode("utf-8"))
print("\nTikZ: %d sources draw a nu (rebuild), %d change their setup only%s\n"
      % (n_rebuild, n_setup, " (written)" if APPLY else ""))

print("## matplotlib scripts (compute)\n")
FIG_CALL = re.compile(r"(set_xlabel|set_ylabel|set_title|\.text\(|annotate\(|label\s*=|legend\(|"
                      r"set_xticklabels|set_yticklabels|suptitle|fig_nu|TILDE)")
n_scripts = 0
for f in sorted(glob.glob(os.path.join(TREE, "compute", "ch[0-9][0-9]", "*.py"))):
    hits = []
    for i, ln in enumerate(open(f, encoding="utf-8"), 1):
        code = ln.split("#", 1)[0]
        if "writerow" in code or "val.add" in code:
            continue
        strings = " ".join(re.findall(r"\"[^\"]*\"|'[^']*'", code))
        if not NU_TEX.search(strings):
            continue
        if FIG_CALL.search(code) or re.search(r"\breturn\b", code):
            hits.append("%d: %s" % (i, code.strip()[:110]))
        elif not re.search(r"long|desc|alt|f\"and ", code, re.I):
            hits.append("%d: %s (a string with a nu; check whether it reaches figure text)" % (i, code.strip()[:90]))
    if hits:
        n_scripts += 1
        print("- `%s`" % os.path.relpath(f, TREE).replace("\\", "/"))
        for h in hits:
            print("    - " + h)
print("\nmatplotlib: %d scripts with a nu in figure text or in a string to check" % n_scripts)
