"""Section 22.3 Vibrations of diatomic molecules: every number, both figures, the table, the
practice items, the challenges and their solutions.

Writes compute/out/ch22_03.tex (values for the text, table, boxes, alt text, long descriptions,
practice items and solutions) and figures/ch22_03_morse.{pdf,svg,csv},
figures/ch22_03_birge.{pdf,svg,csv}.

Registry values used (registry/data.json):
  constants h, c, k_B, N_A, e, m_u; nuclides H-1, H-2, Cl-35, C-12, O-16 (relative atomic masses);
  species.{HF,HCl,HBr,HI,CO,N2,O2,Cl2}.diatomic_constants_X_huber_herzberg: omega_e (the harmonic
    wavenumber, written nu-tilde_e in the book and plain nu-tilde in 15.3), omega_e_x_e (x_e nu-tilde_e),
    omega_e_y_e where stored, r_e;
  species.HCl.rovib_higher_order_huber_herzberg: omega_e_z_e and the dipole moments in v = 0, 1, 2;
  species.Cl2.dunham_levels_douglas_hoy: Dunham Y_k0 (k = 0..6), a fit that reproduces the measured
    levels of 35Cl2 up to v = 40 (never extrapolated past v = 40);
  species.{H,F,Cl,HF,HCl,HBr,Br}.dHf_0_g_cccbdb (D_0 is never stored; Br and HBr added in this
    sandbox from the CCCBDB pages, 2026-11-15); species.HF.zpe_irikura_cccbdb (19.1's HF well);
  materials.dry_air.composition (N2, O2), materials.earth_atmosphere.co2_mole_fraction_2025_noaa.

Registry numbers check (work/ch21/flags_registry.json), handled here:
  N1: the Birge-Sponer area is the area under the fitted line of Delta G(v + 1/2) plotted against
      v + 1/2 from 0, which equals the sum of the fitted spacings from v = 0 (exact for a straight
      line); the Derivation states this convention. Reproduced: 19471 cm-1, 2.6 percent below D_0.
  N2-N4, N6, N7: no value of this section is affected. N5: D_0(HBr) is used (P22 item on the Morse
      depth of HBr); the two CCCBDB enthalpies were read again on the pages and added with source.

Rounding with the shared sig(); every printed result is computed from the rounded values printed
before it where the text shows the step.
"""
import csv
import math
import os
import re
import sys

import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLDB = "#2C2A29", "#565554", "#E7DCC4"


def dec(x, d):
    """x rounded half-up to d decimal places, through the shared sig()."""
    if x == 0:
        return f"{0:.{d}f}"
    n = int(math.floor(math.log10(abs(x)))) + 1 + d
    if n < 1:
        return f"{0:.{d}f}"
    s = sig(x, n)
    if d > 0 and "." not in s:
        s += "." + "0" * d
    elif d > 0 and len(s.split(".")[1]) < d:
        s += "0" * (d - len(s.split(".")[1]))
    return s


def num(s):
    return float(s.replace(",", ""))


def comma(s):
    """Thousands comma for five-digit and larger numbers in prose (never inside \\SI or \\num)."""
    i = s.split(".")
    if len(i[0].lstrip("-")) >= 5:
        i[0] = f"{int(i[0]):,}"
    return ".".join(i)


def sci(x, n):
    """Mantissa and exponent strings of x at n significant figures."""
    ex = int(math.floor(math.log10(abs(x))))
    m = x / 10 ** ex
    ms = sig(m, n)
    if float(ms) >= 10:
        ex += 1
        ms = sig(x / 10 ** ex, n)
    if "." not in ms and n > 1:
        ms += "." + "0" * (n - 1)
    return ms, str(ex)


val = Values("ch22_03")
add = val.add

h, c, kB, NA, e, m_u = (const(k) for k in ("h", "c", "k_B", "N_A", "e", "m_u"))
HC_CM = h * c * 100.0                  # J per cm-1
KJ_CM = HC_CM * NA / 1000.0            # kJ/mol per cm-1 (11.963 J/mol)
EV_CM = HC_CM / e                      # eV per cm-1
EV_KJ = e * NA / 1000.0                # kJ/mol per eV
T_ROOM = 298.0                         # K (Chapter 22: room temperature as 15.3 printed it)
add("s223-T", "298")
KT_CM = kB * T_ROOM / HC_CM            # k_B T / hc in cm-1


def nuc(name):
    return DATA["nuclides"][name]["relative_atomic_mass"]["value"]


def hh(formula):
    return species(formula, "diatomic_constants_X_huber_herzberg")


def dhf0(formula):
    return species(formula, "dHf_0_g_cccbdb")


# ---------------------------------------------------------------------------------------
# Entry: the gases of dry air
# ---------------------------------------------------------------------------------------
air = {r["species"]: r["x"] for r in DATA["materials"]["dry_air"]["composition"]["value"]}
co2_ppm = DATA["materials"]["earth_atmosphere"]["co2_mole_fraction_2025_noaa"]["value"]
p_n2, p_o2 = dec(100 * air["N2"], 2), dec(100 * air["O2"], 2)
add("s223-air-n2", p_n2)                                   # 78.08
add("s223-air-o2", p_o2)                                   # 20.95
add("s223-air-sum", dec(100 * (air["N2"] + air["O2"]), 1))  # 99.0, as 1.1 prints it (s11-air-no-pct)
add("s223-air-co2", dec(co2_ppm, 2))                       # 425.62 ppm, 2025 (no longer in the text)
add("s223-air-co2p", sig(co2_ppm, 3))                      # 426 ppm, three figures in prose (D24)
add("s223-air-co2-year", "2025")
add("s223-air-co2-one", comma(sig(1e6 / co2_ppm, 2)))      # one molecule in about 2300
assert sig(1e6 / co2_ppm, 2) == "2300"

