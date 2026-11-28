"""Section 17.1 The energy levels and spectrum of hydrogen: every number, both figures and their data.

Writes compute/out/ch17_01.tex (values for the text, boxes, practice items, challenges, solutions,
alt text and long descriptions) and figures/ch17_01_veff.{pdf,svg,csv},
figures/ch17_01_levels.{pdf,svg,csv}.

Registry inputs (registry/data.json): constants h, c, e, epsilon_0, N_A, m_e, m_p, m_d, m_alpha,
R_inf, a_0, E_h (CODATA 2022); species.H.energy_levels_asd, species.H.balmer_lines_asd,
species.D.energy_levels_asd (NIST ASD 5.12); atomic_data.ionization_energies_asd (H I, He II,
Li III, Be IV); materials.visible_light.wavelength_range_nasa; history.balmer-hydrogen-lines-1885.

How the registry numbers check (work/ch17/flags_registry.json) is handled here:
- N2: the H shell rows of ASD are defined differently from the D rows. The H-D comparison uses only
  the two ionization limits (IE(D)/IE(H) against the reduced masses); the H alpha - D alpha shift is
  printed only as computed from the masses, and species.D.balmer_alpha_asd is never compared with an
  H row. The line comparisons (formula against levels) use the all-level centroids of n = 2 and 3
  (computed from ASD's fine-structure rows, weights 2J + 1) and the shell rows for n >= 4; the
  script asserts that the printed agreement (parts in 10^5) does not depend on that choice. The
  air-vacuum fraction compares ASD's Ritz air wavelengths with vacuum wavelengths from the shell
  rows, the levels the Ritz values come from.
- N4: no A values are used.
- N5: the H, D limits and the He II, Li III, Be IV energies are NIST's evaluated (theoretical)
  values; the text calls them "the evaluated ionization energy" / "NIST's value", never measured.
- N11: ionization energies in eV from atomic_data.ionization_energies_asd; the cm-1 table is not
  read. The H and D limits in cm-1 come from the level tables, converted with hc/e where needed.
- N1, N3, N6-N10, N12 concern other sections' keys and are not used here.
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

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch17_01")


def sci(x, n=3):
    """(mantissa, exponent) strings of x in scientific notation with n significant figures."""
    e = int(math.floor(math.log10(abs(x))))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return f"{m:.{n - 1}f}", f"{e}"


def add_sci(key, x, n=3):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def comma(s):
    """Thousands commas for the integer part of a decimal string (prose style, 109,677.6)."""
    neg = s.startswith("-")
    s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    ip = f"{int(ip):,}"
    return ("-" if neg else "") + ip + ("." + fp if fp else "")


# ---------------------------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------------------------
h, c, e, eps0, NA = const("h"), const("c"), const("e"), const("epsilon_0"), const("N_A")
me, mp, md, malpha = const("m_e"), const("m_p"), const("m_d"), const("m_alpha")
Rinf, a0, Eh = const("R_inf"), const("a_0"), const("E_h")       # m-1, m, J
hbar = h / (2 * math.pi)
EV = e                                                          # J per eV (exact)

# what sets the constants: the formulas of the text reproduce the stored CODATA values
Rinf_formula = me * e ** 4 / (8 * eps0 ** 2 * h ** 3 * c)
a0_formula = 4 * math.pi * eps0 * hbar ** 2 / (me * e ** 2)
assert abs(Rinf_formula / Rinf - 1) < 1e-9
assert abs(a0_formula / a0 - 1) < 1e-9
assert abs(Eh / (2 * h * c * Rinf) - 1) < 1e-10
assert abs(Eh / (e ** 2 / (4 * math.pi * eps0 * a0)) - 1) < 1e-9
assert abs(hbar ** 2 / (me * a0 ** 2) / Eh - 1) < 1e-9          # used in the challenge


def mu_over_me(mN):
    return 1.0 / (1.0 + me / mN)


muH, muD, muHe = mu_over_me(mp), mu_over_me(md), mu_over_me(malpha)
Rinf_cm = Rinf / 100.0                       # cm-1
RH_cm = Rinf_cm * muH                        # cm-1
RD_cm = Rinf_cm * muD
RHe_cm = Rinf_cm * muHe
hcRinf_eV = h * c * Rinf / EV
hcRH_eV = hcRinf_eV * muH
Eh_eV = Eh / EV
a0_pm = a0 * 1e12

val.add("s171-a0-pm", sig(a0_pm, 4))                           # 52.92 pm, as in Section 13.4
val.add("s171-Eh-eV", sig(Eh_eV, 5))                           # 27.211 eV
val.add("s171-Eh-eV3", sig(Eh_eV, 3))                          # 27.2 eV
val.add("s171-hcRinf-eV", sig(hcRinf_eV, 6))                   # 13.6057 eV
add_sci("s171-Eh-J", Eh, 4)                                    # 4.360e-18 J
val.add("s171-Rinf-cm", comma(f"{Rinf_cm:.2f}"))               # 109,737.32 cm-1
add_sci("s171-Rinf-m", Rinf, 7)                                # 1.097373e7 m-1
val.add("s171-RH-cm", comma(f"{RH_cm:.2f}"))                   # 109,677.58 cm-1
RH_m_print = add_sci("s171-RH-m", RH_cm * 100, 7)              # 1.096776e7 m-1 (printed)
val.add("s171-muH", f"{muH:.5f}")                              # 0.99946
val.add("s171-muH-pct", sig(100 * (1 - muH), 2))               # 0.054 percent
add_sci("s171-me-over-mp", me / mp, 4)                         # 5.446e-4
lin_err = abs((1 - me / mp) - muH)                             # error of mu/me ~ 1 - me/mN
add_sci("s171-lin-err", lin_err, 1)                            # 3e-7
assert abs(me / (me + mp) - (1 - muH)) < 1e-15                 # CM offset equals 1 - mu/me

# ---------------------------------------------------------------------------------------------
# Measured (evaluated) hydrogen data
# ---------------------------------------------------------------------------------------------
H_LEV = DATA["species"]["H"]["energy_levels_asd"]["value"]
shell = {int(r["conf"]): r["level"] for r in H_LEV if r["conf"].isdigit()}   # n = 2..12, cm-1
shell[1] = 0.0
IE_H_cm = [r["level"] for r in H_LEV if r["conf"] == "limit"][0]
D_LEV = DATA["species"]["D"]["energy_levels_asd"]["value"]
IE_D_cm = [r["level"] for r in D_LEV if r["conf"] == "limit"][0]
IE = {r["spectrum"]: r["IE"] for r in DATA["atomic_data"]["ionization_energies_asd"]["value"]}
IE_H = IE["H I"]
assert abs(IE_H_cm * 100 * h * c / EV - IE_H) < 1e-9           # the two tables agree (N11)

# all-level centroids of n = 2 and 3 from the fine-structure rows (N2 check)
def centroid(n):
    rows = [r for r in H_LEV if r["conf"][:-1] == str(n) and r["conf"][-1] in "spd"]
    w = [2 * eval(r["J"]) + 1 for r in rows]
    return sum(wi * r["level"] for wi, r in zip(w, rows)) / sum(w)


cent = {1: 0.0, 2: centroid(2), 3: centroid(3)}
# N2: the levels used for the lines are the all-level centroids for n = 2 and 3 (from ASD's
# fine-structure rows) and the shell rows for n >= 4, where no fine-structure rows are stored and
# the fine structure (and with it the ambiguity of the row's definition) is smaller still.
lev = dict(shell)
lev.update(cent)

BAL_AIR = {int(r["upper"]): r["ritz_wl"] / 10.0 for r in DATA["species"]["H"]["balmer_lines_asd"]["value"]}  # nm, air
VIS = DATA["materials"]["visible_light"]["wavelength_range_nasa"]["value"]       # [380, 700] nm
val.add("s171-vis-lo", f"{VIS[0]}")
val.add("s171-vis-hi", f"{VIS[1]}")
val.add("s171-balmer-year", f"{DATA['history']['balmer-hydrogen-lines-1885']['year']}")


def lam_formula(n1, n2, R_cm=RH_cm, Z=1):
    """Vacuum wavelength (nm) from 1/lambda = Z^2 R (1/n1^2 - 1/n2^2)."""
    return 1e7 / (Z ** 2 * R_cm * (1 / n1 ** 2 - 1 / n2 ** 2))


def lam_levels(n1, n2, levels=None):
    """Vacuum wavelength (nm) from the measured levels."""
    levels = lev if levels is None else levels
    return 1e7 / (levels[n2] - levels[n1])


def E_n_eV(n, Z=1, mu=muH):
    return -Z ** 2 * mu * hcRinf_eV / n ** 2


# ---------------------------------------------------------------------------------------------
# Entry and the Coulomb potential
# ---------------------------------------------------------------------------------------------
lamHa_f, lamHa_l = lam_formula(2, 3), lam_levels(2, 3)
val.add("s171-ha-formula", f"{lamHa_f:.2f}")                   # 656.47 nm
val.add("s171-ha-levels", f"{lamHa_l:.2f}")                    # 656.46 nm
val.add("s171-ha-diff", f"{lamHa_f - lamHa_l:.3f}")            # 0.007 nm
val.add("s171-ha-ppm5", sig(1e5 * (lamHa_f - lamHa_l) / lamHa_l, 1))  # 1 part in 1e5
# the opening prints three decimals, so that the "about 1 part in 1e5" follows from the printed pair
ha_f3, ha_l3 = f"{lamHa_f:.3f}", f"{lamHa_l:.3f}"                # 656.470, 656.461 nm
val.add("s171-ha-f3", ha_f3)
val.add("s171-ha-l3", ha_l3)
assert sig(1e5 * (float(ha_f3) - float(ha_l3)) / float(ha_l3), 1) == sig(1e5 * (lamHa_f - lamHa_l) / lamHa_l, 1)
val.add("s171-V-a0", sig(-Eh_eV, 3))                           # -27.2 eV at r = a0
T_ROOM = 298.0
val.add("s171-T-room", "298")

# ---------------------------------------------------------------------------------------------
# Ground state and ionization energy
# ---------------------------------------------------------------------------------------------
val.add("s171-E1-fixed", sig(-hcRinf_eV, 6))                   # -13.6057 eV
val.add("s171-hcRH-eV", sig(hcRH_eV, 6))                       # 13.5983 eV
val.add("s171-hcRH-eV5", sig(hcRH_eV, 5))                      # 13.598 eV
assert sig(hcRH_eV, 5) == sig(IE_H, 5)                         # "agrees to these five figures"
val.add("s171-IE-H", sig(IE_H, 6))                             # 13.5984 eV
val.add("s171-IE-H3", sig(IE_H, 3))                            # 13.6 eV
ie_excess = IE_H / hcRH_eV - 1
val.add("s171-IE-excess5", sig(1e5 * ie_excess, 2))            # 1.1 parts in 1e5
val.add("s171-IE-H-cm", comma(f"{IE_H_cm:.2f}"))               # 109,678.77 cm-1
val.add("s171-IE-minus-RH-cm", sig(IE_H_cm - RH_cm, 3))        # 1.19 cm-1
# N1: the 1.1 parts in 1e5 must follow from the two printed wavenumbers (109,678.77 and 109,677.58)
_ie_p, _rh_p = float(f"{IE_H_cm:.2f}"), float(f"{RH_cm:.2f}")
assert sig(1e5 * (_ie_p / _rh_p - 1), 2) == sig(1e5 * ie_excess, 2)
# relativity with the electron's spin (Dirac, 1s): relative deepening alpha^2/4 of the ground level;
# it overshoots the observed excess, and smaller effects take back about a fifth of it
alpha = const("alpha")
rel_1s = alpha ** 2 / 4
val.add("s171-rel5", sig(1e5 * rel_1s, 2))                     # 1.3 parts in 1e5
back = (rel_1s - ie_excess) / rel_1s
assert 0.15 < back < 0.25, back                                # "about a fifth"
IE_kJ = IE_H * NA * EV / 1000                                  # kJ/mol
D_HH = round(2 * DATA["species"]["H"]["dHf_298_g"]["value"], 1)   # H-H bond enthalpy, as in 0.1
val.add("s171-IE-kJ", f"{IE_kJ:.0f}")                          # 1312 kJ/mol (commas only from 10,000)
val.add("s171-DHH", f"{D_HH:.1f}")                             # 436.0 kJ/mol
val.add("s171-IE-DHH", sig(IE_kJ / D_HH, 2))                   # 3.0
Rinf_unc = float(DATA["constants"]["R_inf"]["uncertainty"].split()[0])
add_sci("s171-Rinf-rel", Rinf_unc / Rinf, 1)                   # 1e-12
# misconception: mean kinetic and potential energy in the ground state (fixed nucleus is enough)
val.add("s171-ke-1s", sig(hcRH_eV, 3))                         # 13.6 eV
val.add("s171-pe-1s", sig(-2 * hcRH_eV, 3))                    # -27.2 eV
val.add("s171-E1-3", sig(-hcRH_eV, 3))                         # -13.6 eV

# levels for the text and the figure (formula, hydrogen reduced mass)
for n in range(1, 7):
    val.add(f"s171-E{n}", sig(E_n_eV(n), 3))
val.add("s171-E2-E1", sig(E_n_eV(2) - E_n_eV(1), 3))           # 10.2 eV
val.add("s171-E3-E2", sig(E_n_eV(3) - E_n_eV(2), 3))           # 1.89 eV
val.add("s171-E21-kT", sig((E_n_eV(2) - E_n_eV(1)) * EV / (const("k_B") * T_ROOM), 2))  # ~400

# ---------------------------------------------------------------------------------------------
# Lines: formula against levels (table), series limits, Balmer's constant, air
# ---------------------------------------------------------------------------------------------
TABLE = [("lya", 1, 2), ("lyb", 1, 3), ("ha", 2, 3), ("hb", 2, 4), ("hg", 2, 5), ("hd", 2, 6)]
rel = []
for key, n1, n2 in TABLE:
    lf, ll = lam_formula(n1, n2), lam_levels(n1, n2)
    val.add(f"s171-tab-{key}-f", f"{lf:.4f}")                 # four decimals (N2 of the check)
    val.add(f"s171-tab-{key}-l", f"{ll:.4f}")
    d = 1e5 * (lf - ll) / ll
    val.add(f"s171-tab-{key}-d", f"{d:.1f}")
    # the last column must follow from the two printed wavelengths
    dp = 1e5 * (float(f"{lf:.4f}") - float(f"{ll:.4f}")) / float(f"{ll:.4f}")
    assert f"{dp:.1f}" == f"{d:.1f}", (key, dp, d)
    rel.append(d)
    # N2: with ASD's shell rows instead of the centroids the difference changes by < 0.4e-5,
    # so "about one part in 10^5" does not depend on the choice
    ls = lam_levels(n1, n2, shell)
    assert abs(1e5 * (lf - ls) / ls - d) < 0.4, (key, d, 1e5 * (lf - ls) / ls)
val.add("s171-tab-dmin", f"{min(rel):.1f}")
val.add("s171-tab-dmax", f"{max(rel):.1f}")
assert 0.5 < min(rel) and max(rel) < 2.0
val.add("s171-lya-f", f"{lam_formula(1, 2):.1f}")              # 121.6 nm
lim = {n1: n1 ** 2 * 1e7 / RH_cm for n1 in (1, 2, 3, 4)}       # series limits, nm
val.add("s171-lim-ly", f"{lim[1]:.2f}")                        # 91.18 nm
val.add("s171-lim-ba", f"{lim[2]:.2f}")                        # 364.70 nm
val.add("s171-lim-ba1", f"{lim[2]:.1f}")                       # 364.7 nm
val.add("s171-lim-3", f"{lim[3]:.1f}")                         # 820.6 nm
# air against vacuum, Balmer lines: (lambda_vac - lambda_air)/lambda_vac from the stored values
airfrac = [(lam_levels(2, n, shell) - BAL_AIR[n]) / lam_levels(2, n, shell) for n in BAL_AIR]
val.add("s171-air-1e4", sig(1e4 * float(np.mean(airfrac)), 1))  # 3 parts in 1e4
assert all(2.6e-4 < x < 3.0e-4 for x in airfrac)
val.add("s171-ha-air", f"{BAL_AIR[3]:.2f}")                    # 656.28 nm (air, Ritz)
# how close the Balmer lines come: n2 = 8 is the last stored line
val.add("s171-b8-levels", f"{lam_levels(2, 8):.1f}")

# ---------------------------------------------------------------------------------------------
# Worked example: the blue-green line (n = 4 -> 2) and the violet line (5 -> 2)
# ---------------------------------------------------------------------------------------------
def identify(n2_true, prefix):
    lam = float(f"{lam_levels(2, n2_true):.2f}")               # printed, nm
    val.add(prefix + "-lam", f"{lam:.2f}")
    val.add(prefix + "-air", f"{BAL_AIR[n2_true]:.1f}")       # an identifier only, as in 13.3's prose
    prod = lam * 1e-9 * RH_m_print                             # lambda R_H from printed values
    val.add(prefix + "-prod", f"{prod:.4f}")
    inv = float(f"{1 / prod:.5f}")
    val.add(prefix + "-inv", f"{inv:.5f}")
    diff = 0.25 - inv
    val.add(prefix + "-diff", f"{diff:.5f}")
    n2 = diff ** -0.5
    val.add(prefix + "-n2", f"{n2:.2f}")
    assert abs(n2 - n2_true) < 0.005
    return lam


identify(4, "s171-ex")
identify(5, "s171-yt")
val.add("s171-ex-quarter", f"{1 / 2 ** 2:.5f}")                # 1/n1^2 = 0.25000, to the next term's decimals
val.add("s171-ex-lya-eV", sig(E_n_eV(2) - E_n_eV(1), 3))       # 10.2 eV, smallest Lyman energy

# ---------------------------------------------------------------------------------------------
# Hydrogen-like ions and the reduced mass
# ---------------------------------------------------------------------------------------------
ratios = {Z: IE[s] / IE_H for Z, s in ((2, "He II"), (3, "Li III"), (4, "Be IV"))}
val.add("s171-ie-he", sig(IE["He II"], 5))                     # 54.418 eV
val.add("s171-ie-li", sig(IE["Li III"], 5))                    # 122.45 eV
val.add("s171-ie-be", sig(IE["Be IV"], 5))                     # 217.72 eV
val.add("s171-ratio-he", f"{ratios[2]:.4f}")                   # 4.0018
val.add("s171-ratio-li", f"{ratios[3]:.4f}")                   # 9.0050
val.add("s171-ratio-be", f"{ratios[4]:.4f}")                   # 16.0106
pred_he = 4 * muHe / muH
val.add("s171-pred-he", f"{pred_he:.4f}")                      # 4.0016
dev = {Z: 100 * (ratios[Z] / Z ** 2 - 1) for Z in ratios}
val.add("s171-dev-max-pct", sig(max(dev.values()), 1))         # 0.07 percent
ex_he = IE["He II"] / (4 * muHe * hcRinf_eV) - 1
val.add("s171-he-excess5", sig(1e5 * ex_he, 2))                # 4.5 parts in 1e5
val.add("s171-a-he-pm", sig(a0_pm / 2 / muHe, 3))              # 26.5 pm, trial length a for He+
# deuterium: ionization limits only (N2)
dIE_meas = IE_D_cm - IE_H_cm
dIE_pred = IE_H_cm * (muD / muH - 1)
val.add("s171-dIE-meas", f"{dIE_meas:.2f}")                    # 29.84 cm-1
val.add("s171-dIE-pred", f"{dIE_pred:.2f}")                    # 29.84 cm-1
assert f"{dIE_meas:.2f}" == f"{dIE_pred:.2f}"
val.add("s171-IE-D-cm", comma(f"{IE_D_cm:.2f}"))               # 109,708.61 cm-1
val.add("s171-dIE-pct", sig(100 * dIE_meas / IE_H_cm, 2))      # 0.027 percent
shift_HD = lamHa_l * (1 - muH / muD)                           # computed from the masses (N2)
val.add("s171-shift-HD", sig(shift_HD, 2))                     # 0.18 nm
val.add("s171-md-mp", f"{md / mp:.5f}")                        # 1.99901
val.add("s171-md-mp3", sig(md / mp, 3))                        # 2.00 in prose (D24, formatting.md 7)
val.add("s171-malpha-mp", f"{malpha / mp:.4f}")

# ---------------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------------
# P0 a0 and R_inf from the constants (printed results from the printed five-figure inputs)
pc = {k: add_sci("s171-pc-" + k, v, 5) for k, v in
      (("h", h), ("me", me), ("e", e), ("eps0", eps0), ("c", c))}
pc_a0 = pc["eps0"] * pc["h"] ** 2 / (math.pi * pc["me"] * pc["e"] ** 2)          # m
pc_Rinf = pc["me"] * pc["e"] ** 4 / (8 * pc["eps0"] ** 2 * pc["h"] ** 3 * pc["c"])  # m-1
val.add("s171-pc-a0-pm", sig(pc_a0 * 1e12, 4))                 # 52.92 pm
assert sig(pc_a0 * 1e12, 4) == sig(a0_pm, 4)
add_sci("s171-pc-Rinf-m", pc_Rinf, 4)                          # 1.097e7 m-1
add_sci("s171-pc-Rinf-cm", pc_Rinf / 100, 4)                   # 1.097e5 cm-1
assert sci(pc_Rinf, 4) == sci(Rinf, 4)
# P1 Lyman limit
val.add("s171-p1-lam", f"{lim[1]:.2f}")
val.add("s171-p1-eV", sig(hcRH_eV, 4))                         # 13.60 eV
# P2 ionization from n = 2: energy in eV, kJ/mol, longest wavelength
E2i = hcRH_eV / 4
val.add("s171-p2-eV", sig(E2i, 3))                             # 3.40 eV
evkj = NA * EV / 1000
val.add("s171-p2-evkj", f"{evkj:.3f}")                         # 96.485 kJ/mol per eV
# D24 (version 2, PC-031): results are carried unrounded and rounded once, for printing
val.add("s171-p2-kJ", sig(E2i * evkj, 3))                      # 328 kJ/mol
val.add("s171-p2-lam", f"{lim[2]:.1f}")                        # 364.7 nm
# P3 Li2+ from Z^2 (unrounded intermediates, D24; PC-031)
# The item's datum is hydrogen's value as the item prints it, 13.5984 eV (s171-IE-H); 9 times it is
# exact to four decimals, and nothing computed is rounded before the next step.
IE_H_given = float(sig(IE_H, 6))                               # 13.5984 eV, the item's datum
p3_pred = 9 * IE_H_given                                       # 122.3856 eV (exact product)
p3_ie = IE['Li III']                                           # 122.454 eV
val.add("s171-p3-pred", f"{p3_pred:.4f}")                      # v1 printed 122.386
val.add("s171-p3-ie", f"{p3_ie:.3f}")
val.add("s171-p3-pct", sig(100 * (p3_ie - p3_pred) / p3_ie, 2))   # 0.056 percent
p3_inf = p3_pred * (1 + me / mp)                               # upper limit, infinitely heavy nucleus
# numbers flag N1 (version 2): in (b) the limit and NIST's value print to four decimals, so that the
# printed product and the printed gap follow from the printed numbers
val.add("s171-p3-inf", f"{p3_inf:.4f}")                        # 122.4523 eV (v1 122.453)
val.add("s171-p3-ie4", f"{p3_ie:.4f}")                         # 122.4544 eV
val.add("s171-p3-gap", f"{p3_ie - p3_inf:.4f}")                # 0.0021 eV below NIST's value (v1: 0.001)
assert f"{float(f'{p3_ie:.4f}') - float(f'{p3_inf:.4f}'):.4f}" == f"{p3_ie - p3_inf:.4f}"
assert f"{p3_pred * (1 + float(sig(me / mp, 4))):.4f}" == f"{p3_inf:.4f}"   # with the printed 5.446e-4
assert p3_inf < p3_ie
# P4 He+ first Lyman line
val.add("s171-RHe-cm", comma(f"{RHe_cm:.1f}"))                 # 109,722.3 cm-1
val.add("s171-muHe", f"{muHe:.6f}")
lamHe_lya = lam_formula(1, 2, RHe_cm, 2)
val.add("s171-p4-lam", f"{lamHe_lya:.2f}")                     # 30.38 nm
val.add("s171-p4-ratio", f"{lam_formula(1, 2) / lamHe_lya:.3f}")   # 4.002
val.add("s171-p4-wn", comma(f"{3 * RHe_cm:.0f}"))              # 329,167 cm-1
# P5 He+ 6 -> 4 against H alpha (both from the formula)
lamHe64 = lam_formula(4, 6, RHe_cm, 2)
val.add("s171-p5-he", f"{lamHe64:.2f}")                        # 656.20 nm
val.add("s171-p5-h", f"{lamHa_f:.2f}")                         # 656.47 nm
val.add("s171-p5-diff", f"{lamHa_f - lamHe64:.2f}")            # 0.27 nm
val.add("s171-p5-ratio", f"{RH_cm / RHe_cm:.6f}")
# P6 minimum of V_eff for l = 1 (fixed nucleus): r = 2 a0, V = -E_h/4
val.add("s171-p6-r", sig(2 * a0_pm, 3))                        # 106 pm
val.add("s171-p6-V", sig(-Eh_eV / 4, 3))                       # -6.80 eV
# C1 n = 2, l = 1 by substitution: E = -E_h/8 (fixed nucleus)
val.add("s171-c1-E", sig(-Eh_eV / 8, 3))                       # -3.40 eV
# C2 m_e/m_p from IE(D)/IE(H), assuming m_d = 2 m_p
val.add("s171-c2-ied", comma(f"{IE_D_cm:.4f}"))
val.add("s171-c2-ieh", comma(f"{IE_H_cm:.4f}"))
val.add("s171-c2-dd", f"{float(f'{IE_D_cm:.4f}') - float(f'{IE_H_cm:.4f}'):.4f}")  # from printed
r_DH = IE_D_cm / IE_H_cm
assert f"{(float(f'{IE_D_cm:.4f}') - float(f'{IE_H_cm:.4f}')) / float(f'{IE_H_cm:.4f}') * 1e4:.4f}" == f"{(r_DH - 1) * 1e4:.4f}"
add_sci("s171-c2-rm1", r_DH - 1, 6)                            # 2.72093e-4 (six figures, numbers flag N3)
x_est = (r_DH - 1) / (1 - r_DH / 2)
xe_p = add_sci("s171-c2-x", x_est, 6)                          # 5.44334e-4
xa_p = add_sci("s171-c2-acc", me / mp, 6)                      # 5.44617e-4
assert sig(100 * abs(xe_p / xa_p - 1), 2) == sig(100 * abs(x_est / (me / mp) - 1), 2)   # N3: printed pair gives 0.052
val.add("s171-c2-pct", sig(100 * abs(x_est / (me / mp) - 1), 2))   # 0.052 percent, unrounded (D24, PC-031; v1 0.053)
x_exact = (r_DH - 1) / (1 - r_DH * mp / md)
print("C2 check: x_exact/x_true - 1 = %.2e" % (x_exact / (me / mp) - 1))
assert abs(x_exact / (me / mp) - 1) < 1e-4
add_sci("s171-c2-xexact", x_exact, 4)
val.add("s171-c2-md2mp", f"{md / (2 * mp):.5f}")               # 0.99950
val.add("s171-c2-den", f"{1 - r_DH / 2:.6f}")
# C3 ranges of the first four series
for n1 in (1, 2, 3, 4):
    val.add(f"s171-c3-lim{n1}", f"{lim[n1]:.1f}")
    val.add(f"s171-c3-first{n1}", f"{lam_formula(n1, n1 + 1):.1f}")
assert lam_formula(1, 2) < lim[2] and lim[4] < lam_formula(3, 4)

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
})

# Figure 1: effective potential of hydrogen (nucleus held fixed), l = 0, 1, 2
X0, X1, Y0, Y1 = 0.0, 15.0, -10.0, 6.0
x = np.linspace(0.2, X1, 1500)


def veff(xx, l):
    return Eh_eV * (-1 / xx + l * (l + 1) / (2 * xx ** 2))


fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
cent1 = Eh_eV * 1 / x ** 2
ax.plot(x, cent1, color=NAVY, lw=1.2, ls=(0, (1.2, 1.6)))
ax.plot(x, veff(x, 0), color=GARNET, lw=1.5)
ax.plot(x, veff(x, 1), color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.plot(x, veff(x, 2), color=DGOLD, lw=1.4, ls=(0, (6, 2, 1.5, 2)))
ax.text(3.6, -8.6, r"$l$ = 0 (Coulomb term)", color=GARNET, ha="left", va="center")
ax.text(2.0, veff(2.0, 1) - 0.75, r"$l$ = 1", color=BLUE, ha="center", va="top")
ax.text(6.0, veff(6.0, 2) + 0.45, r"$l$ = 2", color=DGOLD, ha="center", va="bottom")
ax.text(4.6, 2.2, "centrifugal term, " + r"$l$ = 1", color=NAVY, ha="left", va="center")
ax.set_xticks([0, 3, 6, 9, 12, 15])
ax.set_xlim(X0, X1)
ax.set_ylim(Y0, Y1)
ax.set_xlabel(r"Distance from the nucleus, $r$/$a_0$")
ax.set_ylabel(r"Effective potential, $V_\mathrm{eff}$/eV")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch17_01_veff." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch17_01_veff.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Distance, r/a0", "Effective potential, l = 0 (Coulomb term)/eV",
                "Effective potential, l = 1/eV", "Effective potential, l = 2/eV",
                "Centrifugal term, l = 1/eV"])
    for xx in [0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 10, 12, 15]:
        w.writerow([f"{xx:g}", f"{veff(xx, 0):.3f}", f"{veff(xx, 1):.3f}", f"{veff(xx, 2):.3f}",
                    f"{Eh_eV / xx ** 2:.3f}"])

val.add("s171-f1-alt", (
    "Graph of the effective potential of hydrogen against distance: for l = 1 and 2 the "
    "centrifugal term makes the well shallower and moves it outward."))
val.add("s171-f1-long", (
    f"The horizontal axis is the distance r from the nucleus in Bohr radii, 0 "
    f"to {X1:.0f}, and the vertical axis the effective potential in electronvolts, "
    f"−{abs(Y0):.0f} to {Y1:.0f}; a dotted line marks zero. The solid curve for l = 0, the Coulomb "
    f"term alone, enters the plot from below at about {sig(-Eh_eV / Y0, 2)} Bohr radii (at one Bohr "
    f"radius it is {sig(veff(1.0, 0), 3).replace('-', '−')} electronvolts, below the plotted range) "
    f"and rises toward zero far away. The dotted curve is the centrifugal "
    f"term for l = 1, positive and steep at small r. Their sum, the dashed curve "
    f"for l = 1, crosses zero at one Bohr radius and has its minimum, "
    f"{sig(veff(2.0, 1), 3).replace('-', '−')} electronvolts, at two Bohr radii. The dash-dot curve "
    f"for l = 2 crosses zero at three Bohr radii and has a shallower minimum, "
    f"{sig(veff(6.0, 2), 3).replace('-', '−')} electronvolts, at six Bohr radii. Far from the "
    f"nucleus all three curves approach zero from below."))
assert abs(veff(2.0, 1) - (-Eh_eV / 4)) < 1e-12 and abs(veff(6.0, 2) - (-Eh_eV / 12)) < 1e-12
val.add("s171-f1-min1", sig(veff(2.0, 1), 3))
val.add("s171-f1-min2", sig(veff(6.0, 2), 3))

N2MAX = 40                                                     # lines drawn in panel (b)
# Figure 2: levels n = 1-6 (formula, hydrogen), Lyman and Balmer arrows; (b) the lines on a
# wavelength axis with the visible range shaded
fig = plt.figure(figsize=(3.25, 4.1))
gs = fig.add_gridspec(2, 1, height_ratios=[3.3, 0.75], hspace=0.42)
ax = fig.add_subplot(gs[0])
ax.set_xlim(0, 1)
ax.set_ylim(-14.6, 0.9)
for n in range(1, 7):
    ax.plot([0.03, 0.80], [E_n_eV(n)] * 2, color=SLATE, lw=0.9)
ax.plot([0.03, 0.80], [0, 0], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
# level labels: n = 1, 2 beside their lines; the crowded top lines get labels spread out
# vertically, each joined to its line(s) by a thin leader
for n in (1, 2):
    ax.text(0.86, E_n_eV(n), f"$n$ = {n}", ha="left", va="center")
LAB_Y = [((3,), -1.95, r"$n$ = 3"), ((4,), -1.2, r"$n$ = 4"),
         ((5, 6), -0.45, r"$n$ = 5, 6, …"), ((0,), 0.3, r"$n$ = ∞")]
for ns, yl, txt in LAB_Y:
    for n in ns:
        ye = 0.0 if n == 0 else E_n_eV(n)
        ax.plot([0.805, 0.85], [ye, yl], color=SLATEB, lw=0.5)
    ax.text(0.86, yl, txt, ha="left", va="center")
ly_x = [0.07, 0.15, 0.23]
for xx, n2 in zip(ly_x, (2, 3, 4)):
    ax.annotate("", xy=(xx, E_n_eV(1)), xytext=(xx, E_n_eV(n2)),
                arrowprops=dict(arrowstyle="-|>", color=GARNET, lw=1.2, mutation_scale=7,
                                shrinkA=0, shrinkB=0))
    ax.text(xx + 0.012, -9.0, f"{lam_formula(1, n2):.1f} nm", rotation=90, ha="left",
            va="center", color=GARNET, fontsize=7)
ba_x = [0.42, 0.50, 0.58, 0.66]
for xx, n2 in zip(ba_x, (3, 4, 5, 6)):
    ax.annotate("", xy=(xx, E_n_eV(2)), xytext=(xx, E_n_eV(n2)),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.2, mutation_scale=7,
                                shrinkA=0, shrinkB=0))
    ax.text(xx + 0.012, E_n_eV(2) - 0.35, f"{lam_formula(2, n2):.1f} nm", rotation=90,
            ha="left", va="top", color=BLUE, fontsize=7)
ax.text(0.31, -12.3, "Lyman series\n(ultraviolet)", color=GARNET, ha="left", va="center")
ax.text(0.42, -8.9, "Balmer series\n(visible and\nnear ultraviolet)", color=BLUE, ha="left", va="center")
ax.set_xticks([])
for s in ("top", "right", "bottom"):
    ax.spines[s].set_visible(False)
ax.set_ylabel(r"Energy, $E$/eV")
ax.text(-0.22, 1.02, "(a)", transform=ax.transAxes, ha="left", va="bottom", fontweight="bold")

bx = fig.add_subplot(gs[1])
WL0, WL1 = 50, 720
bx.axvspan(VIS[0], VIS[1], color=GOLD_TINT, lw=0)
bx.text((VIS[0] + VIS[1]) / 2, 1.08, "visible", ha="center", va="bottom")
for n2 in range(2, N2MAX + 1):
    bx.plot([lam_formula(1, n2)] * 2, [0, 1], color=GARNET, lw=0.8 if n2 > 4 else 1.2)
for n2 in range(3, N2MAX + 1):
    bx.plot([lam_formula(2, n2)] * 2, [0, 1], color=BLUE, lw=0.8 if n2 > 6 else 1.2)
bx.text(lim[1] - 14, 0.5, "Lyman", color=GARNET, ha="right", va="center")
bx.text(lim[2] - 14, 0.5, "Balmer", color=BLUE, ha="right", va="center")
bx.set_xlim(WL0, WL1)
bx.set_ylim(0, 1)
bx.set_yticks([])
for s in ("top", "right", "left"):
    bx.spines[s].set_visible(False)
bx.set_xlabel(r"Wavelength in vacuum, $\lambda$/nm")
bx.text(-0.22, 1.25, "(b)", transform=bx.transAxes, ha="left", va="bottom", fontweight="bold")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch17_01_levels." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch17_01_levels.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Line", "Upper level n2", "Lower level n1", "Upper energy/eV", "Lower energy/eV",
                "Vacuum wavelength/nm"])
    for name, n1, n2 in (("Lyman alpha", 1, 2), ("Lyman beta", 1, 3), ("Lyman gamma", 1, 4),
                         ("Balmer alpha", 2, 3), ("Balmer beta", 2, 4), ("Balmer gamma", 2, 5),
                         ("Balmer delta", 2, 6), ("Lyman limit", 1, 0), ("Balmer limit", 2, 0)):
        if n2 == 0:
            w.writerow([name, "∞", n1, "0", f"{E_n_eV(n1):.3f}", f"{lim[n1]:.1f}"])
        else:
            w.writerow([name, n2, n1, f"{E_n_eV(n2):.3f}", f"{E_n_eV(n1):.3f}",
                        f"{lam_formula(n1, n2):.1f}"])

n_vis = sum(1 for n in range(3, N2MAX + 1) if lam_formula(2, n) >= VIS[0])
assert n_vis == 7
WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
n_vis_w = WORDS[n_vis]                                         # numbers one to nine in words
ly = ", ".join(f"{lam_formula(1, n):.1f}" for n in (2, 3, 4))
ba = ", ".join(f"{lam_formula(2, n):.1f}" for n in (3, 4, 5, 6))
val.add("s171-f2-alt", (
    "Energy-level diagram of hydrogen: the levels crowd toward zero, so lines ending on n = 1 are "
    "ultraviolet and the first lines ending on n = 2 visible."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
val.add("s171-f2-long", (
    f"Panel (a) is a vertical energy axis in electronvolts from about −14.6 to 0, with the computed "
    f"levels as horizontal lines: n = 1 at {sig(E_n_eV(1), 3).replace('-', '−')}, "
    f"n = 2 at {sig(E_n_eV(2), 3).replace('-', '−')} and n = 3 at "
    f"{sig(E_n_eV(3), 3).replace('-', '−')} electronvolts, then n = 4, 5 and 6 crowding toward "
    f"the dotted line at zero, the ionization limit. Three long arrows run down to n = 1 (the Lyman "
    f"series, labeled {ly} nanometers) and four short ones down to n = 2 (the Balmer series, "
    f"labeled {ba} nanometers). Panel (b) is a wavelength axis from {WL0} to {WL1} nanometers with "
    f"the visible range, {VIS[0]} to {VIS[1]} nanometers, shaded. Lyman lines cluster between "
    f"{lim[1]:.1f} and {lam_formula(1, 2):.1f} nanometers, in the ultraviolet. Balmer lines "
    f"spread from {lam_formula(2, 3):.1f} nanometers toward their limit at {lim[2]:.1f} "
    f"nanometers; the first {n_vis_w} lie in the visible and the rest in the near "
    f"ultraviolet."))
val.add("s171-f2-nvis", f"{n_vis}")
val.add("s171-f2-nvis-w", n_vis_w)
val.add("s171-f2-nmax", f"{N2MAX}")

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
    if key.endswith("-long"):
        assert 50 <= len(text.split()) <= 150, (key, len(text.split()))
val.write()

print("R_H %.3f cm-1, mu/me %.6f, hcR_H %.6f eV, IE %.9f eV, excess %.3e" % (RH_cm, muH, hcRH_eV, IE_H, ie_excess))
print("H alpha: formula %.4f levels %.4f centroid %.4f nm" % (lamHa_f, lamHa_l, 1e7 / (cent[3] - cent[2])))
print("table rel diff 1e-5:", [round(r, 2) for r in rel])
print("centroids n=2 %.4f n=3 %.4f" % (cent[2], cent[3]))
print("ratios", ratios, "pred He", pred_he, "dev pct", dev, "He excess", ex_he)
print("D-H IE %.4f meas, %.4f pred cm-1; shift %.4f nm" % (dIE_meas, dIE_pred, shift_HD))
print("air fractions", [round(a * 1e4, 3) for a in airfrac])
print("C2 x_est %.6e x_exact %.6e true %.6e" % (x_est, x_exact, me / mp))
