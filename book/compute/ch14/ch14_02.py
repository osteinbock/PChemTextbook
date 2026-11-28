"""Section 14.2 What the wavefunction tells us: every number, both figures.

Writes compute/out/ch14_02.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch14_02_{density,packet}.{pdf,svg,csv}.

Registry inputs (registry/data.json):
  constants h, m_e, e (CODATA 2022); materials.double_slit_electrons.parameters_bach2013
  (detection rate, build-up time, electron energy); history born-probability-1926,
  solvay-conference-1927, bohr-einstein-debate (years and dates parsed from the stored text).

Chosen, and said so in the text: the width sigma = 0.10 nm of the Worked example's Gaussian
wavefunction; the central wavelength 0.050 nm of the wave packet of Figure 2 (close to the
computed wavelength of the 600 eV electrons of the stored double-slit experiment).

Registry-check findings (work/ch13/flags_registry.json, 12 findings): only N2 concerns a key read
here (the double-slit entry). Only the electron energy is read from it now (chapter editor,
2026-11-15: the entry no longer prints 13.4's rate and build-up time). N8
(floats drop printed trailing zeros) does not arise: the values read here are integers or are
formatted explicitly.
Printed results follow from printed (rounded) inputs wherever a step prints its inputs.

Editor, 2026-11-14: the long description of Figure 2 names Figure 1 by its number. Chapter
editor, 2026-11-15 (flag C3): the number is counted from the order of the figure labels in the
chapter's sources (src/ch14.tex), so it is right without a prior print build; book_print.aux,
when present, is only a cross-check.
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
from registry import DATA, ROOT, Values, const, sig  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLD_TINT = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

val = Values("ch14_02")


def addv(key, x, n=2):
    """Add sig(x, n) and return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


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


WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def word(n):
    """A whole number from one to nine spelled out for prose (style guide 7); else digits."""
    n = int(round(n))
    return WORDS[n] if 0 <= n <= 9 else f"{n:,}"


def fig_number(label):
    """The printed number of a figure label (chapter editor, 2026-11-15, flag C3).

    Counted from the source: the chapter file src/ch14.tex gives the order of the sections, and
    figures are numbered per chapter in the order of their \\label{fig-...} lines, so the number
    cannot go stale after a merge or a reordering. When the last print build's book_print.aux
    holds the label, the two must agree (a mismatch only warns, because an aux can be stale).
    """
    with open(os.path.join(ROOT, "src", "ch14.tex"), encoding="utf-8") as fh:
        chap = fh.read()
    chap_no = "14"
    n = 0
    found = None
    for name in re.findall(r"^\\input\{src/(ch14_0\d)\}", chap, flags=re.M):
        with open(os.path.join(ROOT, "src", name + ".tex"), encoding="utf-8") as fh:
            body = "\n".join(l for l in fh.read().splitlines() if not l.lstrip().startswith("%"))
        for lab in re.findall(r"\\label\{(fig-[^}]+)\}", body):
            n += 1
            if lab == label and found is None:
                found = f"{chap_no}.{n}"
    if found is None:
        return None
    try:
        with open(os.path.join(ROOT, "book_print.aux"), encoding="utf-8", errors="replace") as fh:
            m = re.search(r"\\newlabel\{%s\}\{\{([0-9.]+)\}" % re.escape(label), fh.read())
        if m and m.group(1) != found:
            print("warning: %s is %s in book_print.aux but %s in the source order"
                  % (label, m.group(1), found))
    except OSError:
        pass
    return found


def strips(f, a, b, n):
    """Area under f between a and b from n strips (midpoint rule), as in Section 1.2."""
    w = (b - a) / n
    xs = a + w * (np.arange(n) + 0.5)
    return float(np.sum(f(xs)) * w)


# ---------------------------------------------------------------------------------------
# Registry inputs
# ---------------------------------------------------------------------------------------
H = const("h")
M_E = const("m_e")
E_CH = const("e")
DS = DATA["materials"]["double_slit_electrons"]["parameters_bach2013"]["value"]
HIST = DATA["history"]
BORN = HIST["born-probability-1926"]
SOLV = HIST["solvay-conference-1927"]
DEBATE = HIST["bohr-einstein-debate"]

