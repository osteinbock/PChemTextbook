"""Print the SHA-256 of every rule file and role file, as JSON, for the ledger.

Usage: python -I tools/hash_rules.py
A run records this output so each result can be traced to the exact rules it was made under.
"""
import glob
import hashlib
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = ["CLAUDE.md"] + sorted(glob.glob("spec/*.md", root_dir=ROOT)) \
    + sorted(glob.glob("agents/*", root_dir=ROOT)) + sorted(glob.glob("outline/*.md", root_dir=ROOT))
out = {}
for rel in files:
    if rel.endswith("CHANGELOG.md"):
        continue
    with open(os.path.join(ROOT, rel), "rb") as f:
        out[rel.replace(os.sep, "/")] = hashlib.sha256(f.read()).hexdigest()[:16]
print(json.dumps(out, indent=1))
