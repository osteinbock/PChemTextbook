"""Section 26.2 Statistical entropy: every number, Figure 26.x (two routes) and its data.

Writes compute/out/ch26_02.tex (values for the text, table, boxes, practice items, challenges, solutions, alt
text and long description) and figures/ch26_02_routes.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants k_B, h, c, N_A (exact SI defining constants), m_u; standards p_standard, atm, cal_th;
  species.{He, Ne, Ar, Kr, Xe, N2, H2, CO2, H2O}.molar_mass (WebBook); nuclides C-12, O-16, I-127, H-1, H-2
  (relative atomic masses, for CO, I2, HD and D2, which have no stored molar mass);
  species.*.S_298_g (CODATA Key Values, the "tabulated" entropies: themselves computed from spectroscopic
  constants, so never called measured or calorimetric here);
  species.{N2, CO, HCl, I2, H2, D2, HD}.diatomic_constants_X_huber_herzberg (B_e and omega_e: Theta_R from B_e,
  Theta_V from omega_e, the Part V convention); species.CO2.{rotational_constants_cccbdb,
  vibrational_frequencies_cccbdb} and species.H2O.{rotational_constants_cccbdb, vibrational_frequencies_cccbdb}
  (harmonic wavenumbers, as for the diatomics);
  species.{He, H2}.saturation_enthalpies (normal boiling points and entropies of vaporization, as Section 4.2);
  species.CO.residual_entropy_clayton_giauque; species.H2O.ice_residual_entropy_measured and
  ice_zero_point_entropy (as Section 4.4).

Registry-check findings (work/ch25/flags_registry.json) and how this script handles them:
  N3  CO's residual entropy is a secondary quotation (unrefereed preprint) with four figures that the original
      probably does not carry (4.602 = 1.100 cal). Printed here at two figures, 4.6 J K-1 mol-1; the text names
      the measurement (Clayton and Giauque, 1932) as history and calls it measured.
  N9  Two tables for I2 and Cl2: every comparison here uses S_298_g (CODATA) only; the JANAF rows are not used.
  N10 The Sackur-Tetrode history entry: its statement rests on the arXiv abstract (checked); the A look back uses
      only that statement.
  N1, N2, N4-N8 concern other sections (tombstone, Evans-Polanyi, HD equilibrium, kinetics, hydrogen Cp).
  Notes "Orchestrator note 1" and "Missing": no calorimetric (third-law) entropy of CO, H2O, N2 or HCl gas is held.
      Figure 26.x therefore shows only the measured differences (statistical minus calorimetric, as the two
      residual-entropy entries state them) against the counts R ln 2 and R ln(3/2), and the text says that
      for most gases the two routes agree without printing a calorimetric number for any gas.
  Notes "Things a writer will trip on": the WebBook saturation entropies of He and H2 have an arbitrary zero, so
      only their difference (the entropy of vaporization) is used, never a liquid entropy.

Values that earlier chapters print (R ln 2, R ln 3/2, the measured residual entropy of ice and its uncertainty,
the refined count, the entropies of vaporization of He and H2 and their boiling points, Trouton's mean) are
recomputed here from the registry with the same rounding and asserted against book/compute/out/ch04_0x.tex.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs (v1); version 2
(PC-031, D24) computes P2 at full precision and rounds once.
"""
import csv
import math
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
BOOK_OUT = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "book", "compute", "out")
if os.path.basename(os.path.normpath(ROOT)) == "book":  # run inside book/ itself (merge, 2026-11-15)
    BOOK_OUT = os.path.join(ROOT, "compute", "out")
GARNET, BLUE, DGOLD, NAVY, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C", "#2C2A29", "#565554"
GOLD, GOLDB = "#CEB888", "#E7DCC4"

val = Values("ch26_02")


