"""Section 22.5: Psi4 normal modes of H2O and CO2 for Figure 22.5-1 (helper script).

Run with the Psi4 Python, not the system Python (as for compute/ch20/ch20_04_psi4.py):

    <tools>/psi4env\\python.exe -I compute\\ch22\\ch22_05_psi4.py

For each molecule: geometry optimization and harmonic frequency analysis with B3LYP/cc-pVTZ,
Section 20.4's level of theory (Psi4 defaults otherwise; 2 threads, 2 GB), through the Psi4 Python
API. Stored in compute/ch22/ch22_05_psi4.json: Psi4 version, date, level, the optimized Cartesian
geometry (angstrom, Psi4's standard orientation), the atomic masses Psi4 used (u), and for every
vibration its harmonic wavenumber, its irrep as Psi4 prints it (a D2h or C2v subgroup label) and its
normalized Cartesian displacement vector ('x' of Psi4's vibrational analysis: not mass weighted, so
sum of m_i * x_i is zero and the center of mass stays fixed).

The section's script compute/ch22/ch22_05.py reads only the JSON, so the book builds without Psi4.
The harmonic wavenumbers are used only to match each vector to its mode; the text prints the
measured fundamentals from the registry and cites Section 20.4 for water's computed values.
build_figures.ps1 runs every chNN_*.py with the system Python; without Psi4 this script does
nothing and keeps the stored JSON.
"""
import datetime
import json
import os
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(HERE, "ch22_05_psi4.json")

try:
    import psi4
except ImportError:          # system Python: keep the stored results
    sys.exit(0)

BOHR = psi4.constants.bohr2angstroms

MOLECULES = {
    # rough starting structures; the optimization moves the atoms to the minimum
    "H2O": "0 1\nO\nH 1 0.96\nH 1 0.96 2 104.5\nsymmetry c2v\n",
    "CO2": "0 1\nC 0.0 0.0 0.0\nO 0.0 0.0 1.17\nO 0.0 0.0 -1.17\n",
}


def run(name, zmat, work):
    psi4.core.clean()
    psi4.core.clean_options()
    psi4.set_memory("2 GB")
    psi4.set_num_threads(2)
    out = os.path.join(work, f"s225_{name}.out")
    psi4.core.set_output_file(out, False)
    mol = psi4.geometry(zmat, name=f"s225_{name}")
    psi4.set_options({"basis": "cc-pVTZ"})
    t0 = time.perf_counter()
    e_opt = psi4.optimize("b3lyp", molecule=mol)
    e, wfn = psi4.frequency("b3lyp", molecule=mol, return_wfn=True)
    wall = time.perf_counter() - t0
    m = wfn.molecule()
    geom = m.geometry().np * BOHR
    atoms = [m.symbol(i) for i in range(m.natom())]
    masses = [m.mass(i) for i in range(m.natom())]
    vib = wfn.frequency_analysis
    omega = vib["omega"].data
    trv = vib["TRV"].data
    gamma = vib["gamma"].data
    x = vib["x"].data                       # (3N, 3N) normalized Cartesian displacements
    modes = []
    for k in range(len(omega)):
        if trv[k] != "V":
            continue
        w = complex(omega[k])
        assert abs(w.imag) < 1e-6, f"imaginary frequency in {name}"
        vec = x[:, k].reshape(m.natom(), 3)
        modes.append({"harmonic_cm-1": round(w.real, 2), "irrep_as_printed": str(gamma[k]),
                      "displacement_normalized": [[round(float(c), 6) for c in row] for row in vec]})
    with open(out, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    shutil_copy(out, os.path.join(HERE, f"ch22_05_psi4_{name}.out"))
    return {
        "method": "B3LYP (Psi4's b3lyp; density-fitted SCF, Psi4's defaults)", "basis": "cc-pVTZ",
        "energy_opt_hartree": float(e_opt), "energy_freq_hartree": float(e),
        "atoms": atoms, "masses_u": masses,
        "geometry_angstrom": [[round(float(c), 6) for c in row] for row in geom],
        "modes": modes, "wall_time_s": round(wall, 1),
        "converged": "Final optimized geometry" in text,
    }


def shutil_copy(a, b):
    import shutil
    shutil.copy(a, b)


def main():
    work = tempfile.mkdtemp(prefix="s225_psi4_")
    os.environ["PSI_SCRATCH"] = work
    psi4.core.IOManager.shared_object().set_default_path(work)
    res = {"psi4_version": psi4.__version__, "date": datetime.date.today().isoformat(),
           "level": "B3LYP/cc-pVTZ", "threads": 2, "memory": "2 GB",
           "note": "normal-mode vectors for the drawings of Figure 22.5-1; displacement vectors are "
                   "Psi4's 'x' (normalized, not mass weighted), rows = atoms in 'atoms' order, "
                   "columns = x, y, z of Psi4's standard orientation"}
    for name, zmat in MOLECULES.items():
        res[name] = run(name, zmat, work)
        print(name, [md["harmonic_cm-1"] for md in res[name]["modes"]],
              [md["irrep_as_printed"] for md in res[name]["modes"]])
    with open(JSON_PATH, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print("written", JSON_PATH)


if __name__ == "__main__":
    main()
