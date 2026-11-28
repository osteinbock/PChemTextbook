"""Section 20.4: run the section's Psi4 calculations and store their results (helper script).

Run with the Psi4 Python, not the system Python (work/psi4_setup_2026-11-14.md):

    <tools>/psi4env\\python.exe -I compute\\ch20\\ch20_04_psi4.py [part ...]

Parts (default: listing and atomization):
  listing     the worked calculation. Writes the input below (the listing printed in Section 20.4,
              character for character) and runs it exactly as the text tells students to run it,
              ``psi4 -n 2 water_b3lyp.in``, in a private working folder (2 threads; the input
              asks for 2 GB). Input and full output are kept beside the JSON
              (ch20_04_water.in, ch20_04_water.out).
  reparse     re-read the stored ch20_04_water.out without running Psi4 again.
  atomization single-point energies of H2O (at the measured structure from the registry), the O
              atom (triplet) and the H atom (doublet), HF, MP2, CCSD(T) and B3LYP with cc-pVTZ,
              frozen core, conventional integrals (2 threads, 2 GB), through the Psi4 Python API.

Results go to compute/ch20/ch20_04_psi4.json with method, basis, geometry, Psi4 version and date.
The section's normal script compute/ch20/ch20_04.py reads only the JSON, so the book builds
without Psi4. Numbers are read from Psi4 (output file by pattern, or the API's return values),
never typed.

build_figures.ps1 runs every chNN_*.py with the system Python; without Psi4 this script does
nothing and keeps the stored JSON.
"""
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SB = os.path.dirname(os.path.dirname(HERE))
ENV = os.path.dirname(sys.executable)                 # ...\tools\psi4env
PSI4_SCRIPT = os.path.join(ENV, "Scripts", "psi4-script.py")
JSON_PATH = os.path.join(HERE, "ch20_04_psi4.json")

# The listing printed in the book (verbatim block in src/ch20_04.tex; ch20_04.py checks that the
# two agree character for character).
LISTING = """\
memory 2 gb

molecule water {
  0 1
  O
  H 1 0.96
  H 1 0.96 2 104.5
}

set {
  basis cc-pVTZ
}

optimize('b3lyp')
frequency('b3lyp')
"""
# Chapter editor, 2026-11-15 (flags C8-C10): the set block and the basis name are written as in
# Section 20.3's listing, and the file has its own name, so that it does not overwrite 20.3's.
COMMAND = ["psi4", "-n", "2", "water_b3lyp.in"]     # as printed in the text
RUN = "water_b3lyp"        # file name the text gives students
NAME = "ch20_04_water"     # stored copies beside the JSON


