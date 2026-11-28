"""Section 19.1 Potential-energy curves and the electron-pair bond: every number, both figures,
the table, the practice items, the challenges and their solutions.

Writes compute/out/ch19_01.tex (values for the text, table, boxes, alt text, long descriptions,
practice items and solutions) and figures/ch19_01_curve.{pdf,svg,csv},
figures/ch19_01_vb.{pdf,svg,csv}.

Registry values used (registry/data.json):
  constants h, c, e, N_A, k_B, m_e, m_p, m_u, a_0, E_h; nuclides.H-1 (reduced mass of 1H2);
  species.H2 and D2 diatomic_constants_X_huber_herzberg (omega_e, omega_e x_e, r_e);
  species.{H2,HF,N2}.zpe_irikura_cccbdb; species.{H,F,N,HF}.dHf_0_g_cccbdb (D_0 is never stored:
  D_0 = sum of dHf(0 K) of the atoms - dHf(0 K) of the molecule);
  species.{H,C}.dHf_298_g and {C2H6,C3H8,C2H4}.dHf_298_g (Section 3.2's bond enthalpies,
  recomputed here with 3.2's rounding to 0.1 kJ/mol, never read from its \\val keys);
  CCCBDB geometries of CH4, C2H6, C2H4, C2H2, NH3, H2O (stored in angstrom; x 100 for pm);
  history.heitler-london-1927 and born-oppenheimer-1927 (years asserted from the stored source).

Registry numbers check (work/ch19/flags_registry.json), handled here:
  N4: the reduced mass of 1H2 uses the nuclide mass nuclides.H-1 (k_f = 575.1 N/m), as 15.3 does.
  N6: the two history entries rest on Crossref metadata only, so the text attributes to the
      authors only names, year and what the titles say; the physics is stated as physics and every
      number of the 1927-type model is this script's own result.
  N1, N2 (O2+, N2+ ion states, 19.3), N3 (20.4 frequencies), N5 and N7 (19.4 dipoles and Pauling
  values), N8 (20.1), N9 (19.2), N10 (20.2, 20.4): no value of this section is affected.

The spin-paired product function ("1927 model"): two unscaled hydrogen 1s orbitals (exponent 1),
energy E = 2 E_H + 1/R + (Q +- A)/(1 +- S^2) in atomic units, with the closed-form overlap,
Coulomb and exchange integrals (the two-electron exchange integral with exponential integrals,
Sugiura's form). The one- and two-electron integrals S, J, K, J' and the hybrid integral (used for
the ionic structures) are checked against numerical quadrature in elliptic coordinates.

Rounding with the shared sig(); every printed result is computed from the rounded values printed
before it where the text shows the step.
"""
import csv
import math
import os
import sys

import numpy as np
from scipy import integrate, optimize, special

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"


def dec(x, d):
    """x rounded half-up to d decimal places, through the shared sig()."""
    if x == 0:
        return f"{0:.{d}f}"
    n = int(math.floor(math.log10(abs(x)))) + 1 + d
    if n < 1:
        return f"{0:.{d}f}"
    s = sig(x, n)
    if d > 0 and "." not in s:
        s += "." + "0" * d
    elif d > 0 and len(s.split(".")[1]) < d:
        s += "0" * (d - len(s.split(".")[1]))
    return s


def num(s):
    return float(s)


def um(x, d=1):
    """x with d decimals for alt text and long descriptions, with a true minus sign."""
    return dec(x, d).replace("-", "−")


val = Values("ch19_01")

h, c, e, NA, kB = const("h"), const("c"), const("e"), const("N_A"), const("k_B")
m_e, m_p, m_u, a0, Eh = const("m_e"), const("m_p"), const("m_u"), const("a_0"), const("E_h")
HCNA = h * c * NA * 100.0          # J/mol per cm-1
EV_KJ = e * NA / 1000.0            # kJ/mol per eV
EV_CM = h * c * 100.0 / e          # eV per cm-1
EH_EV = Eh / e                     # eV per hartree
T298 = DATA["standards"]["T_conventional"]["value"]

# ---------------------------------------------------------------------------------------
# History (years from the stored sources; N6: names, year and titles only)
# ---------------------------------------------------------------------------------------
hl = DATA["history"]["heitler-london-1927"]
bo = DATA["history"]["born-oppenheimer-1927"]
assert "(1927)" in hl["source"] and "(1927)" in bo["source"]
assert "homoopolare Bindung" in hl["statement"] and "Quantentheorie der Molekeln" in bo["statement"]
val.add("s191-year-hl", "1927")
val.add("s191-year-bo", "1927")

# ---------------------------------------------------------------------------------------
# Step 1: electrons follow the nuclei
# ---------------------------------------------------------------------------------------
ratio = m_p / m_e
val.add("s191-mp-me", sig(ratio, 4))                     # 1836

# ---------------------------------------------------------------------------------------
# Step 2: the curve of H2
# ---------------------------------------------------------------------------------------
H2c = species("H2", "diatomic_constants_X_huber_herzberg")
we, wexe, re_A = H2c["omega_e"], H2c["omega_e_x_e"], H2c["r_e"]
zpe_cm = species("H2", "zpe_irikura_cccbdb")
dHf0 = {x: species(x, "dHf_0_g_cccbdb") for x in ("H", "F", "N", "HF")}