# ---------------------------------------------------------------------------------------
# HCl: constants, levels, bands
# ---------------------------------------------------------------------------------------
hcl = hh("HCl")
hcl_hi = species("HCl", "rovib_higher_order_huber_herzberg")
we, wxe, wye, wze = hcl["omega_e"], hcl["omega_e_x_e"], hcl["omega_e_y_e"], hcl_hi["omega_e_z_e"]
assert f"{we:.4f}" == "2990.9463" and f"{wxe:.4f}" == "52.8186"
# chapter editor (flag C14): one precision per constant in the section, 0.01 cm-1 as in Table 22.x
p_we = dec(we, 2)
add("s223-hcl-we", p_we)                                   # 2990.95 (15.3's 2990.9463 at 0.01)
add("s223-hcl-wxe", "52.8186")
xe_hcl = wxe / we
add("s223-hcl-xe", dec(xe_hcl, 5))                          # 0.01766


def G_hcl(v):
    x = v + 0.5
    return we * x - wxe * x ** 2 + wye * x ** 3 + wze * x ** 4


F_hcl = G_hcl(1) - G_hcl(0)
O_hcl = G_hcl(2) - G_hcl(0)
O2_hcl = G_hcl(3) - G_hcl(0)
hot_hcl = G_hcl(2) - G_hcl(1)
G0_hcl = G_hcl(0)
pF, pO = dec(F_hcl, 2), dec(O_hcl, 2)
add("s223-hcl-F", pF)                                       # 2885.98
add("s223-hcl-O", pO)                                       # 5667.98
add("s223-hcl-O2", dec(O2_hcl, 2))                          # 8346.78
add("s223-hcl-hot", dec(hot_hcl, 2))                        # 2782.01
add("s223-hcl-F-um", dec(1e4 / F_hcl, 3))                   # wavelength of the band, micrometers
add("s223-hcl-O-um", dec(1e4 / O_hcl, 3))
add("s223-hcl-dF", dec(num(p_we) - num(pF), 2))             # fundamental below nu_e, printed inputs
assert dec(num(p_we) - num(pF), 2) == dec(we - F_hcl, 2)
add("s223-hcl-Fpct", sig(100 * (we - F_hcl) / we, 2))       # 3.5 percent
add("s223-hcl-Oratio", dec(O_hcl / F_hcl, 3))               # 1.964, not 2
add("s223-hcl-O2ratio", dec(O2_hcl / F_hcl, 3))             # 2.892, not 3
add("s223-kT", dec(KT_CM, 1))                               # 207.1 cm-1
add("s223-hcl-FkT", sig(F_hcl / KT_CM, 2))                  # step / kT
add("s223-hcl-dhot", dec(F_hcl - hot_hcl, 2))               # 103.97: hot band below the fundamental
add("s223-hcl-2wxe", dec(2 * wxe, 2))                       # 105.64: the gap of Eq. 22.3 alone
# population of v = 1 from the printed exponent (fundamental / printed k_B T/hc), as P22.3 prints it
x298 = num(dec(F_hcl, 2)) / num(dec(KT_CM, 1))
pop1 = math.exp(-num(dec(x298, 2)))
m_, e_ = sci(pop1, 2)
add("s223-hcl-pop1-m", m_)
add("s223-hcl-pop1-e", e_)

# dipole moment in v = 0, 1, 2 (WebBook note 35; printed '1.1390' is stored as 1.139)
dip = {r["v"]: r["mu"] for r in hcl_hi["dipole_moment_v"]}
add("s223-dip0", f"{dip[0]:.4f}")
add("s223-dip1", f"{dip[1]:.4f}")
add("s223-dip2", f"{dip[2]:.4f}")
add("s223-dip-pct", sig(100 * (dip[2] - dip[0]) / dip[0], 2))  # 5.4 percent

# reduced mass and force constant (15.3's k_f, needed for the Morse range parameter only)
mH, mD, mCl = nuc("H-1"), nuc("H-2"), nuc("Cl-35")
mu_hcl = mH * mCl / (mH + mCl) * m_u
kf_hcl = mu_hcl * (2 * math.pi * c * 100 * we) ** 2
assert abs(kf_hcl - 516.3) < 0.1

