"""Shared helpers and shared German strings for the figures and figure texts (translations/de).

Section modules (strings/chNN_SS.py) hold the German for one section; this module holds what
many sections share: number formatting, the template mechanism, the English-word test, default
German for word values (numerals, months, dates), and labels that recur across chapters.
A section entry always wins over an entry here.

Templates: #0, #1, ... stand for the numbers of the English string, in their order of appearance.
Every number must be used exactly once, and the German may contain no other number (hard rule 1:
never type a number by hand). The numbers come out in German form: 2.90 -> 2,90; 12,400 -> 12 400
(narrow no-break space; in mathtext \\,); -1.7 -> −1,7. Inside $...$ of a figure label the decimal
comma is written {,} so that mathtext sets no space after it.
"""
import re

TODO = "TODO"            # the skeleton's marker: a string that still needs German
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
REFWORD = re.compile(r"(?:Abbildung|Abb\.|Abschnitt|Abschnitten|Gleichung|Gl\.|Tabelle|Beispiel|Kapitel|Herleitung)"
                     r"(?:\s|~| )*$")
PURE_NUMBER = re.compile(r"^[\-−+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][\-+]?\d+)?$")


def _norm(s):
    return s.replace("{,}", ",")


def de_num(s, math=False):
    """An English-formatted number in German form (digit grouping mirrors the English)."""
    s = _norm(s)
    sign = ""
    if s[:1] in ("-", MINUS):
        sign, s = MINUS, s[1:]
    whole, _, frac = s.partition(".")
    whole = whole.replace(",", "\\," if math else NNBSP)
    if frac:
        whole += ("{,}" if math else ",") + frac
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


def fill(template, nums, what="", math_aware=False):
    """Fill a German template with the English numbers, in German form; check the counts."""
    if is_todo(template):
        raise Missing(what)
    used = [int(i) for i in PH.findall(template)]
    if sorted(used) != list(range(len(nums))):
        raise ValueError("%s: the German must use each of the %d English numbers exactly once "
                         "(#0..#%d); it uses %s\n  English numbers: %s\n  German: %s"
                         % (what, len(nums), len(nums) - 1, sorted(used), nums, template))
    bare = PH.sub(" ", template)
    hand = NUM.findall(bare)
    if hand:
        raise ValueError("%s: number(s) typed by hand in the German: %s (use #n placeholders)\n"
                         "  German: %s" % (what, hand, template))
    mask = _math_mask(template) if math_aware else None

    def put(m):
        n = nums[int(m.group(1))]
        # a figure, section, equation, table or example number keeps its point (Abbildung 14.3);
        # orchestrator, 2026-11-22, after the Chapter 14 translator's report
        if REFWORD.search(template[:m.start()]):
            return n
        return de_num(n, math=bool(mask and mask[m.start()]))
    out = PH.sub(put, template)
    return re.sub(r"(?<=\d) %", NNBSP + "%", out)          # 20 % (stil_de.md §1)