D0_kJ = 2 * dHf0["H"]                                   # 432.08
D0_eV = D0_kJ / EV_KJ
zpe_kJ = zpe_cm * HCNA / 1000.0
zpe_eV = zpe_cm * EV_CM
De_kJ = D0_kJ + zpe_kJ
De_eV = D0_eV + zpe_eV
De_J = De_eV * e                                       # per molecule
Re_pm = re_A * 100.0

p_D0_kJ, p_D0_eV = dec(D0_kJ, 1), dec(D0_eV, 3)
p_zpe_cm, p_zpe_kJ, p_zpe_eV = dec(zpe_cm, 1), dec(zpe_kJ, 2), dec(zpe_eV, 3)
p_De_kJ = dec(num(p_D0_kJ) + num(p_zpe_kJ), 1)          # sum of the printed values
p_De_eV = dec(num(p_D0_eV) + num(p_zpe_eV), 3)
assert abs(num(p_De_kJ) - De_kJ) < 0.051 and abs(num(p_De_eV) - De_eV) < 0.0006
p_Re = dec(Re_pm, 2)
zpe_share = 100 * num(p_zpe_kJ) / num(p_De_kJ)
val.add("s191-D0-kJ", p_D0_kJ)
val.add("s191-D0-eV", p_D0_eV)
val.add("s191-zpe-cm", p_zpe_cm)
val.add("s191-zpe-kJ", p_zpe_kJ)
val.add("s191-zpe-eV", p_zpe_eV)
val.add("s191-De-kJ", p_De_kJ)
val.add("s191-De-eV", p_De_eV)
val.add("s191-Re-pm", p_Re)
val.add("s191-zpe-pct", sig(zpe_share, 2))
val.add("s191-dHf0-H", dec(dHf0["H"], 2))
# Section 15.3's harmonic estimate N_A E_0 = N_A h c nu~/2 (recomputed here, not read from its keys);
# the stored zero-point energy (all measured levels) lies a little below it
p_zpe_harm = dec(0.5 * we * HCNA / 1000.0, 2)          # 26.33, as 15.3 prints it
assert num(p_zpe_harm) > num(p_zpe_kJ)
val.add("s191-zpe-harm", p_zpe_harm)
val.add("s191-eV-kJ", dec(EV_KJ, 3))                    # 96.485
val.add("s191-hcNA", sig(HCNA, 5))                      # 11.963 J/mol per cm-1

# reduced mass of 1H2 from the nuclide mass (flag N4), force constant and Morse range parameter
mH1 = DATA["nuclides"]["H-1"]["relative_atomic_mass"]["value"]
mu = mH1 * m_u / 2
omega = 2 * math.pi * c * we * 100.0                    # rad/s
kf = mu * omega ** 2                                    # N/m
assert abs(kf - 575.1) < 0.05, kf
a_m = omega * math.sqrt(mu / (2 * De_J))                # 1/m
a_pm = a_m * 1e-12
assert abs(a_m * 1e-10 - 1.944) < 0.001, a_m
val.add("s191-kf", sig(kf, 4))                          # 575.1
val.add("s191-mu-u", sig(mH1 / 2, 6))


def morse_eV(R_pm):
    """V(R) relative to two separated atoms, in eV (curve of the Morse form)."""
    x = np.exp(-a_pm * (np.asarray(R_pm) - Re_pm))
    return De_eV * ((1 - x) ** 2 - 1)


def harm_eV(R_pm):
    d = (np.asarray(R_pm) - Re_pm) * 1e-12
    return -De_eV + 0.5 * kf * d ** 2 / e


# classical turning points of the zero-point level
y = math.sqrt(zpe_eV / De_eV)
R_in = Re_pm - math.log(1 + y) / a_pm
R_out = Re_pm - math.log(1 - y) / a_pm

# ---------------------------------------------------------------------------------------
# Section 3.2's bond dissociation enthalpy of H2 at 298.15 K, and the pi increment, recomputed
# with 3.2's own rounding (formation enthalpies rounded to 0.1 kJ/mol first)
# ---------------------------------------------------------------------------------------
def r1(x):
    return num(dec(x, 1))


F = {k: r1(species(k, "dHf_298_g")) for k in ("H", "C", "C2H6", "C3H8", "C2H4")}
b_HH = r1(2 * F["H"])
at_c2h6 = r1(2 * F["C"] + 6 * F["H"] - F["C2H6"])
at_c3h8 = r1(3 * F["C"] + 8 * F["H"] - F["C3H8"])
at_c2h4 = r1(2 * F["C"] + 4 * F["H"] - F["C2H4"])
inc = r1(at_c3h8 - at_c2h6)
b_CH = (at_c2h6 - inc) / 4
b_CC = inc - 2 * b_CH
b_CdC = at_c2h4 - 4 * b_CH
pi_inc = r1(r1(b_CdC) - r1(b_CC))
val.add("s191-b298-HH", dec(b_HH, 1))                   # 436.0, equal to 3.2's printed value
val.add("s191-pi-298", dec(pi_inc, 1))
val.add("s191-b298-CC", dec(r1(b_CC), 1))
assert pi_inc < r1(b_CC)
val.add("s191-T298", dec(T298, 2))
val.add("s191-Troom", sig(T298, 3))                     # room temperature, 298 K (D24)
diff_th = num(dec(b_HH, 1)) - num(p_D0_kJ)
val.add("s191-dH-th", dec(diff_th, 1))                  # 3.9 kJ/mol
NAkT = NA * kB * T298 / 1000.0
p_NAkT = dec(NAkT, 3)
val.add("s191-NAkT", p_NAkT)
val.add("s191-dH-th-kT", sig(num(dec(diff_th, 1)) / num(p_NAkT), 2))
val.add("s191-De-kT", sig(num(p_De_kJ) / num(p_NAkT), 3))

