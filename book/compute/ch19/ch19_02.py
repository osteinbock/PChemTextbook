"""Section 19.2 One electron, two nuclei: the LCAO method. Every number, both figures and their
data, the Practice items, Challenges and solutions.

Writes compute/out/ch19_02.tex (\\opchemsetval lines, read by \\val{s192-...}) and
figures/ch19_02_curves.{pdf,svg,csv}, figures/ch19_02_orbitals.{pdf,svg,csv}.

Registry inputs
- constants: E_h, a_0, e, N_A, h, c
- species.H2+.hf_calc_cccbdb (CCCBDB one-electron HF energies and distances; for one electron the
  method is exact within its set of functions)
- species.H2+.diatomic_constants_X_huber_herzberg (omega_e, omega_e x_e, r_e)
- species.H2.ionization_energy_cccbdb, atomic_data.ionization_energies_asd (H),
  species.H.dHf_0_g_cccbdb (D_0(H2) = 2 dHf_0(H), Section 19.1's quantity, recomputed here)
- species.H2.diatomic_constants_X_huber_herzberg (r_e of H2, for one comparison)

Registry flags (work/ch19/flags_registry.json) and how this script handles them
- N9 (H2+ r_e and D_0): the WebBook's note 9 states that D_0(H2+) is derived from D_0(H2) and
  IE(H2), the cycle used here; note 7 gives a theoretical r_e of 1.0569 angstrom, so the
  spectroscopic 1.052 angstrom is quoted only to 0.01 angstrom (105 pm, as the registry note asks)
  and the curves are compared with the database's Born-Oppenheimer minimum (1.057 angstrom).
- N4 (reduced mass from a nuclide mass): no reduced mass is used since the editor replaced the
  curvature Challenge with one on the Coulomb integral (2026-11-15).
- N1, N2, N3, N5, N6, N7, N8, N10 concern values this section does not use.

The model (atomic units in the script only: lengths in a_0, energies in E_h)
Unscaled hydrogen 1s orbitals phi = pi^(-1/2) exp(-r) on nuclei A and B, rho = R/a_0, electronic
Hamiltonian H = -(1/2) nabla^2 - 1/r_A - 1/r_B (no nuclear repulsion). Closed forms:
  S = exp(-rho) (1 + rho + rho^2/3)                       (overlap)
  j = (1/rho) [1 - (1 + rho) exp(-2 rho)]                 (<phi_A| 1/r_B |phi_A>)
  k = (1 + rho) exp(-rho)                                 (<phi_A| 1/r_A |phi_B>)
  alpha = E_1s - j,   beta = E_1s S - k,   E_1s = -1/2
  E_pm = (alpha +- beta)/(1 +- S),   V_pm(R) = E_pm + 1/rho
With the 1s exponent zeta varied (phi = (zeta^3/pi)^(1/2) exp(-zeta r), w = zeta rho; the scaled
orbital is the 1s orbital of a nuclear charge zeta, so -(1/2)nabla^2 phi_B = (-zeta^2/2 + zeta/r_B) phi_B):
  S = S(w),  <phi_A|1/r_B|phi_A> = zeta j(w),  <phi_A|1/r_A|phi_B> = <phi_A|1/r_B|phi_B> = zeta k(w)
  alpha = zeta^2/2 - zeta - zeta j(w),   beta = -zeta^2 S/2 + zeta (zeta - 2) k(w)
(zeta = 1 returns the unscaled forms). Every closed form, including the kinetic cross term, is
checked below against a numerical integration in elliptic coordinates.
"""
import csv
import math
import os
import sys

import numpy as np
from scipy.optimize import minimize, minimize_scalar
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

val = Values("ch19_02")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"
DASHES = ["-", (0, (5, 2)), (0, (6, 2, 1.5, 2)), (0, (1.2, 1.6))]

# ---------------------------------------------------------------------------------------
# Constants and unit conversions
# ---------------------------------------------------------------------------------------
E_h = const("E_h")            # J
a_0 = const("a_0")            # m
e = const("e")                # C
N_A = const("N_A")            # mol-1
h = const("h")
c = const("c")                # m s-1
EH_EV = E_h / e               # 27.211386... eV
EV_KJ = e * N_A / 1000        # kJ mol-1 per eV
EH_KJ = E_h * N_A / 1000      # kJ mol-1 per E_h
A0_PM = a_0 * 1e12            # pm per a_0
CM_EV = h * c * 100 / e       # eV per cm-1


def fx(x, d):
    """x rounded to d decimal places with the shared sig() (half up); '-' becomes a minus sign
    in LaTeX math and in siunitx. The value is first cleared of float noise (round to d + 8
    places), so that a printed step such as -0.5 x 0.3485 - 0.1991 = -0.37335 rounds half up as a
    student rounds it (editor, flag N7)."""
    x = round(x, d + 8)
    if x == 0 or math.floor(math.log10(abs(x))) + 1 + d < 1:
        return "0" if d == 0 else "0." + "0" * d
    return sig(x, math.floor(math.log10(abs(x))) + 1 + d)


def rnd(x, d):
    """The printed value of x (d decimal places, rounded half up by sig()), as a float, so that
    printed steps are computed from printed inputs."""
    return float(fx(x, d))


def neg(s):
    """A negative number string for running text and alt text: Unicode minus sign."""
    return s.replace("-", "−")


val.add("s192-Eh-eV", fx(EH_EV, 3))                 # 27.211
val.add("s192-a0-pm", fx(A0_PM, 2))                 # 52.92
val.add("s192-ev-kj", fx(EV_KJ, 3))                 # 96.485
EH_EV3 = rnd(EH_EV, 3)                            # the printed conversion, used in worked steps

# ---------------------------------------------------------------------------------------
# The integrals: closed forms and their numerical check
# ---------------------------------------------------------------------------------------


