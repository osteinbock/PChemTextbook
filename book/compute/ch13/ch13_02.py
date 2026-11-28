"""Section 13.2 Light comes in packets: every number and all three figures.

Writes compute/out/ch13_02.tex (values for the text, boxes, table, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch13_02_{classical,stars,cmb}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, c, k_B, e, N_A (exact), b_wien, b_wien_freq (CODATA, check values);
  materials.sun.T_eff_prsa2016, materials.betelgeuse.T_eff_levesque2020,
  materials.rigel.T_eff_przybilla2006, materials.cosmic_microwave_background.T0_fixsen2009 and
  .firas_monopole_spectrum, materials.visible_light.wavelength_range_nasa,
  materials.human_body.temperature_normal; history.millikan-h-1916 (data: slope_fig6, nu0_fig6);
  species.Hg.strong_lines_nist_handbook (2536.517, 4358.328 angstrom, air),
  species.Na.D_lines_nist_handbook (D1), species.Ne.line_6328_nist_handbook (air),
  species.N2.molar_mass; history.cmb-discovery-1965 (4080 MHz, read from its statement).
Editor (2026-11-14): alt texts, long descriptions and CSV headers are formatted from these
variables; see work/ch13/13-02/editor_log.md for the flag decisions.

Registry-check findings (work/ch13/flags_registry.json) handled here:
  N1  Photon energies, frequencies and momenta from NIST air wavelengths are printed to three
      figures only. No air-to-vacuum formula is stored, so instead every such value is checked
      (assert_air_safe) to round the same with the wavelength lengthened by 0.03 percent, the size of
      the air-vacuum difference; the 0.03 percent enters only this check, never a printed value.
      Line wavelengths printed to four figures are called "in air" in the text.
  N3  The background's peak per unit wavelength is 1.06 mm; per unit frequency 160 GHz, 5.34 cm-1,
      1.87 mm (from b_wien_freq). 5.45 cm-1, the highest tabulated FIRAS point, is never called the
      peak and is not printed.
  N4  The FIRAS figure is linear; the caption says the error bars are smaller than the symbols,
      which holds on a linear axis (sigma/peak below 1e-3 everywhere; asserted).
  N5  nu0 = 43.9e13 s-1 is printed as the threshold Millikan found for his sodium surface in 1916,
      never as the work function of sodium.
  N6  not used (the six lines are not listed).
  N7  the Wien constant is written b (proposed in the writer note).
  N8  line wavelengths are formatted to the decimals NIST prints, not with repr().
  N9  Betelgeuse: 3600 K (2020 spectrum) only; variability is not discussed.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs.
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
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

H, C, KB, E_CH, NA = (const(k) for k in ("h", "c", "k_B", "e", "N_A"))
B_WIEN = const("b_wien")              # m K
B_WIEN_F = const("b_wien_freq")       # Hz K-1
HBAR = H / (2 * math.pi)
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch13_02")


def addv(key, x, n=3):
    """Add sig(x, n); return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def sci(x, n=3):
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    if len(m.replace("-", "").replace(".", "")) < n and n > 1:   # keep trailing zeros (3.20)
        m = f"{float(m):.{n - 1}f}"
    return m, str(e)


def add_sci(key, x, n=3):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def supers(s):
    """An exponent string such as '-4' in Unicode superscripts, for alt text."""
    return s.translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


def fixed(x, nd):
    return f"{x:.{nd}f}"


def assert_air_safe(func, lam_air, n):
    """A value computed from an air wavelength must round the same for the vacuum wavelength
    (about 0.03 percent longer), flag N1. The factor is a check only, never printed."""
    a, b = sig(func(lam_air), n), sig(func(lam_air * 1.0003), n)
    assert a == b, (a, b, lam_air)
    return a


def bisect(f, lo, hi, tol):
    """Bisection (Section 1.4); returns the root and the number of halvings."""
    flo = f(lo)
    assert flo * f(hi) < 0
    n = 0
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if fm * flo > 0:
            lo, flo = mid, fm
        else:
            hi = mid
        n += 1
    return 0.5 * (lo + hi), n


def planck_lam(lam, T):
    """Planck distribution per unit wavelength, J m-4 (energy per volume per wavelength)."""
    return 8 * math.pi * H * C / lam ** 5 / np.expm1(H * C / (lam * KB * T))


def rj_lam(lam, T):
    """Rayleigh-Jeans law per unit wavelength, J m-4."""
    return 8 * math.pi * KB * T / lam ** 4


def bnu(nu, T):
    """Planck's law per unit frequency as spectral radiance, W m-2 Hz-1 sr-1 (FIRAS units)."""
    return 2 * H * nu ** 3 / C ** 2 / np.expm1(H * nu / (KB * T))


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
M = DATA["materials"]
T_SUN = M["sun"]["T_eff_prsa2016"]["value"]                     # 5772.0 K
T_BET = M["betelgeuse"]["T_eff_levesque2020"]["value"]          # 3600 K (2020, flag N9)
T_RIG = M["rigel"]["T_eff_przybilla2006"]["value"]              # 12000 K
T_CMB = M["cosmic_microwave_background"]["T0_fixsen2009"]["value"]   # 2.72548 K
FIRAS = M["cosmic_microwave_background"]["firas_monopole_spectrum"]["value"]
VIS_LO, VIS_HI = M["visible_light"]["wavelength_range_nasa"]["value"]  # 380, 700 nm
T_BODY_C = M["human_body"]["temperature_normal"]["value"]       # 37 degC
MIL = DATA["history"]["millikan-h-1916"]["data"]
SLOPE6 = MIL["slope_fig6"]                                      # V s (h/e from his Fig. 6)
NU0 = MIL["nu0_fig6"]                                           # s-1, his sodium threshold (N5)
HG = {r["lambda_air"]: r for r in species("Hg", "strong_lines_nist_handbook")}
LAM_HG254 = 2536.517e-10                                        # m, in air (NIST prints 3 decimals)
LAM_HG436 = 4358.328e-10
for lam_ in (LAM_HG254, LAM_HG436):
    assert round(lam_ * 1e10, 3) in HG