# Entry: the single-electron double slit of Section 13.4, cited without its numbers (chapter
# editor, 2026-11-15, flag C4: the rate and build-up time are 13.4's and are not repeated here)

# Born: years from the stored statement
assert BORN["year"] == 1926
val.add("s142-born-year", str(BORN["year"]))
_nob = re.search(r"received the (\d{4}) Nobel Prize in Physics", BORN["statement"])
val.add("s142-born-nobel", _nob.group(1))                           # 1954
_mot = re.search(r"'(for his fundamental research[^']+)'", BORN["statement"]).group(1)
assert _mot == ("for his fundamental research in quantum mechanics, especially for his "
                "statistical interpretation of the wavefunction")
# Solvay: dates from the stored statement
_s = re.search(r"in Brussels from (October) (\d+) to (\d+), (\d{4})", SOLV["statement"])
assert _s and _s.group(4) == "1927" and SOLV["year"] == 1927
val.add("s142-sol-d1", _s.group(2))
val.add("s142-sol-d2", _s.group(3))
val.add("s142-sol-year", _s.group(4))
assert re.search(r"fifth Solvay physics conference", SOLV["statement"])
val.add("s142-sol-nth", "fifth")                                    # as stored, a word
_ph = re.search(r"not free to use until (\d{4})", SOLV["note"])
val.add("s142-sol-photo", _ph.group(1))                             # 2033
assert "1927 Solvay conference" in DEBATE["statement"]

# ---------------------------------------------------------------------------------------
# Math note 1 and Figure 1: the normalized Gaussian density, sigma = 0.10 nm (chosen)
# ---------------------------------------------------------------------------------------
SIG_TXT = "0.10"
SIG = float(SIG_TXT)                                                # nm
val.add("s142-sig", SIG_TXT)
val.add("s142-sig-pm", f"{SIG * 1e3:.0f}")                          # 100 pm


def dens(x, s=SIG):
    """|psi|^2 of the shared Gaussian, in nm^-1 (x and s in nm)."""
    return (2 * math.pi * s ** 2) ** -0.5 * np.exp(-x ** 2 / (2 * s ** 2))


# Math note 2: the area under exp(-x^2/2 sigma^2) is sigma (2 pi)^(1/2); checked by strips
area_exact = SIG * math.sqrt(2 * math.pi)
area_strips = strips(lambda x: np.exp(-x ** 2 / (2 * SIG ** 2)), -12 * SIG, 12 * SIG, 24000)
assert abs(area_strips / area_exact - 1) < 1e-9
val.add("s142-mn-area", sig(area_exact, 3))                         # 0.251 nm (not printed)
val.add("s142-sqrt2pi", sig(math.sqrt(2 * math.pi), 3))            # 2.51

# Worked example: N = (2 pi sigma^2)^(-1/4), from the printed 2 pi sigma^2
tps2 = 2 * math.pi * SIG ** 2
tps2_p = addv("s142-ex-2ps2", tps2, 3)                              # 0.0628 nm^2
N_p = addv("s142-ex-N", tps2_p ** -0.25, 2)                         # 2.0 nm^-1/2
assert sig(tps2 ** -0.25, 2) == sig(tps2_p ** -0.25, 2)
N2_p = addv("s142-ex-N2", N_p ** 2, 2)                              # 4.0 nm^-1, peak density
assert sig(N_p ** 2, 2) == sig(1 / (SIG * math.sqrt(2 * math.pi)), 2)
add_sci("s142-ex-Nm", N_p * (1e9) ** 0.5, 2)                        # in m^-1/2: 6.3e4
add_sci("s142-ex-N2m", N2_p * 1e9, 2)                               # in m^-1: 4.0e9

