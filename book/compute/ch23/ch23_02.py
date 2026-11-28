"""Section 23.2 Fluorescence and phosphorescence: every number, the figures and data.

Writes compute/out/ch23_02.tex (values for the text, the boxes, the practice items, challenges
and solutions, alt text and long descriptions) and figures/ch23_02_sv.{pdf,svg,csv} and
figures/ch23_02_fret.{pdf,svg,csv}. Figure 1 (the Jablonski diagram) is TikZ,
figures/src/ch23_02_jablonski.tex; its alt text and long description are written here.

Registry values used (registry/data.json):
  species.GFP_S65T.fluorescence_swaminathan: lambda_ex 492 nm, lambda_em 509 nm, tau 2.9 ns
    (purified GFP-S65T in water; Swaminathan et al. 1997, abstract).
  species.GFP_S65T.quantum_yield_fpbase: 0.64 (FPbase; primary Heim et al. 1995, not read).
    Added by this writer (writer note). Lifetime and yield come from different sources: the text
    says so where it combines them (Worked example, P2).
  species.C14H10 (anthracene in cyclohexane): fluorescence_cyclohexane_photochemcad (yield 0.36,
    emission peaks), uv_absorption_cyclohexane_photochemcad (absorption peaks),
    fluorescence_lifetime_boens (5.3 ns, 20 degC, deoxygenated). Yield and lifetime come from
    different sources and conditions (registry note): said in the Your turn.
  species.C20H12O5.absorption_fluorescence_basic_ethanol_photochemcad (fluorescein, P1).
  species.NATA.stern_volmer_acrylamide_chattopadhyay: K_SV and tau_0 of NATA in water and of native
    spectrin. No Stern-Volmer data points are stored, so Figure 2 is computed from K_SV (caption).
  species.H2O.viscosity_298K_1bar (diffusion-controlled rate constant, Eq. 12.12, recomputed).
  materials.fret_dna_benchmark.forster_radii_hellenkamp (R_0 in angstrom, printed in nm, flag N5)
    and .benchmark_results_hellenkamp (added by this writer: 20 labs, s.d. of E 0.02-0.05, the
    low-efficiency peak about 0.25 uncorrected and about 0.15 corrected, R_0 uncertainty 7%).
  constants h, c, e, N_A, k_B.

Registry check (work/ch23/flags_registry.json), as it touches this section:
  N5 (angstrom is not SI): R_0 is converted to nm here. N1-N4, N6-N8 concern other sections.
  Registry notes: emission maxima read from data files carry +/-1 nm, so they are quoted to the
  nearest nm (anthracene 396.5 nm -> 397 nm, half up); the anthracene spacings are therefore
  printed to two figures only.

Stated choices (illustrative, printed as such): 10 ns after the flash in the Worked example; the
halved k_F in the Worked example's last step; quencher range 0-0.20 mol/L in Figure 2; 0.100 mol/L
acrylamide in P3; the measured efficiency 0.25 in P6; distances 5.0 and 6.0 nm in P7; the
lifetimes and ratios in C2 and C3 (hypothetical measurements).

Rounding: every printed result is computed from the values as printed (sig() of
compute/registry.py), so that a reader who repeats a step gets the printed digits.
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
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

H, C, E, NA = const("h"), const("c"), const("e"), const("N_A")
R = gas_constant()
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLDB = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch23_02")
P = "s232-"


def add(key, text):
    return val.add(P + key, text)


def f(s):
    return float(s)


def sci(x, n=2):
    e = math.floor(math.log10(abs(x)))
    ms = sig(x / 10 ** e, n)
    if abs(float(ms)) >= 10:
        e += 1
        ms = sig(x / 10 ** e, n)
    return ms, str(e)


def add_sci(key, x, n=2):
    ms, es = sci(x, n)
    add(key + "-m", ms)
    add(key + "-e", es)
    return float(ms) * 10 ** int(es)


def comma(s):
    """Thousands commas for prose (numbers of 10,000 or more); never inside \\SI."""
    v = f(s)
    if abs(v) >= 10000 and float(int(v)) == v:
        return f"{int(v):,}"
    return s


def ev_of_nm(lam):          # photon energy in eV for a wavelength in nm
    return H * C / (lam * 1e-9) / E


EV_CM = H * C * 100 / E     # eV per cm-1 (hc/e in eV cm)
EV_KJ = E * NA / 1000       # kJ mol-1 per eV per molecule (e N_A)

# =======================================================================================
# 1. GFP-S65T: the entry, the Stokes shift, the Worked example
# =======================================================================================
gfp = species("GFP_S65T", "fluorescence_swaminathan")
L_ABS, L_EM, TAU_G = gfp["lambda_ex"], gfp["lambda_em"], gfp["tau"]
PHI_G = species("GFP_S65T", "quantum_yield_fpbase")
add("gfp-labs", f"{L_ABS}")
add("gfp-lem", f"{L_EM}")
add("gfp-tau", f"{TAU_G}")
add("gfp-phi", f"{PHI_G}")

# photon energies (four figures; lambda to the nm)
e_abs = sig(ev_of_nm(L_ABS), 4)
e_em = sig(ev_of_nm(L_EM), 4)
add("gfp-eabs", e_abs)
add("gfp-eem", e_em)
add("hc-evnm", sig(H * C / E * 1e9, 5))      # 1239.8 eV nm, for the conversion
# wavenumbers, four figures (492 nm +/- 0.5 nm is +/- 10 cm-1)
nu_abs = sig(1e7 / L_ABS, 4)
nu_em = sig(1e7 / L_EM, 4)
add("gfp-nuabs", comma(nu_abs))
add("gfp-nuem", comma(nu_em))
stokes = f(nu_abs) - f(nu_em)                # from printed values
add("gfp-stokes", f"{stokes:.0f}")
de = f(e_abs) - f(e_em)                      # 0.084 eV, from printed values
add("gfp-de", f"{de:.3f}")
add("hc-evcm", sig(EV_CM * 1e4, 5))         # 1.2398 (x 10^-4 eV per cm-1), as 19.3 prints it (flag C12)
assert f"{stokes * f(sig(EV_CM * 1e4, 5)) * 1e-4:.3f}" == f"{de:.3f}"
# e N_A at five figures, as Chapters 0 and 13-20 print it (editor, numbers flag N5)
add("evkj", sig(EV_KJ, 5))                   # 96.485 kJ mol-1 per eV
de_kj = sig(de * f(sig(EV_KJ, 5)), 2)
add("gfp-dekj", de_kj)
add("rt298", sig(R * 298.15 / 1000, 3))      # 2.48 kJ mol-1
add("rt-T", "298")                           # K, room temperature as printed with RT
add("gfp-dert", sig(f(de_kj) / f(sig(R * 298.15 / 1000, 3)), 2))
add("gfp-lshift", f"{L_EM - L_ABS}")
# quinine sulfate in 0.5 M H2SO4: a large Stokes shift for comparison (emission to the nearest nm)
qs = species("quinine_sulfate", "absorption_fluorescence_h2so4_photochemcad")
q_abs, q_em = f"{qs['lambda_abs_max']}", sig(qs["lambda_em_max"], 3)          # 347.5, 451
add("qs-labs", q_abs)
add("qs-lem", q_em)
q_shift = 1e7 / f(q_abs) - 1e7 / f(q_em)
add("qs-stokes", sig(q_shift, 2))                                            # 6600 cm-1
add("qs-ratio", sig(f(sig(q_shift, 2)) / stokes, 2))                       # 9.7

# Worked example: k_F = Phi/tau, nonradiative sum = (1 - Phi)/tau, fraction left after 10 ns
tau_s = TAU_G * 1e-9
kF = add_sci("ex-kf", PHI_G / tau_s, 2)                      # 2.2e8
one_m_phi = sig(1 - PHI_G, 2)                                 # 0.36
add("ex-1mphi", one_m_phi)
knr = add_sci("ex-knr", f(one_m_phi) / tau_s, 2)             # 1.2e8
ksum = add_sci("ex-ksum", 1 / tau_s, 2)                       # 3.4e8
assert abs((kF + knr) - ksum) / ksum < 0.02
add("ex-trad", sig(TAU_G / PHI_G, 2))                         # 4.5 ns
T_EX = 10                                                      # ns, stated choice
add("ex-t", f"{T_EX}")
x_ex = sig(T_EX / TAU_G, 3)                                    # 3.45 (three figures, so that
add("ex-x", x_ex)                                              # e^-x gives the right 2 figures)
add("ex-frac", sig(math.exp(-f(x_ex)), 2))                   # 0.032
add("ex-pct", sig(100 * math.exp(-f(x_ex)), 2))              # 3.2
assert sig(math.exp(-f(x_ex)), 2) == sig(math.exp(-T_EX / TAU_G), 2)
# the student's question: k_F halved, nonradiative unchanged -> longer and dimmer
kF_half = f(sci(kF / 2, 2)[0]) * 10 ** int(sci(kF / 2, 2)[1])
add_sci("ex-kfh", kF_half, 2)                                  # 1.1e8
ksum_h = kF_half + knr
add_sci("ex-ksumh", ksum_h, 2)                                 # 2.3e8
ksum_hp = f(sci(ksum_h, 2)[0]) * 10 ** int(sci(ksum_h, 2)[1])
add("ex-tauh", sig(1e9 / ksum_hp, 2))                         # 4.3 ns
add("ex-phih", sig(kF_half / ksum_hp, 2))                     # 0.48

# Your turn: anthracene in cyclohexane (yield PhotochemCAD/Berlman; lifetime Boens, 20 degC)
an_fl = species("C14H10", "fluorescence_cyclohexane_photochemcad")
an_abs = species("C14H10", "uv_absorption_cyclohexane_photochemcad")
an_tau = [r for r in species("C14H10", "fluorescence_lifetime_boens") if r["solvent"] == "cyclohexane"][0]
PHI_A, TAU_A = an_fl["quantum_yield"], an_tau["tau"]
add("an-phi", f"{PHI_A}")
add("an-tau", f"{TAU_A}")
add("an-tc", "20")                                            # degC, Boens conditions
add("an-tk", f"{20 + 273.15:.0f}")                            # 293 K (style flag ST16)
add_sci("yt-kf", PHI_A / (TAU_A * 1e-9), 2)                   # 6.8e7
add("yt-1mphi", sig(1 - PHI_A, 2))
add_sci("yt-knr", f(sig(1 - PHI_A, 2)) / (TAU_A * 1e-9), 2)   # 1.2e8

# Mirror image: anthracene 0-0 bands and the first spacing on each side (+/-1 nm reading).
# Chapter editor (flag C7): all four peaks to the nearest nm, the reading precision the text states
# (the second emission peak, stored as 396.5 nm, prints as 397); each spacing is computed from the
# printed wavelengths and printed to three figures.
abs_pk = sorted(p["lambda"] for p in an_abs["vibronic_peaks"])[::-1]   # 376.25, 356.25, ...
em_pk = sorted(p["lambda"] for p in an_fl["vibronic_peaks"])          # 375.0, 396.5, ...
a0, a1 = sig(abs_pk[0], 3), sig(abs_pk[1], 3)                          # 376, 356
e0, e1 = sig(em_pk[0], 3), sig(em_pk[1], 3)                            # 375, 397
for k_, v_ in (("an-a0", a0), ("an-a1", a1), ("an-e0", e0), ("an-e1", e1)):
    add(k_, v_)
sp_abs = 1e7 / f(a1) - 1e7 / f(a0)
sp_em = 1e7 / f(e0) - 1e7 / f(e1)
# reading precision of the emission peaks, from the registry conditions ("good to about +/- 1 nm")
an_cond = DATA["species"]["C14H10"]["fluorescence_cyclohexane_photochemcad"]["conditions"]
add("an-read", re.search(r"\+/- (\d+) nm", an_cond).group(1))         # 1
add("an-spa", sig(sp_abs, 3))                                          # 1490
add("an-spe", sig(sp_em, 3))                                           # 1450
assert abs(sp_abs - sp_em) < 100, (sp_abs, sp_em)   # alike within the +/-1 nm reading (about 70 cm-1)

# =======================================================================================
# 2. Quenching: acrylamide and NATA (water), native spectrin; the encounter limit
# =======================================================================================
sv = {r["system"]: r for r in species("NATA", "stern_volmer_acrylamide_chattopadhyay")}
nata, spec = sv["NATA in water"], sv["spectrin, native (tryptophans)"]
KSV_N = sig(nata["K_SV"], 3)                       # 17.5 L mol-1 (+/- 0.3)
TAU0_N = f"{nata['tau_0']:.2f}"                    # 3.00 ns
add("sv-ksv", KSV_N)
add("sv-ksvse", f"{nata['K_SV_se']:.1f}")
add("sv-tau0", TAU0_N)
# two figures: the slope carries +/-0.3 L mol-1 (editor, numbers flag N11)
kq = add_sci("sv-kq", f(KSV_N) / (f(TAU0_N) * 1e-9), 2)       # 5.8e9 L mol-1 s-1
assert abs(kq - nata["k_q"]) / nata["k_q"] < 0.01
qhalf = 1 / f(KSV_N)
add("sv-qhalf", sig(qhalf * 1000, 3))              # 57.1 mmol L-1
# diffusion-controlled rate constant in water at 298.15 K, Eq. 12.12 (recomputed)
ETA25 = species("H2O", "viscosity_298K_1bar") * 1e-6          # Pa s
T25 = 298.15
add("kd-T", f"{T25}")
add("kd-tc", f"{T25 - 273.15:.0f}")                # 25 degC (version 2, D24)
assert dict(val.items)[P + "kd-tc"] == "25" 
# The text cites Section 12.2's printed value (editor, pedagogy flag P1); recomputed here as a
# check that it agrees with 12.2's s122-kd25 (7.43e9).
rt_p = sig(R * T25, 4)                              # 2479 J mol-1
eta_p = sig(ETA25 * 1e4, 3)                         # 8.90 (x 10^-4 Pa s)
kd = add_sci("kd", 8 * f(rt_p) / (3 * f(eta_p) * 1e-4) * 1e3, 3)   # 7.43e9 L mol-1 s-1
add("sv-ratio", sig(kq / kd, 2))                    # 0.78

# encounters of one excited NATA molecule with acrylamide during tau_0 at the half-quenching [Q]
add("sv-enc", sig(kd * f(sig(qhalf * 1000, 3)) * 1e-3 * f(TAU0_N) * 1e-9, 2))   # 1.3

# Figure 2 lines
KSV_S = spec["K_SV"]                                # 4.4 L mol-1
TAU0_S = spec["tau_0"]                              # 3.42 ns
Q_MAX = 0.20                                        # mol L-1, stated range
add("f2-qmax", f"{Q_MAX:.2f}")
add("f2-ksvs", f"{KSV_S}")
r_n_end = 1 + nata["K_SV"] * Q_MAX
r_s_end = 1 + KSV_S * Q_MAX
add("f2-rn", sig(r_n_end, 3))
add("f2-rs", sig(r_s_end, 2))

# =======================================================================================
# 3. FRET: the steepness of 1/r^6, Figure 3, In practice
# =======================================================================================
fr = {r["sample"]: r for r in DATA["materials"]["fret_dna_benchmark"]["forster_radii_hellenkamp"]["value"]}
R0_1 = fr[1]["R_0"] / 10                            # nm (62.6 angstrom), flag N5
R0_2 = fr[2]["R_0"] / 10                            # nm (68.0 angstrom)
add("r0", f"{R0_1:.2f}")
add("r0b", f"{R0_2:.2f}")


def phiT(x):                                       # x = r/R_0
    return 1 / (1 + x ** 6)


add("m-64", f"{2 ** 6}")
add("m-half", sig(phiT(0.5), 3))                     # 0.985
add("m-two", sig(phiT(2.0), 2))                      # 0.015
add("m-rlo", sig(0.5 * R0_1, 3))                     # 3.13 nm
add("m-rhi", sig(2.0 * R0_1, 3))                     # 12.5 nm

bench = DATA["materials"]["fret_dna_benchmark"]["benchmark_results_hellenkamp"]["value"]
# the range the benchmark measured well (editor, science flag S1): 0.6 R_0 to 1.6 R_0, each
# distance to within 6 angstrom
add("ru-lo", f"{bench['ruler_range_R0'][0]}")         # 0.6
add("ru-hi", f"{bench['ruler_range_R0'][1]}")         # 1.6
add("ru-rlo", sig(bench["ruler_range_R0"][0] * R0_1, 3))   # 3.76 nm
add("ru-rhi", sig(bench["ruler_range_R0"][1] * R0_1, 3))   # 10.0 nm
add("ru-err", f"{bench['ruler_range_error'] / 10:.1f}")    # 0.6 nm (6 angstrom)
add("ip-labs", f"{bench['labs']}")
add("ip-sdmin", f"{bench['E_sd_min']:.2f}")
add("ip-sdmax", f"{bench['E_sd_max']:.2f}")


def r_of(E_, r0=R0_1):
    return r0 * (1 / E_ - 1) ** (1 / 6)


lo, hi = 0.5 - bench["E_sd_max"], 0.5 + bench["E_sd_max"]
add("ip-elo", f"{lo:.2f}")
add("ip-ehi", f"{hi:.2f}")
add("ip-rlo", sig(r_of(hi), 3))                      # 6.05 nm at E = 0.55
add("ip-rhi", sig(r_of(lo), 3))                      # 6.47 nm at E = 0.45
add("ip-dr", sig((r_of(lo) - r_of(hi)) / 2, 1))      # 0.2 nm
add("ip-eu", f"{bench['low_peak_E_uncorrected']:.2f}")
add("ip-ec", f"{bench['low_peak_E_corrected']:.2f}")
ru = sig(r_of(bench["low_peak_E_uncorrected"]), 2)   # 7.5 nm
rc = sig(r_of(bench["low_peak_E_corrected"]), 2)     # 8.4 nm
add("ip-ru", ru)
add("ip-rc", rc)
add("ip-shift", sig(f(rc) - f(ru), 1))               # 0.9 nm
add("ip-r0pct", f"{100 * bench['R0_rel_uncertainty']:.0f}")
add("ip-r0err", sig(bench["R0_rel_uncertainty"] * R0_1, 1))   # 0.4 nm

# =======================================================================================
# Figures
# =======================================================================================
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

# ---- Figure 1 (TikZ): alt text and long description ----
add("fig1-alt", (
    "Jablonski diagram: absorption reaches upper levels of S₁ or S₂, the molecule relaxes to the "
    "lowest level of S₁ or T₁, and emission starts there."))
add("fig1-long", (
    "Energy rises upward; the energies are schematic. On the left are three singlet states, each a "
    "thick line with thinner vibrational levels above it: the ground state S₀ at the bottom, S₁ "
    "higher up, and S₂ at the top. One vibrational level of S₁, drawn to the right of S₂, has the "
    "same energy as S₂. To the right, lower than S₁, is the lowest triplet state T₁; its top "
    "vibrational level has the same energy as S₁. The ground state runs underneath it. Straight arrows "
    "mark radiative steps and wavy arrows nonradiative steps. Two straight upward arrows, labeled "
    "absorption, run from the lowest level of S₀ to an upper vibrational level of S₂ and of S₁. A "
    "horizontal wavy arrow labeled IC (internal conversion) leads from S₂ across to the level of S₁ "
    "with the same energy, and a wavy arrow labeled VR (vibrational relaxation) leads down within S₁ "
    "to its lowest level. From the lowest level of S₁, a straight downward arrow labeled fluorescence "
    "ends on an upper vibrational level of S₀, a wavy arrow labeled IC leads down to S₀, and a "
    "horizontal wavy arrow labeled ISC (intersystem crossing) leads right to the top level of T₁. A "
    "wavy arrow labeled VR leads down within T₁ to its lowest level. From there a straight downward "
    "arrow labeled phosphorescence and a wavy arrow labeled ISC lead to S₀. The fluorescence arrow is "
    "shorter than the absorption arrow to S₁, and the phosphorescence arrow is shorter still."))

# ---- Figure 2: Stern-Volmer lines computed from the stored constants ----
qq = np.linspace(0, Q_MAX, 41)
yn = 1 + nata["K_SV"] * qq
ys = 1 + KSV_S * qq
fig, ax = plt.subplots(figsize=(3.25, 2.35))
ax.axhline(1.0, **REF)
ax.plot(qq, yn, color=GARNET, lw=1.4)
ax.plot(qq, ys, color=BLUE, lw=1.4, ls=DASH)
ax.text(0.105, 1 + nata["K_SV"] * 0.105 + 0.12, "NATA in water", color=GARNET, ha="right",
        va="bottom", rotation=0)
ax.text(0.195, 1 + KSV_S * 0.195 + 0.12, "spectrin, native", color=BLUE, ha="right", va="bottom")
ax.set_xlim(0, Q_MAX)
ax.set_ylim(0.8, 5.0)
ax.set_xlabel("Acrylamide concentration, [Q]/(mol L$^{-1}$)")
ax.set_ylabel("Yield ratio, Φ$_{\\mathrm{F,0}}$/Φ$_{\\mathrm{F}}$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch23_02_sv." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch23_02_sv.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["[Q]/(mol L-1)", "Yield ratio, NATA in water", "Yield ratio, native spectrin"])
    for q in np.arange(0, Q_MAX + 1e-9, 0.02):
        w.writerow([f"{q:.2f}", f"{1 + nata['K_SV'] * q:.3f}", f"{1 + KSV_S * q:.3f}"])
add("fig2-alt", (
    "Graph of the fluorescence ratio against acrylamide concentration: two straight lines from 1, "
    "steep for NATA in water and shallow for native spectrin."))
add("fig2-long", (
    f"The horizontal axis shows the acrylamide concentration from 0 to {Q_MAX:.2f} mol per liter, the "
    f"vertical axis the ratio of the fluorescence quantum yield without and with quencher, from 0.8 "
    f"to 5. Both lines are computed from the stored Stern–Volmer constants; no measured points are "
    f"drawn. A thin dotted horizontal line marks a ratio of 1. The solid line, for the tryptophan "
    f"model compound NATA in water, starts at 1 and rises with slope {KSV_N} liters per mole to "
    f"{sig(r_n_end, 3)} at {Q_MAX:.2f} mol per liter. The dashed line, for the tryptophans of native "
    f"spectrin, rises with slope {KSV_S} liters per mole to {sig(r_s_end, 2)}. In both, the excess of the "
    f"ratio over 1 is proportional to the quencher concentration; the slope is the product of the "
    f"quenching rate constant and the lifetime without quencher."))

# ---- Figure 3: FRET efficiency against distance for Atto 550/Atto 647N ----
rr = np.linspace(0.0, 16.0, 321)
ee = 1 / (1 + (rr / R0_1) ** 6)
R_MAX = 16
add("f3-rmax", f"{R_MAX}")
fig, ax = plt.subplots(figsize=(3.25, 2.35))
ax.axvspan(0.5 * R0_1, 2 * R0_1, color=GOLDB, lw=0)
ax.axvline(R0_1, **REF)
ax.axhline(0.5, **REF)
ax.plot(rr, ee, color=GARNET, lw=1.4)
ax.text(R0_1 + 0.2, 0.93, "$r = R_0$", ha="left", va="center", fontsize=7)
ax.text(0.5 * R0_1 + 0.15, 0.05, "½ $R_0$", ha="left", va="bottom", fontsize=7)
ax.text(2 * R0_1 - 0.15, 0.62, "2 $R_0$", ha="right", va="bottom", fontsize=7)
ax.set_xlim(0, R_MAX)
ax.set_xticks(range(0, R_MAX + 1, 2))
ax.set_ylim(0, 1.05)
ax.set_xlabel("Donor–acceptor distance, $r$/nm")
ax.set_ylabel("Transfer efficiency, Φ$_{\\mathrm{T}}$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch23_02_fret." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch23_02_fret.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["r/nm", "Transfer efficiency (R0 = %.2f nm)" % R0_1])
    for r_ in np.arange(0, R_MAX + 1e-9, 0.5):
        w.writerow([f"{r_:.1f}", f"{1 / (1 + (r_ / R0_1) ** 6):.4f}"])
add("fig3-alt", (
    "Graph of transfer efficiency against donor–acceptor distance: an S-shaped fall from nearly 1 to "
    "nearly 0 between half and twice the Förster distance."))
add("fig3-long", (
    f"The horizontal axis shows the donor–acceptor distance from 0 to {R_MAX} nm, the vertical axis the "
    f"transfer efficiency from 0 to 1. The curve is computed from the efficiency formula with the "
    f"Förster distance {R0_1:.2f} nm of the dye pair Atto 550 and Atto 647N. It stays near 1 at short "
    f"distances, falls through 0.5 at the Förster distance, marked by thin dotted lines, and approaches "
    f"0 at long distances. A shaded band from {sig(0.5 * R0_1, 3)} nm to {sig(2 * R0_1, 3)} nm, half to "
    f"twice the Förster distance, holds nearly the whole fall: the efficiency is "
    f"{sig(phiT(0.5), 3)} at its left edge and {sig(phiT(2.0), 2)} at its right edge."))

# =======================================================================================
# Practice items and challenges
# =======================================================================================
# P1 fluorescein in basic ethanol: Stokes shift
fl = species("C20H12O5", "absorption_fluorescence_basic_ethanol_photochemcad")
p1a, p1e = sig(fl["lambda_abs_max"], 3), sig(fl["lambda_em_max"], 3)   # 500, 540 (nearest nm)
add("p1-labs", p1a)
add("p1-lem", p1e)
p1na, p1ne = sig(1e7 / f(p1a), 4), sig(1e7 / f(p1e), 4)              # 20000, 18520
add("p1-nua", comma(p1na))
add("p1-nue", comma(p1ne))
p1s = f(p1na) - f(p1ne)
add("p1-s", f"{p1s:.0f}")                                             # 1480
# the +/-1 nm reading of the maxima (+/-34 cm-1 at 540 nm) allows two figures (numbers flag N6)
add("p1-s2", sig(p1s, 2))                                             # 1500
fl_cond = DATA["species"]["C20H12O5"]["absorption_fluorescence_basic_ethanol_photochemcad"]["conditions"]
add("p1-read", re.search(r"\+/- (\d+) nm", fl_cond).group(1))         # 1 nm reading
add("p1-ev", sig(p1s * f(sig(EV_CM * 1e4, 5)) * 1e-4, 2))           # 0.18
add("p1-ratio", sig(p1s / stokes, 2))                                 # 2.2

# P3 (new, pedagogy flag P7): a heavy atom speeds up intersystem crossing in anthracene.
# Stated choice: k_ISC grows by 2.0e8 s-1, k_F and k_IC unchanged.
DK_ISC = 2.0e8
add_sci("hv-dk", DK_ISC, 2)                                           # 2.0e8
hv_sum0 = add_sci("hv-sum0", 1 / (TAU_A * 1e-9), 3)                  # 1.89e8
hv_sum = add_sci("hv-sum", hv_sum0 + DK_ISC, 3)                      # 3.89e8
add("hv-tau", sig(1e9 / hv_sum, 2))                                   # 2.6 ns
add("hv-phi", sig(PHI_A * hv_sum0 / hv_sum, 2))                      # 0.17

# P2 GFP: share of the absorbed energy returned as light
add("p2-frac", sig(PHI_G * f(e_em) / f(e_abs), 2))                   # 0.62
add("p2-pct", sig(100 * PHI_G * f(e_em) / f(e_abs), 2))
add("p2-heat", sig(1 - f(sig(PHI_G * f(e_em) / f(e_abs), 2)), 2))   # 0.38

# P3 NATA with 0.100 mol/L acrylamide
Q3 = 0.100
add("p3-q", f"{Q3:.3f}")
p3r = sig(1 + f(KSV_N) * Q3, 3)                                       # 2.75
add("p3-ratio", p3r)
add("p3-ksvq", sig(f(KSV_N) * Q3, 3))                                 # 1.75
add("p3-tau", sig(f(TAU0_N) / f(p3r), 3))                             # 1.09 ns
add("p3-frac", sig(1 / f(p3r), 3))                                    # 0.364

# P4 native spectrin: k_q and comparison with NATA and k_d
add("p4-ksv", f"{KSV_S}")
add("p4-tau0", f"{TAU0_S:.2f}")
kq_s = add_sci("p4-kq", KSV_S / (TAU0_S * 1e-9), 2)                  # 1.3e9
add("p4-rd", sig(kq_s / kd, 2))                                       # 0.17
add("p4-rn", sig(kq / kq_s, 2))                                       # 4.5

# P6 distance from a measured efficiency, Atto 550/Alexa Fluor 647 (R0 = 6.80 nm)
E6 = 0.25
add("p6-e", f"{E6:.2f}")
add("p6-inv", sig(1 / E6 - 1, 3))                                     # 3.00
add("p6-root", sig((1 / E6 - 1) ** (1 / 6), 4))                     # 1.201
add("p6-r", sig(R0_2 * f(sig((1 / E6 - 1) ** (1 / 6), 4)), 3))       # 8.17 nm

# P7 labels move from 5.0 to 6.0 nm, R0 = 6.26 nm
r7a, r7b = 5.0, 6.0
add("p7-ra", f"{r7a:.2f}")                                            # 5.00 (three figures,
add("p7-rb", f"{r7b:.2f}")                                            # numbers flag N7)
# version 2 (PC-031, D24): the ratios with one guard digit, so that their printed sixth powers follow
x7a, x7b = sig(r7a / R0_1, 4), sig(r7b / R0_1, 4)                    # 0.7987, 0.9585
add("p7-xa", x7a)
add("p7-xb", x7b)
# version 2 (PC-031, D24): full precision through the chain, each value rounded once for printing
x7a6, x7b6 = sig((r7a / R0_1) ** 6, 3), sig((r7b / R0_1) ** 6, 3)
add("p7-xa6", x7a6)
add("p7-xb6", x7b6)
e7a_f, e7b_f = phiT(r7a / R0_1), phiT(r7b / R0_1)
e7a, e7b = sig(e7a_f, 3), sig(e7b_f, 3)
add("p7-ea", e7a)                                                      # 0.794
add("p7-eb", e7b)                                                      # 0.563
add("p7-de", sig(e7a_f - e7b_f, 2))
add("p7-pct", f"{100 * (r7b - r7a) / r7a:.0f}")                       # 20 percent

# C1(b): [Q] that leaves a quarter of NATA's fluorescence (the half-quenching value is printed
# in the text; pedagogy flag P6). Intensity ratio 4, so k_q tau_0 [Q] = 3.
C1_KEEP = 4                                         # stated: one quarter remains
add("c1-ratio", f"{C1_KEEP}")
add("c1-term", f"{C1_KEEP - 1}")
# chapter editor (flag C16): part (b) uses native spectrin, not NATA, whose slope a Practice item uses
add("c1-q", sig((C1_KEEP - 1) / KSV_S, 2))        # 0.68 mol L-1 (the slope has two figures)

# C2: collisional and static quenching (hypothetical measurement at 0.100 mol/L)
Q_C2, RI, RT_ = 0.100, 2.20, 1.50
add("c2-q", f"{Q_C2:.3f}")
add("c2-ri", f"{RI:.2f}")
add("c2-rt", f"{RT_:.2f}")
add("c2-kd", sig((RT_ - 1) / Q_C2, 2))                               # 5.0 L mol-1
c2free = sig(RT_ / RI, 3)                                              # 0.682 free fraction
add("c2-free", c2free)
add("c2-frac", sig(1 - f(c2free), 2))                                 # 0.32 in the dark complex

# C3: FRET from donor lifetimes, distance, sensitivity (R0 = 6.26 nm)
TD, TDA = 3.60, 1.20
add("c3-td", f"{TD:.2f}")
add("c3-tda", f"{TDA:.2f}")
# version 2 (PC-031, D24): full precision through the chain, each value rounded once for printing
c3e_f = 1 - TDA / TD
c3e = sig(c3e_f, 3)                                                    # 0.667
add("c3-e", c3e)
c3inv_f = 1 / c3e_f - 1
add("c3-inv", sig(c3inv_f, 3))                                         # 0.500
c3root_f = c3inv_f ** (1 / 6)
add("c3-root", sig(c3root_f, 3))                                       # 0.891
c3r_f = R0_1 * c3root_f
add("c3-r", sig(c3r_f, 3))                                             # 5.58 nm
add("c3-r4", sig(c3r_f, 4))                                            # 5.577 nm, for part (b)
add("c3-pct", "10")                                                    # stated: R0 off by 10%
add("c3-de", "0.05")                                                   # stated: efficiency off by 0.05
add("c3-rlo", sig(c3r_f * 0.9, 3))                                     # 5.02
add("c3-rhi", sig(c3r_f * 1.1, 3))                                     # 6.13
add("c3-elo", sig(c3e_f - 0.05, 3))
add("c3-ehi", sig(c3e_f + 0.05, 3))
add("c3-rel", sig(r_of(c3e_f + 0.05), 3))                              # r at higher E (shorter)
add("c3-reh", sig(r_of(c3e_f - 0.05), 3))
assert r_of(c3e_f - 0.05) - r_of(c3e_f + 0.05) < 0.5

val.write()
print("values written:", len(val.items))
for k_, v_ in val.items:
    if not k_.endswith(("alt", "long")):
        print(f"{k_:20s} {v_}")
