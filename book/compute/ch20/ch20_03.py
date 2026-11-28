"""Section 20.3 Mean-field orbitals and the choice of basis: every number, the figures and data.

Writes compute/out/ch20_03.tex (values for the text, Table 1, the boxes, the practice items,
challenges and solutions, alt text and long descriptions), figures/ch20_03_scf.{pdf,svg,csv},
figures/ch20_03_sto.{pdf,svg,csv} and compute/ch20/ch20_03_he_basis.json (the helium exponents,
read by the Psi4 check).

Two sources of computed numbers:
  1. This script's own Hartree-Fock calculation of helium in bases of N s-type Gaussian functions
     centered on the nucleus (closed forms for every integral; one doubly occupied orbital), and its
     own least-squares fits of Gaussians to a 1s Slater function. Exponents are optimized here
     (model choices, said so in the text).
  2. Psi4 1.11 runs of water (compute/ch20/ch20_03_psi4.py, stored in ch20_03_psi4.json): HF
     energies, orbital energies and basis-function counts for 11 bases, each at its own optimized
     geometry. This script reads the JSON (not Psi4) and compares every value it prints with the
     registry's CCCBDB entries (species.H2O.energies_cccbdb, hf_orbital_energies_cccbdb,
     koopmans_ie_hf_cccbdb).

Registry values used (registry/data.json):
  constants E_h, e, N_A, h, c (unit conversions; E_h/e = 27.211 eV).
  atomic_data.ionization_energies_asd: He I and He II (measured total energy of He).
  species.H2O.photoelectron_vertical_be_pohl (measured vertical valence ionization energies,
    Section 20.1's table, recomputed here), koopmans_ie_hf_cccbdb (experimental 12.600 eV and the
    CCCBDB Koopmans values), energies_cccbdb (HF row), hf_orbital_energies_cccbdb,
    bond_length_OH_cccbdb and bond_angle_HOH_cccbdb (the starting structure of the Psi4 listing).
  species H, O, H2O dHf_298_g (mean O-H bond enthalpy, Section 3.2's route) and C6H10, C6H12
    dHf_298_g (hydrogenation of cyclohexene, Section 3.2's route), for size comparisons.
  species.H3PO4.ionization_goldberg (pK of the first ionization) for the iteration practice items.

Registry check (work/ch19/flags_registry.json), as it touches this section:
  N6 (should-fix, history entries): the text uses Hartree, Fock and Koopmans only as the names of
    the method and the theorem ("named after ..."); no years, no claim about who introduced what,
    no anecdotes. The history keys are not read by this script.
  N8 (Pohl's ion-state label): the water bands are labeled by orbital (1b1, 3a1, 1b2, 2a1) only.
  N1-N5, N7, N9, N10 concern other sections' values; none of their keys is read here.

Rounding: every printed result is computed from the values as printed (sig() of
compute/registry.py), so that a reader who repeats a step gets the printed digits.

Editor (2026-11-15): the In practice listing is the input file compute/ch20/ch20_03_water.in, run
as "psi4 -n 2 water_hf.in" by ch20_03_psi4.py --run listing (results in the JSON's listing_run); this script
asserts that the verbatim block of src/ch20_03.tex equals that file character for character and that
the run reproduces the cc-pVTZ and 6-31G rows. Figure 1 plots the change between rounds (the
quantity the tolerance applies to); the orbital's own factor g' comes from <r^2> per round.
"""
import csv
import json
import math
import os
import sys

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig, species  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch20_03")
V = val.add

E_H = const("E_h")                       # J
E_CH = const("e")                        # C
N_A = const("N_A")                       # mol-1
H_PL = const("h")                        # J s
C_L = const("c")                         # m s-1
EH_EV = E_H / E_CH                       # eV per hartree
EH_KJ = E_H * N_A / 1000                 # kJ mol-1 per hartree (one per molecule)
EH_EV_P = float(sig(EH_EV, 5))           # 27.211, as printed
EH_KJ_P = float(sig(EH_KJ, 5))           # 2625.5, as printed
V("s203-EheV", sig(EH_EV, 5))
V("s203-EhkJ", sig(EH_KJ, 5))


def f4(x):
    return f"{x:.4f}"


def mag(x, fmt):
    """|x| formatted (sign written in the source)."""
    return format(abs(x), fmt)


# =======================================================================================
# 1. Helium from scratch: s-type Gaussians on the nucleus, one doubly occupied orbital
# =======================================================================================
def integrals(a, Z):
    """Overlap S, one-electron h = T + V, two-electron (ij|kl) for normalized s Gaussians
    exp(-a r^2) on one center (closed forms; atomic units)."""
    a = np.asarray(a, float)
    nrm = (2 * a / np.pi) ** 0.75
    p = a[:, None] + a[None, :]
    nn = nrm[:, None] * nrm[None, :]
    S = nn * (np.pi / p) ** 1.5
    T = nn * 3 * a[:, None] * a[None, :] / p * (np.pi / p) ** 1.5
    Vn = -Z * nn * 2 * np.pi / p
    P, Q = p[:, :, None, None], p[None, None, :, :]
    G = (nn[:, :, None, None] * nn[None, None, :, :]) * 2 * np.pi ** 2.5 / (
        P * Q * np.sqrt(P + Q))
    return S, T + Vn, G


def rhf_one_orbital(a, Z=2.0, tol=1e-12, maxit=500, fock="h+J"):
    """SCF for two electrons in one orbital. Returns energy history (step 0 = the guess), the
    converged energy, orbital energy, the repulsion J_11 and the coefficients.
    fock = 'h+J' (the text's form) or 'h+2J-K' (the general closed-shell form, for the check)."""
    S, h, G = integrals(a, Z)
    _, C = eigh(h, S)                      # guess: the orbital of one electron alone (no repulsion)
    c = C[:, 0]

    def energy(c):
        J = np.einsum("ijkl,k,l->ij", G, c, c)
        return 2 * c @ h @ c + c @ J @ c

    hist = [energy(c)]
    chist = [c.copy()]
    for _ in range(maxit):
        J = np.einsum("ijkl,k,l->ij", G, c, c)
        if fock == "h+J":
            F = h + J
        else:
            K = np.einsum("ikjl,k,l->ij", G, c, c)
            F = h + 2 * J - K
        _, C = eigh(F, S)
        c = C[:, 0] * np.sign(C[0, 0])
        hist.append(energy(c))
        chist.append(c.copy())
        if abs(hist[-1] - hist[-2]) < tol:
            break
    J = np.einsum("ijkl,k,l->ij", G, c, c)
    eps = c @ (h + J) @ c
    return {"hist": hist, "E": hist[-1], "eps": float(eps), "J11": float(c @ J @ c), "c": c,
            "chist": chist}


