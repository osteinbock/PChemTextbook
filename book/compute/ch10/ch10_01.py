"""Section 10.1 Measuring how fast a reaction runs: every number, both figures, the practice items
and challenges.

Writes compute/out/ch10_01.tex (values for the text, table, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch10_01_tangent.{pdf,svg,csv} and
figures/ch10_01_loglog.{pdf,svg,csv}.

Registry values used (registry/data.json):
  kinetics.NO_O2_termolecular.k_298_iupac (2 NO + O2, v = k[NO]^2[O2], 2.0e-38 cm6 molecule-2 s-1
    at 298 K; IUPAC); the temperature 298 K is read from its conditions;
  kinetics.OH_CH4.berg_2024_methane_mixing_ratio (63 ppmv), berg_2024_zero_decay (2.5 s-1),
    berg_2024_arrhenius.k_294 (6.1e-15 cm3 molecule-1 s-1), and berg_2024_pressure (1000 hPa) and
    berg_2024_reference_temperature (294 K), the last two added by this writer from the entries'
    conditions (Berg et al. 2024, Table 1, p. 13721; Sect. 2, p. 13720);
  kinetics.OH_CH4.k_298_iupac (P2) and kinetics.NO_O3.k_298_iupac (P3);
  kinetics.fast_reaction_methods.flow_mixing_time_eigen and
    flash_photolysis_time_resolution_porter (orders of magnitude, printed as "about");
  materials.dry_air.composition (O2 mole fraction, C1); constants N_A, k_B; R = k_B N_A.

Rate convention: k always refers to v = (1/nu_J) d[J]/dt (IUPAC, registry_values.md).

Generated data (packet, Section 5, "Missing"): no measured initial-rate data set or
concentration-time curve is stored. The tangent figure, the initial-rate table and the log-log
figure are computed from the measured rate law v = k[NO]^2[O2] with the registry k, without noise;
the text and captions say so. For [NO]0 = 2[O2]0 the rate law has the closed-form solution
[O2] = [O2]0 / sqrt(1 + 8 k [O2]0^2 t), used for the curve (the text does not show it; 10.2 owns
integration).

Registry check (work/ch10/flags_registry.json): N1-N4, N6, N8 concern keys this section does not
use; N5 is a source-locator error in flow_mixing_time_eigen, whose value is right, and the text
prints no locator. N7 (14 measurements at seven nominal temperatures, not 14 temperatures) does
not arise: the In practice box describes one run at 294 K and no temperature series.

NO2 pairs into N2O4 (editor, 2026-11-13): at the figure mixture's concentrations the fast
equilibrium 2 NO2 <=> N2O4 binds a large part of the NO2 formed. The tangent figure therefore
plots [O2], which the pairing does not touch (nor [NO]); the pressure example computes the end
pressure and the halfway reading with the pairing included, K of N2O4 <=> 2 NO2 from the JANAF
Gibbs energies of formation (species.NO2, species.N2O4 dGf_298_g, as Example 8.1), converted
to concentrations with RT/p (standards.p_standard).

Chosen inputs (not registry data; written once here, printed through \\val): the concentrations of
the figure mixture and of the five runs of Table 10.1 and the Your turn; the time of the second
tangent (20 s); the ammonia rate of P1; the NO + O3 runs of P3; the mixture of P4 (run 4); the
methane mixing ratio (25 ppmv) and the target k_obs (20 s-1) of P5; the NO levels of C1 (500 ppmv
and 50 ppbv, illustrative); the 1 percent tolerance and 0.200 mmol/L NO of C3.

Rounding: shared sig(); rate constants keep the source's two figures; where a step prints its
inputs, the printed result is computed from the printed inputs and asserted to agree with the
unrounded chain.
"""
import csv
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

KIN = DATA["kinetics"]
NA = const("N_A")
KB = const("k_B")
R = gas_constant()

val = Values("ch10_01")


def put(key, text):
    return val.add(key, text)


def mant_exp(x, n=2):
    """Mantissa (n significant figures) and exponent of x, as two strings."""
    e = math.floor(math.log10(abs(x)))
    m = float(sig(x / 10 ** e, n))
    if m >= 10:
        e += 1
    return sig(x / 10 ** e, n), str(e)


def sci(key, x, n=2):
    m, e = mant_exp(x, n)
    put(key + "-m", m)
    put(key + "-e", e)
    return float(m) * 10 ** int(e)


def same(a, b, n):
    """Two values that print the same to n significant figures."""
    assert sig(a, n) == sig(b, n), (a, b, n)


def words(s):
    return s.replace("-", "−")


# ---------------------------------------------------------------------------------------
# 2 NO + O2 -> 2 NO2: the rate constant in both units
# ---------------------------------------------------------------------------------------
e_no = KIN["NO_O2_termolecular"]["k_298_iupac"]
assert e_no["unit"] == "cm6 molecule-2 s-1"
T = int(e_no["conditions"].split()[0])                  # "298 K; ..." -> 298 (IUPAC "298 K")
assert T == 298
put("s101-T", str(T))
k_mol = e_no["value"]                                   # cm6 molecule-2 s-1
km = sci("s101-kmol", k_mol, 2)                         # 2.0e-38
NA_pr = sci("s101-NA", NA, 4)                           # 6.022e23
k3 = k_mol * NA ** 2 / 1000 ** 2                        # L2 mol-2 s-1 (unrounded, 7253)
k3_pr = sci("s101-k", km * NA_pr ** 2 / 1e6, 2)         # 7.3e3 from the printed inputs
same(k3, k3_pr, 2)
put("s101-cm3L", "1000")                                # cm3 per L (definition of the liter)

