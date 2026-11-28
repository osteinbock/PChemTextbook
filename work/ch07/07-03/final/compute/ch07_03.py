"""Section 7.3 Colligative properties: every number, the figure and its data.

Writes compute/out/ch07_03.tex (values for the text, boxes, exercises, solutions, alt text and
long description) and figures/ch07_03_freezing.{pdf,svg,csv}.

Registry values used (registry/data.json): gas constant (k_B N_A); 0 degC in kelvin (the normal
freezing point of water, 273.15 K); the standard atmosphere; standard gravity; water: molar mass,
coexisting liquid and vapor enthalpies at the normal boiling point (enthalpy of vaporization),
enthalpy of ice and of the liquid at the triple point (enthalpy of fusion, taken at 273.16 K and
used at 273.15 K), liquid density at 298.15 K and 1 bar; benzene: molar mass, enthalpies of fusion
and vaporization, freezing point (the temperature listed with its fusion enthalpy) and normal
boiling point; cyclohexane: molar mass, enthalpy of fusion and its temperature; NaCl: molar mass
and the Hamer-Wu osmotic coefficients at 25 degC; glucose and sucrose: molar masses and the
osmotic virial coefficients that Prickett et al. fitted to measured freezing points, with the
same paper's freezing-point-to-osmolality conversion (added by this writer); seawater: Millero's
total molality and osmotic coefficient, the UNESCO freezing point, SWRO feed pressure, specific
energy and recovery; blood plasma osmolality, body temperature, isotonic saline (added by this
writer); lysozyme molar mass (added by this writer).

Printed results follow from printed inputs: each worked step below starts from the rounded values
the text prints (floats made from the printed strings).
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
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

R = gas_constant()                                     # J K-1 mol-1
TC0 = DATA["standards"]["T_celsius_zero"]["value"]     # 273.15 K
ATM = DATA["standards"]["atm"]["value"]                # Pa
GN = DATA["standards"]["g_n"]["value"]                 # m s-2
MAT = DATA["materials"]

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"


def f(s):
    """Float of a printed string (for steps that must follow from printed values)."""
    return float(s.replace(",", ""))


def dec(x, d):
    return f"{x:.{d}f}"


def comma(s):
    """Thousands commas for plain text (siunitx groups digits itself inside \\SI)."""
    if "." in s:
        a, b = s.split(".")
        return f"{int(a):,}.{b}"
    return f"{int(s):,}"


val = Values("ch07_03")

# ---------------------------------------------------------------------------------------
# Water: the two constants (Eq. eq-ch07-col-k)
# ---------------------------------------------------------------------------------------
MA = species("H2O", "molar_mass") / 1e3                # kg mol-1
sat = species("H2O", "saturation_enthalpies")
nb = [row for row in sat if abs(row["p"] - ATM / 1e5) < 1e-9][0]    # normal boiling point
TB_W = nb["T"]                                         # 373.1243 K
DVAP_W = (nb["h_vapor"] - nb["h_liquid"]) * 1e3        # J mol-1
tp = [row for row in sat if abs(row["T"] - 273.16) < 1e-9][0]
H_ICE = species("H2O", "ice_enthalpy_triple_point") * MA  # J mol-1
DFUS_W = tp["h_liquid"] * 1e3 - H_ICE                  # J mol-1 (at the triple point)
TF_W = TC0                                             # normal freezing point, 273.15 K


def K_const(T, M, dH):
    return R * T**2 * M / dH


KF_W = K_const(TF_W, MA, DFUS_W)
KB_W = K_const(TB_W, MA, DVAP_W)

val.add("s73-Tf-w", dec(TF_W, 2))
val.add("s73-Tb-w", dec(TB_W, 2))
val.add("s73-MA", sig(MA * 1e3, 6))                    # 18.0153 g mol-1
val.add("s73-MA-kg", sig(MA, 4))                       # 0.01802 kg mol-1
val.add("s73-R", sig(R, 5))                            # 8.3145
val.add("s73-dfusH", sig(DFUS_W / 1e3, 4))             # 6.007
val.add("s73-dvapH", sig(DVAP_W / 1e3, 4))             # 40.65
val.add("s73-Kf-w", sig(KF_W, 3))                      # 1.86
val.add("s73-Kb-w", sig(KB_W, 3))                      # 0.513
# check: the printed inputs reproduce the printed constants
assert sig(f(sig(R, 5)) * f(dec(TF_W, 2))**2 * f(sig(MA, 4)) / (f(sig(DFUS_W / 1e3, 4)) * 1e3), 3) == sig(KF_W, 3)
assert sig(f(sig(R, 5)) * f(dec(TB_W, 2))**2 * f(sig(MA, 4)) / (f(sig(DVAP_W / 1e3, 4)) * 1e3), 3) == sig(KB_W, 3)
KF_P, KB_P = f(sig(KF_W, 3)), f(sig(KB_W, 3))          # printed constants, used downstream
val.add("s73-Kratio", sig(KF_P / KB_P, 3))             # 3.63
val.add("s73-Hratio", sig(f(sig(DVAP_W / 1e3, 4)) / f(sig(DFUS_W / 1e3, 4)), 3))   # 6.77
val.add("s73-Tsq", sig((f(dec(TF_W, 2)) / f(dec(TB_W, 2)))**2, 3))                # 0.536

# Entropies of the transitions (slope differences on the mu-T plot)
DFUS_S = f(sig(DFUS_W / 1e3, 4)) * 1e3 / f(dec(TF_W, 2))
DVAP_S = f(sig(DVAP_W / 1e3, 4)) * 1e3 / f(dec(TB_W, 2))
val.add("s73-dfusS", sig(DFUS_S, 4))                   # 21.99, as Section 6.2 prints it
val.add("s73-dvapS", sig(DVAP_S, 4))                   # 108.9, as Section 6.2 prints it

# Picture: one solute particle per hundred solvent molecules (x_B = 0.01)
XB_PIC = 0.01
LN_PIC = math.log(1 - XB_PIC)
val.add("s73-mn-x", "0.01")
val.add("s73-mn-xA", "0.99")
val.add("s73-mn-ln", sig(-LN_PIC, 5))                  # 0.010050
mn_err = (f(sig(-LN_PIC, 5)) - XB_PIC) / f(sig(-LN_PIC, 5)) * 100
val.add("s73-mn-err", sig(mn_err, 1))                  # 0.5 percent
drop_f = f(sig(R, 5)) * f(dec(TF_W, 2)) * f(sig(-LN_PIC, 5))
drop_b = f(sig(R, 5)) * f(dec(TB_W, 2)) * f(sig(-LN_PIC, 5))
val.add("s73-pic-dropf", sig(drop_f, 3))               # J mol-1
val.add("s73-pic-dropb", sig(drop_b, 3))
pic_dTf = f(sig(drop_f, 3)) / f(sig(DFUS_S, 4))
pic_dTb = f(sig(drop_b, 3)) / f(sig(DVAP_S, 4))
val.add("s73-pic-dTf", sig(pic_dTf, 3))
val.add("s73-pic-dTb", sig(pic_dTb, 3))
# the same mole fraction as a molality of water, x_B ~ b_B M_A (text, after the molality step)
val.add("s73-xb-b", sig(XB_PIC / f(sig(MA, 4)), 3))    # 0.555 mol kg-1

# Benzene and cyclohexane constants (text and E7.1, E7.2)
M_BZ = species("C6H6", "molar_mass") / 1e3
TF_BZ = DATA["species"]["C6H6"]["dHfus"]["T"]
DFUS_BZ = species("C6H6", "dHfus") * 1e3
TB_BZ = species("C6H6", "saturation_1atm_vs")[0]["T"]
# enthalpy of vaporization at the normal boiling point from the WebBook fluid data, as Sections 3.1
# and 4.2 print it (30.75 kJ mol-1), at the same temperature as TB_BZ
bz_nb = [row for row in species("C6H6", "saturation_enthalpies") if abs(row["p"] - ATM / 1e5) < 1e-9][0]
assert abs(bz_nb["T"] - TB_BZ) < 1e-3
DVAP_BZ = (bz_nb["h_vapor"] - bz_nb["h_liquid"]) * 1e3
M_CY = species("C6H12", "molar_mass") / 1e3
TF_CY = DATA["species"]["C6H12"]["dHfus"]["T"]
DFUS_CY = species("C6H12", "dHfus") * 1e3
# printed inputs of E7.1
e1 = {"Tf": dec(TF_BZ, 2), "Hf": sig(DFUS_BZ / 1e3, 4), "Tb": dec(TB_BZ, 2), "Hv": sig(DVAP_BZ / 1e3, 4),
      "M": sig(M_BZ * 1e3, 4), "Mkg": sig(M_BZ, 4)}
KF_BZ = f(sig(R, 5)) * f(e1["Tf"])**2 * f(e1["Mkg"]) / (f(e1["Hf"]) * 1e3)
KB_BZ = f(sig(R, 5)) * f(e1["Tb"])**2 * f(e1["Mkg"]) / (f(e1["Hv"]) * 1e3)
for k, v in e1.items():
    val.add("s73-e1-" + k, v)
val.add("s73-e1-HfJ", dec(f(e1["Hf"]) * 1e3, 0))
val.add("s73-e1-HvJ", dec(f(e1["Hv"]) * 1e3, 0))
val.add("s73-Kf-bz", sig(KF_BZ, 3))                    # 5.11
val.add("s73-Kb-bz", sig(KB_BZ, 3))                    # 2.64
val.add("s73-e1-rKf", sig(f(sig(KF_BZ, 3)) / KF_P, 3))
val.add("s73-e1-rKb", sig(f(sig(KB_BZ, 3)) / KB_P, 3))
val.add("s73-e1-rM", sig(f(e1["Mkg"]) / f(sig(MA, 4)), 3))
val.add("s73-e1-rH", sig(f(e1["Hf"]) / f(sig(DFUS_W / 1e3, 4)), 3))
val.add("s73-e1-rT", sig((f(e1["Tf"]) / f(dec(TF_W, 2)))**2, 3))
e2 = {"Tf": dec(TF_CY, 1), "Hf": sig(DFUS_CY / 1e3, 3), "Mkg": sig(M_CY, 4)}
KF_CY = f(sig(R, 5)) * f(e2["Tf"])**2 * f(e2["Mkg"]) / (f(e2["Hf"]) * 1e3)
for k, v in e2.items():
    val.add("s73-e2-" + k, v)
val.add("s73-e2-HfJ", dec(f(e2["Hf"]) * 1e3, 0))
val.add("s73-Kf-cy", sig(KF_CY, 3))                    # 20.4
val.add("s73-Kf-cyw", sig(f(sig(KF_CY, 3)) / KF_P, 2))  # about 11 times water's

# ---------------------------------------------------------------------------------------
# Worked example: the freezing point of seawater (and Your turn: its boiling point)
# ---------------------------------------------------------------------------------------
SW = MAT["seawater"]
S_SW = 35                                              # practical salinity (input)
om = SW["osmotic_coefficient_millero"]["value"]
SUMM = om["total_molality"]["a"] * S_SW / (1000 - om["total_molality"]["b"] * S_SW)   # mol kg-1
fp = SW["freezing_point_unesco"]["value"]
TF_SW_C = fp["a0"] * S_SW + fp["a1"] * S_SW**1.5 + fp["a2"] * S_SW**2       # degC at p = 0
val.add("s73-we-S", f"{S_SW}")
val.add("s73-we-b", sig(SUMM, 4))                      # 1.161
B_SW = f(sig(SUMM, 4))
we_dT = KF_P * B_SW
val.add("s73-we-dT", sig(we_dT, 3))                    # 2.16
val.add("s73-we-T", dec(f(dec(TF_W, 2)) - f(sig(we_dT, 3)), 2))
val.add("s73-we-tmeas", dec(-TF_SW_C, 3))              # 1.922 (the text writes the minus sign)
val.add("s73-we-Tmeas", dec(TC0 + float(dec(TF_SW_C, 3)), 3))
over = (f(sig(we_dT, 3)) - f(dec(-TF_SW_C, 3))) / f(dec(-TF_SW_C, 3)) * 100
val.add("s73-we-over", sig(over, 2))                   # 12 percent
yt_dT = KB_P * B_SW
val.add("s73-we-yt-dT", sig(yt_dT, 3))                 # 0.596
val.add("s73-we-yt-T", dec(f(dec(TB_W, 2)) + f(sig(yt_dT, 3)), 2))

# ---------------------------------------------------------------------------------------
# Measured freezing points: glucose and sucrose (osmotic virial fits to measured freezing points,
# Prickett et al.), NaCl (Hamer-Wu osmotic coefficients at 25 degC); one conversion for all three
# ---------------------------------------------------------------------------------------
cv = species("H2O", "freezing_point_osmolality_prickett")
CONV = cv["W1"] * cv["R"] / cv["ds"]                   # kg per osmol, times T


def dT_from_osm(pi):
    """Freezing-point depression (K) from the osmolality pi (osmol kg-1), Prickett Eq. 1."""
    return cv["T0"] - cv["T0"] / (1 + CONV * pi)


VG = species("C6H12O6", "osmotic_virial_prickett")
VS = species("C12H22O11", "osmotic_virial_prickett")
HW = species("NaCl", "activity_osmotic_hamer_wu")
HW_TC = 25                                             # degC, the registry entry's conditions string
assert f"{HW_TC} degC" in DATA["species"]["NaCl"]["activity_osmotic_hamer_wu"]["conditions"]
val.add("s73-hw-TC", f"{HW_TC}")                       # caption: temperature of the NaCl data
HW_m = np.array([0.0] + [row["m"] for row in HW])
HW_phi = np.array([1.0] + [row["phi"] for row in HW])


def dT_glu(b):
    return dT_from_osm(b + VG["B"] * b**2)


def dT_suc(b):
    return dT_from_osm(b + VS["B"] * b**2)


def phi_nacl(b):
    return float(np.interp(b, HW_m, HW_phi))


def dT_nacl(b):
    return dT_from_osm(2 * b * phi_nacl(b))


# Misconception: glucose and sucrose at the same molality
MC_B = 0.3
assert any(abs(row["m"] - MC_B) < 1e-12 for row in HW)   # a tabulated NaCl molality
val.add("s73-mc-b", "0.300")
g_glu, g_suc = f(dec(MC_B * species("C6H12O6", "molar_mass"), 1)), f(dec(MC_B * species("C12H22O11", "molar_mass"), 0))
val.add("s73-mc-glu", sig(dT_glu(MC_B), 3))            # 0.564 K
val.add("s73-mc-suc", sig(dT_suc(MC_B), 3))            # 0.578 K
val.add("s73-mc-diff", sig((f(sig(dT_suc(MC_B), 3)) / f(sig(dT_glu(MC_B), 3)) - 1) * 100, 2))
val.add("s73-mc-gglu", dec(g_glu, 1))                  # 54.0 g
val.add("s73-mc-gsuc", dec(g_suc, 0))                  # 103 g
val.add("s73-mc-Mratio", sig(species("C12H22O11", "molar_mass") / species("C6H12O6", "molar_mass"), 2))
pergram = (f(sig(dT_suc(MC_B), 3)) / g_suc) / (f(sig(dT_glu(MC_B), 3)) / g_glu)
val.add("s73-mc-pergram", sig(pergram, 2))             # 0.54
val.add("s73-mc-nacl", sig(dT_nacl(MC_B), 3))          # 1.02 K
val.add("s73-mc-ratio", sig(f(sig(dT_nacl(MC_B), 3)) / f(sig(dT_glu(MC_B), 3)), 3))
val.add("s73-mc-ideal", sig(KF_P * MC_B, 3))           # K_f b, 0.558

# Figure: depression against molality
BMAX = 2.0
assert BMAX <= min(VG["max_molality"], VS["max_molality"])
bs = np.linspace(0, BMAX, 81)
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    # math text in Arial: STIX glyphs lack a Unicode map and fail PDF/UA-2
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
fig, ax = plt.subplots(figsize=(3.25, 2.6))
ax.plot(bs, KF_W * bs, color=SLATEB, lw=0.8, ls=(0, (1.2, 1.6)))
ax.plot(bs, 2 * KF_W * bs, color=SLATEB, lw=0.8, ls=(0, (1.2, 1.6)))
ax.plot(bs, [dT_nacl(b) for b in bs], color=GARNET, lw=1.5, ls="-")
ax.plot(bs, [dT_suc(b) for b in bs], color=BLUE, lw=1.5, ls=(0, (5, 2)))
ax.plot(bs, [dT_glu(b) for b in bs], color=DGOLD, lw=1.5, ls=(0, (6, 2, 1.5, 2)))
ax.text(0.92, dT_nacl(0.92) - 0.3, "NaCl", color=GARNET, ha="left", va="top", fontsize=8)
# sugar labels at the right-hand ends of their curves, outside the axes, so that no dotted line
# runs between a label and its curve
ax.text(BMAX + 0.04, dT_suc(BMAX), "sucrose", color=BLUE, ha="left", va="center", fontsize=8,
        clip_on=False)
ax.text(BMAX + 0.04, dT_glu(BMAX), "glucose", color=DGOLD, ha="left", va="center", fontsize=8,
        clip_on=False)
ax.text(1.72, 2 * KF_W * 1.72 + 0.3, "$2K_\\mathrm{f}b$", color=SLATEB, ha="right", va="bottom",
        fontsize=8)
ax.text(1.97, KF_W * 1.97 - 0.3, "$K_\\mathrm{f}b$", color=SLATEB, ha="right", va="top", fontsize=8)
YMAX = 8.0
ax.set_xlim(0, BMAX)
ax.set_ylim(0, YMAX)
ax.set_xlabel("Molality of solute, $b_\\mathrm{B}$/(mol kg$^{-1}$)")
ax.set_ylabel("Freezing-point depression, $\\Delta T$/K")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch07_03_freezing." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch07_03_freezing.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Molality/(mol kg-1)", "Glucose, depression/K", "Sucrose, depression/K",
                "NaCl, depression/K", "Kf b/K", "2 Kf b/K"])
    for b in np.arange(0, BMAX + 1e-9, 0.1):
        w.writerow([f"{b:.1f}", f"{dT_glu(b):.3f}", f"{dT_suc(b):.3f}", f"{dT_nacl(b):.3f}",
                    f"{KF_W * b:.3f}", f"{2 * KF_W * b:.3f}"])
val.add("s73-fig-bmax", dec(BMAX, 1))
val.add("s73-fig-alt", (
    "Graph of freezing-point depression against molality: glucose and sucrose follow one line at "
    "low molality, sodium chloride nearly twice as steep."))
val.add("s73-fig-long", (
    f"The horizontal axis shows the molality of the solute from 0 to {BMAX:.0f} moles per kilogram "
    f"of water, the vertical axis the freezing-point depression from 0 to {YMAX:.0f} K. Two dotted "
    f"straight lines from the origin are the dilute-solution results for one particle per formula "
    f"unit, slope {sig(KF_W, 3)} kelvin kilograms per mole, and for two particles, twice as steep. The "
    f"dash-dot curve for glucose and the dashed curve for sucrose lie on the lower line at low "
    f"molality, {sig(dT_glu(MC_B), 3)} and {sig(dT_suc(MC_B), 3)} K at {MC_B:.1f} moles per "
    f"kilogram, and both bend above it as the molality grows, sucrose more strongly: at "
    f"{BMAX:.0f} moles per kilogram they reach {sig(dT_glu(BMAX), 3)} and {sig(dT_suc(BMAX), 3)} K "
    f"against {sig(KF_W * BMAX, 3)} K on the line. The solid curve for sodium chloride, estimated from "
    f"measurements on its solutions at {HW_TC} °C, runs a little below the upper line at every "
    f"molality,{sig(dT_nacl(MC_B), 3)} K at {MC_B:.1f} moles per kilogram and "
    f"{sig(dT_nacl(BMAX), 3)} K at {BMAX:.0f} moles per kilogram, against {sig(2 * KF_W * BMAX, 3)} K "
    f"on the line."))

# ---------------------------------------------------------------------------------------
# Osmosis: units, blood plasma, the van 't Hoff equation for seawater
# ---------------------------------------------------------------------------------------
RHO_W = species("H2O", "liquid_states_1bar")
rho298 = [row for row in RHO_W if abs(row["T"] - 298.15) < 1e-9][0]["rho"]   # mol L-1
VM_W = 1e-3 / rho298                                   # m3 mol-1
RHO_MASS = rho298 * MA                                 # kg L-1
val.add("s73-Lm3", "1000")
val.add("s73-rho", sig(RHO_MASS, 3))                   # 0.997 kg L-1
val.add("s73-Vm-w", sig(VM_W * 1e6, 4))                # 18.07 cm3 mol-1
bp = MAT["blood_plasma"]["osmolality_normal"]["value"]
T_BODY_C = MAT["human_body"]["temperature_normal"]["value"]
T_BODY = f(dec(TC0 + T_BODY_C, 0))                     # 37 degC -> 310 K (decimals of the input)
b_bl = (bp["low"] + bp["high"]) / 2 / 1e3              # mol kg-1, middle of the normal range
# density of water at body temperature (WebBook, 310.15 K, 1 bar)
rb = species("H2O", "liquid_density_body_temperature")
assert abs(rb["T"] - (TC0 + T_BODY_C)) < 1e-9
RHO_BODY = rb["rho"] * MA                              # kg L-1
val.add("s73-rho-body", sig(RHO_BODY, 3))              # 0.993 kg L-1
c_bl = f(sig(b_bl, 3)) * f(sig(RHO_BODY, 3))           # mol L-1
Pi_bl = f(sig(c_bl, 3)) * 1e3 * f(sig(R, 5)) * T_BODY  # Pa
val.add("s73-bl-lo", f"{bp['low']}")
val.add("s73-bl-hi", f"{bp['high']}")
val.add("s73-bl-b", sig(b_bl, 3))                      # 0.285 mol kg-1
val.add("s73-bl-c", sig(c_bl, 3))                      # 0.284 mol L-1
val.add("s73-bl-cm3", dec(f(sig(c_bl, 3)) * 1e3, 0))   # 284 mol m-3
val.add("s73-bl-TC", f"{T_BODY_C}")
val.add("s73-bl-T", dec(T_BODY, 0))
val.add("s73-bl-Pi", sig(Pi_bl / 1e5, 3))              # 7.32 bar
val.add("s73-bl-dTf", sig(KF_P * f(sig(b_bl, 3)), 3))   # K, freezing-point depression of plasma
val.add("s73-rho-m3", dec(f(sig(RHO_MASS, 3)) * 1e3, 0))   # 997 kg m-3
val.add("s73-bl-h", sig(f(sig(Pi_bl / 1e5, 3)) * 1e5 / (f(sig(RHO_BODY, 3)) * 1e3 * GN), 3))  # m of water
val.add("s73-atm", "1")
val.add("s73-p1-pc", "1")
val.add("s73-bl-Pi-atm", sig(f(sig(Pi_bl / 1e5, 3)) * 1e5 / ATM, 2))   # about 7.2 atm

# seawater osmotic pressure at 25 degC: van 't Hoff with the particle molality, and the value
# derived from measurements (Millero's osmotic coefficient)
SW_TC = 25                                             # degC, the registry entry's conditions string
assert f"{SW_TC} degC" in SW["osmotic_coefficient_millero"]["conditions"]
T_SW = TC0 + SW_TC
X = SUMM / 2
phi_sw = sum(c * X**i for i, c in enumerate(om["phi"]))
lnaw = -0.018 * phi_sw * SUMM                          # registry Eq. 2 (0.018 for M_w)
Pi_meas = -R * T_SW / VM_W * lnaw                      # Pa
c_sw = B_SW * f(sig(RHO_MASS, 3))                      # mol L-1 of particles
Pi_vh = f(sig(c_sw, 4)) * 1e3 * f(sig(R, 5)) * f(dec(T_SW, 0))
val.add("s73-sw-TC", f"{SW_TC}")
val.add("s73-sw-T", dec(T_SW, 0))
val.add("s73-sw-c", sig(c_sw, 4))                      # 1.158 mol L-1
val.add("s73-sw-Pi-vh", sig(Pi_vh / 1e5, 3))           # 28.7 bar
val.add("s73-sw-Pi", sig(Pi_meas / 1e5, 3))            # 25.9 bar
val.add("s73-sw-over", sig((f(sig(Pi_vh / 1e5, 3)) / f(sig(Pi_meas / 1e5, 3)) - 1) * 100, 2))
PI_SW = f(sig(Pi_meas / 1e5, 3))                       # bar, printed
fpr = SW["swro_feed_pressure"]["value"]
val.add("s73-ro-plo", f"{fpr['low']}")
val.add("s73-ro-phi", f"{fpr['high']}")
val.add("s73-barm3", "100")                            # 1 bar m3 = 10^5 J = 100 kJ
E_min_MJ = PI_SW * 1e5 * 1.0 / 1e6                     # MJ per m3
KWH_MJ = 3.6                                           # 1 kWh = 3.6 MJ (exact)
val.add("s73-kwh", "3.6")
val.add("s73-ro-Emin-MJ", sig(E_min_MJ, 3))            # 2.59
val.add("s73-ro-Emin", sig(f(sig(E_min_MJ, 3)) / KWH_MJ, 3))   # 0.719 kWh m-3
se = SW["swro_specific_energy"]["value"]
val.add("s73-ro-Elo", f"{se['low']}")
val.add("s73-ro-Ehi", f"{se['high']}")
val.add("s73-ro-Ebest", f"{se['best']}")
val.add("s73-ro-Eratio", sig(se["best"] / f(sig(f(sig(E_min_MJ, 3)) / KWH_MJ, 3)), 1))   # about 4
REC = SW["swro_recovery_single_pass"]["value"] / 100
val.add("s73-ro-rec", f"{SW['swro_recovery_single_pass']['value']}")
val.add("s73-ro-Pibrine", sig(PI_SW / (1 - REC), 3))   # 51.8 bar

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E7.2 molar mass from the freezing point in cyclohexane
e2_mB, e2_mA, e2_dT = 0.250, 20.0, 2.00                # g, g, K (inputs)
val.add("s73-e2-mB", "0.250")
val.add("s73-e2-mA", "20.0")
val.add("s73-e2-mAkg", "0.0200")
val.add("s73-e2-dT", "2.00")
KF_CY_P = f(sig(KF_CY, 3))
e2_b = e2_dT / KF_CY_P
e2_n = f(sig(e2_b, 3)) * e2_mA / 1e3
e2_M = e2_mB / f(sig(e2_n, 3))
val.add("s73-e2-b", sig(e2_b, 3))
val.add("s73-e2-n", sig(e2_n * 1e3, 3))                # mmol
val.add("s73-e2-M", sig(e2_M, 3))
val.add("s73-e2-bz", sig(f(sig(KF_BZ, 3)) * f(sig(e2_b, 3)), 3))
val.add("s73-e2-w", sig(KF_P * f(sig(e2_b, 3)), 3))

# E7.3 salted cooking water (amount of salt: an input chosen here)
e3_m, e3_w = 10.0, 1.00                                 # g NaCl, kg water
M_NACL = species("NaCl", "molar_mass")
val.add("s73-e3-m", "10.0")
val.add("s73-e3-w", "1.00")
val.add("s73-M-nacl", sig(M_NACL, 5))                  # 58.443
e3_b = e3_m / f(sig(M_NACL, 5)) / e3_w
val.add("s73-e3-b", sig(e3_b, 3))                      # 0.171
val.add("s73-e3-bi", sig(2 * f(sig(e3_b, 3)), 3))      # 0.342
e3_dT = KB_P * f(sig(2 * f(sig(e3_b, 3)), 3))
val.add("s73-e3-dT", sig(e3_dT, 3))                    # 0.175 K

# E7.4 road-salt brine: how much NaCl keeps it liquid down to 5.00 K below 273.15 K (input chosen
# here, well above the eutectic)
e4_dT = 5.00
val.add("s73-e4-dT", "5.00")
val.add("s73-e4-2Kf", sig(2 * KF_P, 3))                # 3.72 K kg mol-1
e4_b = e4_dT / f(sig(2 * KF_P, 3))                     # mol kg-1 of NaCl
val.add("s73-e4-b", sig(e4_b, 3))                      # 1.34
e4_m = f(sig(e4_b, 3)) * f(sig(M_NACL, 5))             # g per kg of water
val.add("s73-e4-m", sig(e4_m, 3))                      # 78.3 g
val.add("s73-e4-T", dec(f(dec(TF_W, 2)) - e4_dT, 2))   # 268.15 K
# the molality at which the figure's salt curve (an estimate) reaches the same depression
lo4, hi4 = 0.5, 2.0
for _ in range(60):
    mid = 0.5 * (lo4 + hi4)
    if dT_nacl(mid) < e4_dT:
        lo4 = mid
    else:
        hi4 = mid
val.add("s73-e4-bfig", sig(lo4, 2))                    # about 1.4 mol kg-1

# E7.5 isotonic saline at body temperature
sal = MAT["isotonic_saline"]
e5_rho = sal["nacl_mass_concentration"]["value"]       # g L-1
val.add("s73-e5-rho", dec(e5_rho, 1))
e5_c = e5_rho / f(sig(M_NACL, 5))
val.add("s73-e5-c", sig(e5_c, 3))                      # 0.154 mol L-1
e5_ci = 2 * f(sig(e5_c, 3))
val.add("s73-e5-ci", sig(e5_ci, 3))                    # 0.308 mol L-1
val.add("s73-e5-cim3", dec(f(sig(e5_ci, 3)) * 1e3, 0))  # 308 mol m-3
val.add("s73-e5-osm", f"{sal['osmolarity_calc']['value']}")
e5_Pi = f(sig(e5_ci, 3)) * 1e3 * f(sig(R, 5)) * T_BODY
val.add("s73-e5-Pi", sig(e5_Pi / 1e5, 3))              # 7.94 bar
val.add("s73-e5-ratio", sig((f(sig(e5_Pi / 1e5, 3)) / f(sig(Pi_bl / 1e5, 3)) - 1) * 100, 1))
# shortfall of the figure's salt estimate below the ideal count at the saline's NaCl content
# (dilute: mol L-1 taken as mol kg-1)
e5_short = (1 - dT_nacl(f(sig(e5_c, 3))) / (2 * KF_W * f(sig(e5_c, 3)))) * 100
val.add("s73-e5-short", sig(e5_short, 1))

# E7.6 lysozyme by osmometry
M_LYS = species("lysozyme", "molar_mass")             # g mol-1
e6_rho, e6_T = 20.0, TC0 + 25                          # g L-1, K
e6_Pi_true = e6_rho / M_LYS * 1e3 * R * e6_T          # Pa: the "measured" pressure of the exercise
val.add("s73-e6-rho", "20.0")
val.add("s73-e6-Pi", sig(e6_Pi_true / 1e3, 3))         # kPa
e6_c = f(sig(e6_Pi_true / 1e3, 3)) * 1e3 / (f(sig(R, 5)) * f(dec(e6_T, 0)))   # mol m-3
val.add("s73-e6-c", sig(e6_c, 3))                      # mol m-3
val.add("s73-e6-PiPa", dec(f(sig(e6_Pi_true / 1e3, 3)) * 1e3, 0))   # 3460 Pa
val.add("s73-e6-cL", sig(f(sig(e6_c, 3)) / 1e3, 3))   # mol L-1
e6_M = e6_rho / (f(sig(e6_c, 3)) / 1e3)               # g mol-1
val.add("s73-e6-M", sig(e6_M, 3))                      # 14300 (siunitx adds the comma)
val.add("s73-e6-Mreg", sig(M_LYS, 3))
e6_b = f(sig(e6_c, 3)) / 1e3 / f(sig(RHO_MASS, 3))    # mol kg-1
val.add("s73-e6-b", sig(e6_b * 1e3, 3))                # mmol kg-1
val.add("s73-e6-dTf", sig(KF_P * f(sig(e6_b * 1e3, 3)), 3))   # mK
e6_h = f(sig(e6_Pi_true / 1e3, 3)) * 1e3 / (f(sig(RHO_MASS, 3)) * 1e3 * GN)
val.add("s73-gn", sig(GN, 4))
val.add("s73-e6-h", sig(e6_h * 100, 3))                # cm of water

# E7.7 (Math skill) ln(1 - x) for seawater
e7_x = B_SW * f(sig(MA, 4)) / (1 + B_SW * f(sig(MA, 4)))
val.add("s73-e7-nBnA", sig(B_SW * f(sig(MA, 4)), 4))
val.add("s73-e7-x", sig(e7_x, 4))                      # 0.02049
e7_ln = math.log(1 - f(sig(e7_x, 4)))
val.add("s73-e7-ln", sig(-e7_ln, 4))                   # 0.02070
val.add("s73-e7-err", sig((f(sig(-e7_ln, 4)) - f(sig(e7_x, 4))) / f(sig(-e7_ln, 4)) * 100, 2))
val.add("s73-e7-half", sig(f(sig(e7_x, 4)) / 2 * 100, 2))

# P7.1 sucrose: exact boiling point against the dilute-solution result (ideal solution)
p1_b = [0.5, 1.0, 2.0, 3.0]


def bp_exact(b):
    xB = b * MA / (1 + b * MA)
    inv = 1 / TB_W + R * math.log(1 - xB) / DVAP_W
    return 1 / inv - TB_W, xB


for i, b in enumerate(p1_b, 1):
    dTx, xB = bp_exact(b)
    dTa = KB_W * b
    val.add(f"s73-p1-b{i}", dec(b, 1))
    val.add(f"s73-p1-x{i}", sig(xB, 4))
    val.add(f"s73-p1-ex{i}", sig(dTx, 4))
    val.add(f"s73-p1-ap{i}", sig(dTa, 4))
    val.add(f"s73-p1-d{i}", sig((f(sig(dTa, 4)) - f(sig(dTx, 4))) / f(sig(dTx, 4)) * 100, 2))
# molality where the two part by 1 percent (bisection)
lo, hi = 0.5, 3.0
for _ in range(60):
    mid = 0.5 * (lo + hi)
    dTx, _x = bp_exact(mid)
    if (KB_W * mid - dTx) / dTx * 100 < 1.0:
        lo = mid
    else:
        hi = mid
val.add("s73-p1-b1pc", sig(lo, 2))
val.add("s73-p1-ln1", sig(-math.log(1 - bp_exact(1.0)[1]), 4))
val.add("s73-p1-Kb4", sig(KB_W, 4))
val.add("s73-p1-Tb", dec(TB_W, 4))
val.add("s73-p1-dvap", sig(DVAP_W, 5))

# P7.2 least energy of reverse osmosis at the plants' largest recovery
p2_fac = math.log(1 / (1 - REC)) / REC
val.add("s73-p2-fac", sig(p2_fac, 3))                  # 1.39 (2 ln 2)
val.add("s73-p2-ln2", sig(math.log(2), 3))
p2_P = PI_SW * f(sig(p2_fac, 3))
val.add("s73-p2-P", sig(p2_P, 3))                      # bar
p2_MJ = f(sig(p2_P, 3)) * 1e5 / 1e6
val.add("s73-p2-MJ", sig(p2_MJ, 3))
val.add("s73-p2-kWh", sig(f(sig(p2_MJ, 3)) / KWH_MJ, 3))

val.write()

print("K_f water %.4f (dfusH %.2f J/mol), K_b %.4f (dvapH %.1f, Tb %.4f)" % (KF_W, DFUS_W, KB_W, DVAP_W, TB_W))
print("benzene Kf %.3f Kb %.3f; cyclohexane Kf %.3f" % (KF_BZ, KB_BZ, KF_CY))
print("seawater sum m %.5f, dT ideal %.4f, measured %.4f; phi %.5f Pi meas %.3f bar, vH %.3f bar" % (
    SUMM, KF_W * SUMM, -TF_SW_C, phi_sw, Pi_meas / 1e5, Pi_vh / 1e5))
for b in (0.1, 0.3, 0.5, 1.0, 2.0):
    print("b %.1f glu %.4f suc %.4f nacl %.4f  Kf b %.4f" % (b, dT_glu(b), dT_suc(b), dT_nacl(b), KF_W * b))
print("blood c %.4f Pi %.3f bar; saline %.3f bar; lysozyme Pi %.1f Pa" % (c_bl, Pi_bl / 1e5, e5_Pi / 1e5, e6_Pi_true))
print("P1 1%% crossing at b = %.3f" % lo)
for k, v in val.items:
    if not k.startswith("s73-fig-"):
        print(k, v)