def numeric_de(s, math_aware=True):
    """German number form inside a string that needs no translation (tick labels, '2.5 K',
    '$\\mathdefault{0.5}$'): decimal point -> comma ({,} in math), English groups -> thin space."""
    s = _norm(s)
    if not re.search(r"\d[.,]\d", s):
        return s
    mask = _math_mask(s) if math_aware else [False] * len(s)

    def rep(m):
        math = mask[m.start()]
        if m.group(0) == ".":
            return "{,}" if math else ","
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
mmHg Torr eV meV keV MeV ppm rad kg mg mL ln log exp sin cos tan lg max lim det aq cr sln vap fus sub
trs mix sol dil rxn eq ad cd mK kK au amu pt em ex bp""".split())   # pt, em, ex, bp: TeX lengths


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


# Book-internal subscripts made of English words, which the German edition replaces (stil_de.md
# §4a: q_hot -> q_w, ΔS_tot -> ΔS_ges, Δ_unf -> Δ_entf, E_a,f -> E_a,hin, k_obs -> k_eff, ...).
# IUPAC subscripts (vap, fus, sub, mix, r, f, c, m, rev, ex, id, max, min, rel, rms) stay.
EN_SUBSCRIPTS = set("""hot cold unf sur tot low cal gas acid exp nonexp crit mp mean obs non coll""".split())
_SUB = re.compile(r"_\{?\s*(?:\\(?:mathrm|text|rm)\s*\{([^{}]*)\}|([A-Za-z]{2,})\b)")


def english_subscripts(s):
    """Subscripts of s that the German edition writes differently (EN_SUBSCRIPTS, E_a,f, k_f)."""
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


def needs_german(s):
    return bool(english_words(s) or english_subscripts(s))


# ---- default German for word values ------------------------------------------------------------
NUMBER_WORDS = {
    "zero": "null", "one": "eins", "two": "zwei", "three": "drei", "four": "vier", "five": "fünf",
    "six": "sechs", "seven": "sieben", "eight": "acht", "nine": "neun", "ten": "zehn",
    "eleven": "elf", "twelve": "zwölf", "thirteen": "dreizehn", "fourteen": "vierzehn",
    "fifteen": "fünfzehn", "sixteen": "sechzehn", "seventeen": "siebzehn", "eighteen": "achtzehn",
    "nineteen": "neunzehn", "twenty": "zwanzig", "thirty": "dreißig", "forty": "vierzig",
    "fifty": "fünfzig", "hundred": "hundert"}
MONTHS = {"January": "Januar", "February": "Februar", "March": "März", "April": "April",
          "May": "Mai", "June": "Juni", "July": "Juli", "August": "August",
          "September": "September", "October": "Oktober", "November": "November",
          "December": "Dezember"}
OTHER_WORDS = {"yes": "ja", "no": "nein"}
_M = "(" + "|".join(MONTHS) + ")"


def auto_value(english):
    """A German template for a word value, or None (then the section module must give one).
    Numerals and yes/no as single words, months, and dates (7. November 1773). The grammar of
    the German sentence may need another form ('ein', 'einmal'): the section module decides."""
    e = english.strip()
    low = e.lower()
    if low in NUMBER_WORDS or low in OTHER_WORDS:
        g = NUMBER_WORDS.get(low) or OTHER_WORDS[low]
        return g[0].upper() + g[1:] if e[0].isupper() else g
    if e in MONTHS:
        return MONTHS[e]
    m = re.fullmatch(_M + r" (\d{1,2}), (\d{4})", e)
    if m:
        return "#0. %s #1" % MONTHS[m.group(1)]
    m = re.fullmatch(_M + r" (\d{1,2}) to (\d{1,2}), (\d{4})", e)
    if m:
        return "#0. bis #1. %s #2" % MONTHS[m.group(1)]
    m = re.fullmatch(_M + r" (\d{4})", e)
    if m:
        return "%s #0" % MONTHS[m.group(1)]
    return None


# ---- labels shared by many sections (figures: as matplotlib receives them; CSV: Unicode) ------
# Keys are the English with numbers replaced by #n (see templ). stil_de.md §7: German words,
# quantity calculus as in English, Molekül⁻¹ in units.
# Only labels whose German does not depend on the figure: axis labels and substance names.
# Words such as "liquid" (flüssig or Flüssigkeit?) stay with the section.
FIG = {
    # axis labels (used in two or more sections)
    "Temperature, $T$/K": "Temperatur, $T$/K",
    "Temperature, $T$/K (logarithmic scale)": "Temperatur, $T$/K (logarithmische Skala)",
    "Inverse temperature, #0 K/$T$": "Inverse Temperatur, #0 K/$T$",
    "Pressure, $p$/bar": "Druck, $p$/bar",
    "Volume, $V$/L": "Volumen, $V$/L",
    "Molar volume, $V_\\mathrm{m}$/(L mol$^{-1}$)": "Molares Volumen, $V_\\mathrm{m}$/(L mol$^{-1}$)",
    "Compression factor, $Z$": "Realgasfaktor, $Z$",
    "Second virial coefficient,\n$B$/(cm$^{3}$ mol$^{-1}$)":
        "Zweiter Virialkoeffizient,\n$B$/(cm$^{3}$ mol$^{-1}$)",
    "Equilibrium constant, ln $K$": "Gleichgewichtskonstante, ln $K$",
    "Time, $t$/s": "Zeit, $t$/s",
    "Time, $t$/h": "Zeit, $t$/h",
    "Energy, $E$/eV": "Energie, $E$/eV",
    "Ionization energy, $I$/eV": "Ionisierungsenergie, $I$/eV",
    "Wavelength, $\\lambda$/nm": "Wellenlänge, $\\lambda$/nm",
    "Wavenumber, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$": "Wellenzahl, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$",
    "Internuclear distance, $R$/pm": "Kernabstand, $R$/pm",
    "Distance from the nucleus, $r$/$a_0$": "Abstand vom Kern, $r$/$a_0$",
    "Distance from the nucleus, $r/a_0$": "Abstand vom Kern, $r/a_0$",
    # substances (stil_de.md §4, D6)
    "nitrogen": "Stickstoff",
    "argon": "Argon",
    "methane": "Methan",
    "ethanol": "Ethanol",
    "carbon dioxide": "Kohlenstoffdioxid",
    "hydrogen": "Wasserstoff",
    "benzene": "Benzol",
    "methanol": "Methanol",
    "cyclohexane": "Cyclohexan",
    "measured": "gemessen",
    "calculated": "berechnet",
}
SUBSTANCES = ("nitrogen", "argon", "methane", "ethanol", "carbon dioxide", "hydrogen", "benzene",
              "methanol", "cyclohexane", "measured", "calculated")
CSV = {k: FIG[k] for k in SUBSTANCES}
CSV.update({
    "Temperature/K": "Temperatur/K",
    "Pressure/bar": "Druck/bar",
    "Volume/L": "Volumen/L",
    "Time/s": "Zeit/s",
    "Time/h": "Zeit/h",
    "Energy/eV": "Energie/eV",
    "Molecule": "Molekül",
})
