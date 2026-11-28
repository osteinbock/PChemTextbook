"""Section 25.1 The Boltzmann distribution: every number, figure and answer.

Writer draft, 2026-11-15 (Part V wave, sandbox s251).

Writes compute/out/ch25_01.tex (values for the text, boxes, practice items, challenges, solutions,
alt text and long descriptions), figures/ch25_01_weights.{pdf,svg,csv} (the weights of the
configurations of the Worked example) and figures/ch25_01_narrow.{pdf,svg,csv} (the number of
microstates against the population of the ground level for 7, 70 and 700 molecules).

Models, all abstract and said so in the text:
  - two distinguishable dice (one red, one blue), every ordered pair equally likely;
  - N distinguishable molecules on an evenly spaced ladder of levels 0, de, 2 de, ... sharing a
    fixed number of quanta of de; every microstate (which molecule holds how many quanta) is
    equally likely. Weights W = N!/prod(N_i!) are exact integers (math); large N use lgamma.

Registry inputs: k_B, h, c (for hc/k_B in a Practice item); the levels of the carbon atom's
ground term (NIST ASD, species.C.energy_levels_asd) for two Practice items. History entries
history.boltzmann-1877-counting and history.boltzmann-tombstone are text only (no numbers).

Earlier chapters' printed values that this section prints again are recomputed here with the
same rounding and asserted equal to the book's compute/out files (writer_part5 rule):
hc/k_B = 1.4388 cm K (Section 22.2, s222-c2) and carbon's 3P1 and 3P2 levels, 16.42 and
43.41 cm-1 (Section 18.4, s184-c-p1, s184-c-p2).

Registry check (work/ch25/flags_registry.json): N1 says the tombstone entry claims "in Vienna"
without support; the text and captions therefore never name the place (the image file name is
not printed). N2-N10 concern values this section does not use.

Rounding: shared sig() of compute/registry.py; printed results follow from printed inputs
where a step shows its inputs (Practice items 3 and 4 use the printed hc/k_B and wavenumbers).
"""
import csv
import math
import os
import re
import sys
from fractions import Fraction
from math import comb, lgamma, log

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig  # noqa: E402

KB, H, C = const("k_B"), const("h"), const("c")
FIG = os.path.join(ROOT, "figures")
BOOK_OUT = os.path.join(ROOT, "..", "..", "book", "compute", "out")
if os.path.basename(os.path.normpath(ROOT)) == "book":  # run inside book/ itself (merge, 2026-11-15)
    BOOK_OUT = os.path.join(ROOT, "compute", "out")
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
GOLD, SLATE, SLATEB = "#CEB888", "#2C2A29", "#565554"

val = Values("ch25_01")


def add(key, text):
    return val.add(key, str(text))


def sci(x, n=3):
    """(mantissa, exponent) strings of x in scientific notation with n significant figures."""
    e = int(math.floor(math.log10(abs(x))))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return f"{m:.{n - 1}f}", f"{e}"


def add_sci(key, x, n=3):
    m, e = sci(x, n)
    add(key + "-m", m)
    add(key + "-e", e)
    return float(m) * 10 ** int(e)


