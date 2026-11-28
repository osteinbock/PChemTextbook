"""Section 12.1 Fluxes driven by gradients in gases: every number, both figures and their data.

Writes compute/out/ch12_01.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch12_01_pressure.{pdf,svg,csv},
figures/ch12_01_temp.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants k_B, N_A (R = k_B N_A); standards bar, atm; molar masses;
  WebBook values at 298.15 K and 1 bar: viscosity_298K_1bar, thermal_conductivity_298K_1bar;
  WebBook isobars (1 bar, 200-700 K) and isotherms (298.15 K, 0-50 bar) of N2, Ar, He;
  Kestin et al. 1984 (Ar, He) and Boushehri et al. 1987 (N2) rows at 300 K and 1 atm:
  self-diffusion (Ar, N2), 3He-4He interdiffusion (He), viscosity, thermal conductivity
  (Kestin calls it lambda; it is kappa here, converted from mW to W);
  Svehla's Lennard-Jones size parameters (kinetics.collision_parameters), used as hard-sphere
  diameters d for every kinetic-theory estimate in this section.

Decisions recorded here (and in the writer note):
- Diameters: Svehla's size parameters, not Chapter 1's hard-sphere diameters. Chapter 1's were
  derived from the viscosity with the complete hard-sphere result
  eta = (5/16)(pi m k_B T)^(1/2)/(pi d^2), so the elementary estimate eta = rho lambda v/3 with
  them is 32/(15 pi) = 0.679 of the measured value for every gas by construction (checked below;
  it is challenge C2). The comparison with measurement is carried by the diameter-free ratios.
- One source per table: the comparison table uses the Kestin rows (Ar, He) and the Boushehri
  row (N2), all at 300 K and 1 atm; D is converted to 1 bar with D proportional to 1/p.
  Helium's D is 3He-4He interdiffusion (registry note), labeled so.
- Registry check (work/ch11/flags_registry.json, N1-N11): no flag concerns the gas data used
  here; nothing to handle. The Boushehri erratum (unread) is noted in the writer note only.
- The 1 bar amount density at 298.15 K (not stored) comes from the ideal gas law, p/RT; the
  WebBook isotherm itself gives n/V at 5-50 bar (and 0 at p = 0).
"""
import csv
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

R = gas_constant()                                  # J K-1 mol-1
KB = const("k_B")                                   # J K-1
NA = const("N_A")                                   # mol-1
BAR = DATA["standards"]["bar"]["value"]             # Pa
ATM = DATA["standards"]["atm"]["value"]             # Pa
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)

GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch12_01")


