"""Ledger lines and summary for the Chinese and Indonesian pilots (2026-11-26).

python -I translations/pilots/ledger_pilots.py agents      # one ledger/translations.jsonl line per agent
python -I translations/pilots/ledger_pilots.py orch <end>  # the orchestrator's own line (run zh-id-pilots)
python -I translations/pilots/ledger_pilots.py summary     # writes translations/pilots/summary.md

Agents come from translations/pilots/agents.txt (name role id start model). Start and end are the first and last
timestamps of each subagent transcript (US Eastern, EST); tokens and API-equivalent cost from pilot/ledger_line.py
--agent. Runs: zh-pilot for ZH-*, id-pilot for ID-*.
"""
import datetime as dt
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SESSION = (r"<claude-transcripts>"
           r"\[session id]")
os.environ["OPCHEM_SESSION"] = SESSION
EST = dt.timezone(dt.timedelta(hours=-5))
LEDGER = os.path.join(ROOT, "ledger", "translations.jsonl")
ORCH_START = "2026-11-26T09:04:00"


def agents():
    out = []
    for line in open(os.path.join(ROOT, "translations", "pilots", "agents.txt"), encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        name, role, aid = line.split()[:3]
        stamps = []
        for l in open(os.path.join(SESSION, "subagents", "agent-%s.jsonl" % aid), encoding="utf-8"):
            try:
                t = json.loads(l).get("timestamp")
            except json.JSONDecodeError:
                continue
            if t:
                stamps.append(dt.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(EST))
        out.append(dict(name=name, role=role, id=aid, start=min(stamps), end=max(stamps),
                        run="zh-pilot" if name.startswith("ZH") else "id-pilot"))
    return sorted(out, key=lambda a: a["start"])


def write_agents():
    steps = {}
    for a in agents():
        steps[a["run"]] = steps.get(a["run"], 0) + 1
        cmd = [sys.executable, "-I", os.path.join(ROOT, "pilot", "ledger_line.py"), "--run", a["run"],
               "--ledger", "translations", "--step", str(steps[a["run"]]), "--role", a["role"],
               "--agent", "agent-" + a["id"], "--start", a["start"].strftime("%Y-%m-%dT%H:%M:%S"),
               "--end", (a["end"] + dt.timedelta(seconds=1)).strftime("%Y-%m-%dT%H:%M:%S"),
               "--notes", "%s (%s); agent-%s, started by the orchestrator (effort high)" % (a["name"], a["role"], a["id"])]
        r = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(a["name"], r.stdout.strip())


def write_orch(end):
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import token_usage as tu
    since, until = tu.parse_local(ORCH_START), tu.parse_local(end)
    o = tu.total(tu.requests(SESSION + ".jsonl", since, until))
    hashes = json.loads(subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "hash_rules.py")],
                                       capture_output=True, text=True, check=True).stdout)
    line = {"run": "zh-id-pilots", "step": 1, "role": "orchestrator", "model": "claude-opus-5-5",
            "start": ORCH_START, "end": end, "wall_minutes": round((until - since).total_seconds() / 60, 1),
            "tokens": o["input"] + o["output"] + o["cache_read"] + o["write_5m"] + o["write_1h"],
            "token_detail": {"orchestrator": {k: o[k] for k in o if k != "usd"}}, "rule_hashes": hashes,
            "outputs": [], "flags": None, "seeds_caught": None,
            "notes": "orchestrator of the Chinese and Indonesian pilots (session); agents in runs zh-pilot, id-pilot",
            "api_equivalent_usd": round(o["usd"], 2),
            "api_usd_split": {"agent_or_subagents": None, "orchestrator": round(o["usd"], 2)}}
    with open(LEDGER, "a", encoding="utf-8") as f:
        f.write(json.dumps(line) + "\n")
    print(line["wall_minutes"], line["tokens"], line["api_equivalent_usd"])


def summary():
    rows = [json.loads(l) for l in open(LEDGER, encoding="utf-8")]
    rows = [r for r in rows if r["run"] in ("zh-pilot", "id-pilot", "zh-id-pilots")]
    L = ["# Chinese and Indonesian pilots: time, agents and tokens", "",
         "Computed by `translations/pilots/ledger_pilots.py summary` from `ledger/translations.jsonl` (runs zh-pilot,",
         "id-pilot and the orchestrator's zh-id-pilots). Times US Eastern. API-equivalent cost at claude-opus-5-5 list",
         "prices; the work ran on a subscription. Agent minutes are the sum of each agent's first-to-last transcript time.", ""]
    for run, label in (("zh-pilot", "Chinese"), ("id-pilot", "Indonesian")):
        rs = [r for r in rows if r["run"] == run]
        L += ["## %s" % label, "", "| Step | Role | Start | End | Minutes | Tokens (M) | USD |",
              "| --: | --- | --- | --- | --: | --: | --: |"]
        for r in rs:
            L.append("| %d | %s | %s | %s | %.0f | %.1f | %.2f |" % (r["step"], r["role"], r["start"][11:16], r["end"][11:16],
                                                                    r["wall_minutes"], r["tokens"] / 1e6, r["api_equivalent_usd"]))
        L += ["| | **%d agents** | %s | %s | %.0f | %.1f | %.2f |" % (
            len(rs), min(r["start"] for r in rs)[11:16], max(r["end"] for r in rs)[11:16],
            sum(r["wall_minutes"] for r in rs), sum(r["tokens"] for r in rs) / 1e6,
            sum(r["api_equivalent_usd"] for r in rs)), ""]
    ag = [r for r in rows if r["run"] != "zh-id-pilots"]
    orch = [r for r in rows if r["run"] == "zh-id-pilots"]
    roles = {}
    for r in ag:
        k = r["role"].replace("-zh", "").replace("-id", "").replace("-10.4", "").replace("-front", "")
        d = roles.setdefault(k, [0, 0.0, 0, 0.0])
        d[0] += 1; d[1] += r["wall_minutes"]; d[2] += r["tokens"]; d[3] += r["api_equivalent_usd"]
    L += ["## By role (both languages)", "", "| Role | Agents | Agent minutes | Tokens (M) | USD |", "| --- | --: | --: | --: | --: |"]
    for k, d in roles.items():
        L.append("| %s | %d | %.0f | %.1f | %.2f |" % (k, d[0], d[1], d[2] / 1e6, d[3]))
    L += ["", "## Totals", ""]
    tot_usd = sum(r["api_equivalent_usd"] for r in ag) + sum(r["api_equivalent_usd"] for r in orch)
    L.append("- Agents: %d (%d Chinese, %d Indonesian), %.1f agent hours, %.0f M tokens, $%.2f." % (
        len(ag), sum(1 for r in ag if r["run"] == "zh-pilot"), sum(1 for r in ag if r["run"] == "id-pilot"),
        sum(r["wall_minutes"] for r in ag) / 60, sum(r["tokens"] for r in ag) / 1e6, sum(r["api_equivalent_usd"] for r in ag)))
    for r in orch:
        L.append("- Orchestrator: %s to %s, %.0f min wall clock, %.0f M tokens, $%.2f." % (
            r["start"][11:16], r["end"][11:16], r["wall_minutes"], r["tokens"] / 1e6, r["api_equivalent_usd"]))
    L.append("- Whole pilot pair: $%.2f API-equivalent." % tot_usd)
    open(os.path.join(ROOT, "translations", "pilots", "summary.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    {"agents": lambda: write_agents(), "orch": lambda: write_orch(sys.argv[2]), "summary": lambda: summary()}[sys.argv[1]]()
