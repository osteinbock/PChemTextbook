# Editor log: Chapter 12 (chapter reader's flags)

Chapter editor, 2026-11-14. Working copy `sandboxes/c12` (Chapters 0–12 merged). Flags:
`work/ch12/flags_chapter.json` (19). Notation batch: `work/ch12/notation_proposals_ch12.md`, left to
the part editor. Files changed: `src/ch12_opener.tex`, `src/ch12_01.tex`,
`src/ch12_01_practice.tex`, `src/ch12_01_solutions.tex`, `src/ch12_02.tex`,
`src/ch12_02_practice.tex`, `compute/ch12/ch12_01.py`, `compute/ch12/ch12_02.py` (and the
`compute/out` files and figure data they write; the figure images themselves did not change).

## Flag decisions

| Id | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | stub had no number, named lungs and dye the chapter lacks, left out viscosity and heat flow | "Why it matters" rewritten (62 words): glutamate across the cleft in about `\val{s122-ex-t-us}` µs, oxygen about `\val{s122-o2-1cm-h}` hours for a centimeter, then gas viscosity, heat conduction, and encounter-limited reactions in one sentence; comment says "under a microsecond" |
| C2 | accept | prerequisites incomplete; must be references | "Before you start" (58 words) lists Sections 1.2, 1.4, 2.1, 2.3, 2.5, 10.1, 11.1 ("encounters and diffusion control"), and 11.2 by `\ref` |
| C3 | defer (part editor) | the outline is not a Chapter 12 file | none; the outline's "about a millisecond" should read "under a microsecond" |
| C4 | accept | style guide §7, serial comma | commas added in 12.1 (key idea, lines on transport properties, Eqs. list, carried quantities, Derivation, "size, a mass, and", both captions, exponents, the symbol list after the three estimates), its solutions (C12.2, C12.3), and the long descriptions and alt text in `ch12_01.py`; the opener has none to fix. The chapter title "Diffusion, viscosity and heat flow" is left for the editor-in-chief |
| C5 | accept | two registry sources for η at 300 K: Kestin et al. 1984 and Boushehri et al. 1987 (Table 12.1, which also give D) and the NIST WebBook isobars (Figure 12.2, P12.5, P12.8); both must stay, because κ of N₂ and the 600 K row exist only in the NIST set | table note: the table's viscosities lie less than `\val{s121-src-dev-pct}`% (0.8) above the NIST reference equations of Figure 12.2 and the Practice items, within their combined stated uncertainties (asserted in the script); P12.8 now says its values come from "the NIST equations behind Figure 12.2" |
| C6 | accept | one precision per unit | `s122-eta25-4` prints 8.90 (three figures, as 0.890 mPa s and P12.12); k_d still 7.43 × 10⁹ from printed inputs |
| C7 | accept | the 10 µm is a registry derive string, not a sourced value | In practice box: "must instead lie close to a capillary, and diffusion covers only this last stretch"; key `s122-ip-cap-um` and its regex removed |
| C8 | accept in part | one condition in one form | Stokes–Einstein test: "the self-diffusion coefficient at 25 °C and the viscosity at 298.15 K". The 303.15 K of the 25–30 °C ratio and of P12.14 is kept and deferred (below) |
| C9 | defer (part editor) | notation batch: Q in Derivation 12.1 | none |
| C10 | defer (part editor) | notation batch: k_d general against equal-radius | none |
| C11 | accept in part | the reader cannot tell it is 11.2's constant | P12.14 cites Section 11.2; the symbol (k against 11.2's k_H⁺) is left to the part editor with the batch |
| C12 | accept | the note seemed to contradict Section 2.5 | one clause: in thermodynamics the subscript matters because several variables could be held fixed; here c_B depends only on x and t; the note stays at four sentences |
| C13 | accept | diameters used before they were explained; explanation repeated 11.1 | one sentence before the helium comparison: the collision diameters of Section 11.1, from a more complete model of the forces; the Worked example's Method keeps only the comparison with Table 1.x and Section 1.2's mean free path |
| C14 | accept | one printed form per quantity; atm printed through a bar key | new key `s121-atm` for every "1 atm" (text, table note, P12.3, its solution); Example 12.1, its Your turn, and P12.1 print 1.00 bar throughout |
| C15 | reject | the solution divides the printed values, as the chapter rule requires; 5.0% follows from them | none |
| C16 | accept | the same oxygen time said twice | "Diffusion inside a cell" now refers back: "as the misconception box showed, crosses the same distance in tens of milliseconds" |
| C17 | accept | the text printed P12.13's answer | value removed: "At 37.0 °C (310.15 K) water is less viscous, and k_d is larger (P12.13)" |
| C18 | accept | the missing link between gas and liquid | one sentence after water's 1 s displacement: nitrogen gas at 300 K and 1 bar self-diffuses about `\val{s122-gas-liq}` (9,500) times faster (Section 12.1), from the printed 2.174 × 10⁻⁵ and 2.299 × 10⁻⁹ m² s⁻¹; the reason follows in the existing mean-free-path sentences |
| C19 | accept | the heading covered half its subsection | new subsection "Steeper than hard spheres" before the temperature test |

