"""Ledger lines for the Spanish research round (2026-11-22, release session).

python -I translations/es/termwork/tools/ledger_es.py
Appends one ledger/translations.jsonl line (run es-terms) per agent, start and end from its transcript.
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
AGENTS = [("a06aefbf3b0871311", 1, "norms-research", "claude-opus-5-5"),
          ("a1fdd64ee1cdfa6bb", 1, "term-research", "claude-sonnet-5-5"),
          ("ad0d71f6d353d383c", 1, "term-research", "claude-sonnet-5-5"),
          ("afd9f4ad6fefd83ca", 1, "term-research", "claude-sonnet-5-5"),
          ("ab3bea7ba87c0a5c4", 1, "term-research", "claude-sonnet-5-5"),
          ("addd2a0beb8758d46", 1, "phrase-research", "claude-sonnet-5-5"),
          ("a3313294b85c32d21", 2, "decider", "claude-opus-5-5"),
          ("a1280e0b8512b34fa", 3, "blind-verifier", "claude-opus-5-5")]
env = dict(os.environ, OPCHEM_SESSION=SESSION)
for aid, step, role, model in AGENTS:
    p = os.path.join(SESSION, "subagents", "agent-%s.jsonl" % aid)
    meta = json.load(open(p[:-6] + ".meta.json", encoding="utf-8"))
    ts = [json.loads(l).get("timestamp") for l in open(p, encoding="utf-8") if '"timestamp"' in l]
    ts = [dt.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(EST) for t in ts if t]
    f = lambda t: t.strftime("%Y-%m-%dT%H:%M:%S")
    subprocess.run([sys.executable, "-I", os.path.join(ROOT, "pilot", "ledger_line.py"), "--run", "es-terms",
                    "--ledger", "translations", "--step", str(step), "--role", role, "--model", model,
                    "--agent", "agent-" + aid, "--start", f(min(ts)), "--end", f(max(ts) + dt.timedelta(seconds=1)),
                    "--notes", "%s; agent-%s (Opus rates in token_usage.py overstate Sonnet)" % (meta.get("description"), aid)],
                   check=True, env=env)