RT = R * T                                              # J mol-1
RT_pr = float(sig(RT / 1000, 4))                        # 2.478 kJ mol-1 (four figures, so that
put("s101-RT", f"{RT_pr:.3f}")                          # products with it keep three)

# ---------------------------------------------------------------------------------------
# Figure 1 mixture: [NO]0 = 4.00 mmol/L, [O2]0 = 2.00 mmol/L (stoichiometric)
# ---------------------------------------------------------------------------------------
NO0, O20 = 4.00e-3, 2.00e-3                             # mol L-1 (chosen)
put("s101-f-NO", f"{NO0 * 1e3:.2f}")
put("s101-f-O2", f"{O20 * 1e3:.2f}")
put("s101-f-tot", f"{(NO0 + O20) * 1e3:.2f}")


def o2_of_t(t):
    """[O2](t) in mol/L for [NO]0 = 2[O2]0 (closed form of d[O2]/dt = -4k[O2]^3)."""
    return O20 / math.sqrt(1 + 8 * k3 * O20 ** 2 * t)


def rate_of_t(t):
    """v(t) in mol L-1 s-1; d[O2]/dt = -v."""
    x = o2_of_t(t)
    return k3 * (2 * x) ** 2 * x


t_half = 3 / (8 * k3 * O20 ** 2)                        # half of the O2 used
assert abs(o2_of_t(t_half) - O20 / 2) < 1e-12
put("s101-f-thalf", sig(t_half, 2))
v0 = rate_of_t(0) * 1e3                                 # mmol L-1 s-1; slope of [O2] is -v0
s0 = 2 * v0                                             # NO lost, NO2 formed, mmol L-1 s-1
put("s101-f-s0", sig(s0, 3))                            # 0.464
put("s101-f-v0", sig(v0, 3))                            # 0.232
same(float(sig(v0, 3)) * 2, s0, 3)
T1 = 20.0                                               # s, second tangent (chosen)
put("s101-f-t1", f"{T1:.0f}")
c1 = o2_of_t(T1) * 1e3                                  # [O2] at 20 s, mmol L-1
s1 = rate_of_t(T1) * 1e3                                # minus the slope at 20 s
put("s101-f-c1", sig(c1, 3))
put("s101-f-s1", sig(s1, 3))                            # 0.0173
put("s101-f-ratio", sig(float(sig(v0, 3)) / float(sig(s1, 3)), 2))
same(v0 / s1, float(sig(v0, 3)) / float(sig(s1, 3)), 2)
TMAX = 60.0
put("s101-f-tmax", f"{TMAX:.0f}")
c_end = o2_of_t(TMAX) * 1e3
put("s101-f-cend", sig(c_end, 3))
YMAX = 2.2                                              # mmol L-1, top of the figure's axis

# P10.2: chords of the [O2] curve around t = 20 s (four-figure values of the computed curve)
PT = (10.0, 30.0, 18.0, 22.0)
o2p = [float(sig(o2_of_t(t) * 1e3, 4)) for t in PT]
for t, c in zip(PT, o2p):
    put(f"s101-pt-t{t:.0f}", f"{t:.0f}")
    put(f"s101-pt-c{t:.0f}", f"{c:.4f}")
wide = (o2p[1] - o2p[0]) / (PT[1] - PT[0])
narrow = (o2p[3] - o2p[2]) / (PT[3] - PT[2])
put("s101-pt-dw", f"{o2p[0] - o2p[1]:.4f}")             # drop over the wide interval
put("s101-pt-dn", f"{o2p[2] - o2p[3]:.4f}")             # drop over the narrow interval
put("s101-pt-iw", f"{PT[1] - PT[0]:.0f}")
put("s101-pt-in", f"{PT[3] - PT[2]:.0f}")
put("s101-pt-sw", sig(-wide, 3))                       # 0.0194 (magnitude)
put("s101-pt-sn", sig(-narrow, 3))                     # 0.0174
assert abs(-narrow - s1) / s1 < 0.01 and abs(-wide - s1) / s1 > 0.1
put("s101-pt-v", sig(-narrow, 3))
put("s101-pt-dno", sig(2 * float(sig(-narrow, 3)), 3))   # -d[NO]/dt = 2v

# The pairing of NO2: 2 NO2 <=> N2O4, fast; Kc = [N2O4]/[NO2]^2 in L mol-1
dG_diss = 2 * DATA["species"]["NO2"]["dGf_298_g"]["value"] - DATA["species"]["N2O4"]["dGf_298_g"]["value"]
K_diss = math.exp(-dG_diss * 1000 / (R * 298.15))      # N2O4 <=> 2 NO2, Example 8.1 (0.15)
assert abs(K_diss - 0.1484) < 0.0005                    # registry derive
P_STD = DATA["standards"]["p_standard"]["value"]
Kc_dim = (R * T / P_STD) * 1000 / K_diss               # L mol-1 for 2 NO2 <=> N2O4


