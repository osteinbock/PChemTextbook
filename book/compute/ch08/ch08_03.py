"""Section 8.3 Equilibria in solution and in biochemistry: every number, both figures and the
exercises.

Writes compute/out/ch08_03.tex (values for the text, boxes, exercises, solutions, alt text and long
descriptions) and figures/ch08_03_fractions.{pdf,svg,csv}, figures/ch08_03_agcl.{pdf,svg,csv}.

Registry values used (registry/data.json):
  CODATA Key Values at 298.15 K (dHf, S) of H+(aq) (zero by convention), OH-(aq), H2O(l), Ag+(aq),
    Cl-(aq), AgCl(cr), H2PO4-(aq), HPO4^2-(aq);
  Goldberg et al. (2002) measured ionization constants: acetic acid, ammonium ion, phosphate
    (species.<acid>.ionization_goldberg);
  IAPWS R11-24 formulation for pKw (species.H2O.pKw_formula_iapws), evaluated at 298.15 K and 1 bar
    with the WebBook density (species.H2O.liquid_states_1bar); registry flag N3: pKw for Kb comes
    from the formula, not from the two-decimal table;
  the Debye-Hueckel slope of water A = 3 A_phi/ln 10 from species.H2O.debye_huckel_A_phi_fernandez
    (0.50977, printed as 0.510; the older Hamer-Wu 0.5108 rounds to 0.511, a difference that does
    not change any printed result here by more than one unit in the last place, checked below);
  the measured mean activity coefficient of NaCl at 0.01 mol/kg (species.NaCl.activity_osmotic_hamer_wu);
  IUBMB-IUPAC (1994) transformed formation Gibbs energies and enthalpies at pH 7, pMg 3,
    I = 0.25 M of ATP, ADP, Pi, H2O, glucose and glucose 6-phosphate;
  materials.blood_acid_base (Siggaard-Andersen; added by this section) and
    materials.erythrocyte_nucleotides (Dudzinska et al. 2018; added by this section);
  standards: T_conventional, T_celsius_zero, atm, torr_per_atm; R = k_B N_A.

Chapter rule (packet section 2): a standard reaction Gibbs energy at 298.15 K is printed to
0.01 kJ/mol, K is computed from the printed value and printed to two significant figures, pKa and
pH to two decimals. Printed results are computed from the printed inputs (asserted below).
RT ln 10 at 298.15 K is printed to four figures, 5.708 kJ/mol, and every pK in the section divides
by that printed number. Input conditions (concentrations, molalities, the acid load, the lowered
pCO2) are chosen here, once, and reach the text through \\val.
"""
import csv
import math
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"
GOLDB = "#E7DCC4"

R = gas_constant()                                     # J K-1 mol-1
T0 = DATA["standards"]["T_conventional"]["value"]      # 298.15 K
T_ZERO = DATA["standards"]["T_celsius_zero"]["value"]  # 273.15 K
ATM = DATA["standards"]["atm"]["value"]                # Pa
TORR = DATA["standards"]["torr_per_atm"]["value"]      # Torr per atm
MAT = DATA["materials"]


def fx(x, n):
    """x rounded half-up to n decimals, as a string."""
    q = Decimal(1).scaleb(-n)
    return f"{Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP):f}"


def fl(s):
    return float(s)


def mant_exp(x, n=2):
    """Mantissa (n significant figures) and exponent strings for scientific notation."""
    e = math.floor(math.log10(abs(x)))
    m = sig(x / 10 ** e, n)
    if float(m) >= 10:                                 # 9.97 -> 10 carries to the next decade
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def sci_val(x, n=2):
    m, e = mant_exp(x, n)
    return float(m) * 10 ** int(e)


def words(s):
    return "minus " + s[1:] if s.startswith("-") else s


val = Values("ch08_03")
add = val.add

# ---------------------------------------------------------------------------------------
# Temperatures and the Math note
# ---------------------------------------------------------------------------------------
add("s83-T", f"{T0:.2f}")
T_BODY_C = 37                                          # degC, body temperature (input, no decimals)
T_BODY = round(T_BODY_C + T_ZERO)                      # 310 K: keeps the decimals of its input
add("s83-tbody-c", f"{T_BODY_C}")
add("s83-Tbody", f"{T_BODY}")
LN10 = math.log(10)
add("s83-ln10", fx(LN10, 3))
# chapter editor (flag C3): three figures, as Sections 5.4 and 8.1 print RT ln 10 (5.71)
RTLN10_S = sig(R * T0 * LN10 / 1000, 3)                # 5.71 kJ/mol
RTLN10 = fl(RTLN10_S)
add("s83-RTln10", RTLN10_S)
RT0 = R * T0 / 1000                                    # kJ/mol
RT0_S = fx(RT0, 3)                                     # 2.479
add("s83-RT", RT0_S)
add("s83-cstd", "1")                                   # c° = 1 mol/L (definition; flag C21)


def pk_from_dg(dg_s):
    """pK (two decimals) from a printed dG (kJ/mol) divided by the printed RT ln 10."""
    return fx(fl(dg_s) / RTLN10, 2)


def k_from_dg(dg_s):
    """K = exp(-dG/RT) from the printed dG, two significant figures (mantissa, exponent)."""
    return mant_exp(math.exp(-fl(dg_s) * 1000 / (R * T0)), 2)


# ---------------------------------------------------------------------------------------
# Acid constants: acetic acid (measured), phosphate pair from CODATA formation values
# ---------------------------------------------------------------------------------------
ac = species("C2H4O2", "ionization_goldberg")
ac_pKa = fx(ac["pK"], 2)                               # 4.76, measured
# registry consistency (dG_r against pK), with the unrounded RT ln 10
assert fx(ac["dG_r"] * 1000 / (R * T0 * LN10), 2) == ac_pKa == "4.76", (ac_pKa, ac["dG_r"])
# editor (flag style S2, pedagogy P12): the text translates the measured pKa into dG, so dG is
# computed from the printed pKa and the printed RT ln 10 (4.76 x 5.708 = 27.17, three figures)
ac_dG = sig(fl(ac_pKa) * RTLN10, 3)                    # 27.2
add("s83-ac-dG", ac_dG)
add("s83-ac-pKa", ac_pKa)
m, e = mant_exp(10 ** -fl(ac_pKa))
add("s83-ac-Ka-m", m)
add("s83-ac-Ka-e", e[1:])                              # exponent magnitude; minus in the source

