"""Token use and API-equivalent cost of a stretch of work, from Claude Code session transcripts.

Usage:
  python -I tools/token_usage.py --since 2026-11-11T11:40 --until 2026-11-11T12:08 [--label "figure test"]
Times are US Eastern (EST, UTC-5, in November). Reads the main session transcript and every
subagent transcript of that session; each API request is counted once (the transcript logs one
line per content block, all carrying the same usage).

Rates: claude-opus-5-5 list prices per million tokens (claude-api skill, cached 2026-11-03):
input 4.00, output 20.00 (thinking is billed as output), cache read 0.20,
cache write 5.00 (5-minute, 1.25x input) and 8.00 (1-hour, 2x input).
On a Claude Max plan the session is covered by the subscription; the dollar figure is what the
same work would cost through the API.
"""
import argparse
import datetime as dt
import glob
import json
import os

def _session():
    """Transcript to read (path without .jsonl): $OPCHEM_SESSION if set (a full path, or a
    session id looked up under ~/.claude/projects), else the newest session of the project in
    Documents\\OpenPChemTextbook2026. Earlier runs: preparation [session id],
    pilot and rehearsal [session id] (both under
    <claude-project>, where the project lived until 2026-11-11)."""
    root = os.path.expanduser("~/.claude/projects")
    env = os.environ.get("OPCHEM_SESSION")
    if env:
        if os.path.exists(env + ".jsonl"):
            return env
        hits = glob.glob(os.path.join(root, "*", env + ".jsonl"))
        if hits:
            return hits[0][:-6]
        raise SystemExit("OPCHEM_SESSION not found: " + env)
    runs = glob.glob(os.path.join(root, "<claude-project>", "*.jsonl"))
    if not runs:
        raise SystemExit("no session transcript found; set OPCHEM_SESSION")
    return max(runs, key=os.path.getmtime)[:-6]


SESSION = _session()
RATES = {"claude-opus-5-5": {"input": 4.00, "output": 20.00, "cache_read": 0.20,
                             "write_5m": 5.00, "write_1h": 8.00}}
EST = dt.timezone(dt.timedelta(hours=-5))


def parse_local(s):
    return dt.datetime.fromisoformat(s).replace(tzinfo=EST)


def requests(path, since, until):
    seen = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            if d.get("type") != "assistant":
                continue
            m = d.get("message", {})
            u = m.get("usage")
            ts = d.get("timestamp")
            if not u or not ts:
                continue
            t = dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))
            if not (since <= t < until):
                continue
            key = d.get("requestId") or m.get("id")
            seen[key] = (m.get("model"), u)
    return list(seen.values())


def total(reqs):
    s = {"requests": 0, "input": 0, "output": 0, "thinking": 0, "cache_read": 0,
         "write_5m": 0, "write_1h": 0, "usd": 0.0}
    for model, u in reqs:
        r = RATES.get(model, RATES["claude-opus-5-5"])
        cc = u.get("cache_creation") or {}
        w5 = cc.get("ephemeral_5m_input_tokens", 0)
        w1 = cc.get("ephemeral_1h_input_tokens", u.get("cache_creation_input_tokens", 0) - w5)
        parts = {"input": u.get("input_tokens", 0), "output": u.get("output_tokens", 0),
                 "cache_read": u.get("cache_read_input_tokens", 0), "write_5m": w5, "write_1h": w1}
        for k, v in parts.items():
            s[k] += v
            s["usd"] += v * r[k] / 1e6
        s["thinking"] += (u.get("output_tokens_details") or {}).get("thinking_tokens", 0)
        s["requests"] += 1
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", required=True)
    ap.add_argument("--until", required=True)
    ap.add_argument("--label", default="")
    a = ap.parse_args()
    since, until = parse_local(a.since), parse_local(a.until)
    main_reqs = requests(SESSION + ".jsonl", since, until)
    sub_reqs = []
    per_agent = {}
    for p in glob.glob(os.path.join(SESSION, "subagents", "agent-*.jsonl")):
        r = requests(p, since, until)
        sub_reqs += r
        if r:
            t = total(r)
            per_agent[os.path.basename(p)[:-6]] = {"requests": t["requests"],
                                                   "usd": round(t["usd"], 2)}
    out = {"label": a.label, "since": a.since, "until": a.until,
           "orchestrator": total(main_reqs), "subagents": total(sub_reqs),
           "per_agent": per_agent}
    out["all_usd"] = round(out["orchestrator"]["usd"] + out["subagents"]["usd"], 2)
    for k in ("orchestrator", "subagents"):
        out[k]["usd"] = round(out[k]["usd"], 2)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
