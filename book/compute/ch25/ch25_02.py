"""Section 25.2 The molecular partition function: every number, both figures, Table 1.

Writes compute/out/ch25_02.tex (values for the text, boxes, table, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch25_02_{two,ladder}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, c, k_B, e (for eV);
  species Cl, I energy_levels_asd (NIST ASD 5.12: ground doublet 2P3/2, 2P1/2, lowest 4s/6s level);
  species O2 electronic_states_huber_herzberg (T_e of X, a);
  species N2, CO, HCl, HF, F2, Cl2, I2, O2 diatomic_constants_X_huber_herzberg (omega_e, the
  harmonic wavenumber: the chapter's convention Theta_V = h c omega_e / k_B);
  species CO2 vibrational_frequencies_cccbdb (fundamentals, as Section 22.5 printed them);
  materials flat_flame_ch4_air cars_temperatures_dlr (T_CARS of flame 22, 2100 K, measured; the
  range of the four stoichiometric flames and T_ad for Challenge 1).

Registry-check findings (work/ch25/flags_registry.json, final 2026-11-15): N1-N10 concern history
entries, 25.4, 26.x and 27.x data; none touches a value used here. The registry notes say the
flame temperature is measured on a cooled burner (2100 K, below the adiabatic 2226 K): the text
calls it "a measured flame temperature". HF, N2, O2 and I2 carry the WebBook "Z" flag on omega_e
(15.3's registry note); their wavenumbers are used to four figures (Theta_V), well inside the
digits printed.

Values that earlier chapters print are recomputed here and checked against
ROOT/book/compute/out (15.3: k_B T at 298 K, h nu/k_B T of N2, O2 and I2; 23.1: the a state of O2
in eV; 22.5: the CO2 fundamentals and the number of modes).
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
from matplotlib import transforms

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

H = const("h")
C = const("c")                      # m s-1
KB = const("k_B")
E_CH = const("e")
C2 = H * C * 100.0 / KB              # hc/k_B in K cm (second radiation constant)
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
BOOK_OUT = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "book", "compute", "out")
if os.path.basename(os.path.normpath(ROOT)) == "book":  # run inside book/ itself (merge, 2026-11-15)
    BOOK_OUT = os.path.join(ROOT, "compute", "out")
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch25_02")


def book_val(name, key):
    """A value that an earlier chapter prints, read from ROOT/book/compute/out/<name>.tex."""
    tag = "\\opchemsetval{%s}{" % key
    with open(os.path.join(BOOK_OUT, name + ".tex"), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith(tag):
                return line[len(tag):].rstrip().rstrip("}")
    raise KeyError(key)


def P(key, x, n=4):
    """Add sig(x, n) under key; return x unrounded (version 2, D24: round once, at display)."""
    val.add(key, sig(x, n))
    return x


def sci(x, n=3):
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def S(key, x, n=3):
    """Add mantissa (key-m) and exponent (key-e); return x unrounded (version 2, D24)."""
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return x


def comma(x):
    """An integer with thousands commas, for prose (never inside siunitx)."""
    return f"{int(x):,}"


def pct(x, n=3):
    return sig(100 * x, n)


# ---------------------------------------------------------------------------------------
# Temperatures and constants as printed
# ---------------------------------------------------------------------------------------
T_ROOM = 298.0                       # K, 25 degC, as Table 15.3 (formatting.md section 7)
val.add("s252-Troom", "298")
FLAMES = DATA["materials"]["flat_flame_ch4_air"]["cars_temperatures_dlr"]["value"]
T_FLAME = float([f for f in FLAMES if f["flame"] == 22][0]["T_CARS"])   # 2100 K, measured
assert T_FLAME == 2100.0
val.add("s252-Tflame", f"{T_FLAME:.0f}")
val.add("s252-flame-lo", f"{min(f['T_CARS'] for f in FLAMES):.0f}")   # 1790
val.add("s252-flame-hi", f"{max(f['T_CARS'] for f in FLAMES):.0f}")   # 2100
val.add("s252-flame-ad", f"{FLAMES[0]['T_ad']:.0f}")                   # 2226

# hc/k_B to six figures: Theta_V is wanted to four, and four-figure constants would move the
# fourth figure (said in the text where it is printed).
P("s252-c2", C2, 6)                  # 1.43878 K cm
C2P = float(sig(C2, 6))              # theta() multiplies by the printed constant (numbers flag N1)
# version 2 (D24): h and c to five figures, so that the five-figure gaps of Example 25.2 and
# P25.8 follow from the printed factors
h_p = P("s252-h-m", H * 1e34, 5)     # 6.6261 (x 10^-34 J s)
c_p = P("s252-c-m", C * 100 / 1e10, 5)   # 2.9979 (x 10^10 cm s-1)
kT_room = S("s252-kT", KB * T_ROOM, 4)    # 4.114e-21 J
assert (val.items[-2][1], val.items[-1][1]) == (book_val("ch15_03", "s153-kT-m"),
                                                book_val("ch15_03", "s153-kT-e"))
kT_flame = S("s252-kTf", KB * T_FLAME, 5)  # 2.8994e-20 J (a guard digit, version 2, D24)
kT_room_ev = P("s252-kT-ev", KB * T_ROOM / E_CH, 4)   # 0.02568 eV
P("s252-kT-ev2", KB * T_ROOM / E_CH, 2)                # 0.026 eV ("hundredths")
P("s252-kT-mev", 1000 * KB * T_ROOM / E_CH, 3)          # 25.7 meV


def theta(wn):
    """Theta = (hc/k_B) * wavenumber with the printed six-figure constant; check that it rounds
    to four figures exactly as the full-precision value does."""
    th = C2P * wn
    assert sig(th, 4) == sig(C2 * wn, 4), (wn, th, C2 * wn)
    return th


# ---------------------------------------------------------------------------------------
# Entry and Quick example: N2 and I2 at room temperature
# ---------------------------------------------------------------------------------------
def diatomic(formula):
    return species(formula, "diatomic_constants_X_huber_herzberg")


WN = {f: diatomic(f)["omega_e"] for f in ("N2", "CO", "HCl", "HF", "F2", "Cl2", "I2", "O2")}
val.add("s252-wn-n2", "2358.57")
val.add("s252-wn-i2", "214.502")
val.add("s252-wn-cl2", "559.72")
val.add("s252-wn-o2", "1580.193")
assert (WN["N2"], WN["I2"], WN["Cl2"], WN["O2"]) == (2358.57, 214.502, 559.72, 1580.193)

QE = {}
for key, f in (("n2", "N2"), ("i2", "I2")):
    th = P(f"s252-qe-{key}-th", theta(WN[f]), 4)        # 3393, 308.6 K
    # version 2 (D24): x carried unrounded; iodine's printed with a guard digit (1.0356), so that
    # its printed e^-x (0.3550, from the unrounded x) follows from it
    x = P(f"s252-qe-{key}-x", th / T_ROOM, 4 if key == "n2" else 5)   # 11.39, 1.0356
    assert sig(th / T_ROOM, 3) == book_val("ch15_03", f"s153-tab-{key}-r"), key
    QE[key] = (th, x)
# N2: e^-x is tiny, print it in scientific notation; q_V = 1/(1 - e^-x)
y_n2 = S("s252-qe-n2-y", math.exp(-QE["n2"][1]), 3)       # 1.13e-5
q_n2 = 1 / (1 - y_n2)
val.add("s252-qe-n2-q", f"{q_n2:.5f}")                    # 1.00001
assert f"{q_n2:.5f}" == "1.00001"
val.add("s252-n2-one-in", comma(float(sig(1 / y_n2, 2))))  # 88,000
val.add("s252-n2-v0-pct", f"{100 * (1 - y_n2):.4f}")      # 99.9989 percent in v = 0
y_i2 = P("s252-qe-i2-y", math.exp(-QE["i2"][1]), 4)       # 0.3549
q_i2 = P("s252-qe-i2-q", 1 / (1 - y_i2), 4)               # 1.550
P("s252-qe-i2-q5", 1 / (1 - y_i2), 5)                     # 1.5504, guard digit for P25.13
val.add("s252-qe-i2-q2", sig(q_i2, 2))                    # 1.6 (about one and a half)
v0_i2 = P("s252-i2-v0", 1 - y_i2, 3)                       # 0.645
val.add("s252-i2-v0-pct", pct(1 - y_i2, 3))               # 64.5
val.add("s252-i2-up-pct", pct(y_i2, 3))                   # 35.5 (adds to 100 with 64.5)
assert float(pct(1 - y_i2, 3)) + float(pct(y_i2, 3)) == 100.0
# the "effectively" reading: the lowest state holds 1/q, from the printed q = 1.550
assert pct(1 / q_i2, 3) == pct(1 - y_i2, 3)

# ---------------------------------------------------------------------------------------
# Math note: e^-x for large and small x
# ---------------------------------------------------------------------------------------
val.add("s252-mn-xa", "10")
S("s252-mn-ea", math.exp(-10.0), 2)                        # 4.5e-5
val.add("s252-mn-xb", "0.01")
val.add("s252-mn-eb", f"{math.exp(-0.01):.5f}")            # 0.99005
val.add("s252-mn-lb", f"{1 - 0.01:.2f}")                   # 0.99

# ---------------------------------------------------------------------------------------
# Two levels: the chlorine atom (Worked example, Figure 1)
# ---------------------------------------------------------------------------------------
CL = species("Cl", "energy_levels_asd")
assert (CL[0]["J"], CL[1]["J"]) == ("3/2", "1/2")
g0 = int(2 * 1.5 + 1)
g1 = int(2 * 0.5 + 1)
val.add("s252-cl-g0", str(g0))
val.add("s252-cl-g1", str(g1))
val.add("s252-cl-gsum", str(g0 + g1))
WORD = {2: "two", 4: "four", 6: "six"}
val.add("s252-cl-g0-w", WORD[g0])
val.add("s252-cl-g1-w", WORD[g1])
val.add("s252-cl-gsum-w", WORD[g0 + g1])
WN_CL = CL[1]["level"]                                     # 882.3515 cm-1
val.add("s252-cl-wn", "882.3515")
assert WN_CL == 882.3515
val.add("s252-cl-wn5", sig(WN_CL, 5))                      # 882.35
TH_CL = P("s252-cl-th", theta(WN_CL), 5)                   # 1269.5 K
val.add("s252-cl-ceil", f"{g1}/{g0 + g1}")
val.add("s252-cl-ceil-pct", pct(g1 / (g0 + g1), 3))        # 33.3
val.add("s252-cl-ceil-frac", "one third")
assert g1 / (g0 + g1) == 1 / 3
WN_CL4S = CL[2]["level"]
val.add("s252-cl-4s-ev", sig(WN_CL4S * H * C * 100 / E_CH, 2))    # 8.9 eV

# Worked example, chain from printed values
hc_p = float(sig(H * 1e34, 5)) * 1e-34 * float(sig(C * 100 / 1e10, 5)) * 1e10   # J cm, printed h and c (flag N2)
# version 2 (D24): the gap from the full constants, printed with a guard digit (1.7527e-20 J) so
# that x = gap/kT reproduces from the printed numbers
de = S("s252-ex-de", H * C * 100 * WN_CL, 5)               # 1.7527e-20 J
assert sci(hc_p * float(sig(WN_CL, 5)), 5) == sci(de, 5)
EX = {}
for tag, kT in (("r", kT_room), ("f", kT_flame)):
    x = P(f"s252-ex-x{tag}", de / kT, 4)                   # 4.261, 0.6047
    y = P(f"s252-ex-y{tag}", math.exp(-x), 4)              # 0.01411, 0.5462
    # g1 y is printed exact in the printed digits of y (0.02824, 1.0926); q and the fraction come
    # from the unrounded y (version 2, D24) and agree with the printed products
    ydec = len(val.items[-1][1].split(".")[1])
    val.add(f"s252-ex-gy{tag}", f"{g1 * float(val.items[-1][1]):.{ydec}f}")
    gy = g1 * y
    q = P(f"s252-ex-q{tag}", g0 + gy, 4)                   # 4.028, 5.093
    assert sig(g0 + float(val.items[-2][1]), 4) == sig(q, 4)
    fr = gy / q
    val.add(f"s252-ex-f{tag}", pct(fr, 3))                 # 0.701, 21.5 (percent)
    EX[tag] = (x, y, q, fr)
    # the printed chain agrees with the full-precision calculation
    xe = WN_CL * C2 / (T_ROOM if tag == "r" else T_FLAME)
    qe = g0 + g1 * math.exp(-xe)
    assert abs(qe - q) / qe < 2e-4, (tag, q, qe)
    assert pct(g1 * math.exp(-xe) / qe, 2) == pct(fr, 2), (tag, fr)
val.add("s252-ex-ff-2", pct(EX["f"][3], 2))                # 21
val.add("s252-ex-share", pct(EX["f"][3] / (g1 / (g0 + g1)), 2))   # 64 percent of the ceiling

# Your turn: O2 in its a state in the same flame (electronic states only)
O2S = {s["state"][0]: s["T_e"] for s in species("O2", "electronic_states_huber_herzberg")}
gX, ga = 3, 2
val.add("s252-o2-gx", str(gX))
val.add("s252-o2-ga", str(ga))
val.add("s252-o2-gx-w", {3: "three"}[gX])
val.add("s252-o2-ga-w", {2: "two"}[ga])
th_a = C2 * O2S["a"]
ya = math.exp(-th_a / T_FLAME)
frac_a = ga * ya / (gX + ga * ya)
val.add("s252-yt-f", pct(frac_a, 3))                       # 0.293 percent
val.add("s252-yt-wn", "7918.1")
assert O2S["a"] == 7918.1

# ---------------------------------------------------------------------------------------
# Electronic states: O2 at room temperature
# ---------------------------------------------------------------------------------------
ea_ev = P("s252-o2-a-ev", O2S["a"] * H * C * 100 / E_CH, 3)    # 0.982 eV
assert sig(ea_ev, 3) == book_val("ch23_01", "s231-o2-a-ev")
# x to three figures, as the three-figure 0.982 eV allows (38.2); the factor follows from it
xa = float(P("s252-o2-xa", ea_ev / kT_room_ev, 3))           # 38.2
xa = float(sig(xa, 3))   # kept from version 1: the 2-figure factor of a negligible term follows the printed 38.2
assert sig(th_a / T_ROOM, 3) == sig(xa, 3)                   # same from the wavenumber (38.23)
fa = S("s252-o2-fa", math.exp(-xa), 2)                       # 2.6e-17, from the printed 38.2
S("s252-o2-term", ga * fa, 1)                                # about 5e-17 (second term of q_E)
assert sci(ga * math.exp(-th_a / T_ROOM), 1) == sci(ga * fa, 1)
val.add("s252-o2-ratio", sig(ea_ev / kT_room_ev, 2))         # 38 (times k_B T)

# ---------------------------------------------------------------------------------------
# Table 1: Theta_V and q_V at room temperature and in the flame
# ---------------------------------------------------------------------------------------
TAB = [("hf", "HF"), ("hcl", "HCl"), ("n2", "N2"), ("co", "CO"), ("f2", "F2"), ("cl2", "Cl2"),
       ("i2", "I2")]
TAB_ROWS = []
for key, f in TAB:
    # wavenumbers to two decimals, as Section 22.3 prints them; Theta_V from the printed value
    wn_p = val.add(f"s252-tab-{key}-wn", f"{WN[f]:.2f}")
    if key in ("hf", "hcl", "n2", "co", "cl2"):
        assert wn_p == book_val("ch22_03", f"s223-tab-{key}-we"), key
    wn = float(wn_p)
    th = float(sig(theta(wn), 4))
    assert sig(th, 4) == sig(C2 * WN[f], 4), key
    val.add(f"s252-tab-{key}-th", sig(th, 4))
    qr = 1 / (1 - math.exp(-th / T_ROOM))
    qf = 1 / (1 - math.exp(-th / T_FLAME))
    val.add(f"s252-tab-{key}-qr", f"{qr:.3f}")
    val.add(f"s252-tab-{key}-qf", f"{qf:.3f}")
    TAB_ROWS.append((f, wn, th, qr, qf))
# the table's I2 and N2 entries agree with the Quick example
assert sig(QE["i2"][0], 4) == dict(val.items)["s252-tab-i2-th"]
assert f"{1 / (1 - y_i2):.3f}" == dict(val.items)["s252-tab-i2-qr"]
val.add("s252-tab-i2-qf1", sig(TAB_ROWS[-1][4], 2))                   # 7.3
val.add("s252-tab-i2-hiT", sig(T_FLAME / TAB_ROWS[-1][2], 3))         # T/Theta = 6.80
val.add("s252-tab-cl2-pct", pct(1 - 1 / TAB_ROWS[5][3], 2))           # 6.7 percent above v = 0
# q_V = 1/x + 1/2 + ... at high T: "about half a unit above T/Theta_V" for I2 in the flame
assert abs(TAB_ROWS[-1][4] - T_FLAME / TAB_ROWS[-1][2] - 0.5) < 0.05
# anharmonic levels of N2 (Eq. 22.13 form): G(v) - G(0) = we v - wexe (v^2 + v)
_n2 = diatomic("N2")
_we, _wx = _n2["omega_e"], _n2["omega_e_x_e"]
q_anh = sum(math.exp(-C2 * (_we * v - _wx * (v * v + v)) / T_FLAME)
            for v in range(int(_we / (2 * _wx) - 0.5)))
val.add("s252-anh-n2", f"{q_anh:.3f}")                                  # 1.256
assert q_anh > TAB_ROWS[2][4] and TAB_ROWS[2][0] == "N2"

# Water: q_V from its three fundamentals as Section 22.5 printed them
_w = {m["description"]: m["fundamental"]
      for m in species("H2O", "vibrational_frequencies_cccbdb")}
assert [str(_w[k]) for k in ("OH symmetric stretch", "bend", "OH antisymmetric stretch")] == [
    book_val("ch22_05", "s225-h2o-1"), book_val("ch22_05", "s225-h2o-2"),
    book_val("ch22_05", "s225-h2o-3")]
assert book_val("ch22_05", "s225-n-h2o") == "3"
val.add("s252-h2o-n", "three")
val.add("s252-h2o-bend", str(_w["bend"]))
_fb = 1 / (1 - math.exp(-C2 * _w["bend"] / T_ROOM))
val.add("s252-h2o-fbend", f"{_fb:.4f}")                                 # 1.0005
_qw = 1.0
for _v in _w.values():
    _qw *= 1 / (1 - math.exp(-C2 * _v / T_ROOM))
val.add("s252-h2o-q", f"{_qw:.4f}")                                     # 1.0005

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


def ylabel_sub(fig, ax, main, sym, sub, pad=0.30):
    """A rotated y-axis label 'main, sym' with sym italic and an upright subscript, without
    mathtext subscripts (the subscript is a separate, smaller text placed below the baseline)."""
    # Positions are in axes fractions plus offsets in points, so they do not depend on the dpi.
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    pt = 72.0 / fig.dpi
    x_ax = ax.transAxes.inverted().transform((ax.get_tightbbox(r).x0, 0))[0] - 0.02
    probe = [ax.text(0, 0, s_, rotation=90, fontsize=fs_, style=st_)
             for s_, fs_, st_ in ((main + ", ", 8, "normal"), (sym, 8, "italic"),
                                  (sub, 6.2, "normal"))]
    fig.canvas.draw()
    lens = [t.get_window_extent(r).height * pt for t in probe]
    for t in probe:
        t.remove()
    y0 = -sum(lens) / 2
    out = []
    for (s_, fs_, st_, dx), L in zip(((main + ", ", 8, "normal", 0.0), (sym, 8, "italic", 0.0),
                                      (sub, 6.2, "normal", 8 * pad)), lens):
        tr = transforms.offset_copy(ax.transAxes, fig=fig, x=dx, y=y0, units="points")
        out.append(ax.text(x_ax, 0.5, s_, rotation=90, ha="right", va="bottom", fontsize=fs_,
                           style=st_, transform=tr))
        y0 += L
    return out


# Figure 1: the chlorine atom --------------------------------------------------------------
TMAX = 6000.0
TT = np.linspace(10.0, TMAX, 1200)
QQ = g0 + g1 * np.exp(-TH_CL / TT)
FF = g1 * np.exp(-TH_CL / TT) / QQ
val.add("s252-fig1-tmax", f"{TMAX:.0f}")
q_tmax = g0 + g1 * math.exp(-TH_CL / TMAX)
val.add("s252-fig1-qmax", sig(q_tmax, 3))                  # 5.62 at 6000 K
val.add("s252-fig1-fmax", pct(g1 * math.exp(-TH_CL / TMAX) / q_tmax, 3))   # 28.8 percent
# temperature at which q_E is halfway between 4 and 6: g1 e^-x = 1, e^-x = 1/2, x = ln 2
ln2_p = P("s252-ln2", math.log(2), 4)                      # 0.6931
T_half = TH_CL / ln2_p                                     # from the printed 1269.5 K and 0.6931
val.add("s252-fig1-thalf", sig(T_half, 3))                 # 1830 K
assert sig(T_half, 3) == sig(C2 * WN_CL / math.log(2), 3)
assert g1 * 0.5 == 1
val.add("s252-cl-mid", str(g0 + g1 // 2))                  # 5, halfway between 4 and 6
# the steepest rise (d q_E/dT largest at Theta/2) is named only in the long description
T_steep = sig(TH_CL / 2, 3)                                # 635 K
# "stays at 4 up to about ... K": where the second term reaches 0.005 (one figure)
T_FLAT = float(sig(TH_CL / -math.log(0.005 / g1), 1))     # 200 K

fig, (axa, axb) = plt.subplots(2, 1, figsize=(3.25, 4.2), sharex=True)
fig.subplots_adjust(hspace=0.12, left=0.2)
axa.plot(TT, QQ, color=GARNET, lw=1.4)
for lev in (g0, g0 + g1):
    axa.axhline(lev, color=SLATEB, lw=0.7, ls=(0, (4, 2)))
axa.text(TMAX * 0.98, g0 + g1 - 0.1, f"{g0 + g1}: all six states", ha="right", va="top", color=SLATE)
axa.text(TMAX * 0.98, g0 + 0.1, f"{g0}: ground-level states", ha="right", va="bottom",
         color=SLATE)
YA = (3.6, 6.6)
axa.set_ylim(*YA)
axa.set_yticks([4, 4.5, 5, 5.5, 6])
axa.set_yticklabels(["4", "4.5", "5", "5.5", "6"])
axa.text(0.02, 0.94, "(a)", transform=axa.transAxes, ha="left", va="top", fontweight="bold")
for T_mark, name in ((T_ROOM, "room"), (T_FLAME, "flame")):
    for ax_ in (axa, axb):
        ax_.axvline(T_mark, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
fr_room = g1 * math.exp(-TH_CL / T_ROOM) / (g0 + g1 * math.exp(-TH_CL / T_ROOM))
fr_flame = g1 * math.exp(-TH_CL / T_FLAME) / (g0 + g1 * math.exp(-TH_CL / T_FLAME))
axb.plot(TT, 100 * FF, color=GARNET, lw=1.4)
axb.axhline(100 * g1 / (g0 + g1), color=SLATEB, lw=0.7, ls=(0, (4, 2)))
axb.text(TMAX * 0.98, 100 / 3 - 1.0, "ceiling: 1/3", ha="right", va="top",
         color=SLATE)
axb.plot([T_ROOM, T_FLAME], [100 * fr_room, 100 * fr_flame], "o", ms=3.6, color=BLUE, mec=BLUE)
# two lines just above the axis, right of the room-temperature dot, below the rising curve and
# left of the 2100 K line
axb.text(T_ROOM + 420, 0.6, f"{T_ROOM:.0f} K:\n{pct(fr_room, 3)}%", ha="left", va="bottom",
         color=BLUE, linespacing=1.1)
axb.text(T_FLAME + 140, 100 * fr_flame - 1.0, f"{T_FLAME:.0f} K (flame): {pct(fr_flame, 3)}%",
         ha="left", va="top", color=BLUE)
YB = (0, 42)
axb.set_ylim(*YB)
axb.set_xlim(0, TMAX)
axb.set_xlabel("Temperature, $T$/K")
axb.set_ylabel("Atoms in the upper level/%")
axb.text(0.02, 0.94, "(b)", transform=axb.transAxes, ha="left", va="top", fontweight="bold")
ylabel_sub(fig, axa, "Partition function", "q", "E")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch25_02_two." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch25_02_two.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["T/K", "q_E", "upper level (%)"])
    for T_ in [50, 100, 200, 298, 400, 600, 800, 1000, 1500, 2000, 2100, 2500, 3000, 4000, 5000,
               6000]:
        q_ = g0 + g1 * math.exp(-TH_CL / T_)
        wtr.writerow([T_, f"{q_:.4f}", f"{100 * g1 * math.exp(-TH_CL / T_) / q_:.3f}"])

val.add("s252-fig1-alt", (
    "Two graphs for the chlorine atom: as it is heated, its partition function climbs from 4 "
    "toward 6 and its upper-level share toward one third."))
assert len(dict(val.items)["s252-fig1-alt"]) <= 150
val.add("s252-fig1-long", (
    f"Both panels share a horizontal axis of temperature from 0 to {TMAX:.0f} K, with dotted "
    f"vertical lines at {T_ROOM:.0f} K and {T_FLAME:.0f} K. Panel (a): the electronic partition "
    f"function of the chlorine atom, on a vertical axis from {YA[0]} to {YA[1]}, stays at {g0} up "
    f"to about {T_FLAT:.0f} K, rises most steeply near {T_steep} K, passes {g0 + g1 // 2} at "
    f"{sig(T_half, 3)} K, and reaches {sig(q_tmax, 3)} at "
    f"{TMAX:.0f} K; dashed horizontal lines mark the low-temperature limit {g0} and the "
    f"high-temperature limit {g0 + g1}. Panel (b): the percentage of atoms in the upper level, on "
    f"a vertical axis from {YB[0]} to {YB[1]}, is near zero at low temperature, {pct(fr_room, 3)} "
    f"percent at {T_ROOM:.0f} K, {pct(fr_flame, 3)} percent at {T_FLAME:.0f} K and "
    f"{pct(FF[-1], 3)} percent at {TMAX:.0f} K, and approaches a dashed line at one third "
    f"({dict(val.items)['s252-cl-ceil-pct']} percent) without reaching it."))

# Figure 2: vibrational populations of N2 and I2 at room temperature -------------------------
VMAX = 7
vs = np.arange(VMAX + 1)
POP = {}
for key in ("n2", "i2"):
    x = QE[key][0] / T_ROOM
    POP[key] = (1 - math.exp(-x)) * np.exp(-x * vs)
fig, (axa, axb) = plt.subplots(1, 2, figsize=(3.25, 2.5), sharey=True)
fig.subplots_adjust(wspace=0.10)
for ax_, key, name, col in ((axa, "n2", "nitrogen", GARNET), (axb, "i2", "iodine", BLUE)):
    ax_.bar(vs, POP[key], width=0.65, color=col, edgecolor=col)
    ax_.set_xticks(vs)
    ax_.set_xlim(-0.6, VMAX + 0.6)
    ax_.set_xlabel("Vibrational level, $v$")
    ax_.text(0.96, 0.97, name, transform=ax_.transAxes, ha="right", va="top", color=col,
             fontsize=9)
# headroom above 1.0 for the panel labels, but no tick beyond 1.0 (no fraction exceeds 1)
Y2 = (0, 1.15)
axa.set_ylim(*Y2)
axa.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
axa.set_yticklabels(["0", "0.2", "0.4", "0.6", "0.8", "1.0"])
axa.set_ylabel("Fraction of molecules")
axa.text(0.03, 0.97, "(a)", transform=axa.transAxes, ha="left", va="top", fontweight="bold")
axb.text(0.03, 0.97, "(b)", transform=axb.transAxes, ha="left", va="top", fontweight="bold")
axa.text(1.0, 0.12, "$v$ = 1: 0.000011", ha="center", va="bottom", color=SLATE, rotation=90)
assert sig(POP["n2"][1], 2) == "0.000011"
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch25_02_ladder." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch25_02_ladder.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["v", "fraction N2 (298 K)", "fraction I2 (298 K)"])
    for v_ in vs:
        wtr.writerow([int(v_), f"{POP['n2'][v_]:.3e}", f"{POP['i2'][v_]:.4f}"])
val.add("s252-fig2-v1", "1.1")       # N2 v = 1 fraction mantissa (x 10^-5), as labeled
val.add("s252-fig2-alt", (
    "Bar graphs at room temperature: nitrogen has all its molecules in v = 0, iodine spreads its "
    "molecules over several levels."))
assert len(dict(val.items)["s252-fig2-alt"]) <= 150
_i2 = ", ".join(f"{POP['i2'][v_]:.3f}" for v_ in range(4))
val.add("s252-fig2-long", (
    f"Two bar graphs side by side share a vertical axis, the fraction of molecules from "
    f"{Y2[0]} to {axa.get_yticks()[-1]:.1f}, "
    f"and each has a horizontal axis of the vibrational level v from 0 to {VMAX}, at {T_ROOM:.0f} K. "
    f"Panel (a), nitrogen: a single bar at v = 0 reaches {POP['n2'][0]:.5f}; the bar at v = 1, "
    f"labeled 0.000011, and all higher bars are too short to see. Panel (b), iodine: the bars "
    f"fall by the same factor, {math.exp(-QE['i2'][0] / T_ROOM):.3f}, from each level to the next, "
    f"with fractions {_i2} for v = 0 to 3, and are still visible at v = 5."))

# ---------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------
# P1 iodine atom in the flame, against chlorine
IL = species("I", "energy_levels_asd")
assert (IL[0]["J"], IL[1]["J"]) == ("3/2", "1/2") and IL[1]["level"] == 7602.9762
val.add("s252-p1-wn", "7602.9762")
val.add("s252-p1-wn5", sig(IL[1]["level"], 5))                      # 7603.0
val.add("s252-p1-gapratio", sig(IL[1]["level"] / WN_CL, 3))         # 8.62
# version 2 (D24): the gap from the full constants with a guard digit, so that x follows from it
de_i = S("s252-p1-de", H * C * 100 * IL[1]["level"], 5)            # 1.5103e-19 J
assert sci(hc_p * float(sig(IL[1]["level"], 5)), 5) == sci(de_i, 5)
x_i = P("s252-p1-x", de_i / kT_flame, 4)                             # 5.209
y_i = P("s252-p1-y", math.exp(-x_i), 4)                              # 0.005467
gy_i = float(val.add("s252-p1-gy", f"{g1 * y_i:.6f}"))              # 0.010934 (exact)
q_i = P("s252-p1-q", g0 + gy_i, 4)                                   # 4.011
f_i = gy_i / q_i
val.add("s252-p1-f", pct(f_i, 3))                                    # 0.273 percent
val.add("s252-p1-ratio", sig(float(pct(EX["f"][3], 3)) / float(pct(f_i, 3)), 2))   # 79
x_ir = de_i / kT_room
val.add("s252-p1-xr", sig(x_ir, 3))                                  # 36.7
S("s252-p1-yr", g1 * math.exp(-x_ir), 2)                             # 2.3e-16

# P2 Cl2 in a chlorination reactor (temperature chosen)
T_P2 = 700.0
val.add("s252-p2-T", "700")
th_cl2 = P("s252-p2-th", theta(WN["Cl2"]), 4)                        # 805.3 K
x2 = float(sig(P("s252-p2-x", th_cl2 / T_P2, 4), 4))               # 1.150 (kept from version 1: the
# answers, 21.6% and 1.463, are the same from the unrounded x)
y2 = P("s252-p2-y", math.exp(-x2), 4)                                # 0.3166
P("s252-p2-1my", 1 - y2, 4)                                          # 0.6834
f1 = P("s252-p2-f1", y2 * (1 - y2), 3)                               # 0.216
val.add("s252-p2-f1-pct", pct(y2 * (1 - y2), 3))                     # 21.6
P("s252-p2-q", 1 / (1 - y2), 4)                                      # 1.463

# P3 five-level ladder against the infinite ladder (I2)
y5 = y_i2 ** 5
P("s252-p3-y5", y5, 3)                                               # 0.00561
q5 = P("s252-p3-q5", (1 - y5) / (1 - y_i2), 4)                       # 1.541
val.add("s252-p3-diff", pct(y5, 2))                                  # 0.56 percent
val.add("s252-p3-pct", "1")
val.add("s252-p3-frac", "0.01")
x3 = P("s252-p3-x", math.log(100) / 5, 4)                            # 0.9210
y3 = P("s252-p3-y", math.exp(-x3), 4)                                # 0.3981
T3 = P("s252-p3-T", float(dict(val.items)["s252-qe-i2-th"]) / x3, 3)   # 335 K
val.add("s252-p3-ln", sig(math.log(100), 4))                         # 4.605

# P4 O2: Theta_V and the temperature at which 1 percent leaves v = 0
th_o2 = P("s252-p4-th", theta(WN["O2"]), 6)                          # 2273.55 K, the exact printed product (D24)
x4r = P("s252-p4-xr", th_o2 / T_ROOM, 4)                             # 7.631
assert sig(th_o2 / T_ROOM, 3) == book_val("ch15_03", "s153-tab-o2-r")
S("s252-p4-yr", math.exp(-x4r), 3)                                   # 4.85e-4
val.add("s252-p4-pct", "1")
ln100 = float(sig(math.log(100), 4))
T4 = P("s252-p4-T", th_o2 / ln100, 3)                                # 494 K
val.add("s252-p4-T-c", f"{T4 - 273.15:.0f}")                         # 221 degC
# (c) the flame of the Worked example, from the printed Theta_V
x4f = P("s252-p4-xf", th_o2 / T_FLAME, 5)                            # 1.0826 (guard digit, D24)
y4f = P("s252-p4-yf", math.exp(-x4f), 4)                             # 0.3386
P("s252-p4-qf", 1 / (1 - y4f), 4)                                    # 1.512
P("s252-p4-v0f", 1 - y4f, 4)                                         # 0.6614
val.add("s252-p4-v0f-pct", pct(1 - y4f, 3))                          # 66.1
assert 0.30 < y4f < 0.37                                             # "a third" have left v = 0

# P5 CO2: q_V as a product over the four modes (fundamentals as 22.5 printed them)
CO2 = {m["description"]: m["fundamental"] for m in species("CO2", "vibrational_frequencies_cccbdb")}
f_sym, f_asym, f_bend = CO2["CO2 s-stretch"], CO2["CO2 a-stretch"], CO2["bend"]
assert (str(f_sym), str(f_bend), str(f_asym)) == (
    book_val("ch22_05", "s225-co2-1"), book_val("ch22_05", "s225-co2-2"),
    book_val("ch22_05", "s225-co2-3"))
n_modes = 3 * 3 - 5
assert str(n_modes) == book_val("ch22_05", "s225-n-co2")
val.add("s252-p5-n", {4: "four"}[n_modes])
val.add("s252-p5-wsym", str(f_sym))
val.add("s252-p5-wbend", str(f_bend))
val.add("s252-p5-wasym", str(f_asym))
fac = {}
for tag, wn in (("sym", f_sym), ("bend", f_bend), ("asym", f_asym)):
    # version 2 (D24): the bend's Theta and x with a guard digit, so its factor follows from them
    nd = 5 if tag == "bend" else 4
    th = P(f"s252-p5-th{tag}", theta(wn), nd)
    x = P(f"s252-p5-x{tag}", th / T_ROOM, nd)
    y = S(f"s252-p5-y{tag}", math.exp(-x), 3)
    fac[tag] = P(f"s252-p5-f{tag}", 1 / (1 - y), 5)
qco2 = P("s252-p5-q", fac["sym"] * fac["bend"] ** 2 * fac["asym"], 4)   # 1.087
assert abs(qco2 - 1 / ((1 - math.exp(-C2 * f_sym / T_ROOM)) *
                       (1 - math.exp(-C2 * f_bend / T_ROOM)) ** 2 *
                       (1 - math.exp(-C2 * f_asym / T_ROOM)))) < 6e-4
P("s252-p5-fbend2", fac["bend"] ** 2, 5)
# the solution says harmonic wavenumbers change the result only in the third decimal place
_harm = {m["description"]: m["harmonic"] for m in species("CO2", "vibrational_frequencies_cccbdb")}
q_harm = 1.0
for _d, _k in (("CO2 s-stretch", 1), ("bend", 2), ("CO2 a-stretch", 1)):
    q_harm *= (1 / (1 - math.exp(-C2 * _harm[_d] / T_ROOM))) ** _k
assert abs(q_harm - qco2) < 0.005, q_harm
val.add("s252-p5-qharm", f"{q_harm:.3f}")                            # 1.084
val.add("s252-p5-bendshare", pct((fac["bend"] ** 2 - 1) / (qco2 - 1), 2))   # share of the excess

# P6 I2: the zero of energy at the bottom of the well
xh = P("s252-p6-xh", QE["i2"][1] / 2, 4)                             # 0.5180
fz = P("s252-p6-fz", math.exp(-xh), 4)                               # 0.5957
qz = P("s252-p6-qz", fz * q_i2, 3)                                   # 0.923
val.add("s252-p6-v0", sig(fz / qz, 3))                               # 0.645 (unchanged)
assert sig(fz / qz, 3) == sig(v0_i2, 3)

# C1 flame thermometry with the chlorine doublet (ratio chosen)
R_C1 = 0.270
val.add("s252-c1-R", "0.270")
yc = P("s252-c1-y", R_C1 * g0 / g1, 3)                               # 0.540
xc = P("s252-c1-x", -math.log(yc), 4)                                # 0.6162
Tc = P("s252-c1-T", TH_CL / xc, 3)                                   # 2060 K
val.add("s252-c1-T-sci-m", sig(Tc / 1000, 3))                        # 2.06 (x 10^3 K)
val.add("s252-c1-dR", "1")
val.add("s252-c1-dT", sig(1 / xc, 3))                                # 1.62 percent per percent
val.add("s252-c1-dT-K", sig(Tc * 0.01 / xc, 2))                      # 33 K
# version 2 (PC-390): the direct change, from x' = x - ln 1.01, against the first-order 1.62%
val.add("s252-c1-dT-dir", sig(100 * (xc / (xc - math.log(1.01)) - 1), 3))   # 1.64 percent
# (c) the room-temperature ratio for comparison
val.add("s252-c1-Rr", sig((g1 / g0) * math.exp(-TH_CL / T_ROOM), 2))  # 0.0071

# C2 a ladder that stops after n levels (model, n chosen)
N_C2 = 20
val.add("s252-c2-n", str(N_C2))
val.add("s252-c2-pct", "10")
val.add("s252-c2-ratio", "0.90")
val.add("s252-c2-rem", "0.10")
val.add("s252-c2-ln", sig(math.log(10), 4))                          # 2.303
xc2 = P("s252-c2-x", math.log(10) / N_C2, 4)                         # 0.1151
P("s252-c2-TT", 1 / xc2, 3)                                          # 8.69 (T/Theta)
P("s252-c2-qinf", 1 / (1 - math.exp(-xc2)), 3)                       # 9.20
P("s252-c2-qn", 0.9 / (1 - math.exp(-xc2)), 3)                       # 8.28
# at T = Theta_V: both nearly equal
y_1 = math.exp(-1.0)
P("s252-c2-q1inf", 1 / (1 - y_1), 4)                                 # 1.582
S("s252-c2-y1n", y_1 ** N_C2, 2)                                     # 2.1e-9

val.write()
print("ch25_02: %d values" % len(val.items))
