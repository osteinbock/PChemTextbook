"""Section 0.3 Estimates and approximations: every number, the figure, the practice items and
the challenges.

Writes compute/out/ch00_03.tex (values for the text, boxes, figure caption, alt text, long
description, practice items and solutions) and figures/ch00_03_pressure.{pdf,svg,csv}.

Registry values used (registry/data.json): constants.k_B and N_A (R = k_B N_A); the nitrogen
isotherm at 300 K (1 bar row); Franklin's pond (history and materials.franklin_pond_1774),
standards.acre, teaspoon_us, teaspoon_nutrition_label; Rayleigh's oil film (worked case and his
printed thickness); Pockels's trough; Fermi's Trinity memo and the DOE and Selby yields,
standards.ton_TNT; the cup on U.S. food labels and the density of liquid water at 298.15 K;
the U.S. Standard Atmosphere 1976 (T0, p0, the 1600 m table row), dry-air molar mass,
standards.g_n; the mass of the atmosphere (Trenberth and Smith) and the mean radius of the Earth
(NASA); the tidal volume of a quiet breath (OpenStax).

Registry check findings handled here (work/ch00/flags_registry.json):
  N1  Franklin's teaspoon: the text names the 5 mL teaspoon it assumes and prints "a few
      nanometers"; never 1 nm. P0.1 compares the U.S. teaspoon (4.929 mL).
  N4  characteristic height RT0/(M g): computed here with CODATA R (8.435 km), printed 8.43 km.
  N9  amount of air: total mass over the dry-air molar mass, three figures at most (1.78e20 mol).
  N10 Rayleigh's worked case recomputes to 1.62e-7 cm against his printed 1.63; the solution says so.
  N11 Trinity: the official 21 kt (DOE/NV-209) is the comparison; 24.8 kt is mentioned once.
Printed results follow from printed inputs: each chain below is computed from the rounded values
the text prints. Version 2: Franklin's area rounded to 2000 m2 (OS [097]); the tools for estimates
(OS [155], D32: geometric mean, dominant terms of the molar mass of dry air, scaling of droplets);
P0.15 becomes the breath-volume estimate (PC-217), and its Fermi yield keys are gone; the
conceptual item's bounds (D47); P0.17 computed from the unrounded x (D24, PC-031).
"""
import csv
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY, SLATE, SLATEB = ("#782F40", "#2E6DA4", "#946A00", "#1B3A5C",
                                            "#2C2A29", "#565554")

R = gas_constant()                                      # J K-1 mol-1
NA = const("N_A")
MAT = DATA["materials"]
STD = DATA["standards"]
HIS = DATA["history"]
val = Values("ch00_03")


def mant_exp(x, n):
    """Mantissa (n significant figures) and exponent of x, as two strings."""
    e = math.floor(math.log10(abs(x)))
    m = float(sig(x / 10 ** e, n))
    if m >= 10:                                         # 9.996 -> 10.0
        m, e = m / 10, e + 1
    return sig(m, n), str(e)


def sci(x, n):
    """x to n significant figures in siunitx e-notation (2.5e-9)."""
    m, e = mant_exp(x, n)
    return f"{m}e{e}"


def num(s):
    """A printed number back to a float (to compute from printed values)."""
    return float(s)


def comma(n):
    """An integer with thousands commas, for prose outside \\SI."""
    return f"{n:,}"


# numbers one to nine without a unit are spelled out in prose (style_guide.md §7)
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
         8: "eight", 9: "nine", 10: "ten"}

# the error limit of the linear approximations, chosen once (editor, N7)
THRESH = 0.01                                           # 1 percent, as a fraction
ONEPCT = sig(100 * THRESH, 1)                           # "1"


# ---------------------------------------------------------------------------------------
# Approximations made on purpose: nitrogen at 1 bar and 300 K against the ideal gas law
# ---------------------------------------------------------------------------------------
iso = DATA["species"]["N2"]["isotherm_300K"]
row = [r for r in iso["value"] if r["p"] == 1.0][0]
ig_T, ig_p = 300.0, 1.0                                 # K, bar (the registry row)
rho = row["rho"] * 1000                                 # mol m-3
R_EOS = DATA["species"]["N2"]["eos"]["R"]               # the R these data rest on (eos_R_note)
p_id = rho * R_EOS * ig_T                               # Pa, ideal-gas pressure at this density
ig_err = 100 * (p_id - ig_p * 1e5) / (ig_p * 1e5)      # percent, ideal gas law too high
val.add("s03-ig-T", f"{ig_T:.0f}")
val.add("s03-ig-p", f"{ig_p:.0f}")
val.add("s03-ig-err", sig(ig_err, 1))                   # 0.02
assert sig(ig_err, 1) == "0.02"

