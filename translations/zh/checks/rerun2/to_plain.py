"""Rerun 2, blind test: turn paragraphs of a Chinese LaTeX source into plain text, the same way for old and new.

Usage (from translations\\zh):
    python -I checks\\rerun2\\to_plain.py src\\ch10_04.tex [--rev HEAD] > out.txt
Prints every prose paragraph (outside boxes, figures, display math) as one line, numbered, with
\\val filled from book/compute/out/ch10_04.tex, \\ref from the aux/extlabels files, inline math turned
into a Unicode approximation, and markup removed.
"""
import glob
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
ZH = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT = os.path.dirname(os.path.dirname(ZH))

VALS = {}
for f in glob.glob(os.path.join(ROOT, "book", "compute", "out", "*.tex")):
    for line in open(f, encoding="utf-8"):
        m = re.match(r"\\opchemsetval\{([^}]*)\}\{(.*)\}\s*$", line)
        if m:
            VALS[m.group(1)] = m.group(2).replace("{,}", "")
# word values (seven -> 七) come from the Chinese strings file, as in the build
try:
    import importlib.util
    sys.path.insert(0, os.path.join(ZH, "strings"))
    sys.path.insert(0, ZH)
    _spec = importlib.util.spec_from_file_location("s104", os.path.join(ZH, "strings", "ch10_04.py"))
    _m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
    for k, v in getattr(_m, "VALUES", {}).items():
        if k in VALS and not re.search(r"\d", VALS[k]) and "#" not in v:
            VALS[k] = v
except Exception as e:  # noqa: BLE001
    print("warning: strings not read:", e, file=sys.stderr)
LABELS = {}
for f in [os.path.join(ZH, "zh_10_04.aux")] + glob.glob(os.path.join(ZH, "build", "gen", "extlabels_zh_10_04.tex")):
    if os.path.exists(f):
        for line in open(f, encoding="utf-8"):
            m = re.match(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}", line) or re.match(r"\\opchemextlabel\{([^}]*)\}\{([^}]*)\}", line)
            if m:
                LABELS.setdefault(m.group(1), m.group(2))

SUP = str.maketrans("0123456789-−+", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁻⁺")
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
GREEK = {"alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "Delta": "Δ", "epsilon": "ε", "mu": "μ",
         "nu": "ν", "pi": "π", "sigma": "σ", "tau": "τ", "theta": "θ", "ddagger": "‡", "circ": "°"}


def fill(s):
    s = re.sub(r"\\val\s*\{([^}]*)\}", lambda m: VALS.get(m.group(1), "?"), s)
    s = re.sub(r"\\(?:eq)?ref\s*\{([^}]*)\}", lambda m: LABELS.get(m.group(1), "?"), s)
    return s


def math(m):
    s = fill(m)
    s = s.replace(r"\rightleftharpoons", "⇌").replace(r"\infty", "∞")
    for g in sorted(GREEK, key=len, reverse=True):
        s = s.replace("\\" + g, GREEK[g])
    s = re.sub(r"\\(?:mathrm|text|mathit|operatorname|textrm)\s*\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\(?:frac)\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"(\1)/(\2)", s)
    s = re.sub(r"\^\{([^{}]*)\}", lambda m: m.group(1).translate(SUP) if re.fullmatch(r"[\d\-−+]+", m.group(1)) else "^" + m.group(1), s)
    s = re.sub(r"\^([\d])", lambda m: m.group(1).translate(SUP), s)
    s = re.sub(r"_\{([^{}]*)\}", lambda m: m.group(1).translate(SUB) if m.group(1).isdigit() else m.group(1), s)
    s = re.sub(r"_([\w])", lambda m: m.group(1).translate(SUB) if m.group(1).isdigit() else m.group(1), s)
    s = re.sub(r"\\(" + "|".join(GREEK) + r")\b", lambda m: GREEK[m.group(1)], s)
    for a, b in [(r"\times", "×"), (r"\cdot", "·"), (r"\rightarrow", "→"), (r"\to", "→"), (r"\approx", "≈"),
                 (r"\ln", "ln "), (r"\exp", "exp "), (r"\le", "≤"), (r"\ge", "≥"), (r"\,", " "), (r"\ ", " "),
                 (r"\left", ""), (r"\right", ""), ("-", "−")]:
        s = s.replace(a, b)
    s = re.sub(r"\\[a-zA-Z]+", "", s).replace("^°", "°")
    return s.replace("{", "").replace("}", "").strip()


def units(u):
    u = fill(u)
    rep = [(r"\kilo\joule\per\mole", "kJ·mol⁻¹"), (r"\kelvin", "K"), (r"\percent", "%"), (r"\joule", "J"),
           (r"\second", "s"), (r"\per\second", "s⁻¹"), (r"\celsius", "°C"), (r"\bar", "bar")]
    for a, b in rep:
        u = u.replace(a, b)
    return re.sub(r"\\[a-zA-Z]+", "", u)


def plain(p):
    p = re.sub(r"\\SI\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\s*\{([^{}]*)\}", lambda m: math(m.group(1)) + " " + units(m.group(2)), p)
    p = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", lambda m: math(m.group(1)), p, flags=re.S)
    a = r"\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}"
    p = re.sub(r"\\SIrange\s*" + a + r"\s*" + a + r"\s*" + a,
               lambda m: math(m.group(1)) + "～" + math(m.group(2)) + " " + units(m.group(3)), p)
    p = p.replace(r"\%", "%")
    p = fill(p)
    p = re.sub(r"\\term\s*(?:\[[^\]]*\])?\s*\{([^{}]*)\}", r"\1", p)
    p = re.sub(r"\\(?:en|emph|textbf|textit)\s*\{([^{}]*)\}", r"\1", p)
    p = re.sub(r"\\index\{[^{}]*\}", "", p)
    p = p.replace("~", " ")
    p = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", "", p).replace("{", "").replace("}", "")
    p = re.sub(r"\s*\n\s*", "", p)  # Chinese source line breaks are not spaces (zh_spaces.lua)
    return re.sub(r"[ \t]+", " ", p).strip()


def paragraphs(src):
    src = "\n".join(re.sub(r"(?<!\\)%.*", "", l) for l in src.splitlines())
    # drop every environment block (boxes, figures, display math, lists) and headings
    prev = None
    while prev != src:
        prev = src
        src = re.sub(r"\\begin\{([^}]+)\}(?:(?!\\begin\{\1\}).)*?\\end\{\1\}", "\n\n", src, flags=re.S)
    src = re.sub(r"\\(?:section|subsection|subsubsection|chapter|paragraph)\*?\{[^\n]*\}", "\n\n", src)
    out = []
    for block in re.split(r"\n\s*\n", src):
        t = plain(block)
        if len(re.findall(r"[\u4e00-\u9fff]", t)) >= 60:
            out.append(t)
    return out


def main():
    path = sys.argv[1]
    if "--rev" in sys.argv:
        rev = sys.argv[sys.argv.index("--rev") + 1]
        rel = "translations/zh/" + path.replace("\\", "/")
        src = subprocess.run(["git", "show", f"{rev}:{rel}"], capture_output=True, text=True, encoding="utf-8").stdout
    else:
        src = open(path, encoding="utf-8").read()
    for i, p in enumerate(paragraphs(src), 1):
        print(f"[{i}] {p}")


if __name__ == "__main__":
    main()