ph_dH = species("HPO4^2-", "dHf_298_aq") - species("H2PO4-", "dHf_298_aq")   # H+ adds zero
ph_dS = species("HPO4^2-", "S_298_aq") - species("H2PO4-", "S_298_aq")
ph_dG_full = ph_dH - T0 * ph_dS / 1000
ph_dG = fx(ph_dG_full, 2)                              # 41.17
ph_pKa = pk_from_dg(ph_dG)
ph_meas = [r for r in species("H3PO4", "ionization_goldberg") if r["reaction"].startswith("H2PO4-")][0]
add("s83-ph-H2PO4-H", fx(-species("H2PO4-", "dHf_298_aq"), 1))   # magnitude
add("s83-ph-HPO4-H", fx(-species("HPO4^2-", "dHf_298_aq"), 1))   # magnitude
add("s83-ph-H2PO4-S", fx(species("H2PO4-", "S_298_aq"), 1))
add("s83-ph-HPO4-S", fx(-species("HPO4^2-", "S_298_aq"), 1))   # magnitude; negative
assert species("HPO4^2-", "S_298_aq") < 0 < species("H2PO4-", "S_298_aq")
add("s83-ph-dH", fx(ph_dH, 1))
add("s83-ph-dS", fx(ph_dS, 1))
add("s83-ph-dG", ph_dG)
add("s83-ph-pKa", ph_pKa)
add("s83-ph-pKa-meas", fx(ph_meas["pK"], 2))
unc = float(DATA["species"]["H2PO4-"]["dHf_298_aq"]["uncertainty"].replace("±", "").strip())
add("s83-ph-unc", fx(unc, 1))
add("s83-ph-unc-pk", fx(unc / RTLN10, 2))
assert fx(fl(fx(ph_dH, 1)) - T0 * fl(fx(ph_dS, 1)) / 1000, 2) == ph_dG   # printed inputs give printed dG

# ---------------------------------------------------------------------------------------
# pH and the activity coefficient; the Debye-Hueckel slope
# ---------------------------------------------------------------------------------------
aphi = [r for r in species("H2O", "debye_huckel_A_phi_fernandez") if abs(r["T"] - 298.144) < 1e-6][0]
A_DH = 3 * aphi["A_phi"] / LN10                        # 0.50977 (kg/mol)^1/2
A_S = sig(A_DH, 3)                                     # 0.510
A = fl(A_S)
add("s83-A", A_S)
I_PH = 0.0100                                          # mol/kg, chosen background ionic strength
add("s83-I", f"{I_PH:.4f}")
add("s83-sqrtI", f"{math.sqrt(I_PH):.3f}")
lg = -A * math.sqrt(I_PH)                              # log10 gamma, |z| = 1
add("s83-loggam", fx(-lg, 4))                          # 0.0510, magnitude
gam = 10 ** fl(fx(lg, 4))
add("s83-gam", fx(gam, 3))                             # 0.889
add("s83-ph-shift", fx(-lg, 2))                        # 0.05 pH units

# ---------------------------------------------------------------------------------------
# Quick example: Kw from CODATA, against the IAPWS formulation
# ---------------------------------------------------------------------------------------
w_Hl = species("H2O", "dHf_298_l")
w_Hoh = species("OH-", "dHf_298_aq")
w_Sl = species("H2O", "S_298_l")
w_Soh = species("OH-", "S_298_aq")
w_dH = w_Hoh - w_Hl                                    # 55.815
w_dS = w_Soh - w_Sl                                    # -80.85
add("s83-w-Hl", fx(-w_Hl, 3))                          # magnitudes, signs in the source;
add("s83-w-Hoh", fx(-w_Hoh, 3))                        # decimals as CODATA prints them
add("s83-w-Sl", fx(w_Sl, 2))                           # (-285.830, -230.015, 69.95, -10.90)
add("s83-w-Soh", fx(-w_Soh, 2))
add("s83-w-dH", fx(w_dH, 3))
add("s83-w-dS", fx(-w_dS, 2))                          # magnitude
w_dG = fx(fl(fx(w_dH, 3)) - T0 * fl(fx(w_dS, 2)) / 1000, 2)
assert w_dG == fx(w_dH - T0 * w_dS / 1000, 2) == "79.92", w_dG
add("s83-w-dG", w_dG)
kw_m, kw_e = k_from_dg(w_dG)                           # 1.0e-14
add("s83-w-Kw-m", kw_m)
add("s83-w-Kw-e", kw_e[1:])
w_pKw = pk_from_dg(w_dG)                               # 14.00
add("s83-w-pKw", w_pKw)
add("s83-w-pH", fx(fl(w_pKw) / 2, 2))
assert fx(fl(w_pKw) / 2, 2) == "7.00"


def pkw_iapws(T, rho):
    """IAPWS R11-24 (Bandura-Lvov, revised): pKw at T/K and mass density rho/(g cm-3)."""
    c = species("H2O", "pKw_formula_iapws")
    n, Mw = c["n"], c["Mw"]
    Q = rho * math.exp(c["alpha0"] + c["alpha1"] / T + c["alpha2"] / T ** 2 * rho ** (2 / 3))
    g = c["pKwG_coefficients"]
    pkg = g[0] + g[1] / T + g[2] / T ** 2 + g[3] / T ** 3
    return (-2 * n * (math.log10(1 + Q) - Q / (Q + 1) * rho * (c["beta0"] + c["beta1"] / T
            + c["beta2"] * rho)) + pkg + 2 * math.log10(Mw / 1000))


for chk in species("H2O", "pKw_formula_iapws")["check_values"]:
    assert abs(pkw_iapws(chk["T"], chk["rho"]) - chk["pKw"]) < 2e-6, chk
row = [r for r in species("H2O", "liquid_states_1bar") if abs(r["T"] - T0) < 1e-6][0]
rho298 = row["rho"] * species("H2O", "pKw_formula_iapws")["Mw"] / 1000   # g cm-3
pKw_meas = pkw_iapws(T0, rho298)                       # 13.9944
add("s83-w-pKw-meas", fx(pKw_meas, 2))                 # 13.99
add("s83-w-pH-meas", fx(pKw_meas / 2, 2))              # 7.00

