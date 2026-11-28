"""Section 20.1 Two views of the same bonds: hybrids and delocalized orbitals.

Every number of the section, its practice items, challenges and solutions; Figure 1 (water's four
measured valence levels, matplotlib, with CSV) and the values file of Figure 2 (the schematic
Walsh diagram, TikZ, figures/src/ch20_01_walsh.tex).

Writes compute/out/ch20_01.tex (\\opchemsetval lines), figures/ch20_01_levels.{pdf,svg,csv} and
figures/src/ch20_01_values.tex.

Registry values used (registry/data.json):
  species.H2O.photoelectron_vertical_be_pohl   water's four vertical valence ionization energies
      (Pohl et al. 2019, secondary statements to 0.1 eV). Numbers flag N8 (registry check,
      work/ch19/flags_registry.json): the source prints the ion state of the 1b1 hole as "X 2A1",
      a misprint (a b1 hole gives 2B1). Handled here by printing no ion-state label at all: the
      bands are labeled by orbital only, and the script never reads the "ion_state" field.
  species.H2O.bond_angle_HOH_cccbdb, species.NH3.bond_angle_HNH_cccbdb,
  species.H2S.bond_angle_HSH_cccbdb, species.CH4.bond_angle_HCH_cccbdb   measured bond angles
  species.O/H/H2O.dHf_298_g   the mean O-H bond enthalpy of Section 3.2, recomputed here the way
      that section computes it (every formation enthalpy rounded to 0.1 kJ/mol first)
  constants.e, constants.N_A, constants.k_B, standards.T_conventional

The other registry findings (N1-N7, N9, N10) concern values this section does not use.

Precision. Ionization energies are printed as stored (0.1 eV), and differences of them keep one
decimal. Bond angles are printed to 0.01 degree, as the CCCBDB lists H2S and NH3; water's
104.4776 degrees is rounded to the same 0.01. Every cosine and s share in the text is computed
from the printed angle, so a student who works from the printed angle gets the printed result:
cosines to four significant figures, s shares to three.
"""
import csv
import math
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(os.path.join(FIG, "src"), exist_ok=True)
GARNET, STEEL, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch20_01")


