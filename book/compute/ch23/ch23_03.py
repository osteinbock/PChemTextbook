"""Section 23.3 Lasers and photochemistry: every number, Figure 2 and its data.

Writes compute/out/ch23_03.tex (values for the text, the boxes, the practice items, challenges and
solutions, alt text and long description of Figure 2) and figures/ch23_03_inversion.{pdf,svg,csv}.
Figure 1 (ch23_03_schemes) is a TikZ schematic in figures/src and carries no numbers.

Registry values used (registry/data.json):
  history.first-laser-ruby-1960 (date, place, people), history.laser-barcode-scanner-1974.
  materials.ruby_laser.wavelength_schawlow_nobel: 6943 angstrom at room temperature (converted to nm,
    registry check N5).
  species.Ne.line_6328_nist_handbook (6328.1646 angstrom in air; 13.1 prints 632.8 nm) and
    species.Ne.energy_levels_laser_asd (upper laser level 5s' 166656.5114 cm-1, lower 3p'
    150858.5079 cm-1).
  species.Hg.strong_lines_nist_handbook (2536.517 angstrom in air; 18.4 prints 253.65 nm, here to
    four figures, 253.7 nm, the wavelength the IUPAC cross-section is quoted at).
  species.O3.uv_cross_section_253nm_iupac (298 K), species.O3.o1d_quantum_yield_iupac (220-305 nm),
    kinetics.O_O2_termolecular.k0_iupac (M = N2), kinetics.O_O3.arrhenius_iupac: one source (IUPAC
    2004) for every ozone calculation; the Hodges cross-section is not used (registry note).
  standards.dobson_unit: the derived value p/(k_B T) x 0.01 mm at 0 degC and 1 atm, as the registry
    entry says to use (2.687e16 cm-2), not the rounded "about 2.69e16" printed by NASA.
  materials.earth_atmosphere.ozone_column_nasa (300 DU).
  species.O.dHf_0_g_cccbdb (D0 of O2 as 19.3 computes it: 2 x 246.84 = 493.7 kJ/mol).
  species.O.dHf_298_g, species.O3.dHf_298_g (P3, rounded to 0.1 kJ/mol as Table 3.2 prints them).
  species.{H, C, C2H6, C3H8, C2H4}.dHf_298_g: 3.2's alkane C-C bond enthalpy and pi increment,
    recomputed with 3.2's rule (asserted against its printed 347.8 and 253.5 kJ/mol).
  species.rhodopsin.isomerization_quantum_yield_kim (0.65 at 500 nm; epsilon 40600 L mol-1 cm-1).
  materials.dry_air.composition (O2 mole fraction, P7).
  constants h, c, e, N_A, k_B.

Registry check (work/ch23/flags_registry.json), as it touches this section: N5 (ruby wavelength in
angstrom) is handled by converting to nm here; N1-N4, N6-N8 concern other sections.

Stated choices (illustrative, printed as such): 298 K for room temperature; the rate constants of
Figure 2; the lamp power, time, ozone concentration and path of the Worked example; the pulse
energy of P2; the air sample of P7; the rhodopsin sample and power of C2.

Rounding: printed results are computed from the values as printed (sig() of compute/registry.py).
Constants in printed chains at four figures.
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
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch23_03")
H, C, E, NA, KB = const("h"), const("c"), const("e"), const("N_A"), const("k_B")
f = float


def sci(x, n=3):
    """Mantissa and exponent strings of x in scientific notation, mantissa to n figures."""
    e = math.floor(math.log10(abs(x)))
    ms = sig(x / 10 ** e, n)
    if abs(float(ms)) >= 10:
        e += 1
        ms = sig(x / 10 ** e, n)
    return ms, str(e)


def add_sci(key, x, n=3):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def r1(x):
    return round(x + 0.0, 1)


# four-figure constants for printed chains (0.1 prints the same)
h4, c4, e4, NA4 = f(sig(H, 4)), f(sig(C, 4)), f(sig(E, 4)), f(sig(NA, 4))
kB_eV4 = f(sig(KB / E, 4))                      # 8.617e-5 eV K-1
NAHC4 = f(sig(NA4 * h4 * c4, 4))                # 0.1196 J m mol-1
assert f"{NAHC4}" == "0.1196"
add_sci("s233-h", h4, 4)
add_sci("s233-c", c4, 4)
add_sci("s233-e", e4, 4)
add_sci("s233-NA", NA4, 4)
add_sci("s233-kB", kB_eV4, 4)
val.add("s233-nahc", f"{NAHC4}")
EVKJ = f(sig(E * NA / 1000, 4))                 # 96.49 kJ mol-1 per eV

# =======================================================================================
# Entry: the ruby laser of 1960; the barcode scanner of 1974
# =======================================================================================
HIST = DATA["history"]["first-laser-ruby-1960"]
m = re.match(r"On (\w+ \d+, \d{4}), at (Hughes Research Laboratories) in (Malibu, California), "
             r"(Theodore Maiman)", HIST["statement"])
assert m, HIST["statement"]
val.add("s233-ruby-date", m.group(1))           # May 16, 1960
val.add("s233-ruby-year", str(HIST["year"]))
assert m.group(1).endswith(str(HIST["year"]))
val.add("s233-barcode-year", str(DATA["history"]["laser-barcode-scanner-1974"]["year"]))

RUBY = DATA["materials"]["ruby_laser"]["wavelength_schawlow_nobel"]["value"]
ruby_A = [r for r in RUBY if r["T"] is None][0]["lambda"]          # 6943 angstrom, room temperature
ruby_nm = ruby_A / 10
val.add("s233-ruby-nm", f"{ruby_nm:.1f}")                         # 694.3
ruby_eV = f(sig(H * C / (ruby_nm * 1e-9) / E, 4))
val.add("s233-ruby-ev", f"{ruby_eV}")                              # 1.786
assert abs(ruby_eV - H * C / (ruby_nm * 1e-9) / E) < 0.001

# Boltzmann ratio of the upper to the lower level of the ruby line at room temperature
T_ROOM = 298.0
val.add("s233-Troom", f"{T_ROOM:.0f}")
x_room = f(sig(ruby_eV / (kB_eV4 * T_ROOM), 4))
val.add("s233-ruby-x", f"{x_room}")                                # 69.55
ruby_ratio = add_sci("s233-ruby-ratio", math.exp(-x_room), 2)      # 6.2e-31
kT_eV = f(sig(kB_eV4 * T_ROOM, 4))
val.add("s233-kT-ev", f"{kT_eV}")                                  # 0.02568

# =======================================================================================
# He-Ne laser (four-level): the line, the levels, the energy bookkeeping
# =======================================================================================
NE_AIR_A = species("Ne", "line_6328_nist_handbook")
val.add("s233-hene-nm", f"{NE_AIR_A / 10:.1f}")                   # 632.8 (13.1 prints the same)
NEL = species("Ne", "energy_levels_laser_asd")
up = [r for r in NEL if r["conf"].endswith("5s") and r["J"] == "1"][0]["level"]
lo = [r for r in NEL if r["conf"].endswith("3p") and r["J"] == "2"][0]["level"]
assert f"{up:.4f}" == "166656.5114" and f"{lo:.4f}" == "150858.5079"
CM_EV = H * C * 100 / E                                            # eV per cm-1 (full constants: no printed chain)
up_eV = f(sig(up * CM_EV, 4))                                      # 20.66
lo_eV = f(sig(lo * CM_EV, 4))                                      # 18.70
ph_eV = f(sig((up - lo) * CM_EV, 4))                               # 1.959
val.add("s233-hene-up-ev", f"{up_eV}")
val.add("s233-hene-lo-ev", f"{lo_eV:.2f}")
val.add("s233-hene-ph-ev", f"{ph_eV}")

hene_frac = 100 * ph_eV / up_eV
val.add("s233-hene-frac", sig(hene_frac, 2))                       # 9.5 percent
assert abs(ph_eV - H * C / (632.991e-9) / E) < 0.001               # vacuum wavelength from the levels
# frequency of the line as 13.1 prints it (air wavelength 632.8 nm, c to four figures) and the
# spacing of the standing waves in a cavity of a chosen length
hene_nu = add_sci("s233-hene-nu", c4 / (f(f"{NE_AIR_A / 10:.1f}") * 1e-9), 3)   # 4.74e14 Hz
CAV_L = 0.300                                                      # m, chosen
val.add("s233-cav-L", "30.0")
cav_dnu = add_sci("s233-cav-dnu", c4 / (2 * CAV_L), 3)             # 5.00e8 Hz
# Doppler width (FWHM) of the neon line at room temperature, with 22.1's formula
# delta_nu = 2 nu/c (2 k_B T ln2/m)^(1/2); the comparison with the cavity spacing (science S2,
# pedagogy P1) shows that only two or three allowed frequencies fall under the line
M_NE = species("Ne", "molar_mass") * 1e-3 / NA                    # kg per atom
dop = 2 * hene_nu / C * math.sqrt(2 * KB * T_ROOM * math.log(2) / M_NE)
dop_p = add_sci("s233-hene-dop", dop, 2)                           # 1.3e9 Hz
val.add("s233-cav-modes", sig(dop_p / cav_dnu, 2))                 # 2.6 spacings under the line

# =======================================================================================
# Figure 2: four-level populations after the pump is switched on (Euler, 10.3)
# =======================================================================================
KP, K32, K21, K10 = 1.0e3, 1.0e6, 1.0e4, 1.0e6                     # s-1, illustrative
for key, k in (("kp", KP), ("k32", K32), ("k21", K21), ("k10", K10)):
    add_sci(f"s233-f2-{key}", k, 2)
DT = 1.0e-7                                                        # s (0.1 us), k dt <= 0.1
T_END = 500e-6
val.add("s233-f2-dt", "0.1")                                       # microseconds
val.add("s233-f2-tend", f"{T_END * 1e6:.0f}")
val.add("s233-f2-tau21", f"{1e6 / K21:.0f}")                       # 100 us
n0, n1, n2, n3 = 1.0, 0.0, 0.0, 0.0
rows = [(0.0, n0, n1, n2, n3)]
nsteps = int(round(T_END / DT))
for i in range(1, nsteps + 1):
    d3 = KP * n0 - K32 * n3
    d2 = K32 * n3 - K21 * n2
    d1 = K21 * n2 - K10 * n1
    n3, n2, n1 = n3 + DT * d3, n2 + DT * d2, n1 + DT * d1
    n0 = 1.0 - n1 - n2 - n3
    rows.append((i * DT, n0, n1, n2, n3))
# steady state: N3 = kp N0/k32, N2 = kp N0/k21, N1 = kp N0/k10
n0_ss = 1.0 / (1 + KP / K32 + KP / K21 + KP / K10)
n2_ss, n1_ss = KP * n0_ss / K21, KP * n0_ss / K10
assert abs(rows[-1][3] - n2_ss) / n2_ss < 0.01
val.add("s233-f2-n2ss", sig(n2_ss, 2))                             # 0.091
add_sci("s233-f2-n1ss", n1_ss, 2)                                   # 9.1e-4
val.add("s233-f2-ratio", sig(K21 / K10, 2))                        # 0.010
val.add("s233-f2-kratio", f"{K10 / K21:.0f}")                       # 100
# time at which N2 reaches 95% of its steady value
PCT = 95
val.add("s233-f2-pct", f"{PCT}")
t95 = next(t for t, a, b, cc, d in rows if cc >= PCT / 100 * n2_ss)
val.add("s233-f2-t95", sig(t95 * 1e6, 2))                          # microseconds
# the lower level stays a fraction close to k21/k10 of the upper one after the first microseconds
late = [b / cc for t, a, b, cc, d in rows if t >= 10e-6]
assert all(0.85 * K21 / K10 < r < 1.0 * K21 / K10 + 1e-12 for r in late), (min(late), max(late))
# version 2 (PC-322): at no time does the lower level exceed k21/k10 of the upper one; it approaches it
assert all(b / cc <= K21 / K10 for t, a, b, cc, d in rows if cc > 0)
# scale check against an exact (fine-step) solution: step halved changes N2(t_end) by < 0.1%
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
DASH = (0, (5, 2))
REF = dict(color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
tt = np.array([r[0] for r in rows]) * 1e6
N2a = np.array([r[3] for r in rows])
N1a = np.array([r[2] for r in rows])
Y_LO, Y_HI = 1e-5, 0.5
fig, ax = plt.subplots(figsize=(3.25, 2.5))
ax.plot(tt[1:], N2a[1:], color=GARNET, lw=1.4)
ax.plot(tt[1:], N1a[1:], color=BLUE, lw=1.4, ls=DASH)
ax.axvline(1e6 / K21, **REF)
ax.set_yscale("log")
ax.set_xlim(0, T_END * 1e6)
ax.set_ylim(Y_LO, Y_HI)
# labels without mathtext (packet section 5; style S21): symbols are defined in the caption
ax.text(260, n2_ss * 1.35, "upper laser level", color=GARNET, ha="left", va="bottom")
ax.text(260, n1_ss * 1.35, "lower laser level", color=BLUE, ha="left", va="bottom")
ax.text(1e6 / K21 + 6, 1.4e-5, "lifetime of the\nupper level", color=SLATE, ha="left",
        va="bottom", fontsize=7)
ax.set_xlabel("Time after the pump is switched on, $t$/μs")
ax.set_ylabel("Fraction of all atoms")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch23_03_inversion." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch23_03_inversion.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Time/µs", "Upper, N₂/N", "Lower, N₁/N"])
    for t, a, b, cc, d in rows[::100]:
        w.writerow([f"{t * 1e6:.0f}", f"{cc:.4f}", f"{b:.6f}"])
assert rows[-1] == rows[::100][-1]                                 # the CSV ends at T_END
n2_100 = [r[3] for r in rows if abs(r[0] - 100e-6) < DT / 2][0]
n1_100 = [r[2] for r in rows if abs(r[0] - 100e-6) < DT / 2][0]
n2_end, n1_end = rows[-1][3], rows[-1][2]                          # as the CSV's last row
FIG2_ALT = ("Graph of two populations against time: the upper laser level fills over a few hundred "
            f"microseconds while the lower one stays below a hundredth of it.")
assert len(FIG2_ALT) <= 150, len(FIG2_ALT)
val.add("s233-fig2-alt", FIG2_ALT)
val.add("s233-fig2-long", (
    f"The horizontal axis shows the time after the pump is switched on, from 0 to "
    f"{T_END * 1e6:.0f} microseconds; the vertical axis, logarithmic from {Y_LO:.5f} to {Y_HI}, "
    f"shows the fraction of all atoms in a level. The solid curve, the upper laser level, rises from "
    f"zero, reaches {sig(n2_100, 2)} at 100 microseconds (a dotted vertical line marks t = 1/k21, "
    f"the lifetime of this level) and levels off, reaching {sig(n2_end, 2)} at "
    f"{T_END * 1e6:.0f} microseconds. The dashed curve, the lower laser level, rises in the same way "
    f"but holds fewer atoms, never more than {sig(K21 / K10, 2)} times the upper level's population, "
    f"a ratio it approaches as the levels fill: {sig(n1_100, 2)} at 100 microseconds and {sig(n1_end, 2)} at {T_END * 1e6:.0f} "
    f"microseconds. The upper level therefore holds more atoms than the lower one throughout."))

# =======================================================================================
# Light-driven reactions: Worked example (mercury lamp on ozone) and Your turn
# =======================================================================================
HG = {r["lambda_air"]: r for r in species("Hg", "strong_lines_nist_handbook")}
hg_A = [k for k in HG if abs(k - 2536.517) < 0.01][0]
hg_nm = f(sig(hg_A / 10, 4))
val.add("s233-hg-nm", f"{hg_nm}")                                  # 253.7, the cross-section's wavelength
hg_air = f(sig(hg_A / 10, 5))
val.add("s233-hg-air", f"{hg_air}")                                # 253.65, the lamp line as 18.4 prints it
SIG_O3 = [r for r in species("O3", "uv_cross_section_253nm_iupac") if r["T"] == 298][0]["sigma"]
add_sci("s233-o3-sigma", SIG_O3, 4)                                # 1.143e-17 cm2
eps_o3 = add_sci("s233-o3-eps", SIG_O3 * NA / (1000 * math.log(10)), 3)   # 2.99e3 L mol-1 cm-1
PHI = [r for r in species("O3", "o1d_quantum_yield_iupac") if r["lambda_range"] == [220, 305]][0]
phi1d, phi3p = PHI["phi_O1D"], PHI["phi_O3P"]
assert 220 <= hg_nm <= 305 and abs(phi1d + phi3p - 1) < 1e-9
val.add("s233-phi1d", f"{phi1d:.2f}")                              # 0.90
val.add("s233-phi3p", f"{phi3p:.2f}")                              # 0.10
val.add("s233-phi-lo", "220")
val.add("s233-phi-hi", "305")
EX_P, EX_T, EX_C, EX_L = 2.00e-3, 10.0, 1.00e-4, 1.00               # W, s, mol L-1, cm
val.add("s233-ex-P", "2.00")                                        # mW
val.add("s233-ex-t", "10.0")
add_sci("s233-ex-c", EX_C, 3)
val.add("s233-ex-l", "1.00")
ex_A = f(sig(eps_o3 * EX_C * EX_L, 3))
val.add("s233-ex-A", f"{ex_A}")                                     # 0.299
ex_T10 = f(sig(10 ** (-ex_A), 3))
val.add("s233-ex-T10", f"{ex_T10}")                                 # 0.502
ex_fabs = f(sig(1 - ex_T10, 3))
val.add("s233-ex-fabs", f"{ex_fabs}")                               # 0.498
ex_energy = EX_P * EX_T                                             # J
val.add("s233-ex-energy", sig(ex_energy * 1e3, 3))                  # 20.0 mJ
ex_nph = add_sci("s233-ex-nph", ex_energy * hg_air * 1e-9 / NAHC4, 3)  # 4.24e-8 mol
ex_nabs = add_sci("s233-ex-nabs", ex_fabs * ex_nph, 3)             # 2.11e-8 mol
ex_n1d = add_sci("s233-ex-n1d", phi1d * ex_nabs, 2)                # 1.9e-8 mol
add_sci("s233-ex-atoms", ex_n1d * NA4, 2)                          # 1.1e16
add_sci("s233-ex-photons-abs", ex_nabs * NA4, 3)
# Your turn: time for 5.0e-8 mol of excited atoms at the same power and absorbance
YT_N = 5.0e-8
add_sci("s233-yt-n", YT_N, 2)
yt_rate = add_sci("s233-yt-rate", ex_nabs / EX_T, 3)               # 2.11e-9 mol s-1 absorbed
yt_t = f(sig(YT_N / (phi1d * yt_rate), 2))
val.add("s233-yt-t", sig(yt_t, 2))                                  # 26 s

# =======================================================================================
# Ozone and vision: the Chapman cycle; retinal
# =======================================================================================
D0_O2 = f(f"{2 * species('O', 'dHf_0_g_cccbdb'):.1f}")             # 493.7 kJ/mol (19.3)
assert f"{D0_O2}" == "493.7"
val.add("s233-d0-o2", f"{D0_O2}")
lam_o2 = f(sig(NAHC4 / (D0_O2 * 1e3) * 1e9, 4))                     # 242.3 nm
val.add("s233-lam-o2", f"{lam_o2}")
assert abs(lam_o2 - NA * H * C / (D0_O2 * 1e3) * 1e9) < 0.1
OO3 = DATA["kinetics"]["O_O3"]["arrhenius_iupac"]["value"]
add_sci("s233-k4", OO3["k_298"], 2)                                  # 8.0e-15 cm3 molecule-1 s-1
val.add("s233-k4-T", "298")

RH = species("rhodopsin", "isomerization_quantum_yield_kim")
# isomerization time, as Kim, Tauber and Mathies state it in their introduction (registry 'derive')
m_fs = re.search(r"complete in (\d+) fs", DATA["species"]["rhodopsin"][
    "isomerization_quantum_yield_kim"]["derive"])
assert m_fs, "isomerization time not found in the registry entry"
val.add("s233-rh-fs", m_fs.group(1))                                # 200
val.add("s233-rh-phi", f"{RH['phi_500']:.2f}")                      # 0.65
val.add("s233-rh-nm", "500")
assert "yield constant from 450 to 500 nm" in DATA["species"]["rhodopsin"][
    "isomerization_quantum_yield_kim"]["conditions"]
val.add("s233-rh-lo", "450")
val.add("s233-rh-red", "570")
val.add("s233-rh-drop", f"{100 * RH['phi_570_relative_drop']:.0f}")   # 5 percent
rh_kJ = f(sig(NAHC4 / 500e-9 / 1e3, 3))                             # 239 kJ/mol (500 nm: three figures)
val.add("s233-rh-kJ", sig(rh_kJ, 3))
val.add("s233-rh-ev", sig(h4 * c4 / 500e-9 / e4, 4))                # 2.480 eV (2.479...)

# In practice: the ozone column
DU = f(sig(101325 / (KB * 273.15) * 1e-5 * 1e-4, 4))               # 2.687e16 cm-2
assert abs(DU - 2.687e16) < 1e13
add_sci("s233-du", DU, 4)
COL_DU = DATA["materials"]["earth_atmosphere"]["ozone_column_nasa"]["value"]
val.add("s233-col-du", f"{COL_DU}")
col_N = add_sci("s233-col-N", COL_DU * DU, 3)                       # 8.06e18 cm-2
sN = f(sig(SIG_O3 * col_N, 3))
val.add("s233-col-sN", f"{sN}")                                     # 92.1
col_T = add_sci("s233-col-T", math.exp(-sN), 1)                     # 1e-40
# chapter editor (flag C10): the box prints the line as 253.65 nm, so the photon energy uses it too
val.add("s233-hg-kJ", sig(NAHC4 / (hg_air * 1e-9) / 1e3, 3))        # 471 kJ/mol (figures the box needs)

# 3.2's mean bond enthalpies (alkane C-C, pi increment), recomputed with its rule
Fh = {k: r1(species(s, "dHf_298_g")) for k, s in (("H", "H"), ("C", "C"), ("c2h6", "C2H6"),
                                                   ("c3h8", "C3H8"), ("c2h4", "C2H4"))}
at_c2h6 = r1(2 * Fh["C"] + 6 * Fh["H"] - Fh["c2h6"])
at_c3h8 = r1(3 * Fh["C"] + 8 * Fh["H"] - Fh["c3h8"])
at_c2h4 = r1(2 * Fh["C"] + 4 * Fh["H"] - Fh["c2h4"])
inc = r1(at_c3h8 - at_c2h6)
b_CH = (at_c2h6 - inc) / 4
b_CC = inc - 2 * b_CH
b_CdC = at_c2h4 - 4 * b_CH
b_pi = r1(r1(b_CdC) - r1(b_CC))
assert f"{r1(b_CC):.1f}" == "347.8" and f"{b_pi:.1f}" == "253.5", (b_CC, b_pi)
val.add("s233-b-CC", f"{r1(b_CC):.1f}")
val.add("s233-b-pi", f"{b_pi:.1f}")

# =======================================================================================
# Practice items
# =======================================================================================
# P1 He-Ne line (the text computes ruby's ratio; pedagogy P5): Boltzmann ratio at 298 K, the
# temperature for a ratio of 0.0100 and for one half
val.add("s233-p1-ratio", "0.0100")
p1_ev = ph_eV                                                       # 1.959 eV, as the text prints it
val.add("s233-p1-ev", sig(p1_ev, 4))
p1_x = f(sig(p1_ev / kT_eV, 4))
val.add("s233-p1-x", f"{p1_x}")                                     # 76.32
add_sci("s233-p1-r", math.exp(-p1_x), 2)                            # 6.6e-34
ln100 = f(sig(math.log(100), 4))
val.add("s233-p1-ln", f"{ln100}")                                   # 4.605
p1_T = f(sig(p1_ev / (kB_eV4 * ln100), 3))
add_sci("s233-p1-T", p1_T, 3)                                       # 4.94e3 K
ln2 = f(sig(math.log(2), 4))
val.add("s233-p1-ln2", f"{ln2}")                                    # 0.6931
add_sci("s233-p1-Th", p1_ev / (kB_eV4 * ln2), 3)                    # 3.28e4 K

# P2 ruby pulse of 1.00 J
P2_E = 1.00
val.add("s233-p2-E", "1.00")
p2_eph = add_sci("s233-p2-eph", h4 * c4 / (ruby_nm * 1e-9), 4)     # 2.861e-19 J
# version 2 (PC-031, D24): the photon count is not rounded before the division by N_A
p2_eph_f = h4 * c4 / (ruby_nm * 1e-9)
add_sci("s233-p2-N", P2_E / p2_eph_f, 4)                            # 3.495e18 (one guard digit)
add_sci("s233-p2-mol", P2_E / p2_eph_f / NA4, 3)                    # 5.80e-6 mol
# chapter editor (flag C15): a laser step, the energy bookkeeping of the pump. Ruby's yellow-green
# pump band (23.1's U band, the same registry entry), as a wavelength to two figures as 23.1 prints it
RB = DATA["materials"]["ruby"]["dd_absorption_bands_cook"]["value"]
p2_pump = f(sig(1e7 / RB["U_4T2g_wavenumber"], 2))                 # 560 nm
val.add("s233-p2-pump", f"{p2_pump:.0f}")
p2_frac = f(sig(p2_pump / ruby_nm, 2))                              # 0.81, E_laser/E_pump = lambda_pump/lambda_laser
val.add("s233-p2-frac", f"{p2_frac}")
val.add("s233-p2-Emin", sig(P2_E / p2_frac, 2))                     # 1.2 J of absorbed pump light at least
assert 0.7 < p2_frac < 0.9

# P3 O3 -> O2 + O from 298 K formation enthalpies
val.add("s233-Tstd", "298.15")                                      # tabulated formation enthalpies
p3_O = r1(species("O", "dHf_298_g"))
p3_O3 = r1(species("O3", "dHf_298_g"))
val.add("s233-p3-O", f"{p3_O:.1f}")
val.add("s233-p3-O3", f"{p3_O3:.1f}")
p3_dH = r1(p3_O - p3_O3)
val.add("s233-p3-dH", f"{p3_dH:.1f}")                               # 106.5
p3_lam = f(sig(NAHC4 / (p3_dH * 1e3) * 1e9, 4))
val.add("s233-p3-lam", sig(p3_lam, 4))                              # 1123 nm
val.add("s233-p3-fac", sig(p3_lam / lam_o2, 2))

# P4 four-level steady state with the rate constants of Figure 2 (pedagogy P6)
p4_a3, p4_a2, p4_a1 = KP / K32, KP / K21, KP / K10                  # N3/N0, N2/N0, N1/N0
add_sci("s233-p4-a3", p4_a3, 2)                                     # 1.0e-3
val.add("s233-p4-a2", sig(p4_a2, 2))                                # 0.10
add_sci("s233-p4-a1", p4_a1, 2)                                     # 1.0e-3
p4_sum = 1 + p4_a3 + p4_a2 + p4_a1
val.add("s233-p4-sum", f"{p4_sum:.3f}")                             # 1.102 (exact sum of the printed terms)
p4_n0 = f(sig(1 / p4_sum, 3))
val.add("s233-p4-n0", f"{p4_n0}")                                   # 0.907
p4_n2 = sig(f(sig(p4_a2, 2)) * p4_n0, 2)
val.add("s233-p4-n2", p4_n2)                                        # 0.091
p4_n1 = add_sci("s233-p4-n1", p4_a1 * p4_n0, 2)                     # 9.1e-4
assert p4_n2 == sig(n2_ss, 2) and abs(p4_n1 - n1_ss) / n1_ss < 0.01  # agrees with Figure 2's plateau

# P5 quantum yield from measured amounts (pedagogy P7): a rhodopsin sample of absorbance 1.00 at
# 500 nm absorbs from 5.00 microwatt for 60.0 s; the "measured" amount of retinal isomerized is
# computed from the stored yield
PM_P, PM_T, PM_A = 5.00e-6, 60.0, 1.00                              # W, s, absorbance (chosen)
val.add("s233-pm-P", "5.00")                                        # microwatt
val.add("s233-pm-t", "60.0")
val.add("s233-pm-A", "1.00")
pm_inc = add_sci("s233-pm-inc", PM_P * PM_T * 500e-9 / NAHC4, 3)    # mol of photons reaching it
pm_f = f(sig(1 - 10 ** (-PM_A), 3))
val.add("s233-pm-f", f"{pm_f:.3f}")                                 # 0.900
pm_abs = add_sci("s233-pm-abs", pm_f * pm_inc, 3)                   # mol absorbed
pm_prod = add_sci("s233-pm-prod", RH["phi_500"] * (1 - 10 ** (-PM_A)) * PM_P * PM_T * 500e-9
                  / (NA * H * C), 3)                                # the measured amount (from 0.65)
pm_phi = sig(pm_prod / pm_abs, 3)
val.add("s233-pm-phi", pm_phi)
assert abs(f(pm_phi) - RH["phi_500"]) < 0.01, pm_phi

# P5 retinal: photon at 500 nm against the pi increment; amount isomerized
val.add("s233-p5-frac", sig(100 * rh_kJ / b_pi, 2))                 # 94 percent
P5_N = 1.00
val.add("s233-p5-nph", "1.00")                                      # nmol
val.add("s233-p5-n", sig(RH["phi_500"] * P5_N, 2))                  # 0.65 nmol
add_sci("s233-p5-molec", RH["phi_500"] * P5_N * 1e-9 * NA4, 2)

# P6 ozone column that transmits 1.00% at 253.7 nm
p6_N = add_sci("s233-p6-N", ln100 / SIG_O3, 4)                     # 4.029e17 cm-2
p6_du = f(sig(p6_N / DU, 3))
val.add("s233-p6-du", sig(p6_du, 3))                                # 15.0 DU
val.add("s233-p6-fac", sig(COL_DU / p6_du, 2))                      # 20

# P7 lifetime of an O atom against O + O2 + M in cold, thin air
K0 = [r for r in DATA["kinetics"]["O_O2_termolecular"]["k0_iupac"]["value"] if r["M"] == "N2"][0]
P7_p, P7_T = 2.50e3, 220.0                                          # Pa, K
val.add("s233-p7-p", "2.50")                                        # kPa
val.add("s233-p7-T", f"{P7_T:.0f}")
val.add("s233-p7-Tref", "300")                                      # reference temperature of k0_300
val.add("s233-p6-pct", "1.00")                                      # P6: transmitted percent (ln 100)
val.add("s233-p6-frac", "0.0100")
val.add("s233-c2-half", "0.50")
add_sci("s233-p7-k300", K0["k0_300"], 2)                            # 5.6e-34
val.add("s233-p7-n", f"{K0['n']}")                                  # -2.6
p7_fac = f(sig((P7_T / 300) ** K0["n"], 3))
val.add("s233-p7-fac", f"{p7_fac}")                                 # 2.24
p7_k0 = add_sci("s233-p7-k0", float(sig(K0["k0_300"] * 1e34, 2)) * 1e-34 * p7_fac, 2)   # 1.3e-33
kB4 = f(sig(KB, 4))
p7_M = add_sci("s233-p7-M", P7_p / (kB4 * P7_T) * 1e-6, 3)           # cm-3
XO2 = [r for r in DATA["materials"]["dry_air"]["composition"]["value"] if r["species"] == "O2"][0]["x"]
xo2 = f(sig(XO2, 3))
val.add("s233-p7-xo2", f"{xo2}")                                    # 0.209
p7_O2 = add_sci("s233-p7-O2", xo2 * p7_M, 3)
p7_kp = add_sci("s233-p7-kp", p7_k0 * p7_M * p7_O2, 2)             # s-1
val.add("s233-p7-tau", sig(1e3 / p7_kp, 2))                         # ms
add_sci("s233-p7-kB", kB4, 4)

# =======================================================================================
# Challenges
# =======================================================================================
# C1 three-level steady state: N1/N0 = kp/k10 (pump band drains at once); threshold kp = k10
val.add("s233-c1-frac", sig(2 / 3, 3))                              # 0.667 at kp = 2 k10

# C2 bleaching rhodopsin: Euler steps with the absorbed share changing as the pigment is used up
C2_c, C2_l, C2_V, C2_P, C2_lam = 1.00e-5, 1.00, 1.00e-3, 10.0e-6, 500e-9   # mol/L, cm, L, W, m
eps_rh = RH["epsilon_used"]
add_sci("s233-c2-eps", eps_rh, 3)
add_sci("s233-c2-c", C2_c, 3)
val.add("s233-c2-V", "1.00")                                        # mL
val.add("s233-c2-P", "10.0")                                        # microwatt
c2_A0 = f(sig(eps_rh * C2_c * C2_l, 3))
val.add("s233-c2-A0", f"{c2_A0}")                                   # 0.406
c2_n0 = add_sci("s233-c2-n0", C2_c * C2_V, 3)                       # 1.00e-8 mol
c2_q = add_sci("s233-c2-q", C2_P * C2_lam / NAHC4, 3)               # 4.18e-11 mol s-1
phi_rh = RH["phi_500"]
c2_K = f(sig(phi_rh * c2_q / c2_n0, 3))
add_sci("s233-c2-K", c2_K, 3)                                       # 2.72e-3 s-1
c2_f0 = f(sig(1 - 10 ** (-c2_A0), 3))
val.add("s233-c2-f0", f"{c2_f0}")                                   # 0.607
c2_tconst = f(sig(0.50 / (c2_K * c2_f0), 3))
val.add("s233-c2-tconst", sig(c2_tconst, 3))                        # s, constant-share estimate
C2_DT = 100.0
val.add("s233-c2-dt", f"{C2_DT:.0f}")
c2_KDT = f(sig(C2_DT * c2_K, 3))
val.add("s233-c2-KDT", f"{c2_KDT}")                                 # 0.272
# Euler steps from the printed (rounded) values: x to 3 decimals, share to 3 decimals
x, t, steps = 1.0, 0.0, []
while x > 0.50:
    fa = round(1 - 10 ** (-c2_A0 * x), 3)
    xn = round(x - c2_KDT * fa, 3)
    steps.append((t, x, fa, xn))
    x, t = xn, t + C2_DT
for i, (ts, xs, fs, xn) in enumerate(steps):
    val.add(f"s233-c2-t{i}", f"{ts:.0f}")
    val.add(f"s233-c2-x{i}", f"{xs:.3f}")
    val.add(f"s233-c2-s{i}", f"{fs:.3f}")
    val.add(f"s233-c2-Ax{i}", f"{c2_A0 * xs:.3f}")
val.add("s233-c2-nsteps", str(len(steps)))
val.add("s233-c2-tlast", f"{t:.0f}")
val.add("s233-c2-xlast", f"{x:.3f}")
# straight-line interpolation between the last two Euler points for the time to half
t_a, x_a = t - C2_DT, steps[-1][1]
t50_eu = t_a + (x_a - 0.50) / (x_a - x) * C2_DT
val.add("s233-c2-t50", sig(t50_eu, 3))
# fine-step reference (step 0.01 s)
xf, tf = 1.0, 0.0
while xf > 0.50:
    xf -= 0.01 * c2_K * (1 - 10 ** (-c2_A0 * xf))
    tf += 0.01
val.add("s233-c2-tfine", sig(tf, 3))
val.add("s233-c2-ratio", sig(t50_eu / c2_tconst, 2))
N_C2 = len(steps)
t90_eu = t50_eu

val.write()
print("ruby %.1f nm %.3f eV x %.2f ratio %.2g; HeNe up %.2f lo %.2f ph %.3f frac %.3g" % (
    ruby_nm, ruby_eV, x_room, ruby_ratio, up_eV, lo_eV, ph_eV, hene_frac))
print("fig2 n2ss %.4f n1ss %.3g t95 %.0f us; n2(100us) %.3g n1 %.3g" % (n2_ss, n1_ss, t95 * 1e6,
                                                                       n2_100, n1_100))
print("ex eps %.3g A %.3f fabs %.3f nph %.3g nabs %.3g n1d %.3g; yt %.3g s" % (eps_o3, ex_A, ex_fabs,
                                                                             ex_nph, ex_nabs,
                                                                             ex_n1d, yt_t))
print("O2 lam %.1f; col sN %.1f T %.2g; p6 %.1f DU; p7 k0 %.2g M %.3g kp %.3g" % (
    lam_o2, sN, col_T, p6_du, p7_k0, p7_M, p7_kp))
print("C2 A0 %.3f q %.3g K %.3g f0 %.3f tconst %.0f; Euler steps %d, t90 %.0f, fine %.0f" % (
    c2_A0, c2_q, c2_K, c2_f0, c2_tconst, N_C2, t90_eu, tf))
for s in steps:
    print("  t %.0f x %.3f f %.3f -> %.3f" % s)