# ---------------------------------------------------------------------------------------
# Worked example: Franklin's oil on the pond (registry N1: a 5 mL teaspoon, named)
# ---------------------------------------------------------------------------------------
FR = MAT["franklin_pond_1774"]
fr_year = HIS["franklin-oil-pond-1774"]["year"]
val.add("s03-fr-year", str(fr_year))
val.add("s03-fr-date", "November 7, 1773")              # letter date, history.franklin-oil-pond-1774
assert "Nov. 7, 1773" in HIS["franklin-oil-pond-1774"]["statement"]
ACRE = STD["acre"]["value"]                             # m2
TSP = STD["teaspoon_nutrition_label"]["value"]          # mL
TSP_US = STD["teaspoon_us"]["value"]                    # mL
fr_area_exact = FR["calmed_area"]["value"] * ACRE       # m2, 2023.4
# v2 (OS [097]): Franklin's area is a guess, so the estimate rounds it to one figure, about
# 2000 m2 (v1 printed 2023 m2), before dividing; the example keeps one or two figures throughout
fr_area = float(sig(fr_area_exact, 1))                  # 2000 m2
val.add("s03-fr-acre", f"{ACRE:.1f}")                   # 4046.9 m2
val.add("s03-fr-A", f"{fr_area:.0f}")                   # 2000 m2
val.add("s03-fr-V", f"{TSP:.0f}")                       # 5 mL
fr_Vm3 = TSP * 1e-6
val.add("s03-fr-Vm3", sci(fr_Vm3, 1))                   # 5e-6 m3
fr_d = fr_Vm3 / fr_area                                 # m
val.add("s03-fr-d", sci(fr_d, 2))                       # 2.5e-9 m
val.add("s03-fr-dnm", sig(fr_d * 1e9, 2))               # 2.5 nm
# Rayleigh, for the comparison and the look back
RA = MAT["rayleigh_oil_film_1890"]
ra_d = RA["film_thickness_estimate"]["value"]
val.add("s03-ra-dnm", sig(ra_d * 1e9, 2))               # 1.6 nm, his printed result
val.add("s03-ra-year", str(HIS["rayleigh-oil-film-1890"]["year"]))
val.add("s03-ra-D", f"{RA['worked_case']['value']['bath_diameter_cm']:.0f}")   # 84 cm
# Pockels
PO = MAT["pockels_trough_1891"]
val.add("s03-po-year", str(HIS["pockels-trough-1891"]["year"]))
val.add("s03-po-date", "January 10, 1891")
val.add("s03-po-nature", "March 12, 1891")
assert "January 10, 1891" in HIS["pockels-trough-1891"]["statement"]
assert "March 12, 1891" in HIS["pockels-trough-1891"]["statement"]
val.add("s03-po-L", f"{PO['trough_dimensions']['value']['length_cm']:.0f}")      # 70 cm
val.add("s03-po-disk", f"{PO['disk_diameter']['value']:.0f}")                   # 6 mm

# Your turn: the molecules in a glass of water (a cup on a U.S. food label, 240 mL), from
# round, familiar inputs (editor, P11): about 1.0 g per mL and 18 g per mol
CUP = STD["cup_nutrition_label"]["value"]               # mL
RHO_W = DATA["species"]["H2O"]["liquid_density_isotherm_298K"]
rho_w = [r for r in RHO_W["value"] if r["p"] == 1.0][0]["rho"]       # mol L-1 at 298.15 K
M_W = DATA["species"]["H2O"]["molar_mass"]["value"]     # g mol-1
val.add("s03-yt-V", f"{CUP:.0f}")
yt_dens = sig(rho_w * M_W / 1000, 2)                    # g per mL, 1.0
yt_M = sig(M_W, 2)                                      # g per mol, 18
val.add("s03-yt-dens", yt_dens)
val.add("s03-yt-M", yt_M)
val.add("s03-NA", sci(NA, 4))                           # 6.022e23
yt_N = CUP * num(yt_dens) / num(yt_M) * num(sci(NA, 4))
val.add("s03-yt-N", sci(yt_N, 2))                       # 8.0e24

# ---------------------------------------------------------------------------------------
# Fermi at Trinity
# ---------------------------------------------------------------------------------------
TR = MAT["trinity_test"]
val.add("s03-fe-year", str(HIS["fermi-trinity-1945"]["year"]))
val.add("s03-fe-shift", f"{TR['fermi_paper_displacement']['value']:.1f}")   # 2.5 m
fe_dist_km = TR["fermi_distance"]["value"] * STD["mile"]["value"] / 1000
val.add("s03-fe-dist", sig(fe_dist_km, 2))              # 16 km ("about ten miles")
val.add("s03-fe-miles", WORDS[TR["fermi_distance"]["value"]])
fe_tons = TR["fermi_yield_estimate"]["value"]
val.add("s03-fe-tons", comma(int(fe_tons)))             # 10,000
fe_off = TR["yield_doe_nv209"]["value"]                 # kt
val.add("s03-fe-off", f"{fe_off:.0f}")                  # 21 kt
val.add("s03-fe-new", f"{TR['yield_selby_2021']['value']:.1f}")   # 24.8 kt
assert "(2021)" in TR["yield_selby_2021"]["source"]
val.add("s03-fe-reyear", "2021")                        # year of the Selby et al. reassessment
fe_pct = 100 * (fe_tons / 1000) / fe_off
val.add("s03-fe-pct", f"{fe_pct:.0f}")                  # 48 percent