# ---------------------------------------------------------------------------------------
# Weak acid: acetic acid at a chosen concentration, the small-ionization estimate and its check
# ---------------------------------------------------------------------------------------
WA_C = 0.100                                           # mol/L
add("s83-wa-c", f"{WA_C:.3f}")
add("s83-wa-logc", fx(-math.log10(WA_C), 3))           # 1.000
wa_pH = fx(0.5 * (fl(ac_pKa) - math.log10(WA_C)), 2)   # 2.88
add("s83-wa-pH", wa_pH)
wa_x = 10 ** -fl(wa_pH)
m, e = mant_exp(wa_x, 2)                               # two decimals of a pH: two figures
add("s83-wa-x-m", m)
add("s83-wa-x-e", e[1:])
add("s83-wa-ratio", sig(100 * float(m) * 10 ** int(e) / WA_C, 2))   # percent
# exact quadratic, for the note only (8.4 owns it): x^2 + Ka x - Ka c = 0
Ka_ac = 10 ** -fl(ac_pKa)
x_ex = (-Ka_ac + math.sqrt(Ka_ac ** 2 + 4 * Ka_ac * WA_C)) / 2
assert fx(-math.log10(x_ex), 2) == wa_pH or abs(-math.log10(x_ex) - fl(wa_pH)) < 0.006

# activity coefficients in the weak acid: a_H+ = (Ka c)^1/2 is unchanged, the ionized amount x
# rises by 1/gamma (I = x, limiting law)
wa_I = float(m) * 10 ** int(e)
wa_gam = 10 ** (-A * math.sqrt(wa_I))
add("s83-wa-gam", fx(wa_gam, 3))                       # 0.958
add("s83-wa-xrise", sig(100 * (1 / fl(fx(wa_gam, 3)) - 1), 2))   # percent

# entropy and enthalpy of ionization: -T dS dominates
ac_dH = ac["dH_r"]
add("s83-ac-dH", fx(-ac_dH, 2))                        # magnitude, 0.41 (negative)
assert ac_dH < 0
add("s83-ac-TS", fx(fl(ac_dG) - ac_dH, 1))             # -T dS = dG - dH, 27.6
# the ammonium ion, for contrast (flags science S1, pedagogy P2): its ionization creates no new
# charge, and the enthalpy supplies nearly all of dG
nh_r = species("NH3", "ionization_goldberg")
add("s83-nh-dH", fx(nh_r["dH_r"], 2))                  # 51.95
assert nh_r["dH_r"] / nh_r["dG_r"] > 0.95
add("s83-ph-TS", fx(fl(ph_dG) - fl(fx(ph_dH, 1)), 2))  # 37.57

# a buffer at work: equal amounts of acetic acid and acetate, then a strong acid added
BF_C, BF_ADD = 0.100, 0.0100                           # mol/L
add("s83-bf-c", f"{BF_C:.3f}")
add("s83-bf-add", f"{BF_ADD:.4f}")
add("s83-bf-ha", f"{BF_C + BF_ADD:.3f}")
add("s83-bf-a", f"{BF_C - BF_ADD:.3f}")
bf_ratio = fx((BF_C - BF_ADD) / (BF_C + BF_ADD), 3)    # 0.818
add("s83-bf-ratio", bf_ratio)
add("s83-bf-pH", fx(fl(ac_pKa) + math.log10(fl(bf_ratio)), 2))    # 4.67
add("s83-bf-water", fx(-math.log10(BF_ADD), 2))        # 2.00

# buffer fractions at pKa +- 1
add("s83-buf-frac", sig(100 / 11, 2))                  # 9.1 percent
add("s83-buf-ratio", "10")

