"""Section 21.2 Representations and character tables: every number, both character tables,
Figure 1's values, the Quick example, the Worked example, the practice items, challenges and
solutions.

Writes compute/out/ch21_02.tex (\\opchemsetval lines) and figures/src/ch21_02_values.tex (the
TikZ values of Figure 1, a schematic without CSV).

The character tables are mathematics, not registry data. They are generated here from explicit
3 x 3 Cartesian matrices of the operations and checked (closure, classes, order, orthogonality,
normalization, dimensions); the script stops with an AssertionError if any check fails.

Conventions (packet 21-02, section 2; Section 21.1 states them):
- C2v: z along the C2 axis, the molecule in the yz plane, x perpendicular to it;
  sigma_v(xz) is the plane perpendicular to the molecule, sigma_v'(yz) the molecular plane.
  With this choice x is B1 and y is B2 (the labels of Section 20.1 and of Psi4).
- C3v: z along the C3 axis; the first sigma_v contains the x axis and N-H bond 1; bonds 2 and 3
  lie at azimuths 120 and 240 degrees; C3 turns counterclockwise by 120 degrees seen from +z.
- A matrix acts on the column of components of a vector (a displacement, or the arrow of a
  p orbital, a_x p_x + a_y p_y + a_z p_z), so D(R1 R2) = D(R1) D(R2): the right factor acts first.
- Functions: a linear function a.r has its coefficient vector a moved to M a; an axial vector
  (rotation R_x, R_y, R_z) to det(M) M a; a quadratic function r.Q.r has Q moved to M Q M^T.

Registry values used (registry/data.json): species.H2O.bond_angle_HOH_cccbdb (Figure 1 is drawn
with water's angle) and species.NH3.bond_angle_HNH_cccbdb (positions of the three H atoms from
which the N-H stretch permutations are found; the characters do not depend on the angle).

Registry check work/ch21/flags_registry.json: findings N1-N7 concern Chapter 22 values
(Birge-Sponer areas, Wien peak, CDMS line, Earth energy balance, D_0 of HBr/HI, AIRS data, Raman
band); none touches a value this script reads.
"""
import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import ROOT, Values, sig, species  # noqa: E402

val = Values("ch21_02")
TOL = 1e-9


def ival(x):
    """An integer-valued result as a string ('-1' prints a true minus inside math)."""
    r = round(x)
    assert abs(x - r) < TOL, x
    return str(int(r))


# ---------------------------------------------------------------------------------------
# Operations as 3 x 3 Cartesian matrices
# ---------------------------------------------------------------------------------------


def rot_z(deg):
    t = math.radians(deg)
    return np.array([[math.cos(t), -math.sin(t), 0.0],
                     [math.sin(t), math.cos(t), 0.0],
                     [0.0, 0.0, 1.0]])


def refl_vertical(phi_deg):
    """Reflection in the vertical plane that contains z and the direction at azimuth phi."""
    t = math.radians(2 * phi_deg)
    return np.array([[math.cos(t), math.sin(t), 0.0],
                     [math.sin(t), -math.cos(t), 0.0],
                     [0.0, 0.0, 1.0]])


I3 = np.eye(3)
C2V = {"E": I3,
       "C2": rot_z(180),
       "sxz": refl_vertical(0),      # contains x and z: y -> -y
       "syz": refl_vertical(90)}     # contains y and z: x -> -x (the molecular plane)
assert np.allclose(C2V["C2"], np.diag([-1, -1, 1]))
assert np.allclose(C2V["sxz"], np.diag([1, -1, 1]))
assert np.allclose(C2V["syz"], np.diag([-1, 1, 1]))

C3V = {"E": I3,
       "C3": rot_z(120),
       "C3sq": rot_z(240),
       "sv1": refl_vertical(0),      # contains x and bond 1
       "sv2": refl_vertical(120),    # contains bond 2
       "sv3": refl_vertical(240)}    # contains bond 3


def find(ops, M):
    for k, A in ops.items():
        if np.allclose(A, M, atol=1e-9):
            return k
    return None


