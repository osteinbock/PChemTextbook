"""Active minutes of a subagent: first-to-last transcript time minus breaks.
python -I dur.py <agentid> ...
"""
import datetime as dt
import json
import os
import sys

D = r"<claude-transcripts>\[session id]\subagents"
UTC = dt.timezone.utc
# breaks (UTC): morning 09:25-10:13 ET, evening 18:40-21:49 ET on 2026-11-13
GAPS = [(dt.datetime(2026, 11, 13, 14, 25, tzinfo=UTC), dt.datetime(2026, 11, 13, 15, 13, tzinfo=UTC)),
        (dt.datetime(2026, 11, 13, 23, 40, tzinfo=UTC), dt.datetime(2026, 11, 14, 2, 49, tzinfo=UTC))]


def p(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


for a in sys.argv[1:]:
    ts = []
    for line in open(os.path.join(D, "agent-%s.jsonl" % a), encoding="utf-8"):
        d = json.loads(line)
        if "timestamp" in d:
            ts.append(d["timestamp"])
    t0, t1 = p(ts[0]), p(ts[-1])
    sec = (t1 - t0).total_seconds()
    for g0, g1 in GAPS:
        lo, hi = max(t0, g0), min(t1, g1)
        if hi > lo:
            sec -= (hi - lo).total_seconds()
    print(a, round(sec / 60, 1))
