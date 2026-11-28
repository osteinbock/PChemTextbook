# Editor log: Section 13.1 Waves: wavelength, frequency and speed

Editor agent (claude-opus-5-5), 2026-11-14, sandbox `sandboxes/s131`, prompt `work/prompts/editor_common_v4.md`.
Files changed: `src/ch13_01.tex`, `src/ch13_01_practice.tex`, `src/ch13_01_solutions.tex`,
`compute/ch13/ch13_01.py` (and its outputs: `compute/out/ch13_01.tex`, `figures/ch13_01_*`).
No heading renamed (none is near a commercial heading). Storyline unchanged; the standing-wave algebra
moved up to follow the first standing-wave paragraph (style S8).

## Science

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | speed on a string depends on mass per unit length | "the tension and the mass per unit length of the string" |
| S2 | accept | "radio" at 15 cm made the cesium stem read as a boundary | Figure 13.3 redrawn: region names on a row under the stems, "microwave" centered at 1 cm under the cesium stem, "radio" at about 3 m under the FM stems |
| S3 | accept | cancellation and doubling need equal amplitudes | general rule says "waves of equal amplitude cancel"; ripple example says "nearly still", "nearly twice" |
| S4 | accept | sodium's yellow light is a doublet | Quick example: "a close pair of lines, and the stronger has a wavelength of 589.0 nm in air" (D2 is the 1000-intensity line) |
| S5 | accept | interaction with matter does change across the spectrum | "rather than by any change in the waves themselves" |
| S6 | accept | a traveling wave is defined by its moving pattern | "A wave whose pattern moves along, as this one does" |
| S7 | accept | a period is a time | "half a cycle each second" |
| S8 | accept | caption mislabeled defined, measured, conventional and computed values | caption: FM band and cesium frequency defined, line wavelengths measured, visible limits a convention, other axis computed |
| S9 | accept | in kx − ωt the angle falls with time | "the angle must change by 2π"; "the angle per second"; a reason for the minus sign added (pedagogy P4) |
| S10 | accept | 943 nm came from the rounded frequency | P13.8(b) computes λ = 2πc/ω = 942 nm; P13.2(b) now takes the inverse wavelength ratio of the printed 589.0 nm and 0.1541 nm, 3.82 × 10³ (agrees with the vacuum values) |

## Numbers

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | 3.1/1.0 does not give 3.0 | prints ω/k = (2π × 0.50 Hz)/(2π/6.0 m) = 6.0 m × 0.50 Hz = 3.0 m s⁻¹ |
| N2 | accept | typed numbers in alt text and long descriptions | Figure 13.2 strings built from L_STR; Figure 13.1 axis ranges from the plotted limits; Figure 13.3 axis span and frequencies from SP_LIM; CSV header from XB |
| N3 | accept | trailing zeros read as significant | 3.82 × 10³, 5.59 × 10³, 5.5 × 10⁴, 1.43 × 10⁴ and 2.63 × 10⁴ cm⁻¹ in scientific notation; string length chosen as 0.600 m so 220, 440 and 660 Hz carry three figures (wavelengths 1.20, 0.600, 0.400 m; C13.1 nodes 0.200, 0.400, 0.600 m) |
| N4 | accept | four-figure line wavelengths need "in air" | Figure 13.3 long description says "in air" for both lines |
| N5 | accept | the CSV table mixed units | headings "Wavelength, λ/m" and "Frequency, ν/Hz", every cell in those units in scientific notation |

## Style

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | serial comma rule | added in the lead, captions, Example, superposition, standing waves, C13.3, and the solutions (P13.6, C13.1, C13.2); section title left as approved |
| S2 | accept | repeated opener | "Counting in radians" opens on the factor 2π/λ |
| S3 | accept | "fit into one centimeter" three times | Math note 4 now says only what is new (reciprocal units convert opposite to lengths) |
| S4 | accept | "so that many" misreads | sentence rewritten with the nm-to-cm conversion (pedagogy P1) |
| S5 | accept | "upstream" suggests a current | "behind it, at smaller x"; "a wavelength farther back"; one clause that the water only rises and falls |
| S6 | accept | missing verb | split into two sentences |
| S7 | accept | same as science S7 | "half a cycle" |
| S8 | accept | superposition of the standing wave said twice | paragraph now opens "Adding the two traveling waves shows why the nodes stay put" and follows the first standing-wave paragraph |
| S9 | accept | eleven numbers in four sentences | spectrum paragraph trimmed to four numbers; visible frequencies dropped (in the figure and its table) |
| S10 | accept | "spans more than 10¹⁰" | "spans a factor of more than 10¹⁰" |
| S11 | accept | two "and"s in one list | (e) and (f) as separate questions |
| S12 | accept | long insertion | "The same distance separates any two points at the same stage of the pattern, such as …" |
| S13 | accept | long appositive | sentence rewritten in the chain-rule passage (pedagogy P2) |
| S14 | accept | repeats the previous paragraph | sentence deleted |
| S15 | accept | n defined twice | "where" clause removed |
| S16 | accept | "dipper" hard to picture in a pond | "rods" in the text; C13.2 keeps dippers in a ripple tank |
| S17 | accept | "about" hedges a chosen value | removed |
| S18 | accept | vague | "because they enter the sine directly" |
| S19 | accept | nv/2L misreads | ν = v/λ = v/(2L/n) = nv/(2L) |
| S20 | accept | "times shorter" | "its wavelength shorter by the same factor" |
| S21 | accept | n′ not in notation | said in words |
| S22 | accept | alt text lacked the message | "… span a factor of more than 10¹⁰" (exponent from the script) |

