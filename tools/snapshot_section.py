"""Copy one section's files from a book tree (a sandbox or book/) to a record folder, or into book/.

Usage: python -I tools/snapshot_section.py 1.1 <from tree> <to folder> [--into-book]
Files: src/chNN_SS*.tex, compute/chNN/chNN_SS.py, compute/out/chNN_SS.tex, figures/chNN_SS_*,
figures/src/chNN_SS_* (sources only, no build by-products). Without --into-book the files land
flat-ish in <to>/{src,compute,figures,figures/src}; with --into-book they go to the same paths
in the book tree <to>.
"""
import glob
import os
import shutil
import sys

sec, frm, to = sys.argv[1], os.path.abspath(sys.argv[2]), os.path.abspath(sys.argv[3])
ch, ss = (int(x) for x in sec.split("."))
stem = "ch%02d_%02d" % (ch, ss)
pats = ["src/%s.tex" % stem, "src/%s_*.tex" % stem, "compute/ch%02d/%s.py" % (ch, stem),
        "compute/out/%s.tex" % stem, "figures/%s_*" % stem, "figures/src/%s_*.tex" % stem,
        # Psi4 helper script and its stored results (Chapter 20; work/psi4_setup_2026-11-14.md)
        "compute/ch%02d/%s_psi4.py" % (ch, stem), "compute/ch%02d/%s_psi4.json" % (ch, stem),
        # Psi4 input files and stored outputs that the scripts check the printed listings against
        # (20.3 and 20.4 editors, 2026-11-15)
        "compute/ch%02d/%s_*.in" % (ch, stem), "compute/ch%02d/%s_*.out" % (ch, stem)]
n = 0
for pat in pats:
    for f in glob.glob(os.path.join(frm, pat)):
        rel = os.path.relpath(f, frm)
        if rel.endswith("_svg.tex"):
            continue
        dest = os.path.join(to, rel)
        if "--into-book" not in sys.argv and rel.startswith("compute" + os.sep + "ch"):
            dest = os.path.join(to, "compute", os.path.basename(rel))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copy2(f, dest)
        n += 1
print(sec, n, "files ->", to)
