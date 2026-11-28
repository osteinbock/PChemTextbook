"""Section 18.4 Labeling atomic states: term symbols and Hund's rules: every number, figure and answer.

Writer draft, 2026-11-14. Writes compute/out/ch18_04.tex (values for the text, the boxes, the
microstate table, the practice items, challenges and solutions, alt text and long descriptions)
and the figures figures/ch18_04_carbon.{pdf,svg,csv} (carbon's five measured levels) and
figures/ch18_04_helium.{pdf,svg,csv} (helium's singlet and triplet levels).

Registry inputs: species.C.energy_levels_asd, species.He.energy_levels_asd,
species.Hg.energy_levels_asd, species.Hg.resonance_lines_asd, species.Na.energy_levels_asd,
species.Na.d_lines_asd, atomic_data.ionization_energies_asd (ground levels of B-Ne),
constants h, c, e, k_B, mu_B, epsilon_0.

Conventions. Levels are stored in cm-1 above the ground level; energies in eV follow from
E = h c nu~ (nu~ in m-1) divided by e, never from a typed factor. Wavelengths computed from level
differences are vacuum wavelengths (lambda = 1/nu~); the stored line wavelengths keep their medium
(ASD: vacuum below 200 nm, standard air above). Where a printed step shows its inputs, the result
is computed from the inputs as printed (rounded), so the printed arithmetic closes.
Microstate counts come from an explicit enumeration of spin-orbitals (Pauli principle: no
spin-orbital twice; indistinguishable electrons: unordered sets), and the terms are found by
peeling off the largest M_L, M_S, exactly as the Worked example does.

Chosen values (not data, said so in the text): the distance of 100 pm for the magnetic estimate
in the misconception box; the temperatures 2500 K and 3000 K for the Boltzmann fractions.

Registry check (work/ch17/flags_registry.json), decisions for this section:
 N1 (sign of the spin moment in constants.mu_B.derive): only |mu_B| is used here, squared, so the
    sign convention does not enter.
 N4 (shell-row A values of hydrogen are averages): not used; the mercury A values used here are
    per line, and only their ratio is printed.
 N6 (He I levels refer to 4He, bracketed semi-empirical values; Hg I re-optimized by Kramida
    2010): no printed digit is affected. Excited-level differences carry uncertainties below
    1e-4 cm-1; the excitation energies printed in P18.6 carry about 0.0012 cm-1 from the ground
    level's uncertainty; neither reaches the printed 0.01 cm-1. The text calls helium's levels
    "tabulated" and names no source.

Editor, 2026-11-15: magnetic estimate to one figure and "more than 10^e times" (N6); the two
temperature ratios from the exponents (N5); fractions printed as percentages (T10); the helium
axis range from one tick list (N8). Small counts below ten are words in the prose (T1, N4); the
script still asserts each of them.
 N11 (atomic_data group): only the ground_level strings of B-Ne are read; unaffected.
 N2, N3, N5, N7-N10, N12 concern hydrogen, deuterium, lithium, Stern-Gerlach history and bond
    lengths, which this section does not read.
"""
import csv
import itertools
import math
import os
import sys
from fractions import Fraction

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

H, C, E, KB = const("h"), const("c"), const("e"), const("k_B")
MU_B, EPS0 = const("mu_B"), const("epsilon_0")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY, SLATE, SLATEB = ("#782F40", "#2E6DA4", "#946A00", "#1B3A5C",
                                            "#2C2A29", "#565554")

val = Values("ch18_04")


def ev(cm):
    """Energy in eV of a wavenumber in cm-1 (E = h c nu~ / e)."""
    return H * C * 100.0 * cm / E


def mant_exp(x, n=2):
    """(mantissa, exponent) strings of x in scientific notation with n significant figures."""
    ex = math.floor(math.log10(abs(x)))
    m = x / 10 ** ex
    ms = sig(m, n)
    if float(ms) >= 10:
        ex += 1
        ms = sig(x / 10 ** ex, n)
    return ms, str(ex)


def level(rows, conf, term, J):
    for r in rows:
        if r["conf"] == conf and r["term"] == term and r["J"] == J:
            return r["level"]
    raise KeyError((conf, term, J))


def f(s):
    return float(s)


# ---------------------------------------------------------------------------------------------
# Registry levels
CL = species("C", "energy_levels_asd")
c_p0 = level(CL, "2s2.2p2", "3P", "0")
c_p1 = level(CL, "2s2.2p2", "3P", "1")
c_p2 = level(CL, "2s2.2p2", "3P", "2")
c_1d = level(CL, "2s2.2p2", "1D", "2")
c_1s = level(CL, "2s2.2p2", "1S", "0")
assert c_p0 == 0.0 and c_p0 < c_p1 < c_p2 < c_1d < c_1s  # Hund's rules hold for carbon