LAM_NE = species("Ne", "line_6328_nist_handbook") * 1e-10        # m, in air

# Wien constant from the CODATA symbol for printing, and the c2 = hc/kB of the Derivation
val.add("s132-b", fixed(B_WIEN * 1e3, 3))                       # 2.898 (x 10^-3 m K)
val.add("s132-bnu", fixed(B_WIEN_F * 1e-10, 3))                 # 5.879 (x 10^10 Hz K-1)

# ---------------------------------------------------------------------------------------
# Lead: visible light in a closed box, classical at room temperature against Planck at 5772 K
# ---------------------------------------------------------------------------------------
T_ROOM = 298.0                                                  # K, room temperature as in 13.3 and 1.2 (flag C13)
val.add("s132-Troom", "298")
val.add("s132-vis-lo", f"{VIS_LO}")
val.add("s132-vis-hi", f"{VIS_HI}")
l1, l2 = VIS_LO * 1e-9, VIS_HI * 1e-9
u_rj_vis_room = 8 * math.pi * KB * T_ROOM / 3 * (l1 ** -3 - l2 ** -3)     # J m-3
lam_grid = np.linspace(l1, l2, 20001)
u_pl_vis_sun = np.trapezoid(planck_lam(lam_grid, T_SUN), lam_grid)       # J m-3
u_pl_vis_room = np.trapezoid(planck_lam(lam_grid, T_ROOM), lam_grid)
lead_ratio = u_rj_vis_room / u_pl_vis_sun
val.add("s132-lead-ratio", sig(lead_ratio, 2))                  # 1.6
TSUN_S = f"{T_SUN:.0f}"                                         # four figures, no comma
assert TSUN_S == "5772"
val.add("s132-Tsun", TSUN_S)
assert 1 < lead_ratio < 3
# Planck against classical in the visible at 300 K: printed as a value (1.1 x 10^-30), not as a
# power-of-ten bound (editor: the floor exponent made "less than 10^-30" false, flags N1, S1)
add_sci("s132-lead-room", u_pl_vis_room / u_rj_vis_room, 2)
val.add("s132-lead-urj", sig(u_rj_vis_room, 2))                 # 0.53 J m-3, classical, room

# ---------------------------------------------------------------------------------------
# The classical prediction at the Sun's temperature, 500 nm (chosen), Figure 1
# ---------------------------------------------------------------------------------------
LAM_C = 500e-9
val.add("s132-lamc", "500")
x_c = H * C / (LAM_C * KB * T_SUN)
val.add("s132-xc", sig(x_c, 3))                                 # 4.99
ratio_c = math.expm1(x_c) / x_c                                 # RJ / Planck
val.add("s132-ratioc", sig(ratio_c, 2))                         # 29
kT_sun_eV = KB * T_SUN / E_CH
val.add("s132-kTsun-eV", sig(kT_sun_eV, 3))                     # 0.497 eV
val.add("s132-Ec-eV", sig(H * C / LAM_C / E_CH, 3))             # 2.48 eV
assert sig(float(sig(H * C / LAM_C / E_CH, 3)) / float(sig(kT_sun_eV, 3)), 3) in ("4.99", "4.98")

# fraction of standing waves at 500 nm and 5772 K that hold at least one step: e^-x
val.add("s132-q500", sig(100 * math.exp(-x_c), 1))              # 0.7 percent
# a surface at Rigel's temperature against one at the Sun's, at 500 nm (unscaled Planck)
val.add("s132-rig-sun500", sig(planck_lam(LAM_C, T_RIG) / planck_lam(LAM_C, T_SUN), 2))
# Math note 1: x/(e^x - 1) at x = 0.1 and x = 10
val.add("s132-mn-a", sig(0.1 / math.expm1(0.1), 3))             # 0.951
add_sci("s132-mn-b", 10 / math.expm1(10), 2)                    # 4.5 x 10^-4

# ---------------------------------------------------------------------------------------
# Derivation: Wien's law by bisection
# ---------------------------------------------------------------------------------------
f5 = lambda x: 5 * (1 - math.exp(-x)) - x                       # noqa: E731
x5, n5 = bisect(f5, 4.0, 6.0, 1e-3)
x5_full, _ = bisect(f5, 4.0, 6.0, 1e-13)
assert abs(x5_full - 4.965114231744) < 1e-10
val.add("s132-der-lo", "4")
val.add("s132-der-hi", "6")
val.add("s132-der-flo", fixed(f5(4.0), 3))                      # +0.908
val.add("s132-der-fhi", fixed(f5(6.0), 3))                      # -1.012
val.add("s132-der-fmid", fixed(f5(5.0), 3))                     # -0.034
val.add("s132-der-mid", "5")
val.add("s132-der-n", str(n5))
val.add("s132-der-tol", "0.001")
val.add("s132-x5", fixed(x5_full, 3))                           # 4.965
c2 = H * C / KB                                                 # m K
add_sci("s132-c2", c2, 5)                                       # 1.4388 x 10^-2 m K
b_calc = float(sci(c2, 5)[0]) * 10 ** int(sci(c2, 5)[1]) / float(fixed(x5_full, 3))
val.add("s132-bcalc", fixed(b_calc * 1e3, 3))                   # 2.898 from the printed inputs
assert fixed(b_calc * 1e3, 3) == fixed(B_WIEN * 1e3, 3)
f3 = lambda x: 3 * (1 - math.exp(-x)) - x                       # noqa: E731
x3_full, _ = bisect(f3, 2.0, 3.0, 1e-13)
assert abs(x3_full - 2.821439372122) < 1e-10
assert abs(x3_full * KB / H - B_WIEN_F) / B_WIEN_F < 1e-9
val.add("s132-x3", fixed(x3_full, 3))                           # 2.821

# ---------------------------------------------------------------------------------------
# Three stars (table and Figure 2)
# ---------------------------------------------------------------------------------------
STARS = [("Betelgeuse", T_BET, "red-orange", DGOLD, (0, (6, 2, 1.5, 2))),
         ("Sun", T_SUN, "white", GARNET, "-"),
         ("Rigel", T_RIG, "blue-white", BLUE, (0, (5, 2)))]