def group_checks(ops):
    """Closure, identity, inverses; returns the classes (lists of names) and the order h."""
    names = list(ops)
    for a, b in itertools.product(names, names):
        assert find(ops, ops[a] @ ops[b]) is not None, ("not closed", a, b)
    for a in names:
        assert find(ops, np.linalg.inv(ops[a])) is not None, ("no inverse", a)
    classes, seen = [], set()
    for a in names:
        if a in seen:
            continue
        cl = []
        for g in names:
            k = find(ops, ops[g] @ ops[a] @ np.linalg.inv(ops[g]))
            if k not in cl:
                cl.append(k)
        cl.sort(key=names.index)
        classes.append(cl)
        seen.update(cl)
    return classes, len(names)


cl2, h2 = group_checks(C2V)
cl3, h3 = group_checks(C3V)
assert h2 == 4 and len(cl2) == 4 and all(len(c) == 1 for c in cl2)
assert h3 == 6 and cl3 == [["E"], ["C3", "C3sq"], ["sv1", "sv2", "sv3"]], cl3
# the product used in the text and in Math note 1: C2 after sigma_v(xz) is sigma_v'(yz)
assert find(C2V, C2V["C2"] @ C2V["sxz"]) == "syz"
# order matters in C3v (practice item): C3 sv1 = sv3, sv1 C3 = sv2
assert find(C3V, C3V["C3"] @ C3V["sv1"]) == "sv3"
assert find(C3V, C3V["sv1"] @ C3V["C3"]) == "sv2"

val.add("s212-c2v-h", str(h2))
val.add("s212-c3v-h", str(h3))
val.add("s212-c3v-n-c3", str(len(cl3[1])))
val.add("s212-c3v-n-sv", str(len(cl3[2])))
val.add("s212-c2v-nclass", str(len(cl2)))
val.add("s212-c3v-nclass", str(len(cl3)))
# the same counts spelled out for prose (style_guide 7: one to nine in words)
WORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}
val.add("s212-c2v-h-word", WORD[h2])
val.add("s212-c3v-h-word", WORD[h3])
val.add("s212-c3v-n-sv-word", WORD[len(cl3[2])])
val.add("s212-c2v-nclass-word", WORD[len(cl2)])

# ---------------------------------------------------------------------------------------
# Representations of functions: matrices on a basis, characters
# ---------------------------------------------------------------------------------------


def act_linear(M, a):
    return M @ a


def act_axial(M, a):
    return np.linalg.det(M) * (M @ a)


def act_quad(M, Q):
    return M @ Q @ M.T


def rep(ops, basis, act):
    """Matrices D(R) on a basis (list of arrays), from the action; asserts invariance."""
    B = np.array([np.ravel(b) for b in basis]).T          # columns = basis vectors
    D = {}
    for k, M in ops.items():
        img = np.array([np.ravel(act(M, b)) for b in basis]).T
        coef, *_ = np.linalg.lstsq(B, img, rcond=None)
        assert np.allclose(B @ coef, img, atol=1e-9), ("basis not invariant", k)
        D[k] = coef
    for a, b in itertools.product(ops, ops):              # homomorphism
        ab = find(ops, ops[a] @ ops[b])
        assert np.allclose(D[a] @ D[b], D[ab], atol=1e-9), (a, b)
    return D


def chars(D, classes):
    """Character per class (checked equal within a class)."""
    out = []
    for cl in classes:
        tr = [np.trace(D[k]) for k in cl]
        assert np.allclose(tr, tr[0]), ("class members differ", cl, tr)
        out.append(float(round(tr[0], 9)) + 0.0)
    return out


ex, ey, ez = np.eye(3)


def Q(*pairs):
    """Symmetric matrix of a quadratic form from (coefficient, i, j) terms."""
    q = np.zeros((3, 3))
    for c, i, j in pairs:
        q[i, j] += c / 2
        q[j, i] += c / 2
    return q


QUAD = {"x2": Q((1, 0, 0)), "y2": Q((1, 1, 1)), "z2": Q((1, 2, 2)), "xy": Q((1, 0, 1)),
        "xz": Q((1, 0, 2)), "yz": Q((1, 1, 2)), "x2+y2": Q((1, 0, 0), (1, 1, 1)),
        "x2-y2": Q((1, 0, 0), (-1, 1, 1))}

# ---------------------------------------------------------------------------------------
# Irreducible representations: C2v from x, y, z, R_z; C3v from z, R_z and the pair (x, y)
# ---------------------------------------------------------------------------------------


