"""Generate the data collections of the back matter from registry/data.json.

Usage:
  python -I compute/make_data.py             writes src/data.tex (both editions)
  python -I compute/make_data.py --files DIR  also writes DIR/registry.csv and DIR/registry.json
                                              (the HTML edition's download of the whole registry)

The data collections are organized by substance (formatting.md, section 1, item 7; OS,
2026-11-15): one card per substance the book uses, with every value the book's compute scripts
read for it, its unit, its source (short form; full forms in the list of sources) and the
sections that use it; then a few comparison tables; then the list of sources. Every number comes
from the registry. Rounding happens only in the comparison tables, by the rules of
formatting.md, section 7.

"Used in" is found by reading each section's compute script (compute/chNN/chNN_SS*.py) the way
tools/book_map.py does: a registry entry counts as used when the script names the entry's key and
the property's key as string literals (or as a dotted path such as species.H2O.molar_mass in its
docstring). This can over-count a property that the script names for another substance; it never
misses a property read through species("X", "prop"). In a sandbox (short_book.json present) the
scripts and section numbers are read from the full book, ../../book.
"""
import csv
import io
import json
import math
import os
import re
import sys
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP

sys.stdout.reconfigure(encoding="utf-8")
BOOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FULL = BOOK
if os.path.exists(os.path.join(BOOK, "short_book.json")):
    cand = os.path.normpath(os.path.join(BOOK, "..", "..", "book"))
    if os.path.exists(os.path.join(cand, "src", "book_body.tex")):
        FULL = cand
with open(os.path.join(BOOK, "registry", "data.json"), encoding="utf-8") as f:
    DATA = json.load(f)
PROBLEMS = []


def problem(path, text):
    PROBLEMS.append("%s: %s" % (path, text))


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


# ---------------------------------------------------------------- where each value is used
BLOCKS = ("constants", "standards", "species", "materials", "nuclides", "kinetics", "atomic_data",
          "history")


def section_numbers():
    """{script stem chNN_SS: section number "N.S"} in book order (src/chNN.tex input order)."""
    body = re.sub(r"(?<!\\)%.*", "", read(os.path.join(FULL, "src", "book_body.tex")))
    out = {}
    for c in re.findall(r"\\input\{src/ch(\d\d)\}", body):
        stems = re.findall(r"\\input\{src/(ch%s_\d\d)\}" % c, read(os.path.join(FULL, "src", "ch%s.tex" % c)))
        for k, st in enumerate(stems, 1):
            out[st] = "%d.%d" % (int(c), k)
    return out


def used_by(code):
    """Registry paths (block, entry, property or None) that one compute script names."""
    lits = set(re.findall(r"[\"']([^\"'\\\n]{1,80})[\"']", code))
    dotted = set(re.findall(r"\b(%s)\.([A-Za-z0-9_+^\-]+)(?:\.([A-Za-z0-9_.]+))?" % "|".join(BLOCKS), code))
    sp = DATA["species"]
    # one-letter species keys (atoms C, H, O) count only where read as species("C", ...) or
    # ["species"]["C"], or listed beside other species keys ("C", "H", "CH4"); elsewhere such
    # strings are usually coefficient names (Shomate A-H) or plot labels (as in tools/book_map.py)
    listed = set()
    for m in re.finditer(r"[\(\[\{]\s*((?:[\"'][^\"'\n]{1,30}[\"']\s*[,:]?\s*){2,})[\)\]\}]", code):
        items = re.findall(r"[\"']([^\"'\n]{1,30})[\"']", m.group(1))
        if any(len(k) > 1 and k in sp for k in items):
            listed |= {k for k in items if k in sp}
    out = set()
    for blk in BLOCKS:
        for key, ent in DATA[blk].items():
            if key.startswith("_"):
                continue
            named = any(d[0] == blk and d[1] == key for d in dotted)
            if key in lits and (len(key) > 1 or blk != "species" or key in listed or re.search(
                    r"species\(\s*[\"']%s[\"']|\[\"species\"\]\[[\"']%s[\"']" % (re.escape(key), re.escape(key)),
                    code)):
                named = True
            if not named:
                continue
            if not isinstance(ent, dict) or "value" in ent or "source" in ent:
                out.add((blk, key, None))
                continue
            for p in ent:
                if not p.startswith("_") and (p in lits or (blk, key, p) in {(d[0], d[1], d[2].split(".")[0])
                                                                               for d in dotted if d[2]}):
                    out.add((blk, key, p))
    if "gas_constant(" in code:  # registry.gas_constant() reads k_B and N_A
        out |= {("constants", "k_B", None), ("constants", "N_A", None)}
    return out


def secsort(s):
    return tuple(int(x) for x in s.split("."))


SYMBOLS = set("""H D He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga
Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb
Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu""".split())


def atoms_named(code):
    """Atoms whose row of the ionization-energy table a script reads: the spectrum name ("Ag I")
    as a literal, or the symbol in a literal list of two or more element symbols."""
    out = set(re.findall(r"[\"']([A-Z][a-z]?) I[\"']", code))
    for m in re.finditer(r"[\(\[\{]\s*((?:[\"'][A-Za-z]{1,2}[\"']\s*,\s*)+[\"'][A-Za-z]{1,2}[\"']\s*,?\s*)[\)\]\}]", code):
        items = re.findall(r"[\"']([A-Za-z]{1,2})[\"']", m.group(1))
        if all(k in SYMBOLS for k in items):
            out |= set(items)
    return out


SEC = section_numbers()
USED = defaultdict(set)
IE_USED = defaultdict(set)
for c in sorted({st[:4] for st in SEC}):
    d = os.path.join(FULL, "compute", c)
    if not os.path.isdir(d):
        continue
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".py") and fn[:7] in SEC:
            code = read(os.path.join(d, fn))
            uses = used_by(code)
            for u in uses:
                USED[u].add(SEC[fn[:7]])
            if ("atomic_data", "ionization_energies_asd", None) in uses:
                for a in atoms_named(code):
                    IE_USED[a].add(SEC[fn[:7]])


def used_in(blk, key, prop=None):
    return sorted(USED.get((blk, key, prop), ()), key=secsort)


# ---------------------------------------------------------------- LaTeX helpers
def tex(s):
    s = str(s)
    rep = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_", "$": r"\$",
           "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(rep.get(ch, ch) for ch in s)


URL = re.compile(r"https?://(?:[^\s;,()]|\([^\s()]*\))+")


def quotes(s):
    """US double quotation marks for the registry's single-quoted titles (style_guide.md 7a);
    apostrophes inside words (Henry's) stay."""
    return re.sub(r"(?<![A-Za-z0-9])'((?:[^']|'(?=[A-Za-z]))*?)'(?![A-Za-z])", "``\\1''", s)


def tex_source(s):
    """Source text with its URLs as \\url{...} (never inside a macro argument)."""
    s = s.replace("\u00c2\u00b1", "\u00b1")  # mojibake in one registry source
    out, pos = [], 0
    for m in URL.finditer(s):
        out.append(quotes(tex(s[pos:m.start()])))
        url = m.group(0).rstrip(".")
        out.append(r"\url{%s}" % url.replace("%", r"\%").replace("#", r"\#"))
        pos = m.start() + len(url)
    out.append(quotes(tex(s[pos:])))
    return "".join(out)


ELEM = re.compile(r"([A-Z][a-z]?)(\d*)")


def is_formula(key):
    m = re.match(r"^((?:[A-Z][a-z]?\d*)+)(\^?(\d*)([+-]))?$", key)
    return bool(m) and all(el in SYMBOLS for el, _ in ELEM.findall(m.group(1)))


def formula(key):
    """A formula key (H2O, CO3^2-, Zn^2+, OH-, H2+) as LaTeX text with sub- and superscripts."""
    m = re.match(r"^((?:[A-Z][a-z]?\d*)+)(\^?(\d*)([+-]))?$", key)
    if not m or not is_formula(key):
        return None
    body = ELEM.sub(lambda e: e.group(1) + ("$_{%s}$" % e.group(2) if e.group(2) else ""), m.group(1))
    if m.group(2):
        body += "$^{%s}$" % ((m.group(3) or "") + m.group(4))
    return body.replace("$$", "")


def isotope(a, x):
    """A mass-number prescript through the book's macro \\isotope{A}{X}, which works in text and
    math mode (2026-11-21, item 3 of pass 20): never $^{13}$C typed by hand."""
    return r"\isotope{%s}{%s}" % (a, x)


def isotopologue(s):
    """An isotopologue as the registry names it (H35Cl, 12C16O, 14N2, 16O1H, 1H2+, HD) as LaTeX
    text: digits before an element symbol are its mass number, digits after it (at the end) the
    count (PC-208, 2026-11-21)."""
    m = re.match(r"^((?:\d*[A-Z][a-z]?)+\d*)([+-]?)$", s)
    if not m:
        return None
    out = []
    for mass, el, n in re.findall(r"(\d+(?=[A-Z]))?([A-Z][a-z]?)(\d+(?![\dA-Za-z]))?", m.group(1)):
        if el not in SYMBOLS:
            return None
        out.append((isotope(mass, el) if mass else el) + ("$_{%s}$" % n if n else ""))
    return ("".join(out) + ("$^{%s}$" % m.group(2) if m.group(2) else "")).replace("$$", "")


def elements(key):
    m = re.match(r"^((?:[A-Z][a-z]?\d*)+)(\^?(\d*)([+-]))?$", key)
    if not m or not is_formula(key):
        return None
    out = defaultdict(int)
    for el, n in ELEM.findall(m.group(1)):
        out[el] += int(n or 1)
    charge = 0
    if m.group(2):
        charge = int(m.group(3) or 1) * (1 if m.group(4) == "+" else -1)
    return dict(out), charge


def hill_key(key):
    """Sort key in Hill order: C, then H, then the other elements alphabetically (no C: all
    alphabetical); a neutral formula before its ions."""
    el = elements(key)
    if el is None:
        return (1, key.lower())
    counts, charge = el
    first = [e for e in ("C", "H") if e in counts] if "C" in counts else []
    order = first + sorted(e for e in counts if e not in first)
    return (0, tuple((e, counts[e]) for e in order), abs(charge), charge)


def reaction(s):
    """A half-reaction string (Pb2+(aq) + 2e- -> Pb(s)) as one inline formula, written as the
    chapters write it: $\\mathrm{Pb^{2+}(aq)}+2\\,\\mathrm{e^-}\\rightarrow\\mathrm{Pb(s)}$
    (PC-813, 2026-11-22: v1 set text with separate math scripts and a separate math arrow, so the
    MathML split each species and the reaction into pieces)."""
    out = []
    for tok in s.split():
        if tok == "->":
            out.append(r"\rightarrow")
            continue
        if tok == "+":
            out.append("+")
            continue
        m = re.match(r"^(\d*)([A-Za-z0-9]+?)(\d?[+-])?(\([a-z]+\))?$", tok)
        if not m:
            out.append(r"\text{%s}" % tex(tok))
            problem("materials.standard_electrode_potentials", "half-reaction token %r not parsed" % tok)
            continue
        coef, body, charge, phase = m.groups()
        if body == "e":
            txt = "e"
        else:
            if charge and len(charge) == 2 and not re.match(r"^[A-Z][a-z]?$", body):
                body, charge = body + charge[0], charge[1]   # MnO4- is MnO4 with charge -
            txt = ELEM.sub(lambda e: e.group(1) + ("_{%s}" % e.group(2) if e.group(2) else ""), body)
        if charge:
            txt += ("^%s" % charge) if len(charge) == 1 else ("^{%s}" % charge)
        out.append((coef + r"\," if coef else "") + r"\mathrm{%s%s}" % (txt, phase or ""))
    # two math pieces split before the arrow, as formatting.md asks for inline chains, so the
    # longest row (PbO2) can wrap on a 320 px screen (build flag fmbm B2)
    s = "".join(out)
    if r"\rightarrow" not in s:
        return "$%s$" % s
    lhs, rhs = s.split(r"\rightarrow", 1)
    return r"$%s$ ${}\rightarrow%s$" % (lhs, rhs)