# Morse well of HCl built from nu_e and x_e nu_e
De_m_cm = we ** 2 / (4 * wxe)                               # cm-1
De_m_J = De_m_cm * HC_CM
a_m = math.sqrt(kf_hcl / (2 * De_m_J))                      # m-1
a_pm = a_m * 1e-12
re_pm = hcl["r_e"] * 100.0
G0_m = we / 2 - wxe / 4                                     # Morse zero-point term (two-term)
D0_m_cm = De_m_cm - G0_m
vmax_hcl = we / (2 * wxe) - 0.5
add("s223-m-a", sig(a_pm, 3))                               # pm-1
add("s223-m-ainv", sig(1 / a_pm, 2))                        # pm
add("s223-m-De-eV", dec(De_m_cm * EV_CM, 3))
add("s223-m-De-kJ", dec(De_m_cm * KJ_CM, 1))
add("s223-hcNA", dec(KJ_CM * 1000, 3))                       # 11.963 J/mol per cm-1, as 19.1 and 20.4
add("s223-m-D0-eV", dec(D0_m_cm * EV_CM, 3))
add("s223-m-nlev", str(int(math.floor(vmax_hcl)) + 1))      # bound levels v = 0 .. 27
add("s223-m-vtop", str(int(math.floor(vmax_hcl))))
assert int(math.floor(vmax_hcl)) == 27
# the real well of HCl: D_0 from 0 K enthalpies, E_0 = G(0) from all the constants
D0_hcl_kJ = dhf0("H") + dhf0("Cl") - dhf0("HCl")
p_D0_hcl = dec(D0_hcl_kJ, 1)                                 # 427.8 (19.1's rounding)
p_E0_hcl = dec(G0_hcl * KJ_CM, 1)                            # 17.7
p_De_hcl = dec(num(p_D0_hcl) + num(p_E0_hcl), 1)             # 445.5
add("s223-hcl-D0-kJ", p_D0_hcl)
add("s223-hcl-D0-eV", dec(D0_hcl_kJ / EV_KJ, 3))             # 4.434
add("s223-hcl-E0-kJ", p_E0_hcl)
# chapter editor (flag C15): the harmonic zero-point energy of Table 15.3, (1/2) nu_e N_A hc
add("s223-hcl-E0h-kJ", dec(0.5 * we * KJ_CM, 2))             # 17.89, as 15.3 prints it
add("s223-hcl-G0", dec(G0_hcl, 2))
add("s223-hcl-De-kJ", p_De_hcl)
add("s223-hcl-De-eV", dec((D0_hcl_kJ + G0_hcl * KJ_CM) / EV_KJ, 3))
add("s223-m-over", sig(100 * (De_m_cm * KJ_CM / num(p_De_hcl) - 1), 2))   # percent too deep
# HF against Example 19.1 (same keys, 19.1's rounding: D_0 and D_e to 0.1 kJ/mol)
hf = hh("HF")
D0_hf = dhf0("H") + dhf0("F") - dhf0("HF")
zpe_hf_kJ = species("HF", "zpe_irikura_cccbdb") * KJ_CM
p_De_hf = dec(num(dec(D0_hf, 1)) + num(dec(zpe_hf_kJ, 2)), 1)
De_m_hf = hf["omega_e"] ** 2 / (4 * hf["omega_e_x_e"]) * KJ_CM
add("s223-hf-De-kJ", p_De_hf)                                # 591.1, as Example 19.1
add("s223-hf-m-kJ", dec(De_m_hf, 1))
add("s223-hf-m-under", sig(100 * (1 - num(dec(De_m_hf, 1)) / num(p_De_hf)), 2))

# ---------------------------------------------------------------------------------------
# Worked example: HCl's nu_e and x_e from its fundamental and first overtone
# ---------------------------------------------------------------------------------------
F, O = num(pF), num(pO)
p2F = dec(2 * F, 2)
pdiff = dec(num(p2F) - O, 2)
pwxe = dec(num(pdiff) / 2, 2)
pwe = dec(F + 2 * num(pwxe), 2)
add("s223-ex-2F", p2F)
add("s223-ex-diff", pdiff)
add("s223-ex-wxe", pwxe)                                     # 51.99
add("s223-ex-2wxe", dec(2 * num(pwxe), 2))
add("s223-ex-we", pwe)                                       # 2989.96
add("s223-ex-xe", dec(num(pwxe) / num(pwe), 5))              # 0.01739
add("s223-ex-dwe", dec(num(p_we) - num(pwe), 2))             # 0.99 cm-1 below 15.3's value
add("s223-ex-dwepct", sig(100 * (num(p_we) - num(pwe)) / num(p_we), 1))    # 0.03 percent
assert dec(num(p_we) - num(pwe), 2) == dec(we - num(pwe), 2)
add("s223-ex-dwxe", dec(wxe - num(pwxe), 2))
# Your turn: CO
co = hh("CO")


def G2(d, v):
    x = v + 0.5
    return d["omega_e"] * x - d["omega_e_x_e"] * x ** 2 + d.get("omega_e_y_e", 0.0) * x ** 3


F_co, O_co = G2(co, 1) - G2(co, 0), G2(co, 2) - G2(co, 0)
pFc, pOc = dec(F_co, 2), dec(O_co, 2)
add("s223-yt-F", pFc)
add("s223-yt-O", pOc)
yt_wxe = dec((2 * num(pFc) - num(pOc)) / 2, 2)
yt_we = dec(num(pFc) + 2 * num(yt_wxe), 2)
add("s223-yt-wxe", yt_wxe)
add("s223-yt-we", yt_we)
add("s223-yt-xe", sig(num(yt_wxe) / num(yt_we), 3))           # 0.00612