def r(x, nd):
    """x rounded half-up to nd decimals (float)."""
    q = Decimal(1).scaleb(-nd)
    return float(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def fx(x, nd):
    """x with exactly nd decimals, signed, as text."""
    return f"{r(x, nd):.{nd}f}"


def mag(text):
    """drop a leading minus sign (the sign is written in the TeX source)"""
    return text[1:] if text.startswith("-") else text


# ---------------------------------------------------------------------------------------------
# Water's photoelectron spectrum (Table 1, Figure 1, the lead)
# ---------------------------------------------------------------------------------------------
pes = {row["orbital"]: row["E_vertical"] for row in species("H2O", "photoelectron_vertical_be_pohl")}
ORDER = ["1b1", "3a1", "1b2", "2a1"]
assert list(pes) == ORDER and all(pes[a] < pes[b] for a, b in zip(ORDER, ORDER[1:]))
for k in ORDER:
    val.add(f"s201-I-{k}", fx(pes[k], 1))
gap = r(pes["3a1"] - pes["1b1"], 1)                     # the two lone-pair levels, eV
val.add("s201-gap", fx(gap, 1))
val.add("s201-gap-b2a1", fx(pes["1b2"] - pes["3a1"], 1))
val.add("s201-span", fx(pes["2a1"] - pes["1b1"], 1))    # from the HOMO to the deepest valence level

e, NA, kB = const("e"), const("N_A"), const("k_B")
eV_kJ = e * NA / 1000                                   # kJ/mol per eV, 96.485 (exact constants)
eV_kJ_p = r(eV_kJ, 3)                                   # printed 96.485, as elsewhere in the book
val.add("s201-evkj", fx(eV_kJ, 3))
gap_kJ = gap * eV_kJ_p                                  # from the printed inputs
val.add("s201-gap-kj", sig(gap_kJ / 100, 2) + "e2")    # two figures, like the 2.2 eV it comes from
# the lead's yardstick (chapter editor, flag C27): the wavelength of a photon with the energy of the
# printed 2.2 eV gap, lambda = hc/E (Section 0.1's photon relation, per photon), two figures
lam_gap_nm = const("h") * const("c") / (gap * e) * 1e9
assert 495 < lam_gap_nm < 570, lam_gap_nm             # green light
val.add("s201-gap-nm", sig(lam_gap_nm, 2))
# Practice item: the gap between the in-plane lone-pair level 3a1 and the main O-H bonding level
# 1b2 (the lead already converts the 1b1-3a1 gap, so the item uses this one)
gap2 = r(pes["1b2"] - pes["3a1"], 1)
gap2_kJ = gap2 * eV_kJ_p                                # from the printed inputs
val.add("s201-gap2-kj-full", fx(gap2_kJ, 1))            # the product before rounding (solution)
val.add("s201-gap2-kj", sig(gap2_kJ / 100, 2) + "e2")  # two figures, like the 3.8 eV difference

# the mean O-H bond enthalpy of water, recomputed as Section 3.2 computes it
f1 = lambda x: r(x, 1)                                  # noqa: E731
at_h2o = f1(f1(species("O", "dHf_298_g")) + 2 * f1(species("H", "dHf_298_g"))
            - f1(species("H2O", "dHf_298_g")))
b_OH = at_h2o / 2
val.add("s201-bOH", fx(b_OH, 1))
ratio_bond = (r(gap_kJ, -1)) / r(b_OH, 1)              # 210/463.5, for "nearly half"
assert 0.40 < ratio_bond < 0.5, ratio_bond
# transferable bonds: the mean C-H bond enthalpy of methane against that of the larger alkanes,
# recomputed as Section 3.2 computes it (atomization enthalpies from the rounded table)
F32 = {k: f1(species(k, "dHf_298_g")) for k in ("C", "H", "CH4", "C2H6", "C3H8")}
at_ch4 = f1(F32["C"] + 4 * F32["H"] - F32["CH4"])
at_c2h6 = f1(2 * F32["C"] + 6 * F32["H"] - F32["C2H6"])
at_c3h8 = f1(3 * F32["C"] + 8 * F32["H"] - F32["C3H8"])
inc = f1(at_c3h8 - at_c2h6)                             # one CH2 group: 2 C-H + 1 C-C
b_CH_me = at_ch4 / 4
b_CH_alk = (at_c2h6 - inc) / 4
val.add("s201-bCH-me", fx(b_CH_me, 1))
val.add("s201-bCH-alk", fx(b_CH_alk, 1))
val.add("s201-bCH-spread", fx(b_CH_me - b_CH_alk, 1))

# Practice item: the 1b2-3a1 gap against thermal energy at 298.15 K (k_B T printed as 0.0257 eV,
# as in Sections 13.3, 15.1 and 19.3)
T = DATA["standards"]["T_conventional"]["value"]
kT_eV = kB * T / e
kT_eV_p = float(sig(kT_eV, 3))
val.add("s201-T", f"{T:.0f}")   # 298 K, room temperature (D24); kT stays from 298.15 K
val.add("s201-kT", sig(kT_eV, 3))
val.add("s201-gap2-kT", sig(gap2 / kT_eV_p / 100, 2) + "e2")

# ---------------------------------------------------------------------------------------------
# Hybrids of any proportion: cos(theta) = -f_s / (1 - f_s), f_s = -cos(theta) / (1 - cos(theta))
# ---------------------------------------------------------------------------------------------
def share_from_angle(theta_deg):
    c = math.cos(math.radians(theta_deg))
    return c, -c / (1 - c)


def angle_from_share(fs):
    return math.degrees(math.acos(-fs / (1 - fs)))


ANG = {"h2o": species("H2O", "bond_angle_HOH_cccbdb"), "nh3": species("NH3", "bond_angle_HNH_cccbdb"),
       "h2s": species("H2S", "bond_angle_HSH_cccbdb"), "ch4": species("CH4", "bond_angle_HCH_cccbdb")}
NBOND = {"h2o": 2, "nh3": 3, "h2s": 2, "ch4": 4}
hyb = {}
for k, th in ANG.items():
    th_p = r(th, 2)                                     # printed angle
    c, _ = share_from_angle(th_p)
    c_p = float(sig(c, 4))                              # printed cosine
    fs_p = float(sig(-c_p / (1 - c_p), 3))              # printed share, from the printed cosine
    lp_total = r(1 - NBOND[k] * fs_p, 3)               # s left for the lone pairs
    nlp = 4 - NBOND[k]
    hyb[k] = dict(th=th_p, c=c_p, fs=fs_p, lp_total=lp_total, nlp=nlp)
    val.add(f"s201-th-{k}", f"{th_p:.2f}")
    val.add(f"s201-cos-{k}", sig(c, 4))                 # signed
    val.add(f"s201-mcos-{k}", mag(sig(c, 4)))           # magnitude
    val.add(f"s201-fs-{k}", sig(fs_p, 3))
    val.add(f"s201-ps-{k}", sig(1 - fs_p, 3))           # p share of a bonding hybrid
    val.add(f"s201-nfs-{k}", sig(NBOND[k] * fs_p, 3))   # s in all bonding hybrids together
    if nlp:
        val.add(f"s201-lp-total-{k}", fx(lp_total, 3))
        if nlp == 2:
            val.add(f"s201-lp-{k}", fx(lp_total / 2, 3))
# 1 - cos for the worked example and the Your turn, printed with the cosine's decimals
val.add("s201-1mcos-h2o", fx(1 - hyb["h2o"]["c"], 4))
val.add("s201-1mcos-h2s", fx(1 - hyb["h2s"]["c"], 5))
val.add("s201-1mcos-nh3", fx(1 - hyb["nh3"]["c"], 4))
val.add("s201-1mcos-ch4", fx(1 - hyb["ch4"]["c"], 4))
# check values from the packet (computed by the packet agent): water 0.200, H2S about 0.036,
# NH3 about 0.22, and the tetrahedral angle gives one quarter
assert sig(hyb["h2o"]["fs"], 3) == "0.200" and abs(hyb["h2s"]["fs"] - 0.036) < 0.001
assert abs(hyb["nh3"]["fs"] - 0.22) < 0.005 and sig(hyb["ch4"]["fs"], 3) == "0.250"
# the same pairwise relation holds for three equivalent hybrids (any two must be orthogonal):
# check it with explicit vectors for a C3v set at NH3's angle
th = math.radians(hyb["nh3"]["th"])
cosb = math.sqrt((1 + 2 * math.cos(th)) / 3)            # cosine of the angle to the C3 axis
fs_exact = -math.cos(th) / (1 - math.cos(th))
vecs = [(math.sqrt(1 - cosb ** 2) * math.cos(a), math.sqrt(1 - cosb ** 2) * math.sin(a), cosb)
        for a in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
for i in range(3):
    for j in range(i + 1, 3):
        dot = sum(p * q for p, q in zip(vecs[i], vecs[j]))
        assert abs(fs_exact + (1 - fs_exact) * dot) < 1e-12

# Worked example: water. p : s ratio of a bonding hybrid ("sp4") from the printed shares
w = hyb["h2o"]
val.add("s201-ratio-h2o", sig(r(1 - w["fs"], 3) / w["fs"], 3))
val.add("s201-2fs-h2o", fx(2 * w["fs"], 3))
# the angle between water's two lone-pair hybrids (Challenge), from their printed share 0.300
lp_w = r(w["lp_total"] / 2, 3)
c_lp = -lp_w / (1 - lp_w)
val.add("s201-lp-cos", sig(c_lp, 4))
val.add("s201-lp-1m", fx(1 - lp_w, 3))
val.add("s201-lp-angle", fx(math.degrees(math.acos(float(sig(c_lp, 4)))), 1))
val.add("s201-th-tet", fx(math.degrees(math.acos(-1 / 3)), 2))
# consistency check of the full water set (bond hybrids in the yz plane, lone pairs in the xz
# plane): all four hybrids orthonormal, and the p parts add up to px, py and pz once each
fb, fl = w["fs"], lp_w
a_half = math.radians(w["th"] / 2)
cos_beta = math.sqrt(fb * fl) / (math.sqrt((1 - fb) * (1 - fl)) * math.cos(a_half))
beta = math.acos(cos_beta)
H = [(math.sqrt(fb), 0, s * math.sin(a_half), math.cos(a_half), math.sqrt(1 - fb)) for s in (1, -1)]
L = [(math.sqrt(fl), s * math.sin(beta), 0, -math.cos(beta), math.sqrt(1 - fl)) for s in (1, -1)]
basis = [(cs, cp * x, cp * y, cp * z) for cs, x, y, z, cp in H + L]
for i in range(4):
    for j in range(4):
        dot = sum(p * q for p, q in zip(basis[i], basis[j]))
        assert abs(dot - (1.0 if i == j else 0.0)) < 2e-3, (i, j, dot)
assert abs(math.degrees(2 * beta) - math.degrees(math.acos(c_lp))) < 0.05

# Practice: the angles of 19.1's ideal hybrids from their s shares (one quarter, third, half)
for key, fs in (("q", 1 / 4), ("t", 1 / 3), ("h", 1 / 2)):
    val.add(f"s201-ideal-{key}", fx(angle_from_share(fs), 2) if key == "q" else f"{angle_from_share(fs):.0f}")
val.add("s201-ch4-tet", fx(ANG["ch4"], 2))

# Challenge: s shares of CH4, NH3 and H2O side by side; NH3's lone pair
val.add("s201-lp-nh3", fx(hyb["nh3"]["lp_total"], 3))
val.add("s201-3fs-nh3", fx(3 * hyb["nh3"]["fs"], 3))
# angles to 0.1 degree, as Section 19.1 prints them, where no s character is computed from them
val.add("s201-th-nh3-1", fx(hyb["nh3"]["th"], 1))

# ---------------------------------------------------------------------------------------------
# Figure 1: water's four measured valence levels
# ---------------------------------------------------------------------------------------------
DESC = {"1b1": "O 2p lone pair, out of plane", "3a1": "lone pair and weak O–H bond, in plane",
        "1b2": "O–H bonding, in plane", "2a1": "mostly O 2s, bonding"}      # CSV column
SHORT = {"1b1": "lone pair, out of plane", "3a1": "lone pair, in plane",
         "1b2": "O–H bonding", "2a1": "mostly O 2s, bonding"}                  # figure labels
LAB = {"1b1": "1b$_1$", "3a1": "3a$_1$", "1b2": "1b$_2$", "2a1": "2a$_1$"}
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
YMIN, YMAX = 10, 35
fig, ax = plt.subplots(figsize=(3.0, 3.0))
X0, X1 = 0.0, 0.8
XL = -1.6                                               # the energy axis
for k in ORDER:
    y = pes[k]
    ax.plot([X0, X1], [y, y], color=GARNET, lw=1.6, solid_capstyle="butt")
    for xa, up in ((0.3, True), (0.5, False)):          # two electrons, opposite spins
        yt, yh = (y + 0.55, y - 0.75) if up else (y - 0.75, y + 0.55)
        ax.annotate("", xy=(xa, yh), xytext=(xa, yt),
                    arrowprops=dict(arrowstyle="-|>,head_length=0.35,head_width=0.16", lw=0.8,
                                    color=SLATE, shrinkA=0, shrinkB=0))
    # every level the same way, all on one row: value to the left of the line; name and
    # description to the right
    ax.text(X0 - 0.1, y, f"{fx(pes[k], 1)} eV", va="center", ha="right", fontsize=8, color=SLATE)
    ax.text(X1 + 0.1, y, LAB[k], va="center", ha="left", fontsize=8, color=GARNET)
    ax.text(X1 + 0.6, y, SHORT[k], va="center", ha="left", fontsize=8, color=SLATE)
# the gap between the two lone-pair levels, beside the energy axis
xb = XL + 0.42
ax.annotate("", xy=(xb, pes["1b1"]), xytext=(xb, pes["3a1"]),
            arrowprops=dict(arrowstyle="<|-|>,head_length=0.3,head_width=0.14", lw=0.7, color=SLATEB,
                            shrinkA=0, shrinkB=0))
ax.text(xb - 0.08, (pes["1b1"] + pes["3a1"]) / 2, f"{fx(gap, 1)} eV", ha="right", va="center",
        fontsize=8, color=SLATEB, rotation=90)
ax.set_xlim(XL, 3.0)
ax.set_ylim(YMAX, YMIN)                                  # ionization energy grows downward
ax.set_xticks([])
ax.set_ylabel("Ionization energy, $I$/eV")
ax.set_yticks(range(10, 36, 5))
for side in ("top", "right", "bottom"):
    ax.spines[side].set_visible(False)
ax.spines["left"].set_position(("data", XL))
fig.canvas.draw()
_bb = fig.get_tightbbox(fig.canvas.get_renderer())
assert _bb.width <= 3.25 + 1e-6, _bb.width               # one column
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch20_01_levels." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch20_01_levels.csv"), "w", newline="", encoding="utf-8") as fh:
    wcsv = csv.writer(fh)
    wcsv.writerow(["Orbital", "Character", "Vertical ionization energy/eV (measured)"])
    for k in ORDER:
        wcsv.writerow([k, DESC[k], fx(pes[k], 1)])
