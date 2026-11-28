"""Shared helpers and shared Spanish strings for the figures and figure texts (translations/es).
Copied from the German strings/common.py (2026-11-22) and adapted by the build agent, 2026-11-23.

Section modules (strings/chNN_SS.py) hold the Spanish for one section; this module holds what
many sections share: number formatting, the template mechanism, the English-word test, default
Spanish for word values (numerals, months, dates), and labels that recur across chapters
(spec/strings_glossary_es.md, locked rows only). A section entry always wins over an entry here.

Templates: #0, #1, ... stand for the numbers of the English string, in their order of appearance.
Every number must be used exactly once, and the Spanish may contain no other number (hard rule 1:
never type a number by hand). The numbers come out in the build's form (estilo_es.md R13, R14):
point build 2.90, 12 400 (narrow no-break space; in mathtext \\,), −1.7; comma build (build_es.ps1
-Comma) 2,90, 12 400, −1,7, and inside $...$ of a figure label the decimal comma is written {,} so
that mathtext sets no space after it.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import strings_es  # noqa: E402

COMMA = strings_es.COMMA
TODO = "TODO"            # the skeleton's marker: a string that still needs Spanish
MINUS = "−"
NNBSP = " "         # narrow no-break space: digit groups and "20 %" in plain text

# A number in English text: optional sign, digits, English thousands groups, decimals. Not part of
# a formula or an exponent (CH4, cm^3, $^{-1}$, H$_2$), not glued to letters (3d, 1s, 2nd), not a
# power-of-ten scale (10⁻¹⁴, 10^-14, $10^{3}$), not the 1 of 1/T, not part of a TeX command.
# "{,}" (a TeX thousands separator) is read as ",".
NUM = re.compile(r"(?<![A-Za-z\d.^_{\\\-−])[\-−]?\d+(?:,\d{3})*(?:\.\d+)?"
                 r"(?![A-Za-z\d⁰¹²³⁴-⁹⁻⁺^]|\$\^|[\-−]\d"
                 r"|/[A-Za-z$]|\.\d|,\d{3})")
PH = re.compile(r"#(\d+)")
# a computed count written as a word in the English (zero ... twenty): #w0 (masculine), #wf0 (una),
# #W0 / #Wf0 capitalized; filled by fill(..., words=number_words(english)) (book-wide pass, 2026-11-25)
WPH = re.compile(r"#([wW])(f?)(\d+)")
_EN_NUMS = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
            "fifteen sixteen seventeen eighteen nineteen twenty").split()
EN_NUMBERS = {w: i for i, w in enumerate(_EN_NUMS)}
ES_NUMBERS = ("cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince "
              "dieciséis diecisiete dieciocho diecinueve veinte").split()
EN_NUMWORD = re.compile(r"(?<![A-Za-z\-])(" + "|".join(_EN_NUMS) + r")(?![A-Za-z\-])", re.I)
# a figure, section, equation, table or example number keeps its point (figura 14.3; R24)
REFWORD = re.compile(r"(?:[Ff]igura|[Ss]ecci[oó]n|[Ss]ecciones|[Ee]cuaci[oó]n|[Ee]c\.|[Tt]abla|[Ee]jemplo|"
                     r"[Cc]ap[ií]tulo|[Dd]educci[oó]n)(?:\s|~| )*$")
PURE_NUMBER = re.compile(r"^[\-−+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][\-+]?\d+)?$")

def _norm(s):
    return s.replace("{,}", ",")


def es_num(s, math=False):
    """An English-formatted number in the build's Spanish form: groups of three with a thin space
    (from five digits, as the English groups), the build's decimal marker."""
    s = _norm(s)
    sign = ""
    if s[:1] in ("-", MINUS):
        sign, s = MINUS, s[1:]
    whole, _, frac = s.partition(".")
    whole = whole.replace(",", "\\," if math else NNBSP)
    if frac:
        whole += (("{,}" if math else ",") if COMMA else ".") + frac
    return sign + whole