val.add("s132-Tbet", f"{T_BET:.0f}")
val.add("s132-Trig", f"{T_RIG:,.0f}")                           # 12,000
lm_sun = B_WIEN / T_SUN
lm_bet = B_WIEN / T_BET
lm_rig = B_WIEN / T_RIG
val.add("s132-lm-sun", fixed(lm_sun * 1e9, 1))                  # 502.0 nm (T has five figures)
val.add("s132-lm-sun-tab", sig(lm_sun * 1e9, 3))                # 502, Table 13.1 (one precision per column)
val.add("s132-lm-bet", sig(lm_bet * 1e9, 3))                    # 805 nm
val.add("s132-lm-rig", sig(lm_rig * 1e9, 3))                    # 241 nm
lnu_sun = C / (B_WIEN_F * T_SUN)                                # wavelength of the per-frequency peak
val.add("s132-lnu-sun", sig(lnu_sun * 1e9, 3))                  # 883 nm
assert sig(lm_sun * 1e9, 4) == "502.0"

# ---------------------------------------------------------------------------------------
# The cosmic microwave background (Figure 3)
# ---------------------------------------------------------------------------------------
val.add("s132-Tcmb", sig(T_CMB, 4))                             # 2.725 K
T_FIRAS = 2.725                                                 # K, the blackbody of column I
assert sig(T_CMB, 4) == "2.725"
lm_cmb = B_WIEN / T_CMB
val.add("s132-lm-cmb", sig(lm_cmb * 1e3, 3))                    # 1.06 mm
nu_cmb = B_WIEN_F * T_CMB
val.add("s132-nu-cmb", sig(nu_cmb * 1e-9, 3))                   # 160 GHz
val.add("s132-wn-cmb", sig(nu_cmb / C / 100, 3))                # 5.34 cm-1
val.add("s132-lnu-cmb", sig(C / nu_cmb * 1e3, 3))               # 1.87 mm
val.add("s132-cmb-fac", sig((C / nu_cmb) / lm_cmb, 3))          # 1.76
assert sig(nu_cmb / C / 100, 3) == "5.34"
wn = np.array([p["wavenumber"] for p in FIRAS])                 # cm-1
I_meas = np.array([p["I"] for p in FIRAS])                      # MJy sr-1
res = np.array([p["residual"] for p in FIRAS]) * 1e-3           # MJy sr-1
sig_f = np.array([p["sigma"] for p in FIRAS]) * 1e-3
nu_f = wn * 100 * C
B_f = bnu(nu_f, T_FIRAS) * 1e20                                 # MJy sr-1
assert np.max(np.abs(I_meas - res - B_f) / B_f) < 2e-4          # registry derive (0.02 percent)
nu_pk = B_WIEN_F * T_FIRAS
B_pk = bnu(nu_pk, T_FIRAS) * 1e20
dev = np.max(np.abs(I_meas - B_f)) / B_pk                       # largest departure / peak
add_sci("s132-firas-dev", dev, 2)                               # 1.1 x 10^-3, printed as the value
WN_DEV = fixed(wn[np.argmax(np.abs(I_meas - B_f))], 2)          # where: the last point, 21.33 cm-1
val.add("s132-firas-wdev", WN_DEV)
near = B_f > 0.9 * B_pk                                         # the points around the maximum
dev_pk = np.max(np.abs(I_meas[near] - B_f[near])) / B_pk
add_sci("s132-firas-devpk", dev_pk, 1)                          # about 1 x 10^-4 at most
assert dev_pk < 1.5e-4
assert np.max(sig_f) / B_pk < 1e-3                              # flag N4: invisible on linear axis
val.add("s132-firas-n", str(len(FIRAS)))                        # 43
val.add("s132-firas-wlo", fixed(wn.min(), 2))
val.add("s132-firas-whi", fixed(wn.max(), 2))
val.add("s132-firas-glo", sig(nu_f.min() * 1e-9, 2))            # 68 GHz
val.add("s132-firas-ghi", sig(nu_f.max() * 1e-9, 2))            # 640 GHz

# ---------------------------------------------------------------------------------------
# In practice: warm bodies glow in the infrared
# ---------------------------------------------------------------------------------------
T_BODY = T_BODY_C + 273.15                                      # 310.15 -> printed 310 K
val.add("s132-body-C", f"{T_BODY_C:.0f}")
val.add("s132-body-K", f"{round(T_BODY, -1):.0f}")              # 310 K (decimals of the input)
lm_body = B_WIEN / float(f"{round(T_BODY, -1):.0f}")
val.add("s132-lm-body", sig(lm_body * 1e6, 2))                  # 9.3 um
val.add("s132-body-fac", sig(lm_body / l2, 2))                  # 13 times the red end
# v2.1 (OS 2026-11-23): Stefan-Boltzmann law; sigma from the exact h, c, k_B (not in the registry),
# and the net power per unit area of skin as a blackbody in a room at T_ROOM. Skin temperature (OS,
# 2026-11-23): the middle of the registry's comfortable mean skin temperature range, 32.8-33.8 degC
SIGMA = 2 * math.pi ** 5 * KB ** 4 / (15 * H ** 3 * C ** 2)     # W m-2 K-4
val.add("s132-sb", fixed(SIGMA * 1e8, 3))                       # 5.670 (x 10^-8 W m-2 K-4)
sig_p = float(fixed(SIGMA * 1e8, 3)) * 1e-8                     # the printed sigma
SKIN = M["human_body"]["skin_temperature_comfort"]["value"]     # [32.8, 33.8] degC
T_SKIN_C = 0.5 * (SKIN[0] + SKIN[1])                            # 33.3 degC
val.add("s132-skin-C", f"{T_SKIN_C:.0f}")                       # about 33 degC
T_SKIN_P = float(f"{T_SKIN_C + 273.15:.0f}")                    # 306 K, as printed
val.add("s132-skin-K", f"{T_SKIN_P:.0f}")
val.add("s132-sb-body", sig(sig_p * T_SKIN_P ** 4, 2))          # 500 W m-2
sb_net = sig_p * (T_SKIN_P ** 4 - T_ROOM ** 4)
val.add("s132-sb-net", sig(sb_net, 2))                          # 50 W m-2
assert sig(sb_net, 2) == sig(SIGMA * (T_SKIN_P ** 4 - T_ROOM ** 4), 2)
assert sig_p * T_ROOM ** 4 > 0.8 * sig_p * T_SKIN_P ** 4        # "nearly as much back"

