"""Section 21.3 Symmetry and selection rules.

Every number of the section, its practice items, challenges and solutions. Figure 1 (water's
hydrogen 1s combinations and the oxygen orbitals they meet) is a TikZ schematic with no numbers
(figures/src/ch21_03_salc.tex); Table 1 is filled from this script.

Writes compute/out/ch21_03.tex (\\opchemsetval lines).

Character tables are mathematics, not data: the script builds the operations of C2v, C3v and Td
as 3 x 3 matrices, closes each group under multiplication, sorts the operations into classes, and
generates every character it prints from those matrices (functions x, y, z; rotations R = det(M)
times the coordinate character; quadratic functions from the symmetric square). It checks the
orthogonality of the irreducible characters and that every reduction gives whole numbers.

Molecules are placed with the axis convention of Chapter 21 (C2v: z along C2, the molecule in
the yz plane). Their coordinates below are idealized shapes used only to count the atoms that
each operation leaves in place; no number derived from them is printed except those counts.

Registry values used (registry/data.json):
  species.H2O.vibrational_frequencies_cccbdb    water's measured fundamentals (Table 1)
  species.CH4.vibrational_frequencies_cccbdb    methane's fundamentals and IR intensities (entry,
      misconception, challenge); infrared intensities are stored only for the two T2 modes, which
      confirms "two infrared bands" from a measured source
  species.CH2O.vibrational_frequencies_cccbdb   formaldehyde (Worked example)
  species.NH3.vibrational_frequencies_cccbdb    ammonia (Your turn)
  species.SO2.vibrational_frequencies_cccbdb    sulfur dioxide (practice item)
  compute/ch20/ch20_04_psi4.json (Section 20.4's Psi4 run): harmonic wavenumbers and the species
      labels Psi4 printed (In practice); the Cartesian orientation was checked in
      book/compute/ch20/ch20_04_water.out (x = 0 for all atoms: the molecule lies in the yz plane).

Registry check (work/ch21/flags_registry.json): findings N1-N7 concern Sections 22.1-22.5 (CO2,
Cl2, CO lines, HBr/HI, the Earth's spectrum, a Raman source); none touches the values here. The
note's warning on CO2 mode numbers does not apply (CO2 is not used here). The script asserts
that the CCCBDB species labels of every molecule agree with the species it computes.
"""
import itertools
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import ROOT, Values, sig, species  # noqa: E402,F401

val = Values("ch21_03")
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
         8: "eight", 9: "nine"}


def word(n):
    """numbers one to nine spelled out in prose (style guide section 7)"""
    return WORDS.get(n, str(n))


def num(x):
    """an integer character as text for math mode (true minus sign in math)"""
    assert abs(x - round(x)) < 1e-9
    return str(int(round(x)))


# ---------------------------------------------------------------------------------------------
# Groups as sets of 3 x 3 matrices
# ---------------------------------------------------------------------------------------------
def close(gens):
    """all products of the generators (the group they generate)"""
    els = [np.eye(3)]
    frontier = [np.eye(3)]
    while frontier:
        new = []
        for a in frontier:
            for g in gens:
                p = g @ a
                if not any(np.allclose(p, e) for e in els):
                    els.append(p)
                    new.append(p)
        frontier = new
    return els


def classes(els):
    """conjugacy classes, each a list of matrices, identity first"""
    left, out = list(els), []
    while left:
        a = left[0]
        cl = []
        for g in els:
            c = g @ a @ g.T  # orthogonal matrices: inverse = transpose
            if not any(np.allclose(c, x) for x in cl):
                cl.append(c)
        out.append(cl)
        left = [x for x in left if not any(np.allclose(x, c) for c in cl)]
    return out


def rot(axis, angle):
    a = np.array(axis, float)
    a /= np.linalg.norm(a)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(angle) * K + (1 - np.cos(angle)) * K @ K


def refl(normal):
    n = np.array(normal, float)
    n /= np.linalg.norm(n)
    return np.eye(3) - 2 * np.outer(n, n)


