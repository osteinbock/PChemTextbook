# Editor log: Section 19.4 Unequal sharing: bonds between different atoms

Editor agent, 2026-11-15 (prompt `work/prompts/editor_common_v4.md`, sandbox `sandboxes/s194`).
Files edited: `src/ch19_04.tex`, `src/ch19_04_practice.tex`, `src/ch19_04_solutions.tex`,
`compute/ch19/ch19_04.py` (new figure `figures/ch19_04_levels.{pdf,svg,csv}`). No registry change.

## Root fixes named by the orchestrator

- **Pauling's roots give sizes only** (science S2, numbers N3): the text now says the square roots
  cannot tell whether chlorine lies above or below hydrogen and takes the order from Mulliken's
  values; P19.3(b) asks whether the Pauling differences are consistent with Mulliken's order, and
  its solution says why a sign is needed. The "Mulliken follows Δ" hint is cut (S3).
- **Low end of the range anchored on HI** (S4): lead and Figure 19.2 caption (and alt text) now run
  from HI to LiF, with CO named as the exception.
- **χ_M(Cl) = 8.290** (S9): computed before rounding, table note "Each χ_M is calculated before
  rounding"; Δχ(HCl) 1.115 → 1.114, Δχ(NaCl) 5.447 → 5.446; the β test is unchanged (|β| 3.55 eV,
  δ 0.155, μ 0.949 D, 13% low).
- **Steps shown** (pedagogy): the quadratic for Eq. 19.1 with the square-of-a-difference step; the
  derivation of Eq. 19.3 in display lines with the difference-of-squares rule named; the large-Δα
  expansion with a two-sentence Math note on (1 + x)^n ≈ 1 + nx; solving for |β| in three lines; the
  unit step for e²/(4πε₀) in eV nm.
- **Central picture drawn**: new Figure 19.1 (`fig-ch19-pol-levels`), a level diagram of HF computed
  by the script (α = −χ_M, |β| fitted to HF; levels −12.70, −10.41, −7.18, −4.89 eV; 71% on F), with
  caption, alt text, long description (102 words) and CSV. **It is a schematic and needs a human
  editor's review.** The pendulum analogy is cut.
- **Practice**: P19.1 asks for the larger partial charge δ predicted by Eq. 19.3 (no measured LiH or
  NaH dipole is in the registry, so no measured direction is stated); new P19.5
  (`prc-ch19-pol-model`) applies Eqs. 19.1 and 19.3 to NaCl with numbers and tests the large-Δα
  approximation (Δα/|β| = 1.5); 19.1's ionic structures are cited in the Pauling paragraph.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | polarization adds attraction; only closed-shell repulsion explains the overestimate | P19.7 solution: repulsion named; distortion said to work the other way |
