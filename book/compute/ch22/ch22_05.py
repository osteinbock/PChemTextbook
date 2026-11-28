"""Section 22.5 Normal modes of polyatomic molecules: every number, Table 22.x and both figures.

Writes compute/out/ch22_05.tex (values for the text, table, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch22_05_{modes,earth}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, c, k_B, N_A, b_wien; standards T_conventional (room temperature 298 K, rounded as
  Sections 15.3 and 16.3 print it);
  species.{H2O, CO2, SO2, CH2O, C3H6O, CH2O2, CH3OH, HCN, C2H2, C2H4, C2H6, CH4, NH3,
  D2O}.vibrational_frequencies_cccbdb (D2O added by this section's writer, sandbox only);
  nuclides H-1, H-2, O-16 relative atomic masses;
  materials.earth.average_surface_temperature_nasa, .solar_irradiance_nasa, .bond_albedo_nasa;
  materials.us_standard_atmosphere.T0, .lapse_rate_0_11km (temperature at the top of the lowest
  layer, 11 km geopotential altitude, the layer boundary named in the entry's conditions);
  materials.earth_atmosphere.co2_mole_fraction_2025_noaa, .co2_effective_radiative_forcing_2025_noaa,
  .co2_forcing_expression_noaa (C_o, the 1750 value).
Normal-mode vectors for Figure 1: compute/ch22/ch22_05_psi4.json (Psi4 B3LYP/cc-pVTZ, written by
ch22_05_psi4.py); only the displacement vectors are used, never the computed wavenumbers.

Registry notes and numbers check (work/ch21/registry_values.md, flags_registry.json) handled here:
  CO2 mode numbers: the CCCBDB numbers the antisymmetric stretch 2 and the bend 3; the book uses the
      usual nu1 = symmetric stretch (1333, "unperturbed value"), nu2 = bend (667), nu3 =
      antisymmetric stretch (2349). Modes are picked by description, never by CCCBDB mode number.
  1333 cm-1 is printed with one hedged sentence (two Raman bands near it; Fermi resonance not named).
  Acetone rows 19/20 descriptions interchanged: acetone C-H stretches are not used.
  N2: the peak of the outgoing infrared per wavenumber is computed from x = 2.8214 (565 cm-1 at
      288 K); 10.06 um is used only as the peak per wavelength; lambda_max is never converted into a
      wavenumber peak.
  N4: Earth's black-body temperature is computed from S and A (255.1 K); the fact sheet's 254.0 K
      is not printed.
  N6: the AIRS data set needs an Earthdata login (no account created): Figure 2 is computed.
"""
import csv
import json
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

H, C, KB, NA = (const(k) for k in ("h", "c", "k_B", "N_A"))
B_WIEN = const("b_wien")                        # m K
C_CM = C * 100                                  # cm s-1
C2 = H * C_CM / KB                              # second radiation constant, cm K
FIG = os.path.join(ROOT, "figures")
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch22_05")


def addv(key, x, n=3):
    return float(val.add(key, sig(x, n)))


def addi(key, x):
    """An integer (a measured wavenumber or a count) as printed, ungrouped below 10000."""
    x = int(round(x))
    assert abs(x) < 10000
    return int(val.add(key, str(x)))


def vib(name):
    return species(name, "vibrational_frequencies_cccbdb")


def by_desc(name, *words):
    """Fundamentals whose CCCBDB description contains all the given words (case ignored)."""
    out = [m["fundamental"] for m in vib(name)
           if all(w.lower() in m.get("description", "").lower() for w in words)]
    assert out, (name, words)
    return out


T_ROOM = round(DATA["standards"]["T_conventional"]["value"])   # 298 K
val.add("s225-T", str(T_ROOM))

# ---------------------------------------------------------------------------------------------
# Entry and the modes of CO2 and water
# ---------------------------------------------------------------------------------------------
co2 = {m["description"]: m["fundamental"] for m in vib("CO2")}
CO2_SS, CO2_AS, CO2_B = co2["CO2 s-stretch"], co2["CO2 a-stretch"], co2["bend"]
assert [m["symmetry"] for m in vib("CO2")] == ["Sigma_g", "Sigma_u", "Pi_u"]
addi("s225-co2-1", CO2_SS)          # 1333, unperturbed (Raman)
addi("s225-co2-2", CO2_B)           # 667, bend (IR)
addi("s225-co2-3", CO2_AS)          # 2349 (IR)
h2o = vib("H2O")
assert [m["description"] for m in h2o] == ["OH symmetric stretch", "bend", "OH antisymmetric stretch"]
W1, W2, W3 = (m["fundamental"] for m in h2o)
assert [m["symmetry"] for m in h2o] == ["A1", "A1", "B2"]
for i, w in enumerate((W1, W2, W3), 1):
    addi(f"s225-h2o-{i}", w)
addi("s225-h2o-split", W3 - W1)     # 99

# counts, Eq. (count)
def nmodes(n_atoms, linear):
    return 3 * n_atoms - (5 if linear else 6)


COUNTS = {"h2o": (3, False), "co2": (3, True), "ch4": (5, False), "c6h6": (12, False)}
for k, (n, lin) in COUNTS.items():
    addi(f"s225-n-{k}", nmodes(n, lin))
    addi(f"s225-N-{k}", n)
