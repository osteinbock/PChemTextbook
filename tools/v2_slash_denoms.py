"""Find slash fractions whose denominator has more than one factor and propose the grouped form (D26).

Usage:
  python -I tools/v2_slash_denoms.py [TREE] [--chapters 5,13] [--display] [--md FILE] [--apply]

TREE is a book tree with src/ (default: book). D26 (OS, 2026-11-21; PC-377, PC-707, os_queue
item 13, book-wide pass 11, column K of work/v2/triage/book.md): a denominator of more than one
symbol is grouped, E_a/(RT), 1/(\\pi T_2), \\gamma B_0/(2\\pi), as ISO 80000-2 asks. Ungrouped, the
print reads ambiguously and LaTeXML's MathML reads every such fraction as (a/b)c, so screen readers
say it wrongly.

Each site is printed with file:line, the math it sits in (inline or display), the slash expression
and the proposed replacement, classified:
  group   the denominator is a product of two or more factors (R T, k_B T, 2 m, 2\\pi, h c, z F,
          \\pi T_2, ...): put it in parentheses
  check   a number over a number and symbols (1/2\\pi\\tau, 1/2x_e, 3/2 RT): either a quotient,
          1/(2\\pi\\tau), or a product, (1/2)mv^2; both readings are proposed; the editor decides
Slashes inside \\mathrm, \\text, \\SI, \\si, \\num, \\val and unit groups are units or text, not
fractions, and are skipped; so are derivatives (dp/dT, \\partial U/\\partial V) and denominators of
one factor (RT/p, h/\\lambda, x/2). A symbol with one argument in parentheses, p^*(T_1), counts as
one factor. Only inline math is listed by default;
--display adds display math (equation, align, \\[ \\], ...), where the same rule applies.

--apply rewrites the "group" sites in place (refuses book/; run it on a sandbox) and prints a count
per file. A checker reviews the result (D26).
"""
import argparse
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

TEXTLIKE = {r"\mathrm", r"\text", r"\textrm", r"\textit", r"\mbox", r"\SI", r"\si", r"\num", r"\qty",
            r"\val", r"\operatorname", r"\label", r"\ref", r"\unit", r"\textsf", r"\mathsf"}
# tokens that end a denominator
STOPS = set("+-=<>,;:&|!?") | {"\\\\", r"\,", r"\;", r"\ ", r"\quad", r"\qquad", r"\approx", r"\le",
                                r"\ge", r"\leq", r"\geq", r"\ll", r"\gg", r"\to", r"\rightarrow",
                                r"\propto", r"\sim", r"\simeq", r"\equiv", r"\neq", r"\pm", r"\mp",
                                r"\cdot", r"\times", r"\right", r"\bigr", r"\Bigr", r"\biggr", r"\big",
                                r"\rangle", r"\rvert", r"\rVert", r"\in", r"\ne", r"\ldots", r"\dots",
                                r"\cdots", r"\leftarrow", r"\Rightarrow", r"\rightleftharpoons",
                                r"\mathrel", r"\mid", r"\colon", r"\nobreak", r"\!", r"\:", r"\enspace",
                                r"\quad", "/", r"\%"}
CLOSERS = set(")]}") | {r"\}", r"\rangle"}
OPENERS = {"(": ")", "[": "]", r"\{": r"\}", r"\langle": r"\rangle", "|": "|"}
SCRIPT = {"_", "^", "'"}
ACCENT_CMDS = {r"\tilde", r"\hat", r"\bar", r"\vec", r"\vect", r"\dot", r"\ddot", r"\mathbf",
               r"\boldsymbol", r"\symbfit", r"\mathit", r"\widetilde", r"\widehat", r"\overline",
               r"\sqrt", r"\mathcal", r"\mathbb", r"\Delta"}
FUNCS = {r"\ln", r"\log", r"\exp", r"\sin", r"\cos", r"\tan", r"\sinh", r"\cosh", r"\tanh"}


def tokenize(s):
    """LaTeX math as tokens: commands, single characters, and brace groups kept whole."""
    toks, i = [], 0
    while i < len(s):
        c = s[i]
        if c in " \t\r\n":
            i += 1
            continue
        if c == "\\":
            m = re.match(r"\\(?:[A-Za-z]+|.)?", s[i:], flags=re.S)
            toks.append((m.group(0), i, i + len(m.group(0))))
            i += len(m.group(0))
            continue
        if c == "{":
            depth, j = 0, i
            while j < len(s):
                if s[j] == "\\":
                    j += 2
                    continue
                depth += (s[j] == "{") - (s[j] == "}")
                if depth == 0:
                    break
                j += 1
            toks.append((s[i:j + 1], i, j + 1))
            i = j + 1
            continue
        if c.isdigit() or c == ".":
            m = re.match(r"[\d.]+", s[i:])
            toks.append((m.group(0), i, i + len(m.group(0))))
            i += len(m.group(0))
            continue
        toks.append((c, i, i + 1))
        i += 1
    return toks


def is_group(t):
    return t.startswith("{")


