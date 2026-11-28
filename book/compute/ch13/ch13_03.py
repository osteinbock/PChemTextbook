"""Section 13.3 Discrete energies in atoms and solids: every number, the two figures and their data.

Writes compute/out/ch13_03.tex (values for the text, table, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch13_03_levels.{pdf,svg,csv} and
figures/ch13_03_solids.{pdf,svg,csv}.

Registry values used (registry/data.json):
- species.H.balmer_lines_nist_handbook: H I lines n = 3-9 -> 2, air wavelengths (NIST SRD 108). Of the
  three fine-structure components printed for H-alpha and H-beta, the strongest (largest printed
  intensity) is used, as in the registry check. The labels "(Fraunhofer C)", "(Fraunhofer F)" are the
  registry agent's and are not printed.
- species.Na.D_lines_nist_handbook (air wavelengths) and species.Na.energy_levels_asd (3p levels, vacuum
  wavenumbers above the ground level).
- species.C.janaf_table_graphite, species.Cu.janaf_table, species.Pb.janaf_table (NIST-JANAF).
- history: fraunhofer-solar-lines-1817, kirchhoff-bunsen-solar-sodium-1860, balmer-hydrogen-lines-1885,
  einstein-heat-capacity-1907 (years and the count of lines only).
- materials.visible_light.wavelength_range_nasa (the red end of the visible range).
- constants h, c, k_B, e, N_A; R = k_B N_A.

Registry numbers check (work/ch13/flags_registry.json) and how this script handles it:
- N1 (photon energies need vacuum wavelengths): the sodium photon energies come from the vacuum
  wavenumbers of the ASD levels (E = h c nu~), never from the air wavelengths. Hydrogen photon energies,
  which use the air-wavelength fit, are printed to three figures, where air and vacuum agree.
- N8 (trailing zeros dropped in the JSON): the sodium lines are printed with the decimals the NIST
  table prints (5889.950 and 5895.924 angstrom). Table 13.1 prints every hydrogen wavelength to
  0.001 nm, one precision per column (spec/formatting.md section 8; editor, 2026-11-14), which every
  NIST value supports (4101.74 angstrom, printed with two decimals, is 410.174 nm).
- The Balmer formula is fitted to the air wavelengths as stored (an empirical formula fitted to the
  data in hand; the text says once that they are measured in air) and not converted (packet rule).
- N2-N7, N9, N12 concern other sections (photoelectric effect, CMB, Wien constant, double slit, stars,
  spectrum boundaries). N10: no action (no citations in the text). N11 (Einstein's diamond data): not
  taken up; graphite stands in for diamond, as the packet allows (see the writer note).
- Printed results that follow from printed inputs are computed here from those rounded inputs.
"""
import csv
import math
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

h, c, kB, e, NA = (const(k) for k in ("h", "c", "k_B", "e", "N_A"))
R = gas_constant()
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C", "#2C2A29", "#565554"