assert nmodes(3, False) == len(h2o)
assert nmodes(3, True) == len(vib("CO2")) + 1      # the bend counted twice
# methane: A1 + E + 2T2 = 1 + 2 + 2*3 = 9 (Section 21.3)
assert nmodes(5, False) == sum({"A1": 1, "E": 2, "T2": 3}[m["symmetry"]] for m in vib("CH4"))

# heat capacity clause: the bend against kT at 298 K
kt_wn = KB * T_ROOM / (H * C_CM)
kt_wn_p = addv("s225-kt-wn", kt_wn, 4)              # 207.1 cm-1
x_bend = addv("s225-bend-x", CO2_B / kt_wn_p, 3)    # 3.22
addv("s225-bend-boltz", math.exp(-x_bend), 2)       # 0.040

# ---------------------------------------------------------------------------------------------
# Psi4 vectors: relative displacements quoted in the text
# ---------------------------------------------------------------------------------------------
with open(os.path.join(HERE, "ch22_05_psi4.json"), encoding="utf-8") as fh:
    P4 = json.load(fh)
assert P4["level"] == "B3LYP/cc-pVTZ"
val.add("s225-psi4-ver", P4["psi4_version"])


def modes_of(name):
    d = P4[name]
    return (np.array(d["geometry_angstrom"]), np.array(d["masses_u"]), d["atoms"],
            [(m["harmonic_cm-1"], m["irrep_as_printed"], np.array(m["displacement_normalized"]))
             for m in d["modes"]])


g_w, m_w, at_w, md_w = modes_of("H2O")
g_c, m_c, at_c, md_c = modes_of("CO2")
assert at_w == ["O", "H", "H"] and at_c == ["C", "O", "O"]
# match Psi4's modes to the measured ones: water's are listed by rising wavenumber (bend first)
w_bend, w_sym, w_asym = md_w
assert w_bend[1] == "A1" and w_sym[1] == "A1" and w_asym[1] == "B2"
assert w_bend[0] < w_sym[0] < w_asym[0]
c_bend_a, c_bend_b, c_sym, c_asym = md_c
assert c_sym[1] == "Ag" and c_asym[1] == "B1u" and abs(c_bend_a[0] - c_bend_b[0]) < 0.1
for (_, _, v), mm in [(x, m_w) for x in md_w] + [(x, m_c) for x in md_c]:
    assert np.allclose((mm[:, None] * v).sum(axis=0), 0, atol=1e-4)
bend_ratio = np.linalg.norm(w_bend[2][0]) / np.linalg.norm(w_bend[2][1])
addv("s225-bend-oh", bend_ratio, 2)                 # O moves about 0.10 as far as each H
as_ratio = np.linalg.norm(c_asym[2][0]) / np.linalg.norm(c_asym[2][1])
addv("s225-as-co", as_ratio, 3)                     # C moves 2.67 times as far as each O
assert abs(as_ratio - 2 * m_c[1] / m_c[0]) < 1e-3
addv("s225-mo-2mc", 2 * m_c[1] / m_c[0], 3)

# ---------------------------------------------------------------------------------------------
# Activity, exclusion rule
# ---------------------------------------------------------------------------------------------
c2h4_twist = by_desc("C2H4", "twist")
assert len(c2h4_twist) == 1 and [m["symmetry"] for m in vib("C2H4") if "twist" in m["description"]] == ["Au"]
addi("s225-c2h4-twist", c2h4_twist[0])              # 1023, silent

# ---------------------------------------------------------------------------------------------
# Group frequencies, Table 1
# ---------------------------------------------------------------------------------------------
CO_ch2o = by_desc("CH2O", "CO stretch")[0]
CO_ace = by_desc("C3H6O", "CO stretch")[0]          # mode 3 (registry note)
OH_meoh = by_desc("CH3OH", "OH stretch")[0]
CH = {
    "ch4": by_desc("CH4", "stretch"),
    "c2h6": by_desc("C2H6", "CH3", "stretch"),
    "c2h4": by_desc("C2H4", "CH2", "stretch"),
    "c2h2": by_desc("C2H2", "CH stretch"),
}
assert sorted(CH["ch4"]) == [2917, 3019] and len(CH["c2h6"]) == 4 and len(CH["c2h4"]) == 4
assert len(CH["c2h2"]) == 2
addi("s225-t-co-ch2o", CO_ch2o)
addi("s225-t-co-ace", CO_ace)
addi("s225-t-oh-meoh", OH_meoh)
for k, v in CH.items():
    addi(f"s225-t-ch-{k}-lo", min(v))
    addi(f"s225-t-ch-{k}-hi", max(v))
ch_sat = CH["ch4"] + CH["c2h6"] + CH["c2h4"]          # single- and double-bonded carbons
addi("s225-t-ch-lo", min(ch_sat))                   # 2896
addi("s225-t-ch-hi", max(ch_sat))                   # 3105
addi("s225-t-co-lo", min(CO_ch2o, CO_ace))
addi("s225-t-co-hi", max(CO_ch2o, CO_ace))
addi("s225-t-co-spread", abs(CO_ch2o - CO_ace))     # 15
oh_all = [W1, W3, OH_meoh]
addi("s225-t-oh-lo", min(oh_all))
addi("s225-t-oh-hi", max(oh_all))

