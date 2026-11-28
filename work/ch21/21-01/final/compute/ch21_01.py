"""Section 21.1 Symmetry operations and point groups.

Every number of the section, its practice items, challenges and solutions, the C2v group table
(Table 1), and the values file of Figure 1 (the symmetry elements of water and ammonia, TikZ,
figures/src/ch21_01_elements.tex). Figure 2 (the flow chart, figures/src/ch21_01_chart.tex) has no
numbers.

Writes compute/out/ch21_01.tex (\\opchemsetval lines) and figures/src/ch21_01_values.tex.

How the counts are made. Chapter 21 is mostly counting, and the counts are results: the order of a
group, the number of axes or planes of a molecule. They are never typed. For every molecule the
script builds a model geometry, finds all orthogonal 3 x 3 matrices that carry the set of atoms onto
itself (find_ops), classifies each matrix as E, C_n^k, sigma, i or S_n^k (classify), and runs the
flow chart of Figure 2 on the result (flowchart). The group names that the text prints are notation;
the script asserts that the flow chart gives each of them, so the build stops if a name in the text
and the operations of the molecule disagree. Polarity is decided from the vectors that every
operation leaves unchanged, chirality from the presence of an operation with determinant -1.

Model geometries. Water, ammonia and sulfur dioxide use the measured bond lengths and angles of the
registry (they also set Figure 1); ozone (P3) takes the SO2 shape, and HCN and OCS (P1) their
registry bond lengths (editor, 2026-11-15, numbers flag N5). The other molecules are idealized shapes (regular tetrahedra,
hexagons, octahedra; generic bond lengths of about 1 to 2 angstrom) because only their symmetry is
used and none of their coordinates is printed. Glycine, alanine and [Co(en)3]3+ are point models
(each substituent or chelate ring a single pseudo-atom); the note says so.

Registry values used (registry/data.json):
  species.SO2.dipole_moment_cccbdb (1.633 D), species.H2O.dipole_moment_cccbdb (1.857 D),
  species.NH3.dipole_moment_cccbdb (1.476 D), species.OCS.dipole_moment_cccbdb (0.715 D)
      measured dipoles, printed as the CCCBDB prints them (0.001 D)
  species.HCN.bond_length_CH_cccbdb, bond_length_CN_cccbdb; species.OCS.bond_length_CO_cccbdb,
  bond_length_CS_cccbdb   the linear models of HCN and OCS (not printed)
  species.SO2.bond_angle_OSO_cccbdb, bond_length_SO_cccbdb; species.H2O.bond_angle_HOH_cccbdb,
  bond_length_OH_cccbdb; species.NH3.bond_angle_HNH_cccbdb, bond_length_NH_cccbdb
      geometries for the entry, for the models and for Figure 1
  species.CO2.bond_length_CO_cccbdb   the linear model of CO2 (not printed)

Registry check (work/ch21/flags_registry.json, N1-N7): every finding concerns Chapter 22 values
(Birge-Sponer areas, the Wien peak, CO line numbering, the Earth's energy balance, HBr/HI enthalpies,
the outgoing-infrared data, a Raman source). None touches a value used here; nothing to handle.
The measured 0.000 D of CO2 (species.CO2.dipole_moment_cccbdb) is not printed: the text says that
the dipole of CO2 is zero by symmetry (packet, chapter-wide rule).
"""
import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, sig, species  # noqa: E402,F401

FIG = os.path.join(ROOT, "figures")
os.makedirs(os.path.join(FIG, "src"), exist_ok=True)
val = Values("ch21_01")
TOL = 1e-6
WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def word(n):
    """Numbers one to nine in words, larger ones as numerals (style guide 7)."""
    return WORDS[n] if 0 <= n <= 9 else str(n)


def entry(name, prop):
    return DATA["species"][name][prop]


def printed(name, prop):
    """A registry value with the digits its source prints (the 'printed' string where stored)."""
    e = entry(name, prop)
    return e.get("printed", repr(e["value"]))


# ---------------------------------------------------------------------------------------------
# Symmetry operations from coordinates
# ---------------------------------------------------------------------------------------------
def centered(atoms):
    xyz = np.array([a[1] for a in atoms], dtype=float)
    return [a[0] for a in atoms], xyz - xyz.mean(axis=0)


def maps_onto(R, el, xyz, tol=1e-4):
    moved = xyz @ R.T
    for e, p in zip(el, moved):
        if not any(e == e2 and np.linalg.norm(p - q) < tol for e2, q in zip(el, xyz)):
            return False
    return True


def frame(a, b):
    u = a / np.linalg.norm(a)
    w = np.cross(a, b)
    w /= np.linalg.norm(w)
    return np.column_stack([u, np.cross(w, u), w])


def is_linear(xyz):
    return np.linalg.matrix_rank(xyz, tol=1e-6) <= 1