HE = species("He", "energy_levels_asd")
he_g = level(HE, "1s2", "1S", "0")
he_3s = level(HE, "1s.2s", "3S", "1")
he_1s = level(HE, "1s.2s", "1S", "0")
he_3p2 = level(HE, "1s.2p", "3P*", "2")
he_3p1 = level(HE, "1s.2p", "3P*", "1")
he_3p0 = level(HE, "1s.2p", "3P*", "0")
he_1p = level(HE, "1s.2p", "1P*", "1")
assert he_3s < he_1s and he_3p1 < he_1p  # each triplet below its singlet

HG = species("Hg", "energy_levels_asd")
hg_p0 = level(HG, "5d10.6s.6p", "3P*", "0")
hg_p1 = level(HG, "5d10.6s.6p", "3P*", "1")
hg_p2 = level(HG, "5d10.6s.6p", "3P*", "2")
hg_1p = level(HG, "5d10.6s.6p", "1P*", "1")
HGL = species("Hg", "resonance_lines_asd")
hg_line_1p = [r for r in HGL if "1P*" in r["upper"]][0]
hg_line_3p = [r for r in HGL if "3P*" in r["upper"]][0]
assert hg_line_1p["medium"] == "vacuum" and hg_line_3p["medium"] == "air"

NA = species("Na", "energy_levels_asd")
na_p12 = level(NA, "2p6.3p", "2P*", "1/2")
na_p32 = level(NA, "2p6.3p", "2P*", "3/2")
NAD = species("Na", "d_lines_asd")
na_d2 = [r for r in NAD if "3/2" in r["upper"]][0]
na_d1 = [r for r in NAD if "1/2" in r["upper"].split("2P*")[1]][0]
assert na_d2["medium"] == "air" and na_d1["medium"] == "air"

# ---------------------------------------------------------------------------------------------
# Microstates and terms


def spin_orbitals(l):
    return [(ml, ms) for ml in range(l, -l - 1, -1) for ms in (Fraction(1, 2), Fraction(-1, 2))]


def microstates_equivalent(l, N):
    """All Pauli-allowed microstates of l^N (unordered sets of distinct spin-orbitals)."""
    return list(itertools.combinations(spin_orbitals(l), N))


def microstates_inequivalent(l1, l2):
    """Microstates of two electrons in different subshells (no Pauli restriction between them)."""
    return [(a, b) for a in spin_orbitals(l1) for b in spin_orbitals(l2)]


def table(states):
    t = {}
    for st in states:
        ML = sum(o[0] for o in st)
        MS = sum(o[1] for o in st)
        t[(ML, MS)] = t.get((ML, MS), 0) + 1
    return t


def terms_from_table(t):
    """Peel off terms: the largest M_L, then the largest M_S at that M_L, gives L and S."""
    t = dict(t)
    out = []
    while any(v > 0 for v in t.values()):
        ML = max(k[0] for k, v in t.items() if v > 0)
        MS = max(k[1] for k, v in t.items() if v > 0 and k[0] == ML)
        L, S = ML, MS
        out.append((L, S))
        for ml in range(-L, L + 1):
            for k in range(int(2 * S) + 1):
                ms = -S + k
                t[(ml, ms)] -= 1
                assert t[(ml, ms)] >= 0
    return out


LETTER = "SPDFGHI"

p2 = microstates_equivalent(1, 2)
assert len(p2) == math.comb(6, 2) == 15
t_p2 = table(p2)
terms_p2 = terms_from_table(t_p2)
assert terms_p2 == [(2, 0), (1, 1), (0, 0)]  # 1D, 3P, 1S in the order the example peels them
assert terms_from_table(table(microstates_equivalent(1, 4))) == terms_p2  # 2p4: the same terms

# Math note: 6!/(2!4!)
val.add("s184-mn-f6", str(math.factorial(6)))
val.add("s184-mn-f2", str(math.factorial(2)))
val.add("s184-mn-f4", str(math.factorial(4)))
val.add("s184-mn-den", str(math.factorial(2) * math.factorial(4)))
val.add("s184-n-p2", str(len(p2)))
val.add("s184-n-p-so", str(len(spin_orbitals(1))))           # 6 spin-orbitals in a p subshell

# Table: rows M_L = 2 ... -2, columns M_S = 1, 0, -1
KEYML = {2: "p2", 1: "p1", 0: "0", -1: "m1", -2: "m2"}
KEYMS = {Fraction(1): "p", Fraction(0): "0", Fraction(-1): "m"}
for ML, kml in KEYML.items():
    for MS, kms in KEYMS.items():
        val.add(f"s184-tab-{kml}-{kms}", str(t_p2.get((ML, MS), 0)))
assert t_p2[(2, 0)] == 1 and (2, 1) not in t_p2  # no 3D: it would need 1-alpha twice

