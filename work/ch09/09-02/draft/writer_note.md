# Writer note: Section 9.2 Standard potentials and the Nernst equation

Writer, 2026-11-12. Sandbox `sandboxes/s92`. Files: `src/ch09_02.tex`, `src/ch09_02_exercises.tex`,
`src/ch09_02_solutions.tex`, `compute/ch09/ch09_02.py` (writes `compute/out/ch09_02.tex` and
`figures/ch09_02_harned.{pdf,svg,csv}`), registry additions in `registry/data.json`.

## Length

About 2,900 words (prose_stats counts 2,961 including the table rows, now text) against the
target of 3,200 (4 pages x 800), so about 9 percent below the target and inside the
2,560–3,840 range. Why below: every item of the packet's scope is covered (zero and convention,
K⁺/K from formation values, the series and table, the misconception, Nernst for cell and
electrode, the Math note, reference electrodes, K from E°, activities with one number, the Worked
example, pH by the hydrogen and glass electrodes, standard buffers, ion-selective electrodes, the
In practice box, the Derivation and the measured temperature coefficient). The packet's split had
650 words for the zero and the series; that part came out at about 600, and the In practice box
and the pH text came out shorter than 500 because the operational definition of pH needs only one
paragraph here (8.3 and 7.5 own the rest). I stopped rather than pad. prose_stats: median sentence
19 words, 3.4 short sentences per 1,000, no short paragraph openers, 0.7 colons per 1,000, no
short pairs; "hence" once.

Figures: one, `fig-ch09-nrn-harned` (measured E° of the hydrogen–silver chloride cell against T,
fit and tangent), with CSV, alt text and long description. No second figure (the calibration line
is told in the In practice box with numbers; a figure would repeat it).

Exercises: 7 (E9.1–E9.7 in the sandbox numbering), problems: 3, all with full solutions from the
script.

Builds (sandbox): see the end of this note.

## Registry values I added (sandbox `registry/data.json`, `added_by` "writer, Section 9.2 (s92)")

The Chapter 9 registry fill did not hold three things the packet needed (also flag N8 of the
registry check), so I added them with sources, each read by me:

1. `materials.hydrogen_silver_chloride_cell` (new key):
   - `E0_bates_bower_table`: measured standard potential of Pt | H2 | HCl | AgCl | Ag at 17
     temperatures, 0 to 95 °C. Bates and Bower, J. Res. Natl. Bur. Stand. 53, 283 (1954), Table 1,
     p. 285, read from the NIST scan (nvlpubs.nist.gov/nistpubs/jres/53/jresv53n5p283_A1b.pdf) at
     4x zoom. Hydrogen at 1 atm (p. 284).
   - `E0_fit_bates_bower`: their Eq. 4 (cubic in t, 0 to 90 °C), same page. Gives
     dE°/dT = −0.6457 mV/K at 25 °C.
   - `emf_25C_bates_bower`: smoothed emf at 25 °C for m = 0.001–0.1 (Table 2, p. 286); the note
     field lists their γ± (Table 3).
   These replace the packet's hoped-for "E° and temperature coefficient of the hydrogen–silver
   chloride cell". Bratsch has no AgCl/Ag row; Bratsch's temperature coefficients are computed from
   NBS entropies, so comparing them with tabulated entropies would be circular. Bates–Bower are
   measured potentials, so the entropy and enthalpy comparison in the text is a real test.
   Agreement: ΔrS° −62.3 (cell) vs −62.4 J K⁻¹ mol⁻¹ (CODATA S°); ΔrH° −40.0 vs −40.1 kJ mol⁻¹.
   Their E°(25 °C) = 0.22234 V agrees with the CODATA-derived 0.22235 V of the registry note
   (on different pressure bases, 0.17 mV apart).
2. `materials.ph_standard_buffers` (new key): NIST SRM 185i potassium hydrogen phthalate
   (pH 4.005 at 25 °C, 4.025 at 37 °C) and SRM 186g phosphate, equimolal (6.8640, 6.8408) and
   physiological (7.4157, 7.3940); certificate text layers read by script. The IUPAC 2002 buffer
   paper was not reachable (registry note); the NIST certificates are the primary values behind it.

Not added: **E°(AgBr/Ag) or E°(AgI/Ag) and a measured Ksp of AgBr or AgI.** CODATA has Br⁻ and I⁻
but no AgBr or AgI; Bratsch has no silver halide couples. A promising open source,
J. Res. Natl. Bur. Stand. 37, 311 (nvlpubs.nist.gov/nistpubs/jres/37/jresv37n5p311_A1b.pdf), treats
the three silver halide electrodes with the solubility products, but the PDF exceeds the fetch
limit and I did not download it. **The Your turn therefore asks instead whether iron(II)
disproportionates** (3Fe²⁺ → 2Fe³⁺ + Fe, K = 1.2 × 10⁻⁴¹), the natural companion to the copper(I)
Worked example. If the editor wants the AgBr Ksp, the J. Res. paper above is the place to start.

## Registry check findings and how I handled them

- **N1** (Sn²⁺/Sn sign): fixed by the coordinator; tin is not used in 9.2.
- **N2** (non-Bratsch couples): Table 9.x holds Bratsch rows only (16 rows). AgCl/Ag appears only in
  the text, as the measured standard potential of the hydrogen–silver chloride cell (Bates and
  Bower), never as a table row. The saturated reference electrodes (0.197, 0.241 V) are the
  manufacturer's values, printed in the text, not in the table.