def find_ops(atoms):
    """All orthogonal matrices that carry the (nonlinear) molecule onto itself."""
    el, xyz = centered(atoms)
    assert not is_linear(xyz)
    norms = np.linalg.norm(xyz, axis=1)
    ia = int(np.argmax(norms))
    a = xyz[ia]
    cr = [np.linalg.norm(np.cross(a, p)) for p in xyz]
    ib = int(np.argmax(cr))
    b = xyz[ib]
    F = frame(a, b)
    ops = []
    for j, k in itertools.product(range(len(el)), repeat=2):
        if el[j] != el[ia] or el[k] != el[ib]:
            continue
        a2, b2 = xyz[j], xyz[k]
        if (abs(np.linalg.norm(a2) - norms[ia]) > 1e-4 or abs(np.linalg.norm(b2) - norms[ib]) > 1e-4
                or abs(a2 @ b2 - a @ b) > 1e-4):
            continue
        F2 = frame(a2, b2)
        for s in (1, -1):
            R = F2 @ np.diag([1, 1, s]) @ F.T
            if maps_onto(R, el, xyz) and not any(np.allclose(R, Q, atol=1e-6) for Q in ops):
                ops.append(R)
    return ops


def rational_angle(theta):
    """theta = 2 pi k / n with the smallest n (n <= 12); returns (n, k)."""
    for n in range(1, 13):
        k = theta * n / (2 * math.pi)
        if abs(k - round(k)) < 1e-6:
            return n, int(round(k))
    raise ValueError(theta)


def axis_of(M, ev):
    w, v = np.linalg.eig(M)
    i = int(np.argmin(abs(w - ev)))
    u = np.real(v[:, i])
    u /= np.linalg.norm(u)
    # a canonical sign for the line, so that u and -u count as one axis
    for c in u:
        if abs(c) > 1e-6:
            return u if c > 0 else -u
    return u


def classify(R):
    """('E',), ('C', n, k, axis), ('sigma', normal), ('i',) or ('S', n, k, axis)."""
    d = np.linalg.det(R)
    if d > 0:
        if np.allclose(R, np.eye(3), atol=1e-6):
            return ("E",)
        u = axis_of(R, 1.0)
        theta = math.acos(max(-1.0, min(1.0, (np.trace(R) - 1) / 2)))
        # sense of the rotation about u (right-hand rule)
        t = np.cross(u, [1.0, 0.3, 0.2]) if abs(u[0]) < 0.9 else np.cross(u, [0.2, 1.0, 0.3])
        if np.dot(u, np.cross(t, R @ t)) < 0:
            theta = 2 * math.pi - theta
        n, k = rational_angle(theta)
        return ("C", n, k, u)
    if np.allclose(R, -np.eye(3), atol=1e-6):
        return ("i",)
    if abs(np.trace(R) - 1) < 1e-6:
        return ("sigma", axis_of(R, -1.0))
    P = -R                                       # R = sigma_h C(phi), with -R a rotation by phi + pi
    u = axis_of(R, -1.0)
    phi = math.acos(max(-1.0, min(1.0, (np.trace(R) + 1) / 2)))
    t = np.cross(u, [1.0, 0.3, 0.2]) if abs(u[0]) < 0.9 else np.cross(u, [0.2, 1.0, 0.3])
    if np.dot(u, np.cross(t, R @ t)) < 0:
        phi = 2 * math.pi - phi
    n, k = rational_angle(phi)
    assert P is not None
    return ("S", n, k, u)


def same_line(u, v):
    return abs(abs(np.dot(u, v)) - 1) < 1e-6


class Sym:
    """The operations of one molecule, classified and counted."""

    def __init__(self, atoms):
        self.ops = find_ops(atoms)
        self.cls = [classify(R) for R in self.ops]
        self.order = len(self.ops)
        self.el, self.xyz = centered(atoms)
        axes = []                                # [axis, highest n]
        for c in self.cls:
            if c[0] == "C":
                for ax in axes:
                    if same_line(ax[0], c[3]):
                        ax[1] = max(ax[1], c[1])
                        break
                else:
                    axes.append([c[3], c[1]])
        self.axes = axes
        self.planes = [c[1] for c in self.cls if c[0] == "sigma"]
        self.has_i = any(c[0] == "i" for c in self.cls)
        self.improper = [c for c in self.cls if c[0] in ("S", "sigma", "i")]
        self.s_axes = []
        for c in self.cls:
            if c[0] == "S" and not any(same_line(u, c[3]) for u, _ in self.s_axes):
                self.s_axes.append((c[3], c[1]))

    def n_axes(self, n):
        return sum(1 for _, m in self.axes if m == n)

    def count(self, kind, n=None):
        return sum(1 for c in self.cls if c[0] == kind and (n is None or c[1] == n))

    def atoms_on(self, u):
        return sum(1 for p in self.xyz if np.linalg.norm(np.cross(p, u)) < 1e-4)

    def principal(self):
        nmax = max(m for _, m in self.axes)
        cand = [u for u, m in self.axes if m == nmax]
        # several axes of the highest order (D2 groups): take the one that is also an S_2n axis,
        # else the one through the most atoms (allene: the C=C=C line)
        for u in cand:
            if any(same_line(u, s) for s, m in self.s_axes if m == 2 * nmax):
                return u, nmax
        return max(cand, key=self.atoms_on), nmax

    def polar_dims(self):
        """Dimension of the space of vectors that every operation leaves unchanged."""
        A = np.vstack([R - np.eye(3) for R in self.ops])
        s = np.linalg.svd(A, compute_uv=False)
        return int(sum(s < 1e-6))

    def chiral(self):
        return not self.improper