val.add("s201-fig-levels-alt",
        "Energy-level diagram of water: four measured valence levels, each holding two electrons, "
        "with the two lone-pair levels at the top.")
val.add("s201-fig-levels-long", (
    f"A vertical axis of ionization energy runs from {YMIN} eV at the top to {YMAX} eV at the bottom, "
    "so that the most loosely held electrons appear highest. Four short horizontal lines mark the "
    "measured vertical ionization energies of water's valence orbitals, each with two arrows of "
    "opposite direction for its two electrons; each line carries its value on the left and its "
    "orbital name and a short description on the right. From the top: 1b1 at "
    f"{fx(pes['1b1'], 1)} eV, the oxygen 2p lone pair perpendicular to the molecular plane; 3a1 at "
    f"{fx(pes['3a1'], 1)} eV, a lone pair with some O–H bonding, in the plane; 1b2 at "
    f"{fx(pes['1b2'], 1)} eV, the main O–H bonding orbital, in the plane; and 2a1 at "
    f"{fx(pes['2a1'], 1)} eV, mostly oxygen 2s and bonding. A double arrow next to the axis, "
    f"beside the two top levels, marks their difference of {fx(gap, 1)} eV."))

# ---------------------------------------------------------------------------------------------
# Figure 2: schematic Walsh diagram for AH2 (TikZ); qualitative shapes, arbitrary energy units
# ---------------------------------------------------------------------------------------------
# Each orbital energy is drawn as E = E_linear + slope * (1 + cos(theta)), which is flat at the
# linear end (theta = 180 degrees, where the energy cannot depend on the sign of the bend) and
# changes steadily toward 90 degrees. The slopes are chosen to show the qualitative trends only:
# 3a1 falls steeply, 1b2 rises, 1b1 changes little, 2a1 falls slightly; 3a1 and 1b1 meet at the
# linear end (the pair of nonbonding p orbitals). A private check with Psi4 (HF/cc-pVDZ, water at
# r = 0.958 Angstrom, 90 to 180 degrees; not printed, writer note) gave the same four trends.
CURVES = {  # E at 180 degrees, change from 180 to 90 degrees (arbitrary units)
    "1b1": (0.00, -0.20), "3a1": (0.00, -1.00), "1b2": (-2.20, 0.60), "2a1": (-3.40, -0.40)}