def config(s):
    """ASD ground configuration (1s2.2s2.2p) as LaTeX (1s$^2$2s$^2$2p)."""
    return "".join(re.sub(r"^(\d+[spdfg])(\d*)$", lambda m: m.group(1) + ("$^{%s}$" % m.group(2) if m.group(2) else ""), p)
                   for p in s.split("."))


# ---------------------------------------------------------------- numbers and units
def number_text(v, entry=None):
    """The registry value as a plain decimal string for \\num, keeping digits the source printed
    (trailing zeros) when the registry's 'printed' field holds the same number."""
    if entry and isinstance(entry.get("printed"), str) and isinstance(v, (int, float)):
        for tok in re.findall(r"[-\u2212]?\d[\d ]*(?:\.\d[\d ]*)?(?:[eE][-+]?\d+)?", entry["printed"]):
            t = tok.replace(" ", "").replace("\u2212", "-")
            try:
                if float(t) == float(v) and ("." in t or "e" in t.lower()):
                    return t
            except ValueError:
                pass
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, int):
        return str(v)
    r = repr(float(v))
    if "e" in r:
        mant, ex = r.split("e")
        r = "%se%d" % (mant, int(ex))
    return r


def decimals(t):
    t = t.lower().split("e")[0]
    return len(t.split(".")[1]) if "." in t else 0


def rounded(v, entry=None, places=1):
    """Round to `places` decimals (formatting.md 7), never adding digits the registry lacks."""
    t = number_text(v, entry)
    if "e" in t.lower() or decimals(t) <= places:
        return t
    return str(Decimal(t).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP))


UNIT_BASE = {"J": r"\joule", "K": r"\kelvin", "mol": r"\mole", "g": r"\gram", "m": r"\metre",
             "s": r"\second", "Pa": r"\pascal", "W": r"\watt", "L": r"\litre", "bar": r"\bar",
             "eV": r"\electronvolt", "angstrom": r"\angstrom", "degree": r"\degree",
             "degC": r"\degreeCelsius", "N": r"\newton", "V": r"\volt", "Hz": r"\hertz",
             "nm": r"\nano\metre"}
UNIT_PREFIX = {"k": r"\kilo", "m": r"\milli", "u": r"\micro", "c": r"\centi", "M": r"\mega",
               "n": r"\nano", "p": r"\pico"}
UNIT_RAW = {"D": r"D", "atm": "atm", "cal_th": r"$\mathrm{cal_{th}}$", "a": "a", "hartree": r"$E_\mathrm{h}$"}


def unit_tex(u, path="?"):
    """Registry unit string -> ('si', siunitx macros) | ('raw', LaTeX text) | ('none', '')."""
    if u is None:
        return ("none", "")
    u0 = u
    u = re.sub(r"\s*\(.*$", "", u).split(",")[0].strip()
    # before the empty-unit test, which the parenthesis cut above turns this unit into
    # (PC-357, 2026-11-21: the Debye-Hueckel slope printed without its unit)
    if u0.startswith("(kg mol-1)^(1/2)"):
        return ("raw", r"$(\mathrm{kg\,mol^{-1}})^{1/2}$")
    if u0.startswith("angstrom^3"):  # polarizability volume (NEW-bm-1, 2026-11-21: printed as raw text)
        return ("si", r"\cubic\angstrom")
    if u in ("", "1", "dimensionless"):
        return ("none", "")
    si, raw, ok = [], [], True
    for tok in u.split():
        m = re.match(r"^([A-Za-z_]+?)(-?\d+)?$", tok)
        if not m:
            ok = False
            break
        name, ex = m.group(1), int(m.group(2) or 1)
        if name in UNIT_RAW:
            raw.append((UNIT_RAW[name], ex))
            continue
        if name in UNIT_BASE:
            mac = UNIT_BASE[name]
        elif name[:1] in UNIT_PREFIX and name[1:] in UNIT_BASE:
            mac = UNIT_PREFIX[name[:1]] + UNIT_BASE[name[1:]]
        else:
            ok = False
            break
        p = {1: "", -1: r"\per", 2: "", -2: r"\per", 3: "", -3: r"\per"}.get(ex)
        s = {1: "", -1: "", 2: r"\squared", -2: r"\squared", 3: r"\cubed", -3: r"\cubed"}.get(ex)
        if p is None:
            ok = False
            break
        si.append(p + mac + s)
    if ok and not raw:
        return ("si", "".join(si))
    if ok and raw and not si:
        return ("raw", " ".join(r if e == 1 else "%s$^{%d}$" % (r, e) for r, e in raw))
    if ok:  # mixed: write the whole unit as upright math
        pass
    parts = []
    for tok in u.split():
        m = re.match(r"^([A-Za-z_]+?)(-?\d+)?$", tok)
        if not m:
            problem(path, "unit %r not understood" % u0)
            return ("raw", tex(u0))
        name, ex = m.group(1), m.group(2)
        name = {"cal_th": r"cal_{th}", "u": r"\mu ", "um": r"\mu m", "uPa": r"\mu Pa"}.get(name, name)
        parts.append(name + ("^{%s}" % ex if ex and ex != "1" else ""))
    return ("raw", r"$\mathrm{%s}$" % r"\,".join(parts))


def parse_unc(entry, vtext):
    """Numeric uncertainty as printed by the registry, or None."""
    u = entry.get("uncertainty")
    if not isinstance(u, str):
        return None
    s = u.strip()
    if re.match(r"^(printed|range|exact|standard uncertainty in the last digits)", s):
        if s.startswith("standard uncertainty in the last digits") and isinstance(entry.get("printed"), str):
            m = re.search(r"(\d[\d.]*)\((\d+)\)", entry["printed"].replace(" ", ""))
            if m:
                n = decimals(m.group(1))
                return format(Decimal(m.group(2)).scaleb(-n), "f")
        return None
    m = re.match(r"^(?:\u00b1|\+/-|\+-)?\s*(\d+(?:\.\d+)?(?:[eE]-?\d+)?)", s)
    if not m or float(m.group(1)) == 0:
        return None
    return m.group(1)


def value_tex(v, entry, unit, path, unc=True, places=None):
    """\\SI{value}{unit} (or \\num with a raw unit), with the registry's uncertainty."""
    t = number_text(v, entry) if places is None else rounded(v, entry, places)
    kind, ut = unit_tex(unit, path)
    u = parse_unc(entry, t) if unc else None
    if u and "e" not in t.lower() and "e" not in u.lower() and decimals(u) > decimals(t):
        # the source printed the value to the uncertainty's last digit (158.100 +- 0.003);
        # the registry's float dropped the trailing zeros
        t = format(Decimal(t).quantize(Decimal(1).scaleb(-decimals(u))), "f")
    if kind == "si":
        return (r"\num{%s}~$\pm$ \SI{%s}{%s}" % (t, u, ut)) if u else (r"\SI{%s}{%s}" % (t, ut))
    tail = ("~" + ut) if ut else ""
    return ((r"\num{%s}~$\pm$ \num{%s}" % (t, u)) if u else (r"\num{%s}" % t)) + tail


# ---------------------------------------------------------------- sources: short form and full form
SRC_RULES = [
    (r"^CODATA Key Values", "CODATA"),
    (r"^CODATA 20\d\d|SI defining constant", "CODATA 2022"),
    (r"^NIST-JANAF", "JANAF"),
    (r"'Constants of diatomic molecules'", "Huber 1979"),
    (r"Thermophysical Properties of Fluid Systems", "WebBook"),
    (r"^NIST Chemistry WebBook", "WebBook"),
    (r"Computational Chemistry Comparison and Benchmark", "CCCBDB"),
    (r"NIST Atomic Spectra Database|NIST ASD", "ASD"),
    (r"Robie and B\. S\. Hemingway", "USGS 2131"),
    (r"IUBMB-IUPAC", "IUBMB 1994"),
    (r"^NIST Atomic Weights and Isotopic", "NIST masses"),
    (r"CIAAW", "CIAAW"),
    (r"Handbook of Basic Atomic Spectroscopic Data", "NIST SRD 108"),
    (r"^IAPWS (R\d+)", None),   # IAPWS release number
    (r"NIST teqp", "teqp"),
    (r"PhotochemCAD", "PhotochemCAD"),
    (r"Cologne Database for Molecular Spectroscopy", "CDMS"),
    (r"^BioNumbers", "BioNumbers"),
    (r"^NIST Standard Reference Material 39j", "NIST SRM 39j"),
    (r"^PDBj", "PDBj"),
    (r"^convention:", "convention"),
    (r"^U\.S\. Geological Survey, Office of Water Quality", "USGS memo"),
    (r"^Holz, Heil and Sacco", "Holz 2000"),
    (r"^DO = D\. Donadio", "Donadio 2025"),
    (r"^OIML R 22", "OIML R 22"),
    (r"^LNE-LNHB/CEA", "LNHB"),
    # 2026-11-21 (NEW-bm-3): the author rule cut "NUBASE2020: F. G." out of the citation
    (r"^NUBASE2020", "NUBASE2020"),
    (r"^IAEA Nuclear Data Section", "IAEA Nuclear Data"),   # the tags v1 printed, now by rule
    (r"^FPbase", "FPbase"),
    (r"^USGS PHREEQC distribution, database file wateq4f", "WATEQ4F"),   # Section 8.3, version 2
    (r"^BIPM, Consultative Committee for Thermometry", "BIPM ITS-90"),   # Section 6.3, version 2
]


def short_source(src, entry):
    for pat, tag in SRC_RULES:
        m = re.search(pat, src)
        if m:
            return tag or ("IAPWS " + m.group(1))
    m = re.match(r"^(?:measured by )?((?:[A-Z][a-z]?\.(?:-[A-Z][a-z]?\.)?\s+)+)([A-Z][A-Za-z'\-]+(?:\s(?:de|van|von|der)\s[A-Z][a-z]+)?)", src)
    y = re.search(r"\((?:[^()]*?\s)?((?:18|19|20)\d\d)\)", src) or re.search(r"\b((?:18|19|20)\d\d)\b", src)
    if m and y:
        return "%s %s" % (m.group(2), y.group(1))
    ts = entry.get("table_source", "")
    if ts and len(ts) <= 24:
        return ts
    words = re.split(r"[,;(]", src)[0].split()
    tag = " ".join(words[:3])
    problem(entry.get("_path", "?"), "source has no short form rule; tagged %r" % tag)
    return tag


FULL_EXTRACT = {  # short form: (the citation inside the registry's source text, how to print it)
    "Huber 1979": (r"Huber and Herzberg, Constants of Diatomic Molecules \([^)]*\), doi:[^\s)]+",
                   "%s; data as tabulated in the NIST Chemistry WebBook, SRD 69, "
                   "``Constants of diatomic molecules'', https://webbook.nist.gov"),
    # 2026-11-21: two Atkinson 2004 sources (cross section, quantum yield) share only the name;
    # the one with the full author list and title stands for both
    "Atkinson 2004": (r"R\. Atkinson, D\. L\. Baulch.*?data sheet I\.A1\.12 '[^']*'", "%s"),
}
# Workflow notes in the registry's sources (what was opened, how it was read) stay in the
# registry but are not printed (D51, approved; 2026-11-21): readers need the citation, the check
# record belongs to the process record
WORKFLOW = [
    r"\s*\((?:paywalled, not read|metadata checked on Crossref|not opened: [^()]*)\)",
    r";\s*neither primary paper was opened \(not open access\)",
    r";\s*the ACS page was not reachable \(bot check\)",
    r";\s*read from the page image(?: rendered at \d+ dpi)?",
    r";\s*page images read",
    r";\s*every row read from page images at [^;]*",
    r";\s*'couple' is the row label as printed[^;]*",   # the registry's own field names (Bratsch)
    r";\s*text layer of the scan read [^;]*",
    r"\s*\(PDF page = printed page [+-] ?\d+\)",          # a page offset for the reader of the PDF
    r",\s*p\. \d+ of \d+, helium vapour-pressure relations: .*$",   # the check record of the 6.3 entry
]


def printed_source(s):
    for pat in WORKFLOW:
        s = re.sub(pat, "", s)
    return s