def paired(N):
    """[NO2] and [N2O4] (mol L-1) when N mol L-1 of NO2 has formed in total."""
    free = (-1 + math.sqrt(1 + 8 * Kc_dim * N)) / (4 * Kc_dim)
    return free, (N - free) / 2


def gas_total(x):
    """Total gas concentration (mol L-1) at extent x (mol L-1) with the pairing included."""
    free, dim = paired(2 * x)
    return (NO0 - 2 * x) + (O20 - x) + free + dim

# early drift of the rate (run 3 = figure mixture): 5 percent of the O2 used
f5 = 0.05
put("s101-f-pct5", f"{f5 * 100:.0f}")
put("s101-f-drop5", sig(100 * (1 - (1 - f5) ** 3), 2))                 # rate falls by 14 percent
t5 = ((1 / (1 - f5)) ** 2 - 1) / (8 * k3 * O20 ** 2)
assert abs(o2_of_t(t5) - (1 - f5) * O20) < 1e-12
put("s101-f-t5", sig(t5, 2))                                          # 0.47 s
# isolation: B in 100-fold excess changes by at most 1 percent
ISO_FAC = 100
put("s101-iso-fac", f"{ISO_FAC}")
put("s101-iso-pct", f"{100 / ISO_FAC:.0f}")

# pressure of the figure mixture: dp/dt = -RT v (v in mol m-3 s-1 = mmol L-1 s-1)
p0 = (NO0 + O20) * 1000 * RT                            # Pa
p0_pr = float(sig(RT_pr * 1e3 * (NO0 + O20) * 1000 / 1000, 3))   # kPa from printed RT
same(p0 / 1000, p0_pr, 3)
put("s101-f-p0", sig(p0_pr, 3))                         # 14.9 kPa
dpdt = RT_pr * 1e3 * float(sig(v0, 3))                  # Pa s-1 from printed inputs
same(dpdt, RT * v0, 3)
put("s101-f-dpdt", sig(dpdt, 3))                        # 575
p_inf = RT_pr * NO0 * 1000                                            # kPa, all NO2 (4.00 mmol/L)
same(p_inf, RT * NO0 * 1000 / 1000, 3)
put("s101-f-pinf", sig(p_inf, 3))                                     # 9.91 without the pairing
put("s101-f-dppct", sig(100 * float(sig(dpdt, 3)) / (p0_pr * 1000), 2))
# with the pairing 2 NO2 <=> N2O4 (two figures: K has two)
p_end = RT * gas_total(O20) * 1000 / 1000                             # kPa
put("s101-f-pend", sig(p_end, 2))                                     # 7.8
_K, Kc_dim = Kc_dim, (R * T / P_STD) * 1000 / float(sig(K_diss, 2))   # Example 8.1 prints 0.15
assert sig(RT * gas_total(O20), 2) == sig(p_end, 2)                    # same with the printed K
Kc_dim = _K
free_end, dim_end = paired(2 * O20)
put("s101-f-dimpct", sig(100 * 2 * dim_end / (2 * O20), 2))          # percent of NO2 paired
p_mid = (p0 / 1000 + p_end) / 2
lo, hi = 0.0, O20
for _ in range(200):                                                  # bisection for the extent
    mid = (lo + hi) / 2
    if RT * gas_total(mid) > p_mid:
        lo = mid
    else:
        hi = mid
x_mid = (lo + hi) / 2
put("s101-f-midpct", sig(100 * x_mid / O20, 2))                       # 54
t_mid = ((O20 / (O20 - x_mid)) ** 2 - 1) / (8 * k3 * O20 ** 2)
assert abs(o2_of_t(t_mid) - (O20 - x_mid)) < 1e-12
put("s101-f-midt", sig(t_mid, 2))                                     # 16

# ---------------------------------------------------------------------------------------
# Fast reactions (orders of magnitude, 1967)
# ---------------------------------------------------------------------------------------
fm = KIN["fast_reaction_methods"]
put("s101-flow-ms", sig(fm["flow_mixing_time_eigen"]["value"] * 1e3, 1))
fp = fm["flash_photolysis_time_resolution_porter"]["value"]
put("s101-fp-ms", sig(fp["first_apparatus"] * 1e3, 1))
put("s101-fp-us", sig(fp["later"] * 1e6, 1))
put("s101-fp-ns", sig(fp["1967"] * 1e9, 1))
put("s101-fp-year", "1967")                             # the key of the registry value
assert "1967" in fp

# ---------------------------------------------------------------------------------------
# Misconception: H2 + Br2, v0 = k[H2][Br2]^(1/2)
# ---------------------------------------------------------------------------------------
put("s101-br-fac", sig(2 ** 0.5, 3))                    # 1.41

# ---------------------------------------------------------------------------------------
# Table: initial rates at 298 K, computed from v0 = k[NO]0^2[O2]0
# ---------------------------------------------------------------------------------------
RUNS = [(1.00, 2.00), (2.00, 2.00), (4.00, 2.00), (2.00, 4.00), (2.00, 8.00)]   # mmol/L
assert RUNS[2] == (NO0 * 1e3, O20 * 1e3)                # run 3 is the mixture of Figure 1
V0 = []
for i, (a, b) in enumerate(RUNS, 1):
    v = k3 * (a * 1e-3) ** 2 * (b * 1e-3) * 1e6         # umol L-1 s-1
    V0.append(float(sig(v, 3)))
    put(f"s101-r{i}-NO", f"{a:.2f}")
    put(f"s101-r{i}-O2", f"{b:.2f}")
    put(f"s101-r{i}-v", sig(v, 3))