def flowchart(atoms):
    """The flow chart of Figure 2. Returns (group name, answers)."""
    el, xyz = centered(atoms)
    if is_linear(xyz):
        inv = maps_onto(-np.eye(3), el, xyz)
        return ("Dinfh" if inv else "Cinfv"), None
    s = Sym(atoms)
    high = [m for _, m in s.axes if m >= 3]
    if len(high) >= 2:
        if 5 in high:
            g = "Ih"
        elif 4 in high:
            g = "Oh"
        else:
            g = "Td"
        return g, s
    if not s.axes:
        return ("Cs" if s.planes else "Ci" if s.has_i else "C1"), s
    u, n = s.principal()
    perp_c2 = sum(1 for v, m in s.axes if m >= 2 and abs(np.dot(u, v)) < 1e-6
                  and any(c[0] == "C" and c[1] == 2 and same_line(c[3], v) for c in s.cls))
    sigma_h = any(same_line(p, u) for p in s.planes)
    vertical = sum(1 for p in s.planes if abs(np.dot(p, u)) < 1e-6)
    if perp_c2 >= n:
        if sigma_h:
            return f"D{n}h", s
        if vertical >= n:
            return f"D{n}d", s
        return f"D{n}", s
    if sigma_h:
        return f"C{n}h", s
    if vertical >= n:
        return f"C{n}v", s
    if any(m == 2 * n and same_line(a, u) for a, m in s.s_axes):
        return f"S{2 * n}", s
    return f"C{n}", s


# ---------------------------------------------------------------------------------------------
# Model geometries (angstrom). Only water, ammonia and SO2 use measured values; see the docstring.
# ---------------------------------------------------------------------------------------------
def rad(deg):
    return math.radians(deg)


def bent(center, end, r, angle):
    """Triatomic in the yz plane, C2 axis along z (the book's C2v convention)."""
    h = rad(angle) / 2
    return [(center, (0, 0, 0)), (end, (0, r * math.sin(h), -r * math.cos(h))),
            (end, (0, -r * math.sin(h), -r * math.cos(h)))]


def ring(el, r, z=0.0, start=0.0, n=3):
    return [(el, (r * math.cos(rad(start + 360 * k / n)), r * math.sin(rad(start + 360 * k / n)), z))
            for k in range(n)]


def tetra(center, subs, r=1.09):
    dirs = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / math.sqrt(3)
    return [(center, (0, 0, 0))] + [(s, tuple(r * d)) for s, d in zip(subs, dirs)]


ang_HOH = entry("H2O", "bond_angle_HOH_cccbdb")["value"]
r_OH = entry("H2O", "bond_length_OH_cccbdb")["value"]
ang_HNH = entry("NH3", "bond_angle_HNH_cccbdb")["value"]
r_NH = entry("NH3", "bond_length_NH_cccbdb")["value"]
ang_OSO = entry("SO2", "bond_angle_OSO_cccbdb")["value"]
r_SO = entry("SO2", "bond_length_SO_cccbdb")["value"]
r_CO2 = entry("CO2", "bond_length_CO_cccbdb")["value"]
r_CH_hcn = entry("HCN", "bond_length_CH_cccbdb")["value"]
r_CN_hcn = entry("HCN", "bond_length_CN_cccbdb")["value"]
r_CO_ocs = entry("OCS", "bond_length_CO_cccbdb")["value"]
r_CS_ocs = entry("OCS", "bond_length_CS_cccbdb")["value"]

# ammonia: angle beta between an N-H bond and the C3 axis, from the H-N-H angle
sin_beta = 2 / math.sqrt(3) * math.sin(rad(ang_HNH) / 2)
beta = math.asin(sin_beta)
NH3_H = [("H", (r_NH * sin_beta * math.cos(rad(a)), r_NH * sin_beta * math.sin(rad(a)),
                -r_NH * math.cos(beta))) for a in (90, 210, 330)]

phi = (1 + math.sqrt(5)) / 2


