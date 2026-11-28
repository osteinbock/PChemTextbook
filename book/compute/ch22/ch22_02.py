"""Section 22.2 Rotational spectra: every number, Table 22.x and Figure 22.x (CO's lines).

Writes compute/out/ch22_02.tex (values for the text, boxes, table, practice items, challenges,
solutions, alt text and long description) and figures/ch22_02_co.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, c, k_B, m_u;
  nuclides H-1, C-12, C-13 (added by this writer, NIST AWIC), N-14, O-16, F-19, Cl-35, Br-81, I-127
    (relative_atomic_mass);
  species.CO.rotational_lines_cdms (B0) and rotational_lines_cdms_catalog (40 lines, intensities);
  species.{HF, HCl, HBr, HI, CO, N2}.diatomic_constants_X_huber_herzberg (B_e, alpha_e, r_e,
    D_e_centrifugal; HI B_bracketed = B_0);
  species.{CO, HCl, HF, HBr, HI, NH3, H2O, OCS, CO2}.dipole_moment_cccbdb;
  species.CO2.bond_length_CO_cccbdb, rotational_constants_cccbdb (Math note);
  species.HCN bond lengths and rotational constant (practice item);
  species.NH3.rotational_constants_jpl (not the misprinted CCCBDB A = B), bond_length_NH_cccbdb,
    bond_angle_HNH_cccbdb; species.CH4.rotational_constants_cccbdb;
  materials.interstellar_medium.molecules_detected_cdms (In practice) and
    dark_cloud_gas_temperature_bergin2007 (added by this writer, practice item).

The Huber-Herzberg key D_e_centrifugal is the centrifugal distortion constant, written D-tilde in
the book; it is not the well depth D_e of Section 19.1 (never printed with that name).

Registry-check findings (work/ch21/flags_registry.json) and how they are handled here:
  N3  the last catalog line is J = 40-39 at 4564005.6399 MHz: read from the registry, not the note
      (only lines up to J = 30 are plotted; the assert below checks the last stored line).
  Note "what a writer will trip on": the strongest catalog line (J = 13 <- 12 at 300 K) is not the
      line from the most populated level (J about 7): Figure panel (a) plots populations, panel (b)
      the catalog's strengths, and the text says which is which (both asserted below).
  NH3: the JPL constants are used; the CCCBDB A = B is a misprint.
  N1, N2, N4-N7 concern other sections.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs; the asserts
check each chain against the unrounded calculation.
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
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, SLATE, SLATEB = "#782F40", "#2E6DA4", "#2C2A29", "#565554"

val = Values("ch22_02")


def sci(x, n):
    """(mantissa, exponent) strings of x with n significant figures, via the shared sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n):
    return float(val.add(key, sig(x, n)))


def addf(key, x, d):
    """x with d decimals; returns the printed float."""
    return float(val.add(key, f"{x:.{d}f}"))


def same(a, b, n):
    return sig(a, n) == sig(b, n)


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
H = const("h")
C = const("c")                      # m s-1
C_CM = C * 100                      # cm s-1
KB = const("k_B")
MU = const("m_u")
NUC = DATA["nuclides"]
AR = {k: NUC[k]["relative_atomic_mass"]["value"]
      for k in ("H-1", "C-12", "C-13", "N-14", "O-16", "F-19", "Cl-35", "Br-81", "I-127")}
S = DATA["species"]
CAT = S["CO"]["rotational_lines_cdms_catalog"]["value"]
assert [r["J_upper"] for r in CAT] == list(range(1, 41))
assert CAT[-1]["J_upper"] == 40 and CAT[-1]["frequency"] == 4564005.6399      # finding N3
NU = {r["J_upper"]: r["frequency"] * 1e6 for r in CAT}                           # Hz, line J <- J-1
B0_CO_HZ = S["CO"]["rotational_lines_cdms"]["B0"]["value"] * 1e6                 # Hz (measured B0)
HH = {m: species(m, "diatomic_constants_X_huber_herzberg") for m in ("HF", "HCl", "HBr", "HI", "CO", "N2")}
DIP = {m: species(m, "dipole_moment_cccbdb") for m in ("CO", "HCl", "HF", "HBr", "HI", "NH3", "H2O", "OCS", "CO2",
                                                        "SO2", "CH2O")}
T = 298.0                                                                        # K (packet rule)
val.add("s222-T", "298")


def mu_u(a, b):
    return AR[a] * AR[b] / (AR[a] + AR[b])


HC_OVER_K = H * C_CM / KB                                  # cm K (second radiation constant)
KT_WN = T / HC_OVER_K                                      # k_B T / hc in cm-1
BCONST = H / (8 * math.pi ** 2 * C_CM * MU * 1e-20)        # B~ (cm-1) times I in u A^2
# check: B from r_e and nuclide masses reproduces the stored B_e (registry derive)
for m, a, b in (("HF", "H-1", "F-19"), ("HCl", "H-1", "Cl-35"), ("HBr", "H-1", "Br-81"),
                ("CO", "C-12", "O-16"), ("N2", "N-14", "N-14")):
    Bre = BCONST / (mu_u(a, b) * HH[m]["r_e"] ** 2)
    assert abs(Bre - HH[m]["B_e"]) / HH[m]["B_e"] < 3e-5, (m, Bre)

