"""Rerun 2: compare the protected markup of a Chinese source file before and after the rewrite.

Usage (from translations\\zh):
    python -I checks\\rerun2\\macro_diff.py src\\ch10_04.tex            # HEAD version vs working copy
    python -I checks\\rerun2\\macro_diff.py src\\ch10_04.tex --rev 203bcafe

Protected items: \\val, \\ref, \\eqref, \\label, \\SI/\\qty/\\SIrange (with arguments), \\term (with sort key),
inline math $...$, display environments (equation, align, ...), \\begin/\\end of every environment, \\includegraphics
and \\input. Reports items whose counts differ (a multiset diff), so order changes inside a paragraph are allowed.
Exit code 1 if anything differs.
"""
import re
import subprocess
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")


def brace_arg(s, i):
    """Return (argument, end index) for a {...} group starting at s[i] == '{'."""
    depth, j = 0, i
    while j < len(s):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i : j + 1], j + 1
        elif s[j] == "\\":
            j += 1
        j += 1
    return s[i:], len(s)


def strip_comments(s):
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in s.splitlines())


DISPLAY = r"(equation\*?|align\*?|gather\*?|multline\*?|eqnarray\*?)"


def items(src):
    s = strip_comments(src)
    out = Counter()
    for m in re.finditer(r"\\begin\{" + DISPLAY + r"\}(.*?)\\end\{\1\}", s, re.S):
        out["display:" + re.sub(r"\s+", " ", m.group(0)).strip()] += 1
    s2 = re.sub(r"\\begin\{" + DISPLAY + r"\}(.*?)\\end\{\1\}", " ", s, flags=re.S)
    for m in re.finditer(r"(?<!\\)\$(.+?)(?<!\\)\$", s2, re.S):
        out["math:" + re.sub(r"\s+", " ", m.group(1)).strip()] += 1
    for m in re.finditer(r"\\(val|ref|eqref|label|includegraphics|input|SI|qty|SIrange|num|term)\b", s):
        name, j = m.group(1), m.end()
        args = ""
        nargs = {"SI": 2, "qty": 2, "SIrange": 3}.get(name, 1)
        if j < len(s) and s[j] == "[":
            k = s.find("]", j)
            args += s[j : k + 1]
            j = k + 1
        if name == "term":
            # the Chinese term word is protected by the term base; keep it
            pass
        for _ in range(nargs):
            while j < len(s) and s[j] in " \t":
                j += 1
            if j < len(s) and s[j] == "{":
                a, j = brace_arg(s, j)
                args += a
        out[name + ":" + args] += 1
    for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", s):
        if not re.fullmatch(DISPLAY, m.group(2)):
            out["env:" + m.group(1) + "{" + m.group(2) + "}"] += 1
    return out


def main():
    path = sys.argv[1]
    rev = "HEAD"
    if "--rev" in sys.argv:
        rev = sys.argv[sys.argv.index("--rev") + 1]
    rel = "translations/zh/" + path.replace("\\", "/")
    old = subprocess.run(["git", "show", f"{rev}:{rel}"], capture_output=True, text=True, encoding="utf-8").stdout
    new = open(path, encoding="utf-8").read()
    a, b = items(old), items(new)
    lost, added = a - b, b - a
    if not lost and not added:
        print(f"{path}: protected items identical ({sum(a.values())} items)")
        return 0
    print(f"{path}: DIFFERENCES vs {rev}")
    for k, v in sorted(lost.items()):
        print(f"  only before ({v}x): {k[:160]}")
    for k, v in sorted(added.items()):
        print(f"  only after  ({v}x): {k[:160]}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