# ---------------------------------------------------------------------------------------
# Worked example: HF; Your turn: N2
# ---------------------------------------------------------------------------------------
zpe_HF = species("HF", "zpe_irikura_cccbdb")
zpe_N2 = species("N2", "zpe_irikura_cccbdb")
p_h, p_c, p_NA = sig(h * 1e34, 4), sig(c * 1e-8, 4), sig(NA * 1e-23, 4)
val.add("s191-h-m", p_h)
val.add("s191-c-m", p_c)
val.add("s191-NA-m", p_NA)
val.add("s191-h-e", "-34")
val.add("s191-c-e", "8")
val.add("s191-NA-e", "23")
assert abs(num(p_h) * 1e-34 / h - 1) < 1e-3 and abs(num(p_c) * 1e8 / c - 1) < 1e-3
assert abs(num(p_NA) * 1e23 / NA - 1) < 1e-3
val.add("s191-T0", "0")                                  # absolute zero, the temperature of D_0
hcNA_printed = num(p_h) * 1e-34 * num(p_c) * 1e8 * num(p_NA) * 1e23 * 100.0   # J/mol per cm-1


def de_from(d0_kJ, zpe):
    p0 = dec(d0_kJ, 1)
    pz = dec(zpe * hcNA_printed / 1000.0, 2)
    assert abs(num(pz) - zpe * HCNA / 1000.0) < 0.006
    pde = dec(num(p0) + num(pz), 1)
    assert abs(num(pde) - (d0_kJ + zpe * HCNA / 1000.0)) < 0.051
    pev = dec(num(pde) / num(dec(EV_KJ, 3)), 3)
    p0ev = dec(num(p0) / num(dec(EV_KJ, 3)), 3)
    share = sig(100 * num(pz) / num(pde), 2)
    return p0, pz, pde, pev, p0ev, share


D0_HF = dHf0["H"] + dHf0["F"] - dHf0["HF"]
hf = de_from(D0_HF, zpe_HF)
val.add("s191-ex-H", dec(dHf0["H"], 2))
val.add("s191-ex-F", dec(dHf0["F"], 2))
val.add("s191-ex-HF", dec(dHf0["HF"], 2))                # signed (negative)
val.add("s191-ex-D0", hf[0])
val.add("s191-ex-zpe-cm", dec(zpe_HF, 2))
zm = zpe_HF * 100.0                                       # m-1, exact conversion of the input
val.add("s191-ex-zpe-me", "5")
val.add("s191-ex-zpe-mm", dec(zm / 1e5, 5))
assert abs(num(dec(zm / 1e5, 5)) * 1e5 - zm) < 1e-6
val.add("s191-ex-zpe-kJ", hf[1])
val.add("s191-ex-De-kJ", hf[2])
val.add("s191-ex-De-eV", hf[3])
val.add("s191-ex-D0-eV", hf[4])
val.add("s191-ex-share", hf[5])

D0_N2 = 2 * dHf0["N"]
n2 = de_from(D0_N2, zpe_N2)
val.add("s191-yt-N", dec(dHf0["N"], 2))
val.add("s191-yt-zpe-cm", dec(zpe_N2, 3))
val.add("s191-yt-D0", n2[0])
val.add("s191-yt-zpe-kJ", n2[1])
val.add("s191-yt-De-kJ", n2[2])
val.add("s191-yt-De-eV", n2[3])
val.add("s191-yt-D0-eV", n2[4])
val.add("s191-yt-share", n2[5])
# shares of the zero-point energy: H2 > HF > N2
assert num(sig(zpe_share, 2)) > num(hf[5]) > num(n2[5])

# ---------------------------------------------------------------------------------------
# Step 3: the spin-paired product function of two 1s orbitals (atomic units, exponent 1)
# ---------------------------------------------------------------------------------------
GAMMA = 0.5772156649015329                               # Euler's constant


def integrals(R):
    S = math.exp(-R) * (1 + R + R * R / 3)
    Sp = math.exp(R) * (1 - R + R * R / 3)
    J = 1 / R - math.exp(-2 * R) * (1 + 1 / R)           # <A|1/r_B|A>
    K = math.exp(-R) * (1 + R)                           # <A|1/r_A|B>
    Jp = 1 / R - math.exp(-2 * R) * (1 / R + 11 / 8 + 3 * R / 4 + R * R / 6)   # (AA|BB)
    Kp = 0.2 * (-math.exp(-2 * R) * (-25 / 8 + 23 * R / 4 + 3 * R * R + R ** 3 / 3)
                + 6 / R * (S * S * (GAMMA + math.log(R)) + Sp * Sp * special.expi(-4 * R)
                           - 2 * S * Sp * special.expi(-2 * R)))                  # (AB|AB)
    return S, J, K, Jp, Kp


