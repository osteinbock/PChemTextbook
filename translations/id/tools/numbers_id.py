r"""Numbers check of Indonesian sources against the English ones (translations/id; checker gate).
Copied from the Indonesian tools/numbers_es.py (2026-11-23, from the German one) by ID-P, 2026-11-26.

Usage: python -I tools/numbers_id.py [--comma] [--src DIR] ch10_04 [ch14_01 ...]
(chapter prefixes or file stems; run from translations/id; --src reads the Indonesian files from DIR
instead of src/, for testing)

The source form of every number in the Indonesian edition is the English one: the decimal point
; the build's marker is set by siunitx and by tools/id_values.py. So for every
Indonesian source file src/<name>.tex with an English counterpart book/src/<name>.tex:
1. \val keys: the Indonesian file uses the same keys as the English one, each as often (CLAUDE.md
   rule 1: every computed number through \val). A key missing or added is a FAIL.
2. typed numbers: every number typed in the Indonesian text (outside \val, \ref, \label, ...) is also
   typed in the English file, in the same form. A Indonesian number the English does not have is a FAIL
   (a computed number typed by hand, or a changed number). Thin-space groups (12\,400) are joined.
3. typed decimal commas (0{,}5, 0,5 between digits): FAIL (they would print a comma in the point
   build; the source keeps the point, the comma build makes the comma).
4. typed decimal points outside \SI, \num and \qty: listed; they print a point in the comma build,
   so --comma (the gate of a comma build) makes them a FAIL. Write \num{0.5} where the English has
   a bare 0.5 in running text or math.
Not checked (no prose): verbatim and lstlisting blocks, \verb, \texttt, URLs, lengths, version
strings, commit hashes; in the front-matter files only the \val keys.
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
    form). Remove the Indonesian form of the same assignment (x=2{,}9) when the English has it, so the two
    sides are treated alike; a Indonesian x=3{,}1 against an English x=2.9 is still counted."""
    en_c = re.sub(r"(?<!\\)%.*", "", en)

    def sub(m):
        eng = r"\b%s\s*=\s*%s(?![\d.])" % (re.escape(m.group(1)), re.escape(re.sub(r"\{,\}|,", ".", m.group(2))))
        return " " if re.search(eng, en_c) else m.group(0)
    return re.sub(r"\b(\w+)\s*=\s*(\d+(?:(?:\{,\}|,)\d+)+)(?![\d,])", sub, de)


def numbers(t):
    t = clean(t)
    t = t.replace("\\,", "")
    t = re.sub(r"(?<=\d)[\u2009\u202f ](?=\d{3}\b)", "", t)
    t = re.sub(r"(?<=\d),(?=\d{3}\b)", "", t)
    return collections.Counter(re.findall(r"\d+(?:\.\d+)?", t))


def decimal_commas(t):
    """A typed decimal comma: 0{,}5 or 0,5 (not a thousands group 12,400, not a list 1,2 in math)."""
    t = exempt(t)
    t = re.sub(r"\\(?:ref|eqref|label|val|input|url|href|figimage|figimagewide|figphoto|practiceitem|"
               r"challengeitem|solution|hyperlink)\*?(?:\[[^\]]*\])?\{[^{}]*\}", " ", t)
    return [m.group(0) for m in re.finditer(r"(?<![\w.,])\d+(?:\{,\}|,)\d+(?![\w.,])", t)
            if not re.fullmatch(r"\d{1,3},\d{3}", m.group(0))]


def decimal_points(t):
    """A d.d outside \\SI{..}{..}, \\num{..} and \\qty{..}{..} arguments."""
    t = exempt(t)
    t = re.sub(r"\\(?:SI|num|qty|si|ref|eqref|label|val|input|url|href|figimage|figimagewide|figphoto|"
               r"lookbackimage|includegraphics|practiceitem|challengeitem|solution|hyperlink)\*?"
               r"(?:\[[^\]]*\])?\{[^{}]*\}(?:\{[^{}]*\})?", " ", t)
    t = re.sub(r"\[[^\]]*\]", " ", t)
    return [m.group(0) for m in re.finditer(r"(?<![\w.])\d+\.\d+(?![\w.])", t)]