# Worked example: states per term and per level
n_1d, n_3p, n_1s = 5 * 1, 3 * 3, 1 * 1
assert n_1d + n_3p + n_1s == len(p2)
val.add("s184-n-1d", str(n_1d))
val.add("s184-n-3p", str(n_3p))
val.add("s184-n-1s", str(n_1s))
val.add("s184-n-rem1", str(len(p2) - n_1d))
val.add("s184-n-3p2", str(2 * 2 + 1))
val.add("s184-n-3p1", str(2 * 1 + 1))
val.add("s184-n-3p0", str(2 * 0 + 1))
val.add("s184-n-levels", str(3 + 1 + 1))
val.add("s184-n-p4", str(math.comb(6, 4)))
# Counts the prose writes as words (editor, T1/N4): checked here instead of printed through \val.
assert len(spin_orbitals(1)) == 6 and len(spin_orbitals(0)) == 2     # "six", "two" spin-orbitals
assert (n_1d, n_3p, n_1s) == (5, 9, 1)                               # "five", "nine", "one"
assert [2 * J + 1 for J in (2, 1, 0)] == [5, 3, 1] and 3 + 1 + 1 == 5  # "five, three and one"; "five levels"
assert [2 * J + 1 for J in (3, 2, 1)] == [7, 5, 3]                   # 3D levels, "seven, five and three"
assert (t_p2[(0, Fraction(0))], t_p2[(1, Fraction(1))]) == (3, 1)    # the cells filled in the Answer
# vector model alone for two p electrons: L = 2,1,0 and S = 1,0, six terms, 36 states,
# as many as the 6 x 6 placements of two distinguishable electrons without the Pauli principle
assert len(microstates_inequivalent(1, 1)) == 36
val.add("s184-n-vec", str(sum((2 * L + 1) * (2 * S + 1) for L in (0, 1, 2) for S in (0, 1))))

# ---------------------------------------------------------------------------------------------
# Carbon's levels (entry, Hund's rules, Figure 1)
c_p1_s = sig(c_p1, 4)       # 16.42
c_p2_s = sig(c_p2, 4)       # 43.41
val.add("s184-c-p1", c_p1_s)
val.add("s184-c-p2", c_p2_s)
c_1d_s = sig(c_1d, 5)       # 10193
val.add("s184-c-1d-cm", c_1d_s)
val.add("s184-c-1d-ev", sig(ev(c_1d), 3))
val.add("s184-c-1s-ev", sig(ev(c_1s), 3))
# electrostatic splitting against the fine-structure spread, from the printed values
val.add("s184-c-ratio", sig(f(c_1d_s) / f(c_p2_s), 2))
# interval rule, from the printed levels
int10 = f(c_p1_s) - 0.0
int21 = f(c_p2_s) - f(c_p1_s)
val.add("s184-c-int10", f"{int10:.2f}")
val.add("s184-c-int21", f"{int21:.2f}")
val.add("s184-c-intratio", sig(int21 / int10, 3))
assert sig(int21 / int10, 3) == sig((c_p2 - c_p1) / (c_p1 - c_p0), 3)

# Mercury: the 3P spread against the singlet-triplet separation
hg_spread_s = sig(hg_p2 - hg_p0, 4)       # 6398
hg_st_s = sig(hg_1p - hg_p1, 5)           # 14656
val.add("s184-hg-spread", hg_spread_s)
val.add("s184-hg-st", hg_st_s)
# printed as percentages (editor, T10)
val.add("s184-hg-frac", sig(100 * f(hg_spread_s) / f(hg_st_s), 2))
val.add("s184-c-frac", sig(100 * f(c_p2_s) / f(c_1d_s), 2))

# ---------------------------------------------------------------------------------------------
# Misconception: magnetic dipole-dipole energy of two Bohr magnetons 100 pm apart (order of
# magnitude, mu_0 mu_B^2 / (4 pi r^3), mu_0 = 1/(epsilon_0 c^2) computed)
r_pm = 100
mu0 = 1.0 / (EPS0 * C ** 2)
E_mag = mu0 * MU_B ** 2 / (4 * math.pi * (r_pm * 1e-12) ** 3) / E      # eV
mm, me = mant_exp(E_mag, 1)      # an order-of-magnitude estimate: one figure (editor, N6)
val.add("s184-mag-r", str(r_pm))
val.add("s184-mag-E-m", mm)
val.add("s184-mag-E-e", me)
# the text says "more than 10^e times as much", e from the printed values (editor, N6)
ratio_mag = float(sig(ev(c_1d), 3)) / (float(mm) * 10 ** int(me))
re_ = str(math.floor(math.log10(ratio_mag)))
val.add("s184-mag-ratio-e", re_)
assert ratio_mag > 10 ** int(re_) and ratio_mag > 1e4
assert ev(c_1d) / E_mag > 10 ** int(re_)        # also true for the unrounded estimate

