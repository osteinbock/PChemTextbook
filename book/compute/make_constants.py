"""Generate the physical-constants page (src/frontmatter_constants.tex) from registry/data.json.

The page sits right after the contents (formatting.md section 1, item 1; OS, 2026-11-15). Each row
gives a constant or a combination in two columns: the full value (exact, or CODATA 2022 at full
precision with its relative standard uncertainty) and the four-figure value the text uses.

Every number on the page comes from the registry or is computed here from it:
  constants  Delta_nu_Cs, c, h, e, k_B, N_A, K_cd (SI defining constants, exact);
             m_e, m_p, m_u, epsilon_0, a_0, E_h, R_inf, alpha, mu_B, g_e (CODATA 2022);
  standards  T_conventional (298.15 K), p_standard, bar, atm, si_prefixes (unit conversions).
Exact derived values (hbar, R, F and the combinations) are computed in decimal arithmetic. A
CODATA value is printed to the last digit of its stored standard uncertainty, which restores the
trailing zeros a float drops (E_h ...2060).

Checked 2026-11-15 against the CODATA 2022 complete listing on the NIST site,
https://physics.nist.gov/cuu/Constants/Table/allascii.txt: every value, uncertainty and unit
printed here agrees with the registry (registry h is in J s, NIST lists J Hz^-1, the same unit).
No uncertainty had to be added from NIST: every printed CODATA constant carries one in the registry.

Rows read as equations in quantity calculus: k_B/(10^-23 J K^-1) = 1.380649 means
k_B = 1.380649 x 10^-23 J K^-1. A power of ten moves into the unit whenever the value lies outside
0.01 to 9999, or when four figures would end in an ambiguous zero (1240), so both value columns
hold plain decimals that align on the decimal point.
"""
import os
import sys
from decimal import Decimal, Inexact, ROUND_DOWN, ROUND_HALF_EVEN, getcontext, localcontext

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from registry import DATA, ROOT, sig  # noqa: E402

getcontext().prec = 60
C, S = DATA["constants"], DATA["standards"]
FULL_MAX = 12      # an exact value with more significant digits is cut ...
FULL_CUT = 10      # ... to this many and marked with an ellipsis (as NIST prints R and F)


def D(x):
    return Decimal(repr(x)) if isinstance(x, float) else Decimal(x)


PFX = {p["name"]: Decimal(10) ** p["factor_exp"] for p in S["si_prefixes"]["value"]}


def pi():
    """pi to the context precision (the recipe of the Python decimal documentation)."""
    with localcontext() as ctx:
        ctx.prec += 2
        three = Decimal(3)
        lasts, t, s, n, na, d, da = 0, three, 3, 1, 0, 0, 24
        while s != lasts:
            lasts = s
            n, na = n + na, na + 8
            d, da = d + da, da + 32
            t = (t * n) / d
            s += t
    return +s


def codata(key):
    """(value, relative standard uncertainty or None) of a registry constant."""
    v, u = D(C[key]["value"]), C[key]["uncertainty"]
    if u.startswith("exact"):
        return v, None
    tok = u.split()[0]                          # '0.0000000014e-12 (standard uncertainty; ...)'
    man, _, ex = tok.partition("e")
    places = len(man.split(".")[1]) if "." in man else 0
    q = v.quantize(Decimal(1).scaleb(int(ex or 0) - places))
    assert q == v, key                          # only trailing zeros may be added, never digits
    ur = Decimal(tok) / abs(q)
    # NIST states the relative uncertainty from unrounded values; where the registry records it,
    # print that (a_0: 0.00000000082e-11 / 5.29177210544e-11 rounds to 1.5e-10, NIST says 1.6e-10)
    if "relative" in u:
        stated = Decimal(u.split("relative")[-1].strip(" )"))
        # the stated value must lie within the rounding of both numbers: the uncertainty to its last
        # printed digit and the relative uncertainty to its own (2026-11-21, PC-209: alpha's 11 in
        # the last digits gives 1.507e-10, NIST states 1.6e-10, outside the former 5% test)
        half_u = Decimal(1).scaleb(int(ex or 0) - places) / 2
        half_r = Decimal(1).scaleb(stated.as_tuple().exponent) / 2
        lo, hi = (Decimal(tok) - half_u) / abs(q), (Decimal(tok) + half_u) / abs(q)
        assert lo - half_r <= stated <= hi + half_r, key
        ur = stated
    return q, ur


