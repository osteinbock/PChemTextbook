# Writer note: Section 26.1 The canonical ensemble

Writer agent (claude-opus-5-5), 2026-11-15. Sandbox `sandboxes/s261`.

## Storyline (written before drafting)

- **Question.** Chapter 25 counted the states of one molecule in a bath. How do we count the states of a
  whole sample, whose molecules collide and trade energy all the time, and why does such a sample at a
  fixed temperature have one definite energy when each of its molecules does not?
- **Answer.** Treat the whole sample as the "molecule" of Chapter 25: one copy among many in a bath is in
  each of its states with the Boltzmann factor of that state's energy. The sum of these factors is the
  canonical partition function Q, the energy follows from it by one derivative, and its spread relative
  to the mean falls as N^(-1/2), far below anything measurable for a mole. For independent identical
  molecules Q = q^N/N!, and interactions enter Q through the pair potential, which is where the second
  virial coefficient of Section 1.3 comes from.
- **Entry (a puzzle).** One argon atom's energy has a root-mean-square spread of 82 percent of its mean
  (computed), yet a calorimeter finds one energy for a mole. By the end of the first page the reader knows
  that the sample is treated as Chapter 25's molecule and that its energy is sharp because it is large.
- **Steps (one subsection each).**
  1. Copies of a sample: ensembles; 25.1's ratio argument applied to one copy in the bath of the others.
  2. The partition function of the sample: Q, U = -(d ln Q/d beta)_V, the Math note on the fixed volume.
  3. Why the energy is sharp: the fluctuation formula, Figure 1, Worked example (argon; copper cluster).
  4. Independent molecules: Q = q^N, Q = q^N/N!, the Derivation, the Math note, the misconception.
  5. Molecules that interact: B(T) from the pair potential, Figure 2.

The packet's storyline was kept; the subsection titles are "Copies of a sample", "The partition function of
a sample", "Why the energy is sharp", "Independent molecules", "Molecules that interact" (none matches the
Atkins or Engel and Reid headings the packet lists).

## Files

- `sandboxes/s261/src/ch26_01.tex` (section), `ch26_01_practice.tex` (6 practice items, 2 challenges),
  `ch26_01_solutions.tex` (each solution ends with a `\par` and one line "Answer: ...").
- `sandboxes/s261/compute/ch26/ch26_01.py` writes `compute/out/ch26_01.tex` and
  `figures/ch26_01_spread.{pdf,svg,csv}`, `figures/ch26_01_virial.{pdf,svg,csv}`.
