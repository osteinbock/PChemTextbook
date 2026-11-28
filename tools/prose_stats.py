"""Rough prose statistics for a section (spec/voice_textbook.md section 6): sentence lengths, short
paragraph openers, colons per 1,000 words. Usage: python -X utf8 -I tools/prose_stats.py <section.tex>"""
import re
import sys

t = open(sys.argv[1], encoding="utf-8").read()
t = re.sub(r"(?m)(?<!\\)%.*$", "", t)  # a comment starts at an unescaped %, not at \% (fixed 2026-11-12)
t = re.sub(r"\\begin\{(equation|align\*?|figure)\}.*?\\end\{\1\}", " EQ ", t, flags=re.S)
t = re.sub(r"\\\[.*?\\\]", " EQ ", t, flags=re.S)
t = re.sub(r"\$[^$]*\$", "X", t)
t = re.sub(r"\\SI\{[^}]*\}\{[^}]*\}", "N", t)
t = re.sub(r"\\(section|subsection|label|keyidea|step)\{[^}]*\}", "\n\n", t)
t = re.sub(r"\\(begin|end)\{[^}]*\}(\{[^}]*\})?", "\n\n", t)
t = re.sub(r"\\[a-zA-Z]+\*?(\{[^}]*\})?", lambda m: m.group(1)[1:-1] if m.group(1) else "", t)
t = t.replace("~", " ")
paras = [p.strip() for p in re.split(r"\n\s*\n", t) if len(p.split()) > 8]
sents, openers, short_open, colons, short_pairs = [], 0, [], 0, 0
for p in paras:
    ss = [s.strip() for s in re.split(r"(?<=[.?!])\s+(?=[A-Z])", " ".join(p.split())) if s.strip()]
    sents += ss
    colons += p.count(":")
    openers += 1
    if len(ss[0].split()) < 10:
        short_open.append(ss[0])
    short_pairs += sum(1 for a, b in zip(ss, ss[1:]) if len(a.split()) < 10 and len(b.split()) < 10)
words = sum(len(s.split()) for s in sents)
lens = sorted(len(s.split()) for s in sents)
print(f"words {words}, sentences {len(sents)}, median {lens[len(lens)//2]}, "
      f"short (<10 words) {sum(1 for x in lens if x < 10)} = {1000*sum(1 for x in lens if x < 10)/words:.1f} per 1k")
print(f"paragraphs {openers}, short openers {len(short_open)}, colons {colons} = {1000*colons/words:.1f} per 1k, short pairs {short_pairs}")
for s in short_open:
    print("  opener:", s)
