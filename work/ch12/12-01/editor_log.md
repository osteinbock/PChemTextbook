# Editor log: Section 12.1 Fluxes driven by gradients in gases

Editor, 2026-11-13 (night). Sandbox `sandboxes/s121`. Prompt: `work/prompts/editor_common_v4.md` plus the
orchestrator's points to fix at the root. Files edited: `src/ch12_01.tex`, `src/ch12_01_practice.tex`,
`src/ch12_01_solutions.tex`, `compute/ch12/ch12_01.py` (and the figures and CSV it writes).

## Root fixes (several checkers flagged the same cause)

| Point | What changed |
| --- | --- |
| Thermal diffusivity (science S1, numbers N10, pedagogy P12; style S5, S15) | The name is dropped. The paragraph now says that κM/(ρC_V,m) measures how fast the energy the molecules carry evens out, the counterpart of η/ρ; "kinematic viscosity" (correct as named) is now a `\term`. The paragraph no longer says twice what the ratios compare and uses "spread" once. |
| Which factor sets the conductivity differences (science S2) | Tested in the script with κ ∝ v_mean C_V,m/σ (Svehla diameters, C_V,m as Section 2.3 prints them). Helium against nitrogen: mass 2.65 (mean speed), size 2.22 (cross-section), heat capacity 0.599, product 3.52 against the measured 6.0; mass is the larger factor, so the checker's "size is the larger factor" is not adopted. Argon against nitrogen: heat capacity 0.599 counts most, mass 0.837, size 1.15 the other way (asserted in the script). Lead: argon mainly because each atom carries less energy per kelvin, helium mainly because its atoms are light and small (2.65 times as fast). Former line 184: the three helium factors and their product. In practice box: argon's size factor 1.15 replaces "so this reasoning is approximate". |
| Steeper than T^½ (science S3) | New paragraph after Figure 12.2: attractions draw slow molecules into collisions at low temperature, the effect fades as T rises, the exponents follow the strength of the attractions (He < N2 < Ar; the script asserts that the order matches Svehla's well depths), and the curves of argon and nitrogen bend (argon's local slope 0.88 near 200 K, 0.71 near 700 K; helium's hardly changes, asserted). "Nearly straight" kept for the fit, now with the bend stated. |
| "less than 0.85%" (science S4, numbers N1, style S10) | "changes by only 0.85%". |
| "Many students" (style S1, build B2, science S10, pedagogy P7) | "Some students expect …". |
| 3R/2 and nitrogen's C_V,m (numbers N2) | One form each, as Section 2.3 prints them: 12.47 (`s121-cv-mono`) and 20.81 (`s121-cv-n2`, Shomate C_p,m at 298.15 K minus R, recomputed exactly as `ch02_03.py` does), in the In practice box, P12.8 (`n2ratio`) and the P12.6 solution (`hekappa`). P12.8 now cites Section 2.3; its ratio still prints 1.95. |
| Hand-typed k_B (numbers N3, science S11) | `kt300 = KB * 300.0` (registry). Nothing printed changes. |
| Mean free path 64.6 against 67.6 nm (numbers N5) | One sentence in the Method: the diameter is larger than Table 1.x's 0.370 nm, so λ comes out shorter than Section 1.2's 67.6 nm at 298 K (both recomputed from the registry as `ch01_02.py` does). |
| Weak-student steps (pedagogy P1–P6, P8, P9) | ρλ and (n/V)λ multiplied out in an `align*` with "p and k_BT cancel" and a sentence that neither η nor κ contains the pressure; Derivation: slab count, bracket subtraction as a display with (1/6)(−2) = −1/3, "Q changes by the gradient times the distance", the constant taken inside the derivative and both sides divided by N_A, and the chain-rule step said per kelvin and per meter and named. A third Math note (logarithm rules: a power law is a straight line on log-log axes) now comes before the exponents are quoted; the old sentence after the figure is removed. L and ΔT defined in the In practice box, with the gradient ΔT/L. "Lennard-Jones" replaced by one clause in plain words with a pointer to the potential of Figure 1.x (Section 1.3). |
| New Practice items (pedagogy P10) | P12.2 `prc-ch12-flx-drag` (Eq. 12.2: velocity gradient, F/A and F for a plate over nitrogen; laboratory viscometer, chosen values) and P12.4 `prc-ch12-flx-argoneta` (argon compressed from 1 to 50 bar: factors for n/V and λ, the model's η, and the 5.0% the reference value exceeds it). Eight Practice items and three Challenges now. |
| Build (B1, B3, B4/N8, B5/N9, B6, style S2) | Inline chains split after × or kept whole, never before "/" (In practice box, P12.1 and P12.7 solutions). Figure 12.1 alt text 140 characters (asserted ≤ 150 in the script); panel (a) axis "Amount of substance per volume, (n/V)/(mol L⁻¹)" on two lines, as in the caption, and the CSV header "(n/V)". Figure 12.2: horizontal axis 190–740 K, ticks at 200–700 K, labels outside the frame on the right; axis limits are variables used by both the axes and the long description, which now gives the data range. CSV of Figure 12.1: 0 bar row, then 1 bar (ratios 1.0000), then 5–50 bar. "Double-glazed" replaced (see S8). |
| P12.5 exponent x (style S9, pedagogy P11) | "multiplies … by 2 raised to the exponent"; no symbol. |
| Unsourced statements (science S8, S9) | The window: "Consider a double-pane window whose gap is filled with argon instead of air" (no factual claim about practice). P12.8 (`n2ratio`) explanation: kept as physical reasoning without attribution (it never named Eucken); no registry entry added; sentence split (style S8). |

## Flag decisions

### Science (11)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | κM/(ρC_V,m) is not the thermal diffusivity | name dropped; quantity described by what it measures |
| S2 | accept (own numbers) | mass + C_V,m alone do not explain helium; but mass, not size, is the larger factor for He, and C_V,m for Ar (script) | lead and former line 184 rewritten with script factors; In practice adds argon's size factor |
| S3 | accept | attractions also steepen the rise; exponents follow the well depths | new paragraph with argon's falling local slope |
| S4 | accept | 0.851 > 0.85 | "only 0.85%" |
| S5 | accept | hard spheres spend no time in collision; the Derivation's assumption fails | "so the molecules are no longer small against the distance they travel between collisions, as the Derivation assumed" |
| S6 | accept | ¹⁵N₂ is slightly heavier, as the table note's mass argument implies | "only slightly heavier … very nearly the self-diffusion coefficient" (no number: no ¹⁵N₂ mass in the registry) |
| S7 | accept | a student checking with printed diameters sees a small spread | one clause in the C12.2 solution |
| S8 | accept (other fix) | no registry source; orchestrator's instruction | stated as a hypothetical window, no claim about practice |
| S9 | reject | no attribution in the text to drop; the explanation is the section's own physical reasoning and is correct (checker) | none beyond the sentence split (style S8) |
| S10 | accept | duplicate of style S1 | "Some students" |
| S11 | accept | duplicate of numbers N3 | registry k_B |

### Numbers (10)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | as science S4 | "only" |
| N2 | accept | one form per quantity | 12.47 and 20.81 as in Section 2.3, everywhere in the section |
| N3 | accept | hard rule 1 | `KB * 300.0` |
| N4 | accept | common block: the shared sig() | table, exponents, diameters, molar masses, atm/bar, 1 atm D values, gap now via sig(); printed values unchanged except helium's D (N7) and κ (0.1567, four figures like the other κ cell) |
| N5 | accept | reader comparison with 1.2 | one sentence in the Method, both values through `\val` |
| N6 | accept | helium's first ratio is not self-diffusion | "for argon and nitrogen (the helium value is for ³He in ⁴He)"; "nearly the same for each gas" removed |
| N7 | accept | ambiguous "except"; precision | note reworded (conversion applies to all; "self-diffusion, except for helium"); helium D 18.44 |
| N8 | accept | two slashes | axis label and CSV header with (n/V) |
| N9 | accept | axis described ≠ drawn | limits as variables; Figure 12.2 axis now to the data range |
| N10 | accept | duplicate of science S1 | as S1 |

### Style (18)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | rule of 2026-11-13 | "Some students" |
| S2 | accept | British usage | "double-pane" |
| S3 | accept | L undefined | "a gap of width L = …", ΔT named |
| S4 | accept | second forward pointer and an announcement | the two clauses cut; paragraph ends on "The missing factor comes from the simplifications of the Derivation." |
| S5 | accept | repetition, "spread" six times | paragraph rewritten (with S1) |
| S6 | accept | two ideas in one paragraph | the cross-section sentence joins the soft-repulsion paragraph; log-log reading moved into a Math note |
| S7 | accept | unclear subject | "At high density the viscosity rises by the few percent of Figure 12.1." |
| S8 | accept | 45-word sentence | split |
| S9 | accept | x is position | exponent in words |
| S10 | accept | duplicate of N1 | as N1 |
| S11 | accept | duplicate of N6 | as N6 |
| S12 | accept | ambiguous and clumsy | "Even without an assumed size, …"; "the argon diameter of the Your turn in Example 12.1" |
| S13 | accept | gapped triple | rephrased as suggested |
| S14 | accept | viscosity is a property, not a flux | Key idea: "viscous drag" |
| S15 | accept (partly) | new terms need \term | `\term{kinematic viscosity}`; the second name dropped (S1) |
| S16 | accept | voice connective | "therefore" → "hence" in the picture paragraph |
| S17 | accept | "loses heat" reads as stored heat | "transfers energy by radiation and by convection" |
| S18 | accept | vague attribution | "The flux is found to be proportional …" |

### Pedagogy (17)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | the key cancellation was asserted | multiplied out; pressure independence stated at once |
| P2 | accept | slab count hidden | two sentences with the slab's content and the division by Δt |
| P3 | accept | bracket subtraction skipped | display of the subtraction and (1/6)(−2) = −1/3 |
| P4 | accept | chain rule unnamed | per-kelvin and per-meter wording, rule named |
| P5 | accept | two invisible rules | constant inside the derivative; both sides divided by N_A |
| P6 | accept | log-log reading came after the exponents | Math note on logarithm rules before the exponents |
| P7 | accept | duplicate of style S1 | as S1 |
| P8 | accept | L undefined, step skipped | L, ΔT, gradient ΔT/L in the box |
| P9 | accept | Lennard-Jones not yet introduced | plain-words clause with Figure 1.x; the name removed |
| P10 | accept | Eq. 12.2 and the pressure result unpracticed | two new Practice items (drag, argon at 50 bar) |
| P11 | accept | duplicate of style S9 | as S9 |
| P12 | accept | duplicate of science S1 | as S1 |
| P13 | accept | table met before its ratios in HTML | table source moved under the "Two ratios" heading (print placement checked in the build) |
| P14 | accept | Eq. 12.2 has no minus sign | parenthesis: the momentum flux −η dv_x/dz rather than the force |
| P15 | accept | build on the picture of Section 1.3 | "the steep but not vertical wall of Figure 1.x" |
| P16 | accept | no helium η estimate shown | P12.6 (`hekappa`) solution now argues from helium's measured ratio 2.51 |
| P17 | accept | duplicate of style S14 | as S14 |

### Build (8)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | space before "/" | splits after × or none (box, P12.1 and P12.7 solutions) |
| B2 | accept | duplicate of style S1 | as S1 |
| B3 | accept | alt text 171 characters | 140 characters, asserted ≤ 150 |
| B4 | accept | two slashes; name differs from caption | two-line label as in the caption |
| B5 | accept | empty stretch of axis | axis to 740 K, labels outside the frame |
| B6 | accept | CSV row order and precision | 0, 1, 5–50 bar; 1.0000 |
| B7 | defer (orchestrator) | book-wide CSS (header wrapping, centered table note), nothing in the section | none |
| B8 | accept | as pedagogy P13 | table moved |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 10 | 1 | 0 |
| Numbers | 10 | 0 | 0 |
| Style | 18 | 0 | 0 |
| Pedagogy | 17 | 0 | 0 |
| Build | 7 | 0 | 1 |

## Other edits and notes

- Forward pointers: the one to "the next subsection" is cut (style S4); none remains to another section.
- No heading renamed (the style checker's title check found none near a commercial heading).
- Words (prose_stats): 3,408, against the target of 3,200 (2,560–3,840); median 18; short openers 0;
  colons 0.3 per 1,000; one "short pair" that is an artifact of a display.
- Notation: no new symbols beyond the writer's proposals (J_B, J_q, x, z, v_x, F/A, Q); the new items use
  only these. L (gap width) and ΔT in the In practice box are local, defined where used, as in the
  P12.7 solution.

## Builds and checks

- Compute script rerun; `build_figures.ps1`; both figures rendered and looked at (Figure 12.2 labels
  outside the frame, no overlaps).
- First round (2026-11-13, 23:2x–00:07): print PASS; HTML `Status:conversion:2` with four
  `Cannot find a node with xml:id` errors from inline pieces ending in `\times{}` (In practice box,
  P12.7 solution), and a 320 px overflow from the P12.1 solution's one-piece gradient. Fixed: the
  pieces now split before `\times` with the division in parentheses; the P12.1 gradient is an
  `align*`.
- Fix-up round (2026-11-14): `build_print.ps1`: veraPDF `PASS …\sandboxes\s121\book_print.pdf ua2`
  (216 pages), no undefined references, no overfull boxes; `column_gaps.py --pages 174-178`: 0
  columns over 10 percent. Table 12.1 floats to the top of page 178, beside the ratio discussion.
  HTML (scratch copy with `--timeout=2400`): "Conversion complete: No obvious problems", 0 errors.
- axe (audit_all.js logic, FILTER `/^(Ch12\.S1|Ch12|Ch12\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  17 pages, 68 runs, 0 violations. **Open:** `Chx1.Sx10.html` (Chapter 12 solutions) is 325 px wide
  at 320 px: the P12.1 solution's `align*` (fraction with "1.00 mol m⁻³ − 4.00 mol m⁻³" over
  "0.200 m") is 5 px too wide. Not rebuilt (the brief allows one fix-up round). Suggested fix for
  the merge: print the numerator as one computed value, for example
  `$\mathrm{d}c_\mathrm{B}/\mathrm{d}x$ ${}=(-\val{s121-p1-dc}\ \mathrm{mol\,m^{-3}})/\SI{\val{s121-p1-L}}{\metre}$`
  with `s121-p1-dc` = 3.00 from the script, after one sentence giving the change in concentration.
  `axe.min.js` removed afterward; browser tab closed.
- prose_stats (final): words 3,408, median 18, short openers 0, colons 0.3 per 1,000.