# ---------------------------------------------------------------------------------------
# Rotational levels in wavenumbers: B~ of CO and HCl, B~0 against B~e, k_BT/hc
# ---------------------------------------------------------------------------------------
B0_CO = B0_CO_HZ / C_CM                                    # cm-1
assert abs(B0_CO - (HH["CO"]["B_e"] - HH["CO"]["alpha_e"] / 2)) < 2e-5
b0co_p = addv("s222-b0-co", B0_CO, 5)                      # 1.9225 cm-1
val.add("s222-be-co", sig(HH["CO"]["B_e"], 5))             # 1.9313 cm-1
val.add("s222-bebo-pct", sig(100 * (HH["CO"]["B_e"] - B0_CO) / B0_CO, 2))   # 0.46 percent
B0_HCL = HH["HCl"]["B_e"] - HH["HCl"]["alpha_e"] / 2
val.add("s222-b0-hcl", sig(B0_HCL, 4))                     # 10.44 cm-1
val.add("s222-2b-co", sig(2 * b0co_p, 4))                  # 3.845 cm-1 from the printed B~0
assert sig(2 * b0co_p, 4) == sig(2 * B0_CO, 4)
val.add("s222-2b-co-ghz", sig(2 * B0_CO_HZ / 1e9, 5))      # 115.27 GHz
val.add("s222-2b-hcl", sig(2 * B0_HCL, 4))                 # 20.88 cm-1
kT_wn_p = addv("s222-kt-wn", KT_WN, 4)                     # 207.1 cm-1
val.add("s222-kt-ratio", sig(kT_wn_p / b0co_p, 3))         # k_BT is about 108 B~ of CO
assert same(KT_WN / B0_CO, kT_wn_p / b0co_p, 3)
# the constant h/(8 pi^2 c) in the form B~ = (this)/(I in u pm^2), for P22.4 and P22.6 (editor:
# pm throughout, never angstrom; flag P11)
BCONST_PM = BCONST * 1e4                                   # cm-1 u pm^2
bconst_pm_p = add_sci("s222-bconst-pm", BCONST_PM, 5)      # 1.6858e5 cm-1 u pm^2

# ---------------------------------------------------------------------------------------
# Three kinds of rotor: CO2 (Math note), NH3 (JPL), CH4
# ---------------------------------------------------------------------------------------
r_co2 = S["CO2"]["bond_length_CO_cccbdb"]["value"] * 100   # pm
val.add("s222-mn-rco2", f"{r_co2:.1f}")                    # 116.2 pm
mO_p = float(val.add("s222-mo", sig(AR["O-16"], 7)))       # 15.99491
I_co2_u = 2 * mO_p * (r_co2 / 100) ** 2                    # u A^2
I_co2 = I_co2_u * MU * 1e-20
# editor (flags N8, P10): the note prints I in u pm^2 and the factor 1 u = 1.661e-27 kg (four
# figures, the book's constant rule), and the kg m^2 value follows from those printed numbers
I_co2_upm_p = add_sci("s222-mn-ico2-upm", 2 * mO_p * r_co2 ** 2, 4)     # 4.319e5 u pm^2
mu4_p = add_sci("s222-mu4", MU, 4)                                      # 1.661e-27 kg
I_co2_p = add_sci("s222-mn-ico2", I_co2_upm_p * mu4_p * 1e-24, 3)       # 7.17e-46 kg m2
assert same(I_co2, I_co2_p, 3)
B_co2 = BCONST / I_co2_u
val.add("s222-mn-bco2", sig(B_co2, 3))                     # 0.390 cm-1
val.add("s222-mn-bco2-meas", sig(S["CO2"]["rotational_constants_cccbdb"]["value"]["B"], 3))  # 0.390
NH3J = S["NH3"]["rotational_constants_jpl"]["value"]
val.add("s222-nh3-b", sig(NH3J["B"] * 1e6 / C_CM, 4))     # 9.947 cm-1
val.add("s222-nh3-c", sig(NH3J["C"] * 1e6 / C_CM, 4))     # 6.228 cm-1
val.add("s222-ch4-b", sig(S["CH4"]["rotational_constants_cccbdb"]["value"]["B"], 4))  # 5.241

# Quick example: OCS, a heavier linear rotor (CCCBDB B, printed to 0.00001 cm-1)
B_ocs = S["OCS"]["rotational_constants_cccbdb"]["value"]["B"]
val.add("s222-qk-bocs", S["OCS"]["rotational_constants_cccbdb"]["printed"]["B"])   # 0.20286
sp_ocs_wn = addv("s222-qk-2b", 2 * B_ocs, 5)                # 0.40572 cm-1
val.add("s222-qk-ghz", sig(sp_ocs_wn * C_CM / 1e9, 4))      # 12.16 GHz
val.add("s222-qk-cm", sig(1 / sp_ocs_wn, 3))                # wavelength of the spacing, cm
val.add("s222-qk-c10", "2.998")                             # c x 10^10 cm s-1 as printed in the step
assert sig(C_CM / 1e10, 4) == "2.998"
assert sig(sp_ocs_wn * 2.998e10 / 1e9, 4) == sig(sp_ocs_wn * C_CM / 1e9, 4)
I_ocs = H / (8 * math.pi ** 2 * C_CM * B_ocs)
I_ocs_p = add_sci("s222-qk-I", I_ocs, 3)                    # 1.38e-45 kg m2
I_co0 = H / (8 * math.pi ** 2 * C_CM * B0_CO)
val.add("s222-qk-ratio", sig(I_ocs / I_co0, 2))             # about 9.5
val.add("s222-b0-co-ghz2", sig(B0_CO_HZ / 1e9, 5))          # 57.636 GHz, text

# ---------------------------------------------------------------------------------------
# Only polar molecules: dipoles and the ratio of line strengths CO : HCl (mu squared)
# ---------------------------------------------------------------------------------------
for m in ("CO", "HCl", "HF", "HBr", "HI", "NH3", "H2O", "OCS", "SO2", "CH2O"):   # SO2, CH2O: P22.1 (editor, flag P3)
    val.add(f"s222-dip-{m.lower()}", f"{DIP[m]:.3f}")
assert DIP["CO2"] == 0
val.add("s222-dip-co2", "0.000")                           # printed 0.000 on the CCCBDB page
val.add("s222-dip-ratio", sig((DIP["HCl"] / DIP["CO"]) ** 2, 2))   # about 95

