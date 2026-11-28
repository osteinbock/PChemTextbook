# Editor log, Section 20.4 Beyond the mean field: correlation, density functionals and predictions

Editor agent, 2026-11-15. Sandbox `sandboxes/s204`; brief `work/prompts/editor_common_v4.md` plus the
orchestrator's root points. Files edited: `src/ch20_04.tex`, `src/ch20_04_practice.tex`,
`src/ch20_04_solutions.tex`, `compute/ch20/ch20_04.py`, `compute/ch20/ch20_04_psi4.json` (one field added,
see N7). Book-level files copied into SB as the brief asks: `postprocess_html.py`, `opchem.css` (B1, B3, B4) and
`build_figures.ps1` (B5), the last merged with SB's short-book filter (`$short`), which the book's copy lacks;
without it the script would run every chapter's compute scripts.

## Root points of the brief, and where they landed

- **Example 20.1 days** (numbers N1, science S1, style S2, pedagogy P11): the days are computed from the unrounded
  hours (16,073 s × 2^4.6 = 108 h), printed "= 110 h, or about 4.5 days".
- **Imaginary-frequency check and where to look in the output** (style S3, S7, science S4, pedagogy P8): the four
  checks are now a numbered list. Check 1 names the heading "Final optimized geometry and variables", printed only
  after convergence, with the bond length in ångströms (0.961301, 96.13 pm, from the JSON). Check 2 names
  "Harmonic Vibrational Analysis" and the "Freq [cm^-1]" line, in rising order so the first (1638.8585) is the bend,
  and says the pre-proj and (TR) lines belong to the whole molecule and do not count even with an i.
- **Installation** (style S4, S5, science S6, pedagogy P6, P7): file names per system from the Miniforge README's
  table; cd Downloads; license, location, and "yes" to initializing conda. The license prompt and the default "no"
  were checked in the installer's own source, not the README (which names neither): Miniforge3/construct.yaml has a
  license file and `initialize_by_default: False`, and constructor's header.sh prints "Do you accept the license
  terms? [yes|no]" and the initialization question with that default. Windows: "keep the option to create Start
  menu shortcuts" (README). The conda options are explained (-n, psi4, python=3.12 "as Psi4's installation page
  does", -c channel). Notepad "All files" and TextEdit "Make Plain Text" added (P7, S5); cd with an example.
- **Comparisons** (science S2, S3, numbers N3, style S14, S19, S20): the ladder paragraph no longer claims MP2 is
  worse; the atomization-enthalpy paragraph says that MP2 (908.8) and B3LYP (907.5) come closer than CCSD(T)
  (894.3) to the measured 927.0 kJ/mol in cc-pVTZ, and that MP2's agreement is partly luck (overbinding, 14.5 kJ/mol
  above CCSD(T), against the basis error). Table 20.2 caption: "With a large basis"; Table 20.3 caption limited to
  B3LYP and CCSD(T), with Hartree-Fock several percent high. Figure 20.1 (science S5): the text now says the lines
  are bent, with the largest Hartree-Fock jump (11-fold, 26 s to 277 s) between 82 and 116 functions, and gives the
  two likely reasons (overhead, bases of different families); the long description says the same. Two-point slope
  shown (P3): b = ln(t2/t1)/ln(N2/N1), cited to 10.1's ratio of logarithms, with 2.129/0.461 = 4.6 for CCSD(T).
