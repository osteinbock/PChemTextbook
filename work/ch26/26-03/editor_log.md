# Editor log: Section 26.3 Equilibrium constants from partition functions

Editor agent (Claude Opus 5.5, `claude-opus-5-5`), 2026-11-15. Brief: `work/prompts/part5_checks/26.3_editor.md`
with `editor_common_v4.md` and `writer_part5_2026-11-15.md`. Sandbox `sandboxes/s263`. Files edited:
`src/ch26_03.tex`, `src/ch26_03_practice.tex`, `src/ch26_03_solutions.tex`, `compute/ch26/ch26_03.py` (and the
outputs it writes). No heading renamed. No registry entry changed.

## Root fixes named by the orchestrator (each fixed once; the flags that raised them are listed)

| Root point | Flags | What changed |
| --- | --- | --- |
| "−50.24 kJ/mol below the lowest level" | S3, N1, T1 | Now $G_\mathrm{m}^\circ-H_\mathrm{m}^\circ(0)=-50.24$ kJ mol⁻¹ as an equation |
| Opening overstates; "four numbers alone" omits the I-atom levels | T2, S4, G2 | "has become a mixture of molecules and atoms, with 53% split apart"; the list names "the mass and the electronic levels of an iodine atom", values in parentheses; Figure 1 caption opens "Spectroscopic constants and a dissociation energy predict …" |
| Only translation depends on p°, said four times | T5 | Sentence after Eq. Gm deleted; "only" dropped from the K paragraph ("enters K through the translational factors") |
| "about seven decades" typed by hand | N9, T17, S12 | "and since then"; the script's assert on the words removed |
| hcΔE₀/N_A k_B T dimensionally wrong | S1, S2, N2, G1 | Text: $\Delta E_0/RT$; P5 solution: $\Delta E_0/RT=(hc/k_\mathrm{B})(\Delta E_0/N_\mathrm{A}hc)/T$ with the same keys |
| Undefined ν̃ in the electronic factor; Λ not restated | S13, G3, G4 | $4+2\,\mathrm{e}^{-hc\Delta\tilde{\nu}/k_\mathrm{B}T}$ with Δν̃ = 7603 cm⁻¹ named (Example and P3 solution); Λ = h/(2πmk_BT)^{1/2} restated with Section 25.3 and the u-to-kg conversion; Θ_R written as (hc/k_B)B̃e |
| H2 rotational sum past the turnover | S6 | `qrot_ns` stops where F(J) stops rising; K(3000 K) now prints 4.00; the long description's end value (1.387, "just above ln 4") comes from the script, its wording chosen by the script |
| Figure 2 long description "stays near 0.06" | S5, N11, B2 | "falls from 0.105 at 150 kelvin to 0.060 at 298 kelvin and stays there" (script) |
| In practice first sentence drops the mass factors | S7 | "differs from its symmetry-number value by mass factors, which change little with temperature, and by a zero-point term …" |
| "vibration" label by the dotted curve | B1 | Moved below the zero line near 250 K, where the dash-dot line lies on zero and the dotted line is far lower; rendered and checked |
| Rotational constants printed to 4 figures | N4 | Printed with the registry digits (60.853, 45.655, 30.444 cm⁻¹); the factor 0.889 is computed from them and asserted |
| "4% lower" | N3 | `s263-we-gap` from the printed K and K_tab: 3% |
| Dry-ice 195 K typed | N5 | From `species.CO2.T_sublimation_1atm`, sig 3, asserted against `s42-sub-T`; K computed at the printed 195 |
| Earlier chapters' values not asserted | N6, N7 | Asserts against book/compute/out: H2 zero-point 2179.3 (`s191-zpe-cm`, from fx(ZPE,1); the text keeps two decimals because ΔE₀ is a small difference), hc/k_B (`s221-c2`), RT (`s53-RT0`), Cl formation enthalpy (`s223-cl-dhf`), argon S (`s44-tab-ar`); P2 now prints 154.8 and computes TS = 46.15, G = −39.95 from it |
| ¹⁸O fraction called atmospheric | N8 | C2: "Oxygen holds a fraction 0.00205 of ¹⁸O atoms (the representative value for terrestrial oxygen), and in a sample of O₂ …" |
| UCRL third quadrupole K | N15 | No change in the section: the s263 registry entry already stores 3.51; the 3.31 in `work/ch25/flags_registry.json` N4 is an OCR misread (record outside the section's files) |

## One row per flag

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | dimensional error | ΔE₀/RT (root fix) |
| S2 | accept | same in P5 solution | root fix |
| S3 | accept | double negative | root fix |
| S4 | accept | omits the factor-16 degeneracy | root fix (entry, caption) |
| S5 | accept | long description misstates the curve | root fix |
| S6 | accept | spurious levels past the turnover | root fix; K(3000 K) 4.00 |
| S7 | accept | contradicts the HD subsection | root fix |
| S8 | accept | rigid rotor matters as much | "the harmonic oscillator and the rigid rotor are only approximations"; "Most of the rest comes from the decrease of the rotational constant in the higher vibrational levels"; "about half of the gap" dropped (with printed 3% it no longer reads as half); the script now computes the B_v sum and asserts it removes more than half of what the anharmonic sum leaves |
| S9 | accept | K = 1 is not where dissociation sets in; at K = 1 the states pay for all of it | "show where the balance tips"; "pay for it" |
| S10 | accept | invisible error bar; uncaptioned zero line | caption: "A thin solid line marks zero. The open square is the mean of three measurements …, whose spread is smaller than the marker"; long description likewise |
| S11 | accept | the stored note says "most Earth-surface calcites", "many" calibrations | "Most calcite formed at Earth's surface does not reach this equilibrium, so its calibrations differ, although many change with temperature at nearly the same rate." |
| S12 | accept | same as N9 | root fix |
| S13 | accept | undefined ν̃ | root fix (Δν̃ named) |
| N1 | accept | double negative | root fix |
| N2 | accept | units | root fix |
| N3 | accept | printed results from printed inputs | root fix (3%) |
| N4 | accept | 0.888 from printed 4-figure constants | root fix |
| N5 | accept | hand-typed 195 | root fix |
| N6 | accept | missing asserts | root fix |
| N7 | accept | 154.846 vs Section 4.4's 154.8 | root fix (154.8 printed and asserted) |
| N8 | accept | source is terrestrial, not atmospheric | root fix |
| N9 | accept | hand-typed decades | root fix |
| N10 | accept | RT at 1000 K printed twice at different precision | text uses `s263-we-RT` (8.315); `s263-h-uvc` removed; script asserts the two RT keys agree |
| N11 | accept | as S5 | root fix |
| N12 | accept | negative zero in CSV | CSV writer maps −0.0000 to 0.0000 |
| N13 | accept | C1 ln K from the unrounded model | `s263-c1-ln` = ln of the Example's printed K (−5.751); ΔrG 47.82; ΔrS unchanged |
| N14 | reject | the values are correctly labeled measured; the checker asks for no hedge, and rule 3 forbids adding one | none |
| N15 | accept | the writer read 3.51 correctly | none in the section (see root table) |
| T1 | accept | double negative | root fix |
| T2 | accept | overstatement; hard-to-parse list | root fix |
| T3 | accept | "turns out" on the avoid list | "The Helmholtz energy is" |
| T4 | accept | anthropomorphism | "Rotation, vibration, and the electronic states do not depend on the size of the box" |
| T5 | accept | said four times | root fix |
| T6 | accept | dense CO paragraph | the reference conversion is now one aligned display (197.653 − 29.083 = 168.57), the G sentence is an equation (S3); the 1000 K comparison and differences kept |
| T7 | accept | Math note restated the paragraph | Math note ends at "cancels from any ratio of its populations" |
| T8 | accept | "It" referred to K | "The equilibrium constant balances the two, which is ΔrG° = ΔrH° − TΔrS° … read as states against energy" |
| T9 | accept | odd word | "nondegenerate, so its electronic factor is 1" |
| T10 | accept | ambiguous "it", odd verb | "The Boltzmann factor of the bond energy, …, still wins at this temperature, but it falls steeply as the temperature drops and grows steeply as it rises" |
| T11 | accept | second forward pointer, an announcement | sentence ends at "nearly constant reaction enthalpy" |
| T12 | accept | two short sentences in a row | "Only the masses of the nuclei differ, and yet the equilibrium constant is far from 1" |
| T13 | accept | paragraph jumped back and forth, said the fade twice | rewritten in order: zero-point term fades and K climbs (Figure 2), then vibration toward the classical ratio, then the cancellation with its reason (G9), then room temperature; the limit sentences moved into the Quick example (G6) |
| T14 | reject | the registry note (UCRL-52391) says the mixtures were equilibrated at ambient temperature and analyzed at 25.4 °C; the text follows the source, and the suggested wording would claim more | none |
| T15 | accept | dangling "minus its vibration" | "The two atoms therefore carry 3/2 RT … more than the molecule does without its vibrational energy" |
| T16 | accept | intensifier; vague caves | "In calcite from two cave pools, which grew slowly enough to stay close to equilibrium with its water" |
| T17 | accept | hand-typed number | root fix |
| T18 | accept | "accordingly" five times, "hence" never | one "accordingly" became "hence" (K paragraph), one dropped (van 't Hoff paragraph); three remain |
| T19 | reject | optional voice suggestion; the current sentence is plain and correct, and the proposed wording is awkward | none |
| G1 | accept | dimensional error | root fix |
| G2 | accept | omits the degeneracy | root fix |
| G3 | accept | undefined ν̃ | root fix |
| G4 | accept | Λ formula missing | root fix |
| G5 | accept | conversion in words only | conversion shown as one aligned display (with T6) |
| G6 | accept | Quick example repeated the paragraph | the paragraph no longer states the limit; the Quick example carries it, with the product 1.193 × 0.889 × 0.943 = 1.000 and ΔrS° = R ln 4 |
| G7 | accept | P6 (b) asked for what the text prints | (b) now: "If q_V were instead counted from the bottom of the well, which energy, D0 or De, would belong in ΔE0, and would K change?"; solution: De, K unchanged (the factor 0.857 of part (a) cancels) |
| G8 | accept (in part) | the dβ/dT step was missing | clause "because the mean energy is −d ln q/dβ (Section 25.4) and dβ/dT = −1/k_BT²"; no extra display (the sum is stated in the next sentence) |
| G9 | accept | the cancellation had no reason; factor vs term | reason sentence (each atom's momentum factor is set by its own mass, the same atoms on both sides); "the vibrational factor is still 1" |
| G10 | accept (in part) | the subtraction was not written out | display now shows (2 × 1890.26 − 2179.27 − 1546.49) cm⁻¹ = 54.76 cm⁻¹; no two-number concavity illustration (it would need hand-typed numbers) |
| G11 | accept | H from Q never written | "the enthalpy of the gas is H = −(∂ln Q/∂β)_V + Nk_BT" |
| G12 | accept | Nk_B = nR not said | "Dividing G by n, since Nk_B = nR, gives …" |
| G13 | accept | second question answered in the text | P5 (b) now asks the HD fraction of an equilibrated equimolar H2/D2 mixture at 500 K; new keys `s263-p5-rK`, `s263-p5-xi` (0.488); solution with the extent of reaction |
| G14 | accept | the missing Cl2 value | "(Cl2(g) is chlorine's reference state)" |
| G15 | reject | optional coverage; the set already has six items and two challenges, and the p° dependence is used in the text's Δν_g paragraph | none |
| G16 | accept | same as T11 | T11 fix |
| G17 | accept | same as T3, T4 | T3, T4 fixes |
| B1 | accept | label next to the wrong curve | root fix |
| B2 | accept | same as S5 | root fix |
| B3 | accept | same as N12 | N12 fix |
| B4 | accept | upright K; label name differs from caption | label "ln $K$ (sum)" (Arial mathtext italic); dotted curve labeled "zero-point term" |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science (S1–S13) | 13 | 0 | 0 |
| Numbers (N1–N15) | 14 | 1 (N14) | 0 |
| Style (T1–T19) | 17 | 2 (T14, T19) | 0 |
| Pedagogy (G1–G17) | 16 | 1 (G15) | 0 |
| Build (B1–B4) | 4 | 0 | 0 |

No deferred questions. For the orchestrator: the 3.31 in `work/ch25/flags_registry.json` N4 should read 3.51 (N15).

## Builds and checks

- `python -I compute/ch26/ch26_03.py`: all asserts pass, including the new ones against Sections 4.2, 4.4, 5.3, 19.1,
  22.1 and 22.3 and the B_v check behind the S8 sentence. Figure 2 rendered and inspected ("vibration" label clear of
  the dotted curve; "ln K (sum)" italic K; "zero-point term").
- `si_comma_check.py`: 0 siunitx hits (the one plain-math hit is in Section 1.1's solutions).
- `build_figures.ps1`, `build_print.ps1`: no undefined references, no overfull boxes; veraPDF **PASS** (PDF/UA-2).
  Section on PDF pages 14–18; `column_gaps.py --pages 14-18`: 0 columns with a gap over 10 percent.
- `build_html.ps1` and the headless axe audit (`audit_s263.js`, FILTER for Ch26.S3, Ch26, its Sx and Chx pages, idx):
  first run 0 violations but one 320 px overflow on Ch26.S3 (the new CO conversion display); the display was reset
  with the left side on its own line and the unit on its own line; final run 24 pages, 96 runs, **0 violations, no
  page wider than 320 px**. `axe.min.js` removed afterward.
- `prose_stats.py`: 3283 words (target 4000, lower edge 3200; no content was cut, the writer's note explains the
  length), median sentence 21 words, 0 short paragraph openers, 0.9 colons per 1,000 words, 0 short pairs.
