"""Section 24.1 Nuclear spins in a magnetic field: every number, Table 24.1, Figure 24.1 and its data.

Writes compute/out/ch24_01.tex (values for the text, table, boxes, practice items, challenges,
solutions, alt text and long description) and figures/ch24_01_levels.{pdf,svg,csv}.

Registry inputs: constants h, k_B, N_A, e, m_e, m_p, mu_B, g_e, mu_N, g_p, gamma_p (CODATA 2022);
nuclides.{H-1, H-2, C-12, C-13, N-14, N-15, O-16, F-19, P-31}.nmr_ground_state_iaea (spin, natural
abundance, moment in nuclear magnetons; IAEA LiveChart: ENSDF, NUBASE20, Stone);
species.H.dHf_0_g_cccbdb (D_0 of H2, recomputed as in Section 19.1); species.H2O.liquid_states_1bar
(amount density of liquid water at 298.15 K); history.first-nmr-signals-1946 (A look back).

How this script handles the registry notes and their numbers check (work/ch23):
- Proton: CODATA and IAEA give the proton moment with different last digits. The proton's gamma and
  g-factor come from CODATA (constants.gamma_p, constants.g_p); every other nucleus from the IAEA moment,
  gamma = mu mu_N/(I hbar). The IAEA proton moment is only checked against CODATA (8 digits agree).
- N1 (gamma_p uncertainty 100 times too large): corrected in the registry; the uncertainty is not used.
- N7 (wording of the IAEA "bare nucleus" condition): the text calls the frequencies those of the
  nuclei computed from the tabulated moments, and says that the electrons of a molecule shift them.
- N2-N6, N8 concern entries this section does not use.
Chosen values (said to be chosen in the text): the 9.40 T magnet of the text, Table 24.1 and Figure
24.1 (the field of a 400 MHz spectrometer, as the registry check used); the 1.41 T benchtop magnet of
the Worked example; room temperature 298 K; the 600 MHz and 500 MHz spectrometers, the 3.00 T MRI
magnet, body temperature 310 K, 1.00 mL and 1.00 mm3 of water in the practice items; the 1000 MHz
spectrometer of C24.1; the axis range of Figure 24.1.
Editor (2026-11-15): k_B T from the full constants (4.114e-21 J, as Chapters 1, 4, 15, 16 print it);
x printed to four figures wherever it is halved; gamma_p and gamma_p/2 pi printed to five figures so
that the 1H frequency at 9.40 T follows from the printed gamma/2 pi and agrees with Table 24.1 (400.2).
"""
import csv
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch24_01")

H, KB, NA, E = const("h"), const("k_B"), const("N_A"), const("e")
ME, MP, MUB, GE = const("m_e"), const("m_p"), const("mu_B"), const("g_e")
MUN, GP, GAMP = const("mu_N"), const("g_p"), const("gamma_p")
HBAR = H / (2 * math.pi)
R = KB * NA


def num(s):
    return float(s)


def sci(x, n=3):
    """(mantissa, exponent) strings of x in scientific notation with n significant figures."""
    e = int(math.floor(math.log10(abs(x))))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return f"{m:.{n - 1}f}", f"{e}"


def add_sci(key, x, n=3):
    """Store mantissa and exponent; return the printed value as a float."""
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def dec(x, d):
    """x rounded half-up to d decimal places, through the shared sig()."""
    if x == 0:
        return f"{0:.{d}f}"
    n = int(math.floor(math.log10(abs(x)))) + 1 + d
    if n < 1:
        return f"{0:.{d}f}"
    s = sig(x, n)
    return f"{float(s):.{d}f}"


def grouped(s):
    """A plain integer string with thousands commas, for prose (10,000 and up only)."""
    v = int(round(num(s)))
    return f"{v:,}" if v >= 10000 else f"{v}"