# ---------------------------------------------------------------------------------------
# v2 (OS [155], D32): tools for estimates. Every value rounded once, from unrounded inputs.
# ---------------------------------------------------------------------------------------
# (a) bounds and the geometric mean: the period of a molecular vibration, 10-100 fs (the range
# Section 0.1 prints from the Nobel 1999 press release)
VIB = DATA["materials"]["femtochemistry"]["molecular_vibration_period_nobel1999"]["value"]
vb_lo, vb_hi = VIB                                      # 10, 100 fs
vb_gm = math.sqrt(vb_lo * vb_hi)                        # 31.6 fs
vb_am = (vb_lo + vb_hi) / 2                             # 55 fs
val.add("s03-gm-lo", f"{vb_lo}")
val.add("s03-gm-hi", f"{vb_hi}")
val.add("s03-gm-gm", sig(vb_gm, 2))                     # 32 fs
val.add("s03-gm-fac", sig(vb_hi / vb_gm, 2))            # 3.2, the same factor to either bound
assert sig(vb_hi / vb_gm, 2) == sig(vb_gm / vb_lo, 2)
val.add("s03-gm-am", sig(vb_am, 2))                     # 55 fs
val.add("s03-gm-amlo", sig(vb_am / vb_lo, 2))           # 5.5 times the lower bound
assert vb_hi / vb_am < 2                                # "within a factor of two of the upper"
# (b) the dominant terms: the molar mass of dry air, sum of x_i M_i (USSA 1976, Table 3)
COMP = {r["species"]: r["x"] for r in MAT["dry_air"]["composition"]["value"]}
MM = {g: DATA["species"][g]["molar_mass"]["value"] for g in ("N2", "O2", "Ar")}
dt_2 = COMP["N2"] * MM["N2"] + COMP["O2"] * MM["O2"]   # g/mol, the two largest terms
dt_3 = dt_2 + COMP["Ar"] * MM["Ar"]                     # with argon, the third
dt_full = MAT["dry_air"]["molar_mass"]["value"]          # 28.9644 g/mol
assert COMP["N2"] * MM["N2"] > COMP["O2"] * MM["O2"] > COMP["Ar"] * MM["Ar"] > max(
    x * DATA["species"][g]["molar_mass"]["value"] for g, x in COMP.items()
    if g in ("CO2",))
val.add("s03-dt-two", f"{dt_2:.2f}")                    # 28.58 g/mol
val.add("s03-dt-twopct", sig(100 * (dt_full - dt_2) / dt_full, 2))     # 1.3 percent short
val.add("s03-dt-threepct", sig(100 * (dt_full - dt_3) / dt_full, 1))   # 0.05 percent short
# (c) scaling: surface to volume of a sphere, 3/r; a drop of 1 mm radius split into droplets of
# 10 um radius (both chosen)
DR_R, DR_r = 1.0e-3, 10e-6                              # m
val.add("s03-dr-R", f"{DR_R * 1e3:.0f}")                # 1 mm
val.add("s03-dr-r", f"{DR_r * 1e6:.0f}")                # 10 um
val.add("s03-dr-nexp", f"{math.log10((DR_R / DR_r) ** 3):.0f}")   # 10^6 droplets
val.add("s03-dr-fac", f"{DR_R / DR_r:.0f}")             # surface multiplied by 100