def fx(x, d):
    """x rounded half-up to d decimals, as a plain string."""
    q = Decimal(1).scaleb(-d) if d > 0 else Decimal(1)
    return str(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def rp(x, d):
    """The printed (rounded) value as a float."""
    return float(fx(x, d))


def book_val(name, key):
    """A value an earlier chapter printed, read from book/compute/out/<name>.tex."""
    with open(os.path.join(BOOK_OUT, name + ".tex"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\\opchemsetval\{(.+?)\}\{(.*)\}\s*$", line)
            if m and m.group(1) == key:
                return m.group(2)
    raise KeyError(key)


def mant_exp(x, n):
    """Mantissa (n significant figures) and exponent of x, as strings."""
    e = int(math.floor(math.log10(abs(x))))
    m = x / 10**e
    if float(sig(m, n)) >= 10:
        e += 1
        m = x / 10**e
    return sig(m, n), str(e)


# =========================================================================================
# Constants
# =========================================================================================
kB, h, NA, c = const("k_B"), const("h"), const("N_A"), const("c")
m_u = const("m_u")
R = kB * NA                                   # J K-1 mol-1, exact
P0 = DATA["standards"]["p_standard"]["value"]  # Pa
ATM = DATA["standards"]["atm"]["value"]        # Pa
CAL = DATA["standards"]["cal_th"]["value"]     # J
T = 298.15
hc_k = h * c * 100 / kB                        # K cm (wavenumbers in cm-1)

val.add("s262-T", "298.15")
val.add("s262-p0", f"{P0 / 1e5:.0f}")
val.add("s262-R4", sig(R, 4))                  # 8.314, constants at four figures in the text
val.add("s262-R7", sig(R, 7))                  # 8.314463, only inside the argon chain (said there)
kBm, kBe = mant_exp(kB, 7)
val.add("s262-kB-m", kBm)
val.add("s262-kB-e", kBe)
hm, he_ = mant_exp(h, 9)
val.add("s262-h-m", hm)
val.add("s262-h-e", he_)
NAm, NAe = mant_exp(NA, 9)
val.add("s262-NA-m", NAm)
val.add("s262-NA-e", NAe)


def S(sp):
    return species(sp, "S_298_g")


def unc(sp):
    return float(DATA["species"][sp]["S_298_g"]["uncertainty"].replace("+/-", "").replace("±", "").strip())


def molar_mass_kg(sp):
    return species(sp, "molar_mass") / 1000.0


def nuc(n):
    return DATA["nuclides"][n]["relative_atomic_mass"]["value"]


def Lam(M, T):
    """Thermal wavelength (m) of a particle of molar mass M (kg mol-1)."""
    return h / math.sqrt(2 * math.pi * (M / NA) * kB * T)


def qT_per_N(M, T, p):
    """Translational states per molecule, k_B T/(p Lambda^3)."""
    return kB * T / (p * Lam(M, T) ** 3)


def S_trans(M, T, p):
    return R * (math.log(qT_per_N(M, T, p)) + 2.5)


def theta_R(B):
    return hc_k * B


def theta_V(w):
    return hc_k * w


def S_rot_lin(thR, sigma, T):
    return R * (math.log(T / (sigma * thR)) + 1.0)


def S_vib(thV, T):
    x = thV / T
    return R * (x / math.expm1(x) - math.log(-math.expm1(-x)))


def S_rot_nonlin(thA, thB, thC, sigma, T):
    qR = math.sqrt(math.pi) / sigma * math.sqrt(T**3 / (thA * thB * thC))
    return R * (math.log(qR) + 1.5), qR


def hh(sp):
    return species(sp, "diatomic_constants_X_huber_herzberg")


# =========================================================================================
# Values earlier chapters print: recompute and assert
# =========================================================================================
Rln2 = R * math.log(2)
Rln32 = R * math.log(1.5)
val.add("s262-Rln2", fx(Rln2, 3))
assert fx(Rln2, 3) == book_val("ch04_04", "s44-co-Rln2") == book_val("ch04_01", "s41-Rln2")
val.add("s262-Rln32", fx(Rln32, 2))
assert fx(Rln32, 2) == book_val("ch04_04", "s44-ice-Rln32")
ice_cal = species("H2O", "ice_residual_entropy_measured")
ice_cal_unc = float(DATA["species"]["H2O"]["ice_residual_entropy_measured"]["uncertainty"].split()[-1])
ice_meas, ice_meas_unc = ice_cal * CAL, ice_cal_unc * CAL
val.add("s262-ice-meas", fx(ice_meas, 1))
val.add("s262-ice-meas-unc", fx(ice_meas_unc, 1))
assert fx(ice_meas, 1) == book_val("ch04_04", "s44-ice-meas")
assert fx(ice_meas_unc, 1) == book_val("ch04_04", "s44-ice-meas-unc")
ice_refined = species("H2O", "ice_zero_point_entropy") * species("H2O", "molar_mass") / 1000.0
val.add("s262-ice-refined", fx(ice_refined, 2))
assert fx(ice_refined, 2) == book_val("ch04_04", "s44-ice-iapws")

# CO residual entropy (registry check N3: two figures)
co_res = species("CO", "residual_entropy_clayton_giauque")
co_res_p = float(sig(co_res, 2))
val.add("s262-co-res", sig(co_res, 2))
co_frac = co_res_p / rp(Rln2, 3)
assert co_res_p < rp(Rln2, 3)                  # "somewhat below" R ln 2 (packet change 3)

# Trouton numbers of Section 4.2 (boiling points, entropies of vaporization, the mean)
def sat(sp):
    r = [x for x in species(sp, "saturation_enthalpies") if abs(x["p"] - ATM / 1e5) < 1e-6][0]
    return r["T"], (r["h_vapor"] - r["h_liquid"]) * 1000.0 / r["T"]


TB_HE, DVS_HE = sat("He")
TB_H2, DVS_H2 = sat("H2")
for key, x, n, book in (("he-Tb", TB_HE, None, "s42-tr-he-Tb"), ("h2-Tb", TB_H2, None, "s42-tr-h2-Tb"),
                        ("he-dvapS", DVS_HE, 4, "s42-tr-he-dS"), ("h2-dvapS", DVS_H2, 4, "s42-tr-h2-dS")):
    s_ = fx(x, 2) if n is None else sig(x, n)
    assert s_ == book_val("ch04_02", book), (key, s_)
    val.add("s262-" + key, s_)
trouton = book_val("ch04_02", "s42-tr-mean")   # the mean of six organic liquids; asserted below


def organic_mean():
    names = ("C6H12", "C6H14", "C7H8", "CCl4", "C4H10O")
    vals = []
    r = [x for x in species("C6H6", "saturation_enthalpies") if abs(x["p"] - ATM / 1e5) < 1e-6][0]
    vals.append((r["h_vapor"] - r["h_liquid"]) * 1000.0 / r["T"])
    for sp in names:
        e = DATA["species"][sp]["dHvap"]
        vals.append(e["value"] * 1000.0 / e["T"])
    return sum(vals) / len(vals)


assert sig(organic_mean(), 3) == trouton
val.add("s262-trouton", trouton)

# =========================================================================================
# Entry and Worked example: argon by Sackur-Tetrode (seven figures carried in the chain)
# =========================================================================================
M_Ar = molar_mass_kg("Ar")
m_Ar = M_Ar / NA
mA_m, mA_e = mant_exp(m_Ar, 6)
val.add("s262-ar-M", f"{species('Ar', 'molar_mass'):.3f}")
val.add("s262-ar-m-m", mA_m)
val.add("s262-ar-m-e", mA_e)
m_Ar_p = float(mA_m) * 10 ** int(mA_e)
L_Ar = h / math.sqrt(2 * math.pi * m_Ar_p * kB * T)
L_Ar_pm = L_Ar * 1e12
val.add("s262-ar-L", sig(L_Ar_pm, 6))
L_Ar_p = float(sig(L_Ar_pm, 6)) * 1e-12
L3 = L_Ar_p**3
L3m, L3e = mant_exp(L3, 6)
val.add("s262-ar-L3-m", L3m)
val.add("s262-ar-L3-e", L3e)
L3_p = float(L3m) * 10 ** int(L3e)
vt = kB * T / P0                                  # m3 per molecule at p0
vtm, vte = mant_exp(vt, 6)
val.add("s262-ar-v-m", vtm)
val.add("s262-ar-v-e", vte)
vt_p = float(vtm) * 10 ** int(vte)
ratio = vt_p / L3_p
rm, re_ = mant_exp(ratio, 6)
val.add("s262-ar-q-m", rm)
val.add("s262-ar-q-e", re_)
ratio_p = float(rm) * 10 ** int(re_)
ln_ar = math.log(ratio_p)
val.add("s262-ar-ln", fx(ln_ar, 5))
ln_ar_p = rp(ln_ar, 5)
val.add("s262-ar-sum", fx(ln_ar_p + 2.5, 5))
S_ar_chain = float(sig(R, 7)) * (ln_ar_p + 2.5)
S_ar = S_trans(M_Ar, T, P0)
assert fx(S_ar_chain, 3) == fx(S_ar, 3), (S_ar_chain, S_ar)
val.add("s262-ar-S", fx(S_ar_chain, 3))
val.add("s262-ar-tab", fx(S("Ar"), 3))
val.add("s262-ar-unc", fx(unc("Ar"), 3))
val.add("s262-ar-diff", fx(abs(rp(S_ar, 3) - S("Ar")), 3))
assert abs(rp(S_ar, 3) - S("Ar")) <= unc("Ar")
assert fx(S_ar_chain, 3) == fx(S("Ar"), 3)       # text: "equal to the tabulated value to the last figure"
val.add("s262-ar-qT-round", mant_exp(ratio, 2)[0])  # "about 1.0 x 10^7 states", for the reading
val.add("s262-ar-qT-round-e", mant_exp(ratio, 2)[1])

# noble gases (text: He and Xe; Your turn: Ne; P1: Kr)
NOBLE = {}
for sp in ("He", "Ne", "Ar", "Kr", "Xe"):
    s_ = S_trans(molar_mass_kg(sp), T, P0)
    NOBLE[sp] = s_
    k = sp.lower()
    if sp != "Ar":                                # argon's keys are the Worked example's, above
        val.add(f"s262-{k}-S", fx(s_, 3))
        val.add(f"s262-{k}-tab", fx(S(sp), 3))
        val.add(f"s262-{k}-unc", fx(unc(sp), 3))
    assert abs(rp(s_, 3) - S(sp)) <= unc(sp), sp
for sp in ("He", "Kr", "Xe"):                     # text and P26.1: "equal to the tabulated values"
    assert fx(NOBLE[sp], 3) == fx(S(sp), 3), sp
val.add("s262-noble-maxdiff", fx(max(abs(rp(NOBLE[s], 3) - S(s)) for s in NOBLE), 3))
# neon, Your turn: why lower (lighter, longer Lambda)
val.add("s262-ne-M", f"{species('Ne', 'molar_mass'):.4f}")
val.add("s262-atm1", f"{ATM / 101325:.0f}")
val.add("s262-ne-L", sig(Lam(molar_mass_kg("Ne"), T) * 1e12, 3))
val.add("s262-ar-L3sig", sig(L_Ar_pm, 3))
# the slope check: (dS/dT)_p = 5/2 R / T = Cp,m/T at 298.15 K
val.add("s262-slope", sig(2.5 * R / T, 3))
# mass dependence: 3/2 R ln(M_Xe/M_He)
dS_mass = 1.5 * R * math.log(species("Xe", "molar_mass") / species("He", "molar_mass"))
val.add("s262-xe-he-mass", fx(dS_mass, 3))
val.add("s262-xe-he-diff", fx(rp(S("Xe"), 3) - rp(S("He"), 3), 3))
assert abs(rp(dS_mass, 3) - (rp(S("Xe"), 3) - rp(S("He"), 3))) <= 0.002

# helium at its normal boiling point (ideal vapor at 1 atm): the Trouton exception in numbers
# from the printed boiling point, 4.22 K (printed results follow from printed inputs)
S_he_b = S_trans(molar_mass_kg("He"), rp(TB_HE, 2), ATM)
val.add("s262-he-Sb", sig(S_he_b, 3))
assert S_he_b < float(trouton) / 2
assert float(sig(DVS_HE, 4)) < float(trouton) / 4  # text: "less than a quarter" of Trouton's value

# =========================================================================================
# Rotation and vibration: Table 1 (N2, CO, CO2) at 298.15 K and 1 bar
# =========================================================================================
M_CO = molar_mass_kg("CO")                     # WebBook molar mass, added by this writer
ROWS = {}
# N2
c_n2 = hh("N2")
thR_n2, thV_n2 = theta_R(c_n2["B_e"]), theta_V(c_n2["omega_e"])
ROWS["N2"] = dict(T=S_trans(molar_mass_kg("N2"), T, P0), R=S_rot_lin(thR_n2, 2, T), V=S_vib(thV_n2, T))
# CO
c_co = hh("CO")
thR_co, thV_co = theta_R(c_co["B_e"]), theta_V(c_co["omega_e"])
ROWS["CO"] = dict(T=S_trans(M_CO, T, P0), R=S_rot_lin(thR_co, 1, T), V=S_vib(thV_co, T))
# CO2: B from CCCBDB (ground state), harmonic wavenumbers; the bend counted twice (doubly degenerate)
B_co2 = species("CO2", "rotational_constants_cccbdb")["B"]
modes_co2 = species("CO2", "vibrational_frequencies_cccbdb")
thR_co2 = theta_R(B_co2)
SV_co2 = 0.0
SV_bend = None
for m in modes_co2:
    deg = 2 if m["symmetry"] == "Pi_u" else 1
    s_ = deg * S_vib(theta_V(m["harmonic"]), T)
    SV_co2 += s_
    if deg == 2:
        SV_bend = s_
        thV_bend = theta_V(m["harmonic"])
ROWS["CO2"] = dict(T=S_trans(molar_mass_kg("CO2"), T, P0), R=S_rot_lin(thR_co2, 2, T), V=SV_co2)
for sp, r in ROWS.items():
    k = sp.lower()
    parts = [rp(r["T"], 2), rp(r["R"], 2), rp(r["V"], 2)]
    tot = sum(parts)
    val.add(f"s262-t1-{k}-T", fx(r["T"], 2))
    val.add(f"s262-t1-{k}-R", fx(r["R"], 2))
    val.add(f"s262-t1-{k}-V", fx(r["V"], 2))
    val.add(f"s262-t1-{k}-sum", fx(tot, 2))
    val.add(f"s262-t1-{k}-tab", fx(S(sp), 2))
    val.add(f"s262-t1-{k}-short", fx(rp(S(sp), 2) - tot, 2))
    r["sum"] = tot
    r["exact"] = r["T"] + r["R"] + r["V"]
    assert abs(r["exact"] - S(sp)) < 0.5, (sp, r["exact"], S(sp))
# N2 shares and the quick example
qR_n2 = T / (2 * rp(thR_n2, 3))
val.add("s262-n2-thR", fx(thR_n2, 3))          # four figures, 2.875 K
val.add("s262-n2-qR", sig(qR_n2, 4))
ln_qR = math.log(float(sig(qR_n2, 4)))
val.add("s262-n2-lnqR", fx(ln_qR, 3))
val.add("s262-n2-lnqR1", fx(rp(ln_qR, 3) + 1, 3))
SR_quick = float(sig(R, 4)) * (rp(ln_qR, 3) + 1)
val.add("s262-n2-SR", fx(SR_quick, 2))
assert fx(SR_quick, 1) == fx(ROWS["N2"]["R"], 1)
n2 = ROWS["N2"]
val.add("s262-n2-share-T", sig(100 * rp(n2["T"], 2) / n2["sum"], 2))
val.add("s262-n2-share-R", sig(100 * rp(n2["R"], 2) / n2["sum"], 2))
val.add("s262-n2-SV", sig(n2["V"], 2))
val.add("s262-n2-thV", sig(thV_n2, 4))
val.add("s262-n2-lnqT", sig(n2["T"] / R - 2.5, 3))
val.add("s262-n2-exact", fx(n2["exact"], 2))
val.add("s262-n2-tab2", fx(S("N2"), 2))
val.add("s262-co2-SV", sig(SV_co2, 2))
val.add("s262-co2-SVbend", sig(SV_bend, 3))
val.add("s262-co2-thVbend", sig(thV_bend, 3))
# the bend's share of the total (the sentence names the bend, not all four modes)
val.add("s262-co2-share-V", sig(100 * float(sig(SV_bend, 3)) / ROWS["CO2"]["sum"], 2))
# the model shortfall of the three sums against the tables, largest of the three
val.add("s262-t1-maxshort", fx(max(rp(S(sp), 2) - ROWS[sp]["sum"] for sp in ROWS), 2))
assert all(0 < rp(S(sp), 2) - ROWS[sp]["sum"] < 0.1 for sp in ROWS)
# N2 with B_0 = B_e - alpha_e/2 instead of B_e: the vibration-rotation correction the tables include
B0_n2 = c_n2["B_e"] - c_n2["alpha_e"] / 2
S_n2_B0 = ROWS["N2"]["T"] + S_rot_lin(theta_R(B0_n2), 2, T) + ROWS["N2"]["V"]
val.add("s262-n2-B0-S", fx(S_n2_B0, 2))
val.add("s262-n2-B0-gain", fx(S_rot_lin(theta_R(B0_n2), 2, T) - ROWS["N2"]["R"], 2))

# =========================================================================================
# Two routes: CO and ice (Figure 26.x)
# =========================================================================================
val.add("s262-co-frac", sig(100 * co_frac, 2))
# tabulated CO entropy at three decimals, as Chapters 4 and 5 print it
val.add("s262-co-tab3", fx(S("CO"), 3))
assert fx(S("CO"), 3) == book_val("ch04_04", "s44-e6-Sco") == book_val("ch05_01", "s51-S-co")

# =========================================================================================
# Practice items and challenges
# =========================================================================================
# P1 krypton (insulating windows), Sackur-Tetrode chain at six figures
M_Kr = molar_mass_kg("Kr")
val.add("s262-p1-M", f"{species('Kr', 'molar_mass'):.3f}")
L_kr = Lam(M_Kr, T)
val.add("s262-p1-L", sig(L_kr * 1e12, 6))
L_kr_p = float(sig(L_kr * 1e12, 6)) * 1e-12
q_kr = vt_p / L_kr_p**3
qm, qe = mant_exp(q_kr, 6)
val.add("s262-p1-q-m", qm)
val.add("s262-p1-q-e", qe)
ln_kr = math.log(float(qm) * 10 ** int(qe))
val.add("s262-p1-ln", fx(ln_kr, 5))
S_kr_chain = float(sig(R, 7)) * (rp(ln_kr, 5) + 2.5)
assert fx(S_kr_chain, 3) == fx(NOBLE["Kr"], 3)
val.add("s262-p1-S", fx(S_kr_chain, 3))
val.add("s262-p1-diff", fx(abs(rp(S_kr_chain, 3) - S("Kr")), 3))

# P2 argon compressed tenfold at constant T
dS10 = -float(sig(R, 4)) * math.log(10)
val.add("s262-p2-ln10", fx(math.log(10), 4))
# v2 (PC-031, D24): full precision, rounded once (v1 subtracted the printed 19.14 from the printed
# 154.846 and printed 135.71 instead of 135.70)
val.add("s262-p2-dS", fx(dS10, 3).lstrip("-"))         # 19.144 (8.314 x 2.3026), so 154.846 - 19.144 reads 135.70
assert fx(float(sig(R, 4)) * rp(math.log(10), 4), 3) == fx(-dS10, 3)
assert fx(S_ar_chain + rp(dS10, 3), 2) == fx(S_ar + dS10, 2)
val.add("s262-p2-S10", fx(S_ar + dS10, 2))

# P3 hydrogen at its normal boiling point: translational entropy of the vapor only (ideal gas at 1 atm)
M_H2 = molar_mass_kg("H2")
val.add("s262-p3-M", f"{species('H2', 'molar_mass'):.5f}")
TB_H2_p = rp(TB_H2, 2)                          # the printed 20.37 K
L_h2b = Lam(M_H2, TB_H2_p)
val.add("s262-p3-L", sig(L_h2b * 1e12, 3))
vtb = kB * TB_H2_p / ATM * 1e27                  # nm3 per molecule
val.add("s262-p3-vtb", sig(vtb, 3))
# the ratio from the printed (rounded) wavelength and volume, as a student checks it
q_h2b = float(sig(vtb, 3)) / (float(sig(L_h2b * 1e12, 3)) / 1000.0) ** 3
val.add("s262-p3-q", sig(q_h2b, 3))
ln_h2b = math.log(float(sig(q_h2b, 3)))
val.add("s262-p3-ln", fx(ln_h2b, 3))
S_h2b = float(sig(R, 4)) * (rp(ln_h2b, 3) + 2.5)
val.add("s262-p3-S", sig(S_h2b, 3))
assert abs(S_h2b - S_trans(M_H2, TB_H2_p, ATM)) < 0.1
val.add("s262-atm", f"{ATM:.0f}")
assert S_h2b < float(trouton)

# P4 rotational entropies of HCl (sigma 1) and H2O (sigma 2, nonlinear)
c_hcl = hh("HCl")
thR_hcl = theta_R(c_hcl["B_e"])
val.add("s262-p4-hcl-thR", sig(thR_hcl, 4))
q_hcl = T / float(sig(thR_hcl, 4))
val.add("s262-p4-hcl-q", sig(q_hcl, 4))
S_hcl_R = float(sig(R, 4)) * (math.log(float(sig(q_hcl, 4))) + 1)
val.add("s262-p4-hcl-ln", fx(math.log(float(sig(q_hcl, 4))), 3))
val.add("s262-p4-hcl-S", fx(S_hcl_R, 1))
rc = species("H2O", "rotational_constants_cccbdb")
thA, thB, thC = theta_R(rc["A"]), theta_R(rc["B"]), theta_R(rc["C"])
for k, x in (("A", thA), ("B", thB), ("C", thC)):
    val.add(f"s262-p4-h2o-th{k}", sig(x, 4))
thAp, thBp, thCp = (float(sig(x, 4)) for x in (thA, thB, thC))
prod = float(sig(thAp * thBp * thCp, 5))
val.add("s262-p4-h2o-prod", f"{prod:,.0f}")            # five figures, thousands comma (plain math only)
qR_w = math.sqrt(math.pi) / 2 * math.sqrt(T**3 / prod)
val.add("s262-p4-h2o-q", sig(qR_w, 4))
ln_qw = math.log(float(sig(qR_w, 4)))
val.add("s262-p4-h2o-ln", fx(ln_qw, 3))
S_w_R = float(sig(R, 4)) * (rp(ln_qw, 3) + 1.5)
val.add("s262-p4-h2o-S", fx(S_w_R, 1))
val.add("s262-p4-rotdiff", fx(rp(S_w_R, 1) - rp(S_hcl_R, 1), 1))

# P5 CO: effective orientations per molecule and the calorimetric entropy implied at 298.15 K
# two figures, as the two-figure input 4.6 allows (registry check N3)
p5_ratio = float(sig(co_res_p / float(sig(R, 4)), 2))
val.add("s262-p5-ratio", sig(co_res_p / float(sig(R, 4)), 2))
val.add("s262-p5-W", sig(math.exp(p5_ratio), 2))
val.add("s262-p5-Stab", fx(S("CO"), 3))          # 197.660, as Chapters 4 and 5 print it
val.add("s262-p5-Scal", fx(rp(S("CO"), 3) - co_res_p, 1))

# P6 vibrational entropy of I2 at 298.15 K
c_i2 = hh("I2")
thV_i2 = theta_V(c_i2["omega_e"])
val.add("s262-p6-thV", sig(thV_i2, 4))
x_i2 = float(sig(thV_i2, 4)) / T
val.add("s262-p6-x", fx(x_i2, 4))
x_p = rp(x_i2, 4)
t1 = x_p / math.expm1(x_p)
t2 = -math.log(-math.expm1(-x_p))
val.add("s262-p6-t1", fx(t1, 4))
val.add("s262-p6-t2", fx(t2, 4))
S_i2_V = float(sig(R, 4)) * (rp(t1, 4) + rp(t2, 4))
val.add("s262-p6-S", sig(S_i2_V, 3))
val.add("s262-p6-qV", sig(1 / (-math.expm1(-x_p)), 3))
val.add("s262-p6-share", sig(100 * S_i2_V / S("I2"), 2))
val.add("s262-p6-i2-tab", fx(S("I2"), 1))
assert S_i2_V / float(sig(n2["V"], 2)) > 1000      # P26.6(c): "thousands of times larger"

# C1 water vapor at 298.15 K: translation, rotation (nonlinear), three harmonic modes
M_w = molar_mass_kg("H2O")
ST_w = S_trans(M_w, T, P0)
SR_w, qRw = S_rot_nonlin(thA, thB, thC, 2, T)
modes_w = species("H2O", "vibrational_frequencies_cccbdb")
SV_w_modes = [S_vib(theta_V(m["harmonic"]), T) for m in modes_w]
SV_w = sum(SV_w_modes)
for m in modes_w:
    key = {"bend": "bend", "OH symmetric stretch": "sym", "OH antisymmetric stretch": "asym"}[m["description"]]
    val.add(f"s262-c1-w-{key}", str(m["harmonic"]))
val.add("s262-c1-M", f"{species('H2O', 'molar_mass'):.4f}")
val.add("s262-c1-ice-pauling-in", "yes" if abs(rp(Rln32, 2) - rp(ice_meas, 1)) <= rp(ice_meas_unc, 1) else "no")
assert abs(rp(ice_refined, 2) - rp(ice_meas, 1)) <= rp(ice_meas_unc, 1)
val.add("s262-c1-ST", fx(ST_w, 2))
val.add("s262-c1-SR", fx(SR_w, 2))
val.add("s262-c1-SV", sig(SV_w, 2))
val.add("s262-c1-thV-bend", sig(theta_V([m for m in modes_w if m["description"] == "bend"][0]["harmonic"]), 4))
S_w_tot = rp(ST_w, 2) + rp(SR_w, 2) + float(sig(SV_w, 2))
val.add("s262-c1-S", fx(S_w_tot, 2))
val.add("s262-c1-tab", fx(S("H2O"), 3))
val.add("s262-c1-unc", fx(unc("H2O"), 3))
val.add("s262-c1-diff", fx(rp(S("H2O"), 3) - rp(S_w_tot, 2), 2))
assert S_w_tot < S("H2O")
val.add("s262-c1-ice-lo", fx(rp(ice_meas, 1) - rp(ice_meas_unc, 1), 1))
val.add("s262-c1-ice-hi", fx(rp(ice_meas, 1) + rp(ice_meas_unc, 1), 1))

# C2 H2, HD, D2 at 298.15 K: translation (nuclide masses), rotation (high-temperature form), vibration
M_H = nuc("H-1") * 1e-3
M_D = nuc("H-2") * 1e-3
ISO = {"H2": (2 * M_H, 2), "HD": (M_H + M_D, 1), "D2": (2 * M_D, 2)}
C2 = {}
for sp, (M, sigma) in ISO.items():
    cc = hh(sp)
    thR = theta_R(cc["B_e"])
    st = S_trans(M, T, P0)
    sr = S_rot_lin(thR, sigma, T)
    sv = S_vib(theta_V(cc["omega_e"]), T)
    assert sv < 1e-4                              # vibration adds nothing at 298.15 K (Theta_V > 4000 K)
    C2[sp] = dict(M=M, thR=thR, T=st, R=sr, V=sv, tot=rp(st, 2) + rp(sr, 2))
    k = sp.lower()
    val.add(f"s262-c2-{k}-M", fx(M * 1e3, 4))
    val.add(f"s262-c2-{k}-thR", sig(thR, 4))
    val.add(f"s262-c2-{k}-thV", sig(theta_V(cc["omega_e"]), 3))
    val.add(f"s262-c2-{k}-ST", fx(st, 2))
    val.add(f"s262-c2-{k}-SR", fx(sr, 2))
    val.add(f"s262-c2-{k}-S", fx(C2[sp]["tot"], 2))
B0_h2 = hh("H2")["B_e"] - hh("H2")["alpha_e"] / 2
val.add("s262-c2-h2-B0-pct", sig(100 * (1 - B0_h2 / hh("H2")["B_e"]), 2))
val.add("s262-c2-h2-B0-gain", fx(R * math.log(hh("H2")["B_e"] / B0_h2), 2))


# exact rotational sums (rigid rotor) to check the high-temperature form at 298.15 K
def S_rot_exact(thR, T, w_even, w_odd, n_spin):
    """Conventional rotational entropy from the rigid-rotor sum with nuclear-spin weights for even and odd J
    (equilibrium between the spin forms); the nuclear-spin entropy R ln(n_spin), n_spin the number of
    nuclear-spin states of the molecule, is left out, as the tables do."""
    Z = Ze = 0.0
    for J in range(0, 80):
        g = (2 * J + 1) * (w_even if J % 2 == 0 else w_odd)
        e = J * (J + 1) * thR / T
        Z += g * math.exp(-e)
        Ze += g * e * math.exp(-e)
    return R * (math.log(Z / n_spin) + Ze / Z)


ex_h2 = S_rot_exact(C2["H2"]["thR"], T, 1, 3, 4)   # protons: para (even J) 1, ortho (odd J) 3 of 4 states
ex_hd = S_rot_exact(C2["HD"]["thR"], T, 6, 6, 6)   # no restriction: every J carries all 2 x 3 spin states
ex_d2 = S_rot_exact(C2["D2"]["thR"], T, 6, 3, 9)   # deuterons: ortho (even J) 6, para (odd J) 3 of 9 states
for sp, ex in (("H2", ex_h2), ("HD", ex_hd), ("D2", ex_d2)):
    C2[sp]["exact"] = ex
    val.add(f"s262-c2-{sp.lower()}-SRex", fx(ex, 2))
dmass = rp(C2["HD"]["T"], 2) - rp(C2["H2"]["T"], 2)
val.add("s262-c2-dT", fx(dmass, 2))
val.add("s262-c2-dR", fx(rp(C2["HD"]["R"], 2) - rp(C2["H2"]["R"], 2), 2))
val.add("s262-c2-ln-thratio", fx(R * math.log(float(sig(C2["H2"]["thR"], 4)) / float(sig(C2["HD"]["thR"], 4))), 2))
val.add("s262-c2-dtot", fx(C2["HD"]["tot"] - C2["H2"]["tot"], 2))
_lnr = rp(R * math.log(float(sig(C2["H2"]["thR"], 4)) / float(sig(C2["HD"]["thR"], 4))), 2)
val.add("s262-c2-mass", fx(dmass + _lnr, 2))
assert abs((rp(Rln2, 3) + _lnr) - (rp(C2["HD"]["R"], 2) - rp(C2["H2"]["R"], 2))) < 0.011
val.add("s262-c2-h2-tab", fx(S("H2"), 3))        # 130.680, as Chapters 5 and 8 print it
assert fx(S("H2"), 3) == book_val("ch05_01", "s51-S-H2") == book_val("ch08_01", "s81-S-h2")
val.add("s262-c2-h2-diff", fx(rp(S("H2"), 3) - C2["H2"]["tot"], 2))
assert C2["H2"]["tot"] < S("H2")
val.add("s262-c2-sym", fx(rp(Rln2, 3), 3))

# =========================================================================================
# Figure: measured excess of the statistical over the calorimetric entropy against the counts
# =========================================================================================
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02, "xtick.direction": "in", "ytick.direction": "in",
})
DASH = (0, (5, 2))
FIGDATA = [
    ("Carbon monoxide, solid", co_res_p, None, rp(Rln2, 3), "R ln 2"),
    ("Ice", rp(ice_meas, 1), rp(ice_meas_unc, 1), rp(Rln32, 2), "R ln(3/2)"),
]
def rich_text(ax, x, y, pieces, transform, rotation=0, **kw):
    """Plain-text label in pieces, each with its own font style (italic quantity symbols without
    mathtext), laid end to end from (x, y) along the reading direction. Offsets in points, so the
    layout holds at any output resolution."""
    fig_ = ax.figure
    rend = fig_.canvas.get_renderer()
    widths = []
    for s, style in pieces:                      # measure each piece once
        t_ = ax.text(0, 0, s, style=style, **kw)
        widths.append(t_.get_window_extent(renderer=rend).width * 72.0 / fig_.dpi)
        t_.remove()
    total = sum(widths)
    off = -total / 2 if kw.get("ha") == "center" else 0.0
    kw2 = {k: v for k, v in kw.items() if k != "ha"}
    for (s, style), w_ in zip(pieces, widths):
        dx, dy = (0.0, off) if rotation == 90 else (off, 0.0)
        tr = mtransforms.offset_copy(transform, fig=fig_, x=dx, y=dy, units="points")
        ax.text(x, y, s, style=style, transform=tr, rotation=rotation, rotation_mode="anchor",
                ha="left", **kw2)
        off += w_


import matplotlib.transforms as mtransforms  # noqa: E402

fig, ax = plt.subplots(figsize=(3.25, 2.3))
xs = [0, 1]
for x, (name, meas, err, count, lab) in zip(xs, FIGDATA):
    ax.bar(x, meas, width=0.5, color=GOLDB, edgecolor=GARNET, linewidth=1.2, zorder=2)
    # the count line sits under the error bar, so the error bar stays visible over it
    ax.plot([x - 0.38, x + 0.38], [count, count], color=BLUE, lw=1.4, ls=DASH, zorder=3)
    if err:
        ax.errorbar(x, meas, yerr=err, color=GARNET, capsize=4, capthick=1.2, lw=1.2, zorder=4)
    rest = lab[1:]                               # "R ln 2" -> italic R, upright " ln 2"
    rich_text(ax, x + 0.41, count, [("count ", "normal"), ("R", "italic"), (rest, "normal")],
              ax.transData, color=BLUE, fontsize=8, va="center")
    ax.text(x, meas / 2, f"{meas:.1f}", ha="center", va="center", fontsize=8, color=SLATE, zorder=5)
ax.set_xticks(xs)
ax.set_xticklabels(["Carbon monoxide", "Ice"])
ax.set_xlim(-0.5, 1.95)
ax.set_ylim(0, 7)
# y-axis label as plain text with an italic S (no mathtext; Unicode superscripts)
rich_text(ax, -0.15, 0.5, [("Excess entropy, Δ", "normal"), ("S", "italic"), ("/(J K⁻¹ mol⁻¹)", "normal")],
          ax.transAxes, rotation=90, fontsize=8, color=SLATE, ha="center", va="baseline",
          family=["Arial", "DejaVu Sans"])       # Arial has no superscript minus; DejaVu supplies it
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch26_02_routes." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch26_02_routes.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Crystal", "Measured excess/(J K⁻¹ mol⁻¹)", "Uncertainty/(J K⁻¹ mol⁻¹)",
                "Count", "Count value/(J K⁻¹ mol⁻¹)"])
    w.writerow(["carbon monoxide", f"{co_res_p:.1f}", "not available", "R ln 2", fx(Rln2, 3)])
    w.writerow(["ice", fx(ice_meas, 1), fx(ice_meas_unc, 1), "R ln(3/2)", fx(Rln32, 2)])