# ---------------------------------------------------------------------------------------
# Constants as the text prints them (four figures)
# ---------------------------------------------------------------------------------------
assert GP > 0 and GE < 0                          # proton moment along its spin, electron's against
assert abs(GP * MUN / HBAR / GAMP - 1) < 1e-9     # gamma_p = g_p mu_N / hbar (CODATA, 10 digits)
assert abs(E * HBAR / (2 * MP) / MUN - 1) < 1e-9  # mu_N = e hbar / 2 m_p
p_h = add_sci("s241-h", H, 4)                     # 6.626e-34 J s
p_hbar = add_sci("s241-hbar", HBAR, 4)            # 1.055e-34 J s
p_kB = add_sci("s241-kB", KB, 4)                  # 1.381e-23 J K-1
p_NA = add_sci("s241-NA", NA, 4)                  # 6.022e23 mol-1
p_e = add_sci("s241-e", E, 4)                     # 1.602e-19 C
p_mp = add_sci("s241-mp", MP, 4)                  # 1.673e-27 kg
p_me = add_sci("s241-me", ME, 4)                  # 9.109e-31 kg
p_muN = add_sci("s241-muN", MUN, 4)               # 5.051e-27 J T-1
p_muB = add_sci("s241-muB", MUB, 4)               # 9.274e-24 J T-1
val.add("s241-mp-me", sig(MP / ME, 4))            # 1836 (as Section 19.1 printed it)
val.add("s241-gp", sig(GP, 4))                    # 5.586
val.add("s241-ge-abs", sig(abs(GE), 5))           # 2.0023 (17.3 printed g_e = -2.0023)
val.add("s241-ge", sig(GE, 5))                    # -2.0023
# gamma_p and gamma_p/2 pi to five figures (said in the text): the frequencies need four
p_gamp = add_sci("s241-gammap", GAMP, 5)          # 2.6752e8 rad s-1 T-1
G2PI_H = GAMP / (2 * math.pi) / 1e6               # MHz T-1
p_g2pi_H = num(val.add("s241-gammap-2pi", sig(G2PI_H, 5)))   # 42.577
assert abs(p_gamp / (2 * math.pi) / 1e6 / p_g2pi_H - 1) < 2e-5   # 2.6752e8/2 pi gives 42.577
T_ROOM = 298.0                                    # K, room temperature (25 degC), chosen
val.add("s241-T", "298")
p_R = num(val.add("s241-R", sig(R, 4)))           # 8.314

# ---------------------------------------------------------------------------------------
# Nuclei (Table 24.1): IAEA spins, abundances, moments; CODATA for the proton
# ---------------------------------------------------------------------------------------
NUC = DATA["nuclides"]


def nmr(key):
    return NUC[key]["nmr_ground_state_iaea"]["value"]


def spin(key):
    s = nmr(key)["I"]
    a, b = (s.split("/") + ["1"])[:2]
    return float(a) / float(b), s


ROWS = [("H-1", "1", "H"), ("H-2", "2", "H"), ("C-13", "13", "C"), ("N-14", "14", "N"),
        ("N-15", "15", "N"), ("F-19", "19", "F"), ("P-31", "31", "P")]
B_SPEC = 9.40                                     # T, the magnet of a 400 MHz spectrometer (chosen)
val.add("s241-B", "9.40")
GAMMA, G2PI, P_G2PI, P_GAMMA, NU_SPEC = {}, {}, {}, {}, {}
tab = []
for key, A, el in ROWS:
    I, Is = spin(key)
    mu = nmr(key)["mu"]
    if key == "H-1":
        assert abs(mu / (GP / 2) - 1) < 1e-8      # IAEA and CODATA agree to 8 digits
        gN, gam = GP, GAMP                        # CODATA for the proton
    else:
        gN, gam = mu / I, mu * MUN / (I * HBAR)   # gamma = mu mu_N / (I hbar)
    GAMMA[key] = gam
    G2PI[key] = gam / (2 * math.pi) / 1e6         # MHz T-1
    NU_SPEC[key] = abs(G2PI[key]) * B_SPEC        # MHz; the line lies at |gamma| B0 / 2 pi
    ab = nmr(key)["abundance"]
    ab_s = f"{ab:g}"
    p_gam = sig(gam / 1e7, 4)
    P_GAMMA[key] = num(p_gam)
    # gamma/2 pi as a reader gets it from the printed gamma of Table 24.1 (the proton's 42.58 is
    # printed in the text from CODATA directly; its row is not used for gamma/2 pi below)
    P_G2PI[key] = num(sig(P_GAMMA[key] * 1e7 / (2 * math.pi) / 1e6, 4))
    tag = key.replace("-", "").lower()            # h1, h2, c13, ...
    val.add(f"s241-tab-{tag}-I", Is)
    val.add(f"s241-tab-{tag}-ab", ab_s)
    val.add(f"s241-tab-{tag}-g", sig(gN, 4))
    val.add(f"s241-tab-{tag}-gam", p_gam)
    val.add(f"s241-tab-{tag}-nu", sig(NU_SPEC[key], 4))
    tab.append((key, Is, ab_s, sig(gN, 4), p_gam, sig(NU_SPEC[key], 4)))
    # a reader who multiplies the printed gamma by B0/2 pi lands within one unit of the last digit
    assert abs(P_GAMMA[key] * 1e7 / (2 * math.pi) / 1e6 * B_SPEC - math.copysign(NU_SPEC[key], gam)) \
        < 0.6 * 10 ** (math.floor(math.log10(NU_SPEC[key])) - 3) + 0.06