def full_sources(by_tag):
    """One full form per short form, in the registry's own words: a single source as it stands;
    several (pages of one database, tables of one paper) as the part common to all of them, cut
    at a clause, with the site they share."""
    out = {}
    for tag, srcs in by_tag.items():
        srcs = sorted(set(srcs))
        if len(srcs) == 1:
            out[tag] = srcs[0]
            continue
        # the first source that holds the citation (2026-11-21: v1 tried only the first source in
        # sort order, so Huber 1979 printed the WebBook home page alone, PC-868)
        m = [x for x in (re.search(FULL_EXTRACT[tag][0], s) for s in srcs) if x] if tag in FULL_EXTRACT else []
        if m:
            out[tag] = FULL_EXTRACT[tag][1] % m[0].group(0)
            continue
        pre = os.path.commonprefix(srcs)
        whole = all(len(s) == len(pre) or not s[len(pre)].isalnum() for s in srcs)
        cut = max(pre.rfind(", "), pre.rfind("; "))
        full = pre[:cut] if cut > 20 else (pre if whole else re.sub(r"[\s,;(]*\S*$", "", pre))
        while full.count("(") > full.count(")"):  # a parenthesis opened but closed after the cut
            full = full[:full.rfind("(")].rstrip(" ,;")
        full = full.rstrip(" ,;")
        if len(full) < 12:
            problem("sources", "short form %r: no common full form; used the first source" % tag)
            full = srcs[0]
        firsts = [URL.findall(s)[0].rstrip(".") for s in srcs if URL.search(s)]
        hosts = {re.match(r"https?://([^/\s]+)", u).group(1) for u in firsts}
        if not URL.search(full) and firsts:
            if len(set(firsts)) == 1:
                full += ", " + firsts[0]
            elif len(hosts) == 1:
                full += ", https://%s" % hosts.pop()
        out[tag] = full
    # PC-866, PC-867 (2026-11-22): where several pages of one database share a short name, the full
    # form linked the bare host (physics.nist.gov) or one raw catalog file; link the dataset's own
    # page instead (each opened and checked on 2026-11-22; the registry keeps every per-value link)
    for tag, link in DATASET_LINKS.items():
        if tag in out:
            out[tag] = re.sub(r"[,;]?\s*(?:catalog file\s+)?https?://\S+$", "", out[tag]).rstrip(" ,;") + ", " + link
        else:
            problem("sources", "dataset link for %r has no source in the cards" % tag)
    return out


DATASET_LINKS = {
    "NIST masses": "https://physics.nist.gov/Comp",   # NIST's short link to the database page (one long word overran the column)
    "NIST SRD 108": "https://www.nist.gov/pml/handbook-basic-atomic-spectroscopic-data",
    "LNHB": "https://www.lnhb.fr/home/nuclear-data/nuclear-data-table/",
    "IAEA Nuclear Data": "https://nds.iaea.org/relnsd/vcharthtml/VChartHTML.html",
    "CDMS": "entry documentation https://cdms.astro.uni-koeln.de/cgi-bin/cdmsinfo?file=e028503.cat",
}


# ---------------------------------------------------------------- quantity labels
PHASE = {"g": "g", "l": "l", "s": "s", "aq": "aq", "diamond": "diamond", "liquid": "l"}
SRC_WORDS = {"cccbdb", "asd", "nist", "handbook", "iapws", "sw", "webbook", "sander", "kestin", "jasper",
             "james", "photochemcad", "cdms", "archer", "prickett", "holz", "fernandez", "pohl", "benson",
             "krause", "huber", "herzberg", "oiml", "onuk", "bionumbers", "swaminathan", "irikura",
             "usgs", "srm39j", "hamer", "wu", "goldberg", "nuttall", "rj1938", "xray", "vs", "hs", "interlab",
             "measured", "calc", "R10"}
BASE = [  # (key prefix, label); the longest matching prefix wins
    ("molar_mass", r"Molar mass, $M$"),
    ("dHf_prime", r"$\Delta_\mathrm{f}H'^\circ$"), ("dGf_prime", r"$\Delta_\mathrm{f}G'^\circ$"),
    ("dHf", r"$\Delta_\mathrm{f}H^\circ$"), ("dGf", r"$\Delta_\mathrm{f}G^\circ$"),
    ("dHc", r"$\Delta_\mathrm{c}H^\circ$"), ("S", r"$S_\mathrm{m}^\circ$"),
    ("dHvap", r"$\Delta_\mathrm{vap}H$"), ("dHfus", r"$\Delta_\mathrm{fus}H$"), ("dHsub", r"$\Delta_\mathrm{sub}H$"),
    ("Tc", r"Critical temperature, $T_\mathrm{c}$"), ("pc", r"Critical pressure, $p_\mathrm{c}$"),
    ("rhoc", "Critical amount density"),
    ("T_triple", "Triple-point temperature"), ("p_triple", "Triple-point pressure"),
    ("T_sublimation", "Sublimation temperature"), ("Vm", r"$V_\mathrm{m}$"),
    ("cp_liquid", r"$C_{p,\mathrm{m}}$"), ("cp", r"$C_{p,\mathrm{m}}$"), ("cv", r"$C_{V,\mathrm{m}}$"),
    ("jt_coefficient", r"$\mu_\mathrm{JT}$"), ("viscosity", r"Viscosity, $\eta$"),
    ("thermal_conductivity", r"Thermal conductivity, $\kappa$"),
    ("self_diffusion", r"Self-diffusion coefficient, $D$"),
    ("diffusion_3He_4He", r"Diffusion coefficient, helium isotopes"),
    ("diffusion_water", "Diffusion coefficient in water"),
    ("diffusion_saline", "Diffusion coefficient in saline"),
    ("henry_solubility", "Henry's law solubility in water"),
    ("bond_length", "Bond length"), ("bond_angle", "Bond angle"), ("dipole_moment", "Dipole moment"),
    ("ionization_energy", "Ionization energy"), ("electron_affinity", "Electron affinity"),
    ("zpe", "Zero-point energy, as wavenumber"),
    ("contact_angle_clean_glass", "Contact angle on clean glass"),
    ("contact_angle_glass", "Contact angle on glass"),
    ("ice_enthalpy_triple_point", "Specific enthalpy of ice at the triple point"),
    ("ice_zero_point_entropy", "Specific entropy of ice at absolute zero"),
    ("ice_residual_entropy", "Residual entropy of ice"),
    ("debye_huckel_A", "Debye--H\u00fcckel constant"),
    ("partial_molar_volume_inf", "Partial molar volume at infinite dilution"),
    ("massic_energy_combustion", "Massic energy of combustion"),
    ("liquid_density", "Density of the liquid"),
    ("line_6328", "Red laser line, wavelength in air"),
    ("K_alpha1_xray", r"K$\alpha_1$ X-ray wavelength"),
    ("Tm", "Unfolding midpoint temperature"), ("dH_unfold", "Enthalpy of unfolding"),
    ("dCp_unfold", "Heat capacity of unfolding"),
    ("eos", "Gas constant of the equation of state"),
    ("relative_atomic_mass", "Relative atomic mass"), ("isotopic_composition", "Isotopic abundance"),
    ("half_life", r"Half-life, $t_{1/2}$"),
]
DIATOMIC = {"omega_e": r"Harmonic wavenumber, $\tilde{\nu}$", "omega_e_x_e": r"Anharmonicity, $x_\mathrm{e}\tilde{\nu}$",
            # B_e and the bracketed v = 0 value named apart (PC-208, 2026-11-21)
            "omega_e_y_e": "Second anharmonic term", "B_e": r"Rotational constant, $\tilde{B}_\mathrm{e}$",
            "B_bracketed": r"Rotational constant, $\tilde{B}_0$ (lowest vibrational level)",
            "alpha_e": "Vibration--rotation constant",
            "gamma_e": "Second vibration--rotation constant",   # B_v term in (v + 1/2)^2 (NEW-bm-1)
            "D_centrifugal_bracketed": r"Centrifugal distortion, $\tilde{D}$ (lowest vibrational level)",
            "D_e_centrifugal": r"Centrifugal distortion, $\tilde{D}$",
            "beta_e": r"Vibrational change of $\tilde{D}$", "r_e": r"Equilibrium bond length, $r_\mathrm{e}$",
            "T_e": "Electronic term", "wavelength": r"Absorption maximum, $\lambda$",
            "lambda_max": r"Absorption maximum, $\lambda$",
            "epsilon": r"Molar absorption coefficient, $\varepsilon$",
            "epsilon_max": r"Molar absorption coefficient, $\varepsilon$"}
GOLDBERG = {"pK": (r"p$K$ of ionization", None), "dG_r": (r"$\Delta_\mathrm{r}G^\circ$ of ionization", "kJ mol-1"),
            "dH_r": (r"$\Delta_\mathrm{r}H^\circ$ of ionization", "kJ mol-1"),
            "dCp_r": (r"$\Delta_\mathrm{r}C_p^\circ$ of ionization", "J K-1 mol-1")}
BONDS = {("C2H4", "CC"): r"C=C", ("C2H2", "CC"): r"C$\equiv$C"}


def atoms_text(s):
    return "--".join(re.findall(r"[A-Z][a-z]?", s))


def kelvin_stated(n, entry):
    """The temperature that a key token such as 298K stands for, as the entry's conditions state
    it: 298.15 K, or 25 degC where the source gives Celsius (PC-205, 2026-11-21: v1 printed the
    key's 298 K where 30 of 31 entries say T = 298.15 K)."""
    c = entry.get("conditions") or ""
    for m in re.finditer(r"(\d+(?:\.\d+)?) K\b", c):
        if int(float(m.group(1))) == int(n):
            return r"\SI{%s}{\kelvin}" % m.group(1)
    zero = DATA["standards"]["T_celsius_zero"]["value"]
    for m in re.finditer(r"(\d+(?:\.\d+)?) degC", c):
        if int(float(m.group(1)) + zero) == int(n):
            return r"\SI{%s}{\degreeCelsius}" % m.group(1)
    return r"\SI{%s}{\kelvin}" % n


def conditions(tokens, entry):
    out = []
    T = entry.get("T") if isinstance(entry.get("T"), (int, float)) else None
    for t in tokens:
        m = re.match(r"^(\d+)(K|C|bar|atm)$", t)
        if m:
            if m.group(2) == "K" and T is not None:
                continue
            if m.group(2) == "K":
                out.append(kelvin_stated(m.group(1), entry))
                continue
            out.append({"C": r"\SI{%s}{\degreeCelsius}", "bar": r"\SI{%s}{\bar}",
                        "atm": r"%s~atm"}[m.group(2)] % m.group(1))
        elif t in PHASE:
            # PC-204 (2026-11-22): a solid that the registry names as graphite says so, as the
            # diamond rows do; the allotrope decides the input (Section 5.3)
            if t == "s" and "diamond" not in tokens and "graphite" in (entry.get("conditions") or ""):
                out.append("s, graphite")
                continue
            out.append(PHASE[t])
        elif t == "triple" or t == "point":
            if "triple point" not in out:
                out.append("triple point")
    if T is not None:
        out.insert(0, r"\SI{%s}{\kelvin}" % number_text(T))
    return out


def label(sp, prop, entry):
    best = ""
    for pre, lab in BASE:
        if (prop == pre or prop.startswith(pre + "_")) and len(pre) > len(best):
            best, text = pre, lab
    if not best:
        return None
    rest = [t for t in prop[len(best):].split("_") if t]
    if best == "bond_length" or best == "bond_angle":
        at = rest[0] if rest else ""
        if best == "bond_length" and "equilibrium structure r_e" in (entry.get("conditions") or ""):
            text = r"Equilibrium bond length, $r_\mathrm{e}$"   # only where the registry says r_e (PC-208)
        el = elements(sp)
        if best == "bond_length" and el and sum(el[0].values()) == 2:
            return text
        return "%s, %s" % (text, BONDS.get((sp, at), atoms_text(at)))
    if best in ("dHf", "dGf", "dHc", "S", "dHf_prime", "dGf_prime") and rest[:1] == ["0"]:
        rest = ["0K"] + rest[1:]
    elif best in ("dHf", "dGf", "dHc", "S", "dHf_prime", "dGf_prime") and rest[:1] == ["298"]:
        rest = rest[1:]
    if best == "dHvap" and not rest:
        m = re.search(r"T = ([\d.]+) K", entry.get("conditions", ""))
        if m:
            return r"%s (\SI{%s}{\kelvin})" % (text, m.group(1))
    if best == "cp_liquid":
        rest = ["l"] + rest
    if best == "cp" and rest[:1] == ["298"]:
        rest = rest[1:]
    if best == "S" and rest[:2] == ["s", "diamond"]:
        rest = ["s", "diamond"] + rest[2:]
    cond = conditions([t for t in rest if t not in SRC_WORDS], entry)
    if best == "dHf" and rest and rest[0] == "0K":
        cond = [c for c in cond]
    if rest[:1] == ["0K"]:
        cond = ["g", r"\SI{0}{\kelvin}"] if "g" in rest else [r"\SI{0}{\kelvin}"]
    if not cond:
        return text
    if text.endswith("$") and len(text) < 40 and "," not in text:
        return "%s(%s)" % (text, ", ".join(cond))
    return "%s (%s)" % (text, ", ".join(cond))