def parse_listing_output(out):
    """Results of the worked calculation, read from its Psi4 output file."""
    # optimized geometry: the Z-matrix block after "Final optimized geometry and variables"
    # (the last Cartesian blocks of the output belong to the displaced geometries of the
    # finite-difference frequency step, not to the minimum)
    m = re.search(r"Final optimized geometry and variables:.*?Geometry \(in Angstrom\), charge = (-?\d+), "
                  r"multiplicity = (\d+):\s*\n\s*\n\s*O\s*\n\s*H\s+1\s+([\d.]+)\s*\n\s*H\s+1\s+([\d.]+)\s+2\s+([\d.]+)",
                  out, re.S)
    assert m, "no final optimized geometry"
    charge, mult = int(m.group(1)), int(m.group(2))
    r1, r2, angle = float(m.group(3)), float(m.group(4)), float(m.group(5))
    # the optimizer's internal coordinates at the converged step (the same numbers, as a check)
    ic = re.findall(r"R\(1,2\)\s+=\s+[\d.]+\s+([\d.]+)\s*\n\s*R\(1,3\)\s+=\s+[\d.]+\s+([\d.]+)\s*\n"
                    r"\s*B\(2,1,3\)\s+=\s+[\d.]+\s+([\d.]+)", out)
    assert ic and abs(float(ic[-1][0]) - r1) < 1e-6 and abs(float(ic[-1][2]) - angle) < 1e-5, (ic, r1, angle)
    # the optimizer's convergence rows (step, total energy, delta E)
    steps = re.findall(r"^\s+(\d+)\s+(-\d+\.\d+)\s+(-?\d\.\d+e[-+]\d+)\s", out, re.M)
    e_bottom = re.findall(r"Total E_e, Electronic energy at well bottom\s+(-?\d+\.\d+)", out)
    # harmonic vibrational analysis
    va = out[out.index("==> Harmonic Vibrational Analysis <=="):]
    freqs = re.findall(r"Freq \[cm\^-1\]\s+(.*)\n", va)[-1].split()
    irreps = re.findall(r"^\s+Irrep\s+(.*)\n", va, re.M)[-1].split()
    imaginary = [f for f in freqs if f.endswith("i")]
    real = sorted(float(f) for f in freqs if not f.endswith("i"))
    zpve = re.findall(r"Correction ZPVE to E_e\s+[\d.]+ \[kcal/mol\]\s+([\d.]+) \[kJ/mol\]\s+([\d.]+) \[Eh\]", out)
    hcorr = re.findall(r"Correction H\s+[\d.]+ \[kcal/mol\]\s+([\d.]+) \[kJ/mol\]\s+([\d.]+) \[Eh\]", out)
    t_thermo = re.findall(r"Total H, Enthalpy at\s+([\d.]+) \[K\]", out)
    walls = re.findall(r"Psi4 wall time for execution:\s+(\d+):(\d+):([\d.]+)", out)
    psi_wall = None
    if walls:
        h, mm, s = walls[-1]
        psi_wall = int(h) * 3600 + int(mm) * 60 + float(s)
    nbf = re.findall(r"Number of basis functions:\s+(\d+)", out)
    header_version = re.findall(r"Psi4 (\S+) release", out)
    return {
        "psi4_version_in_output": header_version[0],
        "method": "B3LYP (Psi4's b3lyp; density-fitted SCF, Psi4's defaults)",
        "basis": "cc-pVTZ",
        "n_basis_functions_orbital": int(nbf[0]),
        "start_geometry": "Z-matrix r(OH) = 0.96 angstrom, angle HOH = 104.5 degree (from the input)",
        "charge_multiplicity": [charge, mult],
        "optimized_zmatrix_as_printed": [m.group(3), m.group(4), m.group(5)],
        "r_OH_angstrom": [r1, r2],
        "angle_HOH_degree": angle,
        "optimization_steps": int(steps[-1][0]),
        "energy_opt_final_hartree": float(steps[-1][1]),
        "energy_well_bottom_hartree_freq_step": float(e_bottom[-1]),
        "harmonic_frequencies_cm-1": real,
        "frequency_tokens_as_printed": freqs,
        "irreps_as_printed": irreps,
        "imaginary_frequencies": imaginary,
        "zpve_kJ_mol": float(zpve[-1][0]), "zpve_hartree": float(zpve[-1][1]),
        "thermal_enthalpy_correction_kJ_mol": float(hcorr[-1][0]),
        "thermal_enthalpy_correction_hartree": float(hcorr[-1][1]),
        "thermo_T_K": float(t_thermo[-1]),
        "wall_time_s_printed_by_psi4": psi_wall,
    }


def run_listing(psi4):
    work = tempfile.mkdtemp(prefix="s204_psi4_")
    scratch = os.path.join(work, "scratch")
    os.makedirs(scratch)
    inp = os.path.join(work, RUN + ".in")
    with open(inp, "w", encoding="utf-8", newline="\n") as f:
        f.write(LISTING)
    env = dict(os.environ)
    env["PSI_SCRATCH"] = scratch
    env["PATH"] = os.pathsep.join([ENV, os.path.join(ENV, "Library", "bin"), os.path.join(ENV, "Scripts"),
                                   env.get("PATH", "")])
    cmd = [sys.executable, PSI4_SCRIPT] + COMMAND[1:]
    t0 = time.perf_counter()
    run = subprocess.run(cmd, cwd=work, env=env, capture_output=True, text=True)
    wall = time.perf_counter() - t0
    out_path = os.path.join(work, RUN + ".out")
    if run.returncode != 0 or not os.path.exists(out_path):
        print(run.stdout[-3000:], run.stderr[-3000:])
        raise SystemExit("psi4 failed")
    shutil.copy(inp, os.path.join(HERE, NAME + ".in"))
    shutil.copy(out_path, os.path.join(HERE, NAME + ".out"))
    shutil.rmtree(work, ignore_errors=True)
    res = reparse({"wall_time_s_measured_by_script": wall, "date": datetime.date.today().isoformat(),
                   "psi4_version": psi4.__version__})
    return res


def reparse(keep=None):
    out = open(os.path.join(HERE, NAME + ".out"), encoding="utf-8", errors="replace").read()
    old = keep if keep is not None else load().get("listing_run", {})
    res = {"about": ("worked calculation of Section 20.4: the listing printed in the section, run as "
                     "printed by compute/ch20/ch20_04_psi4.py; results read from ch20_04_water.out"),
           "command": " ".join(COMMAND), "threads": 2, "memory": "2 gb (from the input)",
           "machine": ("build machine of the book (Windows 11 desktop, shared with other jobs while this "
                       "ran; 2 threads)"),
           "listing": LISTING}
    for k in ("date", "psi4_version", "wall_time_s_measured_by_script"):
        if k in old:
            res[k] = old[k]
    res.update(parse_listing_output(out))
    return res