# a strip 1.0 pm wide at the center (text, after Math note 1)
STRIP_PM = "1.0"
val.add("s142-strip-pm", STRIP_PM)
val.add("s142-strip-nm", f"{float(STRIP_PM) * 1e-3:.4f}")           # 0.0010 nm
P_strip = addv("s142-strip-P", N2_p * float(STRIP_PM) * 1e-3, 2)    # 0.0040
# at x = 2 sigma the density has fallen to e^-2 of its peak (12.2's Math note)
addv("s142-dens-2s", N2_p * math.exp(-2.0), 2)                      # 0.54 nm^-1
val.add("s142-e2-pct", sig(100 * math.exp(-2.0), 2))               # 14 percent of the peak
# Challenge 2: within +-0.10 nm for a Gaussian half as wide (sigma = 0.050 nm): +-2 sigma
SIG_HALF_TXT = "0.050"
val.add("s142-c2-sig", SIG_HALF_TXT)
assert abs(SIG / float(SIG_HALF_TXT) - 2) < 1e-12
val.add("s142-c2-P", sig(math.erf(2 / math.sqrt(2)), 3))           # 0.954
assert abs(strips(lambda x: dens(x, float(SIG_HALF_TXT)), -SIG, SIG, 400)
           - math.erf(2 / math.sqrt(2))) < 1e-5
val.add("s142-c2-peak", sig(1 / (float(SIG_HALF_TXT) * math.sqrt(2 * math.pi)), 2))  # 8.0 nm^-1