## Other changes

- **Solutions page at 320 px** (12.1 editor's open item): the P12.1 solution's `align*` fraction
  is replaced by one sentence giving the change in concentration, −`\val{s121-p1-dc}` (3.00)
  mol m⁻³, and an inline chain split at relation signs.
- **Eq. 12.12 at 320 px** (found in the first build): with 12.1 merged, the equation number gained
  a digit and the `align` of k_d = 8RT/3η made Ch12.S2 326 px wide; "× N_A" now starts its own
  line.
- No forward pointers added; the one new cross-reference (C18) points back to Section 12.1.
- No interactive elements; no registry values changed.

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Chapter reader | 15 (C8 and C11 in part) | 1 | 3 |

## Deferred questions

1. Part editor: correct the outline's chapter idea to "a neurotransmitter crosses a synaptic cleft in
   under a microsecond" (C3).
2. Part editor: the notation batch, including Q in Derivation 12.1 (C9), k_d for any pair against
   8RT/3η for equal radii and the bare k of C12.6 (C10), and k against k_H⁺ for the sucrose constant
   (C11).
3. Part editor: formatting §7 turns 30 °C into 303 K, but Holz's 25 and 30 °C rows enter a T/η
   ratio against the 298.15 K viscosity, and P12.14 computes RT and an interpolated η at 303.15 K.
   Keep 303.15 K where a calculation uses the exact conversion, or convert both to three figures (C8)?
4. Editor-in-chief: a serial comma in the chapter title, "Diffusion, viscosity, and heat flow" (C4)?

## Builds and checks

- Compute scripts `ch12_01.py` and `ch12_02.py` rerun (all asserts pass; no undefined `\val`
  key in the Chapter 12 files). prose_stats: 12.1 3,411 words, median 18, short openers 0, colons
  0.3 per 1,000; 12.2 3,745 words, median 20, short openers 1 (pre-existing), colons 0.3 per 1,000.
- First round: `build_figures.ps1` clean; `build_print.ps1` veraPDF `PASS …\sandboxes\c12\book_print.pdf
  ua2` (one overfull box, 1.3 pt, in Chapter 10, not ours); HTML "Conversion complete: No obvious
  problems". axe (FILTER `/^(Ch12(\.S\d+|\.Sx\d+)?|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 21 pages, 84 runs,
  0 violations; the Chapter 12 solutions page (now `Chx1.Sx13.html`) no longer overflows; Ch12.S2 was
  326 px (Eq. 12.12, fixed above).
- Fix-up round (final): `build_print.ps1` veraPDF `PASS …\sandboxes\c12\book_print.pdf ua2`, no
  undefined references, the same Chapter 10 overfull box only; `column_gaps.py --pages 229-240`
  (Chapter 12) and `--pages 279-282` (its solutions): 0 columns over 10 percent. HTML (scratch copy
  of `build_html.ps1`, `--timeout=2400`): "Conversion complete: No obvious problems". axe, same
  FILTER: 21 pages, 84 runs, 0 violations, no page wider than 320 px. `axe.min.js` removed; browser
  tab closed.