def closed(z, R):
    w = z * R
    S = math.exp(-w) * (1 + w + w * w / 3)
    j = (1 / w) * (1 - (1 + w) * math.exp(-2 * w))
    k = (1 + w) * math.exp(-w)
    return S, j, k


def lcao(R, z=1.0):
    """alpha, beta, S, E+, E-, V+, V- (E_h; R in a_0) for 1s orbitals of exponent z."""
    S, j, k = closed(z, R)
    al = z * z / 2 - z - z * j
    be = -z * z * S / 2 + z * (z - 2) * k
    Ep, Em = (al + be) / (1 + S), (al - be) / (1 - S)
    return dict(S=S, j=j, k=k, al=al, be=be, Ep=Ep, Em=Em, Vp=Ep + 1 / R, Vm=Em + 1 / R)


def numeric(z, R, n=300):
    """S, j, k, the kinetic cross term and the norm by Gauss-Legendre quadrature in elliptic
    coordinates mu = (r_A + r_B)/R, nu = (r_A - r_B)/R, dtau = (R^3/8)(mu^2 - nu^2) dmu dnu dphi."""
    xm, wm = np.polynomial.legendre.leggauss(n)
    L = 60.0 / (z * R)
    mu, wmu = 1 + (xm + 1) * L / 2, wm * L / 2
    nu, wnu = np.polynomial.legendre.leggauss(n)
    M, N = np.meshgrid(mu, nu, indexing="ij")
    W = np.outer(wmu, wnu) * (R**3 / 8) * (M**2 - N**2) * 2 * np.pi
    rA, rB = R * (M + N) / 2, R * (M - N) / 2
    pA = math.sqrt(z**3 / math.pi) * np.exp(-z * rA)
    pB = math.sqrt(z**3 / math.pi) * np.exp(-z * rB)
    cos = (rA**2 + rB**2 - R**2) / (2 * rA * rB)        # angle between r_A and r_B
    S = np.sum(W * pA * pB)
    j = np.sum(W * pA**2 / rB) / z
    k = np.sum(W * pA * pB / rA) / z
    T_AB = 0.5 * z * z * np.sum(W * pA * pB * cos)      # (1/2) integral grad phi_A . grad phi_B
    return S, j, k, T_AB, np.sum(W * pA**2)


for z_chk, R_chk in [(1.0, 0.5), (1.0, 2.0), (1.0, 3.0), (1.24, 2.0), (1.5, 4.0)]:
    Sc, jc, kc = closed(z_chk, R_chk)
    Sn, jn, kn, Tn, nn = numeric(z_chk, R_chk)
    assert abs(nn - 1) < 1e-9 and abs(Sc - Sn) < 1e-9 and abs(jc - jn) < 1e-9 and abs(kc - kn) < 1e-9
    # beta from the kinetic cross term and both attractions, against the closed form
    assert abs((Tn - 2 * z_chk * kn) - lcao(R_chk, z_chk)["be"]) < 1e-9

# ---------------------------------------------------------------------------------------
# Entry: D_0(H2+) from a thermochemical cycle, against D_0(H2) (Section 19.1's quantity)
# ---------------------------------------------------------------------------------------
dHf0_H = species("H", "dHf_0_g_cccbdb")                 # kJ mol-1, 0 K
D0_H2_kj = 2 * dHf0_H                                   # H2 is the reference state
D0_H2 = D0_H2_kj / EV_KJ                                # eV
IE_H = [r for r in DATA["atomic_data"]["ionization_energies_asd"]["value"]
        if r["spectrum"] == "H I"][0]["IE"]
IE_H2 = species("H2", "ionization_energy_cccbdb")       # eV, printed to 0.001 eV
D0_ion = D0_H2 + IE_H - IE_H2                           # eV
val.add("s192-D0-H2-kj", fx(D0_H2_kj, 1))               # 432.1
val.add("s192-D0-H2-ev", fx(D0_H2, 3))                  # 4.478
val.add("s192-IE-H", fx(IE_H, 3))                       # 13.598
val.add("s192-IE-H2", fx(IE_H2, 3))                     # 15.426
val.add("s192-D0-ev", fx(D0_ion, 3))                    # 2.651
# The cycle's display carries one guard digit in the two well-known terms (IE(H2) is printed
# to 0.001 eV by its source), so that the printed terms add to the printed sum (flag N1):
# 4.4782 + 13.5984 - 15.426 = 2.6506, which rounds to the 2.651 eV of the text.
D0_H2_4, IE_H_4 = rnd(D0_H2, 4), rnd(IE_H, 4)
D0_ion_4 = rnd(D0_H2_4 + IE_H_4 - rnd(IE_H2, 3), 4)
val.add("s192-D0-H2-ev4", fx(D0_H2_4, 4))              # 4.4782
val.add("s192-IE-H4", fx(IE_H_4, 4))                   # 13.5984
val.add("s192-D0-ev4", fx(D0_ion_4, 4))                # 2.6506
assert fx(D0_ion_4, 3) == fx(D0_ion, 3)
val.add("s192-D0-kj", fx(D0_ion_4 * rnd(EV_KJ, 3), 1))   # 255.7
val.add("s192-D0-pct", fx(100 * D0_ion_4 / D0_H2_4, 0))  # 59
r_H2_pm = species("H2", "diatomic_constants_X_huber_herzberg")["r_e"] * 100
val.add("s192-r-H2-pm", fx(r_H2_pm, 2))                 # 74.14, as Sections 15.3 and 19.1 print it

# ---------------------------------------------------------------------------------------
# The database ladder (CCCBDB one-electron HF): D_e = E(H) - E(H2+), E(H) = -1/2 E_h exactly
# for an infinitely heavy nucleus
# ---------------------------------------------------------------------------------------
calc = {row["basis"]: row for row in species("H2+", "hf_calc_cccbdb")}


def De_db(basis):
    return (-0.5 - calc[basis]["E"]) * EH_EV