def mean_r2(a, c):
    """<r^2> of the orbital sum_j c_j g_j (normalized s Gaussians exp(-a r^2); atomic units)."""
    a = np.asarray(a, float)
    nrm = (2 * a / np.pi) ** 0.75
    p = a[:, None] + a[None, :]
    S = nrm[:, None] * nrm[None, :] * (np.pi / p) ** 1.5
    R2 = S * 1.5 / p                       # int r^2 exp(-p r^2) d3r = (3/(2p)) (pi/p)^(3/2)
    return float(c @ R2 @ c / (c @ S @ c))


def e_of(logs):
    try:
        e = rhf_one_orbital(np.exp(logs))["E"]
        return e if np.isfinite(e) else 0.0
    except Exception:                      # overlap singular when two exponents coincide
        return 0.0


# checks of the integrals: one Gaussian on H at zeta = 8/(9 pi) gives -4/(3 pi) E_h (Example 18.1)
_, h1, _ = integrals([8 / (9 * math.pi)], 1.0)
assert abs(h1[0, 0] + 4 / (3 * math.pi)) < 1e-12
# one Gaussian on He: E(a) = 3a - (a/pi)^(1/2) (4 sqrt(2) Z - 2), minimum at
# sqrt(a) = (4 sqrt(2) Z - 2)/(6 sqrt(pi)), where E = -3a
a1 = ((4 * math.sqrt(2) * 2 - 2) / (6 * math.sqrt(math.pi))) ** 2

NMAX = 8
ladder = {}
best = None
for N in range(1, NMAX + 1):
    starts = []
    if N == 1:
        starts.append([math.log(0.7)])
    else:
        prev = np.log(ladder[N - 1]["a"])
        starts.append(np.sort(np.append(prev, prev.max() + 1.2))[::-1])
        starts.append(np.sort(np.append(prev, prev.min() - 1.0))[::-1])
        for r in (2.2, 3.0):
            starts.append([math.log(0.1 * r ** k) for k in range(N)][::-1])
    best = None
    for x0 in starts:
        res = minimize(e_of, x0, method="Nelder-Mead",
                       options={"xatol": 1e-7, "fatol": 1e-12, "maxiter": 20000, "maxfev": 20000})
        res = minimize(e_of, res.x, method="BFGS", options={"gtol": 1e-8})
        if best is None or res.fun < best.fun:
            best = res
    a = np.sort(np.exp(best.x))[::-1]
    r = rhf_one_orbital(a)
    ladder[N] = {"a": a, **r}
assert abs(ladder[1]["a"][0] - a1) < 1e-5 and abs(ladder[1]["E"] + 3 * a1) < 1e-9
assert abs(rhf_one_orbital(ladder[4]["a"], fock="h+2J-K")["E"] - ladder[4]["E"]) < 1e-10
Es = [ladder[N]["E"] for N in range(1, NMAX + 1)]
assert all(Es[i + 1] < Es[i] for i in range(NMAX - 1))          # each added function lowers E
with open(os.path.join(HERE, "ch20_03_he_basis.json"), "w", encoding="utf-8") as fh:
    json.dump({"note": "optimized s-Gaussian exponents for He (a0^-2), from ch20_03.py",
               "bases": [{"N": N, "exponents": [float(x) for x in ladder[N]["a"]],
                          "E_HF": ladder[N]["E"]} for N in ladder]}, fh, indent=1)

# Psi4 check of the helium energies, if the stored Psi4 run used the same exponents
PSI = os.path.join(HERE, "ch20_03_psi4.json")
with open(PSI, encoding="utf-8") as fh:
    psi = json.load(fh)
he_chk = psi.get("helium_check", {}).get("rows", [])
n_he_checked = 0
for row in he_chk:
    mine = ladder[row["N"]]
    if np.allclose(row["exponents"], mine["a"], rtol=1e-9, atol=0):
        assert abs(row["E_HF"] - mine["E"]) < 1e-8, (row["N"], row["E_HF"], mine["E"])
        assert abs(row["epsilon_1"] - mine["eps"]) < 1e-7
        n_he_checked += 1
print("helium energies checked against Psi4:", n_he_checked, "of", len(ladder))

for N in range(1, NMAX + 1):
    V(f"s203-he-E{N}", f4(ladder[N]["E"]))
for N in range(2, NMAX + 1):
    V(f"s203-he-d{N}", f"{1000 * (float(f4(ladder[N - 1]['E'])) - float(f4(ladder[N]['E']))):.1f}")
NB = NMAX                                                       # the best basis of the ladder
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}
V("s203-he-Nbest", f"{NB}")
V("s203-he-Nbestw", WORDS[NB])
he_best = ladder[NB]
he_E = float(f4(he_best["E"]))
# 18.2's single effective nuclear charge, -(27/16)^2 E_h, placed but not printed
E_zeff = -(27 / 16) ** 2
assert ladder[3]["E"] > E_zeff > ladder[4]["E"]                 # four Gaussians beat it
# measured energy of He relative to He2+ and two electrons at rest: minus the two IEs
ie = {r["spectrum"]: r["IE"] for r in DATA["atomic_data"]["ionization_energies_asd"]["value"]}
IE1, IE2 = ie["He I"], ie["He II"]
E_meas = -(IE1 + IE2) / EH_EV
V("s203-he-Emeas", f4(E_meas))
IE1_P = f"{IE1:.3f}"                                            # 24.587, as Section 18.2 prints it
V("s203-he-IE1", IE1_P)
# Section 18.2's single effective nuclear charge, for the split of its error (difference only)
E_zeff_p = float(f4(E_zeff))
V("s203-he-zeff-gain", f"{1000 * (E_zeff_p - he_E):.1f}")      # mE_h the better orbital removes
assert E_zeff_p > he_E