def mulliken(chi, dim, i_principal, i_sigma):
    """Label from the rules in the text: A/B by the principal rotation, E for two dimensions,
    subscript 1/2 by the first mirror plane of the table."""
    if dim == 2:
        return "E"
    letter = "A" if chi[i_principal] > 0 else "B"
    return letter + ("1" if chi[i_sigma] > 0 else "2")


def irreps(ops, classes, seeds, i_principal, i_sigma):
    h = len(ops)
    sizes = [len(c) for c in classes]
    table = {}
    for basis, act in seeds:
        chi = chars(rep(ops, basis, act), classes)
        dim = int(round(chi[0]))
        norm = sum(g * x * x for g, x in zip(sizes, chi))
        assert abs(norm - h) < TOL, ("not irreducible", chi)        # sum of squares = h
        lab = mulliken(chi, dim, i_principal, i_sigma)
        if lab in table:
            assert np.allclose(table[lab], chi)
        table[lab] = chi
    labs = list(table)
    for a, b in itertools.combinations(labs, 2):                    # orthogonal rows
        s = sum(g * x * y for g, x, y in zip(sizes, table[a], table[b]))
        assert abs(s) < TOL, ("rows not orthogonal", a, b)
    assert sum(int(round(table[k][0])) ** 2 for k in labs) == h      # squared dimensions
    assert len(labs) == len(classes)                                 # as many species as classes
    return table


T2 = irreps(C2V, cl2, [([ez], act_linear), ([QUAD["xy"]], act_quad),
                       ([ex], act_linear), ([ey], act_linear)], 1, 2)
T3 = irreps(C3V, cl3, [([ez], act_linear), ([ez], act_axial),
                       ([ex, ey], act_linear)], 1, 2)
ROWS2 = ["A1", "A2", "B1", "B2"]
ROWS3 = ["A1", "A2", "E"]
assert sorted(T2) == sorted(ROWS2) and sorted(T3) == sorted(ROWS3)
COLS2 = ["e", "c2", "sxz", "syz"]
COLS3 = ["e", "c3", "sv"]
for lab in ROWS2:
    for c, x in zip(COLS2, T2[lab]):
        val.add(f"s212-c2v-{lab.lower()}-{c}", ival(x))
for lab in ROWS3:
    for c, x in zip(COLS3, T3[lab]):
        val.add(f"s212-c3v-{lab.lower()}-{c}", ival(x))
assert T2["A1"] == [1, 1, 1, 1] and T3["A1"] == [1, 1, 1]           # totally symmetric first


def reduce(chi, table, classes, h):
    sizes = [len(c) for c in classes]
    out = {}
    for lab, row in table.items():
        s = round(sum(g * a * b for g, a, b in zip(sizes, chi, row)), 9) + 0.0
        out[lab] = (s, round(s / h, 9) + 0.0)
    return out


def species_of(ops, classes, table, h, basis, act):
    chi = chars(rep(ops, basis, act), classes)
    red = reduce(chi, table, classes, h)
    found = [k for k, (s, n) in red.items() if abs(n) > TOL]
    assert len(found) == 1 and abs(red[found[0]][1] - 1) < TOL, (chi, red)
    return found[0]


# function columns of the tables, each assignment found by reduction
FUN2 = {"x": ([ex], act_linear), "y": ([ey], act_linear), "z": ([ez], act_linear),
        "Rx": ([ex], act_axial), "Ry": ([ey], act_axial), "Rz": ([ez], act_axial)}
for k in ("x2", "y2", "z2", "xy", "xz", "yz"):
    FUN2[k] = ([QUAD[k]], act_quad)
SP2 = {k: species_of(C2V, cl2, T2, h2, *v) for k, v in FUN2.items()}
assert SP2 == {"x": "B1", "y": "B2", "z": "A1", "Rx": "B2", "Ry": "B1", "Rz": "A2",
               "x2": "A1", "y2": "A1", "z2": "A1", "xy": "A2", "xz": "B1", "yz": "B2"}, SP2

FUN3 = {"z": ([ez], act_linear), "Rz": ([ez], act_axial), "(x,y)": ([ex, ey], act_linear),
        "(Rx,Ry)": ([ex, ey], act_axial), "x2+y2": ([QUAD["x2+y2"]], act_quad),
        "z2": ([QUAD["z2"]], act_quad), "(x2-y2,xy)": ([QUAD["x2-y2"], QUAD["xy"]], act_quad),
        "(xz,yz)": ([QUAD["xz"], QUAD["yz"]], act_quad)}