for key, basis in [("sto", "STO-3G"), ("tz", "cc-pVTZ"), ("aqz", "aug-cc-pVQZ"),
                   ("p631", "6-31G**"), ("dz", "cc-pVDZ")]:
    val.add(f"s192-db-{key}-De", fx(De_db(basis), 3))
    val.add(f"s192-db-{key}-R", fx(calc[basis]['r'] * 100, 0))
    val.add(f"s192-db-{key}-E", fx(calc[basis]["E"], 6))
R_db_pm = calc["aug-cc-pVQZ"]["r"] * 100               # 105.7 pm
val.add("s192-db-aqz-R1", fx(R_db_pm, 1))
De_best = De_db("aug-cc-pVQZ")
# the last step of the ladder, from the printed depths (flag S7)
val.add("s192-db-step-meV", fx((rnd(De_best, 3) - rnd(De_db("cc-pVTZ"), 3)) * 1000, 0))   # 8

# spectroscopic constants: approximate zero-point energy omega_e/2 - omega_e x_e/4
hh = species("H2+", "diatomic_constants_X_huber_herzberg")
zpe_cm = hh["omega_e"] / 2 - hh["omega_e_x_e"] / 4
zpe_ev = zpe_cm * CM_EV
val.add("s192-we", fx(hh["omega_e"], 1))                # 2321.7
val.add("s192-wexe", fx(hh["omega_e_x_e"], 1))          # 66.2
val.add("s192-zpe-cm", fx(zpe_cm, 0))                 # 1144
val.add("s192-zpe-ev", fx(zpe_ev, 3))                   # 0.142
De_meas = rnd(D0_ion, 3) + rnd(zpe_ev, 3)           # printed result from printed inputs
val.add("s192-De-meas", fx(De_meas, 3))                 # 2.793
assert abs(De_meas - (D0_ion + zpe_ev)) < 1.5e-3
assert De_meas > De_best                                # no rung passes the measured value
val.add("s192-re-spec", fx(hh['r_e'] * 100, 0))       # 105 (quoted to 0.01 angstrom, flag N9)
val.add("s192-gap-meV", fx((De_meas - rnd(De_best, 3)) * 1000, 0))   # 3

# ---------------------------------------------------------------------------------------
# The simple LCAO: minimum of the bonding curve; the curve with the exponent varied
# ---------------------------------------------------------------------------------------
res = minimize_scalar(lambda R: lcao(R)["Vp"], bounds=(1.0, 5.0), method="bounded",
                      options={"xatol": 1e-10})
Re_lcao = res.x                                          # a_0
De_lcao = (-0.5 - res.fun) * EH_EV                       # eV
val.add("s192-lcao-Re-a0", fx(Re_lcao, 2))              # 2.49
val.add("s192-lcao-Re-pm", fx(Re_lcao * A0_PM, 0))    # 132
val.add("s192-lcao-De", fx(De_lcao, 3))                 # 1.764
val.add("s192-lcao-De2", fx(De_lcao, 2))                # 1.76
val.add("s192-lcao-pct", fx(100 * De_lcao / De_meas, 0))   # 63

res2 = minimize(lambda p: lcao(p[1], p[0])["Vp"], [1.2, 2.0], method="Nelder-Mead",
                options={"xatol": 1e-10, "fatol": 1e-14})
z_best, Re_z = res2.x
De_z = (-0.5 - res2.fun) * EH_EV
val.add("s192-zeff", fx(z_best, 2))                     # 1.24
val.add("s192-zeff-Re-pm", fx(Re_z * A0_PM, 0))       # 106
val.add("s192-zeff-De", fx(De_z, 3))                    # 2.354
# ladder order: each rung binds less than the next
ladder = [De_lcao, De_db("STO-3G"), De_z, De_db("cc-pVTZ"), De_best, De_meas]
assert all(a < b for a, b in zip(ladder, ladder[1:]))
# total energy against well depth: a small error in the total is a large error in D_e
E_lcao_min = res.fun
E_best = calc["aug-cc-pVQZ"]["E"]
val.add("s192-lcao-Emin", fx(E_lcao_min, 4))            # -0.5648
val.add("s192-db-aqz-E4", fx(E_best, 4))                # -0.6025
val.add("s192-Etot-pct", fx(100 * (E_lcao_min - E_best) / -E_best, 0))     # 6
val.add("s192-De-pct-err", fx(100 * (1 - De_lcao / De_best), 0))          # 37

# the Coulomb integral's extra attraction against the repulsion of the nuclei
for i, R_pm in enumerate((100, 300), 1):
    Rr = R_pm / A0_PM
    att, rep_ = closed(1.0, Rr)[1] * EH_EV, EH_EV / Rr
    val.add(f"s192-att-R{i}", fx(att, 2))
    val.add(f"s192-rep-R{i}", fx(rep_, 2))
    val.add(f"s192-net-R{i}-meV", fx((rep_ - att) * 1000, 1))
    assert rep_ > att

# ---------------------------------------------------------------------------------------
# Overlap in the text: S at 100 pm and 300 pm
# ---------------------------------------------------------------------------------------
for i, R_pm in enumerate((100, 300), 1):
    val.add(f"s192-S-R{i}", str(R_pm))                  # distances chosen for the text
    val.add(f"s192-S-{R_pm}", sig(closed(1.0, R_pm / A0_PM)[0], 2))   # 0.62, 0.060

# beta - alpha S (= j S - k in E_h) is negative at every distance, so E+ < alpha < E-
assert all(lcao(Rg)["be"] - lcao(Rg)["al"] * lcao(Rg)["S"] < 0 for Rg in np.linspace(0.01, 30, 3000))

