# Writer note: Section 20.3 Mean-field orbitals and the choice of basis

Writer agent (claude-opus-5-5), 2026-11-14, sandbox `sandboxes/s203`, prompt `work/prompts/writer_common_v4.md`.

## Storyline (written before drafting)

- **Question:** How can a calculation find the orbitals of many electrons when the field each electron
  feels depends on where all the others are, and what do the choices made along the way cost?
- **Answer:** It replaces the other electrons by their average charge cloud and repeats the calculation
  until the orbitals reproduce the field they were computed in; each orbital is built from a set of
  functions, enlarged until more functions no longer lower the energy. The result puts water's
  photoelectron bands in the right order and within one to four electronvolts, but it misses the energy
  of electrons avoiding one another, about 0.04 E_h for helium, which no basis can supply.
- **Steps** (one subsection each):
  1. Each electron in the field of the others: the average field, one eigenvalue equation per orbital,
     orbital energies, the Hartree-Fock method by name.
  2. A calculation that must agree with itself: guess, field, new orbitals, repeat (Math note on fixed
     points); helium from the script, the energy at each round (Figure 1); the converged energy below
     the one-exponent result of 18.2.
  3. Functions to build orbitals from: Slater and Gaussian functions, the cusp, why Gaussians win in
     practice, and three Gaussians imitating one Slater function (Figure 2).
  4. From a few functions to hundreds: minimal, split-valence, polarized, correlation-consistent and
     diffuse sets, decoded once; water's energy ladder from our Psi4 run against the database
     (Table 1); the In practice box on reading a method line, with the input as run.
  5. Orbital energies and the energy to remove an electron: Koopmans' theorem, the Worked example on
     water's photoelectron spectrum, the HOMO across eleven bases, and the misconception that the
     total energy is the sum of orbital energies.
  6. What an average field cannot see: electrons avoid one another; helium's gap to the measured
     energy, in E_h, eV and kJ/mol, set beside a reaction enthalpy of Part I; the one pointer to 20.4.
- **Entry:** the method itself. The first paragraph states the circularity (the field needs the
  orbitals, the orbitals need the field) and the way out (guess and repeat until nothing changes); the
  second says what the section measures, an energy ladder for water and its photoelectron spectrum.
  The other entries of the chapter differ (20.1 a puzzle, 20.2 benzene's stabilization, 20.4 a
  striking number).

The storyline was kept. Step 4 also carries the In practice box with the Psi4 input listing (the
editor-in-chief's Psi4 instruction of 2026-11-14), and step 2 gives helium's ladder of one to eight
Gaussians in one paragraph.

## Length

3,088 words by `tools/prose_stats.py` (target 3,200; range 2,560–3,840), 3 percent below the target.
The scope of the outline row is covered in full; I did not pad. Two figures, one table, four
boxes (Math note, In practice, Worked example, Common misconception, never two of a type adjacent).
Practice items 5, challenges 3, all with full solutions.

prose_stats: median sentence 19 words, 5 short sentences (1.6 per 1k), 0 short paragraph openers,
5 colons (1.6 per 1k), 0 short pairs, 38 paragraphs, none over six sentences, no sentence over 40 words
outside the misconception box's italic statement plus its first reply sentence (as the tool joins
them). "hence" 1, "notice" 1, "very"/"really" 0. Numbers of 10,000 or more: none in the text (the
O 1s energy in kJ/mol is printed as 5.396 × 10⁴).

## Paragraph first sentences, in order

- The orbitals of a molecule with many electrons cannot be found one electron at a time, because every
  electron is pushed by all the others.
- A second choice comes with it, because every orbital is assembled from a finite set of functions
  whose size limits the answer.
- [Each electron in the field of the others] The difficulty lies in a single term of the Hamiltonian.
- The way forward is to replace the repulsion that an electron feels from the others at each instant
  by the repulsion from their average distribution.
- In this field each orbital obeys an eigenvalue equation of the kind met in Section 14.3 (Eq. 20.1).
- [A calculation that must agree with itself] Because F̂ contains its own solutions, Eq. 20.1 cannot be
  solved in one pass.
