"""Section 8.1 Reaction Gibbs energy and the equilibrium constant: every number, the figure and
the exercises.

Writes compute/out/ch08_01.tex (values for the text, table, boxes, exercises, solutions, alt text
and long description) and figures/ch08_01_gxi.{pdf,svg,csv}.

Registry values used (registry/data.json): standard enthalpies of formation (dHf_298_*) and
standard molar entropies (S_298_*) at 298.15 K of NO2, N2O4 and NO (NIST-JANAF); NH3, N2, H2,
O2, CO2, CaO and H2O(l, g) (CODATA); CaCO3 (USGS Bulletin 2131, Robie and Hemingway); the
standard Gibbs energies of formation of NO2 and N2O4 (dGf_298_g, NIST-JANAF); the molar volume
of graphite (C.Vm_298_s, USGS Bulletin 2131); the density of liquid water at 298.15 K and 1 bar
(H2O.liquid_states_1bar) and its molar mass; the vapor pressure of water at 298.15 K
(H2O.saturation_enthalpies, the 298.15 K row); the CO2 mole fraction of dry air in 2025
(materials.dry_air.co2_mole_fraction_2025); the Haber-Bosch synthesis pressure
(materials.haber_bosch.operating_pressure); standards T_conventional, p_standard, atm; the gas
constant (k_B N_A).

Mixed sources: E8.1 (nitric oxide) combines JANAF NO with CODATA N2 and O2, as Section 5.1 does;
the difference from an all-JANAF set is below the printed digits. The limestone reaction combines
USGS CaCO3 with CODATA CaO and CO2, as Section 5.1 does.

**Chapter 8 rule** (packet, Section 2): the standard reaction Gibbs energy at 298.15 K comes from
dfH and S by dG = dH - T dS and is printed to 0.01 kJ/mol; K is computed from the printed dG and
printed to two significant figures. Here every reaction enthalpy, T dS and dG is printed to
0.01 kJ/mol and reaction entropies to 0.01 J K-1 mol-1; dG = printed dH - printed T dS, and
K = exp(-dG/RT) with the printed RT (2.479 kJ/mol), asserted to agree with the unrounded RT.

Registry flags (work/ch08/flags_registry.json): N1, N3 and N4 concern values this section does not
use (Haber-Bosch production, Kb of ammonia, entry counts). N2 (K is dimensionless) is the rule
this section teaches: every K here is a pure number referred to p° = 1 bar.

Chosen inputs (not registry data; written once here and passed to the text through \\val): the
1 mol of N2O4 of the figure, the mixtures of the text and of E8 (mole fractions of NO2 0.50 and
0.10 at 1 bar), the rows of Table 8.1 (-60 to +60 kJ/mol, K with the printed RT), 10 bar and
100 bar for graphite, the 0.100 mol/kg solute, K = 10^6 in an exercise, and the illustrative
isomerization of the problem (dG = -3.00 kJ/mol).
"""
import csv
import math
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"

R = gas_constant()                                    # J K-1 mol-1
T0 = DATA["standards"]["T_conventional"]["value"]     # 298.15 K
P_STD = DATA["standards"]["p_standard"]["value"]      # Pa
ATM = DATA["standards"]["atm"]["value"]               # Pa

val = Values("ch08_01")


