"""Indonesian constants page (translations/id/<build>/gen/frontmatter_constants.tex), without editing the
English script. ID-P, 2026-11-26: the constants part of translations/es/backmatter/make_back_es.py.

Usage: python -I frontmatter/make_front_id.py      (run from translations/id; build_id.ps1 -Pilot and
-Book do; <build> is build_comma/ or build_point/, strings_id.BUILD_DIR)

book/compute/make_constants.py runs unchanged, in this process, with open() redirected: what it would
write into book/src/ goes to <build>/gen/en/ (book/ is never written; any other write into book/
stops the run). Its English output is put into Indonesian with frontmatter/strings_front.py. While a
string has no Indonesian (None), no page is written (an older one is removed) and the build uses the
English page, listed as a fallback; the run lists what is missing and exits 0. A translated string
whose digits differ from the English stops the run (exit 1). The decimal in the example sentence
($...=1.381$) becomes \\num{1.381}, so the build's marker applies; the table's S columns follow
siunitx.
"""
import builtins
import contextlib
import io
import os
import re
import runpy
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # translations/id
ROOT = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(ROOT, "book")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "frontmatter"))
sys.path.insert(0, os.path.join(BOOK, "compute"))
import strings_id as S  # noqa: E402
import strings_front as F  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
GEN = os.path.join(HERE, S.BUILD_DIR, "gen")
EN = os.path.join(GEN, "en")
os.makedirs(EN, exist_ok=True)
MISSING, ERRORS = [], []
_open = builtins.open


class _Out(io.StringIO):
    def reconfigure(self, **k):      # the English scripts set stdout to UTF-8
        pass


def run_english(script):
    """Run book/compute/<script> in this process; a write to book/src/<f> goes to <build>/gen/en/<f>."""
    def opener(file, mode="r", *a, **k):
        p = os.path.abspath(file) if isinstance(file, str) else file
        if isinstance(p, str) and any(c in mode for c in "wax+"):
            if p.startswith(os.path.join(BOOK, "src") + os.sep):
                p = os.path.join(EN, os.path.basename(p))
            elif os.path.normcase(p).startswith(os.path.normcase(BOOK)):
                raise SystemExit("make_front_id: %s would write into book/: %s" % (script, p))
        return _open(p, mode, *a, **k)
    old = sys.argv
    sys.argv = [os.path.join(BOOK, "compute", script)]
    out = _Out()
    try:
        with contextlib.redirect_stdout(out):
            try:
                runpy.run_path(sys.argv[0], init_globals={"open": opener}, run_name="__main__")
            except SystemExit as e:
                if e.code not in (None, 0):
                    raise SystemExit("make_front_id: %s stopped: %s\n%s" % (script, e.code, out.getvalue()))
    finally:
        sys.argv = old


DIGITS = re.compile(r"\d+")


def same_digits(en, idn, where):
    if sorted(DIGITS.findall(en)) != sorted(DIGITS.findall(idn)):
        ERRORS.append("%s: digits differ from the English: %r -> %r" % (where, en[:80], idn[:80]))


def constants():
    run_english("make_constants.py")
    t = _open(os.path.join(EN, "frontmatter_constants.tex"), encoding="utf-8").read()
    out = []
    for line in t.splitlines():
        if line.startswith("%"):
            out.append("% Indonesian: translations/id/frontmatter/make_front_id.py from book/compute/make_constants.py.")
            continue
        new = line
        for en, idn in F.CONSTANTS_PHRASES:
            if en in new:
                if not idn:
                    MISSING.append("phrase: " + en)
                    continue
                same_digits(en, idn, "constants phrase")
                new = new.replace(en, idn)
        # a table row: the name before the first & ; "exact" in the uncertainty column
        if " & " in new and new.endswith("\\\\") and "\\toprule" not in new:
            cells = new[:-2].split(" & ")
            name = cells[0]
            if name in F.CONSTANT_NAMES:
                if F.CONSTANT_NAMES[name]:
                    same_digits(name, F.CONSTANT_NAMES[name], "constant name")
                    cells[0] = F.CONSTANT_NAMES[name]
                else:
                    MISSING.append("constant name: " + name)
            elif name not in F.CONSTANT_NAMES.values() and name not in F.CONSTANTS_HEADS:
                if not any(name == en.split(" & ")[0] for en, _ in F.CONSTANTS_PHRASES):
                    ERRORS.append("constants row not in strings_front.CONSTANT_NAMES: %r" % name)
            if "exact" in cells:
                if F.CONSTANTS_EXACT:
                    cells = [F.CONSTANTS_EXACT if c == "exact" else c for c in cells]
                else:
                    MISSING.append("CONSTANTS_EXACT")
            new = " & ".join(cells) + "\\\\"
        # the decimal in the example sentence: $...=1.381$ -> \num, so the comma build gets the comma
        new = re.sub(r"=(\d+\.\d+)\$", r"=\\num{\1}$", new)
        out.append(new)
    return "\n".join(out) + "\n"


text = constants()
target = os.path.join(GEN, "frontmatter_constants.tex")
for e in ERRORS:
    print("ERROR " + e)
if ERRORS:
    sys.exit(1)
if MISSING:
    if os.path.exists(target):
        os.remove(target)
    seen = sorted(set(MISSING))
    print("make_front_id: constants page not written, %d strings without Indonesian "
          "(frontmatter/strings_front.py); the English page is used (fallback). First: %s"
          % (len(seen), "; ".join(seen[:3])))
    sys.exit(0)
with _open(target, "w", encoding="utf-8", newline="\n") as f:
    f.write(text)
print("make_front_id: wrote %s" % os.path.relpath(target, HERE))