# skeleton single-bond stretches below the C=O band (the stiff C=O couples little)
cc_ace = by_desc("C3H6O", "CC stretch")             # 777, 1216
co_meoh = by_desc("CH3OH", "CO stretch")[0]         # 1033
addi("s225-skel-hi", max(cc_ace + [co_meoh]))       # 1216
addi("s225-skel-lo", min(cc_ace + [co_meoh]))       # 777
addi("s225-skel-meoh", co_meoh)                     # 1033
addi("s225-2bend", 2 * CO2_B)                       # 1334, the bend's overtone region

# reduced masses of O-H and O-D (Eq. 15.8), isotope check
mH, mD, mO = (DATA["nuclides"][n]["relative_atomic_mass"]["value"] for n in ("H-1", "H-2", "O-16"))
mu_oh = mO * mH / (mO + mH)
mu_od = mO * mD / (mO + mD)
mu_oh_p = addv("s225-mu-oh", mu_oh, 4)              # 0.9481 u (four figures, like O-D and H)
mu_od_p = addv("s225-mu-od", mu_od, 4)              # 1.789 u
mh_p = addv("s225-mh", mH, 4)                       # 1.008 u
addv("s225-mu-oh-pct", 100 * (mh_p - mu_oh_p) / mh_p, 2)  # 5.9 percent, from the printed masses
iso = addv("s225-iso", math.sqrt(mu_oh_p / mu_od_p), 3)     # 0.728 from the printed masses
addv("s225-inv-sqrt2", 1 / math.sqrt(2), 3)          # 0.707
addi("s225-meod-est", OH_meoh * iso)                # 2680

# ---------------------------------------------------------------------------------------------
# Worked example: formic acid
# ---------------------------------------------------------------------------------------------
fa = vib("CH2O2")
FA_N = 5
assert nmodes(FA_N, False) == len(fa) == 9
addi("s225-ex-N", FA_N)
addi("s225-ex-n", nmodes(FA_N, False))
fa_sorted = sorted((m["fundamental"] for m in fa), reverse=True)
for i, w in enumerate(fa_sorted, 1):
    addi(f"s225-ex-b{i}", w)
FA_OH = by_desc("CH2O2", "OH str")[0]
FA_CH = by_desc("CH2O2", "CH stretch")[0]
FA_CO = by_desc("CH2O2", "C=O str")[0]
assert fa_sorted[:3] == [FA_OH, FA_CH, FA_CO]
# the low bands (single-bond stretches and bends) are named by their highest member, read from the
# data; no conventional "fingerprint" edge is typed (editor, flag N5)
addi("s225-ex-lowmax", fa_sorted[3])                 # 1387
assert fa_sorted[3] < min(CO_ch2o, CO_ace, FA_CO)
addi("s225-ex-nlow", len(fa_sorted[3:]))             # 6
addi("s225-ex-oh-d", OH_meoh - FA_OH)                # 111 below methanol
ch_all = ch_sat + CH["c2h2"]
addi("s225-ex-oh-gap", FA_OH - max(ch_all))          # 196 above every C-H band of the table
assert FA_OH - max(ch_all) > 0
addi("s225-ex-co-d1", FA_CO - CO_ch2o)               # 24 above formaldehyde
addi("s225-ex-co-d2", FA_CO - CO_ace)                # 39 above acetone
assert min(ch_sat) <= FA_CH <= max(ch_sat)
hcn = {m["description"]: m["fundamental"] for m in vib("HCN")}
addi("s225-yt-hcn-1", hcn["CH stretch"])             # 3312
addi("s225-yt-hcn-2", hcn["CN stretch"])             # 2089
addi("s225-yt-hcn-3", hcn["bend"])                   # 712
assert min(CH["c2h2"]) <= hcn["CH stretch"] <= max(CH["c2h2"])

# misconception: CO2's two C=O bonds mix
assert CO2_SS < CO_ace < CO2_AS

# ---------------------------------------------------------------------------------------------
# Greenhouse gases and Figure 2
# ---------------------------------------------------------------------------------------------
earth = DATA["materials"]["earth"]
T_SURF = earth["average_surface_temperature_nasa"]["value"]        # 288 K
usa = DATA["materials"]["us_standard_atmosphere"]
lay = usa["lapse_rate_0_11km"]
H_TOP = float(re.search(r"layer 0 to (\d+) km", lay["conditions"]).group(1))   # 11 km
T_HIGH = usa["T0"]["value"] + lay["value"] * H_TOP                  # 216.65 K
val.add("s225-Tsurf", str(T_SURF))
addi("s225-Thigh", T_HIGH)                                          # 217 K
T_HIGH_P = round(T_HIGH)
addi("s225-htop", H_TOP)


def solve(f, lo, hi):
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


X3 = solve(lambda x: (x - 3) * math.exp(x) + 3, 2, 4)              # 2.8214, per frequency/wavenumber
X5 = solve(lambda x: 5 * (1 - math.exp(-x)) - x, 4, 6)             # 4.9651, per wavelength
addv("s225-x3", X3, 4)


def exitance(wn, T):
    """Power per unit area and wavenumber leaving a blackbody, W m-2 per cm-1 (wn in cm-1)."""
    wn_m = wn * 100.0
    return 2 * math.pi * H * C ** 2 * wn_m ** 3 / np.expm1(H * C * wn_m / (KB * T)) * 100.0