def book_value(name, key):
    """A value printed by an earlier chapter, read from the book's compute/out file."""
    with open(os.path.join(BOOK_OUT, name + ".tex"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\\opchemsetval\{%s\}\{(.*)\}\s*$" % re.escape(key), line)
            if m:
                return m.group(1)
    raise KeyError(key)


def weight(pops):
    """W = N!/prod(N_i!) as an exact integer."""
    w = math.factorial(sum(pops))
    for n in pops:
        w //= math.factorial(n)
    return w


def ln_weight(pops):
    return lgamma(sum(pops) + 1) - sum(lgamma(n + 1) for n in pops)


def configurations(n_mol, quanta):
    """All configurations (populations of levels 0..quanta) of n_mol molecules sharing quanta.

    A configuration is a partition of the quanta into at most n_mol parts (the quanta held by the
    excited molecules); returned as population lists, ordered from the most concentrated energy
    (one molecule holds everything) to the most spread out."""
    out = []

    def parts(rest, largest, acc):
        if rest == 0:
            out.append(acc)
            return
        for k in range(min(rest, largest), 0, -1):
            parts(rest - k, k, acc + [k])

    parts(quanta, quanta, [])
    pops_list = []
    for p in out:
        if len(p) > n_mol:
            continue
        pops = [0] * (quanta + 1)
        for k in p:
            pops[k] += 1
        pops[0] = n_mol - len(p)
        pops_list.append(pops)
    return pops_list


def trim(pops):
    """Populations without the empty levels at the top."""
    p = list(pops)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def pops_text(pops):
    return ", ".join(str(n) for n in trim(pops))


# ---------------------------------------------------------------------------------------
# Two dice
# ---------------------------------------------------------------------------------------
FACES = 6
pairs = [(r, b) for r in range(1, FACES + 1) for b in range(1, FACES + 1)]
mult = {}
for r, b in pairs:
    mult[r + b] = mult.get(r + b, 0) + 1
top = max(mult, key=mult.get)
assert list(mult.values()).count(mult[top]) == 1          # one most likely sum
add("s251-dice-faces", FACES)
add("s251-dice-f1", 1)                                      # the lowest face
add("s251-dice-pairs", len(pairs))                          # 36
add("s251-dice-ex-r", 2)                                    # the example pair (red 2, blue 5)
add("s251-dice-ex-b", 5)
add("s251-dice-ex-sum", 2 + 5)
add("s251-dice-lo", min(mult))                              # 2
add("s251-dice-hi", max(mult))                              # 12
add("s251-dice-nsums", len(mult))                           # 11
add("s251-dice-top", top)                                   # 7
add("s251-dice-top-w", mult[top])                           # 6
add("s251-dice-top-p", sig(mult[top] / len(pairs), 3))      # 0.167
add("s251-dice-end-w", mult[min(mult)])                     # 1
add("s251-dice-end-p", sig(mult[min(mult)] / len(pairs), 3))  # 0.0278
add("s251-dice-ratio", mult[top] // mult[min(mult)])        # 6

# A first illustration: three molecules sharing one quantum (one configuration, W = 3)
tiny = configurations(3, 1)
assert len(tiny) == 1
add("s251-tiny-c", pops_text(tiny[0]))                     # 2, 1
add("s251-tiny-w", weight(tiny[0]))                         # 3

# The cost of a step to the surroundings: Delta eps = 1 and 5 k_B T (chosen)
add("s251-cost-1", sig(math.e, 3))                          # 2.72
add("s251-cost-5x", 5)
add("s251-cost-5", sig(math.exp(5), 3))                     # 148

# ---------------------------------------------------------------------------------------
# Worked example: 7 molecules, 4 quanta on an evenly spaced ladder (Figure 2)
# ---------------------------------------------------------------------------------------
WE_N, WE_Q = 7, 4
we = configurations(WE_N, WE_Q)
assert 5 <= len(we) <= 10
we_w = [weight(p) for p in we]
we_tot = sum(we_w)
assert we_tot == comb(WE_Q + WE_N - 1, WE_Q)              # every microstate counted once
assert all(sum(p) == WE_N and sum(i * n for i, n in enumerate(p)) == WE_Q for p in we)
we_best = max(range(len(we)), key=lambda i: we_w[i])
assert we_w.count(we_w[we_best]) == 1
best = trim(we[we_best])
add("s251-we-N", WE_N)
add("s251-we-Q", WE_Q)
add("s251-we-nconf", len(we))                               # 5
add("s251-we-tot", we_tot)                                  # 210
add("s251-we-Nfact", math.factorial(WE_N))                  # 5040
for i, (p, w) in enumerate(zip(we, we_w), start=1):
    add(f"s251-we-c{i}", pops_text(p))
    add(f"s251-we-w{i}", w)
    add(f"s251-we-p{i}", sig(w / we_tot, 3))
    # the denominator of W: product of the factorials of the nonzero populations
    den = [n for n in trim(p) if n > 0]
    add(f"s251-we-den{i}", r"\,".join(f"{n}!" for n in den))
# the two extremes, for the paragraph on the compromise (energy in one molecule; single quanta)
assert trim(we[0]) == [WE_N - 1, 0, 0, 0, 1] and trim(we[-1]) == [WE_N - WE_Q, WE_Q]
add("s251-we-c1-n0", we[0][0])                              # 6 molecules in the ground level
add("s251-we-c5-n1", we[-1][1])                             # 4 molecules in the first level
add("s251-we-best", pops_text(we[we_best]))
add("s251-we-best-w", we_w[we_best])                         # 105
add("s251-we-best-p", sig(we_w[we_best] / we_tot, 3))       # 0.500
add("s251-we-best-i", we_best + 1)
add("s251-we-best-n0", best[0])
add("s251-we-best-n1", best[1])
add("s251-we-best-n2", best[2])
# ratios of successive populations in the heaviest configuration
r10, r21 = Fraction(best[1], best[0]), Fraction(best[2], best[1])
assert r10 == r21                                           # a constant factor per step (1/2)
add("s251-we-best-ratio", sig(float(r10), 2))                # 0.50
add("s251-we-best-ratio-frac", f"{r10.numerator}/{r10.denominator}")
# second and third heaviest, for the text
order = sorted(range(len(we)), key=lambda i: -we_w[i])
add("s251-we-second-w", we_w[order[1]])
add("s251-we-second", pops_text(we[order[1]]))
add("s251-we-light-w", we_w[order[-1]])
add("s251-we-light", pops_text(we[order[-1]]))
add("s251-we-light-p", sig(we_w[order[-1]] / we_tot, 2))
add("s251-we-factor", sig(we_w[we_best] / we_w[order[-1]], 2))   # heaviest/lightest = 15

# Your turn: one more quantum
YT_Q = WE_Q + 1
yt = configurations(WE_N, YT_Q)
yt_w = [weight(p) for p in yt]
yt_tot = sum(yt_w)
assert yt_tot == comb(YT_Q + WE_N - 1, YT_Q)
yt_best = max(range(len(yt)), key=lambda i: yt_w[i])
assert yt_w.count(yt_w[yt_best]) == 1
add("s251-yt-Q", YT_Q)
add("s251-yt-nconf", len(yt))
add("s251-yt-best", pops_text(yt[yt_best]))
add("s251-yt-best-w", yt_w[yt_best])
add("s251-yt-tot", yt_tot)
add("s251-yt-best-p", sig(yt_w[yt_best] / yt_tot, 3))

# ---------------------------------------------------------------------------------------
# Figures: shared style (figures_and_accessibility.md section 3; plain Unicode in labels)
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial",
    "font.size": 8, "axes.linewidth": 0.7, "axes.edgecolor": SLATE, "axes.labelcolor": SLATE,
    "xtick.color": SLATE, "ytick.color": SLATE, "text.color": SLATE,
    "xtick.direction": "in", "ytick.direction": "in", "axes.unicode_minus": True,
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02,
})

# Figure 2: weights of the five configurations
fig, ax = plt.subplots(figsize=(3.25, 2.25))
xs = range(len(we))
colors = [GARNET if i == we_best else GOLD for i in xs]
ax.bar(xs, we_w, width=0.62, color=colors, edgecolor=SLATE, linewidth=0.6)
for i, w in zip(xs, we_w):
    ax.text(i, w + 2.5, str(w), ha="center", va="bottom", fontsize=7.5)
ax.text(we_best, we_w[we_best] + 13, "most probable", ha="center", va="bottom", fontsize=7.5,
        color=GARNET)
ax.set_xticks(list(xs))
ax.set_xticklabels([pops_text(p).replace(", ", ",") for p in we], fontsize=7.5)
ax.set_xlabel(r"Configuration (populations $N_0$, $N_1$, $N_2$, ...)")
ax.set_ylabel(r"Weight, $W$")
YLIM_F2 = 1.32                                               # headroom above the tallest bar
ylim2 = we_w[we_best] * YLIM_F2
ax.set_ylim(0, ylim2)
ax.set_xlim(-0.6, len(we) - 0.4)
ax.tick_params(axis="x", length=0)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch25_01_weights." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch25_01_weights.csv"), "w", newline="", encoding="utf-8") as fh:
    wr = csv.writer(fh)
    wr.writerow(["Configuration", "Molecules in level 0", "Level 1", "Level 2", "Level 3",
                 "Level 4", "Weight W", "Probability"])
    for i, (p, w) in enumerate(zip(we, we_w), start=1):
        pp = list(p) + [0] * (5 - len(p))
        wr.writerow([i] + pp[:5] + [w, sig(w / we_tot, 3)])

WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
         8: "eight", 9: "nine", 10: "ten"}
conf_words = []
for i, (p, w) in enumerate(zip(we, we_w)):
    conf_words.append(f"{pops_text(p)} has W = {w}")
assert we_w[0] == min(we_w)                                  # all energy in one molecule: lightest
add("s251-fig2-alt", (
    f"Bar chart of the weights of the {WORDS[len(we)]} ways in which {WORDS[WE_N]} molecules can "
    f"share {WORDS[WE_Q]} quanta: the configuration {pops_text(we[we_best])} has the tallest bar, "
    f"W = {we_w[we_best]}."))
add("s251-fig2-long", (
    f"{WORDS[len(we)].capitalize()} bars, one for each configuration of {WORDS[WE_N]} molecules "
    f"sharing {WORDS[WE_Q]} quanta on an evenly "
    "spaced ladder. Each bar is labeled below by its populations, from the ground level up, and "
    "its height is the weight W, the number of microstates, on a vertical axis from 0 to "
    f"{sig(ylim2, 4)}. From left to right: " + "; ".join(conf_words) + ". The bar "
    f"of {pops_text(we[we_best])} is drawn dark and marked most probable; it holds "
    f"{we_w[we_best]} of the {we_tot} microstates, a share of {sig(we_w[we_best] / we_tot, 3)}. "
    f"The configuration in which one molecule holds all {WORDS[WE_Q]} quanta has the smallest "
    f"weight, {we_w[0]}."))

# ---------------------------------------------------------------------------------------
# One configuration outweighs the rest: Stirling, and the narrowing with N (Figure 3)
# ---------------------------------------------------------------------------------------
for n in (WE_N, 70, 700):
    ex = lgamma(n + 1)
    ap = n * log(n) - n
    add(f"s251-st-{n}-pct", sig(100 * (ex - ap) / ex, 2))   # 22, 1.3 and 0.11 percent
add("s251-st-N0", WE_N)
add("s251-st-N1", 70)
add("s251-st-N2", 700)


