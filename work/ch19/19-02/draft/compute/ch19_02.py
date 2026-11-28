"""Section 19.2 One electron, two nuclei: the LCAO method. Every number, both figures and their
data, the Practice items, Challenges and solutions.

Writes compute/out/ch19_02.tex (\\opchemsetval lines, read by \\val{s192-...}) and
figures/ch19_02_curves.{pdf,svg,csv}, figures/ch19_02_orbitals.{pdf,svg,csv}.

Registry inputs
- constants: E_h, a_0, e, N_A, h, c, m_p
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
- N4 (reduced mass from a nuclide mass, not the standard atomic weight): the reduced mass of H2+
  in Challenge chl-ch19-lca-curvature is half the proton mass (constants.m_p), the two nuclei
  being bare protons.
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
m_p = const("m_p")            # kg
EH_EV = E_h / e               # 27.211386... eV
EV_KJ = e * N_A / 1000        # kJ mol-1 per eV
EH_KJ = E_h * N_A / 1000      # kJ mol-1 per E_h
A0_PM = a_0 * 1e12            # pm per a_0
CM_EV = h * c * 100 / e       # eV per cm-1


def fx(x, d):
    """x rounded to d decimal places with the shared sig() (half up); '-' becomes a minus sign
    in LaTeX math and in siunitx."""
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
# printed sum from printed terms
assert abs(rnd(D0_H2, 3) + rnd(IE_H, 3) - rnd(IE_H2, 3) - rnd(D0_ion, 3)) < 1.5e-3
val.add("s192-D0-kj", fx(D0_ion * EV_KJ, 1))            # 255.7
val.add("s192-D0-pct", fx(100 * D0_ion / D0_H2, 0))   # 59
r_H2_pm = species("H2", "diatomic_constants_X_huber_herzberg")["r_e"] * 100
val.add("s192-r-H2-pm", fx(r_H2_pm, 1))                 # 74.1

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
    val.add(p + "Vp-ev", fx(Vp * EH_EV3, 2))
    val.add(p + "Vm-ev", fx(Vm * EH_EV3, 2))
    val.add(p + "gap-ev", fx(gap * EH_EV3, 1))
    val.add(p + "ratio", fx(out["rise"] / out["fall"], 1))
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
XMIN, XMAX, YMIN, YMAX = 50, 400, -3.5, 12.0
R_pm_grid = np.linspace(XMIN, XMAX, 721)
Vp_ev = np.array([(lcao(r / A0_PM)["Vp"] + 0.5) * EH_EV for r in R_pm_grid])
Vm_ev = np.array([(lcao(r / A0_PM)["Vm"] + 0.5) * EH_EV for r in R_pm_grid])
assert np.all(np.diff(Vm_ev) < 0)        # the antibonding curve falls toward zero everywhere

fig, ax = plt.subplots(figsize=(3.25, 2.6))
ax.axhline(0, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
ax.plot(R_pm_grid, Vp_ev, color=GARNET, lw=1.4, ls=DASHES[0])
ax.plot(R_pm_grid, Vm_ev, color=BLUE, lw=1.4, ls=DASHES[1])
ax.plot([R_db_pm], [-De_best], "o", color=NAVY, ms=4, zorder=5)
ax.annotate("large-basis calculation", xy=(R_db_pm, -De_best), xytext=(150, -3.05), fontsize=8,
            ha="left", va="center", color=SLATE,
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=4, shrinkB=3))
ax.text(250, -1.05, "bonding", color=GARNET, fontsize=8, ha="center", va="top")
ax.text(175, 4.6, "antibonding", color=BLUE, fontsize=8, ha="left", va="bottom")
ax.set_xlim(XMIN, XMAX)
ax.set_ylim(YMIN, YMAX)
ax.set_xlabel("Internuclear distance, $R$/pm")
ax.set_ylabel("Energy relative to H + H$^+$, $V$/eV")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch19_02_curves." + ext))
if os.environ.get("S192_PNG"):          # preview for the writer's own look at the figure
    fig.savefig(os.path.join(os.environ["S192_PNG"], "s192_curves.png"), dpi=200)
plt.close(fig)

with open(os.path.join(FIG, "ch19_02_curves.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Internuclear distance/pm", "Bonding curve/eV", "Antibonding curve/eV"])
    for r in range(50, 401, 25):
        x = lcao(r / A0_PM)
        w.writerow([r, f"{(x['Vp'] + 0.5) * EH_EV:.2f}", f"{(x['Vm'] + 0.5) * EH_EV:.2f}"])

# values for the text, caption, alt text and long description
R_cross = [r for r, v in zip(R_pm_grid, Vp_ev) if v < 0][0]     # bonding curve crosses zero
V50p = (lcao(50 / A0_PM)["Vp"] + 0.5) * EH_EV
V400p = (lcao(400 / A0_PM)["Vp"] + 0.5) * EH_EV
V400m = (lcao(400 / A0_PM)["Vm"] + 0.5) * EH_EV
R_m10 = [r for r, v in zip(R_pm_grid, Vm_ev) if v < YMAX][0]    # antibonding curve enters the plot
val.add("s192-f1-cross", fx(R_cross, 0))
val.add("s192-f1-alt", (
    "Graph of energy against internuclear distance: the bonding curve dips into a shallow well "
    "near " + fx(Re_lcao * A0_PM, 0) + " pm, while the antibonding curve lies above zero "
    "everywhere and climbs steeply at short distance."))
val.add("s192-f1-long", (
    f"The horizontal axis shows the internuclear distance from {XMIN} to {XMAX} pm, and the "
    f"vertical axis the energy relative to a hydrogen atom and a separate proton, from "
    f"{neg(fx(YMIN, 1))} to {YMAX:.0f} eV. Both curves are computed from the two-orbital model. "
    f"The solid bonding curve starts at {V50p:.1f} eV at 50 pm, falls below zero at about "
    f"{R_cross:.0f} pm, reaches a minimum of {neg(fx(-De_lcao, 2))} eV at {Re_lcao * A0_PM:.0f} pm "
    f"and rises slowly toward zero, reaching {neg(fx(V400p, 2))} eV at 400 pm. The dashed "
    f"antibonding curve enters the plot at {YMAX:.0f} eV near {R_m10:.0f} pm and falls steadily "
    f"toward zero without a minimum, still {fx(V400m, 2)} eV above zero at 400 pm. A dot at "
    f"{R_db_pm:.0f} pm and {neg(fx(-De_best, 2))} eV marks the minimum of a large-basis "
    f"calculation, deeper and closer in than the bonding curve's minimum."))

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
fig, axs = plt.subplots(2, 1, figsize=(3.25, 3.6), sharex=True)
for ax, d, lab, col, panel in [(axs[0], dp, "bonding orbital", GARNET, "(a)"),
                               (axs[1], dm, "antibonding orbital", BLUE, "(b)")]:
    ax.plot(x_pm, avg, color=DGOLD, lw=1.2, ls=DASHES[2])
    ax.plot(x_pm, d, color=col, lw=1.4, ls=DASHES[0] if col == GARNET else DASHES[1])
    ax.set_ylim(0, 0.34)
    ax.set_xlim(-250, 250)
    ax.text(-240, 0.315, panel, fontsize=8, ha="left", va="top", fontweight="bold")
    for xn, nm in [(-R2 / 2 * A0_PM, "A"), (R2 / 2 * A0_PM, "B")]:
        ax.plot([xn], [0], marker="^", color=SLATE, ms=4, clip_on=False, zorder=6)
    ax.set_ylabel("Density, ψ$^2$/$a_0^{-3}$")
axs[0].text(-245, 0.20, "bonding\norbital", color=GARNET, fontsize=8, ha="left", va="center")
axs[0].annotate("average of the two\natomic densities", xy=(R2 / 2 * A0_PM + 4, 0.152), xytext=(240, 0.265),
                fontsize=8, color=DGOLD, ha="right", va="center",
                arrowprops=dict(arrowstyle="-", color=DGOLD, lw=0.6, shrinkA=1, shrinkB=2))
axs[1].text(-245, 0.20, "antibonding\norbital", color=BLUE, fontsize=8, ha="left", va="center")
axs[1].annotate("node", xy=(0, 0.004), xytext=(0, 0.11), fontsize=8, ha="center", va="bottom",
                color=SLATE, arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2))
for ax in axs:
    ax.text(-R2 / 2 * A0_PM, 0.012, "A", fontsize=8, ha="center", va="bottom", color=SLATE)
    ax.text(R2 / 2 * A0_PM, 0.012, "B", fontsize=8, ha="center", va="bottom", color=SLATE)
axs[1].set_xlabel("Position along the internuclear axis, $x$/pm")
fig.subplots_adjust(hspace=0.12)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch19_02_orbitals." + ext))
if os.environ.get("S192_PNG"):          # preview for the writer's own look at the figure
    fig.savefig(os.path.join(os.environ["S192_PNG"], "s192_orbitals.png"), dpi=200)
plt.close(fig)

with open(os.path.join(FIG, "ch19_02_orbitals.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Position/pm", "Bonding density/a0^-3", "Antibonding density/a0^-3",
                "Average atomic density/a0^-3"])
    for xi in np.arange(-4.0, 4.0001, 0.25):
        fa1, fb1 = phi(xi + 1.0), phi(xi - 1.0)
        w.writerow([fx(xi * A0_PM, 0), f"{(fa1 + fb1) ** 2 / (2 + 2 * S2):.4f}",
                    f"{(fa1 - fb1) ** 2 / (2 - 2 * S2):.4f}", f"{(fa1**2 + fb1**2) / 2:.4f}"])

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
val.add("s192-f2-alt", (
    "Two graphs of electron density along the axis through both nuclei: the bonding orbital "
    "gathers density between the nuclei, the antibonding orbital has none at the midpoint."))
val.add("s192-f2-long", (
    f"Both panels show the probability density in units of the inverse cube of the Bohr radius, "
    f"from 0 to 0.34, against the position along the internuclear axis from −250 to 250 pm, "
    f"with the nuclei A and B marked at −{A0_PM:.0f} and {A0_PM:.0f} pm, for an internuclear "
    f"distance of {R2 * A0_PM:.0f} pm. Each panel also shows, as a dash-dot line, the average of "
    f"the densities of the two hydrogen 1s orbitals, which peaks at {sig(nuc_avg, 2)} at each "
    f"nucleus and falls to {sig(mid_avg, 2)} at the midpoint. In panel (a) the solid bonding "
    f"density is lower than this average at the nuclei, {sig(nuc_p, 2)}, and higher between them, "
    f"{sig(mid_p, 2)} at the midpoint. In panel (b) the dashed antibonding density is higher at "
    f"the nuclei, {sig(nuc_m, 2)}, and falls to zero at the midpoint, the node. Far from the "
    f"nuclei all three curves fall toward zero."))

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 overlap at the bond length of H2 and at twice it; the factor (1 + S)/(1 - S)
for tag, R_pm in (("a", r_H2_pm), ("b", 2 * r_H2_pm)):
    rho = rnd(rnd(R_pm, 1) / rnd(A0_PM, 2), 3)            # from the printed R and a_0
    ex_ = rnd(math.exp(-rho), 4)
    poly = rnd(1 + rho + rho * rho / 3, 3)
    S_p = rnd(ex_ * poly, 3)
    assert abs(S_p - closed(1.0, R_pm / A0_PM)[0]) < 1.5e-3
    val.add(f"s192-p1{tag}-1pS", fx(1 + S_p, 3))
    val.add(f"s192-p1{tag}-1mS", fx(1 - S_p, 3))
    val.add(f"s192-p1{tag}-R", fx(R_pm, 1))
    val.add(f"s192-p1{tag}-rho", fx(rho, 3))
    val.add(f"s192-p1{tag}-exp", fx(ex_, 4))
    val.add(f"s192-p1{tag}-poly", fx(poly, 3))
    val.add(f"s192-p1{tag}-S", fx(S_p, 3))
    val.add(f"s192-p1{tag}-fac", fx((1 + S_p) / (1 - S_p), 2))

# P2 the determinant as a quadratic, at R = 2.50 a_0
x = lcao(2.5)
al2, be2, S2b = rnd(x["al"], 4), rnd(x["be"], 4), rnd(x["S"], 4)
A2 = rnd(1 - S2b**2, 4)                                  # printed coefficients of the quadratic
B2 = rnd(-2 * (al2 - be2 * S2b), 4)
C2 = rnd(al2**2 - be2**2, 4)
disc = rnd(B2**2 - 4 * A2 * C2, 5)
sq = rnd(math.sqrt(disc), 4)
r1, r2 = (-B2 - sq) / (2 * A2), (-B2 + sq) / (2 * A2)
E1_epm, E2_epm = (al2 + be2) / (1 + S2b), (al2 - be2) / (1 - S2b)
assert abs(r1 - E1_epm) < 2e-4 and abs(r2 - E2_epm) < 2e-4
assert abs(r1 - x["Ep"]) < 3e-4 and abs(r2 - x["Em"]) < 3e-4
val.add("s192-p2-E1epm", fx(E1_epm, 4))
val.add("s192-p2-E2epm", fx(E2_epm, 4))
val.add("s192-p2-2A", fx(2 * A2, 4))
val.add("s192-p2-alpbe", fx(al2 + be2, 4))
val.add("s192-p2-almbe", fx(al2 - be2, 4))
val.add("s192-p2-1pS", fx(1 + S2b, 4))
val.add("s192-p2-1mS", fx(1 - S2b, 4))
val.add("s192-p2-R", "2.50")
val.add("s192-p2-Rpm", fx(2.5 * A0_PM, 0))
val.add("s192-p2-al", fx(al2, 4))
val.add("s192-p2-be", fx(be2, 4))
val.add("s192-p2-S", fx(S2b, 4))
val.add("s192-p2-A", fx(A2, 4))
val.add("s192-p2-B", fx(B2, 4))
val.add("s192-p2-C", fx(C2, 4))
val.add("s192-p2-disc", fx(disc, 5))
val.add("s192-p2-sq", fx(sq, 4))
val.add("s192-p2-E1", fx(r1, 4))
val.add("s192-p2-E2", fx(r2, 4))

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

# P6 IE(H2) - IE(H) from the cycle
val.add("s192-p6-diff", fx(rnd(IE_H2, 3) - rnd(IE_H, 3), 3))   # 1.828

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 the limit R -> 0 is algebra (S -> 1, alpha and beta -> -3/2 E_h; He+ at -Z^2 E_h/2 = -2 E_h):
# no numbers beyond the exact fractions; checked here
assert abs(lcao(1e-4)["Ep"] + 1.5) < 1e-3 and abs(closed(1.0, 1e-4)[0] - 1) < 1e-6

# C2 curvature of the bonding curve from three values near the minimum, against omega_e
hstep = 0.10
Rc = rnd(Re_lcao, 1)                                   # 2.5 a_0
Vs = [rnd(lcao(Rc + s * hstep)["Vp"] + 0.5, 6) for s in (-1, 0, 1)]
d2 = Vs[2] - 2 * Vs[1] + Vs[0]
curv = d2 / hstep**2                                     # E_h a_0^-2
R_vertex = Rc - hstep * (Vs[2] - Vs[0]) / (2 * d2)
EH_A02 = E_h / a_0**2                                    # N m-1 per E_h a_0^-2
curv_SI = curv * EH_A02
mu = m_p / 2
k_meas = mu * (2 * math.pi * c * hh["omega_e"] * 100) ** 2
assert abs(R_vertex - Re_lcao) < 0.01
val.add("s192-c2-R0", fx(Rc - hstep, 2))
val.add("s192-c2-R1", fx(Rc, 2))
val.add("s192-c2-R2", fx(Rc + hstep, 2))
for i in range(3):
    val.add(f"s192-c2-V{i}", fx(Vs[i], 6))
val.add("s192-c2-h", fx(hstep, 2))
val.add("s192-c2-d2", fx(d2, 6))
val.add("s192-c2-curv", fx(curv, 4))
val.add("s192-c2-Rv", fx(R_vertex, 3))
val.add("s192-c2-Rv-pm", fx(R_vertex * A0_PM, 0))
val.add("s192-c2-dV", fx(Vs[2] - Vs[0], 6))
val.add("s192-c2-conv", fx(EH_A02, 1))                  # 1556.9 N/m
val.add("s192-c2-kSI", fx(rnd(curv, 4) * rnd(EH_A02, 1), 1))
val.add("s192-c2-c-mant", fx(c * 100 / 1e10, 4))         # 2.9979 (x 10^10 cm s-1)
val.add("s192-c2-mu-mant", fx(mu * 1e28, 3))            # 8.363 (x 10^-28 kg)
val.add("s192-c2-kmeas", fx(k_meas, 0))               # 160
val.add("s192-c2-pct", fx(100 * rnd(curv, 4) * rnd(EH_A02, 1) / k_meas, 0))
val.add("s192-c2-mp-mant", fx(m_p * 1e27, 4))           # 1.6726
val.add("s192-c2-cw", fx(2 * math.pi * c * hh["omega_e"] * 100 / 1e14, 4))  # 2 pi c nu, 10^14 s-1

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
val.add("s192-c2-mp-exp", "-27")                         # exponents of the printed mantissas
val.add("s192-c2-mu-exp", "-28")
val.add("s192-c2-c-exp", "10")
val.add("s192-c2-cw-exp", "14")
assert abs(m_p / 10**-27 - rnd(m_p * 1e27, 4)) < 1e-3 and abs(mu / 1e-28 - rnd(mu * 1e28, 3)) < 1e-2

val.write()
print("ch19_02: values written;",
      f"LCAO Re = {Re_lcao:.4f} a0, De = {De_lcao:.4f} eV; Zeff = {z_best:.4f}, Re = {Re_z:.4f},",
      f"De = {De_z:.4f} eV; D0(H2+) = {D0_ion:.4f} eV; De(meas) ~ {De_meas:.3f} eV;",
      f"curvature {curv_SI:.1f} N/m vs {k_meas:.1f} N/m")