put("s101-nruns", str(len(RUNS)))
assert sig(V0[2], 3) == sig(v0 * 1e3, 3)               # 232 umol = 0.232 mmol

# Worked example
ra = V0[1] / V0[0]
put("s101-ex-ra", f"{ra:.2f}")
ca = RUNS[1][0] / RUNS[0][0]
put("s101-ex-ca", f"{ca:.2f}")
ln_ra, ln_ca = math.log(float(f"{ra:.2f}")), math.log(ca)
put("s101-ex-lnra", f"{ln_ra:.3f}")
put("s101-ex-lnca", f"{ln_ca:.3f}")
alpha = float(f"{ln_ra:.3f}") / float(f"{ln_ca:.3f}")
put("s101-ex-alpha", f"{alpha:.2f}")
assert f"{alpha:.2f}" == "2.00"
rb = V0[3] / V0[1]
put("s101-ex-rb", f"{rb:.2f}")
cb = RUNS[3][1] / RUNS[1][1]
put("s101-ex-cb", f"{cb:.2f}")
beta = math.log(float(f"{rb:.2f}")) / math.log(cb)
put("s101-ex-beta", f"{beta:.2f}")
assert f"{beta:.2f}" == "1.00"
put("s101-ex-lnrb", f"{math.log(float(f'{rb:.2f}')):.3f}")
put("s101-ex-lncb", f"{math.log(cb):.3f}")
# k from run 2
v2 = V0[1] * 1e-6                                       # mol L-1 s-1
sci("s101-ex-v2", v2, 3)                                # 5.80e-5
assert RUNS[1][0] == RUNS[1][1]                         # run 2: [NO]0 = [O2]0
sci("s101-ex-c", RUNS[1][0] * 1e-3, 3)                  # 2.00e-3 mol L-1
den = (RUNS[1][0] * 1e-3) ** 2 * (RUNS[1][1] * 1e-3)
sci("s101-ex-den", den, 3)                              # 8.00e-9
assert int(val.items[-1][1]) == 3 * int(mant_exp(RUNS[1][0] * 1e-3, 3)[1])   # exponents add
k_ex = sci("s101-ex-k", v2 / den, 3)                    # 7.25e3
same(k_ex, k3, 2)
# Your turn
YT = (3.00, 5.00)
put("s101-yt-NO", f"{YT[0]:.2f}")
put("s101-yt-O2", f"{YT[1]:.2f}")
v_yt = k_ex * (YT[0] * 1e-3) ** 2 * (YT[1] * 1e-3) * 1e6
same(v_yt, k3 * (YT[0] * 1e-3) ** 2 * (YT[1] * 1e-3) * 1e6, 3)
put("s101-yt-v", sig(v_yt, 3))

# ---------------------------------------------------------------------------------------
# Figure 2 values: least-squares slopes of ln v0 against ln c for the two series
# ---------------------------------------------------------------------------------------
def slope(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)


SER_A = [0, 1, 2]                                       # [NO]0 varied at [O2]0 = 2.00
SER_B = [1, 3, 4]                                       # [O2]0 varied at [NO]0 = 2.00
xa = [math.log(RUNS[i][0]) for i in SER_A]
ya = [math.log(V0[i]) for i in SER_A]
xb = [math.log(RUNS[i][1]) for i in SER_B]
yb = [math.log(V0[i]) for i in SER_B]
sa, sb = slope(xa, ya), slope(xb, yb)
put("s101-g-sa", f"{sa:.2f}")
put("s101-g-sb", f"{sb:.2f}")
assert f"{sa:.2f}" == "2.00" and f"{sb:.2f}" == "1.00"