NARGS = {r"\SI": 2, r"\qty": 2, r"\frac": 2, r"\tfrac": 2, r"\dfrac": 2}


def command_end(toks, j):
    """End of a command at j with its brace arguments (\\mathrm{B}: 2 tokens, \\SI{..}{..}: 3)."""
    t = toks[j][0]
    n = NARGS.get(t, 1 if (t in TEXTLIKE or t in ACCENT_CMDS) and t != r"\Delta" else 0)
    k = j + 1
    if t == r"\sqrt" and k < len(toks) and toks[k][0] == "[":
        while k < len(toks) and toks[k][0] != "]":
            k += 1
        k += 1
    while n and k < len(toks) and is_group(toks[k][0]):
        k += 1
        n -= 1
    return k


def skip_scripts(toks, j):
    while j < len(toks) and toks[j][0] in SCRIPT:
        if toks[j][0] == "'":
            j += 1
        elif j + 1 < len(toks):
            j = command_end(toks, j + 1)
        else:
            j += 1
    return j


def factor_end(toks, j):
    """End index of one factor starting at j, or None if toks[j] does not start a factor."""
    if j >= len(toks):
        return None
    t = toks[j][0]
    if t in STOPS or t in CLOSERS or t in SCRIPT:
        return None
    if t in OPENERS or t in (r"\left", r"\bigl", r"\Bigl"):
        if t in (r"\left", r"\bigl", r"\Bigl"):
            j += 1
            t = toks[j][0] if j < len(toks) else ""
        close = OPENERS.get(t)
        depth, k = 0, j
        while k < len(toks):
            if toks[k][0] == t and t != "|":
                depth += 1
            elif toks[k][0] == close:
                depth -= 1 if t != "|" else 0
                if depth <= 0 and k > j:
                    break
                if t == "|" and k > j:
                    break
            k += 1
        if k >= len(toks):
            return None
        return skip_scripts(toks, k + 1)
    if t == r"\Delta":  # \Delta T, \Delta_\mathrm{trs}V: one quantity
        k = skip_scripts(toks, j + 1)
        return factor_end(toks, k) or k
    if t in ACCENT_CMDS or t in TEXTLIKE or t in NARGS:
        return skip_scripts(toks, command_end(toks, j))
    if t in FUNCS:
        return None
    if re.match(r"^[\d.]+$", t) or re.match(r"^[A-Za-z]$", t) or t.startswith("\\") or is_group(t):
        k = skip_scripts(toks, j + 1)
        # function notation, p^*(T_1), \kappa(\mathrm{D}): a symbol and a parenthesis holding one
        # symbol (with its scripts) is one factor, not a product
        if (not re.match(r"^[\d.]+$", t) and k + 1 < len(toks) and toks[k][0] == "("):
            e = factor_end(toks, k + 1)
            if e is not None and e < len(toks) and toks[e][0] == ")":
                return skip_scripts(toks, e + 1)
        return k
    return None


def denominators(math, offset):
    """(start, end, numerator-is-number, denominator token texts) of each multi-factor denominator."""
    toks = tokenize(math)
    out = []
    for i, (t, s, e) in enumerate(toks):
        if t != "/":
            continue
        # skip derivatives: d.../d x, \partial .../\partial x
        nxt = toks[i + 1][0] if i + 1 < len(toks) else ""
        if nxt in (r"\partial", r"\mathrm{d}", "d") or nxt.startswith(r"\mathrm{d}"):
            continue
        if nxt == r"\mathrm" and i + 2 < len(toks) and toks[i + 2][0] == "{d}":
            continue
        j, factors = i + 1, []
        while True:
            k = factor_end(toks, j)
            if k is None:
                break
            factors.append((j, k))
            j = k
        if len(factors) < 2:
            continue
        # a number over a number and then symbols (1/2 m v^2, 3/2 RT) is probably a product
        num_number = i > 0 and re.match(r"^[\d.]+$", toks[i - 1][0]) and (
            i < 2 or toks[i - 2][0] in STOPS or toks[i - 2][0] in OPENERS or toks[i - 2][0] in ("(", "{")) \
            and re.match(r"^[\d.]+$", toks[i + 1][0])
        out.append({"slash": offset + s, "den_start": offset + toks[i + 1][1],
                    "den_end": offset + toks[factors[-1][1] - 1][2],
                    "first_end": offset + toks[factors[0][1] - 1][2],
                    "num_start": offset + toks[i - 1][1] if num_number else None})
    return out


MATH_ENVS = r"equation|align|gather|multline|alignat|flalign|eqnarray"