# ---------------------------------------------------------------- curated labels (NEW-bm-1)
# 2026-11-21 (NEW-bm-1, with PC-205-PC-210, PC-356-PC-362, PC-823-PC-826): v1 turned the registry
# key of every tabulated or non-scalar entry into words, which printed raw keys (k1\_liquid),
# source names ("H1 nmr fulmer") and "PKw". Every such row now takes its label from this table,
# written from the entry's conditions, unit and notes, and a row with neither a curated nor a
# rule-based label (BASE, DIATOMIC, GOLDBERG above) stops the build. Keys: "block.entry.property"
# or "block.*.property" where the meaning is the same for every entry, with ".field" for one field
# of a dictionary entry. A value may be a function (entry key, registry entry) -> label.
# A label never types a condition's number: <<c:regex>> is the first group of the regex in the
# entry's conditions, <<u:regex>> the same in its unit, <<v:field>> a field of its value.
SP = "species.*."


def nuclide_tex(key):
    """C-13 -> \\isotope{13}{C}."""
    m = re.match(r"^([A-Z][a-z]?)-(\d+)$", key)
    return isotope(m.group(2), m.group(1)) if m else tex(key)


def and_list(items):
    return items[0] if len(items) == 1 else (items[0] + " and " + items[1] if len(items) == 2 else
                                             ", ".join(items[:-1]) + ", and " + items[-1])   # serial comma (OS [013])


JANAF_COLS = [("Cp", r"$C_{p,\mathrm{m}}^\circ$"), ("S", r"$S_\mathrm{m}^\circ$"),
              ("H_minus_H298", r"$H^\circ-H^\circ(\SI{%s}{\kelvin})$"), ("gef", "Gibbs-energy function"),
              ("dHf", r"$\Delta_\mathrm{f}H^\circ$"), ("dGf", r"$\Delta_\mathrm{f}G^\circ$"),
              ("logKf", r"$\log_{10}K$ of formation")]


def janaf_label(key, e):
    """A JANAF table: the functions it holds (from its columns), its phase, its top temperature."""
    rows = e["value"]
    cols = set().union(*(r.keys() for r in rows))
    tref = number_text(DATA["standards"]["T_conventional"]["value"])
    names = [(lab % tref if "%s" in lab else lab) for f, lab in JANAF_COLS if f in cols]
    c = e.get("conditions") or ""
    phase = ("ideal gas" if "ideal gas" in c else "graphite" if "graphite" in c
             else "crystal and liquid" if "melts" in c else "crystal" if "crystal" in c else None)
    if phase is None:
        problem("species.%s" % key, "JANAF table: phase not found in the conditions")
    tmax = max(r["T"] for r in rows if isinstance(r.get("T"), (int, float)))
    tmax = int(tmax) if tmax == int(tmax) else tmax   # the table's 1300.0 K row prints as 1300 K
    return r"Standard %s by temperature (%s, up to \SI{%s}{\kelvin})" % (
        "values of " + and_list(names), phase, number_text(tmax))


def saturation_label(key, e):
    q = "molar enthalpies and entropies" if "s_liquid" in (e.get("unit") or "") else "molar enthalpies"
    if (e.get("conditions") or "").startswith("coexisting liquid and vapor at p ="):
        return "Liquid--vapor equilibrium at the normal boiling point: %s of both phases" % q
    return r"Liquid--vapor equilibrium: $T$, $p$, and the %s of both phases" % q


def vibration_label(key, e):
    """PC-360/PC-824: measured fundamentals, with the harmonic wavenumbers where the registry
    holds them; computed harmonics are a separate entry."""
    harm = any(isinstance(r, dict) and r.get("harmonic") is not None for r in e["value"])
    return "Measured fundamental%s wavenumbers (gas)" % (" and harmonic" if harm else "")


def rotational_label(key, e):
    if set(e["value"]) == {"B"}:
        return r"Rotational constant, $\tilde{B}$ (gas, ground vibrational state)"
    return "Rotational constants (gas, ground vibrational state)"


def henry_label(key, e):
    lab = r"Henry's law solubility, $H^\mathrm{cp}=c/p$ (water, \SI{<<c:T = ([\d.]+) K>>}{\kelvin})"
    if key == "CO2":   # the registry note: the physical solubility of CO2(aq), not HCO3- (PC-206)
        lab = lab[:-1] + ", dissolved CO$_2$ molecules)"
    return lab


def nmr_label(key, e):
    q = ["nuclear spin", "natural abundance", "magnetic moment"] + (["quadrupole moment"] if "Q" in e["value"] else [])
    s = and_list(q)
    return "%s%s, %s" % (s[0].upper(), s[1:], nuclide_tex(key))


def cross_section_label(key, e):
    Ts = [number_text(r["T"]) for r in e["value"]]
    temps = [r"\num{%s}" % t for t in Ts[:-1]] + [r"\SI{%s}{\kelvin}" % Ts[-1]]
    return (r"Absorption cross section at the \SI{<<c:at ([\d.]+) nm>>}{\nano\metre} mercury line "
            r"(%s)" % " and ".join(temps))


