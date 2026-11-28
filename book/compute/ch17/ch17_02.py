"""Section 17.2 Shapes and sizes of orbitals: every number, the four figures and their data.

Writes compute/out/ch17_02.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch17_02_{rdf1s,rdf,shapes,orb3d}.{pdf,svg}
with ch17_02_rdf1s.csv, ch17_02_rdf.csv and ch17_02_orb3d.csv (the boundary radii along a few
directions; the shapes figure has no CSV: its long description says how it was computed).
Figure 4, the boundary surfaces of 1s, 2p_z, 3d_z2 and 3d_xy in three dimensions, was added at
the editor-in-chief's request of 2026-11-15; version 2.1.1 adds 3p_z (cut open) and 4f_xyz
(OS, 2026-11-25), six panels.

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
    if (n, l) == (4, 3):                                  # for the 4f panel of Figure 4 (2.1.1)
        return r ** 3 * np.exp(-r / 4) / (768 * math.sqrt(35))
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
# D24 (version 2, PC-031): every step carries the unrounded a_0; it prints as 52.92 in the steps
# and as 52.9 as a mention (C6), but the printed value is never fed back into a calculation
A0PM = a0_pm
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
qe_shell_approx = P1s_peak * x                                      # unrounded factors (D24)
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
val.add("s172-ryd-d-um", sig(2 * r100_um, 3))                      # diameter 1.06 um
val.add("s172-ryd-s-um", sig(1.5 * r100_um, 3))                    # s state <r> 0.794 um
val.add("s172-ryd-sd-um", sig(2 * 1.5 * r100_um, 3))               # its diameter 1.59 um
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
val.add("s172-kT-ratio", sig(kT298_meV / E100_meV, 2))            # 19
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
bs1s = lo                                                           # unrounded (D24)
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
val.add("s172-p2-r1-pm", sig(rho1 * A0PM, 3))                      # 101 pm
val.add("s172-p2-r2-pm", sig(rho2 * A0PM, 3))                      # 376 pm

# P3 Fe25+ (Z = 26): r_mp and <r> of 1s
Zfe = 26
a0_4 = a0_pm                                                        # unrounded (D24)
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
he_a0Z = A0PM / 2                                                   # 26.5 pm, unrounded (D24)
val.add("s172-pk-in-pm", sig(pk_in * he_a0Z, 3))                    # 20.2 pm
val.add("s172-pk-out-pm", sig(pk_out * he_a0Z, 3))                  # 139 pm
fpk = lambda t: t * t * (2 - t) ** 2 * math.exp(-t)
val.add("s172-pk-f-in", sig(fpk(pk_in), 3))                         # 0.415
val.add("s172-pk-f-out", sig(fpk(pk_out), 3))                       # 1.53
val.add("s172-pk-ratio", sig(fpk(pk_out) / fpk(pk_in), 2))         # 3.7
# the factored derivative is right (numerical check)
for t in (0.3, 1.1, 3.7, 6.2):
    h_ = 1e-6
    num = (fpk(t + h_) - fpk(t - h_)) / (2 * h_)
    assert abs(num - t * (2 - t) * (t * t - 6 * t + 4) * math.exp(-t)) < 1e-6

# P4 (Math skill) probability within a_0 and within 2 a_0 of the nucleus, 1s
val.add("s172-p4-e2", sig(math.exp(-2), 5))
val.add("s172-p4-in1", sig(1 - 5 * math.exp(-2), 3))
val.add("s172-p4-e4", sig(math.exp(-4), 5))
val.add("s172-p4-in2", sig(1 - 13 * math.exp(-4), 3))
assert sig(1 - 5 * math.exp(-2), 3) == sig(1 - 5 * float(sig(math.exp(-2), 5)), 3)
assert sig(1 - 13 * math.exp(-4), 3) == sig(1 - 13 * float(sig(math.exp(-4), 5)), 3)
assert abs(np.trapezoid(P(1, 0, rr[rr <= 1]), dx=dr) - (1 - 5 * math.exp(-2))) < 1e-6

# P5 (Math skill) n at which the diameter 2 n^2 a_0 equals the length of an E. coli cell
d_um = 2 * A0 * 1e6                                                 # 2 a_0 in um, 1.058e-4 (C6), unrounded (D24)
add_sci("s172-p5-2a0", 2 * A0 * 1e6, 4)
n_lo = math.sqrt(L_ECOLI[0] / d_um)
n_hi = math.sqrt(L_ECOLI[1] / d_um)
q_lo = add_sci("s172-p5-q-lo", L_ECOLI[0] / d_um, 3)                # n^2 = 1.83e4
q_hi = add_sci("s172-p5-q-hi", L_ECOLI[1] / d_um, 3)                # n^2 = 2.57e4
val.add("s172-p5-n-lo", f"{n_lo:.0f}")
val.add("s172-p5-n-hi", f"{n_hi:.0f}")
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
c3_n2 = RYD_EV / kT100                                              # unrounded (D24)
val.add("s172-c3-n2", sig(c3_n2, 3))                                # 1580
val.add("s172-c3-n", f"{math.sqrt(c3_n2):.0f}")                     # 40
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
val.add("s172-bs-2p-pm", sig(ext_info["2pz"] * A0PM, 2))          # in pm (hydrogen), unrounded (D24)
val.add("s172-cone-deg", sig(math.degrees(math.acos(1 / math.sqrt(3))), 3))   # 54.7, as 16.3 (C3)
val.add("s172-f3-long", (
    "Four square cuts through the nucleus, axes in Bohr radii, show the surface enclosing "
    f"{100 * FRAC:.0f} percent of the probability. Positive lobes are filled, negative lobes "
    "hatched with dashed outlines, and dotted lines mark nodes. Upper left, 2p x: two lobes "
    f"along the x axis, positive at positive x, reaching {ex['2px']} Bohr radii from the "
    "nucleus, split by the plane x = 0. Upper right, 2p z: the same lobes along z, split by "
    "z = 0. Lower left, 3d xy: four lobes between the axes, positive where x and y have "
    f"the same sign, reaching {ex['3dxy']} Bohr radii from the nucleus, with nodal planes x = 0 "
    "and y = 0. Lower right, 3d z squared: two large positive lobes along z and two small "
    "negative lobes along x, cut from a negative ring; dotted lines at "
    f"{sig(math.degrees(math.acos(1 / math.sqrt(3))), 3)} degrees from the z axis mark the "
    "nodal double cone."))
# Figure 4: boundary surfaces of 1s, 2p_z, 3d_z2 and 3d_xy in three dimensions (OS, 2026-11-15);
# 3p_z and 4f_xyz follow below (version 2.1.1).
# For these four orbitals the radial function has no node, so along every direction |psi| rises
# and falls once (1s: falls only), and the surface |psi| = c is found ray by ray: an outer and an
# inner radius per direction, one closed surface per lobe. c is the value whose surface encloses
# FRAC of the probability, found here from the radial cumulative distributions and checked
# against the grid values THR of Figure 3.
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402
from matplotlib.colors import to_rgb  # noqa: E402

NL3 = {"1s": (1, 0), "2pz": (2, 1), "3dz2": (3, 2), "3dxy": (3, 2)}
RPK3 = {(1, 0): 0.0, (2, 1): 2.0, (3, 2): 6.0}       # maximum of R_nl (rho = 2 for 2p, 6 for 3d)


def ang3(name, d):
    """Real angular factor A, psi = R_nl(r) A(direction); d is a unit vector (last axis)."""
    x, y, z = d[..., 0], d[..., 1], d[..., 2]
    if name == "1s":
        return np.full_like(x, 1 / math.sqrt(4 * math.pi))
    if name == "2pz":
        return math.sqrt(3 / (4 * math.pi)) * z
    if name == "3dz2":
        return math.sqrt(5 / (16 * math.pi)) * (3 * z * z - 1)
    return math.sqrt(15 / (4 * math.pi)) * x * y      # 3dxy


def Fcum(n, l, r):
    """Probability within the distance r, integral of r^2 R_nl^2 (closed forms)."""
    r = np.asarray(r, dtype=float)
    if (n, l) == (1, 0):
        return 1 - np.exp(-2 * r) * (1 + 2 * r + 2 * r * r)
    u, k = (r, 4) if (n, l) == (2, 1) else (2 * r / 3, 6)
    return 1 - np.exp(-u) * sum(u ** j / math.factorial(j) for j in range(k + 1))


# the factors reproduce psi_real of Figure 3, and the closed forms the radial integrals
_rng = np.random.default_rng(1)
_pts = _rng.normal(size=(50, 3)) * 5
_rad = np.linalg.norm(_pts, axis=1)
for _nm in ("2pz", "3dz2", "3dxy"):
    _a = R(*NL3[_nm], _rad) * ang3(_nm, _pts / _rad[:, None])
    assert np.allclose(_a, psi_real(_nm, _pts[:, 0], _pts[:, 1], _pts[:, 2]), rtol=1e-12)
for _nl in ((1, 0), (2, 1), (3, 2)):
    for _t in (1.0, 4.0, 11.0):
        _g = rr[rr <= _t]
        assert abs(np.trapezoid(P(*_nl, _g), dx=dr) - float(Fcum(*_nl, _t))) < 1e-6


def radii3(n, l, q):
    """Inner and outer radius where R_nl(r) = q along a ray (q <= max R); 1s: inner 0."""
    q = np.asarray(q, dtype=float)
    if (n, l) == (1, 0):
        return np.zeros_like(q), -np.log(q / 2)
    rpk = RPK3[(n, l)]
    lo_i, hi_i = np.zeros_like(q), np.full_like(q, rpk)        # rising branch
    lo_o, hi_o = np.full_like(q, rpk), np.full_like(q, 80.0)   # falling branch
    for _ in range(60):
        m_i, m_o = (lo_i + hi_i) / 2, (lo_o + hi_o) / 2
        up = R(n, l, m_i) < q
        lo_i, hi_i = np.where(up, m_i, lo_i), np.where(up, hi_i, m_i)
        dn = R(n, l, m_o) > q
        lo_o, hi_o = np.where(dn, m_o, lo_o), np.where(dn, hi_o, m_o)
    return (lo_i + hi_i) / 2, (lo_o + hi_o) / 2


def sph(theta, phi):
    return np.stack([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)], -1)


_RG3 = {nl: (np.linspace(0, RPK3[nl], 200001), np.linspace(RPK3[nl], 80, 400001))
        for nl in ((2, 1), (3, 2))}


def radii3_fast(n, l, q):
    """radii3 by interpolation on the two monotonic branches (for the probability integrals)."""
    if (n, l) == (1, 0):
        return radii3(n, l, q)
    g_in, g_out = _RG3[(n, l)]
    return (np.interp(q, R(n, l, g_in), g_in),
            np.interp(q, R(n, l, g_out)[::-1], g_out[::-1]))


def enclosed3(name, c):
    """Probability inside the surface |psi| = c (integral over directions of the radial part)."""
    n, l = NL3[name]
    if name == "3dxy":          # by symmetry: theta in [0, pi/2], phi in [0, pi/4], times 16
        th, ph = np.linspace(0, math.pi / 2, 1201), np.linspace(0, math.pi / 4, 601)
        TH, PH = np.meshgrid(th, ph, indexing="ij")
    else:
        TH = np.linspace(0, math.pi, 40001)
        PH = np.zeros_like(TH)
    A = np.abs(ang3(name, sph(TH, PH)))
    Rmax = 2.0 if (n, l) == (1, 0) else float(R(n, l, RPK3[(n, l)]))
    ok = A * Rmax > c
    q = np.where(ok, c / np.where(A > 0, A, 1), Rmax)
    rin, rout = radii3_fast(n, l, np.minimum(q, Rmax))
    f = np.where(ok, A * A * (Fcum(n, l, rout) - Fcum(n, l, rin)), 0) * np.sin(TH)
    if name == "3dxy":
        return 16 * np.trapezoid(np.trapezoid(f, th, axis=0), ph)
    return 2 * math.pi * np.trapezoid(f, TH)


# the integral returns 1 when the surface shrinks to nothing (c -> 0)
for _nm in ("1s", "2pz", "3dz2", "3dxy"):
    assert abs(enclosed3(_nm, 1e-9) - 1) < 1e-5, (_nm, enclosed3(_nm, 1e-9))


C3D = {}
for _nm in ("1s", "2pz", "3dz2", "3dxy"):
    _lo, _hi = 1e-6, 0.6
    for _ in range(40):
        _mid = math.sqrt(_lo * _hi)
        _lo, _hi = (_mid, _hi) if enclosed3(_nm, _mid) > FRAC else (_lo, _mid)
    C3D[_nm] = math.sqrt(_lo * _hi)
R1S3 = -math.log(C3D["1s"] * math.sqrt(4 * math.pi) / 2)             # radius of the 1s sphere
assert abs(float(Fcum(1, 0, R1S3)) - FRAC) < 1e-6                  # 2.66 a_0, as the text
assert sig(R1S3, 3) == dict(val.items)["s172-bs-1s"]
for _nm in ("2pz", "3dz2", "3dxy"):                      # agrees with the grid of Figure 3
    assert abs(C3D[_nm] / THR[_nm] - 1) < 0.01, (_nm, C3D[_nm], THR[_nm])


def lobe3(name, c, axis, sgn, nb=72, ns=30):
    """Closed surface of one lobe around the direction axis, grid (2 ns + 1, nb + 1, 3)."""
    n, l = NL3[name]
    Rmax = float(R(n, l, RPK3[(n, l)]))
    u = np.asarray(axis, float) / np.linalg.norm(axis)
    t = np.array([0.0, 0.0, 1.0]) if abs(u[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    e1 = np.cross(u, t)
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(u, e1)
    beta = np.linspace(0, 2 * math.pi, nb + 1)

    def dirs(al, be):
        return (np.cos(al)[..., None] * u + np.sin(al)[..., None]
                * (np.cos(be)[..., None] * e1 + np.sin(be)[..., None] * e2))
    lo_a, hi_a = np.zeros_like(beta), np.full_like(beta, math.pi / 2)   # edge of the lobe
    for _ in range(50):
        mid = (lo_a + hi_a) / 2
        ok = sgn * ang3(name, dirs(mid, beta)) * Rmax >= c
        lo_a, hi_a = np.where(ok, mid, lo_a), np.where(ok, hi_a, mid)
    s = np.linspace(0, 1, ns + 1)
    al = lo_a[None, :] * np.sin(math.pi * s / 2)[:, None]               # points crowd at the edge
    D = dirs(al, np.broadcast_to(beta, al.shape))
    q = np.minimum(c / (sgn * ang3(name, D)), Rmax)
    rin, rout = radii3(n, l, q)
    rc = np.concatenate([rout, rin[::-1][1:]], 0)
    Dc = np.concatenate([D, D[::-1][1:]], 0)
    return rc[..., None] * Dc


def ring3(c, nphi=72, nt=30):
    """The negative ring of 3d_z2 around the xy plane, a closed surface of revolution."""
    Rmax = float(R(3, 2, 6.0))
    k = math.sqrt(5 / (16 * math.pi))
    cos2 = (1 - c / (k * Rmax)) / 3                                    # edge: -A Rmax = c
    half = math.pi / 2 - math.acos(math.sqrt(cos2))
    t = np.linspace(0, 1, nt + 1)
    th = math.pi / 2 - half * np.cos(math.pi * t)
    ph = np.linspace(0, 2 * math.pi, nphi + 1)
    TH, PH = np.meshgrid(th, ph, indexing="ij")
    D = sph(TH, PH)
    q = np.minimum(c / (-ang3("3dz2", D)), Rmax)
    rin, rout = radii3(3, 2, q)
    rc = np.concatenate([rout, rin[::-1][1:]], 0)
    Dc = np.concatenate([D, D[::-1][1:]], 0)
    return rc[..., None] * Dc


def sphere3(r0, nt=36, nphi=72):
    TH, PH = np.meshgrid(np.linspace(0, math.pi, nt + 1), np.linspace(0, 2 * math.pi, nphi + 1),
                         indexing="ij")
    return r0 * sph(TH, PH)


S3 = 1 / math.sqrt(2)
SURF = {
    "1s": [(sphere3(R1S3), +1)],
    "2pz": [(lobe3("2pz", C3D["2pz"], (0, 0, 1), +1), +1),
            (lobe3("2pz", C3D["2pz"], (0, 0, -1), -1), -1)],
    "3dz2": [(lobe3("3dz2", C3D["3dz2"], (0, 0, 1), +1), +1),
             (lobe3("3dz2", C3D["3dz2"], (0, 0, -1), +1), +1),
             (ring3(C3D["3dz2"]), -1)],
    "3dxy": [(lobe3("3dxy", C3D["3dxy"], (S3, S3, 0), +1), +1),
             (lobe3("3dxy", C3D["3dxy"], (-S3, -S3, 0), +1), +1),
             (lobe3("3dxy", C3D["3dxy"], (S3, -S3, 0), -1), -1),
             (lobe3("3dxy", C3D["3dxy"], (-S3, S3, 0), -1), -1)],
}
# every point of every surface has |psi| = c
for _nm, _lobes in SURF.items():
    for _pts3, _sg in _lobes:
        _p = _pts3.reshape(-1, 3)
        _r = np.linalg.norm(_p, axis=1)
        _v = R(*NL3[_nm], _r) * ang3(_nm, _p / _r[:, None])
        assert np.allclose(_sg * _v, C3D[_nm], rtol=2e-6), _nm
REACH3 = {k: max(float(np.linalg.norm(p, axis=-1).max()) for p, _ in v) for k, v in SURF.items()}
print("C3D", C3D, "THR", THR, "reach", REACH3)

# 3p_z and 4f_xyz, the two panels added in version 2.1.1 (OS, 2026-11-25; approved test render
# work/v2/samples/fig17_6_test/, version 3). The same ray-by-ray method, extended to a radial node:
# |R| is split into its monotonic branches between nodes ("humps"), each hump gives one closed
# surface per lobe, and c is solved from the probability enclosed (radial integrals on a grid).
_RGX = np.linspace(0, 120, 1_200_001)
for _nl in ((3, 1), (4, 3)):
    assert abs(np.trapezoid(_RGX ** 2 * R(*_nl, _RGX) ** 2, _RGX) - 1) < 1e-8      # normalized


def ang_x(name, d):
    """Real angular factors of 3p_z and 4f_xyz; d is a unit vector (last axis)."""
    if name == "3pz":
        return math.sqrt(3 / (4 * math.pi)) * d[..., 2]
    return math.sqrt(105 / (4 * math.pi)) * d[..., 0] * d[..., 1] * d[..., 2]      # 4f_xyz


def humps_x(nl, nodes, rmax=120.0):
    """Monotonic branches of |R| between radial nodes: (rising grid, falling grid, |R| peak, sign)."""
    edges = [0.0] + list(nodes) + [rmax]
    out = []
    for a, b in zip(edges[:-1], edges[1:]):
        g = np.linspace(a, b, 400001)
        v = R(*nl, g)
        k = int(np.argmax(np.abs(v)))
        out.append((g[:k + 1], g[k:], float(abs(v[k])), float(np.sign(v[k])), nl))
    return out


def radii_x(h, q):
    """Inner and outer radius where |R| = q on the hump h."""
    g_up, g_dn, _, _, nl = h
    return (np.interp(q, np.abs(R(*nl, g_up)), g_up),
            np.interp(q, np.abs(R(*nl, g_dn))[::-1], g_dn[::-1]))


def fcum_x(nl):
    """Probability within r (trapezoid rule on the fine grid)."""
    f = _RGX ** 2 * R(*nl, _RGX) ** 2
    cum = np.concatenate([[0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(_RGX))])
    return lambda r: np.interp(r, _RGX, cum)


def enclosed_x(name, H, c):
    F = fcum_x(H[0][4])
    if name == "4fxyz":         # one octant times 8
        th, ph = np.linspace(0, math.pi / 2, 801), np.linspace(0, math.pi / 2, 801)
        TH, PH = np.meshgrid(th, ph, indexing="ij")
    else:
        TH = np.linspace(0, math.pi, 40001)
        PH = np.zeros_like(TH)
    A = np.abs(ang_x(name, sph(TH, PH)))
    tot = np.zeros_like(A)
    for h in H:
        ok = A * h[2] > c
        q = np.where(ok, c / np.where(A > 0, A, 1), h[2])
        a, b = radii_x(h, np.minimum(q, h[2]))
        tot += np.where(ok, A * A * (F(b) - F(a)), 0)
    f = tot * np.sin(TH)
    if name == "4fxyz":
        return 8 * np.trapezoid(np.trapezoid(f, th, axis=0), ph)
    return 2 * math.pi * np.trapezoid(f, TH)


def solve_x(name, H):
    assert abs(enclosed_x(name, H, 1e-12) - 1) < 1e-4
    lo_, hi_ = 1e-7, 0.5
    for _ in range(45):
        m_ = math.sqrt(lo_ * hi_)
        lo_, hi_ = (m_, hi_) if enclosed_x(name, H, m_) > FRAC else (lo_, m_)
    return math.sqrt(lo_ * hi_)


def lobe_x(name, h, c, axis, amax, nb=96, ns=36):
    """Closed surface of the lobe of hump h around axis; returns (grid, sign of psi)."""
    u = np.asarray(axis, float) / np.linalg.norm(axis)
    t = np.array([0.0, 0.0, 1.0]) if abs(u[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    e1 = np.cross(u, t)
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(u, e1)
    beta = np.linspace(0, 2 * math.pi, nb + 1)

    def dirs(al, be):
        return (np.cos(al)[..., None] * u + np.sin(al)[..., None]
                * (np.cos(be)[..., None] * e1 + np.sin(be)[..., None] * e2))
    sA = 1.0 if ang_x(name, u[None])[0] > 0 else -1.0
    lo_, hi_ = np.zeros_like(beta), np.full_like(beta, amax)
    for _ in range(50):
        m_ = (lo_ + hi_) / 2
        ok = sA * ang_x(name, dirs(m_, beta)) * h[2] >= c
        lo_, hi_ = np.where(ok, m_, lo_), np.where(ok, hi_, m_)
    s = np.linspace(0, 1, ns + 1)
    al = lo_[None, :] * np.sin(math.pi * s / 2)[:, None]
    D = dirs(al, np.broadcast_to(beta, al.shape))
    q = np.minimum(c / (sA * ang_x(name, D)), h[2])
    a, b = radii_x(h, q)
    rc = np.concatenate([b, a[::-1][1:]], 0)
    Dc = np.concatenate([D, D[::-1][1:]], 0)
    return rc[..., None] * Dc, int(sA * h[3])


NODE3P = 6.0                                     # radial node of 3p at rho = 6 (Table, text)
assert abs(float(R(3, 1, NODE3P))) < 1e-15
H3P = humps_x((3, 1), [NODE3P])
H4F = humps_x((4, 3), [])
C3D["3pz"] = solve_x("3pz", H3P)
C3D["4fxyz"] = solve_x("4fxyz", H4F)
SURF["3pz"] = [lobe_x("3pz", h, C3D["3pz"], ax_, math.pi / 2)
               for h in H3P if h[2] > C3D["3pz"] for ax_ in ((0, 0, 1), (0, 0, -1))]
assert len(SURF["3pz"]) == 4                     # two inner and two outer lobes
AM4F = math.acos(1 / math.sqrt(3))               # the lobe axes of 4f_xyz point to cube corners
SURF["4fxyz"] = [lobe_x("4fxyz", H4F[0], C3D["4fxyz"], (sx, sy, sz), AM4F)
                 for sx in (1, -1) for sy in (1, -1) for sz in (1, -1)]
for _nm, _nl in (("3pz", (3, 1)), ("4fxyz", (4, 3))):
    for _g, _sg in SURF[_nm]:                    # every point of every surface has |psi| = c
        _p = _g.reshape(-1, 3)
        _r = np.linalg.norm(_p, axis=1)
        _v = R(*_nl, _r) * ang_x(_nm, _p / _r[:, None])
        assert np.allclose(_sg * _v, C3D[_nm], rtol=1e-4), _nm
    for _g, _sg in SURF[_nm]:                    # sign of psi: z for 3p_z (minus beyond the node)
        _c = _g.reshape(-1, 3).mean(axis=0)
        _sgn_ang = np.sign(_c[2]) if _nm == "3pz" else np.sign(_c[0] * _c[1] * _c[2])
        _outer = np.linalg.norm(_g, axis=-1).max() > NODE3P
        assert _sg == (_sgn_ang * (-1 if (_nm == "3pz" and _outer) else 1))
    REACH3[_nm] = max(float(np.linalg.norm(g_, axis=-1).max()) for g_, _ in SURF[_nm])
REACH3P_IN = max(float(np.linalg.norm(g_, axis=-1).max()) for g_, _ in SURF["3pz"]
                 if np.linalg.norm(g_, axis=-1).max() < NODE3P)
assert REACH3P_IN < NODE3P < min(float(np.linalg.norm(g_, axis=-1).min()) for g_, _ in SURF["3pz"]
                                 if np.linalg.norm(g_, axis=-1).max() > NODE3P)
print("3pz, 4fxyz: c", C3D["3pz"], C3D["4fxyz"], "reach", REACH3["3pz"], REACH3["4fxyz"],
      "inner 3p", REACH3P_IN)

AZIM3 = -45.0                                            # one azimuth for all six panels
# elevations: 1s, 2p_z and 3p_z level with the nodal plane (6 degrees; OS, 2026-11-25), 3d_z2 and
# 4f_xyz from a little above, 3d_xy from above its plane
ELEV3 = {"1s": 6.0, "2pz": 6.0, "3pz": 6.0, "3dz2": 20.0, "3dxy": 50.0, "4fxyz": 22.0}
CUT3 = {"3pz": lambda cen: (cen[:, 0] > 0) & (cen[:, 1] < 0)}   # front quarter, toward the viewer
COL3 = {+1: np.array(to_rgb(GOLD)), -1: np.array(to_rgb(BLUE))}   # light positive, dark negative


def view3(elev):
    """Unit vector toward the viewer and a light from the upper left, in front of the viewer."""
    e, a = math.radians(elev), math.radians(AZIM3)
    v = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    up = np.array([0.0, 0.0, 1.0]) - v[2] * v
    up /= np.linalg.norm(up)
    light = v + 0.7 * up + 0.6 * np.cross(up, v)
    return v, light / np.linalg.norm(light)


def quads3(grid, sgn, light):
    """Shaded quadrilaterals of a surface grid (Lambert shading, two-sided)."""
    a, b = grid[:-1, :-1], grid[1:, :-1]
    cc, d = grid[1:, 1:], grid[:-1, 1:]
    polys = np.stack([a, b, cc, d], axis=-2).reshape(-1, 4, 3)
    nrm = np.cross(cc - a, d - b).reshape(-1, 3)
    ln = np.linalg.norm(nrm, axis=1)
    cen = polys.mean(axis=1)
    nrm = np.where(ln[:, None] > 1e-12, nrm / np.where(ln > 1e-12, ln, 1)[:, None],
                   cen / np.linalg.norm(cen, axis=1)[:, None])
    shade = 0.5 + 0.5 * np.abs(nrm @ light)
    cols = np.clip(COL3[sgn][None, :] * shade[:, None], 0, 1)
    return polys, cols


def mid3(name, u, sgn, frac=0.5):
    """Point of a lobe along the direction u, the fraction frac of the way from its inner to its
    outer radius (for the sign labels)."""
    u = np.asarray(u, float) / np.linalg.norm(u)
    q = C3D[name] / (sgn * float(ang3(name, u)))
    rin, rout = radii3(*NL3[name], np.array([q]))
    return (rin[0] + frac * (rout[0] - rin[0])) * u


def mark_x(name, u, hump, frac=0.5):
    """Point of a 3p_z or 4f_xyz lobe along u, frac of the way from its inner to its outer radius."""
    u = np.asarray(u, float) / np.linalg.norm(u)
    h = (H3P if name == "3pz" else H4F)[hump]
    a, b = radii_x(h, np.array([C3D[name] / abs(float(ang_x(name, u[None])[0]))]))
    return (a[0] + frac * (b[0] - a[0])) * u


# axis half-lengths per panel (plotting choice: well beyond the reach of each surface)
AX3 = {"1s": 4.5, "2pz": 15.0, "3pz": 32.0, "3dz2": 30.0, "3dxy": 30.0, "4fxyz": 45.0}
for _k in AX3:
    assert AX3[_k] > 1.5 * REACH3[_k], (_k, REACH3[_k])
PAN3 = [("1s", "1s"), ("2pz", r"2p$_z$"), ("3pz", r"3p$_z$, cut open"), ("3dz2", r"3d$_{z^2}$"),
        ("3dxy", r"3d$_{xy}$"), ("4fxyz", r"4f$_{xyz}$")]
fig = plt.figure(figsize=(3.25, 4.875))
for i, (name, title) in enumerate(PAN3):
    col, row = i % 2, i // 2
    ax = fig.add_axes([0.5 * col - 0.03, (2 - row) / 3 - 0.013, 0.56, 0.36], projection="3d")
    ax.computed_zorder = False
    L = AX3[name]
    vview, light = view3(ELEV3[name])
    polys, cols = [], []
    for grid, sgn in SURF[name]:
        p_, c_ = quads3(grid, sgn, light)
        if name in CUT3:                         # 3p_z: the front quarter cut away
            keep = ~CUT3[name](p_.mean(axis=1))
            p_, c_ = p_[keep], c_[keep]
        polys.append(p_)
        cols.append(c_)
    pc = Poly3DCollection(np.concatenate(polys), facecolors=np.concatenate(cols),
                          edgecolors=np.concatenate(cols), linewidths=0.15, zorder=2)
    pc.set_rasterized(True)
    # axis lines first (zorder 1), so a lobe hides the part behind or inside it
    for vec, lab in (((1, 0, 0), "x"), ((0, 1, 0), "y"), ((0, 0, 1), "z")):
        vv = np.array(vec, float) * L
        ax.plot([-vv[0], vv[0]], [-vv[1], vv[1]], [-vv[2], vv[2]], color=SLATEB, lw=0.6,
                zorder=1)
        ax.text(*(1.1 * vv), f"${lab}$", color=SLATE, ha="center", va="center", fontsize=8,
                zorder=4)
    ax.add_collection3d(pc)
    # the sign of psi on each lobe, so that the figure does not rely on color
    if name == "1s":
        marks = [(np.zeros(3), +1)]
    elif name == "2pz":
        marks = [(mid3(name, (0, 0, 1), +1), +1), (mid3(name, (0, 0, -1), -1), -1)]
    elif name == "3pz":                          # inner lobes, then the outer ones beyond the node
        marks = [(mark_x(name, (0, 0, 1), 0), +1), (mark_x(name, (0, 0, -1), 0), -1),
                 (mark_x(name, (0, 0, 1), 1, 0.35), -1), (mark_x(name, (0, 0, -1), 1, 0.35), +1)]
    elif name == "3dz2":
        hor = np.array([vview[0], vview[1], 0.0])
        marks = [(mid3(name, (0, 0, 1), +1), +1), (mid3(name, (0, 0, -1), +1, 0.72), +1),
                 (mid3(name, hor, -1), -1)]     # the lower label below the ring
    elif name == "3dxy":
        marks = [(mid3(name, (S3 * a_, S3 * b_, 0), a_ * b_), a_ * b_)
                 for a_ in (1, -1) for b_ in (1, -1)]
    else:                                        # 4f_xyz: the lobes that face the viewer
        marks = [(mark_x(name, (sx, sy, sz), 0), sx * sy * sz)
                 for sx in (1, -1) for sy in (1, -1) for sz in (1, -1)
                 if np.array([sx, sy, sz], float) @ vview > 0]
    for pt, sgn in marks:
        ax.text(*pt, "+" if sgn > 0 else "−", color=SLATE if sgn > 0 else "white",
                ha="center", va="center", fontsize=9, fontweight="bold", zorder=5)
    lim = 0.74 * L
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(-lim, lim)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=ELEV3[name], azim=AZIM3)
    ax.set_axis_off()
    ax.text2D(0.08, 0.92, title, transform=ax.transAxes, ha="left", va="top", fontsize=8.5)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, f"ch17_02_orb3d.{ext}"), dpi=400)
plt.close(fig)


def ray3(name, theta_deg, phi_deg):
    """Sign of psi and the inner and outer radius of the surface along one direction."""
    d = sph(np.radians(theta_deg), np.radians(phi_deg))
    a = float(ang3(name, d))
    n, l = NL3[name]
    rmax = 2.0 if (n, l) == (1, 0) else float(R(n, l, RPK3[(n, l)]))
    if abs(a) < 1e-12:
        return "0 (node)", None, None
    sg = "+" if a > 0 else "−"
    if abs(a) * rmax < C3D[name]:
        return sg, None, None
    rin, rout = radii3(n, l, np.array([C3D[name] / abs(a)]))
    return sg, float(rin[0]), float(rout[0])


def ray_x(name, theta_deg, phi_deg, hump):
    """ray3 for one hump (lobe shell) of 3p_z or 4f_xyz."""
    d = sph(np.radians(theta_deg), np.radians(phi_deg))
    h = (H3P if name == "3pz" else H4F)[hump]
    a = float(ang_x(name, d))
    if abs(a) < 1e-12:
        return "0 (node)", None, None
    sg = "+" if a * h[3] > 0 else "−"
    if abs(a) * h[2] < C3D[name]:
        return sg, None, None
    ri, ro = radii_x(h, np.array([C3D[name] / abs(a)]))
    return sg, float(ri[0]), float(ro[0])


CONE3 = math.degrees(math.acos(1 / math.sqrt(3)))           # nodal cone of 3d_z2, 54.7 degrees
RAYS3 = ([("1s", 0, 0)] + [("2pz", t, 0) for t in (0, 30, 60, 80, 90, 180)]
         + [("3pz", t, 0, k) for k in (0, 1) for t in (0, 30, 60, 90, 180)]
         + [("3dz2", t, 0) for t in (0, 30, 50, CONE3, 60, 90)]
         + [("3dxy", 90, p) for p in (45, 30, 15, 0)] + [("3dxy", t, 45) for t in (60, 30)]
         + [("4fxyz", t, p, 0) for t, p in ((CONE3, 45), (30, 45), (CONE3, 20), (90, 45),
                                             (CONE3, 135), (180 - CONE3, 45))])
NAME3 = {"1s": "1s", "2pz": "2p z", "3dz2": "3d z²", "3dxy": "3d xy",
         ("3pz", 0): "3p z, inner lobe", ("3pz", 1): "3p z, outer lobe", ("4fxyz", 0): "4f xyz"}
with open(os.path.join(FIG, "ch17_02_orb3d.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Orbital", "Polar angle θ (degrees)", "Azimuth φ (degrees)", "Sign of ψ",
                "Inner radius, r/a0", "Outer radius, r/a0"])
    for ray in RAYS3:
        nm, t, p = ray[:3]
        sg, ri, ro = ray3(nm, t, p) if len(ray) == 3 else ray_x(*ray)
        t_txt = f"{t:.1f}" if abs(t - round(t)) > 1e-9 else f"{t:.0f}"   # the cone, 54.7
        w.writerow([NAME3[nm if len(ray) == 3 else (nm, ray[3])], t_txt, f"{p:.0f}", sg,
                    "none" if ri is None else f"{ri:.2f}", "none" if ro is None else f"{ro:.2f}"])
# reach of the lobes along their axes, for the long description
reach3 = {"2pz": ray3("2pz", 0, 0)[2], "3dz2-z": ray3("3dz2", 0, 0)[2],
          "3dz2-ring": ray3("3dz2", 90, 0)[2], "3dxy": ray3("3dxy", 90, 45)[2]}
assert sig(reach3["2pz"], 2) == dict(val.items)["s172-bs-2p"]   # as the text prints it (Figure 3)
assert sig(R1S3, 3) == dict(val.items)["s172-bs-1s"]
val.add("s172-f4-ax-1s", f"{AX3['1s']:g}")                   # axis lines, in a_0 (plotting choice)
val.add("s172-f4-ax-2p", f"{AX3['2pz']:g}")
val.add("s172-f4-ax-3d", f"{AX3['3dz2']:g}")
assert AX3["3dz2"] == AX3["3dxy"]
val.add("s172-f4-ax-3p", f"{AX3['3pz']:g}")
val.add("s172-f4-ax-4f", f"{AX3['4fxyz']:g}")
reach3["3pz-in"] = ray_x("3pz", 0, 0, 0)[2]                 # inner lobe of 3p_z along z
reach3["3pz-out"] = ray_x("3pz", 0, 0, 1)[2]                # outer lobe of 3p_z along z
assert abs(reach3["3pz-in"] - REACH3P_IN) < 0.05 and abs(reach3["3pz-out"] - REACH3["3pz"]) < 0.05
reach3["4f"] = ray_x("4fxyz", CONE3, 45, 0)[2]              # along a lobe axis (a cube diagonal)
assert abs(reach3["4f"] - REACH3["4fxyz"]) < 0.1
val.add("s172-f4-alt", (
    "Three-dimensional boundary surfaces of 1s, 2p z, 3p z (cut open), 3d z squared, 3d xy, and "
    "4f xyz; gaps between lobes mark nodes."))
val.add("s172-f4-long", (
    "Six panels show the surfaces "
    f"of constant absolute psi enclosing {100 * FRAC:.0f} percent of the probability; light lobes, "
    "marked plus, are positive, dark lobes, marked minus, negative. Distances are in Bohr radii. "
    f"1s: a sphere of radius {sig(R1S3, 3)}. 2p z: a positive lobe above and a negative lobe below "
    f"the nodal xy plane, reaching {sig(reach3['2pz'], 2)}. 3p z, front quarter cut away: in each "
    f"half a small inner lobe, reaching {sig(reach3['3pz-in'], 2)}, inside a bowl-shaped outer lobe "
    f"of opposite sign, reaching {sig(reach3['3pz-out'], 2)}, beyond the nodal sphere of radius "
    f"{NODE3P:g}. 3d z squared: positive lobes along z, reaching {sig(reach3['3dz2-z'], 2)}, a "
    f"negative ring, reaching {sig(reach3['3dz2-ring'], 2)}, and nodal cones at {sig(CONE3, 3)} "
    "degrees from z between them. 3d xy, seen from above: four lobes between the axes, "
    "alternating in sign, reaching "
    f"{sig(reach3['3dxy'], 2)}. 4f xyz: eight lobes toward the cube corners, reaching "
    f"{sig(reach3['4f'], 2)}, alternating in sign across the nodal planes xy, yz, and xz."))

for key in ("s172-f1-alt", "s172-f2-alt", "s172-f3-alt", "s172-f4-alt"):
    assert len(dict(val.items)[key]) <= 155, (key, len(dict(val.items)[key]))
for key in ("s172-f1-long", "s172-f2-long", "s172-f3-long", "s172-f4-long"):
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
