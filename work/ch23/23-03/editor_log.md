# Editor log: Section 23.3 Lasers and photochemistry

Editor agent (claude-opus-5-5), 2026-11-15. Brief `work/prompts/part4_checks/23.3_editor.md` with
`editor_common_v4.md` and `writer_part4_2026-11-15.md`. Sandbox `sandboxes/s233`. Files changed:
`src/ch23_03.tex`, `src/ch23_03_practice.tex`, `src/ch23_03_solutions.tex`,
`compute/ch23/ch23_03.py`, `figures/src/ch23_03_schemes.tex` (and the rebuilt figures and
`compute/out/ch23_03.tex`). No registry entry added or changed. No heading renamed; the section
title is kept (style S22).

## Science

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 (error) | accept | The registry's source (Kim, Tauber, Mathies 2001) has the twist complete in about 200 fs, before the molecule relaxes; the Kasha analogy said the opposite | Vision paragraph: "The twist does not wait for the excited molecule to relax, as the emission of Kasha's rule does (23.2), but rather is complete within about 200 fs, while the molecule still carries the photon's extra vibrational energy"; the small red-side drop "probably a sign of it". 200 fs parsed by the script from the registry entry's `derive` field (assert), not typed |
| S2 | accept | Mode spacing is not the width of the output | Monochromaticity paragraph rewritten (with pedagogy P1, P9, style S11): spacing c/2L = 5.00e8 Hz kept as the spacing; neon line Doppler width at 298 K computed with 22.1's formula (1.3e9 Hz, 2.6 spacings), so only two or three allowed frequencies lase; each far narrower than the spacing; a shorter cavity or a filter leaves one. The fraction 1.05e-6 is no longer printed |
| S3 | accept | Caption called the 1 → 0 step nonradiative; text says He–Ne's lower level empties by emission | Caption and TikZ comment: "wavy arrows fast steps that feed no laser light" |
| S4 | accept | Actinometry needs equal absorbed shares | "When both solutions absorb essentially all of it, ..." |
| S5 | accept | Factor of 2 in the odd-oxygen balance | Step 4 "removes an oxygen atom and an ozone molecule together, while step 1 makes two oxygen atoms. The amount of ozone settles where steps 1 and 4 run at the same rate" |
| S6 | accept | Femtosecond pulses are not a stored inversion | Pulse paragraph: the stored-inversion switch is for nanosecond pulses; femtosecond pulses "made by another technique" |
| S7 | accept | Rate law assumes a uniform solution | C23.2: "A stirred solution of rhodopsin"; solution says the stirred solution stays uniform |

## Numbers

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | Shared value prints as 18.4 prints it | Worked example lamp line 253.65 nm (new key `s233-hg-air`, same key and rounding as 18.4), used in the photon chain (result unchanged, 4.24e-8 mol); 253.7 nm kept for the cross-section's wavelength (In practice, P23.6) |
| N2 | accept | 500 nm supports three figures | `s233-rh-kJ` 239 kJ/mol (text, P23.5, its solution); 94% unchanged |
| N3 | accept | Long description must match the CSV | End values taken from the last row (0.090, 0.00090 at 500 µs); axis limits from the variables passed to set_ylim |
| N4 | accept | Extra digit must be said | "written here to four figures because the large exponent magnifies any rounding" (text), and the same in P23.1's solution |
| N5 | accept | Fourth figure unsupported | `s233-hg-kJ` 471 kJ/mol |
| N6 | accept | Formation enthalpies are tabulated at 298.15 K | New key `s233-Tstd` = 298.15 in P23.3 and its solution |
| N7 | accept | Units should cancel visibly | Units written in the absorbance chains of the Worked example and C23.2's solution |
| N8 | accept | Target ratio to three figures | P23.1 ratio 0.0100 |
| N9 | accept (partly) | Stale comment; local rounding | Comment 6.8e-31 corrected to 6.2e-31; the activation-energy value (the only f-string rounding of a non-exact computed value) is gone with P12; remaining f-string formats print exact values or values already rounded by sig(); 3.2's 0.1 kJ/mol rule kept |