def even_perms(v):
    x, y, z = v
    return [(x, y, z), (z, x, y), (y, z, x)]


def c60():
    pts = set()
    for base in [(0, 1, 3 * phi), (1, 2 + phi, 2 * phi), (phi, 2, phi ** 3)]:
        for signs in itertools.product((1, -1), repeat=3):
            v = tuple(s * c for s, c in zip(signs, base))
            for p in even_perms(v):
                pts.add(tuple(round(c, 9) for c in p))
    return [("C", p) for p in sorted(pts)]


def benzene_sub(cl_positions):
    out = ring("C", 1.39, n=6)
    for k in range(6):
        a = rad(60 * k)
        el, r = ("Cl", 3.12) if k in cl_positions else ("H", 2.47)
        out.append((el, (r * math.cos(a), r * math.sin(a), 0)))
    return out


def ethene_dichloro(cis):
    c1, c2 = (0.67, 0, 0), (-0.67, 0, 0)
    out = [("C", c1), ("C", c2), ("Cl", (1.5, 1.4, 0)), ("H", (1.2, -0.95, 0))]
    out += [("Cl", (-1.5, 1.4, 0)), ("H", (-1.2, -0.95, 0))] if cis else \
           [("Cl", (-1.5, -1.4, 0)), ("H", (-1.2, 0.95, 0))]
    return out


def h2o2(dihedral_half):
    """Twisted H-O-O-H; any half-twist other than 0 or 90 degrees gives C2 (a generic 50 is used)."""
    d = rad(dihedral_half)
    return [("O", (0, 0.74, 0)), ("O", (0, -0.74, 0)),
            ("H", (0.6 * math.cos(d), 1.0, 0.6 * math.sin(d))),
            ("H", (0.6 * math.cos(d), -1.0, -0.6 * math.sin(d)))]


def ethane(staggered):
    return ([("C", (0, 0, 0.77)), ("C", (0, 0, -0.77))] + ring("H", 1.02, 1.16, 0)
            + ring("H", 1.02, -1.16, 60 if staggered else 0))


def co_en3():
    """[Co(en)3]3+ as a point model: Co, six N of an octahedron (two triangles about z, turned by
    60 degrees), each en ring a single pseudo-atom bridging one upper and one lower N."""
    h, rN = 1.15, 1.63
    out = [("Co", (0, 0, 0))] + ring("N", rN, h, 0) + ring("N", rN, -h, 60)
    out += ring("ring", 2.9, 0, 30)               # bridges N(0, up)-N(60, down) and so on
    return out


MOL = {
    "H2O": bent("O", "H", r_OH, ang_HOH),
    "SO2": bent("S", "O", r_SO, ang_OSO),
    "CO2": [("C", (0, 0, 0)), ("O", (0, 0, r_CO2)), ("O", (0, 0, -r_CO2))],
    "NH3": [("N", (0, 0, 0))] + NH3_H,
    "CH4": tetra("C", ["H"] * 4),
    "C6H6": benzene_sub([]),
    "C60": c60(),
    "BF3": [("B", (0, 0, 0))] + ring("F", 1.31),
    "HOCl": [("O", (0, 0, 0)), ("H", (0.96, 0, 0)), ("Cl", (-0.43, 1.63, 0))],
    "CHBrClF": tetra("C", ["H", "Br", "Cl", "F"]),
    "allene": [("C", (0, 0, 0)), ("C", (0, 0, 1.31)), ("C", (0, 0, -1.31)),
               ("H", (0.93, 0, 1.86)), ("H", (-0.93, 0, 1.86)),
               ("H", (0, 0.93, -1.86)), ("H", (0, -0.93, -1.86))],
    "C2H4": [("C", (0.67, 0, 0)), ("C", (-0.67, 0, 0)), ("H", (1.23, 0.92, 0)),
             ("H", (1.23, -0.92, 0)), ("H", (-1.23, 0.92, 0)), ("H", (-1.23, -0.92, 0))],
    "trans-DCE": ethene_dichloro(cis=False),
    "cis-DCE": ethene_dichloro(cis=True),
    "H2O2": h2o2(50.0),
    "PCl5": [("P", (0, 0, 0)), ("Cl", (0, 0, 2.12)), ("Cl", (0, 0, -2.12))] + ring("Cl", 2.02),
    "SF6": [("S", (0, 0, 0))] + [("F", tuple(1.56 * np.array(v))) for v in
                                 [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]],
    "XeF4": [("Xe", (0, 0, 0))] + ring("F", 1.95, n=4),
    "HCN": [("H", (0, 0, -r_CH_hcn)), ("C", (0, 0, 0)), ("N", (0, 0, r_CN_hcn))],
    "OCS": [("O", (0, 0, -r_CO_ocs)), ("C", (0, 0, 0)), ("S", (0, 0, r_CS_ocs))],
    "C2H2": [("H", (0, 0, -1.66)), ("C", (0, 0, -0.60)), ("C", (0, 0, 0.60)), ("H", (0, 0, 1.66))],
    "ethane-staggered": ethane(True),
    "ethane-eclipsed": ethane(False),
    "o-DCB": benzene_sub([0, 1]),
    "m-DCB": benzene_sub([0, 2]),
    "p-DCB": benzene_sub([0, 3]),
    "alanine": tetra("C", ["H", "Me", "Am", "Cx"], 1.5),
    "glycine": tetra("C", ["H", "H", "Am", "Cx"], 1.5),
    "Co(en)3": co_en3(),
}