# ---------------------------------------------------------------------------------------
# In practice: OH + CH4 in the flow tube of Berg et al. (2024)
# ---------------------------------------------------------------------------------------
oh = KIN["OH_CH4"]
x_ch4 = oh["berg_2024_methane_mixing_ratio"]["value"] * 1e-6       # mol/mol
assert oh["berg_2024_methane_mixing_ratio"]["unit"].startswith("ppmv")
put("s101-ip-x", f"{oh['berg_2024_methane_mixing_ratio']['value']:g}")
assert oh["berg_2024_pressure"]["unit"] == "hPa"
p_ft = oh["berg_2024_pressure"]["value"] * 100                       # Pa
put("s101-ip-p", f"{oh['berg_2024_pressure']['value']:g}")           # 1000 hPa
put("s101-ip-pbar", sig(p_ft / 1e5, 3))                              # 1.00 bar
p_pr = sci("s101-ip-pPa", p_ft, 3)                                   # 1.00e5 Pa
T_ft = oh["berg_2024_reference_temperature"]["value"]
put("s101-ip-T", f"{T_ft:g}")
kB_pr = sci("s101-kB", KB, 4)                                        # 1.381e-23
kBT_pr = sci("s101-ip-kBT", kB_pr * T_ft, 3)                         # 4.06e-21 J
same(kBT_pr, KB * T_ft, 3)
n_ch4 = x_ch4 * p_ft / (KB * T_ft) / 1e6                             # molecule cm-3
n_pr = sci("s101-ip-c", x_ch4 * p_pr / kBT_pr / 1e6, 3)              # 1.55e15
same(n_ch4, n_pr, 3)
sci("s101-ip-cm3", x_ch4 * p_pr / kBT_pr, 3)                         # m-3 (1.55e21)
k294 = oh["berg_2024_arrhenius"]["value"]["k_294"]
k294_pr = sci("s101-ip-k", k294, 2)                                  # 6.1e-15
sci("s101-ip-kL", k294_pr * float(sig(NA, 4)) / 1000, 2)             # 3.7e6 L mol-1 s-1
same(k294 * NA / 1000, k294_pr * float(sig(NA, 4)) / 1000, 2)
kobs = k294_pr * n_pr
same(kobs, k294 * n_ch4, 2)
put("s101-ip-kobs", sig(kobs, 2))                                    # 9.5
loss = oh["berg_2024_zero_decay"]["value"]
put("s101-ip-loss", f"{loss:.1f}")
tot = float(sig(kobs, 2)) + loss
put("s101-ip-tot", f"{tot:.1f}")                                     # 12.0
assert abs((k294 * n_ch4 + loss) - 11.97) < 0.01                     # registry derive
put("s101-ip-share", sig(100 * float(sig(kobs, 2)) / tot, 2))         # percent from methane

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 ammonia converter: d[NH3]/dt = 2.40 mmol L-1 s-1 (chosen, illustrative)
p1 = 2.40
put("s101-p1-nh3", f"{p1:.2f}")
put("s101-p1-v", f"{p1 / 2:.2f}")
put("s101-p1-n2", f"{p1 / 2:.2f}")
put("s101-p1-h2", f"{3 * p1 / 2:.2f}")
put("s101-p1-vhalf", f"{p1:.2f}")

# P2 units; OH + CH4 at 298 K in L mol-1 s-1
k_oh = oh["k_298_iupac"]["value"]
assert oh["k_298_iupac"]["conditions"].startswith("298 K")
k_oh_pr = sci("s101-p2-k", k_oh, 2)                                  # 6.4e-15
sci("s101-p2-kL", k_oh_pr * float(sig(NA, 4)) / 1000, 2)             # 3.9e6
same(k_oh * NA / 1000, k_oh_pr * float(sig(NA, 4)) / 1000, 2)

# P3 NO + O3 initial rates computed from v = k[NO][O3] (IUPAC k at 298 K)
e_o3 = KIN["NO_O3"]["k_298_iupac"]
assert e_o3["conditions"].startswith("298 K")
k_o3 = e_o3["value"] * NA / 1000                                     # L mol-1 s-1
P3 = [(2.00, 1.00), (5.00, 1.00), (2.00, 3.00)]                      # umol/L (chosen)
P3V = []
for i, (a, b) in enumerate(P3, 1):
    v = k_o3 * a * 1e-6 * b * 1e-6
    P3V.append(float(sig(v / 1e-5, 3)))
    put(f"s101-p3-r{i}-NO", f"{a:.2f}")
    put(f"s101-p3-r{i}-O3", f"{b:.2f}")
    put(f"s101-p3-r{i}-v", sig(v / 1e-5, 3))                         # in 1e-5 mol L-1 s-1
p3a = math.log(P3V[1] / P3V[0]) / math.log(P3[1][0] / P3[0][0])
p3b = math.log(P3V[2] / P3V[0]) / math.log(P3[2][1] / P3[0][1])
put("s101-p3-ra", sig(P3V[1] / P3V[0], 3))
put("s101-p3-rb", sig(P3V[2] / P3V[0], 3))
put("s101-p3-ca", f"{P3[1][0] / P3[0][0]:.2f}")
put("s101-p3-cb", f"{P3[2][1] / P3[0][1]:.2f}")
put("s101-p3-lnra", f"{math.log(float(sig(P3V[1] / P3V[0], 3))):.3f}")
put("s101-p3-lnca", f"{math.log(P3[1][0] / P3[0][0]):.3f}")
put("s101-p3-lnrb", f"{math.log(float(sig(P3V[2] / P3V[0], 3))):.3f}")
put("s101-p3-lncb", f"{math.log(P3[2][1] / P3[0][1]):.3f}")
pa = float(f"{math.log(float(sig(P3V[1] / P3V[0], 3))):.3f}") / float(f"{math.log(P3[1][0] / P3[0][0]):.3f}")
pb = float(f"{math.log(float(sig(P3V[2] / P3V[0], 3))):.3f}") / float(f"{math.log(P3[2][1] / P3[0][1]):.3f}")
put("s101-p3-alpha", f"{pa:.2f}")
put("s101-p3-beta", f"{pb:.2f}")
assert f"{pa:.2f}" == "1.00" and f"{pb:.2f}" == "1.00" and abs(p3a - 1) < 0.01 and abs(p3b - 1) < 0.01
# k from run 3 (run 1 gives 1.085e7, a rounding boundary against the unrounded 1.084e7)
p3k = sci("s101-p3-k", P3V[2] * 1e-5 / (P3[2][0] * 1e-6 * P3[2][1] * 1e-6), 3)   # L mol-1 s-1
assert sig(p3k, 3) == sig(k_o3, 3)
p3km = sci("s101-p3-kmol", p3k * 1000 / float(sig(NA, 4)), 3)       # cm3 molecule-1 s-1
same(p3km, e_o3["value"], 2)
sci("s101-p3-kreg", e_o3["value"], 2)
sci("s101-p3-den", P3[2][0] * 1e-6 * P3[2][1] * 1e-6, 3)              # 6.00e-12

