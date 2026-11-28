"""Section 10.5 From elementary steps to rate laws: every number, the falloff figure, the
practice items, the challenges and their solutions.

Writes compute/out/ch10_05.tex (\\opchemsetval lines, keys s105-...) and
figures/ch10_05_falloff.{pdf,svg,csv}.

Registry values used (registry/data.json, group kinetics unless noted):
- NO_O2_termolecular.k_298_iupac (2.0e-38 cm6 molecule-2 s-1) and arrhenius_iupac (E/R = -530 K)
  for 2 NO + O2 (IUPAC 2004);
- Br_H2, H_Br2, H_HBr .rate_constant_nist: k = A (T/298 K)^n exp(-Ea/RT) (NIST, Seakins and
  Pilling 1991) for steps 2, 3 and 4 of H2 + Br2; species.Br.janaf_gibbs_table (JANAF) for
  Br2(g) <=> 2 Br(g) from 350 K up: dG_r = 2 dGf(Br), Kp = exp(-dG_r/RT), Kc = Kp p°/(k_B T);
- N2O5_dissociation.k0_iupac, kinf_iupac, Fc_iupac (IUPAC 2004) for the falloff figure, with the
  IUPAC falloff formula written in the kinf entry's derive text;
- N2O4_dissociation.k0_iupac, kinf_iupac (k0_298 and kinf_298, the preferred 298 K values) for
  a practice item;
- materials.us_standard_atmosphere.pressure_at_altitude (the 0 m and 8850 m rows) for the In
  practice box;
- constants k_B, N_A; standards p_standard.

Rate convention (packet, Section 2): v = (1/nu_J) d[J]/dt; for 2 Br + M -> Br2 + M,
-(1/2) d[Br]/dt = k5 [Br]^2 [M]; for H2 + Br2 -> 2 HBr, v = (1/2) d[HBr]/dt.

Registry flags (work/ch10/flags_registry.json): N1 (N2O5 Kc_298 is the data sheet's
room-temperature value, not the ratio of the rate constants): not used here. N2 (the N2O5
constants describe N2O5 -> NO2 + NO3 alone): the text and the figure speak only of the
dissociation step and say that a measurement sees it when NO3 is removed. N3-N8 concern values
this section does not use. Packet candor: the H + Br2 record (step 3) was fitted to the H2 + Br2
mechanism, so k4/k3 is not independent of the overall data; Bodenstein and Lind's measured k and
k' are not available, so every H2 + Br2 constant here is derived, and the text says so.

Rounding: printed intermediate values carry three significant figures (two for values whose
source gives two, such as the 2 NO + O2 constant); every printed result is computed from the
printed inputs it is shown with, and asserted to agree with the unrounded chain.

Chosen inputs (not registry data): 500 K and 600 K for H2 + Br2; 0.100 bar of Br2; 90% of the
bromine consumed with hydrogen in excess (lead); 0.200 bar H2 and 0.100 bar Br2 (P4); 298 K and
1 bar N2 for N2O5 and N2O4; 0.0100 bar (P5); the illustrative Lindemann constants of C3
(k1[M] = 1.00 s-1, k-1[M] = 1.00e3 s-1, k2 = 1.00e2 s-1), stated as illustrative in the text.
"""
import csv
import math
import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY, SLATE, SLATEB = ("#782F40", "#2E6DA4", "#946A00", "#1B3A5C",
                                            "#2C2A29", "#565554")

R = gas_constant()                                   # J K-1 mol-1
KB = const("k_B")                                    # J K-1
NA = const("N_A")                                    # mol-1
P_STD = DATA["standards"]["p_standard"]["value"]     # Pa
KIN = DATA["kinetics"]

val = Values("ch10_05")


def mant_exp(x, n=3):
    """Mantissa (n significant figures, via the shared sig) and exponent of x, as strings."""
    e = math.floor(math.log10(abs(x)))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:
        e += 1
    return sig(x / 10 ** e, n), str(e)


def pr(x, n=3):
    """The printed value of x (n significant figures) as a float."""
    m, e = mant_exp(x, n)
    return float(m) * 10 ** int(e)