# asymmetry at the LCAO minimum (misconception box): fall and rise measured from alpha
m = lcao(Re_lcao)
fall, rise = m["al"] - m["Ep"], m["Em"] - m["al"]
val.add("s192-mc-S", fx(m["S"], 2))                     # 0.46
val.add("s192-mc-fac", fx((1 + m["S"]) / (1 - m["S"]), 1))  # 2.7
val.add("s192-mc-fall", fx(fall * EH_EV, 2))            # eV
val.add("s192-mc-rise", fx(rise * EH_EV, 2))
val.add("s192-mc-net", fx(rnd(rise * EH_EV, 2) - rnd(fall * EH_EV, 2), 2))   # printed difference

# ---------------------------------------------------------------------------------------
# Worked example at R = 2.00 a_0 (chosen, close to the database minimum), Your turn at 3.00 a_0
# Every printed step follows from the printed (rounded) values.
# ---------------------------------------------------------------------------------------


def example(R, tag, d=4):
    x = lcao(R)
    S, j, k = rnd(x["S"], d), rnd(x["j"], d), rnd(x["k"], d)
    al = rnd(-0.5 - j, d)
    be = rnd(-0.5 * S - k, d)
    Ep = rnd((al + be) / (1 + S), d)
    Em = rnd((al - be) / (1 - S), d)
    rep = rnd(1 / R, d)
    Vp = rnd(Ep + rep + 0.5, d)          # relative to H + H+ (E_1s = -1/2 E_h)
    Vm = rnd(Em + rep + 0.5, d)
    gap = rnd(Em - Ep, d)
    for printed, exact in [(Ep, x["Ep"]), (Em, x["Em"]), (Vp, x["Vp"] + 0.5), (Vm, x["Vm"] + 0.5)]:
        assert abs(printed - exact) < 2.5 * 10**-d
    out = dict(S=S, j=j, k=k, al=al, be=be, Ep=Ep, Em=Em, rep=rep, Vp=Vp, Vm=Vm, gap=gap,
               fall=rnd(al - Ep, d), rise=rnd(Em - al, d))
    p = f"s192-{tag}-"
    val.add(p + "E1s", fx(-0.5, d))                    # E_1s/E_h = -1/2 exactly (infinite mass)
    val.add(p + "half", fx(0.5, d))
    val.add(p + "R", fx(R, 2))
    val.add(p + "Rpm", fx(R * A0_PM, 0))
    for key in ("S", "j", "k", "al", "be", "Ep", "Em", "rep", "Vp", "Vm", "gap", "fall", "rise"):
        val.add(p + key, fx(out[key], d))
    val.add(p + "S1", fx(1 + S, d))
    val.add(p + "S2", fx(1 - S, d))
    val.add(p + "alpbe", fx(al + be, d))
    val.add(p + "almbe", fx(al - be, d))
    # PC-031, D24: the results in eV and the ratio carry guard digits from the printed integrals
    # S, j, k through to the end and are rounded once (the Your turn printed 3.61 eV from the
    # staged rounding; 3.60 with guard digits). The Example's printed steps give the same values.
    al_f, be_f = -0.5 - j, -0.5 * S - k
    Ep_f, Em_f = (al_f + be_f) / (1 + S), (al_f - be_f) / (1 - S)
    Vp_f, Vm_f = Ep_f + 1 / R + 0.5, Em_f + 1 / R + 0.5
    ev = dict(Vp=fx(Vp_f * EH_EV, 2), Vpa=fx(abs(Vp_f) * EH_EV, 2), Vm=fx(Vm_f * EH_EV, 2),
              gap=fx((Em_f - Ep_f) * EH_EV, 1), ratio=fx((Em_f - al_f) / (al_f - Ep_f), 2))
    if tag == "ex":
        assert ev == dict(Vp=fx(Vp * EH_EV3, 2), Vpa=fx(abs(Vp) * EH_EV3, 2), Vm=fx(Vm * EH_EV3, 2),
                          gap=fx(gap * EH_EV3, 1), ratio=fx(out["rise"] / out["fall"], 2)), ev
    val.add(p + "Vp-ev", ev["Vp"])
    val.add(p + "Vp-ev-abs", ev["Vpa"])                 # magnitude for "lies ... below" (flag N2)
    val.add(p + "Vm-ev", ev["Vm"])
    val.add(p + "gap-ev", ev["gap"])
    val.add(p + "ratio", ev["ratio"])                   # same digits as the factor (N6)
    val.add(p + "fac", fx((1 + S) / (1 - S), 2))
    val.add(p + "Sr", fx(x["S"], 3))
    return out


ex = example(2.0, "ex")
yt = example(3.0, "yt")

# ---------------------------------------------------------------------------------------
# Figure 1: the two potential-energy curves relative to H + H+, in eV against R in pm
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
XMIN, XMAX, YMIN, YMAX = 50, 400, -4.0, 12.0
R_pm_grid = np.linspace(XMIN, XMAX, 721)
Vp_ev = np.array([(lcao(r / A0_PM)["Vp"] + 0.5) * EH_EV for r in R_pm_grid])
Vm_ev = np.array([(lcao(r / A0_PM)["Vm"] + 0.5) * EH_EV for r in R_pm_grid])
assert np.all(np.diff(Vm_ev) < 0)        # the antibonding curve falls toward zero everywhere

