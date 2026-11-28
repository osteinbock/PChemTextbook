"""Section 18.3 The Pauli principle and the order of filling: every number, figure and answer.

Writer draft, 2026-11-14. Writes compute/out/ch18_03.tex (values for the text, the Worked example,
the table, the practice items, the challenges, the solutions, alt text and long description) and
figures/ch18_03_ie.{pdf,svg,csv} (measured first ionization energies of H to Kr).

Registry inputs
- atomic_data.ionization_energies_asd: first ionization energies (eV) and ground configurations of
  H-Kr, Rb, Ag, Cd, Cs, Au, Hg; the Li II row (first ionization of Li+).
- atomic_data.homonuclear_bond_lengths_cccbdb: r_e of Li2, Na2, K2, F2, Cl2, Br2, I2 (angstrom).
- species.CH4/NH3/H2O/HF bond lengths (CCCBDB, angstrom): the bond to hydrogen across period 2.
- species.Li.energy_levels_asd: the 2p 2P1/2 level above 2s (penetration, misconception box).
- standards.its90_fixed_points: Hg triple point (K).
- constants.alpha, E_h, e, h, c.

Choices
- Ionization energies print to three decimals, the interim rule for Part III (chapter editor,
  2026-11-15, flags C2 and C24), in the text, the CSV and the long description alike; ratios and
  derived quantities are computed from the printed values, so every printed step reproduces.
- Sizes in pm (registry stores angstrom; x 100 exactly). Bond lengths to 0.1 pm as stored (three
  decimals in angstrom); half bond lengths to 0.1 pm (half-up), in the table and the text alike
  (chapter editor, flag C17).
- Configurations: converted from ASD's '[Ar].3d5.4s' to LaTeX with upright subshell letters and an
  explicit superscript 1 ('[Ar]3d^5 4s^1'); plain-text Unicode forms for the CSV and alt text.
- The building-up order 1s 2s 2p 3s 3p 4s 3d 4p is applied to Z = 1-36 and compared with every
  stored ground configuration; the script asserts that exactly Cr and Cu differ. 5s and 4d are
  appended for silver (P18.1) only.
- Editor, 2026-11-15: decimals through the shared sig() (dp wraps it); parallel-spin counts derived
  from the configurations; C18.2 no longer recomputes 18.2's lithium Z_eff; zinc's melting point
  dropped (science flag S5).
- Chapter editor, 2026-11-15: E_h/2 printed as 13.606 eV, as in 18.1 and 18.2 (flag C3); the
  lithium 2s-2p gap as 1.848 eV, as in 18.2 (C4); C18.2 starts at potassium and cites 18.2's
  sodium item (C11); P18.2 asks for the n = 5 shell (C13).
- v/c of a 1s electron = Z alpha (hydrogen-like estimate); 1/alpha printed as 137 in the text and
  as 137.036 in the practice item and its solution.

Registry check (work/ch17/flags_registry.json, complete): N1-N5, N7-N10 concern values this script
does not read (spin moment sign, isotope shift, Li I source, Lyman A values, H I limit source,
Stern-Gerlach history). N3 (Li I primary source and "not critically evaluated") touches the one Li
level used here: the 2p-2s gap is printed to four significant figures (unc 0.10 cm-1 against
14904 cm-1), so the caveat does not affect it. N6: the isotope clause of the IE table does not
matter at three decimals. N11: the table's H2 row duplicates species.H2; H2 is not used. N12: half
the X2 single-bond length is used as the size measure down groups 1 and 17 (the packet's
definition); across period 2 the stored X-H bond lengths of CH4, NH3, H2O and HF serve as a hedged
proxy (option (b) of the packet); the CCCBDB diatomic X-H lengths that N12 suggests are not stored
and not used.
"""
import csv
import math
import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

val = Values("ch18_03")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, SLATE, SLATEB = "#782F40", "#2C2A29", "#565554"

SYMBOLS = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn "
           "Ga Ge As Se Br Kr").split()
EXTRA = {37: "Rb", 47: "Ag", 48: "Cd", 55: "Cs", 79: "Au", 80: "Hg"}