# ---------------------------------------------------------------------------------------
# Photoelectric effect: Millikan's Fig. 6 slope and threshold (Worked example)
# ---------------------------------------------------------------------------------------
val.add("s132-mil-slope", fixed(SLOPE6 * 1e15, 3))              # 4.124 (x 10^-15 V s)
val.add("s132-e", fixed(E_CH * 1e19, 3))                        # 1.602 (x 10^-19 C)
h_mil = float(fixed(E_CH * 1e19, 3)) * float(fixed(SLOPE6 * 1e15, 3)) * 1e-34
val.add("s132-mil-h", fixed(h_mil * 1e34, 3))                   # 6.607 (x 10^-34 J s)
assert fixed(h_mil * 1e34, 3) == fixed(E_CH * SLOPE6 * 1e34, 3)
val.add("s132-h4", fixed(H * 1e34, 3))                          # 6.626
pct = 100 * (1 - float(fixed(h_mil * 1e34, 3)) / float(fixed(H * 1e34, 3)))
val.add("s132-mil-pct", sig(pct, 1))                            # 0.3 percent (one reliable figure)
assert sig(pct, 1) == sig(100 * (1 - E_CH * SLOPE6 / H), 1)     # printed and unrounded routes agree
h_eV = H / E_CH                                                 # eV s (= h/e in V s)
val.add("s132-heV", fixed(h_eV * 1e15, 3))                      # 4.136 (x 10^-15 eV s)
val.add("s132-nu0", "43.9")                                     # his label, x 10^13 s-1
assert abs(NU0 - 43.9e13) < 1e9
add_sci("s132-nu0s", NU0, 3)                                    # 4.39 x 10^14 Hz
lam0 = C / NU0
val.add("s132-lam0", sig(lam0 * 1e9, 3))                        # 683 nm
E0 = float(fixed(h_eV * 1e15, 3)) * 1e-15 * float(sci(NU0, 3)[0]) * 10 ** int(sci(NU0, 3)[1])
val.add("s132-E0", sig(E0, 3))                                  # 1.82 eV (from printed inputs)
assert sig(E0, 3) == sig(H * NU0 / E_CH, 3)
E0p = float(sig(E0, 3))
# a classical wave of chosen intensity 1.0 mW m-2 on a square 0.30 nm on a side, about the
# width of one atom (flag S3: 0.10 nm was a tenth of an atom's area): time to gather the
# threshold energy 1.82 eV (illustration; both values chosen)
I_DIM, SIDE = 1.0e-3, 0.30e-9
val.add("s132-dim-I", fixed(I_DIM * 1e3, 1))                    # 1.0 mW m-2
val.add("s132-dim-side", fixed(SIDE * 1e9, 2))                  # 0.30 nm
t_wave = E0p * float(fixed(E_CH * 1e19, 3)) * 1e-19 / (I_DIM * SIDE ** 2)
val.add("s132-dim-min", sig(t_wave / 60, 2))                    # about 54 min
assert 30 < t_wave / 60 < 60
val.add("s132-c4", fixed(C * 1e-8, 3))                          # 2.998 (x 10^8 m s-1)
# Millikan's own h (adopted, erg s -> J s) and how low his e was: 1 C = 10 c statC (c in m s-1)
H_OWN = MIL["h_adopted_erg_s"] * 1e-7                           # J s
val.add("s132-mil-hown", fixed(H_OWN * 1e34, 3))                # 6.569
E_ESU_TODAY = E_CH * 10 * C                                     # esu
val.add("s132-mil-epct", sig(100 * (1 - MIL["e_esu"] / E_ESU_TODAY), 2))   # 0.61 percent
val.add("s132-mil-hownpct", sig(100 * (1 - H_OWN / H), 2))      # 0.86 percent
# Penzias and Wilson's frequency, read from the history entry's statement
_st = DATA["history"]["cmb-discovery-1965"]["statement"]
import re  # noqa: E402
PW_MHZ = re.search(r"at (\d+) MHz", _st).group(1)
val.add("s132-pw-mhz", PW_MHZ)                                  # 4080
val.add("s132-rig-bet", sig(T_RIG / T_BET, 2))                  # 3.3
val.add("s132-mn-xa", "0.1")                                    # Math note 1, chosen arguments
val.add("s132-mn-xb", "10")

# Your turn: mercury 253.7 nm (in air) on his sodium
E254 = assert_air_safe(lambda l: H * C / l / E_CH, LAM_HG254, 3)
val.add("s132-hg254", fixed(LAM_HG254 * 1e9, 1))                # 253.7 nm (in air)
val.add("s132-E254", E254)                                      # 4.89 eV
val.add("s132-Ek254", fixed(float(E254) - E0p, 2))              # 3.07 eV
assert fixed(float(E254) - E0p, 2) == fixed(H * C / (LAM_HG254 * 1.00015) / E_CH - H * NU0 / E_CH, 2)

# Misconception: near-infrared light at a chosen 1000 nm, well below the threshold (flag S4: red
# light at 700 nm was only 0.05 eV, about 2 kBT, below it)
LAM_IR = 1000e-9
val.add("s132-ir-lam", f"{LAM_IR * 1e9:.0f}")
val.add("s132-E-ir", sig(H * C / LAM_IR / E_CH, 3))             # 1.24 eV
assert float(sig(H * C / LAM_IR / E_CH, 3)) < E0p - 0.5