XS, YS = 5.0 / 90.0, 1.15                                  # cm per degree, cm per unit
X_OFF = 90.0                                               # the left edge of the plot is 90 degrees


def xcm(theta):
    return (theta - X_OFF) * XS


def ycm(k, theta):
    e0, de = CURVES[k]
    return (e0 + de * (1 + math.cos(math.radians(theta)))) * YS


# energies at water's angle must keep the measured order of the levels
at_w = {k: ycm(k, hyb["h2o"]["th"]) for k in CURVES}
assert at_w["1b1"] > at_w["3a1"] > at_w["1b2"] > at_w["2a1"]
assert all(ycm("3a1", t) > ycm("1b2", t) for t in range(90, 181))   # no crossing in the window
with open(os.path.join(FIG, "src", "ch20_01_values.tex"), "w", encoding="utf-8") as fh:
    fh.write("% Generated by compute/ch20/ch20_01.py; do not edit.\n")
    for k, name in (("1b1", "Bone"), ("3a1", "Athree"), ("1b2", "Btwo"), ("2a1", "Atwo")):
        pts = " ".join(f"({xcm(t):.3f},{ycm(k, t):.3f})" for t in range(90, 181, 5))
        fh.write("\\def\\walsh%s{%s}\n" % (name, pts))
        fh.write("\\def\\walsh%sL{%.3f}\n" % (name, ycm(k, 90)))
        fh.write("\\def\\walsh%sR{%.3f}\n" % (name, ycm(k, 180)))
    fh.write("\\def\\walshXw{%.3f}\n" % xcm(hyb["h2o"]["th"]))
    fh.write("\\def\\walshXs{%.3f}\n" % xcm(hyb["h2s"]["th"]))
    fh.write("\\def\\walshXmax{%.3f}\n" % xcm(180))
    fh.write("\\def\\walshYtop{%.3f}\n" % (0.55 * YS))
    fh.write("\\def\\walshYbot{%.3f}\n" % ((CURVES['2a1'][0] + 2 * CURVES['2a1'][1]) * YS - 0.35))
    for t in (90, 120, 150, 180):
        fh.write("\\def\\walshT%s{%.3f}\n" % ({90: "a", 120: "b", 150: "c", 180: "d"}[t], xcm(t)))