assert GAMMA["N-15"] < 0 and all(GAMMA[k] > 0 for k in GAMMA if k != "N-15")
assert max(GAMMA.values()) == GAMMA["H-1"]        # the proton has the largest gamma in the table
for key in ("C-12", "O-16"):
    assert nmr(key)["I"] == "0" and nmr(key)["mu"] is None
val.add("s241-I-c12", nmr("C-12")["I"])
val.add("s241-I-o16", nmr("O-16")["I"])
val.add("s241-ab-c12", f"{nmr('C-12')['abundance']:g}")   # 98.94
val.add("s241-ab-c13", f"{nmr('C-13')['abundance']:g}")   # 1.06
val.add("s241-I-n14", nmr("N-14")["I"])
val.add("s241-I-h2", nmr("H-2")["I"])
val.add("s241-g-c13", sig(nmr("C-13")["mu"] / 0.5, 4))    # 1.405
val.add("s241-gam-ratio", sig(GAMMA["H-1"] / GAMMA["C-13"], 3))   # 3.98

# ---------------------------------------------------------------------------------------
# The entry and the resonance condition at 9.40 T
# ---------------------------------------------------------------------------------------
nuH = G2PI_H * B_SPEC                                         # 400.23 MHz
p_nuH = num(val.add("s241-nuH", sig(p_g2pi_H * B_SPEC, 4)))   # 400.2, from the printed 42.577
assert val.items[-1][1] == sig(NU_SPEC["H-1"], 4)              # agrees with Table 24.1
# (the shielding of the water proton is 24.2's number; the table caption cites 24.2, chapter flag C10)
val.add("s241-spec", "400")                                   # the name of such a spectrometer
dE = H * nuH * 1e6
p_dE = add_sci("s241-dE", p_h * p_nuH * 1e6, 4)               # 2.652e-25 J, from printed h and nu
assert abs(p_dE / dE - 1) < 5e-4
dEm = p_dE * p_NA                                             # J mol-1
p_dEm = num(val.add("s241-dEm", sig(dEm, 3)))                 # 0.160
EV_KJ = E * NA / 1000.0
D0 = 2 * species("H", "dHf_0_g_cccbdb")                       # kJ mol-1, as Section 19.1
p_D0 = num(val.add("s241-D0", dec(D0, 1)))                    # 432.1 (s191-D0-kJ)
ratio = p_dEm / (p_D0 * 1000)
p_ratio = add_sci("s241-ratio", ratio, 2)                     # 3.7e-7
assert ratio < 1e-6
# v1 printed RT as Section 0.1 does (2.479 kJ mol-1 at 298.15 K, chapter flag C6);
# version 2 (D24, formatting.md section 7): room temperature as 298 K, not 298.15 K, and RT to the
# three figures of prose; RT-over from the unrounded values, rounded once
RT = R * 298.0 / 1000                                         # kJ mol-1
p_RT = num(val.add("s241-RT", sig(RT, 3)))                    # 2.48
val.add("s241-T0", "298")
rt_over = RT * 1000 / (dE * NA)
assert grouped(sig(rt_over, 3)) == grouped(sig(p_RT * 1000 / p_dEm, 3))
val.add("s241-RT-over", grouped(sig(rt_over, 3)))             # 15,500
kT = KB * T_ROOM                                              # full constants, as Chapters 1-16
p_kT = add_sci("s241-kT", kT, 4)                              # 4.114e-21 J
assert val.items[-2][1] == "4.114"
x = p_dE / p_kT
p_x = add_sci("s241-x", x, 4)                                 # 6.446e-5 (four figures: it is halved)
exc = p_x / 2
p_exc = add_sci("s241-exc", exc, 3)                           # 3.22e-5
assert grouped(sig(1 / p_x, 3)) == grouped(sig(rt_over, 3))   # x is the opening's 1 in 15,500
val.add("s241-exc-ppm", sig(p_exc * 1e6, 2))                  # 32
exc_exact = math.tanh(H * nuH * 1e6 / (KB * T_ROOM) / 2)
assert abs(exc_exact / exc - 1) < 1e-3
assert 30 <= exc * 1e6 <= 34                                  # registry check: about 32 per million
# the two populations of a million protons, from the printed excess
na_m, nb_m = 1e6 * (1 + p_exc) / 2, 1e6 * (1 - p_exc) / 2
val.add("s241-Na-mil", grouped(f"{na_m:.0f}"))                # 500,016
val.add("s241-Nb-mil", grouped(f"{nb_m:.0f}"))                # 499,984
assert round(na_m) - round(nb_m) == 32
# (the optical contrast is 22.1's; the text cites it, chapter flag C11)

