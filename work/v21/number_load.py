"""Rank main-text sentences of the English book by their load of numbers (OS, 2026-11-24).

Main text only: section files book/src/chNN_NN.tex (and chapter openers), without displayed math, figures,
tables and boxes (examples, data cards, derivations, math notes, quick checks, practice). Each \\val counts as one
number; a mantissa with its exponent (keys ending in -e, -exp, -ex) counts once. Significant figures from the
computed values in book/compute/out.

Usage: python -I work/v21/number_load.py [top_n]  -> work/v21/number_load.md
"""
import glob, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TOP = int(sys.argv[1]) if len(sys.argv) > 1 else 40

vals = {}
for f in glob.glob(os.path.join(ROOT, "book", "compute", "out", "*.tex")):
    for k, v in re.findall(r"\\opchemsetval\{([^}]*)\}\{([^}]*)\}", open(f, encoding="utf-8").read()):
        vals[k] = v

SKIP_ENVS = ["equation", "equation*", "eqchain", "eqchain*", "align", "align*", "gather", "gather*", "figure",
             "figure*", "table", "table*", "tabular", "example", "datacard", "derivation", "mathnote", "quick",
             "practice", "lookback", "minipage", "verbatim", "enumerate", "itemize",
             "misconception"]  # boxes may carry more numbers (OS, 2026-11-24)
EXP_KEY = re.compile(r"-(e|exp|ex)$")
ABBR = ["Eq.", "Eqs.", "Sec.", "Fig.", "Figs.", "e.g.", "i.e.", "approx.", "Ref.", "vs.", "et al.", "Chap.", "No."]


def strip_envs(t):
    for e in SKIP_ENVS:
        t = re.sub(r"\\begin\{" + re.escape(e) + r"\}.*?\\end\{" + re.escape(e) + r"\}", " ", t, flags=re.S)
    t = re.sub(r"\\\[.*?\\\]", " ", t, flags=re.S)
    return t


def sig(v):
    s = v.replace("−", "-").lstrip("-+").replace(",", "")
    if "." in s:
        d = s.replace(".", "").lstrip("0")
    else:
        d = s.lstrip("0").rstrip("0") or "0"
    return len(re.sub(r"\D", "", d)) or 1


def render(s):
    s = re.sub(r"\\val\{([^}]*)\}", lambda m: vals.get(m.group(1), "?" + m.group(1)), s)
    s = re.sub(r"\\SI\{([^}]*)\}\{([^}]*)\}", lambda m: m.group(1) + " " + m.group(2).replace("\\", ""), s)
    s = re.sub(r"\\(ref|eqref|label)\{[^}]*\}", "#", s)
    s = re.sub(r"\\(term|emph|textit|textbf)\{([^}]*)\}", r"\2", s)
    s = s.replace("~", " ").replace("\\,", " ").replace("\\ ", " ").replace("$", "")
    return re.sub(r"\s+", " ", s).strip()


rows = []
files = sorted(f for f in glob.glob(os.path.join(ROOT, "book", "src", "ch[0-9][0-9]*.tex"))
               if not re.search(r"_(practice|solutions)\.tex$", f) and re.search(r"ch\d\d(_\d\d|_opener)?\.tex$", f))
for f in files:
    raw = open(f, encoding="utf-8").read()
    text = re.sub(r"(?<!\\)%.*", "", raw)
    body = strip_envs(text)
    prot = body
    for a in ABBR:
        prot = prot.replace(a, a.replace(".", "<DOT>"))
    for sent in re.split(r"(?<=[.?!])\s+(?=[A-Z\\$(])", prot):
        sent = sent.replace("<DOT>", ".").strip()
        keys = [k for k in re.findall(r"\\val\{([^}]*)\}", sent) if not EXP_KEY.search(k)]
        if len(keys) < 3:
            continue
        figs = [sig(vals.get(k, "0")) for k in keys]
        words = len(re.findall(r"[A-Za-z]{2,}", re.sub(r"\\[A-Za-z]+", "", sent)))
        probe = sent[:60]
        line = raw[: raw.find(probe)].count("\n") + 1 if probe in raw else 0
        rows.append({"file": os.path.basename(f), "line": line, "n": len(keys), "figs": figs,
                     "high": sum(1 for g in figs if g >= 4), "words": words, "text": render(sent)})

rows.sort(key=lambda r: (r["n"] + 0.5 * r["high"], r["n"] / max(r["words"], 1)), reverse=True)
out = [f"# Main-text sentences ranked by their numbers (English 2.1, {len(rows)} sentences with 3 or more)", "",
       "Score: numbers in the sentence plus half the numbers with 4 or more significant figures. Main text only "
       "(no displayed math, figures, tables or boxes).", "",
       "| # | Where | Numbers | Sig. figs | Words | Sentence (values filled in) |", "| --- | --- | --- | --- | --- | --- |"]
for i, r in enumerate(rows[:TOP], 1):
    out.append(f"| {i} | {r['file']}:{r['line']} | {r['n']} | {','.join(map(str, r['figs']))} | {r['words']} | "
               f"{r['text'].replace('|', '/')} |")
counts = {}
for r in rows:
    counts[r["n"]] = counts.get(r["n"], 0) + 1
out += ["", "Sentences by count of numbers: " + ", ".join(f"{k}: {counts[k]}" for k in sorted(counts))]
OUT = sys.argv[2] if len(sys.argv) > 2 else "number_load.md"
open(os.path.join(ROOT, "work", "v21", OUT), "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(rows), "sentences with >= 3 numbers;", ", ".join(f"{k}: {counts[k]}" for k in sorted(counts)))