# the groups that the text, Figure 2, the Worked example, the practice items and the challenges
# print: a disagreement stops the build
EXPECT = {
    "H2O": "C2v", "SO2": "C2v", "CO2": "Dinfh", "NH3": "C3v", "CH4": "Td", "C6H6": "D6h",
    "C60": "Ih", "BF3": "D3h", "HOCl": "Cs", "CHBrClF": "C1", "allene": "D2d", "C2H4": "D2h",
    "trans-DCE": "C2h", "cis-DCE": "C2v", "H2O2": "C2", "PCl5": "D3h", "SF6": "Oh",
    "XeF4": "D4h", "HCN": "Cinfv", "OCS": "Cinfv", "C2H2": "Dinfh", "ethane-staggered": "D3d",
    "ethane-eclipsed": "D3h", "o-DCB": "C2v", "m-DCB": "C2v", "p-DCB": "D2h", "alanine": "C1",
    "glycine": "Cs", "Co(en)3": "D3",
}
# polar (a dipole allowed) and chiral, as the text and the solutions state them
POLAR = {"H2O", "SO2", "NH3", "HOCl", "CHBrClF", "cis-DCE", "H2O2", "HCN", "OCS", "o-DCB", "m-DCB",
         "alanine", "glycine"}
CHIRAL = {"CHBrClF", "H2O2", "alanine", "Co(en)3"}

SYM = {}
for name, atoms in MOL.items():
    g, s = flowchart(atoms)
    assert g == EXPECT[name], (name, g)
    SYM[name] = s
    if s is None:                                # linear: polar unless centrosymmetric
        polar, chiral = (g == "Cinfv"), False
    else:
        polar, chiral = s.polar_dims() > 0, s.chiral()
    assert polar == (name in POLAR), (name, "polar", polar)
    assert chiral == (name in CHIRAL), (name, "chiral", chiral)

# the truncated icosahedron: 60 atoms, 90 equal edges
c = np.array([p for _, p in MOL["C60"]])
dist = np.linalg.norm(c[:, None] - c[None], axis=2)
dmin = dist[dist > 1e-9].min()
assert len(c) == 60 and int((abs(dist - dmin) < 1e-6).sum()) // 2 == 90

# ---------------------------------------------------------------------------------------------
# The entry: measured dipoles and shapes
# ---------------------------------------------------------------------------------------------
val.add("s211-mu-so2", printed("SO2", "dipole_moment_cccbdb"))
val.add("s211-mu-h2o", f"{entry('H2O', 'dipole_moment_cccbdb')['value']:.3f}")
val.add("s211-mu-nh3", f"{entry('NH3', 'dipole_moment_cccbdb')['value']:.3f}")
val.add("s211-mu-ocs", printed("OCS", "dipole_moment_cccbdb"))
val.add("s211-ang-oso", printed("SO2", "bond_angle_OSO_cccbdb"))
val.add("s211-ang-hoh", f"{ang_HOH:.1f}")                # 104.5, one decimal like SO2's 119.5
val.add("s211-ang-hnh", f"{ang_HNH:.1f}")

# ---------------------------------------------------------------------------------------------
# Water: its four operations, the axis convention, Table 1
# ---------------------------------------------------------------------------------------------
w = SYM["H2O"]
assert w.order == 4 and w.n_axes(2) == 1 and len(w.planes) == 2 and not w.has_i
X, Y, Z = np.eye(3)
NAMES = {}                                       # matrix -> LaTeX name, from the axis convention
for R, cl in zip(w.ops, w.cls):
    if cl[0] == "E":
        NAMES["E"] = R
    elif cl[0] == "C":
        assert same_line(cl[3], Z) and cl[1] == 2  # z along the C2 axis
        NAMES["C2"] = R
    elif same_line(cl[1], Y):                    # normal along y: the xz plane
        NAMES["sv"] = R
    else:
        assert same_line(cl[1], X)               # normal along x: the yz plane, the molecule's
        NAMES["svp"] = R
# the molecule lies in the yz plane
assert all(abs(p[0]) < 1e-9 for p in w.xyz)
TEX = {"E": r"$E$", "C2": r"$C_2$", "sv": r"$\sigma_\mathrm{v}(xz)$",
       "svp": r"$\sigma_\mathrm{v}'(yz)$"}