# ---------------------------------------------------------------------------------------
# Straight lines near a point: the pressure of the air, at constant temperature
# ---------------------------------------------------------------------------------------
USSA = MAT["us_standard_atmosphere"]
T0 = USSA["T0"]["value"]                                # 288.15 K
P0 = USSA["p0"]["value"]                                # Pa
M_AIR = MAT["dry_air"]["molar_mass"]["value"] / 1000    # kg mol-1
G_EXACT = STD["g_n"]["value"]                          # 9.80665 m s-2 (defined)
assert abs(R * T0 / (M_AIR * G_EXACT) - 8434.66) < 0.5  # registry check N4 (unrounded M)
# g prints as 9.807 throughout Chapter 0, as Section 0.2 and Part I print it (chapter editor,
# flag C10); every chain below that uses g starts from the printed value.
G_S = sig(G_EXACT, 4)                                   # "9.807"
G = num(G_S)
val.add("s03-T0", f"{T0:.2f}")
Mair_s = f"{MAT['dry_air']['molar_mass']['value']:.2f}"  # 28.96 g/mol, as printed
val.add("s03-Mair", Mair_s)
# the characteristic height from the printed molar mass (editor, N2): 8.44 km. Chapter editor,
# flag C11: with the printed M = 28.96 g/mol (and R, T0, g as printed in Chapter 0) the length is
# 8.44 km; the registry's unrounded 28.9644 g/mol gives 8.43 km. The text prints 8.44 km, which
# follows from its printed inputs.
H = R * T0 / (num(Mair_s) / 1000 * G)                   # m
assert sig(num(f"{R:.3f}") * T0 / (num(Mair_s) / 1000 * G) / 1000, 3) == sig(H / 1000, 3)
val.add("s03-H", sig(H / 1000, 3))                      # 8.44 km
Hp = num(sig(H / 1000, 3)) * 1000                       # m, printed
val.add("s03-Hm", f"{sig(H / 1000, 3)}e3")              # m, the same length
STEP = 100.0                                            # m, the altitude step in the text, chosen
val.add("s03-step", f"{STEP:.0f}")
val.add("s03-per100", sig(100 * STEP / Hp, 2))          # 1.2 percent per 100 m
val.add("s03-per1pct", f"{Hp / 100:.0f}")               # m of climb per percent of pressure drop
val.add("s03-p0bar", f"{P0 / 1e5:.5f}")                 # 1.01325 bar
# the misconception: the ideal gas law's error for nitrogen at 1 bar equals the drop in air
# pressure over this height near the ground (straight line, p falls by h/H); from the printed
# one-figure error, so one figure (editor, N3/P8)
val.add("s03-ig-h", sig(num(sig(ig_err, 1)) / 100 * Hp, 1))   # about 2 m


def solve(f, lo, hi):
    """Root of f between lo and hi by bisection."""
    flo = f(lo)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if (f(mid) > 0) == (flo > 0):
            lo, flo = mid, f(mid)
        else:
            hi = mid
    return 0.5 * (lo + hi)


# relative errors (against the exact value) of the three linear approximations
def err_exp(x):
    return abs(math.exp(x) - (1 + x)) / math.exp(x)


def err_ln(x):
    return abs(math.log(1 + x) - x) / abs(math.log(1 + x))


def err_sin(t):
    return abs(t - math.sin(t)) / math.sin(t)


x_exp_pos = solve(lambda x: err_exp(x) - THRESH, 1e-6, 1.0)
x_exp_neg = solve(lambda x: err_exp(-x) - THRESH, 1e-6, 1.0)
x_ln_pos = solve(lambda x: err_ln(x) - THRESH, 1e-6, 0.5)
x_ln_neg = solve(lambda x: err_ln(-x) - THRESH, 1e-6, 0.5)
th_1 = solve(lambda t: err_sin(t) - THRESH, 1e-6, 1.0)
val.add("s03-lim-exp-pos", sig(x_exp_pos, 2))           # 0.15
val.add("s03-lim-exp-neg", sig(x_exp_neg, 2))           # 0.14
val.add("s03-lim-exp-rough", sig(math.sqrt(2 * THRESH), 2))   # 0.14 from x^2/2 = 0.01
val.add("s03-lim-ln", sig(x_ln_pos, 1))                 # 0.02
assert sig(x_ln_pos, 1) == sig(x_ln_neg, 1)
val.add("s03-lim-sin", sig(th_1, 2))                    # 0.24 rad
val.add("s03-lim-sin-deg", f"{math.degrees(th_1):.0f}")  # 14 degrees
val.add("s03-onepct", ONEPCT)                           # the 1 percent limit, by choice
val.add("s03-onehund", sig(THRESH, 1))                  # the same limit as a fraction
val.add("s03-twopct", sig(100 * x_ln_neg, 1))           # pressure drop of 2 percent (ln limit)
# the 1 percent altitude of the straight line for the pressure (argument -x)
h1 = x_exp_neg * Hp
val.add("s03-h1", sig(h1 / 1000, 2))                    # 1.1 km
# at 1600 m: straight line, exponential, standard atmosphere
row16 = [r for r in USSA["pressure_at_altitude"]["value"] if r["Z"] == 1600][0]
h16 = row16["Z"]
x16 = h16 / Hp
lin16, exp16, ussa16 = 1 - x16, math.exp(-x16), row16["P_over_P0"]
val.add("s03-h16", f"{h16:.0f}")
val.add("s03-x16", sig(x16, 2))
val.add("s03-lin16-pct", f"{100 * (1 - lin16 / exp16):.0f}")        # 2 percent low
assert f"{100 * (1 - lin16 / exp16):.0f}" == "2"
val.add("s03-ussa16-pct", sig(100 * (exp16 - ussa16) / ussa16, 1))  # 0.3 percent
val.add("s03-ussa16-p", f"{ussa16 * P0 / 1e5:.3f}")     # bar
val.add("s03-exp16-p", f"{exp16 * P0 / 1e5:.3f}")
val.add("s03-lin16-p", f"{lin16 * P0 / 1e5:.3f}")
# the pendulum: no data, only the angle