def dec(x, d):
    """x rounded half-up to d decimals, as a plain string (sign included)."""
    q = Decimal(1).scaleb(-d) if d > 0 else Decimal(1)
    return str(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def rp(x, d):
    """The number a reader sees: x rounded half-up to d decimals, as a float."""
    return float(dec(x, d))


def rs(x, n):
    """The number a reader sees at n significant figures, as a float."""
    return float(sig(x, n))


def mant_exp(x, n):
    """Mantissa (n significant figures) and exponent for scientific notation."""
    ex = int(math.floor(math.log10(abs(x))))
    m = rs(x / 10**ex, n)
    if abs(m) >= 10:
        ex += 1
        m = rs(x / 10**ex, n)
    return sig(m, n), str(ex)


def hist(key):
    return DATA["history"][key]


val = Values("ch13_03")
EV = e                                      # J per eV (exact)
J_PER_EV_MOL = e * NA / 1000                # kJ mol-1 per eV

# =========================================================================================
# History (years and counts only)
# =========================================================================================
val.add("s133-fr-year", str(hist("fraunhofer-solar-lines-1817")["year"]))
assert "1814 and 1815" in hist("fraunhofer-solar-lines-1817")["statement"]
val.add("s133-fr-pres1", "1814")            # presented 1814 and 1815 (statement, asserted above)
val.add("s133-fr-pres2", "1815")
assert "about 574 lines" in hist("fraunhofer-solar-lines-1817")["statement"]
val.add("s133-fr-nlines", "574")
val.add("s133-kb-year", str(hist("kirchhoff-bunsen-solar-sodium-1860")["year"]))
val.add("s133-k-year", str(hist("kirchhoff-solar-sodium-1859")["year"]))   # Kirchhoff alone (PC-652, v2)
val.add("s133-balmer-year", str(hist("balmer-hydrogen-lines-1885")["year"]))
val.add("s133-einstein-year", str(hist("einstein-heat-capacity-1907")["year"]))
vis_lo, vis_hi = DATA["materials"]["visible_light"]["wavelength_range_nasa"]["value"]   # nm
val.add("s133-vis-hi", f"{vis_hi:g}")
val.add("s133-vis-lo", f"{vis_lo:g}")

# =========================================================================================
# Sodium: the D lines (air wavelengths) and the 3p levels (vacuum wavenumbers)
# =========================================================================================
na = {r["line"]: r["lambda_air"] for r in species("Na", "D_lines_nist_handbook")}
D2_air_nm, D1_air_nm = na["D2"] / 10, na["D1"] / 10
val.add("s133-na-d2", dec(D2_air_nm, 4))    # NIST prints 5889.950 and 5895.924 angstrom (N8)
val.add("s133-na-d1", dec(D1_air_nm, 4))
val.add("s133-na-dd", dec(rp(D1_air_nm, 4) - rp(D2_air_nm, 4), 4))
lv = species("Na", "energy_levels_asd")
p32 = [r for r in lv if r["conf"] == "2p6.3p" and r["J"] == "3/2"][0]["level"]   # cm-1
p12 = [r for r in lv if r["conf"] == "2p6.3p" and r["J"] == "1/2"][0]["level"]
val.add("s133-na-p32", dec(p32, 3))
val.add("s133-na-p12", dec(p12, 3))
split = p32 - p12
val.add("s133-na-split", dec(split, 3))
E_D2 = h * c * p32 * 100 / EV               # eV, vacuum wavenumber (N1)
E_D1 = h * c * p12 * 100 / EV
val.add("s133-na-E2", dec(E_D2, 4))
val.add("s133-na-E1", dec(E_D1, 4))
E_split = h * c * split * 100 / EV
val.add("s133-na-Esplit", dec(E_split * 1000, 3))     # meV -> printed as eV with 10^-3? (see text)
val.add("s133-na-Esplit-eV", sig(E_split, 3))          # three figures in prose (D24, v2)
assert abs(E_D2 - 2.1044) < 5e-5 and abs(E_D1 - 2.1023) < 5e-5
val.add("s133-na-fracinv", f"{rs(E_D2 / E_split, 1):.0f}")           # one part in about 1000 (D25, v2)
# vacuum wavelengths for practice item P2 (from the printed wavenumbers)
lvac2 = 1e7 / rp(p32, 3)                    # nm
lvac1 = 1e7 / rp(p12, 3)
val.add("s133-p2-vac2", dec(lvac2, 4))
val.add("s133-p2-vac1", dec(lvac1, 4))
val.add("s133-p2-d2", dec(rp(lvac2, 4) - rp(D2_air_nm, 4), 4))
val.add("s133-p2-d1", dec(rp(lvac1, 4) - rp(D1_air_nm, 4), 4))
val.add("s133-p2-pct", sig(100 * (rp(lvac2, 4) - rp(D2_air_nm, 4)) / rp(D2_air_nm, 4), 2))
val.add("s133-p2-dvac", dec(rp(lvac1, 4) - rp(lvac2, 4), 4))
# the text's one statement on air and vacuum: an air wavelength is about 0.03% shorter (sodium D2)
airvac = 100 * (1e7 / p32 - D2_air_nm) / D2_air_nm
val.add("s133-airvac-pct", sig(airvac, 1))
assert sig(airvac, 1) == "0.03"

# =========================================================================================
# Hydrogen: the Balmer lines and the one-constant fit
# =========================================================================================
H = species("H", "balmer_lines_nist_handbook")
NDEC_NM = 3          # Table 13.1 prints every wavelength to 0.001 nm (one precision per column, editor)
inten = lambda r: float(r["intensity"].split()[0])                   # noqa: E731
lines = []
for n in range(3, 10):
    rows = [r for r in H if r["n_upper"] == n]
    best = max(rows, key=inten)
    lines.append((n, best["lambda_air"]))
ns = np.array([n for n, _ in lines], float)
lam_A = np.array([l for _, l in lines])
f = ns**2 / (ns**2 - 4)
lam_inf_A = float(np.sum(f * lam_A) / np.sum(f * f))                  # least squares, one constant
assert abs(lam_inf_A - 3646.00) < 0.005
lam_inf = rp(lam_inf_A / 10, 3)                                       # nm, printed: 364.600
val.add("s133-laminf", dec(lam_inf, 3))
val.add("s133-nlines", str(len(lines)))
WORDS = {3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}
val.add("s133-nlines-W", WORDS[len(lines)].capitalize())
val.add("s133-nlines-w", WORDS[len(lines)])
ncomp = {len([r for r in H if r["n_upper"] == n]) for n in (3, 4)}
assert len(ncomp) == 1
val.add("s133-ncomp-w", WORDS[ncomp.pop()])
resid_pm = []
tab_rows = []
for n, lA in lines:
    meas = lA / 10                                                    # nm
    nd = NDEC_NM                                                      # decimals in nm
    meas_p = rp(meas, nd)
    fit_p = rp(lam_inf * n * n / (n * n - 4), 3)
    diff_pm = rp((meas_p - fit_p) * 1000, 0)
    resid_pm.append(diff_pm)
    tab_rows.append((n, meas_p, nd, fit_p, diff_pm))
    val.add(f"s133-h{n}-meas", dec(meas_p, nd))
    val.add(f"s133-h{n}-fit", dec(fit_p, 3))
    d = int(diff_pm)
    val.add(f"s133-h{n}-diff", ("$-$" if d < 0 else "") + str(abs(d)))
maxres = max(abs(x) for x in resid_pm)
val.add("s133-h-maxres", f"{maxres:.0f}")
# the largest residual relative to its wavelength: a few parts in 10^5
k = int(np.argmax([abs(x) for x in resid_pm]))
rel = maxres * 1e-3 / tab_rows[k][1]
assert rel < 1e-5                                                      # "less than one part in 100,000"
val.add("s133-h-relinv", "100,000")
# the constant 4/lambda_inf, in cm-1
const4 = 4 / (lam_inf * 1e-7)                                         # cm-1
# printed in the text to four figures, where air and vacuum wavelengths give the same value
# (an air wavelength is about 0.028% short; science S2, numbers N5)
m4, e4 = mant_exp(const4, 4)
assert mant_exp(const4 * (1 - airvac / 100), 4) == (m4, e4)
val.add("s133-c4-m", m4)
val.add("s133-c4-e", e4)
val.add("s133-c4-cm", sig(const4, 6))                                 # 109709, the air value, C13.3
# Math note 1: the first terms 1/4, 1/9, 1/16
val.add("s133-mn-t2", "0.25")
val.add("s133-mn-t3", dec(1 / 9, 4))
val.add("s133-mn-t4", dec(1 / 16, 4))
val.add("s133-mn-d3", dec(0.25 - rp(1 / 9, 4), 4))
val.add("s133-mn-d4", dec(0.25 - rp(1 / 16, 4), 4))
# photon energies from the fit (three figures: air and vacuum agree there; N1)
E_Ha = h * c / (lines[0][1] * 1e-10) / EV
E_lim = h * c / (lam_inf * 1e-9) / EV
assert sig(E_Ha, 3) == sig(E_Ha * (1 - 2.8e-4), 3) and sig(E_lim, 3) == sig(E_lim * (1 - 2.8e-4), 3)
val.add("s133-E-ha", sig(E_Ha, 3))
val.add("s133-E-lim", sig(E_lim, 3))
val.add("s133-ha-nm1", dec(lines[0][1] / 10, 1))                     # 656.3 nm, in prose
val.add("s133-h9-nm1", dec(lines[-1][1] / 10, 1))                    # 383.5 nm
val.add("s133-lim-nm1", dec(lam_inf, 1))                              # 364.6 nm
# the lines crowd together: gaps between the first two and the last two (from the printed 0.1 nm)
p1 = [rp(r[1], 1) for r in tab_rows]
val.add("s133-gap34", dec(p1[0] - p1[1], 1))
val.add("s133-gap89", dec(p1[-2] - p1[-1], 1))
for r in tab_rows:
    val.add(f"s133-h{r[0]}-nm1", dec(r[1], 1))
# spread of the fine-structure components printed for H-alpha and H-beta (nm)
fs = max(max(r["lambda_air"] for r in H if r["n_upper"] == n) - min(r["lambda_air"] for r in H if r["n_upper"] == n)
         for n in (3, 4)) / 10
val.add("s133-fs-max", sig(fs, 3))                                    # "within 0.0141 nm" (0.01408)
assert float(sig(fs, 3)) >= fs and fs < 0.02
# energy of each level above n = 2, from the fit
def E_above2(n):
    if n == math.inf:
        return h * c * (4 / (lam_inf * 1e-9)) * 0.25 / EV
    return h * c * (4 / (lam_inf * 1e-9)) * (0.25 - 1 / n**2) / EV


# P1: n = 10 from the fit
l10 = rp(lam_inf * 100 / 96, 3)
val.add("s133-p1-l10", dec(l10, 3))
val.add("s133-p1-gap", dec(l10 - lam_inf, 3))
val.add("s133-p1-gap9", dec(rp(tab_rows[-1][3], 3) - lam_inf, 3))     # fitted n = 9 above the limit
val.add("s133-p1-f10", dec(100 / 96, 5))
# P3: H-alpha in kJ mol-1 against RT at room temperature, 298 K (chapter editor, flag C13: 298.15 K
# only where the standard temperature is meant, as for the JANAF rows below)
T_ROOM = 298.0
Ha3 = rs(E_Ha, 3)                                                     # the 1.89 eV the item gives
# v2 (PC-031, D24): from the item's 1.89 eV at full precision, the molar energy shown with a guard
# digit (182.4) and the ratio rounded once (73.6); v1 rounded to 182 first and printed 73
Ha_kJ = Ha3 * J_PER_EV_MOL
RT = rp(R * T_ROOM / 1000, 3)                                         # 2.478 kJ mol-1 at 298 K
val.add("s133-p3-kJ", sig(Ha_kJ, 4))
val.add("s133-p3-RT", dec(RT, 3))
val.add("s133-p3-ratio", sig(Ha_kJ / (R * T_ROOM / 1000), 3))
assert sig(float(sig(Ha_kJ, 4)) / RT, 3) == sig(Ha_kJ / (R * T_ROOM / 1000), 3)
val.add("s133-p3-evkJ", dec(J_PER_EV_MOL, 3))
val.add("s133-T298", "298.15")                                        # the JANAF row temperature
val.add("s133-Troom", "298")                                          # room temperature, as 13.2 and 1.2
val.add("s133-kT-eV", sig(kB * T_ROOM / EV, 3))                       # k_B T at 298 K in eV
# C2: Balmer constant from three lines, predict n = 6
est = [rp(tab_rows[i][1] * (n * n - 4) / (n * n), 4) for i, n in enumerate((3, 4, 5))]
for i, n in enumerate((3, 4, 5)):
    val.add(f"s133-c2-est{n}", dec(est[i], 4))
mean3 = rp(sum(est) / 3, 4)
val.add("s133-c2-mean", dec(mean3, 4))
pred6 = rp(mean3 * 36 / 32, 3)
val.add("s133-c2-pred6", dec(pred6, 3))
val.add("s133-c2-diff", dec(abs(pred6 - tab_rows[3][1]) * 1000, 0))
assert tab_rows[3][0] == 6
# C3: the 4 -> 3 line from two Balmer wavenumbers (measured)
wn3 = rp(1e7 / tab_rows[0][1], 1)                                    # cm-1
wn4 = rp(1e7 / tab_rows[1][1], 1)
wn43 = rp(wn4 - wn3, 1)
lam43 = 1e7 / wn43                                                    # nm
val.add("s133-c3-wn3", dec(wn3, 1))
val.add("s133-c3-wn4", dec(wn4, 1))
val.add("s133-c3-wn43", dec(wn43, 1))
val.add("s133-c3-lam", sig(lam43, 4))                                  # nm (1875)
val.add("s133-c3-um", sig(lam43 / 1000, 3))
val.add("s133-c3-fit", dec(rs(const4, 6) * 7 / 144, 1))               # from the printed 109709 cm-1
val.add("s133-c3-ratio", sig(lam43 / vis_hi, 2))

# =========================================================================================
# Solids: classical 3R, JANAF data, Einstein temperatures
# =========================================================================================
R3 = 3 * R
val.add("s133-3R", dec(R3, 2))
R3p = rp(R3, 2)
gr = species("C", "janaf_table_graphite")
cu = species("Cu", "janaf_table")
pb = species("Pb", "janaf_table")


def row(tab, T):
    return [r for r in tab if abs(r["T"] - T) < 1e-6][0]["Cp"]


for name, tab in (("gr", gr), ("cu", cu), ("pb", pb)):
    for T in (100.0, 298.15):
        val.add(f"s133-{name}-cp{int(T)}", dec(row(tab, T), 3))
        val.add(f"s133-{name}-r{int(T)}", dec(row(tab, T) / R3, 3))
for T in (1000.0, 2000.0):
    val.add(f"s133-gr-cp{int(T)}", dec(row(gr, T), 3))
    val.add(f"s133-gr-r{int(T)}", dec(row(gr, T) / R3, 3))
val.add("s133-cu-r500", dec(row(cu, 500.0) / R3, 3))
val.add("s133-pb-r500", dec(row(pb, 500.0) / R3, 3))
val.add("s133-gr-third", sig(row(gr, 298.15) / R3, 1))               # "about a third"
# three figures for the running prose of the misconception box (D24, v2); the box says room temperature
for name, tab in (("gr", gr), ("cu", cu), ("pb", pb)):
    val.add(f"s133-{name}-cp298p", sig(row(tab, 298.15), 3))
val.add("s133-3Rp", sig(R3, 3))
assert row(pb, 100.0) / R3 > 0.97 and row(gr, 298.15) / R3 < 0.35


def ein(th, T):
    x = th / T
    return x * x * math.exp(x) / (math.exp(x) - 1) ** 2


def fit_theta(rows):
    """Least squares on Cp,m/3R over the given rows: a fine grid, then golden-section refinement."""
    ss = lambda th: sum((ein(th, r["T"]) - r["Cp"] / R3) ** 2 for r in rows)   # noqa: E731
    grid = np.arange(20.0, 3000.0, 1.0)
    g0 = grid[int(np.argmin([ss(g) for g in grid]))]
    a, b = g0 - 1.0, g0 + 1.0
    gr_ = (math.sqrt(5) - 1) / 2
    for _ in range(80):
        x1, x2 = b - gr_ * (b - a), a + gr_ * (b - a)
        if ss(x1) < ss(x2):
            b = x2
        else:
            a = x1
    return (a + b) / 2


FIT_TMAX = 1000.0
fit_rows = {}
theta = {}
for name, tab in (("gr", gr), ("cu", cu)):
    fit_rows[name] = [r for r in tab if r["T"] <= FIT_TMAX and r["Cp"] < R3]
    theta[name] = fit_theta(fit_rows[name])
assert [r["T"] for r in fit_rows["cu"]] == [100.0, 200.0, 298.15, 300.0]
assert len(fit_rows["gr"]) == 10
TH = {k: 10.0 * rp(v / 10.0, 0) for k, v in theta.items()}           # nearest 10 K, as printed
for k in TH:
    val.add(f"s133-th-{k}", f"{TH[k]:.0f}")
    val.add(f"s133-nfit-{k}", str(len(fit_rows[k])))
val.add("s133-nfit-cu-w", WORDS[len(fit_rows["cu"])])                 # "four rows" in prose
val.add("s133-fit-tmax", f"{FIT_TMAX:.0f}")
val.add("s133-th-round", "10")                                        # Theta_E to the nearest 10 K
val.add("s133-gr-stepratio", sig(TH["gr"] / 298.15, 1))              # step about 4 k_B T at 298 K
# Boltzmann factors of one step at 298.15 K: graphite's steps are frozen out, copper's are not
val.add("s133-fz-gr", sig(math.exp(-TH["gr"] / 298.15), 2))
val.add("s133-fz-gr-pct", sig(100 * math.exp(-TH["gr"] / 298.15), 1))
val.add("s133-fz-cu", sig(math.exp(-TH["cu"] / 298.15), 2))
val.add("s133-cu-xroom", sig(TH["cu"] / 298.15, 2))
val.add("s133-gr-xroom", sig(TH["gr"] / 298.15, 3))
assert TH["cu"] < 298.15
for T in (100, 200, 400, 500, 1000, 2000):                                      # JANAF row temperatures
    assert any(abs(r["T"] - T) < 1e-9 for r in gr)
    val.add(f"s133-T{T}", str(T))
assert fit_rows["cu"][0]["T"] == 100.0
val.add("s133-gr-fitlo", f"{fit_rows['gr'][0]['T']:.0f}")
val.add("s133-cu-fithi", dec(fit_rows["cu"][-1]["T"], 0))
# leave-one-out spread of the graphite fit, to justify the nearest 10 K
loo = [fit_theta([r for r in fit_rows["gr"] if r is not r0]) for r0 in fit_rows["gr"]]
assert max(loo) - min(loo) < 60
# quality of the copper curve against its fit rows, and its departure above 300 K
cu_dev = max(abs(ein(TH["cu"], r["T"]) - r["Cp"] / R3) / (r["Cp"] / R3) for r in fit_rows["cu"])
val.add("s133-cu-dev", sig(100 * cu_dev, 1))
assert cu_dev < 0.04
# graphite near room temperature and at the ends
for T in (100.0, 298.15, 1000.0):
    val.add(f"s133-grE-r{int(T)}", dec(ein(TH["gr"], T), 3))
grE100 = R3 * ein(TH["gr"], 100.0)
val.add("s133-grE-cp100", sig(grE100, 2))
val.add("s133-gr100-ratio", sig(row(gr, 100.0) / rs(grE100, 2), 1))
val.add("s133-gr-third-T", f"{10.0 * rp(TH['gr'] / 30.0, 0):.0f}")

# Math note 2: exp(-x) at x = 5, 10, 20
for x in (5, 10, 20):
    m, ex = mant_exp(math.exp(-x), 2)
    val.add(f"s133-mn-e{x}-m", m)
    val.add(f"s133-mn-e{x}-e", ex)
val.add("s133-mn-e5-pct", sig(100 * math.exp(-5), 1))

# Worked example: graphite at 298.15 K with its fitted Theta_E
xg = rs(TH["gr"] / 298.15, 4)
exg = rs(math.exp(xg), 4)
fg = rs(xg * xg * exg / (exg - 1) ** 2, 3)
# v2 (PC-031, D24): the result is carried at full precision and rounded once, for printing
Cg = R3 * ein(TH["gr"], 298.15)
val.add("s133-ex-x", sig(xg, 4))
val.add("s133-ex-ex", sig(exg, 4))
val.add("s133-ex-x2", sig(xg * xg, 4))
val.add("s133-ex-den", sig((exg - 1) ** 2, 4))
val.add("s133-ex-em1", sig(exg - 1, 4))
val.add("s133-ex-num", sig(rs(xg * xg, 4) * exg, 4))
assert sig(rs(rs(xg * xg, 4) * exg, 4) / rs((exg - 1) ** 2, 4), 3) == sig(fg, 3)
# graphite: largest departure of the model from the measured rows between 298.15 K and 1000 K
gr_dev = max(abs(ein(TH["gr"], r["T"]) * R3 - r["Cp"]) / r["Cp"] for r in gr if 298.0 <= r["T"] <= 1000.0)
val.add("s133-gr-dev", sig(100 * gr_dev, 3))                         # "by at most 10.2%" (500 K row)
assert float(sig(100 * gr_dev, 3)) >= 100 * gr_dev - 0.05
gr_rise = row(gr, 1000.0) / row(gr, 298.15)
val.add("s133-gr-rise", sig(gr_rise, 2))                              # rises by a factor of 2.5
# v2 (PC-031, D24): the factor shown with one guard digit, so that factor x 3R gives the printed C
fg4 = sig(rs(rs(xg * xg, 4) * exg, 4) / rs((exg - 1) ** 2, 4), 4)    # the printed num/den, 0.3167
val.add("s133-ex-f", fg4)
val.add("s133-ex-C", sig(Cg, 3))
assert sig(float(fg4) * R3p, 3) == sig(Cg, 3)                         # 0.3167 x 24.94 = 7.90, as unrounded
val.add("s133-ex-pct", sig(100 * (row(gr, 298.15) - Cg) / row(gr, 298.15), 1))
val.add("s133-ex-ratio-meas", dec(row(gr, 298.15) / R3, 3))
assert abs(fg - ein(TH["gr"], 298.15)) < 0.002
# constants as printed in the worked steps: four figures, as in 13.1, 13.2 and 13.4 (flag C4)
KB_P = rs(kB * 1e23, 4) * 1e-23                                       # 1.381e-23 J K-1
H_P = rs(h * 1e34, 4) * 1e-34                                         # 6.626e-34 J s
C_P = rs(c * 100 / 1e10, 4) * 1e10                                    # 2.998e10 cm s-1
Eg_m, Eg_e = mant_exp(KB_P * TH["gr"], 4)                             # k_B Theta_E in J
val.add("s133-ex-E-m", Eg_m)
val.add("s133-ex-E-e", Eg_e)
assert sig(float(Eg_m) * 10**int(Eg_e) / H_P / 1e12, 3) == sig(kB * TH["gr"] / h / 1e12, 3)
Ec_m, Ec_e = mant_exp(KB_P * TH["cu"], 4)
val.add("s133-p7-E-m", Ec_m)
val.add("s133-p7-E-e", Ec_e)
assert sig(float(Ec_m) * 10**int(Ec_e) / H_P / 1e12, 3) == sig(kB * TH["cu"] / h / 1e12, 3)
nu_g = rs(float(Eg_m) * 10**int(Eg_e) / H_P / 1e12, 3)                # THz, from the printed inputs
wn_g = rs(nu_g * 1e12 / C_P, 3)                                       # cm-1 from the printed nu and c
assert sig(wn_g, 3) == sig(nu_g * 1e12 / (c * 100), 3)                # 814 cm-1, as with the exact c
lam_g = rs(1e4 / wn_g, 3)                                             # micrometers
val.add("s133-ex-nu", sig(nu_g, 3))
val.add("s133-ex-wn", sig(wn_g, 3))
val.add("s133-ex-lam", sig(lam_g, 3))
val.add("s133-ex-lamratio", sig(lam_g * 1000 / vis_hi, 2))
# Your turn: copper at 100 K
xc = rs(TH["cu"] / 100.0, 3)
fc = rs(ein(TH["cu"], 100.0), 3)
Cc = R3 * ein(TH["cu"], 100.0)                                        # full precision (D24, v2)
val.add("s133-yt-x", sig(xc, 3))
val.add("s133-yt-f", sig(fc, 3))
val.add("s133-yt-C", sig(Cc, 3))
# PC-399 (v2): the comparison the prompt asks for, model above the measured value by about 2%
val.add("s133-yt-pct", sig(100 * (Cc - row(cu, 100.0)) / row(cu, 100.0), 1))
assert Cc > row(cu, 100.0)

# P4: copper at 200 K and 500 K
for T in (200.0, 500.0):
    fT = rs(ein(TH["cu"], T), 3)
    val.add(f"s133-p4-x{int(T)}", sig(TH["cu"] / T, 3))
    val.add(f"s133-p4-f{int(T)}", sig(fT, 3))
    CT = R3 * ein(TH["cu"], T)                                        # full precision (D24, v2)
    val.add(f"s133-p4-C{int(T)}", sig(CT, 3))
    val.add(f"s133-p4-J{int(T)}", dec(row(cu, T), 3))
    val.add(f"s133-p4-pct{int(T)}", sig(100 * abs(row(cu, T) - CT) / row(cu, T), 1))
# P5: x at which C = 3R/2, by bisection
g = lambda x: x * x * math.exp(x) / (math.exp(x) - 1) ** 2 - 0.5    # noqa: E731
lo, hi = 1.0, 5.0
steps = []
for _ in range(60):
    mid = (lo + hi) / 2
    if len(steps) < 3:
        steps.append((lo, hi, mid, g(mid) + 0.5))
    if g(lo) * g(mid) <= 0:
        hi = mid
    else:
        lo = mid
xh = (lo + hi) / 2
val.add("s133-p5-x", dec(xh, 2))
# how many halvings until both ends of the interval round to the same two decimals (pedagogy P8)
lo, hi, nhalv = 1.0, 5.0, 0
while dec(lo, 2) != dec(hi, 2):
    mid = (lo + hi) / 2
    if g(lo) * g(mid) <= 0:
        hi = mid
    else:
        lo = mid
    nhalv += 1
assert dec(lo, 2) == dec(xh, 2) and nhalv > 3
val.add("s133-p5-nmore-w", WORDS[nhalv - 3])                          # halvings after the three shown
val.add("s133-p5-flo", dec(lo, 3))
val.add("s133-p5-fhi", dec(hi, 3))
assert dec(rp(lo, 3), 2) == dec(rp(hi, 3), 2) == dec(xh, 2)
for i, (a, b, m_, gm) in enumerate(steps):
    val.add(f"s133-p5-m{i}", f"{m_:g}")
    val.add(f"s133-p5-g{i}", dec(gm, 3))
val.add("s133-p5-lo", "1")
val.add("s133-p5-hi", "5")
val.add("s133-p5-Tcu", f"{rp(TH['cu'] / xh, 0):.0f}")               # unrounded root (PC-031, D24, v2)
val.add("s133-p5-Tgr", f"{rp(TH['gr'] / xh, 0):.0f}")
val.add("s133-p5-x3", dec(xh, 3))                                     # the root with one guard digit
assert all(f"{rp(TH[k] / rp(xh, 3), 0):.0f}" == f"{rp(TH[k] / xh, 0):.0f}" for k in ("cu", "gr"))
val.add("s133-p5-gr400", dec(row(gr, 400.0) / R3, 3))
# PC-278 (v2): model and measurement compared directly at 400 K
val.add("s133-p5-mod400", dec(ein(TH["gr"], 400.0), 3))
val.add("s133-p5-pct400", sig(100 * (ein(TH["gr"], 400.0) - row(gr, 400.0) / R3) / (row(gr, 400.0) / R3), 1))
assert ein(TH["gr"], 400.0) > 0.5 > row(gr, 400.0) / R3
val.add("s133-p5-cu100", dec(row(cu, 100.0) / R3, 3))
# P6: the Einstein temperature that matches lead's 100 K row, found here and rounded to 10 K (numbers N7)
target = row(pb, 100.0) / R3
a_, b_ = 1.0, 99.0                                                    # ein(theta, 100) falls as theta rises
for _ in range(80):
    m_ = (a_ + b_) / 2
    if ein(m_, 100.0) > target:
        a_ = m_
    else:
        b_ = m_
P6_TH = 10.0 * rp((a_ + b_) / 20.0, 0)
assert P6_TH == 50.0
val.add("s133-p6-th", f"{P6_TH:.0f}")
val.add("s133-p6-x", dec(P6_TH / 100.0, 2))
val.add("s133-p6-f", dec(ein(P6_TH, 100.0), 3))
val.add("s133-p6-cu", dec(ein(TH["cu"], 100.0), 3))
# P7: copper's vibration: frequency, wavenumber, wavelength
# PC-031 (v2) names this chain: the exact constants give 62.56 um, on the rounding boundary; the
# printed four-figure constants of the solution give 62.5, which v2 keeps (letter, PC-031)
nu_c = rs(float(Ec_m) * 10**int(Ec_e) / H_P / 1e12, 3)
wn_c = rs(nu_c * 1e12 / C_P, 3)
lam_c = rs(1e4 / wn_c, 3)
assert sig(wn_c, 3) == sig(nu_c * 1e12 / (c * 100), 3)
val.add("s133-p7-nu", sig(nu_c, 3))
val.add("s133-p7-wn", sig(wn_c, 3))
val.add("s133-p7-lam", sig(lam_c, 3))
for key, x, nd in (("kB", kB, 4), ("h", h, 4), ("c", c * 100, 4)):   # c in cm s-1; four figures (C4)
    m_, e_ = mant_exp(x, nd)
    val.add(f"s133-{key}-m", m_)
    val.add(f"s133-{key}-e", e_)
assert DATA["constants"]["k_B"]["value"] == 1.380649e-23 and h == 6.62607015e-34

# =========================================================================================
# Figures: common style
# =========================================================================================
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

# ---- Figure 2: the level ladder of hydrogen above n = 2, with the seven Balmer jumps -------------
levels = [(n, E_above2(n)) for n in range(2, 10)]
Elim = E_above2(math.inf)
fig, ax = plt.subplots(figsize=(3.25, 3.3))
XL, XR = 0.0, 8.0                       # level lines
for n, E in levels:
    ax.plot([XL, XR], [E, E], color=SLATE, lw=0.8)
ax.plot([XL, XR], [Elim, Elim], color=SLATEB, lw=0.8, ls=(0, (3, 2)))
xs = np.linspace(0.75, 7.25, 7)
for (n, lam_nm), x in zip([(r[0], r[1]) for r in tab_rows], xs):
    E = E_above2(n)
    ax.annotate("", xy=(x, 0.0), xytext=(x, E),
                arrowprops=dict(arrowstyle="-|>", color=GARNET, lw=1.2, shrinkA=0, shrinkB=0,
                                mutation_scale=7))
    ax.text(x - 0.12, 0.08, dec(lam_nm, 1) + " nm", rotation=90, ha="right", va="bottom",
            fontsize=7, color=GARNET)
# level labels at the right, spread apart where the levels crowd, with thin leaders
labs = [f"$n$ = {n}" for n, _ in levels] + ["limit"]
ys = [E for _, E in levels] + [Elim]
pos = list(ys)
GAP = 0.15
for _ in range(500):
    moved = False
    for i in range(1, len(pos)):
        if pos[i] - pos[i - 1] < GAP:
            d_ = (GAP - (pos[i] - pos[i - 1])) / 2
            pos[i] += d_
            pos[i - 1] -= d_
            moved = True
    if not moved:
        break
for lab, y0, y1 in zip(labs, ys, pos):
    ax.plot([XR, XR + 0.45], [y0, y1], color=SLATEB, lw=0.5)
    ax.text(XR + 0.55, y1, lab, ha="left", va="center", fontsize=7.5,
            style="normal")
ax.set_xlim(-0.1, XR + 2.3)
ax.set_ylim(-0.12, max(pos) + 0.15)
ax.set_xticks([])
for s in ("top", "right", "bottom"):
    ax.spines[s].set_visible(False)
ax.set_ylabel("Energy above the level $n$ = 2, ($E_n-E_2$)/eV")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch13_03_levels." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch13_03_levels.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Level n", "Energy above n = 2/eV (computed from the fit)",
                "Wavelength of the line from n to 2/nm (measured in air)"])
    w.writerow(["2", "0", ""])
    for (n, E), r in zip(levels[1:], tab_rows):
        w.writerow([n, f"{E:.4f}", dec(r[1], r[2])])
    w.writerow(["limit", f"{Elim:.4f}", ""])