# P4 pressure change of run 1 (NO 1.00, O2 2.00 mmol/L) at 298 K
r4 = RUNS[0]
v4 = V0[0] / 1000                                                     # mol m-3 s-1 (= mmol L-1 s-1)
put("s101-p4-v", f"{v4:.4f}")
p4_p0 = RT_pr * (r4[0] + r4[1])                                       # kPa (mol m-3 x kJ mol-1)
same(p4_p0, RT * (r4[0] + r4[1]) / 1000, 3)
put("s101-p4-tot", f"{r4[0] + r4[1]:.2f}")
put("s101-p4-p0", sig(p4_p0, 3))
p4_dp = RT_pr * 1e3 * v4
same(p4_dp, RT * k3 * (r4[0] * 1e-3) ** 2 * r4[1] * 1e-3 * 1e3, 3)
put("s101-p4-dp", sig(p4_dp, 3))
put("s101-p4-pct", sig(100 * float(sig(p4_dp, 3)) / (float(sig(p4_p0, 3)) * 1000), 2))
put("s101-p4-dno2", sig(2 * V0[0], 3))                                # umol L-1 s-1

# P5 flow tube at 25 ppmv; methane needed for k_obs = 20 s-1
p5x = 25
put("s101-p5-x", f"{p5x}")
p5n = sci("s101-p5-c", p5x * 1e-6 * p_pr / kBT_pr / 1e6, 3)           # molecule cm-3
same(p5n, p5x * 1e-6 * p_ft / (KB * T_ft) / 1e6, 3)
sci("s101-p5-cm", p5x * 1e-6 * p_pr / kBT_pr, 3)                    # m-3
p5k = k294_pr * p5n
put("s101-p5-kobs", sig(p5k, 2))
put("s101-p5-tot", f"{float(sig(p5k, 2)) + loss:.1f}")
p5t = 20
put("s101-p5-target", f"{p5t}")
p5nn = sci("s101-p5-cn", p5t / k294_pr, 2)                            # molecule cm-3 (two figures,
p5xx = p5nn * 1e6 * kBT_pr / p_pr * 1e6                               # as k and the target)
same(p5xx, p5t / k294 * 1e6 * KB * T_ft / p_ft * 1e6, 2)
sci("s101-p5-cnm3", p5nn * 1e6, 2)
sci("s101-p5-xx", p5xx, 2)                                            # 1.3e2 ppmv

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 NO in air: [O2] in air at 1 bar, 298 K; pseudo-second-order k[O2]; fractional NO loss
x_o2_reg = [r["x"] for r in DATA["materials"]["dry_air"]["composition"]["value"] if r["species"] == "O2"][0]
x_o2 = float(sig(x_o2_reg, 4))                                       # 0.2095, as Chapters 1, 7, 9
put("s101-c1-xo2", f"{x_o2:.4f}")
p_std = DATA["standards"]["p_standard"]["value"]
put("s101-c1-p", f"{p_std / 1e5:g}")
sci("s101-c1-pPa", p_std, 3)                                         # 1.00e5 Pa
RT4 = RT_pr * 1000                                                   # 2478 J mol-1
put("s101-RTJ", f"{RT4:.0f}")
put("s101-Lm3", "1000")                                              # L per m3 (definition)
ctot = sci("s101-c1-ctot", p_std / RT4 / 1000, 3)                    # mol/L, 4.04e-2
same(ctot, p_std / RT / 1000, 3)
co2 = sci("s101-c1-co2", x_o2 * p_std / RT4 / 1000, 3)                             # 8.45e-3 mol/L
assert abs(co2 / (x_o2_reg * p_std / RT / 1000) - 1) < 0.002   # printed chain (8.45) vs 8.455
put("s101-c1-co2m3", sig(x_o2 * p_std / RT4, 3))                    # 8.45 mol m-3
kp = k3_pr * co2
assert abs(kp / (k3 * x_o2 * p_std / RT / 1000) - 1) < 0.01   # printed k has two figures
put("s101-c1-kp", sig(kp, 2))                                        # L mol-1 s-1
kp_pr = float(sig(kp, 2))
C1 = (500, "ppmv", 1e-6), (50, "ppbv", 1e-9)
for tag, (n, unit, f) in zip(("hi", "lo"), C1):
    put(f"s101-c1-{tag}", f"{n}")
    cno = sci(f"s101-c1-{tag}-c", n * f * ctot, 3)
    frac = sci(f"s101-c1-{tag}-f", 2 * kp_pr * cno, 2)
    assert abs(frac / (2 * kp * n * f * p_std / RT / 1000) - 1) < 0.03