# ---------------------------------------------------------------------------------------
# Table 1: vibrational constants and bands
# ---------------------------------------------------------------------------------------
TAB = [("hf", "HF", True), ("hcl", "HCl", True), ("hbr", "HBr", True), ("co", "CO", True),
       ("n2", "N2", False), ("o2", "O2", False), ("cl2", "Cl2", False)]
for key, formula, ir in TAB:
    d = hh(formula)
    if formula == "HCl":
        Fb, Ob = F_hcl, O_hcl
    else:
        Fb, Ob = G2(d, 1) - G2(d, 0), G2(d, 2) - G2(d, 0)
    add(f"s223-tab-{key}-we", dec(d["omega_e"], 2))
    add(f"s223-tab-{key}-xe", dec(d["omega_e_x_e"] / d["omega_e"], 5))
    add(f"s223-tab-{key}-F", dec(Fb, 2))
    add(f"s223-tab-{key}-O", dec(Ob, 2))
    add(f"s223-tab-{key}-ir", "yes" if ir else "no")
assert dec(F_hcl, 2) == "2885.98" and dec(G2(hh("Cl2"), 1) - G2(hh("Cl2"), 0), 2) == "554.35"

# ---------------------------------------------------------------------------------------
# Birge-Sponer: Cl2 from the Dunham fit to its measured levels (v = 0 ... 40, J = 0)
# ---------------------------------------------------------------------------------------
Y = species("Cl2", "dunham_levels_douglas_hoy")


def G_cl2(v):
    assert 0 <= v <= 40              # the fit represents the measured levels only up to v = 40
    x = v + 0.5
    return sum(Y[f"Y_{k}0"] * x ** k for k in range(7))


VMAX_FIT = 40
xs = np.arange(VMAX_FIT) + 0.5
dG = np.array([G_cl2(v + 1) - G_cl2(v) for v in range(VMAX_FIT)])
slope, icpt = np.polyfit(xs, dG, 1)
x0 = -icpt / slope
area = 0.5 * icpt * x0
assert abs(area - 19471.4) < 0.5 and abs(dG[0] - 554.35) < 0.01   # flag N1 reproduced
assert abs(sum(icpt + slope * xx for xx in xs) - (G_cl2(40) - G_cl2(0))) < 1e-6  # LSQ: sums agree
D0_cl2_kJ = 2 * dhf0("Cl")                                     # Cl2 is the reference state
D0_cl2_cm = D0_cl2_kJ / KJ_CM
add("s223-cl-dhf", dec(dhf0("Cl"), 2))
add("s223-cl-n", str(VMAX_FIT))
add("s223-cl-dG0", dec(dG[0], 2))                              # 554.35
add("s223-cl-dGlast", dec(dG[-1], 2))                          # 182.78
add("s223-cl-lasthalf", "39\\tfrac{1}{2}")
add("s223-cl-G0", dec(G_cl2(0), 2))                            # 279.17
add("s223-cl-reach", sig(100 * (G_cl2(40) - G_cl2(0)) / D0_cl2_cm, 3))   # 82.2 percent
p_b, p_m, p_x0 = dec(icpt, 2), dec(slope, 3), dec(x0, 2)
add("s223-cl-b", p_b)                                          # 589.79
add("s223-cl-m", p_m.lstrip("-"))                              # 8.932 (minus sign in the text)
add("s223-cl-x0", p_x0)                                        # 66.03
add("s223-cl-x0r", dec(x0, 0))                                 # 66
p_area = sig(0.5 * num(p_b) * num(p_x0), 4)                    # from the printed b and x0
add("s223-cl-area", comma(p_area))                             # 19,470 cm-1 (prose only)
p_area_kJ = dec(num(p_area) * KJ_CM, 1)
add("s223-cl-area-kJ", p_area_kJ)                              # 232.9
add("s223-cl-area-eV", dec(num(p_area) * EV_CM, 3))
p_D0_cl2 = dec(D0_cl2_kJ, 1)
add("s223-cl-D0-kJ", p_D0_cl2)                                 # 239.3
add("s223-cl-D0-eV", dec(D0_cl2_kJ / EV_KJ, 3))                # 2.480
add("s223-cl-D0-cm", comma(sig(D0_cl2_cm, 4)))                 # 20,000
add("s223-cl-miss", sig(100 * (1 - num(p_area_kJ) / num(p_D0_cl2)), 2))  # 2.7 percent low
p_E0_cl2 = dec(G_cl2(0) * KJ_CM, 2)
add("s223-cl-E0-kJ", p_E0_cl2)                                 # 3.34
add("s223-cl-De-kJ", dec(num(p_D0_cl2) + num(p_E0_cl2), 1))    # 242.6
# Morse check of the Derivation with HCl's constants: area = D_e - G(0) = D_0 of the Morse well
b_m = we - wxe
area_m = b_m ** 2 / (4 * wxe)
assert abs(area_m - D0_m_cm) < 1e-6

# ---------------------------------------------------------------------------------------
# Figure 1: HCl's levels in its Morse well against the harmonic ladder
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
De_eV = De_m_cm * EV_CM


def morse_eV(r_pm):
    return De_eV * (1 - np.exp(-a_pm * (np.asarray(r_pm) - re_pm))) ** 2