# ---------------------------------------------------------------------------------------------
# Helium: singlet-triplet separations, line wavelengths (vacuum, from the levels)
he_2s_cm = f"{he_1s - he_3s:.2f}"
he_2p_cm = f"{he_1p - he_3p1:.2f}"
val.add("s184-he-2s-cm", he_2s_cm)
val.add("s184-he-2p-cm", he_2p_cm)
# the prose gives the two separations in whole wavenumbers (D24, formatting.md section 7;
# version 2); the solution of P6 keeps the two decimals of the tabulated levels
val.add("s184-he-2s-cm-text", f"{he_1s - he_3s:.0f}")
val.add("s184-he-2p-cm-text", f"{he_1p - he_3p1:.0f}")
val.add("s184-he-2s-ev", sig(ev(f(he_2s_cm)), 3))
val.add("s184-he-2p-ev", sig(ev(f(he_2p_cm)), 3))
val.add("s184-he-3p-spread", sig(he_3p0 - he_3p2, 3))
lam = lambda cm: 1e7 / cm          # nm, vacuum
he_l1 = sig(lam(he_1p - he_g), 4)          # 1s2p 1P1 -> 1s2 1S0
he_l2 = sig(lam(he_1p - he_1s), 4)         # 1s2p 1P1 -> 1s2s 1S0
he_l3 = sig(lam(he_3p1 - he_3s), 4)        # 1s2p 3P -> 1s2s 3S1
val.add("s184-he-l1", he_l1)
val.add("s184-he-l2", he_l2)
val.add("s184-he-l3", he_l3)

# Mercury lines
val.add("s184-hg-air", sig(hg_line_3p["obs_wl"] / 10, 5))          # 253.65 nm, air
val.add("s184-hg-vac", sig(lam(hg_p1), 5))                          # 253.73 nm, vacuum
val.add("s184-hg-1p-vac", sig(hg_line_1p["obs_wl"] / 10, 5))        # 184.95 nm, vacuum
assert abs(lam(hg_1p) - hg_line_1p["obs_wl"] / 10) < 0.001
val.add("s184-hg-rate", sig(hg_line_1p["Aki"] / hg_line_3p["Aki"], 2))

# ---------------------------------------------------------------------------------------------
# In practice: sodium D lines and the Boltzmann fraction in a hot source
val.add("s184-na-d2", sig(na_d2["obs_wl"] / 10, 4))     # 589.0 nm, air
val.add("s184-na-d1", sig(na_d1["obs_wl"] / 10, 4))     # 589.6 nm, air
n_states_3p = (2 * Fraction(1, 2) + 1) + (2 * Fraction(3, 2) + 1)
n_states_3s = 2 * Fraction(1, 2) + 1
# average energy of the six 3p states (2 in 2P1/2, 4 in 2P3/2): 2.104 eV
na_E_s = sig(ev((2 * na_p12 + 4 * na_p32) / 6), 4)
val.add("s184-na-E", na_E_s)
val.add("s184-na-split-mev", sig(1000 * ev(na_p32 - na_p12), 2))
g_ratio = n_states_3p / n_states_3s
assert g_ratio == 3
val.add("s184-ip-states", str(int(g_ratio)))
T1, T2 = 2500, 3000
kT1_s = sig(KB * T1 / E, 4)
kT2_s = sig(KB * T2 / E, 4)
val.add("s184-ip-T1", str(T1))
val.add("s184-ip-T2", str(T2))
val.add("s184-ip-kT1", kT1_s)
val.add("s184-ip-kT2", kT2_s)
fr1 = 3 * math.exp(-f(na_E_s) / f(kT1_s))
fr2 = 3 * math.exp(-f(na_E_s) / f(kT2_s))
f1m, f1e = mant_exp(fr1, 2)
f2m, f2e = mant_exp(fr2, 2)
val.add("s184-ip-f1-m", f1m)
val.add("s184-ip-f1-e", f1e)
val.add("s184-ip-f2-m", f2m)
val.add("s184-ip-f2-e", f2e)
# ratio of the two fractions from the exponents, not from the two-figure mantissas (editor, N5)
ipx1 = sig(f(na_E_s) / f(kT1_s), 4)
ipx2 = sig(f(na_E_s) / f(kT2_s), 4)
val.add("s184-ip-ratio", sig(math.exp(f(ipx1) - f(ipx2)), 2))
assert sig(math.exp(f(ipx1) - f(ipx2)), 2) == sig(fr2 / fr1, 2)
# full calculation with both 3p levels agrees with the one-energy estimate to 2 figures
full1 = (2 * math.exp(-ev(na_p12) / (KB * T1 / E)) + 4 * math.exp(-ev(na_p32) / (KB * T1 / E))) / 2
assert abs(full1 / fr1 - 1) < 0.03, full1 / fr1
ground_pct = 100 / (1 + f(f2m) * 10 ** int(f2e))
val.add("s184-ip-ground", f"{math.floor(ground_pct * 10) / 10:.1f}")   # 99.9 percent (lower bound)

# ---------------------------------------------------------------------------------------------
# Practice items