# Probability within +-sigma: strips, as the text says; compare with the error function
NSTRIP = 200
val.add("s142-ex-nstrips", str(NSTRIP))
val.add("s142-ex-dw-pm", sig(2 * SIG / NSTRIP * 1e3, 2))           # 1.0 pm
P1s = strips(dens, -SIG, SIG, NSTRIP)
assert abs(P1s - math.erf(1 / math.sqrt(2))) < 1e-5
P1s_p = val.add("s142-ex-P1", sig(P1s, 3))                          # 0.683
val.add("s142-ex-P1-pct", sig(100 * P1s, 3))                        # 68.3
P2s = math.erf(2 / math.sqrt(2))     # printed from the exact area; the strip sum agrees to 1e-5
assert abs(strips(dens, -2 * SIG, 2 * SIG, 2 * NSTRIP) - P2s) < 1e-5
val.add("s142-ex-P2", sig(P2s, 3))                                  # 0.954
Pout2 = 1 - P2s
val.add("s142-ex-Pout2", sig(Pout2, 2))                             # 0.046
val.add("s142-ex-Pout2-pct", sig(100 * Pout2, 2))                   # 4.6
assert sig(1 - float(sig(P2s, 3)), 2) == sig(Pout2, 2)
# Your turn: between 0 and sigma, half of the +-sigma value by symmetry
# (printed to two figures from the printed 0.683, so that halving it and summing strips agree)
P0s = strips(dens, 0.0, SIG, NSTRIP // 2)
val.add("s142-ex-P0s", sig(float(P1s_p) / 2, 2))                    # 0.34
assert sig(P0s, 2) == sig(float(P1s_p) / 2, 2)
# the tails beyond +-3 sigma (practice item 1; also "never zero")
P3s = math.erf(3 / math.sqrt(2))
val.add("s142-p1-P3", sig(P3s, 4))                                  # 0.9973
assert abs(strips(dens, -3 * SIG, 3 * SIG, 3 * NSTRIP) - P3s) < 1e-5
val.add("s142-p1-P2", sig(P2s, 3))
val.add("s142-p1-out3", sig(1 - P3s, 2))                            # 0.0027
# 90 percent region: half-width z sigma with erf(z/sqrt2) = 0.90
P90 = 0.90
val.add("s142-p1-frac", "90")
lo, hi = 1.0, 2.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if math.erf(mid / math.sqrt(2)) < P90 else (lo, mid)
z90 = (lo + hi) / 2
z90_p = float(val.add("s142-p1-z90", sig(z90, 3)))                  # 1.64
x90_p = float(val.add("s142-p1-x90", sig(z90_p * SIG, 3)))           # 0.164 nm (sigma chosen exact)
val.add("s142-p1-w90", sig(2 * x90_p, 2))                           # 0.33 nm full width, from 0.164
assert sig(2 * x90_p, 2) == sig(2 * z90 * SIG, 2)
# check: strips between +-z90 sigma give 0.900
assert abs(strips(dens, -z90 * SIG, z90 * SIG, 400) - P90) < 1e-5

# Normalization check of the Worked example from the printed N^2 and the printed area
val.add("s142-ex-area", sig(area_exact, 3))                         # 0.251 nm
val.add("s142-ex-check", sig(N2_p * float(sig(area_exact, 3)), 2))  # 1.0
assert sig(N2_p * float(sig(area_exact, 3)), 2) == "1.0"

# Quick example: dots drawn at random from the density of Figure 1 (fixed seed, reproducible)
rng = np.random.default_rng(14002)
dots = rng.normal(0.0, SIG, 10000)                                  # nm; |psi|^2 is this normal
NQ1, NQ2 = 100, 10000
fq1 = float(np.mean(np.abs(dots[:NQ1]) <= SIG))
fq2 = float(np.mean(np.abs(dots[:NQ2]) <= SIG))
val.add("s142-qe-n1", f"{NQ1:,}")
val.add("s142-qe-n2", f"{NQ2:,}")
val.add("s142-qe-f1", f"{fq1:.2f}")                                 # a count out of 100
val.add("s142-qe-f2", f"{fq2:.3f}")                                 # a count out of 10,000
val.add("s142-qe-k1", f"{int(round(fq1 * NQ1)):d}")
def count(n):
    """A whole number for prose: ungrouped up to 9999, commas from 10,000 (D25, formatting.md 7)."""
    return f"{n:,}" if n >= 10000 else f"{n:d}"


val.add("s142-qe-k2", count(int(round(fq2 * NQ2))))                  # 6871 (v2: D25, no comma)
assert abs(fq2 - P1s) < 0.02
# expected counts N P from the printed area 0.683 (the Quick example plugs into N P)
val.add("s142-qe-e1", sig(NQ1 * float(P1s_p), 2))                   # 68
val.add("s142-qe-e2", count(int(round(NQ2 * float(P1s_p)))))        # 6830 (v2: D25, no comma)

# Practice item 7 (measurement): arrivals beyond +-2 sigma. v2 (PC-031, D24): the expected
# counts carry the unrounded probability (455.0 of 10,000) and are rounded once, to the two
# figures of the printed 0.046; the printed values 4.6 and 460 are unchanged.
val.add("s142-p7-n1", f"{NQ1:,}")
val.add("s142-p7-n2", f"{NQ2:,}")
val.add("s142-p7-e1", sig(NQ1 * Pout2, 2))                          # 4.6 (4.550)
val.add("s142-p7-e2", sig(NQ2 * Pout2, 2))                          # 460 (455.0)
assert sig(NQ2 * Pout2, 2) == sig(NQ2 * float(sig(Pout2, 2)), 2)
X_HIT_TXT = "0.25"                                                  # nm, a landing point chosen
val.add("s142-p7-x", X_HIT_TXT)
z_hit = float(X_HIT_TXT) / SIG
val.add("s142-p7-z", sig(z_hit, 2))                                 # 2.5 sigma
r_hit = math.exp(-z_hit ** 2 / 2)
val.add("s142-p7-ratio", sig(r_hit, 2))                             # 0.044 of the peak
val.add("s142-p7-dens", sig(N2_p * float(sig(r_hit, 2)), 2))        # 0.18 nm^-1

# Misconception: two equal contributions in step and out of step (relative to one alone)
A1 = 1.0
val.add("s142-mc-in", word((A1 + A1) ** 2 / A1 ** 2))              # four
val.add("s142-mc-out", word((A1 - A1) ** 2 / A1 ** 2))             # zero
val.add("s142-mc-sum", word((A1 ** 2 + A1 ** 2) / A1 ** 2))        # two, if densities added

# ---------------------------------------------------------------------------------------
# Figure 2 and its text: wave packet, central wavelength 0.050 nm (chosen)
# ---------------------------------------------------------------------------------------
E_DS = DS["electron_energy_eV"]                                     # 600 eV
lam_ds = H / math.sqrt(2 * M_E * E_DS * E_CH)                       # m (nonrelativistic)
val.add("s142-ds-eV", f"{E_DS:d}")
val.add("s142-ds-lam-pm", sig(lam_ds * 1e12, 3))                    # 50.1 pm
LAM_TXT = "0.050"
LAM = float(LAM_TXT)                                                # nm
assert abs(lam_ds * 1e9 - LAM) / LAM < 0.01
val.add("s142-lam", LAM_TXT)
val.add("s142-lam-pm", f"{LAM * 1e3:.0f}")                          # 50 pm
K0 = 2 * math.pi / LAM                                              # nm^-1
val.add("s142-k0", sig(K0, 2))                                      # 130 nm^-1 (not printed)
n_wl = 2 * SIG / LAM
val.add("s142-2sig", f"{2 * SIG:.2f}")                              # 0.20 nm
val.add("s142-p6-nwl", sig(n_wl, 2))                                # 4.0 wavelengths in +-sigma
x_zero = LAM / 4
x_zero_p = addv("s142-p6-x0", x_zero, 2)                            # 0.013 nm
val.add("s142-p6-x0-pm", sig(x_zero * 1e3, 2))                      # 13 pm
r0 = math.exp(-x_zero_p ** 2 / (2 * SIG ** 2))
val.add("s142-p6-ratio", sig(r0, 2))                                # 0.99 of the peak

# Practice item 2: psi = exp(-|x|/b): area of psi^2 is b, N = b^-1/2; beyond +-b: e^-2
b = 1.0
area_b = strips(lambda x: np.exp(-2 * np.abs(x) / b), -40 * b, 40 * b, 80000)
assert abs(area_b - b) < 1e-6
beyond = 2 * strips(lambda x: np.exp(-2 * x / b) / b, b, 40 * b, 40000)
assert abs(beyond - math.exp(-2)) < 1e-6
val.add("s142-p2-out", sig(math.exp(-2), 3))                        # 0.135
val.add("s142-p2-out-pct", sig(100 * math.exp(-2), 2))              # 14
val.add("s142-p2-in", sig(1 - float(sig(math.exp(-2), 3)), 3))      # 0.865
# the model atom of P14.2: b = a_0, the Bohr radius as a length on the atomic scale
A0_PM = const("a_0") * 1e12
b_pm = float(val.add("s142-p2-b", sig(A0_PM, 4)))                    # 52.92 pm, as 13.4, 14.4 (C6)
val.add("s142-p2-N", sig(b_pm ** -0.5, 3))                          # 0.137 pm^-1/2

# Challenge 3: Gaussian psi1 and psi2 = N2 x exp(-x^2/4 sigma^2), an equal mix of two stationary
# states. psi2 is normalized with 12.2's mean of x^2 = sigma^2; P(x > 0) = 1/2 + A cos(...),
# A = integral_0^inf psi1 psi2 dx = (2 pi)^(-1/2), the same for every sigma
def psi1(x, s=SIG):
    return (2 * math.pi * s ** 2) ** -0.25 * np.exp(-x ** 2 / (4 * s ** 2))


def psi2(x, s=SIG):
    return (2 * math.pi * s ** 2) ** -0.25 / s * x * np.exp(-x ** 2 / (4 * s ** 2))


assert abs(strips(lambda x: psi2(x) ** 2, -12 * SIG, 12 * SIG, 24000) - 1) < 1e-9
assert abs(strips(lambda x: psi1(x) * psi2(x), -12 * SIG, 12 * SIG, 24000)) < 1e-12
A_c3 = strips(lambda x: psi1(x) * psi2(x), 0.0, 12 * SIG, 24000)
assert abs(A_c3 - (2 * math.pi) ** -0.5) < 1e-6
A_c3_p = float(val.add("s142-c3-A", sig(A_c3, 3)))                  # 0.399
val.add("s142-c3-Pmin", sig(0.5 - A_c3_p, 3))                       # 0.101
val.add("s142-c3-Pmax", sig(0.5 + A_c3_p, 3))                       # 0.899

# Practice item 5: contributions 2:1 at a point of the screen
RATIO = 2
val.add("s142-p5-ratio", str(RATIO))
val.add("s142-p5-in", f"{(RATIO + 1) ** 2:d}")                      # 9 (relative to weaker)
val.add("s142-p5-out", f"{(RATIO - 1) ** 2:d}")                     # 1
val.add("s142-p5-in-s", sig((RATIO + 1) ** 2 / RATIO ** 2, 3))      # 2.25 (relative to stronger)
val.add("s142-p5-out-s", sig((RATIO - 1) ** 2 / RATIO ** 2, 2))     # 0.25
val.add("s142-p5-sq", f"{RATIO ** 2:d}")                            # 4
val.add("s142-p5-contrast", f"{(RATIO + 1) ** 2 // (RATIO - 1) ** 2:d}")  # 9 bright/dark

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
XMAX = 4 * SIG
x = np.linspace(-XMAX, XMAX, 1601)

# Figure 1: probability is an area under |psi|^2 ------------------------------------------
fig, ax = plt.subplots(figsize=(3.25, 2.2))
xs = np.linspace(-SIG, SIG, 401)
ax.fill_between(xs, 0, dens(xs), color=GOLD_TINT, lw=0)
ax.plot(x, dens(x), color=GARNET, lw=1.4)
for xe in (-SIG, SIG):
    ax.plot([xe, xe], [0, dens(np.array(xe))], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
# v2 (OS [020]): "area" / "between" on two lines, so that no line runs over the dotted lines
ax.text(0, 1.55, "area\nbetween\n" + r"−$\sigma$ and +$\sigma$" + f"\n= {P1s_p}", ha="center",
        va="center", color=SLATE)
ax.text(-SIG - 0.008, 0.25, r"−$\sigma$", ha="right", va="center", color=SLATE)
ax.text(SIG + 0.008, 0.25, r"+$\sigma$", ha="left", va="center", color=SLATE)
ax.annotate(r"$|\psi|^2$", xy=(0.17, dens(np.array(0.17))), xytext=(0.25, 2.6), color=GARNET,
            ha="left", va="center", arrowprops=dict(arrowstyle="-", color=GARNET, lw=0.7))
YLIM1 = (0, 4.6)
ax.set_xlim(-XMAX, XMAX)
ax.set_ylim(*YLIM1)
ax.set_xticks([-0.4, -0.2, 0, 0.2, 0.4])
ax.set_xticklabels(["−0.4", "−0.2", "0", "0.2", "0.4"])
ax.set_yticks([0, 1, 2, 3, 4])
ax.set_xlabel(r"Position, $x$/nm")
ax.set_ylabel(r"Probability density, $|\psi|^2$/nm$^{-1}$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch14_02_density." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch14_02_density.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["Position, x/nm", "Probability density/nm⁻¹", "Inside −σ to +σ"])
    for xx in np.arange(-0.40, 0.4001, 0.02):
        xx = round(float(xx), 2)
        wtr.writerow([f"{xx:.2f}", f"{float(dens(np.array(xx))):.4f}",
                      "yes" if abs(xx) <= SIG + 1e-12 else "no"])

val.add("s142-fig1-alt", (
    f"Graph of a bell-shaped probability density centered at zero; the shaded area between −σ "
    f"and +σ is {P1s_p} of the total."))
assert len(dict(val.items)["s142-fig1-alt"]) <= 150
def num(v):
    """An axis limit for a long description, with a true minus sign."""
    s = f"{v:g}"
    return s.replace("-", "−")


XR = f"from {num(-XMAX)} to {num(XMAX)} nanometers"
val.add("s142-fig1-long", (
    f"The horizontal axis shows the position x {XR} and the vertical axis "
    f"the probability density in inverse nanometers, from {num(YLIM1[0])} to {num(YLIM1[1])}. "
    f"The solid curve is a "
    f"Gaussian bell centered at zero with width σ = {SIG_TXT} nanometers. It peaks at "
    f"{sig(N2_p, 2)} per nanometer at x = 0, has fallen to about {sig(N2_p * math.exp(-0.5), 2)} "
    f"at ±σ and to {sig(N2_p * math.exp(-2), 2)} at ±2σ, and is close to zero, but not zero, "
    f"at ±{num(XMAX)} nanometers. The region between the dotted lines at −σ and +σ is shaded and labeled "
    f"with its area, {P1s_p}, the probability of finding the particle there. The unshaded "
    f"tails on both sides together hold the remaining {sig(1 - float(P1s_p), 3)}."))

# Figure 2: the wavefunction swings in sign; its density does not ---------------------------
re_rel = np.exp(-x ** 2 / (4 * SIG ** 2)) * np.cos(K0 * x)          # Re psi / psi(0)
d_rel = np.exp(-x ** 2 / (2 * SIG ** 2))                            # |psi|^2 / |psi(0)|^2
fig, ax = plt.subplots(figsize=(3.25, 2.3))
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot(x, re_rel, color=BLUE, lw=0.9)
ax.plot(x, d_rel, color=GARNET, lw=1.9)
ax.annotate(r"$|\psi|^2$", xy=(0.13, float(np.exp(-0.13 ** 2 / (2 * SIG ** 2)))), xytext=(0.24, 0.85),
            color=GARNET, ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=GARNET, lw=0.7))
# leader ends on the curve, at the trough nearest x = -0.225 nm (cos k0 x = -1 there)
X_LEAD = -4.5 * LAM
Y_LEAD = float(np.exp(-X_LEAD ** 2 / (4 * SIG ** 2)) * np.cos(K0 * X_LEAD))
ax.annotate(r"real part of $\psi$", xy=(X_LEAD, Y_LEAD), xytext=(-0.395, -0.85), color=BLUE,
            ha="left", va="center", arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.7))
