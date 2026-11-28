"""Orchestrator line of the 2.1.1 run for ledger/v2.jsonl (2026-11-26): its own requests only, no subagents.

python -I work/v211/ledger_orch_v211.py <end, US Eastern ISO>
Same shape as the v21 orchestrator line. Start is the first timestamp of the session (10:36 ET on 2026-11-25).
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SESSION = (r"<claude-transcripts>"
           r"\[session id]")
os.environ["OPCHEM_SESSION"] = SESSION
sys.path.insert(0, os.path.join(ROOT, "tools"))
import token_usage as tu  # noqa: E402

start, end = "2026-11-25T10:36:00", sys.argv[1]
since, until = tu.parse_local(start), tu.parse_local(end)
o = tu.total(tu.requests(SESSION + ".jsonl", since, until))
hashes = json.loads(subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "hash_rules.py")],
                                   capture_output=True, text=True, check=True).stdout)
line = {"run": "v211", "step": 9, "role": "orchestrator", "model": "claude-opus-5-5", "start": start, "end": end,
        "wall_minutes": round((until - since).total_seconds() / 60, 1),
        "tokens": o["input"] + o["output"] + o["cache_read"] + o["write_5m"] + o["write_1h"],
        "token_detail": {"orchestrator": {k: o[k] for k in o if k != "usd"}}, "rule_hashes": hashes, "outputs": [],
        "flags": None, "seeds_caught": None,
        "notes": "2.1.1 orchestrator (session): English, German, Spanish point and comma editions; "
                 "subagents in v2 steps 1-8 and translations steps 1-16 of run v211",
        "api_equivalent_usd": round(o["usd"], 2),
        "api_usd_split": {"agent_or_subagents": None, "orchestrator": round(o["usd"], 2)}}
with open(os.path.join(ROOT, "ledger", "v2.jsonl"), "a", encoding="utf-8") as f:
    f.write(json.dumps(line) + "\n")
print(line["wall_minutes"], line["tokens"], line["api_equivalent_usd"])