ORDER = ["E", "C2", "sv", "svp"]


def name_of(M, names):
    for k, R in names.items():
        if np.allclose(M, R, atol=1e-9):
            return k
    raise ValueError("product outside the group")


for i, row in enumerate(ORDER, 1):
    for j, col in enumerate(ORDER, 1):
        prod = NAMES[row] @ NAMES[col]           # first the column operation, then the row
        val.add(f"s211-c2v-{i}{j}", TEX[name_of(prod, NAMES)])
# the worked product of the text: C2 first, then sigma_v(xz), gives sigma_v'(yz)
assert name_of(NAMES["sv"] @ NAMES["C2"], NAMES) == "svp"
assert all(name_of(NAMES[a] @ NAMES[a], NAMES) == "E" for a in ORDER)   # each undoes itself
assert all(np.allclose(NAMES[a] @ NAMES[b], NAMES[b] @ NAMES[a]) for a in ORDER for b in ORDER)
val.add("s211-h-c2v", str(w.order))
val.add("s211-h-c2v-w", word(w.order))
val.add("s211-h2o-planes-w", word(len(w.planes)))
val.add("s211-c2v-cells", str(w.order ** 2))

# ---------------------------------------------------------------------------------------------
# Ammonia: C3v, Figure 1(b), and the products that depend on the order (Challenge C1)
# ---------------------------------------------------------------------------------------------
a = SYM["NH3"]
assert a.n_axes(3) == 1 and len(a.planes) == 3 and a.order == 6
val.add("s211-nh3-planes-w", word(len(a.planes)))
val.add("s211-h-c3v", str(a.order))
val.add("s211-h-c3v-w", word(a.order))
# name the operations: C3 by +120 degrees about +z (N on top, viewed from above), and the planes
# through H_a, H_b, H_c (at 90, 210 and 330 degrees)
Hpos = [np.array(p) - np.array(MOL["NH3"][0][1]) for _, p in NH3_H]
N3 = {}
for R, cl in zip(a.ops, a.cls):
    if cl[0] == "E":
        N3["E"] = R
    elif cl[0] == "C":
        turn = cl[2] if cl[3][2] > 0 else cl[1] - cl[2]
        N3["C3" if turn == 1 else "C3sq"] = R
    else:
        for lab, h in zip(["sa", "sb", "sc"], Hpos):
            if abs(np.dot(cl[1], [h[0], h[1], 0])) < 1e-6:
                N3[lab] = R
assert len(N3) == 6
# math-mode names (the solution writes them inside $...$)
T3 = {"E": r"E", "C3": r"C_3", "C3sq": r"C_3^2", "sa": r"\sigma_\mathrm{v}",
      "sb": r"\sigma_\mathrm{v}'", "sc": r"\sigma_\mathrm{v}''"}
p1 = name_of(N3["C3"] @ N3["sa"], N3)            # first sigma_v, then C3
p2 = name_of(N3["sa"] @ N3["C3"], N3)            # first C3, then sigma_v
assert p1 != p2 and p1 in ("sb", "sc") and p2 in ("sb", "sc")
val.add("s211-c3v-c3sa", T3[p1])
val.add("s211-c3v-sac3", T3[p2])
# where H_a goes in each sequence (for the challenge solution)
def where(M, h):
    q = M @ h
    return ["a", "b", "c"][int(np.argmin([np.linalg.norm(q - x) for x in Hpos]))]
val.add("s211-c3v-c3sa-hb", "H$_\\mathrm{" + where(N3["C3"] @ N3["sa"], Hpos[1]) + "}$")
val.add("s211-c3v-sac3-hb", "H$_\\mathrm{" + where(N3["sa"] @ N3["C3"], Hpos[1]) + "}$")
# sigma_v alone, C3 alone on H_b (the intermediate positions in the solution)
val.add("s211-c3v-sa-hb", "H$_\\mathrm{" + where(N3["sa"], Hpos[1]) + "}$")
val.add("s211-c3v-c3-hb", "H$_\\mathrm{" + where(N3["C3"], Hpos[1]) + "}$")
def fixed(M):
    """the hydrogen position that the operation M leaves in place (a reflection fixes one)"""
    fx = [lab for lab, x in zip("abc", Hpos) if np.linalg.norm(M @ x - x) < 1e-6]
    assert len(fx) == 1
    return "H$_\\mathrm{" + fx[0] + "}$"
val.add("s211-c3v-c3sa-fix", fixed(N3["C3"] @ N3["sa"]))
val.add("s211-c3v-sac3-fix", fixed(N3["sa"] @ N3["C3"]))
noncomm = sum(1 for x in N3 for y in N3 if not np.allclose(N3[x] @ N3[y], N3[y] @ N3[x]))
val.add("s211-c3v-noncomm", str(noncomm))        # ordered pairs whose products differ
# Challenge C1(c): the row of C3 in the C3v table, C3 X for every operation X
for lab in ["E", "C3", "C3sq", "sb", "sc"]:
    val.add(f"s211-c3v-r-{lab.lower()}", T3[name_of(N3["C3"] @ N3[lab], N3)])