def exact(f):
    """Evaluate f() in exact decimal arithmetic; report whether the digits continue."""
    with localcontext() as ctx:
        ctx.prec = 60
        ctx.clear_flags()
        v = f()
        continues = bool(ctx.flags[Inexact])
    v = v.normalize()
    if v.as_tuple().exponent > 0:
        v = v.quantize(Decimal(1))
    return v, continues


def measured(v, ur):
    """A combination of exact values and one CODATA constant: round to two uncertainty digits."""
    u = abs(v) * ur
    return v.quantize(Decimal(1).scaleb(u.adjusted() - 1), rounding=ROUND_HALF_EVEN)


# ----- what goes on the page ---------------------------------------------------------------
# row: (name, symbol, unit (siunitx), parenthesize unit, parenthesize symbol, value, relative
#       uncertainty or None, digits continue)
dnu, _ = codata("Delta_nu_Cs")
c, _ = codata("c")
h, _ = codata("h")
e, _ = codata("e")
kB, _ = codata("k_B")
NA, _ = codata("N_A")
Kcd, _ = codata("K_cd")
T = D(S["T_conventional"]["value"])
p0 = D(S["p_standard"]["value"])
bar = D(S["bar"]["value"])
atm = D(S["atm"]["value"])
Eh, ur_Eh = codata("E_h")
litre = PFX["deci"] ** 3                       # 1 L = 1 dm^3, in m^3

hbar, hbar_more = exact(lambda: h / (2 * pi()))
R, R_more = exact(lambda: NA * kB)
F, F_more = exact(lambda: NA * e)

constants = [
    ("Cesium-133 hyperfine frequency", r"\Delta\nu_\mathrm{Cs}", r"\hertz", False, False, dnu, None, False),
    ("Speed of light in vacuum", "c", r"\metre\per\second", True, False, c, None, False),
    ("Planck constant", "h", r"\joule\second", True, False, h, None, False),
    ("Elementary charge", "e", r"\coulomb", False, False, e, None, False),
    ("Boltzmann constant", r"k_\mathrm{B}", r"\joule\per\kelvin", True, False, kB, None, False),
    ("Avogadro constant", r"N_\mathrm{A}", r"\per\mole", False, False, NA, None, False),
    ("Luminous efficacy", r"K_\mathrm{cd}", r"\lumen\per\watt", True, False, Kcd, None, False),
    None,
    ("Reduced Planck constant", r"\hbar", r"\joule\second", True, False, hbar, None, hbar_more),
    ("Gas constant", "R", r"\joule\per\kelvin\per\mole", True, False, R, None, R_more),
    ("Faraday constant", "F", r"\coulomb\per\mole", True, False, F, None, F_more),
    None,
]
for name, sym, key, unit, par in [
        ("Electron mass", r"m_\mathrm{e}", "m_e", r"\kilogram", False),
        ("Proton mass", r"m_\mathrm{p}", "m_p", r"\kilogram", False),
        ("Atomic mass constant", r"m_\mathrm{u}", "m_u", r"\kilogram", False),
        ("Vacuum permittivity", r"\varepsilon_0", "epsilon_0", r"\farad\per\metre", True),
        ("Bohr radius", r"a_0", "a_0", r"\metre", False),
        ("Hartree energy", r"E_\mathrm{h}", "E_h", r"\joule", False),
        ("Rydberg constant", r"R_\infty", "R_inf", r"\per\metre", False),
        ("Fine-structure constant", r"\alpha", "alpha", None, False),
        ("Bohr magneton", r"\mu_\mathrm{B}", "mu_B", r"\joule\per\tesla", True),
        ("Electron $g$-factor", r"g_\mathrm{e}", "g_e", None, False)]:
    v, ur = codata(key)
    constants.append((name, sym, unit, par, False, v, ur, False))