# ---------------------------------------------------------------------------------------
# Photon momentum and a He-Ne beam of 1.0 mW (chosen)
# ---------------------------------------------------------------------------------------
val.add("s132-ne", fixed(LAM_NE * 1e9, 1))                      # 632.8 nm (in air)
E_ne = assert_air_safe(lambda l: H * C / l / E_CH, LAM_NE, 3)
val.add("s132-Ene", E_ne)                                       # 1.96 eV
p_ne = assert_air_safe(lambda l: H / l, LAM_NE, 3)
m_, e_ = sci(float(p_ne), 3)
val.add("s132-pne-m", m_)
val.add("s132-pne-e", e_)                                       # 1.05 x 10^-27 kg m s-1
P_BEAM = 1.00e-3                                                # W, chosen (three figures)
val.add("s132-P", fixed(P_BEAM * 1e3, 2))                       # 1.00 mW
Nph = assert_air_safe(lambda l: P_BEAM / (H * C / l), LAM_NE, 3)
m_, e_ = sci(float(Nph), 3)
val.add("s132-Nph-m", m_)
val.add("s132-Nph-e", e_)                                       # 3.19 x 10^15 s-1
# the force follows from the printed photon rate and momentum (flag N4) and agrees with P/c
F_beam = float(m_) * 10 ** int(e_) * float(p_ne)
assert sig(F_beam, 2) == sig(P_BEAM / C, 2)
add_sci("s132-F", F_beam, 2)                                    # 3.3 x 10^-12 N
add_sci("s132-hbar", HBAR, 4)                                   # 1.055 x 10^-34 J s
# a nitrogen molecule at its mean speed at 298 K, the temperature of Section 1.2's nitrogen
# (Eq. 1.15; flag N7), against the photon
T_N2 = 298.0                                                    # K, as in Section 1.2
val.add("s132-n2-T", f"{T_N2:.0f}")
M_N2 = species("N2", "molar_mass") / 1000.0                     # kg mol-1
v_n2 = math.sqrt(8 * NA * KB * T_N2 / (math.pi * M_N2))
val.add("s132-n2-v", sig(v_n2, 3))                              # 475 m s-1, as Section 1.2 prints
assert sig(v_n2, 3) == "475"
p_n2 = M_N2 / NA * v_n2
m_, e_ = sci(p_n2, 3)
val.add("s132-n2-p-m", m_)
val.add("s132-n2-p-e", e_)                                      # 2.21 x 10^-23 kg m s-1
val.add("s132-n2-ratio", f"{int(float(sig(p_n2 / float(p_ne), 2))):,}")   # about 21,000

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 the background at Penzias and Wilson's 4080 MHz (replaces a repeat of Section 0.1's photon
# energy item, flag P5): x = h nu/kB T, Planck's mean energy over kB T, the wavelength
NU_PW = int(PW_MHZ) * 1e6                                       # Hz, from the history entry
val.add("s132-p1-h", fixed(H * 1e34, 3))                        # 6.626 (x 10^-34 J s)
val.add("s132-p1-nu", fixed(NU_PW * 1e-9, 3))                   # 4.080 (x 10^9 Hz)
EJ_pw = add_sci("s132-p1-E", float(fixed(H * 1e34, 3)) * 1e-34 * NU_PW, 3)   # 2.70 x 10^-24 J
val.add("s132-p1-kB", fixed(KB * 1e23, 3))                      # 1.381 (x 10^-23 J K-1)
kT_pw = add_sci("s132-p1-kT", float(fixed(KB * 1e23, 3)) * 1e-23 * float(sig(T_CMB, 4)), 3)  # 3.76e-23 J
x_pw = EJ_pw / kT_pw
val.add("s132-p1-x", sig(x_pw, 2))                              # 0.072
assert sig(x_pw, 2) == sig(H * NU_PW / (KB * T_CMB), 2)
xp = float(sig(x_pw, 2))
val.add("s132-p1-ratio", sig(xp / math.expm1(xp), 2))           # 0.96
assert sig(xp / math.expm1(xp), 2) == sig(x_pw / math.expm1(x_pw), 2)
val.add("s132-p1-pct", sig(100 * (1 - xp / math.expm1(xp)), 1))  # 4 percent below kB T
val.add("s132-p1-lam", sig(C / NU_PW * 100, 3))                 # 7.35 cm
# PC-272 (v2): the Rayleigh-Jeans excess (e^x - 1)/x - 1 grows with x = h nu/kB T; frequency at
# which it reaches 10% for the background (about 11 GHz), against its peak per unit frequency
x10 = bisect(lambda x: math.expm1(x) / x - 1.10, 0.01, 1.0, 1e-12)[0]
nu10 = x10 * KB * T_CMB / H
val.add("s132-p1-pct10", "10")
val.add("s132-p1-nu10", sig(nu10 * 1e-9, 2))                    # GHz
assert 10e9 < nu10 < 12e9 and nu10 > 2 * NU_PW
assert sig(float(fixed(C * 1e-8, 3)) * 1e8 / NU_PW * 100, 3) == sig(C / NU_PW * 100, 3)

# P2 a filament at a chosen 2700 K
T_FIL = 2700.0
val.add("s132-p2-T", f"{T_FIL:.0f}")
val.add("s132-p2-lm", sig(float(fixed(B_WIEN * 1e3, 3)) * 1e-3 / T_FIL * 1e6, 3))   # 1.07 um
assert sig(float(fixed(B_WIEN * 1e3, 3)) * 1e-3 / T_FIL * 1e6, 3) == sig(B_WIEN / T_FIL * 1e6, 3)

# P3 blackbody peaking at the He-Ne line
Tne = assert_air_safe(lambda l: B_WIEN / l, LAM_NE, 3)
m_, e_ = sci(float(Tne), 3)
val.add("s132-p3-T-m", m_)
val.add("s132-p3-T-e", e_)                                      # 4.58 x 10^3 K
assert sig(float(fixed(B_WIEN * 1e3, 3)) * 1e-3 / (float(fixed(LAM_NE * 1e9, 1)) * 1e-9), 3) == sig(float(Tne), 3)