# ---------------------------------------------------------------------------------------
# Worked example: r0 of CO from the spacing of its first two lines
# ---------------------------------------------------------------------------------------
nu1_ghz = f"{NU[1] / 1e9:.7f}"                              # 115.2712018 GHz
nu2_ghz = f"{NU[2] / 1e9:.7f}"                              # 230.5380000 GHz
val.add("s222-ex-nu1", nu1_ghz)
val.add("s222-ex-nu2", nu2_ghz)
dnu_p = float(f"{float(nu2_ghz) - float(nu1_ghz):.7f}")
val.add("s222-ex-dnu", f"{dnu_p:.7f}")                     # 115.2667982 GHz
# editor (flags N6, S4, P12): half the spacing of the first two lines is c(B0 - 14 D), not cB0, so
# it is printed to six figures in GHz and five in cm-1 (1.9224 against the catalog's 1.9225), and
# the text says why; the chain to r0 runs from the printed 57.6334 GHz
Bex_p = float(sig(dnu_p / 2, 6))
val.add("s222-ex-b", sig(dnu_p / 2, 6))                    # 57.6334 GHz
bex_wn_p = float(val.add("s222-ex-bwn", sig(Bex_p * 1e9 / C_CM, 5)))   # 1.9224 cm-1
assert abs(dnu_p / 2 * 1e9 - (B0_CO_HZ - 14 * HH["CO"]["D_e_centrifugal"] * C_CM)) < 2e3  # B0 - 14 D
assert bex_wn_p < float(sig(B0_CO, 5))                     # 1.9224 below 1.9225, said in the text
h6 = add_sci("s222-ex-h", H, 6)                            # 6.62607e-34 J s
val.add("s222-ex-c", "2.99792458")                         # exact, x 10^8 m s-1
assert C == 299792458
I_ex = H / (8 * math.pi ** 2 * (dnu_p / 2) * 1e9)
I_ex_p = add_sci("s222-ex-I", h6 / (8 * math.pi ** 2 * Bex_p * 1e9), 6)    # 1.45616e-46 kg m2
assert same(I_ex, I_ex_p, 5)
mC_p = AR["C-12"]
assert mC_p == 12
val.add("s222-mc", "12")
mu_co = mu_u("C-12", "O-16")
val.add("s222-ex-msum", f"{mC_p + mO_p:.5f}")              # 27.99491, exact sum of the printed masses
mu_co_p = float(val.add("s222-ex-mu", sig(mC_p * mO_p / (mC_p + mO_p), 6)))   # 6.85621 u
assert same(mu_co, mu_co_p, 6)
mu_kg_p = add_sci("s222-ex-mukg-u", MU, 7)                  # 1.660539e-27 kg per u
mu_co_kg_p = add_sci("s222-ex-mukg", mu_co_p * mu_kg_p, 6)  # 1.13851e-26 kg
assert same(mu_co * MU, mu_co_kg_p, 6)
r0sq_p = add_sci("s222-ex-r2", I_ex_p / mu_co_kg_p, 6)      # m2
r0_ex = math.sqrt(I_ex / (mu_co * MU)) * 1e12              # pm
r0m_p = add_sci("s222-ex-r0m", math.sqrt(r0sq_p), 6)       # 1.13091e-10 m (flag P13)
r0_ex_p = addv("s222-ex-r0", r0m_p * 1e12, 5)              # 113.09 pm
assert same(r0_ex, r0_ex_p, 5)
re_co = HH["CO"]["r_e"] * 100
re_co_p = addv("s222-re-co", re_co, 5)                     # 112.83 pm
val.add("s222-ex-diff", sig(r0_ex_p - re_co_p, 2))         # 0.26 pm
assert sig(r0_ex_p - re_co_p, 2) == sig(r0_ex - re_co, 2)
# precision: line uncertainties (0.0005 MHz each) and the neglect of distortion in the spacing
d_spacing = math.hypot(CAT[0]["uncertainty"], CAT[1]["uncertainty"]) * 1e6   # Hz
dr_lines = 0.5 * (d_spacing / 2) / (Bex_p * 1e9) * r0_ex   # pm
r0_true = math.sqrt(H / (8 * math.pi ** 2 * B0_CO_HZ) / (mu_co * MU)) * 1e12
dr_model = abs(r0_ex - r0_true)
assert dr_lines < 1e-5 and dr_model < 0.01 and abs(r0_ex - re_co) < 1     # Key idea: better than 1 pm
val.add("s222-ex-dr-model", sig(dr_model, 1))              # 0.003 pm (distortion neglected)
val.add("s222-r0-cdms", sig(r0_true, 6))                   # 113.089 pm from the CDMS B0
# Your turn: 13C16O, J = 1 <- 0 from the same bond
mC13_p = float(val.add("s222-yt-mc13", sig(AR["C-13"], 7)))   # 13.00335
val.add("s222-yt-msum", f"{mC13_p + mO_p:.5f}")            # 28.99826
mu13 = mu_u("C-13", "O-16")
mu13_p = float(val.add("s222-yt-mu", sig(mC13_p * mO_p / (mC13_p + mO_p), 6)))   # 7.172..
assert same(mu13, mu13_p, 6)
ratio13 = mu_co / mu13
ratio13_p = addv("s222-yt-ratio", mu_co_p / mu13_p, 6)
assert same(ratio13, ratio13_p, 6)
nu13 = NU[1] * ratio13 / 1e9
# editor (flags N5, S5): four figures, because the same-bond assumption fails in the fifth (r0 of
# 13CO is slightly shorter); the text calls it a prediction
val.add("s222-yt-nu", sig(float(nu1_ghz) * ratio13_p, 4))  # 110.2 GHz
assert sig(float(nu1_ghz) * ratio13_p, 4) == sig(nu13, 4)
val.add("s222-yt-b", sig(Bex_p * ratio13_p, 5))            # B of 13CO in GHz

# ---------------------------------------------------------------------------------------
# Table: B~0, r0 from B~0, r_e, dipole
# ---------------------------------------------------------------------------------------
ROWS = [("HF", "H-1", "F-19"), ("HCl", "H-1", "Cl-35"), ("HBr", "H-1", "Br-81"),
        ("HI", "H-1", "I-127"), ("CO", "C-12", "O-16"), ("N2", "N-14", "N-14")]