# ---------------------------------------------------------------------------------------
# Precession at 9.40 T (text and P4)
# ---------------------------------------------------------------------------------------
val.add("s241-omegaL", sig(2 * math.pi * p_nuH * 1e6 / 1e9, 4))   # 2.515 (10^9 rad s-1)

# ---------------------------------------------------------------------------------------
# Worked example: a 1.41 T benchtop magnet (chosen), 1H and 13C, the excess, 1.00 mL of water
# ---------------------------------------------------------------------------------------
B_EX = 1.41
val.add("s241-ex-B", "1.41")
p_g2pi_C = P_G2PI["C-13"]
add_sci("s241-ex-g2piC-si", P_GAMMA["C-13"] * 1e7 / (2 * math.pi), 4)   # 1.071e7 s-1 T-1
val.add("s241-ex-g2piC", sig(p_g2pi_C, 4))                    # 10.71
ex_nuH = p_g2pi_H * B_EX
p_ex_nuH = num(val.add("s241-ex-nuH", sig(ex_nuH, 4)))        # 60.03
val.add("s241-ex-spec", f"{round(p_ex_nuH):d}")               # a "60 MHz spectrometer"
ex_nuC = p_g2pi_C * B_EX
p_ex_nuC = num(val.add("s241-ex-nuC", sig(ex_nuC, 4)))        # 15.10
ex_hnu = p_h * p_ex_nuH * 1e6
p_ex_hnu = add_sci("s241-ex-hnu", ex_hnu, 4)                  # 3.978e-26 J
ex_x = p_ex_hnu / p_kT
p_ex_x = add_sci("s241-ex-x", ex_x, 4)                        # 9.669e-6 (four figures: it is halved)
p_ex_exc = add_sci("s241-ex-exc", p_ex_x / 2, 3)              # 4.83e-6, from the printed x
val.add("s241-ex-ppm", sig(p_ex_exc * 1e6, 3))                # 4.83
assert val.items[-1][1] == "4.83"
rho = [r for r in species("H2O", "liquid_states_1bar") if abs(r["T"] - 298.15) < 1e-6][0]["rho"]
p_rho = num(val.add("s241-rho", sig(rho, 4)))                 # 55.34 mol L-1 at 298.15 K
val.add("s241-ex-V", "1.00")                                  # mL
n_w = p_rho * 1.00e-3                                         # mol of water in 1.00 mL
p_nw = num(val.add("s241-ex-nw", sig(n_w, 4)))                # 0.05534
nprot = 2 * p_nw * p_NA
p_nprot = add_sci("s241-ex-np", nprot, 4)                     # 6.665e22
nexc = p_nprot * p_ex_exc
p_nexc = add_sci("s241-ex-nexc", nexc, 3)                     # 3.22e17
assert val.items[-2][1] == "3.22"
val.add("s241-ex-B-ratio", sig(B_SPEC / B_EX, 3))             # 6.67
assert abs(exc / (p_ex_exc) - B_SPEC / B_EX) / (B_SPEC / B_EX) < 0.01
# Your turn: 19F in the same magnet
p_g2pi_F = P_G2PI["F-19"]
val.add("s241-yt-g2piF", sig(p_g2pi_F, 4))                    # 40.08
yt_nu = p_g2pi_F * B_EX
p_yt_nu = num(val.add("s241-yt-nu", sig(yt_nu, 4)))           # 56.51
yt_exc = p_h * p_yt_nu * 1e6 / (2 * p_kT)
val.add("s241-yt-ppm", sig(yt_exc * 1e6, 3))                  # 4.55

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1: a 600 MHz spectrometer (chosen): its field, and 13C, 19F and 31P frequencies
val.add("s241-p1-nu", "600")
p1_B = 600 / p_g2pi_H
p_p1_B = num(val.add("s241-p1-B", sig(p1_B, 4)))              # 14.09
for k, tg in (("C-13", "c"), ("F-19", "f"), ("P-31", "p")):
    g2 = P_GAMMA[k] * 1e7 / (2 * math.pi) / 1e6               # from the table's printed gamma
    p_g2 = num(val.add(f"s241-p1-g2pi{tg}", sig(g2, 4)))
    val.add(f"s241-p1-nu{tg}", sig(p_g2 * p_p1_B, 4))
    val.add(f"s241-p1-gam{tg}", sig(P_GAMMA[k], 4))