YLIM2 = (-1.05, 1.15)
ax.set_xlim(-XMAX, XMAX)
ax.set_ylim(*YLIM2)
ax.set_xticks([-0.4, -0.2, 0, 0.2, 0.4])
ax.set_xticklabels(["−0.4", "−0.2", "0", "0.2", "0.4"])
ax.set_yticks([-1, -0.5, 0, 0.5, 1])
ax.set_yticklabels(["−1", "−0.5", "0", "0.5", "1"])
ax.set_xlabel(r"Position, $x$/nm")
ax.set_ylabel(r"Value relative to its peak at $x$ = 0")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch14_02_packet." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch14_02_packet.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    wtr.writerow(["Position, x/nm", "Real part of ψ relative to its value at x = 0", "Probability density relative to its peak"])
    for xx in np.arange(-0.40, 0.4001, 0.0125):
        xx = round(float(xx), 4)
        wtr.writerow([f"{xx:.4f}",
                      f"{math.exp(-xx ** 2 / (4 * SIG ** 2)) * math.cos(K0 * xx):.4f}",
                      f"{math.exp(-xx ** 2 / (2 * SIG ** 2)):.4f}"])

val.add("s142-fig2-alt", (
    "Graph of a wave packet: the real part of ψ oscillates between positive and negative values, "
    "while the probability density is a smooth positive bell."))