# ---------------------------------------------------------------------------------------
# Figure 1: fractions of acetic acid and acetate against pH (activity coefficients set to 1)
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
pKa = fl(ac_pKa)
PH0, PH1 = 2.0, 8.0
phs = [PH0 + 0.1 * i for i in range(int(round((PH1 - PH0) / 0.1)) + 1)]
fA = [1 / (1 + 10 ** (pKa - p)) for p in phs]          # acetate
fHA = [1 - a for a in fA]
fig, ax = plt.subplots(figsize=(3.25, 2.3))
ax.axvspan(pKa - 1, pKa + 1, color=GOLDB, lw=0)
ax.axvline(pKa, ymin=0.12, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.axhline(0.5, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot(phs, fHA, color=GARNET, lw=1.4, ls="-")
ax.plot(phs, fA, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.text(2.2, 0.90, "acetic acid", color=GARNET, ha="left", va="center")
ax.text(7.8, 0.90, "acetate", color=BLUE, ha="right", va="center")
ax.text(pKa, 0.03, f"p$K_\\mathrm{{a}}$ = {ac_pKa}", color=SLATE, ha="center", va="bottom")
ax.text(pKa, 1.035, "buffer range", color=SLATE, ha="center", va="bottom")
ax.set_xlim(PH0, PH1)
ax.set_ylim(0, 1.0)
ax.set_xlabel("pH")
ax.set_ylabel("Fraction of the acid in each form")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch08_03_fractions." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch08_03_fractions.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["pH", "Fraction as acetic acid", "Fraction as acetate"])
    for p, a, b in zip(phs, fHA, fA):
        w.writerow([f"{p:.1f}", f"{a:.4f}", f"{b:.4f}"])
add("s83-f1-ph0", f"{PH0:.0f}")
add("s83-f1-ph1", f"{PH1:.0f}")
add("s83-f1-lo", fx(pKa - 1, 2))
add("s83-f1-hi", fx(pKa + 1, 2))
f_at = lambda p: 1 / (1 + 10 ** (pKa - p))                # noqa: E731
add("s83-f1-a2", fx(100 * f_at(PH0), 2))                # percent acetate at pH 2
add("s83-f1-a8", fx(100 * f_at(PH1), 2))                # percent acetate at pH 8
add("s83-f1-alt", (
    "Graph against pH: the fractions of acetic acid and acetate cross at one half at "
    f"pH {ac_pKa}, and each pH unit changes their ratio tenfold."))
assert len(val.items[-1][1]) <= 150
add("s83-f1-long", (
    f"Two curves on a pH axis from {PH0:.0f} to {PH1:.0f} and a fraction axis from 0 to 1. The "
    "fraction present as acetic acid, a solid line, starts near 1 at low pH and falls in an S-shaped "
    "curve; the fraction present as acetate, a dashed line, rises as its mirror image. The two cross "
    f"at one half at pH {ac_pKa}, the pKa, marked by a dotted vertical line, with a dotted horizontal "
    f"line at one half. A shaded band from pH {fx(pKa - 1, 2)} to {fx(pKa + 1, 2)} marks the buffer "
    f"range; at its edges the minor form makes up {sig(100 / 11, 2)} percent. At pH {PH0:.0f} only "
    f"{fx(100 * f_at(PH0), 2)} percent is acetate, and at pH {PH1:.0f} only "
    f"{fx(100 - 100 * f_at(PH1), 2)} percent remains acetic acid."))

# ---------------------------------------------------------------------------------------
# In practice: the bicarbonate buffer of blood
# ---------------------------------------------------------------------------------------
BL = MAT["blood_acid_base"]
bl_pK = fx(BL["henderson_hasselbalch_pK"]["value"], 2)           # 6.10
bl_alpha_kPa = fx(BL["co2_solubility_coefficient"]["value_kPa"], 2)   # 0.23
refp = BL["reference_point"]["value"]
bl_p = fx(refp["pCO2_kPa"], 2)                                   # 5.33
bl_pmm = f"{refp['pCO2_mmHg']:.0f}"                              # 40
bl_hco3 = fx(refp["cHCO3_mmol_per_L"], 1)                        # 24.5
mmHg_Pa = ATM / TORR                                             # Pa per mmHg (= Torr to 1e-7)
assert abs(refp["pCO2_mmHg"] * mmHg_Pa / 1000 - refp["pCO2_kPa"]) < 0.005
add("s83-bl-pK", bl_pK)
add("s83-bl-alpha", bl_alpha_kPa)
add("s83-bl-p", bl_p)
add("s83-bl-pmm", bl_pmm)
add("s83-bl-mmHg", sig(mmHg_Pa, 4))                              # 133.3 Pa
add("s83-bl-hco3", bl_hco3)
add("s83-bl-tc", fx(refp["t_degC"], 0))
# editor (flag numbers N2): the coefficient 0.23 has two figures, so [CO2] and the ratios print
# to two figures, and each pH follows from the printed ratio
bl_co2 = sig(fl(bl_alpha_kPa) * fl(bl_p), 2)                    # 1.2 mmol/L
add("s83-bl-co2", bl_co2)
bl_ratio = sig(fl(bl_hco3) / fl(bl_co2), 2)                      # 20
add("s83-bl-ratio", bl_ratio)
bl_pH = fx(fl(bl_pK) + math.log10(fl(bl_ratio)), 2)
assert bl_pH == fx(fl(bl_pK) + math.log10(fl(bl_hco3) / (fl(bl_alpha_kPa) * fl(bl_p))), 2) == "7.40"
add("s83-bl-pH", bl_pH)
add("s83-bl-log", fx(math.log10(fl(bl_ratio)), 2))
rng = BL["reference_ranges_arterial"]["value"]
add("s83-bl-pHlo", fx(min(r["pH_low"] for r in rng), 2))
add("s83-bl-pHhi", fx(max(r["pH_high"] for r in rng), 2))
BL_P2 = 4.00                                                     # kPa, chosen lower pCO2
add("s83-bl-p2", f"{BL_P2:.2f}")
add("s83-bl-p2mm", f"{BL_P2 * 1000 / mmHg_Pa:.0f}")
bl_co2b = sig(fl(bl_alpha_kPa) * BL_P2, 2)                        # 0.92
add("s83-bl-co2b", bl_co2b)
bl_pH2 = fx(fl(bl_pK) + math.log10(fl(bl_hco3) / fl(bl_co2b)), 2)
add("s83-bl-pH2", bl_pH2)
add("s83-bl-ratio2", fx(fl(bl_hco3) / fl(bl_co2b), 1))

# ---------------------------------------------------------------------------------------
# Solubility product of AgCl and the Worked example
# ---------------------------------------------------------------------------------------
sp_dH = species("Ag+", "dHf_298_aq") + species("Cl-", "dHf_298_aq") - species("AgCl", "dHf_298_s")
sp_dS = species("Ag+", "S_298_aq") + species("Cl-", "S_298_aq") - species("AgCl", "S_298_s")
add("s83-sp-Hag", fx(species("Ag+", "dHf_298_aq"), 2))
add("s83-sp-Hcl", fx(-species("Cl-", "dHf_298_aq"), 2))
add("s83-sp-Hagcl", fx(-species("AgCl", "dHf_298_s"), 2))
add("s83-sp-Sag", fx(species("Ag+", "S_298_aq"), 2))   # entropies (flag pedagogy P11)
add("s83-sp-Scl", fx(species("Cl-", "S_298_aq"), 2))
add("s83-sp-Sagcl", fx(species("AgCl", "S_298_s"), 2))
assert fx(sum(fl(fx(species(k, p), 2)) * s for k, p, s in (("Ag+", "S_298_aq", 1),
          ("Cl-", "S_298_aq", 1), ("AgCl", "S_298_s", -1))), 2) == fx(sp_dS, 2)
add("s83-sp-dH", fx(sp_dH, 2))                         # 65.72
add("s83-sp-dS", fx(sp_dS, 2))                         # 33.80
sp_dG = fx(fl(fx(sp_dH, 2)) - T0 * fl(fx(sp_dS, 2)) / 1000, 2)
assert sp_dG == fx(sp_dH - T0 * sp_dS / 1000, 2) == "55.64"
add("s83-sp-dG", sp_dG)
ksp_m, ksp_e = k_from_dg(sp_dG)                        # 1.8e-10
KSP = float(ksp_m) * 10 ** int(ksp_e)
add("s83-sp-Ksp-m", ksp_m)
add("s83-sp-Ksp-e", ksp_e[1:])
add("s83-sp-pKsp", pk_from_dg(sp_dG))
# (a) pure water
s0 = math.sqrt(KSP)
s0_m, s0_e = mant_exp(s0, 2)                           # 1.3e-5 mol/kg
add("s83-we-s0-m", s0_m)
add("s83-we-s0-e", s0_e[1:])
lg0 = -A * math.sqrt(s0)
add("s83-we-gam0", fx(10 ** lg0, 3))                   # 0.998
# (b) inert salt KNO3 at 0.0100 mol/kg; (c) NaCl at the same molality
B_SALT = 0.0100                                        # mol/kg
add("s83-we-b", f"{B_SALT:.4f}")
assert abs(B_SALT - I_PH) < 1e-12                       # same ionic strength as the pH example
gam_s = fx(gam, 3)                                     # 0.889
gam2 = fx(fl(gam_s) ** 2, 3)                           # 0.790
add("s83-we-gam2", gam2)
s1 = float(s0_m) * 10 ** int(s0_e) / fl(gam_s)
s1_m, s1_e = mant_exp(s1, 2)
add("s83-we-s1-m", s1_m)
add("s83-we-s1-e", s1_e[1:])
add("s83-we-rise", sig(100 * (1 / fl(gam_s) - 1), 2))  # 12 percent
add("s83-we-Ishare", sig(100 * s1 / B_SALT, 2))        # dissolved AgCl's share of I, percent
s2 = KSP / (fl(gam2) * B_SALT)
s2_m, s2_e = mant_exp(s2, 2)
add("s83-we-s2-m", s2_m)
add("s83-we-s2-e", s2_e[1:])
add("s83-we-fall", sig((float(s0_m) * 10 ** int(s0_e)) / (float(s2_m) * 10 ** int(s2_e)), 1))
# measured gamma of NaCl at the same molality (Hamer and Wu)
nacl = [r for r in species("NaCl", "activity_osmotic_hamer_wu") if abs(r["m"] - B_SALT) < 1e-9][0]
add("s83-we-gam-meas", fx(nacl["gamma_pm"], 3))
# v2 (PC-105, D36): chloride complexes AgCl(aq) and AgCl2-(aq), neglected in the Example, with the
# WATEQ4F formation constants (registry species.AgCl.log_beta1_aq_wateq4f, log_beta2_aq_wateq4f).
# With unit activity coefficient for the neutral AgCl(aq) and gamma(AgCl2-) = gamma(+-):
#   b(AgCl(aq))/b° = beta1 Ksp,   b(AgCl2-)/b° = beta2 Ksp b(Cl-)/b°
beta1 = 10 ** species("AgCl", "log_beta1_aq_wateq4f")
beta2 = 10 ** species("AgCl", "log_beta2_aq_wateq4f")
tot_nacl = s2 + beta1 * KSP + beta2 * KSP * B_SALT        # total dissolved silver in 0.0100 NaCl
tot_pure = s0 + beta1 * KSP + beta2 * KSP * s0           # in pure water (chloride from AgCl only)
add("s83-cx-ratio", sig(tot_nacl / s2, 1))               # about 30 times the free ion
add("s83-cx-fall", sig(tot_pure / tot_nacl, 1))          # the total falls about 20-fold
assert 20 < tot_nacl / s2 < 40 and 15 < tot_pure / tot_nacl < 25
# Your turn: MgSO4 at a quarter of the molality gives the same ionic strength
B_MG = 0.00250
add("s83-yt-b", f"{B_MG:.5f}")
I_MG = 0.5 * (B_MG * 4 + B_MG * 4)
assert abs(I_MG - B_SALT) < 1e-12
add("s83-yt-I", f"{I_MG:.4f}")
# the Hamer-Wu slope gives the same printed results (checked)
g_hw = 10 ** (-species("H2O", "debye_huckel_A_hamer_wu") * math.sqrt(B_SALT))
assert abs(g_hw - fl(gam_s)) < 0.0015

# ---------------------------------------------------------------------------------------
# Figure 2: solubility of AgCl against the molality of added KNO3 and of added NaCl
# ---------------------------------------------------------------------------------------
def solub(b, common):
    """Solubility of AgCl (mol/kg) with b mol/kg of an added 1:1 salt; I includes the AgCl."""
    s = math.sqrt(KSP)
    for _ in range(200):
        g = 10 ** (-A_DH * math.sqrt(b + s))
        if common:
            s_new = (-b + math.sqrt(b * b + 4 * KSP / g ** 2)) / 2
        else:
            s_new = math.sqrt(KSP) / g
        if abs(s_new - s) < 1e-16:
            break
        s = s_new
    return s


bs = [0.0001 * i for i in range(0, 101)]               # 0 to 0.0100 mol/kg
sK = [solub(b, False) for b in bs]
sN = [solub(b, True) for b in bs]
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.plot([1000 * b for b in bs], sK, color=GARNET, lw=1.4, ls="-")
ax.plot([1000 * b for b in bs], sN, color=BLUE, lw=1.4, ls=(0, (5, 2)))
# editor (flag build B4): the pure-water solubility as an open circle at zero added salt, drawn
# over both curves, instead of a dotted line that the KNO3 curve hid
ax.plot([0], [math.sqrt(KSP)], ls="none", marker="o", ms=5, mfc="white", mec=SLATE, mew=0.9,
        zorder=5, clip_on=False)
ax.set_yscale("log")
ax.set_xlim(-0.3, 10)
ax.set_ylim(1e-8, 1e-4)
ax.text(9.8, sK[-1] * 1.35, "with KNO$_3$ (inert ions)", color=GARNET, ha="right", va="bottom")
ax.text(3.0, 1.3e-7, "with NaCl (common ion)", color=BLUE, ha="left", va="bottom")
ax.annotate("pure water", xy=(0.1, math.sqrt(KSP) * 1.15), xytext=(1.2, 4.5e-5), color=SLATE,
            ha="left", va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6,
                                                    shrinkA=1, shrinkB=2))
ax.set_xlabel("Molality of added salt, $b$/(mmol kg$^{-1}$)")
ax.set_ylabel("Free Ag$^{+}$ molality, $b_{\\mathrm{Ag}^{+}}$/(mol kg$^{-1}$)")   # v2 (PC-105)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch08_03_agcl." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch08_03_agcl.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Molality of added salt/(mmol kg-1)", "Free Ag+ with KNO3/(mol kg-1)",
                "Free Ag+ with NaCl/(mol kg-1)"])
    for b, a, c in zip(bs, sK, sN):
        w.writerow([f"{1000 * b:.1f}", f"{a:.4e}", f"{c:.4e}"])