def sci(x, n=3):
    """(mantissa, exponent) strings of x with n significant figures, rounded with sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n=3):
    """Write key-m and key-e; return the printed value as a float."""
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def add(key, x, n=3):
    """Write x rounded to n significant figures; return the printed value as a float."""
    s = sig(x, n)
    val.add(key, s)
    return float(s)


def M_kg(g):
    return species(g, "molar_mass") / 1000.0         # kg mol-1


def v_mean(T, M):
    return math.sqrt(8 * R * T / (math.pi * M))      # m s-1


def svehla_d(g):
    rows = DATA["kinetics"]["collision_parameters"]["lennard_jones_svehla"]["value"]
    return [r for r in rows if r["species"] == g][0]["sigma"] * 1e-10    # m


def mfp(T, p_pa, d):
    return KB * T / (math.sqrt(2) * math.pi * d ** 2 * p_pa)            # m


CV_MONO = 1.5 * R                                   # J K-1 mol-1 (Section 2.3)

# ---------------------------------------------------------------------------------------
# Lead: thermal conductivities at 298.15 K and 1 bar (WebBook)
# ---------------------------------------------------------------------------------------
T0 = DATA["standards"]["T_conventional"]["value"]   # 298.15 K, the WebBook condition
val.add("s121-T0", "298.15")
val.add("s121-p0", "1")                             # 1 bar (and 1 atm where the text says atm)
kap = {g: species(g, "thermal_conductivity_298K_1bar") for g in ("N2", "Ar", "He")}
kp = {g: add("s121-kap-" + g.lower(), kap[g]) for g in kap}               # 3 s.f.
add("s121-ar-less-pct", 100 * (1 - kp["Ar"] / kp["N2"]), 2)              # from printed values
add("s121-he-times", kp["He"] / kp["N2"], 2)
assert sig(100 * (1 - kap["Ar"] / kap["N2"]), 2) == sig(100 * (1 - kp["Ar"] / kp["N2"]), 2)
assert sig(kap["He"] / kap["N2"], 2) == sig(kp["He"] / kp["N2"], 2)
# viscosity of nitrogen at 298.15 K, 1 bar, for the viscosity subsection
eta_n2_298 = species("N2", "viscosity_298K_1bar")                          # uPa s
add("s121-eta-n2", eta_n2_298)

# ---------------------------------------------------------------------------------------
# Worked example: self-diffusion of nitrogen at 300 K and 1.00 bar, Svehla diameter
# ---------------------------------------------------------------------------------------
T_WE, P_WE = 300.0, 1.00 * BAR
val.add("s121-we-T", "300")
val.add("s121-we-p", "1.00")
val.add("s121-we-p-pa-m", "1.00")
val.add("s121-we-p-pa-e", "5")


def worked(g, prefix):
    """Steps of D = lambda v_mean / 3, each printed value computed from printed inputs."""
    M, d = M_kg(g), svehla_d(g)
    val.add(prefix + "-d-nm", f"{d * 1e9:.4f}")                 # 4 s.f., as Svehla prints
    val.add(prefix + "-M-kg", f"{M:.7f}" if g == "N2" else f"{M:.6f}")
    vm = add(prefix + "-vmean", v_mean(T_WE, M), 4)
    sigma = add_sci(prefix + "-sigma", math.pi * d ** 2, 4)      # m2
    kt = add_sci(prefix + "-kt", KB * T_WE, 4)                   # J
    den = add_sci(prefix + "-den", math.sqrt(2) * sigma * P_WE, 4)  # N, from printed sigma
    lam = add_sci(prefix + "-lam", kt / den, 4)                  # m, from printed kT and den
    assert abs(lam - mfp(T_WE, P_WE, d)) / lam < 2e-3
    add(prefix + "-lam-nm", lam * 1e9, 3)
    D = add_sci(prefix + "-D", lam * vm / 3, 3)                  # m2 s-1, from printed lam, vm
    assert abs(D - mfp(T_WE, P_WE, d) * v_mean(T_WE, M) / 3) / D < 5e-3
    return vm, lam, D


vm_n2, lam_n2, D_n2_est = worked("N2", "s121-we")
vm_ar, lam_ar, D_ar_est = worked("Ar", "s121-yt")
val.add("s121-atm-bar", f"{ATM / BAR:.5f}")                      # 1.01325, exact

# measured self-diffusion, 1 atm -> 1 bar (D proportional to 1/p)
D_atm = {"N2": species("N2", "self_diffusion_300K_1atm"),
         "Ar": species("Ar", "self_diffusion_300K_1atm"),
         "He": species("He", "diffusion_3He_4He_300K_1atm")}
val.add("s121-we-Datm-m", f"{D_atm['N2'] * 1e5:.3f}")            # 2.146 as printed by source
val.add("s121-we-Datm-e", "-5")
D_bar = {g: D_atm[g] * ATM / BAR for g in D_atm}
Dm_n2 = add_sci("s121-we-Dmeas", D_bar["N2"], 4)
Dm_ar = add_sci("s121-yt-Dmeas", D_bar["Ar"], 4)
add("s121-we-ratio", D_n2_est / Dm_n2, 2)
add("s121-yt-ratio", D_ar_est / Dm_ar, 2)
assert sig(D_n2_est / Dm_n2, 2) == sig(mfp(T_WE, P_WE, svehla_d("N2")) * v_mean(T_WE, M_kg("N2"))
                                         / 3 / D_bar["N2"], 2)

# ---------------------------------------------------------------------------------------
# Comparison table, 300 K: Kestin (Ar, He) and Boushehri (N2) rows; ratios rho D/eta and
# kappa M/(eta C_V,m) with C_V,m = 3R/2 for the monatomic gases
# ---------------------------------------------------------------------------------------
eta_k = {g: species(g, "viscosity_300K_kestin") for g in ("Ar", "N2", "He")}     # uPa s
kap_k = {g: species(g, "thermal_conductivity_300K_kestin") / 1000.0 for g in ("Ar", "He")}
val.add("s121-tab-T", "300")
ratio1, ratio2 = {}, {}
for g in ("Ar", "N2", "He"):
    k = "s121-tab-" + g.lower()
    val.add(k + "-D", f"{D_bar[g] * 1e5:.3f}")
    val.add(k + "-eta", f"{eta_k[g]:.2f}")
    rho = ATM * M_kg(g) / (R * 300.0)                          # kg m-3 at 1 atm
    ratio1[g] = rho * D_atm[g] / (eta_k[g] * 1e-6)                # rho D is independent of p
    val.add(k + "-r1", f"{ratio1[g]:.2f}")
    if g in kap_k:
        val.add(k + "-kap", f"{kap_k[g]:.5f}")
        ratio2[g] = kap_k[g] * M_kg(g) / (eta_k[g] * 1e-6 * CV_MONO)
        val.add(k + "-r2", f"{ratio2[g]:.2f}")
# rounded "about" values for the caption and the text
add("s121-r1-about", (ratio1["Ar"] + ratio1["N2"]) / 2, 2)       # 1.3
add("s121-r2-about", (ratio2["Ar"] + ratio2["He"]) / 2, 2)       # 2.5
# kappa M/(eta C_V,m) of nitrogen from the WebBook 300 K isobar row and C_V,m at 298.15 K
iso_n2 = {r["T"]: r for r in species("N2", "transport_isobar_1bar")}
n2_300 = iso_n2[300.0]
r2_n2 = n2_300["kappa"] * M_kg("N2") / (n2_300["eta"] * 1e-6 * species("N2", "cv_298K_1bar"))

# Estimates for argon at 300 K, 1 bar, with Svehla's diameter, as fractions of measured values
d_ar = svehla_d("Ar")
m_ar = M_kg("Ar") / NA
eta_ar_est = m_ar * v_mean(300.0, M_kg("Ar")) / (3 * math.sqrt(2) * math.pi * d_ar ** 2)  # Pa s
kap_ar_est = eta_ar_est * CV_MONO / M_kg("Ar")
f_D = mfp(300.0, BAR, d_ar) * v_mean(300.0, M_kg("Ar")) / 3 / D_bar["Ar"]
f_eta = eta_ar_est / (eta_k["Ar"] * 1e-6)
f_kap = kap_ar_est / kap_k["Ar"]
add("s121-ar-fD-pct", 100 * f_D, 2)
add("s121-ar-feta-pct", 100 * f_eta, 2)
add("s121-ar-fkap-pct", 100 * f_kap, 2)
# The shortfalls differ in the way the ratios say: f_eta/f_D = rho D/eta, f_eta/f_kap = ratio 2
assert abs(f_eta / f_D - ratio1["Ar"]) < 1e-9 and abs(f_eta / f_kap - ratio2["Ar"]) < 1e-9

# ---------------------------------------------------------------------------------------
# Pressure: WebBook isotherms at 298.15 K (Figure 1)
# ---------------------------------------------------------------------------------------
GASES = ("N2", "Ar", "He")
isot = {g: species(g, "transport_isotherm_298K") for g in GASES}
eta1 = {g: species(g, "viscosity_298K_1bar") for g in GASES}     # 1 bar, same WebBook source
rise = {g: isot[g][-1]["eta"] / eta1[g] - 1 for g in GASES}       # 1 -> 50 bar
add("s121-n2-rise-pct", 100 * rise["N2"], 2)
add("s121-ar-rise-pct", 100 * rise["Ar"], 2)
add("s121-he-rise-pct", 100 * rise["He"], 2)
add("s121-max-rise-pct", 100 * max(rise.values()), 1)            # "at most 5 percent"
val.add("s121-p-hi", "50")
rho1_n2 = BAR / (R * T0) / 1000.0                                  # mol L-1, ideal gas at 1 bar
add("s121-n2-n1", rho1_n2, 3)
add("s121-n2-n50", isot["N2"][-1]["rho"], 3)
assert isot["N2"][-1]["p"] == 50.0
add("s121-n2-nfac", isot["N2"][-1]["rho"] / rho1_n2, 2)           # "about 50"
# mean free path of nitrogen at 50 bar and 298.15 K against its diameter (high-density end)
add("s121-n2-lam50-nm", mfp(T0, 50 * BAR, svehla_d("N2")) * 1e9, 2)
add("s121-n2-lam50-over-d", mfp(T0, 50 * BAR, svehla_d("N2")) / svehla_d("N2"), 2)

# ---------------------------------------------------------------------------------------
# Temperature: WebBook isobars at 1 bar, 200-700 K (Figure 2); least-squares exponents
# ---------------------------------------------------------------------------------------
isob = {g: species(g, "transport_isobar_1bar") for g in GASES}
expo = {}
for g in GASES:
    lt = np.log([r["T"] for r in isob[g]])
    le = np.log([r["eta"] for r in isob[g]])
    expo[g] = float(np.polyfit(lt, le, 1)[0])
    val.add("s121-exp-" + g.lower(), f"{expo[g]:.2f}")
add("s121-D-fac", (600.0 / 300.0) ** 1.5, 3)                     # D at 600 K / D at 300 K
val.add("s121-T-lo", "200")
val.add("s121-T-hi", "700")
eta300 = {g: [r for r in isob[g] if r["T"] == 300.0][0]["eta"] for g in GASES}
eta700 = {g: [r for r in isob[g] if r["T"] == 700.0][0]["eta"] for g in GASES}
fac_meas = {g: eta700[g] / eta300[g] for g in GASES}
fac_hs = math.sqrt(700.0 / 300.0)
add("s121-fac-hs", fac_hs, 3)
add("s121-fac-ar", fac_meas["Ar"], 3)
add("s121-fac-he", fac_meas["He"], 3)

# ---------------------------------------------------------------------------------------
# In practice: argon between window panes (gap and temperature difference chosen)
# ---------------------------------------------------------------------------------------
GAP, DT = 0.0160, 20.0                                             # m, K (illustrative)
val.add("s121-ip-gap-mm", "16.0")
val.add("s121-ip-dT", "20.0")
Jn2 = add("s121-ip-J-n2", kp["N2"] * DT / GAP, 3)                  # W m-2 from printed kappa
Jar = add("s121-ip-J-ar", kp["Ar"] * DT / GAP, 3)
val.add("s121-ip-gap-m", f"{GAP:.4f}")
add("s121-ip-vratio", math.sqrt(M_kg("Ar") / M_kg("N2")), 3)       # v_mean(N2)/v_mean(Ar)
add("s121-ip-cv-n2", species("N2", "cv_298K_1bar"), 3)
add("s121-ip-cv-ar", CV_MONO, 3)

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 (Math skill) flux of labeled N2 down a linear concentration profile, 300 K, 1 bar
p1_c1, p1_c2, p1_L = 4.00, 1.00, 0.200
val.add("s121-p1-c1", "4.00")
val.add("s121-p1-c2", "1.00")
val.add("s121-p1-L", "0.200")
grad = add("s121-p1-grad", (p1_c2 - p1_c1) / p1_L, 3)             # mol m-4 (negative)
val.add("s121-p1-grad-abs", sig(abs(grad), 3))
Dn2 = float(val.items[[k for k, _ in val.items].index("s121-we-Dmeas-m")][1]) * 1e-5
add_sci("s121-p1-J", -Dn2 * grad, 3)                               # mol m-2 s-1, positive
add("s121-p1-ctot", BAR / (R * 300.0), 3)                          # mol m-3 of all N2

# P2 argon: D at 1 bar from the 1 atm value, then at 10.0 bar
val.add("s121-p2-Datm-m", f"{D_atm['Ar'] * 1e5:.3f}")              # 1.839
val.add("s121-p2-Datm-e", "-5")
val.add("s121-p2-p", "10.0")
add_sci("s121-p2-D10", Dm_ar / 10.0, 4)

# P3 nitrogen at 600 K from 300 K with T^(1/2) and with the fitted exponent
val.add("s121-p3-T1", "300")
val.add("s121-p3-T2", "600")
e300 = add("s121-p3-eta300", eta300["N2"], 4)
f_half = add("s121-p3-fhalf", math.sqrt(2.0), 4)
add("s121-p3-eta-half", e300 * f_half, 4)
f_fit = add("s121-p3-ffit", 2.0 ** float(f"{expo['N2']:.2f}"), 4)
add("s121-p3-eta-fit", e300 * f_fit, 4)
add("s121-p3-eta600", iso_n2[600.0]["eta"], 4)
e600 = float(sig(iso_n2[600.0]["eta"], 4))
eh, ef = float(sig(e300 * f_half, 4)), float(sig(e300 * f_fit, 4))
assert eh < e600 < ef
add("s121-p3-dev-half-pct", 100 * (1 - eh / e600), 2)           # below the reference value
add("s121-p3-dev-fit-pct", 100 * (ef / e600 - 1), 1)            # above it

# P4 helium: elementary kappa at 300 K and 1.00 bar with Svehla's diameter
d_he = svehla_d("He")
val.add("s121-p4-d-nm", f"{d_he * 1e9:.4f}")
val.add("s121-p4-M-kg", f"{M_kg('He'):.7f}")
vm_he = add("s121-p4-vmean", v_mean(300.0, M_kg("He")), 5)
sig_he = add_sci("s121-p4-sigma", math.pi * d_he ** 2, 4)
kt300 = 1.380649e-23 * 300.0
lam_he = add_sci("s121-p4-lam", float(sci(kt300, 4)[0]) * 10 ** int(sci(kt300, 4)[1])
                 / (math.sqrt(2) * sig_he * BAR), 4)
nV = add("s121-p4-nV", BAR / (R * 300.0), 4)                       # mol m-3
cv = add("s121-p4-cv", CV_MONO, 4)
kap_he_est = add("s121-p4-kap", lam_he * vm_he * cv * nV / 3, 3)
add("s121-p4-frac", kap_he_est / float(f"{kap_k['He']:.5f}"), 2)
assert abs(kap_he_est - mfp(300.0, BAR, d_he) * v_mean(300.0, M_kg("He")) * CV_MONO
           * BAR / (R * 300.0) / 3) / kap_he_est < 5e-3

# P5 conduction across a 2.00 mm layer of helium and of argon, 10.0 K difference
p5_L, p5_dT = 0.00200, 10.0
val.add("s121-p5-L-mm", "2.00")
val.add("s121-p5-L-m", "0.00200")
val.add("s121-p5-dT", "10.0")
J_he = add("s121-p5-J-he", kp["He"] * p5_dT / p5_L, 3)
J_ar = add("s121-p5-J-ar", kp["Ar"] * p5_dT / p5_L, 3)
add("s121-p5-ratio", J_he / J_ar, 2)
assert sig(J_he / J_ar, 2) == sig(kap["He"] / kap["Ar"], 2)

# P6 nitrogen: kappa M/(eta C_V,m) from the WebBook 300 K row, against the monatomic gases
add("s121-p6-kap", n2_300["kappa"], 4)
add("s121-p6-eta", n2_300["eta"], 4)
add("s121-p6-cv", species("N2", "cv_298K_1bar"), 4)
val.add("s121-p6-M-kg", f"{M_kg('N2'):.7f}")
num6 = add_sci("s121-p6-num", float(sig(n2_300["kappa"], 4)) * M_kg("N2"), 4)
den6 = add_sci("s121-p6-den", float(sig(n2_300["eta"], 4)) * 1e-6
               * float(sig(species("N2", "cv_298K_1bar"), 4)), 4)
r2n2_print = num6 / den6                                           # from the printed num and den
add("s121-p6-ratio", r2n2_print, 3)
assert sig(r2n2_print, 3) == sig(r2_n2, 3)

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C2: Chapter 1's hard-sphere diameters make eta_elem/eta_meas = 32/(15 pi) for every gas
c2 = 32 / (15 * math.pi)
add("s121-c2-frac", c2, 3)
for g in ("He", "N2", "O2", "Ar", "CO2"):
    eta = species(g, "viscosity_298K_1bar") * 1e-6
    m = M_kg(g) / NA
    d = math.sqrt(5 / 16 * math.sqrt(math.pi * m * KB * T0) / (math.pi * eta))   # Chapter 1
    eta_el = m * v_mean(T0, M_kg(g)) / (3 * math.sqrt(2) * math.pi * d ** 2)
    assert abs(eta_el / eta - c2) < 1e-12, g

# C3: pressure at which the mean free path of N2 at 300 K equals a 1.00 mm gap
c3_L = 1.00e-3
val.add("s121-c3-L-mm", "1.00")
s_n2 = float(val.items[[k for k, _ in val.items].index("s121-we-sigma-m")][1]) * 10 ** int(
    val.items[[k for k, _ in val.items].index("s121-we-sigma-e")][1])
kt_p = float(val.items[[k for k, _ in val.items].index("s121-we-kt-m")][1]) * 10 ** int(
    val.items[[k for k, _ in val.items].index("s121-we-kt-e")][1])
den = add_sci("s121-c3-den", math.sqrt(2) * s_n2 * c3_L, 4)       # m3
p_c3 = add("s121-c3-p-pa", kt_p / den, 3)                         # Pa
add_sci("s121-c3-p-bar", p_c3 / BAR, 3)
assert abs(p_c3 - KB * 300.0 / (math.sqrt(2) * math.pi * svehla_d("N2") ** 2 * c3_L)) / p_c3 < 2e-3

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
STYLE = {"N2": dict(color=GARNET, ls="-", marker="o"),
         "Ar": dict(color=BLUE, ls=(0, (5, 2)), marker="s"),
         "He": dict(color=DGOLD, ls=(0, (6, 2, 1.5, 2)), marker="^")}
LABEL = {"N2": "N$_2$", "Ar": "Ar", "He": "He"}
NAME = {"N2": "nitrogen", "Ar": "argon", "He": "helium"}

# Figure 1: density and viscosity ratio against pressure at 298.15 K
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 3.9), sharex=True)
fig.subplots_adjust(hspace=0.12)
for g in GASES:
    st = STYLE[g]
    p = [r["p"] for r in isot[g]]
    n = [r["rho"] for r in isot[g]]
    ax1.plot(p, n, color=st["color"], ls=st["ls"], lw=1.3, marker=st["marker"], ms=3.2,
             mfc="white", mew=0.9)
    pp = [1.0] + [r["p"] for r in isot[g] if r["p"] >= 5.0]
    ee = [1.0] + [r["eta"] / eta1[g] for r in isot[g] if r["p"] >= 5.0]
    ax2.plot(pp, ee, color=st["color"], ls=st["ls"], lw=1.3, marker=st["marker"], ms=3.2,
             mfc="white", mew=0.9)
# labels at the right ends, spread apart and in the order of the curves
end_n = {g: isot[g][-1]["rho"] for g in GASES}
for g, y in (("Ar", 2.21), ("N2", 2.03), ("He", 1.85)):
    ax1.text(52.5, y, LABEL[g], color=STYLE[g]["color"], ha="left", va="center")
for g, y in (("Ar", 1.0545), ("N2", 1.0425), ("He", 1.0085)):
    ax2.text(52.5, y, LABEL[g], color=STYLE[g]["color"], ha="left", va="center")
ax1.set_xlim(0, 58)
ax1.set_ylim(0, 2.4)
ax2.set_ylim(0.98, 1.07)
ax1.set_ylabel(r"Density, $n/V$/(mol L$^{-1}$)")
ax2.set_ylabel(r"Viscosity ratio, $\eta/\eta$(1 bar)")
ax2.set_xlabel(r"Pressure, $p$/bar")
ax2.axhline(1.0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax1.text(0.03, 0.94, "(a)", transform=ax1.transAxes, ha="left", va="top", fontweight="bold")
ax2.text(0.03, 0.94, "(b)", transform=ax2.transAxes, ha="left", va="top", fontweight="bold")
ax2.set_xticks([0, 10, 20, 30, 40, 50])
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch12_01_pressure." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch12_01_pressure.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Pressure/bar"] + [f"n/V of {NAME[g]}/(mol L−1)" for g in GASES]
               + [f"η/η(1 bar) of {NAME[g]}" for g in GASES])
    w.writerow(["1"] + ["" for g in GASES] + ["1.000" for g in GASES])
    for i, r in enumerate(isot["N2"]):
        p = r["p"]
        dens = [f"{isot[g][i]['rho']:.4f}" for g in GASES]
        rat = ([f"{isot[g][i]['eta'] / eta1[g]:.4f}" for g in GASES] if p >= 5.0
               else ["" for g in GASES])
        w.writerow([f"{p:.0f}"] + dens + rat)

rise_n = isot["N2"][-1]["rho"] / rho1_n2
val.add("s121-fig1-alt", (
    f"Two graphs against pressure at {T0:.2f} K: from 1 to 50 bar the density of nitrogen, argon "
    f"and helium rises about {sig(rise_n, 2)}-fold while their viscosity "
    f"changes by at most {sig(100 * max(rise.values()), 1)} percent."))
val.add("s121-fig1-long", (
    f"Both panels share a horizontal axis of pressure from 0 to 50 bar. Panel (a) shows the "
    f"amount of gas per volume, n/V, in moles per liter. For all three gases it rises along "
    f"nearly the same straight line from 0 at 0 bar to {sig(isot['Ar'][-1]['rho'], 3)} for "
    f"argon, {sig(isot['N2'][-1]['rho'], 3)} for nitrogen and {sig(isot['He'][-1]['rho'], 3)} "
    f"for helium at 50 bar. Panel (b) shows the viscosity divided by its value at 1 bar, from "
    f"1 bar to 50 bar, on a vertical axis from 0.98 to 1.07. Argon (dashed, squares) and "
    f"nitrogen (solid, circles) rise slowly and almost together to "
    f"{sig(1 + rise['Ar'], 4)} and {sig(1 + rise['N2'], 4)} at 50 bar; helium (dash-dot, "
    f"triangles) stays nearly flat and reaches {sig(1 + rise['He'], 4)}. A dotted line marks a "
    f"ratio of 1."))
assert rise_n > 0

# Figure 2: viscosity relative to 300 K against temperature, logarithmic axes
fig, ax = plt.subplots(figsize=(3.25, 2.6))
Tg = np.array([200.0, 700.0])
ax.plot(Tg, np.sqrt(Tg / 300.0), color=SLATEB, lw=0.8, ls=(0, (1.2, 1.6)))
for g in GASES:
    st = STYLE[g]
    T = [r["T"] for r in isob[g]]
    rr = [r["eta"] / eta300[g] for r in isob[g]]
    ax.plot(T, rr, color=st["color"], ls=st["ls"], lw=1.3, marker=st["marker"], ms=3.2,
            mfc="white", mew=0.9)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(190, 1500)
ax.set_ylim(0.62, 2.15)
ticks_x = [200, 300, 400, 500, 700]
ax.set_xticks(ticks_x)
ax.set_xticklabels([str(t) for t in ticks_x])
ax.set_xticks([], minor=True)
ticks_y = [0.7, 1.0, 1.5, 2.0]
ax.set_yticks(ticks_y)
ax.set_yticklabels([f"{t:.1f}" for t in ticks_y])
ax.set_yticks([], minor=True)
# labels with leader lines at the right end; slopes from the least-squares fits
lab_y = {"Ar": 2.05, "N2": 1.78, "He": 1.56}
for g in GASES:
    y_end = eta700[g] / eta300[g]
    ax.annotate(f"{LABEL[g]}, slope {expo[g]:.2f}", xy=(705, y_end), xytext=(780, lab_y[g]),
                color=STYLE[g]["color"], ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=STYLE[g]["color"], lw=0.6,
                                shrinkA=0, shrinkB=1))
ax.text(780, 1.30, "hard spheres,\nslope 0.50", color=SLATEB, ha="left", va="center")
ax.annotate("", xy=(705, math.sqrt(700 / 300.0)), xytext=(775, 1.34),
            arrowprops=dict(arrowstyle="-", color=SLATEB, lw=0.6, shrinkA=0, shrinkB=1))
ax.set_xlabel(r"Temperature, $T$/K")
ax.set_ylabel(r"Viscosity ratio, $\eta/\eta$(300 K)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch12_01_temp." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch12_01_temp.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K"] + [f"η of {NAME[g]}/(µPa s)" for g in GASES]
               + [f"η/η(300 K) of {NAME[g]}" for g in GASES] + ["(T/300 K)^(1/2)"])
    for i, r in enumerate(isob["N2"]):
        T = r["T"]
        w.writerow([f"{T:.0f}"] + [f"{isob[g][i]['eta']:.3f}" for g in GASES]
                   + [f"{isob[g][i]['eta'] / eta300[g]:.4f}" for g in GASES]
                   + [f"{math.sqrt(T / 300.0):.4f}"])

eta200 = {g: [r for r in isob[g] if r["T"] == 200.0][0]["eta"] for g in GASES}
val.add("s121-fig2-alt", (
    f"Graph on logarithmic axes: from 200 to 700 K the viscosity of nitrogen, argon and helium "
    f"rises more steeply than the square root of temperature."))
val.add("s121-fig2-long", (
    f"The horizontal axis shows temperature from 200 to 700 K and the vertical axis the viscosity "
    f"divided by its value at 300 K, from 0.62 to 2.15, both on logarithmic scales, so a power "
    f"law appears as a straight line whose slope is the exponent. All three gases pass through 1 "
    f"at 300 K. Between 200 and 700 K the ratio rises from {sig(eta200['Ar'] / eta300['Ar'], 3)} "
    f"to {sig(fac_meas['Ar'], 3)} for argon (dashed, squares, slope {expo['Ar']:.2f}), from "
    f"{sig(eta200['N2'] / eta300['N2'], 3)} to {sig(fac_meas['N2'], 3)} for nitrogen (solid, "
    f"circles, slope {expo['N2']:.2f}) and from {sig(eta200['He'] / eta300['He'], 3)} to "
    f"{sig(fac_meas['He'], 3)} for helium (dash-dot, triangles, slope {expo['He']:.2f}). A "
    f"dotted line of slope 0.50, the hard-sphere prediction, runs from "
    f"{sig(math.sqrt(200 / 300.0), 3)} to {sig(fac_hs, 3)} and lies below all three curves above "
    f"300 K and above them below 300 K. At 300 K the viscosities are "
    f"{sig(eta300['N2'], 3)}, {sig(eta300['Ar'], 3)} and {sig(eta300['He'], 3)} micropascal "
    f"seconds for nitrogen, argon and helium."))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("expo", {g: round(expo[g], 4) for g in GASES})
print("rise", {g: round(100 * rise[g], 3) for g in GASES})
print("ratio1", ratio1, "ratio2", ratio2, "N2 r2", r2_n2)
print("WE N2: vm %.2f lam %.4g D %.4g meas %.4g; Ar: vm %.2f lam %.4g D %.4g meas %.4g"
      % (vm_n2, lam_n2, D_n2_est, Dm_n2, vm_ar, lam_ar, D_ar_est, Dm_ar))
print("Ar fractions D %.3f eta %.3f kappa %.3f" % (f_D, f_eta, f_kap))
print("C3 p %.4g Pa; P4 kappa He %.4g" % (p_c3, kap_he_est))