# P4 sodium 589.0 nm and mercury 435.8 nm on Millikan's sodium
D2 = [r for r in species("Na", "D_lines_nist_handbook") if r["line"] == "D1"][0]
LAM_D2 = D2["lambda_air"] * 1e-10
val.add("s132-p4-na", fixed(LAM_D2 * 1e9, 1))                   # 589.6 (in air), D1: D2 rounds differently in air and vacuum (N1)
val.add("s132-p4-hg", fixed(LAM_HG436 * 1e9, 1))                # 435.8 (in air)
Ena = assert_air_safe(lambda l: H * C / l / E_CH, LAM_D2, 3)
Ehg = assert_air_safe(lambda l: H * C / l / E_CH, LAM_HG436, 3)
val.add("s132-p4-Ena", Ena)                                     # 2.10
val.add("s132-p4-Ehg", Ehg)                                     # 2.84
val.add("s132-p4-Kna", fixed(float(Ena) - E0p, 2))              # 0.28
val.add("s132-p4-Khg", fixed(float(Ehg) - E0p, 2))              # 1.02
val.add("s132-hc-eVnm", sig(H * C / E_CH * 1e9, 5))             # 1239.8 eV nm
# PC-218 (v2): (c) a near-infrared diode laser at a chosen 750 nm, below the threshold (683 nm)
LAM_P4IR = 750e-9
val.add("s132-p4-ir", f"{LAM_P4IR * 1e9:.0f}")
Eir = assert_air_safe(lambda l: H * C / l / E_CH, LAM_P4IR, 3)
val.add("s132-p4-Eir", Eir)                                     # 1.65 eV
assert float(Eir) < E0p and LAM_P4IR > lam0

# P5 a laser of chosen power and wavelength: 5.0 mW at 405 nm
P5_P, P5_L = 5.0e-3, 405e-9
val.add("s132-p5-P", "5.0")
val.add("s132-p5-lam", "405")
EJ405 = add_sci("s132-p5-EJ", H * C / P5_L, 3)                  # 4.90 x 10^-19 J
add_sci("s132-p5-N", P5_P / EJ405, 2)                           # 1.0 x 10^16 s-1
assert sig(P5_P / EJ405, 2) == sig(P5_P / (H * C / P5_L), 2)
p405 = add_sci("s132-p5-p", H / P5_L, 3)                        # 1.64 x 10^-27 kg m s-1
add_sci("s132-p5-F", P5_P / C, 2)                               # 1.7 x 10^-11 N

# P6 (Math skill) Planck's mean energy over kBT at x = 0.5, 2, 5, against the limits
for tag, x in (("a", 0.5), ("b", 2.0), ("c", 5.0)):
    val.add(f"s132-p6-x{tag}", sig(x, 1) if x != 0.5 else "0.5")
    val.add(f"s132-p6-r{tag}", sig(x / math.expm1(x), 3))
    val.add(f"s132-p6-ex{tag}", sig(math.exp(x), 4))
val.add("s132-p6-large", sig(5 * math.exp(-5), 3))              # x e^-x at x = 5: 0.0337
lam_x1 = H * C / (KB * T_ROOM)
val.add("s132-p6-lam", sig(lam_x1 * 1e6, 3))                    # 48.0 um at 300 K

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C2 where Rayleigh-Jeans is 10 percent above Planck at 5772 K
g = lambda x: math.expm1(x) / x - 1.10                          # noqa: E731
x10, n10 = bisect(g, 0.01, 1.0, 1e-6)
val.add("s132-c2-x", sig(x10, 3))                               # 0.191
lam10 = H * C / (x10 * KB * T_SUN)
val.add("s132-c2-lam", sig(lam10 * 1e6, 3))                     # 13.3 um
lam10p = float(sci(c2, 5)[0]) * 10 ** int(sci(c2, 5)[1]) / (float(sig(x10, 3)) * T_SUN)
assert sig(lam10p * 1e6, 3) == sig(lam10 * 1e6, 3)
val.add("s132-c2-approx", sig(0.2, 1))                          # x/2 = 0.1 gives x about 0.2
val.add("s132-c2-pct", "10")                                    # chosen tolerance, percent
val.add("s132-c2-r", "1.10")
val.add("s132-c2-hx", "0.1")                                    # x/2 = 0.1
val.add("s132-c3-lo", "2")
val.add("s132-c3-hi", "3")
val.add("s132-c3-mid", "2.5")
val.add("s132-p6-x1", "1")
# C3 the per-frequency peak by bisection, applied to Betelgeuse
val.add("s132-c3-f2", fixed(f3(2.0), 3))                        # +0.594
val.add("s132-c3-f3", fixed(f3(3.0), 3))                        # -0.149
val.add("s132-c3-f25", fixed(f3(2.5), 3))                       # +0.254
lnu_bet = C / (x3_full * KB * T_BET / H)
val.add("s132-c3-bet", sig(lnu_bet * 1e6, 3))                   # 1.42 um
val.add("s132-c3-ratio", sig(lnu_bet / lm_bet, 3))              # 1.76 for every T
assert sig(lnu_bet / lm_bet, 3) == sig((C / nu_cmb) / lm_cmb, 3)

# ---------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------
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

# Figure 1: Rayleigh-Jeans against Planck at 5772 K ---------------------------------------
X1_LO, X1_HI = 0, 3000                                          # nm, axis range
lam_nm = np.linspace(100, X1_HI, 2901)
lam_m = lam_nm * 1e-9
pl = planck_lam(lam_m, T_SUN) * 1e-6                            # mJ m-3 nm-1
rj = rj_lam(lam_m, T_SUN) * 1e-6
YMAX1 = 1.6
fig, ax = plt.subplots(figsize=(3.25, 2.3))
ax.plot(lam_nm, pl, color=GARNET, lw=1.4, ls="-")
rj_plot = np.where(rj <= YMAX1 * 1.05, rj, np.nan)
ax.plot(lam_nm, rj_plot, color=BLUE, lw=1.4, ls=(0, (5, 2)))
lam_exit = (8 * math.pi * KB * T_SUN / (YMAX1 * 1e6)) ** 0.25 * 1e9   # nm where RJ leaves the plot
ax.text(1560, 1.05, "classical\n(Rayleigh–Jeans)", color=BLUE, ha="left", va="center")
ax.text(640, 1.12, "Planck", color=GARNET, ha="left", va="center")
ax.set_xlim(X1_LO, X1_HI)
ax.set_ylim(0, YMAX1)
ax.set_xlabel(r"Wavelength, $\lambda$/nm")
ax.set_ylabel(r"Spectral energy density," "\n" r"$\rho$/(mJ m$^{-3}$ nm$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch13_02_classical." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch13_02_classical.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Wavelength/nm", "Planck distribution/(mJ m-3 nm-1)",
                "Rayleigh-Jeans law/(mJ m-3 nm-1)"])
    for ln in list(range(100, 1000, 50)) + list(range(1000, 3001, 250)):
        lm = ln * 1e-9
        w.writerow([ln, sig(planck_lam(lm, T_SUN) * 1e-6, 3), sig(rj_lam(lm, T_SUN) * 1e-6, 3)])