f2_hi, f2_hi_e = mant_exp(sK[-1], 2)
f2_lo, f2_lo_e = mant_exp(sN[-1], 2)
f2_one, f2_one_e = mant_exp(solub(0.001, True), 2)
F2_B1, F2_B2 = 1, 10                                   # mmol/kg, the two points read off
assert abs(bs[-1] * 1000 - F2_B2) < 1e-9
add("s83-f2-bmax", "10")
add("s83-f2-hi-m", f2_hi)
add("s83-f2-lo-m", f2_lo)
add("s83-f2-one-m", f2_one)
f2_fall = sig(s0 / sN[-1], 1)
add("s83-f2-fall", f2_fall)
add("s83-f2-alt", ("Graph of free silver-ion molality over AgCl, logarithmic axis: added potassium nitrate "
                   f"raises it slightly, sodium chloride lowers it about {f2_fall}-fold."))
assert len(val.items[-1][1]) <= 150
assert 300 < s0 / sN[-1] < 3000
add("s83-f2-long", (
    f"Two curves against the molality of added salt, from 0 to {F2_B2} millimoles per kilogram, with "
    "the molality of free silver ion over solid silver chloride, chloride complexes neglected, on a "
    "logarithmic axis from 10 to the minus 8 to 10 to the minus 4 moles per kilogram. Both start at "
    "the value in pure water, "
    f"{s0_m} times 10 to the minus {s0_e[1:]} moles per kilogram, marked by an open circle at zero "
    "added salt. With potassium nitrate, a solid line, the molality rises slowly and reaches "
    f"{f2_hi} times 10 to the minus {f2_hi_e[1:]} moles per kilogram at {F2_B2} millimoles per "
    "kilogram. With sodium chloride, a dashed line, it falls steeply at first, to "
    f"{f2_one} times 10 to the minus {f2_one_e[1:]} at {F2_B1} millimole per kilogram, and then more "
    f"slowly, to {f2_lo} times 10 to the minus {f2_lo_e[1:]} at {F2_B2} millimoles per kilogram."))
