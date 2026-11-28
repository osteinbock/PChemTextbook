# Writer note: Section 11.1 Energetic collisions and the activated complex

Writer, 2026-11-13, sandbox `sandboxes/s111`. Prompt: `work/prompts/writer_common_v4.md` with the
packet `work/ch11/11-01/packet.md`.

## Files

- `sandboxes/s111/src/ch11_01.tex` (section), `src/ch11_01_practice.tex` (P11.1–P11.6, C11.1–C11.3),
  `src/ch11_01_solutions.tex`
- `sandboxes/s111/compute/ch11/ch11_01.py` → `compute/out/ch11_01.tex` (all `\val{s111-…}` keys),
  `figures/ch11_01_energy.{pdf,svg,csv}`, `figures/ch11_01_surface.{pdf,svg,csv}`
- `sandboxes/s111/registry/data.json`: one entry added (below)

## Length

`tools/prose_stats.py` counts about 3,570 words of running prose (displays and inline math
stripped); a raw token count of the source, displays and boxes included, gives about 3,900. The
target is 4,000 (5 pages × 800). Every scope item of the outline row and every element of the
packet's §10 is in the section, so I stopped there rather than pad. In print the section fills
about 4.6 pages (173 to the middle of 177), the first page shared with the chapter opener band.
Prose statistics: median sentence 20 words, 1 colon in running prose (0.3 per 1,000), no short
paragraph openers, no "notice", "very", "really"; "hence" once.

## Structure (order changed from the packet's list, for a reason)

Subsections: How often two different molecules meet; Only a few collisions carry enough energy
(Math note 1, Figure 11.1, Derivation 11.1); Orientation matters (steric factor, Example 11.1,
Math note 2, Table 11.1); The top of the pass (Figure 11.2, misconception); The Gibbs energy of the
pass (Eyring, Math note 3, Quick example); Encounters in a solvent. The packet put the Worked
example before the energetic fraction, but the example computes P = A/A_coll, which needs
k = A_coll exp(−E_min/RT) and the steric factor first; so the fraction and the Derivation come
before the example. Boxes: Derivation, Worked example, Common misconception, Quick example (four,
none adjacent), plus three Math notes. The table is a `table*` (full width): its quantity-calculus
headings with the molecule unit, A_coll/(10^-10 cm3 molecule-1 s-1), do not fit in one column.

## Registry

- **Added:** `species.F.molar_mass` = 18.998 ± 0.001 g mol-1, CIAAW "Abridged Standard Atomic
  Weights 2024" (https://www.ciaaw.org/abridged-atomic-weights.htm, row F, read 2026-11-13), same
  table and layout as the existing `species.H` and `species.O` molar masses (added by the 9.3
  writer). Written with `tools/registry_json.py dump()`; the diff is 15 added lines, nothing else
  changed. Needs merging into `book/registry/data.json`.
- **OH molar mass** is built in the script from `species.O.molar_mass + species.H.molar_mass`
  (CIAAW 2024), as the packet asks; nothing stored.
- **Flags of `work/ch11/flags_registry.json` that touch this section:**
  - N7: the Quick example says the half-life (about 440 years) comes from the measured
    k = 5 × 10^-11 s^-1; the Eyring value (6.0 × 10^-11) is given separately. Every half-life in
    the practice items and challenges says which k it comes from (Eyring there).
  - N8: anhydrocellobiitol is not used; glucose is not used either.
  - N9: the text and the table note call the F and OH diameters "estimates"; nothing is said about H.
  - N1–N6, N10, N11 do not touch this section (the ceiling uses only the water viscosity, which
    N3/N6 do not concern).
