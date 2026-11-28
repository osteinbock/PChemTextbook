"""Draw the blind verification sample of the Spanish term base (2026-11-22).

python -I translations/es/termwork/tools/sample_verify.py
Takes the approved rows of spec/termbase_es_book.md and draws 60 at random (seed 20261122), and writes
termwork/verify_sample.md with only the English term and the chosen Spanish form, no evidence, no
regional forms, no confidence, so that the verifier judges independently.
The 2026-11-22 sample (verify_sample.md, verify_result.md) was drawn from the "locked" rows of term base 0.1; since 0.2
the column is "Preferred" and the status "approved (...)". Rerunning overwrites verify_sample.md: draw a new sample
under a new seed and file name instead.
"""
import os
import random

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
rows = []
col = None
for line in open(os.path.join(HERE, "spec", "termbase_es_book.md"), encoding="utf-8"):
    if not line.startswith("|"):
        continue
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    low = [c.lower() for c in cells]
    if any(c.startswith("spanish") or c == "preferred" for c in low):   # a table header: the chosen-form column
        col = next(i for i, c in enumerate(low) if c.startswith("spanish") or c == "preferred")
        continue
    if col is not None and ("| locked" in line.lower() or "| approved" in line.lower()):
        rows.append((cells[0], cells[col]))
random.seed(20261122)
sample = random.sample(rows, 60)
out = ["# Blind verification sample: 60 locked rows of the Spanish term base", "",
       "Drawn at random (seed 20261122) from %d locked rows; English term and chosen Spanish form only." % len(rows), "",
       "| # | English | Spanish (chosen) |", "| --: | --- | --- |"]
out += ["| %d | %s | %s |" % (i + 1, e, s) for i, (e, s) in enumerate(sample)]
open(os.path.join(HERE, "termwork", "verify_sample.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(len(rows), "locked rows; sample written")