# P2: 2H (I = 1); (c) the 2H lock signal of a 500 MHz spectrometer (chosen), from the ratio of the
# printed gammas of Table 24.1
val.add("s241-p2-spec", "500")
p2_rat = num(val.add("s241-p2-ratio", sig(P_GAMMA["H-2"] / P_GAMMA["H-1"], 4)))   # 0.1535
val.add("s241-p2-nu", sig(p2_rat * 500, 3))                   # 76.8 MHz
assert sig(p2_rat * 500, 3) == sig(G2PI["H-2"] / G2PI["H-1"] * 500, 3)
# P5: glycine, H2NCH2COOH: the fraction of molecules with at least one 13C (two carbons)
ab13 = nmr("C-13")["abundance"] / 100
val.add("s241-p5-one", sig(1 - ab13, 4))                      # 0.9894
val.add("s241-p5-frac", sig(100 * (1 - num(sig(1 - ab13, 4)) ** 2), 3))   # 2.11 percent
val.add("s241-p5-none", sig(num(sig(1 - ab13, 4)) ** 2, 4))   # 0.9789
# P3: a 3.00 T MRI magnet (chosen) at body temperature, 37 degC = 310 K
val.add("s241-p3-B", "3.00")
val.add("s241-p3-Tc", "37")
val.add("s241-p3-T", "310")
p3_nu = num(val.add("s241-p3-nu", sig(p_g2pi_H * 3.00, 4)))    # 127.7
# version 2 (PC-031, D24): (b) from the unrounded values, rounded once; the chain shows h, nu and R
# with one guard digit so that each printed step reproduces the next
P3_NU = G2PI_H * 3.00                                         # MHz, unrounded
P3_DE = H * P3_NU * 1e6                                       # J
P3_X = P3_DE * NA / (R * 310)
p3_h5 = num(val.add("s241-p3-h5", sig(H / 1e-34, 5)))         # 6.6261
p3_nu5 = num(val.add("s241-p3-nu5", sig(P3_NU, 5)))           # 127.73
p3_R5 = num(val.add("s241-p3-R5", sig(R, 5)))                 # 8.3145
p3_dE = add_sci("s241-p3-dE", P3_DE, 4)                       # 8.464e-26 J
assert sig(p3_h5 * 1e-34 * p3_nu5 * 1e6, 4) == sig(P3_DE, 4)
p3_dEm = num(val.add("s241-p3-dEm", sig(P3_DE * NA, 4)))      # 0.05097 J mol-1
assert sig(p3_dE * p_NA, 4) == sig(P3_DE * NA, 4)
p3_RT = num(val.add("s241-p3-RT", sig(R * 310, 5)))           # 2577.5 J mol-1
assert sig(p3_R5 * 310, 5) == sig(R * 310, 5)
p3_x = add_sci("s241-p3-x", P3_X, 4)                          # 1.977e-5 (four figures: it is halved)
assert sci(p3_dEm / p3_RT, 4) == sci(P3_X, 4)
p3_exc = add_sci("s241-p3-exc", P3_X / 2, 3)                  # 9.89e-6
assert sci(p3_x / 2, 3) == sci(P3_X / 2, 3)
assert val.items[-2][1] == "9.89"
val.add("s241-p3-ppm", sig(p3_exc * 1e6, 2))                  # 9.9
val.add("s241-p3-side", "1.00")                               # mm, edge of the cube (chosen)
p3_nw = add_sci("s241-p3-nw", p_rho * 1.00e-6, 4)             # 5.534e-5 mol in 1.00 mm3
p3_np = add_sci("s241-p3-np", 2 * p3_nw * p_NA, 4)            # 6.665e19
add_sci("s241-p3-nexc", p3_np * p3_exc, 3)                    # 6.59e14
assert val.items[-2][1] == "6.59"
assert sci(2 * rho * 1.00e-6 * NA * P3_X / 2, 3) == sci(p3_np * p3_exc, 3)   # unrounded route (D24)
# P4: why not cool the sample? The temperature at which the 1.41 T benchtop magnet matches the
# excess of the 9.40 T magnet at 298 K (excess proportional to B0/T)
val.add("s241-p4-T", sig(T_ROOM * B_EX / B_SPEC, 3))         # 44.7 K
# P6: the proton's and the electron's moments from the printed magnetons and g-factors
p6_mup = add_sci("s241-p6-mup", num(sig(GP, 4)) / 2 * p_muN, 4)   # 1.411e-26 J T-1
p_gp2 = num(val.add("s241-p6-gp2", sig(num(sig(GP, 4)) / 2, 4)))   # 2.793
# |g_e|/2 as Section 17.3 prints it (s173-ge-half, 1.00116; recomputed with the same rounding, since 17.3's keys do not resolve in the short book; flag C7)
p_ge2 = num(val.add("s241-p6-ge2", sig(abs(GE) / 2, 6)))     # 1.00116, as s173-ge-half
assert sig(abs(GE) / 2, 6) == "1.00116"
p6_mue = add_sci("s241-p6-mue", p_ge2 * p_muB, 4)             # 9.285e-24 J T-1
p_mrat = num(val.add("s241-p6-mratio", sig(p6_mue / p6_mup, 3)))   # 658
p_r6 = num(val.add("s241-p6-ratio", sig(p_muB / p_muN, 4)))   # 1836, mu_B/mu_N from printed values
p_g6 = num(val.add("s241-p6-gratio", sig(p_ge2 / p_gp2, 4)))  # 0.3585
assert sig(p_r6 * p_g6, 3) == sig(p_mrat, 3)                  # 1836 x 0.3585 = 658
# version 2 (PC-031, D24): the unrounded route gives the same printed values
assert sig(abs(GE) / GP, 4) == sig(p_g6, 4) and sig(MUB / MUN, 4) == sig(p_r6, 4)
assert sig(abs(GE) * MUB / (GP * MUN), 3) == sig(p_mrat, 3)

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1: exact difference tanh(x/2) against x/2; temperature of a 1 percent shortfall at 9.40 T
val.add("s241-c1-pct", "1")                                   # the shortfall asked for (chosen)
val.add("s241-c1-frac", "0.01")                               # the same as a fraction
y1 = math.sqrt(3 * 0.01)                                      # 1 - y^2/3 = 0.99
p_y1 = num(val.add("s241-c1-y", sig(y1, 4)))                  # 0.1732
p_x1 = num(val.add("s241-c1-x", sig(2 * p_y1, 4)))            # 0.3464
# the text quotes the 9.40 T result for Eq. 24.5; the challenge asks for a 1000 MHz spectrometer
c1_T = p_dE / (p_kB * p_x1)
val.add("s241-c1-T", sig(c1_T, 3))                            # 0.0554 K (text, 9.40 T)
val.add("s241-c1-nu", "1000")                                 # MHz, the spectrometer of C24.1 (chosen)
p_c1dE = add_sci("s241-c1-dE", p_h * 1000e6, 4)               # 6.626e-25 J
c1b_T = p_c1dE / (p_kB * p_x1)
val.add("s241-c1b-T", sig(c1b_T, 3))                          # 0.139 K
val.add("s241-c1b-mK", sig(c1b_T * 1000, 3))                  # 139
# version 2 (PC-031, D24): the check from the unrounded y, rounded once; y and tanh y shown with six
# figures, because their difference starts in the third
assert sig(c1b_T, 3) == sig(H * 1000e6 / (KB * 2 * y1), 3)    # 0.139 K also unrounded
p_y6 = num(val.add("s241-c1-y6", sig(y1, 6)))                 # 0.173205
p_tanh = num(val.add("s241-c1-tanh", sig(math.tanh(y1), 6)))  # 0.171494
chk = (y1 - math.tanh(y1)) / y1
val.add("s241-c1-chk", sig(100 * chk, 3))                     # 0.988 percent
assert sig(100 * (p_y6 - p_tanh) / p_y6, 3) == sig(100 * chk, 3)
assert abs(chk - 0.01) < 2e-4
# C2: components of the precession; 15N period at 9.40 T
c2_per = 1 / (NU_SPEC["N-15"] * 1e6) * 1e9
val.add("s241-c2-nu", sig(NU_SPEC["N-15"], 4))                # 40.53
val.add("s241-c2-per", sig(1 / num(sig(NU_SPEC["N-15"], 4)) * 1e3, 4))   # ns
# C3: receptivity with the stated rule gamma^3 I(I+1) x abundance
gH, gC, gF = P_GAMMA["H-1"], P_GAMMA["C-13"], P_GAMMA["F-19"]
abH, abC = nmr("H-1")["abundance"], nmr("C-13")["abundance"]
p_rc = num(val.add("s241-c3-rcube", sig((gC / gH) ** 3, 4)))  # 0.01591
p_rab = num(val.add("s241-c3-rab", sig(abC / abH, 4)))        # 0.01060
add_sci("s241-c3-rel", p_rc * p_rab, 3)                       # 1.69e-4
val.add("s241-c3-F", sig((gF / gH) ** 3 * nmr("F-19")["abundance"] / abH, 3))   # 0.834
val.add("s241-c3-enr", "99")
p_relenr = num(val.add("s241-c3-relenr", sig(p_rc * 99 / abH, 3)))   # 0.0158
val.add("s241-c3-gain", sig(p_relenr / num(sig(p_rc * p_rab, 3)), 2))   # 93, enriched over natural
val.add("s241-c3-gH", sig(gH, 4))
val.add("s241-c3-gC", sig(gC, 4))
val.add("s241-c3-gF", sig(gF, 4))
val.add("s241-c3-abH", f"{abH:g}")
val.add("s241-c3-gratio", sig(gC / gH, 4))

