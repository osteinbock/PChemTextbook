"""Ledger backlog of version 2 and the cost summary for the paper (2026-11-22, release session).

python -I work/v2/ledger_backlog.py [--write]
Reads every subagent transcript of the version 2 orchestrator's session (OPCHEM_SESSION below), assigns
each agent to a stage by its top-level ancestor, and with --write appends one ledger/v2.jsonl line per
agent that has none yet (through pilot/ledger_line.py; the 22 lines up to the 2.1 sample loop exist).
Always writes work/v2/cost_summary.md: API-equivalent cost and wall time by stage, plus the orchestrator.
Times are US Eastern (EST, UTC-5). Start and end of an agent are the first and last timestamps of its
transcript.
"""
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys

SESSION = (r"<claude-transcripts>"
           r"\[session id]")
os.environ["OPCHEM_SESSION"] = SESSION
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import token_usage as tu  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
EST = dt.timezone(dt.timedelta(hours=-5))

# ledger lines that already exist (extract, triage, discuss, carnot-find, inventory, spec, 2.1 loop)
DONE = {"ae6a916583a14d33f", "a076fc93c1c3de2d1", "aaeb3e3e4c2653f02", "a316811913fca37f2",
        "a0ccbe2c49be78ed6", "a220a97e72597d0ef", "ab8b247eee8d84016", "a552c5ff79376d0a5",
        "a3583ed52acd332a5", "ac35111d420372aaf", "adbb19401b0a7cdfd", "ac20356b9eb1cc820",
        "ad64fb96c9775e776", "ae0152c1c163c009f", "a4a8f276c845c15e5", "a99a72ec98cb1bd98",
        "ac43bde916598be2d", "a556ac5cf79f79bb4", "a1b2ef88f8af67f8d", "a452d114cd2d0aec4",
        "af7a6f94b6acec80e", "ae8ea87c5c1dee3d2"}

# stage of each top-level agent, by description (step numbers continue those of the existing lines)
STAGES = [  # (step, stage name, regex on the top-level description)
    (1, "extraction", r"^Extract both reviews"),
    (2, "triage and decisions list", r"^Triage|^Compile discuss"),
    (3, "infrastructure and rule files", r"^Book-level infrastructure|^Regression inventory|^Apply approved rule"),
    (3, "sample loop (Section 2.1)", r"2\.1( |$)"),
    (4, "chapter leads with their checkers", r"^Lead |^ch\d\d \w+ check$"),
    (5, "images", r"Carnot|figure images|quantum-dot|approved images|opalescence"),
    (6, "book-wide pass", r"^Book-wide pass"),
    (7, "cross-chapter readers", r"^Cross-chapter reader"),
    (8, "fixes after readers and OS", r"^Fix cross-chapter|pre-production|line breaks|^Fig\. 13\.11|^Bragg|"
                                      r"notation rows|conceptual items"),
    (9, "release checks", r"Nature preprint|gap check"),
]


def role_of(desc):
    d = desc.lower()
    for k, r in (("science", "check-science"), ("numbers", "check-numbers"), ("style", "check-style"),
                 ("build check", "check-build"), ("build/accessibility", "check-build"),
                 ("lead ", "chapter-lead"), ("triage", "triage"), ("cross-chapter reader", "reader"),
                 ("cross-checks", "reader-helper")):
        if k in d:
            return r
    return re.sub(r"[^a-z0-9]+", "-", d).strip("-")[:40]