- (Math note) A quantity x that satisfies x = g(x) is a fixed point of the function g.
- To run this loop, the orbital must be written in a form that a computer can adjust.
- For two electrons in one orbital the mean field is the repulsion of the other electron's cloud alone.
- The starting guess is the orbital that one electron would have alone with the nucleus, without any
  repulsion.
- The converged energy lies below that of the single effective nuclear charge of Section 18.2.
- The script also adds Gaussian functions one at a time, with the widths of each set chosen anew.
- [Functions to build orbitals from] The functions closest to real orbitals are the Slater-type
  orbitals, whose radial part is (Eq. 20.2) …
- A Gaussian-type orbital has instead the radial part (Eq. 20.3) …
- Gaussians are nonetheless what nearly every program uses, because of the integrals.
- Several Gaussians added with fixed coefficients can imitate one Slater function, and Figure 20.2 shows
  how well.
- [From a few functions to hundreds] A minimal basis set has one function for each occupied atomic
  orbital.
- Two further kinds of function complete the names in Table 20.1.
- The correlation-consistent sets cc-pVDZ, cc-pVTZ and cc-pVQZ give each valence orbital two, three or
  four functions.
- The energies of Table 20.1 come from runs of the free program Psi4 for this section.
- A set that can do everything the previous one could gives an energy at least as low, as the variation
  principle requires.
- (In practice) The methods section of a paper names a calculation in the form "HF/cc-pVTZ," with the
  method before the slash and the basis set after it.
- The geometry lists the atoms, each hydrogen with its bond partner and the measured O–H distance.
- [Orbital energies and the energy to remove an electron] The orbital energies are the most directly
  useful product of the calculation.
- (Example 20.1) Our Psi4 run of water with the cc-pVTZ set gives the orbital energies …
- Two errors of opposite sign are at work in Koopmans' estimate, and here one of them dominates.
- The HOMO column of Table 20.1, and the eleven bases that the CCCBDB compares, show that this error
  does not come from the basis.
- (Misconception) A common reading of an orbital energy is that it is the energy of one electron …
- [What an average field cannot see] Real electrons avoid each other at every instant, and this is the
  one thing a mean field cannot describe.
- The helium calculation of this section's script puts a number on this gap.
- This gap is only 1.4% of helium's total energy, yet it is close in size to the enthalpy released when
  cyclohexene takes up hydrogen.

**Share of words before the main result.** The main result, the Hartree–Fock equation with its
self-referring operator (Eq. 20.1), appears after about 496 of 2,996 tokens, 17 percent of the
section; the lead states the method in words in its first paragraph.

## Files

- `sandboxes/s203/src/ch20_03.tex`, `ch20_03_practice.tex`, `ch20_03_solutions.tex`.
- `sandboxes/s203/compute/ch20/ch20_03.py`: every printed number (217 `\val` keys), both figures,
  CSVs, and `ch20_03_he_basis.json` (helium exponents). Needs numpy, scipy and matplotlib, not Psi4.
  Run time about 2 minutes, mostly the optimization of the helium exponents for one to eight
  Gaussians.
- `sandboxes/s203/compute/ch20/ch20_03_psi4.py`: the Psi4 helper. `--run water` (11 bases, each
  optimized from the measured structure; 9 min with 2 threads, 2 GB) and `--run he` (the script's own
  helium bases, as an independent check). Without `--run` it exits at once, so `build_figures.ps1`,
  which calls every chapter script with the system Python, never reruns Psi4. Results in
  `ch20_03_psi4.json` (Psi4 1.11, method, basis, start geometry, optimized geometry, the listing as run,
  settings, date); the Psi4 output logs `ch20_03_psi4.log.water` and `.log.he` sit beside it.
- Figures `sandboxes/s203/figures/ch20_03_scf.{pdf,svg,csv}` (Figure 20.1) and
  `ch20_03_sto.{pdf,svg,csv}` (Figure 20.2), both rendered and looked at.

## Psi4 against the database (the comparisons the text prints)

- HF total energies, seven bases: Psi4 agrees with `species.H2O.energies_cccbdb` (HF row) to
  5.7e-7 E_h at worst; the text says "within 1 μE_h" (computed and rounded up).
- Koopmans HOMO, eleven bases: agrees with `koopmans_ie_hf_cccbdb` to 0.0012 eV; the text says "to
  0.01 eV" (the printed precision).
