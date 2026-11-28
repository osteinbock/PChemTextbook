"""Section 22.4 Vibration-rotation bands and Raman spectra: every number, Figures 22.x (HCl band, N2 Raman).

Writes compute/out/ch22_04.tex (values for the text, boxes, table, practice items, challenges, solutions,
alt text and long descriptions) and figures/ch22_04_{hcl,raman}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, c, k_B, m_u, epsilon_0; nuclides H-1, N-14, O-16, Cl-35, Cl-37 (relative_atomic_mass;
  Cl isotopic_composition; spin_parity_nubase2020 of N-14 and O-16);
  species.HCl.diatomic_constants_X_huber_herzberg + rovib_higher_order_huber_herzberg (H35Cl band; H37Cl by
  isotope scaling); species.N2 and O2 diatomic_constants_X_huber_herzberg; species.N2, O2, CO2
  polarizability_cccbdb; materials.beehive_panel_pk2.raman_identification_retko (added by this writer, source
  Retko et al., Heritage Science 8, 120 (2020), CC BY 4.0, read in full).

No measured line list of HCl's band is open (work/ch21/registry_values.md, "Missing items"), so every line of the
band is COMPUTED from the measured constants; text, table and caption say so.

Registry-check findings (work/ch21/flags_registry.json) and how they are handled here:
  N7  The In practice box uses Retko et al. 2020 only after the writer read the full text (publisher PDF); its
      facts are in materials.beehive_panel_pk2 with page and figure locators.
  N1-N6 concern other sections (Birge-Sponer area, Wien peak, CO line count, Earth's black body, D_0 of HBr/HI,
      outgoing infrared): no effect here.
  Note "What a writer will trip on": combination differences from the computed lines lie below B_0 and B_1 in the
      third decimal (centrifugal distortion D). The Worked example uses the lowest J only and quotes four figures,
      and the script asserts that the printed B_0 agrees with the registry B_0 at that precision (22.2's table).
Printed results follow from printed (rounded) inputs wherever a step prints its inputs.
"""
import csv
import math
import os
import sys
from decimal import Decimal

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, SLATE, SLATEB, GOLD_TINT = "#782F40", "#2E6DA4", "#2C2A29", "#565554", "#E7DCC4"

val = Values("ch22_04")