def E_pair(R, sign=+1):
    """Energy relative to two separated H atoms (hartree): singlet sign=+1, triplet sign=-1."""
    S, J, K, Jp, Kp = integrals(R)
    Q = -2 * J + Jp
    A = -2 * S * K + Kp
    return 1 / R + (Q + sign * A) / (1 + sign * S * S)


# numerical checks in elliptic coordinates: r_A = R(xi+eta)/2, r_B = R(xi-eta)/2
def ell(f, R):
    g = lambda eta, xi: f(R * (xi + eta) / 2, R * (xi - eta) / 2) * (xi * xi - eta * eta)
    v, _ = integrate.dblquad(g, 1, np.inf, -1, 1, epsabs=1e-11, epsrel=1e-10)
    return v * 2 * math.pi * (R / 2) ** 3


def VA(rA):                                              # potential of the 1s charge cloud
    return 1 / rA - np.exp(-2 * rA) * (1 + 1 / rA)


for Rt in (1.0, 1.6, 2.5):
    S, J, K, Jp, Kp = integrals(Rt)
    phiA = lambda rA, rB: np.exp(-rA) / math.sqrt(math.pi)
    phiB = lambda rA, rB: np.exp(-rB) / math.sqrt(math.pi)
    assert abs(ell(lambda a, b: phiA(a, b) * phiB(a, b), Rt) - S) < 1e-8
    assert abs(ell(lambda a, b: phiA(a, b) ** 2 / b, Rt) - J) < 1e-8
    assert abs(ell(lambda a, b: phiA(a, b) * phiB(a, b) / a, Rt) - K) < 1e-8
    assert abs(ell(lambda a, b: phiB(a, b) ** 2 * VA(a), Rt) - Jp) < 1e-8
# large-R limits of the exchange integral (it must vanish) and its value near the minimum
assert abs(integrals(12.0)[4]) < 1e-6


def L_hybrid(R):
    """(AA|AB): the overlap cloud A*B in the field of the charge cloud A^2 (numerical)."""
    return ell(lambda a, b: np.exp(-a - b) / math.pi * VA(a), R)


res = optimize.minimize_scalar(lambda R: E_pair(R), bounds=(1.2, 2.2), method="bounded",
                               options={"xatol": 1e-9})
R_vb = res.x
De_vb_Eh = -res.fun
De_vb_eV = De_vb_Eh * EH_EV
Re_vb_pm = R_vb * a0 * 1e12
assert 1.62 < R_vb < 1.66 and 3.10 < De_vb_eV < 3.17, (R_vb, De_vb_eV)
# triplet: repulsive at every separation
for Rt in np.linspace(0.6, 8.0, 200):
    assert E_pair(Rt, -1) > 0
# the single product phi_A(1) phi_B(2), without the swapped term: E = 1/R - 2J + J' (Coulomb part only)
def E_simple(R):
    S, J, K, Jp, Kp = integrals(R)
    return 1 / R - 2 * J + Jp


res_s = optimize.minimize_scalar(E_simple, bounds=(1.0, 3.5), method="bounded",
                                 options={"xatol": 1e-9})
De_simple_eV = -res_s.fun * EH_EV
assert 0.45 < De_simple_eV < 0.6, De_simple_eV            # quadrature-checked integrals
val.add("s191-simple-De", dec(De_simple_eV, 2))
val.add("s191-simple-Re", sig(res_s.x * a0 * 1e12, 2))
p_De_vb = dec(De_vb_eV, 2)
val.add("s191-simple-pct", sig(100 * num(dec(De_simple_eV, 2)) / num(p_De_vb), 2))
val.add("s191-vb-De", p_De_vb)
val.add("s191-vb-Re-a0", dec(R_vb, 2))
val.add("s191-vb-Re", sig(Re_vb_pm, 3))
val.add("s191-vb-pct", sig(100 * num(p_De_vb) / num(p_De_eV), 2))
val.add("s191-vb-dRe", sig(Re_vb_pm - num(p_Re), 2))
# one-electron density midway between the nuclei at the paired-spin minimum, relative to two free
# atoms added together: (1 + S)/(1 + S^2) for the sum, (1 - S)/(1 - S^2) = 1/(1 + S) for the difference
S_vb = integrals(R_vb)[0]
mid_pair = 100 * (1 + S_vb) / (1 + S_vb ** 2)
mid_par = 100 / (1 + S_vb)
assert mid_pair > 100 > mid_par > 0
val.add("s191-mid-pair", dec(mid_pair, 0))
val.add("s191-mid-par", dec(mid_par, 0))


# covalent plus ionic structures: 2 x 2 variation with the best weight at each R
def E_cov_ion(R, full=False):
    S, J, K, Jp, Kp = integrals(R)
    L = L_hybrid(R)
    EH = -0.5
    hAA, hAB = EH - J, EH * S - K
    Hcc = 2 * (2 * hAA + Jp + 1 / R) + 2 * (2 * S * hAB + Kp + S * S / R)
    Hii = 2 * (2 * hAA + 5 / 8 + 1 / R) + 2 * (2 * S * hAB + Kp + S * S / R)
    Hci = 4 * (S * hAA + hAB + L + S / R)
    Scc = Sii = 2 * (1 + S * S)
    Sci = 4 * S
    Hm = np.array([[Hcc, Hci], [Hci, Hii]])
    Sm = np.array([[Scc, Sci], [Sci, Sii]])
    from scipy.linalg import eigh
    w, v = eigh(Hm, Sm)
    E = w[0] - 2 * EH
    if full:
        return E, v[:, 0]
    return E


