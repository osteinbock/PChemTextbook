"""Summarize a run ledger: API-equivalent cost and agent minutes per role and per section.

Usage: python -I tools/ledger_summary.py ledger/sprint.jsonl
Agent minutes are summed per agent (parallel agents overlap in wall time).
"""
import collections
import json
import re
import sys

rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
by_role = collections.defaultdict(lambda: [0, 0.0, 0.0])
by_sec = collections.defaultdict(lambda: [0.0, 0.0])
for r in rows:
    usd = r.get("api_equivalent_usd") or 0.0
    mins = r.get("wall_minutes") or 0.0
    role = r["role"]
    split = r.get("api_usd_split") or {}
    if split.get("orchestrator") is not None:
        # a whole-window line: count only the orchestrator's own share (subagents have lines of their own)
        usd, role = split["orchestrator"], "orchestrator"
    b = by_role[role]
    b[0] += 1
    b[1] += usd
    b[2] += mins
    m = re.search(r"section (\d+\.\d+)", r.get("notes", ""))
    sec = m.group(1) if m else "shared"
    by_sec[sec][0] += usd
    by_sec[sec][1] += mins
print("| Role | Agents | USD | Agent minutes | USD per agent |")
print("| --- | --- | --- | --- | --- |")
for role, (n, usd, mins) in sorted(by_role.items(), key=lambda x: -x[1][1]):
    print("| %s | %d | %.2f | %.0f | %.2f |" % (role, n, usd, mins, usd / n))
print("| total | %d | %.2f | %.0f | |" % (sum(v[0] for v in by_role.values()),
                                          sum(v[1] for v in by_role.values()),
                                          sum(v[2] for v in by_role.values())))
print()
print("| Section | USD | Agent minutes |")
print("| --- | --- | --- |")
for sec, (usd, mins) in sorted(by_sec.items()):
    print("| %s | %.2f | %.0f |" % (sec, usd, mins))