assert abs(solub(F2_B1 / 1000, True) / sN[F2_B1 * 10] - 1) < 1e-9
assert f"{int(s0_e[1:])}" == "5"

# ---------------------------------------------------------------------------------------
# Coupled reactions and the biochemical standard state (IUBMB-IUPAC Table III)
# ---------------------------------------------------------------------------------------
gp = {k: species(k, "dGf_prime_298_aq") for k in ("ATP", "ADP", "Pi", "Glc", "Glc6P")}
gp["H2O"] = species("H2O", "dGf_prime_298_l")
cond = DATA["species"]["ATP"]["dGf_prime_298_aq"]["conditions"]
assert "pH = 7" in cond and "pMg = 3" in cond and "I = 0.25 M" in cond, cond
add("s83-pmg", "3")                                    # conditions of IUBMB-IUPAC Table III
add("s83-tab-I", "0.25")                               # mol/L, same table
hp = {k: species(k, "dHf_prime_298_aq") for k in ("ATP", "ADP", "Pi")}
hp["H2O"] = species("H2O", "dHf_prime_298_l")
for k, v in gp.items():
    add(f"s83-gf-{k.lower()}", fx(-v, 2))              # magnitudes; all negative
atp_dG = fx(gp["ADP"] + gp["Pi"] - gp["ATP"] - gp["H2O"], 2)       # -32.49
glc_dG = fx(gp["Glc6P"] + gp["H2O"] - gp["Glc"] - gp["Pi"], 2)     # +11.60
cpl_dG = fx(gp["Glc6P"] + gp["ADP"] - gp["Glc"] - gp["ATP"], 2)    # -20.89
assert fx(fl(atp_dG) + fl(glc_dG), 2) == cpl_dG
add("s83-atp-dG", fx(-fl(atp_dG), 2))
add("s83-glc-dG", glc_dG)
add("s83-cpl-dG", fx(-fl(cpl_dG), 2))
for key, dg in (("atp", atp_dG), ("glc", glc_dG), ("cpl", cpl_dG)):
    m, e = k_from_dg(dg)
    add(f"s83-{key}-K-m", m)
    add(f"s83-{key}-K-e", e.lstrip("-"))
assert k_from_dg(glc_dG)[1].startswith("-") and not k_from_dg(atp_dG)[1].startswith("-")
add("s83-prime-7", fx(7 * RTLN10, 2))                  # 39.97 kJ/mol per proton
assert fx(7 * RTLN10, 2) == "39.97"
add("s83-prime-ph", "7")