# check: the covalent function alone reproduces E_pair
S_, J_, K_, Jp_, Kp_ = integrals(1.6)
Hcc_ = 2 * (2 * (-0.5 - J_) + Jp_ + 1 / 1.6) + 2 * (2 * S_ * (-0.5 * S_ - K_) + Kp_ + S_ * S_ / 1.6)
assert abs(Hcc_ / (2 * (1 + S_ * S_)) + 1.0 - E_pair(1.6)) < 1e-12
res2 = optimize.minimize_scalar(E_cov_ion, bounds=(1.3, 2.1), method="bounded",
                                options={"xatol": 1e-6})
E_ci, vec = E_cov_ion(res2.x, full=True)
De_ci_eV = -E_ci * EH_EV
assert De_ci_eV > De_vb_eV
weight = abs(vec[1] / vec[0])
val.add("s191-ion-De", dec(De_ci_eV, 2))
val.add("s191-ion-w", sig(weight, 2))
assert num(dec(De_ci_eV, 2)) > num(p_De_vb)

# ---------------------------------------------------------------------------------------
# Step 4 and 5: lengths and angles (CCCBDB, angstrom -> pm)
# ---------------------------------------------------------------------------------------
def pm(sp, prop):
    return dec(species(sp, prop) * 100.0, 1)


L = {
    "CC1": pm("C2H6", "bond_length_CC_cccbdb"), "CC2": pm("C2H4", "bond_length_CC_cccbdb"),
    "CC3": pm("C2H2", "bond_length_CC_cccbdb"),
    "CH-ch4": pm("CH4", "bond_length_CH_cccbdb"), "CH-c2h6": pm("C2H6", "bond_length_CH_cccbdb"),
    "CH-c2h4": pm("C2H4", "bond_length_CH_cccbdb"), "CH-c2h2": pm("C2H2", "bond_length_CH_cccbdb"),
    "NH": pm("NH3", "bond_length_NH_cccbdb"), "OH": pm("H2O", "bond_length_OH_cccbdb"),
}
for k, v in L.items():
    val.add(f"s191-len-{k}", v)
assert num(L["CH-c2h2"]) < num(L["CH-c2h4"]) < num(L["CH-ch4"])
assert num(L["CC3"]) < num(L["CC2"]) < num(L["CC1"])
val.add("s191-dCC12", dec(num(L["CC1"]) - num(L["CC2"]), 1))
val.add("s191-dCC23", dec(num(L["CC2"]) - num(L["CC3"]), 1))

ang = {
    "ch4": species("CH4", "bond_angle_HCH_cccbdb"), "hch": species("C2H4", "bond_angle_HCH_cccbdb"),
    "hcc": species("C2H4", "bond_angle_HCC_cccbdb"), "nh3": species("NH3", "bond_angle_HNH_cccbdb"),
    "h2o": species("H2O", "bond_angle_HOH_cccbdb"),
}
tet = math.degrees(math.acos(-1 / 3))
for k, v in ang.items():
    val.add(f"s191-ang-{k}", dec(v, 1))
val.add("s191-ang-ch4-2", dec(ang["ch4"], 2))
val.add("s191-ang-nh3-2", dec(ang["nh3"], 2))           # prose, as 20.1 prints them
val.add("s191-ang-h2o-2", dec(ang["h2o"], 2))
val.add("s191-tet", dec(tet, 1))
val.add("s191-tet-2", dec(tet, 2))
val.add("s191-tri", dec(360.0 / 3, 1))
val.add("s191-lin", dec(180.0, 1))
val.add("s191-tri0", sig(360.0 / 3, 3))
val.add("s191-lin0", sig(180.0, 3))
val.add("s191-c2h4-sum", dec(ang["hch"] + 2 * ang["hcc"], 1))
assert abs(ang["hch"] + 2 * ang["hcc"] - 360.0) < 0.05
assert abs(ang["ch4"] - tet) < 0.001
assert ang["h2o"] < ang["nh3"] < tet
# s character of the ideal hybrids, percent
val.add("s191-s-sp3", sig(100 / 4, 2))
val.add("s191-s-sp2", sig(100 / 3, 2))
val.add("s191-s-sp", sig(100 / 2, 2))

# ---------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------
# P: photon that carries D_0 of N2 (Eq. 0.1, E_m = N_A h c / lambda)
NAhc = NA * h * c                                       # J m / mol
p_NAhc = sig(NAhc, 4)                                   # 0.1196 J m mol-1
lam = num(p_NAhc) / (num(n2[0]) * 1000.0)
val.add("s191-p1-D0", n2[0])
val.add("s191-p1-NAhc", p_NAhc)
val.add("s191-p1-lam", sig(lam * 1e9, 4))
val.add("s191-p1-lam-m", sig(lam * 1e7, 4))
val.add("s191-p1-lam-e", "-7")
val.add("s191-p1-e3", "3")
val.add("s191-p1-eV", n2[4])