# P1 counts: p3, d2, d5
val.add("s184-p1-f3", str(math.factorial(3)))
val.add("s184-p1-den3", str(math.factorial(3) ** 2))
val.add("s184-p1-p3", str(math.comb(6, 3)))
val.add("s184-p1-n-d", str(len(spin_orbitals(2))))
val.add("s184-p1-f10", str(math.factorial(10)))
val.add("s184-p1-f8", str(math.factorial(8)))
val.add("s184-p1-den2", str(math.factorial(2) * math.factorial(8)))
val.add("s184-p1-d2", str(math.comb(10, 2)))
val.add("s184-p1-f5", str(math.factorial(5)))
val.add("s184-p1-den5", str(math.factorial(5) ** 2))
val.add("s184-p1-d5", str(math.comb(10, 5)))
assert len(microstates_equivalent(2, 2)) == 45 and len(microstates_equivalent(1, 3)) == 20

# P2 ground levels of B, N, O, F by Hund's rules, checked against the registry
IE = DATA["atomic_data"]["ionization_energies_asd"]["value"]
stored = {r["element"]: r["ground_level"] for r in IE if r["ion_charge"] == 0}


def hund_ground(l, N):
    """Ground term of l^N by Hund's rules: (S, L, J) as Fractions."""
    best = None
    t = table(microstates_equivalent(l, N))
    terms = terms_from_table(t)
    S = max(s for (L, s) in terms)
    L = max(L for (L, s) in terms if s == S)
    nso = 2 * (2 * l + 1)
    if N < nso / 2:
        J = abs(L - S)
    elif N > nso / 2:
        J = L + S
    else:
        J = abs(L - S)  # half full: L = 0, a single J
    return S, L, J


def asd_string(S, L, J, odd):
    mult = int(2 * S + 1)
    js = str(J) if J.denominator == 1 else f"{J.numerator}/{J.denominator}"
    return f"{mult}{LETTER[L]}{'*' if odd else ''}" + (f"<{js}>" if True else "")


for el, N in [("Boron", 1), ("Carbon", 2), ("Nitrogen", 3), ("Oxygen", 4), ("Fluorine", 5),
              ("Neon", 6)]:
    S, L, J = hund_ground(1, N)
    odd = N % 2 == 1
    want = asd_string(S, L, J, odd)
    got = stored[el].replace("<", "").replace(">", "")
    assert want.replace("<", "").replace(">", "") == got, (el, want, stored[el])

# P3: J values and states of 4S and 3D
val.add("s184-p3-4s-n", str(4 * 1))
val.add("s184-p3-3d3", str(2 * 3 + 1))
val.add("s184-p3-3d2", str(2 * 2 + 1))
val.add("s184-p3-3d1", str(2 * 1 + 1))
val.add("s184-p3-3d-n", str(3 * 5))

# P5: carbon 1D2 -> 3P2, vacuum wavelength from the printed levels
p5_d = f"{c_1d:.2f}"
p5_diff = f(p5_d) - f(c_p2_s)
val.add("s184-p5-d", p5_d)
val.add("s184-p5-diff", f"{p5_diff:.2f}")
val.add("s184-p5-lam", sig(lam(round(p5_diff, 2)), 4))

# P6: helium separations in eV with the printed conversion
cm_per_ev = E / (H * C * 100.0)          # 8065.54 cm-1 per eV
cpe = sig(cm_per_ev, 6)
val.add("s184-ev-cm", cpe)
val.add("s184-p6-3s", f"{he_3s:.2f}")
val.add("s184-p6-1s", f"{he_1s:.2f}")
val.add("s184-p6-3p1", f"{he_3p1:.2f}")
val.add("s184-p6-1p", f"{he_1p:.2f}")
assert f"{f(f'{he_1s:.2f}') - f(f'{he_3s:.2f}'):.2f}" == he_2s_cm
assert f"{f(f'{he_1p:.2f}') - f(f'{he_3p1:.2f}'):.2f}" == he_2p_cm
e2s = f(he_2s_cm) / f(cpe)
e2p = f(he_2p_cm) / f(cpe)
assert sig(e2s, 3) == sig(ev(f(he_2s_cm)), 3) and sig(e2p, 3) == sig(ev(f(he_2p_cm)), 3)
val.add("s184-p6-ratio", sig(f(sig(e2s, 3)) / f(sig(e2p, 3)), 2))

# P7: 1s2s and 1s2p microstates
n1s2s = len(microstates_inequivalent(0, 0))
n1s2p = len(microstates_inequivalent(0, 1))
assert terms_from_table(table(microstates_inequivalent(0, 0))) == [(0, 1), (0, 0)]
assert terms_from_table(table(microstates_inequivalent(0, 1))) == [(1, 1), (1, 0)]
val.add("s184-p7-2s", str(n1s2s))
val.add("s184-p7-2p", str(n1s2p))
val.add("s184-p7-3s", str(3))
val.add("s184-p7-1s", str(1))
val.add("s184-p7-3p", str(9))
val.add("s184-p7-1p", str(3))
val.add("s184-p7-so-s", str(len(spin_orbitals(0))))