def rnd(x, d):
    """x rounded half up to d decimals (float)."""
    q = Decimal(1).scaleb(-d)
    return float(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def f2(x):
    """x with two decimals, signed (ASCII minus, for siunitx)."""
    return f"{rnd(x, 2):.2f}"


def m2(x):
    """|x| with two decimals (sign written in the TeX source)."""
    return f"{abs(rnd(x, 2)):.2f}"


def words(s):
    """A formatted number for literal text: a true minus sign."""
    return s.replace("-", "−")


def mant_exp(x, n=2):
    """Mantissa (n significant figures) and exponent of x, as two strings."""
    e = math.floor(math.log10(abs(x)))
    m = float(sig(x / 10 ** e, n))
    if m >= 10:                                       # 9.96 -> 10.0: carry into the exponent
        e += 1
        m = float(sig(x / 10 ** e, n))
    return sig(x / 10 ** e, n), str(e)


def sdec(name, prop):
    """A registry value with the source's decimals: JSON drops trailing zeros (130.680 -> 130.68),
    so the decimals of the stated uncertainty restore them."""
    e = DATA["species"][name][prop]
    v = e["value"]
    dv = len(repr(float(v)).split(".")[1].rstrip("0")) if "." in repr(float(v)) else 0
    u = e.get("uncertainty", "") or ""
    du = len(u.split(".")[1].strip()) if "." in u else 0
    return f"{v:.{max(dv, du)}f}"


def put_sci(key, x, n=2):
    m, e = mant_exp(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return m, e


# ---------------------------------------------------------------------------------------
# Constants of the section
# ---------------------------------------------------------------------------------------
RT_J = R * T0
RT = float(sig(RT_J / 1000, 4))                       # printed RT, kJ/mol (2.479)
val.add("s81-T", f"{T0:.2f}")
val.add("s81-p", f"{P_STD / 1e5:.0f}")
val.add("s81-RT", f"{RT:.3f}")
val.add("s81-RTln10", sig(RT * math.log(10), 3))      # kJ/mol per factor of 10 in K
val.add("s81-atm", f"{ATM / 1e5:.5f}")                # 1 atm in bar, exact
val.add("s81-atm-n", "1")                             # one atmosphere, the older standard
N0 = 1                                                # mol of N2O4 in the figure (chosen)
val.add("s81-n0", f"{N0:d}")
val.add("s81-bstd", "1")                              # b° = 1 mol/kg (definition)
val.add("s81-cstd", "1")                              # c° = 1 mol/L (definition)
val.add("s81-hist-year", str(DATA["history"]["standard-pressure-1982"]["year"]))
HB = DATA["materials"]["haber_bosch"]["operating_pressure"]["value"]
val.add("s81-hb-plo", f"{HB['low']}")
val.add("s81-hb-phi", f"{HB['high']}")


def K_of(dG):
    """K from a printed dG (kJ/mol) with the printed RT; checked against the unrounded RT."""
    k = math.exp(-dG / RT)
    k_full = math.exp(-dG * 1000 / RT_J)
    assert mant_exp(k) == mant_exp(k_full), (dG, k, k_full)
    return k


SPEC = {  # key: (registry name, dfH property or None for an element, S property)
    "no2": ("NO2", "dHf_298_g", "S_298_g"), "n2o4": ("N2O4", "dHf_298_g", "S_298_g"),
    "nh3": ("NH3", "dHf_298_g", "S_298_g"), "n2": ("N2", None, "S_298_g"),
    "h2": ("H2", None, "S_298_g"), "o2": ("O2", None, "S_298_g"), "no": ("NO", "dHf_298_g", "S_298_g"),
    "co2": ("CO2", "dHf_298_g", "S_298_g"), "caco3": ("CaCO3", "dHf_298_s", "S_298_s"),
    "cao": ("CaO", "dHf_298_s", "S_298_s"),
}
PRINTED = ("no2", "n2o4", "nh3", "n2", "h2", "o2", "no")   # species whose data the text prints
Hf, Sm = {}, {}
for k, (name, ph, ps) in SPEC.items():
    Hf[k] = species(name, ph) if ph else 0.0
    Sm[k] = species(name, ps)
    if k in PRINTED:
        if ph:
            val.add(f"s81-Hf-{k}", sdec(name, ph))
        val.add(f"s81-S-{k}", sdec(name, ps))


def rxn(nu):
    """dH (kJ/mol), dS (J/K/mol), T dS and dG (kJ/mol), each printed to 0.01; dG = dH - T dS
    from the printed values (Chapter 8 rule)."""
    dH = rnd(sum(n * Hf[k] for k, n in nu.items()), 2)
    dS = rnd(sum(n * Sm[k] for k, n in nu.items()), 2)
    TdS = rnd(T0 * dS / 1000, 2)
    dG = rnd(dH - TdS, 2)
    return dH, dS, TdS, dG


# ---------------------------------------------------------------------------------------
# Worked example: N2O4(g) <=> 2 NO2(g) at 298.15 K
# ---------------------------------------------------------------------------------------
n_H, n_S, n_TS, n_G = rxn({"n2o4": -1, "no2": 2})
assert abs(n_G - 4.729) < 0.01                        # registry note: 4.729 (JANAF dfG route)
n_lnK = -n_G / RT
n_K = K_of(n_G)
val.add("s81-n-2S", f"{2 * Sm['no2']:.3f}")
val.add("s81-n-H", f2(n_H))
val.add("s81-n-S", f2(n_S))
val.add("s81-n-TS", f2(n_TS))
val.add("s81-n-G", f2(n_G))
val.add("s81-n-lnK", f"{n_lnK:.3f}")                  # -1.908
val.add("s81-n-K", sig(n_K, 2))
val.add("s81-rev-K", sig(1 / n_K, 2))                  # 2 NO2 <=> N2O4
assert sig(1 / n_K, 2) == sig(1 / float(sig(n_K, 2)), 2)
K_PRINTED = float(sig(n_K, 2))

# The figure: 1 mol of N2O4 at 298.15 K and 1 bar, ideal gases, G relative to pure N2O4.
# n(N2O4) = 1 - xi, n(NO2) = 2 xi, total 1 + xi (mol); p = p°, so ln(p_B/p°) = ln x_B.
#   G(xi) - G(0) = xi dG° + RT [(1 - xi) ln x_A + 2 xi ln x_B]
#   dG/dxi = dG° + RT ln Q,  Q = x_B^2 / x_A = 4 xi^2 / (1 - xi^2)
dG0 = n_G                                             # kJ/mol, printed value
RTf = RT_J / 1000                                     # kJ/mol for curves


def g_mix(xi):
    t = 0.0
    if xi < 1:
        t += (1 - xi) * math.log((1 - xi) / (1 + xi))
    if xi > 0:
        t += 2 * xi * math.log(2 * xi / (1 + xi))
    return xi * dG0 + RTf * t                         # kJ (xi in mol)


def drg(xi):
    return dG0 + RTf * math.log(4 * xi ** 2 / (1 - xi ** 2))


# minimum of G found numerically (golden section), not by algebra (Section 8.4 owns the algebra)
a, b = 1e-9, 1 - 1e-9
gr = (math.sqrt(5) - 1) / 2
c, d = b - gr * (b - a), a + gr * (b - a)
while b - a > 1e-12:
    if g_mix(c) < g_mix(d):
        b, d = d, c
        c = b - gr * (b - a)
    else:
        a, c = c, d
        d = a + gr * (b - a)
xi_eq = (a + b) / 2
assert abs(drg(xi_eq)) < 1e-6
assert abs(xi_eq - math.sqrt(math.exp(-dG0 / RTf) / (4 + math.exp(-dG0 / RTf)))) < 1e-8
x_no2_eq = 2 * xi_eq / (1 + xi_eq)
G_eq = g_mix(xi_eq)
val.add("s81-fig-xi", sig(xi_eq, 2))                  # 0.19 mol
val.add("s81-fig-pct", sig(100 * xi_eq, 2))           # percent of N2O4 dissociated
val.add("s81-fig-xno2", sig(x_no2_eq, 2))             # mole fraction of NO2 at equilibrium
val.add("s81-fig-Gmin", m2(G_eq))                     # kJ below pure N2O4
val.add("s81-fig-G1", f2(g_mix(1.0)))                 # = dG° (pure NO2, 2 mol)
xa_pr, xb_pr = 1 - float(sig(x_no2_eq, 2)), float(sig(x_no2_eq, 2))
val.add("s81-fig-xn2o4", f"{xa_pr:.2f}")
val.add("s81-fig-Q", sig(xb_pr ** 2 / xa_pr, 2))      # Q at the minimum, from the printed x
assert sig(xb_pr ** 2 / xa_pr, 2) == sig(n_K, 2)
# cross-check with JANAF's tabulated dfG (registry dGf_298_g): 2(51.258) - 97.787 = 4.729
gf_no2, gf_n2o4 = species("NO2", "dGf_298_g"), species("N2O4", "dGf_298_g")
val.add("s81-Gf-no2", f"{gf_no2:.3f}")
val.add("s81-Gf-n2o4", f"{gf_n2o4:.3f}")
val.add("s81-n-Gf", f"{2 * gf_no2 - gf_n2o4:.3f}")
assert f2(2 * gf_no2 - gf_n2o4) == f2(n_G)
# E8.4 (K of a sum): the dissociation as reversed formation of N2O4 plus twice the formation of
# NO2, from the same JANAF dfG values (one source). The formation constants are printed to three
# figures because the next step squares one of them; K from them, to two, is the Example's K.
s_lnf_no2, s_lnf_n2o4 = -gf_no2 / RT, -gf_n2o4 / RT
val.add("s81-sum-lnf-no2", f"{s_lnf_no2:.3f}")
val.add("s81-sum-lnf-n2o4", f"{s_lnf_n2o4:.3f}")
sf_no2 = put_sci("s81-sum-f-no2", math.exp(float(f"{s_lnf_no2:.3f}")), 3)
sf_n2o4 = put_sci("s81-sum-f-n2o4", math.exp(float(f"{s_lnf_n2o4:.3f}")), 3)
for (m, e), x in ((sf_no2, -gf_no2 * 1000 / RT_J), (sf_n2o4, -gf_n2o4 * 1000 / RT_J)):
    assert (m, e) == mant_exp(math.exp(x), 3)          # the unrounded RT gives the same figures
f_no2_pr = float(sf_no2[0]) * 10 ** int(sf_no2[1])
f_n2o4_pr = float(sf_n2o4[0]) * 10 ** int(sf_n2o4[1])
s_K = f_no2_pr ** 2 / f_n2o4_pr                      # from the printed constants
val.add("s81-sum-K", sig(s_K, 2))
assert sig(s_K, 2) == sig(n_K, 2)
val.add("s81-sum-G", f"{2 * gf_no2 - gf_n2o4:.3f}")
val.add("s81-sum-2Gf", f"{2 * gf_no2:.3f}")
# the cylinder of pure NO2 holds the same atoms as 1 mol of N2O4
val.add("s81-n0-no2", f"{2 * N0:d}")                  # mol of NO2 with the atoms of N0 of N2O4
# general chemistry's concentration ratio for N2O4 <=> 2 NO2 (dnu_g = +1):
#   Kc = K (p°/(c° R T))^dnu,  c° = 1 mol/L = 1000 mol/m3
fac = 1000 * RT_J / P_STD                             # c° R T / p° = 24.79
val.add("s81-kc-fac", sig(fac, 3))
kc = n_K / fac
put_sci("s81-kc", kc)
assert mant_exp(kc) == mant_exp(K_PRINTED / float(sig(fac, 3)))
assert f2(g_mix(1.0)) == f2(dG0)

# Direction of change in the text: a mixture with x(NO2) = 0.50 at 1 bar
x_t = 0.50
Q_t = x_t ** 2 / (1 - x_t)
RTlnQ_t = rnd(RT * math.log(Q_t), 2)
dRG_t = rnd(dG0 + RTlnQ_t, 2)
val.add("s81-dir-x", f"{x_t:.2f}")
val.add("s81-dir-xa", f"{1 - x_t:.2f}")
val.add("s81-dir-Q", f"{Q_t:.2f}")
val.add("s81-dir-lnQ", f"{math.log(Q_t):.3f}")
val.add("s81-dir-RTlnQ", m2(RTlnQ_t))
val.add("s81-dir-G", f2(dRG_t))
assert Q_t > K_PRINTED and dRG_t > 0
# the same from RT ln(Q/K) with the printed K, as a check on the two routes (agree within 0.02)
assert abs(RT * math.log(Q_t / n_K) - dRG_t) < 0.02

# ---------------------------------------------------------------------------------------
# Your turn: N2 + 3 H2 <=> 2 NH3 at 298.15 K
# ---------------------------------------------------------------------------------------
a_H, a_S, a_TS, a_G = rxn({"n2": -1, "h2": -3, "nh3": 2})
assert abs(a_G + 32.814) < 0.01                       # registry note: CODATA -32.814
a_K = K_of(a_G)
val.add("s81-a-G", f2(a_G))
val.add("s81-a-G-m", m2(a_G))
put_sci("s81-a-K", a_K)

# K as an enthalpy factor times an entropy factor: K = exp(-dH/RT) exp(dS/R)
R_pr = float(f"{R:.4f}")                              # printed R, 8.3145


def factors(dH, dS, prefix, exponents=True):
    xs = dS / R_pr                                    # dS/R from the printed values
    xh = dH / RT                                      # dH/RT from the printed values
    if exponents:                                     # the text prints the exponents for N2O4 only
        val.add(prefix + "-xS", f"{xs:.3f}")
        val.add(prefix + "-xH", f"{xh:.3f}")
    fS, fH = math.exp(float(f"{xs:.3f}")), math.exp(-float(f"{xh:.3f}"))
    put_sci(prefix + "-fS", fS, 3)
    put_sci(prefix + "-fH", fH, 3)
    # the product of the printed factors gives the printed K
    mS, eS = mant_exp(fS, 3)
    mH, eH = mant_exp(fH, 3)
    return float(mS) * 10 ** int(eS) * float(mH) * 10 ** int(eH)


prod_n = factors(n_H, n_S, "s81-n")
assert sig(prod_n, 2) == sig(n_K, 2), (prod_n, n_K)
prod_a = factors(a_H, a_S, "s81-a", exponents=False)
assert mant_exp(prod_a) == mant_exp(a_K), (prod_a, a_K)
aK_pr = float(sig(a_K / 10 ** math.floor(math.log10(a_K)), 2)) * 10 ** math.floor(math.log10(a_K))

# ---------------------------------------------------------------------------------------
# Math note and table: how K depends on dG° at 298.15 K
# ---------------------------------------------------------------------------------------
TAB = (-60, -30, -10, 0, 10, 30, 60)
for g in TAB:
    key = f"s81-tab-{'m' if g < 0 else 'p'}{abs(g)}"
    if g:
        put_sci(key, math.exp(-g / RT))             # printed RT, as for every K of the section
    else:
        val.add(key + "-m", sig(1.0, 2))            # K = 1 exactly
    val.add(key + "-g", f"{g:+d}" if g else "0")
val.add("s81-tab-max", f"{TAB[-1]}")
span = math.log10(math.exp(-(TAB[0] - TAB[-1]) / RT))
val.add("s81-tab-span", f"{span:.0f}")
val.add("s81-tab-m30-abs", f"{abs(TAB[1])}")
# RT and the factor e: a change of RT in dG° multiplies K by e = 2.718...
val.add("s81-e", sig(math.e, 4))
# v2 (D24, formatting §7; os_queue item 10, C18): why reaction Gibbs energies keep 0.01 kJ/mol in
# this chapter, a step of 0.1 kJ/mol changes K by this percentage at 298.15 K
PREC_STEP = 0.1                                       # kJ/mol, the book's precision for dG (formatting §7)
val.add("s81-prec-step", f"{PREC_STEP:.1f}")
val.add("s81-prec-pct", sig(100 * (math.exp(PREC_STEP * 1000 / RT_J) - 1), 1))

# ---------------------------------------------------------------------------------------
# Quick example: limestone, CaCO3(s) <=> CaO(s) + CO2(g); air
# ---------------------------------------------------------------------------------------
l_H, l_S, l_TS, l_G = rxn({"caco3": -1, "cao": 1, "co2": 1})
assert abs(l_G - 131.2) < 0.06                        # Section 5.1 prints 131.2 (s51-ex-G)
l_K = K_of(l_G)
val.add("s81-l-G", f2(l_G))
put_sci("s81-l-K", l_K)
# chapter editor (flag C4): the mole fraction as Section 7.2 prints it (426 ppm, with the year)
# and the partial pressure from that printed value, as Table 1.x prints it (4.32e-4 bar)
ppm_s = f"{DATA['materials']['dry_air']['co2_mole_fraction_2025']['value']:.0f}"
x_co2 = float(ppm_s) * 1e-6
p_co2 = x_co2 * ATM / 1e5                             # bar, sea-level air at 1 atm
val.add("s81-air-ppm", ppm_s)
assert "2025" in DATA["materials"]["dry_air"]["co2_mole_fraction_2025"]["conditions"]
val.add("s81-air-year", "2025")
p_co2 = float(sig(p_co2, 3))                          # printed partial pressure, three figures
put_sci("s81-air-p", p_co2, 3)
lnQ_air = math.log(p_co2)
RTlnQ_air = float(sig(RT * lnQ_air, 3))               # -19.2 kJ/mol
dRG_air = rnd(l_G + RTlnQ_air, 1)
val.add("s81-air-RTlnQ", sig(-RTlnQ_air, 3))
val.add("s81-air-G", f"{dRG_air:.1f}")
put_sci("s81-air-ratio", p_co2 / l_K, 1)              # Q/K, an order of magnitude
assert dRG_air > 0

# ---------------------------------------------------------------------------------------
# Activities: graphite under pressure, molality against concentration, the solvent
# ---------------------------------------------------------------------------------------
Vgr = DATA["species"]["C"]["Vm_298_s"]["value"] * 1e-6     # m3/mol
val.add("s81-gr-V", f"{DATA['species']['C']['Vm_298_s']['value']:.3f}")
p_gr = 10.0                                           # bar, chosen
lna_gr = Vgr * (p_gr - 1) * 1e5 / RT_J
val.add("s81-gr-p", f"{p_gr:.0f}")
val.add("s81-gr-a", f"{math.exp(lna_gr):.3f}")
# pressure at which the activity of graphite reaches 1.01
p_1pct = 1 + math.log(1.01) * RT_J / Vgr / 1e5
val.add("s81-gr-p1", sig(p_1pct, 2))
# water: kilograms per liter at 298.15 K and 1 bar
rows = DATA["species"]["H2O"]["liquid_states_1bar"]["value"]
rho_w = [r["rho"] for r in rows if abs(r["T"] - 298.15) < 1e-6][0]   # mol/L
M_w = species("H2O", "molar_mass")                    # g/mol
kg_per_L = rho_w * M_w / 1000
val.add("s81-w-kgL", f"{kg_per_L:.3f}")
val.add("s81-w-pct", sig(100 * (1 - kg_per_L), 1))
# solvent activity, ideal dilute solution: 0.100 mol/kg of solute
b_sol = 0.100
n_w = 1000 / M_w
x_w = n_w / (n_w + b_sol)
val.add("s81-sv-b", f"{b_sol:.3f}")
val.add("s81-sv-x", f"{x_w:.4f}")

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 nitric oxide from air: N2 + O2 <=> 2 NO
e1_H, e1_S, e1_TS, e1_G = rxn({"n2": -1, "o2": -1, "no": 2})
e1_K = K_of(e1_G)
val.add("s81-e1-H", f2(e1_H))
val.add("s81-e1-S", f2(e1_S))
val.add("s81-e1-TS", f2(e1_TS))
val.add("s81-e1-G", f2(e1_G))
val.add("s81-e1-lnK", f"{-e1_G / RT:.2f}")
val.add("s81-e1-2S", f"{2 * Sm['no']:.3f}")
put_sci("s81-e1-K", e1_K)
put_sci("s81-e1-sqrt", math.sqrt(e1_K), 1)            # bound on the NO activity

# E2 a brown mixture rich in N2O4: x(NO2) = 0.10 at 1 bar
x_e2 = 0.10
Q_e2 = x_e2 ** 2 / (1 - x_e2)
RTlnQ_e2 = rnd(RT * math.log(Q_e2), 2)
dRG_e2 = rnd(dG0 + RTlnQ_e2, 2)
val.add("s81-e2-x", f"{x_e2:.2f}")
val.add("s81-e2-xa", f"{1 - x_e2:.2f}")
val.add("s81-e2-Q", sig(Q_e2, 3))
val.add("s81-e2-lnQ", f"{math.log(float(sig(Q_e2, 3))):.3f}")
val.add("s81-e2-RTlnQ", m2(RTlnQ_e2))
val.add("s81-e2-G", f2(dRG_e2))
assert dRG_e2 < 0 and Q_e2 < K_PRINTED

# E3 ammonia: reversed, doubled and per mole of NH3
e3_rev = 1 / a_K
e3_dbl = a_K ** 2
e3_half = math.sqrt(a_K)
put_sci("s81-e3-rev", e3_rev)
put_sci("s81-e3-dbl", e3_dbl)
put_sci("s81-e3-half", e3_half)
val.add("s81-e3-G-half", f2(a_G / 2))
val.add("s81-e3-G-dbl", f2(2 * a_G))
# the printed answers follow from the printed K (5.6e5) as well
for x, y in ((1 / aK_pr, e3_rev), (aK_pr ** 2, e3_dbl), (math.sqrt(aK_pr), e3_half)):
    assert mant_exp(x) == mant_exp(y), (x, y)

# E4 water: vaporization at 298.15 K as a reaction, K = p*/p°
sat = [r for r in species("H2O", "saturation_enthalpies") if abs(r["T"] - 298.15) < 1e-6]
assert len(sat) == 1
p_star = sat[0]["p"]                                  # bar
K_vap = float(sig(p_star, 3))                         # printed K, 0.0317
lnK_vap = math.log(K_vap)
dGvap = rnd(-RT * float(f"{lnK_vap:.3f}"), 2)       # from the printed ln K
assert dGvap == rnd(-RT * lnK_vap, 2)
val.add("s81-e4-p", sig(p_star, 3))
val.add("s81-e4-lnK", f"{lnK_vap:.3f}")
val.add("s81-e4-G", f2(dGvap))
# compare with formation values printed in Table 5.1 (0.1 kJ/mol): dfG(H2O,g) - dfG(H2O,l)
Sl = {"H2": species("H2", "S_298_g"), "O2": species("O2", "S_298_g")}
Gf = {}
for ph in ("l", "g"):
    dS = species("H2O", f"S_298_{ph}") - Sl["H2"] - 0.5 * Sl["O2"]
    Gf[ph] = rnd(species("H2O", f"dHf_298_{ph}") - T0 * dS / 1000, 1)
val.add("s81-e4-Gl", f"{Gf['l']:.1f}")
val.add("s81-e4-Gg", f"{Gf['g']:.1f}")
val.add("s81-e4-Gtab", f"{rnd(Gf['g'] - Gf['l'], 1):.1f}")
assert abs(dGvap - (Gf["g"] - Gf["l"])) < 0.2

# E5 graphite at 100 bar against an ideal gas at 100 bar
p_e5 = 100.0
VdP = Vgr * (p_e5 - 1) * 1e5                          # J/mol
lna_e5 = VdP / RT_J
val.add("s81-e5-p", f"{p_e5:.0f}")
val.add("s81-e5-dp", f"{p_e5 - 1:.0f}")
val.add("s81-e5-VdP", sig(VdP, 3))                    # J/mol
val.add("s81-e5-lna", sig(lna_e5, 3))
val.add("s81-e5-a", f"{math.exp(float(sig(lna_e5, 3))):.3f}")
val.add("s81-e5-RTJ", sig(RT_J, 4))
put_sci("s81-e5-Vsi", Vgr, 4)                         # m3/mol, 5.298 x 10^-6
put_sci("s81-e5-dpPa", (p_e5 - 1) * 1e5, 3)           # Pa, 9.90 x 10^6
val.add("s81-e5-pct", sig(100 * (math.exp(float(sig(lna_e5, 3))) - 1), 2))
val.add("s81-atm-pct", sig(100 * (ATM / P_STD - 1), 2))

# E6 what dG° gives K = 1e6 (and 1e-6)
e6_lnK = math.log(1e6)
val.add("s81-e6-lnK", f"{e6_lnK:.3f}")
val.add("s81-e6-G", m2(RT * float(f"{e6_lnK:.3f}")))
val.add("s81-e6-exp", "6")
val.add("s81-e6-ln10", f"{math.log(10):.4f}")

# P1 isomerization A <=> B of ideal gases, 1 mol of A at p°, illustrative dG° = -3.00 kJ/mol
p1_G = -3.00
p1_K = math.exp(-p1_G / RT)
p1_xB = p1_K / (1 + p1_K)
val.add("s81-p1-G", f"{p1_G:.2f}")
val.add("s81-p1-G-m", f"{abs(p1_G):.2f}")
val.add("s81-p1-ratio", f"{-p1_G / RT:.3f}")
val.add("s81-p1-K", sig(p1_K, 2))
val.add("s81-p1-xB", sig(p1_xB, 2))

# P2 standard pressure 1 atm instead of 1 bar: K(atm) = K(bar) (p°_atm/p°_bar)^(-dnu_g)
atm_bar = ATM / P_STD
p2_dnu = -2
p2_f = atm_bar ** (-p2_dnu)
val.add("s81-p2-f", f"{p2_f:.4f}")
val.add("s81-p2-pct", sig(100 * (p2_f - 1), 2))
val.add("s81-p2-dG", f"{p2_dnu * RT * math.log(atm_bar):.3f}")   # shift of dG°, kJ/mol
val.add("s81-p2-lnatm", f"{math.log(atm_bar):.5f}")
put_sci("s81-p2-K", a_K * p2_f)
assert mant_exp(a_K * p2_f) == mant_exp(aK_pr * float(f"{p2_f:.4f}"))
# limestone, dnu_g = +1: K divided by 1.01325
val.add("s81-p2-l-pct", sig(100 * (1 - 1 / atm_bar), 2))

# ---------------------------------------------------------------------------------------
# Figure: (a) G(xi) of the mixture and the straight line of the unmixed gases;
#         (b) the slope dRG(xi), crossing zero at the same xi
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
N = 200
xs = [i / N for i in range(N + 1)]
Gc = [g_mix(x) for x in xs]
Gl = [x * dG0 for x in xs]
xs_b = [x for x in xs if 0 < x < 1]
Db = [drg(x) for x in xs_b]
YB = 12.0                                             # kJ/mol, range of panel (b)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 4.1), sharex=True,
                               gridspec_kw={"hspace": 0.12})
ax1.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax1.axvline(xi_eq, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax1.plot(xs, Gl, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax1.plot(xs, Gc, color=GARNET, lw=1.4, ls="-")
ax1.plot([xi_eq], [G_eq], "o", color=GARNET, ms=4)
ax1.text(0.50, 0.50 * dG0 + 0.35, "unmixed gases", color=BLUE, ha="right", va="bottom",
         rotation=0)
ax1.text(0.80, g_mix(0.80) - 0.45, "mixture", color=GARNET, ha="left", va="top")
ax1.text(xi_eq + 0.02, G_eq - 0.25, "minimum", color=SLATE, ha="left", va="top")
ax1.set_ylim(-2.2, 5.6)
ax1.set_ylabel("Gibbs energy,\n[$G$($\\xi$) − $G$(0)]/kJ")
ax1.text(0.06, 1.0, "(a)", transform=ax1.transAxes, ha="left", va="top", fontweight="bold")

ax2.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax2.axvline(xi_eq, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax2.axhline(dG0, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax2.plot(xs_b, Db, color=GARNET, lw=1.4, ls="-")
ax2.text(0.98, dG0 + 0.5, "Δ$_\\mathrm{r}$$G$°", color=BLUE, ha="right", va="bottom")
ax2.text(0.60, drg(0.60) + 0.6, "Δ$_\\mathrm{r}$$G$", color=GARNET, ha="right", va="bottom")
ax2.set_ylim(-YB, YB)
ax2.set_xlim(0, 1)
ax2.set_xlabel("Extent of reaction, $\\xi$/mol")
ax2.set_ylabel("Reaction Gibbs energy,\nΔ$_\\mathrm{r}$$G$/(kJ mol$^{-1}$)")
ax2.text(0.06, 1.0, "(b)", transform=ax2.transAxes, ha="left", va="top", fontweight="bold")
for ax in (ax1, ax2):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
fig.align_ylabels((ax1, ax2))
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch08_01_gxi." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch08_01_gxi.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Extent of reaction/mol", "Gibbs energy of the mixture minus pure N2O4/kJ",
                "Gibbs energy of the unmixed gases minus pure N2O4/kJ",
                "Reaction Gibbs energy/(kJ mol-1)"])
    for i in range(0, N + 1, 10):
        x = xs[i]
        dr = f"{drg(x):.2f}" if 0 < x < 1 else ""
        w.writerow([f"{x:.2f}", f"{g_mix(x):.3f}", f"{x * dG0:.3f}", dr])

# values in the long description
val.add("s81-fig-alt", (
    "Two graphs against extent of reaction for N2O4 forming NO2: the Gibbs energy dips to a "
    f"minimum at {sig(xi_eq, 2)} mol, where its slope crosses zero."))
assert len(val.items[-1][1]) <= 150
d05 = drg(0.05)
d90 = drg(0.90)
val.add("s81-fig-long", (
    "Two panels share a horizontal axis, the extent of reaction from 0 to 1 mol, for 1 mol of "
    "dinitrogen tetroxide that dissociates into nitrogen dioxide at 298.15 kelvin and 1 bar. "
    "Panel (a) shows the Gibbs energy relative to pure dinitrogen tetroxide, in kJ. A dashed "
    f"straight line for the unmixed gases rises from 0 to {words(f2(dG0))} kJ. The solid curve "
    f"for the mixture starts at 0, falls steeply, reaches a minimum of {words(f2(G_eq))} kJ at "
    f"{sig(xi_eq, 2)} mol, marked by a dot and a dotted vertical line, and rises to meet the "
    f"straight line at 1 mol. Panel (b) shows the slope, the reaction Gibbs energy, in kJ per mole, "
    f"from {words(f'-{YB:.0f}')} to {YB:.0f}. A dashed horizontal line marks the standard value, "
    f"{words(f2(dG0))}. The solid curve rises from {words(f'{d05:.1f}')} at 0.05 mol, crosses zero "
    f"at {sig(xi_eq, 2)} mol, and reaches {words(f'{d90:.1f}')} at 0.90 mol; it falls without "
    "bound toward 0 mol and rises without bound toward 1 mol."))

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("N2O4: dH %.2f dS %.2f TdS %.2f dG %.2f lnK %.3f K %.4f xi_eq %.4f xNO2 %.3f Gmin %.3f"
      % (n_H, n_S, n_TS, n_G, n_lnK, n_K, xi_eq, x_no2_eq, G_eq))
print("dir: Q %.2f RTlnQ %.2f dRG %.2f" % (Q_t, RTlnQ_t, dRG_t))
print("NH3: dH %.2f dS %.2f TdS %.2f dG %.2f K %.4e" % (a_H, a_S, a_TS, a_G, a_K))
print("lime: dH %.2f dS %.2f TdS %.2f dG %.2f K %.3e; air p %.3e RTlnQ %.2f dRG %.1f"
      % (l_H, l_S, l_TS, l_G, l_K, p_co2, RTlnQ_air, dRG_air))
print("graphite a(10 bar) %.5f; 1%% at %.1f bar; kg/L %.4f; x_w %.5f" % (math.exp(lna_gr), p_1pct, kg_per_L, x_w))
print("E1 NO: dH %.2f dS %.2f dG %.2f K %.3e" % (e1_H, e1_S, e1_G, e1_K))
print("E2: Q %.4f dRG %.2f; E3 rev %.3e dbl %.3e half %.1f" % (Q_e2, dRG_e2, e3_rev, e3_dbl, e3_half))
print("E4: p* %.5f dGvap %.2f vs table %.1f; E5 VdP %.1f a %.4f; E6 %.2f"
      % (p_star, dGvap, Gf['g'] - Gf['l'], VdP, math.exp(lna_e5), RT * math.log(1e6)))
print("P1 K %.3f xB %.3f; P2 f %.5f" % (p1_K, p1_xB, p2_f))
print("table:", [(g, "%.2e" % math.exp(-g * 1000 / RT_J)) for g in TAB])