LABELS = {
    # gases: series from the WebBook and JANAF
    SP + "cp_shomate": r"Shomate coefficients of $C_{p,\mathrm{m}}(T)$",
    SP + "isotherm_300K": r"Isotherm at \SI{<<c:T = ([\d.]+) K>>}{\kelvin}: pressure, amount density, and phase",
    SP + "isotherm_300K_hs": (r"Isotherm at \SI{<<c:T = ([\d.]+) K>>}{\kelvin}: amount density, molar "
                              r"enthalpy, and molar entropy"),   # PC-210: not the same series as above
    SP + "isotherm_320K": r"Isotherm at \SI{<<c:T = ([\d.]+) K>>}{\kelvin} (supercritical): pressure and amount density",
    SP + "low_pressure_isotherms": r"Low-pressure isotherms (gas, \num{<<c:(\d+)-\d+ bar>>}--\SI{<<c:\d+-(\d+) bar>>}{\bar})",
    SP + "boyle_isotherms": (r"Isotherms near the Boyle temperature (gas, "
                             r"\num{<<c:(\d+)-\d+ bar>>}--\SI{<<c:\d+-(\d+) bar>>}{\bar})"),
    SP + "isotherms_Tr_1.2_2.0": (r"Isotherms at $T=\num{<<c:at T = ([\d.]+) Tc>>}\,T_\mathrm{c}$ and "
                                  r"$\num{<<c:and T = ([\d.]+) Tc>>}\,T_\mathrm{c}$"),
    SP + "isochores_300K": r"Isochores near \SI{<<c:T = \d+, (\d+), \d+ K>>}{\kelvin}: pressure at fixed amount density",
    SP + "jt_isobar_1bar": r"Joule--Thomson coefficient $\mu_\mathrm{JT}$ along the \SI{<<c:p = ([\d.]+) bar>>}{\bar} isobar (gas)",
    SP + "jt_isobar_1bar_wide": (r"Amount density, $C_{p,\mathrm{m}}$ and $\mu_\mathrm{JT}$ along the "
                                 r"\SI{<<c:p = ([\d.]+) bar>>}{\bar} isobar (gas, "
                                 r"\num{<<c:T = (\d+) to \d+ K>>}--\SI{<<c:T = \d+ to (\d+) K>>}{\kelvin})"),
    SP + "transport_isobar_1bar": (r"Viscosity and thermal conductivity along the \SI{<<c:p = ([\d.]+) bar>>}{\bar} "
                                   r"isobar (gas, \num{<<c:T = (\d+) to \d+ K>>}--\SI{<<c:T = \d+ to (\d+) K>>}{\kelvin})"),
    SP + "transport_isotherm_298K": (r"Viscosity and thermal conductivity along the "
                                     r"\SI{<<c:T = ([\d.]+) K>>}{\kelvin} isotherm (gas, "
                                     r"\num{<<c:p = (\d+) to \d+ bar>>}--\SI{<<c:p = \d+ to (\d+) bar>>}{\bar})"),
    SP + "saturation_enthalpies": saturation_label,
    SP + "janaf_table": janaf_label, SP + "janaf_table_gas": janaf_label, SP + "janaf_table_gas_rows": janaf_label,
    SP + "janaf_table_to_6000K": janaf_label, SP + "janaf_table_gas_to_6000K": janaf_label,
    SP + "janaf_table_graphite": janaf_label, SP + "janaf_gibbs_table": janaf_label,
    SP + "janaf_gibbs_table_gas": janaf_label, SP + "janaf_gibbs_table_gas_high": janaf_label,
    SP + "henry_solubility_sander": henry_label,
    SP + "polarizability_cccbdb": "Polarizability volume (gas, static isotropic mean)",
    SP + "zero_point_energy_huber_herzberg": "Zero-point energy, as wavenumber (ground state, from the potential minimum)",
    SP + "vibrational_frequencies_cccbdb": vibration_label,
    SP + "rotational_constants_cccbdb": rotational_label,
    SP + "energy_levels_asd": "Energy levels, as wavenumbers above the ground level",
    SP + "antoine_webbook": (r"Antoine vapor-pressure parameters (liquid, "
                             r"\num{<<c:valid ([\d.]+)-[\d.]+ K>>}--\SI{<<c:valid [\d.]+-([\d.]+) K>>}{\kelvin})"),
    SP + "vapor_pressure_webbook": "Vapor pressure of the liquid by temperature",
    SP + "surface_tension_jasper": "Surface tension of the liquid by Celsius temperature, with a linear fit",
    SP + "liquid_density_isobar_1bar": r"Amount density of the liquid along the \SI{<<c:p = ([\d.]+) bar>>}{\bar} isobar",
    SP + "liquid_density_isotherm_298K": r"Amount density of the liquid along the \SI{<<c:T = ([\d.]+) K>>}{\kelvin} isotherm",
    SP + "liquid_states_1bar": "Liquid states: amount density and molar entropy",
    SP + "activity_osmotic_hamer_wu": (r"Osmotic coefficient and mean activity coefficient by molality "
                                       r"(aqueous, \SI{<<c:(\d+) degC>>}{\degreeCelsius})"),
    SP + "h1_nmr_fulmer": r"\isotope{1}{H} NMR chemical shifts by solvent (\SI{<<c:at (\d+) K>>}{\kelvin})",
    SP + "h1_nmr_oh_sdbs": r"\isotope{1}{H} NMR shift of the OH signal (in CDCl$_3$)",   # OS [061] entry (reader R5)
    SP + "osmotic_virial_prickett": (r"Osmotic virial coefficient $B$ (molality basis, fit up to "
                                     r"$b=\SI{<<v:max_molality>>}{\mole\per\kilo\gram}$)"),   # PC-356
    # nuclides (PC-823: the nuclide named on every row)
    "nuclides.*.nmr_ground_state_iaea": nmr_label,
    "nuclides.*.spin_parity_nubase2020": lambda k, e: "Nuclear spin and parity, " + nuclide_tex(k),
    # single entries
    "species.CO2.saturation_curve": (r"Liquid--vapor equilibrium: vapor pressure and amount densities "
                                     r"(\num{<<c:(\d+)-\d+ K>>}--\SI{<<c:\d+-(\d+) K>>}{\kelvin})"),
    "species.CO2.melting_curve_sw": "Melting-pressure correlation (solid--liquid)",
    "species.CO2.sublimation_curve_sw": "Sublimation-pressure correlation (solid--vapor)",
    "species.CO2.saturation_at_triple_point": "Liquid--vapor equilibrium at the triple-point temperature",
    "species.O2.dissolved_solubility_benson_krause": (r"Dissolved-oxygen saturation correlation (fresh water "
                                                      r"under air, \num{<<c:pressure of (\d+) atm>>}~atm, "
                                                      r"\num{<<c:valid (\d+)-\d+ degC>>}--\SI{<<c:valid \d+-(\d+) degC>>}{\degreeCelsius})"),
    "species.O2.electronic_states_huber_herzberg": "Term energies of the lowest electronic states",
    "species.H2.ortho_para_equilibrium_wsb1948": "Percentage of parahydrogen at equilibrium by temperature",
    "species.H2.cp_low_pressure_normal_webbook": r"$C_{p,\mathrm{m}}$ of normal hydrogen by temperature (gas, \SI{<<c:p = ([\d.]+) bar>>}{\bar})",
    "species.H2.cp_low_pressure_para_webbook": r"$C_{p,\mathrm{m}}$ of parahydrogen by temperature (gas, \SI{<<c:p = ([\d.]+) bar>>}{\bar})",
    "species.H2.ortho_para_conversion_liquid_wsb1948.k1_liquid": "Ortho--para conversion rate constant, liquid (uncatalyzed)",
    "species.H2.ortho_para_conversion_liquid_wsb1948.k1_solid": "Ortho--para conversion rate constant, solid (uncatalyzed, initial)",
    "species.H2.ortho_para_conversion_liquid_wsb1948.vapor_pressure_rise_nbp": (
        "Vapor-pressure rise from ortho--para conversion (liquid normal hydrogen at its normal boiling point)"),
    "species.H2O.liquid_density_body_temperature": (r"Liquid-water amount density (\SI{<<c:at ([\d.]+) K>>}{\kelvin}, "
                                                    r"\SI{<<c:and (\d+) bar>>}{\bar})"),   # PC-359
    "species.H2O.ice_R10_check_values": "Ice Ih at the triple point and the normal melting point: specific enthalpy, entropy, and heat capacity",
    "species.H2O.ice_R10_density_gibbs": "Ice Ih at the triple point and the normal melting point: specific Gibbs energy and density",
    "species.H2O.liquid_isobar_1atm": r"Liquid water along the \SI{<<c:p = ([\d.]+) bar>>}{\bar} isobar: molar enthalpy, entropy, and $C_{p,\mathrm{m}}$",
    "species.H2O.vapor_pressure_curve": (r"Liquid--vapor equilibrium: vapor pressure and molar enthalpies "
                                         r"(\num{<<c:(\d+)-\d+ K>>}--\SI{<<c:\d+-(\d+) K>>}{\kelvin})"),
    "species.H2O.saturation_states_vs": "Liquid--vapor equilibrium at the triple point and the normal boiling point: amount density and molar entropy",
    "species.H2O.melting_curve_iapws": "Melting-pressure correlations of the ice phases",
    "species.H2O.ice_liquid_triple_points": "Triple points of two ice phases with the liquid",
    "species.H2O.sublimation_curve_iapws": (r"Sublimation-pressure correlation of ice Ih "
                                            r"(\num{<<c:, (\d+)-[\d.]+ K>>}--\SI{<<c:, \d+-([\d.]+) K>>}{\kelvin})"),
    "species.H2O.melting_sublimation_check_values": "Check values of the melting- and sublimation-pressure equations",
    "species.H2O.surface_tension_iapws": r"Surface-tension correlation (liquid--vapor, triple point to $T_\mathrm{c}$)",
    "species.H2O.relative_permittivity_fernandez": r"Relative permittivity by temperature (liquid water, \SI{<<c:at ([\d.]+) MPa>>}{\mega\pascal})",
    "species.H2O.debye_huckel_A_hamer_wu": ("Debye--H\u00fcckel slope for " r"$\log_{10}\gamma_\pm$ (molality scale, "
                                            r"water, \SI{<<c:water, (\d+) degC>>}{\degreeCelsius})"),   # PC-357
    "species.H2O.debye_huckel_A_phi_fernandez": ("Osmotic Debye--H\u00fcckel slope " r"$A_\phi$ by temperature (liquid "
                                                 r"water, \SI{<<c:at ([\d.]+) MPa>>}{\mega\pascal})"),   # PC-357
    "species.H2O.pKw_iapws_table": r"p$K_\mathrm{w}$ of liquid water (IAPWS correlation)",   # PC-358
    "species.H2O.pKw_formula_iapws": r"p$K_\mathrm{w}$ correlation parameters",
    "species.H2O.freezing_point_osmolality_prickett": "Freezing point--osmolality conversion parameters",
    "species.H2O.hf_orbital_energies_cccbdb": "Hartree--Fock orbital energies (two basis sets)",
    "species.H2O.viscosity_isobar_1bar": (r"Viscosity and thermal conductivity of the liquid along the "
                                          r"\SI{<<c:p = ([\d.]+) bar>>}{\bar} isobar"),
    "species.H2O.self_diffusion_holz": "Self-diffusion coefficient of the liquid by Celsius temperature",
    "species.H2O.photoelectron_vertical_be_pohl": "Vertical ionization energies of the valence orbitals (gas, photoelectron spectrum)",
    "species.H2O.koopmans_ie_hf_cccbdb": "Koopmans ionization energies from Hartree--Fock, by basis set",
    "species.H2O.energies_cccbdb": "Computed total energies, by method and basis set",
    "species.H2O.geometry_calc_cccbdb": "Computed O--H bond length and H--O--H angle, by method and basis set",
    "species.H2O.vibrational_frequencies_calc_cccbdb": "Computed harmonic wavenumbers (unscaled, by method)",   # PC-360
    "species.H2O.t1_pure_water_diakova": r"Longitudinal relaxation rate $1/T_1$ of \isotope{1}{H} (pure water, oxygen-free)",
    "species.Ne.energy_levels_laser_asd": "Energy levels of the helium--neon laser, as wavenumbers above the ground level",
    "species.NH3.rotational_constants_jpl": "Rotational constants in frequency units (ground vibrational state)",
    "species.C6H6.saturation_1atm_vs": "Liquid--vapor equilibrium at the normal boiling point: amount density and molar entropy",
    "species.C6H6.uv_bands_gas_james": "Ultraviolet absorption bands (gas)",
    "species.C6H6.uv_absorption_cyclohexane_photochemcad.wavelength": r"Absorption maximum, $\lambda$ (in cyclohexane)",
    "species.C6H6.uv_absorption_cyclohexane_photochemcad.epsilon": r"Molar absorption coefficient, $\varepsilon$ (in cyclohexane)",
    "species.CO.rotational_lines_cdms": r"Pure rotational transition frequencies ($v=0$)",
    "species.CO.rotational_lines_cdms_catalog": r"Rotational line catalog: frequencies, intensities, and lower-state energies ($v=0$)",
    "species.CO.residual_entropy_clayton_giauque": "Residual entropy of the crystal",
    "species.CO.electronic_state_A_huber_herzberg": r"Spectroscopic constants and lifetimes of the excited state A\,$^{1}\Pi$",
    "species.I2.diatomic_constants_B_huber_herzberg": r"Spectroscopic constants of the excited state B\,$^{3}\Pi(0^+_\mathrm{u})$",
    "species.HCl.rovib_higher_order_huber_herzberg": "Higher-order vibration--rotation terms and dipole moment by vibrational level",
    "species.N2+.diatomic_constants_states_huber_herzberg": "Spectroscopic constants of the lowest electronic states of the ion",
    "species.O2+.diatomic_constants_states_huber_herzberg": "Spectroscopic constants of the lowest electronic states of the ion",
    "species.OH.spin_orbit_A_huber_herzberg": r"Spin--orbit coupling constant (ground state, $v=0$)",
    "species.Cl2.dunham_levels_douglas_hoy": "Dunham coefficients of the ground state",
    # line lists: NIST SRD 108 gives air wavelengths and intensities, ASD also the transition rates (PC-824)
    "species.H.balmer_lines_nist_handbook": "Balmer lines: wavelengths in air and relative intensities",
    "species.H.balmer_lines_asd": "Balmer lines: observed and Ritz wavelengths in air, transition rates, and level energies",
    "species.D.balmer_alpha_asd": r"Balmer $\alpha$ line: Ritz wavelength in air and transition rate",
    "species.Na.D_lines_nist_handbook": "D lines: wavelengths in air and relative intensities",
    "species.Na.d_lines_asd": "D lines: observed and Ritz wavelengths in air, transition rates, and level energies",
    "species.Hg.strong_lines_nist_handbook": "Strong lines: wavelengths in air and relative intensities",
    "species.Hg.resonance_lines_asd": "Resonance and intercombination lines: wavelengths, transition rates, and level energies",
    "species.C.phase_diagram_key_points": "Key points of the pressure--temperature phase diagram",
    "species.C.graphite_diamond_equilibrium_rj1938": "Graphite--diamond equilibrium pressure",
    "species.O3.uv_cross_section_253nm_iupac": cross_section_label,   # PC-361
    "species.O3.o1d_quantum_yield_iupac": (r"Primary quantum yield of O(${}^{1}$D) by wavelength range "
                                           r"(\SI{<<c:ozone, (\d+) K>>}{\kelvin})"),   # PC-361
    "species.H3PO4.ionization_goldberg": (r"Stepwise ionization: p$K$, $\Delta_\mathrm{r}G^\circ$, $\Delta_\mathrm{r}H^\circ$, "
                                          r"and $\Delta_\mathrm{r}C_p^\circ$ (\SI{<<c:T = ([\d.]+) K>>}{\kelvin}, "
                                          r"zero ionic strength)"),
    # entries added by the version 2 chapter leads (Sections 6.3 and 8.3), labeled 2026-11-22
    "species.He.lambda_point_svp": "Lambda-point temperature (liquid helium-4, on the vapor-pressure curve)",
    "species.AgCl.log_beta1_aq_wateq4f": (r"$\log_{10}K$ of formation of $\mathrm{AgCl(aq)}$ from "
                                          r"$\mathrm{Ag^+(aq)}$ and $\mathrm{Cl^-(aq)}$ (\SI{<<c:T = ([\d.]+) K>>}{\kelvin})"),
    "species.AgCl.log_beta2_aq_wateq4f": (r"$\log_{10}K$ of formation of $\mathrm{AgCl_2^-(aq)}$ from "
                                          r"$\mathrm{Ag^+(aq)}$ and two $\mathrm{Cl^-(aq)}$ (\SI{<<c:T = ([\d.]+) K>>}{\kelvin})"),
    "species.NaCl.invariant_points_archer":"Invariant points of the NaCl--water system (calculated)",
    "species.CaCl2.activity_osmotic_goldberg_nuttall": (r"Mean activity coefficient, osmotic coefficient, and water activity by "
                                                        r"molality (aqueous, \SI{<<c:CaCl2\(aq\), ([\d.]+) K>>}{\kelvin})"),
    "species.CH3OH.timings_cccbdb": "Computing times of single-point energies, by method and basis set (late-1990s hardware)",
    "species.C7H16.heat_capacity_crystal": "Heat capacity, entropy, and enthalpy of the crystal by temperature (saturation pressure)",
    "species.C7H16.heat_capacity_liquid": "Heat capacity, entropy, and enthalpy of the liquid by temperature (saturation pressure)",
    "species.H2+.hf_calc_cccbdb": "Hartree--Fock energy and bond length, by basis set",
    # PC-362: the two instruments of the report; the sector values are the measured K
    "species.HD.equilibrium_constant_measured_ucrl52391": (r"Measured $K$ for H$_2$ + D$_2$ $\rightleftharpoons$ 2\,HD "
                                                          r"(magnetic-sector and quadrupole series, "
                                                          r"\SI{<<v:theta_C>>}{\degreeCelsius})"),
    # proteins and dyes
    "species.lysozyme.Tm": "Unfolding midpoint temperature (glycine buffer, pH <<c:pH ([\\d.]+)>>)",   # PC-825
    "species.lysozyme.dH_unfold": "Enthalpy of unfolding at the midpoint (glycine buffer, pH <<c:pH ([\\d.]+)>>)",
    "species.lysozyme.dCp_unfold": "Heat capacity of unfolding (glycine buffer, pH <<c:pH ([\\d.]+)>>)",
    "species.lysozyme.Tm_interlab": "Unfolding midpoint temperature, interlaboratory mean (HCl--glycine buffer, pH <<c:pH ([\\d.]+)>>)",
    "species.lysozyme.dH_unfold_interlab": "Enthalpy of unfolding, interlaboratory mean (HCl--glycine buffer, pH <<c:pH ([\\d.]+)>>)",
    "species.GFP_S65T.quantum_yield_fpbase": "Fluorescence quantum yield",
    "species.GFP_S65T.fluorescence_swaminathan.lambda_ex": r"Excitation maximum, $\lambda$ (aqueous solution)",
    "species.GFP_S65T.fluorescence_swaminathan.lambda_em": r"Emission maximum, $\lambda$ (aqueous solution)",
    "species.GFP_S65T.fluorescence_swaminathan.tau": "Fluorescence lifetime (aqueous solution)",
    "species.GFP_S65T.fluorescence_swaminathan.rotational_correlation_time": "Rotational correlation time (aqueous solution)",
    "species.C40H56.uv_vis_absorption_hexane_photochemcad.lambda_max": r"Absorption maximum, $\lambda$ (in hexane)",
    "species.C40H56.uv_vis_absorption_hexane_photochemcad.epsilon_max": r"Molar absorption coefficient, $\varepsilon$ (in hexane)",
    "species.C40H56.uv_vis_spectrum_hexane_photochemcad": "Absorption spectrum: molar absorption coefficient by wavelength (in hexane)",
    "species.C14H10.uv_absorption_cyclohexane_photochemcad": "Absorption maximum, molar absorption coefficient, and vibronic peaks (in cyclohexane)",
    "species.C14H10.fluorescence_cyclohexane_photochemcad": "Fluorescence quantum yield, emission maximum, and vibronic peaks (in cyclohexane)",
    "species.C14H10.fluorescence_lifetime_boens": (r"Fluorescence lifetime, interlaboratory mean (deoxygenated "
                                                   r"solutions, \SI{<<c:^(\d+) degC>>}{\degreeCelsius})"),
    "species.C12H10N2.uv_vis_absorption_benzene_photochemcad": (r"Absorption maxima and molar absorption coefficients "
                                                                r"of the $\pi\to\pi^*$ and $n\to\pi^*$ bands (in benzene)"),
    "species.C12H10N2.n_pi_star_band_benzene_photochemcad": r"Absorption spectrum of the $n\to\pi^*$ band (in benzene)",
    "species.hemoglobin.molar_extinction_prahl": "Molar absorption coefficients of oxy- and deoxyhemoglobin by wavelength (per mole of hemoglobin)",
    "species.NATA.stern_volmer_acrylamide_chattopadhyay": "Stern--Volmer constants and quenching rate constants (acrylamide quenching)",
    "species.Ni(H2O)6^2+.dd_absorption_euser": "d--d absorption maxima and molar absorption coefficients (aqueous)",
    "species.C12H17NO.amide_rotation_eyring_krishnan": r"$\Delta^\ddagger H$ and $\Delta^\ddagger S$ of rotation about the amide C--N bond (in CDCl$_3$)",
    "species.MnO4^-.absorption_mcbeath.lambda_max": r"Absorption maximum, $\lambda$ (aqueous)",
    "species.MnO4^-.absorption_mcbeath.epsilon": r"Molar absorption coefficient, $\varepsilon$ (aqueous)",
    "species.rhodopsin.isomerization_quantum_yield_kim.phi_500": (r"Isomerization quantum yield at "
                                                                 r"\SI{<<u:at (\d+) nm>>}{\nano\metre} (bovine, "
                                                                 r"\SI{<<c:, (\d+) \+/- \d+ degC>>}{\degreeCelsius})"),
    "species.rhodopsin.isomerization_quantum_yield_kim.phi_500_unc": (r"Uncertainty of the isomerization quantum yield "
                                                                     r"at \SI{<<u:at (\d+) nm>>}{\nano\metre}"),
    "species.rhodopsin.isomerization_quantum_yield_kim.phi_570_relative_drop": (
        r"Fractional decrease of the quantum yield at \SI{<<u:at (\d+) nm relative>>}{\nano\metre}"),
    "species.rhodopsin.isomerization_quantum_yield_kim.epsilon_used": r"Molar absorption coefficient used in the analysis",
    # the 13.4 Bragg box (2026-11-22); the release build first printed these two keys raw
    "species.NaCl.lattice_constant_nbs1953": (r"Lattice constant, edge of the cubic cell (s, rock-salt structure, "
                                             r"\SI{<<c:T = (\d+) degC>>}{\degreeCelsius})"),
    "species.NaCl.xrd_200_reflection_nbs1953": (r"X-ray 200 reflection: plane spacing, relative intensity, and "
                                               r"Cu K$\alpha_1$ wavelength (s, \SI{<<c:T = (\d+) degC>>}{\degreeCelsius})"),
}
for _k, _solvent in (("C20H12O5.absorption_fluorescence_basic_ethanol_photochemcad", "basic ethanol"),
                     ("quinine_sulfate.absorption_fluorescence_h2so4_photochemcad",
                      r"\SI{<<c:in ([\d.]+) M H2SO4>>}{\mole\per\litre} H$_2$SO$_4$"),
                     ("Ru(bpy)3^2+.absorption_emission_water_photochemcad", "water"),
                     ("C11H12N2O2.absorption_fluorescence_water_photochemcad",
                      r"phosphate buffer, pH <<c:pH ([\d.]+)>>")):
    _y = "Emission" if "emission_water" in _k else "Fluorescence"   # the registry unit says which
    _fields = {"lambda_abs_max": r"Absorption maximum, $\lambda$ (%s)" % _solvent,
               "lambda_abs": r"Near-ultraviolet absorption band, $\lambda$ (%s)" % _solvent,
               "epsilon_max": r"Molar absorption coefficient, $\varepsilon$ (%s)" % _solvent,
               "epsilon": r"Molar absorption coefficient, $\varepsilon$ (%s)" % _solvent,
               "quantum_yield": "%s quantum yield (%s)" % (_y, _solvent),
               "lambda_em_max": r"Emission maximum, $\lambda$ (%s)" % _solvent}
    _e = DATA["species"][_k.split(".")[0]][_k.split(".")[1]]["value"]
    LABELS.update({"species.%s.%s" % (_k, f): lab for f, lab in _fields.items() if f in _e})