# ---------------------------------------------------------------------------------------
# Figure: pressure of the air against altitude, exponential and straight line
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
HMAX = 3.0                                              # km
hs = [i * 0.1 for i in range(int(HMAX * 10) + 1)]       # km
pe = [P0 / 1e5 * math.exp(-h * 1000 / Hp) for h in hs]   # bar
pl = [P0 / 1e5 * (1 - h * 1000 / Hp) for h in hs]
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.plot(hs, pe, color=GARNET, lw=1.4, ls="-")
ax.plot(hs, pl, color=BLUE, lw=1.4, ls=(0, (5, 2)))
p_h1 = P0 / 1e5 * (1 - h1 / Hp)
ax.plot([h1 / 1000], [p_h1], marker="o", ms=4.5, mfc="white", mec=BLUE, mew=1.1, ls="none")
ax.annotate(f"{sig(h1 / 1000, 2)} km: {ONEPCT} percent low", xy=(h1 / 1000, p_h1),
            xytext=(h1 / 1000 - 0.95, p_h1 - 0.15), color=SLATE, ha="left", va="top",
            arrowprops=dict(arrowstyle="-", color=SLATEB, lw=0.6))
ax.plot([h16 / 1000], [ussa16 * P0 / 1e5], marker="s", ms=4.5, color=DGOLD, ls="none")
ax.annotate("standard\natmosphere", xy=(h16 / 1000, ussa16 * P0 / 1e5),
            xytext=(h16 / 1000 + 0.35, ussa16 * P0 / 1e5 + 0.09), color=DGOLD, ha="left",
            va="bottom", arrowprops=dict(arrowstyle="-", color=DGOLD, lw=0.6))
ax.text(2.6, P0 / 1e5 * math.exp(-2600 / Hp) + 0.05, "exponential", color=GARNET,
        ha="center", va="bottom")
ax.text(2.2, P0 / 1e5 * (1 - 2200 / Hp) - 0.045, "straight line", color=BLUE, ha="center",
        va="top")
YMIN, YMAX = 0.6, 1.05                                  # bar, axis range (layout choice)
ax.set_xlim(0, HMAX)
ax.set_ylim(YMIN, YMAX)
ax.set_xlabel("Altitude, $h$/km")
ax.set_ylabel("Pressure, $p$/bar")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch00_03_pressure." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch00_03_pressure.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    # the two plotted markers are rows of their own, named in the last column (editor, B3)
    w.writerow(["Altitude/km", "Pressure, exponential/bar", "Pressure, straight line/bar",
                "Pressure, standard atmosphere/bar", "Marker"])
    rows = []
    for h, a, b in zip(hs, pe, pl):
        if abs(h * 1000 - h16) < 1e-6:                  # the standard atmosphere's row
            rows.append((h, f"{h:.1f}", f"{a:.4f}", f"{b:.4f}", f"{ussa16 * P0 / 1e5:.4f}",
                         "square, U.S. Standard Atmosphere"))
        else:
            rows.append((h, f"{h:.1f}", f"{a:.4f}", f"{b:.4f}", "", ""))
    rows.append((h1 / 1000, f"{h1 / 1000:.2f}", f"{P0 / 1e5 * math.exp(-h1 / Hp):.4f}",
                 f"{p_h1:.4f}", "", f"open circle, straight line {ONEPCT} percent low"))
    assert sum(1 for r in rows if r[5]) == 2
    for r in sorted(rows, key=lambda r: r[0]):
        w.writerow(r[1:])
val.add("s03-fig-hmax", f"{HMAX:.0f}")
val.add("s03-fig-pe3", f"{pe[-1]:.3f}")
val.add("s03-fig-pl3", f"{pl[-1]:.3f}")
val.add("s03-fig-ph1", f"{p_h1:.3f}")
val.add("s03-fig-alt", (
    "Graph of air pressure against altitude: near the ground the exponential and its straight "
    f"line agree; the line falls {ONEPCT} percent low at {sig(h1 / 1000, 2)} km."))
assert len(val.items[-1][1]) <= 150
val.add("s03-fig-long", (
    f"Two curves on an altitude axis from 0 to {HMAX:.0f} km and a pressure axis from {YMIN} to "
    f"{YMAX} bar. Both start at {P0 / 1e5:.3f} bar at the ground. The exponential pressure of an "
    f"isothermal atmosphere at {T0:.2f} K, a solid line, bends gently upward as it falls and "
    f"reaches {pe[-1]:.3f} bar at {HMAX:.0f} km. Its straight-line approximation, a dashed "
    f"line, falls at a constant slope and reaches {pl[-1]:.3f} bar there. An open circle on the "
    f"dashed line at {sig(h1 / 1000, 2)} km, {p_h1:.3f} bar, marks where the straight line lies "
    f"{ONEPCT} percent below "
    f"the exponential. A filled square at {h16:.0f} m marks the U.S. Standard Atmosphere, "
    f"{ussa16 * P0 / 1e5:.3f} bar, slightly below the exponential at {exp16 * P0 / 1e5:.3f} bar."))

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 Franklin's film with the U.S. teaspoon against the food-label teaspoon
p1_Vus = f"{TSP_US:.3f}"                                # 4.929 mL
val.add("s03-p1-Vus", p1_Vus)
val.add("s03-p1-Vusm3", f"{p1_Vus}e-6")                 # m3
val.add("s03-p1-Vlab", f"{TSP:.3f}")                    # 5.000 mL
A_pr = num(f"{fr_area:.0f}")
val.add("s03-p1-dus", sig(num(p1_Vus) * 1e-6 / A_pr * 1e9, 3))       # 2.44 nm
val.add("s03-p1-dlab", sig(TSP * 1e-6 / A_pr * 1e9, 3))              # 2.47 nm
val.add("s03-p1-pct", sig(100 * (1 - num(p1_Vus) / TSP), 2))         # 1.4 percent