class Group:
    def __init__(self, name, gens, namer):
        self.name = name
        self.els = close(gens)
        self.cls = classes(self.els)
        self.h = len(self.els)
        # name each class and order them as namer says
        named = [(namer(c[0]), c) for c in self.cls]
        self.cls = [c for _, c in sorted(named, key=lambda t: t[0][0])]
        self.cnames = [n[1] for n in sorted((n for n, _ in named), key=lambda t: t[0])]
        self.g = [len(c) for c in self.cls]
        self.irreps = {}

    def chars(self, f):
        """characters of a class function f(M), one per class (taken on a representative)"""
        out = []
        for c in self.cls:
            vals = [f(m) for m in c]
            assert np.allclose(vals, vals[0])  # a character is a class function
            out.append(vals[0])
        return np.array(out)

    def add_irrep(self, label, chi):
        self.irreps[label] = np.array(chi, float)

    def check(self):
        labs = list(self.irreps)
        for a in labs:
            for b in labs:
                s = sum(g * x * y for g, x, y in zip(self.g, self.irreps[a], self.irreps[b])) / self.h
                assert abs(s - (1.0 if a == b else 0.0)) < 1e-9, (self.name, a, b, s)
        assert abs(sum(self.irreps[a][0] ** 2 for a in labs) - self.h) < 1e-9

    def reduce(self, chi):
        out = {}
        for lab, ci in self.irreps.items():
            n = sum(g * x * y for g, x, y in zip(self.g, chi, ci)) / self.h
            assert abs(n - round(n)) < 1e-9, (self.name, lab, n)
            if round(n):
                out[lab] = int(round(n))
        return out


tr = np.trace
det = np.linalg.det
chi_xyz = lambda m: tr(m)                       # (x, y, z)
chi_rot = lambda m: det(m) * tr(m)              # (Rx, Ry, Rz), a pseudovector
chi_quad = lambda m: (tr(m) ** 2 + tr(m @ m)) / 2   # x^2, y^2, z^2, xy, xz, yz

# C2v, axis convention of Chapter 21: z along C2, molecule in yz, x perpendicular to the plane
E3 = np.eye(3)
C2z = rot([0, 0, 1], np.pi)
s_xz = refl([0, 1, 0])
s_yz = refl([1, 0, 0])


def name_c2v(m):
    if np.allclose(m, E3):
        return (0, "E")
    if np.allclose(m, C2z):
        return (1, "C2")
    if np.allclose(m, s_xz):
        return (2, "sxz")
    return (3, "syz")


c2v = Group("C2v", [C2z, s_xz], name_c2v)
assert c2v.h == 4 and c2v.cnames == ["E", "C2", "sxz", "syz"]
# one-dimensional species from the functions that carry them (each matrix is diagonal)
c2v.add_irrep("A1", c2v.chars(lambda m: m[2, 2]))            # z
c2v.add_irrep("A2", c2v.chars(lambda m: det(m) * m[2, 2]))   # Rz
c2v.add_irrep("B1", c2v.chars(lambda m: m[0, 0]))            # x
c2v.add_irrep("B2", c2v.chars(lambda m: m[1, 1]))            # y
c2v.check()


# C3v: z along C3, one mirror plane is xz
C3z = rot([0, 0, 1], 2 * np.pi / 3)


def name_c3v(m):
    if np.allclose(m, E3):
        return (0, "E")
    if det(m) > 0:
        return (1, "C3")
    return (2, "sv")


c3v = Group("C3v", [C3z, s_xz], name_c3v)
assert c3v.h == 6 and c3v.g == [1, 2, 3]
c3v.add_irrep("A1", c3v.chars(lambda m: m[2, 2]))
c3v.add_irrep("A2", c3v.chars(lambda m: det(m) * m[2, 2]))
c3v.add_irrep("E", c3v.chars(lambda m: tr(m[:2, :2])))       # (x, y)
c3v.check()

# Td: C3 about (1, 1, 1) and S4 about z, hydrogen atoms of methane at alternate cube corners
C3d = rot([1, 1, 1], 2 * np.pi / 3)
S4z = refl([0, 0, 1]) @ rot([0, 0, 1], np.pi / 2)


def name_td(m):
    t, d = round(tr(m)), round(det(m))
    return {(3, 1): (0, "E"), (0, 1): (1, "C3"), (-1, 1): (2, "C2"), (-1, -1): (3, "S4"),
            (1, -1): (4, "sd")}[(t, d)]


td = Group("Td", [C3d, S4z], name_td)
assert td.h == 24 and td.g == [1, 8, 3, 6, 6]
td.add_irrep("A1", td.chars(lambda m: 1.0))
td.add_irrep("A2", td.chars(lambda m: det(m)))
T2 = td.chars(chi_xyz)
T1 = td.chars(chi_rot)
Eq = td.chars(chi_quad) - td.irreps["A1"] - T2   # quadratic functions = A1 + E + T2
assert abs(sum(g * x * x for g, x in zip(td.g, Eq)) / td.h - 1) < 1e-9 and round(Eq[0]) == 2
td.add_irrep("E", Eq)
td.add_irrep("T1", T1)
td.add_irrep("T2", T2)
td.check()

TEXNAME = {"A1": r"\mathrm{A}_1", "A2": r"\mathrm{A}_2", "B1": r"\mathrm{B}_1",
           "B2": r"\mathrm{B}_2", "E": r"\mathrm{E}", "T1": r"\mathrm{T}_1", "T2": r"\mathrm{T}_2"}