row = [name_of(N3["C3"] @ N3[x], N3) for x in ["E", "C3", "C3sq", "sa", "sb", "sc"]]
assert sorted(row) == sorted(N3)                  # each operation once in the row
val.add("s211-c3v-r-sb-fix", fixed(N3["C3"] @ N3["sb"]))
val.add("s211-c3v-r-sc-fix", fixed(N3["C3"] @ N3["sc"]))
val.add("s211-c3v-cells", str(a.order ** 2))

# ---------------------------------------------------------------------------------------------
# Methane, benzene, C60 (the flow-chart walk) and Challenge C3 (counting T_d)
# ---------------------------------------------------------------------------------------------
m = SYM["CH4"]
assert m.n_axes(3) == 4 and m.n_axes(2) == 3 and len(m.planes) == 6 and len(m.s_axes) == 3
assert all(n == 4 for _, n in m.s_axes) and not m.has_i
val.add("s211-ch4-c3axes-w", word(m.n_axes(3)))
val.add("s211-ch4-s4axes-w", word(len(m.s_axes)))
val.add("s211-ch4-planes-w", word(len(m.planes)))
val.add("s211-h-td", str(m.order))
n_c3 = m.count("C", 3)
n_c2 = m.count("C", 2)
n_s4 = m.count("S", 4)
n_sd = len(m.planes)
assert 1 + n_c3 + n_c2 + n_s4 + n_sd == m.order
val.add("s211-td-c3", str(n_c3))
val.add("s211-td-c3-w", word(n_c3))
val.add("s211-td-c2", str(n_c2))
val.add("s211-td-c2-w", word(n_c2))
val.add("s211-td-s4", str(n_s4))
val.add("s211-td-s4-w", word(n_s4))
val.add("s211-td-sd", str(n_sd))
val.add("s211-td-sd-w", word(n_sd))
# the S4 axes coincide with the C2 axes; neither C4 nor sigma_h alone is an operation
assert all(any(same_line(u, v) for v, n in m.axes if n == 2) for u, _ in m.s_axes)
assert m.n_axes(4) == 0

b = SYM["C6H6"]
u6, n6 = b.principal()
assert n6 == 6 and same_line(u6, Z)
perp = [v for v, n in b.axes if n == 2 and abs(np.dot(v, u6)) < 1e-6]
vert = [p for p in b.planes if abs(np.dot(p, u6)) < 1e-6]
val.add("s211-bz-perpc2-w", word(len(perp)))
val.add("s211-bz-vplanes-w", word(len(vert)))
val.add("s211-h-d6h", str(b.order))
assert b.has_i and b.order == 24

