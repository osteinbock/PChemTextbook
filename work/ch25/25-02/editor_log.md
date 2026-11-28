# Editor log, Section 25.2 The molecular partition function

Editor, Part V wave, 2026-11-15, sandbox `sandboxes/s252`. Brief: `work/prompts/part5_checks/25.2_editor.md`
(common block `editor_common_v4.md`, Part V rules `writer_part5_2026-11-15.md`).

## Points fixed at the root (orchestrator's list)

- **Endless ladder** (science S1, S2; style S1): the lead now says "In the harmonic model every diatomic
  molecule has an endless ladder"; the misconception says "The harmonic ladder of nitrogen has infinitely
  many states". This agrees with 22.3 and with C25.2 (real ladders end).
- **Inversion by heating** (science S3; pedagogy P3; style S12): the conclusion is tied to chlorine, whose
  upper level has fewer states, and one sentence states the general rule, per state:
  (N1/g1)/(N0/g0) = e^(−Δε/kBT) stays below 1.
- **Chlorine-curve steps** (pedagogy P2; numbers N4): the steepest-climb clause is dropped from the text
  (it needs a derivative, 25.4's territory); the halfway mark keeps its step (second term 1, Boltzmann
  factor 1/2, x = ln 2, T = 1269.5 K/0.6931 = 1830 K, from printed values).
- **e^(−vx) = (e^(−x))^v** named with the rule for a power of a power, Section 0.2 (pedagogy P4).
- **P25.4** rebuilt (pedagogy P6): the old (a), Θ_V of O2, repeated `prc-ch15-osc-iodine`; now Θ_V is a
  first step of the solution, and the new (c) asks for q_V and the share in v = 0 in the 2100 K flame
  (1.512; 66.1%).
- **64.5% and 35.5%** now add to 100 (numbers N2, style S11).
- **Key idea** says what q grows toward (style S3): 30 words.
- **Iodine atom** taken out of the group of low-lying levels (science S4, style S19): "the chlorine atom
  of the previous subsection".
- **CO2 linear** (science S5): "Eq. 22.21 gives their number for a nonlinear molecule; a linear one has
  one more, Section 22.5" (3N − 6 not written, packet §4).
- **Table 1 wavenumbers** to two decimals as 22.3 prints them (numbers N1); the script asserts the five
  shared ones against `s223-tab-*-we` and computes every Θ_V from the printed wavenumber and 1.43878 K cm.
- **Oxygen's x** to three figures, 38.2 (numbers N3); its Boltzmann factor follows from 38.2
  (2.6 × 10⁻¹⁷) and the term is "about 5 × 10⁻¹⁷".
- **Figure 25.1(b) label** moved clear of the curve and the 2100 K line (numbers N9, pedagogy P10, build B1).
- **x values against Table 15.3**: the text says they are given to one more figure because q_V is wanted
  to four; the P25.4 solution says "to one more figure" (numbers N5).
- **Figure 25.2 axis** ends at 1.15 with ticks to 1.0; panel labels clear (build B2, style S23).