ORDER = ["A1", "A2", "B1", "B2", "E", "T1", "T2"]


def red_math(red):
    """a reduction as one math string, e.g. 2\\mathrm{A}_1+\\mathrm{B}_2"""
    parts = [("" if red[k] == 1 else str(red[k])) + TEXNAME[k] for k in ORDER if k in red]
    return "+".join(parts)


def red_text(red):
    """the same as one math piece of its own, so that a line can break at the equals sign before
    it; the sum itself stays whole (editor 2026-11-15, build flag B1: a split before each plus
    printed as a prefix plus in MathML; the longest sum is about 200 px wide)"""
    return "$" + red_math(red) + "$"


def chars_text(chi):
    """characters as a math list, e.g. 9,\\ -1,\\ 1,\\ 3"""
    return r",\ ".join(num(x) for x in chi)


# species of the coordinates, the rotations and the quadratic functions in each group
def species_of(group):
    out = {}
    out["xyz"] = group.reduce(group.chars(chi_xyz))
    out["rot"] = group.reduce(group.chars(chi_rot))
    out["quad"] = group.reduce(group.chars(chi_quad))
    return out


sp_c2v, sp_c3v, sp_td = species_of(c2v), species_of(c3v), species_of(td)
assert sp_c2v["xyz"] == {"A1": 1, "B1": 1, "B2": 1}
assert sp_c2v["rot"] == {"A2": 1, "B1": 1, "B2": 1}
assert sp_c2v["quad"] == {"A1": 3, "A2": 1, "B1": 1, "B2": 1}   # x2, y2, z2; xy; xz; yz
assert sp_c3v["xyz"] == {"A1": 1, "E": 1} and sp_c3v["rot"] == {"A2": 1, "E": 1}
assert sp_td["xyz"] == {"T2": 1} and sp_td["rot"] == {"T1": 1}
assert sp_td["quad"] == {"A1": 1, "E": 1, "T2": 1}
IR = {g.name: set(s["xyz"]) for g, s in [(c2v, sp_c2v), (c3v, sp_c3v), (td, sp_td)]}
RAMAN = {g.name: set(s["quad"]) for g, s in [(c2v, sp_c2v), (c3v, sp_c3v), (td, sp_td)]}

# the C2v quadratic functions one by one (Table 1's Raman column, the Math note)
quad_c2v = {}
for (i, a), (j, b) in itertools.combinations_with_replacement(enumerate("xyz"), 2):
    chi = c2v.chars(lambda m, i=i, j=j: m[i, i] * m[j, j])   # diagonal matrices
    (lab,) = c2v.reduce(chi)
    quad_c2v[a + b] = lab
assert quad_c2v == {"xx": "A1", "yy": "A1", "zz": "A1", "xy": "A2", "xz": "B1", "yz": "B2"}

# ---------------------------------------------------------------------------------------------
# C2v characters printed in the text, and direct products (Math note)
# ---------------------------------------------------------------------------------------------
for lab in ["A1", "A2", "B1", "B2"]:
    val.add(f"s213-chi-{lab.lower()}", chars_text(c2v.irreps[lab]))
val.add("s213-h-c2v", str(c2v.h))
val.add("s213-h-c3v", str(c3v.h))
val.add("s213-h-td", str(td.h))


def product(group, a, b):
    return group.reduce(group.irreps[a] * group.irreps[b])


table = {}
for a in ["A1", "A2", "B1", "B2"]:
    for b in ["A1", "A2", "B1", "B2"]:
        (p,) = product(c2v, a, b)            # every C2v product is a single species
        table[(a, b)] = p
        if a == b:
            assert p == "A1"
assert table[("B1", "B2")] == "A2" and table[("A2", "B1")] == "B2" and table[("A2", "B2")] == "B1"
val.add("s213-chi-b1b2", chars_text(c2v.irreps["B1"] * c2v.irreps["B2"]))
# characters of x, y, z under each C2v operation (an atom left in place)
chi_unmoved = c2v.chars(chi_xyz)
for n, x in zip(["E", "C2", "sig"], chi_unmoved[:3]):
    val.add(f"s213-chi-xyz-{n}", num(x))
assert num(chi_unmoved[2]) == num(chi_unmoved[3])   # both planes give the same character

# ---------------------------------------------------------------------------------------------
# Molecules: Gamma_3N from unmoved atoms
# ---------------------------------------------------------------------------------------------
def cyl(phi_deg, rho, z):
    p = np.radians(phi_deg)
    return np.array([rho * np.cos(p), rho * np.sin(p), z])


