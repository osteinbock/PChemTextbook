"""Apply checker flags whose quote is an exact, unique substring of its file (2.1.1, 2026-11-25).

Usage: python -I work/v211/apply_flags.py <flags.json> [ID ...]
Replaces quote by suggested_fix in each named flag's file (all flags if no ID is given); refuses a flag whose quote
does not occur exactly once. Prints each result and the changed line in context.
"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
flags = json.load(open(sys.argv[1], encoding="utf-8"))
flags = flags if isinstance(flags, list) else flags["flags"]
want = set(sys.argv[2:])
for f in flags:
    if want and f["id"] not in want:
        continue
    path = f["file"]
    raw = open(path, "rb").read().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    quote, fix = f["quote"].replace("\n", nl), f["suggested_fix"].replace("\n", nl)
    n = raw.count(quote)
    if n != 1:
        print(f"{f['id']}: NOT APPLIED, quote occurs {n} times in {path}")
        continue
    raw = raw.replace(quote, fix)
    open(path, "wb").write(raw.encode("utf-8"))
    i = raw.index(fix)
    print(f"{f['id']}: applied in {path}\n  ...{raw[max(0, i - 120):i + len(fix) + 120]!r}...")
