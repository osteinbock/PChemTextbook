"""Section 15.3 Quantized vibration: every number, both figures, the table.

Writes compute/out/ch15_03.tex (values for the text, boxes, table, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch15_03_{levels,classical}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, c, k_B, N_A, m_u (hbar = h/2 pi computed; R = k_B N_A);
  nuclides H-1, H-2, C-12, N-14, O-16, F-19, Cl-35, I-127 relative_atomic_mass;
  species H2, D2, HF, HCl, CO, N2, O2, I2 diatomic_constants_X_huber_herzberg
  (omega_e = the harmonic wavenumber, omega_e_x_e and omega_e_y_e for the one anharmonic
  comparison, r_e in angstrom).

Registry-check findings handled here (work/ch15/flags_registry.json):
  N6  D2's harmonic wavenumber is stored as 3115.5 (JSON dropped the trailing zero; the WebBook
      prints 3115.50). Its significant figures are set explicitly to six below (WN_DIGITS), and
      the table prints every wavenumber-derived value to four figures, so no printed value
      depends on the lost zero. (H2's B_e, the other affected value, is not used here.)
  N4  the nuclides group note does not change any number used here.
  N1, N2, N3, N5, N7, N8 concern other sections (16.3, 15.2) or history entries not used here.
  WebBook "Z" flags (registry note): HF, N2, O2 and I2 carry an unexplained flag; every
  calculation in the text and the Worked example uses HCl, CO, H2 and D2 only. The flagged four
  appear in Table 1 for comparison and in practice items, as the packet allows.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs.
The model is harmonic: nu = c * omega_e; the anharmonic G(0) appears once, as a percentage.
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
from registry import DATA, ROOT, Values, const, sig  # noqa: E402

H = const("h")
C = const("c")
KB = const("k_B")
NA = const("N_A")
MU_KG = const("m_u")
MU_P = float(sig(MU_KG * 1e27, 5)) * 1e-27   # m_u as printed in the solutions (1.6605e-27 kg)
HBAR = H / (2 * math.pi)
R = KB * NA
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch15_03")


def sci(x, n=4):
    """(mantissa, exponent) strings of x with n significant figures, via the shared sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n=4):
    """Add mantissa and exponent keys; return the printed value as a float."""
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n=3):
    """Add sig(x, n); return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def nuclide(name):
    return DATA["nuclides"][name]["relative_atomic_mass"]["value"]


def diatomic(formula):
    return DATA["species"][formula]["diatomic_constants_X_huber_herzberg"]["value"]


# ---------------------------------------------------------------------------------------
# The eight molecules
# ---------------------------------------------------------------------------------------
MOLS = [  # key, formula for the registry, nuclide 1, nuclide 2, LaTeX name in the table
    ("h2", "H2", "H-1", "H-1", r"$\mathrm{H_2}$"),
    ("d2", "D2", "H-2", "H-2", r"$\mathrm{D_2}$"),
    ("hf", "HF", "H-1", "F-19", r"HF"),
    ("hcl", "HCl", "H-1", "Cl-35", r"$\mathrm{H^{35}Cl}$"),
    ("co", "CO", "C-12", "O-16", r"CO"),
    ("n2", "N2", "N-14", "N-14", r"$\mathrm{N_2}$"),
    ("o2", "O2", "O-16", "O-16", r"$\mathrm{O_2}$"),
    ("i2", "I2", "I-127", "I-127", r"$\mathrm{I_2}$"),
]
FLAGGED = {"hf", "n2", "o2", "i2"}         # WebBook "Z" flag: comparison only (registry note)
# Significant figures of each stored harmonic wavenumber, as the WebBook prints it (flag N6:
# D2's 3115.50 has six figures although JSON stores 3115.5).
WN_DIGITS = {"h2": 7, "d2": 6, "hf": 6, "hcl": 8, "co": 9, "n2": 6, "o2": 7, "i2": 6}
WN_TEXT = {"h2": "4401.213", "d2": "3115.50", "hf": "4138.32", "hcl": "2990.9463",
           "co": "2169.81358", "n2": "2358.57", "o2": "1580.193", "i2": "214.502"}
T_ROOM = 298.0                              # K, 25 degC (formatting.md section 7)
val.add("s153-T", "298")
val.add("s153-theta", "25")

M = {}
for key, formula, n1, n2, tex in MOLS:
    d = diatomic(formula)
    wn = d["omega_e"]
    assert f"{wn:.{WN_DIGITS[key] - len(str(int(wn)))}f}" == WN_TEXT[key], (key, wn)
    m1, m2 = nuclide(n1), nuclide(n2)
    mu_u = m1 * m2 / (m1 + m2)
    nu = C * wn * 100.0                       # Hz; wavenumber in cm-1 -> m-1
    omega = 2 * math.pi * nu
    mu = mu_u * MU_KG
    kf = mu * omega ** 2
    e0 = 0.5 * H * nu
    xtp = math.sqrt(HBAR / (mu * omega))      # ground-state turning point, m
    M[key] = dict(wn=wn, mu_u=mu_u, nu=nu, omega=omega, mu=mu, kf=kf, e0=e0,
                  e0m=e0 * NA / 1e3, ratio=H * nu / (KB * T_ROOM), xtp=xtp,
                  re=d["r_e"] * 100.0, wxe=d["omega_e_x_e"], wye=d.get("omega_e_y_e", 0.0),
                  tex=tex)
    val.add(f"s153-wn-{key}", WN_TEXT[key])

# Checks against the registry agent's table (registry_values.md, 15.3)
assert abs(M["h2"]["mu_u"] - 0.503913) < 1e-6 and abs(M["i2"]["mu_u"] - 63.452236) < 1e-5
assert abs(M["hcl"]["kf"] - 516.3) < 0.1 and abs(M["co"]["kf"] - 1901.9) < 0.1

# ---------------------------------------------------------------------------------------
# Table 1 (four significant figures; hnu/k_BT three)
# ---------------------------------------------------------------------------------------
TAB = {}
for key, *_ in MOLS:
    m = M[key]
    TAB[key] = dict(
        mu=val.add(f"s153-tab-{key}-mu", sig(m["mu_u"], 4)),
        nu=val.add(f"s153-tab-{key}-nu", sig(m["nu"] / 1e13, 4)),
        kf=val.add(f"s153-tab-{key}-kf", sig(m["kf"], 4)),
        e0=val.add(f"s153-tab-{key}-e0", sig(m["e0m"], 4)),
        r=val.add(f"s153-tab-{key}-r", sig(m["ratio"], 3)),
    )
val.add("s153-tab-pow", "13")
ratios = [M[k]["ratio"] for k, *_ in MOLS if k != "i2"]
val.add("s153-tab-rmin", sig(min(ratios), 2))           # 7.6 (O2), as the table's 7.63 shows
val.add("s153-tab-rmax", sig(max(ratios), 2))           # about 21 (H2)
assert min(ratios) == M["o2"]["ratio"] and max(ratios) == M["h2"]["ratio"]
kT_J = KB * T_ROOM
add_sci("s153-kT", kT_J, 4)                             # J
val.add("s153-RT", sig(R * T_ROOM / 1e3, 4))            # kJ mol-1

# ---------------------------------------------------------------------------------------
# Lead and last subsection: H2 against D2
# ---------------------------------------------------------------------------------------
kf_h2p, kf_d2p = float(TAB["h2"]["kf"]), float(TAB["d2"]["kf"])
val.add("s153-hd-kfpct", sig(100 * (kf_d2p - kf_h2p) / kf_h2p, 2))     # from printed k_f
assert sig(100 * (kf_d2p - kf_h2p) / kf_h2p, 2) == sig(100 * (M["d2"]["kf"] - M["h2"]["kf"]) / M["h2"]["kf"], 2)
wn_ratio = M["h2"]["wn"] / M["d2"]["wn"]
val.add("s153-hd-wnratio", sig(wn_ratio, 4))
val.add("s153-hd-wnratio3", sig(wn_ratio, 3))
mu_ratio_p = float(sig(float(TAB["d2"]["mu"]) / float(TAB["h2"]["mu"]), 4))
val.add("s153-hd-muratio", sig(mu_ratio_p, 4))
val.add("s153-hd-sqrtmu", sig(math.sqrt(mu_ratio_p), 4))
val.add("s153-sqrt2", sig(math.sqrt(2), 4))
dz = float(TAB["h2"]["e0"]) - float(TAB["d2"]["e0"])
val.add("s153-hd-dzpe", sig(dz, 3))                     # from the printed table entries
val.add("s153-hd-dzpe2", sig(dz, 2))                    # "about 7.7" in the lead
assert sig(dz, 2) == sig(M["h2"]["e0m"] - M["d2"]["e0m"], 2)
print("dz printed %.3f exact %.4f" % (dz, M["h2"]["e0m"] - M["d2"]["e0m"]))
for k_ in ("h2", "d2"):
    xt = float(val.add(f"s153-hd-xtp-{k_}", sig(M[k_]["xtp"] * 1e12, 3)))     # pm
    re_ = float(val.add(f"s153-hd-re-{k_}", sig(M[k_]["re"], 4)))           # pm
    val.add(f"s153-hd-frac-{k_}", sig(100 * xt / re_, 2))
val.add("s153-hd-mh", sig(nuclide("H-1"), 6))
val.add("s153-hd-md", sig(nuclide("H-2"), 6))

# ---------------------------------------------------------------------------------------
# Reduced mass: HCl close to one hydrogen atom; CO
# ---------------------------------------------------------------------------------------
# The masses print at six figures, as in the Example, so that the printed 0.9796 u follows from them
# (editor, numbers flag N4: 1.008 and 34.97 u would give 0.9798 u).
val.add("s153-rm-mh", sig(nuclide("H-1"), 6))
val.add("s153-rm-mcl", sig(nuclide("Cl-35"), 6))
val.add("s153-rm-hcl", TAB["hcl"]["mu"])
_mh6, _mcl6 = float(sig(nuclide("H-1"), 6)), float(sig(nuclide("Cl-35"), 6))
assert sig(_mh6 * _mcl6 / (_mh6 + _mcl6), 4) == TAB["hcl"]["mu"]
val.add("s153-rm-pct", sig(100 * (1 - M["hcl"]["mu_u"] / nuclide("H-1")), 2))   # 2.8% below m_H
val.add("s153-rm-co", TAB["co"]["mu"])
# share of the stretch carried by the hydrogen atom in HCl (center of mass fixed): m_Cl/(m_H + m_Cl)
val.add("s153-rm-hshare", sig(100 * nuclide("Cl-35") / (nuclide("H-1") + nuclide("Cl-35")), 2))

# A weight on a laboratory spring (chosen illustration, not registry data): 100 g, 10.0 N m-1.
# Only its step h nu prints now; the quantum-number count is 15.1's flask (chapter editor, flag C17).
LAB_M, LAB_K = 0.100, 10.0
val.add("s153-lab-g", "100")
val.add("s153-lab-k", "10.0")
lab_nu = math.sqrt(LAB_K / LAB_M) / (2 * math.pi)
add_sci("s153-lab-hnu", H * lab_nu, 3)                               # J
val.add("s153-rm-mc", "12")
val.add("s153-rm-mo", sig(nuclide("O-16"), 4))

# ---------------------------------------------------------------------------------------
# Ladder of equal steps: H2, per molecule and per mole
# ---------------------------------------------------------------------------------------
add_sci("s153-lad-hnu", 2 * M["h2"]["e0"], 3)           # J, the step
add_sci("s153-lad-e0", M["h2"]["e0"], 3)                # J, the zero-point energy
# four figures, as Table 1 prints it (chapter editor, flag C23)
val.add("s153-lad-e0m", sig(M["h2"]["e0m"], 4))         # kJ mol-1
assert sig(M["h2"]["e0m"], 4) == TAB["h2"]["e0"]
# v2 (D24, pass 8): three figures where the prose (and the opener) quotes a result; the table keeps four
val.add("s153-lad-e0m3", sig(M["h2"]["e0m"], 3))        # 26.3 kJ mol-1 (also the largest in Table 1)
val.add("s153-i2-e0p", sig(M["i2"]["e0m"], 3))          # 1.28 kJ mol-1, the smallest

# ---------------------------------------------------------------------------------------
# Wavefunctions and probabilities beyond the turning points
# ---------------------------------------------------------------------------------------
def psi(n, y):
    """Normalized harmonic-oscillator wavefunctions in the scaled variable y (recurrence)."""
    p0 = np.pi ** -0.25 * np.exp(-y ** 2 / 2)
    if n == 0:
        return p0
    p1 = math.sqrt(2.0) * y * p0
    for k in range(1, n):
        p0, p1 = p1, math.sqrt(2.0 / (k + 1)) * y * p1 - math.sqrt(k / (k + 1)) * p0
    return p1


YG = np.linspace(-12, 12, 240001)
DY = YG[1] - YG[0]


def beyond(n):
    ytp = math.sqrt(2 * n + 1)
    dens = psi(n, YG) ** 2
    assert abs(dens.sum() * DY - 1) < 1e-8
    return float(dens[np.abs(YG) > ytp].sum() * DY)


P0 = beyond(0)
assert abs(P0 - math.erfc(1.0)) < 1e-4
P1 = beyond(1)
V_BIG = 15
P15 = beyond(V_BIG)
val.add("s153-pb0", sig(100 * P0, 2))                   # 16 percent
val.add("s153-pb1", sig(100 * P1, 2))                   # 11 percent
val.add("s153-pb15", sig(100 * P15, 1))
val.add("s153-vbig", str(V_BIG))
val.add("s153-vbig-tp", sig(math.sqrt(2 * V_BIG + 1), 3))
val.add("s153-vbig-2v1", str(2 * V_BIG + 1))
val.add("s153-pb15-peaks", str(V_BIG + 1))               # |psi_v|^2 has v + 1 peaks
val.add("s153-fig-vmax", "4")                            # Figure 1 shows v = 0 to 4
val.add("s153-co-muratio", sig(float(sig(M["co"]["mu_u"], 4)) / float(sig(M["hcl"]["mu_u"], 4)), 2))  # 7.0
val.add("s153-sqrt3", sig(math.sqrt(3), 3))
# Peak of |psi0|^2 against the classical density at the center (y units)
val.add("s153-q0", sig(1 / math.sqrt(math.pi), 2))      # 0.56
val.add("s153-c0", sig(1 / math.pi, 2))                 # 0.32

# ---------------------------------------------------------------------------------------
# Worked example: HCl (printed chain; each step from the printed values before it)
# ---------------------------------------------------------------------------------------
m = M["hcl"]
val.add("s153-ex-mh", sig(nuclide("H-1"), 6))
val.add("s153-ex-mcl", sig(nuclide("Cl-35"), 6))
mu_u_p = float(val.add("s153-ex-mu-u", sig(m["mu_u"], 4)))
val.add("s153-ex-mu-den", sig(nuclide("H-1") + nuclide("Cl-35"), 6))
# five figures (one guard digit), so that k_f prints the table's four (chapter editor, flag C23)
mu_kg_p = add_sci("s153-ex-mu-kg", mu_u_p * MU_P, 5)
val.add("s153-ex-mu-mu", sig(MU_KG * 1e27, 5))          # m_u in 1e-27 kg, as printed (MU_P)
add_sci("s153-ex-c", C * 100, 4)                        # cm s-1, the c in nu = c nu~
nu_p = add_sci("s153-ex-nu", m["nu"], 4)
assert abs(nu_p - float(sig(C * 100, 4)) * 1e0 * m["wn"]) / nu_p < 1e-3
om_p = add_sci("s153-ex-om", 2 * math.pi * nu_p, 4)
om2_p = add_sci("s153-ex-om2", om_p ** 2, 4)
kf_p = val.add("s153-ex-kf", sig(mu_kg_p * om2_p, 4))
assert kf_p == TAB["hcl"]["kf"], (kf_p, m["kf"])                # 516.3, as in Table 1
period_fs = 1 / nu_p * 1e15
val.add("s153-ex-period", sig(period_fs, 2))            # fs
# the range of Section 0.1, read from the registry as 0.1's script reads it (numbers flag N3)
VIB = DATA["materials"]["femtochemistry"]["molecular_vibration_period_nobel1999"]["value"]
val.add("s153-vib-lo", str(VIB[0]))
val.add("s153-vib-hi", str(VIB[1]))
assert VIB[0] < period_fs < VIB[1]
hnu_p = add_sci("s153-ex-hnu", H * nu_p, 4)             # J
e0_p = add_sci("s153-ex-e0", hnu_p / 2, 4)              # J
add_sci("s153-h", H, 4)
e0m_p = val.add("s153-ex-e0m", sig(e0_p * NA / 1e3, 4))  # kJ mol-1, four figures as Table 1
assert e0m_p == TAB["hcl"]["e0"], (e0m_p, m["e0m"])
add_sci("s153-hbar", HBAR, 4)
add_sci("s153-NA", NA, 4)
den_p = add_sci("s153-ex-muom", mu_kg_p * om_p, 4)      # kg s-1
x2_p = add_sci("s153-ex-x2", float(sig(HBAR, 4)) / den_p, 4)   # m2
xtp_pm = float(val.add("s153-ex-xtp", sig(math.sqrt(x2_p) * 1e12, 3)))
assert sig(math.sqrt(x2_p) * 1e12, 3) == sig(m["xtp"] * 1e12, 3)
re_pm = float(val.add("s153-ex-re", sig(m["re"], 5)))   # 127.46 pm (registry 1.274552 angstrom)
val.add("s153-ex-frac", sig(100 * xtp_pm / re_pm, 2))   # percent
# The real well: anharmonic G(0) against the harmonic half wavenumber
g0 = m["wn"] / 2 - m["wxe"] / 4 + m["wye"] / 8
val.add("s153-ex-anh", sig(100 * (1 - g0 / (m["wn"] / 2)), 1))  # about 0.9 percent
assert 0.8 < 100 * (1 - g0 / (m["wn"] / 2)) < 1.0
# Your turn: CO
val.add("s153-yt-kf", TAB["co"]["kf"])                  # 1902 N m-1 (four figures, ungrouped, as Table 1)
val.add("s153-yt-ratio", sig(M["co"]["kf"] / M["hcl"]["kf"], 2))

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 (math skill) D35Cl predicted from H35Cl with the same force constant (editor, pedagogy flag
# P13: the H2/D2 ratios the old item asked for are printed in the text). Square-root scaling.
md_p = float(val.add("s153-p1-md", sig(nuclide("H-2"), 6)))            # 2.01410 u
mcl_p = float(sig(nuclide("Cl-35"), 6))                                 # 34.9689 u (s153-ex-mcl)
den_dcl = float(val.add("s153-p1-den", sig(md_p + mcl_p, 6)))           # 36.9830 u
mu_dcl_full = nuclide("H-2") * nuclide("Cl-35") / (nuclide("H-2") + nuclide("Cl-35"))
mu_dcl = float(val.add("s153-p1-mud", sig(md_p * mcl_p / den_dcl, 5)))  # 1.9044 u (five figures, so that the ratio below keeps four)
assert sig(mu_dcl_full, 5) == sig(md_p * mcl_p / den_dcl, 5)
mu_hcl_p = float(TAB["hcl"]["mu"])                                      # 0.9796 u, printed
q_p = float(val.add("s153-p1-q", sig(mu_hcl_p / mu_dcl, 4)))            # mu(HCl)/mu(DCl)
f_p = float(val.add("s153-p1-f", sig(math.sqrt(q_p), 4)))               # wavenumber factor
assert sig(math.sqrt(q_p), 4) == sig(math.sqrt(M["hcl"]["mu_u"] / mu_dcl_full), 4)
wn_dcl_p = val.add("s153-p1-wn", sig(f_p * M["hcl"]["wn"], 4))          # predicted, cm-1
assert wn_dcl_p == sig(M["hcl"]["wn"] * math.sqrt(M["hcl"]["mu_u"] / mu_dcl_full), 4)
val.add("s153-p1-inv", sig(1 / f_p, 4))                                 # nu(HCl)/nu(DCl)
assert sig(1 / f_p, 4) == sig(math.sqrt(mu_dcl_full / M["hcl"]["mu_u"]), 4)
val.add("s153-p1-muq", sig(mu_dcl / mu_hcl_p, 4))                      # mu(DCl)/mu(HCl), 1.944
assert sig(math.sqrt(float(sig(mu_dcl / mu_hcl_p, 4))), 4) == sig(1 / f_p, 4)
# how far each reduced mass lies below the mass of its hydrogen atom, percent
val.add("s153-p1-dpct", sig(100 * (1 - mu_dcl / md_p), 2))            # D35Cl, 5.4
assert sig(100 * (1 - mu_dcl_full / nuclide("H-2")), 2) == sig(100 * (1 - mu_dcl / md_p), 2)

# P2 N2: the classical amplitude of a bond with the energy k_B T at 298 K against the turning
# point of the quantum ground state, from Table 1's k_f, mu and nu (chapter editor, flag C19: the old
# item's zero-point energy per mole is printed in Table 1)
n2 = M["n2"]
# v2 (PC-031, D24): every step from the unrounded k_f, mu and omega, rounded once (v1 chained the
# printed four-figure factors: 3.585e-24 m2 and 5.167e-12 kg s-1); the answers are unchanged
a2_cl = add_sci("s153-p2-a2", 2 * kT_J / n2["kf"], 4)                  # m2
a_cl = float(val.add("s153-p2-acl", sig(math.sqrt(2 * kT_J / n2["kf"]) * 1e12, 3)))  # pm
mu_n2_kg = add_sci("s153-p2-mukg", n2["mu"], 4)                        # kg
om_n2 = add_sci("s153-p2-om", n2["omega"], 4)                          # s-1
muom_n2 = add_sci("s153-p2-muom", n2["mu"] * n2["omega"], 4)           # kg s-1
x2_n2 = add_sci("s153-p2-x2", HBAR / (n2["mu"] * n2["omega"]), 4)      # m2
xq = float(val.add("s153-p2-xq", sig(n2["xtp"] * 1e12, 3)))            # pm
assert sig(math.sqrt(a2_cl) * 1e12, 3) == sig(a_cl, 3) and sig(math.sqrt(x2_n2) * 1e12, 3) == sig(xq, 3)
val.add("s153-p2-q", sig(xq / a_cl, 2))                                # 2.4
assert sig(xq / a_cl, 2) == sig(math.sqrt(0.5 * n2["ratio"]), 2)

# P3 HF: force constant and ground-state turning point against r_e
hf = M["hf"]
val.add("s153-p3-wn", WN_TEXT["hf"])
val.add("s153-p3-mf", sig(nuclide("F-19"), 6))
# v2 (PC-031, D24): every step from the unrounded mu and omega, rounded once (v1 chained the
# printed factors: 7.797e14 s-1 and 8.515e-23 m2); the answer is unchanged
mu_hf_p = float(val.add("s153-p3-mu", sig(hf["mu_u"], 4)))
mu_hf_kg = add_sci("s153-p3-mukg", hf["mu"], 4)
nu_hf = add_sci("s153-p3-nu", hf["nu"], 4)
om_hf = add_sci("s153-p3-om", hf["omega"], 4)
kf_hf = val.add("s153-p3-kf", sig(hf["kf"], 3))
x2_hf = add_sci("s153-p3-x2", HBAR / (hf["mu"] * hf["omega"]), 4)
add_sci("s153-p3-muom", hf["mu"] * hf["omega"], 4)
xtp_hf = float(val.add("s153-p3-xtp", sig(hf["xtp"] * 1e12, 3)))
assert sig(math.sqrt(x2_hf) * 1e12, 3) == sig(xtp_hf, 3)
re_hf = float(val.add("s153-p3-re", sig(hf["re"], 4)))
val.add("s153-p3-frac", sig(100 * xtp_hf / re_hf, 2))
val.add("s153-p3-hcl", sig(M["hcl"]["xtp"] * 1e12, 3))

# P4 I2 and O2: the temperature at which k_B T equals one step h nu = h c nu~ (editor, pedagogy
# flag P13: the table already prints h nu/k_B T at 298 K). No Part V symbol is printed.
i2, o2 = M["i2"], M["o2"]
val.add("s153-p4-wn", WN_TEXT["i2"])
val.add("s153-p4-wno2", WN_TEXT["o2"])
# through nu = c nu~ and h nu, as the Worked example does, so that hc prints only as 1239.8 eV nm in
# the chapter (chapter editor, flags C10 and C21)
c_cm_p = float(sci(C * 100, 4)[0]) * 10 ** int(sci(C * 100, 4)[1])     # 2.998e10 cm s-1 (s153-ex-c)
h_p = float(sci(H, 4)[0]) * 10 ** int(sci(H, 4)[1])                    # 6.626e-34 J s (s153-h)
nu_i2 = add_sci("s153-p4-nu", c_cm_p * i2["wn"], 4)                    # s-1
nu_o2 = add_sci("s153-p4-nuo2", c_cm_p * o2["wn"], 4)                  # s-1
hnu_i2 = add_sci("s153-p4-hnu", h_p * nu_i2, 4)                        # J
hnu_o2 = add_sci("s153-p4-hnuo2", h_p * nu_o2, 4)                      # J
T_i2 = val.add("s153-p4-Ti2", sig(hnu_i2 / KB, 3))                     # K
T_o2 = add_sci("s153-p4-To2", hnu_o2 / KB, 3)                          # K (2.27e3)
assert T_i2 == sig(H * C * i2["wn"] * 100 / KB, 3)
assert sig(T_o2, 3) == sig(H * C * o2["wn"] * 100 / KB, 3)
val.add("s153-p4-ratio", sig(hnu_i2 / (KB * T_ROOM), 3))              # 1.04, as in the table
assert sig(hnu_i2 / (KB * T_ROOM), 3) == sig(i2["ratio"], 3)

# P5 CO: classical turning points in v = 0 and v = 1
co = M["co"]
x0_co = float(val.add("s153-p5-x0", sig(co["xtp"] * 1e12, 3)))
# v = 1 from the full-precision turning point (numbers flag N5: 3^(1/2) x 4.76 pm gave 8.24, while
# the printed x_tp^2 and the full value both give 8.25 pm)
x1_co = float(val.add("s153-p5-x1", sig(co["xtp"] * 1e12 * math.sqrt(3), 3)))
# v2 (PC-031, D24): mu, mu omega and x_tp^2 from the unrounded values, rounded once (v1 chained
# the printed factors: 1.138e-26 kg, 4.651e-12 kg s-1, 2.268e-23 m2); the answers are unchanged
mu_co_p = float(sig(co["mu_u"], 4))
add_sci("s153-p5-mukg", co["mu"], 4)
om_co = add_sci("s153-p5-om", co["omega"], 4)
add_sci("s153-p5-muom", co["mu"] * co["omega"], 4)
assert sig(math.sqrt(HBAR / (co["mu"] * co["omega"])) * 1e12, 3) == sig(x0_co, 3)
re_co = float(val.add("s153-p5-re", sig(co["re"], 4)))
val.add("s153-p5-f0", sig(100 * x0_co / re_co, 2))
val.add("s153-p5-f1", sig(100 * x1_co / re_co, 2))

# Extra printed inputs for the Your turn and the solutions
val.add("s153-yt-mo", sig(nuclide("O-16"), 6))                       # 15.9949 u
val.add("s153-p3-den", sig(nuclide("H-1") + nuclide("F-19"), 6))    # 20.0062 u
add_sci("s153-p3-om2", hf["omega"] ** 2, 4)
# (k_f and omega^2 of HF are not printed; v2 dropped the check of their printed product)
kb_m, kb_e = sci(KB, 7)                                              # exact 1.380649e-23 J K-1
val.add("s153-kB-m", kb_m)                                           # from the registry (flag N8)
val.add("s153-kB-e", kb_e)
assert abs(float(kb_m) * 10 ** int(kb_e) - KB) < 1e-35

# P0 (math skill) argon pair: k_f as the curvature of the Lennard-Jones well at its minimum
# (editor, pedagogy flag P14). sigma and eps/k_B from the registry entry that C0.4 uses.
LJ = {r["species"]: r for r in
      DATA["kinetics"]["collision_parameters"]["lennard_jones_svehla"]["value"]}["Ar"]
sig_pm = float(val.add("s153-ar-sig", sig(LJ["sigma"] * 100, 4)))     # 354.2 pm
ek = LJ["eps_over_k"]
val.add("s153-ar-ek", f"{ek}")                                         # 93.3 K
# v2 (PC-031, D24): every step from the unrounded values, rounded once (v1 divided the rounded
# omega: nu 6.70e11 Hz); the other printed values and the answers are unchanged
eps_full = ek * KB
eps_p = add_sci("s153-ar-eps", eps_full, 4)                            # J (one guard digit)
rmin_full = 2 ** (1 / 6) * LJ["sigma"] * 1e-10                          # m
rmin_p = float(val.add("s153-ar-rmin", sig(rmin_full * 1e12, 4)))      # pm
assert sig(2 ** (1 / 6) * sig_pm, 4) == sig(rmin_p, 4)
kf_ar_full = 72 * eps_full / rmin_full ** 2
kf_ar = float(val.add("s153-ar-kf", sig(kf_ar_full, 3)))               # N m-1
assert sig(72 * eps_p / (rmin_p * 1e-12) ** 2, 3) == sig(kf_ar, 3)
M_AR = DATA["species"]["Ar"]["molar_mass"]["value"]                    # g mol-1
val.add("s153-ar-M", f"{M_AR}")
m_ar_full = M_AR * 1e-3 / NA                                            # kg, one atom
mu_ar_full = m_ar_full / 2
add_sci("s153-ar-m", m_ar_full, 4)
add_sci("s153-ar-mu", mu_ar_full, 4)
om_ar_full = math.sqrt(kf_ar_full / mu_ar_full)
nu_ar_full = om_ar_full / (2 * math.pi)
om_ar_p = add_sci("s153-ar-om", om_ar_full, 4)                         # s-1, one guard digit (4.206e12)
nu_ar_p = add_sci("s153-ar-nu", nu_ar_full, 3)                         # Hz
assert sci(om_ar_p / (2 * math.pi), 3) == sci(nu_ar_full, 3)           # the printed step reproduces
e0_full = 0.5 * H * nu_ar_full
add_sci("s153-ar-e0", e0_full, 3)                                      # J
val.add("s153-ar-pct", sig(100 * e0_full / eps_full, 2))              # percent of the well depth
add_sci("s153-ar-soft", M["hcl"]["kf"] / kf_ar_full, 2)                # HCl's k_f over argon's
add_sci("s153-p5-x0sq", HBAR / (co["mu"] * co["omega"]), 4)          # v2: unrounded (PC-031)
val.add("s153-R", sig(R, 4))                                         # 8.314 J K-1 mol-1
assert sig(float(sig(R, 4)) * T_ROOM / 1e3, 4) == sig(R * T_ROOM / 1e3, 4)

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C2: mean potential energy in the ground state is half of E0; HCl per mole
val.add("s153-c2-v", sig(float(e0m_p) / 2, 4))          # kJ mol-1, half of the printed 17.89

# ---------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    # math text in Arial: STIX glyphs lack a Unicode map and fail PDF/UA-2
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

# Figure 1: the ladder ---------------------------------------------------------------------
VMAX = 4
assert dict(val.items)["s153-fig-vmax"] == str(VMAX)
SCALE = 0.42
YMAX = 4.4
EMAX = 6.2
yy = np.linspace(-YMAX, YMAX, 1201)
fig, ax = plt.subplots(figsize=(3.25, 3.1))
ax.plot(yy, yy ** 2 / 2, color=BLUE, lw=1.3, ls=(0, (5, 2)))
for v in range(VMAX + 1):
    ev = v + 0.5
    ytp = math.sqrt(2 * v + 1)
    ax.plot([-ytp, ytp], [ev, ev], color=SLATEB, lw=0.7)
    ax.plot(yy, ev + SCALE * psi(v, yy), color=GARNET, lw=1.3)
    ax.plot([-ytp, ytp], [ev, ev], "o", ms=2.6, color=BLUE, mec=BLUE)
    ax.text(YMAX + 0.15, ev, f"$v$ = {v}", ha="left", va="center", color=SLATE, clip_on=False)
ax.set_xlim(-YMAX, YMAX)
ax.set_ylim(0, EMAX)
ax.set_xlabel("Scaled displacement, $y$")
ax.set_ylabel("Energy, $E$/ħω")
ax.set_xticks([-4, -2, 0, 2, 4])
ax.set_yticks([0, 0.5, 1.5, 2.5, 3.5, 4.5])
ax.set_yticklabels(["0", "0.5", "1.5", "2.5", "3.5", "4.5"])
# the potential named in words beside the parabola
ax.text(0.0, 5.6, "potential energy", ha="center", va="center", color=BLUE)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch15_03_levels." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch15_03_levels.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["y", "V/ħω"] + [f"ψ{v} (normalized)" for v in range(VMAX + 1)])
    for y_ in np.arange(-4.0, 4.01, 0.25):
        wtr.writerow([f"{y_:.2f}", f"{y_ ** 2 / 2:.4f}"] +
                     [f"{float(psi(v, np.array(y_))):.4f}" for v in range(VMAX + 1)])

val.add("s153-fig1-alt", (
    "Energy-level diagram: five equally spaced levels in a parabolic well, each carrying a "
    "wavefunction that extends past the parabola."))
assert len(dict(val.items)["s153-fig1-alt"]) <= 150
_lv = ", ".join(f"{v + 0.5:.1f}" for v in range(VMAX)) + f", and {VMAX + 0.5:.1f}"
_tp = ", ".join("±" + sig(math.sqrt(2 * v + 1), 3) for v in range(VMAX)) + \
    ", and ±" + sig(math.sqrt(2 * VMAX + 1), 3)
val.add("s153-fig1-long", (
    f"The horizontal axis is the scaled displacement y from −{YMAX:.1f} to {YMAX:.1f}; the "
    f"vertical axis is the energy in units of ħω from 0 to 6.2. A dashed parabola, the potential "
    f"energy y²/2, rises from zero at the center. Horizontal lines at {_lv} mark the levels "
    f"v = 0 to {VMAX}; each ends at the parabola, at the classical turning points y = {_tp}, "
    f"marked by dots. On each level a solid curve shows the wavefunction of that level, drawn "
    f"with the level as its baseline. Each curve's height is drawn to an arbitrary scale, separate "
    f"from the energy axis. The v = 0 curve is a single bell; each higher curve crosses "
    f"its baseline once more, up to {VMAX} times for v = {VMAX}. Every curve continues a short "
    f"way outside the parabola before it dies away."))

# Figure 2: quantum against classical -------------------------------------------------------
def classical(y, ytp):
    out = np.full_like(y, np.nan)
    inside = np.abs(y) < ytp
    out[inside] = 1 / (np.pi * np.sqrt(ytp ** 2 - y[inside] ** 2))
    return out


fig, (axa, axb) = plt.subplots(2, 1, figsize=(3.25, 4.3))
fig.subplots_adjust(hspace=0.42)
# (a) v = 0
ya = np.linspace(-3, 3, 2401)
for side in (-1, 1):
    axa.axvspan(side * 1.0, side * 3.0, color=GOLD_TINT, lw=0)
axa.plot(ya, psi(0, ya) ** 2, color=GARNET, lw=1.4)
axa.plot(ya, classical(ya, 1.0), color=BLUE, lw=1.3, ls=(0, (5, 2)))
for side in (-1, 1):
    axa.axvline(side, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
axa.set_xlim(-3, 3)
axa.set_ylim(0, 1.25)
axa.set_xlabel("Scaled displacement, $y$")
axa.set_ylabel("Probability density")
axa.text(0.0, 0.62, "quantum,\n$v$ = 0", color=GARNET, ha="center", va="bottom")
axa.text(0.0, 0.25, "classical", color=BLUE, ha="center", va="top")
axa.text(-2.0, 1.02, "forbidden", color=SLATE, ha="center", va="center", fontsize=8)
axa.text(2.0, 1.02, "forbidden", color=SLATE, ha="center", va="center", fontsize=8)
axa.text(-2.9, 1.17, "(a)", ha="left", va="center", fontweight="bold")
# (b) v = 15
YTB = math.sqrt(2 * V_BIG + 1)
yb = np.linspace(-7.2, 7.2, 4801)
for side in (-1, 1):
    axb.axvspan(side * YTB, side * 7.2, color=GOLD_TINT, lw=0)
axb.plot(yb, psi(V_BIG, yb) ** 2, color=GARNET, lw=1.2)
axb.plot(yb, classical(yb, YTB), color=BLUE, lw=1.3, ls=(0, (5, 2)))
for side in (-1, 1):
    axb.axvline(side * YTB, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
axb.set_xlim(-7.2, 7.2)
axb.set_ylim(0, 0.48)
axb.set_yticks([0, 0.1, 0.2, 0.3, 0.4])
axb.set_xlabel("Scaled displacement, $y$")
axb.set_ylabel("Probability density")
axb.text(-6.95, 0.452, "(b)", ha="left", va="center", fontweight="bold")
axb.text(0.0, 0.17, f"quantum, $v$ = {V_BIG}", color=GARNET, ha="center", va="bottom")
axb.text(4.9, 0.33, "classical", color=BLUE, ha="right", va="center")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch15_03_classical." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch15_03_classical.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["y", "|ψ0|²", "classical, E = ħω/2", f"|ψ{V_BIG}|²",
                  f"classical, E = {V_BIG}.5ħω"])
    # step 0.1 in y, about seven rows per peak of |psi15|^2 (build flag B6); integer steps so
    # that the center row prints 0.0, not -0.0
    for i_ in range(-72, 73):
        y_ = i_ / 10
        ya_ = np.array([y_])
        c0 = classical(ya_, 1.0)[0]
        c15 = classical(ya_, YTB)[0]
        wtr.writerow([f"{y_:.1f}", f"{float(psi(0, ya_)[0] ** 2):.4f}",
                      "" if np.isnan(c0) else f"{c0:.4f}",
                      f"{float(psi(V_BIG, ya_)[0] ** 2):.4f}",
                      "" if np.isnan(c15) else f"{c15:.4f}"])

val.add("s153-fig2-alt", (
    "Two graphs of probability density: the ground state peaks at the center where a classical "
    "spring is rarest; at v = 15 the two agree on average."))
assert len(dict(val.items)["s153-fig2-alt"]) <= 150
val.add("s153-fig2-long", (
    f"Both panels plot probability density against the scaled displacement y. Panel (a), from "
    f"y = −3 to 3: the solid quantum ground-state density is a bell with its peak of "
    f"{sig(1 / math.sqrt(math.pi), 2)} at the center; the dashed classical density for the same "
    f"energy is lowest at the center, {sig(1 / math.pi, 2)}, and rises without limit toward the "
    f"turning points at y = ±1, marked by dotted lines. The shaded regions beyond them, where a "
    f"classical spring of that energy cannot go, hold {sig(100 * P0, 2)} percent of the quantum "
    f"probability. Panel (b), from y = −7.2 to 7.2, shows v = {V_BIG}: the solid quantum density "
    f"oscillates through {V_BIG + 1} peaks between the turning points at y = "
    f"±{sig(YTB, 3)}, smallest near the center and largest near the turning points, and the "
    f"dashed classical curve runs through the middle of the oscillations. Only "
    f"{sig(100 * P15, 1)} percent of the quantum probability lies beyond the turning points."))

for key, text in val.items:
    if key.startswith("s153-tex-"):
        continue
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()

for key, *_ in MOLS:
    mm = M[key]
    print("%-4s mu %.6f u  nu %.5e Hz  kf %.2f N/m  E0 %.3f kJ/mol  hnu/kT %.3f  xtp %.2f pm  re %.3f pm" %
          (key, mm["mu_u"], mm["nu"], mm["kf"], mm["e0m"], mm["ratio"], mm["xtp"] * 1e12, mm["re"]))
print("beyond: v0 %.4f v1 %.4f v15 %.4f" % (P0, P1, P15))
print("HCl period %.3f fs; G(0) %.2f cm-1 vs %.2f harmonic" % (1e15 / M['hcl']['nu'], g0, M['hcl']['wn'] / 2))