# the iteration of Figure 1: four optimized Gaussians, from the one-electron guess
NIT = 4
V("s203-it-N", f"{NIT}")
V("s203-it-Nw", WORDS[NIT])
it = rhf_one_orbital(ladder[NIT]["a"], tol=1e-13)
hist = np.array(it["hist"])
E_inf = it["E"]
dev = hist - E_inf                                              # >= 0 (variational)
assert np.all(dev > -1e-12)
TOL = 1e-6                                                      # E_h, the stopping tolerance (a choice)
dErnd = -np.diff(hist)                                            # change from the previous round, > 0
assert np.all(dErnd[:12] > 0)
steps_to_tol = next(n for n in range(1, len(hist)) if abs(hist[n] - hist[n - 1]) < TOL)
assert dErnd[steps_to_tol - 1] < TOL < dErnd[steps_to_tol - 2]      # the figure shows the same round
V("s203-it-tol-exp", f"{-math.log10(TOL):.0f}")
V("s203-it-nstop", f"{steps_to_tol}")
V("s203-it-E0", f4(hist[0]))
V("s203-it-E1", f4(hist[1]))
V("s203-it-E2", f4(hist[2]))
V("s203-it-Einf", f4(E_inf))
V("s203-it-dev0", f"{1000 * dev[0]:.0f}")                     # mE_h above the converged value
ratios = dev[2:8] / dev[1:7]
fac = float(np.median(ratios))
assert 0.03 < fac < 0.5 and np.all(np.abs(np.log(ratios / fac)) < 0.7), ratios
V("s203-it-fac", sig(fac, 1))
V("s203-it-invfac", f"{1 / fac:.0f}")
# the iterate of the Math note is the orbital: its error, measured by <r^2>, alternates in sign and
# shrinks by the factor g' each round; the energy, stationary at the solution, shrinks by g'^2
r2 = np.array([mean_r2(ladder[NIT]["a"], c) for c in it["chist"]])
r2err = r2 - r2[-1]
gp_all = r2err[2:8] / r2err[1:7]
gp = float(np.median(gp_all))
assert gp < 0 and np.all(gp_all < 0) and np.all(np.abs(gp_all / gp - 1) < 0.2), gp_all
assert r2err[0] < 0 < r2err[1] and r2err[2] < 0                 # too compact, too diffuse, too compact
GP_P = sig(abs(gp), 2)                                          # 0.27, printed as a magnitude
V("s203-it-gp", GP_P)
assert sig(float(GP_P) ** 2, 1) == sig(fac, 1), (GP_P, fac)     # 0.27^2 rounds to the printed 0.07
V("s203-it-E0-r2", f"{r2[0]:.2f}")

# =======================================================================================
# 2. Gaussians fitted to a 1s Slater function exp(-r) by least squares in 3D (weight r^2)
# =======================================================================================
r_q = np.linspace(0, 30, 300001)
w_q = r_q ** 2
dr = r_q[1] - r_q[0]
sto = np.exp(-r_q)


def trap(y):
    return float(np.sum((y[1:] + y[:-1]) * 0.5) * dr)


def fit_gauss(n):
    """Least-squares fit of n Gaussians to exp(-r): linear coefficients for given exponents,
    exponents optimized (log scale). Returns exponents, coefficients, residual norm^2."""
    def lin(logz):
        z = np.exp(logz)
        B = np.exp(-np.outer(r_q ** 2, z))
        A = np.array([[trap(w_q * B[:, i] * B[:, j]) for j in range(n)] for i in range(n)])
        b = np.array([trap(w_q * B[:, i] * sto) for i in range(n)])
        d = np.linalg.solve(A, b)
        res = trap(w_q * (sto - B @ d) ** 2)
        return res, d

    x0 = {1: [math.log(0.27)], 2: [math.log(1.3), math.log(0.2)],
          3: [math.log(3.4), math.log(0.6), math.log(0.15)]}[n]
    out = minimize(lambda x: lin(x)[0], x0, method="Nelder-Mead",
                   options={"xatol": 1e-9, "fatol": 1e-15, "maxiter": 20000})
    res, d = lin(out.x)
    return np.exp(out.x), d, res


norm_sto = trap(w_q * sto ** 2)
fits = {n: fit_gauss(n) for n in (1, 2, 3)}
for n, (z, d, res) in fits.items():
    g0 = float(np.sum(d))                                       # value at r = 0
    V(f"s203-fit{n}-r0", f"{g0:.2f}")
    V(f"s203-fit{n}-err", sig(100 * math.sqrt(res / norm_sto), 2))   # rms misfit, percent
assert fits[3][2] < fits[2][2] < fits[1][2]


def gsum(n, r):
    z, d, _ = fits[n]
    return np.exp(-np.outer(r ** 2, z)) @ d


# largest deviation of the three-Gaussian fit beyond 0.5 a0 (in units of the value at r = 0)
rr = np.linspace(0, 6, 6001)
dev3 = np.abs(gsum(3, rr) - np.exp(-rr))
R_CUT = 0.5                                                     # a0, stated (outside the cusp region)
V("s203-fit-rcut", f"{R_CUT}")
V("s203-fit3-maxdev-out", f"{dev3[rr >= R_CUT].max():.3f}")
V("s203-fit3-dev0", f"{dev3[0]:.2f}")
assert dev3[0] == dev3.max()                                    # worst at the nucleus

# =======================================================================================
# 3. Water from the stored Psi4 run, compared with the CCCBDB entries
# =======================================================================================
H2O = DATA["species"]["H2O"]
W = {r["basis"]: r for r in psi["water"]["rows"]}
V("s203-psi-version", psi["program"].split()[1])
assert psi["program"] == "Psi4 1.11"
db_E = [r for r in H2O["energies_cccbdb"]["value"] if r["method"] == "HF"][0]
LADDER = ["STO-3G", "3-21G", "6-31G*", "cc-pVDZ", "cc-pVTZ", "cc-pVQZ", "aug-cc-pVQZ"]
KEY = {"STO-3G": "sto", "3-21G": "321", "6-31G": "631", "6-31G*": "631s", "6-311G**": "6311ss",
       "cc-pVDZ": "dz", "cc-pVTZ": "tz", "cc-pVQZ": "qz", "aug-cc-pVDZ": "adz",
       "aug-cc-pVTZ": "atz", "aug-cc-pVQZ": "aqz"}
maxdiff = 0.0
prev = None
for b in LADDER:
    e = W[b]["E_HF"]
    diff = abs(e - db_E[b])
    maxdiff = max(maxdiff, diff)
    k = KEY[b]
    V(f"s203-w-E-{k}", f4(e))
    V(f"s203-w-N-{k}", f"{W[b]['nbf']}")
    if prev is not None:
        step = 1000 * (float(f4(W[prev]["E_HF"])) - float(f4(e)))      # mE_h, from printed
        assert step > 0, b
        V(f"s203-w-d-{k}", f"{step:.1f}")
    prev = b
