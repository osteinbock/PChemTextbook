# Writer note: Section 19.4 Unequal sharing: bonds between different atoms

Writer agent, 2026-11-14 (sandbox `sandboxes/s194`, prompt `work/prompts/writer_common_v4.md`).

## Storyline (written before drafting)

- **Question.** How is a bond shared when the two atoms differ, and how can we measure the sharing?
- **Answer.** The atomic orbital that lies lower in energy takes the larger share of the bonding
  orbital; electronegativity ranks the atoms by how low that orbital lies, and the measured dipole
  moment shows the result, which runs from nearly equal sharing (HI; CO with its sign reversed) to
  nearly complete transfer (the alkali halides).
- **Entry: the result itself.** The lead opens with the scale: measured dipole moments as a percentage
  of the dipole of two full charges at the same separation, from 2 percent (CO) and 6 percent (HI) to
  84 percent (LiF). The other Chapter 19 entries (19.1 history, 19.2 a striking number, 19.3 a
  puzzle) differ.
- **Steps (one subsection each).**
  1. *Two orbitals at different heights*: 19.2's 2 x 2 problem with unequal Coulomb integrals; the
     bonding orbital leans toward the lower atom (coefficient formula, normalization, Math note);
     limits; the model choice for the Coulomb integrals.
  2. *A number for an atom's pull*: Mulliken's electronegativity from I and E_ea (Table 1); Pauling's
     from the bond-energy excess (HF at 0 K); the two scales rank alike.
  3. *How far the charge moves*: the dipole moment, the debye, the ionic limit and percent ionic
     character (Figure 1); Worked example, HF's partial charge and its orbital coefficients.
  4. *The two-orbital picture put to the test*: beta fitted on HF predicts HCl within about
     15 percent; ionization energies alone give the wrong sign; CO fails the electronegativity rule
     (Common misconception).
  5. *From shared to transferred*: the alkali halides near the ionic limit; the ion-pair energy
     balance for NaCl, the crossing distance, and why the dipole stays short of eR.

(The packet's steps 3 and 4 were rearranged: the test of the orbital model on HCl and the CO
misconception share one subsection, because both test the same rule, and the dipole subsection keeps
the Worked example.)

## Files

- `sandboxes/s194/src/ch19_04.tex` (section), `src/ch19_04_practice.tex` (6 Practice items,
  3 Challenges), `src/ch19_04_solutions.tex` (9 full solutions).
- `sandboxes/s194/compute/ch19/ch19_04.py` (every number; writes `compute/out/ch19_04.tex`, keys
  `s194-...`) and `figures/ch19_04_ionic.{pdf,svg,csv}`.
- Labels: `sec-ch19-polar`; Eqs. `eq-ch19-pol-levels`, `-norm`, `-coef`, `-mulliken`, `-pauling`,
  `-dipole` (19.1–19.6 in the sandbox, where 19.1–19.3 are placeholders); `tab-ch19-pol-chi`;
  `fig-ch19-pol-ionic`; `ex-ch19-pol-hf`; `prc-ch19-pol-hydride`, `-hbr`, `-pauling`, `-norm`,
  `-kcl`, `-lif`; `chl-ch19-pol-coef`, `-beta`, `-cross`.
- Boxes: Math note (normalization and weighted averages), Worked example (HF), Common misconception
  (CO). One figure, one table.

## Length

About 2,980 words of running text and boxes by `tools/prose_stats.py` (its count includes about 55
tokens of the table body) plus about 110 words of captions and table note: roughly 3,040 words
against the target of 3,200 (range 2,560–3,840), 5 percent below. The outline's scope is covered
(unequal Coulomb integrals and coefficients, normalization with S, Mulliken and Pauling scales,
dipoles and the debye, HF and CO compared with measurement, the ionic limit), and more words would
have been padding. Median sentence 21 words (target about 18); no short paragraph openers; 1 colon
(0.3 per 1,000 words); no sentence opens with a cross-reference; "hence" once (in a solution);
no "notice", "very" or "really"; no paragraph over six sentences that I could find.

## First sentences of the paragraphs, in order

1. Two charges +e and −e held at the bond length of a molecule would give it a dipole that is easy
   to compute.
2. A bond's place on this range is set by the two atomic orbitals that combine into its bonding
   orbital.
3. The two 1s orbitals that combine in H2+ (Section 19.2) have the same energy, and the electron is
   shared equally between the nuclei.
4. The coefficients show where the electrons of the bonding orbital are found.
5. (Math note) Squaring ψ = c_A φ_A + c_B φ_B gives …
6. Inserting E+ into the first secular equation gives the ratio c_B/c_A.
7. Not every valence orbital of a heteronuclear molecule takes part in its bond, and HF shows which
   ones stay behind.
8. Before Eq. 19.3 can describe a real molecule, its Coulomb integrals need values.
9. An atom pulls on a shared pair in two ways at once, holding its own electron and attracting its
   partner's.
10. The Mulliken values in Table 19.1 rank the atoms from fluorine, at 10.412 eV, down to sodium, at
    2.844 eV.