f = SYM["C60"]
assert f.has_i
val.add("s211-c60-c5", str(f.n_axes(5)))
val.add("s211-c60-c5-w", word(f.n_axes(5)))
val.add("s211-c60-c3", str(f.n_axes(3)))
val.add("s211-c60-c2", str(f.n_axes(2)))
val.add("s211-c60-planes", str(len(f.planes)))
val.add("s211-h-ih", str(f.order))
n_rot_ih = 1 + f.count("C")                       # proper rotations, E included
assert 2 * n_rot_ih == f.order                    # each with an improper partner, i times it
val.add("s211-ih-rot", str(n_rot_ih))
val.add("s211-ih-td-ratio", word(f.order // m.order))
assert f.order % m.order == 0
# faces of the truncated icosahedron: 12 pentagons (on the C5 axes) and 20 hexagons (C3 axes)
assert f.n_axes(5) * 2 == 12 and f.n_axes(3) * 2 == 20
val.add("s211-c60-pent", str(2 * f.n_axes(5)))
val.add("s211-c60-hex", str(2 * f.n_axes(3)))

# ---------------------------------------------------------------------------------------------
# The misconception (BF3 against NH3)
# ---------------------------------------------------------------------------------------------
bf = SYM["BF3"]
assert bf.n_axes(3) == 1 and bf.n_axes(2) == 3 and bf.polar_dims() == 0
val.add("s211-bf3-c2-w", word(bf.n_axes(2)))
# three equal bond dipoles 120 degrees apart sum to zero, whatever their size
vecs = [np.array(p) for e, p in MOL["BF3"] if e == "F"]
assert np.linalg.norm(sum(vecs)) < 1e-9

# ---------------------------------------------------------------------------------------------
# Worked example: allene, trans-1,2-dichloroethene, hydrogen peroxide; Your turn: cis isomer
# ---------------------------------------------------------------------------------------------
al = SYM["allene"]
u, n = al.principal()
assert n == 2 and same_line(u, Z) and al.n_axes(2) == 3
assert not any(same_line(p, u) for p in al.planes)              # no sigma_h
assert len(al.planes) == 2 and al.has_i is False and len(al.s_axes) == 1
val.add("s211-al-c2-w", word(al.n_axes(2)))
val.add("s211-al-perp-w", word(al.n_axes(2) - 1))
val.add("s211-al-sd-w", word(len(al.planes)))
val.add("s211-h-d2d", str(al.order))
val.add("s211-h-d2d-w", word(al.order))
tr = SYM["trans-DCE"]
assert tr.n_axes(2) == 1 and len(tr.planes) == 1 and tr.has_i
val.add("s211-h-c2h-w", word(tr.order))
hp = SYM["H2O2"]
assert hp.n_axes(2) == 1 and not hp.planes and not hp.has_i
val.add("s211-h-c2-w", word(hp.order))
ci = SYM["cis-DCE"]
assert ci.n_axes(2) == 1 and len(ci.planes) == 2
val.add("s211-cis-planes-w", word(len(ci.planes)))

# ---------------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------------
# P1: PCl5, SF6, XeF4 (orders), HCN (measured dipole above), C2H2
val.add("s211-p1-h-pcl5", str(SYM["PCl5"].order))
val.add("s211-p1-h-sf6", str(SYM["SF6"].order))
val.add("s211-p1-h-xef4", str(SYM["XeF4"].order))
val.add("s211-p1-sf6-c4-w", word(SYM["SF6"].n_axes(4)))
val.add("s211-p1-pcl5-c2-w", word(SYM["PCl5"].n_axes(2)))
val.add("s211-p1-xef4-c2-w", word(SYM["XeF4"].n_axes(2)))
# P2: ethane
st, ec = SYM["ethane-staggered"], SYM["ethane-eclipsed"]
assert st.has_i and not ec.has_i and st.order == ec.order
val.add("s211-p2-h", str(st.order))
val.add("s211-p2-c2-w", word(st.n_axes(2)))
val.add("s211-p2-sd-w", word(len(st.planes)))
assert len(st.planes) == 3 and len(ec.planes) == 4               # 3 sigma_v + sigma_h
val.add("s211-p2-sv-w", word(len(ec.planes) - 1))
# P3: ozone has the shape and group of SO2 (C2v, same model with three O)
# the SO2 shape from the registry (the item says "much like SO2"); O1: the central atom differs
oz_model = bent("O1", "O", r_SO, ang_OSO)
oz = Sym(oz_model)
assert flowchart(oz_model)[0] == "C2v" and oz.polar_dims() == 1
# P4: alanine and glycine (point models)
# P5: S4 about z, applied twice, is C2; four times, E; so S4^3 undoes S4
c4 = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])   # quarter turn, counterclockwise
s4 = np.diag([1.0, 1.0, -1.0]) @ c4                                     # Eq. 21.1: sigma_h C4
assert classify(s4)[0] == "S" and classify(s4)[1] == 4
assert np.allclose(s4 @ s4, np.diag([-1.0, -1.0, 1.0]))                # C2 about z
assert np.allclose(np.linalg.matrix_power(s4, 4), np.eye(3))
assert np.allclose(np.linalg.matrix_power(s4, 3) @ s4, np.eye(3))
# P6: dichlorobenzenes
assert SYM["p-DCB"].has_i and SYM["p-DCB"].order == 8
val.add("s211-p6-h-para", str(SYM["p-DCB"].order))
val.add("s211-p6-h-para-w", word(SYM["p-DCB"].order))
# C2: [Co(en)3]3+
co = SYM["Co(en)3"]
assert co.n_axes(3) == 1 and co.n_axes(2) == 3 and not co.improper
val.add("s211-c2-h", str(co.order))
val.add("s211-c2-h-w", word(co.order))
val.add("s211-c2-c2-w", word(co.n_axes(2)))

# ---------------------------------------------------------------------------------------------
# Figure 1 values: water in the yz plane, ammonia viewed down its C3 axis (to scale)
# ---------------------------------------------------------------------------------------------
SCALE = 1.45                                      # cm per angstrom in the drawing
h = rad(ang_HOH) / 2
nh_proj = r_NH * sin_beta
with open(os.path.join(FIG, "src", "ch21_01_values.tex"), "w", encoding="utf-8") as fh:
    fh.write("% Generated by compute/ch21/ch21_01.py; do not edit.\n")
    fh.write(f"\\def\\wHy{{{SCALE * r_OH * math.sin(h):.3f}}}\n")
    fh.write(f"\\def\\wHz{{{-SCALE * r_OH * math.cos(h):.3f}}}\n")
    fh.write(f"\\def\\aHr{{{SCALE * nh_proj:.3f}}}\n")
val.write()