# ---------------------------------------------------------------------------------------------
# Challenges

# C1: 2p3p, 36 microstates, six terms
st23 = microstates_inequivalent(1, 1)
t23 = table(st23)
terms23 = terms_from_table(t23)
assert sorted(terms23) == sorted([(L, S) for L in (2, 1, 0) for S in (Fraction(1), Fraction(0))])
val.add("s184-c1-n", str(len(st23)))
for ML, kml in KEYML.items():
    for MS, kms in KEYMS.items():
        val.add(f"s184-c1-{kml}-{kms}", str(t23.get((ML, MS), 0)))
for (L, S) in terms23:
    val.add(f"s184-c1-n-{int(2 * S + 1)}{LETTER[L]}", str(int((2 * L + 1) * (2 * S + 1))))

# C2: interval rule, carbon and mercury
pred21 = 2 * int10
val.add("s184-c2-pred21", f"{pred21:.2f}")
val.add("s184-c2-predp2", f"{int10 + pred21:.2f}")
val.add("s184-c2-dev", sig((int10 + pred21 - f(c_p2_s)) / f(c_p2_s) * 100, 2))
hg0, hg1, hg2 = f"{hg_p0:.2f}", f"{hg_p1:.2f}", f"{hg_p2:.2f}"
val.add("s184-c2-hg0", hg0)
val.add("s184-c2-hg1", hg1)
val.add("s184-c2-hg2", hg2)
hgi10 = f(hg1) - f(hg0)
hgi21 = f(hg2) - f(hg1)
val.add("s184-c2-hgi10", f"{hgi10:.2f}")
val.add("s184-c2-hgi21", f"{hgi21:.2f}")
val.add("s184-c2-hgratio", sig(hgi21 / hgi10, 3))

# C3: Boltzmann fraction of mercury atoms in 6s6p 3P1 (three states against one)
hg1_ev = sig(f(hg1) / f(cpe), 4)
val.add("s184-c3-E", hg1_ev)
c3a = 3 * math.exp(-f(hg1_ev) / f(kT1_s))
c3b = 3 * math.exp(-f(hg1_ev) / f(kT2_s))
am, ae = mant_exp(c3a, 2)
bm, be = mant_exp(c3b, 2)
val.add("s184-c3-x1", sig(f(hg1_ev) / f(kT1_s), 4))
val.add("s184-c3-x2", sig(f(hg1_ev) / f(kT2_s), 4))
val.add("s184-c3-f1-m", am)
val.add("s184-c3-f1-e", ae)
val.add("s184-c3-f2-m", bm)
val.add("s184-c3-f2-e", be)
# from the printed exponents, as the solution writes it (editor, N5)
c3x1 = sig(f(hg1_ev) / f(kT1_s), 4)
c3x2 = sig(f(hg1_ev) / f(kT2_s), 4)
val.add("s184-c3-ratio", sig(math.exp(f(c3x1) - f(c3x2)), 2))
assert sig(math.exp(f(c3x1) - f(c3x2)), 2) == sig(c3b / c3a, 2)
nrm, nre = mant_exp((f(f1m) * 10 ** int(f1e)) / (f(am) * 10 ** int(ae)), 1)
val.add("s184-c3-na-ratio-m", nrm)
val.add("s184-c3-na-ratio-e", nre)
val.add("s184-ip-x1", sig(f(na_E_s) / f(kT1_s), 4))
val.add("s184-ip-x2", sig(f(na_E_s) / f(kT2_s), 4))

# ---------------------------------------------------------------------------------------------
# Figures
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})


def uterm(term, J):
    """Term symbol in Unicode for CSV tables: '3P', '1' -> '³P₁'."""
    sup = {"1": "¹", "2": "²", "3": "³"}
    sub = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
    return sup[term[0]] + term[1] + J.translate(sub)


def tsym(mult, letter, J=None):
    if J is None:
        return r"$^{%s}\mathrm{%s}$" % (mult, letter)
    return r"$^{%s}\mathrm{%s}_{%s}$" % (mult, letter, J)


# Figure 1: carbon
lv = [("3P", "0", c_p0, 1), ("3P", "1", c_p1, 3), ("3P", "2", c_p2, 5), ("1D", "2", c_1d, 5),
      ("1S", "0", c_1s, 1)]
nst = sum(x[3] for x in lv)
assert nst == 15
centroid = sum(x[2] * x[3] for x in lv) / nst
c3p = (c_p0 * 1 + c_p1 * 3 + c_p2 * 5) / 9
MAG = 100
y_conf = ev(centroid)
y_terms = {"3P": ev(c3p), "1D": ev(c_1d), "1S": ev(c_1s)}