pk_wn = X3 * T_SURF / C2
pk_wn_p = addi("s225-pk-wn", pk_wn)                                 # 565 cm-1
addv("s225-pk-wn-um", 1e4 / pk_wn_p, 3)                             # 17.7 um
addv("s225-wien-um", B_WIEN / T_SURF * 1e6, 4)                      # 10.06 um
addv("s225-wien-ump", B_WIEN / T_SURF * 1e6, 3)                     # 10.1 um, three figures in prose (flag N6)
addv("s225-bend-um", 1e4 / CO2_B, 4)                                # 14.99 um
assert abs(B_WIEN / T_SURF * 1e6 - 1e4 * X3 / (X5 * pk_wn)) < 1e-6 * 1e4  # consistency
assert sig(X5, 4) == "4.965"
f_bend = exitance(CO2_B, T_SURF) / exitance(pk_wn, T_SURF)
addv("s225-bend-frac", 100 * f_bend, 2)                             # 96 percent of the peak
f_as = exitance(CO2_AS, T_SURF) / exitance(pk_wn, T_SURF)
addv("s225-as-frac", 100 * f_as, 1)                                 # about 1 percent of the peak
r_bend = exitance(CO2_B, T_HIGH_P) / exitance(CO2_B, T_SURF)
r_bend_p = addv("s225-ratio-bend", r_bend, 2)                       # 0.33
addv("s225-ratio-bend-pct", 100 * r_bend, 2)
pk_val = exitance(pk_wn, T_SURF)

# Figure 2 ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
from matplotlib import font_manager  # noqa: E402
font_manager.fontManager.addfont(os.path.join(ROOT, "fonts", "STIXTwoMath-Regular.otf"))
plt.rcParams["mathtext.cal"] = "STIX Two Math"   # D30: only \mathcal is STIX, for the nu
WN_FLAT = 2000                     # where the surface curve has fallen to almost zero (long description)
WN_HI = 3000                       # v2 (PC-382): to 3000 cm-1, so that the HCl band of P22.30 lies on the graph
wn = np.linspace(10, WN_HI, 2991)
e_s = exitance(wn, T_SURF)
e_h = exitance(wn, T_HIGH_P)
# saved with a tight box that adds the y label: 3.02 in of axes make about 3.25 in on the page, so
# the 8 pt labels print at 8 pt in the column (build flag B5)
fig, ax = plt.subplots(figsize=(3.02, 2.3))
ax.plot(wn, e_s, color=GARNET, lw=1.4, ls="-")
ax.plot(wn, e_h, color=BLUE, lw=1.4, ls=(0, (5, 2)))
YMAX = 0.5
CM1 = "cm$^{-1}$"
for w0 in (CO2_B, CO2_AS):
    ax.axvline(w0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)), zorder=0)
ax.text(CO2_B + 40, 0.47, f"CO$_2$ bend, {CO2_B} {CM1}", ha="left", va="center")
ax.text(CO2_AS, 0.17, f"CO$_2$ antisymmetric\nstretch, {CO2_AS} {CM1}", ha="center", va="center",
        bbox=dict(fc="white", ec="none", pad=1.0))
ax.plot([CO2_B, CO2_B], [exitance(CO2_B, T_SURF), exitance(CO2_B, T_HIGH_P)], ls="none",
        marker="o", ms=3.5, mfc="white", mec=SLATE, mew=0.8, zorder=5)
ax.text(1080, 0.34, f"surface, {T_SURF} K", color=GARNET, ha="left", va="center")
ax.text(950, 0.12, f"air,\n{T_HIGH_P} K", color=BLUE, ha="left", va="center")   # 11 km: caption
ax.set_xlim(0, WN_HI)
ax.set_ylim(0, YMAX)
ax.set_xlabel(r"Wavenumber, $\tilde{\mathcal{\nu}}$/" + CM1)
ax.set_ylabel("Emitted power per area and\nwavenumber/(W m$^{-2}$ cm)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch22_05_earth." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch22_05_earth.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Wavenumber/cm-1", f"Blackbody at {T_SURF} K/(W m-2 cm)",
                f"Blackbody at {T_HIGH_P} K/(W m-2 cm)"])
    for x in list(range(100, WN_HI + 1, 100)) + [CO2_B, CO2_AS, pk_wn_p]:
        w.writerow([x, sig(exitance(x, T_SURF), 3), sig(exitance(x, T_HIGH_P), 3)])
pk_s = addv("s225-f2-pk", pk_val, 2)                                # 0.43
addv("s225-f2-bend-s", exitance(CO2_B, T_SURF), 2)
addv("s225-f2-bend-h", exitance(CO2_B, T_HIGH_P), 2)
pk_h_wn = X3 * T_HIGH_P / C2
addi("s225-pk-wn-h", pk_h_wn)                                       # 426 cm-1
val.add("s225-fig2-alt", (
    f"Graph of blackbody emission against wavenumber: at the CO₂ bend, {CO2_B} cm⁻¹, air at "
    f"{T_HIGH_P} K emits {r_bend_p} times as much as the {T_SURF} K surface."))
