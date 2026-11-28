import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = r"book\compute"
src = open(os.path.join(BOOK, "ch17", "ch17_02.py"), encoding="utf-8").read().splitlines()[:799]
old_path = "sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))"
old_fig = 'FIG = os.path.join(ROOT, "figures")'
assert old_path in src and old_fig in src
src = [f"sys.path.insert(0, {BOOK!r}); sys.path.insert(0, {HERE!r})" if s == old_path else s for s in src]
src = [f"FIG = {os.path.join(HERE, 'figs')!r}" if s == old_fig else s for s in src]
tail = open(os.path.join(HERE, "six_tail.py"), encoding="utf-8").read()
open(os.path.join(HERE, "six.py"), "w", encoding="utf-8").write("\n".join(src) + "\n" + tail)
print("assembled")