11. Two years before Mulliken, Pauling had built a scale from bond energies.
12. The excess is usually read as the extra stability that a partial ionic character gives a bond,
    and the dipoles of the next subsection agree with this reading at least in order.
13. Electronegativity predicts which way the bonding electrons lean, and the dipole moment measures
    how far they go.
14. Molecular dipoles are a few times 10^−30 C m, and they are quoted in the unit debye.
15. The eight diatomic molecules of Figure 19.1 spread over almost the whole range between the two
    limits.
16. (Example 19.1) Hydrogen fluoride has the dipole moment 1.827 D and the bond length 91.7 pm. …
    The value δ = 0.415 is not the charge of fluorine in any absolute sense.
17. The model of the first subsection can now be tested against measured dipoles, provided its
    assumptions stay in plain view.
18. The electron affinity is what makes this test succeed, as a second choice of the Coulomb
    integrals shows.
19. (Common misconception) Some students take for granted that the more electronegative atom always
    carries the negative end of a bond dipole.
20. Unequal sharing does not weaken the triple bond of carbon monoxide either.
21. At the far end of Figure 19.1, the alkali halides reach 79.1–83.7% of the ionic limit.
22. Taking an electron from a sodium atom and giving it to a chlorine atom far away costs
    I(Na) − E_ea(Cl) = 1.526 eV.
23. The same two energies show where the ions take over.

**Share of words before the main result.** The main result (the bonding orbital leans toward the
lower atom, and the dipole places each bond between sharing and transfer, with numbers) is stated in
the first paragraph of the lead, so none of the words come before it; its derivation (Eq. 19.3) is
complete at about 25 percent of the section.

## Registry and the numbers check (`work/ch19/flags_registry.json`)

- **No registry values added.** Every value is read from the sandbox registry; D_0 values are
  computed from the CCCBDB 0 K formation enthalpies.