put("s101-c1-hi-pct", sig(100 * 2 * kp_pr * float(sig(500e-6 * ctot, 3)), 2))
put("s101-c1-ratio-e", str(round(math.log10(500e-6 / 50e-9))))       # 4

# C2 order 3/2: conversion factor (N_A/1000)^(1/2); beta from a ratio of 1.41
sci("s101-c2-fac", (float(sig(NA, 4)) / 1000) ** 0.5, 3)            # 2.45e10
put("s101-c2-fac3", sig(3 ** 0.5, 3))                                # 1.73
lr = math.log(float(sig(2 ** 0.5, 3)))
put("s101-c2-ln141", f"{lr:.3f}")
put("s101-c2-ln2", f"{math.log(2):.3f}")
put("s101-c2-beta", sig(float(f"{lr:.3f}") / float(f"{math.log(2):.3f}"), 2))

# C3 isolation design: [O2] within 1 percent while half the NO reacts
tol = 0.01
put("s101-c3-pct", f"{tol * 100:.0f}")
fac = 0.5 * 0.5 / tol                                                 # [O2]0/[NO]0 >= 25
put("s101-c3-fac", f"{fac:.0f}")
c3no = 0.400                       # mmol/L (0.200 put k_obs on a rounding boundary, 36.5)
put("s101-c3-NO", f"{c3no:.3f}")
c3o2 = fac * c3no
put("s101-c3-O2", f"{c3o2:.1f}")
sci("s101-c3-O2mol", c3o2 * 1e-3, 3)                                 # 1.00e-2 mol/L
put("s101-c3-dO2", f"{c3no / 4:.3f}")
c3k = k3_pr * c3o2 * 1e-3
put("s101-c3-kobs", sig(c3k, 2))                                     # 73 L mol-1 s-1
assert sig(c3k, 2) == sig(k3 * c3o2 * 1e-3, 2)
c3v = sci("s101-c3-v", float(sig(c3k, 2)) * (c3no * 1e-3) ** 2, 2)
assert abs(c3v / (k3 * c3o2 * 1e-3 * (c3no * 1e-3) ** 2) - 1) < 0.05

# ---------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

# Figure 1: [O2] against t with tangents at 0 and 20 s (the pairing of NO2 does not touch [O2])
N = 300
ts = [TMAX * i / N for i in range(N + 1)]
cs = [o2_of_t(t) * 1e3 for t in ts]
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.plot(ts, cs, color=GARNET, lw=1.4, ls="-")
ta = [0, 4.5]                                           # the two tangents do not meet
ax.plot(ta, [O20 * 1e3 - v0 * t for t in ta], color=BLUE, lw=1.2, ls=(0, (5, 2)))
tb = [9, 40]
ax.plot(tb, [c1 - s1 * (t - T1) for t in tb], color=BLUE, lw=1.2, ls=(0, (5, 2)))
ax.plot([0, T1], [O20 * 1e3, c1], "o", color=SLATE, ms=3.5, clip_on=False, zorder=5)
ax.text(5.5, O20 * 1e3 + 0.02, f"slope −{sig(v0, 3)} mmol L$^{{-1}}$ s$^{{-1}}$ at $t$ = 0",
        color=BLUE, ha="left", va="bottom")
ax.text(12, 0.36, f"slope −{sig(s1, 3)} mmol L$^{{-1}}$ s$^{{-1}}$\nat $t$ = {T1:.0f} s",
        color=BLUE, ha="left", va="top")
ax.text(52, o2_of_t(52) * 1e3 + 0.08, "[O$_2$]", color=GARNET, ha="center", va="bottom")
ax.set_xlim(0, TMAX)
ax.set_ylim(0, YMAX)
ax.set_xlabel("Time, $t$/s")
ax.set_ylabel("Concentration, [O$_2$]/(mmol L$^{-1}$)")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch10_01_tangent." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch10_01_tangent.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Time/s", "[O2]/(mmol L−1)", "Slope d[O2]/dt/(mmol L−1 s−1)"])
    for i in range(0, N + 1, 15):
        t = ts[i]
        w.writerow([f"{t:.0f}", f"{o2_of_t(t) * 1e3:.3f}", words(f"{-rate_of_t(t) * 1e3:.4f}")])