fig, ax = plt.subplots(figsize=(3.25, 2.85))
xc = (0.05, 0.80)
xt = (1.30, 2.05)
xf = (2.65, 3.20)
ax.plot(xc, [y_conf] * 2, color=GARNET, lw=1.6, solid_capstyle="butt")
# configurations in the chapter's one form: superscripts, explicit 1, thin space (flag C16)
ax.text(sum(xc) / 2, y_conf + 0.08, r"2s$^{2}\,$2p$^{2}$", ha="center", va="bottom", color=SLATE)
for k, (name, y) in enumerate(y_terms.items()):
    ax.plot(xt, [y, y], color=GARNET, lw=1.6, solid_capstyle="butt")
    ax.plot([xc[1], xt[0]], [y_conf, y], color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
    ax.text(xt[1] - 0.02, y + 0.07, tsym(name[0], name[1]), ha="right", va="bottom", color=SLATE)
for name, J, cm, g in lv:
    if name != "3P":
        continue
    y = ev(cm) * MAG
    ax.plot(xf, [y, y], color=BLUE, lw=1.6, solid_capstyle="butt")
    ax.plot([xt[1], xf[0]], [y_terms["3P"], y], color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
    lab = tsym("3", "P", J) + "  " + (sig(cm, 4) + r" cm$^{-1}$" if cm else "0")
    ax.text(xf[1] + 0.06, y, lab, ha="left", va="center", color=BLUE)
ax.text(sum(xf) / 2, ev(c_p2) * MAG + 0.12, "×%d" % MAG, ha="center", va="bottom",
        color=BLUE)
ax.set_xlim(0, 4.6)
ax.set_ylim(-0.12, 3.0)
ax.set_xticks([])
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["bottom"].set_visible(False)
ax.set_ylabel(r"Energy above the ground level, $E$/eV")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch18_04_carbon." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch18_04_carbon.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Level", "Energy/cm-1", "Energy/eV", "States"])
    for name, J, cm, g in lv:
        w.writerow([uterm(name, J), f"{cm:.2f}", f"{ev(cm):.4f}", g])

val.add("s184-fig1-mag", str(MAG))
val.add("s184-fig1-conf-ev", sig(y_conf, 2))
val.add("s184-fig1-alt", (
    "Energy-level diagram of carbon: the 2s² 2p² configuration splits into the terms ³P, ¹D and "
    "¹S, and ³P splits into three closely spaced levels."))
val.add("s184-fig1-long", (
    "The vertical axis gives the energy above the ground level in electronvolts, from 0 to 3. In "
    "the left column a single line stands for the configuration 2s² 2p², drawn at the average "
    f"energy of its {nst} states, {sig(y_conf, 2)} eV. Dotted lines fan out from it to three "
    f"terms in the middle column: ³P at the bottom, essentially at 0 eV, ¹D at "
    f"{sig(ev(c_1d), 3)} eV and ¹S at {sig(ev(c_1s), 3)} eV. From ³P a second fan leads to the "
    f"right column, which shows the three levels of the ³P term on a scale magnified {MAG} "
    f"times: ³P₀ at 0, ³P₁ at {c_p1_s} cm⁻¹ and ³P₂ at {c_p2_s} cm⁻¹. The lowest level of all is "
    "³P₀."))

# Figure 2: helium, broken energy axis
OFF = 18.5          # eV removed from the excited levels so that they fit above the ground level
TICKS = (19.5, 20.0, 20.5, 21.0, 21.5)   # eV ticks above the break; caption and long description
                                         # take their range from here (editor, N8)
TLO, THI = f"{TICKS[0]:.1f}", f"{TICKS[-1]:.1f}"
def yh(cm):
    e_ = ev(cm)
    return e_ if e_ < 1 else e_ - OFF


fig, ax = plt.subplots(figsize=(3.25, 2.7))
xs_full = (0.10, 1.00)
xs_2s = (0.45, 1.00)
xt_ = (2.05, 2.95)
C1S2S, C1S2P = r"1s$^{1}\,$2s$^{1}$", r"1s$^{1}\,$2p$^{1}$"
lvls = [("singlet", "1s$^{2}$", "1", "S", "0", he_g, xs_full),
        ("singlet", C1S2S, "1", "S", "0", he_1s, xs_2s),
        ("singlet", C1S2P, "1", "P", "1", he_1p, xs_full),
        ("triplet", C1S2S, "3", "S", "1", he_3s, xt_),
        ("triplet", C1S2P, "3", "P", "2,1,0", he_3p1, xt_)]
for fam, conf, mult, let, J, cm, xr in lvls:
    col = GARNET if fam == "singlet" else BLUE
    ax.plot(xr, [yh(cm)] * 2, color=col, lw=1.6, solid_capstyle="butt")
    ax.text(xr[1] + 0.05, yh(cm), conf + " " + tsym(mult, let, J), ha="left", va="center",
            color=SLATE)


def arrow(x, cm_hi, cm_lo, col, ls):
    ax.annotate("", xy=(x, yh(cm_lo) + 0.02), xytext=(x, yh(cm_hi) - 0.02),
                arrowprops=dict(arrowstyle="-|>", color=col, lw=1.0, linestyle=ls,
                                mutation_scale=7, shrinkA=0, shrinkB=0))


