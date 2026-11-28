"""Three-way merge of a sandbox's registry edits into book/registry (version 2 orchestrator tool, 2026-11-22).

python -I tools/v2_registry_merge.py <sandbox> [--apply] [--base=<commit>]   (default base: v1.0; give the
commit the sandbox was copied at when book/registry had changed before)

base = book/registry/<file> at tag v1.0; theirs = <sandbox>/registry/<file>; ours = book/registry/<file> now.
Every leaf path where theirs differs from base is applied to ours if ours still equals base there (or already equals
theirs). A path that ours changed differently is a CONFLICT: reported, never overwritten. Lists of dicts with a
"file" key (images.json) are merged by that key; other lists are leaves. Writes with tools/registry_json.py (the house layout;
checked: a load/dump round trip of the v1 file is byte-identical, else it stops).
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from registry_json import _fmt, dump  # noqa: E402  (the house layout)
MISSING = object()


def keyed(x):
    if isinstance(x, list) and x and all(isinstance(e, dict) and "file" in e for e in x):
        return {"\0" + e["file"]: e for e in x}, True
    return x, False


def diff(base, theirs, path=()):
    """Yield (path, base_value, theirs_value) for leaves that differ."""
    b, bk = keyed(base)
    t, tk = keyed(theirs)
    if isinstance(b, dict) and isinstance(t, dict):
        for k in set(b) | set(t):
            yield from diff(b.get(k, MISSING), t.get(k, MISSING), path + (k,))
    elif b != t:
        yield path, base, theirs


def get(obj, path):
    for k in path:
        o, _ = keyed(obj)
        if not isinstance(o, dict) or k not in o:
            return MISSING
        obj = o[k]
    return obj


def put(obj, path, value):
    parent = get(obj, path[:-1]) if len(path) > 1 else obj
    k = path[-1]
    if isinstance(parent, list):  # keyed list
        idx = [i for i, e in enumerate(parent) if "\0" + e["file"] == k]
        if value is MISSING:
            for i in reversed(idx):
                parent.pop(i)
        elif idx:
            parent[idx[0]] = value
        else:
            parent.append(value)
    elif value is MISSING:
        parent.pop(k, None)
    else:
        parent[k] = value


def ensure_parents(obj, path):
    cur = obj
    for k in path[:-1]:
        o, is_list = keyed(cur)
        if k not in o:
            cur[k] = {}
        cur = get(cur, (k,))


sand = sys.argv[1]
apply = "--apply" in sys.argv
REV = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--base=")), "v1.0")  # the registry the sandbox was copied from
for name in ("data.json", "images.json"):
    rel = "book/registry/" + name
    base_txt = subprocess.run(["git", "show", REV + ":" + rel], cwd=ROOT, capture_output=True, text=True,
                              encoding="utf-8").stdout
    base = json.loads(base_txt)
    writers = [lambda d: _fmt(d, 0) + "\n", lambda d: json.dumps(d, indent=2, ensure_ascii=False) + "\n",
               lambda d: json.dumps(d, indent=2, ensure_ascii=True) + "\n", lambda d: json.dumps(d, indent=1, ensure_ascii=False) + "\n"]
    fmt = next((w for w in writers if w(base) == base_txt.replace("\r\n", "\n")), None)
    if fmt is None:
        sys.exit("STOP: %s round-trips with no known writer; adjust the writer first" % name)
    theirs = json.load(open(os.path.join(ROOT, sand, "registry", name), encoding="utf-8"))
    ours_p = os.path.join(ROOT, rel)
    ours = json.load(open(ours_p, encoding="utf-8"))
    applied, same, conflicts = [], 0, []
    for path, bv, tv in diff(base, theirs):
        ov = get(ours, path)
        show = "/".join(p.lstrip("\0") for p in path)
        if ov == tv:
            same += 1
        elif ov == bv or (ov is MISSING and bv is MISSING):
            ensure_parents(ours, path)
            put(ours, path, tv)
            applied.append(show)
        else:
            conflicts.append(show)
    print("%s: %d applied, %d already in book, %d CONFLICTS" % (name, len(applied), same, len(conflicts)))
    for s in applied:
        print("  + " + s)
    for s in conflicts:
        print("  ! CONFLICT " + s)
    if apply and applied and not conflicts:
        with open(ours_p, "w", encoding="utf-8", newline="\n") as f:
            f.write(fmt(ours))
    elif apply and conflicts:
        print("  not written: resolve conflicts first")