put("s101-fig1-alt", (
    "Graph of oxygen concentration against time for 2 NO + O2: the curve falls ever more slowly, "
    "and its tangent flattens as the reactants are used up."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
put("s101-fig1-long", (
    f"The horizontal axis is time from 0 to {TMAX:.0f} seconds, the vertical axis the concentration "
    f"of oxygen from 0 to {YMAX:.1f} millimoles per liter, for a mixture of {NO0 * 1e3:.2f} mmol/L "
    f"nitric oxide and {O20 * 1e3:.2f} mmol/L oxygen at {T} kelvin. The solid curve starts at "
    f"{O20 * 1e3:.2f} mmol/L, falls steeply, reaches {sig(o2_of_t(PT[0]) * 1e3, 3)} mmol/L at "
    f"{PT[0]:.0f} s and {sig(c1, 3)} mmol/L at {T1:.0f} s, and flattens to {sig(c_end, 3)} mmol/L at "
    f"{TMAX:.0f} s. Two dashed straight lines touch the curve. The one at time zero has slope "
    f"−{sig(v0, 3)} mmol per liter per second, minus the initial rate of reaction. The one at "
    f"{T1:.0f} s has slope −{sig(s1, 3)} mmol per liter per second, smaller in absolute value by a factor of about "
    f"{sig(float(sig(v0, 3)) / float(sig(s1, 3)), 2)}. Dots mark the two points of contact."))

# Figure 2: ln v0 against ln c for the two series
fig, ax = plt.subplots(figsize=(3.25, 2.5))
xx = [math.log(0.8), math.log(10)]
ia = 0
la = [ya[0] + sa * (x - xa[0]) for x in xx]
lb = [yb[0] + sb * (x - xb[0]) for x in xx]
ax.plot(xx, la, color=GARNET, lw=1.2, ls="-")
ax.plot(xx, lb, color=BLUE, lw=1.2, ls=(0, (5, 2)))
ax.plot(xb, yb, "s", color=BLUE, ms=7, mfc="none", mew=1.2, zorder=3)   # open squares
ax.plot(xa, ya, "o", color=GARNET, ms=4, mfc=GARNET, zorder=4)           # circles on top: run 2
                                                                         # shows a circle in a square
ax.text(xx[0] + 0.08, 6.5,
        "[NO]$_0$ varied,\n[O$_2$]$_0$ = %s mmol L$^{-1}$:\nslope %s" % (f"{RUNS[0][1]:.2f}", f"{sa:.2f}"),
        color=GARNET, ha="left", va="top")
ax.text(math.log(6.0), yb[0] + sb * (math.log(6.0) - xb[0]) - 0.22,
        "[O$_2$]$_0$ varied,\n[NO]$_0$ = %s mmol L$^{-1}$:\nslope %s" % (f"{RUNS[1][0]:.2f}", f"{sb:.2f}"),
        color=BLUE, ha="left", va="top")
ax.set_xlim(xx[0], xx[1])
YL2 = (2.0, 6.6)
ax.set_ylim(*YL2)
ax.set_xlabel("ln([J]$_0$/(mmol L$^{-1}$))")
ax.set_ylabel("ln($v_0$/(μmol L$^{-1}$ s$^{-1}$))")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch10_01_loglog." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch10_01_loglog.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Run", "Series", "[NO]0/(mmol L−1)", "[O2]0/(mmol L−1)", "v0/(µmol L−1 s−1)",
                "ln([J]0/(mmol L−1))", "ln(v0/(µmol L−1 s−1))"])
    for i in SER_A:
        w.writerow([i + 1, "[NO]0 varied", f"{RUNS[i][0]:.2f}", f"{RUNS[i][1]:.2f}", sig(V0[i], 3),
                    f"{math.log(RUNS[i][0]):.3f}", f"{math.log(V0[i]):.3f}"])
    for i in SER_B:
        w.writerow([i + 1, "[O2]0 varied", f"{RUNS[i][0]:.2f}", f"{RUNS[i][1]:.2f}", sig(V0[i], 3),
                    f"{math.log(RUNS[i][1]):.3f}", f"{math.log(V0[i]):.3f}"])

put("s101-fig2-alt", (
    "Graph of ln of initial rate against ln of initial concentration: two straight lines, slope 2 "
    "for nitric oxide and slope 1 for oxygen."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
put("s101-fig2-long", (
    "The horizontal axis is the natural logarithm of an initial concentration in millimoles per "
    f"liter, from {words(f'{xx[0]:.2f}')} to {xx[1]:.2f}; the vertical axis is the natural logarithm "
    f"of the initial rate in micromoles per liter per second, from {YL2[0]:.1f} to {YL2[1]:.1f}. "
    "Filled circles on a "
    f"solid line are runs 1, 2, and 3, in which the nitric oxide concentration is {RUNS[0][0]:.2f}, "
    f"{RUNS[1][0]:.2f}, and {RUNS[2][0]:.2f} mmol/L at {RUNS[0][1]:.2f} mmol/L oxygen; their "
    f"logarithms of the rate are {ya[0]:.2f}, {ya[1]:.2f}, and {ya[2]:.2f}, on a line of slope "
    f"{sa:.2f}. Open squares on a dashed line are runs 2, 4, and 5, in which the oxygen "
    f"concentration is {RUNS[1][1]:.2f}, {RUNS[3][1]:.2f}, and {RUNS[4][1]:.2f} mmol/L at "
    f"{RUNS[1][0]:.2f} mmol/L nitric oxide; their logarithms of the rate are {yb[0]:.2f}, "
    f"{yb[1]:.2f}, and {yb[2]:.2f}, on a line of slope {sb:.2f}. Run 2 belongs to both series and shows a circle inside a square. "
    "Every point lies on its line."))

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("k3 %.1f L2 mol-2 s-1; t_half %.2f s; s0 %.4f s1 %.5f c1 %.3f; p0 %.0f Pa dpdt %.1f"
      % (k3, t_half, s0, s1, c1, p0, RT * v0))
print("runs:", V0, "yt", v_yt, "kex", k_ex)
print("CH4 %.4e kobs %.3f; P3", n_ch4, k294 * n_ch4, P3V, p3k, p3km)
print("C1 ctot %.4e co2 %.4e kp %.2f" % (ctot, co2, kp))