val.add("s133-lev-E3", dec(E_above2(3), 2))
val.add("s133-lev-E9", dec(E_above2(9), 2))
val.add("s133-fig-lev-alt", (
    "Energy-level diagram of hydrogen: seven downward arrows from levels n = 3 to 9 all end on "
    "level n = 2, and the levels crowd toward a limit."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
val.add("s133-fig-lev-long", (
    "The vertical axis gives the energy above the level n = 2, from 0 to about "
    f"{dec(Elim, 1)} electronvolts. Horizontal lines mark the levels n = 2 at 0, n = 3 at "
    f"{dec(E_above2(3), 2)}, n = 4 at {dec(E_above2(4), 2)}, n = 5 at {dec(E_above2(5), 2)}, "
    f"n = 6 at {dec(E_above2(6), 2)}, n = 7 at {dec(E_above2(7), 2)}, n = 8 at "
    f"{dec(E_above2(8), 2)}, and n = 9 at {dec(E_above2(9), 2)} electronvolts, and a dashed line "
    f"marks the limit at {dec(Elim, 2)}. The gaps between neighboring levels shrink upward. Seven "
    "arrows, one from each level n = 3 to 9, point down to the level n = 2 and are labeled with the "
    "measured wavelengths of the lines: "
    + ", ".join(dec(r[1], 1) for r in tab_rows[:-1]) + ", and " + dec(tab_rows[-1][1], 1)
    + " nanometers. The longest arrow belongs to the shortest wavelength. Level n = 2 is the lower "
    "level of every line shown, not the lowest level of the atom."))

# ---- Figure 3: Cp,m/3R against T, with Einstein curves -----------------------------------------
fig, ax = plt.subplots(figsize=(3.25, 2.7))
TT = np.geomspace(60, 2400, 400)
ax.axhline(1.0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.plot(TT, [ein(TH["gr"], t) for t in TT], color=GARNET, lw=1.3)
ax.plot(TT, [ein(TH["cu"], t) for t in TT], color=BLUE, lw=1.3, ls=(0, (5, 2)))
ax.plot([r["T"] for r in gr], [r["Cp"] / R3 for r in gr], ls="none", marker="o", ms=3.6,
        mfc="white", mec=GARNET, mew=1.0)
ax.plot([r["T"] for r in cu], [r["Cp"] / R3 for r in cu], ls="none", marker="s", ms=3.4,
        mfc="white", mec=BLUE, mew=1.0)
ax.plot([r["T"] for r in pb], [r["Cp"] / R3 for r in pb], ls="none", marker="^", ms=3.8,
        mfc=DGOLD, mec=DGOLD, mew=0.8)
ax.set_xscale("log")
ax.set_xlim(60, 2400)
ax.set_ylim(0, 1.25)
ax.set_xticks([100, 200, 500, 1000, 2000])
ax.set_xticklabels(["100", "200", "500", "1000", "2000"])
ax.minorticks_off()
ax.set_xlabel("Temperature, $T$/K (logarithmic scale)")
ax.set_ylabel("Heat capacity over 3$R$, $C_{p,\\mathrm{m}}/3R$")
ax.text(150, 1.14, "lead", color=DGOLD, ha="center", va="center", fontsize=8)
ax.text(90, 0.80, "copper", color=BLUE, ha="center", va="center", fontsize=8)
ax.text(760, 0.55, "graphite", color=GARNET, ha="left", va="center", fontsize=8)
ax.text(2300, 1.035, "classical value", color=SLATEB, ha="right", va="bottom", fontsize=7)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch13_03_solids." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch13_03_solids.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Solid", "Temperature/K", "Cp,m/(J K-1 mol-1) (measured, JANAF)",
                "Cp,m/3R (measured)", "Einstein CV,m/3R (computed)"])
    for name, tab, th in (("graphite", gr, TH["gr"]), ("copper", cu, TH["cu"]), ("lead", pb, None)):
        for r in tab:
            w.writerow([name, f"{r['T']:g}", f"{r['Cp']:.3f}", f"{r['Cp'] / R3:.3f}",
                        f"{ein(th, r['T']):.3f}" if th else ""])

val.add("s133-fig-sol-alt", (
    "Graph of heat capacity over 3R against temperature: lead is near 1 from 100 K, copper "
    "reaches it near 300 K, graphite only near 2000 K."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
# PC-314 (v2): the points are measured constant-pressure values; the curves are the Einstein model
val.add("s133-fig-sol-long", (
    "The horizontal axis gives the temperature on a logarithmic scale from 60 to 2400 kelvin; the "
    "vertical axis gives the measured constant-pressure molar heat capacity divided by 3R, from 0 "
    "to 1.25, with a "
    "dotted line at 1, the classical value. Lead (filled triangles) lies at "
    f"{dec(row(pb, 100.0) / R3, 2)} at 100 kelvin and rises slightly above 1, to "
    f"{dec(row(pb, 500.0) / R3, 2)} at 500 kelvin. Copper (open squares) rises from "
    f"{dec(row(cu, 100.0) / R3, 2)} at 100 kelvin to {dec(row(cu, 298.15) / R3, 2)} at 298 kelvin "
    f"and {dec(row(cu, 500.0) / R3, 2)} at 500 kelvin. Graphite (open circles) rises from "
    f"{dec(row(gr, 100.0) / R3, 3)} at 100 kelvin through {dec(row(gr, 298.15) / R3, 2)} at 298 "
    f"kelvin and {dec(row(gr, 1000.0) / R3, 2)} at 1000 kelvin to {dec(row(gr, 2000.0) / R3, 2)} at "
    f"2000 kelvin. The two curves are computed from Einstein's model. A dashed curve, with an "
    f"Einstein temperature of "
    f"{TH['cu']:.0f} kelvin, follows the copper points from 100 to 300 kelvin, and a solid curve "
    f"with {TH['gr']:.0f} kelvin follows the graphite points near room temperature but falls to "
    f"{dec(ein(TH['gr'], 100.0), 3)} at 100 kelvin, far below the measured point."))

for key, text in val.items:
    if key.endswith("-diff") and text.startswith("$-$"):
        continue
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()
print("lambda_inf", lam_inf_A, "resid pm", resid_pm, "rel", rel)
print("4/lam", const4, "E_Ha", E_Ha, "E_lim", E_lim)
print("theta", theta, "printed", TH, "loo", min(loo), max(loo), "cu_dev", cu_dev)
print("example x", xg, "e^x", exg, "f", fg, "C", Cg, "vs", row(gr, 298.15), "nu", nu_g, "wn", wn_g, "lam", lam_g)
print("yt", xc, fc, Cc, "p5", xh, steps)
print("c3", wn3, wn4, wn43, lam43, "c2", est, mean3, pred6)
print("Na", E_D2, E_D1, split, E_split)