def comma_groups(t):
    """A typed English thousands group, 12,400 or 12{,}400, outside \\SI/\\num/\\qty (ID-P, 2026-11-26).
    In a decimal-comma build it prints "12,400", which an Indonesian reader takes for 12.4. FAIL with
    --comma; write \\num{12400} (siunitx prints the build's group) or 12\\,400."""
    t = exempt(t)
    t = re.sub(r"\\(?:SI|num|qty|si|ref|eqref|label|val|input|url|href|figimage|figimagewide|figphoto|"
               r"lookbackimage|includegraphics|practiceitem|challengeitem|solution|hyperlink)\*?"
               r"(?:\[[^\]]*\])?\{[^{}]*\}(?:\{[^{}]*\})?", " ", t)
    return [m.group(0) for m in re.finditer(r"(?<![\w.,{])\d{1,3}(?:(?:\{,\}|,)\d{3})+(?![\w,{])", t)]


argv = sys.argv[1:]
COMMA = "--comma" in argv
SRC = os.path.join(HERE, "src")
if "--src" in argv:
    SRC = os.path.abspath(argv[argv.index("--src") + 1])
    del argv[argv.index("--src"):argv.index("--src") + 2]
args = [a for a in argv if not a.startswith("--")] or ["ch"]
fails = 0
files = sorted(f[:-4] for f in (os.listdir(SRC) if os.path.isdir(SRC) else []) if f.endswith(".tex")
               and any(f.startswith(a) for a in args) and os.path.exists(os.path.join(BOOK, "src", f)))
for name in files:
    es = open(os.path.join(SRC, name + ".tex"), encoding="utf-8").read()
    en = open(os.path.join(BOOK, "src", name + ".tex"), encoding="utf-8").read()
    msgs, notes = [], []
    ks = collections.Counter(re.findall(r"\\val\{([^}]*)\}", re.sub(r"(?<!\\)%.*", "", es)))
    ke = collections.Counter(re.findall(r"\\val\{([^}]*)\}", re.sub(r"(?<!\\)%.*", "", en)))
    if ks != ke:
        miss, extra = ke - ks, ks - ke
        if miss:
            msgs.append("\\val keys missing in Indonesian: " + ", ".join("%s x%d" % kv for kv in sorted(miss.items())))
        if extra:
            msgs.append("\\val keys only in Indonesian: " + ", ".join("%s x%d" % kv for kv in sorted(extra.items())))
    front = name.startswith("frontmatter_")
    if not front:
        ns, ne = numbers(es), numbers(en)
        raw = clean(en)
        extra = [n for n in ns if n not in ne and n.replace(".", ",") not in raw]
        if extra:
            msgs.append("numbers typed in Indonesian, not in the English: " + ", ".join(sorted(extra)))
        # a "1,2" that the English has too (quantum-number pairs, matrix indices) is not a decimal comma
        dc = [d for d in decimal_commas(es) if d not in raw]
        if dc:
            msgs.append("decimal commas typed (the source keeps the point): " + ", ".join(sorted(set(dc))))
        dp = decimal_points(es)
        if dp:
            (msgs if COMMA else notes).append("decimal points outside \\num/\\SI (a point in the comma build): "
                                              + ", ".join(sorted(set(dp))))
        cg = comma_groups(es)
        if cg:
            (msgs if COMMA else notes).append("English thousands groups typed (read as decimals in the comma "
                                              "build; write \\num{...}): " + ", ".join(sorted(set(cg))))
    status = "FAIL" if msgs else "ok"
    fails += bool(msgs)
    print("%-4s %-24s \\val %d" % (status, name, sum(ks.values())))
    for m in msgs:
        print("       " + m)
    for m in notes:
        print("       note: " + m)
print("numbers_id: %d Indonesian file(s), %d with problems%s" % (len(files), fails, " (comma build)" if COMMA else ""))
sys.exit(1 if fails else 0)
