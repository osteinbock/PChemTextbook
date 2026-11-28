"""Snapshot of the last complete English print aux, for the Indonesian builds (translations/id; copied from
the Spanish tools/aux_snapshot.py by ID-P, 2026-11-26).

Usage: python -I tools/aux_snapshot.py [--wait] [--quiet]

An Indonesian build prints references to other chapters with the English book's numbers, read
from an English aux. book/book_print.aux is rewritten during every pass of an English build, so it
is incomplete for minutes at a time. This tool keeps a copy, english_aux/book_print.aux (one for both markers),
and replaces it only with an aux that is complete:
  1. LaTeX has finished writing it: the file ends with the kernel's last line \\gdef \\@abspage@last{N};
  2. it has not changed for 60 s (no pass is writing it);
  3. it holds a label of every chapter (sec-ch00- ... sec-chNN- for each chapter of book/src/book_body.tex);
  4. it has at least 98 % of the labels of the current snapshot (a short sandbox aux never replaces it).
Otherwise the snapshot stays as it is. book/ is only read. tools/make_wrappers.py calls this before
every build and reads the snapshot (plus any --aux files). --wait polls every 30 s until a complete
aux has been copied (for a first snapshot while an English build runs).
"""
import json
import os
import re
import shutil
import sys
import time

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # translations/id
BOOK = os.path.join(os.path.dirname(os.path.dirname(HERE)), "book")
SRC = os.path.join(BOOK, "book_print.aux")
DIR = os.path.join(HERE, "english_aux")
SNAP = os.path.join(DIR, "book_print.aux")
META = os.path.join(DIR, "snapshot.json")
QUIET = "--quiet" in sys.argv


def say(s):
    if not QUIET:
        print("aux_snapshot: " + s)


def labels(text):
    return re.findall(r"^\\newlabel\{([^}]+)\}", text, re.M)


def chapters():
    body = re.sub(r"(?<!\\)%.*", "", open(os.path.join(BOOK, "src", "book_body.tex"), encoding="utf-8").read())
    return sorted(int(c) for c in re.findall(r"\\input\{src/ch(\d\d)\}", body))


def try_refresh():
    """Copy book/book_print.aux if it is complete; return a short reason."""
    if not os.path.exists(SRC):
        return "no book/book_print.aux"
    age = time.time() - os.path.getmtime(SRC)
    if age < 60:
        return "book/book_print.aux changed %.0f s ago (an English build is writing it)" % age
    text = open(SRC, encoding="utf-8", errors="replace").read()
    if not re.search(r"\\gdef \\@abspage@last\{\d+\}\s*$", text):
        return "book/book_print.aux is not complete (no \\@abspage@last at its end)"
    labs = labels(text)
    have = {int(m) for m in re.findall(r"^\\newlabel\{sec-ch(\d\d)-", text, re.M)}
    missing = [c for c in chapters() if c not in have]
    if missing:
        return "book/book_print.aux lacks Chapters %s" % ", ".join(map(str, missing))
    old = json.load(open(META)) if os.path.exists(META) else None
    if old and os.path.exists(SNAP):
        if os.path.getmtime(SRC) <= old["source_mtime"]:
            return "snapshot is current (%d labels, %s)" % (old["labels"], old["source_time"])
        if len(labs) < 0.98 * old["labels"]:
            return "book/book_print.aux has %d labels, the snapshot %d: kept the snapshot" % (len(labs), old["labels"])
    os.makedirs(DIR, exist_ok=True)
    tmp = SNAP + ".tmp"
    shutil.copyfile(SRC, tmp)
    if open(tmp, encoding="utf-8", errors="replace").read() != text:
        os.remove(tmp)
        return "book/book_print.aux changed while copying"
    os.replace(tmp, SNAP)
    mt = os.path.getmtime(SRC)
    json.dump({"labels": len(labs), "source_mtime": mt,
               "source_time": time.strftime("%Y-%m-%d %H:%M", time.localtime(mt)),
               "copied": time.strftime("%Y-%m-%d %H:%M")}, open(META, "w"), indent=1)
    return "refreshed from book/book_print.aux (%d labels, written %s)" % (
        len(labs), time.strftime("%Y-%m-%d %H:%M", time.localtime(mt)))


if __name__ == "__main__":
    while True:
        reason = try_refresh()
        ok = os.path.exists(SNAP)
        if ok or "--wait" not in sys.argv:
            break
        say(reason + "; waiting")
        time.sleep(30)
    if os.path.exists(META):
        m = json.load(open(META))
        say("%s; using the snapshot of %s (%d labels)" % (reason, m["source_time"], m["labels"]))
    else:
        say(reason + "; no snapshot yet")