def put_sci(key, x, n=3):
    """Write mantissa and exponent keys; return the printed value."""
    m, e = mant_exp(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def same(a, b, n=3):
    """a and b print the same to n significant figures."""
    return mant_exp(a, n) == mant_exp(b, n)


def near(a, b, tol=0.01):
    """a (from printed inputs) agrees with b (unrounded chain) within tol (relative)."""
    return abs(a / b - 1) < tol


def words(s):
    """A formatted number for literal text: a true minus sign."""
    return s.replace("-", "−")


def wsci(x, n=3):
    """A number in scientific notation for alt text and long descriptions (literal Unicode)."""
    m, e = mant_exp(x, n)
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    return f"{m} × 10{e.translate(sup)}"


def nist(key, T):
    """k = A (T/298 K)^n exp(-Ea/RT) in cm3 molecule-1 s-1 (NIST three-parameter form)."""
    v = KIN[key]["rate_constant_nist"]["value"]
    lo, hi = v["T_range"]
    assert lo <= T <= hi, (key, T)
    return v["A"] * (T / 298) ** v["n"] * math.exp(-v["Ea"] / (R * T))


def janaf_br(T, col):
    rows = [r for r in DATA["species"]["Br"]["janaf_gibbs_table"]["value"] if r["T"] == T]
    assert len(rows) == 1 and T >= 350               # Br2(g) reference state from 350 K up
    return rows[0][col]


CONV = NA / 1000                                     # cm3 molecule-1 -> L mol-1 (x N_A x 1e-3)

# ---------------------------------------------------------------------------------------
# 2 NO + O2 -> 2 NO2: measured third-order constant at 298 K and its activation energy
# ---------------------------------------------------------------------------------------
NO = KIN["NO_O2_termolecular"]
k_no = NO["k_298_iupac"]["value"]                     # cm6 molecule-2 s-1 (2.0e-38, two figures)
put_sci("s105-no-k", k_no, 2)
put_sci("s105-no-kmol", k_no * CONV ** 2, 2)          # L2 mol-2 s-1, 7.3e3
Ea_no = R * NO["arrhenius_iupac"]["value"]["E_over_R"] / 1000   # kJ/mol, -4.407
# E/R = -530 K counts as three figures (formatting.md §7), so -4.41, as Section 10.4 prints it
# (chapter editor, flag C2)
val.add("s105-no-Ea", sig(Ea_no, 3))                 # -4.41 (ASCII minus for siunitx)
val.add("s105-T298", "298")
assert sig(Ea_no, 3) == "-4.41"

# ---------------------------------------------------------------------------------------
# H2 + Br2: elementary constants (NIST) and the Br2 dissociation constant (JANAF)
# ---------------------------------------------------------------------------------------
HB = {}
for T in (500, 600):
    k2, k3, k4 = nist("Br_H2", T), nist("H_Br2", T), nist("H_HBr", T)
    dGf = janaf_br(T, "dGf")                          # kJ/mol, Br(g) from Br2(g)
    dGr = 2 * dGf
    lnKp_full = -dGr * 1000 / (R * T)
    Kp_full = math.exp(lnKp_full)
    Kc_full = Kp_full * P_STD / (KB * T) * 1e-6       # molecule cm-3
    HB[T] = dict(k2=k2, k3=k3, k4=k4, dGf=dGf, Kp=Kp_full, Kc=Kc_full,
                 comp=k2 * math.sqrt(Kc_full), ratio=k4 / k3)

# registry derive checks (work/ch10/registry_values.md)
assert abs(HB[500]["ratio"] - 0.0762) < 5e-5 and abs(HB[600]["ratio"] - 0.0884) < 5e-5
assert abs(HB[500]["Kp"] / 2.258e-15 - 1) < 1e-3 and abs(HB[600]["Kp"] / 5.388e-12 - 1) < 1e-3
assert abs(HB[500]["Kc"] / 3.271e4 - 1) < 1e-3 and abs(HB[600]["Kc"] / 6.505e7 - 1) < 1e-3
assert abs(HB[500]["comp"] / 2.92e-16 - 1) < 2e-3 and abs(HB[600]["comp"] / 2.80e-13 - 1) < 2e-3

val.add("s105-T", "500")
val.add("s105-T6", "600")
PRINTED = {}
for T, tag in ((500, ""), (600, "6")):
    h = HB[T]
    p = {}
    p["k2"] = put_sci(f"s105-hb{tag}-k2", h["k2"])
    p["k3"] = put_sci(f"s105-hb{tag}-k3", h["k3"])
    p["k4"] = put_sci(f"s105-hb{tag}-k4", h["k4"])
    # Gibbs energies print to 0.1 kJ/mol (formatting.md §7, OS 2026-11-13). The 500 K table value
    # is 70.100, so 70.1 loses nothing and K computed from the printed value is unchanged
    # (chapter editor, flag C15). The 600 K value (64.720) is not printed, and the 600 K
    # constants use the table value.
    nd = 1 if T == 500 else 3
    val.add(f"s105-hb{tag}-dGf", f"{h['dGf']:.{nd}f}")
    val.add(f"s105-hb{tag}-dGr", f"{2 * h['dGf']:.{nd}f}")
    if T == 500:
        assert float(f"{h['dGf']:.1f}") == h["dGf"]
    RTj = R * T                                       # J/mol, printed to 0.01 J/mol because
    val.add(f"s105-hb{tag}-RT", f"{RTj:.2f}")         # the exponent is large (about 34)
    lnKp = -2 * h["dGf"] * 1000 / float(f"{RTj:.2f}")
    val.add(f"s105-hb{tag}-lnKp", f"{lnKp:.4f}")
    p["Kp"] = put_sci(f"s105-hb{tag}-Kp", math.exp(float(f"{lnKp:.4f}")), 4)
    assert near(p["Kp"], h["Kp"], 3e-4), (p["Kp"], h["Kp"])
    fac = P_STD / (KB * T) * 1e-6                     # molecule cm-3 at 1 bar
    p["fac"] = put_sci(f"s105-hb{tag}-pkT", fac, 4)
    p["Kc"] = put_sci(f"s105-hb{tag}-Kc", p["Kp"] * p["fac"])
    assert same(p["Kc"], h["Kc"])
    p["sqKc"] = float(sig(math.sqrt(p["Kc"]), 3))
    val.add(f"s105-hb{tag}-sqKc", sig(math.sqrt(p["Kc"]), 3))
    p["comp"] = put_sci(f"s105-hb{tag}-comp", p["k2"] * p["sqKc"])
    assert near(p["comp"], h["comp"]), (p["comp"], h["comp"])
    p["ratio"] = float(sig(p["k4"] / p["k3"], 3))
    val.add(f"s105-hb{tag}-ratio", sig(p["k4"] / p["k3"], 3))
    assert near(p["k4"] / p["k3"], h["ratio"]), (p["k4"] / p["k3"], h["ratio"])
    PRINTED[T] = p

# the conversion to mol L-1 units: x (N_A/1000)^(1/2) = (6.02e20)^(1/2)
sq_conv = float(sig(math.sqrt(CONV), 3))             # 2.45e10, (cm3 molecule-1 / L mol-1)^(1/2)
put_sci("s105-sqconv", sq_conv)
put_sci("s105-conv", CONV)                           # 6.02e20
for T, tag in ((500, ""), (600, "6")):
    p = PRINTED[T]
    p["compmol"] = put_sci(f"s105-hb{tag}-compmol", p["comp"] * sq_conv)
    assert near(p["compmol"], HB[T]["comp"] * math.sqrt(CONV))

# Lead: hydrogen in excess, 90% of the Br2 consumed: [HBr]/[Br2] = 2(0.90)/0.10 = 18
conv = 0.90
ratio_lead = 2 * conv / (1 - conv)
val.add("s105-lead-conv", f"{100 * conv:.0f}")
val.add("s105-lead-hbr", f"{ratio_lead:.0f}")
den_lead = 1 + PRINTED[500]["ratio"] * ratio_lead
val.add("s105-lead-den", sig(den_lead, 3))
val.add("s105-lead-pct", sig(100 / den_lead, 2))    # percent of the early rate law
assert near(100 / den_lead, 100 / (1 + HB[500]["ratio"] * ratio_lead))
# crossover: (k4/k3)[HBr]/[Br2] = 1 at [HBr]/[Br2] = k3/k4
val.add("s105-hb-cross", sig(1 / PRINTED[500]["ratio"], 3))

# Your turn at 600 K: [HBr] = [Br2]: denominator 1 + k4/k3, rate falls to 1/(1 + k4/k3)
yt_den = 1 + PRINTED[600]["ratio"]
val.add("s105-yt-den", f"{yt_den:.4f}")
val.add("s105-yt-frac", sig(1 / yt_den, 3))
val.add("s105-yt-den-500", f"{1 + PRINTED[500]['ratio']:.4f}")

# Steady-state conditions at 500 K, 0.100 bar Br2: [Br]/[Br2] = (Kc/[Br2])^(1/2)
p_br2 = 0.100                                        # bar
val.add("s105-ss-pbr2", f"{p_br2:.3f}")
c_br2 = p_br2 * 1e5 / (KB * 500) * 1e-6              # molecule cm-3
c_br2_pr = put_sci("s105-ss-cbr2", c_br2)
put_sci("s105-ss-brratio", math.sqrt(PRINTED[500]["Kc"] / c_br2_pr), 2)
assert near(math.sqrt(PRINTED[500]["Kc"] / c_br2_pr), math.sqrt(HB[500]["Kc"] / c_br2))
# early, equal H2 and Br2: [H]/[Br] = k2[H2]/(k3[Br2]) = k2/k3
put_sci("s105-ss-hratio", PRINTED[500]["k2"] / PRINTED[500]["k3"], 2)
# waiting times at 0.100 bar of each: 1/(k3[Br2]) for an H atom, 1/(k2[H2]) for a Br atom
t_H = 1 / (PRINTED[500]["k3"] * c_br2_pr)
t_Br = 1 / (PRINTED[500]["k2"] * c_br2_pr)
val.add("s105-ss-tH-ns", sig(t_H * 1e9, 2))          # ns
val.add("s105-ss-tBr", sig(t_Br, 2))                 # s

# ---------------------------------------------------------------------------------------
# Lindemann-Hinshelwood: N2O5 -> NO2 + NO3 in N2 at 298 K (IUPAC limits and broadening)
# ---------------------------------------------------------------------------------------
N5 = KIN["N2O5_dissociation"]
T5 = 298


def lim(entry, T):
    v = entry["value"]
    lo, hi = v["T_range"]
    assert lo <= T <= hi
    return v["C"] * (T / 300) ** v["n"] * math.exp(-v["E_over_R"] / T)


def falloff(k0, kinf, Fc):
    """IUPAC falloff: Lindemann-Hinshelwood times the broadening factor F."""
    N = 0.75 - 1.27 * math.log10(Fc)
    logF = math.log10(Fc) / (1 + (math.log10(k0 / kinf) / N) ** 2)
    return k0 * kinf / (k0 + kinf) * 10 ** logF, 10 ** logF


kinf5 = lim(N5["kinf_iupac"], T5)                    # s-1
c05 = lim(N5["k0_iupac"], T5)                        # cm3 molecule-1 s-1 (times [N2])
Fc5 = N5["Fc_iupac"]["value"]
assert abs(kinf5 - 6.901e-2) < 1e-5
kinf5_pr = put_sci("s105-n5-kinf", kinf5)            # 6.90e-2
c05_pr = put_sci("s105-n5-c0", c05)                  # 1.24e-19
cN2 = P_STD / (KB * T5) * 1e-6                       # molecule cm-3 at 1 bar
cN2_pr = put_sci("s105-n5-cn2", cN2)                 # 2.43e19
assert abs(cN2 / 2.431e19 - 1) < 1e-3
k05 = c05_pr * cN2_pr
val.add("s105-n5-k0", sig(k05, 3))                   # s-1 at 1 bar (3.01 from printed inputs)
k05 = float(sig(k05, 3))
assert abs(k05 - c05 * cN2) / (c05 * cN2) < 0.01     # 3.01 from the unrounded chain
kL5 = k05 * kinf5_pr / (k05 + kinf5_pr)
kL5_pr = put_sci("s105-n5-kL", kL5)
val.add("s105-n5-kL-pct", sig(100 * kL5_pr / kinf5_pr, 3))
kE5, F5 = falloff(c05 * cN2, kinf5, Fc5)             # evaluated, unrounded chain
assert abs(F5 - 0.660) < 5e-4 and abs(kE5 - 4.449e-2) < 5e-5
val.add("s105-n5-Fc", f"{Fc5:.2f}")
val.add("s105-n5-F", sig(F5, 3))
# printed from the unrounded chain (4.449e-2, as in the CSV); the printed inputs give
# 6.75e-2 x 0.660 = 4.455e-2, a rounding tie that the unrounded chain resolves (numbers N1)
kE5_pr = put_sci("s105-n5-kE", kE5)
assert near(kE5_pr, kL5_pr * float(sig(F5, 3))), (kE5_pr, kE5)
val.add("s105-n5-kE-pct", sig(100 * kE5_pr / kinf5_pr, 2))
# half-lives with NO3 removed, ln 2/k, at 1 bar (evaluated k) and in the high-pressure limit
# (Section 10.2 prints the latter to two figures; chapter editor, flags C5 and C14)
val.add("s105-n5-th1", sig(math.log(2) / kE5_pr, 2))         # s, 16
val.add("s105-n5-thinf", sig(math.log(2) / kinf5_pr, 2))     # s, 10
assert sig(math.log(2) / kinf5_pr, 2) == sig(math.log(2) / kinf5, 2)
# the pressure at which k0 = kinf (Lindemann k = kinf/2): [N2] = kinf/c0
cN2_half = kinf5_pr / c05_pr
p_half = cN2_half * 1e6 * KB * T5 / 1e5              # bar
val.add("s105-n5-phalf", sig(p_half, 2))
put_sci("s105-n5-cn2half", cN2_half)
p_half_full = kinf5 / c05 * 1e6 * KB * T5 / 1e5
assert sig(p_half, 2) == sig(p_half_full, 2)
# below which pressure is k (evaluated) within 10 percent of k0 = c0 [N2]? (bisection in log p)
lo, hi = -8.0, 0.0
for _ in range(200):
    mid = (lo + hi) / 2
    pm = 10 ** mid
    k0m = c05 * pm * 1e5 / (KB * T5) * 1e-6
    km, _F = falloff(k0m, kinf5, Fc5)
    if km / k0m > 0.9:
        lo = mid
    else:
        hi = mid
p_prop = 10 ** lo
# Lindemann alone: within 10 percent of k0 where k0/kinf <= 1/9, below p_half/9 (printed p_half)
p_prop_L = float(sig(p_half, 2)) / 9
val.add("s105-n5-ppropL", sig(p_prop_L, 2))
assert p_prop < p_prop_L
# the plotted range (log10 of p/bar), used for the figure, the text and the long description
LP0, LP1 = -4.0, 2.0
P_LO, P_HI = 10 ** LP0, 10 ** LP1


def fmt_p(p):
    """A pressure in bar as plain decimal text (0.0001, 100)."""
    return f"{p:.{max(0, -int(math.floor(math.log10(p))))}f}"


# the evaluated curve at the lowest plotted pressure, as a percentage of k0 there (broad falloff)
k0_lo = c05 * P_LO * 1e5 / (KB * T5) * 1e-6
val.add("s105-n5-lo-p", fmt_p(P_LO))
val.add("s105-n5-lo-pct", sig(100 * falloff(k0_lo, kinf5, Fc5)[0] / k0_lo, 2))
# and at the highest, as a percentage of kinf
k0_hi = c05 * P_HI * 1e5 / (KB * T5) * 1e-6
val.add("s105-n5-hi-p", fmt_p(P_HI))
val.add("s105-n5-hi-pct", sig(100 * falloff(k0_hi, kinf5, Fc5)[0] / kinf5, 2))
print(f"N2O5 298 K: kinf {kinf5:.4e} c0 {c05:.4e} k0(1 bar) {c05 * cN2:.4f} kL {kL5:.4e} "
      f"kE {kE5:.4e} F {F5:.4f} p_half {p_half:.4f} bar; evaluated k/k0 > 0.9 below "
      f"{p_prop:.2e} bar (Lindemann alone below {p_prop_L:.2e} bar)")

# ---------------------------------------------------------------------------------------
# Figure: log k against log p for N2O5 -> NO2 + NO3 in N2 at 298 K
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "xtick.minor.visible": False, "ytick.minor.visible": False,
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
NPT = 120
lps = [LP0 + (LP1 - LP0) * i / NPT for i in range(NPT + 1)]
ps = [10 ** x for x in lps]
k0s = [c05 * p * 1e5 / (KB * T5) * 1e-6 for p in ps]
kLs = [a * kinf5 / (a + kinf5) for a in k0s]
kEs = [falloff(a, kinf5, Fc5)[0] for a in k0s]

fig, ax = plt.subplots(figsize=(3.25, 2.6))
ax.set_xscale("log")
ax.set_yscale("log")
YLO, YHI = 1e-4, 1.0
# The two limits are drawn only where they stand clear of the Lindemann curve (build B4: where
# they coincide, blue dashes and gray dots interleave into a dash-dot pattern): the high-pressure
# limit only where the Lindemann k is below 85 percent of it, the low-pressure limit only where
# the Lindemann k is below 85 percent of k0.
CLEAR = 0.85
kinf_line = [p for p, b in zip(ps, kLs) if b < CLEAR * kinf5]
ax.plot([ps[0], kinf_line[-1]], [kinf5, kinf5], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
k0_line = [(p, a) for p, a, b in zip(ps, k0s, kLs) if a <= YHI and b < CLEAR * a]
ax.plot([p for p, _ in k0_line], [a for _, a in k0_line], color=SLATEB, lw=0.7,
        ls=(0, (1.2, 1.6)))
ax.axvline(1.0, color=SLATEB, lw=0.6, ls=(0, (4, 3)))
ax.plot(ps, kLs, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.plot(ps, kEs, color=GARNET, lw=1.4, ls="-")
ax.set_xlim(P_LO, P_HI)
ax.set_ylim(YLO, YHI)
ax.text(1.4e-4, kinf5 * 1.18, "high-pressure\nlimit, $k_∞$", color=SLATE, ha="left", va="bottom")
ax.text(0.06, 0.5, "low-pressure limit, $k_0$\n(slope 1)", color=SLATE, ha="right",
        va="center", multialignment="right")
ax.text(2.0, kinf5 * 1.12, "Lindemann", color=BLUE, ha="left", va="bottom")
ax.text(2.0, 0.045, "evaluated", color=GARNET, ha="left", va="top")
ax.text(1.12, 1.3e-4, "1 bar", color=SLATE, ha="left", va="bottom")
ax.minorticks_off()
ax.set_xlabel("Pressure of N$_2$, $p$/bar")
ax.set_ylabel("Rate constant, $k$/s$^{-1}$")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch10_05_falloff." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch10_05_falloff.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Pressure of N2/bar", "Evaluated rate constant/s-1",
                "Lindemann rate constant/s-1", "Low-pressure limit k0/s-1",
                "High-pressure limit/s-1"])
    for x in [LP0 + 0.5 * i for i in range(int((LP1 - LP0) / 0.5) + 1)]:
        p = 10 ** x
        a = c05 * p * 1e5 / (KB * T5) * 1e-6
        w.writerow([f"{p:.4g}", f"{falloff(a, kinf5, Fc5)[0]:.3e}", f"{a * kinf5 / (a + kinf5):.3e}",
                    f"{a:.3e}", f"{kinf5:.3e}"])

kE_lo = falloff(k0_lo, kinf5, Fc5)[0]
kE_hi = falloff(k0_hi, kinf5, Fc5)[0]
# where the evaluated curve bends over: its local slope d log k/d log p falls from 0.8 to 0.2
slopes = [(lps[i], (math.log10(kEs[i + 1]) - math.log10(kEs[i])) / (lps[i + 1] - lps[i]))
          for i in range(NPT)]
bend_lo = 10 ** round(min(x for x, s in slopes if s < 0.8))
bend_hi = 10 ** round(max(x for x, s in slopes if s > 0.2))
val.add("s105-fig-alt", (
    "Log-log graph of the N2O5 dissociation rate constant against N2 pressure: it levels off at "
    "high pressure and falls in proportion to pressure at low pressure."))
assert len(val.items[-1][1]) <= 160
val.add("s105-fig-long", (
    f"Both axes are logarithmic. The horizontal axis is the pressure of nitrogen from {fmt_p(P_LO)} "
    f"to {fmt_p(P_HI)} bar, and the vertical axis the first-order rate constant of N2O5 "
    f"dissociating into NO2 and NO3 at 298 kelvin, from {fmt_p(YLO)} to {fmt_p(YHI)} per second. "
    "Dotted lines mark the high-pressure limit, "
    f"{wsci(kinf5_pr)} per second, and the low-pressure limit, a line of slope 1 that is "
    "proportional to pressure; each is drawn where it stands apart from the curves. The solid "
    f"evaluated curve rises from {wsci(kE_lo, 2)} per second at {fmt_p(P_LO)} bar, bends over "
    f"between about {fmt_p(bend_lo)} and {fmt_p(bend_hi)} bar, "
    f"and reaches {wsci(kE5_pr)} per second at 1 bar, marked by a dashed vertical line, and "
    f"{wsci(kE_hi, 2)} per second at {fmt_p(P_HI)} bar. The dashed Lindemann curve follows the "
    f"two limits more closely, turns over in a narrower range around {sig(p_half, 2)} bar, where "
    "the two limits are equal, and lies above the evaluated "
    f"curve there, at {wsci(kL5_pr)} per second at 1 bar."))

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P3 units of the composite constant at 600 K (uses s105-hb6-comp and -compmol, above)

# P4 initial rate of HBr formation at 500 K, 0.200 bar H2 and 0.100 bar Br2 (c = p/RT)
p4_h2, p4_br2 = 0.200, 0.100
val.add("s105-p4-ph2", f"{p4_h2:.3f}")
val.add("s105-p4-pbr2", f"{p4_br2:.3f}")
RT500 = R * 500                                      # J/mol
val.add("s105-p4-RT", f"{RT500:.0f}")                # J mol-1, 4157
put_sci("s105-p4-ph2-pa", p4_h2 * 1e5)               # Pa
put_sci("s105-p4-pbr2-pa", p4_br2 * 1e5)
c_h2 = put_sci("s105-p4-ch2", p4_h2 * 1e5 / float(f"{RT500:.0f}") / 1000)   # mol L-1
c_b2 = put_sci("s105-p4-cbr2", p4_br2 * 1e5 / float(f"{RT500:.0f}") / 1000)
val.add("s105-p4-ch2-si", sig(c_h2 * 1000, 3))      # mol m-3
val.add("s105-p4-cbr2-si", sig(c_b2 * 1000, 3))
sq_b2 = float(sig(math.sqrt(c_b2), 3))
val.add("s105-p4-sqbr2", sig(math.sqrt(c_b2), 3))
v4 = put_sci("s105-p4-v", PRINTED[500]["compmol"] * c_h2 * sq_b2)
put_sci("s105-p4-dhbr", 2 * v4)
v4_full = HB[500]["comp"] * math.sqrt(CONV) * (p4_h2 * 1e5 / RT500 / 1000) * math.sqrt(
    p4_br2 * 1e5 / RT500 / 1000)
assert near(v4, v4_full), (v4, v4_full)

# P5 N2O4 -> 2 NO2 in N2 at 298 K from the preferred limits: Lindemann k at 1 bar and 0.0100 bar
N4 = KIN["N2O4_dissociation"]
c04 = N4["k0_iupac"]["value"]["k0_298"]               # 6.1e-15 cm3 molecule-1 s-1 (x [N2])
kinf4 = N4["kinf_iupac"]["value"]["kinf_298"]         # 4.4e6 s-1
put_sci("s105-p5-c0", c04, 2)
put_sci("s105-p5-kinf", kinf4, 2)
p5_lo = 0.0100
val.add("s105-p5-plo", f"{p5_lo:.4f}")
P5 = {}
for tag, pb in (("hi", 1.0), ("lo", p5_lo)):
    cN = cN2_pr * pb                                  # molecule cm-3 from the printed 1 bar value
    if tag == "lo":
        cN = put_sci("s105-p5-cn2lo", cN)
    # numbers N3: the inputs have two figures, so k is printed to two; k0, an intermediate,
    # keeps one guard figure (the solution says so)
    k0 = put_sci(f"s105-p5-k0{tag}", c04 * cN)
    kL = put_sci(f"s105-p5-kL{tag}", k0 * kinf4 / (k0 + kinf4), 2)
    frac = kL / kinf4
    P5[tag] = (k0, kL, frac)
    k0f = c04 * cN2 * pb
    assert near(kL, k0f * kinf4 / (k0f + kinf4), 0.04), tag
val.add("s105-p5-pcthi", sig(100 * P5["hi"][2], 2))
put_sci("s105-p5-fraclo", P5["lo"][2], 2)

# P6 N2O5: pressure where the Lindemann k reaches 90 percent of kinf, from the printed limits.
# (pedagogy P7: the half-kinf pressure is printed in the text, so the item asks for 90 percent.)
# k/kinf = k0/(k0 + kinf) = f  ->  k0 (1 - f) = f kinf  ->  k0 = [f/(1 - f)] kinf = 9 kinf
f6 = 0.90
val.add("s105-p6-f", f"{f6:.2f}")
val.add("s105-p6-pct", f"{100 * f6:.0f}")
val.add("s105-p6-1mf", f"{1 - f6:.2f}")
fac6 = f6 / (1 - f6)
assert abs(fac6 - round(fac6)) < 1e-9
val.add("s105-p6-fac", f"{round(fac6)}")
val.add("s105-kB", f"{KB:.6e}".replace("e-23", ""))   # 1.380649 (mantissa), x 10^-23 J K-1
assert f"{KB:.6e}".endswith("e-23")
val.add("s105-kB-e", "-23")
cN2_90_pr = put_sci("s105-p6-cn2", round(fac6) * kinf5_pr / c05_pr)   # molecule cm-3
put_sci("s105-p6-cn2si", cN2_90_pr * 1e6)             # m-3
p6_pa = put_sci("s105-p6-pa", cN2_90_pr * 1e6 * KB * T5)              # Pa (numbers N7)
val.add("s105-p6-bar", sig(p6_pa / 1e5, 3))
assert near(p6_pa / 1e5, fac6 * kinf5 / c05 * 1e6 * KB * T5 / 1e5)

# General values used in the text: 1 bar, the 10 percent tolerance, the 1 percent of C3
val.add("s105-p1", "1")
val.add("s105-tol", "10")
val.add("s105-c3-pct", "1")

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 apparent activation energy of k2 Kc^(1/2) from 500 K and 600 K, against Ea(step 2) plus
# half the energy of Br2(g) -> 2 Br(g) (written for Kc: dU = dH - RT, dnu_g = +1)
dinvT = 1 / 500 - 1 / 600                            # exactly 1/(3000 K) (numbers N6)
put_sci("s105-c1-dinvT", dinvT, 4)                    # K-1, printed 3.333e-4
dinvT_pr = dinvT                                      # the exact value is used
Rpr = float(f"{R:.4f}")                               # 8.3145
val.add("s105-R", f"{R:.4f}")
comp_ratio = PRINTED[600]["comp"] / PRINTED[500]["comp"]
val.add("s105-c1-ratio", sig(comp_ratio, 3))
ln_cr = float(f"{math.log(float(sig(comp_ratio, 3))):.3f}")
val.add("s105-c1-lnratio", f"{ln_cr:.3f}")
Ea_comp = Rpr * ln_cr / dinvT_pr / 1000
val.add("s105-c1-Ea", sig(Ea_comp, 3))
k2_ratio = PRINTED[600]["k2"] / PRINTED[500]["k2"]
ln_k2r = float(f"{math.log(float(sig(k2_ratio, 3))):.3f}")
val.add("s105-c1-k2ratio", sig(k2_ratio, 3))
val.add("s105-c1-lnk2", f"{ln_k2r:.3f}")
Ea2 = Rpr * ln_k2r / dinvT_pr / 1000
val.add("s105-c1-Ea2", sig(Ea2, 3))
Kc_ratio = PRINTED[600]["Kc"] / PRINTED[500]["Kc"]
ln_Kcr = float(f"{math.log(float(sig(Kc_ratio, 3))):.3f}")
put_sci("s105-c1-Kcratio", Kc_ratio)                  # 1.99e3, in scientific notation (N7)
val.add("s105-c1-lnKc", f"{ln_Kcr:.3f}")
EK = Rpr * ln_Kcr / dinvT_pr / 1000                   # temperature coefficient of Kc, kJ/mol
val.add("s105-c1-EK", sig(EK, 3))
val.add("s105-c1-EKhalf", sig(float(sig(EK, 3)) / 2, 3))
val.add("s105-c1-sum", sig(float(sig(Ea2, 3)) + float(sig(float(sig(EK, 3)) / 2, 3)), 3))
# JANAF: dH of Br2(g) -> 2 Br(g) = 2 dHf(Br) at 500 K and 600 K; mean, minus R T_mean for Kc
dH5, dH6 = 2 * janaf_br(500, "dHf"), 2 * janaf_br(600, "dHf")
val.add("s105-c1-dH5", f"{dH5:.1f}")
val.add("s105-c1-dH6", f"{dH6:.1f}")
dHm = (float(f"{dH5:.1f}") + float(f"{dH6:.1f}")) / 2
val.add("s105-c1-dHm", f"{dHm:.1f}")
Tm = 550
val.add("s105-c1-Tm", f"{Tm}")
RTm = Rpr * Tm / 1000
val.add("s105-c1-RTm", f"{RTm:.2f}")
dUm = dHm - float(f"{RTm:.2f}")
val.add("s105-c1-dU", f"{dUm:.1f}")
val.add("s105-c1-dUhalf", f"{dUm / 2:.1f}")
assert abs(dUm - float(sig(EK, 3))) < 1.5            # the two-point K coefficient matches dU
assert abs(Ea_comp - (Ea2 + EK / 2)) < 0.6
print(f"C1: Ea(comp) {Ea_comp:.2f}, Ea2 {Ea2:.2f}, EK {EK:.2f} (dU {dUm:.2f}), "
      f"sum {Ea2 + EK / 2:.2f} kJ/mol")

# In practice box: N2O5 dissociation at sea level and at the highest stored altitude of the US
# Standard Atmosphere (8850 m, upper troposphere; the box does not name a mountain: style Y1);
# air treated as N2 for the third body; evaluated falloff (Lindemann times the broadening factor)
ROWS = DATA["materials"]["us_standard_atmosphere"]["pressure_at_altitude"]["value"]
Z_TOP = max(x["Z"] for x in ROWS)
vinf, v0 = N5["kinf_iupac"]["value"], N5["k0_iupac"]["value"]
put_sci("s105-c2-Cinf", vinf["C"], 2)                 # 9.7e14 s-1
val.add("s105-c2-ninf", f"{vinf['n']}")               # 0.1
val.add("s105-c2-Einf", f"{vinf['E_over_R']}")        # 11080 K (printed with a thin space)
put_sci("s105-c2-C0", v0["C"], 2)                     # 1.3e-3 cm3 molecule-1 s-1
val.add("s105-c2-n0", f"{v0['n']}")                   # -3.5
val.add("s105-c2-E0", f"{v0['E_over_R']}")            # 11000 K
val.add("s105-c2-Tref", "300")
val.add("s105-c2-top-z", f"{Z_TOP}")                   # 8850 m, inside \SI
C2 = {}
for tag, z in (("sea", 0), ("top", Z_TOP)):
    r = [x for x in ROWS if x["Z"] == z][0]
    T = float(f"{r['T']:.2f}") if z == 0 else float(f"{r['T']:.1f}")   # printed temperatures
    p_bar = float(f"{r['P_mb'] / 1000:.5f}") if z == 0 else float(f"{r['P_mb'] / 1000:.4f}")
    p_pa = p_bar * 1e5
    val.add(f"s105-c2-{tag}-T", f"{T:.2f}" if z == 0 else f"{T:.1f}")
    val.add(f"s105-c2-{tag}-p", f"{p_bar:.5f}" if z == 0 else f"{p_bar:.4f}")
    kinf = lim(N5["kinf_iupac"], T)
    c0 = lim(N5["k0_iupac"], T)
    cM = p_pa / (KB * T) * 1e-6
    kinf_p = put_sci(f"s105-c2-{tag}-kinf", kinf)
    c0_p = put_sci(f"s105-c2-{tag}-c0", c0)
    cM_p = put_sci(f"s105-c2-{tag}-cM", cM)
    k0_p = put_sci(f"s105-c2-{tag}-k0", c0_p * cM_p)
    kL_p = put_sci(f"s105-c2-{tag}-kL", k0_p * kinf_p / (k0_p + kinf_p))
    assert near(kL_p, c0 * cM * kinf / (c0 * cM + kinf)), tag
    # The box prints the evaluated rate constant (Lindemann times the broadening factor), the
    # value the text has just called the better one (science S1, numbers N2, pedagogy P9).
    kE, F = falloff(c0 * cM, kinf, Fc5)
    kE_p = put_sci(f"s105-c2-{tag}-kE", kE)
    val.add(f"s105-c2-{tag}-pct", sig(100 * kE / kinf, 2))   # percent of kinf, evaluated
    tau = 1 / kE_p
    C2[tag] = dict(T=T, p=p_bar, kinf=kinf, k0=c0 * cM, kL=kL_p, kE=kE_p, tau=tau, F=F)
val.add("s105-c2-sea-tau", sig(C2["sea"]["tau"], 2))           # s
tau_top_d = C2["top"]["tau"] / 86400
val.add("s105-c2-top-tau", sig(tau_top_d, 2))                  # days
put_sci("s105-c2-top-taus", C2["top"]["tau"], 2)               # s
# the pressure ratio from the printed registry rows (numbers N5)
val.add("s105-c2-pratio", sig(C2["sea"]["p"] / C2["top"]["p"], 2))
put_sci("s105-c2-ratio", C2["sea"]["kE"] / C2["top"]["kE"], 2)
put_sci("s105-c2-kinfratio", pr(C2["sea"]["kinf"]) / pr(C2["top"]["kinf"]), 2)
assert near(C2["sea"]["kE"] / C2["top"]["kE"], C2["sea"]["kinf"] / C2["top"]["kinf"], 0.05)
print("C2:", {k: {a: f"{b:.3e}" for a, b in v.items()} for k, v in C2.items()})

# C2 (new) NO2 + NO3 + M -> N2O5 + M against N2O5 -> NO2 + NO3 at 298 K: the ratio of the two
# rate constants from the high-pressure limits, from the low-pressure limits and from the
# Lindemann form at 1 bar (the equilibrium constant must not depend on pressure). Flag N1: the
# data sheet's Kc_298 is not used.
AS = KIN["NO2_NO3_association"]
kinfa = lim(AS["kinf_iupac"], T5)                    # cm3 molecule-1 s-1
c0a = lim(AS["k0_iupac"], T5)                        # cm6 molecule-2 s-1 (times [N2])
put_sci("s105-as-Cinf", AS["kinf_iupac"]["value"]["C"], 2)
val.add("s105-as-ninf", f"{AS['kinf_iupac']['value']['n']}")
put_sci("s105-as-C0", AS["k0_iupac"]["value"]["C"], 2)
val.add("s105-as-n0", f"{AS['k0_iupac']['value']['n']}")
kinfa_pr = put_sci("s105-as-kinf", kinfa)
c0a_pr = put_sci("s105-as-c0", c0a)
k0a_pr = put_sci("s105-as-k0", c0a_pr * cN2_pr)      # cm3 molecule-1 s-1 at 1 bar
kLa_pr = put_sci("s105-as-kL", k0a_pr * kinfa_pr / (k0a_pr + kinfa_pr))
# The solution prints each ratio from the printed three-figure limits, and the comparison from the
# printed ratios, so a student reproduces every step (PC-031 for C10.13 left: question 1 in
# work/v2/questions/ch10.md)
K_inf = put_sci("s105-as-Kinf", kinfa_pr / kinf5_pr)
K_0 = put_sci("s105-as-K0", c0a_pr / c05_pr)
K_L = put_sci("s105-as-KL", kLa_pr / kL5_pr)
val.add("s105-as-k0ratio", sig(k0a_pr / kinfa_pr, 3))   # k0/kinf, association, 1 bar
val.add("s105-as-k0ratio-d", sig(k05 / kinf5_pr, 3))    # k0/kinf, dissociation, 1 bar
as_diff = K_0 / K_inf - 1
val.add("s105-as-diff", sig(100 * as_diff, 2))
# v2 (PC-364): the comparison with the reliability the evaluations state for the four limits
# (log k at 298 K, read from the registry conditions), and the difference in log10 k
REL = []
for grp in ("N2O5_dissociation", "NO2_NO3_association"):
    for lim_key in ("kinf_iupac", "k0_iupac"):
        mrel = re.search(r"reliability log k0? = \+/-([0-9.]+) at 298 K", KIN[grp][lim_key]["conditions"])
        REL.append(float(mrel.group(1)))
val.add("s105-as-dlog", sig(math.log10(1 + as_diff), 2))      # 0.035 in log10 k
val.add("s105-as-rello", sig(min(REL), 1))                     # 0.1
val.add("s105-as-relhi", sig(max(REL), 1))                     # 0.3
assert math.log10(1 + as_diff) < min(REL) / 2
assert near(K_inf, 1.897e-12 / 6.901e-2, 0.01) and abs(K_L / K_inf - 1) < 0.01
print(f"C2 assoc: kinf {kinfa:.4e} c0 {c0a:.4e} K_inf {K_inf:.3e} K_0 {K_0:.3e} K_L {K_L:.3e}")

# C3 the steady-state approximation tested (Lindemann, illustrative constants, [M] constant)
a1, am1, a2 = 1.00, 1.00e3, 1.00e2                   # s-1: k1[M], k-1[M], k2 (illustrative)
val.add("s105-c3-a1", f"{a1:.2f}")
put_sci("s105-c3-am1", am1)
put_sci("s105-c3-a2", a2)
s = am1 + a2
put_sci("s105-c3-s", s)
put_sci("s105-c3-ssfrac", a1 / s)
t1 = math.log(100) / s
val.add("s105-c3-ln100", f"{math.log(100):.3f}")
put_sci("s105-c3-t1", t1)                                      # s
val.add("s105-c3-t1ms", sig(t1 * 1e3, 3))
k_eff = a1 * a2 / s
put_sci("s105-c3-k", k_eff)
val.add("s105-c3-tau", sig(1 / float(sig(k_eff, 3)), 3))       # s
# v2 (PC-239): during the induction period the product forms at k2[A*](t), not at the steady-state
# rate; integrating gives [P]/[A]init = k[t - (1 - e^-st)/s], while (k1[M]/s)(1 - e^-st) of A is
# in A* (the v1 key s105-c3-drop, kt = 0.038 percent, is retired)
c3_prod = k_eff * (t1 - (1 - math.exp(-s * t1)) / s)
c3_star = a1 / s * (1 - math.exp(-s * t1))
val.add("s105-c3-prod", sig(100 * c3_prod, 2))                 # 0.030 percent became product
val.add("s105-c3-star", sig(100 * c3_star, 2))                 # 0.090 percent is in A*
val.add("s105-c3-fall", sig(100 * (c3_prod + c3_star), 2))     # [A] has fallen by 0.12 percent
# check against the exact solution of the two linear equations (A, A*) with [A]0 = 1
tr = -(a1 + s)
det = a1 * s - am1 * a1
lf = (tr - math.sqrt(tr * tr - 4 * det)) / 2         # fast eigenvalue
ls = (tr + math.sqrt(tr * tr - 4 * det)) / 2         # slow eigenvalue


def exact(t):
    # A' = -a1 A + am1 B ; B' = a1 A - s B ; A(0) = 1, B(0) = 0
    cB = a1 / (ls - lf)
    B = cB * (math.exp(ls * t) - math.exp(lf * t))
    A = ((ls + s) * cB * math.exp(ls * t) - (lf + s) * cB * math.exp(lf * t)) / a1
    return A, B


A_t, B_t = exact(t1)
assert abs(B_t / (a1 * A_t / s) - 0.99) < 0.002, B_t / (a1 * A_t / s)
# the induction-model percentages agree with the full linear system (PC-239)
assert sig(100 * (1 - A_t), 2) == sig(100 * (c3_prod + c3_star), 2)
assert sig(100 * B_t, 2) == sig(100 * c3_star, 2)
assert sig(100 * (1 - A_t - B_t), 2) == sig(100 * c3_prod, 2)
print(f"C3: t(1%) {t1 * 1e3:.3f} ms; exact B/Bss at that time {B_t / (a1 * A_t / s):.4f}; "
      f"k {k_eff:.4f} s-1; slow eigenvalue {ls:.5f}")

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
for T in (500, 600):
    print(T, {k: f"{v:.4e}" for k, v in HB[T].items()})
print("NO: k", k_no, "molar", k_no * CONV ** 2, "Ea", Ea_no)
print("lead den", den_lead, "pct", 100 / den_lead, "ss Br/Br2", math.sqrt(HB[500]["Kc"] / c_br2),
      "tH", t_H, "tBr", t_Br)
print("P4 v", v4, "P5", P5)