# ---------------------------------------------------------------------------------------
# A look back: the first NMR signals in bulk matter (registry history entry)
# ---------------------------------------------------------------------------------------
hist = DATA["history"]["first-nmr-signals-1946"]
st, note = hist["statement"], hist["note"]
for phrase in ("Purcell, H. C. Torrey and R. V. Pound", "in a Solid", "Bloch, W. W. Hansen and M. Packard",
               "1952 Nobel Prize in Physics", "unlike Rabi's molecular beams",
               "solids, liquids and gases", "January 1, 1946", "February 1946"):
    assert phrase in st, phrase
# the text quotes no paper title, no received date and nothing from the note (the papers were
# not read; editor, 2026-11-15): only names, months and the prize
val.add("s241-lb-year", "1946")
val.add("s241-lb-jan", "January 1946")                        # published January 1, 1946
val.add("s241-lb-nobel", "1952")
val.add("s241-lb-feb", "February 1946")

# cone of a spin-1/2 state about the field (Eq. 16.13 with I in place of l)
val.add("s241-cone", sig(math.degrees(math.acos(0.5 / math.sqrt(0.75))), 3))   # 54.7

# ---------------------------------------------------------------------------------------
# Figure 24.1: energies of alpha and beta against the field, 1H (solid) and 13C (dashed)
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
BMAX = 24.0                                                   # T, axis range (chosen)
UNIT = 1e-25                                                  # J