# Misconception: ATP hydrolysis in human red blood cells (venous blood, at rest)
EN = MAT["erythrocyte_nucleotides"]["atp_adp_pi_rest_sedentary"]["value"]
c_atp = EN["ATP_umol_per_L"] / 1000                    # mmol/L
c_adp = EN["ADP_umol_per_L"] / 1000
c_pi = EN["Pi_mmol_per_L"]
add("s83-mc-atp", fx(c_atp, 2))                        # 1.73 mmol/L
add("s83-mc-adp", fx(c_adp, 3))                        # 0.240
add("s83-mc-pi", fx(c_pi, 2))                          # 1.11
# coupling at red-cell concentrations: equilibrium ratio [Glc6P]/[Glc] without and with ATP
kg = k_from_dg(glc_dG)
kc = k_from_dg(cpl_dG)
r_noatp = float(kg[0]) * 10 ** int(kg[1]) * fl(fx(c_pi, 2)) * 1e-3
m, e = mant_exp(r_noatp, 2)
add("s83-cp-r1-m", m)
add("s83-cp-r1-e", e[1:])
add("s83-cp-atpadp", fx(fl(fx(c_atp, 2)) / fl(fx(c_adp, 3)), 2))   # 7.21
r_atp = float(kc[0]) * 10 ** int(kc[1]) * fl(fx(c_atp, 2)) / fl(fx(c_adp, 3))
m, e = mant_exp(r_atp, 2)
add("s83-cp-r2-m", m)
add("s83-cp-r2-e", e)
Q = (fl(fx(c_adp, 3)) * 1e-3) * (fl(fx(c_pi, 2)) * 1e-3) / (fl(fx(c_atp, 2)) * 1e-3)
q_m, q_e = mant_exp(Q, 3)
add("s83-mc-Q-m", q_m)
add("s83-mc-Q-e", q_e[1:])
lnQ = math.log(float(q_m) * 10 ** int(q_e))
add("s83-mc-lnQ", fx(-lnQ, 2))                         # 8.78, magnitude
rtlnq = fx(fl(RT0_S) * fl(fx(lnQ, 2)), 2)              # -21.77
add("s83-mc-RTlnQ", fx(-fl(rtlnq), 2))
mc_dG = fx(fl(atp_dG) + fl(rtlnq), 2)
add("s83-mc-dG", fx(-fl(mc_dG), 2))                    # 54.26
assert abs(fl(mc_dG) - (fl(atp_dG) + RT0 * math.log(c_adp * c_pi / c_atp * 1e-3))) < 0.02
# distance from equilibrium, Q/K'
K_atp = math.exp(-fl(atp_dG) * 1000 / (R * T0))
k_m = float(k_from_dg(atp_dG)[0]) * 10 ** int(k_from_dg(atp_dG)[1])
qk_m, qk_e = mant_exp(float(q_m) * 10 ** int(q_e) / k_m, 1)
add("s83-mc-QK-m", qk_m)
add("s83-mc-QK-e", qk_e[1:])
# at body temperature, 310 K: dG'° from dH'° and dS'° = (dH'° - dG'°)/T, and RT ln Q at 310 K
# editor (flag pedagogy P6): every step printed, each from the printed values before it
atp_dH = fx(hp["ADP"] + hp["Pi"] - hp["ATP"] - hp["H2O"], 2)    # -30.88
atp_dS = fx((fl(atp_dH) - fl(atp_dG)) * 1000 / T0, 2)          # 5.40 J/(K mol)
dG310 = fx(fl(atp_dH) - T_BODY * fl(atp_dS) / 1000, 2)          # -32.55
RT310 = fx(R * T_BODY / 1000, 3)                                # 2.577
mc310 = fx(fl(dG310) - fl(RT310) * fl(fx(-lnQ, 2)), 2)          # -55.18
assert abs(fl(mc310) - (fl(dG310) + R * T_BODY / 1000 * math.log(Q))) < 0.02
assert fl(atp_dH) < 0 < fl(atp_dS)
add("s83-mc-dH", fx(-fl(atp_dH), 2))                    # magnitude
add("s83-mc-dS", atp_dS)
add("s83-mc-dG310std", fx(-fl(dG310), 2))               # magnitude
add("s83-RT310", RT310)
add("s83-mc-dG310", fx(-fl(mc310), 2))                  # magnitude
add("s83-mc-ratio", sig(fl(mc_dG) / fl(atp_dG), 2))   # 1.7 times the standard value

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 ammonium ion: pKa and Ka from dG_r (Goldberg); dG difference of one pKa unit
nh = species("NH3", "ionization_goldberg")
e1_dG = fx(nh["dG_r"], 2)                              # 52.77
e1_pKa = pk_from_dg(e1_dG)                             # 9.24
add("s83-e1-dG", e1_dG)
add("s83-e1-pKa", e1_pKa)
add("s83-e1-quot", fx(fl(e1_dG) / RTLN10, 3))
m, e = k_from_dg(e1_dG)
add("s83-e1-Ka-m", m)
add("s83-e1-Ka-e", e[1:])
add("s83-e1-RTK", fx(fl(e1_dG) * 1000 / (R * T0), 2))   # dG/RT = 21.29
add("s83-e1-pKa-meas", fx(nh["pK"], 2))
add("s83-e1-step", RTLN10_S)
# E1(b), chapter editor (flag C23): the difference of the standard reaction Gibbs energies of the
# ammonium ion and acetic acid from their printed pKa values alone
e1_dpk = fx(fl(e1_pKa) - fl(ac_pKa), 2)                 # 4.48
add("s83-e1-dpk", e1_dpk)
add("s83-e1-ddG", sig(fl(e1_dpk) * RTLN10, 3))         # 25.6 kJ/mol
assert abs(fl(e1_dpk) * RTLN10 - (fl(e1_dG) - fl(ac_dG))) < 0.1
# E2 Kb of ammonia from Ka and Kw (flag N3: pKw from the IAPWS formula, 13.99)
e2_pKw = fx(pKw_meas, 2)
e2_pKb = fx(fl(e2_pKw) - fl(e1_pKa), 2)                # 4.75
add("s83-e2-pKw", e2_pKw)
add("s83-e2-pKb", e2_pKb)
m, e = mant_exp(10 ** -fl(e2_pKb), 2)
add("s83-e2-Kb-m", m)
add("s83-e2-Kb-e", e[1:])
# E3 pH of a 0.500 mol/L ammonia solution (editor, flag pedagogy P13: not the text's 0.100)
E3_C = 0.500
add("s83-e3-c", f"{E3_C:.3f}")
add("s83-e3-logc", fx(-math.log10(E3_C), 3))
e3_pOH = fx(0.5 * (fl(e2_pKb) - math.log10(E3_C)), 2)  # 2.88 (2.875 rounds half-up)
e3_pH = fx(fl(e2_pKw) - fl(e3_pOH), 2)
add("s83-e3-pOH", e3_pOH)
add("s83-e3-pH", e3_pH)
m, e = mant_exp(10 ** -fl(e3_pOH), 2)                  # two decimals of a pOH: two figures
add("s83-e3-x-m", m)
add("s83-e3-x-e", e[1:])
add("s83-e3-ratio", sig(100 * float(m) * 10 ** int(e) / E3_C, 2))
# E4 Kw at body temperature by the van 't Hoff equation (constant dH)
e4_dH = fx(w_dH, 3)                                    # 55.815 kJ/mol, as the Quick example (C20)
add("s83-e4-dH", e4_dH)
e4_inv = 1 / T_BODY - 1 / T0
add("s83-e4-inv-m", sig(-e4_inv * 1e4, 4))             # 1/T0 - 1/T in 1e-4 K-1
e4_arg = fl(e4_dH) * 1000 / R * (-e4_inv)              # ln(K2/K1), positive
add("s83-e4-arg", fx(e4_arg, 3))
add("s83-e4-fac", fx(math.exp(fl(fx(e4_arg, 3))), 2))
kw1 = float(kw_m) * 10 ** int(kw_e)
e4_kw = kw1 * fl(fx(math.exp(fl(fx(e4_arg, 3))), 2))
m, e = mant_exp(e4_kw, 2)
add("s83-e4-Kw-m", m)
add("s83-e4-Kw-e", e[1:])
e4_kwv = float(m) * 10 ** int(e)
e4_pH = fx(-0.5 * math.log10(e4_kwv), 2)
add("s83-e4-pH", e4_pH)
m, e = mant_exp(math.sqrt(e4_kwv), 2)
add("s83-e4-H-m", m)
add("s83-e4-H-e", e[1:])
add("s83-R", f"{R:.4f}")
# E-wash (editor, flag pedagogy P1): AgCl washed with a K2SO4 solution (salt effect, ionic strength
# with a doubly charged ion) and with a CaCl2 solution (common ion), limiting law, printed Ksp
WS_K2SO4 = 0.00200                                     # mol/kg, chosen
WS_CACL2 = 0.00100                                     # mol/kg, chosen
add("s83-ws-bk", f"{WS_K2SO4:.5f}")
add("s83-ws-bc", f"{WS_CACL2:.5f}")
ws_bK = 2 * WS_K2SO4                                   # K+ molality
add("s83-ws-bK", f"{ws_bK:.5f}")
ws_Ia = 0.5 * (ws_bK * 1 + WS_K2SO4 * 4)               # 0.00600
add("s83-ws-Ia", f"{ws_Ia:.5f}")
ws_sqa = sig(math.sqrt(ws_Ia), 3)                      # 0.0775
add("s83-ws-sqa", ws_sqa)
ws_lga = fx(A * fl(ws_sqa), 4)                         # 0.0395, magnitude
add("s83-ws-lga", ws_lga)
ws_ga = fx(10 ** -fl(ws_lga), 3)                       # 0.913
add("s83-ws-ga", ws_ga)
ws_sa = math.sqrt(KSP) / 10 ** (-A * math.sqrt(ws_Ia))  # v2 (D24, PC-031): unrounded gamma and s0
m, e = mant_exp(ws_sa, 2)
add("s83-ws-sa-m", m)
add("s83-ws-sa-e", e[1:])
# v2 (D24, PC-031): the pure-water value with a guard digit where (a) divides it by gamma
g_m, g_e = mant_exp(math.sqrt(KSP), 3)
add("s83-ws-s0g-m", g_m)                                # 1.34
assert g_e == s0_e
add("s83-ws-rise", sig(100 * (1 / fl(ws_ga) - 1), 2))  # percent above pure water
ws_bCl = 2 * WS_CACL2                                  # Cl- molality from CaCl2
add("s83-ws-bCl", f"{ws_bCl:.5f}")
ws_Ib = 0.5 * (WS_CACL2 * 4 + ws_bCl * 1)              # 0.00300
add("s83-ws-Ib", f"{ws_Ib:.5f}")
ws_sqb = sig(math.sqrt(ws_Ib), 3)                      # 0.0548
add("s83-ws-sqb", ws_sqb)
ws_lgb = fx(A * fl(ws_sqb), 4)                         # 0.0279
add("s83-ws-lgb", ws_lgb)
ws_gb = fx(10 ** -fl(ws_lgb), 3)                       # 0.938
add("s83-ws-gb", ws_gb)
ws_gb2 = fx(fl(ws_gb) ** 2, 3)                         # 0.880
add("s83-ws-gb2", ws_gb2)
ws_sb = KSP / (fl(ws_gb2) * ws_bCl)
m, e = mant_exp(ws_sb, 2)
add("s83-ws-sb-m", m)
add("s83-ws-sb-e", e[1:])
ws_sb_p = float(m) * 10 ** int(e)
add("s83-ws-fall", sig(float(s0_m) * 10 ** int(s0_e) / ws_sb_p, 2))
assert ws_sb_p < 0.01 * ws_bCl and ws_sa < 0.01 * ws_Ia  # the dissolved AgCl is negligible
assert ws_Ia < 0.01 and ws_Ib < 0.01                   # inside the limiting law's range (7.5)