SP3 = {k: species_of(C3V, cl3, T3, h3, *v) for k, v in FUN3.items()}
assert SP3 == {"z": "A1", "Rz": "A2", "(x,y)": "E", "(Rx,Ry)": "E", "x2+y2": "A1",
               "z2": "A1", "(x2-y2,xy)": "E", "(xz,yz)": "E"}, SP3

TEX = {"x": "$x$", "y": "$y$", "z": "$z$", "Rx": "$R_x$", "Ry": "$R_y$", "Rz": "$R_z$",
       "x2": "$x^2$", "y2": "$y^2$", "z2": "$z^2$", "xy": "$xy$", "xz": "$xz$", "yz": "$yz$",
       "(x,y)": "$(x,\\ y)$", "(Rx,Ry)": "$(R_x,\\ R_y)$", "x2+y2": "$x^2+y^2$",
       "(x2-y2,xy)": "$(x^2-y^2,\\ xy)$", "(xz,yz)": "$(xz,\\ yz)$"}
LIN = ("x", "y", "z", "(x,y)", "Rx", "Ry", "Rz", "(Rx,Ry)")


def cells(sp, rows, prefix):
    for lab in rows:
        lin = [TEX[k] for k in sp if sp[k] == lab and k in LIN]
        quad = [TEX[k] for k in sp if sp[k] == lab and k not in LIN]
        val.add(f"{prefix}-{lab.lower()}-lin", ", ".join(lin))
        val.add(f"{prefix}-{lab.lower()}-quad", ", ".join(quad))


cells(SP2, ROWS2, "s212-c2v")
cells(SP3, ROWS3, "s212-c3v")
# the table notes list the quadratic functions; Table 2's note says A2 has none
assert dict(val.items)["s212-c3v-a2-quad"] == ""
assert all(dict(val.items)[f"s212-c2v-{k.lower()}-quad"] for k in ROWS2)

# ---------------------------------------------------------------------------------------
# Section text: oxygen's 2p orbitals in water (Figure 1, the trace, the reduction)
# ---------------------------------------------------------------------------------------
D2p = rep(C2V, [ex, ey, ez], act_linear)
for k in C2V:
    assert np.allclose(D2p[k], np.diag(np.diag(D2p[k])))            # diagonal for this basis
g2p = chars(D2p, cl2)
assert g2p == [3, -1, 1, 1]
for c, x in zip(COLS2, g2p):
    val.add(f"s212-g2p-{c}", ival(x))
red2p = reduce(g2p, T2, cl2, h2)
for lab in ROWS2:
    s, n = red2p[lab]
    if lab == "A1":                                                  # the only sum printed
        val.add(f"s212-n2p-{lab.lower()}-sum", ival(s))
    val.add(f"s212-n2p-{lab.lower()}", ival(n))
assert [red2p[k][1] for k in ROWS2] == [1, 0, 1, 1]                 # A1 + B1 + B2
# the diagonal entries of Figure 1 (orbital x operation), for the figure's values file
GRID = {orb: [ival(D2p[k][i, i]) for k in C2V] for i, orb in enumerate(("Px", "Py", "Pz"))}
assert GRID == {"Px": ["1", "-1", "1", "-1"], "Py": ["1", "-1", "-1", "1"],
                "Pz": ["1", "1", "1", "1"]}
# the three one-dimensional pieces are rows of Table 1
assert [float(x) for x in (1, -1, 1, -1)] == T2["B1"] and T2["B2"] == [1, -1, -1, 1]
# a second basis (Math note 2): p_x and two p orbitals along the O-H bonds (water's angle);
# C2 swaps the bond orbitals, its matrix is not diagonal, and its trace is unchanged
th_w = math.radians(species("H2O", "bond_angle_HOH_cccbdb") / 2)
b1 = np.array([0.0, math.sin(th_w), math.cos(th_w)])
b2 = np.array([0.0, -math.sin(th_w), math.cos(th_w)])
Dalt = rep(C2V, [ex, b1, b2], act_linear)
assert np.allclose(Dalt["C2"], np.array([[-1, 0, 0], [0, 0, 1], [0, 1, 0]]))
assert chars(Dalt, cl2) == g2p
val.add("s212-alt-c2-tr", ival(np.trace(Dalt["C2"])))