assert len(dict(val.items)["s225-fig2-alt"]) <= 150, len(dict(val.items)["s225-fig2-alt"])
val.add("s225-fig2-long", (
    f"The horizontal axis shows the wavenumber from 0 to {WN_HI} reciprocal centimeters and the "
    f"vertical axis the power emitted per square meter and per reciprocal centimeter, from 0 to "
    f"{YMAX} watts. The solid curve, for a blackbody at {T_SURF} K, the mean temperature of Earth's "
    f"surface, rises from zero to a peak of {sig(pk_val, 2)} at {pk_wn_p} reciprocal centimeters and "
    f"falls to almost zero above {WN_FLAT}. The dashed curve, for a blackbody at {T_HIGH_P} K, "
    f"the temperature of the air at {H_TOP:.0f} km, lies below it everywhere and peaks at "
    f"{int(round(pk_h_wn))} reciprocal centimeters. A dotted vertical line marks the carbon dioxide bend at {CO2_B} "
    f"reciprocal centimeters, where the two curves reach {sig(exitance(CO2_B, T_SURF), 2)} and "
    f"{sig(exitance(CO2_B, T_HIGH_P), 2)}, a ratio of {r_bend_p}. A second line marks the "
    f"antisymmetric stretch at {CO2_AS}, where both curves are close to zero."))

# Practice item: Earth's black-body temperature from S and A (flag N4), peaks at that temperature
S = earth["solar_irradiance_nasa"]["value"]
A = earth["bond_albedo_nasa"]["value"]
sigma_sb = 2 * math.pi ** 5 * KB ** 4 / (15 * H ** 3 * C ** 2)
T_BB = (S * (1 - A) / (4 * sigma_sb)) ** 0.25
T_BB_p = addv("s225-p5-T", T_BB, 4)                                 # 255.1 K
addv("s225-p5-wien", B_WIEN / T_BB_p * 1e6, 3)                      # 11.4 um
b_mmK = addv("s225-p5-b", B_WIEN * 1e3, 4)                          # 2.898 mm K
p5_wn = addi("s225-p5-wn", X3 * T_BB_p / C2)                        # 500 cm-1
addv("s225-p5-wn-um", 1e4 / p5_wn, 3)                               # 20.0 um
addv("s225-c2rad", C2, 4)                                           # 1.439 cm K
addv("s225-p5-wien2", b_mmK * 1e3 / T_BB_p, 3)
assert sig(B_WIEN / T_BB_p * 1e6, 3) == sig(b_mmK * 1e3 / T_BB_p, 3)
assert int(round(X3 * T_BB_p / C2)) == int(round(float(sig(X3, 4)) * T_BB_p / float(sig(C2, 4))))

# In practice: NOAA numbers
ea = DATA["materials"]["earth_atmosphere"]
co2_now = ea["co2_mole_fraction_2025_noaa"]["value"]
co2_pre = ea["co2_forcing_expression_noaa"]["value"]["C_o"]
erf = ea["co2_effective_radiative_forcing_2025_noaa"]["value"]
year_now = re.search(r"year (\d{4})", ea["co2_mole_fraction_2025_noaa"]["conditions"]).group(1)
year_pre = re.search(r"relative to (\d{4})",
                     ea["co2_effective_radiative_forcing_2025_noaa"]["conditions"]).group(1)
assert "1750" in ea["co2_forcing_expression_noaa"]["source"] or year_pre == "1750"
val.add("s225-ip-year", year_now)                                   # 2025
val.add("s225-ip-preyear", year_pre)                                # 1750
val.add("s225-ip-now", f"{co2_now:.2f}")
val.add("s225-ip-pre", f"{co2_pre:.1f}")
val.add("s225-ip-nowp", sig(co2_now, 3))                            # 426 ppm, three figures in prose (D24)
val.add("s225-ip-prep", sig(co2_pre, 3))                            # 278 ppm
addv("s225-ip-ratio", co2_now / co2_pre, 3)                         # 1.53
erf_p = addv("s225-ip-erf", erf, 3)                                 # 2.37 W m-2
absorbed = S * (1 - A) / 4
abs_p = addv("s225-ip-sun", absorbed, 3)                            # 240 W m-2
addv("s225-ip-share", 100 * erf_p / abs_p, 2)                       # 0.99 percent

# ---------------------------------------------------------------------------------------------
# Figure 1: the normal modes, drawn from the Psi4 vectors
# ---------------------------------------------------------------------------------------------
RAD = {"O": 0.27, "C": 0.24, "H": 0.17}
FILL = {"O": "#FFFFFF", "C": "#D9D9D9", "H": "#FFFFFF"}
SCALE = 0.7             # angstrom of arrow per unit of the normalized displacement (all panels)
O_ENL = 5               # water's oxygen arrows drawn this many times enlarged, said in the caption
val.add("s225-o-enl", str(O_ENL))
TILDE = "̃"
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def nu(i):
    return r"$\tilde{\mathcal{\nu}}_{" + str(i) + "}$"


