"""Numbering check of an Indonesian print build (translations/id; checker gate, gate_id.ps1). Copied from
the Spanish tools/labels_es.py by ID-P, 2026-11-26.

Usage: python -I tools/labels_id.py <job>      (run from translations/id after build_id.ps1)

A section build starts each counter where the English book has it (tools/make_wrappers.py sets the
counters from the English aux). This check reads the Indonesian build's own aux (<job>.aux) and the
English numbers of the build's labels (<build>/gen/labels_<job>.json, written by make_wrappers.py
from the English aux snapshot) and requires every label to print the same number in both editions:
Eq. 10.18, Figure 10.7, Example 10.4, P10.23 (with the letters of strings_id once chosen).
A label the Indonesian build does not define (a translator dropped it) is a FAIL too. Exit code 1 on
any difference.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import strings_id as S  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
job = sys.argv[1]
# --aux NAME: the print job's name when it differs from the build's (the whole book: id_book_print.aux
# for the job id_book)
auxjob = sys.argv[sys.argv.index("--aux") + 1] if "--aux" in sys.argv else job
aux = os.path.join(HERE, auxjob + ".aux")
want = json.load(open(os.path.join(HERE, S.BUILD_DIR, "gen", "labels_%s.json" % job), encoding="utf-8"))
have = dict(re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", open(aux, encoding="utf-8").read(), re.M))
bad = []
for lab, num in sorted(want.items()):
    if lab not in have:
        bad.append("%s: not defined in the Indonesian build (English %s)" % (lab, num))
    elif have[lab] != num:
        bad.append("%s: Indonesian %s, English %s" % (lab, have[lab], num))
for b in bad:
    print("FAIL " + b)
print("labels_id: %d labels compared with the English book, %d differ" % (len(want), len(bad)))
sys.exit(1 if bad else 0)