RT, RT_more = exact(lambda: R * T / PFX["kilo"])                       # kJ mol-1
kT, kT_more = exact(lambda: kB * T)                                     # J
kT_meV, kT_meV_more = exact(lambda: kB * T / e / PFX["milli"])          # meV
RTF, RTF_more = exact(lambda: R * T / F / PFX["milli"])                 # mV
RTln10, RTln10_more = exact(lambda: R * T * Decimal(10).ln() / PFX["kilo"])
kT_wn, kT_wn_more = exact(lambda: kB * T / (h * c) * PFX["centi"])      # cm-1
Vm, Vm_more = exact(lambda: R * T / p0 / litre)                         # L mol-1
p0_bar, _ = exact(lambda: p0 / bar)
combinations = [
    ("Molar thermal energy", "RT", r"\kilo\joule\per\mole", True, False, RT, None, RT_more),
    ("Thermal energy per molecule", r"k_\mathrm{B}T", r"\joule", False, False, kT, None, kT_more),
    ("The same in electron volts", r"k_\mathrm{B}T", r"\milli\electronvolt", False, False, kT_meV, None, kT_meV_more),
    ("Thermal voltage", "RT/F", r"\milli\volt", False, True, RTF, None, RTF_more),
    ("Energy per tenfold change in $K$", r"RT\ln 10", r"\kilo\joule\per\mole", True, False,
     RTln10, None, RTln10_more),
    ("Thermal energy as a wavenumber", r"k_\mathrm{B}T/hc", r"\per\centi\metre", False, True, kT_wn, None, kT_wn_more),
    (r"Ideal-gas molar volume, $p^\circ=\SI{%s}{\bar}$" % p0_bar, r"RT/p^\circ", r"\litre\per\mole", True, True,
     Vm, None, Vm_more),
]

eV_molar, eV_more = exact(lambda: NA * e / PFX["kilo"])                 # kJ mol-1 per eV
wn_molar, wn_more = exact(lambda: NA * h * c / PFX["centi"])            # J mol-1 cm
hc_eVnm, hc_more = exact(lambda: h * c / e / PFX["nano"])               # eV nm
c2, c2_more = exact(lambda: h * c / kB / PFX["centi"])                  # cm K
atm_bar, atm_more = exact(lambda: atm / bar)
Eh_eV = measured(Eh / e, ur_Eh)
Eh_molar = measured(Eh * NA / PFX["kilo"], ur_Eh)
conversions = [
    ("Electron volt as a molar energy", r"N_\mathrm{A}\,\mathrm{eV}", r"\kilo\joule\per\mole", True, False,
     eV_molar, None, eV_more),
    ("Molar energy per wavenumber", r"N_\mathrm{A}hc", r"\joule\per\mole\centi\metre", True, False,
     wn_molar, None, wn_more),
    ("Photon energy times wavelength", "hc", r"\electronvolt\nano\metre", True, False, hc_eVnm, None, hc_more),
    ("Second radiation constant", r"hc/k_\mathrm{B}", r"\centi\metre\kelvin", True, True, c2, None, c2_more),
    ("Hartree energy in electron volts", r"E_\mathrm{h}", r"\electronvolt", False, False, Eh_eV, ur_Eh, False),
    ("Hartree energy as a molar energy", r"N_\mathrm{A}E_\mathrm{h}", r"\kilo\joule\per\mole", True, False,
     Eh_molar, ur_Eh, False),
    ("Standard atmosphere", r"\mathrm{atm}", r"\bar", False, False, atm_bar, None, atm_more),
]


# ----- formatting --------------------------------------------------------------------------
def scale_of(v):
    """Power of ten moved into the unit (0: none)."""
    e0 = v.adjusted()
    if -2 <= e0 <= 3:
        s = sig(float(v), 4)
        if "." in s or not s.endswith("0") or len(s.lstrip("-")) < 4:
            return 0
    return e0


def full(v, scale, more, ur):
    m = v.scaleb(-scale)
    if ur is None and (more or len(m.normalize().as_tuple().digits) > FULL_MAX):
        m = m.quantize(Decimal(1).scaleb(m.adjusted() - FULL_CUT + 1), rounding=ROUND_DOWN)
        return f"{m:f}" + r"{\ldots}"
    return f"{m:f}"


