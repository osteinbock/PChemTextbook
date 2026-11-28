"""Section 12.2 Diffusion in liquids and encounter-limited reactions: every number, both figures.

Writes compute/out/ch12_02.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch12_02_{gauss,times}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants k_B, N_A (R = k_B N_A, exact); species.H2O molar_mass, viscosity_298K_1bar,
  viscosity_310K_1bar, viscosity_isobar_1bar, self_diffusion_holz (25 and 30 degC rows only),
  liquid_density_isotherm_298K (1 bar row); species.O2.diffusion_water_25C_bionumbers;
  species.GFP_S65T.diffusion_saline_swaminathan (D and the cytoplasm factor 3.2, which is in the
  entry's conditions string); materials.synaptic_cleft (glutamate D free and in the cleft, cleft
  height); kinetics.H_OH_recombination.k_25C_eigen; kinetics.carbonic_anhydrase_II kcat, K_M.

Registry-check findings handled here (work/ch11/flags_registry.json):
  N2  carbonic anhydrase is about 50 times BELOW k_d (never "within an order of magnitude").
  N3  water self-diffusion at 37 degC is not used (25 and 30 degC rows only).
  N5  no pH or temperature is printed for the carbonic anhydrase values.
  N6  GFP's measurement temperature is not stated: no GFP radius in the text; the practice item
      states the assumed temperature beside each radius.
  N10 O2 in water is rounded to two figures (2.1e-9 m2 s-1) before any use.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs.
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

R = gas_constant()
KB = const("k_B")
NA = const("N_A")
YEAR = 365.25 * 24 * 3600.0          # s (Julian year)
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD_TINT = "#2C2A29", "#565554", "#E7DCC4"

val = Values("ch12_02")


def sci(x, n=2):
    """(mantissa, exponent) strings of x with n significant figures, via the shared sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n=2):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n=2):
    """Add sig(x, n) and return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
H2O = DATA["species"]["H2O"]
ETA25 = species("H2O", "viscosity_298K_1bar") * 1e-6             # Pa s, 298.15 K
ETA37 = species("H2O", "viscosity_310K_1bar") * 1e-6             # Pa s, 310.15 K
ISO = [(r["T"], r["eta"] * 1e-6) for r in species("H2O", "viscosity_isobar_1bar")]
HOLZ = {r["theta_C"]: r["D"] * 1e-9 for r in species("H2O", "self_diffusion_holz")
        if not r.get("extrapolated")}                             # flag N3: 25, 30 degC only
assert sorted(HOLZ) == [25, 30]
DW25, DW30 = HOLZ[25], HOLZ[30]
M_W = species("H2O", "molar_mass") / 1000.0                       # kg mol-1
RHO_W = [r["rho"] for r in species("H2O", "liquid_density_isotherm_298K") if r["p"] == 1.0][0]
D_O2_RAW = species("O2", "diffusion_water_25C_bionumbers") * 1e-12   # um2 s-1 -> m2 s-1
D_O2 = float(sig(D_O2_RAW, 2))                                    # flag N10: two figures
GFP = DATA["species"]["GFP_S65T"]["diffusion_saline_swaminathan"]
D_GFP = GFP["value"] * 1e-4                                       # cm2 s-1 -> m2 s-1
_m = re.search(r"relative viscosity \(cytoplasm/water\) of ([0-9.]+)", GFP["conditions"])
CYTO_TXT = _m.group(1)                                            # "3.2", as printed in the entry
CYTO = float(CYTO_TXT)                                            # cytoplasm/water, from conditions
# capillary-to-cell distance as the O2 entry's derive gives it ("10 um (a capillary-to-cell distance)")
_m = re.search(r"diffuse (\d+) um \(a capillary-to-cell distance\)",
               DATA["species"]["O2"]["diffusion_water_25C_bionumbers"]["derive"])
CAP_UM = _m.group(1)
K_SUC = DATA["kinetics"]["sucrose_hydrolysis"]["k_acid_30C_vyas"]["value"]   # L mol-1 s-1, 30 degC
assert "30 degC" in DATA["kinetics"]["sucrose_hydrolysis"]["k_acid_30C_vyas"]["conditions"]
CLEFT = DATA["materials"]["synaptic_cleft"]
D_GLU_FREE = CLEFT["glutamate_D_free_37C"]["value"] * 1e-12 / 1e-3   # um2 ms-1 -> m2 s-1
D_GLU_CLEFT = CLEFT["glutamate_D_cleft"]["value"] * 1e-12 / 1e-3
H_LO, H_HI = CLEFT["cleft_height_em"]["value"]["low"], CLEFT["cleft_height_em"]["value"]["high"]
K_HOH = DATA["kinetics"]["H_OH_recombination"]["k_25C_eigen"]["value"]
KCAT = DATA["kinetics"]["carbonic_anhydrase_II"]["kcat_angeli"]["value"]
KM = DATA["kinetics"]["carbonic_anhydrase_II"]["K_M_angeli"]["value"] * 1e-3   # mol L-1

T25, T37 = 298.15, 310.15
val.add("s122-T25", "298.15")
val.add("s122-T37", "310.15")
val.add("s122-c25", "25")
val.add("s122-c30", "30")
val.add("s122-c37", "37.0")
val.add("s122-c37g", "37")                       # glutamate's free value: "37 degC" as stored
val.add("s122-eta25", sig(ETA25 * 1e3, 3))       # mPa s
val.add("s122-eta37", sig(ETA37 * 1e3, 3))
val.add("s122-eta25-4", sig(ETA25 * 1e4, 4))     # in 10^-4 Pa s, for worked steps
val.add("s122-Dw25", f"{DW25 * 1e9:.3f}")        # 10^-9 m2 s-1, as stored (4 s.f.)
val.add("s122-Dw30", f"{DW30 * 1e9:.3f}")
val.add("s122-DO2", sig(D_O2 * 1e9, 2))          # 10^-9 m2 s-1
val.add("s122-DGFP", sig(D_GFP * 1e11, 2))       # 10^-11 m2 s-1
val.add("s122-DGFP-um", sig(D_GFP * 1e12, 2))    # um2 s-1
val.add("s122-cyto", CYTO_TXT)

# ---------------------------------------------------------------------------------------
# Lead: a thin layer of O2 in still water, rms spread in 1 s and time to spread 1 cm
# ---------------------------------------------------------------------------------------
lead_rms = math.sqrt(2 * D_O2 * 1.0)
val.add("s122-lead-rms", sig(lead_rms * 1e6, 2))                 # um
t_1cm = 0.01 ** 2 / (2 * D_O2)
val.add("s122-lead-1cm-h", sig(t_1cm / 3600, 2))                 # h

# ---------------------------------------------------------------------------------------
# Math note 3: the Gaussian at one and two widths
# ---------------------------------------------------------------------------------------
val.add("s122-g1-pct", sig(100 * math.exp(-0.5), 2))
val.add("s122-g2-pct", sig(100 * math.exp(-2.0), 2))
val.add("s122-g3-pct", sig(100 * math.exp(-4.5), 2))           # at three widths

# ---------------------------------------------------------------------------------------
# Figure 1: spreading Gaussian for O2 at 0.01, 0.1 and 1 s
# ---------------------------------------------------------------------------------------
TIMES = [0.01, 0.1, 1.0]
TLAB = ["0.01", "0.1", "1"]
for i, (tt, lab) in enumerate(zip(TIMES, TLAB), 1):
    val.add(f"s122-f1-t{i}", lab)
    val.add(f"s122-f1-w{i}", sig(math.sqrt(2 * D_O2 * tt) * 1e6, 2))      # um
    val.add(f"s122-f1-p{i}", sig(math.sqrt(TIMES[0] / tt), 2))           # peak, rel. to first
val.add("s122-f1-wratio", sig(math.sqrt(10), 2))


def profile(x, t):
    """c_B(x, t) relative to the center value at the earliest time."""
    return math.sqrt(TIMES[0] / t) * np.exp(-x ** 2 / (4 * D_O2 * t))


XMAX = 200e-6
x = np.linspace(-XMAX, XMAX, 2001)

# ---------------------------------------------------------------------------------------
# Random walk: water's self-diffusion at 25 degC against its mean speed
# ---------------------------------------------------------------------------------------
w_rms = math.sqrt(2 * DW25 * 1.0)
val.add("s122-w-rms", sig(w_rms * 1e6, 3))                        # um in 1 s
v_mean_w = math.sqrt(8 * R * T25 / (math.pi * M_W))
val.add("s122-w-vmean", sig(v_mean_w, 3))                         # m s-1

# ---------------------------------------------------------------------------------------
# Misconception: O2 across 10 um, 1 cm and 1 m
# ---------------------------------------------------------------------------------------
CELL = 10e-6                                       # m, a cell-sized distance (chosen)
val.add("s122-cell-um", "10")
val.add("s122-cell-e", str(round(math.log10(CELL))))             # 10 um = 10^-5 m
val.add("s122-ip-cap-um", CAP_UM)                                 # In practice, from the registry
val.add("s122-cm", "1")                            # the 1 cm and 1 m of the text and figure
val.add("s122-ip-x1-um", "100")                    # In practice distances (chosen)
val.add("s122-ip-x2-mm", "1")
val.add("s122-f2-guide", "1")                      # the 1 us, 1 s, 1 h guides of Figure 2
kda = DATA["species"]["GFP_S65T"]["_name"].split("about ")[1].split(" kDa")[0]
val.add("s122-gfp-kda", kda)
t10 = (CELL) ** 2 / (2 * D_O2)
val.add("s122-o2-10um-ms", sig(t10 * 1e3, 2))
val.add("s122-o2-1cm-h", sig(t_1cm / 3600, 2))
M_O2 = species("O2", "molar_mass") / 1000.0
v_mean_o2 = math.sqrt(8 * R * T25 / (math.pi * M_O2))
val.add("s122-o2-vmean", sig(v_mean_o2, 3))                      # m s-1 at 298.15 K
t10p = float(sig(t10 * 1e3, 2)) * 1e-3                             # the printed 24 ms
val.add("s122-o2-path", sig(float(sig(v_mean_o2, 3)) * t10p, 2))  # m travelled in that time
val.add("s122-o2-path-e", str(int(round(math.log10(v_mean_o2 * t10 / CELL)))))  # ~10^6
t1m = 1.0 / (2 * D_O2)
val.add("s122-o2-1m-yr", sig(t1m / YEAR, 2))

# ---------------------------------------------------------------------------------------
# Worked example: glutamate across the synaptic cleft
# ---------------------------------------------------------------------------------------
H_MID = (H_LO + H_HI) / 2                                          # nm, middle of the range
val.add("s122-ex-hlo", str(H_LO))
val.add("s122-ex-hhi", str(H_HI))
val.add("s122-ex-h", f"{H_MID:.0f}")
val.add("s122-ex-Dc-um", f"{CLEFT['glutamate_D_cleft']['value']:.2f}")      # um2 ms-1
add_sci("s122-ex-Dc", D_GLU_CLEFT, 2)                              # m2 s-1
x2 = (H_MID * 1e-9) ** 2
add_sci("s122-ex-x2", x2, 2)
add_sci("s122-ex-2D", 2 * D_GLU_CLEFT, 2)
t_ex = x2 / (2 * D_GLU_CLEFT)
add_sci("s122-ex-t", t_ex, 2)                                      # s
val.add("s122-ex-t-us", sig(t_ex * 1e6, 2))
val.add("s122-ex-tlo-us", sig((H_LO * 1e-9) ** 2 / (2 * D_GLU_CLEFT) * 1e6, 2))
val.add("s122-ex-thi-us", sig((H_HI * 1e-9) ** 2 / (2 * D_GLU_CLEFT) * 1e6, 2))
val.add("s122-ex-Df-um", f"{CLEFT['glutamate_D_free_37C']['value']:.1f}")
add_sci("s122-ex-Df", D_GLU_FREE, 2)
val.add("s122-ex-tf-us", sig(x2 / (2 * D_GLU_FREE) * 1e6, 2))
val.add("s122-ex-ratio", sig(D_GLU_FREE / D_GLU_CLEFT, 1))         # "about three times"
# spread of the times against the spread of the heights (from the printed times)
tlo_p = float(sig((H_LO * 1e-9) ** 2 / (2 * D_GLU_CLEFT) * 1e6, 2))
thi_p = float(sig((H_HI * 1e-9) ** 2 / (2 * D_GLU_CLEFT) * 1e6, 2))
val.add("s122-ex-tratio", sig(thi_p / tlo_p, 2))
val.add("s122-ex-hratio", sig(H_HI / H_LO, 3))                    # 1.67, whose square is 2.8
assert sig(float(sig(H_HI / H_LO, 3)) ** 2, 2) == sig(thi_p / tlo_p, 2)

# ---------------------------------------------------------------------------------------
# Stokes-Einstein: radius of a water molecule; volume per molecule from the density
# ---------------------------------------------------------------------------------------
r_w = KB * T25 / (6 * math.pi * ETA25 * DW25)
r_w_slip = KB * T25 / (4 * math.pi * ETA25 * DW25)
val.add("s122-se-rw", sig(r_w * 1e9, 3))                           # nm
val.add("s122-se-rw-slip", sig(r_w_slip * 1e9, 3))
v_molec = 1.0 / (RHO_W * 1e3 * NA)                                 # m3
r_vol = (3 * v_molec / (4 * math.pi)) ** (1 / 3)
val.add("s122-se-rho", sig(RHO_W, 4))                              # mol L-1
val.add("s122-se-vmol", sig(v_molec * 1e27, 3))                    # nm3
val.add("s122-se-rvol", sig(r_vol * 1e9, 2))                       # nm
assert abs(r_w * 1e9 - 0.107) < 0.001

# Viscosity of water against temperature (stored isobar)
T_LO, ETA_LO = ISO[0]
T_HI, ETA_HI = ISO[-1]
val.add("s122-v-Tlo", f"{T_LO:.0f}")
val.add("s122-v-Thi", f"{T_HI:.0f}")
val.add("s122-v-etalo", sig(ETA_LO * 1e3, 3))
val.add("s122-v-etahi", sig(ETA_HI * 1e3, 3))
val.add("s122-v-ratio", sig(ETA_LO / ETA_HI, 2))

# D proportional to T/eta between 25 and 30 degC; eta at 303.15 K log-linear between 300 and 305 K
T30 = 303.15
(Ta, ea), (Tb, eb) = [(T_, e_) for T_, e_ in ISO if T_ in (300.0, 305.0)]
eta30 = math.exp(math.log(ea) + (math.log(eb) - math.log(ea)) * (T30 - Ta) / (Tb - Ta))
val.add("s122-se-T30", "303.15")
val.add("s122-se-eta30", sig(eta30 * 1e3, 3))
val.add("s122-se-Ta", f"{Ta:.0f}")
val.add("s122-se-Tb", f"{Tb:.0f}")
pred = (T30 / T25) * (ETA25 / eta30)
meas = DW30 / DW25
val.add("s122-se-pred", sig(pred, 3))                             # Holz: about 1 percent
val.add("s122-se-meas", sig(meas, 3))
val.add("s122-se-diff-pct", sig(100 * abs(pred - meas) / meas, 1))
val.add("s122-se-Tr", sig(T30 / T25, 4))
val.add("s122-se-er", sig(float(sig(ETA25 * 1e3, 3)) / float(sig(eta30 * 1e3, 3)), 4))
# the printed prediction follows from the printed factors
assert sig(float(sig(T30 / T25, 4)) * float(sig(float(sig(ETA25 * 1e3, 3)) / float(sig(eta30 * 1e3, 3)), 4)), 3) == sig(pred, 3)

# ---------------------------------------------------------------------------------------
# Diffusion-controlled rate constant
# ---------------------------------------------------------------------------------------
RT25 = R * T25
val.add("s122-kd-RT", sig(RT25, 4))                                # J mol-1
RT25p = float(sig(RT25, 4))
eta25p = float(sig(ETA25 * 1e4, 4)) * 1e-4
kd25_m3 = 8 * RT25p / (3 * eta25p)                                 # m3 mol-1 s-1, from printed
add_sci("s122-kd-m3", kd25_m3, 3)
kd25 = add_sci("s122-kd25", 8 * R * T25 / (3 * ETA25) * 1e3, 3)    # L mol-1 s-1
assert abs(kd25_m3 * 1e3 - kd25) / kd25 < 2e-3
kd37 = add_sci("s122-kd37", 8 * R * T37 / (3 * ETA37) * 1e3, 3)
# how often one B meets an A at [A] = 1.0 mmol L-1 (chosen)
A_MM = "1.0"                                                       # mmol L-1, chosen (2 s.f.)
val.add("s122-kd-A", A_MM)
kdA = add_sci("s122-kd-kA", kd25 * float(A_MM) * 1e-3, 2)          # s-1, from printed kd25; 2 s.f.
val.add("s122-kd-tau-us", sig(1 / kdA * 1e6, 2))                   # us, from the printed k_d[A]
# slip boundary (4 pi instead of 6 pi) in both partners: k_d grows by 6/4
val.add("s122-kd-slip", sig(6 / 4, 2))
add_sci("s122-hoh", K_HOH, 2)
val.add("s122-hoh-ratio", sig(K_HOH / kd25, 2))
kcm = add_sci("s122-ca", KCAT / KM, 2)
val.add("s122-ca-ratio", sig(kd25 / kcm, 1))                       # flag N2: about 50 below
assert 40 < kd25 / kcm < 60

# ---------------------------------------------------------------------------------------
# Diffusion times in cells: GFP in water and cytoplasm; O2 (In practice)
# ---------------------------------------------------------------------------------------
val.add("s122-o2-gfp", sig(D_O2 / float(sig(D_GFP, 2)), 2))
t_gfp_w = (10e-6) ** 2 / (2 * D_GFP)
val.add("s122-gfp-tw", sig(t_gfp_w, 2))                            # s
D_cyt = float(sig(D_GFP / CYTO, 2))                                # printed: 2.7e-11
val.add("s122-gfp-Dcyt", sig(D_cyt * 1e11, 2))                     # 10^-11 m2 s-1
val.add("s122-gfp-Dcyt-um", sig(D_cyt * 1e12, 2))                  # um2 s-1
t_gfp_c = (10e-6) ** 2 / (2 * D_cyt)
val.add("s122-gfp-tc", sig(t_gfp_c, 2))
val.add("s122-ip-100um-s", sig((100e-6) ** 2 / (2 * D_O2), 2))
val.add("s122-ip-1mm-min", sig((1e-3) ** 2 / (2 * D_O2) / 60, 2))

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 (math skill) water molecule at 25 degC: rms in 1 ms and 1 min; time to wander 1 mm
P1_T1_MS, P1_T2_MIN, P1_X_MM = 1, 1, 1                             # chosen: 1 ms, 1 min, 1 mm
val.add("s122-p1-t1", str(P1_T1_MS))
val.add("s122-p1-t1-e", str(round(math.log10(P1_T1_MS * 1e-3))))  # 1 ms = 10^-3 s
val.add("s122-p1-t2", str(P1_T2_MIN))                              # 1 min
val.add("s122-p1-t2-s", str(P1_T2_MIN * 60))                       # in seconds
val.add("s122-p1-2D", sig(2 * DW25 * 1e9, 4))                      # 10^-9 m2 s-1
val.add("s122-p1-r1", sig(math.sqrt(2 * DW25 * P1_T1_MS * 1e-3) * 1e6, 3))    # um
val.add("s122-p1-r2", sig(math.sqrt(2 * DW25 * P1_T2_MIN * 60) * 1e6, 3))     # um
val.add("s122-p1-x", str(P1_X_MM))                                 # mm
val.add("s122-p1-x-e", str(round(math.log10(P1_X_MM * 1e-3))))     # 1 mm = 10^-3 m
t_p1 = (P1_X_MM * 1e-3) ** 2 / (2 * DW25)
val.add("s122-p1-t", sig(t_p1, 3))
val.add("s122-p1-tmin", sig(t_p1 / 60, 2))

# P2 O2 in water: time to cross 0.20 mm; distance in an illustrative heartbeat of 0.80 s
val.add("s122-p2-x", "0.20")
val.add("s122-p2-x-e", "-3")                                       # the mm prefix, 10^-3 m
t_p2 = (0.20e-3) ** 2 / (2 * D_O2)
val.add("s122-p2-t", sig(t_p2, 2))
val.add("s122-p2-tb", "0.80")
val.add("s122-p2-r", sig(math.sqrt(2 * D_O2 * 0.80) * 1e6, 2))      # um
add_sci("s122-p2-2Dt", 2 * D_O2 * 0.80, 2)                         # m2
assert sig(math.sqrt(float(sig(2 * D_O2 * 0.80 * 1e9, 2)) * 1e-9) * 1e6, 2) == sig(math.sqrt(2 * D_O2 * 0.80) * 1e6, 2)
val.add("s122-p2-2D", sig(2 * D_O2 * 1e9, 2))

# P3 Stokes-Einstein radius of GFP at an assumed 298.15 K and at an assumed 295 K (flag N6)
ETA295 = [e for T_, e in ISO if T_ == 295.0][0]
val.add("s122-p3-Ta", "298.15")
val.add("s122-p3-Tb", "295")
val.add("s122-p3-etab", sig(ETA295 * 1e3, 3))
# the solution works with the viscosities the item prints (0.890 and 0.958 mPa s), flag N2
eta_a_p = float(sig(ETA25 * 1e4, 3)) * 1e-4
eta_b_p = float(sig(ETA295 * 1e4, 3)) * 1e-4
val.add("s122-p3-etaa-4", sig(ETA25 * 1e4, 3))
val.add("s122-p3-etab-4", sig(ETA295 * 1e4, 3))
r_a = KB * T25 / (6 * math.pi * ETA25 * D_GFP)
r_b = KB * 295.0 / (6 * math.pi * ETA295 * D_GFP)
kTa = add_sci("s122-p3-kTa", KB * T25, 4)
kTb = add_sci("s122-p3-kTb", KB * 295.0, 4)
dena = add_sci("s122-p3-dena", 6 * math.pi * eta_a_p * D_GFP, 3)
denb = add_sci("s122-p3-denb", 6 * math.pi * eta_b_p * D_GFP, 3)
val.add("s122-p3-ra", sig(kTa / dena * 1e9, 2))                    # from the printed steps
val.add("s122-p3-rb", sig(kTb / denb * 1e9, 2))
assert sig(kTa / dena * 1e9, 2) == sig(r_a * 1e9, 2) and sig(kTb / denb * 1e9, 2) == sig(r_b * 1e9, 2)
val.add("s122-p3-eta-pct", sig(100 * (ETA295 / ETA25 - 1), 2))
val.add("s122-p3-T-pct", sig(100 * (1 - 295.0 / T25), 1))
val.add("s122-p3-r-pct", sig(100 * (1 - r_b / r_a), 1))
val.add("s122-p3-r37", sig(KB * T37 / (6 * math.pi * ETA37 * D_GFP) * 1e9, 2))

# P4 k_d at 37.0 degC against 25 degC; which factor matters more
val.add("s122-p4-Tratio", sig(T37 / T25, 4))
eratio_p = float(sig(ETA25 * 1e3, 3)) / float(sig(ETA37 * 1e3, 3))   # from the printed 0.890, 0.691
val.add("s122-p4-etaratio", sig(eratio_p, 4))
val.add("s122-p4-kdratio", sig(float(sig(T37 / T25, 4)) * float(sig(eratio_p, 4)), 3))
assert sig(float(sig(T37 / T25, 4)) * float(sig(eratio_p, 4)), 3) == sig(kd37 / kd25, 3)
assert abs((T37 / T25) * (ETA25 / ETA37) - (8 * R * T37 / ETA37) / (8 * R * T25 / ETA25)) < 1e-12

# P7 acid-catalyzed sucrose hydrolysis at 30 degC (303.15 K) against 8RT/3eta: fraction of encounters
k_suc = add_sci("s122-p7-k", K_SUC, 2)                             # 4.0e-4 L mol-1 s-1 (source: 4.0)
RT30p = float(sig(R * T30, 4))
val.add("s122-p7-RT", sig(R * T30, 4))                             # J mol-1
eta30p = float(sig(eta30 * 1e3, 3)) * 1e-3                         # the printed 0.798 mPa s
val.add("s122-p7-eta-4", sig(eta30p * 1e4, 3))
kd30_m3 = add_sci("s122-p7-kd-m3", 8 * RT30p / (3 * eta30p), 3)    # m3 mol-1 s-1
kd30 = add_sci("s122-p7-kd", kd30_m3 * 1e3, 3)                     # L mol-1 s-1
frac = add_sci("s122-p7-f", k_suc / kd30, 2)
add_sci("s122-p7-n", 1 / frac, 2)
assert frac < 1e-12
# P5 (math skill) distance where c is one tenth of the center value after 1.0 s (O2)
val.add("s122-p5-t", "1.0")
val.add("s122-p5-ln10", sig(math.log(10), 4))
x_p5 = math.sqrt(4 * D_O2 * 1.0 * math.log(10))
add_sci("s122-p5-x2", 4 * D_O2 * math.log(10), 3)
val.add("s122-p5-x-mm", sig(x_p5 * 1e3, 2))
val.add("s122-p5-ratio", sig(x_p5 / math.sqrt(2 * D_O2), 3))      # in units of x_rms

# P6 ln(eta) of water against 1/T: two-point slopes at 290/310 K and 340/360 K (cite 10.4)
def eta_at(T_):
    return [e for TT, e in ISO if TT == T_][0]


for tag, (Ta_, Tb_) in (("a", (290.0, 310.0)), ("b", (340.0, 360.0))):
    ea_, eb_ = eta_at(Ta_), eta_at(Tb_)
    val.add(f"s122-p6-T1{tag}", f"{Ta_:.0f}")
    val.add(f"s122-p6-T2{tag}", f"{Tb_:.0f}")
    val.add(f"s122-p6-e1{tag}", sig(ea_ * 1e3, 4))
    val.add(f"s122-p6-e2{tag}", sig(eb_ * 1e3, 4))
    lnr = math.log(float(sig(ea_ * 1e3, 4)) / float(sig(eb_ * 1e3, 4)))
    dinv = 1 / Ta_ - 1 / Tb_
    val.add(f"s122-p6-ln{tag}", sig(lnr, 4))
    add_sci(f"s122-p6-dinv{tag}", dinv, 4)
    slope = lnr / dinv
    val.add(f"s122-p6-s{tag}", sig(slope, 4))                      # K
    val.add(f"s122-p6-E{tag}", sig(slope * R / 1e3, 3))            # kJ mol-1
val.add("s122-R", f"{R:.3f}")
val.add("s122-p6-p", "1")                                          # isobar pressure, bar
val.add("s122-c2-t", "1")                                          # s

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C2 three dimensions: rms distance of a water molecule in 1 s; O2 to 10 um in 1D and 3D
val.add("s122-c2-r3", sig(math.sqrt(6 * DW25 * 1.0) * 1e6, 3))     # um
add_sci("s122-c2-6Dt", 6 * DW25 * 1.0, 4)                          # m2, intermediate
assert sig(math.sqrt(float(sig(6 * DW25, 4))) * 1e6, 3) == sig(math.sqrt(6 * DW25) * 1e6, 3)
val.add("s122-c2-sqrt3", sig(math.sqrt(3), 3))
val.add("s122-c2-t3-ms", sig((10e-6) ** 2 / (6 * D_O2) * 1e3, 2))
# C3 unequal radii: r_B = 10 r_A
RB_RA = 10
fac = (1 + RB_RA) ** 2 / (4 * RB_RA)
val.add("s122-c3-ratio", str(RB_RA))
val.add("s122-c3-num", str((1 + RB_RA) ** 2))
val.add("s122-c3-den", str(4 * RB_RA))
val.add("s122-c3-fac", f"{fac:.3f}")                               # 121/40 = 3.025 exactly
add_sci("s122-c3-k", fac * kd25, 3)
val.add("s122-c3-ca", sig(fac * kd25 / kcm, 2))

# ---------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    # math text in Arial: STIX glyphs lack a Unicode map and fail PDF/UA-2
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

# Figure 1 ------------------------------------------------------------------------------
COLORS = [GARNET, BLUE, DGOLD]
DASHES = ["-", (0, (5, 2)), (0, (6, 2, 1.5, 2))]
fig, ax = plt.subplots(figsize=(3.25, 2.3))
xu = x * 1e6
for i, tt in enumerate(TIMES):
    ax.plot(xu, profile(x, tt), color=COLORS[i], lw=1.4, ls=DASHES[i])
    w = math.sqrt(2 * D_O2 * tt)
    hw = math.sqrt(TIMES[0] / tt) * math.exp(-0.5)
    ax.plot([w * 1e6], [hw], "o", ms=3.2, color=COLORS[i], mec=COLORS[i])
    ax.plot([-w * 1e6], [hw], "o", ms=3.2, color=COLORS[i], mec=COLORS[i])
# direct labels, placed clear of the curves
ax.text(12, 0.93, f"{TLAB[0]} s", color=GARNET, ha="left", va="center")
ax.text(30, 0.36, f"{TLAB[1]} s", color=BLUE, ha="left", va="center")
ax.text(100, 0.115, f"{TLAB[2]} s", color=DGOLD, ha="left", va="center")
ax.set_xlim(-XMAX * 1e6, XMAX * 1e6)
ax.set_ylim(0, 1.05)
ax.set_xlabel(r"Distance from the starting layer, $x$/µm")
ax.set_ylabel("Concentration relative to\nthe peak at 0.01 s")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch12_02_gauss." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch12_02_gauss.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["x/µm", "relative concentration at 0.01 s", "at 0.1 s", "at 1 s"])
    for xx in np.arange(-200, 201, 10):
        wtr.writerow([f"{xx:.0f}"] + [f"{profile(xx * 1e-6, tt):.4f}" for tt in TIMES])

w1, w2, w3 = (sig(math.sqrt(2 * D_O2 * tt) * 1e6, 2) for tt in TIMES)
val.add("s122-fig1-alt", (
    f"Graph of three bell-shaped profiles of oxygen in water: from {TLAB[0]} to {TLAB[2]} s the "
    f"bell widens about threefold per tenfold time while its peak falls."))
assert len(dict(val.items)["s122-fig1-alt"]) <= 150
val.add("s122-fig1-long", (
    f"The horizontal axis shows the distance from the starting layer from −{XMAX * 1e6:.0f} to "
    f"{XMAX * 1e6:.0f} micrometers and the vertical axis the concentration relative to the peak "
    f"at {TLAB[0]} s, from 0 to 1.05. All three curves are symmetric bells centered at zero, computed for a "
    f"diffusion coefficient of {sig(D_O2 * 1e9, 2)} × 10⁻⁹ square meters per second. The solid "
    f"curve at 0.01 s is a narrow spike of height 1 with dots at ±{w1} micrometers, its "
    f"root-mean-square width. The dashed curve at 0.1 s has height "
    f"{sig(math.sqrt(0.1), 2)} and dots at ±{w2} micrometers. The dash-dot curve at 1 s has "
    f"height {sig(math.sqrt(0.01), 2)} and dots at ±{w3} micrometers; at ±200 micrometers it "
    f"is still about {sig(100 * math.exp(-200e-6 ** 2 / (4 * D_O2)), 1)} percent of its own "
    f"peak."))

# Figure 2 ------------------------------------------------------------------------------
XS = np.logspace(-8, 0, 200)                                       # m
SERIES = [("glutamate in the synaptic cleft", D_GLU_CLEFT, GARNET, "-"),
          ("oxygen in water", D_O2, BLUE, (0, (5, 2))),
          ("GFP in cytoplasm", D_cyt, DGOLD, (0, (6, 2, 1.5, 2)))]
GUIDES = [(1e-6, "1 µs"), (1.0, "1 s"), (3600.0, "1 h"), (YEAR, "1 year")]
fig, ax = plt.subplots(figsize=(3.25, 2.9))
fig.subplots_adjust(left=0.17, right=0.70, bottom=0.14, top=0.97)
for tg, lab in GUIDES:
    ax.axhline(tg, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
    # guide labels where the lines are far away: long times at the left, short at the right
    if tg > 100:
        ax.text(2.5e-8, tg * 1.6, lab, color=SLATE, ha="left", va="bottom", fontsize=7)
    else:
        ax.text(0.7, tg * 1.6, lab, color=SLATE, ha="right", va="bottom", fontsize=7)
for name, D_, col, ls in SERIES:
    ax.plot(XS, XS ** 2 / (2 * D_), color=col, lw=1.4, ls=ls)
# direct labels at the right ends of the lines, outside the axes
for (name, D_, col, ls), lab in zip(SERIES, ["glutamate, cleft", None, "GFP, cytoplasm"]):
    if lab:
        ax.text(1.25, 1.0 / (2 * D_), lab, color=col, ha="left", va="center", fontsize=7,
                clip_on=False)
# oxygen is labeled inside the axes, below its line near the 1 cm marker
ax.text(2.5e-2, 1.5e2, "oxygen,\nwater", color=BLUE, ha="left", va="center", fontsize=7)
# markers: the cleft (20 nm) on glutamate, a cell (10 um) on oxygen and GFP, 1 cm on oxygen
MARK = [(H_MID * 1e-9, D_GLU_CLEFT, GARNET, "o"), (10e-6, D_O2, BLUE, "s"),
        (10e-6, D_cyt, DGOLD, "^"), (1e-2, D_O2, BLUE, "s")]
for xm, D_, col, mk in MARK:
    ax.plot([xm], [xm ** 2 / (2 * D_)], mk, ms=4, color=col, mec=col)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(1e-8, 1.0)
ax.set_ylim(1e-8, 1e11)
ax.set_xticks([1e-8, 1e-6, 1e-4, 1e-2, 1.0])
ax.set_xticklabels(["10 nm", "1 µm", "100 µm", "1 cm", "1 m"])
ax.set_yticks([1e-6, 1e-3, 1e0, 1e3, 1e6, 1e9])   # none at the lower-left corner (flag B2)
ax.minorticks_off()
ax.set_xlabel(r"Distance, $x$")
ax.set_ylabel(r"Diffusion time, $t$/s")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch12_02_times." + ext))
plt.close(fig)
def readable_length(x_):
    """A distance in the unit the figure's ticks use (10 nm, 1 µm, 1 cm, ...), flag B3."""
    for f_, u_ in ((1.0, "m"), (1e-2, "cm"), (1e-3, "mm"), (1e-6, "µm"), (1e-9, "nm")):
        if x_ >= f_ * 0.999:
            return f"{x_ / f_:.3g} {u_}"                           # chosen distances, exact


