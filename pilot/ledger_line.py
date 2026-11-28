"""Append one step of the pilot run to ledger/pilot.jsonl (fields: ledger/README.md).

Usage (times US Eastern, ISO without zone):
  python -I pilot/ledger_line.py --step 1 --role writer --start 2026-11-11T17:58 --end ... \
      [--agent agent-xxxx] [--outputs a b c] [--flags '{"error": 2}'] [--notes "..."]
Runs tools/token_usage.py for the window and tools/hash_rules.py. With --agent, tokens and cost
are those of that one subagent transcript (for parallel checkers); otherwise the whole window
(orchestrator plus subagents). Prints the line it wrote.
"""
import argparse
import datetime as dt
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import token_usage as tu  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--step", type=int, required=True)
ap.add_argument("--role", required=True)
ap.add_argument("--start", required=True)
ap.add_argument("--end", required=True)
ap.add_argument("--agent", default=None)
ap.add_argument("--model", default="claude-opus-5-5")
ap.add_argument("--outputs", nargs="*", default=[])
ap.add_argument("--flags", default=None)
ap.add_argument("--notes", default="")
ap.add_argument("--run", default="pilot-2.2")
ap.add_argument("--ledger", default="pilot")
a = ap.parse_args()

since, until = tu.parse_local(a.start), tu.parse_local(a.end)
if a.agent:
    reqs = tu.requests(os.path.join(tu.SESSION, "subagents", a.agent + ".jsonl"), since, until)
    t = tu.total(reqs)
    orch = None
else:
    main = tu.requests(tu.SESSION + ".jsonl", since, until)
    sub = []
    for p in glob.glob(os.path.join(tu.SESSION, "subagents", "agent-*.jsonl")):
        sub += tu.requests(p, since, until)
    t = tu.total(sub) if sub else tu.total([])
    orch = tu.total(main)
hashes = json.loads(subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "hash_rules.py")],
                                   capture_output=True, text=True, check=True).stdout)


def tok(s):
    return s["input"] + s["output"] + s["cache_read"] + s["write_5m"] + s["write_1h"]


line = {
    "run": a.run, "step": a.step, "role": a.role, "model": a.model,
    "start": a.start, "end": a.end,
    "wall_minutes": round((until - since).total_seconds() / 60, 1),
    "tokens": tok(t) if (a.agent or a.role not in ("packet", "seeding", "build")) else tok(orch),
    "token_detail": {"agent" if a.agent else "subagents": {k: t[k] for k in t if k != "usd"},
                     **({"orchestrator": {k: orch[k] for k in orch if k != "usd"}} if orch else {})},
    "rule_hashes": hashes, "outputs": a.outputs,
    "flags": json.loads(a.flags) if a.flags else None, "seeds_caught": None,
    "notes": a.notes,
    "api_equivalent_usd": round(t["usd"] + (orch["usd"] if orch else 0), 2),
    "api_usd_split": {"agent_or_subagents": round(t["usd"], 2),
                      "orchestrator": round(orch["usd"], 2) if orch else None},
}
with open(os.path.join(ROOT, "ledger", a.ledger + ".jsonl"), "a", encoding="utf-8") as f:
    f.write(json.dumps(line) + "\n")
print(json.dumps({k: line[k] for k in ("step", "role", "wall_minutes", "tokens", "api_equivalent_usd",
                                        "api_usd_split")}))