## Pedagogy

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | unshown nm-to-cm step; wavenumber printed four times | conversion shown (1 nm = 10⁻⁷ cm, λ = 5.890 × 10⁻⁵ cm); 1.70 × 10⁴ cm⁻¹ printed once; ν/c "gives the same wavenumber"; k computed from λ in m |
| P2 | accept | inner derivative −ω not shown, contrast not written | chain rule with du/dt = −ω, and the λ, T form giving −(2πA/T) cos(…) |
| P3 | accept | no item reads y(x, t) at fixed t and fixed x | new P13.5 (prc-ch13-wav-twoways) on the wave of P13.4: first crest at t = 0 (0.393 m) and first crest at x = 0.500 m (0.0429 s) |
| P4 | accept | minus sign unexplained | two sentences after Eq. 13.5: the history is the snapshot read backward |
| P5 | accept | box gave away Example 13.1's answers | box uses the sodium light above: 509 THz against 3.20 × 10¹⁵ rad s⁻¹ |
| P6 | accept | division by a fraction | written out (style S19) |
| P7 | accept | "on their way up" in a snapshot | described by shape ("climbs through the calm level, read from left to right") |
| P8 | accept | "upstream"; 1.0 s unexplained | "behind"; the trough-to-crest half period gives 1.0 s |
| P9 | accept | fencepost | "the 10th crest after it … has timed 10 periods, 20 s" |
| P10 | defer | an interference schematic is optional in the packet; every schematic needs a human editor's review, and the section already runs three lines past four printed pages | none; question for the editor-in-chief |
| P11 | accept | the spectrum gave chemists no reason to care | one sentence: NMR, rotation, vibrations, electrons, crystal structures (qualitative, no pointers) |
| P12 | accept (part) | brief: chemistry where it costs little | P13.7 now a He–Ne beam in an infrared spectrometer's interferometer (316.4, 949.2, 632.8 nm, in air); string and cord items kept |

## Build

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | 320 px reflow | "= 3.26 cm" on its own aligned line |
| B2 | accept | 320 px reflow | identity split at the equals sign |
| B3 | accept | 320 px reflow | chain split at each equals sign (also P13.8(b)'s new chain) |
| B4 | accept | clipped node dots | clip_on=False |
| B5 | accept | same as numbers N2 | strings from L_STR |
| B6 | accept | 7.1 pt labels | Figure 13.3 labels at 8 pt (prints at about 8.4 pt); Kα₁ with subscript |
| B7 | accept | 1.3× scaling | Figure 13.2 saved 240 pt wide (prints at 1.03×) |
| B8 | accept | merged markers | long description: one square for the FM pair, one circle for both lines |
| B9 | accept | "-0.000" cells | rounded value + 0.0 |
| B10 | accept | Kα1 subscript | K$\alpha_1$ in the figure, Kα₁ in long description and CSV |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| science | 10 | 0 | 0 |
| numbers | 5 | 0 | 0 |
| style | 22 | 0 | 0 |
| pedagogy | 11 | 0 | 1 |
| build | 10 | 0 | 0 |

## Deferred to the editor-in-chief

- P10: add a one-column schematic of two in-step sources (circular crests, one point of each kind with
  s₁ and s₂)? It would teach the argument 13.4 builds on, but it is a schematic for human review and
  adds about a quarter page to a section already at four pages.
- Carried from the writer note: the notation batch (T, v, ω, k, y, A, L, n, Δs) and the degree sign
  used for 360° under Section 0.3's precedent.

## Checks after editing

- `compute/ch13/ch13_01.py` reruns with all assertions passing; every `\val` key used is defined.
- `build_figures.ps1`, `build_print.ps1`: veraPDF `PASS …\sandboxes\s131\book_print.pdf ua2`. Overfull
  boxes only in the Chapter 19 stub opener (not this section). Section runs from printed page 3 to the
  top three lines of page 7; `column_gaps.py --pages 10-13`: 0 columns with a gap over 10 percent.
- Figures rendered and inspected: Figure 13.2 node dots whole, saved 240 pt wide (prints at 1.03×);
  Figure 13.3 labels 8 pt, region names under their examples, no overlaps.
- `build_html.ps1`: "Conversion complete: No obvious problems". axe-core (audit_all.js, FILTER
  `/^(Ch13\.S1|Ch13|Ch13\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages, 76 runs, 0 violations;
  320 px overflow only on Chx1.html (front matter, known), so B1–B3 are fixed.
- `prose_stats.py`: 2,989 words (target 3,200, range 2,560–3,840), median sentence 20 words,
  0 short paragraph openers, 1.7 colons per 1,000 words, no short pairs.