def run_atomization(psi4):
    sys.path.insert(0, os.path.join(SB, "compute"))
    from registry import species                      # the sandbox registry
    r_oh = species("H2O", "bond_length_OH_cccbdb")    # angstrom
    a_hoh = species("H2O", "bond_angle_HOH_cccbdb")   # degree
    work = tempfile.mkdtemp(prefix="s204_psi4at_")
    psi4.core.set_output_file(os.path.join(work, "atomization.out"), False)
    psi4.core.IOManager.shared_object().set_default_path(work)
    psi4.set_memory("2 GB")
    psi4.set_num_threads(2)
    water = psi4.geometry(f"0 1\nO\nH 1 {r_oh!r}\nH 1 {r_oh!r} 2 {a_hoh!r}\n", name="water")
    o_atom = psi4.geometry("0 3\nO\n", name="o_atom")
    h_atom = psi4.geometry("0 2\nH\n", name="h_atom")
    common = {"basis": "cc-pvtz", "freeze_core": True, "scf_type": "pk", "mp2_type": "conv",
              "e_convergence": 1e-10, "d_convergence": 1e-8}
    E = {}
    t0 = time.perf_counter()
    for mol_name, mol, ref, dft_ref in (("H2O", water, "rhf", "rks"), ("O", o_atom, "uhf", "uks"),
                                        ("H", h_atom, "uhf", "uks")):
        psi4.core.clean()
        psi4.core.clean_options()
        psi4.set_options(dict(common, reference=ref))
        e_hf = psi4.energy("scf", molecule=mol)
        if mol_name == "H":
            # one electron: no correlation energy, so MP2 and CCSD(T) equal HF within the basis
            e_mp2 = e_ccsdt = e_hf
        else:
            psi4.core.clean()
            e_mp2 = psi4.energy("mp2", molecule=mol)
            psi4.core.clean()
            e_ccsdt = psi4.energy("ccsd(t)", molecule=mol)
        psi4.core.clean()
        psi4.core.clean_options()
        psi4.set_options(dict(common, reference=dft_ref))
        e_b3 = psi4.energy("b3lyp", molecule=mol)
        E[mol_name] = {"HF": e_hf, "MP2": e_mp2, "CCSD(T)": e_ccsdt, "B3LYP": e_b3}
        print(mol_name, E[mol_name], flush=True)
    wall = time.perf_counter() - t0
    psi4.core.close_outfile()
    shutil.copy(os.path.join(work, "atomization.out"), os.path.join(HERE, "ch20_04_atomization.out"))
    shutil.rmtree(work, ignore_errors=True)
    return {
        "about": ("single-point energies for the atomization energy of water, run by "
                  "compute/ch20/ch20_04_psi4.py through the Psi4 Python API; output kept as "
                  "ch20_04_atomization.out"),
        "date": datetime.date.today().isoformat(),
        "psi4_version": psi4.__version__,
        "basis": "cc-pVTZ",
        "options": {k: str(v) for k, v in common.items()},
        "references": "H2O RHF/RKS; O atom triplet (0 3) and H atom doublet (0 2) UHF/UKS",
        "geometry": {"r_OH_angstrom": r_oh, "angle_HOH_degree": a_hoh,
                     "source": "species.H2O.bond_length_OH_cccbdb and bond_angle_HOH_cccbdb (measured r_e)"},
        "note": ("H atom: one electron, so its MP2 and CCSD(T) energies are its UHF energy within the "
                 "basis; no spin-orbit correction for the O atom"),
        "energies_hartree": E,
        "wall_time_s_measured_by_script": wall,
        "threads": 2, "memory": "2 GB",
    }


def load():
    if os.path.exists(JSON_PATH):
        with open(JSON_PATH, encoding="utf-8") as f:
            data = json.load(f)
        if "listing_run" not in data and "listing" in data:   # first layout (one run, flat)
            data = {"listing_run": data}
        return data
    return {}


def main():
    parts = sys.argv[1:] or ["listing", "atomization"]
    psi4 = None
    if parts != ["reparse"]:
        try:
            import psi4
        except ImportError:
            print("ch20_04_psi4.py: Psi4 not importable here; stored ch20_04_psi4.json kept")
            return
    data = load()
    if "listing" in parts:
        data["listing_run"] = run_listing(psi4)
    if "reparse" in parts:
        data["listing_run"] = reparse()
    if "atomization" in parts:
        data["atomization"] = run_atomization(psi4)
    with open(JSON_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "listing"} for k, v in data.items()},
                     indent=1))


if __name__ == "__main__":
    main()