def turning(E_eV):
    s = math.sqrt(E_eV / De_eV)
    return re_pm - math.log(1 + s) / a_pm, re_pm - math.log(1 - s) / a_pm


def G_morse(v):
    return we * (v + 0.5) - wxe * (v + 0.5) ** 2


X1, Y1 = (60, 400), (0.0, 6.0)
fig, (ax, axh) = plt.subplots(1, 2, figsize=(3.25, 3.0), sharey=True,
                              gridspec_kw=dict(width_ratios=[4.2, 1], wspace=0.06))
rg = np.linspace(X1[0], X1[1], 700)
V = morse_eV(rg)
msk = V < Y1[1] + 0.3
ax.plot(rg[msk], V[msk], color=GARNET, lw=1.5)
ax.axhline(De_eV, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.text(X1[1] - 4, De_eV + 0.08, "Morse limit", ha="right", va="bottom", fontsize=7.5,
        color=SLATEB)
lev_rows = []
for v in range(int(math.floor(vmax_hcl)) + 1):
    E = G_morse(v) * EV_CM
    r1, r2 = turning(E)
    ax.plot([r1, r2], [E, E], color=NAVY, lw=0.6)
    lev_rows.append((v, E, r1, r2))
ax.text(turning(G_morse(0) * EV_CM)[0] - 4, G_morse(0) * EV_CM, "$v$ = 0", ha="right", va="center",
        fontsize=7)
ax.text(turning(G_morse(5) * EV_CM)[0] - 4, G_morse(5) * EV_CM, "5", ha="right", va="center",
        fontsize=7)
ax.text(turning(G_morse(10) * EV_CM)[0] - 4, G_morse(10) * EV_CM, "10", ha="right", va="center",
        fontsize=7)
arrow = dict(arrowstyle="<->", color=SLATE, lw=0.8, shrinkA=0, shrinkB=0)
xa_De, xa_D0 = 340.0, 372.0
ax.plot([re_pm, xa_De + 6], [0, 0], color=SLATEB, lw=0.6, ls=(0, (1, 1.6)))
E0 = G_morse(0) * EV_CM
ax.plot([turning(E0)[1], xa_D0 + 6], [E0, E0], color=SLATEB, lw=0.6, ls=(0, (1, 1.6)))
ax.annotate("", xy=(xa_De, De_eV), xytext=(xa_De, 0), arrowprops=arrow)
ax.annotate("", xy=(xa_D0, De_eV), xytext=(xa_D0, E0), arrowprops=arrow)
ax.text(xa_De - 3, 2.3, "$D_\\mathrm{e}$", ha="right", va="center", fontsize=8.5)
ax.text(xa_D0 - 3, 3.4, "$D_0$", ha="right", va="center", fontsize=8.5)
ax.set_xlim(*X1)
ax.set_ylim(*Y1)
ax.set_xlabel("Bond length, $r$/pm")
ax.set_ylabel("Energy above the minimum, $E$/eV")
# harmonic ladder with the same nu_e
nh = 0
while (nh + 0.5) * we * EV_CM < Y1[1]:
    axh.plot([0.15, 0.85], [(nh + 0.5) * we * EV_CM] * 2, color=BLUE, lw=0.8, ls=(0, (3, 1.5)))
    nh += 1
axh.set_xlim(0, 1)
axh.set_xticks([])
axh.text(0.5, -0.06, "harmonic", transform=axh.transAxes, ha="center", va="top", fontsize=7.5,
         color=BLUE)
axh.tick_params(axis="y", left=True, labelleft=False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch22_03_morse." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch22_03_morse.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Level v", "Morse level E/eV", "Inner turning point r/pm",
                "Outer turning point r/pm", "Harmonic level E/eV"])
    for v, E, r1, r2 in lev_rows:
        harm = (v + 0.5) * we * EV_CM
        w.writerow([v, f"{E:.3f}", f"{r1:.1f}", f"{r2:.1f}", f"{harm:.3f}" if harm < Y1[1] else ""])
add("s223-m-nharm", str(nh))
# turning points: the well widens mostly on the stretched side
for v in (0, 10):
    r1, r2 = turning(G_morse(v) * EV_CM)
    add(f"s223-tp{v}-in", dec(r1, 0))
    add(f"s223-tp{v}-out", dec(r2, 0))
    add(f"s223-tp{v}-mid", dec(0.5 * (r1 + r2), 0))
add("s223-re", dec(re_pm, 2))                                 # 127.46, as 22.2 and 22.4 (flag C13)
# in v = 10 the outer turning point has moved out more than twice as far as the inner one moved in
# (both from r_e and from the v = 0 turning points)
tp0, tp10 = turning(G_morse(0) * EV_CM), turning(G_morse(10) * EV_CM)
assert tp10[1] - re_pm > 2 * (re_pm - tp10[0]) and tp10[1] - tp0[1] > 2 * (tp0[0] - tp10[0])
add("s223-fig1-alt", (
    "Graph of the Morse well of HCl with its vibrational levels, which crowd together toward the "
    "dissociation limit, beside an evenly spaced harmonic ladder."))