def panel(ax, xy, atoms, disp, sign=1.0, above=False, enl=None):
    """Atoms at 2D positions xy (angstrom), arrows from the atom edge along disp (2D).

    above=True (motions along the axis of a linear molecule): each arrow is centered above its
    atom instead, so that arrows of neighboring atoms do not run into each other on the axis.
    enl: {atom index: factor} for arrows drawn enlarged (water's oxygen, flag B5)."""
    enl = enl or {}
    n = len(atoms)
    for i in range(n):
        for j in range(i + 1, n):
            if {atoms[i], atoms[j]} in ({"O", "H"}, {"C", "O"}):
                ax.plot([xy[i][0], xy[j][0]], [xy[i][1], xy[j][1]], color=SLATEB, lw=1.3,
                        zorder=1, solid_capstyle="round")
    for i, a in enumerate(atoms):
        r = RAD[a]
        ax.add_patch(plt.Circle(xy[i], r, fc=FILL[a], ec=SLATE, lw=0.9, zorder=2))
        ax.text(xy[i][0], xy[i][1], a, ha="center", va="center", fontsize=6.5, zorder=3)
        d = sign * np.asarray(disp[i]) * SCALE * enl.get(i, 1)
        L = float(np.hypot(*d))
        if L < 1e-3:
            continue
        u = d / L
        if above:
            start = np.asarray(xy[i]) + np.array([0.0, max(RAD.values()) + 0.14]) - d / 2
        else:
            start = np.asarray(xy[i]) + u * r
        hl = min(0.12, 0.6 * L)
        ax.annotate("", xy=start + d, xytext=start, zorder=4,
                    arrowprops=dict(arrowstyle=f"-|>,head_length={hl / 0.12 * 0.3:.2f},"
                                    f"head_width={hl / 0.12 * 0.17:.2f}",
                                    color=GARNET, lw=1.1, shrinkA=0, shrinkB=0))
    ax.set_aspect("equal")
    ax.axis("off")


# water in Psi4's y-z plane: horizontal = y, vertical = z (O at the bottom)
xy_w = g_w[:, [1, 2]] - g_w[0, [1, 2]]
# CO2 along z, bend in y: horizontal = z, vertical = y
xy_c = g_c[:, [2, 1]]


def stretch_sign(xy, disp, i_bond=(0, 1)):
    """Phase chosen so that the first bond lengthens in the drawn half-cycle."""
    a, b = i_bond
    bond = xy[b] - xy[a]
    rel = disp[b] - disp[a]
    return 1.0 if np.dot(bond, rel) > 0 else -1.0


rows = [
    ("H$_2$O", [
        (w_sym, xy_w, at_w, [1, 2], nu(1) + " symmetric stretch", W1, "infrared and Raman"),
        (w_bend, xy_w, at_w, [1, 2], nu(2) + " bend", W2, "infrared and Raman"),
        (w_asym, xy_w, at_w, [1, 2], nu(3) + " antisymmetric stretch", W3, "infrared and Raman"),
    ]),
    ("CO$_2$", [
        (c_sym, xy_c, at_c, [2, 1], nu(1) + " symmetric stretch", CO2_SS, "Raman only"),
        (c_bend_a, xy_c, at_c, [2, 1], nu(2) + " bend (one of a pair)", CO2_B, "infrared only"),
        (c_asym, xy_c, at_c, [2, 1], nu(3) + " antisymmetric stretch", CO2_AS, "infrared only"),
    ]),
]
csv_rows = []
# one column per molecule, one row per kind of mode, so the same motion is compared across a row
fig, axes = plt.subplots(3, 2, figsize=(3.3, 4.4), gridspec_kw=dict(hspace=0.02, wspace=0.04))
for r, (mol, cells) in enumerate(rows):
    axes[0][r].set_title(mol, fontsize=9, fontweight="bold", pad=2)
    for c, (mode, xy, atoms, cols, name, wnum, act) in enumerate(cells):
        ax = axes[c][r]
        disp3 = mode[2]
        # map Psi4 axes to the drawing plane
        if mol.startswith("H"):
            d2 = disp3[:, [1, 2]]
        else:
            d2 = disp3[:, [2, 1]]
        sgn = 1.0
        if "stretch" in name:
            sgn = stretch_sign(xy, d2, (0, 1))
        elif mol.startswith("H"):   # water's bend: hydrogens drawn moving up, closing the angle
            sgn = 1.0 if d2[1][1] > 0 else -1.0
        else:                       # CO2's bend: carbon drawn moving up
            sgn = 1.0 if d2[0][1] > 0 else -1.0
        panel(ax, xy, atoms, d2, sgn, above=(mol.startswith("C") and "stretch" in name),
              enl={0: O_ENL} if mol.startswith("H") else None)
        ax.set_xlim(-1.95, 1.95)
        if mol.startswith("H"):
            ax.set_ylim(-1.45, 1.3)
        else:
            ax.set_ylim(-1.6, 1.15)
        ax.text(0, -0.62 if mol.startswith("H") else -0.75, f"{name}\n{wnum} cm$^{{-1}}$, {act}",
                ha="center", va="top", fontsize=6.5, linespacing=1.3)
        for i, a in enumerate(atoms):
            csv_rows.append([mol.replace("$_2$", "2"), name.split(" ", 1)[1].replace("$_", "").replace("$", ""), wnum, f"{a}{i + 1}",
                             sig(sgn * d2[i][0], 3) if abs(d2[i][0]) > 5e-4 else "0",
                             sig(sgn * d2[i][1], 3) if abs(d2[i][1]) > 5e-4 else "0"])
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch22_05_modes." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch22_05_modes.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Molecule", "Mode", "Measured wavenumber/cm-1", "Atom",
                "Horizontal displacement (normalized)", "Vertical displacement (normalized)"])
    w.writerows(csv_rows)