def addv(key, x, n):
    """Add sig(x, n); return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def fixed(key, x, d):
    """Add x with d decimals; return the printed value as a float."""
    return float(val.add(key, f"{x:.{d}f}"))


def comma(x):
    """Integer with a thousands comma for five or more digits; four-digit numbers ungrouped (packet rule)."""
    n = int(round(x))
    return f"{n:,}" if abs(n) >= 10000 else str(n)


def sci(x, n):
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def dec(s):
    return Decimal(s)


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
H, C, KB, MU, EPS0 = const("h"), const("c"), const("k_B"), const("m_u"), const("epsilon_0")
C_CM = C * 100                                                   # cm s-1
NUC = DATA["nuclides"]
AR = {k: NUC[k]["relative_atomic_mass"]["value"] for k in ("H-1", "N-14", "O-16", "Cl-35", "Cl-37")}
AB35 = NUC["Cl-35"]["isotopic_composition"]["value"]
AB37 = NUC["Cl-37"]["isotopic_composition"]["value"]
SPIN_N = NUC["N-14"]["spin_parity_nubase2020"]["value"]["I_numeric"]
SPIN_O = NUC["O-16"]["spin_parity_nubase2020"]["value"]["I_numeric"]
assert SPIN_N == 1.0 and SPIN_O == 0.0
HCL = species("HCl", "diatomic_constants_X_huber_herzberg")
HO = species("HCl", "rovib_higher_order_huber_herzberg")
N2 = species("N2", "diatomic_constants_X_huber_herzberg")
O2 = species("O2", "diatomic_constants_X_huber_herzberg")
POL = {k: species(k, "polarizability_cccbdb") for k in ("N2", "O2", "CO2")}
PANEL = DATA["materials"]["beehive_panel_pk2"]["raman_identification_retko"]["value"]
T = 298.0                                                        # K (packet: room temperature is 298 K)
KT_HC = KB * T / (H * C_CM)                                      # cm-1
C2 = H * C_CM / KB                                               # cm K (second radiation constant)


def mu_u(a, b):
    return AR[a] * AR[b] / (AR[a] + AR[b])


MU35, MU37 = mu_u("H-1", "Cl-35"), mu_u("H-1", "Cl-37")
RHO = math.sqrt(MU35 / MU37)                                     # isotope ratio rho = (mu/mu_i)^1/2


class Diatomic:
    """Term values of one isotopologue from Dunham-type constants (cm-1)."""

    def __init__(self, we, wexe, weye, weze, be, ae, g2, g3, de, d1, d2):
        self.we, self.wexe, self.weye, self.weze = we, wexe, weye, weze
        self.be, self.ae, self.g2, self.g3 = be, ae, g2, g3
        self.de, self.d1, self.d2 = de, d1, d2

    def G(self, v):
        x = v + 0.5
        return self.we * x - self.wexe * x ** 2 + self.weye * x ** 3 + self.weze * x ** 4

    def B(self, v):
        x = v + 0.5
        return self.be - self.ae * x + self.g2 * x ** 2 + self.g3 * x ** 3

    def D(self, v):
        x = v + 0.5
        return self.de + self.d1 * x + self.d2 * x ** 2

    def F(self, v, J):
        jj = J * (J + 1)
        return self.B(v) * jj - self.D(v) * jj ** 2

    def nu0(self):
        return self.G(1) - self.G(0)

    def R(self, J):
        return self.nu0() + self.F(1, J + 1) - self.F(0, J)

    def P(self, J):
        return self.nu0() + self.F(1, J - 1) - self.F(0, J)


AV, DV = HO["alpha_v_terms"], HO["D_v_terms"]
H35 = Diatomic(HCL["omega_e"], HCL["omega_e_x_e"], HCL["omega_e_y_e"], HO["omega_e_z_e"],
               HCL["B_e"], HCL["alpha_e"], AV["(v+1/2)^2"], AV["(v+1/2)^3"],
               HCL["D_e_centrifugal"], DV["(v+1/2)"], DV["(v+1/2)^2"])
# Isotope scaling (registry derive; Dunham Y_kl ~ mu^-(k/2 + l)): rho^k for the vibrational terms,
# rho^2 for B, rho^3 for alpha, rho^4 and rho^5 for the higher alpha terms, rho^4 for D, then rho^5, rho^6
H37 = Diatomic(H35.we * RHO, H35.wexe * RHO ** 2, H35.weye * RHO ** 3, H35.weze * RHO ** 4,
               H35.be * RHO ** 2, H35.ae * RHO ** 3, H35.g2 * RHO ** 4, H35.g3 * RHO ** 5,
               H35.de * RHO ** 4, H35.d1 * RHO ** 5, H35.d2 * RHO ** 6)

# registry-note checks (work/ch21/registry_values.md, 22.4): B0 10.4403, B1 10.1362, R(0) 2906.25, P(1) 2865.10,
# gap 41.15, H37Cl fundamental 2883.87, isotope shift -2.11, rho 0.999243
assert f"{H35.B(0):.4f}" == "10.4403" and f"{H35.B(1):.4f}" == "10.1362"
assert f"{H35.R(0):.2f}" == "2906.25" and f"{H35.P(1):.2f}" == "2865.10"
assert f"{H35.R(1):.2f}" == "2925.90" and f"{H35.P(2):.2f}" == "2843.63"
assert f"{H35.nu0():.2f}" == "2885.98" and f"{H37.nu0():.2f}" == "2883.87" and f"{RHO:.6f}" == "0.999243"

# ---------------------------------------------------------------------------------------
# Constants and conditions as printed
# ---------------------------------------------------------------------------------------
val.add("s224-T", "298")
kthc_p = addv("s224-kthc", KT_HC, 4)                             # 207.1 cm-1
c2_p = addv("s224-c2", C2, 5)                                    # 1.4388 cm K

# ---------------------------------------------------------------------------------------
# The HCl band: origin, branches, gap, table of lines
# ---------------------------------------------------------------------------------------
nu0_35 = fixed("s224-nu0", H35.nu0(), 2)                         # 2885.98
nu0_37 = fixed("s224-nu0-37", H37.nu0(), 2)                      # 2883.87
shift_p = fixed("s224-shift", nu0_35 - nu0_37, 2)                # 2.11
assert f"{H35.nu0() - H37.nu0():.2f}" == f"{shift_p:.2f}"
b0_reg = H35.B(0)
b1_reg = H35.B(1)
val.add("s224-b0-reg", sig(b0_reg, 4))                           # 10.44, as 22.2's table (same registry source)
val.add("s224-b1-reg", sig(b1_reg, 4))                           # 10.14

LINES = {}
for tag, mol in (("35", H35), ("37", H37)):
    for J in range(0, 4):
        LINES[(tag, "R", J)] = fixed(f"s224-tab-r{J}-{tag}", mol.R(J), 2)
        if J >= 1:
            LINES[(tag, "P", J)] = fixed(f"s224-tab-p{J}-{tag}", mol.P(J), 2)
gap_p = fixed("s224-gap", LINES[("35", "R", 0)] - LINES[("35", "P", 1)], 2)   # 41.15
spacing_r = LINES[("35", "R", 1)] - LINES[("35", "R", 0)]
spacing_p = LINES[("35", "P", 1)] - LINES[("35", "P", 2)]
fixed("s224-sp-r", spacing_r, 2)                                 # 19.65 (R lines close up)
fixed("s224-sp-p", spacing_p, 2)                                 # 21.47 (P lines spread)
val.add("s224-gap-ratio", sig(gap_p / spacing_r, 2))             # the gap is about twice a spacing
# lines far out in the band, R(9) and P(10): the spacings change along the branches
JR, JP = 9, 10
val.add("s224-jr", str(JR))
val.add("s224-jp", str(JP))
fixed("s224-sp-rfar", H35.R(JR) - H35.R(JR - 1), 2)
fixed("s224-sp-pfar", H35.P(JP - 1) - H35.P(JP), 2)              # both far spacings end at the named line
assert H35.R(JR) - H35.R(JR - 1) < spacing_r and H35.P(JP - 1) - H35.P(JP) > spacing_p

# isotope doubling: intensity ratio and the splitting near the center and far out
val.add("s224-ab35", f"{100 * AB35:.2f}")                        # 75.76 percent
val.add("s224-ab37", f"{100 * AB37:.2f}")
val.add("s224-abratio", sig(AB35 / AB37, 3))                     # 3.13
JFAR = 8
val.add("s224-jfar", str(JFAR))
spl_r0 = H35.R(0) - H37.R(0)
spl_rfar = H35.R(JFAR) - H37.R(JFAR)
spl_pfar = H35.P(JFAR) - H37.P(JFAR)
fixed("s224-spl-r0", spl_r0, 2)
fixed("s224-spl-rfar", spl_rfar, 2)                              # grows along R
fixed("s224-spl-pfar", spl_pfar, 2)                              # shrinks along P
assert spl_rfar > spl_r0 > shift_p - 0.01 and spl_pfar < shift_p
val.add("s224-rho", f"{RHO:.6f}")
val.add("s224-mu35", sig(MU35, 6))                               # 0.979593 u (16.3's value)
val.add("s224-mu37", sig(MU37, 6))                               # 0.981077 u
val.add("s224-muratio", sig(MU37 / MU35, 5))                     # 1.0015

# ---------------------------------------------------------------------------------------
# Worked example: B0 and B1 of H35Cl by combination differences (lowest J), then r0 and r1
# ---------------------------------------------------------------------------------------
r0, r1, r2 = LINES[("35", "R", 0)], LINES[("35", "R", 1)], LINES[("35", "R", 2)]
p1, p2, p3 = LINES[("35", "P", 1)], LINES[("35", "P", 2)], LINES[("35", "P", 3)]
d0 = fixed("s224-ex-d0", r0 - p2, 2)                             # R(0) - P(2) = 6 B0
d1 = fixed("s224-ex-d1", r1 - p1, 2)                             # R(1) - P(1) = 6 B1
d0b = fixed("s224-ex-d0b", r1 - p3, 2)                           # R(1) - P(3) = 10 B0 (check, J = 2)
d1b = fixed("s224-ex-d1b", r2 - p2, 2)                           # R(2) - P(2) = 10 B1
B0_ex = addv("s224-ex-b0", d0 / 6, 4)                            # 10.44
B1_ex = addv("s224-ex-b1", d1 / 6, 4)                            # 10.14
B0_exb = addv("s224-ex-b0b", d0b / 10, 4)
B1_exb = addv("s224-ex-b1b", d1b / 10, 4)
assert sig(B0_ex, 4) == sig(b0_reg, 4), (d0 / 6, b0_reg)         # agrees with 22.2's table at four figures
# B1 from R(1) - P(1) lies 6 D1 = 0.003 cm-1 below the registry B1 (centrifugal distortion), so its fourth
# figure is low by one (10.13 against 10.14): the text says so; the bond length r1 is the same at four figures
assert abs(B1_ex - b1_reg) < 0.011, (d1 / 6, b1_reg)
assert abs((d1 / 6 + 6 * H35.D(1)) - b1_reg) < 0.0006 and abs((d0 / 6 + 6 * H35.D(0)) - b0_reg) < 0.0006
val.add("s224-ex-6d", sig(6 * H35.D(1), 1))                       # 0.003 cm-1
# the J = 2 differences fall lower by centrifugal distortion (registry note); state it, print them
assert B0_exb <= B0_ex and B1_exb <= B1_ex
# v2 (flag N1, PC-031/D24): from the combination differences at full precision, not from the
# printed 10.44 and 10.13 (v1 printed 0.31 and 3.0)
val.add("s224-ex-dB", sig((d0 - d1) / 6, 2))                     # 0.30 cm-1
val.add("s224-ex-dBpct", sig(100 * (d0 - d1) / d0, 2))           # 2.9 percent
# bond lengths by 22.2's method: I = h/(8 pi^2 c B), r = (I/mu)^(1/2); mu to six figures (16.3's value),
# h/(8 pi^2 c) to five figures in kg m2 cm-1, I and r from the printed four-figure B
mu35_p = float(sig(MU35, 6))
mukg_p = add_sci("s224-ex-mukg", mu35_p * MU, 6)                 # 1.62665e-27 kg
kconst = H / (8 * math.pi ** 2 * C_CM)                           # kg m2 cm-1
kconst_p = add_sci("s224-ex-k", kconst, 5)                       # 2.7993e-46 kg m2 cm-1
I0_p = add_sci("s224-ex-i0", kconst_p / B0_ex, 4)
I1_p = add_sci("s224-ex-i1", kconst_p / B1_ex, 4)
rr0 = addv("s224-ex-r0", math.sqrt(I0_p / mukg_p) * 1e12, 4)     # 128.4 pm
rr1 = addv("s224-ex-r1", math.sqrt(I1_p / mukg_p) * 1e12, 4)     # 130.3 pm
assert sig(math.sqrt(kconst / (b0_reg * MU35 * MU)) * 1e12, 4) == sig(rr0, 4)
assert sig(math.sqrt(kconst / (b1_reg * MU35 * MU)) * 1e12, 4) == sig(rr1, 4)
val.add("s224-ex-dr", sig(rr1 - rr0, 2))                         # 1.9 pm
re_pm = HCL["r_e"] * 100
val.add("s224-re", f"{re_pm:.2f}")                               # 127.46 pm (16.3's r_e, rounded)
# Your turn: band origin from R(0) and P(1) and the two constants:
# R(0) + P(1) = 2 nu0 + 2 (B1 - B0)  ->  nu0 = [R(0) + P(1)]/2 + (B0 - B1)
# v2 (PC-031, D24): B0 - B1 carried from the two combination differences, not from the printed
# four-figure constants (v1 used 10.44 - 10.13 = 0.31 and printed 2885.99)
dB_yt = (d0 - d1) / 6
val.add("s224-yt-dB", sig(dB_yt, 3))                             # 0.303 cm-1
nu0_yt = (r0 + p1) / 2 + dB_yt
fixed("s224-yt-half", (r0 + p1) / 2, 3)
fixed("s224-yt-nu0", nu0_yt, 2)                                  # 2885.98 (v1 2885.99)
assert abs(nu0_yt - nu0_35) < 0.03, (nu0_yt, nu0_35)

# ---------------------------------------------------------------------------------------
# Raman scattering: polarizability, the anti-Stokes to Stokes ratio of N2's vibration
# ---------------------------------------------------------------------------------------
alpha_n2 = 4 * math.pi * EPS0 * POL["N2"] * 1e-30      # C m2 V-1
add_sci("s224-alpha-n2", alpha_n2, 4)                            # 1.903e-40
val.add("s224-alpha-ratio", sig(POL["CO2"] / POL["N2"], 2))   # 1.5

N2T = Diatomic(N2["omega_e"], N2["omega_e_x_e"], N2["omega_e_y_e"], 0.0, N2["B_e"], N2["alpha_e"],
               0.0, 0.0, 0.0, 0.0, 0.0)
O2T = Diatomic(O2["omega_e"], O2["omega_e_x_e"], O2["omega_e_y_e"], 0.0, 0.0, O2["alpha_e"], 0.0, 0.0,
               0.0, 0.0, 0.0)
fund_n2 = N2T.nu0()
fund_o2 = O2T.nu0()
assert f"{fund_n2:.2f}" == "2329.91" and f"{fund_o2:.2f}" == "1556.39"   # registry note, 22.3
fn2_p = fixed("s224-n2-fund", fund_n2, 1)                        # 2329.9
fo2_p = fixed("s224-o2-fund", fund_o2, 1)                        # 1556.4
ratio_pop = math.exp(-fn2_p / kthc_p)
ratio_pop_p = add_sci("s224-n2-asr", ratio_pop, 2)               # 1.3e-5
assert sci(math.exp(-fund_n2 / KT_HC), 2) == sci(ratio_pop, 2)
val.add("s224-n2-asr-exp", sig(fn2_p / kthc_p, 4))               # exponent 11.25

# lasers: a green 532 nm laser (chosen, a common choice) and the near-infrared 785 nm line of the In practice
LAM_G = 532.0
LAM_IR = float(PANEL["laser_wavelengths_nm"][0])                 # 785 nm (Retko et al.)
assert LAM_IR == 785.0
val.add("s224-lam-g", "532")
val.add("s224-lam-ir", "785")
# the wavelengths carry three figures (+-0.5 nm, about +-18 and +-8 cm-1), so the laser wavenumbers and the
# scattered wavenumbers print to the nearest 10 cm-1 and the scattered wavelengths to three figures (N4)
nu_g = 1e7 / LAM_G
nu_ir = 1e7 / LAM_IR
nug_p = float(sig(nu_g, 4))                                      # 18800
nuir_p = float(sig(nu_ir, 4))                                    # 12740
val.add("s224-nu-g", comma(nug_p))                               # 18,800 cm-1 (text mode only)
val.add("s224-nu-ir", comma(nuir_p))                             # 12,740 cm-1


def tens(x):
    """A scattered wavenumber to the nearest 10 cm-1 (the precision of the laser wavenumber)."""
    return float(round(x, -1))


def nm3(nu):
    """Wavelength in nm, to three figures, of a printed wavenumber in cm-1."""
    return sig(1e7 / nu, 3)
# frequency factor of the scattered light for N2's pair at 532 nm, (nu_aS/nu_S)^4, hedged in the text
ff = ((nug_p + fn2_p) / (nug_p - fn2_p)) ** 4
val.add("s224-n2-ff", sig(ff, 2))                                # 2.7

# misconception: O2's vibrational Stokes line with the two lasers (both shifted by the fundamental, 1556.4)
o2s_g = tens(nug_p - fo2_p)                                      # 17240 cm-1
o2s_ir = tens(nuir_p - fo2_p)                                    # 11180 cm-1
val.add("s224-mc-o2-g-nm", nm3(o2s_g))                           # 580 nm
val.add("s224-mc-o2-ir-nm", nm3(o2s_ir))                         # 894 nm

# ---------------------------------------------------------------------------------------
# Rotational Raman of 14N2 (Figure 2): B0, lines at B(4J + 6), spin weights 2 : 1
# ---------------------------------------------------------------------------------------
B0_n2 = N2T.B(0)
assert f"{B0_n2:.5f}" == "1.98958"                               # registry note
bn2_p = addv("s224-n2-b0", B0_n2, 4)                             # 1.990
first_p = addv("s224-n2-first", 6 * bn2_p, 4)                    # 11.94
spac_p = addv("s224-n2-spacing", 4 * bn2_p, 3)                   # 7.96
assert sig(6 * B0_n2, 4) == sig(first_p, 4) and sig(4 * B0_n2, 3) == sig(spac_p, 3)
# reading B back from the figure: the Stokes lines J = 0 and J = 10, ten spacings
JREAD = 10
val.add("s224-n2-jread", str(JREAD))
val.add("s224-n2-forty", str(4 * JREAD))                         # ten spacings of 4B
val.add("s224-spin-n", f"{SPIN_N:.0f}")                          # 1 (NUBASE2020)
val.add("s224-spin-o", f"{SPIN_O:.0f}")                          # 0
val.add("s224-n2-jread-n", str(JREAD + 1))
s0 = B0_n2 * 6
s10 = B0_n2 * (4 * JREAD + 6)
s0_p = fixed("s224-n2-s0", s0, 2)
s10_p = fixed("s224-n2-s10", s10, 2)
span_p = fixed("s224-n2-span", s10_p - s0_p, 2)
bread_p = addv("s224-n2-bread", span_p / (4 * JREAD), 4)
assert sig(bread_p, 4) == sig(B0_n2, 4)
# nuclear spin weights from counting: (2I+1)(I+1) symmetric, (2I+1)I antisymmetric spin states
nstates = int((2 * SPIN_N + 1) ** 2)
nsym = int((2 * SPIN_N + 1) * (SPIN_N + 1))
nanti = int((2 * SPIN_N + 1) * SPIN_N)
assert (nstates, nsym, nanti) == (9, 6, 3)
val.add("s224-ns-per", str(int(2 * SPIN_N + 1)))                 # 3
val.add("s224-ns-all", str(nstates))
val.add("s224-ns-sym", str(nsym))
val.add("s224-ns-anti", str(nanti))
val.add("s224-ns-ratio", str(nsym // nanti))                     # 2
# counts in running prose are spelled out (style guide 7: one to nine in words)
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
         9: "nine", 10: "ten"}
val.add("s224-ns-per-w", WORDS[int(2 * SPIN_N + 1)])
val.add("s224-ns-all-w", WORDS[nstates])
val.add("s224-ns-sym-w", WORDS[nsym])
val.add("s224-ns-anti-w", WORDS[nanti])
assert nsym // nanti == 2
val.add("s224-ns-ratio-w", "twice")                              # 2 : 1
val.add("s224-n2-jread-w", WORDS[JREAD])
# C22.3 solution: the (2I+1) states with m_a = m_b and the (2I+1)(2I)/2 pairs with different m
npairs = int((2 * SPIN_N + 1) * (2 * SPIN_N) / 2)
assert nsym == int(2 * SPIN_N + 1) + npairs and nanti == npairs
val.add("s224-ns-pairs-w", WORDS[npairs])                        # three


def wN(J):
    return nsym if J % 2 == 0 else nanti


def pt(J):
    """Line-strength factor for the pair J, J + 2 of a linear rotor (the standard Placzek-Teller form)."""
    return (J + 1) * (J + 2) / (2 * J + 3)


JMAX_R = 24
raman = []                                                       # (J, side, shift relative to laser, height)
for J in range(0, JMAX_R + 1):
    sh = B0_n2 * (4 * J + 6)
    pS = wN(J) * math.exp(-B0_n2 * J * (J + 1) / KT_HC)          # per state of the starting level J
    pA = wN(J) * math.exp(-B0_n2 * (J + 2) * (J + 3) / KT_HC)    # per state of the starting level J + 2
    # x is the Raman shift as the text defines it, nu_in - nu: positive for Stokes lines (P3, S6, ST27)
    raman.append((J, "Stokes", sh, pS * pt(J)))
    raman.append((J, "anti-Stokes", -sh, pA * pt(J)))
hmax = max(r[3] for r in raman)
raman = [(J, s, x, h / hmax) for J, s, x, h in raman]
strongS = max((r for r in raman if r[1] == "Stokes"), key=lambda r: r[3])
val.add("s224-n2-jstrong", str(strongS[0]))
# the anti-Stokes partner of the pair J = 6, J = 8 is weaker by the Boltzmann factor of the step 30 B
JPAIR = 6
step = B0_n2 * (4 * JPAIR + 6)
val.add("s224-n2-jpair", str(JPAIR))
val.add("s224-n2-jpair2", str(JPAIR + 2))
val.add("s224-n2-step", sig(step, 3))                            # 59.7 cm-1
val.add("s224-n2-bf", sig(math.exp(-float(sig(step, 3)) / kthc_p), 2))   # 0.75
assert sig(math.exp(-step / KT_HC), 2) == sig(math.exp(-float(sig(step, 3)) / kthc_p), 2)
# alternation visible in the figure: neighbors around the strongest line (near the first lines the
# neighbor ratio is smaller, 1.13 for J = 0/1: the 2 : 1 is the ratio of the spin weights of the levels)
hs = {r[0]: r[3] for r in raman if r[1] == "Stokes"}
val.add("s224-n2-alt", sig(hs[6] / hs[7], 2))                    # J = 6 against J = 7, about 2
assert hs[0] / hs[1] < 1.5 and abs(hs[6] / hs[7] - 2) < 0.1
# the anti-Stokes/Stokes ratio falls along the spectrum: the last pair inside the plotted range (XL below)
XL = 125
JEDGE = max(J for J in range(0, JMAX_R + 1) if B0_n2 * (4 * J + 6) <= XL)
val.add("s224-n2-bf-edge", sig(math.exp(-B0_n2 * (4 * JEDGE + 6) / KT_HC), 2))   # about 0.55

# ---------------------------------------------------------------------------------------
# In practice: ultramarine on a painted beehive panel (Retko et al. 2020)
# ---------------------------------------------------------------------------------------
band = PANEL["ultramarine_band_cm-1"]
val.add("s224-ip-year", str(PANEL["panel_year"]))                # 1882
val.add("s224-ip-band", str(band))                               # 547
ip_sc = tens(nuir_p - band)                                      # 12190 cm-1
val.add("s224-ip-nm", nm3(ip_sc))                                # 820 nm
val.add("s224-ip-w", sig(PANEL["panel_size_cm"][0], 2))          # 13 cm
val.add("s224-ip-h", sig(PANEL["panel_size_cm"][1], 2))          # 35 cm

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 H37Cl from its four computed lines
q = {k[2]: v for k, v in LINES.items() if k[0] == "37" and k[1] == "R"}
pq = {k[2]: v for k, v in LINES.items() if k[0] == "37" and k[1] == "P"}
p1d0 = fixed("s224-p1-d0", q[0] - pq[2], 2)
p1d1 = fixed("s224-p1-d1", q[1] - pq[1], 2)
p1b0 = addv("s224-p1-b0", p1d0 / 6, 4)
p1b1 = addv("s224-p1-b1", p1d1 / 6, 4)
assert sig(p1b0, 4) == sig(H37.B(0), 4) and sig(p1b1, 4) == sig(H37.B(1), 4)
# B0(37)/B0(35) from the ratio of the two printed combination differences R(0) - P(2): the isotope effect
# (0.15 percent) is below the rounding of four-figure constants (10.42/10.44 = 0.998); the distortion term
# lowers both differences by nearly the same fraction and cancels in the ratio (S4, P7)
p1ratio = float(val.add("s224-p1-ratio", sig(p1d0 / d0, 4)))     # 62.53/62.62 = 0.9986
p1muinv = float(val.add("s224-p1-muinv", sig(MU35 / MU37, 4)))   # 0.9985
assert abs(p1ratio - p1muinv) < 2.5e-4 and abs((H37.R(0) - H37.P(2)) / (H35.R(0) - H35.P(2)) - MU35 / MU37) < 2e-5
val.add("s224-p1-ratio4", sig(p1b0 / B0_ex, 3))                  # 0.998 from the four-figure constants
# chapter editor (flag C23): the item asks for B1 and r1 of H37Cl by 22.2's method (not the reduced-mass
# ratio of 16.3's item); mu to six figures as in the Worked example, I and r from the printed B1
mukg37_p = add_sci("s224-p1-mukg", float(sig(MU37, 6)) * MU, 6)  # 1.62912e-27 kg
I1_37_p = add_sci("s224-p1-i1", kconst_p / p1b1, 4)
r1_37 = addv("s224-p1-r1", math.sqrt(I1_37_p / mukg37_p) * 1e12, 4)   # 130.3 pm
assert sig(r1_37, 4) == sig(rr1, 4)                              # the same as H35Cl at four figures
assert sig(math.sqrt(kconst / (H37.B(1) * MU37 * MU)) * 1e12, 4) == sig(r1_37, 4)
# P2 (math skill) band-origin shift from the reduced masses, harmonic scaling, from the printed masses (N1)
mu35_6, mu37_6 = float(sig(MU35, 6)), float(sig(MU37, 6))
x_ = mu37_6 / mu35_6 - 1
x_m, x_e = sci(x_, 5)                                            # 1.5149e-3
val.add("s224-p2-x-m", x_m)
val.add("s224-p2-x-e", x_e)
from decimal import ROUND_HALF_UP  # noqa: E402
rho_dec = (1 - Decimal(x_m).scaleb(int(x_e)) / 2).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
rho_lin = float(val.add("s224-p2-rho", str(rho_dec)))           # 0.999243 (linear approximation)
assert abs(rho_lin - RHO) < 2e-6, (rho_lin, RHO)   # second-order term 3x^2/8
sh_h = nu0_35 * (1 - rho_lin)
val.add("s224-p2-shift", sig(sh_h, 3))                           # 2.18 cm-1
assert abs(sh_h - shift_p) < 0.1
# P3 N2 lines with the 532 nm laser, and the Stokes line with 785 nm (nearest 10 cm-1, three-figure nm)
n2s = tens(nug_p - fn2_p)
n2a = tens(nug_p + fn2_p)
n2s_ir = tens(nuir_p - fn2_p)
val.add("s224-p3-s", comma(n2s))                                 # 16,470 cm-1
val.add("s224-p3-a", comma(n2a))                                 # 21,130 cm-1
val.add("s224-p3-sir", comma(n2s_ir))                            # 10,410 cm-1
val.add("s224-p3-s-nm", nm3(n2s))                                # 607 nm
val.add("s224-p3-a-nm", nm3(n2a))                                # 473 nm
val.add("s224-p3-sir-nm", nm3(n2s_ir))                           # 961 nm
# P4 O2 population ratio at 298 K and in the chapter's flame at 1500 K (chapter editor, flag C18: 22.1's
# flame, printed through 22.1's key s221-p3-T)
TF = 1500.0
with open(os.path.join(ROOT, "compute", "out", "ch22_01.tex"), encoding="utf-8") as fh:
    assert "\\opchemsetval{s221-p3-T}{1500}" in fh.read()
ktf = KB * TF / (H * C_CM)
ktf_p = addv("s224-p4-kthc", ktf, 4)                             # 1390 cm-1
r298 = math.exp(-fo2_p / kthc_p)
rf = math.exp(-fo2_p / ktf_p)
x298_p = float(val.add("s224-p4-x298", sig(fo2_p / kthc_p, 4)))  # 7.515
xf_p = float(val.add("s224-p4-xf", sig(fo2_p / ktf_p, 4)))       # 1.120
r298_p = add_sci("s224-p4-r298", math.exp(-x298_p), 3)           # 5.45e-4, from the printed exponent
rf_p = float(val.add("s224-p4-rf", sig(math.exp(-xf_p), 2)))     # 0.33
assert sci(r298, 3) == sci(math.exp(-x298_p), 3) and sig(rf, 2) == sig(math.exp(-xf_p), 2)
val.add("s224-p4-gain", f"{float(sig(math.exp(-xf_p) / r298_p, 2)):.0f}")   # about 600 times
assert sci(math.exp(-fund_o2 / KT_HC), 3) == sci(r298, 3)
# C1 B_e and r_e from B0 and B1 (printed), compared with 16.3's r_e; B_e exact from the printed values
# v2 (flag N2, PC-031/D24): B_e, I_e and r_e carried at full precision from the two combination
# differences (v1 fed the printed 10.44, 10.13, h/8pi^2c and mu back in: 10.60, 127.4 pm)
be_c = d0 / 6 + 0.5 * (d0 - d1) / 6                              # 10.588
be_c_p = float(val.add("s224-c1-be", sig(be_c, 4)))             # 10.59
ie_p = add_sci("s224-c1-ie", kconst / be_c, 4)
re_c = addv("s224-c1-re", math.sqrt(kconst / be_c / (MU35 * MU)) * 1e12, 4)   # 127.5 pm
assert abs(re_c - re_pm) < 0.1
val.add("s224-c1-be-reg", sig(HCL["B_e"], 4))                    # 10.59
SPIN_H = NUC["H-1"]["spin_parity_nubase2020"]["value"]
val.add("s224-spin-h", SPIN_H["I"])                              # 1/2 (H-1, NUBASE2020)
assert SPIN_H["I"] == "1/2" and SPIN_H["I_numeric"] == 0.5
# C2 Raman thermometer: population ratio 0.107 (chosen for illustration so that the flame comes out at the
# chapter's 1500 K, chapter editor, flag C18), N2's vibration
RAT = 0.107
val.add("s224-c2-ratio", "0.107")
lnr = math.log(1 / RAT)
lnr_p = addv("s224-c2-ln", lnr, 4)                               # 2.303
tc2 = c2_p * fn2_p / lnr_p
val.add("s224-c2-t", f"{float(sig(tc2, 3)):.0f}")                # 1500 K
assert f"{float(sig(tc2, 3)):.0f}" == f"{TF:.0f}"
assert sig(C2 * fund_n2 / lnr, 3) == sig(tc2, 3)
val.add("s224-c2-prod", sig(c2_p * fn2_p, 5))                    # 3352.2 cm K... printed product
# C3 H2: from the registry spin 1/2, (2I+1)^2 = 4 states, (2I+1)(I+1) = 3 symmetric, (2I+1)I = 1 antisymmetric (N8)
IH = SPIN_H["I_numeric"]
h_per = int(round(2 * IH + 1))
h_all, h_sym, h_anti = h_per ** 2, int(round(h_per * (IH + 1))), int(round(h_per * IH))
assert (h_all, h_sym, h_anti) == (4, 3, 1)
val.add("s224-c3-h-sym", str(h_sym))                             # in the ratio 3 : 1
val.add("s224-c3-h-anti", str(h_anti))
val.add("s224-c3-h-per-w", WORDS[h_per])                         # two (prose, spelled out)
val.add("s224-c3-h-all-w", WORDS[h_all])                         # four
val.add("s224-c3-h-sym-w", WORDS[h_sym])                         # three
val.add("s224-c3-h-anti-w", WORDS[h_anti])                       # one
# P (new, Eq. 22.1 forward): lines of CO's fundamental band from its band origin and two rotational constants
CO = species("CO", "diatomic_constants_X_huber_herzberg")
COT = Diatomic(CO["omega_e"], CO["omega_e_x_e"], 0.0, 0.0, CO["B_e"], CO["alpha_e"], 0.0, 0.0, 0.0, 0.0, 0.0)
assert f"{COT.nu0():.2f}" == "2143.24"                           # registry note (22.1, 22.3)
co_nu0 = fixed("s224-pco-nu0", COT.nu0(), 2)                     # 2143.24
co_b0 = addv("s224-pco-b0", COT.B(0), 4)                         # 1.923
co_b1 = addv("s224-pco-b1", COT.B(1), 4)                         # 1.905
co_r0 = fixed("s224-pco-r0", co_nu0 + 2 * co_b1, 2)
co_r1 = fixed("s224-pco-r1", co_nu0 + 6 * co_b1 - 2 * co_b0, 2)
co_p1 = fixed("s224-pco-p1", co_nu0 - 2 * co_b0, 2)
co_p2 = fixed("s224-pco-p2", co_nu0 + 2 * co_b1 - 6 * co_b0, 2)
fixed("s224-pco-gap", co_r0 - co_p1, 2)
fixed("s224-pco-2b1", 2 * co_b1, 3)
fixed("s224-pco-2b0", 2 * co_b0, 3)
fixed("s224-pco-6b1", 6 * co_b1, 3)
fixed("s224-pco-6b0", 6 * co_b0, 3)
fixed("s224-pco-sum", co_b0 + co_b1, 3)
assert abs(co_r0 - (COT.nu0() + COT.F(1, 1) - COT.F(0, 0))) < 0.01
assert abs(co_p2 - (COT.nu0() + COT.F(1, 1) - COT.F(0, 2))) < 0.01

# ---------------------------------------------------------------------------------------
# Figure 1: HCl band, both isotopes, heights from the lower-level population x abundance
# ---------------------------------------------------------------------------------------
JMAX = 13
band_lines = []
for tag, mol, ab in (("H35Cl", H35, AB35), ("H37Cl", H37, AB37)):
    for J in range(0, JMAX + 1):
        pop = (2 * J + 1) * math.exp(-mol.F(0, J) / KT_HC) * ab
        band_lines.append((tag, "R", J, mol.R(J), pop))
        if J >= 1:
            band_lines.append((tag, "P", J, mol.P(J), pop))
hm = max(b[4] for b in band_lines)
band_lines = [(t, br, J, x, p / hm) for t, br, J, x, p in band_lines]
jstrong_hcl = max((b for b in band_lines if b[0] == "H35Cl"), key=lambda b: b[4])[2]
val.add("s224-fig1-jstrong", str(jstrong_hcl))
xmin = min(b[3] for b in band_lines if b[4] > 0.01)
xmax = max(b[3] for b in band_lines if b[4] > 0.01)

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02, "xtick.direction": "out", "ytick.direction": "out",
})
from matplotlib import font_manager  # noqa: E402
font_manager.fontManager.addfont(os.path.join(ROOT, "fonts", "STIXTwoMath-Regular.otf"))
plt.rcParams["mathtext.cal"] = "STIX Two Math"   # D30: only \mathcal is STIX, for the nu
DASH = (0, (5, 2))                                               # palette series 2 (B4)
RANGE_A, RANGE_B = (2600, 3120), (2836, 2934)                    # axis ranges, also in the long description
fig, (axa, axb) = plt.subplots(2, 1, figsize=(3.25, 3.6), gridspec_kw={"height_ratios": [1, 1]})
fig.subplots_adjust(hspace=0.55)
for ax, (lo, hi) in ((axa, RANGE_A), (axb, RANGE_B)):
    for t, br, J, x, p in band_lines:
        if not (lo <= x <= hi):
            continue
        if t == "H35Cl":
            ax.plot([x, x], [0, p], color=GARNET, lw=1.3, solid_capstyle="butt")
        else:
            ax.plot([x, x], [0, p], color=BLUE, lw=1.1, ls=DASH)
            if ax is axb:
                ax.plot([x], [p], marker="o", ms=2.6, mfc="white", mec=BLUE, mew=0.8)
    ax.axvline(nu0_35, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
    ax.set_xlim(lo, hi)
    ax.set_ylim(0, 1.42)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("Relative height")
    ax.text(0.985, 0.95, "(a)" if ax is axa else "(b)", transform=ax.transAxes, ha="right", va="top",
            fontsize=8, fontweight="bold")
axa.set_xlabel(r"Wavenumber, $\tilde{\mathcal{\nu}}$/cm$^{-1}$")
axb.set_xlabel(r"Wavenumber, $\tilde{\mathcal{\nu}}$/cm$^{-1}$")
axa.text(2760, 1.08, "P branch", ha="center", fontsize=7.5)
axa.text(3000, 1.08, "R branch", ha="center", fontsize=7.5)
axa.text(nu0_35, 1.24, "band origin", ha="center", fontsize=7,
         bbox=dict(facecolor="white", edgecolor="none", pad=0.6))
axa.annotate("", xy=(LINES[("35", "P", 1)], 0.55), xytext=(LINES[("35", "R", 0)], 0.55),
             arrowprops=dict(arrowstyle="<->", color=SLATE, lw=0.6, shrinkA=0, shrinkB=0))
axa.text(nu0_35 + 3, 0.6, "gap", ha="center", va="bottom", fontsize=7)
# panel b labels for the four central lines
for (tag, br, J) in (("35", "P", 2), ("35", "P", 1), ("35", "R", 0), ("35", "R", 1)):
    x = LINES[(tag, br, J)]
    p = [b[4] for b in band_lines if b[0] == "H35Cl" and b[1] == br and b[2] == J][0]
    axb.text(x - 0.6, p + 0.06, f"{br}({J})", ha="center", va="bottom", fontsize=7)
xr1 = LINES[("35", "R", 1)]
pr1 = [b[4] for b in band_lines if b[0] == "H35Cl" and b[1] == "R" and b[2] == 1][0]
# isotope labels inside the panel, to the left of the R(1) pair: the H35Cl leader passes above the short
# H37Cl stick, and the H37Cl leader reaches its own stick from the left, so no leader crosses a stick (B2)
xr1b = H37.R(1)
pr1b = [b[4] for b in band_lines if b[0] == "H37Cl" and b[1] == "R" and b[2] == 1][0]
axb.annotate("H$^{35}$Cl", xy=(xr1, pr1 * 0.8), xytext=(xr1b - 3.0, pr1 * 0.8), fontsize=7, color=GARNET,
             ha="right", va="center",
             arrowprops=dict(arrowstyle="-", color=GARNET, lw=0.5, shrinkA=0, shrinkB=1))
axb.annotate("H$^{37}$Cl", xy=(xr1b, pr1b * 0.6), xytext=(xr1b - 3.0, pr1b * 0.6), fontsize=7, color=BLUE,
             ha="right", va="center",
             arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.5, shrinkA=0, shrinkB=1))
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch22_04_hcl." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch22_04_hcl.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    # isotopes in words: the HTML post-processor subscripts digits after letters (H35Cl -> H<sub>35</sub>Cl)
    wtr.writerow(["Molecule", "Line", "ν̃/cm⁻¹", "Relative height"])
    name = {"H35Cl": "HCl with chlorine-35", "H37Cl": "HCl with chlorine-37"}
    for t, br, J, x, p in sorted(band_lines, key=lambda b: b[3]):
        wtr.writerow([name[t], f"{br}({J})", f"{x:.2f}", f"{p:.3f}"])

val.add("s224-fig1-alt", (
    "Stick spectrum of the HCl infrared band: two combs of lines with an empty gap at the band origin, "
    "every line doubled by chlorine's two isotopes."))
assert len(dict(val.items)["s224-fig1-alt"]) <= 150, len(dict(val.items)["s224-fig1-alt"])
FIG1_LONG = (
    f"Two panels of vertical sticks against wavenumber in reciprocal centimeters, increasing to the right. "
    f"Panel a spans {RANGE_A[0]} to {RANGE_A[1]} and shows the whole band: the P branch below the band origin at "
    f"{nu0_35:.2f} and the R branch above it, each a comb whose sticks rise to a maximum at J = {jstrong_hcl} "
    f"and fall away; no line sits at the origin, where a gap of {gap_p:.2f} separates P(1) from R(0). The R lines "
    f"close up and the P lines spread apart away from the center. Panel b enlarges {RANGE_B[0]} to {RANGE_B[1]} around P(2), "
    f"P(1), R(0) and R(1). Each solid stick of HCl with chlorine-35 has a dashed partner from chlorine-37, "
    f"marked by an open circle, about {spl_r0:.0f} reciprocal centimeters to its left and about a third as tall. Computed from the measured constants.")
assert 50 <= len(FIG1_LONG.split()) <= 150, len(FIG1_LONG.split())
val.add("s224-fig1-long", FIG1_LONG)

# ---------------------------------------------------------------------------------------
# Figure 2: N2 rotational Raman spectrum
# ---------------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(3.25, 2.1))
for J, side, x, h in raman:
    if abs(x) > XL:
        continue
    ax.plot([x, x], [0, h], color=GARNET, lw=1.1, solid_capstyle="butt")
# the exciting line: a tall stick, cut off
ax.plot([0, 0], [0, 1.22], color=SLATEB, lw=1.4)
ax.text(0, 1.30, "laser line\n(cut off)", ha="center", va="bottom", fontsize=7)
ax.set_xlim(-XL, XL)
ax.set_ylim(0, 1.55)
ax.set_yticks([0, 0.5, 1.0])
ax.set_xlabel(r"Raman shift, $\Delta\tilde{\mathcal{\nu}}$/cm$^{-1}$")
ax.set_ylabel("Relative height")
ax.text(-70, 1.18, "anti-Stokes", ha="center", fontsize=7.5)
ax.text(100, 1.18, "Stokes", ha="center", fontsize=7.5)
# mark the first line at 6B on the anti-Stokes side (negative shift) and the spacing 4B on the Stokes side
xa0 = -6 * B0_n2
ha0 = [r[3] for r in raman if r[0] == 0 and r[1] == "anti-Stokes"][0]
ax.annotate("6B̃", xy=(xa0, ha0 + 0.02), xytext=(xa0 - 6, ha0 + 0.42), fontsize=7, ha="right",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.5, shrinkA=0, shrinkB=1))
# one spacing between the Stokes lines from J = 6 and J = 7, drawn as a bracket with end ticks (B3)
x8, x9 = B0_n2 * (4 * 6 + 6), B0_n2 * (4 * 7 + 6)
hh = 1.12
ax.plot([x8, x9], [hh, hh], color=SLATE, lw=0.6)
for xe in (x8, x9):
    ax.plot([xe, xe], [hh - 0.05, hh + 0.05], color=SLATE, lw=0.6)
ax.text((x8 + x9) / 2, hh + 0.07, "4B̃", ha="center", va="bottom", fontsize=7)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch22_04_raman." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch22_04_raman.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["Side", "Lower level J", "Δν̃/cm⁻¹", "Relative height"])
    for J, side, x, h in sorted(raman, key=lambda r: r[2]):
        if abs(x) <= XL:
            # true minus sign for the negative (anti-Stokes) shifts (B6)
            wtr.writerow([side, str(J), f"{x:.2f}".replace("-", "−"), f"{h:.3f}"])

val.add("s224-fig2-alt", (
    "Stick spectrum of the rotational Raman lines of nitrogen on both sides of the laser line, evenly spaced and "
    "alternating strong and weak."))
assert len(dict(val.items)["s224-fig2-alt"]) <= 150, len(dict(val.items)["s224-fig2-alt"])
FIG2_LONG = (
    f"Vertical sticks against the Raman shift, from −{XL} to +{XL} reciprocal "
    f"centimeters. A tall cut-off stick at zero marks the laser line. On each side a comb of lines starts "
    f"{6 * B0_n2:.2f} from the laser line and continues in equal steps of {4 * B0_n2:.2f}: the anti-Stokes lines "
    f"on the left, at negative shift, and the Stokes lines on the right, at positive shift. Their heights rise to "
    f"a maximum near J = {strongS[0]} and then fall, and they alternate; near the maximum each line from an even J "
    f"is about twice as tall as its neighbors from odd J. Each anti-Stokes line is shorter than its Stokes "
    f"partner, the more so the farther from the laser line, down to about half at the edges. Computed from the "
    f"measured rotational constant and the nuclear spin of nitrogen-14.")
assert 50 <= len(FIG2_LONG.split()) <= 150, len(FIG2_LONG.split())
val.add("s224-fig2-long", FIG2_LONG)

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("H35Cl nu0 %.3f, B0 %.4f, B1 %.4f; H37Cl nu0 %.3f, B0 %.4f; rho %.6f" %
      (H35.nu0(), H35.B(0), H35.B(1), H37.nu0(), H37.B(0), RHO))
print("WE: d0 %.2f d1 %.2f -> B0 %.4f B1 %.4f; J=2: %.4f %.4f; r0 %.2f r1 %.2f pm; YT nu0 %.3f" %
      (d0, d1, d0 / 6, d1 / 6, d0b / 10, d1b / 10, rr0, rr1, nu0_yt))
print("splitting R(0) %.3f R(%d) %.3f P(%d) %.3f; gap %.2f; spacings R %.2f P %.2f" %
      (spl_r0, JFAR, spl_rfar, JFAR, spl_pfar, gap_p, spacing_r, spacing_p))
print("N2 B0 %.5f first %.3f spacing %.3f; strongest Stokes J %d; asr %.3e ff %.3f; strongest HCl J %d" %
      (B0_n2, 6 * B0_n2, 4 * B0_n2, strongS[0], ratio_pop, ff, jstrong_hcl))
print("C1 Be %.4f re %.2f; C2 T %.1f; P4 r298 %.3e rf %.3f" % (be_c, re_c, tc2, r298, rf))