# E5 ATP hydrolysis in red cells after exercise: Pi rises
pi2 = MAT["erythrocyte_nucleotides"]["pi_post_exercise_sedentary"]["value"]
add("s83-e5-pi2", fx(pi2, 2))
e5_ln = fx(math.log(fl(fx(pi2, 2)) / fl(fx(c_pi, 2))), 3)
add("s83-e5-ln", e5_ln)
e5_d = fx(fl(RT0_S) * fl(e5_ln), 2)
add("s83-e5-d", e5_d)
add("s83-e5-dG", fx(-(fl(mc_dG) + fl(e5_d)), 2))
add("s83-e5-rise", sig(100 * (fl(fx(pi2, 2)) / fl(fx(c_pi, 2)) - 1), 2))   # percent rise of Pi
add("s83-e5-pct", sig(100 * fl(e5_d) / -fl(mc_dG), 2))                     # percent change of dG'
# E6 number of ATP for a chosen endergonic step at the red-cell dG'
E6_DG = 80.0                                           # kJ/mol, chosen
add("s83-e6-dG", f"{E6_DG:.1f}")
add("s83-e6-ratio", fx(E6_DG / -fl(mc_dG), 2))
e6_n = math.ceil(E6_DG / -fl(mc_dG))
add("s83-e6-n", str(e6_n))
add("s83-e6-tot", fx(-(E6_DG + e6_n * fl(mc_dG)), 2))  # magnitude; the coupled sum is negative
assert E6_DG + e6_n * fl(mc_dG) < 0 < E6_DG + (e6_n - 1) * fl(mc_dG)
add("s83-e6-std", fx(E6_DG / -fl(atp_dG), 2))          # with the standard value instead
add("s83-e6-nstd", str(math.ceil(E6_DG / -fl(atp_dG))))
# P1 dG'° - dG° for a reaction releasing n protons, for ATP4- + H2O -> ADP3- + HPO4^2- + H+
add("s83-p1-n", "1")
add("s83-p1-d", fx(7 * RTLN10, 2))
# P2 an acid load on blood: lungs holding pCO2, and a closed system
P2_LOAD = 5.0                                          # mmol/L of fully ionized acid
add("s83-p2-load", f"{P2_LOAD:.1f}")
p2_hco3 = fx(fl(bl_hco3) - P2_LOAD, 1)
add("s83-p2-hco3", p2_hco3)
p2_ratioa = sig(fl(p2_hco3) / fl(bl_co2), 2)                    # 16
add("s83-p2-ratioa", p2_ratioa)
p2a = fx(fl(bl_pK) + math.log10(fl(p2_ratioa)), 2)
add("s83-p2-pHa", p2a)
p2_co2 = fx(fl(bl_co2) + P2_LOAD, 1)                             # 6.2: tenths, as 1.2 supports
add("s83-p2-co2", p2_co2)
p2_ratiob = sig(fl(p2_hco3) / fl(p2_co2), 2)                     # 3.1
add("s83-p2-ratiob", p2_ratiob)
p2b = fx(fl(bl_pK) + math.log10(fl(p2_ratiob)), 2)
add("s83-p2-pHb", p2b)
add("s83-p2-dpa", fx(fl(bl_pH) - fl(p2a), 2))
add("s83-p2-dpb", fx(fl(bl_pH) - fl(p2b), 2))

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1]
val.write()
for k, v in val.items:
    if not k.endswith(("-alt", "-long")):
        print(k, v)