def ln(v):
    return float(np.linalg.norm(v))


# relative arrow lengths for the long description
wsym_oh = ln(w_sym[2][0]) / ln(w_sym[2][1])
was_oh = ln(w_asym[2][0]) / ln(w_asym[2][1])
cb_oc = ln(c_bend_a[2][1]) / ln(c_bend_a[2][0])
assert wsym_oh <= bend_ratio and was_oh <= bend_ratio   # text: "in the two stretches it moves no farther"
val.add("s225-fig1-alt", (
    "Drawings of the three vibrations of water and three of carbon dioxide, with arrows showing "
    "how each atom moves."))
assert len(dict(val.items)["s225-fig1-alt"]) <= 150
val.add("s225-fig1-long", (
    f"Water, bent, left; carbon dioxide, linear, right; rows: symmetric stretch, bend, "
    f"antisymmetric stretch. Water's three are infrared and Raman active; its oxygen arrows are "
    f"drawn {O_ENL} times enlarged. Symmetric stretch, {W1} reciprocal centimeters: both "
    f"hydrogens move outward along their bonds; oxygen moves down about {sig(wsym_oh, 1)} times as "
    f"far. Bend, {W2}: both hydrogens swing up and inward, closing the angle; oxygen moves "
    f"down {sig(bend_ratio, 2)} times as far. Antisymmetric stretch, {W3}: one hydrogen moves "
    f"out along its bond, the other in; oxygen moves sideways, about {sig(was_oh, 1)} times as "
    f"far. Carbon dioxide (stretch arrows above the atoms). Symmetric stretch, {CO2_SS}, "
    f"Raman only: both oxygens move outward equally; carbon stays still. Bend, {CO2_B}, "
    f"infrared only: carbon moves up, both oxygens down, each {sig(cb_oc, 2)} times as far; "
    f"a twin bend runs perpendicular to the page. Antisymmetric stretch, {CO2_AS}, infrared only: "
    f"carbon moves toward one oxygen, both oxygens the other way, {sig(1 / as_ratio, 2)} times as "
    f"far."))
assert len(dict(val.items)["s225-fig1-long"].split()) <= 150, len(dict(val.items)["s225-fig1-long"].split())

# ---------------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------------
# P1 counts (Math skill): PH3, C2H2, HCN, C2H4, acetone (chapter editor, Chapter 21 reader's C24: PH3
# replaces NH3, which 21.3 counts; the registry holds no PH3 fundamentals, so only the count is checked
# against measured fundamentals for (b) to (e), as the solution says)
P1 = {"ph3": (4, False, None), "c2h2": (4, True, "C2H2"), "hcn": (3, True, "HCN"),
      "c2h4": (6, False, "C2H4"), "ace": (10, False, "C3H6O")}
for k, (n, lin, sp) in P1.items():
    nm = nmodes(n, lin)
    addi(f"s225-p1-{k}", nm)
    addi(f"s225-p1-N-{k}", n)
    if sp is None:
        continue
    listed = sum(2 if m["symmetry"] in ("E", "Pi", "Pi_g", "Pi_u") else 1 for m in vib(sp))
    assert listed == nm, (k, listed, nm)
    if lin:
        addi(f"s225-p1-f-{k}", len(vib(sp)))           # distinct wavenumbers
# P2 OCS: linear without a center of inversion (SO2 is 21.3's item, flag P5)
ocs = {m["description"]: m["fundamental"] for m in vib("OCS")}
assert [m["symmetry"] for m in vib("OCS")] == ["Sigma", "Sigma", "Pi"]
addi("s225-p2-ocs-1", ocs["CO stretch"])             # 2062
addi("s225-p2-ocs-2", ocs["CS stretch"])             # 859
addi("s225-p2-ocs-3", ocs["bend"])                   # 520
# P3 D2O from H2O by the O-H/O-D reduced-mass ratio (printed 0.728)
d2o = vib("D2O")
D1, D3 = d2o[0]["fundamental"], d2o[2]["fundamental"]
e1, e3 = addi("s225-p3-e1", W1 * iso), addi("s225-p3-e3", W3 * iso)
addi("s225-p3-m1", D1)
addi("s225-p3-m3", D3)
# both estimates fall short: printed as magnitudes, "below the measured values" (flags N2, B2)
assert e1 < D1 and e3 < D3
addv("s225-p3-d1", 100 * (D1 - e1) / D1, 1)          # 0.3 percent below
addv("s225-p3-d3", 100 * (D3 - e3) / D3, 2)          # 1.9 percent below
# P4: two unlabeled cylinders, formaldehyde and methanol (group frequencies, flag P4)
def band_list(name):
    """Fundamentals from high to low; a value shared by two modes printed once with '(two modes)'."""
    ws = sorted((m["fundamental"] for m in vib(name)), reverse=True)
    out, i = [], 0
    while i < len(ws):
        n = ws.count(ws[i])
        assert n <= 2
        out.append(f"{ws[i]} (two modes)" if n == 2 else str(ws[i]))
        i += n
    return out, len(ws)


