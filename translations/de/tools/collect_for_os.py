"""Collect the "For OS" sections of every chapter's fluency_flags.md into one file (2026-11-24).

Usage: python -I translations/de/tools/collect_for_os.py  -> translations/de/checks/fluency_for_os.md
Flags listed there were not applied; the current German text stays unless OS decides otherwise.
"""
import glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKS = os.path.join(HERE, "..", "checks")
out = ["# German fluency pass: flags for OS (not applied; the current text stays unless OS decides)", ""]
n = 0
for f in sorted(glob.glob(os.path.join(CHECKS, "ch[0-9][0-9]", "fluency_flags.md"))):
    text = open(f, encoding="utf-8").read()
    m = re.search(r"^##+ *[Ff]or OS.*?$(.*?)(?=^## |\Z)", text, flags=re.S | re.M)
    if not m or not m.group(1).strip():
        continue
    ch = os.path.basename(os.path.dirname(f))
    body = m.group(1).strip()
    n += len(re.findall(r"^\s*\d+\.\s", body, flags=re.M)) or 1
    out += [f"## {ch}", "", body, ""]
open(os.path.join(CHECKS, "fluency_for_os.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("items about", n)
