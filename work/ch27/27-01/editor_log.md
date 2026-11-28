# Editor log: Section 27.1 Rate constants from partition functions

Editor, 2026-11-15 (brief `work/prompts/part5_checks/27.1_editor.md`, common block v4, Part V addendum).
Sandbox `sandboxes/s271`. Registry: added `species.OH.spin_orbit_A_huber_herzberg` (A = −139.21 cm⁻¹, WebBook
Huber–Herzberg footnote 21, read again by the editor on 2026-11-15; nothing else changed, checked by script).

Root fixes from the orchestrator's brief, all made once at the cause:
- Equivalent passes now come from the symmetry numbers (reactants' over the complex's: 2, 4, 12). OH + CH4 with a stiff
  twist: 12 passes, P = 0.028, 3.7 times the measured 0.0075 (largest miss still F + CH4, so "within a factor of
  about 5" stands). Lead, Worked example, Table 27.1 and the F/OH comparison (3.6 against 71) print what the script
  gives; "better than the method deserves" is gone.
- F···H···CH3 is a nonlinear complex (keeps three rotations) with F, H, and C on one line, in the Your turn and the
  table note; the counting rule is written reactants' rotations − (complex's rotations − 2).
- Table 27.1 and its paragraph moved after the Worked example, so the Your turn is not answered before it.
- OH's own electronic factor (0.66 for a doublet complex) stated in the Worked example: count 2.4 times measured.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | 4 passes for OH + CH4 contradicts a stiff twist; symmetry numbers give 12 | Script: passes = σAσB/σ‡ (asserted 2, 4, 12); text rule, Eq. 27.5 ("number of equivalent passes"), Worked example, F + H2 paragraph, table column "Passes", lead, F/OH comparison |
| S2 | accept | "linear along F–H–C" invites the wrong count | Your turn and table note: nonlinear complex, F, H, and C on one line |
| S3 | accept | k_BT/h is not a crossing rate | P27.1 asks by what factor k_BT/h rises; answer "times larger" |
| S4 | accept | contradicts the misconception box | Eyring paragraph: the prefactor is what the motion over the pass leaves once its frequency cancels |
| S5 | accept | registry supports publication in 1935, not "first in print" or a February formulation | A look back: "In 1935 H. Eyring published a paper that formulated…; in the same year…" |
| S6 | accept | flat claim overstates | "In this count, the steric factor is the orientations lost…" |
| S7 | defer | arrow position is a drawing choice in a schematic already flagged for the editor-in-chief's human review; moving it onto the ladder would cross the level lines | none; question for the figure review |
| N1 | accept | 22.2 prints 5.241 | s271-B-CH4 = sig(B, 4), asserted against s222-ch4-b; Θ_R computed from the printed B |
| N2 | accept | 11.1 never printed an H-atom diameter | text: F's diameter is 11.1's estimate, the H atom's an estimate from the same table of viscosity-based diameters |
| N3 | accept | 5% must be measured against q_V as worded | script solves (1 − e^−x)/x = 0.95 (x = 0.103, 21.3 cm⁻¹); solution rewritten; item's estimate now (1 − e^−x)/x ≈ 1 − x/2 |
| N4 | accept | same as S2 | (S2) |
| N5 | accept | earlier values must be asserted | asserts for s221-kt-cm, s111-w-dF, s112-ca-kcat |
| N6 | accept | best-agreeing row also omits an electronic factor | registry entry added; Worked example clause with the factor 0.66 and 2.4 times measured |
| N7 | reject | the column prints the values the text chains use; 433 is a product rounded to three figures | decimals aligned instead (B4) |
| N8 | accept | stale comment | comment updated with the new P27.4 computation |
| St1 | accept | lead sentence repeated | subsection opens at the saddle point |
| St2 | accept | doubled statement and echo of 11.1's misconception | "the energy falls on both sides, so this one vibration has no restoring force"; push sentence cut |
| St3 | accept | "short-lived diatomic molecule" implies 11.1's misconception | "the two-atom complex at the top of the pass" |
| St4 | accept | barrier between lowest levels said five times | paragraph opens "Neither end of Δ‡E0 lies on the curve itself", repeat sentence cut, caption second statement shortened |
| St5 | accept | odd words | "its levels lie far closer together than k_BT" |
| St6 | accept | k_BT/h universality repeated | box keeps the point without the number; "while k_BT/h is universal" cut; prose sentence on universality cut (G5) |
| St7 | accept | restates the Derivation's dimension check | sentence cut |
| St8 | accept | +2 explained twice; paragraph overlong | split; rule written once |
| St9 | accept | echoes 11.1 | now cites 11.1's remark as the count behind it |
| St10 | accept | reason repeated | clause ends at the number |
| St11 | accept | order-of-magnitude verdict four times | one closing verdict; Worked example's last sentence cut, "three effects limit… to an order of magnitude" becomes "Several effects limit the accuracy" |
| St12 | accept | comma splice | "so that … is a pure number and no standard state enters" |
| St13 | accept | wrong subject | "With the hydroxyl radical as the attacker, four rotations are lost" |
| St14 | accept | too many "thus" | hence (2), accordingly (1), one "thus" dropped, one rewritten |
| St15 | accept | announces what was shown | "which is Eq. 11.5, the equation Section 11.1 stated without derivation" |
| St16 | accept | serial comma | "mass, temperature, and h"; "F, H, and C" |
| St17 | accept | awkward; K‡ leaves it out | "its only vibration … which K‡ leaves out" |
| St18 | accept | clumsy | "the mean of their diameters" (with N2) |
| St19 | accept | second idea in the paragraph on T | electronic-degeneracy sentence moved to the paragraph on the result |
| St20 | accept | within-section pointer adds nothing | "the full one also carries the factor…" |
| St21 | reject | the sentence tells the reader by the end of the first page where the section goes (voice_textbook §6 item 10) | none |
| St22 | accept | Key idea 34 words and called k_BT/h a crossing rate | Key idea reworded (30 words, same substance) |
| St23 | accept | implicit "respectively" | table note names each row |
| St24 | accept | "of" chain; mixed name forms | "the counting of quantum states in Part V"; initials for all three authors |
| St25 | accept | present tense | "keeps" |
| St26 | accept | alt 161 characters, long description 172 words | alt 137 characters; long description trimmed (about 130 words) |
| St27 | reject | "tens of percent" is Section 11.1's own statement for OH + CH4, which is cited; the script has no OH + CH4 factor that 11.1 printed | none |
| St28 | accept | awkward | P27.5 "with a single pass"; P27.6 "has the turnover number" |
| G1 | accept | same as S2 | (S2) |
| G2 | accept | Your turn answered by the table before it | table and its paragraph moved after the Worked example |
| G3 | accept | link to P not stated | one sentence: the two-atom formula is A_coll, so the factor is A/A_coll, P of Eq. 11.4 |
| G4 | accept | "shared" reads as halves | factorization rule named (Section 25.3) |
| G5 | accept | box repeats paragraph | (St6) |
| G6 | accept | the +2 step | rule as reactants' rotations − (complex's − 2); F + H2 paragraph shows 2 − (2 − 2) = 2; Worked example and P27.5 solution same form |
| G7 | accept | unclear clause | "the barriers fitted to measured rate constants differ further, because the two theories put different powers of T in front" |
| G8 | accept | 3N count taught in 22.5 | cite Section 22.5 |
| G9 | accept | two forms of q_R not linked | clause: B̃ = h/8π²cI (Section 16.3) makes T/Θ_R the 8π²Ik_BT/h² of the two-atom case |
| G10 | reject | Eq. 27.4 is σv_rel, which Section 11.1's items already practice; adding an item is beyond a minimal fix | none |
| G11 | accept | second-order step not shown | P27.4 solution shows e^−x to second order (with N3) |
| G12 | accept | log step skipped | P27.6 solution shows the division, the logarithm and the sign |
| G13 | accept | not a named reaction | P27.5 says plainly it is a model case |
| G14 | accept | same as St7 | (St7) |
| B1 | accept | tag overlaps the fraction at 320 px | Eq. 27.5 set on two aligned lines like Eq. 27.1 |
| B2 | accept | long description called Δ‡E0 the activation energy | "the energy of the complex's lowest level above the lowest level of A + B" |
| B3 | accept | alt and long-description length | (St26) |
| B4 | accept | q_R,lost decimals not aligned | phantoms: 39.52 + 0, 433 + .000; P counted column re-padded for 0.028 |
| B5 | accept | underfull answer line | nm³ value in parentheses |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 6 | 0 | 1 (S7) |
| Numbers | 7 | 1 (N7) | 0 |
| Style | 26 | 2 (St21, St27) | 0 |
| Pedagogy | 13 | 1 (G10) | 0 |
| Build | 5 | 0 | 0 |