def lev(key, B, mI):
    """E = -gamma hbar m_I B0, in units of 1e-25 J."""
    return -GAMMA[key] * HBAR * mI * B / UNIT


fig, ax = plt.subplots(figsize=(3.25, 2.45))
Bs = [0.0, BMAX]
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
for key, color, ls, name in (("H-1", GARNET, "-", "¹H"), ("C-13", BLUE, (0, (5, 2)), "¹³C")):
    for mI, lab in ((-0.5, "β"), (0.5, "α")):
        ax.plot(Bs, [lev(key, b, mI) for b in Bs], color=color, ls=ls, lw=1.5)
# direct labels: 1H on the outer side of its lines (left of the label's anchor, where the line
# lies closer to zero), 13C at the right end
XL = 19.0
yH, yC = lev("H-1", XL, -0.5), lev("C-13", BMAX, -0.5)
ax.text(XL, yH + 0.18, "β, ¹H", ha="right", va="bottom", color=GARNET)
ax.text(XL, -yH - 0.18, "α, ¹H", ha="right", va="top", color=GARNET)
ax.text(BMAX - 0.4, yC + 0.12, "β, ¹³C", ha="right", va="bottom", color=BLUE)
ax.text(BMAX - 0.4, -yC - 0.12, "α, ¹³C", ha="right", va="top", color=BLUE)
# the 1H gap at the two magnets: a double arrow at 9.40 T; at 1.41 T the gap is too short for
# arrowheads (they merged into a diamond, build check B4), so a bar with end caps marks it
fig_nu = {}
for B in (B_EX, B_SPEC):
    nu = G2PI_H * B
    fig_nu[B] = f"{sig(nu, 3)} MHz" if nu < 100 else f"{sig(nu, 4)} MHz"
ya, yb = lev("H-1", B_SPEC, 0.5), lev("H-1", B_SPEC, -0.5)
ax.annotate("", xy=(B_SPEC, yb), xytext=(B_SPEC, ya),
            arrowprops=dict(arrowstyle="<|-|>", color=NAVY, lw=1.0, mutation_scale=6,
                            shrinkA=0, shrinkB=0))