def math_regions(text):
    """(start, end, inline?) of math content, comments already blanked."""
    out = []
    for m in re.finditer(r"\\begin\{(%s)\*?\}(.*?)\\end\{\1\*?\}" % MATH_ENVS, text, flags=re.S):
        out.append((m.start(2), m.end(2), False))
    for m in re.finditer(r"\\\[(.*?)\\\]", text, flags=re.S):
        out.append((m.start(1), m.end(1), False))
    for m in re.finditer(r"\\\((.*?)\\\)", text, flags=re.S):
        out.append((m.start(1), m.end(1), True))
    disp = [(a, b) for a, b, _ in out]
    for m in re.finditer(r"(?<!\\)\$(.+?)(?<!\\)\$", text, flags=re.S):
        if not any(a <= m.start() < b for a, b in disp):
            out.append((m.start(1), m.end(1), True))
    return out


def unit_spans(math):
    """Spans of \\mathrm{...}, \\text{...}, \\SI{..}{..} and the like inside math (slashes there are units)."""
    spans = []
    for m in re.finditer(r"\\(?:mathrm|text|textrm|mbox|SI|si|num|qty|unit|val|operatorname|ref|label)\b", math):
        j = m.end()
        for _ in range(2):
            while j < len(math) and math[j] in " ":
                j += 1
            if j < len(math) and math[j] == "[":
                j = math.find("]", j) + 1
            if j < len(math) and math[j] == "{":
                depth, k = 0, j
                while k < len(math):
                    if math[k] == "\\":
                        k += 2
                        continue
                    depth += (math[k] == "{") - (math[k] == "}")
                    if depth == 0:
                        break
                    k += 1
                spans.append((m.start(), k + 1))
                j = k + 1
    return spans


def scan_file(path, display):
    raw = open(path, encoding="utf-8").read()
    text = "\n".join(re.sub(r"(?<!\\)%.*", lambda c: " " * len(c.group(0)), ln) for ln in raw.split("\n"))
    sites = []
    for a, b, inline in math_regions(text):
        if not inline and not display:
            continue
        math = text[a:b]
        skip = unit_spans(math)
        for d in denominators(math, a):
            slash, ds, de = d["slash"], d["den_start"], d["den_end"]
            if any(s <= slash - a < e for s, e in skip):
                continue
            line = text.count("\n", 0, slash) + 1
            if d["num_start"] is not None:
                # a bare number over a product: probably (1/2) m v^2; group the fraction instead
                start = d["num_start"]
                old = text[start:de]
                new = ("%s/(%s)` or `(%s)%s" % (text[start:slash], text[ds:de], text[start:d["first_end"]],
                                                text[d["first_end"]:de]))
                cls = "check"
            else:
                start = slash
                old = text[slash:de]
                new = "/(" + text[ds:de] + ")"
                cls = "group"
            ctx_a = max(a, slash - 25)
            sites.append({"line": line, "inline": inline, "class": cls, "old": " ".join(old.split()),
                          "new": new, "context": " ".join(text[ctx_a:min(b, de + 15)].split()),
                          "start": start, "end": de})
    return raw, sorted(sites, key=lambda s: s["start"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tree", nargs="?", default="book")
    ap.add_argument("--chapters", default="")
    ap.add_argument("--display", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--md", default="")
    args = ap.parse_args()
    if args.apply and os.path.normpath(os.path.abspath(args.tree)) == os.path.normpath(os.path.abspath("book")):
        raise SystemExit("--apply refuses to write into book/; run it on a sandbox")
    want = {int(c) for c in args.chapters.split(",") if c.strip()} if args.chapters else None
    out, total = [], {"group": 0, "check": 0}
    by_ch = {}
    for f in sorted(glob.glob(os.path.join(args.tree, "src", "ch[0-9][0-9]*.tex"))):
        ch = int(os.path.basename(f)[2:4])
        if want and ch not in want:
            continue
        raw, sites = scan_file(f, args.display)
        if not sites:
            continue
        by_ch.setdefault(ch, []).append((f, sites))
        if args.apply:
            grp = [s for s in sites if s["class"] == "group"]
            for s in reversed(grp):
                raw = raw[:s["start"]] + s["new"] + raw[s["end"]:]
            if grp:
                with open(f, "w", encoding="utf-8", newline="") as fh:
                    fh.write(raw)
                print("applied %3d  %s" % (len(grp), f))
    for ch in sorted(by_ch):
        n = {"group": 0, "check": 0}
        for _, sites in by_ch[ch]:
            for s in sites:
                n[s["class"]] += 1
        total["group"] += n["group"]
        total["check"] += n["check"]
        out.append("## Chapter %d: group %d, check %d\n" % (ch, n["group"], n["check"]))
        for f, sites in by_ch[ch]:
            for s in sites:
                out.append("- `%s:%d` %s%s: `%s` -> `%s`   (… %s …)" % (
                    os.path.basename(f), s["line"], s["class"], "" if s["inline"] else " (display)",
                    s["old"], s["new"], s["context"]))
        out.append("")
    out.append("Total: group %d, check %d%s" % (total["group"], total["check"],
                                                "" if args.display else " (inline math only; --display adds displays)"))
    text = "\n".join(out)
    if args.md:
        with open(args.md, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("# Slash fractions with a multi-factor denominator (tools/v2_slash_denoms.py)\n\n" + text + "\n")
    print(text)


if __name__ == "__main__":
    main()