- `sandboxes/s261/audit_s261.js` (copy of `tools/axe/audit_all.js` with the packet's FILTER).

## Figures

- **Figure 26.1** (`fig-ch26-can-spread`): energy distribution of a monatomic ideal gas (gamma density with
  shape 3N/2) against E/U for N = 10, 100, 1000, 10,000 (chosen), scaled to unit peak height; computed
  through its logarithm. The three narrow peaks sit inside one another, so a frameless legend with line
  samples (and the dash patterns of the palette) replaces direct labels; the legend sits in the empty upper
  right. Rendered and inspected.
- **Figure 26.2** (`fig-ch26-can-virial`): B(T) of argon, open squares = the ten values of Figure 1.7
  (recomputed with Section 1.3's method and asserted against its printed B(300 K) = -15.2 and
  T_B = 409 K), solid curve = Lennard-Jones B(T) with sigma and eps/k_B **fitted here by least squares to
  those ten values** (the orchestrator's instruction: no open LJ set fitted to B(T) exists). The fitted
  values are 342 pm and 120 K; the curve stays within 0.7 cm3/mol of every point (rms 0.4) and crosses zero
  at 410 K against 409 K. Text and caption say "fitted"; the text says in one sentence that the
  viscosity-fitted well depth of C0.4 (93.3 K) is shallower and points to C1, where it gives T_B = 319 K
  (90 K too low). No photograph.
- No interactive (as instructed). Where one would go: a slider for N that narrows the distribution of
  Figure 26.1, with the relative spread (2/3N)^(1/2) printed beside it; Figure 26.1 and the Worked example
  are its static equivalent.

## Registry and numbers

- No registry value added. Used: k_B, N_A, h, m_e (constants); p_standard; Ar molar mass, cv_298K_1bar,
  low_pressure_isotherms, boyle_isotherms, R_reference_eos (as Section 1.3); Svehla's LJ set (Ar);
  Cu cp_298_s and Vm_298_s; N2 molar mass; H2O cp_liquid_298K_1bar.
- Values earlier chapters printed, recomputed and asserted in the script: 3/2 R = 12.47 (2.3,
  s23-cvm-mono); argon B(300 K) = -15.2, T_B = 409 K, 150 and 700 K grid ends (1.3); sigma = 354.2 pm,
  eps/k_B = 93.3 K (0.2, s02-c2-sig, s02-c2-ek). The script also checks its Lennard-Jones integral against
  two textbook reduced values (B*/(2 pi/3) = -2.538 at T* = 1, T*_B = 3.418).
- **Registry check** (`work/ch25/flags_registry.json`, final): flags N1-N10 concern history entries, the CO
  residual entropy, H2/HD/D2, Atkinson's kinetics, the hydrogen heat capacities and JANAF entropies; none
  touches a value this section uses. The 26.1 note in `registry_values.md` (viscosity parameters give
  T_B near 325 K; my integration gives 319 K, the note's figure was approximate) is handled as above.
- Chosen inputs, each said to be chosen in the text or item: N values of Figure 1; the copper cluster of
  1000 atoms (its 2.8 nm diameter computed from the molar volume, as a sphere); the hydration shell of 500
  water molecules (P5); the defect gap k_B x 200 K (P2); 1.00 microliter (P6); 150, 300, 500 K and the
  10 percent deeper well (C1).
- Worked example and Your turn: C_V of argon from the registry (12.48, said to be within 0.06% of 3/2 R);
  U = 3/2 nRT. The copper Your turn takes C_V from C_p of bulk copper (the item says "take C_V from the
  molar heat capacity of bulk copper") and compares the spread with the Dulong-Petit thermal energy
  3N k_B T, cited to Eq. 13.18. Every printed result is computed from the printed (rounded) inputs.

## Notation (proposals for spec/notation.md section 9)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *E*<sub>*i*</sub> | energy of state *i* of a whole sample (decision 8 of the outline) | 26.1 | proposed |
| 𝒩, 𝒩<sub>*i*</sub> (`\mathcal{N}`) | number of copies in an ensemble, number in state *i*; used only in the subsection "Copies of a sample" | 26.1 | proposed |
| Δ*E*<sub>rms</sub> | root-mean-square spread of the energy, (⟨*E*²⟩ − ⟨*E*⟩²)<sup>1/2</sup> | 26.1 | proposed |
| *E*<sub>p</sub>(*r*) | pair potential, as in C0.4 | 26.1 | proposed |
| *B*\*, *T*\* | reduced second virial coefficient and reduced temperature, inside C1 only | 26.1 | (Challenge only) |

The Lennard-Jones well depth is written in words in the text; *ε* and *σ* appear only inside C1, defined
there. *Λ* only as 25.3's *q*<sub>T</sub> = *V*/*Λ*³. Heat does not appear as a symbol.

## Decisions on the packet's open choices

- The variance is derived in the text (product rule plus the chain rule, one Math note), so there is no C3.
- The virial formula Eq. 26.6 is stated, with its derivation named as beyond the section (the cluster
  expansion is long); C1 asks only for the reduced form and the numerical integration.
- The probability of state i appears as the fraction of copies, e^(-beta E_i)/Q, in words; 𝒩_i/𝒩_j only in
  the ratio of the first subsection.
- One forward pointer, in the misconception, to Section 26.2 (k_B ln Q and the mixing entropy of a gas
  with itself). C2 does not mention 26.2.
- The text adds one paragraph on the copies as a counting device (averages over copies stand for averages
  over time, an assumption justified by its success) and one on the single N! for molecules with internal
  motion, Q = (q_T q_R q_V q_E)^N/N!, which 26.2 and 26.3 rely on; and one sentence linking Q = q^N to
  Einstein's heat capacity (Eq. 13.19).

## Length and prose statistics

`python -X utf8 -I tools/prose_stats.py sandboxes/s261/src/ch26_01.tex`: **3,031 words** against the target
of 3,200 (range 2,560-3,840), 152 sentences, median 20 words, 7 short sentences (2.3 per 1,000), no short
paragraph openers, 1 colon (0.3 per 1,000), no short pairs. "Hence" once in the section (and once in a
solution), no "notice", "very" or "really", no sentence over 40 words, no sentence that opens with a
cross-reference. The section is 169 words (5%) under the target: every item of the outline row is covered,
and the remaining room would have gone to padding (a longer argon paragraph or a fifth box), so I stopped.

**Share of words before the main result:** the canonical partition function, Eq. 26.1, first appears after
720 of 3,031 words (24%), at the top of the second subsection, within the first printed page.

**Paragraph first sentences, in order** (math shown as X):

1. The kinetic energy of one argon atom in a gas at room temperature is anything but fixed.
2. We imagine the sample, at fixed volume and temperature, as one of many copies in a large bath.
3. A state of a whole sample is a list of the states of all its molecules, together with the energy they share through their interactions.
4. To find how likely each of these states is, we use an imagined collection.
5. The copies are a device for counting, not a claim about the laboratory.
6. The ratio of the populations of two molecular states came, in Section 25.1, from the count of microstates of the surroundings.
7. Because the argument fixes only ratios, the fraction of copies in state i is its Boltzmann factor divided by the sum of all of them.
8. The energy of the sample is the average over the copies, each state weighted by the fraction of copies in it.
9. (Math note) A partial derivative is the slope with respect to one variable while all the others are held fixed.
10. As the temperature falls toward zero, beta grows without limit, and the Boltzmann factor of the lowest state of the sample outweighs all the others.
11. The copies do not all have the energy U; their energies scatter about it, and the size of the scatter decides whether a sample has a definite energy at all.
12. (Math note) The chain rule differentiates a function of a function.
13. The scatter of the energy is thus tied to a measured property, the heat capacity.
14. For this gas the whole distribution of the energy over the copies is known, not only its width.
15. This is why thermodynamics may speak of the energy of a sample at fixed temperature.
16. (Example 26.1) A mole of argon is held at 298.15 K in a rigid container. ... Your turn: a copper cluster of 1000 atoms.
17. The smallest case shows how Q is built from q.
18. When the molecules do not interact, the energy of a state of the sample is the sum of the energies of its molecules.
19. Identical molecules that move freely through a gas are another matter.
20. (Derivation 26.1) We assume that the molecules do not interact ...; For N molecules in N different molecular states, the N! ways ... all describe one state of the sample.
21. The factor 1/N! belongs to the sample, not to any one kind of motion.
22. The energy of Eq. 26.2 is a derivative of ln Q rather than of Q, and for identical molecules ln Q takes a simple form.
23. (Math note) The logarithm of a power is the exponent times the logarithm.
24. The result, ln Q = N ln(q/N) + N, grows in proportion to N when q grows in proportion to V.
25. (Misconception) It is tempting to think that the N! in Q is a bookkeeping trick that changes nothing that can be measured.
26. Real molecules attract and repel one another, and the energy of a state of the sample then includes the potential energy of every pair.
27. At low density only pairs of molecules matter, and the integral can be expanded in powers of the density.
28. A common model for that shape is the Lennard-Jones potential, ... with a well depth and a size as its two parameters.

## Builds and checks (final, 2026-11-15)

- `build_figures.ps1`: compute script runs clean (all asserts pass). Both figures rendered and inspected.
- `build_print.ps1`: veraPDF **PASS** (PDF/UA-2); no undefined or multiply defined references. Section on
  printed pages 4-7; `tools/column_gaps.py --pages 4-8`: 0 columns with a gap over 10%.
- `build_html.ps1`: LaTeXML "Conversion complete: 2 warnings" (both "no image processing module for image
  sizing", the sandbox's usual); no math-parse warnings in this section's files.
- Headless axe audit (`audit_s261.js`, packet FILTER): 24 pages, 96 runs, **0 violations, no page wider than
  320 px**. Two rounds of fixes for the 320 px reflow: the variance display in Example 26.1 set on four lines;
  inline chains in six solutions split at relation signs; the integral of C1 written with
  u = (4/T*)(x^-12 - x^-6); Eq. 26.6 written as -2 pi N_A times the integral of (e^(-beta E_p) - 1) r^2 dr on two
  lines (beta is defined in the section; E_p(r) is defined in the sentence before). `axe.min.js` removed
  afterward.
- MathML alt texts checked in `html/Ch26.S1.html`: ⟨E²⟩ − ⟨E⟩², Q = q^N/N!, the partial derivative with
  subscript V, N^(-1/2) and the ensemble ratio all parse as single expressions.
- `python -I tools/si_comma_check.py sandboxes/s261`: no siunitx hit in this section's files (the one plain-math
  hit is in Chapter 1's copy).

## Things I was unsure about

- Figure 26.1 uses a legend rather than direct labels (rule: "prefer labels next to the lines"): direct
  labels for the three nested narrow peaks were ambiguous in every placement tried.
- The last sentence of the section ("A potential with only two parameters is hence best regarded as a
  compromise, one that serves each property best when it is fitted to that property") is an
  interpretation resting on one comparison (C1); it is worded as a verdict, not a law.
- Practice P3 (electrons in copper) says only that the Pauli principle forbids the crowding and that metals
  need a different count; Fermi-Dirac counting is not named.