diffs, pdiffs, pB = {}, {}, {}
for m, a, b in ROWS:
    d = HH[m]
    if m == "CO":
        B0 = B0_CO                                         # measured (CDMS B0)
    elif m == "HI":
        B0 = d["B_bracketed"]                              # measured v = 0 value (registry note)
    else:
        B0 = d["B_e"] - d["alpha_e"] / 2                   # B_v at v = 0
    re = d["r_e"] * 100
    tag = m.lower()
    # editor (flag N3): B0 to four decimals, and r0 from the printed B0, so every r0 reproduces
    b0_p = addf(f"s222-tab-{tag}-b", B0, 4)
    r0 = math.sqrt(BCONST / (b0_p * mu_u(a, b))) * 100     # pm
    assert abs(r0 - math.sqrt(BCONST / (B0 * mu_u(a, b))) * 100) < 0.005
    r0_p = addf(f"s222-tab-{tag}-r0", r0, 2)
    re_p = addf(f"s222-tab-{tag}-re", re, 2)
    diffs[m] = r0 - re
    pdiffs[m] = r0_p - re_p                                # from the printed table entries
    pB[m] = b0_p
    if m != "N2":
        val.add(f"s222-tab-{tag}-dip", f"{DIP[m]:.3f}")
assert all(v > 0 for v in diffs.values())
val.add("s222-tab-dmin", f"{min(pdiffs.values()):.1f}")    # smallest r0 - r_e, pm (printed entries)
val.add("s222-tab-dmax", f"{max(pdiffs.values()):.1f}")    # largest
val.add("s222-tab-dn2", f"{pdiffs['N2']:.2f}")             # 0.24 pm
assert f"{pdiffs['CO']:.2f}" == dict(val.items)["s222-ex-diff"]
HAL = ("HF", "HCl", "HBr", "HI")
val.add("s222-tab-dhmin", f"{min(pdiffs[m] for m in HAL):.2f}")
val.add("s222-tab-dhmax", f"{max(pdiffs[m] for m in HAL):.2f}")
val.add("s222-tab-span", sig(pB['HF'] / pB['CO'], 2))   # about 11
val.add("s222-ex-unc", sig(CAT[0]["uncertainty"] * 1e3, 1))  # 0.5 kHz (catalog uncertainty)
assert f"{diffs['CO']:.2f}" == f"{r0_true - re_co:.2f}"
assert pB["CO"] == float(sig(B0_CO, 5))                     # table and text print the same 1.9225
val.add("s222-tab-hf-hcl", sig((HH["HF"]["B_e"] - HH["HF"]["alpha_e"] / 2) / B0_HCL, 2))

# ---------------------------------------------------------------------------------------
# Centrifugal distortion: CO's D~, the J = 20 <- 19 line against the rigid rotor
# ---------------------------------------------------------------------------------------
D_CO = HH["CO"]["D_e_centrifugal"]                         # cm-1 (D-tilde)
D_CO_HZ = D_CO * C_CM
add_sci("s222-d-co", D_CO, 4)                              # 6.121e-6 cm-1
val.add("s222-d-over-b", sig(D_CO / B0_CO, 2))             # about 3.2e-6
add_sci("s222-d-over-b-s", D_CO / B0_CO, 2)
# spacings of the first lines close up
sp1 = (NU[2] - NU[1]) / 1e9
sp2 = (NU[3] - NU[2]) / 1e9
val.add("s222-sp1", f"{sp1:.4f}")                          # 115.2668 GHz
val.add("s222-sp2", f"{sp2:.4f}")                          # 115.2580 GHz
J20 = 20
assert [r for r in CAT if r["J_upper"] == J20][0]["experimental"]
val.add("s222-dj", str(J20))
val.add("s222-djm", str(J20 - 1))
nu20 = NU[J20] / 1e9
val.add("s222-d-nu20", f"{nu20:.3f}")                      # measured, GHz
rigid20 = 2 * B0_CO_HZ * J20 / 1e9
val.add("s222-d-rigid20", f"{rigid20:.3f}")
shift20 = rigid20 - nu20
val.add("s222-d-shift20", sig(shift20, 3))                 # 5.87 GHz
dterm20 = 4 * D_CO_HZ * J20 ** 3 / 1e9
val.add("s222-d-term20", sig(dterm20, 3))                  # 5.87 GHz
assert abs(shift20 - dterm20) / dterm20 < 0.01
val.add("s222-d-frac20", sig(100 * shift20 / nu20, 2))     # 0.26 percent
val.add("s222-d-sppct", sig(100 * shift20 / (2 * B0_CO_HZ / 1e9), 1))   # about 5 percent of a spacing

# ---------------------------------------------------------------------------------------
# Populations at 298 K, J_max, and the catalog's strongest line
# ---------------------------------------------------------------------------------------
def pop(J, Tk, B=B0_CO):
    return (2 * J + 1) * math.exp(-B * J * (J + 1) * HC_OVER_K / Tk)


Jmax = math.sqrt(KT_WN / (2 * B0_CO)) - 0.5
val.add("s222-jmax", sig(Jmax, 2))                         # 6.8
# from the printed k_BT/hc and B~0
assert sig(math.sqrt(kT_wn_p / (2 * b0co_p)) - 0.5, 2) == sig(Jmax, 2)
val.add("s222-jmax-ratio", sig(kT_wn_p / (2 * b0co_p), 3))  # 53.9
Jpeak = max(range(60), key=lambda j: pop(j, T))
assert Jpeak == round(Jmax) == 7
val.add("s222-jpeak", str(Jpeak))
val.add("s222-jpeak-up", str(Jpeak + 1))
val.add("s222-jpeak-deg", str(2 * Jpeak + 1))
val.add("s222-jpeak-pop", sig(pop(Jpeak, T), 2))           # N_7/N_0, about 8.9
val.add("s222-jpeak-boltz", sig(math.exp(-B0_CO * Jpeak * (Jpeak + 1) * HC_OVER_K / T), 2))  # 0.60
val.add("s222-jpeak-jj", str(Jpeak * (Jpeak + 1)))
lg = {r["J_upper"]: r["lgint_300K"] for r in CAT}
Jstrong = max(lg, key=lg.get)                               # upper J of the strongest catalog line
assert Jstrong == 13 and Jstrong - 1 != Jpeak
val.add("s222-cat-jup", str(Jstrong))
val.add("s222-cat-jlo", str(Jstrong - 1))
val.add("s222-cat-ghz", sig(NU[Jstrong] / 1e9, 5))         # 1496.9 GHz
val.add("s222-cat-T", "300")
# Check of the explanation: populations times nu^2 (photon energy times the stimulated-emission
# correction, about h nu / k_B T here) times the (J+1)/(2J+1) share of the transition dipole
# reproduces the catalog's peak (never printed).
model = {j: pop(j - 1, 300.0) * NU[j] ** 2 * j / (2 * j - 1) * (1 - math.exp(-H * NU[j] / (KB * 300.0)))
         / (H * NU[j] / (KB * 300.0)) for j in range(1, 41)}