pk1 = planck_lam(lm_sun, T_SUN) * 1e-6
val.add("s132-f1-pk", sig(pk1, 3))                              # 1.10 mJ m-3 nm-1
val.add("s132-f1-exit", sig(lam_exit, 3))                       # RJ leaves the top at 1060 nm (N6)
r3000 = rj_lam(X1_HI * 1e-9, T_SUN) / planck_lam(X1_HI * 1e-9, T_SUN)
val.add("s132-f1-r3000", sig(r3000, 2))                         # 1.6 at 3000 nm
val.add("s132-f1-ymax", sig(YMAX1, 2))
LAM_LOW1 = 150                                                  # nm, where Planck's curve is near zero
assert planck_lam(LAM_LOW1 * 1e-9, T_SUN) / planck_lam(lm_sun, T_SUN) < 0.01
val.add("s132-fig1-alt", (
    f"Graph of energy density against wavelength at {TSUN_S} K: Planck's curve peaks near "
    f"{sig(lm_sun * 1e9, 1)} nm, while the classical curve rises off the top."))
assert len(dict(val.items)["s132-fig1-alt"]) <= 150
val.add("s132-fig1-long", (
    f"The horizontal axis shows the wavelength from {X1_LO} to {X1_HI} nanometers and the vertical "
    f"axis the spectral energy density from 0 to {sig(YMAX1, 2)} millijoules per cubic meter per "
    f"nanometer. Both curves are computed for a temperature of {TSUN_S} K. The solid Planck curve "
    f"rises steeply from almost zero at {LAM_LOW1} nanometers to a peak of {sig(pk1, 3)} at "
    f"{fixed(lm_sun * 1e9, 1)} nanometers and then falls slowly toward the infrared. The dashed "
    f"classical curve, the Rayleigh–Jeans law, lies above the Planck curve everywhere; it grows "
    f"without limit toward short wavelengths and leaves the top of the plot near "
    f"{sig(lam_exit, 3)} nanometers. At {sig(LAM_C * 1e9, 3)} nanometers it is {sig(ratio_c, 2)} "
    f"times the Planck value, and at {X1_HI} nanometers the two differ by a factor of "
    f"{sig(r3000, 2)}."))

# Figure 2: three stars, each scaled to its own peak --------------------------------------
X2_LO, X2_HI = 100, 2500                                        # nm, axis range
lam2 = np.linspace(X2_LO, X2_HI, 2401)
TS = {"Betelgeuse": f"{T_BET:.0f}", "Sun": TSUN_S, "Rigel": f"{T_RIG:,.0f}"}   # as printed
fig, ax = plt.subplots(figsize=(3.25, 2.3))
ax.axvspan(VIS_LO, VIS_HI, color=GOLD_TINT, lw=0, zorder=0)
ax.text((VIS_LO + VIS_HI) / 2, 0.05, "visible", color=SLATE, ha="center", va="center")
LBL = {"Betelgeuse": (1250, 0.93, "left"), "Sun": (502, 1.07, "center"),
       "Rigel": (250, 1.07, "center")}
csv_cols = []
for name, T, _, col, ls in STARS:
    y = planck_lam(lam2 * 1e-9, T)
    y = y / planck_lam(B_WIEN / T, T)
    csv_cols.append(y)
    ax.plot(lam2, y, color=col, lw=1.4, ls=ls, zorder=2)
    ax.plot([B_WIEN / T * 1e9], [1.0], "o", ms=3.4, color=col, mec=col, zorder=3)
    xl, yl, al = LBL[name]
    ax.text(xl, yl, name, color=col, ha=al, va="center")
ax.set_xlim(X2_LO, X2_HI)
ax.set_ylim(0, 1.15)
ax.set_xlabel(r"Wavelength, $\lambda$/nm")
ax.set_ylabel("Energy density relative\nto each star's peak")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch13_02_stars." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch13_02_stars.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Wavelength/nm"] + [f"{name}, {TS[name]} K (relative)" for name, *_ in STARS])
    for ln in list(range(X2_LO, 1000, 50)) + list(range(1000, X2_HI + 1, 250)):
        w.writerow([ln] + [sig(planck_lam(ln * 1e-9, T) / planck_lam(B_WIEN / T, T), 3)
                           for _, T, _, _, _ in STARS])
val.add("s132-fig2-alt", (
    "Graph of three Planck curves scaled to their peaks: Rigel peaks in the ultraviolet, the Sun "
    "in the visible, Betelgeuse in the infrared."))
assert len(dict(val.items)["s132-fig2-alt"]) <= 150
val.add("s132-fig2-long", (
    f"The horizontal axis shows the wavelength from {X2_LO} to {X2_HI} nanometers, with the visible "
    f"band from {VIS_LO} to {VIS_HI} nanometers shaded; the vertical axis shows the energy density "
    f"relative to each curve's own peak, from 0 to 1. The three curves are Planck distributions "
    f"per unit wavelength computed at the stars' effective temperatures, each marked with a dot at "
    f"its peak. The dashed curve for Rigel at {TS['Rigel']} K peaks at {sig(lm_rig * 1e9, 3)} "
    f"nanometers in the ultraviolet and falls steeply on its short side. The solid curve for the "
    f"Sun at {TS['Sun']} K peaks at {fixed(lm_sun * 1e9, 1)} nanometers, inside the visible band, "
    f"which it spans broadly. The dash-dot curve for Betelgeuse at {TS['Betelgeuse']} K peaks at "
    f"{sig(lm_bet * 1e9, 3)} nanometers in the near infrared and is the broadest of the three."))