# entries whose card row prints one value of a dictionary instead of "parameter set" (PC-356, PC-359):
# path -> (field, regex for its unit in the registry's unit text)
VALUE_FIELD = {SP + "osmotic_virial_prickett": ("B", r"B in (\S+ \S+)"),
               "species.H2O.liquid_density_body_temperature": ("rho", r"rho \(amount density\) in (\S+ \S+)")}
USED_LABELS = set()


def lookup(table, blk, key, prop, field=None):
    tail = "." + field if field else ""
    for k in ("%s.%s.%s%s" % (blk, key, prop, tail), "%s.*.%s%s" % (blk, prop, tail)):
        if k in table:
            return k, table[k]
    return None, None


def fill(lab, entry, path):
    """Resolve the <<c:...>>, <<u:...>> and <<v:...>> placeholders of a curated label."""
    def rep(m):
        kind, arg = m.group(1), m.group(2)
        if kind == "v":
            x = entry.get("value", {}).get(arg) if isinstance(entry.get("value"), dict) else None
            if isinstance(x, (int, float)):
                return number_text(x)
        else:
            text = entry.get({"c": "conditions", "u": "unit"}[kind])
            text = text if isinstance(text, str) else json.dumps(text, ensure_ascii=False)
            g = re.search(arg, text or "")
            if g:
                return g.group(1)
        problem(path, "label placeholder %r not found in the registry entry" % m.group(0))
        return "?"
    return re.sub(r"<<([cuv]):(.+?)>>", rep, lab)


def curated(blk, key, prop, entry, field=None):
    k, lab = lookup(LABELS, blk, key, prop, field)
    if lab is None:
        return None
    USED_LABELS.add(k)
    return fill(lab(key, entry) if callable(lab) else lab, entry, "%s.%s.%s" % (blk, key, prop))


# ---------------------------------------------------------------- cards
SOURCES = defaultdict(list)


def src_tag(entry, path):
    src = entry.get("source")
    if not src:
        problem(path, "no source")
        return "none"
    entry = dict(entry, _path=path)
    tag = short_source(src, entry)
    SOURCES[tag].append(src)
    return tag


def display_name(key, ent):
    n = ent.get("_name") if isinstance(ent, dict) else None
    if not n:
        for p, v in ent.items():
            if isinstance(v, dict) and isinstance(v.get("source"), str):
                m = re.search(r"WebBook, SRD 69, ([a-z][a-z \-]+?)\s*(?:\(CAS|,|\()", v["source"])
                if m:
                    return m.group(1)
        problem("species." + key, "no _name and no name in its sources")
        return ""
    # 2026-11-21 (PC-809, NEW-bm-2): v1 cut the name at its first semicolon, also inside a
    # parenthesis, and left "(tetradeuteromethane, CD4", "(DEET" and "(HD, 1H2H" open. Cut only at
    # a top-level semicolon; inside a parenthesis keep the part before its first semicolon and drop
    # CAS numbers, the formula itself, isotopic formulas (1H2H) and the registry's notes
    depth, cut = 0, len(n)
    for i, ch in enumerate(n):
        depth += {"(": 1, ")": -1}.get(ch, 0)
        if ch == ";" and depth == 0:
            cut = i
            break
    n = n[:cut]

    def paren(m):
        if re.match(r"^(?:CODATA|biochemical|a protein|stable|129|11 conj|Ca II)", m.group(1)):
            return ""
        if ";" not in m.group(1) and not re.search(r"\bCAS\b", m.group(1)) and not (
                is_formula(key) and key in m.group(1).split(", ")):
            return m.group(0)   # nothing to drop: keep it as written, silver(I), (2,2'-bipyridyl)
        items = [t.strip() for t in m.group(1).split(";")[0].split(",")]
        keep = [t for t in items if t and not (is_formula(key) and t == key) and not re.match(r"^CAS\b", t)
                and not re.match(r"^(?:\d+[A-Z][a-z]?\d*)+$", t)]
        return " (%s)" % ", ".join(keep) if keep else ""
    n = re.sub(r"\s*\(([^()]*)\)", paren, n)
    n = re.sub(r",\s*\S+ molecule$", "", n)
    return n.strip(" ,")


def rows_for(blk, key, ent):
    """[(quantity, value, source, used in)] for one registry entry (species or nuclide)."""
    rows = []
    for p, e in ent.items():
        if p.startswith("_") or not isinstance(e, dict):
            continue
        sec = used_in(blk, key, p)
        if not sec:
            continue
        path = "%s.%s.%s" % (blk, key, p)
        tag = src_tag(e, path)
        use = ", ".join(sec)
        v = e.get("value", e.get("R") if p == "eos" else None)
        vf = lookup(VALUE_FIELD, blk, key, p)[1]
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            lab = curated(blk, key, p, e) or label(key, p, e)
            if lab is None:
                lab = tex(p)
                problem(path, "LABEL: no curated or rule-based label")
            elif blk == "nuclides" and lookup(LABELS, blk, key, p)[0] is None:
                lab = "%s, %s" % (lab, nuclide_tex(key))   # item 3: \isotope, not $^{13}$C
            rows.append((lab, value_tex(v, e, e.get("unit"), path), tag, use))
        elif isinstance(v, dict) and vf:
            # one value of the dictionary, with its unit from the registry's unit text (PC-356, PC-359)
            u = re.search(vf[1], e.get("unit") or "")
            if not u or not isinstance(v.get(vf[0]), (int, float)):
                problem(path, "value field %r or its unit not found" % vf[0])
            lab = curated(blk, key, p, e)
            if lab is None:
                lab = tex(p)
                problem(path, "LABEL: no curated label")
            rows.append((lab, value_tex(v.get(vf[0]), {}, u.group(1) if u else None, path, unc=False), tag, use))
        elif isinstance(v, dict) and isinstance(e.get("unit"), dict) and all(
                isinstance(x, (int, float)) for x in v.values()):
            for f, x in v.items():
                if f == "T_e" and x == 0:
                    continue
                lab = curated(blk, key, p, e, f) or DIATOMIC.get(f)
                if lab is None:
                    lab = tex(f)
                    problem(path, "LABEL: no curated or rule-based label for field %r" % f)
                if f == "r_e" and elements(key) and sum(elements(key)[0].values()) > 2:
                    lab = "Bond length"
                rows.append((lab, value_tex(x, {}, e["unit"].get(f), path + "." + f, unc=False), tag, use))
        elif isinstance(v, dict) and p == "ionization_goldberg":
            for f, (lab, unit) in GOLDBERG.items():
                if isinstance(v.get(f), (int, float)):
                    rows.append((lab, value_tex(v[f], {}, unit, path + "." + f, unc=False), tag, use))
        elif isinstance(v, (list, dict)):
            lab = curated(blk, key, p, e)
            if lab is None:
                lab = tex(p)
                problem(path, "LABEL: no curated label")
            cell = ("table, %d row%s" % (len(v), "" if len(v) == 1 else "s")) if isinstance(v, list) else "parameter set"
            rows.append((lab, cell, tag, use))
        else:
            problem(path, "no value")
    for r in rows:   # a raw key or a placeholder must never reach the page (NEW-bm-1)
        if r"\_" in r[0] or "<<" in r[0] or r"\u00" in r[0]:
            problem("%s.%s" % (blk, key), "LABEL: raw key or placeholder in %r" % r[0])
    return rows