th_w1 = fx(hyb["h2o"]["th"], 1)
val.add("s201-th-h2o-1", th_w1)
val.add("s201-th-h2s-1", fx(hyb["h2s"]["th"], 1))
val.add("s201-fig-walsh-alt",
        "Schematic Walsh diagram for an AH2 molecule: as the angle closes from 180 to 90 degrees, "
        "3a1 falls steeply, 1b2 rises, and 1b1 changes little.")
val.add("s201-fig-walsh-long", (
    "Schematic with qualitative energies in arbitrary units. The horizontal axis is the H–A–H angle "
    "in degrees, from 90 at the left to 180, the linear molecule, at the right; the vertical axis "
    "is orbital energy, increasing upward, without numbers. Four curves carry water's orbital names "
    "at the bent end. At the linear end the top two, 1b1 and 3a1, meet at one energy, the two "
    "nonbonding p orbitals of atom A. Toward smaller angles, 3a1 (solid) falls steeply, 1b1 "
    "(dash-dot) falls only a little and stays highest, 1b2 (dashed), the A p orbital along the "
    "axis bonded to both hydrogen atoms, rises, and 2a1 (dotted), the lowest, falls slightly. "
    f"Dashed vertical lines mark the measured angles of water, {th_w1} degrees, and hydrogen "
    f"sulfide, {fx(hyb['h2s']['th'], 1)} degrees; at both, the curves keep the order 1b1, 3a1, "
    "1b2, 2a1 from the top."))
assert len(val.items[-1][1].split()) <= 150, len(val.items[-1][1].split())

# ---------------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("PES", pes, "gap", gap, "kJ", round(gap_kJ, 2), "bOH", b_OH, "ratio", round(ratio_bond, 3))
print("kT eV", kT_eV, "gap/kT", gap / kT_eV_p)
for k, v in hyb.items():
    print(k, v)
print("water lone pairs: share", lp_w, "cos", c_lp, "angle", math.degrees(math.acos(c_lp)),
      "check 2 beta", math.degrees(2 * beta))
print("ideal", [angle_from_share(f) for f in (1 / 4, 1 / 3, 1 / 2)])
print("Walsh at water", at_w)