def dp(x, d):
    """x rounded half-up to d decimal places, through the shared sig() (editor, 2026-11-15)."""
    from decimal import Decimal
    return sig(x, Decimal(repr(float(x))).adjusted() + 1 + d)


WORDS = {2: "two", 4: "four", 6: "six", 7: "seven", 8: "eight"}


# ---------------------------------------------------------------- ionization energies
IE, CFG = {}, {}
for row in DATA["atomic_data"]["ionization_energies_asd"]["value"]:
    sym = SYMBOLS[row["Z"] - 1] if row["Z"] <= 36 else EXTRA[row["Z"]]
    if row["ion_charge"] == 0:
        IE[sym], CFG[sym] = row["IE"], row["ground_shells"]
    elif row["spectrum"] == "Li II":
        IE["Li+"] = row["IE"]
assert len([s for s in SYMBOLS if s in IE]) == 36


def ie(sym):
    """Printed ionization energy (three decimals) and the float of the printed value."""
    s = dp(IE[sym], 3)
    return s, float(s)


for sym in list(SYMBOLS) + list(EXTRA.values()) + ["Li+"]:
    key = "s183-ie-" + sym.replace("+", "plus").lower()
    val.add(key, ie(sym)[0])

# entry puzzle: Li+ against Li
val.add("s183-ratio-liplus-li", sig(ie("Li+")[1] / ie("Li")[1], 3))
# the fall from a noble gas to the next alkali metal (text: Ne to Na)
val.add("s183-ratio-ne-na", sig(ie("Ne")[1] / ie("Na")[1], 3))
# practice: Ar/K and Kr/Rb
val.add("s183-p4-ar-k", sig(ie("Ar")[1] / ie("K")[1], 3))
val.add("s183-p4-kr-rb", sig(ie("Kr")[1] / ie("Rb")[1], 3))
# the trend checks the text states
assert IE["B"] < IE["Be"] and IE["O"] < IE["N"] and IE["Al"] < IE["Mg"] and IE["S"] < IE["P"]
assert IE["Ga"] < IE["Zn"] and IE["Au"] > IE["Ag"] and IE["Hg"] > IE["Cd"]
for a, b in (("He", "Li"), ("Ne", "Na"), ("Ar", "K"), ("Kr", "Rb")):
    assert IE[a] / IE[b] > 3
# noble gases are the maxima of their periods, alkali metals the minima
periods = [SYMBOLS[0:2], SYMBOLS[2:10], SYMBOLS[10:18], SYMBOLS[18:36]]
for p in periods:
    assert max(p, key=IE.get) == p[-1]
    if len(p) > 2:
        assert min(p, key=IE.get) == p[0]
# the rise across period 2: Li to Ne (both printed above)

# ---------------------------------------------------------------- configurations
ORDER = [(1, "s"), (2, "s"), (2, "p"), (3, "s"), (3, "p"), (4, "s"), (3, "d"), (4, "p"),
         (5, "s"), (4, "d")]                     # 5s and 4d only for silver (P18.1)
CAP = {"s": 2, "p": 6, "d": 10, "f": 14}
CORES = {"[He]": "1s2", "[Ne]": "1s2.2s2.2p6", "[Ar]": "1s2.2s2.2p6.3s2.3p6"}
CORES["[Kr]"] = "[Ar].3d10.4s2.4p6"
CORES["[Xe]"] = "[Kr].4d10.5s2.5p6"


def parse(asd):
    """ASD configuration string -> {(n, letter): count}, cores expanded."""
    out = {}
    for part in asd.split("."):
        if part.startswith("["):
            out.update(parse(CORES[part]))
            continue
        m = re.fullmatch(r"(\d+)([spdf])(\d*)", part)
        out[(int(m.group(1)), m.group(2))] = int(m.group(3) or 1)
    return out


def building_up(Z):
    """Configuration of Z electrons filled in the order 1s 2s 2p 3s 3p 4s 3d 4p."""
    left, out = Z, {}
    for n, l in ORDER:
        if left == 0:
            break
        k = min(left, CAP[l])
        out[(n, l)] = k
        left -= k
    assert left == 0
    return out