ya, yb = lev("H-1", B_EX, 0.5), lev("H-1", B_EX, -0.5)
CAP = 0.35                                                    # T, half-width of the end caps
ax.plot([B_EX, B_EX], [ya, yb], color=NAVY, lw=1.2, solid_capstyle="butt")
for yy in (ya, yb):
    ax.plot([B_EX - CAP, B_EX + CAP], [yy, yy], color=NAVY, lw=1.2, solid_capstyle="butt")
# 400.2 MHz: right of its arrow, between the 1H beta line and the 13C beta line
ax.text(B_SPEC + 0.45, 0.62, fig_nu[B_SPEC], ha="left", va="bottom", color=NAVY, fontsize=7.5)
# 60.0 MHz: below the lines, with a thin leader that ends on the lower cap
ax.plot([B_EX + CAP, 3.0], [ya, -1.18], color=NAVY, lw=0.6)
ax.text(3.15, -1.25, fig_nu[B_EX], ha="left", va="top", color=NAVY, fontsize=7.5)
YMAX = 3.6                                                    # axis range (1e-25 J), chosen
ax.set_xlim(0, BMAX)
ax.set_ylim(-YMAX, YMAX)
ax.set_xticks([0, 4, 8, 12, 16, 20, 24])
ax.set_xlabel(r"Magnetic field, $B_0$/T")
ax.set_ylabel(r"Energy, $E$/(10$^{-25}$ J)")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch24_01_levels." + ext))

grid = sorted(set([float(b) for b in range(0, int(BMAX) + 1, 2)] + [B_EX, B_SPEC]))
with open(os.path.join(FIG, "ch24_01_levels.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Field B0/T", "E(alpha, 1H)/(1e-25 J)", "E(beta, 1H)/(1e-25 J)",
                "E(alpha, 13C)/(1e-25 J)", "E(beta, 13C)/(1e-25 J)"])
    for b in grid:
        # + 0.0 turns a negative zero into 0.0000 (a screen reader said "minus zero", build check B5)
        w.writerow([f"{b:.2f}"] + [f"{round(lev(k, b, m), 4) + 0.0:.4f}"
                                   for k in ("H-1", "C-13") for m in (0.5, -0.5)])

top_H = lev("H-1", BMAX, -0.5)
top_C = lev("C-13", BMAX, -0.5)
slope = GAMMA["H-1"] / GAMMA["C-13"]
val.add("s241-fig-max", f"{BMAX:g}")
val.add("s241-fig-alt", (
    "Graph of energy against magnetic field: the two levels of hydrogen-1 fan out in proportion to the "
    f"field, those of carbon-13 about {sig(slope, 1)} times more slowly."))
val.add("s241-fig-long", (
    f"The horizontal axis is the magnetic field from 0 to {BMAX:g} tesla; the vertical axis is the energy "
    f"in units of 10 to the minus 25 joules, from minus {YMAX:g} to plus {YMAX:g}, with a dotted line at "
    "zero. Two solid straight lines for hydrogen-1 start together at zero field; the beta level rises and "
    "the alpha level falls in proportion to the field, reaching plus and minus "
    f"{sig(top_H, 3)} at {BMAX:g} tesla. Two dashed lines for carbon-13 do the same with a slope "
    f"{sig(slope, 3)} times smaller, reaching plus and minus {sig(top_C, 3)}. "
    f"A short vertical bar with end caps spans the hydrogen-1 gap at {B_EX:.2f} tesla, labeled "
    f"{fig_nu[B_EX].replace('MHz', 'megahertz')}, and a vertical double arrow spans it at "
    f"{B_SPEC:.2f} tesla, labeled {fig_nu[B_SPEC].replace('MHz', 'megahertz')}."))
val.add("s241-fig-nuex", fig_nu[B_EX].replace(" MHz", ""))

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()

print("nu(1H, 9.40 T) %.3f MHz; dE %.4e J = %.4f J/mol; D0 %.2f kJ/mol; ratio %.3e; RT/dE %.0f" % (
    nuH, dE, dE * NA, D0, dE * NA / (D0 * 1000), RT * 1000 / (dE * NA)))
print("x %.4e, excess %.3e (exact tanh %.4e)" % (x, exc, exc_exact))
for key, Is, ab, g, gam, nu in tab:
    print(f"{key:5s} I={Is:4s} ab={ab:8s} gN={g:8s} gamma={gam:8s} nu={nu} MHz (g/2pi {G2PI[key]:.4f})")
print("WE: nuH %.3f nuC %.3f; x %.4e; excess %.4e; protons %.4e; excess protons %.4e" % (
    ex_nuH, ex_nuC, ex_x, p_ex_exc, p_nprot, p_nexc))
print("C1 T %.4f K; check %.4f percent" % (c1_T, 100 * chk))