arrow(0.25, he_1p, he_g, GARNET, "-")
arrow(0.72, he_1p, he_1s, GARNET, "-")
arrow(2.45, he_3p1, he_3s, BLUE, (0, (5, 2)))
ax.text(0.30, 0.45, he_l1 + " nm", ha="left", va="center", color=GARNET)
ax.text(0.77, (yh(he_1p) + yh(he_1s)) / 2, he_l2 + " nm", ha="left", va="center", color=GARNET)
ax.text(2.50, (yh(he_3p1) + yh(he_3s)) / 2, he_l3 + " nm", ha="left", va="center", color=BLUE)
ax.text(0.55, 3.08, "Singlets", ha="center", va="bottom", color=GARNET)
ax.text(2.50, 3.08, "Triplets", ha="center", va="bottom", color=BLUE)
ax.set_xlim(-0.05, 4.0)
ax.set_ylim(-0.15, 3.3)
ax.set_xticks([])
ax.set_yticks([])
for s in ("top", "right", "bottom", "left"):
    ax.spines[s].set_visible(False)
# left axis drawn by hand in two pieces with a break
xa = -0.05
ax.plot([xa, xa], [-0.15, 0.55], color=SLATE, lw=0.7, clip_on=False)
ax.plot([xa, xa], [0.85, 3.3], color=SLATE, lw=0.7, clip_on=False)
for yb in (0.55, 0.85):
    ax.plot([xa - 0.06, xa + 0.06], [yb - 0.04, yb + 0.04], color=SLATE, lw=0.7, clip_on=False)
ticks = [(0.0, "0")] + [(v - OFF, f"{v:.1f}") for v in TICKS]
for y, labt in ticks:
    ax.plot([xa, xa + 0.06], [y, y], color=SLATE, lw=0.7, clip_on=False)
    ax.text(xa - 0.06, y, labt, ha="right", va="center", color=SLATE)
ax.text(xa - 0.55, 1.6, r"Energy above the ground level, $E$/eV", rotation=90, ha="center",
        va="center", color=SLATE)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch18_04_helium." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch18_04_helium.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Level", "Energy/cm-1", "Energy/eV"])
    for fam, conf, term, J, cm in [("singlet", "1s²", "1S", "0", he_g),
                                   ("singlet", "1s¹ 2s¹", "1S", "0", he_1s),
                                   ("singlet", "1s¹ 2p¹", "1P", "1", he_1p),
                                   ("triplet", "1s¹ 2s¹", "3S", "1", he_3s),
                                   ("triplet", "1s¹ 2p¹", "3P", "2", he_3p2),
                                   ("triplet", "1s¹ 2p¹", "3P", "1", he_3p1),
                                   ("triplet", "1s¹ 2p¹", "3P", "0", he_3p0)]:
        w.writerow([f"{conf} {uterm(term, J)}", f"{cm:.2f}",
                    f"{ev(cm):.4f}"])

val.add("s184-fig2-alt", (
    "Energy-level diagram of helium: singlet and triplet levels in two columns, each triplet "
    "below its singlet, with lines drawn only within each column."))
val.add("s184-fig2-long", (
    "The vertical axis gives the energy above the ground level in electronvolts; it is broken "
    f"between 0 and {TLO} eV and runs from {TLO} to {THI} eV above the break. The left column holds "
    "the singlet levels: the ground level 1s² ¹S₀ at 0, 1s¹ 2s¹ ¹S₀ at "
    f"{sig(ev(he_1s), 4)} eV and 1s¹ 2p¹ ¹P₁ at {sig(ev(he_1p), 4)} eV. The right column holds the "
    f"triplet levels: 1s¹ 2s¹ ³S₁ at {sig(ev(he_3s), 4)} eV and 1s¹ 2p¹ ³P at "
    f"{sig(ev(he_3p1), 4)} eV. "
    "Each triplet level lies below the singlet level of the same configuration. Solid arrows in "
    f"the singlet column run from 1s¹ 2p¹ ¹P₁ to the ground level ({he_l1} nm) and to 1s¹ 2s¹ ¹S₀ "
    f"({he_l2} nm); a dashed arrow in the triplet column runs from 1s¹ 2p¹ ³P to 1s¹ 2s¹ ³S₁ "
    f"({he_l3} nm). No arrow joins the two columns."))
val.add("s184-fig2-off-lo", TLO)
val.add("s184-fig2-off-hi", THI)

val.write()
print("C: 1D %.4f eV, 1S %.4f eV, ratio int %.4f; mag %.3g eV; Na f1 %.3g f2 %.3g; Hg f %.3g %.3g"
      % (ev(c_1d), ev(c_1s), (c_p2 - c_p1) / c_p1, E_mag, fr1, fr2, c3a, c3b))
print("He lines", he_l1, he_l2, he_l3, "centroid", centroid, ev(centroid))