## Style

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Serial comma | Three lists fixed |
| S2 | accept | Nine-sentence paragraph | Split at "When the lower laser level drains faster ..." |
| S3 | accept | "add how large" | "The first two equations give the size of the inversion. In the steady state ..." |
| S4 | accept | Undelivered promise | "What remains ..." deleted |
| S5 | accept | Misused "accordingly", repeat at the end | "Whatever its color, then, one absorbed photon switches one pigment molecule more often than not." |
| S6 | accept | Ozone example did not show its paragraph's claim | With pedagogy P3: "A yield below one need not mean wasted photons, however, because an excited molecule can also fall apart in more than one way." before the ozone yields |
| S7 | accept | The law does not let light through | "so by the Beer–Lambert law ... the layer lets through" |
| S8 | accept | Odd phrase | "Averaged over the globe, the ozone above each square centimeter of the Earth's surface ..." |
| S9 | accept | A bond is not turned into a form | "twists this bond and straightens the chain into the all-trans form" |
| S10 | accept | "times emptier", "times less" | Caption and alt text "holds 100 times fewer atoms"; P23.6 answer "the average column is about 20 times larger"; long description likewise |
| S11 | accept | Clause read backward | "the waves for which a whole number of half-wavelengths fits between them" |
| S12 | accept | Agentless passives | Merged with science S6: "a switch between the mirrors blocks the light ... When the switch opens, ..." |
| S13 | accept | Subject far from verb | "A primary quantum yield counts only the products ..." |
| S14 | accept | Long subject | P23.7 reordered |
| S15 | accept | Defined but not a term | `\term{chemical actinometer}` (bold, indexed) |
| S16 | accept | Repeats the lead's wording | "The Boltzmann populations of Section 22.1 rule an inversion out at equilibrium, because ..." |
| S17 | accept | "obvious", "answered" | "The simplest pump would be ..."; "emitted a burst" |
| S18 | accept (partly) | Fingerprint thin | "Inversion hence needs pumping"; "Sunlight hence supplies"; "we find that" in the two-level step; one "Notice that" guarding the four-level result. No further additions |
| S19 | accept | Key idea hard to parse | "..., an inversion that pumping through three or four levels achieves; ..." (32 words) |
| S20 | accept | Long description 182 words | Figure 1 long description trimmed to 150 words, every level and arrow kept |
| S21 | accept (partly) | Mathtext in labels | Curve labels without symbols ("upper laser level", "lower laser level"); the reference line labeled "lifetime of the upper level"; the caption now says solid = N2/N, dashed = N1/N and the dotted line marks t = 1/k21 (Arial has no Unicode subscript digits). The italic t of the axis label stays as in every book figure; "Fraction of all atoms" kept (a fraction has no unit) |
| S22 | reject | Title made of standard names (rule 4, 2026-11-15); the brief says keep | None |