- **N3** (1 atm basis): the table note says the values refer gases to one atmosphere and would be
  lower by 0.17–0.34 mV on the 1 bar basis, under half a unit in the last digit. The figure caption
  says the same (0.17 mV) for the Bates–Bower potentials.
- **N4** (molality vs 3 M fillings): I print only the saturated-KCl electrode; the Nernst check of
  that electrode uses the saturation molality 4.803 mol kg⁻¹ and γ± from Hamer–Wu (0.196 V vs
  the manufacturer's 0.197 V).
- **N7** (Fe²⁺/Fe has two decimals): every result built on −0.44 V carries two decimals:
  E°(Fe³⁺/Fe) = −0.04 V in the misconception (ΔrG° = 85 kJ mol⁻¹ to two figures), the Your turn
  E° = −1.21 V. The table prints −0.44 with a note that the source gives two decimals.
- N5, N6, N8: not relevant to 9.2 beyond the gaps above.

## Departures from the packet, and choices to check

- **Your turn**: iron(II) disproportionation instead of the AgBr/AgI solubility product (above).
- **Table**: 16 Bratsch rows (F₂ to Li⁺), half-reaction and E°/V only; no AgCl/Ag, PbSO₄ or AgBr
  rows (N2). Fe²⁺/Fe printed as −0.44 in a three-decimal column.
- **K⁺/K from formation values**: −2.928 V against Bratsch's −2.936 V, 8 mV apart. The packet
  expected "a few mV"; the gap is the CODATA vs NBS ΔfG°(K⁺) difference (0.76 kJ mol⁻¹). I say
  "in good agreement" and name the 8 mV as the spread between two compilations.
- **37 °C** is printed as 310 K (formatting §7) and computed at 310.15 K; the Nernst slope printed
  for it, 61.54 mV, is the 310.15 K value (61.51 mV at exactly 310 K). A numbers checker who
  recomputes at 310 K will find 0.03 mV.
- **P2 temperatures** are printed as 20.00 °C (293.15 K) and 30.00 °C (303.15 K): the source
  controlled its baths to ±0.02 °C, so two decimals are justified and the conversion keeps them.
- **In practice and E5 readings** (10.9 / 176.6 mV; −22.5 / 11.2 / −21.3 mV) are illustrative
  readings computed in the script from a model electrode with 98.0% and 99.0% of the Nernst slope
  (inside the manufacturer's 95–103% range). The text does not call them measured.
- **Forward pointers**: none. The glass membrane is described only by its response; I did not
  spend the optional pointer to 9.3.
- **Mean activity coefficient sentence**: delivered with one number from the limiting law (6.0 mV
  at 0.0100 mol kg⁻¹) and P9.1 with the measured emf (Bates–Bower Table 2).
- **Activity of Cl⁻ in the saturated reference**: uses γ± for the single-ion coefficient, said so
  in the text ("standing in for").
- The paragraph "A cell reaction reverses only when Q exceeds K ..." is mine, not in the packet; it
  connects the series to P9.3 (Fe³⁺/Ag, 28 mV apart).
- One Math note (factor 2.303). The exponential is cited to 8.1 in a clause; the weighted average
  is shown as algebra in the misconception, as the packet asked.

## Symbols used that are not in notation.md (the packet's Chapter 9 batch)

E°(Ox/Red), E(Ox/Red); E°_right, E°_left; b° and γ± as in 7.5; z_J for an ion's charge number;
pH upright; log₁₀; dE°/dT; subscripts 1, 2, 3 on ΔrG°, z and E° in the misconception (labels of
the three half-reactions). No E_cell.

## Unsure about

- Whether "a voltmeter that resolves 0.1 mV resolves the pH to 0.002" reads as a claim about real
  meters; it is meant as arithmetic on the Nernst slope.
- "The pH of blood changes with temperature (Section 8.3)": I cite 8.3 for it per the packet; if
  8.3's final text does not say so, the clause should cite nothing or be dropped.
- The claim in E2's solution that a slow rate can come from "a protective oxide layer or how readily
  hydrogen forms on the metal" is general chemistry without a registry source.
- The table's half-reactions are set in text (\textsubscript, \textsuperscript, Unicode → and −),
  not math: with math-only first-column cells LaTeXML made 16 row headers that axe reported as
  empty-table-header. In text they read correctly and the header row is the only header.
- The axe pre-run also found eight inline equations wider than 320 px (cell diagrams, long
  products with F); all are now split at relation signs or set as extra align lines.

## Builds (sandbox s92, 2026-11-13)

- Print: lualatex x3 + veraPDF: `PASS ... book_print.pdf ua2`, no Overfull boxes, no missing
  glyphs. (A killed build had truncated book_print.aux; I deleted the .aux/.toc and rebuilt.)
- HTML: LaTeXML "Conversion complete: 5 warnings" (MathParser warnings on split math pieces and
  the usual image-size warnings), no errors.
- axe (tools/axe/audit_all.js, FILTER /^(Ch9\.S2|Ch9|Ch9\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/):
  15 pages, 60 runs, 0 violations, no overflow at 320 px. axe.min.js removed afterward.
- MathML checked: E°(Cu²⁺/Cu) has the slash as an operator and the charge as a superscript; pH is
  upright; ∂ appears as an operator; the 16 numeric table cells carry class "num".
