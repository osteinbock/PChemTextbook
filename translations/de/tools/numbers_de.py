"""Numbers check of German sources against the English ones (translations/de; checker gate).

Usage: python -I tools/numbers_de.py ch10 [ch01 ...]     (chapter prefixes or file stems; run from translations/de)

For every German source file src/<name>.tex with an English counterpart book/src/<name>.tex:
1. \\val keys: the German file must use the same keys as the English one, each as often (CLAUDE.md
   rule 1: every computed number through \\val). A key missing or added is a FAIL.
2. typed numbers: every number typed in the German text (outside \\val, \\ref, \\label, \\eqref,
   \\cite-like commands and comments) must also be typed in the English file. A German number that
   the English does not have is a FAIL (a computed number typed by hand, or a changed number).
   Decimal commas are compared as points ("0{,}5", "0,5" -> 0.5); thin-space groups are joined.
3. decimal points: a typed d.d in German running text or math outside \\SI and \\num is a FAIL
   (it must be a decimal comma; section, equation and figure numbers come from \\ref).
Not checked (no prose): verbatim and lstlisting blocks, \verb, \texttt, URLs, lengths
(p{0.56\\columnwidth}, 6pt), version strings (python=3.12, Opus 5.5, WCAG 2.1, CC BY 4.0, 1.30.4),
commit hashes (an English assignment exempted this way, x=2.9, also exempts the same German
assignment, x=2{,}9; see same_assignments); in the front-matter files (frontmatter_*) only the \val keys are checked.
Exit code 1 on any FAIL.
"""
import collections
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(os.path.dirname(os.path.dirname(HERE)), "book")
sys.stdout.reconfigure(encoding="utf-8")


DIM = r"\d*\.?\d+(?:\\(?:columnwidth|linewidth|textwidth|hsize|paperwidth|textheight|baselineskip|parskip)|pt|em|ex|in|cm|mm|bp)\b"


def exempt(t):
    """Text that is not prose: verbatim and listings (code stays as in the English, Psi4 inputs),
    \\verb, \\texttt and URLs, lengths (p{0.56\\columnwidth}, width=0.4\\linewidth, 6pt), version
    strings (python=3.12, v1.30.4)."""
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\begin\{(verbatim\*?|lstlisting|Verbatim|minted)\}.*?\\end\{\1\}", " ", t, flags=re.S)
    t = re.sub(r"\\verb(.).*?\1", " ", t)
    t = re.sub(r"\\(?:texttt|url|href|path|nolinkurl)\{[^{}]*\}", " ", t)
    t = re.sub(DIM, " ", t)
    t = re.sub(r"(?i)\b(?:python|perl|java|node|latexml|verapdf|axe-core|axe|wcag|opus|sonnet|haiku|claude|"
               r"cc\s*by(?:-sa)?|cc0|pdf/ua|version|v)\s*[=-]?\s*\d+(?:\.\d+)*", " ", t)
    t = re.sub(r"\b\w+=\d+(?:\.\d+)+", " ", t)                 # python=3.12
    t = re.sub(r"\b\d+(?:\.\d+){2,}\b", " ", t)                # 0.8.8, 1.30.4
    t = re.sub(r"\b(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b", " ", t)   # a commit hash
    return t


def clean(t):
    t = exempt(t)
    t = re.sub(r"\\(?:ref|eqref|label|pageref|practiceitem|challengeitem|solution|practicegroup|hyperlink|"
               r"figimage|figimagewide|figphoto|lookbackimage|isotope|url|href|input|includegraphics|"
               r"opchemdatafile|step|tryit|chapteropener)\*?(?:\[[^\]]*\])?\{[^{}]*\}", " ", t)
    t = re.sub(r"\\val\{[^}]*\}", " ", t)
    t = re.sub(r"\\[dt]?frac\s*(\d)(\d)", r" \1 \2 ", t)    # \tfrac12 is 1/2, not twelve
    t = re.sub(r"\\[A-Za-z]+", " ", t)              # command names (\mathrm, \SI, ...)
    return t