# ---------------------------------------------------------------------------------------
# Quick example: the C3 rotation acting on (x, y, z); the second plane's matrix (same class)
# ---------------------------------------------------------------------------------------
ang = 360 // 3
val.add("s212-qe-ang", str(ang))
cos_s = sig(math.cos(math.radians(ang)), 1)          # -0.5, exact
sin_s = sig(math.sin(math.radians(ang)), 3)          # 0.866
assert cos_s == "-0.5" and sin_s == "0.866"
val.add("s212-qe-cos", cos_s)
val.add("s212-qe-cos-abs", cos_s.lstrip("-"))
val.add("s212-qe-sin", sin_s)
tr_qe = 2 * float(cos_s) + 1                          # from the printed entries
assert abs(tr_qe - np.trace(C3V["C3"])) < TOL
val.add("s212-qe-trace", ival(tr_qe))
# sigma_v' (bond 2, azimuth 120 deg): entries cos 240 and sin 240, trace still 1
M2 = C3V["sv2"]
assert abs(M2[0, 0] - float(cos_s)) < TOL and abs(M2[0, 1] + float(sin_s)) < 1e-3
val.add("s212-sv2-ang", str(2 * ang))
tr_sv2 = float(cos_s) - float(cos_s) + 1
assert abs(tr_sv2 - np.trace(M2)) < TOL and abs(np.trace(C3V["sv1"]) - tr_sv2) < TOL
# the rotation formula's check in the text: (1, 0) -> (cos, sin), (0, 1) -> (-sin, cos)
assert np.allclose(C3V["C3"][:2, 0], [math.cos(math.radians(ang)), math.sin(math.radians(ang))])
assert np.allclose(C3V["C3"][:2, 1], [-math.sin(math.radians(ang)), math.cos(math.radians(ang))])
g3xyz = chars(rep(C3V, [ex, ey, ez], act_linear), cl3)
assert g3xyz == [3, 0, 1]

# ---------------------------------------------------------------------------------------
# Worked example: the three N-H stretches of ammonia (C3v)
# ---------------------------------------------------------------------------------------
th_nh3 = species("NH3", "bond_angle_HNH_cccbdb")      # H-N-H angle, degrees
# H positions on unit bonds: equal angles to the axis; cos(HNH) = cos^2 b + sin^2 b cos 120
cb2 = (math.cos(math.radians(th_nh3)) - math.cos(math.radians(120))) / (1 - math.cos(math.radians(120)))
beta = math.acos(math.sqrt(cb2))                       # angle of each bond from the -z axis
bonds = [np.array([math.sin(beta) * math.cos(math.radians(phi)),
                   math.sin(beta) * math.sin(math.radians(phi)), -math.cos(beta)])
         for phi in (0, 120, 240)]
for a, b in itertools.combinations(bonds, 2):
    assert abs(math.degrees(math.acos(a @ b)) - th_nh3) < 1e-6


def perm_matrix(M):
    """Each stretch vector is carried onto a stretch vector: a permutation matrix."""
    P = np.zeros((3, 3))
    for j, b in enumerate(bonds):
        hits = [i for i, c in enumerate(bonds) if np.allclose(M @ b, c, atol=1e-9)]
        assert len(hits) == 1
        P[hits[0], j] = 1
    return P


Dnh = {k: perm_matrix(M) for k, M in C3V.items()}
for a, b in itertools.product(C3V, C3V):
    assert np.allclose(Dnh[a] @ Dnh[b], Dnh[find(C3V, C3V[a] @ C3V[b])])
gnh = chars(Dnh, cl3)
assert gnh == [3, 0, 1]
for c, x in zip(COLS3, gnh):
    val.add(f"s212-gnh-{c}", ival(x))
rednh = reduce(gnh, T3, cl3, h3)
for lab in ROWS3:
    s, n = rednh[lab]
    if lab != "A2":                                                  # A2's sum is not printed
        val.add(f"s212-nnh-{lab.lower()}-sum", ival(s))
    val.add(f"s212-nnh-{lab.lower()}", ival(n))
