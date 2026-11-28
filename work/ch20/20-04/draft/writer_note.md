# Writer note, Section 20.4 Beyond the mean field: correlation, density functionals and predictions

Writer agent, 2026-11-14. Sandbox `sandboxes/s204` (short book, Part III).

## Storyline (written before drafting)

- **Question.** The mean field misses the energy of electrons avoiding each other. How do calculations
  recover it, what do they then predict well, and how does a student know whether to trust a computed number?
- **Answer.** Perturbation theory and coupled cluster add the correlation energy rung by rung at a steeply
  rising cost; density functionals reach it more cheaply through the electron density with an approximate
  functional. At good levels of theory water's structure comes within about a picometer and a degree of
  experiment, its harmonic frequencies within about one percent of the experimental harmonic values, and its
  atomization enthalpy within a few percent, while Hartree–Fock misses a third of the bonding energy. A number
  is trusted only after it has been checked against a measured structure or spectrum, and a student can run
  such a check with Psi4 on a laptop.
- **Entry (a striking number, different from 20.1–20.3).** The energy Hartree–Fock misses for one water molecule
  is less than half a percent of its total energy, yet it is 84% of the enthalpy needed to take the molecule
  apart into atoms (Section 3.2's value).
- **Steps (one per subsection; step 4 spans two headings, as in the packet's proposal).**
  1. The energy of electrons avoiding each other: E_corr defined (Eq. 20.1), water's within a basis, and what
     it does to a bond energy (HF against CCSD(T) atomization energy from Psi4).
  2. A ladder of better methods: MP2, CCSD, CCSD(T), Table 20.1, the basis matters too, level of theory.
  3. The density instead of the wavefunction: DFT in words, B3LYP, the total-energy trap, judged by differences.
  4. Finding the bottom of the surface (geometry optimization, Table 20.2) and Frequencies to compare with a
     spectrum (Table 20.3, misconception, zero-point energy, atomization enthalpies against experiment).
  5. What each step up costs: Figure 20.1, Math note, Worked example 20.1.
  6. A calculation from start to finish: installing Psi4, the listing, its results (Table 20.4) and the four
     checks; In practice box "When the calculation will not run"; two closing sentences for Part III.

## Psi4 (editor-in-chief's decision of 2026-11-14; replaces the packet's "no program chosen")

- **Helper script** `sandboxes/s204/compute/ch20/ch20_04_psi4.py`, run with
  `<tools>/psi4env\python.exe -I compute\ch20\ch20_04_psi4.py [listing|atomization|reparse]`
  (2 threads, 2 GB). Results in `compute/ch20/ch20_04_psi4.json` with Psi4 version (1.11), method, basis,
  geometry and date; the input and full outputs are kept beside it (`ch20_04_water.in`, `ch20_04_water.out`,
  `ch20_04_atomization.out`). The section script `ch20_04.py` reads only the JSON, so the book builds without
  Psi4. Under the system Python (as `build_figures.ps1` runs every `chNN_*.py`) the helper does nothing.
- **The listing** printed in the section is the input file run, character for character, with the command
  printed in the text (`psi4 -n 2 water.in`). `ch20_04.py` asserts that the verbatim block in `ch20_04.tex`
  equals the stored input and that the command appears in the text, so they cannot drift apart. I dropped a
  comment line from the first version so that every line fits a 320 px screen (longest line 18 characters).
- **Run 1 (listing):** B3LYP/cc-pVTZ optimization (2 steps, converged) and frequencies: R_e 96.13 pm, θ 104.58°,
  harmonic 3801, 1639, 3902 cm⁻¹, no imaginary frequency, E −76.459850 E_h. Database (CCCBDB) at the same level:
  96.14 pm, 104.52°, 3800, 1640, 3901 cm⁻¹, −76.459841 E_h. The run's printed wall time was 30 s (two earlier
  runs of the same input under heavier machine load took 95 and 129 s; the text prints the stored run's 30 s,
  hedged as "about", on "the desktop computer used for this book, with two processor cores").
- **Run 2 (atomization):** single points at the measured structure (registry r_e, angle), HF, MP2, CCSD(T) and
  B3LYP with cc-pVTZ, frozen core, conventional integrals; O atom triplet and H atom doublet UHF/UKS (H: MP2 and
  CCSD(T) = UHF for one electron). Psi4's CCSD(T) water energy at the measured structure agrees with the
  CCCBDB's at its own minimum within 20 µE_h, a check that the two programs compute the same thing.
  This run supplies the outline's "reaction energies" with numbers: electronic atomization energies
  (HF 645.2, MP2 956.0, CCSD(T) 941.5, B3LYP 954.7 kJ/mol) and, with water's zero-point and thermal enthalpy
  from the run-1 B3LYP frequencies and 5/2 RT per atom, atomization enthalpies at 298.15 K (HF 598.0, MP2 908.8,
  CCSD(T) 894.3, B3LYP 907.5 kJ/mol) against 3.2's 927.0 kJ/mol. These are computed values, not registry data.
- **Setup instructions** (section text, an enumerated list): Miniforge (github.com/conda-forge/miniforge,
  BSD-3, conda-forge as its only channel; Windows: Miniforge Prompt; macOS/Linux: bash on the installer), then
  `conda create -n p4dev psi4 python=3.12 -c conda-forge`, `conda activate p4dev`, `psi4 --version`, and the
  run. The conda command is the one the psicode.org install page for v1.11.0 generates for every platform
  (Windows, Mac, Mac Silicon, Linux; checked 2026-11-14 in the site's own data file
  `data/installs/cmd/v111.json` of github.com/psi4/psicode-hugo-website, because the page builds the command
  in JavaScript; "p4dev" is the page's own environment name, "arbitrary"). I did **not** use the page's
  `psi4 --test`: it needs pytest, which the conda-forge psi4 package does not install (checked in our
  environment), so the book's check is `psi4 --version` (prints 1.11) and then the worked calculation itself.
  The commands are in `\texttt` inside the list rather than a verbatim block, so they wrap at 320 px.
- **The verbatim block** passes veraPDF (PDF/UA-2) in print; see the build results below for HTML.

## Registry numbers check (work/ch19/flags_registry.json): how each finding is handled

- **N3** (scaled frequencies): every scaled value is recomputed in `ch20_04.py` as scale factor × stored
  harmonic (B3LYP/cc-pVTZ 3673, 1585, 3771; MP2/cc-pVTZ in P20.4 3661, 1569, 3776; the run's harmonics scaled
  in the P20.7 solution 3674, 1584, 3771). The database's printed scaled numbers are never cited.
- **N10** (formal cost exponents): not printed. Only the measured two-point slopes (3.4, 3.2, 3.5, 5.0, 4.6)
  and the all-six fits (3.2, 3.9) of the methanol timings, said to be measured on one old workstation and
  "not the formal scaling of the methods".
- **N6**: the only history entry used, kohn-sham-1965, is supported by its title; the text says only that Kohn
  and Sham published the orbital equations in 1965 (year read from the entry).
- **N1, N2, N4, N5, N7, N8, N9**: other sections' values; none is used here.

## Registry values

No value added to the registry. New computed values come from the Psi4 runs (JSON above). The experimental
structure, frequencies, CCCBDB energies, geometries, frequencies and methanol timings are the registry's.

## Decisions and things I was unsure about

- **Correlation energy of water** is given within a basis (cc-pVTZ −274.4, aug-cc-pVQZ −296.9 mE_h) and called
  "at least" 0.2969 E_h in the lead; the text says why the full value is larger (incomplete basis, frozen core).
- **Lead ratio:** 780 kJ/mol against 927.0 kJ/mol, 84%. The atomization enthalpy is 3.2's 298.15 K value
  (recomputed from the same keys, each formation enthalpy rounded to 0.1 as 3.2 does), as the packet asks.
- **B3LYP trap** is a plain paragraph, not a box, so the section has one Common misconception (the packet's,
  "It seems natural to expect ..."). I added one sentence that functionals offer no systematic ladder of
  improvement and earn trust through tests; it is standard, unsourced content, hedged by its wording.
- **Statement "B3LYP mixes a share of Hartree–Fock exchange with terms built from the density and its
  gradient"**: standard description of a hybrid functional, no registry source; the science checker may
  want it trimmed.
- **Mechanism sentences hedged:** why HF underbinds ("The likely reason is ... pairs of electrons of opposite
  spin ... between the nuclei"), why correlation converges slowly with the basis, why the CCSD(T)/cc-pVTZ
  atomization enthalpy is 3.5% low ("a gap that the incomplete basis explains at least in part").
- **Table 20.1** dropped the aug-cc-pVQZ share column (the print table was 38 pt too wide with six
  columns); the column headers use TZ and aug-QZ, explained in the caption.
- **Figure 20.1** shows four methods (HF, B3LYP, MP2, CCSD(T)) with the four-color palette, dash patterns and
  markers; CCSD is left out of the plot (its line nearly overlaps CCSD(T) and five series exceed the palette)
  but its slope is in the text and its times are in the CSV.
- **Notation used (propose for spec/notation.md §9):** E_corr (correlation energy, E − E_HF, negative), E_HF;
  ρ(**r**) electron density (written `\rho(\vect{r})`; ρ is mass density in Part I, a different part);
  E_xc[ρ] once; N number of basis functions; b the exponent in t ∝ N^b, inside the Math note only; t wall-clock
  time; ν̃1, ν̃2, ν̃3 (spectroscopists' numbering, stated once); R_e, θ; Δ_at H for the atomization enthalpy (3.2
  uses "enthalpy of atomization"; check that 3.2's symbol, if any, matches).
- **Terms:** correlation energy, Møller–Plesset perturbation theory, coupled cluster, level of theory (not in
  the packet's list; defined here), electron density, density functional theory, exchange–correlation
  functional, geometry optimization, harmonic frequency, scale factor.
- **Forward pointers:** none outside the section. Inside the section, the zero-point paragraph points to the
  worked calculation "at the end of this section".
- **Interactives (none in the text):** a cost-and-accuracy explorer (pick method and basis for water, see the
  geometry error, frequency error and methanol time; Tables 20.1–20.3 and Figure 20.1 are its static
  equivalent), and a runnable Psi4 notebook of the worked calculation (the outline's candidate).

## Layout changes made for the 320 px reflow and axe

- Table 20.1 lost its total-energy column (too wide at 320 px; the B3LYP-trap paragraph now prints the
  CCSD(T)/cc-pVTZ total beside the B3LYP total). Table 20.2 gives deviations in parentheses after each value
  (three columns instead of five). Table 20.3 is transposed (rows: fundamental, harmonic, HF, B3LYP, CCSD(T);
  columns ν̃1–ν̃3). The atomization display is one term per line; two inline expressions in the solutions are
  split at the operators. Table headers keep the unit outside math (`$R_\mathrm{e}$/\si{\pico\metre}`), because
  a header cell that holds only math counts as an empty header for axe (empty-table-header).
- **RT and R_e.** The packet's collision note says "R never the gas constant here", but its §12 allows RT per
  mole explicitly; the section uses RT (for 5/2 RT per free atom) and R_e for the bond length, which never meet
  in one expression. The part editor may prefer N_A k_B T.

## First sentences of the paragraphs, in order

1. For one water molecule, the energy that the Hartree–Fock method of Section 20.3 leaves out is at least
   0.2969 E_h, only 0.39% of the molecule's total energy of about −76.3636 E_h.
2. The missing energy comes from the way electrons keep out of each other's way.
3. The mean field lets each electron move in the averaged charge cloud of all the others, so it misses the way
   the electrons keep apart from moment to moment.
4. For a molecule with as many electrons as water no exact energy is at hand.
5. The correlation energy matters for chemistry because it changes when bonds break.
6. The simplest way to add correlation treats it as a perturbation.
7. The methods of Table 20.1 are ranked by the share of the CCSD(T) correlation energy that each recovers in the
   same basis.
8. The basis matters as much as the method, and most of all for the correlation energy.
9. A wavefunction of n electrons depends on three coordinates for each electron, so for water's ten electrons it
   is a function of thirty variables.
10. In practice the method solves orbital equations much like the Hartree–Fock equations, in the form that Kohn
    and Sham published in 1965.
11. A B3LYP total energy is a trap for anyone who compares it with the energies behind Table 20.1.
12. Each energy in Table 20.1 belongs to one arrangement of fixed nuclei, a point on the potential-energy surface
    of Section 11.1, which the Born–Oppenheimer approximation of Section 19.1 defines.
13. Water's computed structures, in Table 20.2, follow the ladder of energies.
14. The curvature of the surface at its minimum is the force constant of Section 19.1, and the oscillator of
    Section 15.3 turns it into a frequency.
15. Against the experimental harmonic wavenumbers, CCSD(T) comes within 19 cm⁻¹, or 1.2%, and B3LYP lies below
    by at most 42 cm⁻¹, or 1.1%.
16. (Misconception) It seems natural to expect that a perfect calculation would reproduce the bands a
    spectrometer records.
17. The frequencies also give the zero-point energy of Section 15.3, which is needed to compare a computed bond
    energy with a measured enthalpy.
18. Accuracy is paid for in computer time, and the price rises at a different pace for each method.
19. (Math note) If the time grows as a power of the size, t ∝ N^b, then log t = log(constant) + b log N.
20. Between the two largest bases, with 116 and 184 functions, the measured slopes are 3.4 for Hartree–Fock,
    3.2 for B3LYP, 3.5 for MP2, 5.0 for CCSD and 4.6 for CCSD(T).
21. Set side by side, Table 20.1 and Figure 20.1 show the trade that every calculation makes.
22. (Example 20.1) On the workstation of Figure 20.1, a CCSD(T) calculation of methanol in the aug-cc-pVTZ
    basis took 16,073 s.
23. Psi4 is a free, open-source quantum chemistry program, and this book uses its version 1.11.
24. The input asks for a geometry optimization of water with B3LYP in the cc-pVTZ basis, followed by a frequency
    calculation at the optimized structure.
25. The line 0 1 gives the charge and the spin multiplicity of a neutral singlet.
26. The output file is long, and four checks decide whether its numbers can be used.
27. (In practice) The setup steps above are complete without any outside help.
28. Every number in this section is the end of a chain of stated approximations: fixed nuclei, a finite basis,
    a truncated ladder of excitations or an approximate functional, and a harmonic well.

**Share of words before the main result.** The ladder's first result (Table 20.1 and the ranking paragraph)
starts after 22% of the section's words; the answer to the storyline's question about predictions (water's
structure within a picometer and a degree, Table 20.2) starts after 42%. The lead states both in words on the
first page.

(After the first-sentence list was made, seven paragraphs of more than six sentences were split; the new
paragraphs open with "The energy that this neglect costs is the correlation energy", "The coupled cluster method
improves the Hartree–Fock wavefunction itself instead", "Density functionals are judged not by their total
energies but rather by differences", "The comparison is fair only because the measured values are themselves
equilibrium values", "Any reaction energy is computed the same way", "Fourth, a result at a standard level of
theory should agree with published calculations at that level", and, in the In practice box, "The numbers
themselves come from the quantum chemistry program, never from the assistant".)

## Build results (final source, 2026-11-15)

- Print: `PASS ...\sandboxes\s204\book_print.pdf ua2` (veraPDF). The section is on printed pages 10–14 (PDF
  pages 16–20), practice items and challenges on 14–15. column_gaps.py on PDF pages 16–21: 0 columns with a gap
  over 10%. The verbatim listing is tagged and passes.
- HTML: axe over 19 pages (FILTER of the brief), 76 runs, **0 violations**; at 320 px only Chx1.html (known front
  matter) overflows. The verbatim listing renders as `<pre class="ltx_verbatim">` and fits at 320 px. An earlier
  run found empty-table-header and three tables wider than 320 px; fixed as described above.

## Style checks

"hence" 0, "notice" 1, "very"/"really" 0, "Many students" 0; no paragraph of more than six sentences outside the
setup list; no sentence opens with a cross-reference; colons 0.8 per 1,000 words; median sentence 20 words;
one short paragraph opener outside the Worked example; the section ends on its consequence (two sentences that
close Part III), not a summary. Numbers of 10,000 or more go through siunitx, which groups them with a comma.

## Word count

prose_stats: 3,606 words (body, boxes included), 174 sentences. The section ends below the 4,000-word target (within the 3,200–4,800
range): the outline's scope is covered (correlation energy, MP2/CC ranked, DFT in words, geometry optimization,
frequencies, reaction energies, cost against accuracy, worked calculation, setup instructions, the AI-assistant
passage, the run Practice item), and the four tables carry many of the numbers that prose would otherwise need.