def same_assignments(de, en):
    """The version exemption in exempt() also removes an English assignment such as x=2.9 (python=3.12
    form). Remove the German form of the same assignment (x=2{,}9) when the English has it, so the two
    sides are treated alike; a German x=3{,}1 against an English x=2.9 is still counted."""
    en_c = re.sub(r"(?<!\\)%.*", "", en)

    def sub(m):
        eng = r"\b%s\s*=\s*%s(?![\d.])" % (re.escape(m.group(1)), re.escape(re.sub(r"\{,\}|,", ".", m.group(2))))
        return " " if re.search(eng, en_c) else m.group(0)
    return re.sub(r"\b(\w+)\s*=\s*(\d+(?:(?:\{,\}|,)\d+)+)(?![\d,])", sub, de)


def numbers(t, german):
    t = clean(t)
    if german:
        t = t.replace("{,}", ",").replace("\\,", "")
        t = re.sub(r"(?<=\d)[\u2009\u202f ](?=\d{3}\b)", "", t)
        t = re.sub(r"(?<=\d),(?=\d)", ".", t)
    else:
        t = re.sub(r"(?<=\d),(?=\d{3}\b)", "", t)
    return collections.Counter(re.findall(r"\d+(?:\.\d+)?", t))


def decimal_points(t):
    """German text with a d.d outside \\SI{..}{..} and \\num{..} arguments."""
    t = exempt(t)
    t = re.sub(r"\\(?:SI|num|qty|si|ref|eqref|label|val|input|url|href|figimage|figimagewide|figphoto|"
               r"lookbackimage|includegraphics|practiceitem|challengeitem|solution|hyperlink)\*?"
               r"(?:\[[^\]]*\])?\{[^{}]*\}(?:\{[^{}]*\})?", " ", t)
    t = re.sub(r"\[[^\]]*\]", " ", t)               # optional arguments (widths, positions)
    return [m.group(0) for m in re.finditer(r"(?<![\w.])\d+\.\d+(?![\w.])", t)]


# \val keys the German file adds by the editor's decision (counted as if the English had them):
# ch00_opener, the metric value of Franklin's half acre (OS, 2026-11-23; checks/lang_parts.md)
APPROVED_EXTRA = {"ch00_opener": {"s03-fr-A": 1}}

fails = 0
args = sys.argv[1:] or ["ch"]
files = sorted(f[:-4] for f in os.listdir(os.path.join(HERE, "src")) if f.endswith(".tex")
               and any(f.startswith(a) for a in args) and os.path.exists(os.path.join(BOOK, "src", f)))
for name in files:
    de = open(os.path.join(HERE, "src", name + ".tex"), encoding="utf-8").read()
    en = open(os.path.join(BOOK, "src", name + ".tex"), encoding="utf-8").read()
    msgs = []
    kd = collections.Counter(re.findall(r"\\val\{([^}]*)\}", re.sub(r"(?<!\\)%.*", "", de)))
    ke = collections.Counter(re.findall(r"\\val\{([^}]*)\}", re.sub(r"(?<!\\)%.*", "", en)))
    ke.update(APPROVED_EXTRA.get(name, {}))
    if kd != ke:
        miss = ke - kd
        extra = kd - ke
        if miss:
            msgs.append("\\val keys missing in German: " + ", ".join("%s x%d" % kv for kv in sorted(miss.items())))
        if extra:
            msgs.append("\\val keys only in German: " + ", ".join("%s x%d" % kv for kv in sorted(extra.items())))
    if name.startswith("frontmatter_"):    # front matter: names, versions, licenses; \val keys only
        nd = ne = collections.Counter()
    else:
        nd, ne = numbers(same_assignments(de, en), True), numbers(en, False)
    raw = clean(en)          # "0,2" in a subscript (v_{0,2}) is the same in both, not a decimal
    extra = [n for n in nd if n not in ne and n.replace(".", ",") not in raw]
    if extra:
        msgs.append("numbers typed in German, not in the English: " + ", ".join(sorted(extra)))
    dp = [] if name.startswith("frontmatter_") else decimal_points(de)
    if dp:
        msgs.append("decimal points in German text or math (need a comma): " + ", ".join(sorted(set(dp))))
    status = "FAIL" if msgs else "ok"
    fails += bool(msgs)
    print("%-4s %-24s \\val %d" % (status, name, sum(kd.values())))
    for m in msgs:
        print("       " + m)
print("numbers_de: %d file(s), %d with problems" % (len(files), fails))
sys.exit(1 if fails else 0)
