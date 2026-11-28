"""Ledger lines for the 2.1.1 run (2026-11-25): one per subagent of the orchestrator session.

python -I work/v211/ledger_v211.py
English leads, the figure lead and their combined checkers go to ledger/v2.jsonl; translation agents to
ledger/translations.jsonl. Start and end are the first and last timestamps of each transcript (US Eastern,
EST). Tokens and cost come from pilot/ledger_line.py --agent. The orchestrator line is written separately
at the end of the run.
"""
import datetime as dt
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SESSION = (r"<claude-transcripts>"
           r"\[session id]")
EST = dt.timezone(dt.timedelta(hours=-5))
ENGLISH = {"aca861c5bf4a87f34", "a149484e2b64202ba", "a42fe0f90577caf5e", "a503ffc98a6a7e599"}


def role(desc):
    d = desc.lower()
    if "checker" in d:
        return "checker-combined" if "combined" in d else "checker-translation"
    if "fixer" in d:
        return "editor-translation"
    if "lead" in d:
        return "lead"
    return "translator"


agents = []
for meta in sorted(glob.glob(os.path.join(SESSION, "subagents", "agent-*.meta.json"))):
    aid = os.path.basename(meta)[6:-10]
    m = json.load(open(meta, encoding="utf-8"))
    stamps = []
    for line in open(meta[:-10] + ".jsonl", encoding="utf-8"):
        try:
            t = json.loads(line).get("timestamp")
        except json.JSONDecodeError:
            continue
        if t:
            stamps.append(dt.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(EST))
    parent = m.get("parentAgentId")
    english = aid in ENGLISH or parent in ENGLISH
    agents.append((min(stamps), max(stamps), aid, m, parent, english))

steps = {"v2": 0, "translations": 0}
for start, end, aid, m, parent, english in sorted(agents):
    ledger = "v2" if english else "translations"
    steps[ledger] += 1
    notes = "%s; agent-%s, started by %s (effort %s)" % (m["description"], aid, "agent-" + parent if parent
                                                         else "orchestrator", m.get("effort", "default"))
    cmd = [sys.executable, "-I", os.path.join(ROOT, "pilot", "ledger_line.py"), "--run", "v211", "--ledger", ledger,
           "--step", str(steps[ledger]), "--role", role(m["description"]), "--agent", "agent-" + aid,
           "--start", start.strftime("%Y-%m-%dT%H:%M:%S"),
           "--end", (end + dt.timedelta(seconds=1)).strftime("%Y-%m-%dT%H:%M:%S"), "--notes", notes]
    r = subprocess.run(cmd, check=True, capture_output=True, text=True, env={**os.environ, "OPCHEM_SESSION": SESSION})
    print(ledger, r.stdout.strip())