add("s223-fig1-long", (
    f"The main panel shows the bond length r from {X1[0]} to {X1[1]} pm across and the energy above "
    f"the bottom of the well from {Y1[0]:.0f} to {Y1[1]:.0f} eV up. The solid Morse curve has its "
    f"minimum at {dec(re_pm, 2)} pm, rises steeply at short bond lengths and levels off toward a "
    f"dotted line at {dec(De_eV, 3)} eV, the dissociation limit of this Morse well. Horizontal "
    f"lines between the turning points, or to the edge of the plot, mark the levels v = 0 to "
    f"{int(math.floor(vmax_hcl))}, "
    f"whose gaps shrink from {dec((G_morse(1) - G_morse(0)) * EV_CM, 3)} eV at the bottom to "
    f"{dec((G_morse(27) - G_morse(26)) * EV_CM, 3)} eV near the top. Arrows mark the well depth "
    f"De, from the minimum to the limit, and the dissociation energy D0, from v = 0 to "
    f"the limit, {dec(D0_m_cm * EV_CM, 3)} eV. A narrow panel shows the harmonic "
    f"ladder with the same harmonic wavenumber, {nh} dashed lines spaced by "
    f"{dec(we * EV_CM, 3)} eV, that continue past the limit."))

# ---------------------------------------------------------------------------------------
# Figure 2: Birge-Sponer plot of Cl2
# ---------------------------------------------------------------------------------------
X2, Y2 = (0, 84), (0, 650)
fig, ax = plt.subplots(figsize=(3.25, 2.5))
xl = np.array([0.0, x0])
ax.fill_between(xl, icpt + slope * xl, 0, color=GOLDB, lw=0)
ax.plot(xl, icpt + slope * xl, color=BLUE, lw=1.2, ls=(0, (5, 2)))
ax.plot(xs, dG, "o", ms=3.2, mfc=GARNET, mec=GARNET, lw=0)
ax.text(6, 190, "area under the line\n≈ $D_0/hc$", ha="left", va="center", fontsize=7.5)
ax.text(27, 520, "spacings, from a fit\nto the measured levels", ha="left", va="bottom",
        fontsize=7.5, color=GARNET)
ax.text(46, 260, "straight line,\nextended", ha="left", va="bottom", fontsize=7.5, color=BLUE)
ax.annotate(f"zero at {dec(x0, 1)}", xy=(x0, 0), xytext=(X2[1] - 2, 110), ha="right", va="bottom",
            fontsize=7.5, arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6))
ax.set_xlim(*X2)
ax.set_ylim(*Y2)
ax.set_xlabel("$v$ + ½")
ax.set_ylabel("Level spacing, ΔG̃($v$ + ½)/cm$^{-1}$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch22_03_birge." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch22_03_birge.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["v + ½", "Spacing from the fit to measured levels, ΔG̃/cm⁻¹",
                "Fitted straight line/cm⁻¹"])
    for xx, g in zip(xs, dG):
        w.writerow([f"{xx:.1f}", f"{g:.2f}", f"{icpt + slope * xx:.2f}"])
    w.writerow([f"{x0:.2f}", "", "0.00"])
add("s223-fig2-alt", (
    "Graph of chlorine's level spacing against v + ½: the spacings fall nearly in a straight line "
    "whose extended area is close to the dissociation energy."))
add("s223-fig2-long", (
    f"The horizontal axis shows v + ½ from {X2[0]} to {X2[1]}, the vertical axis the spacing "
    f"between neighboring vibrational levels of chlorine, in reciprocal centimeters, from {Y2[0]} to "
    f"{Y2[1]}. Forty points, for v + ½ = 0.5 to 39.5, fall from {dec(dG[0], 2)} to "
    f"{dec(dG[-1], 2)} reciprocal centimeters, along a slightly downward-bending curve. A dashed "
    f"straight line fitted to all forty starts at {p_b} reciprocal centimeters on the vertical axis, "
    f"falls by {p_m.lstrip('-')} per unit of v and, extended past the last point, reaches zero at "
    f"v + ½ = {dec(x0, 1)}. The shaded triangle under the line has an area of {comma(p_area)} "
    f"reciprocal centimeters, the estimate of the dissociation energy D0 divided by hc, against "
    f"{comma(sig(D0_cl2_cm, 4))} from thermochemistry."))

# ---------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------
# P2 HI: fundamental, overtones, hot band (two-term formula; omega_e y_e = -0.02 cm-1 neglected)
hi = hh("HI")
p_we_hi, p_wxe_hi = "2309.014", "39.6435"
assert f"{hi['omega_e']:.3f}" == p_we_hi and f"{hi['omega_e_x_e']:.4f}" == p_wxe_hi
add("s223-p2-we", p_we_hi)
add("s223-p2-wxe", p_wxe_hi)
we_hi, wxe_hi = num(p_we_hi), num(p_wxe_hi)
add("s223-p2-F", dec(we_hi - 2 * wxe_hi, 2))
add("s223-p2-O", dec(2 * we_hi - 6 * wxe_hi, 2))
add("s223-p2-O2", dec(3 * we_hi - 12 * wxe_hi, 2))
add("s223-p2-hot", dec(we_hi - 4 * wxe_hi, 2))
add("s223-p2-2wxe", dec(2 * wxe_hi, 3))
add("s223-p2-6wxe", dec(6 * wxe_hi, 3))
add("s223-p2-12wxe", dec(12 * wxe_hi, 3))
add("s223-p2-4wxe", dec(4 * wxe_hi, 3))
add("s223-p2-dhot", dec(2 * wxe_hi, 2))