MOL = {  # idealized shapes in the book's orientation; only their symmetry matters
    "H2O": (c2v, [("O", [0, 0, 0]), ("H", [0, 0.8, -0.6]), ("H", [0, -0.8, -0.6])]),
    "SO2": (c2v, [("S", [0, 0, 0]), ("O", [0, 1.2, -0.7]), ("O", [0, -1.2, -0.7])]),
    # the same molecule in the xz plane, as many programs place it (practice item on SO2)
    "SO2xz": (c2v, [("S", [0, 0, 0]), ("O", [1.2, 0, -0.7]), ("O", [-1.2, 0, -0.7])]),
    "CH2O": (c2v, [("C", [0, 0, 0]), ("O", [0, 0, 1.2]), ("H", [0, 0.9, -0.6]),
                   ("H", [0, -0.9, -0.6])]),
    # 21.2's orientation (chapter flag C6): chlorine atoms in the yz plane, hydrogen atoms in xz
    "CH2Cl2": (c2v, [("C", [0, 0, 0]), ("H", [0.9, 0, -0.6]), ("H", [-0.9, 0, -0.6]),
                     ("Cl", [0, 1.4, 0.9]), ("Cl", [0, -1.4, 0.9])]),
    "NH3": (c3v, [("N", [0, 0, 0.4])] + [("H", cyl(a, 0.9, 0)) for a in (0, 120, 240)]),
    "CHCl3": (c3v, [("C", [0, 0, 0]), ("H", [0, 0, 1.1])]
              + [("Cl", cyl(a, 1.7, -0.6)) for a in (0, 120, 240)]),
    "CH4": (td, [("C", [0, 0, 0])] + [("H", v) for v in ([1, 1, 1], [1, -1, -1], [-1, 1, -1],
                                                         [-1, -1, 1])]),
}


def unmoved(group, atoms):
    """number of atoms each class leaves in place (checked on every member of the class)"""
    out = []
    for c in group.cls:
        counts = []
        for m in c:
            # the operation must map the molecule onto itself
            for _, r in atoms:
                assert any(np.allclose(m @ np.array(r, float), np.array(s, float)) for _, s in atoms)
            counts.append(sum(np.allclose(m @ np.array(r, float), np.array(r, float))
                              for _, r in atoms))
        assert len(set(counts)) == 1
        out.append(counts[0])
    return out


RES = {}
for mol, (grp, atoms) in MOL.items():
    N = len(atoms)
    u = unmoved(grp, atoms)
    g3n = np.array(u) * grp.chars(chi_xyz)
    red3n = grp.reduce(g3n)
    gvib = g3n - grp.chars(chi_xyz) - grp.chars(chi_rot)
    redvib = grp.reduce(gvib)
    nvib = sum(grp.irreps[k][0] * n for k, n in redvib.items())
    assert round(nvib) == 3 * N - 6
    RES[mol] = dict(N=N, u=u, g3n=g3n, red3n=red3n, redvib=redvib, nvib=int(round(nvib)),
                    nfreq=sum(redvib.values()), group=grp)

assert RES["H2O"]["redvib"] == {"A1": 2, "B2": 1}
assert RES["SO2"]["redvib"] == {"A1": 2, "B2": 1}
assert RES["SO2xz"]["redvib"] == {"A1": 2, "B1": 1}   # B1 and B2 exchange with x and y
assert RES["CH2O"]["redvib"] == {"A1": 3, "B1": 1, "B2": 2}
assert RES["NH3"]["redvib"] == {"A1": 2, "E": 2}
assert RES["CH4"]["redvib"] == {"A1": 1, "E": 1, "T2": 2}
assert RES["CHCl3"]["redvib"] == {"A1": 3, "E": 3}
assert RES["CH2Cl2"]["redvib"] == {"A1": 4, "A2": 1, "B1": 2, "B2": 2}