# the step 3-21G -> 6-31G* split by the stored 6-31G row (from the printed four-decimal energies):
# the larger split-valence set, then the d functions (polarization)
E631 = float(f4(W["6-31G"]["E_HF"]))
V("s203-w-E-631", f4(W["6-31G"]["E_HF"]))
d_sv = 1000 * (float(f4(W["3-21G"]["E_HF"])) - E631)
d_pol = 1000 * (E631 - float(f4(W["6-31G*"]["E_HF"])))
V("s203-w-d-sv", f"{d_sv:.1f}")
V("s203-w-d-pol", f"{d_pol:.1f}")
assert f"{d_sv + d_pol:.1f}" == dict(val.items)["s203-w-d-631s"]   # the two parts sum to the table step
assert abs(d_sv + d_pol - 1000 * (float(f4(W["3-21G"]["E_HF"])) - float(f4(W["6-31G*"]["E_HF"])))) < 1e-6
assert 0 < d_pol < 0.1 * d_sv
# the listing of the In practice box: the input file as run (compute/ch20/ch20_03_water.in, run with
# "psi4 -n 2 water_hf.in" by ch20_03_psi4.py --run listing). The verbatim block printed in src/ch20_03.tex
# must equal that file character for character, and its structure must be the registry's.
R_OH = H2O["bond_length_OH_cccbdb"]["value"]
ANG = H2O["bond_angle_HOH_cccbdb"]["value"]
with open(os.path.join(HERE, "ch20_03_water.in"), encoding="utf-8", newline="") as fh:
    listing_file = fh.read()
with open(os.path.join(ROOT, "src", "ch20_03.tex"), encoding="utf-8", newline="") as fh:
    tex_src = fh.read().replace("\r\n", "\n")
blk = tex_src.split("\\begin{verbatim}\n")
assert len(blk) == 2, "exactly one verbatim listing expected in ch20_03.tex"
printed_listing = blk[1].split("\\end{verbatim}")[0]
assert printed_listing == listing_file.replace("\r\n", "\n"), (printed_listing, listing_file)
lines_ls = printed_listing.splitlines()
assert f"  H 1 {R_OH}" in lines_ls and f"  H 1 {R_OH} 2 {ANG}" in lines_ls, lines_ls
assert "  basis cc-pVTZ" in lines_ls and "  scf_type pk" in lines_ls and lines_ls[-1] == "optimize('scf')"
lr = psi.get("listing_run", {})
assert lr.get("input") == listing_file, "stored run is not of the current input file"
# the run command printed in the In practice box is the one the helper used (chapter editor, C10)
assert "\\texttt{" + lr["command"].replace("_", "\\_") + "}" in tex_src, lr["command"]
assert abs(lr["runs"]["cc-pVTZ"]["E_HF"] - W["cc-pVTZ"]["E_HF"]) < 1e-6, lr["runs"]["cc-pVTZ"]
assert abs(lr["runs"]["6-31G"]["E_HF"] - W["6-31G"]["E_HF"]) < 1e-6, lr["runs"]["6-31G"]
assert f4(lr["runs"]["cc-pVTZ"]["E_HF"]) == f4(W["cc-pVTZ"]["E_HF"])
assert f4(lr["runs"]["6-31G"]["E_HF"]) == f4(W["6-31G"]["E_HF"])
V("s203-ls-r", f"{R_OH}")
V("s203-ls-ang", f"{ANG}")
# the Psi4 practice item: the two runs of the input file, as the output prints them (8 decimals)
V("s203-p6-E-tz", f"{lr['runs']['cc-pVTZ']['E_HF']:.8f}")
V("s203-p6-E-631", f"{lr['runs']['6-31G']['E_HF']:.8f}")
# distinct two-electron integrals (ij|kl) for N real functions: M(M+1)/2 with M = N(N+1)/2
n_tz = W["cc-pVTZ"]["nbf"]
m_pairs = n_tz * (n_tz + 1) // 2
V("s203-eri-tz-m", sig(m_pairs * (m_pairs + 1) / 2 / 1e6, 2))
print("max |Psi4 - CCCBDB| HF energy (E_h):", maxdiff)
assert maxdiff < 2e-5, maxdiff
V("s203-w-dbdiff", f"{max(1, math.ceil(maxdiff * 1e6))}")      # micro-E_h, rounded up
# whole fall of the ladder, from the printed ends
fall = float(f4(W["STO-3G"]["E_HF"])) - float(f4(W["aug-cc-pVQZ"]["E_HF"]))
V("s203-w-fall", sig(fall, 3))          # three figures in prose (D24); was 1.1008
V("s203-w-fall-eV", sig(fall * EH_EV, 3))
V("s203-w-first-step", f"{1000 * (float(f4(W['STO-3G']['E_HF'])) - float(f4(W['3-21G']['E_HF']))):.0f}")
V("s203-w-last-step", f"{1000 * (float(f4(W['cc-pVQZ']['E_HF'])) - float(f4(W['aug-cc-pVQZ']['E_HF']))):.1f}")
# counts and primitives for the practice item on basis names
# the rule of the text: a minimal set has one function per occupied atomic orbital (O 1s, 2s,
# three 2p; H 1s), a split-valence set one core function and two per valence orbital
rule = {"STO-3G": (1 + 1 + 3) + 2 * 1, "6-31G": (1 + 2 * (1 + 3)) + 2 * 2}
# Gaussians per function: STO-3G three each; 6-31G six (core), three + one (valence, O), three + one (H)
gauss = {"STO-3G": 3 * rule["STO-3G"], "6-31G": 6 + 4 * (3 + 1) + 2 * (3 + 1)}
for b in ("STO-3G", "6-31G"):
    assert W[b]["nbf"] == rule[b], (b, W[b]["nbf"])                 # Psi4 counts the same
    if b == "6-31G":
        V(f"s203-w-N-{KEY[b]}", f"{W[b]['nbf']}")
    V(f"s203-w-prim-{KEY[b]}", f"{gauss[b]}")
assert W["6-31G*"]["nbf"] == 19 and not W["6-31G*"]["puream"]          # six Cartesian d functions