# P3 hot band of HCl, twice as strong per molecule (Hermite relation), at 298 K with the text's
# population ratio and in 22.1's flame at 1500 K with the ratio of P22.1's HCl item (chapter editor,
# flags C4 and C18: the v = 1 population is computed in 22.1 only; its printed values are read here)
p3_x298 = dec(F / num(dec(KT_CM, 1)), 2)
r298 = math.exp(-num(p3_x298))                # from the printed exponents (8.8e-7, not 8.9e-7)
add("s223-p3-x298", p3_x298)
assert sci(r298, 2) == sci(pop1, 2)           # the text prints the same ratio
m_, e_ = sci(r298, 2)
add("s223-p3-r298-m", m_)
add("s223-p3-r298-e", e_)
with open(os.path.join(ROOT, "compute", "out", "ch22_01.tex"), encoding="utf-8") as fh:
    OUT221 = dict(re.findall(r"\\opchemsetval\{([^}]*)\}\{([^}]*)\}", fh.read()))
T_FLAME = 1500.0
assert OUT221["s221-p3-T"] == "1500"
r1000 = float(OUT221["s221-p3-h-nv-m"]) * 10 ** int(OUT221["s221-p3-h-nv-e"])    # 0.063, as printed
assert sig(r1000, 2) == sig(math.exp(-num(dec(F_hcl, 0)) / (kB * T_FLAME / HC_CM)), 2)
add("s223-p3-r1000", sig(r1000, 2))
add("s223-p3-hot1000", sig(2 * num(sig(r1000, 2)), 2))
m_, e_ = sci(2 * num(sci(r298, 2)[0]) * 10 ** int(sci(r298, 2)[1]), 2)
add("s223-p3-hot298-m", m_)
add("s223-p3-hot298-e", e_)
add("s223-p3-hotpct", sig(200 * num(sig(r1000, 2)), 2))

# P4 (Math skill) HBr spacings
hbr = hh("HBr")
p_we_br, p_wxe_br = dec(hbr["omega_e"], 2), "45.2175"          # 2648.98, as Table 22.x (flag C14)
assert p_we_br == "2648.98" and f"{hbr['omega_e_x_e']:.4f}" == p_wxe_br
add("s223-p4-we", p_we_br)
add("s223-p4-wxe", p_wxe_br)
we_br, wxe_br = num(p_we_br), num(p_wxe_br)
for v in range(3):
    add(f"s223-p4-dG{v}", dec(we_br - 2 * wxe_br * (v + 1), 3))
add("s223-p4-step", dec(2 * wxe_br, 3))
add("s223-p4-8wxe", dec(8 * wxe_br, 3))
add("s223-p4-dG3", dec(we_br - 8 * wxe_br, 3))             # Delta G(7/2), predicted and checked
assert dec(num(dec(we_br - 6 * wxe_br, 3)) - num(dec(2 * wxe_br, 3)), 3) == dec(we_br - 8 * wxe_br, 3)
for v in range(4):
    add(f"s223-p4-G{v}", dec(we_br * (v + 0.5) - wxe_br * (v + 0.5) ** 2, 3))
for v in range(3):   # the printed terms give the printed spacings
    gv = [num(dec(we_br * (u + 0.5) - wxe_br * (u + 0.5) ** 2, 3)) for u in (v, v + 1)]
    assert dec(gv[1] - gv[0], 3) == dec(we_br - 2 * wxe_br * (v + 1), 3)

# P5 HBr Morse depth against thermochemistry (19.1's method), with x_e nu_e and G(0)
D0_hbr = dhf0("H") + dhf0("Br") - dhf0("HBr")
add("s223-p5-H", dec(dhf0("H"), 2))
add("s223-p5-Br", dec(dhf0("Br"), 2))
add("s223-p5-HBr", dec(dhf0("HBr"), 2).lstrip("-"))
p5_D0 = dec(D0_hbr, 1)
add("s223-p5-D0", p5_D0)                                     # 362.4 (0.1 kJ/mol, as Chapter 19)
G0_hbr = we_br / 2 - wxe_br / 4
p5_G0 = dec(G0_hbr, 1)
add("s223-p5-G0", p5_G0)
p5_E0 = dec(num(p5_G0) * num(dec(KJ_CM * 1000, 3)) / 1000, 2)  # with the printed 11.963
add("s223-p5-E0", p5_E0)
p5_De = dec(num(p5_D0) + num(p5_E0), 1)
add("s223-p5-De", p5_De)
p5_Dm_cm = we_br ** 2 / (4 * wxe_br)
p5_Dm_cm_p = sig(p5_Dm_cm, 5)
add("s223-p5-Dm-cm", comma(p5_Dm_cm_p))
p5_Dm = dec(num(p5_Dm_cm_p) * KJ_CM, 1)
add("s223-p5-Dm", p5_Dm)
add("s223-p5-over", sig(100 * (num(p5_Dm) / num(p5_De) - 1), 2))
add("s223-p5-D0-eV", dec(D0_hbr / EV_KJ, 3))