def numbers(english):
    """The numbers of an English string, in order (as written in English)."""
    return NUM.findall(_norm(english))


def templ(english):
    """(key, numbers): the English string with its numbers replaced by #0, #1, ..."""
    s = _norm(english)
    nums = []

    def rep(m):
        nums.append(m.group(0))
        return "#%d" % (len(nums) - 1)
    return NUM.sub(rep, s), nums


def _math_mask(s):
    """For each character of s: True inside $...$ (unescaped dollars)."""
    mask, inside, i = [], False, 0
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s):
            mask += [inside, inside]
            i += 2
            continue
        if s[i] == "$":
            mask.append(True)
            inside = not inside
        else:
            mask.append(inside)
        i += 1
    return mask


class Missing(Exception):
    pass


def is_todo(t):
    return t is None or (isinstance(t, str) and "TODO" in t)


def number_words(english):
    """The English number words (zero ... twenty) of an English string, in order, lowercase: the
    counts an English script writes as words (NUM_WORDS[len(x)]). Placeholders #w0, #w1, ... ."""
    return [m.group(1).lower() for m in EN_NUMWORD.finditer(_norm(english))]


def es_number_word(english_word, fem=False, cap=False, what=""):
    """The Spanish word for an English number word, before a noun: "un"/"una" for one (R19)."""
    n = EN_NUMBERS.get(english_word)
    if n is None:
        raise ValueError("%s: %r is not an English number word from zero to twenty" % (what, english_word))
    w = ES_NUMBERS[n]
    if n == 1:
        w = "una" if fem else "un"
    return w[0].upper() + w[1:] if cap else w


def _fill_words(template, words, what):
    """Replace the word placeholders: #w<n> (masculine), #wf<n> (feminine, for "una"), #W, #Wf
    (capitalized, at the start of a sentence). <n> counts the English number words of the string
    (number_words); each may be used at most once, and the English need not have a placeholder
    for every word (some are not counts: "one for each")."""
    if not WPH.search(template):
        return template
    if words is None:
        raise ValueError("%s: word placeholders (#w0) are only for alt texts, long descriptions and "
                         "values" % what)
    seen = []

    def put(m):
        i = int(m.group(3))
        if i >= len(words):
            raise ValueError("%s: #%s%s%d, but the English has %d number word(s): %s\n  Spanish: %s"
                             % (what, m.group(1), m.group(2), i, len(words), words, template))
        if i in seen:
            raise ValueError("%s: the word placeholder %d is used twice" % (what, i))
        seen.append(i)
        return es_number_word(words[i], fem=bool(m.group(2)), cap=m.group(1) == "W", what=what)
    return WPH.sub(put, template)


def fill(template, nums, what="", math_aware=False, words=None):
    """Fill a Spanish template with the English numbers, in the build's form; check the counts.
    words: the English number words of the string (number_words), for #w<n> placeholders."""
    if is_todo(template):
        raise Missing(what)
    template = _fill_words(template, words, what)
    used = [int(i) for i in PH.findall(template)]
    if sorted(used) != list(range(len(nums))):
        raise ValueError("%s: the Spanish must use each of the %d English numbers exactly once "
                         "(#0..#%d); it uses %s\n  English numbers: %s\n  Spanish: %s"
                         % (what, len(nums), len(nums) - 1, sorted(used), nums, template))
    bare = PH.sub(" ", template)
    hand = NUM.findall(bare)
    if hand:
        raise ValueError("%s: number(s) typed by hand in the Spanish: %s (use #n placeholders)\n"
                         "  Spanish: %s" % (what, hand, template))
    mask = _math_mask(template) if math_aware else None

    def put(m):
        n = nums[int(m.group(1))]
        if REFWORD.search(template[:m.start()]):
            return n
        return es_num(n, math=bool(mask and mask[m.start()]))
    out = PH.sub(put, template)
    return re.sub(r"(?<=\d) %", NNBSP + "%", out)          # 20 % (estilo_es.md R17)