assert [rednh[k][1] for k in ROWS3] == [1, 0, 1]                    # A1 + E
# Your turn: nitrogen's 2p orbitals transform like (x, y, z): characters from the Quick example
# (C3) and the plane containing x (diag(1, -1, 1)); reduce to A1 + E
assert g3xyz == gnh
for c, x in zip(COLS3, g3xyz):
    val.add(f"s212-yt-{c}", ival(x))
redyt = reduce(g3xyz, T3, cl3, h3)
assert [redyt[k][1] for k in ROWS3] == [1, 0, 1]
val.add("s212-c3v-n-e", str(len(cl3[0])))

# ---------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------


def prc_ch21_chr_dcm():
    """CH2Cl2, the Cl atoms in the yz plane (stated in the item): the two C-Cl stretches."""
    cl = [np.array([0.0, s, 0.6]) for s in (1.0, -1.0)]   # schematic positions in the yz plane

    def pm(M):
        P = np.zeros((2, 2))
        for j, b in enumerate(cl):
            i = [i for i, c in enumerate(cl) if np.allclose(M @ b, c)][0]
            P[i, j] = 1
        return P
    D = {k: pm(M) for k, M in C2V.items()}
    chi = chars(D, cl2)
    assert chi == [2, 0, 0, 2]
    for c, x in zip(COLS2, chi):
        val.add(f"s212-dcm-{c}", ival(x))
    red = reduce(chi, T2, cl2, h2)
    for lab in ROWS2:
        val.add(f"s212-dcm-{lab.lower()}-sum", ival(red[lab][0]))
        val.add(f"s212-dcm-{lab.lower()}", ival(red[lab][1]))
    assert [red[k][1] for k in ROWS2] == [1, 0, 0, 1]                # A1 + B2


def prc_ch21_chr_pair():
    """(xz, yz): C3 turns xz into cos(120) xz + sin(120) yz (printed cos and sin), so the two
    form the E pair of C3v; in C2v each operation keeps or reverses xz alone (B1)."""
    D = rep(C3V, [QUAD["xz"], QUAD["yz"]], act_quad)
    assert np.allclose(D["C3"][:, 0], [float(cos_s), float(sin_s)], atol=1e-3)
    assert SP3["(xz,yz)"] == "E" and SP2["xz"] == "B1" and SP2["yz"] == "B2"
    Dw = rep(C2V, [QUAD["xz"]], act_quad)
    assert [ival(Dw[k][0, 0]) for k in C2V] == ["1", "-1", "1", "-1"]


def prc_ch21_chr_rotation():
    """R_x in C2v (curved arrow about x): kept by E and by the molecular plane, reversed by C2
    and by sigma_v(xz); the row B2 (the solution prints the B2 keys of Table 1)."""
    chi = chars(rep(C2V, [ex], act_axial), cl2)
    assert chi == T2["B2"] == [1, -1, -1, 1]


def prc_ch21_chr_product():
    """E representation of C3v: D(C3) D(sv) and D(sv) D(C3) from the printed entries."""
    c, s = float(cos_s), float(sin_s)
    C3 = np.array([[c, -s], [s, c]])
    S1 = np.array([[1, 0], [0, -1]])
    P1, P2 = C3 @ S1, S1 @ C3
    # compare with the exact matrices of sigma_v'' (bond 3) and sigma_v' (bond 2)
    assert np.allclose(P1, C3V["sv3"][:2, :2], atol=1e-3)
    assert np.allclose(P2, C3V["sv2"][:2, :2], atol=1e-3)
    assert not np.allclose(P1, P2)
    val.add("s212-prd-tr", ival(np.trace(P1)))
    assert abs(P1[0, 0] - c) < TOL and abs(P1[0, 1] - s) < TOL and abs(P1[1, 1] + c) < TOL
    assert abs(P2[0, 1] + s) < TOL and abs(P2[1, 0] + s) < TOL


def prc_ch21_chr_orthogonal():
    """Rows A2 and E of Table 2: weighted product zero; E squared sums to h."""
    sizes = [len(cl) for cl in cl3]
    terms = [g * a * b for g, a, b in zip(sizes, T3["A2"], T3["E"])]
    assert sum(terms) == 0
    for c, t in zip(COLS3, terms):
        val.add(f"s212-ort-{c}", ival(t))
    val.add("s212-ort-sum", ival(sum(terms)))
    sq = [g * a * a for g, a in zip(sizes, T3["E"])]
    for c, t in zip(COLS3, sq):
        val.add(f"s212-ort-sq-{c}", ival(t))
    val.add("s212-ort-sq-sum", ival(sum(sq)))
    assert sum(sq) == h3