def readable_time(t_):
    """A time in µs, ms, s, min, h, days, or years, two significant figures (flag B3)."""
    DAY = 24 * 3600.0
    for lim, f_, u_ in ((1e-3, 1e-6, "µs"), (1.0, 1e-3, "ms"), (120.0, 1.0, "s"),
                        (7200.0, 60.0, "min"), (2 * DAY, 3600.0, "h"), (YEAR, DAY, "days"),
                        (math.inf, YEAR, "years")):
        if t_ < lim:
            return f"{sig(t_ / f_, 2)} {u_}"


with open(os.path.join(FIG, "ch12_02_times.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["Distance", "Time, glutamate in the synaptic cleft", "Time, oxygen in water",
                  "Time, GFP in cytoplasm"])
    for xx in [1e-8, 2e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1.0]:
        wtr.writerow([readable_length(xx)] + [readable_time(xx ** 2 / (2 * D_))
                                              for _, D_, _, _ in SERIES])

val.add("s122-fig2-alt", (
    "Log–log graph of diffusion time against distance: lines of slope 2 show a synapse crossed "
    "in under a microsecond and a centimeter of water in hours."))
val.add("s122-fig2-long", (
    f"The horizontal axis shows distance from 10 nanometers to 1 meter and the vertical axis "
    f"the diffusion time from 10⁻⁸ to 10¹¹ seconds, both on logarithmic scales. Dotted "
    f"horizontal lines mark 1 microsecond, 1 second, 1 hour, and 1 year. Three straight lines of "
    f"slope 2 give t = x²/2D. The solid line for glutamate in the synaptic cleft "
    f"(D = {sig(D_GLU_CLEFT * 1e10, 2)} × 10⁻¹⁰ square meters per second) carries a circle at "
    f"the cleft height of {H_MID:.0f} nanometers, at {sig(t_ex * 1e6, 2)} microseconds. The "
    f"dashed line for oxygen in water (D = {sig(D_O2 * 1e9, 2)} × 10⁻⁹) carries squares at "
    f"10 micrometers, {sig(t10 * 1e3, 2)} milliseconds, and at 1 centimeter, "
    f"{sig(t_1cm / 3600, 2)} hours. The dash-dot line for GFP in cytoplasm "
    f"(D = {sig(D_cyt * 1e11, 2)} × 10⁻¹¹) lies highest and carries a triangle at 10 "
    f"micrometers, {sig(t_gfp_c, 2)} seconds. At 1 meter oxygen needs "
    f"{sig(t1m / YEAR, 2)} years."))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("O2: lead rms %.1f um; 10 um %.1f ms; 1 cm %.2f h; 1 m %.2f yr" %
      (lead_rms * 1e6, t10 * 1e3, t_1cm / 3600, t1m / YEAR))
print("water: rms 1 s %.2f um; vmean %.1f m/s; r_SE %.4f nm (slip %.4f); r_vol %.4f nm" %
      (w_rms * 1e6, v_mean_w, r_w * 1e9, r_w_slip * 1e9, r_vol * 1e9))
print("D ratio 30/25: predicted %.4f measured %.4f; eta(303.15) %.2f uPa s" % (pred, meas, eta30 * 1e6))
print("kd25 %.4g kd37 %.4g; HOH/kd %.2f; kd/CA %.2f" % (kd25, kd37, K_HOH / kd25, kd25 / kcm))
print("glutamate: %.3f us (lo %.3f hi %.3f free %.3f)" % (t_ex * 1e6, (H_LO * 1e-9) ** 2 / (2 * D_GLU_CLEFT) * 1e6,
                                                        (H_HI * 1e-9) ** 2 / (2 * D_GLU_CLEFT) * 1e6, x2 / (2 * D_GLU_FREE) * 1e6))
print("GFP: water %.3f s, cyto %.3f s; r298 %.3f r295 %.3f nm" % (t_gfp_w, t_gfp_c, r_a * 1e9, r_b * 1e9))
