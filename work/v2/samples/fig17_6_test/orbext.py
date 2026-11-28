"""Test render for Fig. 17.6: 3p_z (plain and cut away) and 4f_xyz boundary surfaces of hydrogen,
the surfaces |psi| = c that enclose 90 percent of the probability. Same method as
book/compute/ch17/ch17_02.py (ray by ray, closed surface per lobe), extended to a radial node."""
import math
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.colors import to_rgb


SLATE, SLATEB, GOLD = "#2C2A29", "#565554", "#CEB888"
BLUE = "#2E6DA4"   # the book script's BLUE
FRAC = 0.90


def R31(r):
    r = np.asarray(r, float)
    return 4 * (6 - r) * r * np.exp(-r / 3) / (81 * math.sqrt(6))


def R43(r):
    r = np.asarray(r, float)
    return r ** 3 * np.exp(-r / 4) / (768 * math.sqrt(35))


def A_3pz(d):
    return math.sqrt(3 / (4 * math.pi)) * d[..., 2]


def A_fxyz(d):
    return math.sqrt(105 / (4 * math.pi)) * d[..., 0] * d[..., 1] * d[..., 2]


rg = np.linspace(0, 120, 1_200_001)
for Rf in (R31, R43):
    assert abs(np.trapezoid(rg ** 2 * Rf(rg) ** 2, rg) - 1) < 1e-8      # normalized


def humps(Rf, nodes, rmax=120.0):
    """Monotonic branches of |R| between nodes: list of (r_rising, r_falling, |R|peak, sign)."""
    edges = [0.0] + list(nodes) + [rmax]
    out = []
    for a, b in zip(edges[:-1], edges[1:]):
        g = np.linspace(a, b, 400001)
        v = Rf(g)
        k = int(np.argmax(np.abs(v)))
        out.append((g[:k + 1], g[k:], float(abs(v[k])), float(np.sign(v[k])), Rf))
    return out


H3P = humps(R31, [6.0])
H4F = humps(R43, [])


def radii(h, q):
    g_up, g_dn, pk, _, Rf = h
    return (np.interp(q, np.abs(Rf(g_up)), g_up), np.interp(q, np.abs(Rf(g_dn))[::-1], g_dn[::-1]))


def Fcum(Rf):
    c = np.concatenate([[0], np.cumsum(0.5 * (rg[1:] ** 2 * Rf(rg[1:]) ** 2
                                              + rg[:-1] ** 2 * Rf(rg[:-1]) ** 2) * np.diff(rg))])
    return lambda r: np.interp(r, rg, c)


def sph(t, p):
    return np.stack([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)], -1)


def enclosed(Ang, H, c, octant):
    F = Fcum(H[0][4])
    if octant:      # f_xyz: one octant times 8
        th, ph = np.linspace(0, math.pi / 2, 801), np.linspace(0, math.pi / 2, 801)
        TH, PH = np.meshgrid(th, ph, indexing="ij")
    else:
        TH = np.linspace(0, math.pi, 40001)
        PH = np.zeros_like(TH)
    A = np.abs(Ang(sph(TH, PH)))
    tot = np.zeros_like(A)
    for h in H:
        ok = A * h[2] > c
        q = np.where(ok, c / np.where(A > 0, A, 1), h[2])
        a, b = radii(h, np.minimum(q, h[2]))
        tot += np.where(ok, A * A * (F(b) - F(a)), 0)
    f = tot * np.sin(TH)
    if octant:
        return 8 * np.trapezoid(np.trapezoid(f, th, axis=0), ph)
    return 2 * math.pi * np.trapezoid(f, TH)


def solve_c(Ang, H, octant):
    assert abs(enclosed(Ang, H, 1e-12, octant) - 1) < 1e-4
    lo, hi = 1e-7, 0.5
    for _ in range(45):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if enclosed(Ang, H, m, octant) > FRAC else (lo, m)
    return math.sqrt(lo * hi)


def lobe(Ang, h, c, axis, amax, nb=96, ns=36):
    """Closed surface of the lobe of hump h around axis (where A > 0 along axis)."""
    u = np.asarray(axis, float) / np.linalg.norm(axis)
    sA = 1.0
    t = np.array([0.0, 0.0, 1.0]) if abs(u[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    e1 = np.cross(u, t); e1 /= np.linalg.norm(e1)
    e2 = np.cross(u, e1)
    beta = np.linspace(0, 2 * math.pi, nb + 1)

    def dirs(al, be):
        return (np.cos(al)[..., None] * u + np.sin(al)[..., None]
                * (np.cos(be)[..., None] * e1 + np.sin(be)[..., None] * e2))
    if Ang(u[None])[0] < 0:
        sA = -1.0
    lo, hi = np.zeros_like(beta), np.full_like(beta, amax)
    for _ in range(50):
        m = (lo + hi) / 2
        ok = sA * Ang(dirs(m, beta)) * h[2] >= c
        lo, hi = np.where(ok, m, lo), np.where(ok, hi, m)
    s = np.linspace(0, 1, ns + 1)
    al = lo[None, :] * np.sin(math.pi * s / 2)[:, None]
    D = dirs(al, np.broadcast_to(beta, al.shape))
    q = np.minimum(c / (sA * Ang(D)), h[2])
    a, b = radii(h, q)
    rc = np.concatenate([b, a[::-1][1:]], 0)
    Dc = np.concatenate([D, D[::-1][1:]], 0)
    return rc[..., None] * Dc, int(sA * h[3])          # grid, sign of psi on this lobe


C3P = solve_c(A_3pz, H3P, False)
C4F = solve_c(A_fxyz, H4F, True)
S3 = []
for h in H3P:
    if h[2] > C3P:
        for ax in ((0, 0, 1), (0, 0, -1)):
            S3.append(lobe(A_3pz, h, C3P, ax, math.pi / 2))
S4 = []
AM = math.acos(1 / math.sqrt(3))
for sx in (1, -1):
    for sy in (1, -1):
        for sz in (1, -1):
            S4.append(lobe(A_fxyz, H4F[0], C4F, (sx, sy, sz), AM))
for Ang, Rf, S, c in ((A_3pz, R31, S3, C3P), (A_fxyz, R43, S4, C4F)):
    for g, sg in S:
        p = g.reshape(-1, 3)
        r = np.linalg.norm(p, axis=1)
        v = Rf(r) * Ang(p / r[:, None])
        assert np.allclose(sg * v, c, rtol=1e-4), (np.abs(sg * v / c - 1).max())
reach = {k: max(float(np.linalg.norm(g, axis=-1).max()) for g, _ in S) for k, S in (("3p", S3), ("4f", S4))}
inner = [float(np.linalg.norm(g, axis=-1).max()) for g, _ in S3]
print("c3p", C3P, "c4f", C4F, "reach", reach, "lobe reaches 3p", [round(x, 2) for x in inner],
      "inner peak", H3P[0][2], "outer peak", H3P[1][2])