def asd_string(conf, Z):
    """{(n, l): count} -> ASD-like string with the noble-gas core ASD uses."""
    core = "[Kr]" if Z > 36 else ("[Ar]" if Z > 18 else ("[Ne]" if Z > 10 else ""))
    core_set = parse(CORES[core]) if core else {}
    parts = [core] if core else []
    # ASD lists the subshells outside the core by n, then l (3d before 4s)
    keys = sorted((k for k in conf if k not in core_set), key=lambda k: (k[0], "spdf".index(k[1])))
    for k in keys:
        parts.append(f"{k[0]}{k[1]}{conf[k] if conf[k] != 1 else ''}")
    return ".".join(parts)


def latex_cfg(asd):
    out = []
    for part in asd.split("."):
        if part.startswith("["):
            out.append(r"[\mathrm{%s}]" % part[1:-1])
            continue
        m = re.fullmatch(r"(\d+)([spdf])(\d*)", part)
        out.append(r"%s\mathrm{%s}^{%s}" % (m.group(1), m.group(2), m.group(3) or "1"))
    return r"\,".join(out).replace(r"]\,", "]")


SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def plain_cfg(asd):
    out = []
    for part in asd.split("."):
        if part.startswith("["):
            out.append(part)
            continue
        m = re.fullmatch(r"(\d+)([spdf])(\d*)", part)
        out.append(m.group(1) + m.group(2) + (m.group(3) or "1").translate(SUP))
    return " ".join(out).replace("] ", "]")


mismatch = []
for Z, sym in enumerate(SYMBOLS, start=1):
    if parse(CFG[sym]) != building_up(Z):
        mismatch.append(sym)
assert mismatch == ["Cr", "Cu"], mismatch
val.add("s183-match", str(36 - len(mismatch)))
val.add("s183-zmax", "36")

for sym in ("He", "Li", "Be", "B", "C", "N", "O", "Ne", "Na", "Mg", "Al", "P", "S", "K", "Ca",
            "Sc", "Cr", "Fe", "Cu", "Zn", "Ga", "Kr"):
    val.add("s183-cfg-" + sym.lower(), latex_cfg(CFG[sym]))
for sym in ("Rb", "Ag", "Cd", "Au"):              # the fifth period and 4f (P18.1, P18.2)
    val.add("s183-cfg-" + sym.lower(), latex_cfg(CFG[sym]))
ZOF = {s: i for i, s in enumerate(SYMBOLS, start=1)}
ZOF.update({s: z for z, s in EXTRA.items()})
for sym in ("Cr", "Cu", "Fe", "S", "Ag"):
    Z = ZOF[sym]
    bu = asd_string(building_up(Z), Z)
    val.add("s183-bu-" + sym.lower(), latex_cfg(bu))
    val.add("s183-z-" + sym.lower(), str(Z))
assert asd_string(building_up(26), 26) == "[Ar].3d6.4s2" == CFG["Fe"]
assert parse(asd_string(building_up(16), 16)) == parse(CFG["S"])
# silver breaks the order as copper does: predicted [Kr]4d9 5s2, stored [Kr]4d10 5s
assert asd_string(building_up(47), 47) == "[Kr].4d9.5s2" and CFG["Ag"] == "[Kr].4d10.5s"


