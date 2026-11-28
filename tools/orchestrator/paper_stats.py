"""Ledger and git statistics for the paper: python -X utf8 -I paper_stats.py"""
import collections
import json
import re
import subprocess

R = r"."


def chapter(d):
    m = re.search(r"section (\d+)\.", d.get("notes") or "")
    return int(m.group(1)) if m else None


def part(ch):
    if ch is None:
        return "other"
    if ch == 0 or 1 <= ch <= 9:
        return "0-I (Ch 0-9)"
    if 10 <= ch <= 12:
        return "II (Ch 10-12)"
    if 13 <= ch <= 20:
        return "III (Ch 13-20)"
    if 21 <= ch <= 24:
        return "IV (Ch 21-24)"
    if 25 <= ch <= 27:
        return "V (Ch 25-27)"
    return "other"


for led in ("pilot", "rehearsal", "sprint"):
    rows = [json.loads(l) for l in open(R + "\\ledger\\%s.jsonl" % led, encoding="utf-8")]
    tot = collections.defaultdict(lambda: [0, 0.0, 0, 0.0])
    for d in rows:
        p = part(chapter(d)) if led == "sprint" else led
        t = tot[p]
        t[0] += 1
        t[1] += d.get("wall_minutes") or 0
        t[2] += d.get("tokens") or 0
        t[3] += d.get("api_equivalent_usd") or 0
    starts = sorted(d["start"] for d in rows if d.get("start"))
    ends = sorted(d["end"] for d in rows if d.get("end"))
    print("==", led, len(rows), "runs;", starts[0] if starts else "", "->", ends[-1] if ends else "")
    for p, (n, m, tk, usd) in sorted(tot.items()):
        print("  %-16s runs %4d  agent-min %8.0f (%.1f h)  tokens %6.0f M  USD %8.0f" % (p, n, m, m / 60, tk / 1e6, usd))
    n = sum(v[0] for v in tot.values()); m = sum(v[1] for v in tot.values())
    tk = sum(v[2] for v in tot.values()); usd = sum(v[3] for v in tot.values())
    print("  %-16s runs %4d  agent-min %8.0f (%.1f h)  tokens %6.0f M  USD %8.0f" % ("ALL", n, m, m / 60, tk / 1e6, usd))
    if led == "sprint":
        roles = collections.Counter(d["role"] for d in rows)
        print("  roles", dict(roles.most_common()))

log = subprocess.run(["git", "log", "--reverse", "--format=%ad %s", "--date=iso"], cwd=R,
                     capture_output=True, text=True, encoding="utf-8").stdout.splitlines()
print("first commit:", log[0][:90])
print("commits:", len(log))
v1 = subprocess.run(["git", "log", "-1", "--format=%ad", "--date=iso", "v1.0"], cwd=R, capture_output=True, text=True).stdout
print("v1.0 tag commit:", v1.strip())