def put_mol(tag, mol):
    r = RES[mol]
    grp = r["group"]
    val.add(f"s213-{tag}-N", str(r["N"]))
    val.add(f"s213-{tag}-N-w", word(r["N"]))
    val.add(f"s213-{tag}-3N", str(3 * r["N"]))
    val.add(f"s213-{tag}-nvib", str(r["nvib"]))
    val.add(f"s213-{tag}-nvib-w", word(r["nvib"]))
    val.add(f"s213-{tag}-nfreq", str(r["nfreq"]))
    val.add(f"s213-{tag}-nfreq-w", word(r["nfreq"]))
    val.add(f"s213-{tag}-g3n", chars_text(r["g3n"]))
    val.add(f"s213-{tag}-red3n-t", red_text(r["red3n"]))
    val.add(f"s213-{tag}-red3n-m", red_math(r["red3n"]))
    val.add(f"s213-{tag}-vib-t", red_text(r["redvib"]))
    val.add(f"s213-{tag}-vib-m", red_math(r["redvib"]))
    for k, n in zip(grp.cnames, r["u"]):
        val.add(f"s213-{tag}-u-{k}", str(n))
    # reduction coefficients of Gamma_3N, and the terms of each sum
    for lab, ci in grp.irreps.items():
        n = r["red3n"].get(lab, 0)
        val.add(f"s213-{tag}-n3n-{lab.lower()}", str(n))
        terms = [int(round(g * x * y)) for g, x, y in zip(grp.g, r["g3n"], ci)]
        s = terms[0]
        txt = num(terms[0])
        for t in terms[1:]:
            s += t
            txt += ("+" if t >= 0 else "-") + num(abs(t))
        assert round(s) == n * grp.h
        val.add(f"s213-{tag}-sum-{lab.lower()}", txt)
        # the same sum without its zero terms (narrow enough for a 320 px screen)
        nz = [t for t in terms if t != 0]
        txt_nz = num(nz[0]) + "".join(("+" if t >= 0 else "-") + num(abs(t)) for t in nz[1:])
        val.add(f"s213-{tag}-sumnz-{lab.lower()}", txt_nz)
        val.add(f"s213-{tag}-sumv-{lab.lower()}", num(s))


put_mol("w", "H2O")
put_mol("so2", "SO2")
put_mol("so2x", "SO2xz")
put_mol("f", "CH2O")
put_mol("nh3", "NH3")
put_mol("ch4", "CH4")
put_mol("chcl3", "CHCl3")
put_mol("ch2cl2", "CH2Cl2")

# translations and rotations, as sums, for the subtraction step
for grp, tag in [(c2v, "c2v"), (c3v, "c3v"), (td, "td")]:
    s = species_of(grp)
    val.add(f"s213-{tag}-trans-m", red_math(s["xyz"]))
    val.add(f"s213-{tag}-rot-m", red_math(s["rot"]))
    tr_rot = {k: s["xyz"].get(k, 0) + s["rot"].get(k, 0) for k in ORDER}
    val.add(f"s213-{tag}-trrot-m", red_math({k: n for k, n in tr_rot.items() if n}))
    val.add(f"s213-{tag}-trrot-t", red_text({k: n for k, n in tr_rot.items() if n}))

# Td characters for the methane challenge (generated, printed in the challenge)
for lab in ["A1", "A2", "E", "T1", "T2"]:
    val.add(f"s213-td-{lab.lower()}", chars_text(td.irreps[lab]))
for k, g in zip(td.cnames, td.g):
    val.add(f"s213-td-g-{k}", str(g))
for lab in ["A1", "A2", "E"]:
    val.add(f"s213-c3v-{lab.lower()}", chars_text(c3v.irreps[lab]))
for k, g in zip(c3v.cnames, c3v.g):
    val.add(f"s213-c3v-g-{k}", str(g))

# characters of x, y, z for the methane challenge's Gamma_3N
val.add("s213-td-xyz", chars_text(td.chars(chi_xyz)))
val.add("s213-c3v-xyz", chars_text(c3v.chars(chi_xyz)))
# an atom left in place by C3 contributes the character of (x, y, z) under C3 (Your turn hint)
val.add("s213-c3v-chi-xyz-C3", num(c3v.chars(chi_xyz)[1]))

# ---------------------------------------------------------------------------------------------
# Water's hydrogen 1s combinations (SALCs) and the oxygen orbitals
# ---------------------------------------------------------------------------------------------
Hpos = [np.array(r, float) for a, r in MOL["H2O"][1] if a == "H"]


def perm(m):
    """permutation matrix of the two H 1s orbitals under the operation m"""
    P = np.zeros((2, 2))
    for i, r in enumerate(Hpos):
        j = [k for k, s in enumerate(Hpos) if np.allclose(m @ r, s)][0]
        P[j, i] = 1
    return P


g_h1s = c2v.chars(lambda m: tr(perm(m)))
red_h1s = c2v.reduce(g_h1s)
assert red_h1s == {"A1": 1, "B2": 1}
val.add("s213-h1s-g", chars_text(g_h1s))
val.add("s213-h1s-red-m", red_math(red_h1s))
# the reduction written out at its first use: the sum for A1, the products once for B2
assert c2v.g == [1, 1, 1, 1]
for lab in ["A1", "A2", "B1", "B2"]:
    terms = [g * x * y for g, x, y in zip(c2v.g, g_h1s, c2v.irreps[lab])]
    val.add(f"s213-h1s-sum-{lab.lower()}",
            num(terms[0]) + "".join(("+" if t >= 0 else "-") + num(abs(t)) for t in terms[1:]))
    val.add(f"s213-h1s-n-{lab.lower()}", str(red_h1s.get(lab, 0)))
assert red_h1s.get("A2", 0) == red_h1s.get("B1", 0) == 0