assert max(model, key=model.get) == Jstrong
# fraction of a spacing of 2B at which the populations reach half their peak, not needed

# ---------------------------------------------------------------------------------------
# In practice: molecules in space
# ---------------------------------------------------------------------------------------
ISM = DATA["materials"]["interstellar_medium"]
ncount = ISM["molecules_detected_cdms"]["value"]
assert "As of Oct. 2026" in ISM["molecules_detected_cdms"]["source"]
val.add("s222-ip-count", sig(ncount, 2))                   # about 350 (CDMS asks for "about 350")
assert "NaCl" in ISM["molecules_detected_cdms"]["note"] and "HCl" in ISM["molecules_detected_cdms"]["note"]
val.add("s222-ip-nacl", f"{species('NaCl', 'dipole_moment_cccbdb'):.3f}")   # 8.971 D
nacl_rat = (species("NaCl", "dipole_moment_cccbdb") / DIP["CO"]) ** 2
assert nacl_rat < 10000                                     # four digits, printed ungrouped
val.add("s222-ip-nacl-ratio", sig(nacl_rat, 2))             # about 6400
val.add("s222-ip-month", "October")
val.add("s222-ip-year", "2026")

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P2 J_max of CO in a dark cloud (about 10 K, registry) and in the chapter's flame at 1500 K
# (chapter editor, flag C18: 22.1's flame, printed through 22.1's key s221-p3-T; the keys keep "cell")
Tcloud = ISM["dark_cloud_gas_temperature_bergin2007"]["value"]
val.add("s222-p2-tcloud", str(Tcloud))
Tcell = 1500                                                # 22.1's flame temperature
with open(os.path.join(ROOT, "compute", "out", "ch22_01.tex"), encoding="utf-8") as fh:
    assert "\\opchemsetval{s221-p3-T}{%d}" % Tcell in fh.read()
for tag, Tk in (("cloud", Tcloud), ("cell", Tcell)):
    kt = Tk / HC_OVER_K
    kt_p = addv(f"s222-p2-{tag}-kt", kt, 4)
    # editor (flag N1): the ratio is printed to four figures and J_max follows from the printed ratio
    ratio_p = float(val.add(f"s222-p2-{tag}-ratio", sig(kt_p / (2 * b0co_p), 4)))   # 1.808, 180.8
    jm = math.sqrt(ratio_p) - 0.5
    nj = 2 if tag == "cloud" else 3
    assert sig(jm, nj) == sig(math.sqrt(kt / (2 * B0_CO)) - 0.5, nj)
    val.add(f"s222-p2-{tag}-jm", sig(jm, nj))
    jp = max(range(80), key=lambda j: pop(j, Tk))
    assert jp == round(jm), (tag, jp, jm)
    val.add(f"s222-p2-{tag}-j", str(jp))
# in the cloud: populations of J = 1 and 2 relative to J = 0
val.add("s222-p2-n1", sig(pop(1, Tcloud), 2))
val.add("s222-p2-n2", sig(pop(2, Tcloud), 2))
val.add("s222-c2", "1.4388")                               # hc/k_B in cm K, printed below
assert sig(HC_OVER_K, 5) == "1.4388"

# P (editor, flag P1): the central chain, measured lines -> assignment -> B~0 -> I -> r0, from two
# neighboring CO lines that radio astronomers observe (J = 3 <- 2 and 4 <- 3, catalog, measured)
JL = (3, 4)
assert all([r for r in CAT if r["J_upper"] == j][0]["experimental"] for j in JL)
pl_nu = [float(val.add(f"s222-pl-nu{j}", f"{NU[j] / 1e9:.6f}")) for j in JL]     # GHz
pl_sp = float(val.add("s222-pl-sp", f"{pl_nu[1] - pl_nu[0]:.6f}"))              # 115.244778 GHz
for j, f_ in zip(JL, pl_nu):
    q = float(val.add(f"s222-pl-q{j}", f"{f_ / pl_sp:.2f}"))                     # 3.00, 4.00
    assert round(q) == j
    val.add(f"s222-pl-j{j}", str(j))
    val.add(f"s222-pl-j{j}m", str(j - 1))
pl_b_p = float(val.add("s222-pl-b", sig(pl_sp / 2, 6)))                          # 57.6224 GHz
val.add("s222-pl-bwn", sig(pl_b_p * 1e9 / C_CM, 5))                              # 1.9221 cm-1
pl_I_p = add_sci("s222-pl-I", h6 / (8 * math.pi ** 2 * pl_b_p * 1e9), 6)
assert same(pl_I_p, H / (8 * math.pi ** 2 * (pl_sp / 2) * 1e9), 5)
pl_r0_p = addv("s222-pl-r0", math.sqrt(pl_I_p / mu_co_kg_p) * 1e12, 5)          # pm
assert same(pl_r0_p, math.sqrt(H / (8 * math.pi ** 2 * (pl_sp / 2) * 1e9) / (mu_co * MU)) * 1e12, 5)
val.add("s222-pl-diff", f"{pl_r0_p - r0_ex_p:.2f}")                              # against Example
assert pl_r0_p > r0_ex_p                                    # the higher lines close up more