- Orbital energies HF/cc-pVTZ and HF/STO-3G agree with `hf_orbital_energies_cccbdb` to 1e-4 E_h.
  Psi4's 1b2 energy is −0.7219 E_h against the database's −0.7220, so the Worked example prints
  19.64 eV (1b2) and 36.82 eV (2a1) where the registry note derives 19.65 and 36.83 eV from the
  database. The printed errors (1.2, 0.9, 1.0, 4.2 eV) are the registry's "0.9–4.2 eV".
- Helium: Psi4 with the script's own exponents reproduces the script's energies to 1e-8 E_h and orbital
  energies to 1e-7 E_h for all eight bases (asserted in `ch20_03.py` when the stored exponents match).
- Basis-function counts (7, 13, 19, 24, 58, 115, 172) are Psi4's; the script asserts that the counts for
  STO-3G and 6-31G follow the rule stated in the text and that 6-31G* uses six Cartesian d functions
  (19 functions), as the database's program does.

## Check values of the packet, verified

Helium with optimized s-Gaussians: 1 −2.3010, 2 −2.7471, 3 −2.8357, 4 −2.8552, 6 −2.8612 E_h, as in
the packet; 8 functions −2.8616 E_h (geometric extrapolation in C20.2: limit near −2.86167). One
Gaussian on H at ζ = 8/(9π) gives −4/(3π) E_h (asserted). Four functions converge to 1e-6 E_h in 6
rounds from the one-electron guess (packet: about seven), each round multiplying the error by about
0.07. The best orbital energy is −0.9179 E_h, Koopmans 24.98 eV against 24.59 eV measured. The general
closed-shell Fock matrix h + 2J − K gives the same converged energy as the text's h + J (asserted).

## Registry check (work/ch19/flags_registry.json)