# Koopmans HOMO across the 11 bases (Psi4), against the CCCBDB table and experiment
db_K = {r["basis"]: r["IE"] for r in H2O["koopmans_ie_hf_cccbdb"]["value"]}
IE_exp = H2O["koopmans_ie_hf_cccbdb"]["experimental_vertical_IE"]
V("s203-w-IEexp", f"{IE_exp:.1f}")
kdiff = 0.0
koop = {}
for b, ie_db in db_K.items():
    homo = W[b]["occupied"][-1]
    ie_k = -homo * EH_EV
    koop[b] = ie_k
    kdiff = max(kdiff, abs(ie_k - ie_db))
    V(f"s203-k-{KEY[b]}", f"{ie_k:.2f}")
print("max |Psi4 - CCCBDB| Koopmans HOMO (eV):", kdiff)
assert kdiff < 0.005, kdiff
assert koop["STO-3G"] < IE_exp < koop["3-21G"]
V("s203-k-dbdiff", f"{max(1, math.ceil(kdiff / 0.01)) * 0.01:.2f}")  # eV, rounded up to the printed 0.01
k_aqz_p = float(f"{koop['aug-cc-pVQZ']:.2f}")                  # as printed
V("s203-k-gap-aqz", f"{k_aqz_p - IE_exp:.1f}")
aqz, atz = koop["aug-cc-pVQZ"], koop["aug-cc-pVTZ"]
V("s203-k-last", f"{1000 * (aqz - atz):.0f}")                   # meV, from the unrounded values (aug-cc-pVTZ not printed)
# the smallest and largest Koopmans values beyond 3-21G (the nine larger bases)
rest = [v for b, v in koop.items() if b not in ("STO-3G", "3-21G")]
assert len(rest) == 9
V("s203-k-min-rest", f"{min(rest):.2f}")
V("s203-k-max-rest", f"{max(rest):.2f}")

# orbital energies at cc-pVTZ and STO-3G against the CCCBDB entry
db_o = H2O["hf_orbital_energies_cccbdb"]["value"]
for b in ("cc-pVTZ", "STO-3G"):
    mine = W[b]["occupied"]
    ref = db_o["HF/" + b]["occupied"]
    assert len(mine) == 5 and max(abs(x - y) for x, y in zip(mine, ref)) < 2e-4, (b, mine, ref)
ORB = ["1a1", "2a1", "1b2", "3a1", "1b1"]                     # energy order (registry labels)
meas = {r["orbital"]: r["E_vertical"] for r in H2O["photoelectron_vertical_be_pohl"]["value"]}
tz = dict(zip(ORB, W["cc-pVTZ"]["occupied"]))
st = dict(zip(ORB, W["STO-3G"]["occupied"]))
errs = []
for o in ("1b1", "3a1", "1b2", "2a1"):
    eps_p = float(f4(tz[o]))
    I_k = float(f"{-eps_p * EH_EV_P:.2f}")                     # from the printed eps and 27.211
    V(f"s203-ex-eps-{o}", f4(-eps_p))                          # magnitude (minus in the source)
    V(f"s203-ex-I-{o}", f"{I_k:.2f}")
    V(f"s203-ex-meas-{o}", f"{meas[o]:.1f}")
    err = I_k - meas[o]
    assert err > 0
    errs.append(err)
    V(f"s203-ex-err-{o}", f"{err:.1f}")
    # minimal basis (practice item)
    eps_s = float(f4(st[o]))
    I_s = float(f"{-eps_s * EH_EV_P:.2f}")
    V(f"s203-p5-eps-{o}", f4(-eps_s))
    V(f"s203-p5-I-{o}", f"{I_s:.2f}")
    V(f"s203-p5-err-{o}", f"{abs(I_s - meas[o]):.1f}")
    V(f"s203-p5-sign-{o}", "low" if I_s < meas[o] else "high")
V("s203-ex-errmin", f"{min(errs):.1f}")
V("s203-ex-errmax", f"{max(errs):.1f}")
assert sorted(meas, key=meas.get) == ["1b1", "3a1", "1b2", "2a1"]
assert sorted(("1b1", "3a1", "1b2", "2a1"), key=lambda o: -tz[o]) == ["1b1", "3a1", "1b2", "2a1"]
V("s203-ex-homo", f4(-float(f4(tz["1b1"]))))
V("s203-w-lumo-tz", f4(W["cc-pVTZ"]["lowest_virtual"]))
# the cc-pVTZ HOMO in eV equals the Koopmans column of Table 1 (same run)
assert f"{-float(f4(tz['1b1'])) * EH_EV_P:.2f}" == f"{koop['cc-pVTZ']:.2f}"

# Your turn: helium, Koopmans from the best ladder orbital energy against the measured IE
he_eps = float(f4(he_best["eps"]))
V("s203-yt-eps", f4(-he_eps))
he_IK = -he_eps * EH_EV_P
V("s203-yt-I", f"{he_IK:.2f}")
V("s203-yt-err", f"{float(f'{he_IK:.2f}') - float(IE1_P):.2f}")   # from the printed 24.98 and 24.587

# =======================================================================================
# 4. Misconception: E_HF = 2 eps_1 - J for helium (best ladder basis)
# =======================================================================================
J11 = float(f4(he_best["J11"]))
two_eps = 2 * he_eps
V("s203-mc-eps", f4(-he_eps))
V("s203-mc-2eps", f4(-two_eps))
V("s203-mc-J", f4(J11))
V("s203-mc-E", f4(-(two_eps - J11)))                           # magnitude
assert abs((two_eps - J11) - he_best["E"]) < 2e-4
V("s203-mc-E-exact", f4(-he_E))
assert f4(-(two_eps - J11)) == f4(-he_E)

# =======================================================================================
# 5. What the average field misses: helium's gap to the measured energy
# =======================================================================================
gap = he_E - float(f4(E_meas))                                  # E_h, from printed values
assert gap > 0
V("s203-gap-Eh", f"{gap:.4f}")
V("s203-gap-mEh", f"{1000 * gap:.1f}")
V("s203-gap-eV", sig(gap * EH_EV_P, 3))
V("s203-gap-kJ", sig(gap * EH_KJ_P, 3))
V("s203-gap-pct", sig(100 * gap / abs(float(f4(E_meas))), 2))
# near the limit: the last two rungs change the energy by much less than the gap
assert 1000 * (ladder[NB - 1]["E"] - ladder[NB]["E"]) < 0.5 < 1000 * gap
# cyclohexene + H2 -> cyclohexane (gas), Section 3.2's tabulated route, 0.1 kJ mol-1
hyd = round(species("C6H12", "dHf_298_g") - species("C6H10", "dHf_298_g"), 1)
V("s203-hyd", f"{abs(hyd):.1f}")
# chapter editor (flag C27): the gap against the thermal energy RT at 298.15 K, Section 0.1's
# yardstick, from the printed gap in kJ mol-1
T_STD = DATA["standards"]["T_conventional"]["value"]
RT_KJ = const("k_B") * N_A * T_STD / 1000
V("s203-T", f"{T_STD:.2f}")
V("s203-Troom", f"{T_STD:.0f}")          # "room temperature (298 K)" in the prose (D24)
V("s203-gap-RT", sig(float(sig(gap * EH_KJ_P, 3)) / RT_KJ, 2))