def ground_count(n_mol, quanta, n0):
    """Microstates with exactly n0 molecules in the ground level: choose them, then share the
    quanta among the other n_mol - n0 molecules with at least one quantum each."""
    k = n_mol - n0
    if k == 0:
        return 1 if quanta == 0 else 0
    if k > quanta:
        return 0
    return comb(n_mol, n0) * comb(quanta - 1, k - 1)


NARROW_N = (7, 70, 700)
narrow = {}
for n in NARROW_N:
    q = WE_Q * n // WE_N
    assert q * WE_N == WE_Q * n
    counts = {n0: ground_count(n, q, n0) for n0 in range(n + 1)}
    tot = comb(q + n - 1, q)
    assert sum(counts.values()) == tot
    n0p = max(counts, key=counts.get)
    within = sum(v for n0, v in counts.items() if abs(n0 - n0p) * 20 <= n)   # |dN0/N| <= 0.05
    narrow[n] = dict(q=q, counts=counts, tot=tot, n0p=n0p, share=Fraction(within, tot))
for n in NARROW_N:
    add(f"s251-nar-n{n}", n)
add("s251-nar-q7", narrow[7]["q"])
add("s251-nar-q70", narrow[70]["q"])
add("s251-nar-q700", narrow[700]["q"])
add("s251-nar-peak7", sig(narrow[7]["n0p"] / 7, 3))
add("s251-nar-peak700", sig(narrow[700]["n0p"] / 700, 3))
add("s251-nar-share70", sig(100 * float(narrow[70]["share"]), 2))          # 85 percent
add("s251-nar-miss700", sig(100 * (1 - float(narrow[700]["share"])), 2))   # 0.00036 percent
add("s251-nar-band", "0.05")

# A mole at the same energy per molecule: microstates with a ground population one percent of
# the molecules below the most probable one, relative to the most probable, from Stirling
# (ln C(a, b) -> a H(b/a)); the per-molecule exponent converges with N (checked at 7e5, 7e6).
A = WE_Q / WE_N


def per_molecule(f0):
    def h(p):
        return -p * log(p) - (1 - p) * log(1 - p)
    return h(f0) + A * h((1 - f0) / A)


# locate the maximum numerically (golden-section search)
lo_, hi_ = 0.45, 0.9
g = (math.sqrt(5) - 1) / 2
for _ in range(200):
    a_, b_ = hi_ - g * (hi_ - lo_), lo_ + g * (hi_ - lo_)
    if per_molecule(a_) < per_molecule(b_):
        lo_ = a_
    else:
        hi_ = b_
fstar = (lo_ + hi_) / 2
DEV = 0.01
NA = const("N_A")
lg_mole = NA * (per_molecule(fstar) - per_molecule(fstar - DEV)) / log(10)
add_sci("s251-mole-lg", lg_mole, 2)                         # 1.6 x 10^20
add("s251-mole-dev", sig(100 * DEV, 1))                     # 1 percent
# exact check of the exponent at a finite size: 7e5 molecules, lgamma
n_chk = 700000
q_chk = WE_Q * n_chk // WE_N


def ln_ground(n_mol, quanta, n0):
    k = n_mol - n0
    return (lgamma(n_mol + 1) - lgamma(n0 + 1) - lgamma(k + 1)
            + lgamma(quanta) - lgamma(k) - lgamma(quanta - k + 1))


n0s = round(fstar * n_chk)
exact_rate = (ln_ground(n_chk, q_chk, n0s) - ln_ground(n_chk, q_chk, n0s - round(DEV * n_chk))) / n_chk
assert abs(exact_rate / (per_molecule(fstar) - per_molecule(fstar - DEV)) - 1) < 0.01

fig, ax = plt.subplots(figsize=(3.25, 2.3))
styles = {7: (GARNET, "-", "o"), 70: (BLUE, (0, (5, 2)), None), 700: (DGOLD, (0, (6, 2, 1.5, 2)), None)}
for n in NARROW_N:
    d = narrow[n]
    peak = d["counts"][d["n0p"]]
    pts = [(n0 / n, float(Fraction(v, peak))) for n0, v in sorted(d["counts"].items()) if v > 0]
    xs_, ys_ = zip(*pts)
    col, ls, mk = styles[n]
    ax.plot(xs_, ys_, color=col, ls=ls, lw=1.3, marker=mk, ms=3.2)