- **N6 (should-fix, this section):** Hartree, Fock and Koopmans appear only as names ("named after the
  physicists Douglas Hartree and Vladimir Fock", "named after Tjalling Koopmans"); no years, no claim
  about who introduced or related what, no anecdotes. The script does not read the history keys.
- **N8:** water's bands are labeled by orbital only (1b1, 3a1, 1b2, 2a1); no ion-state label is printed.
- N1–N5, N7, N9 and N10 concern keys this section does not read; the script's docstring says so.

## Registry values added

None. Every input is in the registry: the CCCBDB water entries, Pohl's photoelectron energies, the ASD
helium ionization energies, the measured water structure, the formation enthalpies of H, O, H2O,
C6H10 and C6H12, the first pK of phosphoric acid, and the constants. The Psi4 results are computed
values stored in the compute folder, not registry entries.

## Decisions and points I was unsure about

- **Psi4 listing in the text.** The packet (written before the Psi4 decision) says "no code listings";
  the brief says to show any input as a static listing exactly as run. I show one eight-line input in
  the In practice box "Reading a method line", typeset with `\ttfamily\small` in a `flushleft` (no new
  command; the style files have no listing environment). Its geometry numbers come through `\val`, and
  the script asserts that the stored listing equals the registry structure and the options. 20.4 keeps
  the worked calculation with input and output and may cite this box for the slash notation. If the
  editor prefers a listing command, one is needed in both style files.
- **Geometry.** Each water energy is at its own HF-optimized structure, as in the CCCBDB, so the
  comparison is like for like (the listing therefore ends in `psi4.optimize("scf")`). No geometry is
  printed (20.4's); one clause says a better basis also shifts the computed bond length and angle.
- **"pk".** Psi4 uses density fitting by default; the runs use conventional integrals so that they match
  the database to 1e-6 E_h. The box explains the option in one sentence.
- **Exchange for helium.** The script builds F = h + J; the text says in words that exchange cancels each
  electron's repulsion with its own share of the cloud.
- **18.2's number is not printed.** The script computes −(27/16)² E_h only to assert that three Gaussians
  lie above it and four below; the text says this in words.
- **Measured He energy:** −(IE1 + IE2) from the ASD keys, −2.9034 E_h, cited to 18.2.
- **Size comparison:** helium's gap (110 kJ/mol) beside the hydrogenation enthalpy of cyclohexene,
  118.8 kJ/mol, recomputed by 3.2's route and called a comparison of sizes. 20.4's opener sets the gap
  against a bond energy; mine is a reaction enthalpy, as the packet suggests.
- **Explanation of the Koopmans errors** (relaxation against the missing electron-avoidance energy) is
  hedged ("evidently wins"); the P20.2 solution says the core value is "probably somewhat lower" than
  Koopmans' estimate (no sourced O 1s measurement exists in the registry, so none is printed).
- **Distinct two-electron integrals** for water/cc-pVTZ (about 1.5 million) are counted by the script from
  N = 58 with the eightfold symmetry; a count, not a cost or timing (20.4's).
- **"whose value at the nucleus is 1"**: the 1 is e⁰, not a data value. "1 E_h" in the unit definition
  likewise.
- **Table 20.1** has five columns (basis, N, E_HF, ΔE, −ε_HOMO); the packet's "kind" column is in
  the caption instead, because six columns overflowed 320 px in HTML.
- **Index:** `\term{polarization functions}` is no longer sentence-initial, so its index entry is lower
  case.
- **Forward pointer:** one, the last sentence, to Section 20.4 (correlation), which its packet delivers.
  Section 20.2 is cited for the matrix eigenvalue problem and the Hückel sum; 20.1 for the measured
  bands and hybrids; 19.2 for the LCAO and E_h; 19.3 for "ionization energies map orbital energies".

## Symbols to propose for spec/notation.md §9 (Part III)

| Proposed | Meaning | From |
| --- | --- | --- |
| *ε*<sub>*i*</sub>, *ε*<sub>HOMO</sub> | orbital energy (orbitals numbered from 1; `\varepsilon`, the glyph the book uses for *ε*<sub>0</sub>) | 20.3 |
| *F̂* | Fock operator | 20.3 |
| *E*<sub>HF</sub> | Hartree–Fock total energy | 20.3 |
| *E*<sub>h</sub> | hartree, atomic unit of energy, used as a unit | 19.2, 20.3 |
| *χ*<sub>1</sub>, *χ*<sub>2</sub>, … | basis functions (numeric indices) | 20.3 |
| *c*<sub>*j*</sub> | expansion coefficients of an orbital in a basis | 19.2, 20.3 |
| *ζ* | exponent of a Slater (*a*<sub>0</sub>⁻¹) or Gaussian (*a*<sub>0</sub>⁻²) function | 20.3 |
| *N* | number of basis functions | 20.3, 20.4 |
| *J* | repulsion energy of the two electrons in helium's orbital (misconception box only) | 20.3 |
| *I*<sub>*i*</sub> | ionization energy from orbital *i* (19.3's *I*) | 20.3 |
| *x*<sub>*n*</sub>, *g* | iterate and iteration function (Math note and practice items only) | 20.3 |
| *r*<sub>12</sub> | distance between two electrons | 18.2, 20.3 |

## Interactive (not built)

A stepper for the helium SCF: one round per click, with the number of Gaussians (one to eight) and the
starting guess (lone-electron orbital, or a deliberately poor wide Gaussian) as controls, showing the
energy above the converged value on a logarithmic axis and the orbital against r. Figure 20.1 is its
static equivalent.

## Builds

- Print (`build_print.ps1`): `PASS ...\sandboxes\s203\book_print.pdf ua2` (veraPDF, PDF/UA-2). No
  undefined references. The two overfull boxes in the log are in the Chapter 19 and 20 opener stubs,
  not in this section. Section 20.3 prints on pages 10–13, its practice items on 13–14.
- `tools/column_gaps.py --pages 10-14`: 0 columns with a gap over 10 percent.
- HTML (`build_html.ps1`): "Conversion complete: No obvious problems".
- axe (audit_all.js, FILTER as given, 19 pages, 76 runs at 320 and 1000 px, details closed and open):
  first run 4 × `empty-table-header` on Ch20.S3 (Table 20.1's all-math headers) and 320 px overflow on
  Ch20.S3 (the six-column `table*` and two long displays) and on the solutions page (one inline chain).
  Fixed: Table 20.1 is now a one-column `table` with five columns and text in every header ("Functions,
  N"; "E_HF/E_h" with the slash as text), the kinds of basis set moved into the caption, the two
  displays set as `align*`, the inline chain split at the equals sign. Second run: **0 violations**;
  320 px overflow only on Chx1.html (the known front-matter page).