def prc_ch21_chr_chloroform():
    """CHCl3: the C-H stretch plus the three C-Cl stretches, C3v."""
    chi = [a + b for a, b in zip([1, 1, 1], gnh)]       # C-H on the axis is never moved
    # check the C-H vector directly: it lies along z
    assert chars(rep(C3V, [ez], act_linear), cl3) == [1, 1, 1]
    assert chi == [4, 1, 2]
    for c, x in zip(COLS3, chi):
        val.add(f"s212-chl3-{c}", ival(x))
    red = reduce(chi, T3, cl3, h3)
    for lab in ROWS3:                       # coefficients: own keys (s212-chl3-e is chi(E))
        val.add(f"s212-chl3-n-{lab.lower()}-sum", ival(red[lab][0]))
        val.add(f"s212-chl3-n-{lab.lower()}", ival(red[lab][1]))
    assert [red[k][1] for k in ROWS3] == [2, 0, 1]                   # 2A1 + E
    assert sum(T3[k][0] * red[k][1] for k in ROWS3) == chi[0]         # dimensions add to 4


def chl_ch21_chr_dorbitals():
    """The five d orbitals in C2v: characters, reduction, and a slip that gives fractions."""
    basis = [QUAD["z2"] - (QUAD["x2"] + QUAD["y2"]) / 2, QUAD["x2-y2"], QUAD["xy"], QUAD["xz"],
             QUAD["yz"]]
    D = rep(C2V, basis, act_quad)
    for k in C2V:
        assert np.allclose(D[k], np.diag(np.diag(D[k])))
    chi = chars(D, cl2)
    assert chi == [5, 1, 1, 1]
    for c, x in zip(COLS2, chi):
        val.add(f"s212-d5-{c}", ival(x))
    red = reduce(chi, T2, cl2, h2)
    for lab in ROWS2:
        val.add(f"s212-d5-{lab.lower()}-sum", ival(red[lab][0]))
        val.add(f"s212-d5-{lab.lower()}", ival(red[lab][1]))
    assert [red[k][1] for k in ROWS2] == [2, 1, 1, 1]
    # the slip of part (c): C2 taken to reverse d_xy (basis index 2) instead of keeping it;
    # the wrong character follows from flipping that one diagonal entry
    Dbad = np.array(D["C2"])
    assert abs(Dbad[2, 2] - 1) < TOL
    Dbad[2, 2] = -1
    bad = [chi[0], float(round(np.trace(Dbad), 9)) + 0.0, chi[2], chi[3]]
    assert bad == [5, -1, 1, 1]
    redb = reduce(bad, T2, cl2, h2)
    for lab in ROWS2:
        s, n = redb[lab]
        val.add(f"s212-d5bad-{lab.lower()}-sum", ival(s))
        val.add(f"s212-d5bad-{lab.lower()}", f"{n:.1f}")       # exact quarters: 1.5, 0.5
    assert [redb[k][1] for k in ROWS2] == [1.5, 0.5, 1.5, 1.5]
    val.add("s212-d5bad-c2", ival(bad[1]))


def chl_ch21_chr_six():
    """Classes from the matrices: the three reflections of C3v on (x, y, z) have different
    matrices and one trace; sigma_v C3 sigma_v = C3^2 (2 x 2 blocks from the printed entries)."""
    c, s = float(cos_s), float(sin_s)
    for k, phi in (("sv1", 0), ("sv2", 120), ("sv3", 240)):
        M = C3V[k]
        assert abs(M[0, 0] - math.cos(math.radians(2 * phi))) < TOL
        val.add(f"s212-six-tr-{k}", ival(np.trace(M)))
        if phi:                                       # 2phi = 0 for the first plane: not printed
            val.add(f"s212-six-2phi-{k}", str(2 * phi))
    assert len({ival(np.trace(C3V[k])) for k in ("sv1", "sv2", "sv3")}) == 1
    # sigma_v1 C3 sigma_v1 from the printed 2 x 2 blocks
    S1 = np.array([[1, 0], [0, -1]])
    C3 = np.array([[c, -s], [s, c]])
    conj = S1 @ C3 @ S1
    assert np.allclose(conj, np.array([[c, s], [-s, c]]))
    assert np.allclose(conj, C3V["C3sq"][:2, :2], atol=1e-3)
    assert find(C3V, C3V["sv1"] @ C3V["C3"] @ C3V["sv1"]) == "C3sq"
    val.add("s212-six-c3sq-tr", ival(np.trace(C3V["C3sq"])))


