"""Numbering check of a Spanish print build (translations/zh; checker gate, gate_zh.ps1).

Usage: python -I tools/labels_zh.py <job>      (run from translations/zh after build_zh.ps1)

A section build starts each counter where the English book has it (tools/make_wrappers.py sets the
counters from the English aux). This check reads the Spanish build's own aux (<job>.aux) and the
English numbers of the build's labels (<build>/gen/labels_<job>.json, written by make_wrappers.py
from the English aux snapshot) and requires every label to print the same number in both editions:
Eq. 10.18, Figure 10.7, Example 10.4, P10.23 (with R for a challenge: C10.2 -> R10.2).
A label the Spanish build does not define (a translator dropped it) is a FAIL too. Exit code 1 on
any difference.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import strings_zh as S  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
job = sys.argv[1]
# --aux NAME: the print job's name when it differs from the build's (the whole book: zh_book_print.aux
# for the job zh_book; infrastructure agent, 2026-11-24)
auxjob = sys.argv[sys.argv.index("--aux") + 1] if "--aux" in sys.argv else job
aux = os.path.join(HERE, auxjob + ".aux")
want = json.load(open(os.path.join(HERE, S.BUILD_DIR, "gen", "labels_%s.json" % job), encoding="utf-8"))
have = dict(re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", open(aux, encoding="utf-8").read(), re.M))
bad = []
for lab, num in sorted(want.items()):
    if lab not in have:
        bad.append("%s: not defined in the Spanish build (English %s)" % (lab, num))
    elif have[lab] != num:
        bad.append("%s: Spanish %s, English %s" % (lab, have[lab], num))
for b in bad:
    print("FAIL " + b)
print("labels_zh: %d labels compared with the English book, %d differ" % (len(want), len(bad)))
sys.exit(1 if bad else 0)
