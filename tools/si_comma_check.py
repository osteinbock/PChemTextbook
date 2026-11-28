"""Find computed values with a thousands comma that siunitx or plain math would misprint.

1. \\SI{\\val{key}} and \\num{\\val{key}} (also \\qty) where the key's stored value has a comma.
   siunitx reads the comma as a decimal point, so 8,048 eV prints as 8.048 eV (found in 13.4,
   2026-11-14). LaTeXML's siunitx cannot be told to ignore commas, so the fix is in the text:
   write \\val{key}~\\si{unit} for such keys. These hits fail the check (exit code 1).
2. \\val{key} in plain math ($...$, \\(...\\), \\[...\\], equation, align and the other display
   environments; not inside \\text, \\mbox or a siunitx argument) where the stored value has a
   thousands comma (2026-11-15). TeX sets a comma in math as punctuation, so 27,000 printed as
   "27, 000" in the PDF and split into two numbers in MathML. Since 2026-11-15 \\val prints such a
   value with an ordinary comma in math (opchem-print.sty, book_html.tex, opchemhtml.sty.ltxml), so
   these hits print right; they are listed for review and fail the check only with --math.

Usage: python -I tools/si_comma_check.py [--math] <tree> [<tree> ...]
       (a tree is book/, a sandbox, or a section's final/ folder: anything with src/ and compute/out/)
Prints file:line key value for every hit (plain-math hits marked "(math)"); exit code 1 if any
siunitx hit, or any hit at all with --math.
"""
import glob
import os
import re
import sys

SET = re.compile(r"\\opchemsetval\{([^}]*)\}\{([^}]*)\}")
USE = re.compile(r"\\(?:SI|num|qty)\{\\val\{([^}]*)\}")
THOUSANDS = re.compile(r"\d,\d{3}(?!\d)")
# display environments whose body is math (starred forms too)
MATHENV = ("equation", "align", "alignat", "gather", "multline", "flalign", "eqnarray", "math",
           "displaymath", "split", "aligned", "gathered", "cases")
# commands whose (last) brace argument is text inside math, or a siunitx argument
TEXTCMD = ("text", "mbox", "textrm", "textit", "textbf", "textsf", "texttt", "textup",
           "textnormal", "hbox", "intertext", "shortintertext", "label", "tag", "ref", "eqref")
SICMD = ("SI", "num", "qty", "si", "unit", "SIrange", "numrange", "ang")


def strip_comments(line):
    return re.sub(r"(?<!\\)%.*", "", line)


def math_vals(text):
    """Yield (line, key) for every \\val{key} set in math mode outside a text or siunitx argument.
    A small scanner: math switches ($, $$, \\( \\), \\[ \\], display environments) and a stack of
    brace groups, each marked as math, text or siunitx."""
    i, n, line = 0, len(text), 1
    # stack entries: (mode, kind) with mode in {"text", "math"}; kind "si" marks a siunitx group
    stack = [("text", None)]
    envs = []  # open math environments and inline-math markers, for the closing check
    pending = None  # mode and kind of the next brace group (after \text, \SI, ...)
    while i < n:
        c = text[i]
        if c == "\n":
            line += 1
            i += 1
            continue
        mode, kind = stack[-1]
        if c == "\\":
            m = re.match(r"\\([A-Za-z@]+\*?|.)", text[i:], flags=re.S)
            name = m.group(1)
            j = i + len(m.group(0))
            if name in ("(", "["):
                stack.append(("math", None))
                envs.append(name)
            elif name in (")", "]") and envs and envs[-1] == {")": "(", "]": "["}[name]:
                envs.pop()
                if len(stack) > 1:
                    stack.pop()
            elif name in ("begin", "end"):
                e = re.match(r"\s*\{([^}]*)\}", text[j:])
                if e:
                    env = e.group(1).rstrip("*")
                    j += len(e.group(0))
                    if env in MATHENV and name == "begin" and mode == "text":
                        stack.append(("math", None))
                        envs.append("env:" + env)
                    elif env in MATHENV and name == "end" and envs and envs[-1] == "env:" + env:
                        envs.pop()
                        if len(stack) > 1:
                            stack.pop()
            elif name == "val":
                k = re.match(r"\s*\{([^}]*)\}", text[j:])
                if k:
                    if mode == "math" and kind != "si":
                        yield line, k.group(1)
                    j += len(k.group(0))
            elif name.rstrip("*") in SICMD:
                pending = (mode, "si")
            elif name in TEXTCMD and mode == "math":
                pending = ("text", None)
            i = j
            continue
        if c == "{":
            stack.append(pending if pending else (mode, kind))
            pending = None
        elif c == "}":
            if len(stack) > 1:
                stack.pop()
            # \SI{value}{unit}: the second argument is a siunitx group too
            if kind == "si" and text[i + 1:i + 2] == "{":
                pending = (stack[-1][0], "si")
        elif c == "$":
            if text[i:i + 2] == "$$":
                i += 1
            if envs and envs[-1] == "$":
                envs.pop()
                if len(stack) > 1:
                    stack.pop()
            else:
                stack.append(("math", None))
                envs.append("$")
        elif not c.isspace() and c not in "[]":
            pending = None  # a pending argument is only the next brace group (options [..] allowed)
        i += 1


def main(argv):
    strict = "--math" in argv
    trees = [a for a in argv if a != "--math"]
    si_hits = math_hits = 0
    for tree in trees:
        vals = {}
        for f in glob.glob(os.path.join(tree, "compute", "out", "*.tex")):
            for k, v in SET.findall(open(f, encoding="utf-8").read()):
                vals[k] = v
        for f in sorted(glob.glob(os.path.join(tree, "src", "*.tex"))):
            lines = open(f, encoding="utf-8").read().split("\n")
            for n, line in enumerate(lines, 1):
                for k in USE.findall(line):
                    v = vals.get(k, "")
                    if "," in v:
                        si_hits += 1
                        print("%s:%d %s %s" % (os.path.relpath(f), n, k, v))
            text = "\n".join(strip_comments(x) for x in lines)
            for n, k in math_vals(text):
                v = vals.get(k, "")
                if THOUSANDS.search(v):
                    math_hits += 1
                    print("%s:%d %s %s (math)" % (os.path.relpath(f), n, k, v))
    print("%d hit(s) in siunitx, %d hit(s) in plain math" % (si_hits, math_hits))
    return 1 if si_hits or (strict and math_hits) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
