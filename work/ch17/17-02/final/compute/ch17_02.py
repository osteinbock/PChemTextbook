"""Section 17.2 Shapes and sizes of orbitals: every number, the three figures and their data.

Writes compute/out/ch17_02.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch17_02_{rdf1s,rdf,shapes}.{pdf,svg}
with ch17_02_rdf1s.csv and ch17_02_rdf.csv (the shapes figure has no CSV: its long description
says how it was computed).

Registry inputs: constants.a_0, R_inf, h, c, e, k_B, m_e, m_p (CODATA 2022);
materials.rydberg_atoms.interstellar_carbon_stepkin (n 994-1009, Delta n = 4, near 26 MHz),
materials.rydberg_atoms.laboratory_strontium_ye (n 300-500),
materials.escherichia_coli.cell_length_bionumbers (1.94-2.72 micrometer, order of magnitude),
materials.visible_light.wavelength_range_nasa (380-700 nm, for one size comparison).

Sizes are those of the hydrogen-like functions with an infinitely heavy nucleus (lengths in
units of a_0/Z); the reduced mass of hydrogen stretches them by m_e/m_p, which the text states
once (0.054%, as Section 17.1 prints it). Binding energies of Rydberg atoms use h c R_inf / n^2
(heavy core). The observed 26 MHz band and Delta n = 4 are read from the conditions field of the
Stepkin entry (editor, 2026-11-15).

Numbers check of the registry (work/ch17/flags_registry.json, 12 findings): N1 (sign of the
spin moment), N2 and N5 (hydrogen shell rows and isotope shift), N3 (Li source), N4 (A values),
N6 (He, Hg conditions), N7-N10 (Stern-Gerlach history), N11-N12 (atomic_data layout, radii):
none concerns a value this script reads, so no handling is needed here.
"""
import csv
import math
import os
import re
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig  # noqa: E402

A0 = const("a_0")              # m
RINF = const("R_inf")          # m-1
H, C, E = const("h"), const("c"), const("e")
KB = const("k_B")
ME, MP = const("m_e"), const("m_p")
RYD_EV = H * C * RINF / E      # h c R_inf in eV (13.6057 eV)

MAT = DATA["materials"]
N_C = MAT["rydberg_atoms"]["interstellar_carbon_stepkin"]["value"]     # [994, 1009]
# the observed band and the jump Delta n, read from the entry's conditions field (editor, N6)
_COND_C = MAT["rydberg_atoms"]["interstellar_carbon_stepkin"]["conditions"]
BAND_C = int(re.search(r"near (\d+) MHz", _COND_C).group(1))         # 26 MHz
DN_C = int(re.search(r"Delta n = (\d+)", _COND_C).group(1))          # 4
N_SR = MAT["rydberg_atoms"]["laboratory_strontium_ye"]["value"]        # [300, 500]
L_ECOLI = MAT["escherichia_coli"]["cell_length_bionumbers"]["value"]   # [1.94, 2.72] um

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch17_02")