# P3 (math skill) HCN: center of mass, moment of inertia, B~
rch = S["HCN"]["bond_length_CH_cccbdb"]["value"]          # angstrom
rcn = S["HCN"]["bond_length_CN_cccbdb"]["value"]
val.add("s222-p3-rch", f"{rch * 100:.1f}")                # 106.4 pm
val.add("s222-p3-rcn", f"{rcn * 100:.1f}")                # 115.6 pm
mH_p = float(val.add("s222-mh", sig(AR["H-1"], 7)))       # 1.007825
mN_p = float(val.add("s222-mn", sig(AR["N-14"], 7)))      # 14.00307
xs = [0.0, rch * 100, (rch + rcn) * 100]                  # pm, H at the origin
ms = [mH_p, 12.0, mN_p]
msum = sum(ms)
val.add("s222-p3-msum", sig(msum, 6))                     # 27.0109 u
xcm = sum(m * x for m, x in zip(ms, xs)) / msum
val.add("s222-p3-xn", f"{xs[2]:.1f}")                      # 222.0 pm
mxc = float(val.add("s222-p3-mxc", f"{12.0 * xs[1]:.1f}"))         # u pm
mxn = float(val.add("s222-p3-mxn", f"{mN_p * xs[2]:.1f}"))
mxsum = float(val.add("s222-p3-mxsum", f"{mxc + mxn:.1f}"))
assert sig(mxsum / float(sig(msum, 6)), 5) == sig(xcm, 5)
xcm_p = addv("s222-p3-xcm", xcm, 5)                       # pm from H
dists = [abs(x - xcm_p) for x in xs]
for name, dd in zip(("h", "c", "n"), dists):
    addf(f"s222-p3-d{name}", dd, 2)
dists_p = [float(f"{dd:.2f}") for dd in dists]
# editor (flag P11): moments of inertia in u pm^2 (the chapter prints bond lengths in pm)
I_hcn_u = sum(m * dd ** 2 for m, dd in zip(ms, dists_p))   # u pm^2
contrib_p = []
for name, m, dd in zip(("h", "c", "n"), ms, dists_p):
    contrib_p.append(add_sci(f"s222-p3-i{name}", m * dd ** 2, 4))       # x 10^4 u pm^2
assert all(dict(val.items)[f"s222-p3-i{n}-e"] == "4" for n in "hcn")
I_hcn_p = add_sci("s222-p3-iu", I_hcn_u, 4)                # 1.140e5 u pm^2
assert same(I_hcn_p, sum(contrib_p), 4)
val.add("s222-p3-hfrac", sig(contrib_p[0] / I_hcn_p, 2))   # 0.23
I_true = sum(m * (x - xcm) ** 2 for m, x in zip(ms, xs))
assert same(I_true, I_hcn_p, 4)
add_sci("s222-p3-ikg", I_hcn_p * MU * 1e-24, 4)
B_hcn = bconst_pm_p / I_hcn_p
b_hcn_p = float(val.add("s222-p3-b", sig(B_hcn, 4)))       # about 1.479 cm-1
assert same(B_hcn, BCONST_PM / I_true, 4)
B_hcn_meas = S["HCN"]["rotational_constants_cccbdb"]["value"]["B"]
val.add("s222-p3-bmeas", f"{B_hcn_meas:.5f}")             # 1.47822 (CCCBDB)
# editor (flag N7): the percentage from the printed 1.479
val.add("s222-p3-pct", sig(100 * (b_hcn_p - B_hcn_meas) / B_hcn_meas, 1))   # 0.05
val.add("s222-p3-lines", sig(2 * B_hcn_meas * C_CM / 1e9, 4))   # first line of HCN, GHz

# P4 CO's J = 30 <- 29 line and distortion
J30 = 30
assert [r for r in CAT if r["J_upper"] == J30][0]["experimental"]
val.add("s222-p4-j", str(J30))
val.add("s222-p4-jm", str(J30 - 1))
b0_ghz_p = float(val.add("s222-b0-co-ghz", f"{B0_CO_HZ / 1e9:.6f}"))     # 57.635968 GHz
d_mhz_p = float(val.add("s222-d-co-mhz", sig(D_CO_HZ / 1e6, 4)))         # 0.1835 MHz
rig30 = 2 * b0_ghz_p * J30
val.add("s222-p4-rigid", f"{rig30:.2f}")                  # GHz
dt30 = 4 * d_mhz_p * J30 ** 3 / 1e3                        # GHz
# editor (flags N2, N4, B1): the term to four figures (cD has four), the predicted line from the
# printed numbers, and (J+1)^3 printed as 30^3 rather than as 27,000 in math mode
dt30_p = float(val.add("s222-p4-dterm", sig(dt30, 4)))    # 19.82 GHz
assert same(dt30, 4 * D_CO_HZ * J30 ** 3 / 1e9, 4)
pred30_p = float(val.add("s222-p4-pred", f"{float(f'{rig30:.2f}') - dt30_p:.2f}"))   # 3438.34 GHz
cat30_p = float(val.add("s222-p4-cat", f"{NU[J30] / 1e9:.3f}"))            # measured
val.add("s222-p4-resid", f"{abs(pred30_p - cat30_p):.3f}")                 # 0.025 GHz
val.add("s222-p4-frac", sig(dt30_p / (2 * b0_ghz_p), 2))   # fraction of one spacing, 0.17

# P5 (math skill) NH3 about its symmetry axis
rnh = S["NH3"]["bond_length_NH_cccbdb"]["value"]          # angstrom
ang = S["NH3"]["bond_angle_HNH_cccbdb"]["value"]          # degrees
val.add("s222-p5-r", f"{rnh * 100:.1f}")                  # 101.2 pm
val.add("s222-p5-ang", f"{ang:.2f}")                      # 106.67 degrees
s_half = math.sin(math.radians(ang / 2))
s_half_p = addv("s222-p5-shalf", s_half, 4)
sinb = 2 / math.sqrt(3) * s_half_p
sinb_p = addv("s222-p5-sinb", sinb, 4)
dax = rnh * 100 * sinb_p
dax_p = addv("s222-p5-d", dax, 4)                          # pm from the axis
Iax_u = 3 * mH_p * dax_p ** 2                               # u pm^2 (flag P11)
Iax_p = add_sci("s222-p5-iu", Iax_u, 4)                    # 2.656e4 u pm^2
Iax_true = 3 * AR["H-1"] * (rnh * 100 * 2 / math.sqrt(3) * s_half) ** 2
assert same(Iax_true, Iax_p, 4)
Cgeo = bconst_pm_p / Iax_p
val.add("s222-p5-c", sig(Cgeo, 3))                         # 6.35 cm-1
val.add("s222-p5-cjpl", sig(NH3J["C"] * 1e6 / C_CM, 4))   # 6.228 cm-1
val.add("s222-p5-pct", sig(100 * (Cgeo - NH3J["C"] * 1e6 / C_CM) / (NH3J["C"] * 1e6 / C_CM), 1))

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 B and D together from three measured lines: nu/J = 2B - 4D J^2 (J the upper level)
JS = (10, 20, 30)
assert all([r for r in CAT if r["J_upper"] == j][0]["experimental"] for j in JS)
ys = []
for j in JS:
    val.add(f"s222-c1-j{j}", str(j))                       # upper J = J + 1 (flag N9)
    val.add(f"s222-c1-j{j}m", str(j - 1))
    val.add(f"s222-c1-nu{j}", f"{NU[j] / 1e9:.6f}")       # GHz
    y = float(f"{NU[j] / 1e9:.6f}") / j
    ys.append(float(f"{y:.6f}"))
    val.add(f"s222-c1-y{j}", f"{y:.6f}")                  # GHz
    val.add(f"s222-c1-x{j}", str(j * j))