for k, sp, n_at in (("a", "CH2O", 4), ("b", "CH3OH", 6)):
    lst, nb = band_list(sp)
    assert nb == nmodes(n_at, False)
    val.add(f"s225-p4-{k}-list", ", ".join(lst[:-1]))
    addi(f"s225-p4-{k}-last", int(lst[-1]))
    addi(f"s225-p4-{k}-N", n_at)
    addi(f"s225-p4-{k}-n", nb)
CH_ch2o = by_desc("CH2O", "CH2", "str")              # 2782, 2843
assert len(CH_ch2o) == 2 and max(CH_ch2o) < min(ch_sat)
addi("s225-p4-ch2o-ch-hi", max(CH_ch2o))
addi("s225-p4-ch2o-ch-lo", min(CH_ch2o))
CH_meoh = sorted(by_desc("CH3OH", "CH3", "stretch"), reverse=True)    # 3000, 2960, 2844
assert len(CH_meoh) == 3
for i, w in enumerate(CH_meoh, 1):
    addi(f"s225-p4-meoh-ch{i}", w)
meoh_below = sorted((m["fundamental"] for m in vib("CH3OH")), reverse=True)[4]
addi("s225-p4-meoh-gap-lo", meoh_below)              # 1477: no band between it and 2844
assert meoh_below < min(CO_ch2o, CO_ace) - 200 and min(CH_meoh) > max(CO_ch2o, CO_ace) + 1000
# P5: CO, HCl and Cl2; fundamentals G(1) - G(0) from the Huber-Herzberg constants
def fundamental(name):
    v = species(name, "diatomic_constants_X_huber_herzberg")
    return v["omega_e"] - 2 * v["omega_e_x_e"] + 13 / 4 * v.get("omega_e_y_e", 0.0)


for k, sp in (("co", "CO"), ("hcl", "HCl")):
    f0 = addi(f"s225-p5g-{k}", fundamental(sp))      # 2143, 2886
    addv(f"s225-p5g-{k}-frac", 100 * exitance(f0, T_SURF) / exitance(pk_wn, T_SURF), 2)
# C1: the antisymmetric stretch at the surface and high temperatures
C2_P = float(sig(C2, 4))                              # 1.439 cm K, as printed in the item
x_s = addv("s225-c1-xs", C2_P * CO2_AS / T_SURF, 4)    # 11.74
x_h = addv("s225-c1-xh", C2_P * CO2_AS / T_HIGH_P, 4)  # 15.58
c1_ratio = math.expm1(x_s) / math.expm1(x_h)
addv("s225-c1-ratio", c1_ratio, 2)                    # 0.021
xb_s = addv("s225-c1-xbs", C2_P * CO2_B / T_SURF, 4)   # 3.333
cube = addv("s225-c1-cube", (CO2_AS / CO2_B) ** 3, 3)  # 43.7
c1_rel = cube * math.expm1(xb_s) / math.expm1(x_s)
addv("s225-c1-rel", c1_rel, 2)                        # 0.0094
addv("s225-c1-em-s", math.expm1(xb_s), 3)              # e^x - 1 at the bend, 288 K
em_as_e = int(math.floor(math.log10(math.expm1(x_s))))
addv("s225-c1-em-as-m", math.expm1(x_s) / 10 ** em_as_e, 3)   # e^x - 1 at 2349, 288 K: 1.25e5
val.add("s225-c1-em-as-e", str(em_as_e))
assert abs(c1_ratio - exitance(CO2_AS, T_HIGH_P) / exitance(CO2_AS, T_SURF)) / c1_ratio < 0.02
# C2 acetylene
c2h2 = vib("C2H2")
lab = {m["symmetry"]: [] for m in c2h2}
for m in c2h2:
    lab[m["symmetry"]].append(m["fundamental"])
addi("s225-c2-cc", by_desc("C2H2", "CC stretch")[0])          # 1974 (g, Raman)
addi("s225-c2-chg", lab["Sigma_g"][0])                         # 3374 (g, Raman)
addi("s225-c2-chu", lab["Sigma_u"][0])                         # 3289 (u, IR)
addi("s225-c2-bg", lab["Pi_g"][0])                             # 612 (g, Raman)
addi("s225-c2-bu", lab["Pi_u"][0])                             # 730 (u, IR)
assert lab["Sigma_g"][0] == 3374 and by_desc("C2H2", "CC stretch")[0] in lab["Sigma_g"]
# C3 zero-point energy of CO2, harmonic estimate from the fundamentals, bend counted twice
zsum = CO2_SS + 2 * CO2_B + CO2_AS
addi("s225-c3-sum", zsum)
addi("s225-c3-half", zsum / 2)
hcna = addv("s225-c3-hcna", H * C_CM * NA, 5)                 # 11.963 J mol-1 cm, as 22.3 (flag C3)
z_kj = addv("s225-c3-zpe", 0.5 * hcna * zsum / 1e3, 3)        # 30.0 kJ mol-1
rt = addv("s225-c3-rt", KB * NA * T_ROOM / 1e3, 3)            # 2.48 kJ mol-1
addv("s225-c3-ratio", z_kj / rt, 2)                            # 12

val.write()
print("ch22_05: %d values" % len(val.items))