## Flags

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| science S1 | accept | The endless ladder is the harmonic model (22.3, C25.2) | Lead: "In the harmonic model every diatomic molecule has an endless ladder ..." |
| science S2 | accept | Same as S1 | Misconception: "The harmonic ladder of nitrogen has infinitely many states" |
| science S3 | accept | No-inversion-by-heating holds per level only when g1 < g0 | Tied to chlorine; general rule stated per state |
| science S4 | accept | Iodine's gap is 36.7 kBT, not "within a few" | "the chlorine atom of the previous subsection belongs to the same group" |
| science S5 | accept | CO2 is linear; Eq. 22.21 is the nonlinear count | Clause: nonlinear count, a linear molecule has one more (22.5) |
| science S6 | accept | T_e is the gap between curve minima, not lowest levels | Your turn names the gap as the minima of the two potential curves, "taking that as the gap"; answer kept |
| science S7 | accept | Counting rule alone does not carry the product of sums | Two-mode expansion shown in one sentence (with P5, S10) |
| numbers N1 | accept | Shared wavenumbers must print as 22.3 does; 2359 → 3394 broke the chain | Two decimals; asserts against s223-tab-*-we; Θ_V from printed wavenumbers |
| numbers N2 | accept | 64.5 + 35 ≠ 100 | s252-i2-up-pct to three figures (35.5); assert they add to 100 |
| numbers N3 | accept | 38.24 had four figures from a three-figure input | x = 38.2; factor 2.6 × 10⁻¹⁷ from it; term "about 5 × 10⁻¹⁷"; asserts against the wavenumber route |
| numbers N4 | accept | Long description typed numbers and misplaced the steepest rise | All numbers from script variables; "rises most steeply near 635 K, passes 5 at 1830 K" |
| numbers N5 | accept | Reader sees 11.39 against Table 15.3's 11.4 | "given here to one more figure because q_V is wanted to four"; same clause in the P25.4 solution |
| numbers N6 | accept | Water's factor uses the fundamental, not ν̃e | "the bend, with its measured fundamental at 1595 cm⁻¹" |
| numbers N7 | accept | Stale comments only | Comments in ch25_02.py updated; no text change |
| numbers N8 | accept | Quantity-calculus form | Axis label "Atoms in the upper level/%" |
| numbers N9 | accept | Label crossed by the curve and the 2100 K line | Label in two lines above the axis, right of the dot (rendered and checked) |
| style S1 | accept | Duplicate of science S1, S2 | As science S1, S2 |
| style S2 | accept | Lead announced the plan | Lead paragraph 2 states what the sum is and does |
| style S3 | accept | Key idea did not say what q grows toward | "... counts the states it effectively reaches, growing with temperature from the ground degeneracy toward the total number of states" (30 words) |
| style S4 | accept | "simply" on the avoid list | Removed in all four places |
| style S5 | accept | Repeated the zero-of-energy step | Clause cut |
| style S6 | accept | Dangling participle | "With x = ε/kBT, the energy of a level ..." |
| style S7 | accept | "each lowest state" reads oddly | "each state of the lowest level ... as those of the lowest level" |
| style S8 | accept | "share the atoms" odd | "close enough together that a flame puts many atoms in the upper one" |
| style S9 | accept | "every molecule reaches excited levels" misreads | Text: "all seven molecules have a noticeable share above v = 0"; caption reworded (with P8) |
| style S10 | accept | "is one factor" dropped "product"; double "then" | "is accordingly the product of one factor ..."; first "then" removed |
| style S11 | accept | Duplicate of numbers N2 | As N2 |
| style S12 | accept | Subject split from verb | Resolved by the S3 rewrite |
| style S13 | accept | Four comma pieces | "the sum that C13.4 used for the oscillator's mean energy (Eq. 13.9), now with a name" |
| style S14 | accept | "accordingly" four times | Kept two; "It consists of"; "and so it changes" |
| style S15 | accept | Third sentence restated the first | "The total runs over every state of the molecule, one term per state:" |
| style S16 | accept | "Between the limits" twice; claim holds at every T | "At every temperature q is at least g0 ..." |
| style S17 | accept | Roundabout | "Oxygen tests the rule, because its ground state is not a single state." |
| style S18 | accept | "state" four times | "...; when that ground state is also a Σ state, it is nondegenerate and q_E = 1" |
| style S19 | accept | Duplicate of science S4 | As S4 |
| style S20 | accept | "Ladders narrow" ambiguous | "In a real molecule the steps shrink as v rises" |
| style S21 | accept | Box named by type | "the flame of Example 25.1" |
| style S22 | accept | Axis label form; "4: the ground level" unclear | "/%"; "4: ground-level states" |
| style S23 | accept | Duplicate of build B2 | As B2 |
| style S24 | accept | Awkward | "although a molecule always has at least its lowest state to be in" |
| pedagogy P1 | accept | Iodine's terms used before they are derived | Term-by-term list dropped; the paragraph now reads 1/q = 1/1.550 as the 64.5% of the lead |
| pedagogy P2 | accept | Two results without steps | Steepest clause dropped; halfway mark shown (x = ln 2, 1830 K) |
| pedagogy P3 | accept | Duplicate of science S3 | As S3 |
| pedagogy P4 | accept | Exponent rule not named | "e^(−vx) = (e^(−x))^v, by the rule for a power of a power (Section 0.2)" |
| pedagogy P5 | accept | Product of sums not shown | Two-mode expansion in one sentence, 4.1 still cited |
| pedagogy P6 | accept | P25.4(a) repeated prc-ch15-osc-iodine | Θ_V moved into the solution as a step; new (c): q_V and v = 0 share at 2100 K |
| pedagogy P7 | accept | Asking for degeneracies only copied the text | Part (a) dropped; the solution still states g0 and g1; parts relettered |
| pedagogy P8 | accept | "Not far above" gave no scale; only iodine uses appreciably more than one state | Caption: "At 298 K only iodine, whose vibrational temperature is close to room temperature, uses appreciably more than one vibrational state ..." |
| pedagogy P9 | accept (in part) | The derivative step was unnamed | Clause "with the derivative of −1/T equal to 1/T²"; the numerical recheck not added (no flag-level need) |
| pedagogy P10 | accept | Duplicate of numbers N9 | As N9 |
| build B1 | accept | Label crossed by the curve and a reference line | As N9 |
| build B2 | accept | 1.2 tick on a fraction axis touched the panel labels | ylim 0–1.15, ticks 0–1.0; long description updated from the script |

Counts: science 7 accepted; numbers 9 accepted; style 24 accepted; pedagogy 10 accepted (P9 in part);
build 2 accepted. None rejected, none deferred.

No heading renamed (the five subsection titles are plain and not commercial).
Forward pointers: one, to Section 25.3 (closely spaced levels), unchanged.

## Builds and checks (after editing)

- `compute/ch25/ch25_02.py`: 218 values, every assertion passes (new: 64.5 + 35.5 = 100; 1/q = 64.5%;
  Table 1 wavenumbers against `s223-tab-*-we`; Θ_V from printed wavenumbers; O2 x = 38.2 against the
  wavenumber route; T = 1269.5 K/0.6931 = 1830 K; P25.4(c)). Unused keys `s252-rd-*` and `s252-cl-steep`
  removed. Both figures rendered at 300 dpi and inspected: Figure 25.1(b) label clear of the curve and
  the 2100 K line; Figure 25.2 axis to 1.15, ticks to 1.0, panel labels clear.
- `tools/si_comma_check.py`: 0 siunitx hits (the one plain-math hit is in Chapter 1).
- `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`; no undefined references; Table 25.1 fits its
  column. `tools/column_gaps.py --pages 13-17`: 0 columns with a gap over 10 percent.
- `build_html.ps1`: "Conversion complete: No obvious problems". Headless axe (`audit_s252.js`, 24 pages,
  96 runs): 0 violations, no page wider than 320 px; `axe.min.js` removed afterward.
- `tools/prose_stats.py`: 2,866 words, median 19, short openers 1 ("That number is the partition
  function.", within the one allowed), colons 0.7 per 1,000.
