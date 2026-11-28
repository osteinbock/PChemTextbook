"""Assemble work/v2/reply_letter.md from the per-chapter letter files (version 2, 2026-11-22).

python -I work/v2/compile_letter.py
Every review item (work/v2/reviews/index.csv) gets exactly one entry: the editor's entry from work/v2/letter/*.md if
there is one (the last file wins only if the earlier one is the 2.1 sample, otherwise the first), else the triage
verdict and reason from work/v2/triage/*.md, marked "(from the triage)". Then "Changes not requested": every
changelog row whose IDs are only NEW-… or Dnn. Prints coverage counts.
"""
import csv
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
idx = list(csv.DictReader(open(os.path.join(HERE, "reviews", "index.csv"), encoding="utf-8")))
ids = [r["id"] for r in idx]
meta = {r["id"]: r for r in idx}


def norm(s):
    m = re.search(r"PC-\d+", s)
    if m:
        return m.group(0)
    m = re.search(r"OS\s*\[(\d{3})\]", s)
    if m:
        return "OS [%s]" % m.group(1)
    return None


entries = {}
for f in sorted(glob.glob(os.path.join(HERE, "letter", "*.md"))):
    name = os.path.basename(f)
    text = open(f, encoding="utf-8").read()
    # an entry starts with a bold ID at the start of a line or list item
    parts = re.split(r"\n(?=(?:[-*]\s+)?\*\*(?:PC-\d+|OS \[\d{3}\]))", "\n" + text)
    for p in parts:
        p = p.strip()
        m = re.match(r"(?:[-*]\s+)?\*\*((?:PC-\d+|OS \[\d{3}\]))", p)
        if not m:
            continue
        i = norm(m.group(1))
        if i not in meta:
            continue
        if i in entries and not entries[i][0].startswith("ch02_s1"):
            continue
        entries[i] = (name, re.sub(r"^(?:[-*]\s+)?", "", p))

triage = {}
for f in glob.glob(os.path.join(HERE, "triage", "*.md")):
    for line in open(f, encoding="utf-8"):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        i = norm(cells[0]) if cells else None
        if i and i in meta and i not in triage and len(cells) >= 5:
            v = next((c for c in cells[1:] if re.match(r"^\**(change|no change|discuss|same)", c.lower())), "")
            k = cells.index(v) if v in cells else 3
            triage[i] = (v.strip("* "), cells[k + 1] if k + 1 < len(cells) else "")

out = ["# Reply to the reviews of version 1", "",
       "Version 2 of the open physical chemistry textbook answers every item of the two reviews: the editor-in-chief's",
       "161 comments ([001]–[161]) and the 896 findings of the agentic GPT review (PC-001–PC-896). Each entry says",
       "what changed, or why nothing did. Changes made for no review item are listed at the end with their reason.", ""]
counts = {"letter": 0, "triage": 0, "none": 0}
for title, src in (("Comments of the editor-in-chief", "OS"), ("Findings of the GPT review", "GPT")):
    out += ["## " + title, ""]
    for i in ids:
        if meta[i]["source"] != src:
            continue
        if i in entries:
            out += [entries[i][1], ""]
            counts["letter"] += 1
        elif i in triage:
            v, reason = triage[i]
            out += ["**%s** — %s. %s (from the triage)" % (i, v.capitalize(), reason), ""]
            counts["triage"] += 1
        else:
            out += ["**%s** — NO ENTRY" % i, ""]
            counts["none"] += 1

out += ["## Changes not requested by either review", ""]
for f in sorted(glob.glob(os.path.join(HERE, "changelog", "*.md"))):
    for line in open(f, encoding="utf-8"):
        if line.startswith("|") and re.search(r"NEW-|\bD\d{1,2}\b", line) and not re.search(r"PC-\d+|OS \[\d{3}\]", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 3 and not set(cells[0]) <= set("-: "):
                out.append("- %s (%s): %s" % (cells[0], os.path.basename(f)[:-3], cells[2]))
open(os.path.join(HERE, "reply_letter.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("entries from letters: %(letter)d, from triage: %(triage)d, missing: %(none)d" % counts)