def unpaired(conf):
    """Number of electrons with parallel spins when each subshell spreads its electrons first."""
    return sum(CAP[l] // 2 - abs(k - CAP[l] // 2) for (n, l), k in conf.items())


# Cr: six parallel spins in [Ar]3d5 4s1, four in [Ar]3d4 4s2 (derived from the configurations)
n_cr_stored, n_cr_bu = unpaired(parse(CFG["Cr"])), unpaired(building_up(24))
assert (n_cr_stored, n_cr_bu) == (6, 4)
val.add("s183-cr-par-stored", WORDS[n_cr_stored])
val.add("s183-cr-par-bu", WORDS[n_cr_bu])

# shells, subshells and periods
for n in (1, 2, 3, 4):
    val.add(f"s183-shell-{n}", str(2 * n * n))
for l, letter in enumerate("spdf"):
    assert CAP[letter] == 2 * (2 * l + 1)
    val.add("s183-sub-" + letter, str(CAP[letter]))
period_len = [len(p) for p in periods]
assert period_len == [2, 8, 8, 18]
for i, n in enumerate(period_len, start=1):
    val.add(f"s183-period-{i}", WORDS.get(n, str(n)) if n < 10 else str(n))   # words below ten
assert CAP["s"] + CAP["d"] + CAP["p"] == period_len[3]
# P18.2: the n = 5 shell (5s, 5p, 5d, 5f, 5g hold 2 + 6 + 10 + 14 + 18; chapter editor, flag C13,
# because 17.2's practice item already counts the n = 4 shell) and the fifth period, Rb to Xe
CAP_G = 2 * (2 * 4 + 1)                          # l = 4
assert sum(CAP.values()) + CAP_G == 2 * 5 * 5
val.add("s183-sub-g", str(CAP_G))
val.add("s183-p2-n5", str(2 * 5 * 5))
val.add("s183-p2-5s4d5p", str(CAP["s"] + CAP["d"] + CAP["p"]))   # 5s, 4d, 5p: Rb to Xe
val.add("s183-p2-4f", str(CAP["f"]))
assert parse(CFG["Rb"]) == {**parse(CORES["[Kr]"]), (5, "s"): 1}
assert parse(CFG["Cd"])[(4, "d")] == 10 and parse(CFG["Au"])[(4, "f")] == 14

# ---------------------------------------------------------------- lithium 2s and 2p
H, C, E = const("h"), const("c"), const("e")
CM_TO_EV = H * C * 100 / E                       # eV per cm-1
li = {r["conf"] + r["J"]: r["level"] for r in species("Li", "energy_levels_asd")}
gap = li["1s2.2p1/2"] - li["1s2.2s1/2"]
val.add("s183-li-2s2p", sig(gap * CM_TO_EV, 4))       # 1.848 eV, as 18.2 prints it (flag C4)

# ---------------------------------------------------------------- sizes
bonds = {r["molecule"]: r["r_e"] for r in DATA["atomic_data"]["homonuclear_bond_lengths_cccbdb"]["value"]}
size_rows = []
for sym, mol, n in (("Li", "Li2", 2), ("Na", "Na2", 3), ("K", "K2", 4),
                    ("F", "F2", 2), ("Cl", "Cl2", 3), ("Br", "Br2", 4), ("I", "I2", 5)):
    r_pm = dp(bonds[mol] * 100, 1)                # stored to 0.001 angstrom = 0.1 pm
    half = dp(float(r_pm) / 2, 1)                 # half-up at 0.05 pm
    val.add(f"s183-tab-{sym.lower()}-n", str(n))
    val.add(f"s183-tab-{sym.lower()}-r", r_pm)
    val.add(f"s183-tab-{sym.lower()}-half", half)
    size_rows.append((sym, n, float(half)))
for g in (size_rows[:3], size_rows[3:]):
    assert all(a[2] < b[2] for a, b in zip(g, g[1:]))
# P18.5 (atomic size): Na2 and K2 bond lengths as printed in the table, halves, ratio, (4/3)^2
r_na, r_k = float(dp(bonds["Na2"] * 100, 1)), float(dp(bonds["K2"] * 100, 1))
h_na, h_k = float(dp(r_na / 2, 1)), float(dp(r_k / 2, 1))
val.add("s183-p7-ratio", sig(h_k / h_na, 3))
val.add("s183-p7-n2", sig((4 / 3) ** 2, 3))
assert float(sig(h_k / h_na, 3)) < (4 / 3) ** 2
hyd = {"C": species("CH4", "bond_length_CH_cccbdb"), "N": species("NH3", "bond_length_NH_cccbdb"),
       "O": species("H2O", "bond_length_OH_cccbdb"), "F": species("HF", "bond_length_HF_cccbdb")}
assert hyd["C"] > hyd["N"] > hyd["O"] > hyd["F"]
val.add("s183-ch", dp(hyd["C"] * 100, 1))
val.add("s183-hf", dp(hyd["F"] * 100, 1))

# ---------------------------------------------------------------- heavy atoms
inv_alpha = 1 / const("alpha")
val.add("s183-inv-alpha", sig(inv_alpha, 3))
val.add("s183-inv-alpha6", sig(inv_alpha, 6))
val.add("s183-z-hg", "80")
val.add("s183-vc-hg-text", sig(80 / float(sig(inv_alpha, 3)), 2))
assert sig(80 / inv_alpha, 2) == sig(80 / 137, 2)
its = {r["substance"]: r["T90"] for r in DATA["standards"]["its90_fixed_points"]["value"]}
val.add("s183-mp-hg", dp(its["Hg"], 1))
# practice: v/c for Cs, Au, Hg with 1/alpha = 137.036 as printed, and the Lorentz factor for Hg
ia6 = float(sig(inv_alpha, 6))
for sym, Z in (("cs", 55), ("au", 79), ("hg", 80)):
    val.add(f"s183-p6-z-{sym}", str(Z))
    val.add(f"s183-p6-vc-{sym}", sig(Z / ia6, 3))
x = float(sig(80 / ia6, 3))
val.add("s183-p6-x2", sig(x * x, 3))
val.add("s183-p6-1mx2", sig(1 - float(sig(x * x, 3)), 3))
val.add("s183-p6-root", sig(math.sqrt(float(sig(1 - float(sig(x * x, 3)), 3))), 3))
val.add("s183-p6-gamma", sig(1 / math.sqrt(1 - x * x), 3))
assert sig(1 / math.sqrt(1 - x * x), 3) == sig(1 / float(sig(math.sqrt(1 - x * x), 3)), 3)
val.add("s183-p6-pct", sig(100 * (1 / math.sqrt(1 - x * x) - 1), 2))

# ---------------------------------------------------------------- challenge: alkali Z_eff
EH_EV = const("E_h") / E
half_eh = float(sig(EH_EV / 2, 5))               # 13.606 eV, as 18.1 and 18.2 print it (C3)
val.add("s183-c2-half-eh", sig(EH_EV / 2, 5))
# (a) a constant effective charge: the ionization energy would fall as 1/n^2 from Li (n = 2)
# to Cs (n = 6); prediction from the printed lithium value
val.add("s183-c2-nfac", sig((2 / 6) ** 2, 3))
val.add("s183-c2-pred-cs", sig(ie("Li")[1] * float(sig((2 / 6) ** 2, 3)), 3))
assert float(sig(ie("Li")[1] * (2 / 6) ** 2, 3)) < ie("Cs")[1]
# (b) Z_eff from Section 18.2's formula for K to Cs; sodium's value is the answer of 18.2's
# practice item prc-ch18-hel-sodium (3 (5.139/13.606)^(1/2) = 1.84 there), recomputed here for
# the comparison in the solution only (lithium's value is 18.2's, not reprinted)
zeff = {}
for sym, n in (("Na", 3), ("K", 4), ("Rb", 5), ("Cs", 6)):
    s_ie, f_ie = ie(sym)
    ratio = f_ie / half_eh
    z = n * math.sqrt(float(sig(ratio, 3)))     # from the printed ratio
    zeff[sym] = z
    val.add(f"s183-c2-n-{sym.lower()}", str(n))
    val.add(f"s183-c2-ratio-{sym.lower()}", sig(ratio, 3))
    val.add(f"s183-c2-zeff-{sym.lower()}", sig(z, 3))
vals = [zeff[s] for s in ("Na", "K", "Rb", "Cs")]
assert all(a < b for a, b in zip(vals, vals[1:]))
# 18.2 computes sodium's value directly, 3 (IE/hcR)^(1/2); the printed answers must agree
assert sig(3 * math.sqrt(ie("Na")[1] / half_eh), 3) == sig(zeff["Na"], 3) == "1.84"

# ---------------------------------------------------------------- Figure 1
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
Zs = list(range(1, 37))
Es = [IE[s] for s in SYMBOLS]
NOBLE, ALKALI, DIPS = ("He", "Ne", "Ar", "Kr"), ("Li", "Na", "K"), ("B", "O", "Al", "S", "Ga")
fig, ax = plt.subplots(figsize=(3.25, 2.45))
ax.plot(Zs, Es, color=GARNET, lw=1.0, marker="o", ms=2.6, zorder=2)
for s in NOBLE:
    z = SYMBOLS.index(s) + 1
    ax.plot([z], [IE[s]], ls="none", marker="s", ms=5.0, mfc=GARNET, mec=GARNET, zorder=3)
    ax.annotate(s, (z, IE[s]), xytext=(0, 4), textcoords="offset points", ha="center",
                va="bottom")
for s in ALKALI + ("H",):
    z = SYMBOLS.index(s) + 1
    if s != "H":
        ax.plot([z], [IE[s]], ls="none", marker="v", ms=5.0, mfc="white", mec=GARNET, mew=1.0,
                zorder=3)
    ax.annotate(s, (z, IE[s]), xytext=(0, -5), textcoords="offset points", ha="center",
                va="top")
for s in DIPS:
    z = SYMBOLS.index(s) + 1
    ax.annotate(s, (z, IE[s]), xytext=(2.5, -4), textcoords="offset points", ha="left",
                va="top", color=SLATEB)
# the 3d metals, scandium to zinc (Z = 21-30): a thin bracket and a gray label below the curve
z_sc, z_zn = SYMBOLS.index("Sc") + 1, SYMBOLS.index("Zn") + 1
y_br = min(IE[s] for s in SYMBOLS[z_sc - 1:z_zn]) - 1.3
ax.plot([z_sc, z_sc, z_zn, z_zn], [y_br + 0.5, y_br, y_br, y_br + 0.5], color=SLATEB, lw=0.7)
ax.annotate("3d metals", ((z_sc + z_zn) / 2, y_br), xytext=(0, -2), textcoords="offset points",
            ha="center", va="top", color=SLATEB)
ax.set_xlim(0, 37)
ax.set_ylim(0, 27)
ax.set_xticks([2, 10, 18, 36], labels=["2", "10", "18", "36"])   # the noble gases
ax.set_xlabel(r"Atomic number, $Z$")
ax.set_ylabel(r"First ionization energy/eV")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch18_03_ie." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch18_03_ie.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Atomic number Z", "Element", "First ionization energy (eV)",
                "Ground configuration"])
    for z, s in enumerate(SYMBOLS, start=1):
        w.writerow([z, s, dp(IE[s], 3), plain_cfg(CFG[s])])