assert len(dict(val.items)["s142-fig2-alt"]) <= 150
# where the envelope exp(-x^2/4 sigma^2) falls to 5% of its peak: x = 2 sigma (ln 20)^(1/2)
ENV_FRAC = 0.05
x_die = 2 * SIG * math.sqrt(math.log(1 / ENV_FRAC))                 # 0.35 nm
fig1_no = fig_number("fig-ch14-bor-density")
assert fig1_no is not None, "fig-ch14-bor-density not found in the Chapter 14 sources"
fig1_ref = f"Figure {fig1_no}"
val.add("s142-fig2-long", (
    f"The horizontal axis shows the position x {XR} and the vertical axis "
    f"each function relative to its value at x = 0, from {num(YLIM2[0])} to {num(YLIM2[1])}; "
    f"a dotted line marks zero. "
    f"The thin curve, the real part of ψ, oscillates with a wavelength of {LAM_TXT} nanometers "
    f"inside the Gaussian envelope exp(−x²/4σ²), with σ = {SIG_TXT} nanometers: it starts at 1 at the center "
    f"and swings between positive and negative values, with {sig(n_wl, 2)} wavelengths between "
    f"−σ and +σ, and its swings fade out beyond about ±{sig(x_die, 2)} nanometers. The thick curve, the probability density, is a "
    f"smooth bell that is positive everywhere and never oscillates; it is narrower than the "
    f"envelope of the thin curve and is the same density as in {fig1_ref}."))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("N = %.4f nm^-1/2, peak %.4f nm^-1; P(+-s) %.5f, P(+-2s) %.5f, P(0..s) %.5f, z90 %.4f"
      % (tps2 ** -0.25, 1 / (SIG * math.sqrt(2 * math.pi)), P1s, P2s, P0s, z90))
print("lambda(600 eV) = %.3f pm; k0 = %.2f nm^-1; x0 = %.4f nm, ratio %.4f" %
      (lam_ds * 1e12, K0, x_zero, r0))
