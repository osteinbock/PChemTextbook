"""Ledger lines for finished agents: python -I led.py <role> <section> <minutes> [...]
Reads agent id and start from agents.txt; flag counts from work/chNN/NN-SS/flags/<role>.json."""
import collections, datetime as dt, json, os, subprocess, sys
ROOT = r"."
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["OPCHEM_SESSION"] = "[session id]"
rows = {}
for line in open(os.path.join(HERE, "agents.txt"), encoding="utf-8"):
    p = line.split()
    if len(p) == 4:
        rows[(p[0], p[1])] = (p[2], p[3])
end = (dt.datetime.now(dt.timezone(dt.timedelta(hours=-5)))).strftime("%Y-%m-%dT%H:%M:%S")
STEP = {"packet": 0, "registry": 0, "writer": 1, "editor": 4, "chapter": 3, "chapter-editor": 4}
args = sys.argv[1:]
for role, sec, mins in zip(args[::3], args[1::3], args[2::3]):
    aid, start = rows[(role, sec)]
    t0 = dt.datetime.fromisoformat(start)
    end = (t0 + dt.timedelta(minutes=float(mins) + 0.5)).strftime("%Y-%m-%dT%H:%M:%S")
    ch, ss = (int(x) for x in sec.split("."))
    wk = os.path.join(ROOT, "work", "ch%02d" % ch, "%02d-%02d" % (ch, ss))
    flags, outputs, notes = None, [], "section " + sec
    if role in ("science", "numbers", "style", "pedagogy", "build"):
        f = os.path.join(wk, "flags", role + ".json")
        d = json.load(open(f, encoding="utf-8"))
        flags = json.dumps(dict(collections.Counter(x["severity"] for x in d["flags"])))
        outputs = [os.path.relpath(f, ROOT)]
    cmd = [sys.executable, "-I", os.path.join(ROOT, "pilot", "ledger_line.py"), "--run", "sprint-part1",
           "--ledger", "sprint", "--step", str(STEP.get(role, 3)), "--role", role, "--start", start,
           "--end", end, "--agent", "agent-" + aid, "--notes", notes, "--outputs"] + outputs
    if flags:
        cmd += ["--flags", flags]
    out = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT).stdout
    d = json.loads(out.strip().splitlines()[-1])
    print(role, sec, d["wall_minutes"], "min", d["api_equivalent_usd"], "USD", flags or "")