def ie_row(symbol):
    """First ionization energy of the neutral atom from atomic_data.ionization_energies_asd,
    with the sections whose scripts read that atom's row."""
    e = DATA["atomic_data"]["ionization_energies_asd"]
    sec = sorted(IE_USED.get(symbol, ()), key=secsort)
    if not sec:
        return None
    for r in e["value"]:
        if r.get("spectrum") == symbol + " I":
            ent = {"uncertainty": r.get("unc"), "printed": r.get("printed")}
            return ("First ionization energy", value_tex(r["IE"], ent, "eV", "atomic_data.ie." + symbol),
                    src_tag(e, "atomic_data.ionization_energies_asd"), ", ".join(sec))
    return None


def cards():
    sp = DATA["species"]
    out = {}
    for key, ent in sp.items():
        if key.startswith("_"):
            continue
        rows = rows_for("species", key, ent)
        el = elements(key)
        if el and len(el[0]) == 1 and sum(el[0].values()) == 1 and el[1] == 0:
            r = ie_row(key)
            if r:
                rows.append(r)
        if rows:
            name = display_name(key, ent)
            if formula(key):
                title, nm = formula(key), name
            else:  # proteins and biochemical reactants: the name, with the book's abbreviation
                title = tex(name).replace(r"P\_i", r"P$_\mathrm{i}$")
                if re.match(r"^[A-Z][A-Za-z0-9]{1,5}$", key) and key not in name:
                    title += " (%s)" % key
                nm = ""
            out[key] = {"title": title, "name": nm, "rows": rows, "sort": name.lower()}
    # nuclides go on the card of their element (made if the element has no card of its own)
    for key, ent in DATA["nuclides"].items():
        if key.startswith("_") or not isinstance(ent, dict):
            continue
        rows = rows_for("nuclides", key, ent)
        if not rows:
            continue
        sym = key.split("-")[0]
        if sym not in out:
            nm = re.match(r"^([a-z]+)-", ent.get("_name", ""))
            out[sym] = {"title": formula(sym), "name": (nm.group(1) if nm else "") + ", element", "rows": []}
        out[sym]["rows"] += rows
    return out


CARD_ROWS = 18  # a card never breaks, so a long one (water, nitrogen) is set as parts of at most this many rows


def card_tex(key, c):
    title = c["title"] + (r"\enspace " + tex(c["name"]) if c["name"] else "")
    rows = c["rows"]
    parts = chunks(rows, CARD_ROWS) if len(rows) > CARD_ROWS else [rows]
    lines = []
    for i, part in enumerate(parts):
        lines.append(r"\begin{datacard}{%s}" % (title + (r" (continued)" if i else "")))
        for q, v, s, u in part:
            lines.append(r"\datarow{%s}{%s}{%s}{%s}" % (q, v, tex(s), u))
        lines.append(r"\end{datacard}")
    return "\n".join(lines)


# ---------------------------------------------------------------- comparison tables
def chunks(rows, n):
    k = max(1, math.ceil(len(rows) / n))
    size = math.ceil(len(rows) / k)
    return [rows[i:i + size] for i in range(0, len(rows), size)]


def table_tex(label_, caption, head, colspec, rows, per_chunk, wide, note=None):
    env = "table*" if wide else "table"
    parts = chunks(rows, per_chunk)
    out = [r"\begin{%s}[!htbp]" % env, r"\centering", r"\caption{%s}" % caption, r"\label{%s}" % label_, r"\tablefont"]
    w = r"%.3f\textwidth" % (0.98 / len(parts)) if wide else r"\columnwidth"
    for i, part in enumerate(parts):
        if len(parts) > 1:
            out.append(r"\begin{minipage}[t]{%s}\centering" % w)
        out.append(r"\begin{tabular}{%s}" % colspec)
        out.append(r"\toprule")
        out.append(" & ".join(head) + r"\\")
        out.append(r"\midrule")
        for r in part:
            out.append(" & ".join(r) + r"\\")
        out.append(r"\bottomrule")
        out.append(r"\end{tabular}")
        if len(parts) > 1:
            out.append(r"\end{minipage}" + (r"\hfill" if i < len(parts) - 1 else ""))
    if note:
        out.append(r"\tablenote{%s}" % note)
    out.append(r"\end{%s}" % env)
    return "\n".join(out)


PH_ORDER = {"g": 0, "l": 1, "s": 2, "s_diamond": 3, "aq": 4}
PH_TEX = {"g": "(g)", "l": "(l)", "s": "(s)", "s_diamond": "(s, diamond)", "aq": "(aq)"}


def thermo_table():
    sp = DATA["species"]
    rows = []
    for key in sorted((k for k in sp if not k.startswith("_") and elements(k)), key=hill_key):
        ent = sp[key]
        for ph in sorted(PH_ORDER, key=PH_ORDER.get):
            h = ent.get("dHf_298_" + ph)
            s = ent.get("S_298_" + ph)
            cols = []
            for e in (h, s):
                if e and isinstance(e.get("value"), (int, float)):
                    cols.append(r"\num{%s}" % rounded(e["value"], e, 1))
                else:
                    cols.append("")
            if any(cols):
                ptex = PH_TEX[ph]
                if ph == "s" and any("graphite" in ((e or {}).get("conditions") or "") for e in (h, s)):
                    ptex = "(s, graphite)"   # PC-204 (2026-11-22), beside C(s, diamond)
                rows.append([formula(key) + ptex] + cols)
    T = DATA["standards"]["T_conventional"]["value"]
    p = DATA["standards"]["p_standard"]["value"] / DATA["standards"]["bar"]["value"]
    cap = (r"Standard enthalpies of formation and standard molar entropies at \SI{%s}{\kelvin}, "
           r"rounded to one decimal place: most compounds lie below their elements in enthalpy and free "
           r"atoms lie far above them, and a substance has its largest entropy as a gas. The cards give "
           r"the registry values with their uncertainties and sources." % number_text(T))
    note = (r"A blank $\Delta_\mathrm{f}H^\circ$ for an element in its reference state means zero by "
            r"definition. Standard pressure $p^\circ=\SI{%s}{\bar}$; aqueous ions on the convention "
            r"that H$^{+}$(aq) has zero enthalpy of formation and entropy." % number_text(int(p) if p == int(p) else p))
    head = ["Substance", r"$\Delta_\mathrm{f}H^\circ$/(\si{\kilo\joule\per\mole})",
            r"$S_\mathrm{m}^\circ$/(\si{\joule\per\kelvin\per\mole})"]
    return table_tex("tab-data-thermo", cap, head, "@{}lrr@{}", rows, 62, True, note), len(rows)


def heat_capacity_table():
    """Molar heat capacities near 298 K, as the registry holds them (C_p and C_V where both exist)."""
    sp = DATA["species"]
    rows = []
    keys = {"g": ("cp_298K_1bar", "cv_298K_1bar"), "l": ("cp_liquid_298K_1bar", None), "s": ("cp_298_s", None)}
    for key in sorted((k for k in sp if not k.startswith("_") and elements(k)), key=hill_key):
        for ph, (kp, kv) in keys.items():
            cp, cv = sp[key].get(kp), sp[key].get(kv) if kv else None
            if cp and isinstance(cp.get("value"), (int, float)):
                rows.append([formula(key) + PH_TEX[ph], r"\num{%s}" % rounded(cp["value"], cp, 1),
                             r"\num{%s}" % rounded(cv["value"], cv, 1) if cv else ""])
    # the gases' T and p as their conditions state them, not as the key names them (PC-205,
    # 2026-11-21: v1 printed 298 K from the key), and D.1's sentence on rounding and the cards
    gas = [sp[k][keys["g"][0]] for k in sp if not k.startswith("_") and isinstance(sp[k], dict)
           and isinstance(sp[k].get(keys["g"][0]), dict)]
    tp = {re.search(r"T = ([\d.]+) K, p = ([\d.]+) bar", g.get("conditions") or "").groups()
          if re.search(r"T = ([\d.]+) K, p = ([\d.]+) bar", g.get("conditions") or "") else None for g in gas}
    if len(tp) != 1 or None in tp:
        problem("heat_capacity_table", "the gases' conditions differ or are not stated: %s" % sorted(map(str, tp)))
    T, p = sorted(tp, key=str)[0] or ("?", "?")
    cap = (r"Molar heat capacities near room temperature, rounded to one decimal place: monatomic "
           r"gases have the smallest, and $C_{p,\mathrm{m}}-C_{V,\mathrm{m}}$ is close to $R$ for every "
           r"gas. Gases at \SI{%s}{\kelvin} and \SI{%s}{\bar} (the real gas); liquid and solid as on "
           r"their cards. The cards give the registry values with their sources." % (T, p))
    head = ["Substance", r"$C_{p,\mathrm{m}}$/(\si{\joule\per\kelvin\per\mole})",
            r"$C_{V,\mathrm{m}}$/(\si{\joule\per\kelvin\per\mole})"]
    return table_tex("tab-data-cp", cap, head, "@{}lrr@{}", rows, 99, False), len(rows)


def potentials_table():
    e = DATA["materials"]["standard_electrode_potentials"]["bratsch_table"]
    rows = [[reaction(r["half_reaction"]), r"\num{%s}" % number_text(r["E0"]),
             r"\num{%s}" % number_text(r["dE0dT"])] for r in e["value"]]
    T = DATA["standards"]["T_conventional"]["value"]
    cap = (r"Standard reduction potentials at \SI{%s}{\kelvin} against the standard hydrogen electrode, "
           r"from the strongest oxidizing agent to the strongest reducing agent, with their temperature "
           r"coefficients." % number_text(T))
    # PC-207, NEW-bm-4 (2026-11-21): name the compilation, and list it under Sources (v1 collected
    # sources from the cards only, and no card cites Bratsch)
    ent = DATA["materials"]["standard_electrode_potentials"]["bratsch_table"]
    tag = src_tag(ent, "materials.standard_electrode_potentials.bratsch_table")
    tab = re.search(r"\b(Table \d+) '", ent["source"])
    Tc = re.search(r"T = ([\d.]+) K", ent["conditions"])
    pc = re.search(r"standard state for gases is (\d+) atm", ent["conditions"])
    if not (tab and Tc and pc):
        problem("materials.standard_electrode_potentials.bratsch_table", "table, T or gas pressure not found")
    note = (r"Values from %s, %s, at \SI{%s}{\kelvin}, with a standard pressure of %s~atm for gases; on "
            r"the book's one-bar basis the potentials change only in the fourth decimal place."
            % ("%s (%s)" % tuple(tex(tag).rsplit(" ", 1)), tab.group(1) if tab else "?", Tc.group(1) if Tc else "?",
               pc.group(1) if pc else "?"))
    head = ["Half-reaction", r"$E^\circ$/V", r"$(\mathrm{d}E^\circ/\mathrm{d}T)$/(\si{\milli\volt\per\kelvin})"]
    return table_tex("tab-data-potentials", cap, head, "@{}lrr@{}", rows, 99, True, note), len(rows)