ax.axvline(1 / (1 + A), color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
# version 2 (OS [139]): the label sits just left of the rising N = 7 line, not in open space
ax.text(0.474, 0.62, r"$N$ = 7", color=GARNET, ha="right", va="center")
ax.text(0.725, 0.12, r"$N$ = 70", color=BLUE, ha="left", va="center")
ax.text(0.665, 0.86, r"$N$ = 700", color=DGOLD, ha="left", va="center")
XLIM3, YLIM3 = (0.4, 0.9), (0, 1.1)
ax.set_xlim(*XLIM3)
ax.set_ylim(*YLIM3)
ax.set_xlabel(r"Fraction in the ground level, $N_0/N$")
ax.set_ylabel("Relative number of microstates")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch25_01_narrow." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch25_01_narrow.csv"), "w", newline="", encoding="utf-8") as fh:
    wr = csv.writer(fh)
    wr.writerow(["Molecules N", "Quanta", "Molecules in the ground level N0", "Fraction N0/N",
                 "Microstates relative to the peak"])
    for n in NARROW_N:
        d = narrow[n]
        peak = d["counts"][d["n0p"]]
        for n0, v in sorted(d["counts"].items()):
            if v == 0:
                continue
            if n == 700 and not (400 <= n0 <= 500 or n0 % 10 == 0):
                continue
            r = float(Fraction(v, peak))
            wr.writerow([n, d["q"], n0, f"{n0 / n:.4f}", f"{r:.3e}" if r < 1e-3 else f"{r:.4f}"])

# half-height range of the N = 700 curve, for the long description
d700 = narrow[700]
peak700 = d700["counts"][d700["n0p"]]
half = [n0 for n0, v in d700["counts"].items() if 2 * v >= peak700]
n_s, n_m, n_l = NARROW_N
d70 = narrow[n_m]
half70 = [n0 for n0, v in d70["counts"].items() if 2 * v >= d70["counts"][d70["n0p"]]]
add("s251-fig3-alt", (
    "Graph of the relative number of microstates against the fraction of molecules in the "
    f"ground level: a broad set of points for {n_s} molecules, a narrow peak for {n_l}."))
add("s251-fig3-long", (
    "The horizontal axis shows the fraction of the molecules in the ground level, from "
    f"{XLIM3[0]} to {XLIM3[1]}, and the vertical axis the number of microstates with that ground "
    f"population divided by its largest value, from {YLIM3[0]} to {YLIM3[1]}. All three systems "
    f"hold {WE_Q} quanta per {WE_N} molecules. The solid line with circles for {n_s} molecules "
    "has points at fractions "
    + ", ".join(sig(n0 / n_s, 2) for n0, v in sorted(narrow[n_s]["counts"].items()) if v > 0)
    + f" and peaks at {sig(narrow[n_s]['n0p'] / n_s, 2)}. The dashed curve for {n_m} molecules "
    f"peaks at {sig(d70['n0p'] / n_m, 2)} and is about "
    f"{sig((max(half70) - min(half70)) / n_m, 2)} wide at half height. "
    f"The dash-dotted curve for {n_l} molecules is a narrow peak at {sig(d700['n0p'] / n_l, 3)}, "
    f"above half height only from {sig(min(half) / n_l, 3)} to {sig(max(half) / n_l, 3)}. A "
    f"dotted vertical line marks {sig(1 / (1 + A), 3)}, the fraction that the Boltzmann "
    "distribution gives at the same energy."))

# ---------------------------------------------------------------------------------------
# Ratios of many populations: the distribution at the Worked example's energy, and the
# heaviest configuration of 700 molecules sharing 400 quanta
# ---------------------------------------------------------------------------------------
X = A / (1 + A)                      # exp(-beta de) that gives a mean of A quanta per molecule
assert abs(X / (1 - X) - A) < 1e-12
beta_de = -log(X)
add("s251-dist-bde", sig(beta_de, 3))                       # 1.01
add("s251-dist-kT", sig(1 / beta_de, 3))                    # 0.989
# printed to four and five figures so that the three-figure fractions follow from them
x_p = add("s251-dist-x", sig(X, 4))                         # 0.3636
fr = [(1 - X) * X ** i for i in range(40)]
# the normalizing sum added term by term (no closed form here: 25.2 owns the geometric series)
zsum = sum(X ** i for i in range(200))
assert abs(zsum - 1 / (1 - X)) < 1e-12
z_p = add("s251-dist-sum", sig(zsum, 5))                    # 1.5714
for i in range(4):
    f_ = add(f"s251-dist-f{i}", sig(fr[i], 3))
    assert sig(float(x_p) ** i / float(z_p), 3) == f_        # follows from the printed inputs
mean_check = sum(i * f for i, f in enumerate(fr))
assert abs(mean_check - A) < 1e-9

BIG_N, BIG_Q = 700, 400