# P: D_0 at 0 K against the bond enthalpy at 298.15 K, in units of N_A k_B T (values above)

# P (Math skill): curvature from three points of the Morse curve, spacing 2 pm
hstep = 2.0
pts = [Re_pm - hstep, Re_pm, Re_pm + hstep]
Vmeas = [(morse_eV(R) + De_eV) * 1000.0 for R in pts]   # meV above the bottom
p_V = [dec(v, 3) for v in Vmeas]                         # 7.xxx, 0.000, 6.xxx meV
assert p_V[1] == "0.000"
curv = (num(p_V[0]) - 2 * num(p_V[1]) + num(p_V[2])) / hstep ** 2          # meV / pm^2
p_eJ = sig(e * 1e19, 4)                                  # 1 eV = 1.602e-19 J
val.add("s191-eJ-m", p_eJ)
val.add("s191-eJ-e", "-19")
val.add("s191-meVJ-e", "-22")
val.add("s191-pm2-e", "-24")
kf_fd = num(sig(curv, 4)) * num(p_eJ) * 1e-22 / 1e-24                     # N/m, printed inputs
val.add("s191-p3-h", sig(hstep, 1))
val.add("s191-p3-R1", dec(pts[0], 2))
val.add("s191-p3-R2", dec(pts[1], 2))
val.add("s191-p3-R3", dec(pts[2], 2))
val.add("s191-p3-V1", p_V[0])
val.add("s191-p3-V2", p_V[1])
val.add("s191-p3-V3", p_V[2])
val.add("s191-p3-sum", dec(num(p_V[0]) + num(p_V[2]), 3))
val.add("s191-p3-curv", sig(curv, 4))
val.add("s191-p3-kf", sig(kf_fd, 3))
assert abs(kf_fd - kf) / kf < 0.01

# P (Math skill): tetrahedral angle from the dot product (values above: s191-tet-2)

# P: shares of the zero-point energy (values above)

# Challenge: D2 on the curve of H2. (a) Section 15.3's harmonic zero-point energies (recomputed here,
# N_A h c nu~/2 to 0.01 kJ/mol) and their difference; (b) the estimate E_0/hc = we/2 - wexe/4
D2c = species("D2", "diatomic_constants_X_huber_herzberg")
p_e0D_harm = dec(0.5 * D2c["omega_e"] * HCNA / 1000.0, 2)                # 18.63, as 15.3
p_dzpe_harm = dec(num(p_zpe_harm) - num(p_e0D_harm), 2)                  # 7.70, as 15.3
val.add("s191-c1-e0D-harm", p_e0D_harm)
val.add("s191-c1-dzpe-harm", p_dzpe_harm)
p_D0D2_harm = dec(num(p_D0_kJ) + num(p_dzpe_harm), 1)
val.add("s191-c1-D0D2-harm", p_D0D2_harm)
g0_H2 = we / 2 - wexe / 4
g0_D2 = D2c["omega_e"] / 2 - D2c["omega_e_x_e"] / 4
p_g0H = dec(g0_H2, 1)
p_g0D = dec(g0_D2, 1)
dg0 = num(p_g0H) - num(p_g0D)
val.add("s191-c1-weH", dec(we, 3))
val.add("s191-c1-wexeH", dec(wexe, 3))
val.add("s191-c1-weD", dec(D2c["omega_e"], 2))          # 3115.50, as the source and 15.3 print it
val.add("s191-c1-wexeD", dec(D2c["omega_e_x_e"], 2))
val.add("s191-c1-g0H", p_g0H)
val.add("s191-c1-g0D", p_g0D)
val.add("s191-c1-dg0", dec(dg0, 1))
p_dg0_kJ = dec(dg0 * num(sig(HCNA, 5)) / 1000.0, 2)     # with the printed 11.963 J/mol per cm-1
val.add("s191-c1-dg0-kJ", p_dg0_kJ)
p_D0D2 = dec(num(p_D0_kJ) + num(p_dg0_kJ), 1)
val.add("s191-c1-D0D2", p_D0D2)
val.add("s191-c1-irikura-gap", dec(zpe_cm - g0_H2, 0))
val.add("s191-c1-ddiff", dec(num(p_dzpe_harm) - num(p_dg0_kJ), 2))     # harmonic minus (b)
assert num(p_dg0_kJ) < num(p_dzpe_harm)

# Challenge: three points of the computed spin-paired curve near its minimum, spacing 5 pm
hv = 5.0
Rv = [round(Re_vb_pm) - hv, round(Re_vb_pm), round(Re_vb_pm) + hv]       # pm
Ev = [E_pair(R / (a0 * 1e12)) * EH_EV for R in Rv]
p_Ev = [dec(x, 4) for x in Ev]
d2 = (num(p_Ev[0]) - 2 * num(p_Ev[1]) + num(p_Ev[2])) / hv ** 2           # eV/pm^2
# PC-031, D24: the curvature is converted before it is rounded (full e), and shown with a guard
# digit, so the printed 0.002684 x 1.602 reproduces the printed force constant
kf_vb = d2 * e / 1e-24                                                   # N/m
assert sig(kf_vb, 3) == sig(num(sig(d2, 4)) * num(p_eJ) * 1e-19 / 1e-24, 3)
Rmin_fit = Rv[1] - hv * (num(p_Ev[2]) - num(p_Ev[0])) / (2 * (num(p_Ev[0]) - 2 * num(p_Ev[1])
                                                             + num(p_Ev[2])))