def numeric_es(s, math_aware=True):
    """Spanish number form (comma build: decimal comma) inside a string that needs no translation (tick labels, '2.5 K',
    '$\\mathdefault{0.5}$'): decimal point -> comma ({,} in math), English groups -> thin space."""
    s = _norm(s)
    if not re.search(r"\d[.,]\d", s):
        return s
    mask = _math_mask(s) if math_aware else [False] * len(s)

    def rep(m):
        math = mask[m.start()]
        if m.group(0) == ".":
            return ("{,}" if math else ",") if COMMA else "."
        if re.match(r"\d{3}(?!\d)", s[m.end():]):          # English thousands group
            return "\\," if math else NNBSP
        return ","
    return re.sub(r"(?<=\d)[.,](?=\d)", rep, s)


# ---- the English-word test ---------------------------------------------------------------------
ELEMENTS = set("""H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga
Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy
Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md
No Lr D""".split())
# letters that are units, function names, state symbols or subscripts, not English words
NOT_WORDS = set("""mol mmol kmol cm mm nm pm fm km um dm ms ns ps fs min kcal cal bar mbar kbar atm
mmHg Torr eV meV keV MeV ppm rad kg mg mL ln log exp cos tan lg max lim det aq cr sln vap fus sub
trs mix sol dil rxn eq ad cd mK kK au amu pt em ex bp""".split())   # pt, em, ex, bp: TeX lengths
# ("sin" is not here: the Spanish edition writes the sine "sen", estilo_es.md R46)


def _is_elements(w):
    parts = re.findall(r"[A-Z][a-z]?", w)
    return "".join(parts) == w and all(p in ELEMENTS for p in parts)


def is_word(w):
    if not re.search(r"[a-z]{2}", w) or w in NOT_WORDS or _is_elements(w):
        return False
    return not re.fullmatch(r"[xyz]+", w)


def strip_math(s):
    mask = _math_mask(s)
    return "".join(" " if m else c for c, m in zip(s, mask))


def english_words(s):
    """The English-looking words of s outside $...$ and outside TeX commands."""
    t = re.sub(r"\\[A-Za-z]+", " ", strip_math(s))
    return [w for w in re.findall(r"[A-Za-z]+", t) if is_word(w)]


# Book-internal subscripts made of English words, which the Spanish edition replaces (estilo_es.md
# §6a: q_hot -> q_caliente, ΔS_sur -> ΔS_ent, E_a,f -> E_a,dir, k_non -> k_nocat, T_low -> T_mín, ...).
# IUPAC subscripts and those that read as Spanish (vap, fus, sub, mix, r, f, c, m, rev, ex, id, tot,
# crit, obs, cal, gas, exp, mp, unf, max, min, rel, rms) stay.
EN_SUBSCRIPTS = set("""hot cold sur low acid nonexp mean non coll full new lost tp trial upper lower meas so
left right in out cell""".split())
_SUB = re.compile(r"_\{?\s*(?:\\(?:mathrm|text|rm)\s*\{([^{}]*)\}|([A-Za-z]{2,})\b)")


def english_subscripts(s):
    """Subscripts of s that the Spanish edition writes differently (EN_SUBSCRIPTS, E_a,f, k_f)."""
    out = []
    for m in _SUB.finditer(s):
        body = (m.group(1) or m.group(2) or "").replace(" ", "")
        if body in ("a,f", "a,r") or (body in ("f", "r") and s[max(0, m.start() - 1):m.start()] == "k"):
            out.append(body)
        out += [p for p in body.split(",") if p in EN_SUBSCRIPTS]
    return out


def english_tokens(s):
    """English words and English subscripts of s (the subscripts marked with a leading _)."""
    return english_words(s) + ["_" + x for x in english_subscripts(s)]