- **N5 (mixed μ_0 and μ_e):** handled in the caption of Figure 19.1 ("μ_0 or μ_e … as the database
  lists them"); values used as stored. The differences do not change any printed percentage.
- **N7 (open Pauling table, Tantardini and Oganov 2021, Suppl. Table 3, CC BY 4.0):** not used. The
  section follows the packet's recommendation and teaches Pauling's route from stored D_0 values
  (HF in the text, HCl in P19.3). The misconception says only that oxygen lies above carbon "on the
  Pauling scale of general chemistry as well", with no number. If the chapter editor wants printed
  Pauling values for C and O beside the Mulliken difference, the rows can be added from that table
  (secondary; its header misprints the unit as eV^−1/2). I did not download the SI file.
- **N1, N2, N3, N4, N6, N8, N9, N10** concern other sections' values; none is read by this script
  (stated in the script's docstring).
- **CO sign:** read from the `sign` field (an assert in the script checks it); stated flat, with no
  history attached.
- **Nitrogen** is left out of Table 19.1, with a one-clause reason in the table note.

## Rounding decisions (printed inputs give printed results)

- **χ_M from the printed I and E_ea.** I print I and E_ea to 0.001 eV and compute χ_M from those
  rounded values (half-up). For Cl this gives 8.291 eV, one unit above the registry agent's 8.290
  (from the unrounded I(Cl) = 12.967633 eV): (12.968 + 3.613)/2 = 8.2905. All later Mulliken
  differences use the printed 8.291 (HCl 1.115 eV, NaCl 5.447 eV). The table note says that χ_M comes
  from the rounded values in its row.
- **Ionic limits** are computed from R in pm and the printed factor 1 D = 20.8194 e pm (the CCCBDB
  prints 0.208194 e Å), to four figures, so that every percentage follows from the printed μ and eR;
  the script asserts agreement with the full-precision value.
- **Whole percentages in the lead** (2, 6, 41, 84%) are rounded from the unrounded ratios, not from
  the three-figure values (this avoids 41.5 → 42 for HF).
- **D_0 of NaCl and LiF** printed to 1 kJ/mol (uncertainties ±2.1 and ±8.4 kJ/mol in the formation
  enthalpies): 407 and 576 kJ/mol. HF, HCl, H2, F2, Cl2, N2 and CO to 0.1 kJ/mol (HF 566.6 kJ/mol as
  in 19.1; F2 154.5 as in 19.3; N2 941.6 for 19.3's value, cited).
- **Pauling's factor 0.1018** for Δ in kJ/mol is computed (key `s194-pa-factor`) but not printed;
  the text divides by 96.485 kJ/mol per eV instead.
- The **model test** chain (|β| = 3.55 eV, HCl δ = 0.155, μ = 0.949 D, 13% low) is computed step by
  step from the printed δ(HF) = 0.415 and the printed Mulliken differences; the packet's check value
  (about 0.95 D) is reproduced.
- **e²/(4πε0) = 1.440 eV nm** is computed from e and ε0 and used for all Coulomb energies and
  crossing distances (NaCl 944 pm in the text; LiF 723 pm and KCl 1.98 nm in C19.3).
- The Practice item on normalization (P19.4) uses model parameters c_B/c_A = 2 and S = 0.25, set in
  the script (they are not data).

## Notation (for spec/notation.md §9; the part editor decides)

| Symbol | Meaning | Note |
| --- | --- | --- |
| μ (italic) | size of the dipole moment 𝝁 | said once in the text; no reduced mass in the section |
| **μ**, **R** (bold italic) | dipole moment vector; vector from the negative to the positive charge | written `\vect{\mu}`, `\vect{R}` with the coordinator's new macro (2026-11-14) |
| μ_ion | ionic limit eR | proposed |
| δ (italic) | partial charge as a fraction of e | δ is the chemical shift in Part IV |
| α_A, α_B, Δα = α_A − α_B | unequal Coulomb integrals, B the lower atom | Δα > 0 |
| c_A, c_B, φ_A, φ_B | coefficients and atomic orbitals | 19.2's forms |
| W | ½(Δα² + 4β²)^{1/2}, shorthand inside one derivation step | used only in the text above Eq. 19.3 and in the C19.1 solution |
| χ, χ_M | electronegativity, Mulliken electronegativity | χ names basis functions in 20.3 |
| I, E_ea | ionization energy, electron affinity (atom in parentheses) | IUPAC |
| Δ (alone) | Pauling's bond-energy excess | defined in words at first use; the section also uses Δα (a difference); the chapter reader may prefer Δ_P |
| E_± | levels of the unequal problem, E_+ the bonding one | Eq. 19.1 writes ∓ before the square root so that E_+ stays the bonding level, as in 19.2's E_± with S = 0 |
| D | the debye, upright `\mathrm{D}` | no siunitx `\debye` declared |

## Things I was unsure about

- **E_± sign convention**: see the table above; the chapter reader should check it against the final
  19.2.
- **The pendulum analogy** (two pendulums of different lengths joined by a weak spring) is my own
  addition for the picture-first step; cut it if the editor finds it a detour.
- **Interpretive hedges**: the HF 1π gap from I(F) ("probably accounts for part"); the electron
  affinity as what makes the HCl test succeed; the CO lone-pair explanation ("the accepted
  explanation"); closed-shell repulsion for the 8% overshoot of the NaCl ion pair (21% for LiF in
  P19.6); ion polarization for μ < eR; "a sodium atom … can be expected to give up its electron well
  before the two touch" (no mechanism name or history attached).
- **"The excess is usually read as the extra stability that a partial ionic character gives a
  bond"**: a standard interpretation, deliberately not attributed to Pauling (the history entry
  supports only the method).
- **Mulliken "in its usual form, their average"**: the history entry supports a scale built from I
  and E_ea; I avoided claiming the 1934 paper's exact formula.
- **General-chemistry facts without registry entries**: HCl "gives hydrochloric acid when it
  dissolves in water" (Your turn); "lithium and sodium both form gaseous diatomic hydrides" (P19.1).
- The heading "The two-orbital picture put to the test" is mine; the other four follow the packet's
  suggestions.

## Packet points not followed or changed

- Storyline steps 3 and 4 rearranged as described above (five subsections remain).
- The optional second figure (percent ionic character against the Mulliken difference) was not made;
  its message is one sentence in the Figure 19.1 paragraph (HCl, HF, NaCl, LiF in order; CO apart).
- The coefficient formula is derived in three lines in the text (the packet allowed text or a
  Challenge); C19.1 asks for the full derivation, the antibonding orbital and a check with HF.
- KCl's percentage appears in Figure 19.1 and is also the result of P19.5, which practices the SI-unit
  route and the comparison with NaCl.
- No Psi4 calculation: the section uses registry values and its own two-orbital model.

## Interactive (not built)

A slider for Δα/|β| that redraws the two levels of Eq. 19.1, the share c_B² of Eq. 19.3 and the
point-charge dipole of a model diatomic would fit after Eq. 19.3; Figure 19.1 and Eq. 19.3 are the
static equivalent.

## Builds (final, 2026-11-14)

- **Print:** `build_print.ps1` → `PASS ...\sandboxes\s194\book_print.pdf ua2`. The only overfull boxes
  are in the opener stubs of Chapters 19 and 20 (line 5 of the stub, not mine). `tools/column_gaps.py`
  on pages 15–20: 0 columns with a gap over 10 percent. Figure 19.1 rendered and inspected (no
  overlapping labels).
- **HTML:** `build_html.ps1` → "Conversion complete: No obvious problems"; no ltx_ERROR on
  Ch19.S4.html.
- **axe** (`audit_all.js`, FILTER `/^(Ch19\.S4|Ch19|Ch19\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  19 pages, 76 runs, **0 violations**. At 320 px only Chx1.html overflows (known front-matter page).
  The first audit found my wide displays too wide at 320 px (Eqs. 19.1, 19.3, 19.5, the Δ and μ
  conversion displays, five inline chains in the solutions); all were split into aligned lines or
  separate math pieces, and the final audit shows none. The figure's data table overflows only inside
  its own scroll container. `axe.min.js` removed afterward.
- **Vectors:** switched to the coordinator's `\vect{}` macro (2026-11-14); no Unicode bold letters or
  `\boldsymbol` remain.
- Nothing is committed (the work folder is committed only after the editor step).