for i, (R, E) in enumerate(zip(Rv, p_Ev), 1):
    val.add(f"s191-c2-R{i}", sig(R, 2))
    val.add(f"s191-c2-E{i}", E.lstrip("-"))
assert all(x < 0 for x in Ev)
val.add("s191-c2-h", sig(hv, 1))
val.add("s191-c2-num", dec(num(p_Ev[0]) - 2 * num(p_Ev[1]) + num(p_Ev[2]), 4))
val.add("s191-c2-d2", sig(d2, 4))                       # one guard digit (PC-031)
val.add("s191-c2-kf", sig(kf_vb, 3))
val.add("s191-c2-Rmin", sig(Rmin_fit, 3))
val.add("s191-c2-diff31", dec(num(p_Ev[2]) - num(p_Ev[0]), 4))
val.add("s191-c2-kf-pct", sig(100 * (1 - kf_vb / num(sig(kf, 4))), 2))   # percent lower
assert abs(Rmin_fit - Re_vb_pm) < 0.5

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

# Figure 1: the well of H2
X1 = (30, 300)
Y1 = (-6.0, 2.0)
Rg = np.linspace(X1[0], X1[1], 541)
V = morse_eV(Rg)
fig, ax = plt.subplots(figsize=(3.25, 2.7))
ax.axhline(0.0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.text(X1[1] - 4, 0.12, "two separated H atoms", ha="right", va="bottom", fontsize=7.5,
        color=SLATEB)
m = V < Y1[1] + 0.5
ax.plot(Rg[m], V[m], color=GARNET, lw=1.5)
Rh = np.linspace(Re_pm - 27, Re_pm + 28, 111)
ax.plot(Rh, harm_eV(Rh), color=BLUE, lw=0.9, ls=(0, (5, 2)))
# label inside the well, above the parabola, clear of the curve and of the parabola's ends
ax.text(Re_pm + 14, -2.35, "parabola, $k_\\mathrm{f}$", color=BLUE, fontsize=7.5, ha="center",
        va="center")
# zero-point level between the turning points, and guides out to the arrows
xa_De, xa_D0 = 200.0, 228.0
ax.plot([R_in, R_out], [-De_eV + zpe_eV] * 2, color=NAVY, lw=1.2)
ax.plot([R_out, xa_D0 + 6], [-De_eV + zpe_eV] * 2, color=SLATEB, lw=0.6, ls=(0, (1, 1.6)))
ax.plot([Re_pm, xa_De + 6], [-De_eV] * 2, color=SLATEB, lw=0.6, ls=(0, (1, 1.6)))
ax.text(xa_D0 + 9, -De_eV + zpe_eV, "zero-point\nlevel", color=NAVY, fontsize=7.5,
        ha="left", va="center")
arrow = dict(arrowstyle="<->", color=SLATE, lw=0.8, shrinkA=0, shrinkB=0)
ax.annotate("", xy=(xa_De, 0), xytext=(xa_De, -De_eV), arrowprops=arrow)
ax.annotate("", xy=(xa_D0, 0), xytext=(xa_D0, -De_eV + zpe_eV), arrowprops=arrow)
ax.text(xa_De - 3, -2.9, "$D_\\mathrm{e}$", ha="right", va="center", fontsize=8.5)
ax.text(xa_D0 + 3, -2.9, "$D_0$", ha="left", va="center", fontsize=8.5)
ax.plot([Re_pm, Re_pm], [Y1[0], -De_eV], color=SLATEB, lw=0.6, ls=(0, (1, 1.6)))
ax.text(Re_pm + 3, Y1[0] + 0.15, "$R_\\mathrm{e}$", ha="left", va="bottom", fontsize=8.5)
ax.set_xlim(*X1)
ax.set_ylim(*Y1)
ax.set_xlabel("Internuclear distance, $R$/pm")
ax.set_ylabel("Potential energy, $V$/eV")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch19_01_curve." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch19_01_curve.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Internuclear distance R/pm", "Potential energy V/eV (Morse form)",
                "Harmonic parabola V/eV"])
    for R in range(40, 301, 10):
        hv_ = harm_eV(R) if Rh[0] <= R <= Rh[-1] else None     # only where the parabola is drawn
        w.writerow([R, f"{morse_eV(R):.3f}", "" if hv_ is None else f"{hv_:.3f}"])
R_zero = Re_pm - math.log(2) / a_pm                      # V = 0 on the repulsive wall
assert abs(float(morse_eV(R_zero))) < 1e-9
V_150 = float(morse_eV(150.0))
V_300 = float(morse_eV(300.0))
val.add("s191-fig1-alt", (
    "Graph of hydrogen's potential energy against internuclear distance: the dissociation energy from the "
    "zero-point level is smaller than the well depth."))