fig, ax = plt.subplots(figsize=(3.25, 2.6))
ax.axhline(0, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
ax.plot(R_pm_grid, Vp_ev, color=GARNET, lw=1.4, ls=DASHES[0])
ax.plot(R_pm_grid, Vm_ev, color=BLUE, lw=1.4, ls=DASHES[1])
ax.plot([R_db_pm], [-De_best], "o", color=NAVY, ms=4, zorder=5)
# label beside the point, clear of the bottom ticks (flag B2); named as the text names it (Y19)
ax.text(R_db_pm + 12, -De_best, "large set of functions", fontsize=8, ha="left", va="center",
        color=SLATE)
ax.text(250, -1.05, "bonding", color=GARNET, fontsize=8, ha="center", va="top")
ax.text(175, 4.6, "antibonding", color=BLUE, fontsize=8, ha="left", va="bottom")
ax.set_xlim(XMIN, XMAX)
ax.set_ylim(YMIN, YMAX)
ax.set_xlabel("Internuclear distance, $R$/pm")
ax.set_ylabel("Energy relative to H + H$^+$, $(V-E_\\mathrm{1s})$/eV")   # flag S13
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch19_02_curves." + ext))
if os.environ.get("S192_PNG"):          # preview for the writer's own look at the figure
    fig.savefig(os.path.join(os.environ["S192_PNG"], "s192_curves.png"), dpi=200)
plt.close(fig)

with open(os.path.join(FIG, "ch19_02_curves.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    # PC-837: the plotted point (aug-cc-pVQZ minimum) is a marked row of its own, in its own column
    w.writerow(["Internuclear distance/pm", "Bonding curve/eV", "Antibonding curve/eV",
                "Minimum from a large set of functions/eV"])
    for r in range(50, 401, 25):
        x = lcao(r / A0_PM)
        w.writerow([r, f"{(x['Vp'] + 0.5) * EH_EV:.2f}", f"{(x['Vm'] + 0.5) * EH_EV:.2f}", ""])
    w.writerow([fx(R_db_pm, 1), "", "", f"{-De_best:.2f}"])

# values for the text, caption, alt text and long description
R_cross = [r for r, v in zip(R_pm_grid, Vp_ev) if v < 0][0]     # bonding curve crosses zero
V50p = (lcao(50 / A0_PM)["Vp"] + 0.5) * EH_EV
V400p = (lcao(400 / A0_PM)["Vp"] + 0.5) * EH_EV
V400m = (lcao(400 / A0_PM)["Vm"] + 0.5) * EH_EV
R_m10 = [r for r, v in zip(R_pm_grid, Vm_ev) if v < YMAX][0]    # antibonding curve enters the plot
val.add("s192-f1-cross", fx(R_cross, 0))
f1_alt = ("Graph of energy against internuclear distance: the bonding curve has a shallow well "
          "near " + fx(Re_lcao * A0_PM, 0) + " pm; the antibonding curve stays above zero.")
assert len(f1_alt) <= 150                                # flag B4
val.add("s192-f1-alt", f1_alt)
val.add("s192-f1-long", (
    f"The horizontal axis shows the internuclear distance from {fx(XMIN, 0)} to {fx(XMAX, 0)} pm, "
    f"and the vertical axis the energy relative to a hydrogen atom and a separate proton, from "
    f"{neg(fx(YMIN, 1))} to {fx(YMAX, 0)} eV. Both curves are computed from the two-orbital model. "
    f"The solid bonding curve starts at {fx(V50p, 1)} eV at {fx(XMIN, 0)} pm, falls below zero at "
    f"about {fx(R_cross, 0)} pm, reaches a minimum of {neg(fx(-De_lcao, 2))} eV at "
    f"{fx(Re_lcao * A0_PM, 0)} pm and rises slowly toward zero, reaching {neg(fx(V400p, 2))} eV at "
    f"{fx(XMAX, 0)} pm. The dashed antibonding curve enters the plot at {fx(YMAX, 0)} eV near "
    f"{fx(R_m10, 0)} pm and falls steadily toward zero without a minimum, still {fx(V400m, 2)} eV "
    f"above zero at {fx(XMAX, 0)} pm. A dot at {fx(R_db_pm, 0)} pm and {neg(fx(-De_best, 2))} eV "
    f"marks the minimum of a calculation with a large set of functions, deeper and closer in than "
    f"the bonding curve's minimum."))

# ---------------------------------------------------------------------------------------
# Figure 2: densities of the two orbitals along the axis at R = 2.00 a_0
# ---------------------------------------------------------------------------------------
R2 = 2.0
S2 = lcao(R2)["S"]
xg = np.linspace(-5.0, 5.0, 1001)                       # a_0, origin at the midpoint


def phi(r):
    return math.pi ** -0.5 * np.exp(-np.abs(r))


fa, fb = phi(xg + R2 / 2), phi(xg - R2 / 2)
dp = (fa + fb) ** 2 / (2 + 2 * S2)
dm = (fa - fb) ** 2 / (2 - 2 * S2)
avg = (fa**2 + fb**2) / 2
x_pm = xg * A0_PM
# Axis limits as constants, so that the long description follows the plot (flag N11).
X2MIN, X2MAX = -250, 250                                 # pm
D2MAX = 0.34                                             # densities, a_0^-3
DIFMIN, DIFMAX = -0.04, 0.025                            # bonding density minus average
diff = dp - avg
# Three panels (flag P9): in (a) the bonding density and the atomic average nearly coincide
# between the nuclei, so (b) shows their difference on its own scale.
fig, axs = plt.subplots(3, 1, figsize=(3.25, 4.7), sharex=True,
                        gridspec_kw={"height_ratios": [1, 0.8, 1]})
for ax, d, col, ls in [(axs[0], dp, GARNET, DASHES[0]), (axs[2], dm, BLUE, DASHES[1])]:
    ax.plot(x_pm, avg, color=DGOLD, lw=1.2, ls=DASHES[2])
    ax.plot(x_pm, d, color=col, lw=1.4, ls=ls)
    ax.set_ylim(0, D2MAX)
    for xn in (-R2 / 2 * A0_PM, R2 / 2 * A0_PM):
        ax.plot([xn], [0], marker="^", color=SLATE, ms=4, clip_on=False, zorder=6)
    ax.text(-R2 / 2 * A0_PM, 0.012, "A", fontsize=8, ha="center", va="bottom", color=SLATE)
    ax.text(R2 / 2 * A0_PM, 0.012, "B", fontsize=8, ha="center", va="bottom", color=SLATE)
    ax.set_ylabel("Density, ψ$^2$/$a_0^{-3}$")
axs[1].axhline(0, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
axs[1].plot(x_pm, diff, color=GARNET, lw=1.4, ls=DASHES[0])
axs[1].set_ylim(DIFMIN, DIFMAX)
axs[1].set_ylabel("Difference/$a_0^{-3}$")
for xn in (-R2 / 2 * A0_PM, R2 / 2 * A0_PM):
    axs[1].axvline(xn, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
for ax, panel in zip(axs, ("(a)", "(b)", "(c)")):
    ax.set_xlim(X2MIN, X2MAX)
    # panel label inside the axes, clear of the tick marks (flag B3)
    ax.text(0.05, 0.93, panel, transform=ax.transAxes, fontsize=8, ha="left", va="top",
            fontweight="bold")
axs[0].text(-238, 0.20, "bonding\norbital", color=GARNET, fontsize=8, ha="left", va="center")
axs[0].annotate("average of the two\natomic densities", xy=(R2 / 2 * A0_PM + 4, 0.152), xytext=(240, 0.265),
                fontsize=8, color=DGOLD, ha="right", va="center",
                arrowprops=dict(arrowstyle="-", color=DGOLD, lw=0.6, shrinkA=1, shrinkB=2))
axs[1].text(240, -0.032, "bonding density\nminus the average", color=GARNET, fontsize=8,
            ha="right", va="center")
axs[2].text(-238, 0.20, "antibonding\norbital", color=BLUE, fontsize=8, ha="left", va="center")
axs[2].annotate("node", xy=(0, 0.004), xytext=(0, 0.11), fontsize=8, ha="center", va="bottom",
                color=SLATE, arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2))
axs[2].set_xlabel("Position along the internuclear axis, $x$/pm")
fig.subplots_adjust(hspace=0.12)
assert diff.min() > DIFMIN and diff.max() < DIFMAX and max(dp.max(), dm.max()) < D2MAX
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch19_02_orbitals." + ext))
if os.environ.get("S192_PNG"):          # preview for the writer's own look at the figure
    fig.savefig(os.path.join(os.environ["S192_PNG"], "s192_orbitals.png"), dpi=200)
plt.close(fig)

with open(os.path.join(FIG, "ch19_02_orbitals.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Position/pm", "Bonding density/a₀⁻³", "Antibonding density/a₀⁻³",
                "Average atomic density/a₀⁻³", "Bonding minus average/a₀⁻³"])   # flag B5
    for xi in np.arange(-4.0, 4.0001, 0.25):
        fa1, fb1 = phi(xi + R2 / 2), phi(xi - R2 / 2)
        bd, av = (fa1 + fb1) ** 2 / (2 + 2 * S2), (fa1**2 + fb1**2) / 2
        w.writerow([fx(xi * A0_PM, 0), fx(bd, 4), fx((fa1 - fb1) ** 2 / (2 - 2 * S2), 4),
                    fx(av, 4), fx(bd - av, 4)])

f0 = phi(np.array([0.0]))[0]                            # at a nucleus: phi_A = pi^-1/2
fR = phi(np.array([R2]))[0]                             # the other orbital, one R away
fm = phi(np.array([R2 / 2]))[0]                         # at the midpoint
nuc_p = (f0 + fR) ** 2 / (2 + 2 * S2)
nuc_m = (f0 - fR) ** 2 / (2 - 2 * S2)
nuc_avg = (f0**2 + fR**2) / 2
mid_p = (2 * fm) ** 2 / (2 + 2 * S2)
mid_avg = fm**2
val.add("s192-f2-nucp", sig(nuc_p, 2))
val.add("s192-f2-nucm", sig(nuc_m, 2))
val.add("s192-f2-nucavg", sig(nuc_avg, 2))
val.add("s192-f2-midp", sig(mid_p, 2))
val.add("s192-f2-midavg", sig(mid_avg, 2))
val.add("s192-f2-midpct", fx(100 * (mid_p / mid_avg - 1), 0))
x_cross = min(abs(xp) for xp, dv in zip(x_pm, diff) if dv < 0 and abs(xp) < R2 / 2 * A0_PM)
val.add("s192-f2-difmid", sig(mid_p - mid_avg, 2))
val.add("s192-f2-difnuc", neg(sig(nuc_p - nuc_avg, 2)))
f2_alt = ("Three graphs of electron density along the bond axis: the bonding orbital gains density "
          "between the nuclei; the antibonding one has a node.")
assert len(f2_alt) <= 150                                # flag B4
val.add("s192-f2-alt", f2_alt)
val.add("s192-f2-long", (
    f"All three panels share the horizontal axis, the position along the internuclear axis from "
    f"{neg(fx(X2MIN, 0))} to {fx(X2MAX, 0)} pm, with the nuclei A and B at "
    f"{neg(fx(-R2 / 2 * A0_PM, 0))} and {fx(R2 / 2 * A0_PM, 0)} pm, for an internuclear distance "
    f"of {fx(R2 * A0_PM, 0)} pm. Densities are in units of the inverse cube of the Bohr radius. "
    f"Panels (a) and (c) run from 0 to {fx(D2MAX, 2)} and show, as a dash-dot line, the average of "
    f"the densities of the two hydrogen 1s orbitals, which peaks at {sig(nuc_avg, 2)} at each "
    f"nucleus and falls to {sig(mid_avg, 2)} at the midpoint. In panel (a) the solid bonding "
    f"density is {sig(nuc_p, 2)} at the nuclei and {sig(mid_p, 2)} at the midpoint, close to the "
    f"average. Panel (b), from {neg(fx(DIFMIN, 2))} to {fx(DIFMAX, 3)}, shows the bonding density "
    f"minus the average: about {neg(sig(nuc_p - nuc_avg, 2))} at each nucleus and "
    f"{sig(mid_p - mid_avg, 2)} at the midpoint, positive within about {fx(x_cross, 0)} pm of "
    f"the midpoint. In panel (c) the dashed antibonding density is higher than the average at the "
    f"nuclei, {sig(nuc_m, 2)}, and falls to zero at the midpoint, the node. Far from the nuclei "
    f"all curves fall toward zero."))
# the difference is positive near the midpoint (checked for the long description)
assert np.all(diff[np.abs(x_pm) < x_cross - 1] > 0)

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 overlap at the bond length of H2 and at twice it; the factor (1 + S)/(1 - S)
for tag, R_pm in (("a", rnd(r_H2_pm, 2)), ("b", 2 * rnd(r_H2_pm, 2))):   # twice the printed value
    # PC-031, D24: S is carried at full precision from the item's inputs (R and a_0 = 52.92 pm)
    # and shown with a guard digit, because 1 - S is a small difference and the factor
    # (1 + S)/(1 - S) magnifies the last digit of S (7.10 from S = 0.753; 7.09 with guard digits).
    # R/a_0, the exponential and the polynomial carry enough digits that their printed product
    # gives the printed S (flag N1).
    rho_f = rnd(R_pm, 2) / rnd(A0_PM, 2)                  # from the printed R and a_0
    rho = rnd(rho_f, 4)
    ex_ = rnd(math.exp(-rho_f), 5)
    poly = rnd(1 + rho_f + rho_f * rho_f / 3, 5)
    S_f = math.exp(-rho_f) * (1 + rho_f + rho_f * rho_f / 3)
    S_p = rnd(S_f, 4)
    assert rnd(ex_ * poly, 4) == S_p, (ex_ * poly, S_f)
    assert abs(S_f - closed(1.0, R_pm / A0_PM)[0]) < 5e-4
    assert fx((1 + S_p) / (1 - S_p), 2) == fx((1 + S_f) / (1 - S_f), 2)   # same with full precision
    val.add(f"s192-p1{tag}-1pS", fx(1 + S_p, 4))
    val.add(f"s192-p1{tag}-1mS", fx(1 - S_p, 4))
    val.add(f"s192-p1{tag}-R", fx(R_pm, 2))
    val.add(f"s192-p1{tag}-rho", fx(rho, 4))
    val.add(f"s192-p1{tag}-exp", fx(ex_, 5))
    val.add(f"s192-p1{tag}-poly", fx(poly, 5))
    val.add(f"s192-p1{tag}-S", fx(S_p, 4))
    val.add(f"s192-p1{tag}-fac", fx((1 + S_f) / (1 - S_f), 2))

# P2 the determinant as a quadratic, at R = 2.50 a_0
x = lcao(2.5)
al2, be2, S2b = rnd(x["al"], 4), rnd(x["be"], 4), rnd(x["S"], 4)
# PC-031, D24: the coefficients of the quadratic are carried at full precision from the printed
# alpha, beta and S and shown with guard digits (five decimals); the discriminant and its root
# likewise. Rounded to four decimals, they had made the two routes differ in the last digit.
A2f = 1 - S2b**2
B2f = -2 * (al2 - be2 * S2b)
C2f = al2**2 - be2**2
discf = B2f**2 - 4 * A2f * C2f
sqf = math.sqrt(discf)
A2, B2, C2 = rnd(A2f, 5), rnd(B2f, 5), rnd(C2f, 5)       # printed coefficients
disc, sq = rnd(discf, 6), rnd(sqf, 5)
r1, r2 = (-B2f - sqf) / (2 * A2f), (-B2f + sqf) / (2 * A2f)
E1_epm, E2_epm = (al2 + be2) / (1 + S2b), (al2 - be2) / (1 - S2b)
assert abs(r1 - E1_epm) < 1e-12 and abs(r2 - E2_epm) < 1e-12
# the printed steps reproduce the printed roots
assert fx((-B2 - sq) / (2 * A2), 4) == fx(r1, 4) and fx((-B2 + sq) / (2 * A2), 4) == fx(r2, 4)
assert fx(B2**2 - 4 * A2 * C2, 5) == fx(discf, 5)
assert abs(r1 - x["Ep"]) < 3e-4 and abs(r2 - x["Em"]) < 3e-4
val.add("s192-p2-E1epm", fx(E1_epm, 4))
val.add("s192-p2-E2epm", fx(E2_epm, 4))
val.add("s192-p2-2A", fx(2 * A2, 5))
val.add("s192-p2-alpbe", fx(al2 + be2, 4))
val.add("s192-p2-almbe", fx(al2 - be2, 4))
val.add("s192-p2-1pS", fx(1 + S2b, 4))
val.add("s192-p2-1mS", fx(1 - S2b, 4))
val.add("s192-p2-R", "2.50")
val.add("s192-p2-Rpm", fx(2.5 * A0_PM, 0))
val.add("s192-p2-al", fx(al2, 4))
val.add("s192-p2-be", fx(be2, 4))
val.add("s192-p2-S", fx(S2b, 4))
val.add("s192-p2-A", fx(A2, 5))
val.add("s192-p2-B", fx(B2, 5))
val.add("s192-p2-C", fx(C2, 5))
val.add("s192-p2-disc", fx(disc, 6))
val.add("s192-p2-sq", fx(sq, 5))
val.add("s192-p2-E1", fx(r1, 4))
val.add("s192-p2-E2", fx(r2, 4))
# (b) with S set to 0 the roots are alpha +- beta, symmetric about alpha (flag P11)
val.add("s192-p2-be-abs", fx(-be2, 4))
val.add("s192-p2-fall", fx(al2 - rnd(r1, 4), 4))         # alpha - E+, from the printed roots
val.add("s192-p2-rise", fx(rnd(r2, 4) - al2, 4))         # E- - alpha
assert al2 - rnd(r1, 4) < rnd(r2, 4) - al2 < -be2

# P3 normalization coefficients at R = 2.00 a_0, with the Example's S
Sx = ex["S"]
cp, cm = 1 / math.sqrt(rnd(2 + 2 * Sx, 4)), 1 / math.sqrt(rnd(2 - 2 * Sx, 4))
val.add("s192-p3-2p", fx(2 + 2 * Sx, 4))
val.add("s192-p3-2m", fx(2 - 2 * Sx, 4))
val.add("s192-p3-cp", fx(cp, 4))
val.add("s192-p3-cm", fx(cm, 4))
val.add("s192-p3-root2", fx(1 / math.sqrt(2), 4))

# P4 densities at the midpoint at R = 2.50 a_0 (P2's S)
fm4 = rnd(math.exp(-2 * 1.25) / math.pi, 5)            # phi^2 at r = 1.25 a_0
cp2 = rnd(1 / (2 + 2 * S2b), 4)                        # c_A^2 of the bonding orbital
mid4 = rnd(4 * cp2 * fm4, 4)
val.add("s192-p4-r", "1.25")
val.add("s192-p4-phi2", fx(fm4, 5))
val.add("s192-p4-c2", fx(cp2, 4))
val.add("s192-p4-mid", fx(mid4, 4))
val.add("s192-p4-ratio", fx(mid4 / fm4, 2))
assert abs(mid4 - 4 * fm4 / (2 + 2 * x["S"])) < 2e-4

# P5 two intermediate database rows, in eV and kJ mol-1
for key, basis in (("p631", "6-31G**"), ("dz", "cc-pVDZ")):
    De_h = -0.5 - calc[basis]["E"]
    val.add(f"s192-p5-{key}-Eh", fx(De_h, 6))
    val.add(f"s192-p5-{key}-ev", fx(De_h * EH_EV, 3))
    val.add(f"s192-p5-{key}-kj", fx(De_h * EH_KJ, 1))
val.add("s192-Eh-kj", fx(EH_KJ, 1))                     # 2625.5

# P6 IE(H2) - IE(H) from the cycle, with the cycle's printed values (flag N1)
p6 = rnd(rnd(IE_H2, 3) - IE_H_4, 4)
assert abs(p6 - rnd(D0_H2_4 - D0_ion_4, 4)) < 1e-9          # both routes print the same
val.add("s192-p6-diff", fx(p6, 4))                          # 1.8276
val.add("s192-p6-diff3", fx(p6, 3))                         # 1.828

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 the limit R -> 0 is algebra (S -> 1, alpha and beta -> -3/2 E_h; He+ at -Z^2 E_h/2 = -2 E_h):
# no numbers beyond the exact fractions; checked here
assert abs(lcao(1e-4)["Ep"] + 1.5) < 1e-3 and abs(closed(1.0, 1e-4)[0] - 1) < 1e-6

# C2 the Coulomb integral alone (editor, flag P10; replaces the curvature Challenge, which
# repeated Section 19.1's): alpha + E_h a_0/R - E_1s = (E_h a_0/R)(1 + R/a_0) e^(-2R/a_0) > 0,
# evaluated at the Example's distance and set against the Example's numbers
Rc2 = 2.0
assert all(lcao(Rg)["al"] + 1 / Rg + 0.5 > 0 for Rg in np.linspace(0.01, 10, 3000))  # beyond 10 a_0 float cancellation
assert abs((lcao(Rc2)["al"] + 1 / Rc2 + 0.5) - (1 + Rc2) * math.exp(-2 * Rc2) / Rc2) < 1e-12
e4 = rnd(math.exp(-2 * Rc2), 5)                          # printed e^(-4.00)
coul = rnd((1 + Rc2) * e4 / Rc2, 4)                      # E_h
assert abs(coul - rnd(-ex["j"] + ex["rep"], 4)) < 1e-9   # the same from the Example's values
assert abs(rnd(coul - ex["fall"], 4) - ex["Vp"]) < 1e-9  # Coulomb part + shift = V+ - E_1s
val.add("s192-c2-R", fx(Rc2, 2))
val.add("s192-c2-2R", fx(2 * Rc2, 2))
val.add("s192-c2-1pR", fx(1 + Rc2, 2))
val.add("s192-c2-e4", fx(e4, 5))                         # 0.01832
val.add("s192-c2-coul", fx(coul, 4))                     # 0.0275
val.add("s192-c2-coul-ev", fx(coul * EH_EV3, 3))         # 0.748
val.add("s192-c2-shift", fx(-ex["fall"], 4))             # -0.0813, E+ - alpha

# C3 the mean of the two levels above alpha, -S(beta - alpha S)/(1 - S^2), at 2.00 a_0
num = rnd(ex["be"] - ex["al"] * ex["S"], 4)
oneS2 = rnd(1 - ex["S"] ** 2, 4)
mean_above = rnd(-ex["S"] * num / oneS2, 4)
direct = rnd((ex["Ep"] + ex["Em"]) / 2 - ex["al"], 4)
assert abs(mean_above - direct) < 3e-4
val.add("s192-c3-num", fx(num, 4))
val.add("s192-c3-num-abs", fx(-num, 4))
val.add("s192-c3-S2", fx(oneS2, 4))
val.add("s192-c3-sum", fx(ex["Ep"] + ex["Em"], 4))
val.add("s192-c3-half", fx((ex["Ep"] + ex["Em"]) / 2, 5))
val.add("s192-c3-mean", fx(mean_above, 4))
val.add("s192-c3-mean-ev", fx(mean_above * EH_EV3, 2))
val.add("s192-c3-direct", fx((ex["Ep"] + ex["Em"]) / 2 - ex["al"], 5))

val.write()
print("ch19_02: values written;",
      f"LCAO Re = {Re_lcao:.4f} a0, De = {De_lcao:.4f} eV; Zeff = {z_best:.4f}, Re = {Re_z:.4f},",
      f"De = {De_z:.4f} eV; D0(H2+) = {D0_ion:.4f} eV; De(meas) ~ {De_meas:.3f} eV;",
      f"density difference crosses zero {x_cross:.1f} pm from the midpoint")