def factor(x):
    """an integer factor in a written-out product, negative ones in parentheses"""
    return num(x) if x >= 0 else "(" + num(x) + ")"


prods = [num(x) + r"\times" + factor(y) for x, y in zip(g_h1s, c2v.irreps["B2"])]
val.add("s213-h1s-prod-b2-1", "+".join(prods[:2]))
val.add("s213-h1s-prod-b2-2", "+".join(prods[2:]))
# sum and difference: their characters (each operation either keeps or swaps the two 1s)
plus, minus = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2)
chi_plus = c2v.chars(lambda m: plus @ perm(m) @ plus)
chi_minus = c2v.chars(lambda m: minus @ perm(m) @ minus)
assert np.allclose(chi_plus, c2v.irreps["A1"]) and np.allclose(chi_minus, c2v.irreps["B2"])
val.add("s213-salc-plus", chars_text(chi_plus))
val.add("s213-salc-minus", chars_text(chi_minus))
# oxygen orbitals: s is A1; p orbitals carry the species of x, y, z (21.2's result)
O_SP = {"2s": "A1", "2pz": "A1", "2px": "B1", "2py": "B2"}
for orb, lab in O_SP.items():
    for comb, clab in [("plus", "A1"), ("minus", "B2")]:
        (p,) = product(c2v, lab, clab)
        meets = p == "A1"
        assert meets == (lab == clab)
assert list(product(c2v, "B1", "A1")) == ["B1"] and list(product(c2v, "B1", "B2")) == ["A2"]
# water's valence atomic orbitals (O 2s, 2p and the two H 1s combinations), counted by species
# (editor 2026-11-15, numbers flag N2: counted, not typed)
n_sp = {lab: sum(1 for v in O_SP.values() if v == lab) + red_h1s.get(lab, 0)
        for lab in ["A1", "A2", "B1", "B2"]}
assert n_sp == {"A1": 3, "A2": 0, "B1": 1, "B2": 2}
n_a1, n_b2, n_b1 = n_sp["A1"], n_sp["B2"], n_sp["B1"]
assert n_a1 + n_b2 + n_b1 == len(O_SP) + len(Hpos)
val.add("s213-n-a1", str(n_a1))
val.add("s213-n-a1-w", word(n_a1))
val.add("s213-n-b2-w", word(n_b2))
val.add("s213-n-b1-w", word(n_b1))
val.add("s213-n-val-w", word(n_a1 + n_b2 + n_b1))

# ---------------------------------------------------------------------------------------------
# Measured fundamentals
# ---------------------------------------------------------------------------------------------
def fund(mol):
    rows = species(mol, "vibrational_frequencies_cccbdb")
    return rows


w = fund("H2O")
assert [r["symmetry"] for r in w] == ["A1", "A1", "B2"]   # nu1, nu2, nu3 (Section 20.4's order)
for i, r in enumerate(w, 1):
    val.add(f"s213-w-nu{i}", str(r["fundamental"]))
# water's three species and activities for Table 1 (computed, then compared with the CCCBDB labels)
assert sorted(r["symmetry"] for r in w) == sorted(
    itertools.chain.from_iterable([k] * n for k, n in RES["H2O"]["redvib"].items()))
for r in w:
    assert r["symmetry"] in IR["C2v"] and r["symmetry"] in RAMAN["C2v"]

m = fund("CH4")
syms = [r["symmetry"] for r in m]
assert syms == ["A1", "E", "T2", "T2"]
ch4 = {}
for r in m:
    ch4.setdefault(r["symmetry"], []).append(r)
ir_modes = [r for r in m if r["symmetry"] in IR["Td"]]
assert len(ir_modes) == 2 and all("ir_intensity" in r for r in ir_modes)
assert all("ir_intensity" not in r for r in m if r["symmetry"] not in IR["Td"])
assert all(r["symmetry"] in RAMAN["Td"] for r in m)
val.add("s213-ch4-nir", str(len(ir_modes)))
val.add("s213-ch4-nir-w", word(len(ir_modes)))
val.add("s213-ch4-a1", str(ch4["A1"][0]["fundamental"]))
val.add("s213-ch4-e", str(ch4["E"][0]["fundamental"]))
t2 = sorted((r["fundamental"] for r in ch4["T2"]), reverse=True)
val.add("s213-ch4-t2a", str(t2[0]))
val.add("s213-ch4-t2b", str(t2[1]))
assert RES["CH4"]["nfreq"] == 4
val.add("s213-ch4-ninact-w", word(RES["CH4"]["nvib"] - 3 * len(ir_modes)))   # A1 + E: 1 + 2

f = fund("CH2O")
assert sorted(r["symmetry"] for r in f) == sorted(
    itertools.chain.from_iterable([k] * n for k, n in RES["CH2O"]["redvib"].items()))