# P2 Rayleigh's worked case (registry check N10)
WC = RA["worked_case"]["value"]
p2_m, p2_sg, p2_D = WC["oil_mass_mg"], WC["specific_gravity"], WC["bath_diameter_cm"]
val.add("s03-p2-m", f"{p2_m:.2f}")                      # 0.81 mg
val.add("s03-p2-sg", f"{p2_sg:.1f}")                    # 0.9
p2_V = (p2_m / 1000) / p2_sg                            # cm3
val.add("s03-p2-V", sci(p2_V, 2))                       # 9.0e-4 cm3
p2_A = math.pi * p2_D ** 2 / 4                          # cm2
val.add("s03-p2-A", f"{p2_A:.0f}")                      # 5542 cm2
p2_d = num(sci(p2_V, 2)) / num(f"{p2_A:.0f}")           # cm
val.add("s03-p2-d", sci(p2_d, 3))                       # 1.62e-7 cm
val.add("s03-p2-dnm", sig(p2_d * 1e7, 3))               # 1.62 nm
val.add("s03-p2-print", f"{WC['thickness_cm'] * 1e7:.2f}")   # 1.63, his printed value
val.add("s03-p2-printcm", f"{WC['thickness_cm'] * 1e7:.2f}e-7")
val.add("s03-p2-mg", sci(p2_m / 1000, 2))               # 8.1e-4 g
val.add("s03-p2-D", f"{p2_D:.0f}")
assert sig(p2_d * 1e7, 3) == "1.62"

# P3 v2 (PC-217, D32): the air a resting adult breathes in during one hour, from a chosen breath
# and breathing rate, in place of v1's Fermi yield conversion. The solution's choice: the
# registry's tidal volume and the middle of the registry's resting range of 12-18 per minute.
BRV = MAT["human_breathing"]["tidal_volume_openstax"]["value"]       # 500 mL
BRR = MAT["human_breathing"]["respiratory_rate_openstax"]["value"]   # [12, 18] per minute
br_rate = (BRR[0] + BRR[1]) / 2                         # 15 per minute, chosen
br_min = 60                                             # minutes in an hour (definition)
br_V = BRV / 1000 * br_rate * br_min                    # L per hour
val.add("s03-br-V", f"{BRV:.0f}")                       # 500 mL
val.add("s03-br-VL", f"{BRV / 1000:.3f}")               # 0.500 L
val.add("s03-br-lo", f"{BRR[0]}")
val.add("s03-br-hi", f"{BRR[1]}")
val.add("s03-br-rate", f"{br_rate:.0f}")                # 15 per minute
val.add("s03-br-min", f"{br_min}")
val.add("s03-br-L", sig(br_V, 2))                       # 450 L, two figures for an estimate
val.add("s03-br-m3", sig(br_V / 1000, 2))               # 0.45 m3
# Conceptual item (D47): bounds of one second and one day; arithmetic against geometric mean
CQ_LO, CQ_HI = 1, 24 * 60 * 60                          # s, chosen bounds; a day in seconds
cq_am = (CQ_LO + CQ_HI) / 2                             # 43,200 s, half a day
cq_gm = math.sqrt(CQ_LO * CQ_HI)                        # 294 s
val.add("s03-cq-lo", f"{CQ_LO}")
val.add("s03-cq-hi", comma(CQ_HI))                      # 86,400
val.add("s03-cq-am", comma(int(sig(cq_am, 3))))         # 43,200
val.add("s03-cq-gm", sig(cq_gm, 2))                     # 290 s
val.add("s03-cq-gmmin", f"{cq_gm / 60:.0f}")            # about 5 minutes
assert CQ_HI / cq_am < 2