# Figure 3: the FIRAS spectrum with Planck's law at 2.725 K, scaled to the curve's maximum ----
WN_LO, WN_HI, Y3_MAX = 1.0, 22.5, 1.1                           # cm-1 (line), axis top, y top
wn_line = np.linspace(WN_LO, WN_HI, 1000)
B_line = bnu(wn_line * 100 * C, T_FIRAS) * 1e20 / B_pk
I_rel = I_meas / B_pk
TF_S = sig(T_FIRAS, 4)                                          # 2.725
fig, ax = plt.subplots(figsize=(3.25, 2.5))
ax.plot(wn_line, B_line, color=GARNET, lw=1.3, ls="-", zorder=2)
ax.plot(wn, I_rel, "o", ms=3.2, mfc="white", mec=NAVY, mew=0.9, zorder=3)
# direct labels attached to their series by short leader lines (flag B2): the line where no
# circle covers it (its rising part below the first point), the circles at one point
lx = 1.5                                                        # cm-1, a bare stretch of the line
ly = bnu(lx * 100 * C, T_FIRAS) * 1e20 / B_pk
ax.annotate(f"Planck's law, {TF_S} K (line)", xy=(lx, ly), xytext=(2.6, 0.065), color=GARNET,
            ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=GARNET, lw=0.6, shrinkA=1, shrinkB=1))
kp = int(np.argmin(np.abs(wn - 9.5)))                           # a circle on the falling side
ax.annotate("FIRAS data (circles)", xy=(wn[kp], I_rel[kp]), xytext=(11.5, 0.78), color=NAVY,
            ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.6, shrinkA=1, shrinkB=3))
ax.set_xlim(0, WN_HI)
ax.set_ylim(0, Y3_MAX)
ax.set_xlabel(r"Wavenumber, $\tilde{\mathcal{\nu}}$/cm$^{-1}$")
ax.set_ylabel("Intensity per unit frequency,\nrelative to the curve's maximum")
top = ax.secondary_xaxis("top", functions=(lambda w_: w_ * C * 100 * 1e-9,
                                           lambda f_: f_ / (C * 100 * 1e-9)))
top.set_xticks([0, 100, 200, 300, 400, 500, 600])
top.set_xlabel(r"Frequency, $\mathcal{\nu}$/GHz")
top.tick_params(direction="in")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch13_02_cmb." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch13_02_cmb.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Wavenumber/cm-1", "Frequency/GHz", "FIRAS intensity (relative, measured)",
                f"Planck's law at {TF_S} K (relative, computed)"])
    for k in range(len(wn)):
        w.writerow([fixed(wn[k], 2), sig(nu_f[k] * 1e-9, 3), fixed(I_rel[k], 4),
                    fixed(B_f[k] / B_pk, 4)])
val.add("s132-fig3-alt", (
    f"Graph of the cosmic microwave background spectrum: {len(FIRAS)} measured points lie on "
    f"Planck's curve for {TF_S} K, which peaks near {sig(nu_cmb / C / 100, 2)} per centimeter."))
assert len(dict(val.items)["s132-fig3-alt"]) <= 150
GHZ_TOP = sig(WN_HI * 100 * C * 1e-9, 2)                        # about 670 GHz at the right edge
val.add("s132-fig3-long", (
    f"The bottom axis shows the wavenumber from 0 to {WN_HI} per centimeter and the top axis the "
    f"same scale as frequency, from 0 to about {GHZ_TOP} gigahertz. The vertical axis shows the "
    f"intensity per unit frequency relative to the maximum of the computed curve, from 0 to "
    f"{Y3_MAX}. The solid line is Planck's law per unit frequency at {TF_S} K; it rises from about "
    f"{sig(B_line[0], 2)} at {WN_LO:.0f} per centimeter to its maximum of 1 at "
    f"{sig(nu_cmb / C / 100, 3)} per centimeter ({sig(nu_cmb * 1e-9, 3)} gigahertz) and falls to "
    f"about {sig(B_line[-1], 2)} at {WN_HI} per centimeter. The {len(FIRAS)} open circles are the "
    f"FIRAS measurements from {fixed(wn.min(), 2)} to {fixed(wn.max(), 2)} per centimeter; every "
    f"one lies on the line. Near the maximum they depart from it by about "
    f"{sci(dev_pk, 1)[0]} × 10{supers(sci(dev_pk, 1)[1])} of the maximum at most, and the largest "
    f"departure, at {WN_DEV} per centimeter, is {sci(dev, 2)[0]} × 10{supers(sci(dev, 2)[1])}."))

for key, text in val.items:
    assert not any(ch in text for ch in "%#&_^\\{}~$"), (key, text)
val.write()

print("lead: RJ vis room %.3g J/m3, Planck vis Sun %.3g J/m3, ratio %.3g; Planck vis room %.3g"
      % (u_rj_vis_room, u_pl_vis_sun, lead_ratio, u_pl_vis_room))
print("x5 %.6f (n=%d), x3 %.6f; b calc %.6g" % (x5_full, n5, x3_full, b_calc))
print("stars nm: sun %.2f bet %.2f rig %.2f; sun per-freq %.1f" %
      (lm_sun * 1e9, lm_bet * 1e9, lm_rig * 1e9, lnu_sun * 1e9))
print("CMB: lm %.4f mm, nu %.2f GHz, wn %.4f, lnu %.4f mm; FIRAS dev/peak %.2e" %
      (lm_cmb * 1e3, nu_cmb * 1e-9, nu_cmb / C / 100, C / nu_cmb * 1e3, dev))
print("Millikan h %.4e, pct %.3f, E0 %.4f, lam0 %.2f nm; E254 %s Ek %.3f" %
      (h_mil, pct, H * NU0 / E_CH, lam0 * 1e9, E254, H * C / LAM_HG254 / E_CH - H * NU0 / E_CH))
print("C2 x10 %.5f lam %.3f um" % (x10, lam10 * 1e6))