ALT = ("Bar chart: the measured excess of statistical over calorimetric entropy is close to R ln(3/2) for ice "
       "and somewhat below R ln 2 for CO.")
assert len(ALT) <= 150, len(ALT)
val.add("s262-fig-alt", ALT)
LONG = (f"Two bars on a vertical axis of entropy difference, statistical minus calorimetric, from 0 to 7 joules "
        f"per kelvin per mole. The first bar, carbon monoxide, reaches {co_res_p:.1f}; a dashed line above it marks "
        f"the count for fully random orientations, R ln 2 = {fx(Rln2, 3)}. The second bar, ice, reaches {fx(ice_meas, 1)} with an error "
        f"bar of plus or minus {fx(ice_meas_unc, 1)}; the dashed line for Pauling's count, R ln(3/2) = "
        f"{fx(Rln32, 2)}, lies inside the error bar. The bars are measured differences; the lines are computed "
        f"counts.")
assert 50 <= len(LONG.split()) <= 150, len(LONG.split())
val.add("s262-fig-long", LONG)

# =========================================================================================
# A look back (OS [146], version 2): the two men, from history.sackur-tetrode-lives
# =========================================================================================
LIVES = DATA["history"]["sackur-tetrode-lives"]
val.add("s262-lb-tetrode-age", str(LIVES["tetrode_age_first_paper"]))      # 17
_by, _bm, _bd = (int(x) for x in LIVES["sackur_birth"].split("-"))
_dy, _dm, _dd = (int(x) for x in LIVES["sackur_death"].split("-"))
SACKUR_AGE = _dy - _by - ((_dm, _dd) < (_bm, _bd))                          # completed years
assert SACKUR_AGE == 34 and _dy == LIVES["year"]
val.add("s262-lb-sackur-age", str(SACKUR_AGE))
val.add("s262-lb-sackur-year", str(_dy))                                    # 1914

# =========================================================================================
# report
# =========================================================================================
if __name__ == "__main__":
    print("Ar chain S", S_ar_chain, "exact", S_ar, "tab", S("Ar"))
    for sp in NOBLE:
        print(sp, round(NOBLE[sp], 4), S(sp))
    for sp, r in ROWS.items():
        print(sp, {k: round(v, 5) for k, v in r.items()}, S(sp))
    print("thR N2", thR_n2, "thV N2", thV_n2, "thR CO", thR_co, "thR CO2", thR_co2, "SV bend", SV_bend)
    print("He at Tb", S_he_b, "q", qT_per_N(molar_mass_kg("He"), TB_HE, ATM))
    print("H2 at Tb", S_h2b, "q", q_h2b)
    print("HCl SR", S_hcl_R, "H2O SR", S_w_R, qR_w)
    print("I2 SV", S_i2_V, "thV", thV_i2)
    print("water", ST_w, SR_w, SV_w, S_w_tot, S("H2O"))
    for sp in C2:
        print(sp, {k: round(v, 4) for k, v in C2[sp].items()})
    print("CO frac", co_frac, "W", math.exp(co_res_p / R))
val.write()