def book(v, scale):
    m = v.scaleb(-scale)
    if len(m.normalize().as_tuple().digits) <= 4:      # an exact value of four figures or fewer
        return f"{m.normalize():f}"
    s = sig(float(m), 4)
    assert len(s.replace("-", "").replace(".", "").lstrip("0")) == 4, (v, s)
    return s


def rel(ur):
    if ur is None:
        return "exact"
    m, ex = f"{float(ur):.1e}".split("e")
    return r"\num{%se%d}" % (m, int(ex))


def qty(sym, unit, unit_paren, sym_paren, scale):
    s = f"({sym})" if sym_paren else sym
    if unit is None:
        return f"${s}$" if not scale else r"$%s/\num{e%d}$" % (s, scale)
    u = r"\SI{e%d}{%s}" % (scale, unit) if scale else r"\si{%s}" % unit
    if scale or unit_paren:
        u = f"({u})"
    return f"${s}/{u}$"


def table(head1, head3, rows):
    # \opchemconstantstable{...} (book_print.tex, book_html.tex): print tags the header row and
    # groups decimals in threes; HTML also puts the table in a focusable scroll region
    out = [r"\opchemconstantstable{\tablefont",
           # fixed widths, so the three tables line up; names ragged right, never stretched
           r"\begin{tabular}{@{}>{\raggedright\arraybackslash}p{1.95in}"
           r">{\raggedright\arraybackslash}p{1.3in}S[table-format=-4.14]rS[table-format=-4.3]@{}}",
           r"\toprule",
           head1 + r" & Quantity/unit & {%s} & Relative uncertainty & {In this book}\\" % head3,
           r"\midrule"]
    for r in rows:
        if r is None:
            out.append(r"\addlinespace")
            continue
        name, sym, unit, upar, spar, v, ur, more = r
        sc = scale_of(v)
        out.append(r"%s & %s & %s & %s & %s\\" % (
            name, qty(sym, unit, upar, spar, sc), full(v, sc, more, ur), rel(ur), book(v, sc)))
    out += [r"\bottomrule", r"\end{tabular}}"]
    return out


kB_sc = scale_of(kB)
T_tex = r"\SI{%s}{\kelvin}" % T
lines = [
    "% Generated by compute/make_constants.py from registry/data.json; do not edit.",
    r"\clearpage\onecolumn",
    r"\chapter*{Physical constants}\opchemcontentsline{Physical constants}%",  # PC-002, 2026-11-21
    r"\markboth{Physical constants}{Physical constants}%",
    r"\thispagestyle{opener}",
    "",
    r"{\raggedright Each row reads as an equation: %s=%s$ means $k_\mathrm{B}=\num{%se%d}\ \si{\joule\per\kelvin}$."
    % (qty(r"k_\mathrm{B}", r"\joule\per\kelvin", True, False, kB_sc)[:-1],
       book(kB, kB_sc), book(kB, kB_sc), kB_sc),
    # OS [024] (2026-11-22): the editor-in-chief's own wording
    r"The relative uncertainty is the estimated uncertainty divided by the value of the constant, "
    r"using values recommended by CODATA.\par}",
    "",
    # \subsection*, not \section*: the HTML build splits at sections, and the page stays one page
    r"\subsection*{Constants}",
] + table("Constant", "CODATA 2022 value", constants) + [
    "",
    r"\subsection*{Combinations at $T=%s$}" % T_tex,
] + table("Combination", "Full value", combinations) + [
    "",
    r"\subsection*{Conversions}",
] + table("Conversion", "Full value", conversions) + [
    "",
    # in a group: \tablenote sets \footnotesize and \raggedright, which outside a table float would
    # leak into the rest of the book (the whole book printed at 8 pt; found 2026-11-15)
    r"{\tablenote{The text uses the values in the last column and carries more digits only inside a",
    r"calculation that needs them. An exact value has no uncertainty; an ellipsis means that its",
    r"digits continue.}\par}",
]
with open(os.path.join(ROOT, "src", "frontmatter_constants.tex"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print(sum(r is not None for r in constants + combinations + conversions), "rows written")