def chl_ch21_chr_classes():
    """Number of species = number of classes; sum of squared dimensions = h."""
    val.add("s212-cls-c2v-dimsq", ival(sum(T2[k][0] ** 2 for k in ROWS2)))
    val.add("s212-cls-c3v-dimsq", ival(sum(T3[k][0] ** 2 for k in ROWS3)))


prc_ch21_chr_dcm()
prc_ch21_chr_pair()
prc_ch21_chr_rotation()
prc_ch21_chr_product()
prc_ch21_chr_orthogonal()
prc_ch21_chr_chloroform()
chl_ch21_chr_dorbitals()
chl_ch21_chr_six()
chl_ch21_chr_classes()

# ---------------------------------------------------------------------------------------
# Figure 1 (TikZ schematic): values file, alt text and long description
# ---------------------------------------------------------------------------------------
th_h2o = species("H2O", "bond_angle_HOH_cccbdb")
half = math.radians(th_h2o / 2)
L = 0.62                                                # drawn O-H length, cm
SIGN = {"1": "+1", "-1": "-1"}
with open(os.path.join(ROOT, "figures", "src", "ch21_02_values.tex"), "w", encoding="utf-8") as fh:
    fh.write("% Generated by compute/ch21/ch21_02.py; do not edit.\n")
    # oxygen at the top, hydrogen atoms below, z up, as in Figures 21.1 and 21.4 (chapter flag C5)
    fh.write("\\def\\wHx{%.3f}\n\\def\\wHy{%.3f}\n" % (L * math.sin(half), -L * math.cos(half)))
    for orb, row in GRID.items():
        for col, x in zip(("E", "Ctwo", "Sxz", "Syz"), row):
            fh.write("\\def\\grid%s%s{%s}\n" % (orb, col, SIGN[x]))
            # no cell shading: shading marks positive lobes in the drawings (build flag B8)
            fh.write("\\def\\fill%s%s{%s}\n" % (orb, col, "white"))

val.add("s212-fig-alt", (
    "Water's three oxygen 2p orbitals and a grid of +1 and −1: each operation of the molecule "
    "keeps each orbital or reverses its sign."))
long = (
    "Schematic. The page is the molecular plane, yz, with oxygen above the two hydrogen "
    "atoms and z up along the dotted twofold axis; x points out of the page, drawn "
    "slanting down to the left. Rows show px, py, and pz, each with a shaded positive lobe marked + and an unshaded "
    "negative lobe marked −; the positive lobes point toward the viewer, to the right, and up. "
    "Columns give E, C2, σv(xz), and σv′(yz). E moves nothing. C2, the "
    "half turn about z, carries the right lobe of py to the left and the front lobe of px to the "
    "back, so both reverse sign, while pz, on the axis, keeps its sign. The plane σv(xz), "
    "perpendicular to the page, swaps the two lobes of py only. The molecular plane σv′(yz) "
    "swaps the front and back lobes of px only. Every cell is accordingly +1 or −1.")
val.add("s212-fig-long", long)
assert len(long.split()) <= 150, len(long.split())

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    if key.endswith(("-alt", "-long")):
        assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
# a key written twice would let the second value win silently (build flag B1)
_keys = [k for k, _ in val.items]
assert len(_keys) == len(set(_keys)), sorted({k for k in _keys if _keys.count(k) > 1})
val.write()
print("values written:", len(val.items))
print("C2v classes", cl2, "C3v classes", cl3)
print("C2v", T2)
print("C3v", T3)
print("functions C2v", SP2)
print("functions C3v", SP3)
print("2p", g2p, {k: v[1] for k, v in red2p.items()}, "NH", gnh, {k: v[1] for k, v in rednh.items()})