# P6 CO: number of bound levels of its Morse well
xe_co = co["omega_e_x_e"] / co["omega_e"]
add("s223-p6-xe", dec(xe_co, 5))
vmax_co = 1 / (2 * num(dec(xe_co, 5))) - 0.5
add("s223-p6-vmax", dec(vmax_co, 1))
add("s223-p6-n", str(int(math.floor(vmax_co)) + 1))
add("s223-p6-hcl", str(int(math.floor(vmax_hcl)) + 1))
add("s223-p6-vtop", str(int(math.floor(vmax_co))))
# the Morse dG at the last level stays positive and that of the next is negative
assert co["omega_e"] - 2 * co["omega_e_x_e"] * (math.floor(vmax_co) + 0.5) > 0

# C1 Cl2: Birge-Sponer from the five lowest spacings (the "six lowest levels" view)
d5 = [num(dec(g, 2)) for g in dG[:5]]
for i, g in enumerate(d5):
    add(f"s223-c1-d{i}", dec(g, 2))
# v2 (PC-031, D24): every step carried at full precision from the five given spacings, rounded once
# for printing (v1 fed the printed slope, intercept and zero back in: 28,330 and 338.9 kJ/mol)
c1_m = (d5[4] - d5[0]) / 4.0                                  # line through the first and last
p_c1m = dec(c1_m, 3)
c1_b = d5[0] - c1_m * 0.5
p_c1b = dec(c1_b, 2)
c1_x0 = -c1_b / c1_m
p_c1x0 = dec(c1_x0, 2)                                       # 101.66, a guard digit (flag N3)
c1_area = 0.5 * c1_b * c1_x0
p_c1area = sig(c1_area, 4)                                    # 28,320 (v1 28,330)
add("s223-c1-m", p_c1m.lstrip("-"))
add("s223-c1-b", p_c1b)
add("s223-c1-x0", p_c1x0)
add("s223-c1-area", comma(p_c1area))
p_c1kJ = dec(c1_area * KJ_CM, 1)                              # 338.7 (v1 338.9)
add("s223-c1-area-kJ", p_c1kJ)
add("s223-c1-over", sig(100 * (c1_area * KJ_CM / D0_cl2_kJ - 1), 2))
add("s223-c1-steps", dec(-(d5[4] - d5[0]) / 4.0 - 0, 3))
lsq5 = np.polyfit(xs[:5], dG[:5], 1)
assert abs(0.5 * lsq5[1] * (-lsq5[1] / lsq5[0]) - 28322.8) < 1.0   # flag N1, five intervals
# spread of the five steps (the line is nearly exact over v = 0 ... 5)
steps = [d5[i] - d5[i + 1] for i in range(4)]
add("s223-c1-stepmin", dec(min(steps), 2))
add("s223-c1-stepmax", dec(max(steps), 2))

# C2 DCl from HCl by the reduced-mass ratio
mu_h = mH * mCl / (mH + mCl)
mu_d = mD * mCl / (mD + mCl)
add("s223-c2-mh", f"{mH:.5f}")
add("s223-c2-md", f"{mD:.5f}")
add("s223-c2-mcl", f"{mCl:.5f}")
# v2 (PC-031, D24): carried at full precision from the given masses and constants, rounded once
# for printing (v1 fed the printed rho and the printed constants back in: 2145.11, 2090.77, 4127.21)
p_muh, p_mud = dec(mu_h, 5), dec(mu_d, 5)
add("s223-c2-muh", p_muh)
add("s223-c2-mud", p_mud)
rho_c2 = math.sqrt(mu_h / mu_d)
p_rho = dec(rho_c2, 6)                                        # 0.717203 (flag N4)
add("s223-c2-rho", p_rho)
p_rho2 = dec(rho_c2 ** 2, 6)
add("s223-c2-rho2", p_rho2)
we_d, wxe_d = we * rho_c2, wxe * rho_c2 ** 2
c2_we = dec(we_d, 2)                                          # 2145.12 (v1 2145.11)
c2_wxe = dec(wxe_d, 3)
add("s223-c2-we", c2_we)
add("s223-c2-wxe", c2_wxe)
c2_F = dec(we_d - 2 * wxe_d, 2)                               # 2090.78 (v1 2090.77)
c2_O = dec(2 * we_d - 6 * wxe_d, 2)                           # 4127.22 (v1 4127.21)
add("s223-c2-F", c2_F)
add("s223-c2-O", c2_O)
hF2 = dec(we - 2 * wxe, 2)                                    # HCl two-term fundamental
add("s223-c2-hF", hF2)
add("s223-c2-Fratio", dec((we_d - 2 * wxe_d) / (we - 2 * wxe), 4))
add("s223-c2-xeh", dec(wxe / we, 5))
add("s223-c2-xed", dec(wxe_d / we_d, 5))

# ---------------------------------------------------------------------------------------
# Range checks
# ---------------------------------------------------------------------------------------
assert 0.0170 < num(dec(num(pwxe) / num(pwe), 5)) < 0.0180
assert 13 < float(sig(100 * (De_m_cm * KJ_CM / num(p_De_hcl) - 1), 2)) < 15
assert 2.0 < float(sig(100 * (1 - num(p_area_kJ) / num(p_D0_cl2)), 2)) < 3.0
val.write()
print("ch22_03: wrote", len(val.items), "values")