for r in f:
    assert r["symmetry"] in IR["C2v"]
for r in f:
    key = {"CH2 s-stretch": "a1-ch", "CO stretch": "a1-co", "CH2 scissors": "a1-sc",
           "CH2 wag": "b1-wag", "CH2 a-str": "b2-ch", "CH2 rock": "b2-rock"}[r["description"]]
    val.add(f"s213-f-{key}", str(r["fundamental"]))
val.add("s213-f-nband-w", word(len(f)))
# the Answer gives only the range "from the wag to the antisymmetric C-H stretch" (style flag S7)
fd = {r["description"]: r["fundamental"] for r in f}
assert min(fd.values()) == fd["CH2 wag"] and max(fd.values()) == fd["CH2 a-str"]
# strength is not symmetry: infrared intensity of the B1 wag relative to the C=O stretch (CCCBDB,
# Nakanaga et al. 1982, km mol-1, both printed to 0.1); two significant figures
fi = {r["description"]: r["ir_intensity"] for r in f}
val.add("s213-f-int-pct", sig(100 * fi["CH2 wag"] / fi["CO stretch"], 2))
# out-of-plane coordinates of a planar C2v molecule (species odd under the molecular plane yz)
odd_plane = [k for k in ["A1", "A2", "B1", "B2"] if c2v.irreps[k][3] < 0]
assert odd_plane == ["A2", "B1"]
trrot = {k: sp_c2v["xyz"].get(k, 0) + sp_c2v["rot"].get(k, 0) for k in ORDER}
n_oop_trrot = sum(trrot[k] for k in odd_plane)
n_oop_vib = sum(RES["CH2O"]["redvib"].get(k, 0) for k in odd_plane)
assert n_oop_trrot + n_oop_vib == RES["CH2O"]["N"]   # one x coordinate per atom
val.add("s213-f-oop-trrot-w", word(n_oop_trrot).capitalize())
val.add("s213-f-oop-vib-w", word(n_oop_vib))
val.add("s213-w-3N-w", word(3 * RES["H2O"]["N"]))
val.add("s213-w-na1vib-w", word(RES["H2O"]["redvib"]["A1"]))
val.add("s213-ch4-nt2-w", word(RES["CH4"]["redvib"]["T2"]))
# number of distinct species in methane's Gamma_vib (A1, E, T2), all Raman active (C21.1 Answer)
val.add("s213-ch4-nspec-w", word(len(RES["CH4"]["redvib"])))
assert len(RES["CH4"]["redvib"]) == 3 and set(RES["CH4"]["redvib"]) <= RAMAN["Td"]

a = fund("NH3")
assert sorted(r["symmetry"] for r in a) == sorted(
    itertools.chain.from_iterable([k] * n for k, n in RES["NH3"]["redvib"].items()))
for r in a:
    key = {"sym stretch": "a1-st", "sym. deform.": "a1-def", "deg. stretch": "e-st",
           "deg. deform": "e-def"}[r["description"]]
    val.add(f"s213-nh3-{key}", str(r["fundamental"]))
assert all(r["symmetry"] in IR["C3v"] for r in a)

s = fund("SO2")
assert [r["symmetry"] for r in s] == ["A1", "A1", "B2"]
for i, r in enumerate(s, 1):
    val.add(f"s213-so2-nu{i}", str(r["fundamental"]))

# CHCl3 (challenge): C3v, all modes infrared and Raman active
assert set(RES["CHCl3"]["redvib"]) <= IR["C3v"] and set(RES["CHCl3"]["redvib"]) <= RAMAN["C3v"]
# CH2Cl2 (challenge): the single A2 mode
assert "A2" not in IR["C2v"] and "A2" in RAMAN["C2v"]
val.add("s213-ch2cl2-na2-w", word(RES["CH2Cl2"]["redvib"]["A2"]))
val.add("s213-ch2cl2-nir", str(sum(n for k, n in RES["CH2Cl2"]["redvib"].items() if k in IR["C2v"])))

# C3v quadratic functions (challenge on chloroform): x2 + y2 and z2 (A1); (x2 - y2, xy), (xz, yz) (E)
assert sp_c3v["quad"] == {"A1": 2, "E": 2}


def bond_stretches(mol, others):
    """species of the stretch vectors from the central atom (listed first) to the atoms named in
    others; a vector counts 1 if the operation leaves it in place, 0 if it moves it"""
    grp, atoms = MOL[mol]
    c0 = np.array(atoms[0][1], float)
    ends = [np.array(r, float) - c0 for a, r in atoms[1:] if a in others]
    return grp.reduce(grp.chars(lambda m: sum(np.allclose(m @ v, v) for v in ends)))