def local(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(EST)


agents = {}
for p in glob.glob(os.path.join(SESSION, "subagents", "agent-*.jsonl")):
    aid = os.path.basename(p)[6:-6]
    mp = p[:-6] + ".meta.json"
    meta = json.load(open(mp, encoding="utf-8")) if os.path.exists(mp) else {}
    ts = []
    for line in open(p, encoding="utf-8"):
        try:
            t = json.loads(line).get("timestamp")
        except json.JSONDecodeError:
            continue
        if t:
            ts.append(local(t))
    if not ts:
        continue
    agents[aid] = {"desc": meta.get("description", ""), "parent": meta.get("parentAgentId"),
                   "model": meta.get("model") or "claude-opus-5-5", "effort": meta.get("effort"),
                   "start": min(ts), "end": max(ts), "path": p}


def top(aid):
    while agents[aid]["parent"] in agents:
        aid = agents[aid]["parent"]
    return aid


for aid, a in agents.items():
    tdesc = agents[top(aid)]["desc"]
    a["step"], a["stage"] = next(((s, n) for s, n, rx in STAGES if re.search(rx, tdesc)), (9, "other"))
    t = tu.total(tu.requests(a["path"], a["start"] - dt.timedelta(seconds=1), a["end"] + dt.timedelta(seconds=1)))
    a["usd"], a["requests"] = t["usd"], t["requests"]

if "--list" in sys.argv:
    for aid, a in sorted(agents.items(), key=lambda kv: kv[1]["start"]):
        print(a["step"], a["stage"], aid, a["parent"], a["desc"], a["start"].strftime("%m-%d %H:%M"),
              round(a["usd"], 1), sep=" | ")
    sys.exit()

if "--write" in sys.argv:
    for aid, a in sorted(agents.items(), key=lambda kv: kv[1]["start"]):
        if aid in DONE:
            continue
        model = a["model"] if a["model"].startswith("claude-") else "claude-" + a["model"] + "-5-5"
        parent = a["parent"] if a["parent"] in agents else "orchestrator"
        notes = "%s; agent-%s, started by %s (effort %s)" % (a["desc"], aid, parent, a["effort"] or "default")
        cmd = [sys.executable, "-I", os.path.join(ROOT, "pilot", "ledger_line.py"), "--run", "v2", "--ledger", "v2",
               "--step", str(a["step"]), "--role", role_of(a["desc"]), "--model", model, "--agent", "agent-" + aid,
               "--start", a["start"].strftime("%Y-%m-%dT%H:%M:%S"),
               "--end", (a["end"] + dt.timedelta(seconds=1)).strftime("%Y-%m-%dT%H:%M:%S"), "--notes", notes]
        subprocess.run(cmd, check=True, capture_output=True, env=dict(os.environ))
    print("ledger lines written:", sum(1 for a in agents if a not in DONE))

# orchestrator's own requests, from its start to the handoff
o_since, o_until = tu.parse_local("2026-11-21T20:00:00"), tu.parse_local("2026-11-22T16:05:00")
orch = tu.total(tu.requests(SESSION + ".jsonl", o_since, o_until))

stages = {}
for a in agents.values():
    s = stages.setdefault((a["step"], a["stage"]), {"n": 0, "usd": 0.0, "agent_min": 0.0, "start": a["start"],
                                                      "end": a["end"]})
    s["n"] += 1
    s["usd"] += a["usd"]
    s["agent_min"] += (a["end"] - a["start"]).total_seconds() / 60
    s["start"], s["end"] = min(s["start"], a["start"]), max(s["end"], a["end"])

sub_usd = sum(a["usd"] for a in agents.values())
first = min(a["start"] for a in agents.values())
last = max(a["end"] for a in agents.values())
L = ["# Version 2: cost and time by stage", "",
     "Computed by `work/v2/ledger_backlog.py` on 2026-11-22 from the transcripts of the version 2 orchestrator's",
     "session and its %d subagent transcripts (children of chapter leads, triage agents and readers included)." % len(agents),
     "API-equivalent cost at claude-opus-5-5 list prices (`tools/token_usage.py`); the work ran on a subscription.",
     "The two non-Opus agents (the Sonnet extraction and one Haiku lookup) are priced at Opus rates too, which",
     "overstates them by at most a few dollars. Elapsed is first start to last end of the stage (agents overlap);",
     "agent hours is the sum over its agents. Not included: the German translation sessions and this release session.",
     "", "| Stage | Agents | API-equivalent cost (USD) | Elapsed (h) | Agent hours |", "| --- | --: | --: | --: | --: |"]
for (step, name), s in sorted(stages.items(), key=lambda kv: kv[1]["start"]):
    L.append("| %s | %d | %.0f | %.1f | %.1f |" % (name, s["n"], s["usd"],
                                                   (s["end"] - s["start"]).total_seconds() / 3600, s["agent_min"] / 60))
L.append("| all subagents | %d | %.0f | %.1f | %.1f |" % (len(agents), sub_usd, (last - first).total_seconds() / 3600,
                                                          sum(s["agent_min"] for s in stages.values()) / 60))
L.append("| orchestrator (%d requests) | 1 | %.0f | %.1f | |" % (orch["requests"], orch["usd"],
                                                                (o_until - o_since).total_seconds() / 3600))
L.append("| **version 2 total** | | **%.0f** | | |" % (sub_usd + orch["usd"]))
L += ["", "Agents from %s to %s ET. Builds, audits and merges ran in the orchestrator itself." % (
    first.strftime("%Y-%m-%d %H:%M"), last.strftime("%Y-%m-%d %H:%M"))]
out = os.path.join(ROOT, "work", "v2", "cost_summary.md")
open(out, "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
print("\n".join(L))