# P4 the mass of the atmosphere from the pressure at sea level, and the amount of air
RE = MAT["earth"]["mean_radius_nasa"]["value"] * 1000   # m
val.add("s03-p4-RE", sci(RE, 4))                        # 6.371e6 m
val.add("s03-p4-p0", sci(P0, 6))                        # 1.01325e5 Pa
val.add("s03-gn", G_S)                                  # 9.807
p4_A = 4 * math.pi * num(sci(RE, 4)) ** 2
val.add("s03-p4-A", sci(p4_A, 4))                       # 5.101e14 m2
p4_F = P0 * num(sci(p4_A, 4))
val.add("s03-p4-F", sci(p4_F, 4))                       # N
p4_m = num(sci(p4_F, 4)) / G
val.add("s03-p4-m", sci(p4_m, 3))                       # 5.27e18 kg
M_ATM = MAT["earth_atmosphere"]["total_mass_trenberth"]["value"]
val.add("s03-p4-mreg", sci(M_ATM, 4))                   # 5.148e18 kg
val.add("s03-p4-pct", sig(100 * (num(sci(p4_m, 3)) / M_ATM - 1), 2))   # 2.4 percent
val.add("s03-p4-psurf", f"{MAT['earth_atmosphere']['mean_surface_pressure_trenberth']['value']:.2f}")
val.add("s03-p4-p0hPa", f"{P0 / 100:.2f}")              # 1013.25 hPa, same unit as psurf
p4_n = M_ATM * 1000 / num(f"{MAT['dry_air']['molar_mass']['value']:.2f}")
val.add("s03-p4-n", sci(p4_n, 3))                       # 1.78e20 mol (registry N9)
val.add("s03-p4-mg", sci(M_ATM * 1000, 4))              # g

# P5 the pressure a short distance above sea level, straight line and exponential
p5_h = 500.0                                            # m, chosen
val.add("s03-p5-h", f"{p5_h:.0f}")
p5_x = p5_h / Hp
# v2 (D24, PC-031): x from the stated 500 m and 8.44 km, unrounded (v1 rounded x to 0.0592 first
# and printed 0.9533 bar); x and the two factors print with a guard digit, so that the printed
# products give the printed pressures
val.add("s03-p5-x", sig(p5_x, 4))                       # |x| = 0.05924 (x is negative)
x5 = p5_x
p5_lin = P0 / 1e5 * (1 - x5)
p5_exp = P0 / 1e5 * math.exp(-x5)
val.add("s03-p5-lin", f"{p5_lin:.4f}")                  # 0.9532 bar
val.add("s03-p5-exp", f"{p5_exp:.4f}")
val.add("s03-p5-1mx", f"{1 - x5:.5f}")                  # 0.94076
val.add("s03-p5-ex", f"{math.exp(-x5):.5f}")            # 0.94248
assert f"{P0 / 1e5 * num(f'{1 - x5:.5f}'):.4f}" == f"{p5_lin:.4f}"
assert f"{P0 / 1e5 * num(f'{math.exp(-x5):.5f}'):.4f}" == f"{p5_exp:.4f}"
val.add("s03-p5-pct", sig(100 * (num(f'{p5_exp:.4f}') - num(f'{p5_lin:.4f}'))
                          / num(f"{p5_exp:.4f}"), 1))   # percent
val.add("s03-p5-rough", sig(100 * x5 ** 2 / 2, 1))      # x^2/2 in percent

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 a barometer on a hike: altitude gain by the logarithm and by its straight line
c1_drop = 3.0                                           # percent, chosen
val.add("s03-c1-drop", f"{c1_drop:.1f}")
c1_r = 1 - c1_drop / 100                                # p/p_start
val.add("s03-c1-r", f"{c1_r:.3f}")
c1_ln = -math.log(c1_r)
val.add("s03-c1-ln", sig(c1_ln, 4))                     # 0.03046
c1_hlog = Hp * num(sig(c1_ln, 4))
c1_hlin = Hp * c1_drop / 100
val.add("s03-c1-hlog", f"{c1_hlog:.0f}")                # m
val.add("s03-c1-hlin", f"{c1_hlin:.0f}")
# from the unrounded ratio 0.030/0.03046, not from the altitudes rounded to meters (editor, S2/N1)
val.add("s03-c1-pct", sig(100 * (1 - (c1_drop / 100) / num(sig(c1_ln, 4))), 2))   # 1.5
val.add("s03-c1-rough", sig(c1_drop / 2, 2))            # |x|/2 in percent
c1_xlim = x_ln_neg
val.add("s03-c1-xlim", sig(100 * c1_xlim, 2))           # 2.0 percent drop
val.add("s03-c1-x", f"{c1_drop / 100:.3f}")             # 0.030
val.add("s03-c1-xlimf", f"{num(sig(100 * c1_xlim, 2)) / 100:.3f}")   # 0.020
c1_hlim = Hp * (-math.log(1 - num(sig(c1_xlim, 2))))
val.add("s03-c1-hlim", sig(c1_hlim, 2))                 # 170 m, two figures as the 2.0 percent
# error growth with the square of the step (straight line for the pressure)
for hh in (300.0, 600.0):
    xx = hh / Hp
    val.add(f"s03-sq-h{hh:.0f}", f"{hh:.0f}")
    val.add(f"s03-sq-e{hh:.0f}", sig(100 * (1 - (1 - xx) * math.exp(xx)), 2))