slope = (ys[2] - ys[0]) / (JS[2] ** 2 - JS[0] ** 2)        # GHz per unit J^2
val.add("s222-c1-dy", f"{ys[2] - ys[0]:.6f}")
val.add("s222-c1-dx", str(JS[2] ** 2 - JS[0] ** 2))
D_fit = -slope / 4 * 1e3                                    # MHz
val.add("s222-c1-slope-mhz", sig(slope * 1e3, 4))          # MHz
val.add("s222-c1-d", sig(D_fit, 3))                        # MHz
B_fit = (ys[0] - slope * JS[0] ** 2) / 2                   # GHz
val.add("s222-c1-b", f"{B_fit:.4f}")                       # GHz
val.add("s222-c1-intercept", f"{2 * B_fit:.4f}")
mid = ys[0] + slope * (JS[1] ** 2 - JS[0] ** 2)
val.add("s222-c1-mid", f"{mid:.6f}")
val.add("s222-c1-midres", sig(abs(mid - ys[1]) * 1e3, 1))  # MHz
val.add("s222-c1-hh-d", sig(D_CO_HZ / 1e6, 4))             # 0.1835 MHz (Huber-Herzberg)
assert abs(D_fit - D_CO_HZ / 1e6) / (D_CO_HZ / 1e6) < 0.05
assert abs(B_fit - B0_CO_HZ / 1e9) < 0.01
# (the shift of the highest line against the spacing is P22.5's question; C22.1 no longer asks it,
# editor, flag P4)

# C2 HF against HCl
mF_p = float(val.add("s222-mf", sig(AR["F-19"], 7)))
mCl_p = float(val.add("s222-mcl", sig(AR["Cl-35"], 7)))
sum_hf = float(val.add("s222-c2-sumhf", f"{mH_p + mF_p:.6f}"))     # exact sum of printed masses
sum_hcl = float(val.add("s222-c2-sumhcl", f"{mH_p + mCl_p:.6f}"))
mu_hf_p = addv("s222-c2-muhf", mH_p * mF_p / sum_hf, 5)
mu_hcl_p = addv("s222-c2-muhcl", mH_p * mCl_p / sum_hcl, 5)
assert same(mu_hf_p, mu_u("H-1", "F-19"), 5) and same(mu_hcl_p, mu_u("H-1", "Cl-35"), 5)
re_hf_p = float(f"{HH['HF']['r_e'] * 100:.2f}")
re_hcl_p = float(f"{HH['HCl']['r_e'] * 100:.2f}")
val.add("s222-c2-rhf", f"{re_hf_p:.2f}")
val.add("s222-c2-rhcl", f"{re_hcl_p:.2f}")
val.add("s222-c2-rshort", sig(100 * (1 - re_hf_p / re_hcl_p), 2))   # percent shorter
mu_rat = mu_hcl_p / mu_hf_p
val.add("s222-c2-murat", sig(mu_rat, 4))
r2_rat = (re_hcl_p / re_hf_p) ** 2
val.add("s222-c2-r2rat", sig(r2_rat, 4))
pred = float(sig(mu_rat, 4)) * float(sig(r2_rat, 4))
val.add("s222-c2-pred", sig(pred, 3))
be_rat = HH["HF"]["B_e"] / HH["HCl"]["B_e"]
val.add("s222-c2-berat", sig(be_rat, 3))
val.add("s222-c2-behf", sig(HH["HF"]["B_e"], 6))
val.add("s222-c2-behcl", sig(HH["HCl"]["B_e"], 6))
assert sig(pred, 3) == sig(be_rat, 3), (pred, be_rat)
val.add("s222-c2-mupct", sig(100 * (mu_rat - 1), 2))       # reduced masses differ by about 2 percent

# C3 rotational temperature from the ratio of the populations of J = 2 and J = 1 (chosen ratio)
ratio21 = 0.55                                              # chosen for illustration
val.add("s222-c3-ratio", "0.55")
gap = b0co_p * (6 - 2)                                      # cm-1, F(2) - F(1)
val.add("s222-c3-gap", sig(gap, 4))                         # 7.690 cm-1
lnarg = (5 / 3) / ratio21
val.add("s222-c3-lnarg", sig(lnarg, 4))
lnv = math.log(float(sig(lnarg, 4)))
val.add("s222-c3-ln", sig(lnv, 4))
Trot = float(sig(gap, 4)) * float(sig(HC_OVER_K, 5)) / float(sig(lnv, 4))
val.add("s222-c3-T", sig(Trot, 3))                          # 9.98 K, about 10 K
assert sig(Trot, 3) == sig(4 * B0_CO * HC_OVER_K / math.log((5 / 3) / ratio21), 3)
val.add("s222-c3-tcloud", str(Tcloud))