# =======================================================================================
# 6. Practice items and challenges
# =======================================================================================
# P1 (Math skill): first ionization of phosphoric acid at 0.0100 mol L-1, x = (Ka (c - x))^(1/2)
pk1 = [r for r in species("H3PO4", "ionization_goldberg") if r["reaction"].startswith("H3PO4")][0]
V("s203-p1-pK", f"{pk1['pK']:.3f}")
Ka = float(sig(10 ** -pk1["pK"], 3))
Ka_m, Ka_e = sig(Ka * 1e3, 3), "3"
V("s203-p1-Ka-m", Ka_m)
V("s203-p1-Ka-e", Ka_e)
assert abs(Ka - float(Ka_m) * 1e-3) < 1e-12
C1 = 0.0100
V("s203-p1-c", f"{C1:.4f}")


def iterate(g, x0, n, digits=4):
    xs = [x0]
    for _ in range(n):
        xs.append(float(sig(g(xs[-1]), digits)))
    return xs


g1 = lambda x: math.sqrt(Ka * (C1 - x))                         # noqa: E731
xs = iterate(g1, 0.0, 40, 5)
x_fix = (-Ka + math.sqrt(Ka ** 2 + 4 * Ka * C1)) / 2
n_conv = next(n for n in range(1, 40) if abs(xs[n] - xs[n - 1]) < 1e-6)
V("s203-p1-n", f"{n_conv}")
V("s203-p1-tol", "0.001")                                  # mmol L-1, the stop criterion (1e-6 mol L-1)
for n in range(1, 7):
    V(f"s203-p1-x{n}", f"{1000 * xs[n]:.4f}")                  # mmol L-1
V(f"s203-p1-xn", f"{1000 * xs[n_conv]:.2f}")
assert abs(xs[n_conv] - x_fix) < 2e-6 and f"{1000 * xs[n_conv]:.2f}" == f"{1000 * x_fix:.2f}"
V("s203-p1-xq", f"{1000 * x_fix:.2f}")
V("s203-p1-pH", f"{-math.log10(xs[n_conv]):.2f}")
V("s203-p1-pH1", f"{-math.log10(xs[1]):.2f}")
slope = Ka / (2 * x_fix)                                       # |g'(x)| at the fixed point
V("s203-p1-slope", f"{slope:.2f}")
assert 0.5 < slope < 1
# signs of the changes alternate (oscillating approach)
chg = np.diff(xs[:8])
assert all(chg[i] * chg[i + 1] < 0 for i in range(len(chg) - 1))

# C3 (Math skill): the same acid at 1.00e-3 mol L-1, where the iteration fails
C3c = 1.00e-3
V("s203-c3-c", "1.00")
g3 = lambda x: math.sqrt(max(Ka * (C3c - x), 0.0))              # noqa: E731
x3 = [0.0]
for _ in range(3):
    x3.append(float(sig(math.sqrt(Ka * (C3c - x3[-1])), 3)) if Ka * (C3c - x3[-1]) > 0 else float("nan"))
# three significant figures, as K_a (7.11e-3) justifies: 2.67 from the printed K_a and from the pK alike
x1_c3 = sig(1000 * math.sqrt(Ka * C3c), 3)
assert x1_c3 == sig(1000 * math.sqrt(10 ** -pk1["pK"] * C3c), 3)
V("s203-c3-x1", x1_c3)
assert C3c - x3[1] < 0                                          # the second step needs sqrt(<0)
x3fix = (-Ka + math.sqrt(Ka ** 2 + 4 * Ka * C3c)) / 2
V("s203-c3-xfix", f"{1000 * x3fix:.3f}")
V("s203-c3-slope", f"{Ka / (2 * x3fix):.1f}")
assert Ka / (2 * x3fix) > 1
g3b = lambda x: Ka * C3c / (Ka + x)                             # noqa: E731
xb = iterate(g3b, 0.0, 40, 4)
nb_conv = next(n for n in range(1, 40) if abs(xb[n] - xb[n - 1]) < 1e-6)
V("s203-c3-nb", f"{nb_conv}")
for n in range(1, 5):
    V(f"s203-c3-b{n}", f"{1000 * xb[n]:.4f}")
V("s203-c3-bn", f"{1000 * xb[nb_conv]:.3f}")
assert abs(xb[nb_conv] - x3fix) < 2e-6
V("s203-c3-slopeb", f"{x3fix / (Ka + x3fix):.2f}")
V("s203-c3-pH", f"{-math.log10(xb[nb_conv]):.2f}")
V("s203-c3-pct", f"{100 * float(f'{1000 * xb[nb_conv]:.3f}') / 1.00:.0f}")      # percent ionized

# P2: water's O 1s orbital energy (cc-pVTZ): Koopmans in eV and kJ mol-1, photon wavelength
eps_1s = float(f4(tz["1a1"]))
V("s203-p2-eps", f4(-eps_1s))
I_1s = -eps_1s * EH_EV_P
V("s203-p2-IeV", f"{I_1s:.1f}")
V("s203-p2-IkJ-m", sig(-eps_1s * EH_KJ_P / 1e4, 4))
V("s203-p2-IkJ-e", "4")
hc_eVnm = H_PL * C_L / E_CH * 1e9                               # eV nm
V("s203-p2-hc", sig(hc_eVnm, 5))
lam = float(sig(hc_eVnm, 5)) / float(f"{I_1s:.1f}")
V("s203-p2-lam", sig(lam, 3))
homo_I = float(f"{-float(f4(tz['1b1'])) * EH_EV_P:.2f}")
V("s203-p2-ratio", f"{float(f'{I_1s:.1f}') / homo_I:.0f}")