- **Atomization enthalpy step by step** (pedagogy P1, P2, numbers N9, science S13): zero-point energy as
  ½hc(ν̃1+ν̃2+ν̃3) (15.3, 13.1), computed in the script from Table 20.3's database B3LYP/cc-pVTZ harmonics
  (9341 cm⁻¹ × hcN_A/2 = 55.9 kJ/mol; Psi4's own 55.874 is asserted to agree within 0.1); 4RT for the molecule
  (3/2 RT translation from 1.2, pV = RT from 2.3's H = U + pV, 3/2 RT rotation by analogy with 2.3's linear
  molecule) and 5/2 RT per atom; why the molecule's correction is subtracted and the atoms' added; Δ_at H° with the
  standard sign as in 3.2; D_e named as 19.1's well depth. The script asserts that Psi4's full thermal correction
  differs from ZPE + 4RT by less than 0.05 kJ/mol ("its vibrations take up almost nothing more").
- **780 against 296 kJ/mol** (pedagogy P4, science S7): water's cc-pVTZ correlation energy (722 kJ/mol) and the O
  atom's (426 kJ/mol), both from the Psi4 JSON; only the difference (296) reaches the bond (asserted in the script).
- **Misconception** (pedagogy P5, science S12): "a perfect calculation of the harmonic frequencies".
- **Psi4 input** (pedagogy P9, style S6): 20.4 no longer introduces Psi4 ("Psi4, the free program of Section
  20.3"); the molecule block and the set line are cited to 20.3; only memory (from the listing, `\val`),
  optimize, the frequency line, -n, the ångström unit and the rough start are explained here. Code lines with
  apostrophes are not quoted in running text (the print \texttt would set a curly quote).
- **Numbers**: N2 (scaled run harmonics from the printed 3801, 1639, 3902: 3674, 1584, 3772), N4 (P20.5 in E_h on
  both sides, then mE_h), N5 ("1 E_h per molecule corresponding to 2625.5 kJ/mol"; P20.6 atom sum with signs and
  units), N6 (long description ungrouped below 10,000), N7 (fastest of three runs, others up to about 2 min),
  N8 (convergence tolerance named), N9, N11 (signed deviations in math mode in the solutions). Style: "robust"
  gone, "triples" defined as triple excitations, one name "atomization energy" (\term, D_e) beside "atomization
  enthalpy", n removed, "canceling", forward pointers cut to one ("the most complete method of the next
  subsection"; the B3LYP cost now quotes the timings, the zero-point energy uses Table 20.3), "we" from 2 to 7 and
  "hence" from 0 to 2.
- **Build**: B2 (Example 20.1 now ends in one column; "[Answer:~about~47]" also unbreakable), B6 (the conda
  command on its own line in \footnotesize, no longer broken), B9 (CCSD column dropped from the CSV; the caption
  says CCSD is not drawn).

## One row per flag

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | "more than 4.6 days" false | days from unrounded hours, "about 4.5 days" |
| science S2 | accept | "better" only against CCSD(T) | MP2 point moved to the comparison with experiment, partly luck |
| science S3 | accept | caption contradicted by HF/STO-3G row | "With a large basis" |
| science S4 | accept | TR and pre-proj lines carry an i | check 2 names the Freq line; convergence heading named |
| science S5 | accept | lines are kinked | text and long description describe the bend and the jump |
| science S6 | accept | init default no (checked in construct.yaml) | license, location, yes to initialize |
| science S7 | accept | 84% read as the bond share | 722 vs 426 kJ/mol paragraph |
| science S8 | reject | caption already says each method at its own optimized structure; 0.3% changes no conclusion | none |
| science S9 | accept | measured structure is not each minimum | "close to each method's own minimum" |
| science S10 | accept | frozen core vs all-electron | one clause in the trap paragraph |
| science S11 | accept | bond length is not an energy difference | "energy differences and the shape of the energy surface" |
| science S12 | accept | statement true as worded | "of the harmonic frequencies" |
| science S13 | accept | pV term unnamed | "plus pV = RT"; R/R_e line proposed below (deferred) |
| science S14 | accept | measured values are not approximations | "Every computed number" |
| numbers N1 | accept | double rounding | as science S1 |
| numbers N2 | accept | scaled from unrounded harmonics | from the printed ones (3772) |
| numbers N3 | accept | as science S3 | as science S3 |
| numbers N4 | accept | units differ across "=" | E_h on both sides, then mE_h |
| numbers N5 | accept | energy = molar energy | "per molecule corresponding to"; atom sum signed with units |
| numbers N6 | accept | 1,335 vs 1335 | helper ts() in the long description |
| numbers N7 | accept | fastest of three | "fastest of three runs ... up to about 2 min"; the two earlier times (95, 129 s, writer note) stored in the JSON with their source |
| numbers N8 | accept | tolerance explains the 0.06° | named in check 4 |
| numbers N9 | accept | 3.2 writes Δ_at H° | ° added (text and P20.6) |
| numbers N10 | accept | "robust" | "does not depend on it" |
| numbers N11 | accept | \SI drops the plus | math mode in the solutions |
| style S1 | accept | British spelling | "canceling" |
| style S2 | accept | as numbers N1 | as numbers N1 |
| style S3 | accept | as science S4 | as science S4 |
| style S4 | accept | not followable | as science S6 |
| style S5 | accept | file names, options, Notepad | file names, option glosses, Notepad/TextEdit, cd example |
| style S6 | accept | unexplained listing lines | memory, optimize, frequency, Å explained; molecule block and set cited to 20.3 (brief) |
| style S7 | accept | where to look in water.out | check 1 and 2 |
| style S8 | accept | "Fourth" split | four checks as a numbered list |
| style S9 | accept | "robust" | as numbers N10 |
| style S10 | accept | we 2 per 3,600 words | "We rank", "we compare", "we also obtain ... we need", "When we set", "we read it"; "hence" twice |
| style S11 | accept | two short sentences, "economy" | one sentence, "frozen-core approximation" |
| style S12 | accept | CCSD letters, "triples" | singles and doubles, triple excitations |
| style S13 | accept | four names | "atomization energy" D_e (\term) throughout |
| style S14 | accept | evidence does not carry the claim | as science S2 |
| style S15 | accept | height vs pass, "suffer" | "the energies of the passes ... can be off" |
| style S16 | accept | n is the principal quantum number | n dropped |
| style S17 | accept | three in-section pointers | two cut, one kept |
| style S18 | accept | disguised question in Method | closing sentence of the Answer |
| style S19 | accept | caption vs row | as science S3 |
| style S20 | accept | HF row; "exp." labels | caption limited; "Measured fundamental", "Experimental harmonic" |
| style S21 | accept | two-row header | one header row, the two bases side by side |
| style S22 | accept | as numbers N6 | as numbers N6 |
| style S23 | accept | "single-point" unexplained | "each one energy at one fixed structure" |
| style S24 | accept | t, b undefined | "where t is ... and the exponent b is a constant" |
| style S25 | accept | two-sentence paragraphs | both joined to the paragraph before |
| style S26 | accept | five numbers in one claim | slopes as a range plus CCSD; the five values stay in the figure and text |
| style S27 | accept | as science S11 | as science S11 |
| style S28 | accept | "47]" alone | as build B2 |
| style S29 | accept | ambiguous | "the student checks them in the program's own output" |
| style S30 | accept | setup steps install Psi4 only; "This run" | P20.7 reordered; "Book's run" |
| pedagogy P1 | accept | thermal terms unexplained | full chain, see above |
| pedagogy P2 | accept | ZPE origin not shown | ½hc Σν̃ with Table 20.3's wavenumbers |
| pedagogy P3 | accept | slope never computed | two-point formula with CCSD(T) numbers |
| pedagogy P4 | accept | as science S7 | as science S7 |
| pedagogy P5 | accept | as science S12 | as science S12 |
| pedagogy P6 | accept | installer stalls | as science S6, style S5 |
| pedagogy P7 | accept | water.in.txt, cd | Notepad and cd example |
| pedagogy P8 | accept | where the numbers are | as style S7 |
| pedagogy P9 | accept | two Psi4 syntaxes, Psi4 introduced twice | book decision: input-file form; 20.4 cites 20.3 |
| pedagogy P10 | accept | same move as 20.3's close | lead ties water's gap to helium's ("the counterpart of the gap") |
| pedagogy P11 | accept | as numbers N1 | as numbers N1 |
| pedagogy P12 | accept | "robust" | as numbers N10 |
| pedagogy P13 | accept | CCSD not drawn, unsaid | caption clause |
| pedagogy P14 | reject | the box's last sentence states the consequence in the "not X but rather Y" form; cutting it leaves the box without its point | none |
| pedagogy P15 | accept | gradient not taught | "how steeply it changes from point to point" |
| pedagogy P16 | accept | ZPE-to-enthalpy step not practiced | P20.6(b) gives E_0 and asks for 4RT and 5/2 RT |
| pedagogy P17 | accept | as build B2 | as build B2 |
| build B1 | accept | curly quotes in HTML code | book-level postprocess_html.py copied (no source workaround) |
| build B2 | accept | single line after break | text changes moved the box; it now ends in one column; answer unbreakable |
| build B3 | accept | serif \texttt in HTML | book-level opchem.css copied |
| build B4 | accept | 13 px system monospace | book-level opchem.css copied |
| build B5 | accept | failing compute script did not stop the build | book-level build_figures.ps1 copied, short-book filter kept |
| build B6 | accept | command broke between -c and conda-forge | own line, \footnotesize, fits the column |
| build B7 | defer | book-level (brief: leave) | none |
| build B8 | defer | book-level (brief: leave) | none |
| build B9 | accept | CSV column not plotted | CCSD column dropped |

Counts: science 13 accepted, 1 rejected; numbers 11 accepted; style 30 accepted; pedagogy 16 accepted,
1 rejected; build 7 accepted, 2 deferred (book level).

## Deferred questions for the editor-in-chief

1. Notation (spec/notation.md §8): R is the gas constant in RT and R_e the bond length in the same section (19.1's
   R for the internuclear distance); propose a line "R gas constant; R, R_e internuclear distance: R_e always with
   its subscript where RT appears" (science S13). Also D_e for the atomization energy of a polyatomic molecule
   (19.1 defines it for a diatomic), and the writer's proposals E_corr, ρ(r), E_xc[ρ], N, b, t (writer note).
2. B7 (decimal alignment of "value (deviation)" cells in Table 20.2) and B8 (grouped numbers as one MathML mn):
   book level.
3. Coordination with 20.3: 20.4 now cites 20.3 for the molecule block and the set line. If 20.3's converted input
   has no `0 1` line, that line of the 20.4 listing is explained nowhere; the 20.3 editor or the chapter editor
   should check.
4. `compute/ch20/ch20_04_psi4.json` now carries `earlier_runs_wall_time_s` (95 and 129 s, from the writer note;
   outputs not kept). The helper ch20_04_psi4.py does not write that field, so a rerun would drop it and the
   section script would stop (it reads the field).

## Builds and checks (final source)

- Compute script: runs clean (all asserts, including the listing guard); si_comma_check 0 hits.
- build_figures.ps1 (book version plus short-book filter): exit 0. Figure 20.1 unchanged except the CSV.
- Print: `PASS ...\sandboxes\s204\book_print.pdf ua2` (veraPDF). Section on printed pages 10-15; column_gaps.py
  on PDF pages 16-23: 0 columns over 10%. Example 20.1 now ends in one column (B2); the conda command fits on
  one line (B6); no overfull box in the section's files.
- HTML: rebuilt; listing and \texttt show straight quotes (optimize('b3lyp')). axe 4.14, FILTER of the brief:
  19 pages, 76 runs, 0 violations. At 320 px, Ch20.S4 and the solutions (Chx4.Sx1) fit after two displays were
  split (the Δ_at H° align and the D_e line of the P20.6 solution). Overflow remains on Chx1.html (known) and
  Chx3.Sx2.html, a front-matter page whose `spec/figures_and_accessibility.md` path in typewriter is now wider in
  the book-level monospace font (opchem.css copied as the brief asks); not this section's content, for the
  orchestrator.
- prose_stats: 4,362 words (target 4,000, range 3,200-4,800), 196 sentences, median 22, short 3.0 per 1k, short
  openers 1 (inside Example 20.1, as before), colons 0.9 per 1k, short pairs 0; "we" 7, "hence" 2.