# ---------------------------------------------------------------------------------------
# Figure: CO's lines at room temperature, (a) populations of the lower levels at 298 K,
# (b) the catalog's line strengths at 300 K
# ---------------------------------------------------------------------------------------
JFIG = list(range(1, 31))                                   # upper J of the lines plotted
fghz = np.array([NU[j] / 1e9 for j in JFIG])
popf = np.array([pop(j - 1, T) for j in JFIG])
strength = np.array([10 ** lg[j] for j in JFIG])
strength_rel = strength / strength.max()
assert JFIG[int(np.argmax(popf))] - 1 == Jpeak and JFIG[int(np.argmax(strength))] == Jstrong

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02, "xtick.direction": "in", "ytick.direction": "in",
})
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 3.4), sharex=True)
fig.subplots_adjust(hspace=0.12)
ax1.vlines(fghz, 0, popf, color=GARNET, lw=1.4)
ax1.set_ylim(0, popf.max() * 1.42)
ax1.set_ylabel("Population relative to J = 0")
# editor (flags B3, B5): the J = 1 <- 0 label sits right above its stick with a vertical leader that
# touches no other stick; in-panel labels 7.5 pt (about 8.4 pt at the printed column width)
LBL = 7.5
i10 = 0
ax1.annotate("J = 1 ← 0", xy=(fghz[i10], popf[i10] + 0.15), xytext=(fghz[i10] + 30, popf.max() * 1.06),
             fontsize=LBL, color=SLATE, va="bottom", ha="left",
             arrowprops=dict(arrowstyle="-", color=SLATEB, lw=0.6, shrinkA=0, shrinkB=0, relpos=(0, 0)))
ipk = int(np.argmax(popf))
ax1.annotate(f"from J = {Jpeak}", xy=(fghz[ipk], popf[ipk] + 0.15), xytext=(fghz[ipk] + 420, popf.max() * 1.2),
             fontsize=LBL, color=SLATE, va="center",
             arrowprops=dict(arrowstyle="-", color=SLATEB, lw=0.6, shrinkA=1, shrinkB=0))
ax1.text(0.02, 0.95, "(a)", transform=ax1.transAxes, fontsize=8, va="top", fontweight="bold")
ax1.text(0.97, 0.95, "298 K", transform=ax1.transAxes, fontsize=LBL, va="top", ha="right")
ax2.vlines(fghz, 0, strength_rel, color=BLUE, lw=1.4)
ax2.set_ylim(0, 1.25)
ax2.set_ylabel("Relative line strength")
ist = int(np.argmax(strength))
ax2.annotate(f"J = {Jstrong} ← {Jstrong - 1}", xy=(fghz[ist], 1.0), xytext=(fghz[ist] + 300, 1.13),
             fontsize=LBL, color=SLATE, arrowprops=dict(arrowstyle="-", color=SLATEB, lw=0.6))
ax2.text(0.02, 0.95, "(b)", transform=ax2.transAxes, fontsize=8, va="top", fontweight="bold")
ax2.text(0.97, 0.95, "300 K", transform=ax2.transAxes, fontsize=LBL, va="top", ha="right")
# editor (flag B4): an Arial ν reads as v (the vibrational quantum number in this chapter), so the
# axes name the quantity without the symbol, as the figure of Section 13.1 does
ax2.set_xlabel("Frequency/GHz")
ax2.set_xlim(0, 3600)
for ax in (ax1, ax2):
    ax.tick_params(top=True, right=True, length=3, width=0.6)
sec = ax1.secondary_xaxis("top", functions=(lambda f: f * 1e9 / C_CM, lambda w: w * C_CM / 1e9))
sec.set_xlabel("Wavenumber/cm$^{-1}$")
sec.tick_params(direction="in", length=3, width=0.6)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch22_02_co." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch22_02_co.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["Line (upper J ← lower J)", "Frequency, ν/GHz", "Wavenumber, ν̃/cm⁻¹",
                  "Population of the lower level at 298 K, N/N₀", "Relative line strength at 300 K",
                  "Frequency measured or catalog-calculated"])
    for j, f_, p_, s_ in zip(JFIG, fghz, popf, strength_rel):
        exp_ = [r for r in CAT if r["J_upper"] == j][0]["experimental"]
        wtr.writerow([f"{j} ← {j - 1}", f"{f_:.4f}", f"{f_ * 1e9 / C_CM:.4f}", f"{p_:.3f}", f"{s_:.3f}",
                      "measured" if exp_ else "calculated"])

val.add("s222-fig-alt", (
    "Two stick spectra of carbon monoxide: evenly spaced lines whose populations peak near J = "
    f"{Jpeak} and whose catalog strengths peak at J = {Jstrong} ← {Jstrong - 1}."))
assert len(dict(val.items)["s222-fig-alt"]) <= 150, len(dict(val.items)["s222-fig-alt"])
FIG_LONG = (
    f"Two stacked panels share a frequency axis from 0 to 3600 GHz, with the wavenumber in reciprocal "
    f"centimeters on top. Each shows {len(JFIG)} vertical sticks for the lines J ← J − 1 of carbon "
    f"monoxide, from J = 1 ← 0 at {sig(NU[1] / 1e9, 5)} GHz upward, spaced by about {sig(2 * B0_CO_HZ / 1e9, 4)} GHz. "
    f"Panel a, at 298 K: stick heights are the populations of the lower levels relative to J = 0, "
    f"computed from the measured constants; they rise to a maximum of {sig(pop(Jpeak, T), 2)} for the "
    f"line from J = {Jpeak} and fall to near zero above about {sig(NU[24] / 1e9, 2)} GHz. Panel b, at "
    f"300 K: the catalog's relative line strengths, computed from measured constants; they peak at the "
    f"line J = {Jstrong} ← {Jstrong - 1} near {sig(NU[Jstrong] / 1e9, 3)} GHz and fall off more slowly.")
assert 50 <= len(FIG_LONG.split()) <= 150, len(FIG_LONG.split())
val.add("s222-fig-long", FIG_LONG)

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()

print("B0 CO %.6f cm-1, kT/hc %.2f, Jmax %.3f; r0 WE %.4f pm, r0 CDMS %.4f, re %.4f" %
      (B0_CO, KT_WN, Jmax, r0_ex, r0_true, re_co))
print("HCN B %.4f vs %.5f; NH3 C geo %.4f vs %.4f; 13CO %.4f GHz" %
      (BCONST_PM / I_true, B_hcn_meas, Cgeo, NH3J["C"] * 1e6 / C_CM, nu13))
print("J30: rigid %.3f, dterm %.3f, cat %.3f; C1 B %.5f GHz D %.4f MHz; C3 T %.2f" %
      (rig30, dt30, NU[30] / 1e9, B_fit, D_fit, Trot))
print("diffs", {k: round(v, 3) for k, v in diffs.items()})
