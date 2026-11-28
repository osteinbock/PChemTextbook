"""Ledger lines for the Spanish rules revision and pilot (2026-11-23, release session).

python -I translations/es/termwork/tools/ledger_es.py
Appends one ledger/translations.jsonl line (run es-pilot) per agent, start and end from its transcript.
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
AGENTS = [("ad8a9f5422c625ad8", 1, "rules-revision", "claude-opus-5-5"),
          ("a9fcf487f2640d901", 2, "pipeline", "claude-opus-5-5"),
          ("ac0ad2a2be8799b68", 3, "translator", "claude-opus-5-5"),
          ("ac263479844fe964f", 3, "translator", "claude-opus-5-5"),
          ("a1e6cd0ecbe804218", 3, "translator", "claude-opus-5-5")]
env = dict(os.environ, OPCHEM_SESSION=SESSION)
for aid, step, role, model in AGENTS:
    p = os.path.join(SESSION, "subagents", "agent-%s.jsonl" % aid)
    meta = json.load(open(p[:-6] + ".meta.json", encoding="utf-8"))
    ts = [json.loads(l).get("timestamp") for l in open(p, encoding="utf-8") if '"timestamp"' in l]
    ts = [dt.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(EST) for t in ts if t]
    f = lambda t: t.strftime("%Y-%m-%dT%H:%M:%S")
    subprocess.run([sys.executable, "-I", os.path.join(ROOT, "pilot", "ledger_line.py"), "--run", "es-pilot",
                    "--ledger", "translations", "--step", str(step), "--role", role, "--model", model,
                    "--agent", "agent-" + aid, "--start", f(min(ts)), "--end", f(max(ts) + dt.timedelta(seconds=1)),
                    "--notes", "%s; agent-%s (Opus rates in token_usage.py overstate Sonnet)" % (meta.get("description"), aid)],
                   check=True, env=env)
