# Editor log: Section 4.3 Heat engines and the Carnot cycle

Editor agent, 2026-11-12. Sandbox `sandboxes/s43/`. Files changed: `src/ch04_03.tex`,
`src/ch04_03_exercises.tex`, `src/ch04_03_solutions.tex`, `compute/ch04/ch04_03.py`,
`figures/src/ch04_03_flows.tex`, `registry/images.json` (the plate's record). Siblings 4.1, 4.2,
4.4, the chapter file, the style files and the build scripts were not touched.

## Root fix: the NETL plant's efficiency basis

Science S1, S2, S3, S4, S5, numbers N2, N3, pedagogy P8, build B6 and style S20 all trace to one
fact: NETL's 40.2 percent is net electricity per unit of heat released by the coal (HHV), so the
60 percent it does not convert is all losses (condenser, flue gas, auxiliaries), not the
condenser's share of the steam's heat. Everything now sits on the coal basis, and no registry
value was added (NETL's boiler efficiency or condenser duty is not in the registry, and no
statement now needs it):

- Text after Eq. 4.x (efficiency): "the other 60% of the heat released by its coal is rejected,
  most of it to the cooling water and the rest with the flue gas".
- Figure `fig-ch04-car-flows` (a): hot reservoir "burning coal" (was "steam, 866 K"), cold
  reservoir "cooling water, air" (was "condenser, 311.5 K"); caption, long description and the
  TikZ and script comments say the same.
- Example `ex-ch04-car-plant`: asks for and answers "the heat it rejects" per megajoule of
  electricity (was "to the cooling water"); its closing flue-gas sentence now explains the gap
  instead of contradicting the answer.
- Clausius balance: per 1.00 MJ of heat released by the coal, credited at the steam temperature,
  with the 0.598 MJ not converted charged at the condenser temperature. Because the coal burns far
  hotter than the steam and the heat ends up in cooling water and air colder than the condenser,
  the true sum is more negative, so the plant creates "at least" 765 J/K per megajoule. Numbers
  unchanged; the statement is now true on its stated basis.
- "It boils under high pressure" (a supercritical plant does not boil water) is gone with the
  repeated steam-loop sentences (S12, P6).

## Rounding helper

The script's local `sig()` was replaced by the shared `registry.sig` (`from registry import sig`).
A run before any other change gave a byte-identical `compute/out/ch04_03.tex` and values file: no
printed value changed through the helper alone (the section printed no `sig()` value of 10^n or
more at too many figures). The printed values that changed, all through flags below: s43-ir-qT
4.16 → 4.157, s43-ir-dS 5.76 → 5.763, s43-ir-gen 1.60 → 1.61 (N5); s43-pl-rejx 2.7 → 2.65 (N4);
s43-hp-frac-gnd 33 → 32 (N5); s43-e3-qh 58 → 57.8 (N8); s43-p1-gas 0.439 → 0.4385,
s43-p1-qhp 1210 kJ → 1.2 MJ, s43-p1-ratio 1.36 → 1.4 (N6). New keys: s43-cl-qc-mag,
s43-p2-dS-mag, s43-e5-n.

## Decisions

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| science S1 | accept | 60% of coal heat is all losses, not the cooling-water share | root fix (text after the efficiency equation) |
| science S2 | accept | panel (a) mixed a steam reservoir with coal-basis percentages | root fix (figure labels, caption, long description, comments) |
| science S3 | accept | 1.49 MJ is all heat lost, not cooling-water heat | root fix (Example question and answer say "rejects") |
| science S4 | accept | balance used a coal-basis efficiency per MJ of steam heat | root fix (balance per MJ of coal heat, stated assumptions, "at least") |
| science S5 | accept | water in a supercritical plant does not boil | sentence removed with S12/P6 |
| science S6 | accept | 1848 scale was not the ratio scale | "In the form this idea took later, the thermodynamic temperature … can be defined as …" (also splits the sentence, style S5) |
| science S7 | accept | the 2.6 points also include the cooling water's warming | "the price of the difference, together with the warming of the cooling water, is …" |
| science S8 | accept | an irreversible change can lower S when heat leaves | "For an irreversible change dS exceeds đq/T_sur" |
| science S9 | accept | reverse direction (statements ⇒ ΔS_tot ≥ 0) was asserted, not argued | two sentences: an engine beating Carnot plus a reversed Carnot cycle breaks the Clausius statement, so η ≤ 1 − T_cold/T_hot, which is ΔS_tot ≥ 0 |
| science S10 | accept | cold-isotherm label touched the curve | label moved below the curve (same as build B2) |
| numbers N1 | accept | double minus in P4.2(b) solution | new key s43-p2-dS-mag; "must gain 904 J/K", "290 K × 904 J/K" |
| numbers N2 | accept | 60% and 1.49 MJ are not cooling-water heat | root fix |
| numbers N3 | accept | mixed basis in the Clausius balance | root fix |
| numbers N4 | accept | ratio from rounded values gave 2.7; true 2.648 | s43-pl-rejx from full precision, three figures: 2.65 |
| numbers N5 | accept | double rounding (33% vs 32.4%; 1.60 vs 1.606) | hp-frac and hp-frac-gnd from unrounded limits (32%); ir-qT and ir-dS with a guard digit (4.157, 5.763) so the printed difference 1.61 checks; assert added |
| numbers N6 | accept | 1.36 and 1210 kJ overstate the two-figure COP; 0.439 × 890 ≠ 390 | p1-gas 0.4385 (four figures, as 3412/7781), heat 1.2 MJ, ratio 1.4; assert that the printed factors reproduce 390 kJ |
| numbers N7 | accept | local sig() had latent faults | replaced by shared registry.sig; no printed value changed through it |
| numbers N8 | accept | 50.0 + 7.8 = 57.8, printed 58 | s43-e3-qh to the tenths place |
| numbers N9 | accept | R printed with J/K, n hidden | solution writes 1.00 mol × 8.314 J/(K mol) × 500 K × 0.6931 (new key s43-e5-n) |
| numbers N10 | accept | "triples" typed by hand | "expands the gas by a factor of \val{s43-cy-r}" |
| style S1 | accept | second short paragraph opener | "The second law, which Section 4.1 stated as …, also has two classic statements …" |
| style S2 | accept | short announcing opener | "For a system that exchanges no heat, … the inequality reduces to dS ≥ 0 …" |
| style S3 | accept | dangling participle, 50-word sentence | rewritten with the S4/N3/P8 basis fix ("For the plant of Example …, suppose that …. Then") |
| style S4 | accept | 46-word sentence | split in two |
| style S5 | accept | 52-word sentence | split in two (with science S6) |
| style S6 | accept | 55-word nested sentence | split: "would create no energy, unlike …. It would, however, …" |
| style S7 | reject | 42 words is within "about 40"; the sentence reads cleanly | none |
| style S8 | reject | 42 words is within "about 40"; one sentence carries the two reasons announced just before | none |
| style S9 | accept | participle phrase led into the display without a clause | "…, we obtain" |
| style S10 | accept | dangling "Run backward" | "Applied to an engine run backward, the same reasoning …" |
| style S11 | accept | "its" reached back to the United States | "the nuclear plants …, and the gas-fired plants" |
| style S12 | accept | steam loop told twice | two sentences cut; reservoir identification kept, pointing to the loop described at the start |
| style S13 | accept | split "delivers … as work" | caption rewritten in the root fix ("turns 40% of the heat released by its coal, q_hot, into work") |
| style S14 | accept | "built so far" hedges a consequence of the second law | "No engine can do without this second arrow, and the Carnot cycle shows both why and how narrow it can be made." |
| style S15 | accept | "simply" on the avoid list | "cannot be put directly in contact" |
| style S16 | accept | "is easy to" | "The cycle of Figure 4.3 also puts a number on the cost of a temperature gap." |
| style S17 | accept | working substance already settled in the paragraph before | "used reversible steps between two reservoirs, so it may seem that a cleverer cycle could do better" |
| style S18 | accept | "to which to reject" | "no colder body to take up part of that heat" |
| style S19 | accept | "claims an engine" | "claims to have built an engine" |
| style S20 | accept | supercritical water does not boil | sentence removed (S12) |
| pedagogy P1 | accept | COP limits stated without algebra | entropy balance for the reversed cycle displayed; multiplier named as positive; two lines each for the two lower bounds on w; reciprocal step named |
| pedagogy P2 | accept | derivative stated in words with no step or Math note | general sentence replaced by the reason in words: the same 10 K is a larger fraction of the smaller temperature; the two computed limits carry the point |
| pedagogy P3 | accept | refrigerators and the freezer were used before they were defined | subsection "Refrigerators and heat pumps" (with the In practice box) moved, unchanged in wording, before "The second law in three forms"; the Clausius inequality now closes the section |
| pedagogy P4 | accept | reverse direction missing (same as science S9) | see science S9 |
| pedagogy P5 | accept | misconception box gave away the Example's answer | box now uses the 600 K / 300 K cycle of Figure 4.3 (50%) |
| pedagogy P6 | accept | steam loop told twice (same as style S12) | see style S12 |
| pedagogy P7 | accept | "the heat of its coal/fuel" suggests a fuel contains heat | "the heat released by (burning) its coal / their fuel" in the lead, the Example (question and answer) and the fleet sentence |
| pedagogy P8 | accept | coal-basis efficiency used as a steam-side split | root fix |
| pedagogy P9 | accept | solution skipped the power-of-a-power step | solution of E4.5(a) shows raising to the power C_V,m/R and inverting, citing Section 2.4 |
| pedagogy P10 | accept (partial) | the reciprocal-of-a-power step was unnamed | the Derivation names it ("replaces each ratio by its reciprocal and keeps the power"); the Math note stays before the box (a mathnote inside a derivation is untested in LaTeXML) |
| pedagogy P11 | accept | same as style S17 | see style S17 |
| pedagogy P12 | reject | the item drills one idea, stepping through one Carnot cycle, in guided parts; the counts (7 exercises, 2 problems) are in range | none |
| pedagogy P13 | accept (partial) | E4.1(b) had no single answer | (b) asks for the heat taken from the warm water and rejected to the cold water per joule of work (the solution already computes both); no new exercise added: the text's one-step expansion and E4.6 practice the inequality |
| pedagogy P14 | accept | too many numbers in the In practice box | the three entropy changes dropped; the second law is shown by the COP against its Carnot limit, the first law by the energy balance |
| build B1 | accept | double minus (same as numbers N1) | see numbers N1 |
| build B2 | accept | cold-isotherm label on the axis | y axis from −0.7 bar with ticks from 0, label at −0.05 bar, clear of curve and axis (rendered and checked) |
| build B3 | accept | leader crossed the hot isotherm | leader now enters the shaded area across its own upper boundary only (rendered and checked) |
| build B4 | accept | credits page lacked the plate | build_print.ps1 and build_html.ps1 now run make_credits.py; the plate appears in both editions (checked after the builds) |
| build B5 | accept | used_in printed a LaTeX label | "Section 4.3, Figure 4.2"; note added to recheck the number at the Chapter 4 merge |
| build B6 | accept | panel (a) mismatch (same root) | root fix |
| build B7 | accept | long description about 170 words | rewritten at about 125 words |
| build B8 | accept | alt text lacked the message | "Engraved plate from Carnot's 1824 book: a gas cylinder with a piston and two bodies, A hot and B cold, the engine he imagined." |
| build B9 | accept | Fig. 5 misdescribed (checked on the scan) | "Fig. 5 one with the piston in the upper part and a dashed line ef below it" |
| build B10 | accept | pink and blue fills outside the palette | reservoir boxes filled white, outlines unchanged |
| build B11 | accept | record silent on the missing US tag | note added to the image record |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| science | 10 | 0 | 0 |
| numbers | 10 | 0 | 0 |
| style | 18 | 2 | 0 |
| pedagogy | 13 | 1 | 0 |
| build | 11 | 0 | 0 |

## Open questions for the editor-in-chief (not flags; not decided here)

- Notation proposals from the writer note, for notation.md §9: T_hot, T_cold, q_hot, q_cold;
  η for efficiency (collision row with viscosity, Part II); COP upright with words for the device;
  T_sur; states 1–4 as subscripts.
- The plate's figure number in `registry/images.json` (Figure 4.2 in this sandbox) must be checked
  at the Chapter 4 merge.

## Checks after editing

- `python -I compute/ch04/ch04_03.py`: all asserts pass (two new: the guard-digit difference of the
  one-step expansion, and 0.4385 × 890 = 390 in P4.1).
- `build_figures.ps1`: all figures; `ch04_03_flows` PDF + SVG (27 text elements). Both Section 4.3
  figures rendered and inspected: the cold-isotherm label clears curve and axis, the net-work leader
  crosses only the shaded area's own boundary, panel (a) reads "burning coal" and "cooling water,
  air".
- `build_print.ps1`: no undefined references, no overfull boxes; veraPDF
  `PASS …\sandboxes\s43\book_print.pdf ua2`. The plate builds as Figure 4.2; the credits page lists
  "Section 4.3, Figure 4.2"; the P4.2 solution prints "must gain 904 J K−1" and "290 K × 904 J K−1".
- `build_html.ps1`: "Conversion complete: No obvious problems" (only the usual image-sizing
  warnings); credits page Chx2.html includes the plate.
- axe-core 4.14 (`audit_all.js`, FILTER `/^(Ch4\.S3|Ch4|Ch4\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`,
  own tab): 10 pages, 40 runs, 0 violations, no page wider than 320 px. axe.min.js removed.
- `prose_stats.py` (fixed version): words 4391 (target 4,000, band 3,200–4,800), median sentence 22,
  short sentences 2.7 per 1k, 1 short paragraph opener (the Your turn step), colons 0.2 per 1k,
  no short pairs. The writer's draft measured 4,245 with the fixed tool (style checker); the editor's
  additions (COP algebra, the reverse direction of the second-law statements) account for the rest.
