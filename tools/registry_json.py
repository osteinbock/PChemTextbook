"""Write a registry file in the house layout: indent 2, each table row (a dict inside a list) on one line.

Usage as a module: from registry_json import dump; dump(data, path)
Usage as a script: python -I tools/registry_json.py merge <book registry> <sandbox registry> ...
  merges entries that exist only in the sandbox registries into the book registry (new species,
  new properties, new constants); an entry present in both with a different value is reported,
  never overwritten.
"""
import json
import sys


def _fmt(x, ind):
    pad, pad2 = "  " * ind, "  " * (ind + 1)
    if isinstance(x, dict):
        if not x:
            return "{}"
        items = [pad2 + json.dumps(k, ensure_ascii=False) + ": " + _fmt(v, ind + 1) for k, v in x.items()]
        return "{\n" + ",\n".join(items) + "\n" + pad + "}"
    if isinstance(x, list):
        if not x:
            return "[]"
        if all(not isinstance(v, (dict, list)) for v in x) and len(json.dumps(x)) < 90:
            return json.dumps(x, ensure_ascii=False)
        rows = [pad2 + (json.dumps(v, ensure_ascii=False) if isinstance(v, dict) else _fmt(v, ind + 1)) for v in x]
        return "[\n" + ",\n".join(rows) + "\n" + pad + "]"
    return json.dumps(x, ensure_ascii=False)


def dump(data, path):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(_fmt(data, 0) + "\n")


def merge(book, others):
    with open(book, encoding="utf-8") as f:
        base = json.load(f)
    added, conflicts = [], []

    def walk(a, b, where, depth):
        for k, v in b.items():
            if k not in a:
                a[k] = v
                added.append(where + k)
            elif depth < 2 and isinstance(v, dict) and isinstance(a[k], dict):
                walk(a[k], v, where + k + ".", depth + 1)
            elif a[k] != v and not k.startswith("_"):
                conflicts.append(where + k)
    for p in others:
        with open(p, encoding="utf-8") as f:
            walk(base, json.load(f), "", 0)
    dump(base, book)
    return added, conflicts


if __name__ == "__main__" and sys.argv[1] == "merge":
    added, conflicts = merge(sys.argv[2], sys.argv[3:])
    print("added:", ", ".join(added) or "none")
    print("differ (kept book value):", ", ".join(conflicts) or "none")
