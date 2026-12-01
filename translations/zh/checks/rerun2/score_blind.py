"""Rerun 2, step 6: score the blind judges' answers against blind_key.md (main session)."""
import os, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
key = open(os.path.join(HERE, "blind_key.md"), encoding="utf-8").read()
runs = {}
for m in re.finditer(r"### Set (\w), judge (\w+)\n((?:- .*\n?)+)", key):
    runs[(m.group(1), m.group(2))] = {int(a): b for a, b in re.findall(r"- \[(\d+)\] (\w+)", m.group(3))}
tot = defaultdict(lambda: [0, 0, 0])   # kind -> [called T, n, sum of signed confidence]
per = {}
for (s, j), kinds in sorted(runs.items()):
    f = os.path.join(HERE, "blind_runs", f"{s}_{j}.result.txt")
    if not os.path.exists(f):
        continue
    ans = {int(a): (b, int(c)) for a, b, c in re.findall(r"^(\d+) \| ([OT]) \| (\d)", open(f, encoding="utf-8").read(), re.M)}
    for n, kind in kinds.items():
        v, c = ans[n]
        for k in (kind, f"{kind}@{j}"):
            tot[k][0] += v == "T"; tot[k][1] += 1; tot[k][2] += c if v == "T" else -c
print("kind | called translated | n | share | mean signed confidence (+5 = sure translated, -5 = sure original)")
for k in sorted(tot):
    t, n, sc = tot[k]
    print(f"{k} | {t} | {n} | {t/n:.0%} | {sc/n:+.1f}")

# per paragraph: mean signed confidence, old vs new
pp = defaultdict(list)
for (s, j), kinds in sorted(runs.items()):
    f = os.path.join(HERE, "blind_runs", f"{s}_{j}.result.txt")
    if not os.path.exists(f):
        continue
    ans = {int(a): (b, int(c)) for a, b, c in re.findall(r"^(\d+) \| ([OT]) \| (\d)", open(f, encoding="utf-8").read(), re.M)}
    full = re.search(rf"### Set {s}, judge {j}\n((?:- .*\n?)+)", key).group(1)
    for n, kind, ref in re.findall(r"- \[(\d+)\] (\w+) (\w+)", full):
        v, c = ans[int(n)]
        pp[(kind, ref)].append(c if v == "T" else -c)
print("\nparagraph | old (4 judges) | new (4 judges)")
for r in "123456":
    o, nw = pp[("old", r)], pp[("new", r)]
    print(f"P{r} | {sum(o)/len(o):+.1f} {o} | {sum(nw)/len(nw):+.1f} {nw}")
