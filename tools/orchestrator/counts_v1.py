"""Counts for version 1: python -X utf8 -I counts_v1.py"""
import collections
import glob
import json
import re

B = r"book"
secs = sorted(glob.glob(B + r"\src\ch[0-9][0-9]_[0-9][0-9].tex"))
fig_env = 0
fig_files = collections.Counter()
for f in secs:
    s = open(f, encoding="utf-8").read()
    fig_env += len(re.findall(r"\\begin\{figure\*?\}", s))
    for m in re.findall(r"\\(?:figimage\w*|includegraphics)(?:\[[^\]]*\])?\{([^}]*)\}", s):
        fig_files[m] += 1
third = [i["file"] for i in json.load(open(B + r"\registry\images.json", encoding="utf-8"))["images"]]
print("sections", len(secs))
print("figure environments", fig_env)
tp_used = [f for f in fig_files if "thirdparty" in f]
print("figure image refs", len(fig_files), "thirdparty refs", len(tp_used), tp_used)
print("images.json entries", len(third))
cmds = collections.Counter()
for f in glob.glob(B + r"\src\ch*_practice.tex"):
    s = open(f, encoding="utf-8").read()
    for m in re.findall(r"\\(practiceitem|challengeitem|challenge|practice)\b", s):
        cmds[m] += 1
print("exercise commands", dict(cmds))