# chloroform's four bond stretches (the 21.2 practice item, linked from the 21.3 challenge,
# chapter flag C8) and the vibrations left over, the bends
assert MOL["CHCl3"][1][0][0] == "C" and MOL["CH2Cl2"][1][0][0] == "C"
red_chcl3_str = bond_stretches("CHCl3", ("H", "Cl"))
assert red_chcl3_str == {"A1": 2, "E": 1}
red_chcl3_bend = {k: RES["CHCl3"]["redvib"].get(k, 0) - red_chcl3_str.get(k, 0)
                  for k in RES["CHCl3"]["redvib"]}
assert red_chcl3_bend == {"A1": 1, "E": 2}
val.add("s213-chcl3-str-m", red_math(red_chcl3_str))
val.add("s213-chcl3-bend-m", red_math({k: n for k, n in red_chcl3_bend.items() if n}))
# dichloromethane in 21.2's orientation (chlorine atoms in yz, flag C6): C-Cl stretches A1 + B2
red_ch2cl2_ccl = bond_stretches("CH2Cl2", ("Cl",))
assert red_ch2cl2_ccl == {"A1": 1, "B2": 1}
val.add("s213-ch2cl2-ccl-m", red_math(red_ch2cl2_ccl))

# ammonia's hydrogen 1s orbitals (practice item): each operation keeps or permutes the three
Hn = [np.array(r, float) for a, r in MOL["NH3"][1] if a == "H"]
g_nh3_h1s = c3v.chars(lambda m: sum(np.allclose(m @ r, r) for r in Hn))
red_nh3_h1s = c3v.reduce(g_nh3_h1s)
assert red_nh3_h1s == {"A1": 1, "E": 1}
val.add("s213-nh3-h1s-g", chars_text(g_nh3_h1s))
val.add("s213-nh3-h1s-red-m", red_math(red_nh3_h1s))
for lab in ["A1", "A2", "E"]:
    terms = [int(round(g * x * y)) for g, x, y in zip(c3v.g, g_nh3_h1s, c3v.irreps[lab])]
    txt = num(terms[0]) + "".join(("+" if t >= 0 else "-") + num(abs(t)) for t in terms[1:])
    val.add(f"s213-nh3-h1s-sum-{lab.lower()}", txt)
    val.add(f"s213-nh3-h1s-n-{lab.lower()}", str(red_nh3_h1s.get(lab, 0)))

# water's excitations (practice item): allowed if the product of the orbital species is the
# species of x, y or z
coord = {"B1": "x", "B2": "y", "A1": "z"}
EXC = [("b1", "a1"), ("a1", "a2"), ("b2", "a1"), ("b1", "b2")]
for i, (a, b) in enumerate(EXC, 1):
    (p,) = product(c2v, a.upper(), b.upper())
    val.add(f"s213-exc{i}-prod", TEXNAME[p].replace("A", "a").replace("B", "b"))
    val.add(f"s213-exc{i}-dir", coord.get(p, "none"))
assert [coord.get(list(product(c2v, a.upper(), b.upper()))[0]) for a, b in EXC] == ["x", None, "y", None]

# benzene (practice item): 3N - 6 only
N_bz = 12
val.add("s213-bz-N", str(N_bz))
val.add("s213-bz-3N", str(3 * N_bz))
val.add("s213-bz-nvib", str(3 * N_bz - 6))

# ---------------------------------------------------------------------------------------------
# Psi4 run of Section 20.4 (In practice)
# ---------------------------------------------------------------------------------------------
with open(os.path.join(ROOT, "compute", "ch20", "ch20_04_psi4.json"), encoding="utf-8") as fh:
    run = json.load(fh)["listing_run"]
freqs = run["harmonic_frequencies_cm-1"]
irr = run["irreps_as_printed"]
assert freqs == sorted(freqs) and irr == ["A1", "A1", "B2"]
# Psi4's order is by rising wavenumber: bend, symmetric stretch, antisymmetric stretch
order_names = ["bend", "symmetric stretch", "antisymmetric stretch"]
book_species = {"symmetric stretch": w[0]["symmetry"], "bend": w[1]["symmetry"],
                "antisymmetric stretch": w[2]["symmetry"]}
for name, lab in zip(order_names, irr):
    assert book_species[name] == lab        # agrees with Table 1
for i, x in enumerate(freqs, 1):
    val.add(f"s213-psi-f{i}", sig(x, 4))    # whole cm-1, as Section 20.4 prints the run
val.add("s213-psi-ver", run["psi4_version"])
# in the xz plane the antisymmetric stretch would be B1: swap the roles of x and y
swap = {"A1": "A1", "A2": "A2", "B1": "B2", "B2": "B1"}
assert swap[irr[2]] == "B1"

val.write()
print("ch21_03: values written")