# P3: cc-pVDZ -> cc-pVTZ step for water in kJ mol-1 against the mean O-H bond enthalpy (3.2)
step_E = float(f4(W["cc-pVDZ"]["E_HF"])) - float(f4(W["cc-pVTZ"]["E_HF"]))
V("s203-p3-dE", f"{step_E:.4f}")
V("s203-p3-kJ", sig(step_E * EH_KJ_P, 3))
b_OH = round((round(species("O", "dHf_298_g"), 1) + 2 * round(species("H", "dHf_298_g"), 1)
              - round(species("H2O", "dHf_298_g"), 1)) / 2, 1)
V("s203-p3-bOH", f"{b_OH:.1f}")
V("s203-p3-pct", sig(100 * float(sig(step_E * EH_KJ_P, 3)) / b_OH, 2))

# C1: Example 18.1's Gaussian given a new job, both electrons of helium in one Gaussian orbital.
# Per electron kinetic (3/2) zeta and attraction -2 Z (2 zeta/pi)^(1/2); repulsion J = 2 (zeta/pi)^(1/2)
# (E_h, zeta in a0^-2). E = 3 zeta - (4 sqrt2 Z - 2)(zeta/pi)^(1/2), minimum at
# zeta = (4 sqrt2 Z - 2)^2/(36 pi), where E = -3 zeta. Every printed step from the printed zeta.
ZHE = 2
z_he = (4 * math.sqrt(2) * ZHE - 2) ** 2 / (36 * math.pi)
assert abs(z_he - ladder[1]["a"][0]) < 1e-6                     # the script's one-function optimum
ZP = float(f4(z_he))
V("s203-c1-zeta", f4(z_he))
V("s203-c1-E", f4(3 * ZP))                                      # magnitude of E = -3 zeta
assert f4(-3 * ZP) == f4(ladder[1]["E"])                        # equals the text's one-function energy
V("s203-c1-zH", sig(8 / (9 * math.pi), 4))                      # hydrogen's best exponent (Example 18.1)
V("s203-c1-zion", sig(ZHE ** 2 * 8 / (9 * math.pi), 4))         # He+ alone, no repulsion
T1 = float(f4(1.5 * ZP))
V1 = float(f4(2 * ZHE * math.sqrt(2 * ZP / math.pi)))          # magnitude of the attraction
J1 = float(f4(2 * math.sqrt(ZP / math.pi)))
eps1 = T1 - V1 + J1
V("s203-c1-T", f4(T1))
V("s203-c1-V", f4(V1))
V("s203-c1-J", f4(J1))
V("s203-c1-eps", f4(-eps1))                                     # magnitude (eps < 0)
V("s203-c1-2eps", f4(-2 * eps1))
E_chk = 2 * eps1 - J1
assert f4(E_chk) == f4(-3 * ZP), (E_chk, -3 * ZP)
V("s203-c1-gain", f"{1000 * (float(f4(ladder[1]['E'])) - he_E):.1f}")      # mE_h, one -> eight functions
V("s203-c1-miss", f"{1000 * (float(f4(ladder[1]['E'])) - float(f4(E_meas))):.1f}")  # one function vs measured
V("s203-c1-pct", sig(100 * (float(f4(ladder[1]['E'])) - he_E)
                     / (float(f4(ladder[1]['E'])) - float(f4(E_meas))), 2))

# C2: helium ladder, changes and their ratios
rat = [(ladder[N]["E"] - ladder[N + 1]["E"]) / (ladder[N - 1]["E"] - ladder[N]["E"])
       for N in range(2, NMAX)]
V("s203-c2-rmin", sig(min(rat[2:]), 2))
V("s203-c2-rmax", sig(max(rat[2:]), 2))
d_last = float(f4(ladder[NMAX - 1]["E"])) - float(f4(ladder[NMAX]["E"]))
V("s203-c2-dlast", f"{1000 * d_last:.1f}")
# the ladder to six decimals (micro-hartrees) for the challenge, and differences in mE_h
E6d = {N: float(f"{ladder[N]['E']:.6f}") for N in ladder}
for N in ladder:
    V(f"s203-c2-E{N}", f"{E6d[N]:.6f}")
D6 = {N: 1000 * (E6d[N - 1] - E6d[N]) for N in range(2, NMAX + 1)}
for N in D6:
    V(f"s203-c2-d{N}", f"{D6[N]:.3f}")
R6 = {N: D6[N] / D6[N - 1] for N in range(3, NMAX + 1)}
for N in R6:
    V(f"s203-c2-r{N}", f"{R6[N]:.2f}")
# D24 / PC-031 (C20.7): the tail uses the unrounded last ratio, printed with a guard digit as
# s203-c2-rlast, and the limit and the ratio use the unrounded tail (rest 0.049, not 0.050)
r_last = R6[NMAX]
V("s203-c2-rlast", f"{r_last:.3f}")
rest = D6[NMAX] * r_last / (1 - r_last)                          # mE_h, geometric tail
V("s203-c2-rest", sig(rest, 2))
V("s203-c2-lim", f"{E6d[NMAX] - rest / 1000:.5f}")
V("s203-c2-gap", f"{1000 * (E6d[NMAX] - float(f4(E_meas))):.1f}")
assert rest < 0.1 * 1000 * gap
V("s203-c2-ratio", sig((1000 * (E6d[NMAX] - float(f4(E_meas)))) / rest, 1))

# =======================================================================================
# Figures
# =======================================================================================
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
DASH, DASHDOT, DOT = (0, (5, 2)), (0, (6, 2, 1.5, 2)), (0, (1.2, 1.6))
REF = dict(color=SLATEB, lw=0.7, ls=DOT)

# ---- Figure 1: helium SCF, change of the energy from the previous round (the quantity the
# tolerance applies to) against the round ----
nshow = len(hist) - 1
while nshow > 1 and dErnd[nshow - 1] < 1e-11:
    nshow -= 1
ns = np.arange(1, nshow + 1)
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.semilogy(ns, dErnd[:nshow], color=GARNET, lw=1.3, marker="o", ms=3.5, mfc=GARNET)
ax.axhline(TOL, **REF)
ax.text(nshow, TOL * 1.4, "tolerance, $10^{-6}$ $E_\\mathrm{h}$", color=SLATE, ha="right",
        va="bottom", fontsize=7)
