"""Ledger lines for agents of the release session (generic; 2026-11-23).

python -I translations/es/termwork/tools/ledger_agents.py <run> <ledger> <agent-id>:<step>:<role>[:<model>] ...
Appends one ledger line per agent through pilot/ledger_line.py, start and end from its transcript.
"""
import datetime as dt
import json
import os
import subprocess
import sys

SESSION = (r"<claude-transcripts>"
           r"\[session id]")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
EST = dt.timezone(dt.timedelta(hours=-5))
run, ledger = sys.argv[1], sys.argv[2]
env = dict(os.environ, OPCHEM_SESSION=SESSION)
for spec in sys.argv[3:]:
    parts = spec.split(":")
    aid, step, role = parts[0], parts[1], parts[2]
    model = parts[3] if len(parts) > 3 else "claude-opus-5-5"
    p = os.path.join(SESSION, "subagents", "agent-%s.jsonl" % aid)
    meta = json.load(open(p[:-6] + ".meta.json", encoding="utf-8"))
    ts = [json.loads(l).get("timestamp") for l in open(p, encoding="utf-8") if '"timestamp"' in l]
    ts = [dt.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(EST) for t in ts if t]
    f = lambda t: t.strftime("%Y-%m-%dT%H:%M:%S")
    subprocess.run([sys.executable, "-I", os.path.join(ROOT, "pilot", "ledger_line.py"), "--run", run, "--ledger", ledger,
                    "--step", step, "--role", role, "--model", model, "--agent", "agent-" + aid,
                    "--start", f(min(ts)), "--end", f(max(ts) + dt.timedelta(seconds=1)),
                    "--notes", "%s; agent-%s" % (meta.get("description"), aid)], check=True, env=env)