val.add("s183-fig-alt", (
    "Graph of the measured first ionization energy against atomic number from 1 to 36: a peak "
    "at each noble gas and a sharp drop to the next alkali metal."))
val.add("s183-fig-long", (
    "The horizontal axis shows the atomic number from 1 (hydrogen) to 36 (krypton), with ticks "
    "at the noble gases; the vertical axis shows the first ionization energy from 0 to 27 eV, "
    "measured except for hydrogen's calculated value. The joined points form four sawteeth. The "
    f"noble gases, filled squares, are the peaks: helium {ie('He')[0]} eV, neon {ie('Ne')[0]} eV, "
    f"argon {ie('Ar')[0]} eV and krypton {ie('Kr')[0]} eV. Each of the first three drops to an "
    "alkali metal, an open triangle: lithium "
    f"{ie('Li')[0]} eV, sodium {ie('Na')[0]} eV and potassium {ie('K')[0]} eV, the lowest "
    "value. Labeled dips interrupt the rise: boron "
    f"({ie('B')[0]} eV) below beryllium ({ie('Be')[0]} eV), oxygen ({ie('O')[0]} eV) below "
    f"nitrogen ({ie('N')[0]} eV), aluminum and sulfur in the next period, and gallium "
    f"({ie('Ga')[0]} eV) below zinc ({ie('Zn')[0]} eV). From scandium to zinc, the stretch "
    f"bracketed as the 3d metals, the values climb slowly, from {ie('Sc')[0]} eV, with small "
    "steps down."))
assert len(val.items[-2][1]) <= 150

val.write()
print("ch18_03: %d values" % len(val.items))