def heaviest(n_mol, quanta):
    """The configuration of largest W, exactly, by dynamic programming over the levels.

    best[m, e] is the largest -sum(ln N_i!) over the levels processed so far that places m
    molecules holding e quanta; level i adds k molecules and i k quanta. Levels 1..quanta first,
    level 0 last (it takes the molecules left over). W = N! exp(best), so the largest best wins.
    """
    lnf = np.array([lgamma(k + 1) for k in range(n_mol + 1)])
    best_ = np.full((n_mol + 1, quanta + 1), -np.inf)
    best_[0, 0] = 0.0
    choice = {}
    for i in list(range(quanta, 0, -1)) + [0]:
        new = np.full_like(best_, -np.inf)
        ch = np.zeros(best_.shape, dtype=np.int32)
        kmax = n_mol if i == 0 else min(n_mol, quanta // i)
        for k in range(kmax + 1):
            src = best_[:n_mol + 1 - k, :quanta + 1 - i * k] - lnf[k]
            dst = new[k:, i * k:]
            better = src > dst
            dst[better] = src[better]
            ch[k:, i * k:][better] = k
        best_, choice[i] = new, ch
    # trace back from (n_mol, quanta)
    pops = [0] * (quanta + 1)
    m, e = n_mol, quanta
    for i in [0] + list(range(1, quanta + 1)):
        k = int(choice[i][m, e])
        pops[i] = k
        m, e = m - k, e - i * k
    assert m == 0 and e == 0
    return pops


big = heaviest(BIG_N, BIG_Q)
assert heaviest(WE_N, WE_Q) == we[we_best]                  # the DP reproduces the enumeration
assert heaviest(WE_N, YT_Q) == yt[yt_best]
assert sum(big) == BIG_N and sum(i * n for i, n in enumerate(big)) == BIG_Q
add("s251-big-N", BIG_N)
add("s251-big-Q", BIG_Q)
def one_decimal(v):
    """sig() with as many figures as give one decimal place."""
    return sig(v, len(str(int(abs(v)))) + 1)


# predicted populations N e^(-i beta de)/sum from the printed e^(-beta de) and sum
big_b = []
for i in range(4):
    add(f"s251-big-n{i}", big[i])
    big_b.append(add(f"s251-big-b{i}", one_decimal(BIG_N * float(x_p) ** i / float(z_p))))
    assert sig(BIG_N * fr[i], len(str(int(BIG_N * fr[i]))) + 1) == big_b[i]   # same as unrounded
assert all(abs(big[i] - BIG_N * fr[i]) < 1.6 for i in range(8))
diffs = [abs(big[i] - float(big_b[i])) for i in range(4)]
add("s251-big-maxdiff", sig(max(diffs), 2))
assert max(diffs) == diffs[0]                                # the ground level, printed in full
add("s251-big-top", max(i for i, n in enumerate(big) if n > 0))

# ---------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------
# P1 (Math skill) Stirling against ln N!; inputs chosen for the item
P1_N = (10, 100, 1000)
P1_LIM = 1                                                    # percent
for k, n in enumerate(P1_N, start=1):
    ex = lgamma(n + 1)
    ap = n * log(n) - n
    exs, aps = one_decimal(ex), one_decimal(ap)               # one decimal each, as 7.2 prints
    add(f"s251-p1-n{k}", n)
    add(f"s251-p1-{n}-ex", exs)
    add(f"s251-p1-{n}-ap", aps)
    # percent error from the printed values (printed results follow from printed inputs), one
    # significant figure as 7.2 prints it, two where the leading digit is 1 (14, not 10)
    pct = 100 * (float(exs) - float(aps)) / float(exs)
    pcts = add(f"s251-p1-{n}-pct", sig(pct, 2 if str(sig(pct, 1)).lstrip("0.")[0] == "1" else 1))
    if n == 100:                                              # Section 7.2 prints this case
        assert str(n) == book_value("ch07_02", "s72-st-N")
        assert exs == book_value("ch07_02", "s72-st-exact")
        assert aps == book_value("ch07_02", "s72-st-approx")
        assert pcts == book_value("ch07_02", "s72-st-pct")
add("s251-p1-lim", P1_LIM)
n1 = next(n for n in range(2, 10000)
          if (lgamma(n + 1) - (n * log(n) - n)) / lgamma(n + 1) < P1_LIM / 100)
add("s251-p1-nmin", n1)
add("s251-p1-nmin-pct", sig(100 * (lgamma(n1 + 1) - (n1 * log(n1) - n1)) / lgamma(n1 + 1), 3))
add("s251-p1-nprev", n1 - 1)
add("s251-p1-nprev-pct", sig(100 * (lgamma(n1) - ((n1 - 1) * log(n1 - 1) - (n1 - 1))) / lgamma(n1), 3))

# P2 molecules adsorbed on the sites of a surface, sharing quanta (model)
P2_N, P2_Q = 10, 3
p2 = configurations(P2_N, P2_Q)
p2_w = [weight(p) for p in p2]
p2_tot = sum(p2_w)
assert p2_tot == comb(P2_Q + P2_N - 1, P2_Q)
assert pops_text(p2[0]) == "9, 0, 0, 1" and pops_text(p2[-1]) == "7, 3"
add("s251-p2-N", P2_N)
add("s251-p2-Q", P2_Q)
add("s251-p2-tot", p2_tot)
for i, (p, w) in enumerate(zip(p2, p2_w), start=1):
    add(f"s251-p2-c{i}", pops_text(p))
    add(f"s251-p2-w{i}", w)
    add(f"s251-p2-den{i}", r"\,".join(f"{n}!" for n in trim(p) if n > 0))
p2_best = max(range(len(p2)), key=lambda i: p2_w[i])
add("s251-p2-best", pops_text(p2[p2_best]))
add("s251-p2-best-w", p2_w[p2_best])
add("s251-p2-best-p", sig(p2_w[p2_best] / p2_tot, 3))
add("s251-p2-nconf", len(p2))

# hc/k_B and carbon's fine-structure levels (printed by 22.2 and 18.4; recomputed and checked)
hck_cmK = H * C / KB * 100                                   # cm K
hck = sig(hck_cmK, 5)
assert hck == book_value("ch22_02", "s222-c2"), hck
add("s251-hck", hck)
lev = {(e["term"], e["J"]): e["level"] for e in DATA["species"]["C"]["energy_levels_asd"]["value"]}
c1, c2 = sig(lev[("3P", "1")], 4), sig(lev[("3P", "2")], 4)
assert c1 == book_value("ch18_04", "s184-c-p1") and c2 == book_value("ch18_04", "s184-c-p2")
add("s251-c-p1", c1)
add("s251-c-p2", c2)
G = {J: 2 * J + 1 for J in (0, 1, 2)}                        # states per level, 2J + 1
for J, g in G.items():
    add(f"s251-c-g{J}", g)

# P3 carbon atoms: 3P1/3P0 at two temperatures (chosen for the item)
th1 = float(hck) * float(c1)                                 # from printed inputs, K
th1s = add("s251-p3-th", sig(th1, 4))                        # 23.63 K
P3_T = (20, 100)
add("s251-p3-Ta", P3_T[0])
add("s251-p3-Tb", P3_T[1])
for tag, T in zip("ab", P3_T):
    x = float(th1s) / T
    xs_ = add(f"s251-p3-x{tag}", sig(x, 3))
    ex_ = add(f"s251-p3-e{tag}", sig(math.exp(-float(xs_)), 3))
    add(f"s251-p3-r{tag}", sig(G[1] / G[0] * float(ex_), 3))
# (b) the ratio passes 1 where 3 e^(-theta/T) = 1, at T = theta/ln 3, where k_B T/gap = 1/ln 3
ln3 = add("s251-p3-ln3", sig(log(G[1] / G[0]), 4))           # 1.099
tx = add("s251-p3-Tx", sig(float(th1s) / float(ln3), 3))     # 21.5 K
add("s251-p3-kTgap", sig(1 / float(ln3), 2))                 # 0.91
assert sig(float(tx) / float(th1s), 2) == sig(1 / float(ln3), 2)
assert float(P3_T[0]) < float(tx) < float(P3_T[1])

# P4 carbon atoms: 3P2/3P0, equal populations, a ratio of 4, and the limit 5
th2 = float(hck) * float(c2)
th2s = add("s251-p4-th", sig(th2, 4))                        # 62.46 K
P4_R = 4                                                     # ratio chosen for part (b)
add("s251-p4-ratio", P4_R)
g20 = G[2] // G[0]
ln_a = add("s251-p4-ln5", sig(log(g20), 4))
add("s251-p4-Teq", sig(float(th2s) / float(ln_a), 3))
ln_b = add("s251-p4-ln54", sig(log(g20 / P4_R), 4))
add("s251-p4-T4", sig(float(th2s) / float(ln_b), 3))

# P5 laser: an inverted pair of equal degeneracy (ratio chosen for the item)
P5_R = 1.5
add("s251-p5-r", P5_R)
add("s251-p5-bde", sig(-log(P5_R), 3))                       # -0.405

# P6 three dice against two
triples = [(a, b, c) for a in range(1, 7) for b in range(1, 7) for c in range(1, 7)]
m3 = {}
for t in triples:
    m3[sum(t)] = m3.get(sum(t), 0) + 1
top3 = sorted(s for s in m3 if m3[s] == max(m3.values()))
assert len(top3) == 2
add("s251-p6-n", len(triples))                               # 216
add("s251-p6-lo", min(m3))
add("s251-p6-hi", max(m3))
add("s251-p6-nsums", len(m3))
add("s251-p6-top1", top3[0])
add("s251-p6-top2", top3[1])
add("s251-p6-top-w", m3[top3[0]])                            # 27
add("s251-p6-top-p", sig(m3[top3[0]] / len(triples), 3))     # 0.125
# the sum top3[0] as unordered sets of faces, each with its number of orders 3!/(repeats!)
sets = sorted({tuple(sorted(t, reverse=True)) for t in triples if sum(t) == top3[0]}, reverse=True)
parts_txt = []
total_orders = 0
for s_ in sets:
    reps = 1
    for f_ in set(s_):
        reps *= math.factorial(s_.count(f_))
    orders = math.factorial(3) // reps
    total_orders += orders
    parts_txt.append(f"{s_[0]}+{s_[1]}+{s_[2]} ({orders})")
assert total_orders == m3[top3[0]]
add("s251-p6-sets", ", ".join(parts_txt))
add("s251-p6-nsets", len(sets))
add("s251-p6-fact3", math.factorial(3))
add("s251-p6-fact3-2", math.factorial(3) // math.factorial(2))   # 3 orders when two faces agree

# P7 (new, editor): a solute molecule takes a chosen energy from the water around it; the
# water's entropy change, the factor on its count of microstates, and the population ratio
P7_DE_M, P7_DE_E, P7_T = 2.00, -20, 298                     # J and K, chosen for the item
# version 2 (PC-031, D24): the factor from the unrounded Delta S/k_B, 7.75e-3 -> 7.74e-3; k_B, Delta S
# and the exponent are printed with a guard digit (1.3806, 6.711, -4.861), so that each printed step
# reproduces the next
kb_m = sig(KB / 1e-23, 5)                                    # k_B at five figures, 1.3806
add("s251-p7-de-m", f"{P7_DE_M:.2f}")
add("s251-p7-de-e", P7_DE_E)
add("s251-p7-T", P7_T)
add("s251-kb-m", kb_m)
add("s251-kb-e", -23)
ds = -P7_DE_M * 10 ** P7_DE_E / P7_T
ds_m, ds_e = sci(ds, 4)                                      # -6.711 x 10^-23 J/K
add("s251-p7-ds-m", ds_m.lstrip("-"))
add("s251-p7-ds-e", ds_e)
dsk_full = ds / KB
dsk = add("s251-p7-dsk", sig(dsk_full, 4))                   # -4.861
assert sig(float(ds_m) * 10 ** int(ds_e) / (float(kb_m) * 1e-23), 4) == dsk
fac = math.exp(dsk_full)
fac_m, fac_e = sci(fac, 3)                                   # 7.74 x 10^-3
assert sci(math.exp(float(dsk)), 3) == (fac_m, fac_e)
add("s251-p7-fac-m", fac_m)
add("s251-p7-fac-e", fac_e)

# C1 a level of three states, and a shift of the zero of energy (gap chosen for the item)
C1_X, C1_G = 1.5, 3
add("s251-c1-x", sig(C1_X, 3))
add("s251-c1-g", C1_G)
e1 = add("s251-c1-e", sig(math.exp(-C1_X), 3))
r1 = add("s251-c1-r", sig(C1_G * float(e1), 3))
add("s251-c1-fu", sig(float(r1) / (1 + float(r1)), 3))
add("s251-c1-fl", sig(1 / (1 + float(r1)), 3))

# C2 three levels by direct substitution: N = 1000 molecules, 300 quanta (a model, chosen; 400
# gave ratios N1/N0 and N2/N1 that round differently at three figures from printed populations)
C2_N, C2_Q = 1000, 300
add("s251-c2-N", C2_N)
add("s251-c2-Q", C2_Q)
add("s251-c2-NmQ", C2_N - C2_Q)                               # N0 = (N - Q) + N2
# (N - Q + n2) n2 = (Q - 2 n2)^2  ->  3 n2^2 - (N - Q + 4Q) n2 + Q^2 = 0
qa, qb, qc = 3, -(C2_N - C2_Q + 4 * C2_Q), C2_Q ** 2
add("s251-c2-4Q", 4 * C2_Q)
add("s251-c2-qa", qa)
add("s251-c2-qb", -qb)                                        # 1900
add("s251-c2-qc", f"{qc:,}")                                  # 90,000: plain math only
disc = qb * qb - 4 * qa * qc
add("s251-c2-disc", f"{disc:,}")                              # plain math only
sq = add("s251-c2-sqrt", sig(math.sqrt(disc), 5))
n2 = (-qb - float(sq)) / (2 * qa)
n2_other = (-qb + float(sq)) / (2 * qa)
assert C2_Q - 2 * n2_other < 0                                # the other root is unphysical
add("s251-c2-n2other", sig(n2_other, 3))
n2s = add("s251-c2-n2", sig(n2, 4))
n1s = add("s251-c2-n1", sig(C2_Q - 2 * float(n2s), 4))
n0s = add("s251-c2-n0", sig(C2_N - C2_Q + float(n2s), 4))
xs2 = add("s251-c2-x", sig(float(n1s) / float(n0s), 3))
add("s251-c2-x2", sig(float(n2s) / float(n1s), 3))
assert sig(float(n1s) / float(n0s), 3) == sig(float(n2s) / float(n1s), 3)
# exact integer maximum by enumeration over n2
ex_best = max(range(0, C2_Q // 2 + 1),
              key=lambda k: ln_weight([C2_N - C2_Q + k, C2_Q - 2 * k, k]))
add("s251-c2-ex2", ex_best)
add("s251-c2-ex1", C2_Q - 2 * ex_best)
add("s251-c2-ex0", C2_N - C2_Q + ex_best)
assert abs(ex_best - n2) < 1
add("s251-c2-bde", sig(-log(float(xs2)), 3))
add("s251-c2-2a", 2 * qa)
add("s251-c2-maxdiff", sig(max(abs(C2_N - C2_Q + ex_best - float(n0s)),
                               abs(C2_Q - 2 * ex_best - float(n1s)),
                               abs(ex_best - float(n2s))), 2))

val.write()
print("ch25_01: %d values" % len(val.items))