| science S2 | accept | the roots fix no sign | text after Eq. 19.5; P19.3(b) and its solution |
| science S3 | accept | contradicts the near-linear Mulliken–Pauling relation | sentence cut from the P19.3 solution |
| science S4 | accept | the misconception box refutes CO as near-equal sharing | lead and Figure 19.2 caption and alt text anchored on HI; CO as the exception |
| science S5 | accept | Δα/\|β\| is 1.5–2.1, not ≫ 1 | "well toward the limit … mostly on the halogen … comparatively little energy"; P19.5 shows the number |
| science S6 | accept | CO–N2 is an isoelectronic comparison | Pauling sentence dropped; "isoelectronic N2" |
| science S7 | accept | true only for point charges and a slow approach | "In this point-charge picture … approaches … slowly" |
| science S8 | accept | history entry backs the method, not the root | "In its usual form the scale sets …"; "part of Pauling's definition" removed |
| science S9 | accept | 8.290 is the correctly rounded stored value | script, table note; two last digits downstream |
| numbers N1 | accept | e typed three times | `s194-e-man` from `constants.e`; used in both eR products |
| numbers N2 | accept | printed inputs give printed results | D0(CO) 11.108 eV from 1071.8/96.485 |
| numbers N3 | accept | same as science S2 | see S2 |
| numbers N4 | reject | orchestrator: keep three decimals where the Mulliken values need them, say nothing | none |
| numbers N5 | accept | 41% against 41.5% | lead prints three figures (5.80, 41.5, 83.7%; 79.1–83.7%) |
| numbers N6 | accept | shared rounding | whole percents through `fx(…, 0)`; min/max taken on numbers |
| numbers N7 | accept | = build B1 | see B1 |
| style S1 | accept | no "Accordingly"/"hence", "thus" ×3 | "Accordingly" (alkali halides), "hence" (ion pair, coefficient step); one "thus" left in the lead |
| style S2 | accept | 19.2 opens "Some students" | "A rule of thumb from general chemistry holds that …" |
| style S3 | accept | nine sentences | split at "We label the atoms" and at "Under the square root" |
| style S4 | accept | awkward analogy | analogy cut (pedagogy P6), replaced by the level figure |
| style S5 | accept | two ideas | new paragraph "Two limits of Eq. 19.3 frame every real bond, …" |
| style S6 | accept | two ideas | new paragraph "The measured dipole of NaCl falls short of eR, …" |
| style S7 | accept | wrong reference, "thus" | "… about four fifths of the dipole that two point charges ±e at its bond length would give" |
| style S8 | accept | not idiomatic | "With the overlap neglected" |
| style S9 | accept | inverted clause | "… are the subject of Section 18.3" |
| style S10 | accept | general term after the specific | electronegativity defined before Mulliken's scale, mid-sentence |
| style S11 | accept | unclear, anthropomorphic | "each atom holds a shared electron partly as it would hold the extra electron of its anion" |
| style S12 | accept | "either" has no antecedent | reworded with the isoelectronic comparison (S6) |
| style S13 | accept | "easy to compute" | "a dipole equal to the charge times that length" |
| style S14 | accept | awkward | "with a conversion factor (Section 0.1)" |
| style S15 | accept | interrupting qualifier | "Measured ionization energies and electron affinities of eight atoms, …" |
| style S16 | accept | "Their", "one HF", 0 K three times | "The mean of the two like bonds", "one molecule of HF", last "at 0 K" cut |
| style S17 | accept | gloss not needed | Your turn starts "Hydrogen chloride has the dipole moment …" |
| style S18 | accept | dipoles used before defined; practice result as evidence | sentence removed (with pedagogy P9) |
| style S19 | accept | R against R_e | after Eq. 19.6 "R is the bond length, the R_e of Section 19.1"; crossing "at the separation R" |
| style S20 | accept | Q not proposed | C19.1(a) and its solution rewritten without Q (pedagogy P13) |
| style S21 | reject | the flag asks for no edit; median is 22 after the added steps | none |
| pedagogy P1 | accept | step skipped | quadratic and square-of-a-difference step shown |
| pedagogy P2 | accept | derivation compressed | display lines, difference of two squares named |
| pedagogy P3 | accept | expansion unsupported | Math note (1 + x)^n ≈ 1 + nx; both substitutions shown, \tfrac throughout |
| pedagogy P4 | accept | algebra compressed | δ², 4β², |β| as three display lines |
| pedagogy P5 | accept | central picture missing | Figure 19.1, level diagram of HF from the script (needs human review) |
| pedagogy P6 | accept | analogy relies on untaught normal modes | cut |
| pedagogy P7 | accept | "more polar" ambiguous; no LiH or NaH data in the registry | P19.1 asks for the larger δ predicted by Eq. 19.3; solution says it is a prediction |
| pedagogy P8 | accept | Eqs. 19.1 and 19.3 practiced only in challenges | new P19.5 (NaCl in the model, large-Δα approximation, measured δ) |
| pedagogy P9 | accept in part | the text used P19.3's result before the reader has it | ratio sentence removed; P19.3(a) kept: it works at 0 K for Pauling's root, not 3.2's 298 K enthalpy bookkeeping |
| pedagogy P10 | accept | build on 19.1 | ionic structures of Section 19.1 cited for the excess |
| pedagogy P11 | accept | = style S10 | see S10 |
| pedagogy P12 | accept | unit step not shown | align lines e × e/(4πε₀) = e × 1.440 × 10⁻⁹ V m = … eV nm |
| pedagogy P13 | accept | C19.1(a) repeated the text | (a) antibonding orbital, (b) its large-Δα limit, (c) HF check |
| pedagogy P14 | accept | ∓ sign trap | E₊ and E₋ written out with explicit signs |
| pedagogy P15 | accept | = style S12 | see S12 |
| pedagogy P16 | accept | announcements | "that the next subsection turns into a number" and "as the next subsection shows" cut |
| pedagogy P17 | accept | capitalized index entry | \term{electronegativity} now mid-sentence |
| build B1 | accept | title alone at the column foot | box text starts on the \label line; in the new layout title and body sit together (printed page 12) |
| build B2 | accept | slash fractions misparsed in MathML | \tfrac for 2β²/Δα, β²/Δα, β²/Δα² and x = 4β²/Δα² (text, P19.5, C19.1) |
| build B3 | accept | split at a minus sign | NaCl difference split only at "=" |
| build B4 | accept | 175 words | long description 129 words, three anchor values, data table named |
| build B5 | defer | chapter opener band, not this section's file | orchestrator's |
| build B6 | accept | wide gaps | P19.3 mean in words; C19.3(a) reworded so the line can break (badness 10000 gone) |

Counts: science 9 accepted; numbers 6 accepted, 1 rejected; style 20 accepted, 1 rejected;
pedagogy 17 accepted (P9 in part); build 5 accepted, 1 deferred.

## For the editor-in-chief or the part editor

- **Figure 19.1 is a schematic** (a computed level diagram) and needs a human editor's review.
- **Notation proposals** (spec/notation.md §9): *W* = ½(Δα² + 4β²)^½, a shorthand inside the
  derivation of Eq. 19.3 and in the C19.1 solution (*W* is the number of microstates in Part V, a
  different part); *x* = 4β²/Δα² as the small expansion variable (local, as in Chapter 0); and the
  writer's list (μ, μ_ion, δ, Δα, χ, χ_M, I, E_ea, Δ for Pauling's excess). *Q* is no longer used.
- Numbers N4 (ionization energies at 0.001 eV here, 0.01 eV in 18.3) is left to the chapter reader.

## Checks after editing

- Compute script: exit 0; `si_comma_check`: 0 hits.
- Print: `build_print.ps1` → PASS (PDF/UA-2, veraPDF). Overfull boxes only in the Chapter 19 and 20
  opener stubs (B5). `column_gaps.py` pages 15–20: 0 columns with a gap over 10%.
- HTML: `build_html.ps1` → "Conversion complete: No obvious problems"; no ltx_ERROR on Ch19.S4.html;
  the new slash fractions reach MathML as \tfrac (mfrac).
- axe (`audit_all.js`, FILTER `/^(Ch19\.S4|Ch19|Ch19\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages,
  76 runs, 0 violations; at 320 px only Chx1.html overflows (known front-matter page). `axe.min.js`
  removed afterward.
- prose_stats: words 3227 (target 3,200), median 22, short openers 1 (the table note), colons 0.3
  per 1k, short pairs 0.
- Not committed (the orchestrator commits the work folder after the editor step).