## Pedagogy

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Spacing compared with 22.1's widths misleads | See science S2 (Doppler width against the spacing) |
| P2 | accept | Three-level reason only in a solution | Text: "The pump light still stimulates emission from the bands, but the bands empty so fast that it finds almost no ions there to send back down. Its color does not match the red line either, so it cannot empty the metastable level, and the two-level limit no longer applies." |
| P3 | accept | Ozone does not illustrate losses by emission or IC | See style S6 |
| P4 | accept | "ultraviolet" did not follow from the bond energy (P23.3 gives 1123 nm) | "step 3 could use photons of far longer wavelength (P23.3). It uses mainly the ultraviolet that O2 lets through, where ozone absorbs most strongly (the In practice box below)." |
| P5 | accept | P23.1(a), (c) printed in the text | P23.1 now uses the He–Ne line (1.959 eV, the text's value): (a) ratio 7.4e-34, (b) T for 0.0100, 4.94e3 K, (c) T for one half, 3.28e4 K, and what it says about pumping by heat |
| P6 | accept | P23.4 repeated the two-level derivation | Replaced by `prc-ch23-las-fourlevel` (Math skill): steady state of Eq. 23.1 with Figure 23.2's rate constants, N2/N = 0.091, N1/N = 9.1e-4, compared with the figure (asserted equal to the script's steady state) |
| P7 | accept | No item finds Φ from measured amounts | New `prc-ch23-las-measure`: stirred rhodopsin, absorbance 1.00, 5.00 µW at 500 nm for 60.0 s, 7.34e-10 mol isomerized (computed from the stored 0.65) → Φ = 0.650. Now 8 Practice items, 2 Challenges |
| P8 | accept | Rate form of Eq. 23.3 skipped | C23.2 solution: dn/dt = −Φq(1 − 10^−A), n = n0x, A = A0x, divide by n0 |
| P9 | accept | λ = 2L/n to ν = nc/2L skipped | See science S2 |
| P10 | accept | Cross-section named before defined | "computed by our script from measured absorption data" |
| P11 | accept | Bare n for the incident amount; units | The align now starts with Ptλ/N_Ahc, introduced as "the amount of photons that reaches the cell"; units in the absorbance (numbers N7) |
| P12 | accept | "slow" unsupported, Ea unused | "is slow" and the activation energy removed (key dropped) |
| P13 | accept | Same as style S4 | Sentence deleted |
| P14 | accept | "laser, slow" misread | Caption: "labeled slow because the upper laser level decays slowly on its own and so can fill" |
| P15 | accept | Log rule unnamed | P23.1 solution names ln(1/x) = −ln x |
| P16 | accept | Narrowed 23.2's term | "The quantum yield of Section 23.2 counts events per absorbed photon, emitted photons in the case of fluorescence. For a reaction the events are molecules changed, ..." |
| P17 | accept | Misconception quotes an unexplained phrase | "This light amplification by stimulated emission of radiation gives the laser its name." |

## Build

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | Rotated label touched level 1 | Panel (b) "pump" label moved to y = 1.75; rendered and checked |
| B2 | accept | "us" read as a word | CSV header "Time/µs", "Upper, N₂/N", "Lower, N₁/N" |
| B3 | defer (merged chapter) | Layout-dependent | In the current build the misconception breaks 4 + 6 lines (pages 12–13 of the short book), no lone line; recheck in the merged Chapter 23 build |
| B4 | accept | Stretched title | In practice title "What the ozone layer lets through" (one line in print) |

## Counts

Science 7 accepted, 0 rejected, 0 deferred. Numbers 9 accepted. Style 21 accepted, 1 rejected
(S22). Pedagogy 17 accepted. Build 3 accepted, 1 deferred to the merged chapter build (B3).
No questions for the editor-in-chief.

## Checks after editing

- Compute script runs, all asserts pass; `si_comma_check.py`: 0 hits.
- `build_figures.ps1`: both figures rebuilt and inspected (Figure 1 label clear of level 1; Figure 2
  without mathtext in the labels).
- `build_print.ps1`: veraPDF PASS (PDF/UA-2), no undefined references; section on pages 11–14;
  `column_gaps.py` pages 11–15: 0 columns over 10 percent.
- `build_html.ps1` and the headless axe audit (`audit_s233.js`, Ch23.S3, Ch23, practice pages, back
  matter, index): 19 pages, 76 runs, 0 violations, no page wider than 320 px. `axe.min.js` removed.
- prose_stats: 3,087 words (target 3,200), median sentence 21, 5 short sentences (1.6 per 1,000), 0
  short openers, 1.0 colons per 1,000 (the two "short pairs" are the initials C. K. Asawa and I. J.
  D'Haenens).