- **Temperature convention for the sugar data.** Wolfenden's values are at 25 °C, written
  "25 °C (298 K)". All conversions use T = 298 K so that printed results follow from printed
  inputs: sucrose Δ‡S = −4.1 kcal mol-1 × 4.184/298 K = −57.6 J K-1 mol-1 (the packet and the
  registry derive give −57.5, computed with 298.15 K), TΔ‡S = −17.2 kJ mol-1, Δ‡G = 131.4 kJ mol-1
  (the source's 31.4 kcal), Δ‡G/RT = 53.0, Eyring k = 6.0 × 10^-11 s^-1. The rounding clause says
  that a 0.1 kcal mol-1 step changes k by 18 percent.
- **JPL only** in the steric table and the text for A of all three reactions; the text says that
  evaluations of A for OH + CH4 differ by tens of percent and does not print the IUPAC or Berg
  values. E_min is taken as R × (JPL E/R); the E_a = E_min + RT/2 difference (1.24 kJ mol-1) is
  stated and left to C11.1.
- **The F + CH4 uncertainty paragraph** uses the stored JPL f(298 K) = 1.4 to give a range of P
  (0.38–0.74), with "if A is uncertain by as much" as the hedge, because JPL states f for k, not A.
- **H–H bond enthalpy** (436.0 kJ mol-1) is 2 Δf H°(H, g) from the registry (CODATA), used to
  compare with the F + H2 threshold (about 1 percent).
- The encounter ceiling, 8RT/(3η) = 7.43 × 10^9 L mol-1 s-1 at 298.15 K, is printed as "about
  7 × 10^9" with the one forward pointer, to Section 12.2 (`sec-ch12-liquids`); the formula is
  not displayed. H+ + OH− (1.4 × 10^11, Eigen) is named as encounter-limited and "above the
  neutral ceiling", citing 10.3, without saying why.

## Cross-references to Chapter 10 (labels only)

`sec-ch10-arrhenius`, `sec-ch10-mechanisms`, `sec-ch10-rates`, `sec-ch10-sequence`. All four exist as
section labels in the Chapter 10 stub of the sandbox, so the sandbox print build has no undefined
references at all; no Chapter 10 equation, figure or `\val` key is cited. Also cited: `sec-ch12-liquids`
(defined in the sandbox stub), `sec-ch00-estimates` (once, in Math note 2), and the final Chapter 1, 4,
5, 8 labels the packet lists (`eq-ch01-spd-sigma`, `-z-general`, `-mb`, `-vmean`, `fig-ch01-spd-cylinder`,
`tab-ch01-spd-collisions`, `sec-ch04-spontaneous`, `sec-ch05-gibbs`, `sec-ch08-constant`).

## Figures

1. `fig-ch11-cls-energy` (one column). I chose neither of the packet's two options exactly. A plot of
   the flux-weighted distribution E e^(−E/RT) with the tail beyond E_min shaded would show the wrong
   area: that tail is (1 + E_min/RT) exp(−E_min/RT), the full-energy fraction of C11.3, not the
   line-of-centers fraction of Eq. 11.2 (`eq-ch11-cls-frac`). The figure therefore plots the fraction of collisions above
   a threshold, exp(−E_min/RT), against the threshold on a log axis at 298 K (solid) and 400 K
   (dashed), with the OH + CH4 threshold marked: 0.0026 against 0.012, a factor of 4.6. It is
   exactly Eq. 11.2, it carries the message "a modest warming multiplies the energetic tail", and
   the text uses it again to show that F + CH4 (threshold 2.2 kJ mol-1) barely responds.
2. `fig-ch11-cls-surface` (one column, two stacked panels): a LEPS surface with invented parameters
   (D = 1, a = 1.4, r_e = 1, Sato parameter 0, model units; symmetric A + BC), contour lines, the
   steepest-descent path from the saddle (dashed), the saddle marked "activated complex"; panel (b)
   the energy along the path. No numbers on either axis. The caption says in its second sentence
   that it is a model, not a real molecule. **This is a schematic in effect and needs the human
   editor's review** (`spec/figures_and_accessibility.md` §1, §4). The CSV holds the path profile
   only. The text quotes one model number, the pass height as 22 percent of the bond energy.
   Rendered and checked by eye: labels sit on white boxes where they cross contour lines.

No historical image (none needed; no names are mentioned, so no history entries were needed).

## Notation (for the chapter's batch in `spec/notation.md` §9)

Used as the packet prescribes: d_A, d_B, d_AB (`d_\mathrm{AB}`), σ = π d_AB² (1.2's term, not
re-termed), μ (reduced mass, plain), m_A, m_B, v_rel, E_min, P (steric factor), A_coll. Inside the
Derivation only: E (dummy molar relative energy), b (impact parameter, defined in the box), u
(substitution variable), v (relative speed of a pair; the section has no rate symbol v, so no
collision with the rate). In the Worked example I write N_Aμ for the reduced mass per mole; no new
symbol. No rate symbol v appears anywhere (rates are written in words). Number densities are
written N_F/V and N_CH4/V (species labels, so that N_A stays the Avogadro constant).

## Accessibility notes

- MathML reading of Δ‡: written `\Delta^\ddagger G` throughout. LaTeXML produces
  `<msup><mi>Δ</mi><mo>‡</mo></msup><mi>G</mi>`, with alttext `\Delta^{\ddagger}G`, so a screen
  reader should announce "Delta superscript double dagger G" (not listened to with a screen
  reader; inferred from the markup). k_B T/h is `msub` k, B, then T over h; E_min is `msub` E, min;
  the reduced mass is a plain `mi` μ.
- Table 11.1 headers and row headers hold plain text as well as math (axe flags a header that
  is math only as "empty-table-header"; the first HTML build had 6 such cells), and its numeric
  cells carry the right-aligning `num` class.
- Long inline chains are split at relation signs; the long displays (reduced mass per mole,
  v_rel, A_coll, the Derivation's integrals, Eq. 11.6) are `align` lines.

## Practice items and challenges

P11.1 relative speed, limiting case (N2 + N2, F + H2 against H2's mean speed); P11.2 energetic fraction of
OH + CH4 at 220 K (upper troposphere, chosen) against 298 K, factor 8.3; P11.3 (Math skill) RT
multiples for one in 10^6 (13.8 RT, 34.2 kJ mol-1); P11.4 trehalose Eyring k, half-life (from the
Eyring k) and Δ‡S; P11.5 fructose against sucrose with the logarithm of the split (enthalpy factor
2.2 × 10^8 for, entropy factor 1.0 × 10^-5 against, predicted 2.2 × 10^3 against measured
2.2 × 10^3); P11.6 E_a from Δ‡H. C11.1 (Math skill) E_a = E_min + RT/2 and the corrected steric
factor of OH + CH4 (0.0045); C11.2 sucrose at 37 °C (310 K), Δ‡H and Δ‡S constant (factor 6.17,
half-life 60 years from the Eyring k); C11.3 the full-energy fraction (1 + x)e^(−x) by integration by
parts (6.96 times larger for OH + CH4). The packet's suggested "encounter ceiling against a
measured second-order constant from Chapter 10" item is left out: the only solution-phase
second-order constant in the registry is H+ + OH−, whose comparison 12.2 owns.

## Unsure

- Whether "the energy profile of Section 10.4 is the cut along the reaction coordinate" matches
  10.4's final wording ("energy profile ... against the progress of the reaction") — it does in
  the final source I read.
- The sentence that the entropy factor "plays the part that the steric factor played for
  collisions" is an interpretation; it is stated as a reading, not a theorem.
- The Arrhenius A of a first-order reaction in solution, A = e (k_BT/h) exp(Δ‡S/R), follows from
  E_a = Δ‡H + RT at one temperature; I did not add the caveat that A then depends weakly on T.

## Builds (final, 2026-11-13, sandbox s111)

- Print: `build_print.ps1` (47 min on the loaded machine): no undefined or multiply defined
  references; veraPDF `PASS sandboxes\s111\book_print.pdf ua2`.
  The section runs from printed page 173 (under the chapter opener band) to the middle of the right
  column of page 177, about 4.6 pages; practice and challenges on 177–178.
  `tools/column_gaps.py --pages 175-180` (PDF page numbers; printed 173–178): 0 columns over 10%.
- HTML: LaTeXML with `--timeout=2400` from a scratch copy of `build_html.ps1`: "Conversion
  complete: No obvious problems"; Ch11.S1 has h1 1, box titles 4.
- axe (`tools/axe/audit_all.js` logic, FILTER
  `/^(Ch11\.S1|Ch11|Ch11\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 17 pages, 68 runs (320 and 1000 px,
  details closed and open), 0 violations, no page wider than 320 px. The first audit found
  empty-table-header (math-only table headers), scrollable-region-focusable and 320 px overflow
  from Eq. 11.2 (it carried a text label) and two long inline chains in the solutions; all fixed.
  `axe.min.js` removed afterward.
- `tools/prose_stats.py`: 3,574 words, median sentence 20, 0 short paragraph openers, 1 colon
  (0.3 per 1,000), no short pairs.

## Editor-in-chief's review of Figure 11.2 (2026-11-13T17:28:17 ET)

OS approved the model LEPS surface (Figure 11.2), relayed by the launching session: "figure looks good to me ... not an expert on this." Recorded as approved by the human editor; the science checker's review of the physics (a true saddle, the pass at 22 percent of the bond energy, labeled as a model) stands alongside it.