def sci(x, n=3):
    """(mantissa, exponent) strings of x in scientific notation, mantissa rounded with sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    if "." not in m and n > 1:
        m = f"{float(m):.{n - 1}f}"
    return m, str(e)


def add_sci(key, x, n=3):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


# ---------------------------------------------------------------------------------------------
# Hydrogen-like radial functions (Z = 1, lengths in a_0, R in a_0^(-3/2)); rho = Z r / a_0
# ---------------------------------------------------------------------------------------------
def R(n, l, r):
    r = np.asarray(r, dtype=float)
    if (n, l) == (1, 0):
        return 2 * np.exp(-r)
    if (n, l) == (2, 0):
        return (2 - r) * np.exp(-r / 2) / (2 * math.sqrt(2))
    if (n, l) == (2, 1):
        return r * np.exp(-r / 2) / (2 * math.sqrt(6))
    if (n, l) == (3, 0):
        return 2 * (27 - 18 * r + 2 * r ** 2) * np.exp(-r / 3) / (81 * math.sqrt(3))
    if (n, l) == (3, 1):
        return 4 * (6 - r) * r * np.exp(-r / 3) / (81 * math.sqrt(6))
    if (n, l) == (3, 2):
        return 4 * r ** 2 * np.exp(-r / 3) / (81 * math.sqrt(30))
    raise ValueError((n, l))


def P(n, l, r):
    """Radial distribution function r^2 R^2 (units 1/a_0, Z = 1)."""
    return np.asarray(r, dtype=float) ** 2 * R(n, l, r) ** 2


ORBS = [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (3, 2)]
LET = "spd"
rr = np.linspace(0, 200, 400001)
dr = rr[1] - rr[0]
for n, l in ORBS:
    norm = np.trapezoid(P(n, l, rr), dx=dr)
    assert abs(norm - 1) < 1e-9, (n, l, norm)                  # normalized (the text says so)
    mean = np.trapezoid(rr * P(n, l, rr), dx=dr)
    assert abs(mean - 0.5 * (3 * n * n - l * (l + 1))) < 1e-7   # Eq. eq-ch17-orb-mean
    # radial nodes: n - l - 1 sign changes of R for r > 0
    sgn = np.sign(R(n, l, rr[(rr > 0) & (rr < 60)]))
    sgn = sgn[sgn != 0]                                         # grid points that hit a node
    assert int(np.sum(sgn[1:] != sgn[:-1])) == n - l - 1
# the l = n - 1 functions peak at n^2 a_0
for n in (1, 2, 3):
    rg = np.linspace(0.01, 30, 300000)
    assert abs(rg[np.argmax(P(n, n - 1, rg))] - n * n) < 1e-3

a0_pm = A0 * 1e12
A0PM = float(sig(a0_pm, 3))        # 52.9, the printed value used in printed steps
val.add("s172-a0-pm", sig(a0_pm, 3))
val.add("s172-a0-pm4", sig(a0_pm, 4))                              # 52.92, where more figures help

# ---------------------------------------------------------------------------------------------
# Lead and first subsection: 1s
# ---------------------------------------------------------------------------------------------
val.add("s172-ea0", sig(math.exp(-2), 3))                          # density at a_0 / at nucleus
P1s_peak = 4 * math.exp(-2)
val.add("s172-p1s-peak", sig(P1s_peak, 3))                         # P(a_0) a_0
# reduced mass: hydrogen sizes scale as a_0 (1 + m_e/m_p); two figures, as Section 17.1 prints it
val.add("s172-mu-pct", sig(100 * ME / MP, 2))                     # 0.054
assert sig(100 * ME / MP, 2) == sig(100 * ME / (ME + MP), 2)       # 17.1's m_e/(m_e + m_p) form
# He+ most probable radius a_0/2
val.add("s172-he-rmp-pm", sig(A0PM / 2, 3))

# Quick example: probability in a shell 1 pm thick at r = a_0 (one calculation, P(a_0) dr)
delta_pm = 1.0
val.add("s172-qe-d", "1")
x = delta_pm / A0PM
qe_shell_approx = float(sig(P1s_peak, 3)) * float(sig(x, 3))        # printed factors
val.add("s172-qe-ratio-d", sig(x, 3))                               # 1 pm / 52.9 pm
val.add("s172-qe-shell", sig(qe_shell_approx, 3))
# the exact integral over the shell agrees to the printed figures
xa = delta_pm / a0_pm
F1s = lambda t: 1 - np.exp(-2 * t) * (1 + 2 * t + 2 * t * t)       # probability within t a_0
ex_shell = F1s(1 + xa / 2) - F1s(1 - xa / 2)
assert sig(ex_shell, 3) == sig(qe_shell_approx, 3)

# ---------------------------------------------------------------------------------------------
# Third subsection: radial functions, nodes, Worked example
# ---------------------------------------------------------------------------------------------
val.add("s172-node2s-pm", sig(2 * A0PM, 3))                        # 2s node at 2 a_0 (hydrogen)
val.add("s172-ex-h-pm", sig(4 * A0PM, 3))                          # 2p r_mp hydrogen, 4 a_0
val.add("s172-ex-he-pm", sig(4 * A0PM / 2, 3))                     # He+ 2p: 2 a_0
val.add("s172-yt-pm", sig(9 * A0PM, 3))                            # 3d hydrogen: 9 a_0
# 2s outer maximum at (3 + sqrt 5) a_0 (for the text: the outer peak of 2s lies beyond 2p's)
r2s_out = 3 + math.sqrt(5)
rg = np.linspace(3, 10, 700001)
assert abs(rg[np.argmax(P(2, 0, rg))] - r2s_out) < 1e-4
val.add("s172-r2s-out", sig(r2s_out, 3))
r2s_in = 3 - math.sqrt(5)                                          # inner maximum of 2s
rg = np.linspace(0.01, 2, 200001)
assert abs(rg[np.argmax(P(2, 0, rg))] - r2s_in) < 1e-4
val.add("s172-r2s-in", sig(r2s_in, 3))
# orthogonality of the s functions (the reason for the radial nodes)
for a, b in (((1, 0), (2, 0)), ((1, 0), (3, 0)), ((2, 0), (3, 0)), ((2, 1), (3, 1))):
    assert abs(np.trapezoid(R(*a, rr) * R(*b, rr) * rr ** 2, dx=dr)) < 1e-9

# ---------------------------------------------------------------------------------------------
# Fourth subsection: mean radius
# ---------------------------------------------------------------------------------------------
def rmean(n, l):
    return 0.5 * (3 * n * n - l * (l + 1))


for n, l in ORBS:                     # exact halves, printed without implied precision (N8)
    val.add(f"s172-rm-{n}{LET[l]}", f"{rmean(n, l):g}")
val.add("s172-rm1s-pm", sig(1.5 * A0PM, 3))                        # 79.4 pm
val.add("s172-n-ryd", "100")
val.add("s172-n-ryd-sq-e", "4")                                    # (100)^2 = 10^4
val.add("s172-n-ten", "10")
val.add("s172-n-ten-sq", "100")

# ---------------------------------------------------------------------------------------------
# Fifth subsection: Rydberg atoms; In practice
# ---------------------------------------------------------------------------------------------
N = 100
r100_um = N * N * A0 * 1e6
val.add("s172-ryd-r-um", sig(r100_um, 3))                          # n^2 a_0 = 0.529 um
val.add("s172-ryd-d-um", sig(2 * float(sig(r100_um, 3)), 3))       # diameter 1.06 um
val.add("s172-ryd-s-um", sig(1.5 * float(sig(r100_um, 3)), 3))     # s state <r> 0.794 um
val.add("s172-ryd-sd-um", sig(2 * 1.5 * float(sig(r100_um, 3)), 3))  # its diameter 1.59 um
val.add("s172-ecoli-lo", f"{L_ECOLI[0]:.2f}")
val.add("s172-ecoli-hi", f"{L_ECOLI[1]:.2f}")
val.add("s172-ecoli-about", sig(sum(L_ECOLI) / 2, 1))              # "about 2 um", order of magnitude
assert 0.35 < 2 * r100_um / L_ECOLI[1] and 2 * r100_um / L_ECOLI[0] < 0.6   # "roughly half"
VIS = MAT["visible_light"]["wavelength_range_nasa"]["value"]       # [380, 700] nm
val.add("s172-vis-hi", f"{VIS[1]:.0f}")
assert 2 * r100_um * 1e3 > VIS[1]                                   # wider than red light
val.add("s172-ryd-eV", sig(RYD_EV, 3))                             # 13.6 eV
E100_meV = RYD_EV / N ** 2 * 1e3
val.add("s172-ryd-E-meV", sig(E100_meV, 3))                        # 1.36 meV
kT298_meV = KB * 298 / E * 1e3
val.add("s172-T298", "298")
val.add("s172-kT298-meV", sig(kT298_meV, 3))                       # 25.7 meV
val.add("s172-kT-ratio", sig(float(sig(kT298_meV, 3)) / float(sig(E100_meV, 3)), 2))  # 19
# spacing of neighboring levels at n = 100: exact and linear approximation 2/n^3 (microwaves)
val.add("s172-mw-nu", sig(RINF * C * (1 / N ** 2 - 1 / (N + 1) ** 2) / 1e9, 3))   # 6.48 GHz
val.add("s172-mw-nu-approx", sig(RINF * C * 2 / N ** 3 / 1e9, 3))                # 6.58 GHz
val.add("s172-sr-nlo", str(N_SR[0]))
val.add("s172-sr-nhi", str(N_SR[1]))
val.add("s172-sr-rlo-um", sig(N_SR[0] ** 2 * A0 * 1e6, 3))         # 4.76 um
val.add("s172-sr-rhi-um", sig(N_SR[1] ** 2 * A0 * 1e6, 3))         # 13.2 um

# In practice: carbon Rydberg atoms toward Cassiopeia A
def nu_line(n, dn):
    return RINF * C * (1 / n ** 2 - 1 / (n + dn) ** 2)            # Hz


val.add("s172-ip-nlo", str(N_C[0]))
val.add("s172-ip-nhi", str(N_C[1]))
val.add("s172-ip-dn", str(DN_C))                                   # 4, from the registry entry
val.add("s172-ip-nu-lo", sig(nu_line(N_C[0], DN_C) / 1e6, 3))      # 26.6 MHz at n = 994
val.add("s172-ip-nu-hi", sig(nu_line(N_C[1], DN_C) / 1e6, 3))      # 25.5 MHz at n = 1009
val.add("s172-ip-r-um", sig(N_C[1] ** 2 * A0 * 1e6, 3))            # 53.9 um
add_sci("s172-ip-E", RYD_EV / N_C[1] ** 2, 3)                      # 1.34e-5 eV
add_sci("s172-ip-nsq", N_C[1] ** 2, 3)                             # 1.02e6
val.add("s172-ip-band", str(BAND_C))                               # observed band, MHz (registry)
assert all(abs(nu_line(nn, DN_C) / 1e6 - BAND_C) < 1 for nn in N_C)   # "in good agreement"
val.add("s172-rinfc-m", sci(RINF * C, 4)[0])                       # R_inf c = 3.290e15 Hz
val.add("s172-rinfc-e", sci(RINF * C, 4)[1])

# ---------------------------------------------------------------------------------------------
# Sixth subsection: boundary surfaces (Figure 3)
# ---------------------------------------------------------------------------------------------
FRAC = 0.90
val.add("s172-bs-pct", f"{100 * FRAC:.0f}")
val.add("s172-bs-out-pct", f"{100 * (1 - FRAC):.0f}")
lo, hi = 1.0, 5.0                                                   # 1s: F(rho) = FRAC by bisection
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if F1s(mid) < FRAC else (lo, mid)
bs1s = float(sig(lo, 3))
val.add("s172-bs-1s", sig(lo, 3))                                   # 2.66
val.add("s172-bs-1s-pm", sig(bs1s * A0PM, 3))                      # 141 pm


def psi_real(name, X, Y, Z):
    r = np.sqrt(X * X + Y * Y + Z * Z)
    if name == "2px":
        return X * np.exp(-r / 2) / (4 * math.sqrt(2 * math.pi))
    if name == "2pz":
        return Z * np.exp(-r / 2) / (4 * math.sqrt(2 * math.pi))
    k3d = 4 / (81 * math.sqrt(30))
    if name == "3dxy":
        return k3d * math.sqrt(15 / (4 * math.pi)) * X * Y * np.exp(-r / 3)
    if name == "3dz2":
        return k3d * math.sqrt(5 / (16 * math.pi)) * (3 * Z * Z - r * r) * np.exp(-r / 3)
    raise ValueError(name)


def threshold(name, L, npts=161):
    """|psi| on the surface that encloses FRAC of the probability (3D grid)."""
    g = np.linspace(-L, L, npts)
    dv = (g[1] - g[0]) ** 3
    X, Y, Z = np.meshgrid(g, g, g, indexing="ij")
    p2 = psi_real(name, X, Y, Z) ** 2
    total = p2.sum() * dv
    assert abs(total - 1) < 5e-3, (name, total)                    # normalized
    s = np.sort(p2.ravel())[::-1]
    cum = np.cumsum(s) * dv / total
    return math.sqrt(s[np.searchsorted(cum, FRAC)])


BS = {"2px": 16.0, "2pz": 16.0, "3dxy": 36.0, "3dz2": 36.0}
THR = {k: threshold(k, L) for k, L in BS.items()}

# ---------------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------------
# P1 the n = 4 shell
val.add("s172-p1-n", "4")
val.add("s172-p1-count", str(sum(2 * l + 1 for l in range(4))))   # 16
assert sum(2 * l + 1 for l in range(4)) == 4 ** 2

# P2 (Math skill) radial nodes of 3s: 2 rho^2 - 18 rho + 27 = 0
disc = 18 ** 2 - 4 * 2 * 27
val.add("s172-p2-disc", str(disc))                                  # 108
val.add("s172-p2-sqrt", sig(math.sqrt(disc), 4))                   # 10.39
rho1, rho2 = (18 - math.sqrt(disc)) / 4, (18 + math.sqrt(disc)) / 4
assert abs(R(3, 0, rho1)) < 1e-12 and abs(R(3, 0, rho2)) < 1e-12
val.add("s172-p2-rho1", sig(rho1, 3))                              # 1.90
val.add("s172-p2-rho2", sig(rho2, 3))                              # 7.10
val.add("s172-p2-r1-pm", sig(float(sig(rho1, 3)) * A0PM, 3))       # 101 pm
val.add("s172-p2-r2-pm", sig(float(sig(rho2, 3)) * A0PM, 3))       # 376 pm

# P3 Fe25+ (Z = 26): r_mp and <r> of 1s
Zfe = 26
a0_4 = float(sig(a0_pm, 4))
val.add("s172-p3-Z", str(Zfe))
val.add("s172-p3-rmp-pm", sig(a0_4 / Zfe, 3))                      # 2.04 pm
val.add("s172-p3-rm-pm", sig(1.5 * a0_4 / Zfe, 3))                 # 3.05 pm

# P (new, editor, pedagogy P9) peaks of the 2s radial distribution of He+ from dP/drho = 0:
# d/drho [rho^2 (2 - rho)^2 e^-rho] = rho (2 - rho) (rho^2 - 6 rho + 4) e^-rho
pk_disc = 6 ** 2 - 4 * 4
val.add("s172-pk-disc", str(pk_disc))                               # 20
pk_in, pk_out = 3 - math.sqrt(pk_disc) / 2, 3 + math.sqrt(pk_disc) / 2
assert abs(pk_in - r2s_in) < 1e-12 and abs(pk_out - r2s_out) < 1e-12
val.add("s172-pk-sqrt5", sig(math.sqrt(5), 4))                      # 2.236
val.add("s172-pk-in", sig(pk_in, 3))                                # 0.764
val.add("s172-pk-out", sig(pk_out, 3))                              # 5.24
he_a0Z = float(sig(A0PM / 2, 3))                                    # 26.5 pm, printed
val.add("s172-pk-in-pm", sig(float(sig(pk_in, 3)) * he_a0Z, 3))     # 20.2 pm
val.add("s172-pk-out-pm", sig(float(sig(pk_out, 3)) * he_a0Z, 3))   # 139 pm
fpk = lambda t: t * t * (2 - t) ** 2 * math.exp(-t)
val.add("s172-pk-f-in", sig(fpk(pk_in), 3))                         # 0.415
val.add("s172-pk-f-out", sig(fpk(pk_out), 3))                       # 1.53
val.add("s172-pk-ratio", sig(float(sig(fpk(pk_out), 3)) / float(sig(fpk(pk_in), 3)), 2))  # 3.7
# the factored derivative is right (numerical check)
for t in (0.3, 1.1, 3.7, 6.2):
    h_ = 1e-6
    num = (fpk(t + h_) - fpk(t - h_)) / (2 * h_)
    assert abs(num - t * (2 - t) * (t * t - 6 * t + 4) * math.exp(-t)) < 1e-6

# P4 (Math skill) probability within a_0 and within 2 a_0 of the nucleus, 1s
val.add("s172-p4-e2", sig(math.exp(-2), 5))
val.add("s172-p4-in1", sig(1 - 5 * float(sig(math.exp(-2), 5)), 3))
val.add("s172-p4-e4", sig(math.exp(-4), 5))
val.add("s172-p4-in2", sig(1 - 13 * float(sig(math.exp(-4), 5)), 3))
assert sig(1 - 5 * math.exp(-2), 3) == sig(1 - 5 * float(sig(math.exp(-2), 5)), 3)
assert sig(1 - 13 * math.exp(-4), 3) == sig(1 - 13 * float(sig(math.exp(-4), 5)), 3)
assert abs(np.trapezoid(P(1, 0, rr[rr <= 1]), dx=dr) - (1 - 5 * math.exp(-2))) < 1e-6

# P5 (Math skill) n at which the diameter 2 n^2 a_0 equals the length of an E. coli cell
d_um = float(sig(2 * A0 * 1e6, 3))                                  # 2 a_0 in um, 1.06e-4
add_sci("s172-p5-2a0", 2 * A0 * 1e6, 3)
n_lo = math.sqrt(L_ECOLI[0] / d_um)
n_hi = math.sqrt(L_ECOLI[1] / d_um)
q_lo = add_sci("s172-p5-q-lo", L_ECOLI[0] / d_um, 3)                # n^2 = 1.83e4
q_hi = add_sci("s172-p5-q-hi", L_ECOLI[1] / d_um, 3)                # n^2 = 2.57e4
val.add("s172-p5-n-lo", f"{math.sqrt(q_lo):.0f}")
val.add("s172-p5-n-hi", f"{math.sqrt(q_hi):.0f}")
for Lc, nn in ((L_ECOLI[0], n_lo), (L_ECOLI[1], n_hi)):        # same whole n as unrounded a_0
    assert round(math.sqrt(Lc / (2 * A0 * 1e6))) == round(nn)

# P6 Delta n = 1 line of carbon at n = 1000 (illustrative choice)
p6_n = 1000
val.add("s172-p6-n", str(p6_n))
add_sci("s172-p6-bracket", 1 / p6_n ** 2 - 1 / (p6_n + 1) ** 2, 4)   # 1.997e-9
val.add("s172-p6-nu", sig(nu_line(p6_n, 1) / 1e6, 3))               # 6.57 MHz
val.add("s172-p6-ratio", sig(nu_line(p6_n, 4) / nu_line(p6_n, 1), 2))  # about 4
val.add("s172-p6-nu4", sig(nu_line(p6_n, 4) / 1e6, 3))              # 26.2 MHz at n = 1000

# C1 <r> of 1s by integration: (4/a0^3) * 3!/(2/a0)^4 = 1.5 a0; ratio to r_mp
val.add("s172-c1-vratio", sig(math.sqrt(4 / math.pi), 4))          # 1.128, as Section 1.2 prints

# C3 n at which h c R_inf / n^2 = k_B T at an illustrative T = 100 K
c3_T = 100.0
kT100 = KB * c3_T / E                                               # eV
val.add("s172-c3-T", "100")
add_sci("s172-c3-kT", kT100, 3)                                     # 8.62e-3 eV
c3_n2 = RYD_EV / float(sci(kT100, 3)[0]) / 10 ** int(sci(kT100, 3)[1])
val.add("s172-c3-n2", sig(c3_n2, 3))                                # 1580
val.add("s172-c3-n", f"{math.sqrt(float(sig(c3_n2, 3))):.0f}")      # 40
val.add("s172-c3-Eratio", sig(kT100 / (RYD_EV / N_C[1] ** 2), 2))   # k_B T / binding at n = 1009

# ---------------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
    "hatch.linewidth": 0.6,
})
LS = {0: ("-", GARNET, 1.5), 1: ((0, (5, 2)), BLUE, 1.4), 2: ((0, (6, 2, 1.5, 2)), DGOLD, 1.4)}


def save(fig, name):
    for ext in ("pdf", "svg"):
        fig.savefig(os.path.join(FIG, f"{name}.{ext}"))
    plt.close(fig)


# Figure 1: hydrogen 1s, (a) density, (b) radial distribution
x1 = np.linspace(0, 5, 501)
dens = np.exp(-2 * x1)                  # |psi|^2 in units of 1/(pi a_0^3)
P1 = 4 * x1 ** 2 * np.exp(-2 * x1)       # P(r) in units of 1/a_0
shell = 4 * x1 ** 2                      # 4 pi r^2 |psi(0)|^2 in units of 1/a_0
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 3.3), sharex=True)
ax1.plot(x1, dens, color=GARNET, lw=1.5)
ax1.set_ylim(0, 1.25)
ax1.set_ylabel(r"Density, $|\psi|^2\pi a_0^3$")
ax1.text(0.03, 0.93, "(a)", transform=ax1.transAxes, va="top", fontweight="bold")
ax1.annotate("largest at the nucleus", xy=(0.04, 1.0), xytext=(0.9, 1.05), ha="left",
             va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.7, shrinkA=1,
                                          shrinkB=1))
ax2.plot(x1, P1, color=GARNET, lw=1.5)
SHELL_TOP = 0.70                         # plotting choice: ends below the label "(b)" (editor, B5)
m = shell <= SHELL_TOP
ax2.plot(x1[m], shell[m], color=SLATEB, lw=0.8, ls=(0, (1.2, 1.6)))
ax2.text(0.5, 0.70, r"$4\pi r^2|\psi(0)|^2$", color=SLATEB, ha="left", va="center")
ax2.plot([1], [P1s_peak], "o", color=GARNET, ms=3.5)
ax2.annotate(r"peak at $r=a_0$", xy=(1.0, P1s_peak), xytext=(1.85, 0.72), ha="left",
             va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.7, shrinkA=1,
                                          shrinkB=3))
ax2.set_ylim(0, 0.9)
ax2.set_xlim(0, 5)
ax2.set_ylabel(r"Radial distribution, $P a_0$")
ax2.set_xlabel(r"Distance from the nucleus, $r/a_0$")
ax2.text(0.03, 0.93, "(b)", transform=ax2.transAxes, va="top", fontweight="bold")
fig.align_ylabels((ax1, ax2))
save(fig, "ch17_02_rdf1s")
with open(os.path.join(FIG, "ch17_02_rdf1s.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["r/a0", "density |ψ|² × π a0³", "P × a0"])
    for t in np.arange(0, 5.01, 0.25):
        w.writerow([f"{t:.2f}", f"{math.exp(-2 * t):.4f}", f"{4 * t * t * math.exp(-2 * t):.4f}"])
val.add("s172-f1-alt", (
    "Two graphs for hydrogen 1s: the probability density is largest at the nucleus; the radial "
    "distribution is zero there and peaks at one Bohr radius."))
val.add("s172-f1-long", (
    "Both panels share a horizontal axis of distance from the nucleus, from 0 to 5 Bohr radii. "
    "Panel a shows the probability density in units of one over pi times the Bohr radius cubed: "
    "it is 1 at the nucleus and falls steadily, to "
    f"{sig(math.exp(-2), 3)} at one Bohr radius and {sig(math.exp(-10), 2)} at five. Panel b "
    "shows the radial distribution function in units of one over the Bohr radius: it is zero at "
    f"the nucleus, rises to a single peak of {sig(P1s_peak, 3)} at one Bohr radius, marked by a "
    f"dot, and falls to {sig(4 * 25 * math.exp(-10), 2)} at five Bohr radii. A dotted curve, "
    "four pi r squared times the density at the nucleus, rises from zero as the square of the "
    f"distance and is drawn up to about {sig(math.sqrt(SHELL_TOP / 4), 1)} Bohr radii; the radial "
    "distribution "
    "follows it at small distances and falls below it as the density drops."))

# Figure 2: P(r) for n = 1, 2, 3
x2 = np.linspace(0, 25, 1001)
fig, axs = plt.subplots(3, 1, figsize=(3.25, 4.1), sharex=True)
YTOP = {1: 0.8, 2: 0.25, 3: 0.125}       # n = 1, 2 raised to clear the labels "(a)", "(b)"
LAB = {(1, 0): (1.6, 0.5), (2, 0): (6.3, 0.19), (2, 1): (1.0, 0.17), (3, 0): (16.0, 0.104),
       (3, 1): (1.4, 0.058), (3, 2): (4.8, 0.1)}
for ax, n in zip(axs, (1, 2, 3)):
    for l in range(n):
        ls, col, lw = LS[l]
        ax.plot(x2, P(n, l, x2), color=col, ls=ls, lw=lw)
        tx, ty = LAB[(n, l)]
        ax.text(tx, ty, f"{n}{LET[l]}", color=col, ha="left", va="center", fontweight="bold")
    ax.plot([n * n], [float(P(n, n - 1, n * n))], "o", color=LS[n - 1][1], ms=3.5)
    ax.set_ylim(0, YTOP[n])
    ax.set_xlim(0, 25)
    ax.text(0.98, 0.9, f"$n$ = {n}", transform=ax.transAxes, ha="right", va="top")
    ax.text(0.02, 0.93, f"({'abc'[n - 1]})", transform=ax.transAxes, va="top", fontweight="bold")
axs[1].set_ylabel(r"Radial distribution, $P a_0$")
axs[2].set_xlabel(r"Distance from the nucleus, $r/a_0$")
save(fig, "ch17_02_rdf")
with open(os.path.join(FIG, "ch17_02_rdf.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["r/a0"] + [f"P × a0, {n}{LET[l]}" for n, l in ORBS])
    for t in np.arange(0, 25.01, 1.0):
        w.writerow([f"{t:.0f}"] + [f"{float(P(n, l, t)):.4f}" for n, l in ORBS])
pk = {o: (x2[np.argmax(P(*o, x2))], float(P(*o, x2).max())) for o in ORBS}
val.add("s172-f2-alt", (
    "Three graphs of the radial distribution for n = 1, 2, and 3: each step in n moves the "
    "distribution outward and, for the same l, adds a node."))
val.add("s172-f2-long", (
    "Three stacked panels share a horizontal axis of distance from the nucleus, 0 to 25 Bohr "
    "radii; the vertical axis is the radial distribution in units of inverse Bohr radii. "
    "Solid curves are s orbitals, dashed curves p orbitals, and the dash-dot curve the d orbital. "
    f"Panel a, n = 1: the 1s curve has one peak, {sig(pk[(1, 0)][1], 2)} at 1 Bohr radius. "
    f"Panel b, n = 2: 2s has a small inner peak and a main peak of {sig(pk[(2, 0)][1], 2)} at "
    f"{sig(r2s_out, 2)}, with a node at 2; 2p has one peak of {sig(pk[(2, 1)][1], 2)} at 4. "
    "Panel c, n = 3: 3s has three peaks, the largest near "
    f"{sig(pk[(3, 0)][0], 2)}, with nodes at {sig(rho1, 2)} and {sig(rho2, 2)}; 3p has two "
    f"peaks with a node at 6; 3d has one peak of {sig(pk[(3, 2)][1], 2)} at 9. Dots mark these "
    "single peaks of 1s, 2p, and 3d, the curves with the largest l of their shell."))

# Figure 3: cross-sections of the 90 percent boundary surfaces
PANELS = [("2px", "x", "z", 12.0, r"2p$_x$"), ("2pz", "x", "z", 12.0, r"2p$_z$"),
          ("3dxy", "x", "y", 26.0, r"3d$_{xy}$"), ("3dz2", "x", "z", 26.0, r"3d$_{z^2}$")]
fig, axs = plt.subplots(2, 2, figsize=(3.25, 3.45))
ext_info = {}
for ax, (name, h_ax, v_ax, L, title) in zip(axs.ravel(), PANELS):
    g = np.linspace(-L, L, 801)
    U, V = np.meshgrid(g, g)
    coords = {"x": 0 * U, "y": 0 * U, "z": 0 * U}
    coords[h_ax], coords[v_ax] = U, V
    ps = psi_real(name, coords["x"], coords["y"], coords["z"])
    c = THR[name]
    ax.contourf(U, V, ps, levels=[c, ps.max() * 1.01], colors=[GOLD_TINT])
    ax.contour(U, V, ps, levels=[c], colors=[GARNET], linewidths=1.2)
    cs = ax.contourf(U, V, ps, levels=[ps.min() * 1.01, -c], colors="none", hatches=["//////"])
    for coll in getattr(cs, "collections", [cs]):
        coll.set_edgecolor(NAVY)
        coll.set_linewidth(0)
    ax.contour(U, V, ps, levels=[-c], colors=[NAVY], linewidths=1.2, linestyles=[(0, (3, 1.5))])
    # nodal surfaces in this plane
    kw = dict(color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
    if name == "2px":
        ax.axvline(0, **kw)
    elif name == "2pz":
        ax.axhline(0, **kw)
    elif name == "3dxy":
        ax.axvline(0, **kw)
        ax.axhline(0, **kw)
    else:
        ax.plot(g, g / math.sqrt(2), **kw)
        ax.plot(g, -g / math.sqrt(2), **kw)
    # signs in the lobes
    pos = np.unravel_index(np.argmax(ps), ps.shape)
    neg = np.unravel_index(np.argmin(ps), ps.shape)
    for idx, sgn_txt in ((pos, "+"), (neg, "−")):
        uu, vv = U[idx], V[idx]
        ax.text(uu, vv, sgn_txt, ha="center", va="center", fontsize=9, fontweight="bold")
        ax.text(-uu, -vv, sgn_txt if name in ("3dxy", "3dz2") else ("−" if sgn_txt == "+" else "+"),
                ha="center", va="center", fontsize=9, fontweight="bold")
    # reach of the boundary from the nucleus, the largest distance inside the contour (editor, S5)
    inside = np.abs(ps) >= c
    ext_info[name] = float(np.sqrt(U[inside] ** 2 + V[inside] ** 2).max())
    ax.set_xlim(-L, L)
    ax.set_ylim(-L, L)
    ax.set_aspect("equal")
    ax.set_xlabel(f"${h_ax}/a_0$", labelpad=1)
    ax.set_ylabel(f"${v_ax}/a_0$", labelpad=0)
    ax.text(0.04, 0.96, title, transform=ax.transAxes, ha="left", va="top", fontsize=8.5,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.6))
fig.tight_layout(pad=0.3, w_pad=0.6, h_pad=0.6)
save(fig, "ch17_02_shapes")
val.add("s172-f3-alt", (
    "Four cuts through boundary surfaces: 2p x and 2p z are pairs of lobes of opposite sign, "
    "3d xy has four lobes, and 3d z squared two lobes and a ring."))
ex = {k: sig(v, 2) for k, v in ext_info.items()}
assert ex["2px"] == ex["2pz"]
val.add("s172-bs-2p", ex["2pz"])                                   # reach of the 2p lobes, a_0
val.add("s172-bs-2p-pm", sig(float(ex["2pz"]) * A0PM, 2))          # in pm (hydrogen)
val.add("s172-cone-deg", sig(math.degrees(math.acos(1 / math.sqrt(3))), 2))   # nodal cone of 3dz2
val.add("s172-f3-long", (
    "Four square cuts through the nucleus, axes in Bohr radii, show the surface enclosing "
    f"{100 * FRAC:.0f} percent of the probability. Positive lobes are filled, negative lobes "
    "hatched with dashed outlines, and dotted lines mark nodes. Upper left, 2p x: two lobes "
    f"along the x axis, positive at positive x, reaching {ex['2px']} Bohr radii from the "
    "nucleus, split by the plane x = 0. Upper right, 2p z: the same lobes along z, split by "
    "z = 0. Lower left, 3d xy: four lobes between the axes, positive where x and y have "
    f"the same sign, reaching {ex['3dxy']} Bohr radii from the nucleus, with nodal planes x = 0 "
    "and y = 0. Lower right, 3d z squared: two large positive lobes along z and two small "
    "negative lobes along x, cut from a negative ring; dotted lines at about "
    f"{sig(math.degrees(math.acos(1 / math.sqrt(3))), 2)} degrees from the z axis mark the "
    "nodal double cone."))
for key in ("s172-f1-alt", "s172-f2-alt", "s172-f3-alt"):
    assert len(dict(val.items)[key]) <= 155, (key, len(dict(val.items)[key]))
for key in ("s172-f1-long", "s172-f2-long", "s172-f3-long"):
    nw = len(dict(val.items)[key].split())
    assert 50 <= nw <= 150, (key, nw)

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()

print("a0 %.4f pm; P1s peak %.4f; qe shell %.4f" % (a0_pm, P1s_peak, ex_shell))
print("thresholds", {k: "%.4g" % v for k, v in THR.items()}, "extents", ext_info)
print("n=100: r %.4f um E %.4f meV; Cas A: %.3f-%.3f MHz; r1009 %.2f um" % (
    r100_um, E100_meV, nu_line(N_C[0], 4) / 1e6, nu_line(N_C[1], 4) / 1e6,
    N_C[1] ** 2 * A0 * 1e6))
print("P5 n", n_lo, n_hi, "P6", nu_line(1000, 1) / 1e6, "C3 n", math.sqrt(c3_n2))
