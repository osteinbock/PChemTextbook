"""Chapter-editor brief for Part IV from the Chapter 24 brief as template:
python -X utf8 -I mkcheditor4.py 21 decisions.txt   -> work/prompts/part4_checks/ch21_editor.md"""
import json
import re
import sys

R = r"."
ch = int(sys.argv[1])
dec = open(sys.argv[2], encoding="utf-8").read().strip()
t = open(R + r"\work\prompts\part4_checks\ch24_editor.md", encoding="utf-8").read()
plan = json.load(open(R + r"\work\ch%d\chapter_plan.json" % ch, encoding="utf-8"))
n = len(plan["sections"])
head, rest = t.split("Decisions to apply:\n", 1)
tail = rest[rest.index("- Forward pointers"):]
if ch != 24:
    tail = tail.replace("(Part V follows)", "(the later Part IV chapters are merged; cite them only where needed)")
head = head.replace('Chapter 24 "Magnetic resonance"', 'Chapter %d "%s"' % (ch, plan["title"]))
head = head.replace("(Part IV Spectroscopy, its last chapter)", "(Part IV Spectroscopy)")
head = head.replace("The editors of Chapters 21–23 work elsewhere now", "The editors of the other Part IV chapters work elsewhere now")
s = head + "Decisions to apply:\n" + dec + "\n" + tail
s = s.replace("24-0{1,2,3}", "%d-0{%s}" % (ch, ",".join(str(i + 1) for i in range(n))))
s = s.replace("ch24", "ch%d" % ch).replace("k24", "k%d" % ch).replace("Chapter 24", "Chapter %d" % ch)
open(R + r"\work\prompts\part4_checks\ch%d_editor.md" % ch, "w", encoding="utf-8", newline="\n").write(s)
print(ch, len(s), s.count("ch24"), s.count("k24"))