sq_ratio = (1 - (1 - 600 / Hp) * math.exp(600 / Hp)) / (1 - (1 - 300 / Hp) * math.exp(300 / Hp))
val.add("s03-sq-ratio", WORDS[int(sig(sq_ratio, 1))])   # "four"
# Franklin's pond: its width against the film thickness
fr_side = math.sqrt(num(f"{fr_area:.0f}"))
val.add("s03-fr-side", sig(fr_side, 2))                 # 45 m
val.add("s03-fr-ratio", sci(num(sig(fr_side, 2)) / num(sci(fr_d, 2)), 2))   # 1.8e10
val.add("s03-ra-soap", f"{RA['black_soap_film_thickness_reinold_rucker']['value'] * 1e9:.0f}")
val.add("s03-ra-soapratio", sig(RA["black_soap_film_thickness_reinold_rucker"]["value"] / ra_d, 2))
# Quick example: the next Taylor term at 1600 m, from the printed x
qx = num(f"{x16:.3f}")
val.add("s03-qe-x", f"{qx:.3f}")                        # 0.190
q_lin, q_exp, q_quad = 1 - qx, math.exp(-qx), 1 - qx + qx ** 2 / 2
val.add("s03-qe-lin", f"{q_lin:.4f}")
val.add("s03-qe-exp", f"{q_exp:.4f}")
val.add("s03-qe-quad", f"{q_quad + 1e-12:.4f}")
val.add("s03-qe-lin-pct", sig(100 * (num(f"{q_exp:.4f}") - num(f"{q_lin:.4f}")) / num(f"{q_exp:.4f}"), 1))
val.add("s03-qe-quad-pct", sig(100 * (num(f"{q_quad + 1e-12:.4f}") - num(f"{q_exp:.4f}"))
                               / num(f"{q_exp:.4f}"), 1))
val.add("s03-qe-term", f"{qx ** 2 / 2:.3f}")             # x^2/2
val.add("s03-qe-gap", f"{num(f'{q_exp:.4f}') - num(f'{q_lin:.4f}'):.3f}")
print("quick", qx, q_lin, q_exp, q_quad)

# C2 Caesar's last breath: how many of its molecules are in one breath now. The student chooses
# the breath and its conditions (editor, P10); the solution's choice: the registry's tidal volume
# at normal body temperature and sea-level pressure; two figures throughout (editor, N5)
BR = MAT["human_breathing"]["tidal_volume_openstax"]["value"]   # mL
c2_Tc = MAT["human_body"]["temperature_normal"]["value"]       # degC (editor, N6)
c2_T = c2_Tc + STD["T_celsius_zero"]["value"]           # 310.15 K -> 310 K (no decimals)
val.add("s03-c2-V", f"{BR:.0f}")
val.add("s03-c2-Tc", f"{c2_Tc:.0f}")
val.add("s03-c2-T", f"{c2_T:.0f}")
val.add("s03-c2-p", sci(P0, 6))
val.add("s03-R", f"{R:.3f}")                            # 8.314
val.add("s03-c2-Vm3", sci(BR * 1e-6, 2))                # 5.0e-4 m3
c2_pV = P0 * num(sci(BR * 1e-6, 2))                     # J
c2_RT = num(f"{R:.3f}") * num(f"{c2_T:.0f}")            # J/mol
val.add("s03-c2-pV", sig(c2_pV, 2))                     # 51 J
val.add("s03-c2-RT", sci(c2_RT, 2))                     # 2.6e3 J/mol
c2_n = num(sig(c2_pV, 2)) / num(sci(c2_RT, 2))
val.add("s03-c2-n", sig(c2_n, 2))                       # 0.020 mol
assert sig(c2_n, 2) == sig(P0 * BR * 1e-6 / (R * c2_T), 2)
c2_N = num(sig(c2_n, 2)) * num(sci(NA, 4))
val.add("s03-c2-N", sci(c2_N, 2))                       # 1.2e22
c2_f = num(sig(c2_n, 2)) / num(sci(p4_n, 3))
val.add("s03-c2-f", sci(c2_f, 2))                       # 1.1e-22
c2_k = num(sci(c2_N, 2)) * num(sci(c2_f, 2))
val.add("s03-c2-k", sig(c2_k, 2))                       # 1.3
val.add("s03-c2-k1", WORDS[int(sig(c2_k, 1))])          # "one"

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
for key, text in val.items:
    if "fig-long" not in key and "fig-alt" not in key:
        print(key, "=", text)
print("H = %.2f m, h1 = %.1f m, x_exp +%.4f -%.4f, x_ln +%.4f -%.4f, th %.4f"
      % (H, h1, x_exp_pos, x_exp_neg, x_ln_pos, x_ln_neg, th_1))
print("1600 m: lin %.5f exp %.5f ussa %.5f" % (lin16, exp16, ussa16))
