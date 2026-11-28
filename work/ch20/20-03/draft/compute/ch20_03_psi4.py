"""Section 20.3: the Psi4 calculations the section prints, run once and stored as JSON.

Run with the Psi4 Python (work/psi4_setup_2026-11-14.md), from the sandbox root:
  <tools>/psi4env\\python.exe -I compute/ch20/ch20_03_psi4.py --run water
  <tools>/psi4env\\python.exe -I compute/ch20/ch20_03_psi4.py --run he
Without --run (as build_figures.ps1 calls every compute script with the system Python) it does
nothing, so the book builds without Psi4 and never reruns these calculations.

What it runs:
  water: for each of the 11 bases of species.H2O.koopmans_ie_hf_cccbdb, exactly the statements of
    the listing printed in the In practice box of Section 20.3 (geometry from the measured
    structure, species.H2O.bond_length_OH_cccbdb and bond_angle_HOH_cccbdb; basis; scf_type pk;
    psi4.optimize("scf")), then one psi4.energy("scf") at the optimized structure to read the
    orbital energies. Stored: Hartree-Fock energy, orbital energies (energy order, with Psi4's
    irrep labels), number of basis functions and primitives, optimized r(OH) and angle (not
    printed in 20.3; 20.4 owns geometries).
  he: helium in the section's own s-Gaussian bases (exponents from compute/ch20/ch20_03_he_basis.json,
    written by ch20_03.py), as an independent check of the script's own integrals and SCF.
Machine settings (not physics): 2 threads, 2 GB, a private scratch folder.
"""
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, "ch20_03_psi4.json")
LOG = os.path.join(HERE, "ch20_03_psi4.log")

if "--run" not in sys.argv:
    print("ch20_03_psi4.py: nothing to do without --run water|he (results are stored in "
          "ch20_03_psi4.json)")
    sys.exit(0)
what = sys.argv[sys.argv.index("--run") + 1]

try:
    import psi4
except ImportError:
    print("ch20_03_psi4.py: psi4 is not importable with this Python; stored JSON kept")
    sys.exit(0)

SCR = os.path.join(os.environ.get("TEMP", HERE), "psi4_scratch_s203")
os.makedirs(SCR, exist_ok=True)
psi4.core.IOManager.shared_object().set_default_path(SCR)
psi4.set_num_threads(2)
psi4.set_memory("2 GB")
psi4.core.set_output_file(LOG + "." + what, False)

with open(os.path.join(ROOT, "registry", "data.json"), encoding="utf-8") as fh:
    DATA = json.load(fh)
H2O = DATA["species"]["H2O"]

store = {}
if os.path.exists(OUT):
    with open(OUT, encoding="utf-8") as fh:
        store = json.load(fh)
store["program"] = "Psi4 " + psi4.__version__
store["python_api"] = True


def orbitals(wfn):
    """Orbital energies in energy order with Psi4's irrep labels; number occupied."""
    labels = wfn.molecule().irrep_labels()
    eps = wfn.epsilon_a().nph
    pairs = []
    for h, block in enumerate(eps):
        for e in block:
            pairs.append((float(e), labels[h]))
    pairs.sort()
    nocc = wfn.nalpha()
    return pairs, nocc


