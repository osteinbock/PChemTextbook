"""Add the NewCM Sans Math nu to every TikZ figure source that uses the Fira Math setup.
Usage: python -I b01_tikz_nu.py <figures/src dir> [--dry]"""
import glob
import os
import re
import sys

LINE = ('\\setmathfont[range="1D708]{NewCMSansMath-Regular.otf}% math italic nu from NewCM Sans: '
        "Fira's reads as v (22.1 B5, 2026-11-15)")
d = sys.argv[1]
dry = "--dry" in sys.argv
for f in sorted(glob.glob(os.path.join(d, "*.tex"))):
    if f.endswith("_svg.tex") or f.endswith("_values.tex"):
        continue
    raw = open(f, "rb").read()
    s = raw.decode("utf-8")
    if "FiraMath" not in s or "NewCMSansMath" in s:
        continue
    eol = "\r\n" if "\r\n" in s else "\n"
    # after the last \setmathfont line of the preamble
    lines = s.split(eol)
    idx = [i for i, x in enumerate(lines) if x.lstrip().startswith("\\setmathfont")]
    if not idx:
        print("no setmathfont line:", f)
        continue
    lines.insert(idx[-1] + 1, LINE)
    uses = bool(re.search(r"\\nu(?![a-zA-Z])", s))
    print(("would change " if uses else "setup only   ") + os.path.basename(f), "(CRLF)" if eol == "\r\n" else "")
    if not dry:
        open(f, "wb").write(eol.join(lines).encode("utf-8"))