val.add("s191-fig1-long", (
    f"The horizontal axis shows the internuclear distance R from {X1[0]} to {X1[1]} pm, the "
    f"vertical axis the potential energy V from {um(Y1[0])} to {Y1[1]} eV. A dotted line at zero "
    f"marks two separated hydrogen atoms. The solid curve falls steeply from above the top of the "
    f"graph, crosses zero at {dec(R_zero, 0)} pm, and reaches its minimum of −{p_De_eV} eV at the equilibrium bond length, {p_Re} pm, marked by a dotted "
    f"vertical line, then rises to {um(V_150, 2)} eV at 150 pm and approaches zero, reaching "
    f"{um(V_300, 3)} eV at 300 pm. A dashed parabola with the force constant {sig(kf, 4)} N/m follows "
    f"the curve near the minimum and rises above it on the long-distance side. A short horizontal "
    f"line {p_zpe_eV} eV above the minimum, between {dec(R_in, 0)} and {dec(R_out, 0)} pm, is the "
    f"zero-point level. Two double-headed arrows at the right compare the well depth, "
    f"{p_De_eV} eV from the minimum to zero, with the dissociation energy, {p_D0_eV} eV from the "
    f"zero-point level "
    "to zero."))

# Figure 2: the spin-paired product function against the measured curve
X2 = (40, 300)
Y2 = (-5.2, 3.0)
Rg2 = np.linspace(X2[0], X2[1], 261)
Rb = Rg2 / (a0 * 1e12)
Es = np.array([E_pair(r) for r in Rb]) * EH_EV
Et = np.array([E_pair(r, -1) for r in Rb]) * EH_EV
Vm = morse_eV(Rg2)
assert np.all(Es > Vm)                                   # above the measured curve (variation)
fig, ax = plt.subplots(figsize=(3.25, 2.6))
ax.axhline(0.0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
for yv, col, ls in ((Vm, GARNET, "-"), (Es, BLUE, (0, (5, 2))), (Et, DGOLD, (0, (6, 2, 1.5, 2)))):
    mm = yv < Y2[1] + 0.3
    ax.plot(Rg2[mm], yv[mm], color=col, lw=1.4, ls=ls)
ax.text(104, -4.75, "from measured constants", color=GARNET, fontsize=8, ha="left", va="center")
ax.text(98, -1.45, "paired\nspins", color=BLUE, fontsize=8, ha="left", va="center")
ax.text(158, 1.75, "parallel spins", color=DGOLD, fontsize=8, ha="left", va="center")
ax.set_xlim(*X2)
ax.set_ylim(*Y2)
ax.set_xlabel("Internuclear distance, $R$/pm")
ax.set_ylabel("Energy, $E$/eV")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch19_01_vb." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch19_01_vb.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Internuclear distance R/pm", "From measured constants (Morse form) E/eV",
                "Paired spins, symmetric sum of two products E/eV", "Parallel spins E/eV"])
    for R in range(50, 301, 10):
        rb = R / (a0 * 1e12)
        w.writerow([R, f"{morse_eV(R):.3f}", f"{E_pair(rb) * EH_EV:.3f}",
                    f"{E_pair(rb, -1) * EH_EV:.3f}"])
# where the parallel-spin curve enters the plot (top of the axis) and its value at 150 pm
R_enter_pm = optimize.brentq(lambda R: E_pair(R / (a0 * 1e12), -1) * EH_EV - Y2[1], X2[0], 200.0)
Et_150 = E_pair(150 / (a0 * 1e12), -1) * EH_EV
assert X2[0] < R_enter_pm < 150 and 0 < Et_150 < Y2[1]
val.add("s191-fig2-alt", (
    "Graph of energy against internuclear distance for H2: paired spins give a well shallower "
    "than the one from measured constants; parallel spins repel."))
val.add("s191-fig2-long", (
    f"The horizontal axis shows the internuclear distance R from {X2[0]} to {X2[1]} pm, the "
    f"vertical axis the energy from {um(Y2[0])} to {Y2[1]} eV relative to two separated hydrogen "
    f"atoms, marked by a dotted line at zero. The solid curve is the well computed from measured "
    f"constants, of the Morse form, with its minimum of −{p_De_eV} eV at {p_Re} pm. The dashed "
    f"curve, computed from the spin-paired sum of two products of hydrogen 1s orbitals, lies above "
    f"it everywhere and has a shallower minimum of −{p_De_vb} eV at {sig(Re_vb_pm, 3)} pm. The "
    f"dash-dot curve for parallel spins has no minimum; it enters the graph at the top near "
    f"{dec(R_enter_pm, 0)} pm and falls steadily, through {dec(Et_150, 2)} eV at 150 pm, toward "
    f"zero at long distances."))

val.write()

print("D0 H2", p_D0_kJ, p_D0_eV, "ZPE", p_zpe_kJ, p_zpe_eV, "De", p_De_kJ, p_De_eV, "share",
      sig(zpe_share, 2), "kf", kf, "a/A-1", a_m * 1e-10)
print("b298 HH", b_HH, "diff", diff_th, "pi", pi_inc, "NAkT", p_NAkT)
print("HF", hf, "N2", n2)
print("VB", R_vb, Re_vb_pm, De_vb_eV, "ionic", res2.x, De_ci_eV, weight)
print("P3", p_V, curv, kf_fd, "lam", lam * 1e9)
print("C1", p_g0H, p_g0D, dg0, p_dg0_kJ, p_D0D2)
print("C2", Rv, p_Ev, d2, kf_vb, Rmin_fit)
print("turning", R_in, R_out)