## Deferred question for the editor-in-chief

- S7: in Figure 27.1 the "motion over the pass" arrow runs just above the bare curve, below the complex's lowest
  level. Leave it (it marks a direction along the coordinate), or redraw it at the lowest ladder level?

Other changes made while checking the rebuilt pages: one short paragraph opener lengthened ("Several effects limit how
closely any such count can match a measured steric factor."); counts below ten in the steric paragraphs written in words
(two ways, two passes, four hydrogen atoms, three positions, four passes), the equations keeping their `\val` keys;
P27.3's answer line given break points (B5 recurred with the parenthesis).

## Builds and checks

- `python -I compute/ch27/ch27_01.py`: all assertions pass (11.1, 11.2, 22.1, 22.2 values; passes 2, 4, 12).
- `tools/si_comma_check.py`: no hit in this section's files.
- `.\build_figures.ps1`: ch27_01_pass PDF + SVG (10 text elements; figure unchanged).
- `.\build_print.ps1`: veraPDF PDF/UA-2 PASS; no overfull or underfull box from ch27_01.tex or its solutions; no
  undefined references; `column_gaps.py` on the whole PDF: 0 columns over 10%. Pages with Table 27.1 and Eq. 27.5 rendered
  and looked at (decimals aligned).
- `.\build_html.ps1`: "Conversion complete: No obvious problems". Headless axe (`audit_s271.js`, FILTER as in the packet):
  24 pages, 96 runs, 0 violations, no page wider than 320 px; `axe.min.js` removed afterward.
- `prose_stats`: 3885 words, median sentence 21, 3.3 short sentences per 1,000, colons 1.0 per 1,000, one real short
  opener ("The powers of the temperature tell the same story."; the second hit is the initial "H." split by the tool).