def needs_spanish(s):
    return bool(english_words(s) or english_subscripts(s))




# ---- default Spanish for word values -------------------------------------------------------------
# A computed number word carries gender (R19): "one" is "uno" alone, "un"/"una" before a noun; the
# section module gives the form the sentence needs.
NUMBER_WORDS = {
    "zero": "cero", "one": "uno", "two": "dos", "three": "tres", "four": "cuatro", "five": "cinco",
    "six": "seis", "seven": "siete", "eight": "ocho", "nine": "nueve", "ten": "diez",
    "eleven": "once", "twelve": "doce", "thirteen": "trece", "fourteen": "catorce",
    "fifteen": "quince", "sixteen": "dieciséis", "seventeen": "diecisiete", "eighteen": "dieciocho",
    "nineteen": "diecinueve", "twenty": "veinte", "thirty": "treinta", "forty": "cuarenta",
    "fifty": "cincuenta", "hundred": "cien"}
# months lowercase (R23)
MONTHS = {"January": "enero", "February": "febrero", "March": "marzo", "April": "abril",
          "May": "mayo", "June": "junio", "July": "julio", "August": "agosto",
          "September": "septiembre", "October": "octubre", "November": "noviembre",
          "December": "diciembre"}
OTHER_WORDS = {"yes": "sí", "no": "no"}
_M = "(" + "|".join(MONTHS) + ")"


def auto_value(english):
    """A Spanish template for a word value, or None (then the section module must give one).
    Numerals and yes/no as single words, months, and dates (7 de noviembre de 1773; R23). The grammar
    of the Spanish sentence may need another form ("un", "una", "una vez"): the section module decides."""
    e = english.strip()
    low = e.lower()
    if low in NUMBER_WORDS or low in OTHER_WORDS:
        g = NUMBER_WORDS.get(low) or OTHER_WORDS[low]
        return g[0].upper() + g[1:] if e[0].isupper() else g
    if e in MONTHS:
        return MONTHS[e]
    m = re.fullmatch(_M + r" (\d{1,2}), (\d{4})", e)
    if m:
        return "#0 de %s de #1" % MONTHS[m.group(1)]
    m = re.fullmatch(_M + r" (\d{1,2}) to (\d{1,2}), (\d{4})", e)
    if m:
        return "del #0 al #1 de %s de #2" % MONTHS[m.group(1)]
    m = re.fullmatch(_M + r" (\d{4})", e)
    if m:
        return "%s de #0" % MONTHS[m.group(1)]
    return None


# ---- labels shared by many sections (figures: as matplotlib receives them; CSV: Unicode) ---------
# Keys are the English with numbers replaced by #n (see templ). Only rows marked "locked" in
# spec/strings_glossary_es.md §1 (axis titles: "Magnitud, símbolo/unidad", R52); a word whose
# Spanish depends on the figure stays with the section. Propose additions in your report.
FIG = {
    "Temperature, $T$/K": "Temperatura, $T$/K",
    "Temperature, $T$/K (logarithmic scale)": "Temperatura, $T$/K (escala logarítmica)",
    "Pressure, $p$/bar": "Presión, $p$/bar",
    "Volume, $V$/L": "Volumen, $V$/L",
    "Molar volume, $V_\\mathrm{m}$/(L mol$^{-1}$)": "Volumen molar, $V_\\mathrm{m}$/(L mol$^{-1}$)",
    "Compression factor, $Z$": "Factor de compresibilidad, $Z$",
    "Equilibrium constant, ln $K$": "Constante de equilibrio, ln $K$",
    "Time, $t$/s": "Tiempo, $t$/s",
    "Time, $t$/h": "Tiempo, $t$/h",
}
CSV = {
    "Temperature/K": "Temperatura/K",
    "Pressure/bar": "Presión/bar",
    "Volume/L": "Volumen/L",
    "Time/s": "Tiempo/s",
    "Time/h": "Tiempo/h",
}