def diatomic_table():
    sp = DATA["species"]
    rows, bracket = [], False
    for key in sorted((k for k in sp if not k.startswith("_") and elements(k)), key=hill_key):
        e = sp[key].get("diatomic_constants_X_huber_herzberg")
        if not e:
            continue
        v = e["value"]
        B = v.get("B_e")
        mark = ""
        if B is None and "B_bracketed" in v:
            B, mark, bracket = v["B_bracketed"], r"$^\mathrm{a}$", True
        # the isotopologue as the registry names it (PC-208, 2026-11-21: v1 printed HBr for H81Br)
        iso = re.search(r"isotopologue (\S+?)(?:;|,|\s|$)", e.get("conditions") or "")
        name = isotopologue(iso.group(1)) if iso else None
        if name is None:
            problem("species.%s.diatomic_constants_X_huber_herzberg" % key, "isotopologue not found in the conditions")
        cells = [name or formula(key)]
        for x in (v.get("r_e"), v.get("omega_e"), v.get("omega_e_x_e"), B):
            cells.append(r"\num{%s}" % number_text(x) if isinstance(x, (int, float)) else "")
        cells[-1] += mark
        rows.append(cells)
    cap = (r"Spectroscopic constants of diatomic molecules in their electronic ground states: the "
           r"equilibrium bond length, the harmonic wavenumber, its anharmonicity correction, and the "
           r"equilibrium rotational constant.")
    note = (r"$^\mathrm{a}$\,$\tilde{B}_0$, the rotational constant of the lowest vibrational level: "
            r"the source gives no $\tilde{B}_\mathrm{e}$ for this molecule." if bracket else None)
    head = ["Molecule", r"$r_\mathrm{e}$/\si{\angstrom}", r"$\tilde{\nu}$/(\si{\per\centi\metre})",
            r"$x_\mathrm{e}\tilde{\nu}$/(\si{\per\centi\metre})",
            r"$\tilde{B}_\mathrm{e}$/(\si{\per\centi\metre})"]   # PC-208: B_e, B_0 rows marked
    return table_tex("tab-data-diatomic", cap, head, "@{}lrrrr@{}", rows, 99, False, note), len(rows)


def term_symbol(s, path):
    """ASD ground level ('2P*<1/2>', '3P0', '7S<3>') as the term symbol of Section 18.4,
    ${}^{2}\\mathrm{P}_{1/2}$. ASD's odd-parity mark (*) is left out, because the book reserves the
    degree sign for standard states and never writes parity in an atomic term symbol (OS [149], 2026-11-22)."""
    m = re.match(r"^(\d+)([SPDFGHI])\*?(?:<([\d/]+)>|(\d+))$", s or "")
    if not m:
        problem(path, "ground level %r not parsed" % s)
        return tex(s or "")
    return r"${}^{%s}\mathrm{%s}_{%s}$" % (m.group(1), m.group(2), m.group(3) or m.group(4))


def ie_table():
    e = DATA["atomic_data"]["ionization_energies_asd"]
    rows = []
    neutral = sorted((r for r in e["value"] if r.get("ion_charge") == 0), key=lambda r: r["Z"])
    for r in neutral:
        sym = r["spectrum"].split()[0]
        rows.append(["%d" % r["Z"], "%s, %s" % (sym, tex(r["element"].lower())),
                     config(r["ground_shells"]), term_symbol(r.get("ground_level"), "atomic_data.ie." + sym),
                     r"\num{%s}" % rounded(r["IE"], r, 3)])
    # PC-077 (2026-11-22): the table holds a contiguous run of atoms from hydrogen and a few heavier
    # ones (counted here, not typed), and the rise across a period has exceptions (Be/B, N/O)
    run = 0
    while run < len(neutral) and neutral[run]["Z"] == run + 1:
        run += 1
    extra = len(neutral) - run
    ie = {r["spectrum"].split()[0]: r["IE"] for r in neutral}
    # the dips the caption names (Section 18.3 names the same ones), checked on the registry values
    for low, high in (("B", "Be"), ("O", "N"), ("Al", "Mg"), ("S", "P"), ("Ga", "Zn")):
        if not ie.get(low, 0) < ie.get(high, 0):
            problem("tab-data-ie", "the caption's dip %s < %s does not hold for the registry values" % (low, high))
    words = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}
    # style flag fmbm S2: the finding first, then what the table lists (science flag S2: all named dips)
    cap = (r"Ionization energy generally rises across a period and drops at the first atom of the next, but "
           r"boron falls below beryllium and oxygen below nitrogen, and aluminum, sulfur, and gallium repeat "
           r"the pattern in the next periods (Section~\ref{sec-ch18-pauli}). The table lists the first "
           r"ionization energies of the atoms from %s to %s%s, in order of atomic number."
           % (neutral[0]["element"].lower(), neutral[run - 1]["element"].lower(),
              (" and of %s heavier atom%s" % (words.get(extra, str(extra)), "" if extra == 1 else "s")) if extra else ""))
    head = [r"\textit{Z}", "Atom", "Ground configuration", "Term symbol of the ground level",
            r"Ionization energy/\si{\electronvolt}"]
    return table_tex("tab-data-ie", cap, head, "@{}rlllr@{}", rows, 99, False), len(rows)


# ---------------------------------------------------------------- the whole section
def data_tex():
    cs = cards()
    keys = sorted(cs, key=lambda k: hill_key(k) if is_formula(k) else (1, cs[k]["sort"]))
    T = DATA["standards"]["T_conventional"]["value"]
    lines = ["% Generated by compute/make_data.py from registry/data.json; do not edit.",
             r"\datachapter{Data}",
             # OS [148] (2026-11-22): the opening paragraph is not indented, as in the preface
             r"\noindent This part of the book collects, substance by substance, every value that the book's "
             r"calculations use: the thermochemical, structural, spectroscopic, and electronic data of "
             r"the molecules, ions, and atoms of the chapters. Each card lists a value with its unit, "
             r"the short name of its source and the sections whose calculations use it; the full "
             r"sources follow at the end. Every number here comes from the book's data registry, the "
             r"same file the calculations read, and is printed as the registry holds it, with the "
             r"uncertainty that the source gives. Values that the text calls measured include evaluated "
             r"reference data, such as fluid properties computed from reference equations fitted to many "
             r"experiments. "   # D34 (2026-11-22)
             r"Entries marked as tables hold measured or tabulated "
             r"series (isotherms, energy levels, line lists) that are too long for a card. Thermochemical "
             r"values are standard values at \SI{%s}{\kelvin} unless the quantity says otherwise. "
             r"After the cards, a few tables set side by side the values that are worth comparing. "
             r"The HTML edition offers the whole registry, with sources and uses, as "
             r"\opchemdatafile{registry.csv}{a CSV table (registry.csv)} and as "
             r"\opchemdatafile{registry.json}{a JSON file (registry.json)}." % number_text(T),
             "",
             # OS [148]: a little more space above the heading (14 pt of the heading itself -> 20 pt)
             r"\vspace{20pt plus 3pt minus 2pt}",
             r"\datasection{Substances}",
             # PC-521 (2026-11-22): one rule per sentence
             r"The cards are sorted by formula in Hill order. A formula with carbon lists carbon first, "
             r"then hydrogen, then the other elements alphabetically. A formula without carbon lists all "
             r"its elements alphabetically. A neutral species comes before its ions. Proteins and "
             r"biochemical reactants, which have no simple formula, come last, alphabetically by name.",
             ""]
    for k in keys:
        lines.append(card_tex(k, cs[k]))
        lines.append("")
    tabs = []
    # PC-076 (2026-11-22; build flag fmbm B3): float pages of the comparison tables start at the top
    # instead of being centered vertically (D.4 stood alone in the middle of a page); the kernel's
    # defaults (0pt plus 1fil above and below) return after the \clearpage of \datapart{Sources}
    lines += [r"\datatables{Comparison tables}",
              r"\makeatletter\ifcsname @fptop\endcsname\setlength{\@fptop}{0pt}\setlength{\@fpbot}{0pt plus 1fil}"
              r"\setlength{\@dblfptop}{0pt}\setlength{\@dblfpbot}{0pt plus 1fil}\fi\makeatother",
              r"These tables set side by side the values of the cards that are most often compared.", ""]
    for fn in (thermo_table, heat_capacity_table, potentials_table, diatomic_table, ie_table):
        t, n = fn()
        tabs.append(n)
        lines += [t, ""]
    # (D28, 2026-11-22: no character tables here; they stay in Section 21.2, formatting.md 1)
    lines += [r"\datapart{Sources}",
              r"\makeatletter\ifcsname @fptop\endcsname\setlength{\@fptop}{0pt plus 1fil}"
              r"\setlength{\@dblfptop}{0pt plus 1fil}\fi\makeatother",
              r"Each short name in the cards stands for the source below. Where one short name covers "
              r"many pages of a database, the registry names the page or table of every value.", "",
              r"\vspace{4pt}% OS [150]: a little space before the first source", ""]
    full = full_sources(SOURCES)
    for tag in sorted(full, key=str.lower):
        lines.append(r"\datasource{%s}%s" % (tex(tag), tex_source(printed_source(full[tag]))))
        lines.append("")
    with open(os.path.join(BOOK, "src", "data.tex"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return len(keys), sum(len(c["rows"]) for c in cs.values()), tabs, len(full)


# ---------------------------------------------------------------- registry files (HTML edition)
def registry_files(dest):
    rows = []

    def walk(path, obj, blk, key, prop):
        if isinstance(obj, dict) and ("value" in obj or "source" in obj or "R" in obj):
            v = obj.get("value", obj.get("R"))
            sec = used_in(blk, key, prop) if prop else used_in(blk, key)
            rows.append([path, v if isinstance(v, (int, float, str)) or v is None
                         else json.dumps(v, ensure_ascii=False, separators=(",", ":")),
                         obj.get("uncertainty", ""),
                         obj.get("unit", "") if not isinstance(obj.get("unit"), dict)
                         else json.dumps(obj["unit"], ensure_ascii=False),
                         obj.get("conditions", ""), obj.get("source", ""), ", ".join(sec)])
            return
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k.startswith("_"):
                    continue
                if key is None:
                    walk(path + "." + k, v, blk, k, None)
                elif prop is None:
                    walk(path + "." + k, v, blk, key, k)
                else:
                    walk(path + "." + k, v, blk, key, prop)

    for blk in DATA:
        if not blk.startswith("_"):
            walk(blk, DATA[blk], blk, None, None)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["path", "value", "uncertainty", "unit", "conditions", "source", "used_in"])
    w.writerows(rows)
    with open(os.path.join(dest, "registry.csv"), "w", encoding="utf-8-sig", newline="") as f:
        f.write(buf.getvalue())
    out = dict(DATA)
    out["_used_in"] = {"%s.%s%s" % (b, k, "." + p if p else ""): sorted(s, key=secsort)
                       for (b, k, p), s in sorted(USED.items(), key=lambda x: (x[0][0], x[0][1], x[0][2] or ""))}
    with open(os.path.join(dest, "registry.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("registry files: %d rows -> %s" % (len(rows), dest))


ncards, nrows, tabs, nsrc = data_tex()
print("data: %d cards, %d rows, tables %s rows, %d sources (used-in from %s)" % (ncards, nrows, tabs, nsrc, FULL))
print("curated labels: %d in the table, %d used" % (len(LABELS), len(USED_LABELS)))
for k in sorted(set(LABELS) - USED_LABELS):
    problem(k, "curated label not used by any card row (stale entry?)")
if "--files" in sys.argv:
    registry_files(os.path.abspath(sys.argv[sys.argv.index("--files") + 1]))
for p in PROBLEMS:
    print("problem:", p)
# 2026-11-21 (NEW-bm-1): a card row without a curated or rule-based label, or with a raw key or an
# unresolved placeholder, stops the build, so that new registry keys cannot reach the page as words
fatal = [p for p in PROBLEMS if "LABEL:" in p or "label placeholder" in p]
if fatal:
    print("make_data: %d label problem(s); src/data.tex was written but must not be used" % len(fatal))
    sys.exit(1)