ax.set_xlabel("Round of the iteration")
ax.set_ylabel("Size of the change in energy\nfrom the previous round/$E_\\mathrm{h}$")
ax.set_xlim(0.7, nshow + 0.3)
ax.set_xticks(ns)
ax.set_ylim(dErnd[nshow - 1] / 3, dErnd[0] * 3)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch20_03_scf." + ext))
plt.close(fig)


def plain3(x):
    """Three significant figures as a plain decimal (no e-notation), for the HTML data table."""
    d = max(0, 2 - int(math.floor(math.log10(abs(x)))))
    return f"{x:.{d}f}"


with open(os.path.join(FIG, "ch20_03_scf.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Round", "Energy/hartree", "Size of the change from the previous round/millihartree"])
    w.writerow([0, f"{hist[0]:.8f}", ""])
    for k in range(1, nshow + 1):
        w.writerow([k, f"{hist[k]:.8f}", plain3(1000 * dErnd[k - 1])])
V("s203-fig1-nshow", f"{nshow}")
V("s203-fig1-alt", ("Graph on a logarithmic axis: the change in helium's energy from one round of the "
                    "iteration to the next shrinks by a nearly constant factor."))
assert len(val.items[-1][1]) <= 150
V("s203-fig1-long", (
    f"The horizontal axis shows the round of the iteration, from 1 to {nshow}; the vertical axis, "
    f"on a logarithmic scale, shows by how much the energy of helium in a basis of {WORDS[NIT]} "
    f"Gaussian functions fell from the round before, in hartrees. Round 1 lowers the total energy of helium below "
    f"the value computed with the starting orbital, that of a lone electron with no repulsion, by "
    f"{1000 * dErnd[0]:.0f} millihartrees. The points fall on a nearly straight line, each about "
    f"{sig(fac, 1)} times the one before, so that every round gains about one decimal place. A dotted "
    f"horizontal line marks the tolerance of one microhartree; the round {steps_to_tol - 1} point lies "
    f"above it and the round {steps_to_tol} point below it, where an iteration with this tolerance "
    f"would stop; the later points show the iteration converging further. The converged "
    f"energy is {f4(E_inf).replace('-', '−')} hartrees."))
V("s203-it-chg1", f"{1000 * dErnd[0]:.0f}")

# ---- Figure 2: a 1s Slater function and its fits by one, two and three Gaussians ----
rp = np.linspace(0, 4, 801)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(3.25, 2.3), gridspec_kw={"width_ratios": [2.0, 1.0],
                                                                       "wspace": 0.32})
styles = {1: (BLUE, DASH), 2: (DGOLD, DASHDOT), 3: (NAVY, DOT)}
for ax, rmax in ((ax1, 4.0), (ax2, 0.5)):
    r_ = np.linspace(0, rmax, 801)
    ax.plot(r_, np.exp(-r_), color=GARNET, lw=1.4)
    for n in (1, 2, 3):
        col, ls = styles[n]
        ax.plot(r_, gsum(n, r_), color=col, lw=1.3, ls=ls)
    ax.set_xlim(0, rmax)
ax1.set_ylim(0, 1.05)
ax2.set_ylim(0.4, 1.03)
ax1.set_xlabel("Distance from the nucleus, $r$/$a_0$")
ax2.set_xlabel("$r$/$a_0$")
ax1.set_ylabel("Function value")
ax1.text(-0.30, 1.02, "(a)", transform=ax1.transAxes, ha="left", va="bottom", fontweight="bold")
ax2.text(-0.42, 1.02, "(b)", transform=ax2.transAxes, ha="left", va="bottom", fontweight="bold")
# labels in panel (a), each beside a short sample of its line, in the empty upper right
for y, n, lab in ((0.92, 0, "Slater, e$^{-r}$"), (0.82, 1, "1 Gaussian"), (0.72, 2, "2 Gaussians"),
                  (0.62, 3, "3 Gaussians")):
    col, ls = (GARNET, "-") if n == 0 else styles[n]
    ax1.plot([1.75, 2.25], [y, y], color=col, lw=1.3, ls=ls)
    ax1.text(2.35, y, lab, color=col, ha="left", va="center", fontsize=7)
ax2.set_xticks([0, 0.25, 0.5])
ax2.set_xticklabels(["0", "0.25", "0.5"])
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch20_03_sto." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch20_03_sto.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["r/a0", "Slater exp(-r)", "1 Gaussian fit", "2 Gaussian fit", "3 Gaussian fit"])
    for x in np.round(np.arange(0, 4.0001, 0.1), 2):
        xa = np.array([x])
        w.writerow([f"{x:.1f}", f"{math.exp(-x):.4f}", f"{gsum(1, xa)[0]:.4f}",
                    f"{gsum(2, xa)[0]:.4f}", f"{gsum(3, xa)[0]:.4f}"])
r_c = np.linspace(0, 8, 80001)
sgn = np.sign(gsum(1, r_c) - np.exp(-r_c))
cross1 = r_c[1:][np.diff(sgn) != 0]
assert len(cross1) == 2 and sgn[0] < 0, cross1                  # below, above, below
V("s203-fig2-alt", ("Two graphs of a Slater function and Gaussian fits: three Gaussians follow it "
                    "closely, but only the Slater function has a sharp peak at the nucleus."))
assert len(val.items[-1][1]) <= 150
V("s203-fig2-long", (
    "Panel (a) plots function values from 0 to 1 against the distance from the nucleus from 0 to 4 "
    "bohr radii; panel (b) enlarges the region from 0 to 0.5 bohr radii. The solid line is the 1s "
    "Slater function e to the minus r, which starts at 1 with a sharp point and falls exponentially. "
    "The dashed, dash-dot and dotted lines are least-squares fits by one, two and three Gaussian "
    f"functions. At the nucleus they reach only {gsum(1, np.array([0.0]))[0]:.2f}, "
    f"{gsum(2, np.array([0.0]))[0]:.2f} and {gsum(3, np.array([0.0]))[0]:.2f}, each with a flat top. "
    f"The one-Gaussian fit lies above the Slater function between {cross1[0]:.1f} and "
    f"{cross1[1]:.1f} bohr radii and below it elsewhere, while "
    f"the three-Gaussian fit stays within {dev3[rr >= 0.5].max():.3f} of it beyond 0.5 bohr radii."))

val.write()
print("values written:", len(val.items))
for k_, v_ in val.items:
    if not k_.endswith(("alt", "long")):
        print(f"{k_:22s} {v_}")
