"""Project-wide totals for the paper: runs, agent minutes, active and idle wall clock, tokens, API-equivalent cost.

python -I tools/project_totals.py [--until 2026-11-26T00:30] [--gap 15]
Reads every Claude Code transcript of the project (both project folders: Documents\\OpenPChemTextbook2026 and,
before 2026-11-11, <earlier-project-folder>), main sessions and their subagents, and counts each request once
(by request id). Window: 2026-11-10T00:00 ET to --until (default: the end of 2.1.1, before the Chinese and Indonesian
pilots). A run is a transcript with at least one request in the window. Agent minutes: first to last request of each
subagent transcript. Active wall clock: the union of request times, where a gap longer than --gap minutes between
consecutive requests (over all transcripts) counts as idle. Cost at claude-opus-5-5 list prices for every request
(the few Sonnet and Haiku requests are therefore overstated). Written 2026-11-26.
"""
import argparse
import datetime as dt
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import token_usage as tu  # noqa: E402

ROOT = os.path.expanduser("~/.claude/projects")
DIRS = ["<claude-project>", "<claude-project>"]

ap = argparse.ArgumentParser()
ap.add_argument("--since", default="2026-11-10T00:00")
ap.add_argument("--until", default="2026-11-26T00:30")
ap.add_argument("--gap", type=float, default=15.0)
a = ap.parse_args()
since, until = tu.parse_local(a.since), tu.parse_local(a.until)

seen = set()
times = []
reqs = []
runs = {"main": 0, "subagent": 0}
agent_minutes = 0.0
models = {}
for d in DIRS:
    for path in sorted(glob.glob(os.path.join(ROOT, d, "*.jsonl")) + glob.glob(os.path.join(ROOT, d, "*", "subagents", "*.jsonl"))):
        kind = "subagent" if os.sep + "subagents" + os.sep in path else "main"
        mine = []
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    j = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if j.get("type") != "assistant":
                    continue
                m = j.get("message", {})
                u, ts = m.get("usage"), j.get("timestamp")
                if not u or not ts:
                    continue
                t = dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))
                if not (since <= t < until):
                    continue
                key = j.get("requestId") or m.get("id")
                if key in seen:
                    continue
                seen.add(key)
                mine.append(t)
                reqs.append((m.get("model"), u))
                models[m.get("model")] = models.get(m.get("model"), 0) + 1
        if mine:
            runs[kind] += 1
            times += mine
            if kind == "subagent":
                agent_minutes += (max(mine) - min(mine)).total_seconds() / 60

times.sort()
active = 0.0
for t0, t1 in zip(times, times[1:]):
    g = (t1 - t0).total_seconds() / 60
    if g <= a.gap:
        active += g
span = (times[-1] - times[0]).total_seconds() / 3600
s = tu.total(reqs)
tok = s["input"] + s["output"] + s["cache_read"] + s["write_5m"] + s["write_1h"]
print("window: %s to %s ET (first request %s, last %s)" % (a.since, a.until, times[0].astimezone(tu.EST).strftime("%m-%d %H:%M"),
                                                           times[-1].astimezone(tu.EST).strftime("%m-%d %H:%M")))
print("runs: %d (%d main sessions, %d subagents)" % (runs["main"] + runs["subagent"], runs["main"], runs["subagent"]))
print("requests: %d; models: %s" % (s["requests"], models))
print("agent minutes (subagents): %.0f (%.1f h)" % (agent_minutes, agent_minutes / 60))
print("wall clock first-to-last: %.1f h; active (gaps <= %g min): %.1f h; idle: %.1f h" % (span, a.gap, active / 60, span - active / 60))
print("tokens: %.3f billion (input %.1f M, output %.1f M, cache read %.3f B, cache write %.1f M)" % (
    tok / 1e9, s["input"] / 1e6, s["output"] / 1e6, s["cache_read"] / 1e9, (s["write_5m"] + s["write_1h"]) / 1e6))
print("API-equivalent cost at Opus list prices: $%.0f" % s["usd"])