if what == "water":
    R_OH = H2O["bond_length_OH_cccbdb"]["value"]      # angstrom, measured r_e
    ANG = H2O["bond_angle_HOH_cccbdb"]["value"]       # degree, measured
    BASES = [r["basis"] for r in H2O["koopmans_ie_hf_cccbdb"]["value"]]
    rows = []
    for basis in BASES:
        psi4.core.clean()
        psi4.core.clean_options()
        t0 = datetime.datetime.now()
        # ---- the listing printed in Section 20.3 (In practice box), with this basis ----
        psi4.geometry(f"""
O
H 1 {R_OH}
H 1 {R_OH} 2 {ANG}
""")
        psi4.set_options({"basis": basis, "scf_type": "pk"})
        psi4.optimize("scf")
        # ---- end of the listing ----
        e_opt = psi4.variable("CURRENT ENERGY")
        mol = psi4.core.get_active_molecule()
        mol.update_geometry()
        e_sp, wfn = psi4.energy("scf", return_wfn=True)
        assert abs(e_sp - e_opt) < 1e-7, (basis, e_sp, e_opt)
        pairs, nocc = orbitals(wfn)
        xyz = mol.geometry().np * psi4.constants.bohr2angstroms
        import numpy as np
        r1 = float(np.linalg.norm(xyz[1] - xyz[0]))
        r2 = float(np.linalg.norm(xyz[2] - xyz[0]))
        v1, v2 = xyz[1] - xyz[0], xyz[2] - xyz[0]
        ang = float(np.degrees(np.arccos(np.dot(v1, v2) / (r1 * r2))))
        rows.append({
            "basis": basis,
            "E_HF": float(e_sp),
            "E_HF_from_optimize": float(e_opt),
            "occupied": [e for e, _ in pairs[:nocc]],
            "occupied_irreps_psi4": [l for _, l in pairs[:nocc]],
            "lowest_virtual": pairs[nocc][0],
            "nbf": wfn.basisset().nbf(),
            "nprimitive": wfn.basisset().nprimitive(),
            "puream": bool(wfn.basisset().has_puream()),
            "r_OH_opt_angstrom": (r1 + r2) / 2,
            "angle_HOH_opt_degree": ang,
            "seconds": (datetime.datetime.now() - t0).total_seconds(),
        })
        print(basis, e_sp, pairs[nocc - 1][0], wfn.basisset().nbf(), flush=True)
    store["water"] = {
        "method": "HF (restricted, closed shell), scf_type pk (conventional four-index integrals)",
        "geometry": ("optimized at each method/basis with psi4.optimize('scf'), started from the "
                     f"measured structure r(OH) = {R_OH} angstrom, angle {ANG} degree "
                     "(species.H2O.bond_length_OH_cccbdb, bond_angle_HOH_cccbdb)"),
        "listing": ['import psi4', 'psi4.geometry("""', 'O', f'H 1 {R_OH}',
                    f'H 1 {R_OH} 2 {ANG}', '""")',
                    'psi4.set_options({"basis": "cc-pVTZ", "scf_type": "pk"})',
                    'psi4.optimize("scf")'],
        "units": "E_HF and orbital energies in hartree (E_h); r in angstrom; angle in degree",
        "settings": "2 threads, 2 GB memory; Psi4 default convergence for optimizations",
        "date": datetime.date.today().isoformat(),
        "rows": rows,
    }

elif what == "he":
    with open(os.path.join(HERE, "ch20_03_he_basis.json"), encoding="utf-8") as fh:
        HEB = json.load(fh)
    res = []
    for entry in HEB["bases"]:
        psi4.core.clean()
        psi4.core.clean_options()
        exps = entry["exponents"]
        lines = ["cartesian", "****", "He 0"]
        for a in exps:
            lines += ["S 1 1.00", f"  {a!r} 1.0"]
        lines.append("****")
        psi4.geometry("""
0 1
He
symmetry c1
""")
        psi4.basis_helper("\n".join(lines), name=f"s203he{len(exps)}", set_option=True)
        psi4.set_options({"scf_type": "pk", "e_convergence": 1e-10, "d_convergence": 1e-10})
        e, wfn = psi4.energy("scf", return_wfn=True)
        eps = sorted(float(x) for x in wfn.epsilon_a().np)
        res.append({"N": len(exps), "exponents": exps, "E_HF": float(e), "epsilon_1": eps[0]})
        print(len(exps), e, eps[0], flush=True)
    store["helium_check"] = {
        "method": "HF, the section's own s-Gaussian bases on He (exponents from ch20_03.py), "
                  "scf_type pk, e and d convergence 1e-10",
        "units": "hartree",
        "date": datetime.date.today().isoformat(),
        "rows": res,
    }
else:
    sys.exit("unknown --run " + what)

with open(OUT, "w", encoding="utf-8") as fh:
    json.dump(store, fh, indent=1)
print("written", OUT)
