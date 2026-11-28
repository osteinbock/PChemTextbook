# Editor log: Section 15.3 Quantized vibration

Editor agent (claude-opus-5-5), sandbox `sandboxes/s153`, 2026-11-15, brief `work/prompts/editor_common_v4.md`
plus the orchestrator's root points. Files changed: `src/ch15_03.tex`, `src/ch15_03_practice.tex`,
`src/ch15_03_solutions.tex`, `compute/ch15/ch15_03.py` (and its outputs: `compute/out/ch15_03.tex`,
`figures/ch15_03_{levels,classical}.{pdf,svg,csv}`), and the `nuclides._note` in `registry/data.json`
(registry check N4, which the packet assigns to this editor).

## Root fixes (several checkers flagged the same cause)

| Root point | Flags | What changed |
| --- | --- | --- |
| "8 to 21" and "at least 8" against the table's 7.63 | N1, S2, P18 | `s153-tab-rmin` now sig(min, 2) = 7.6: "7.6 to 21 times larger"; the iodine solution says "at least 7.6 times" |
| "Only a few percent of the bond length" | S1, N2, ST3 | Now: 8.4% in HCl and 17% in H2 (the section's own values), yet the parabola gives HCl's zero-point energy to within 0.9% (Example 15.1) |
| Harmonic values printed as measured | S3 | Lead: "Its harmonic frequency, the one that describes the bottom of its potential-energy well, is lower ... by 1.41" and "in the same harmonic description, about 7.7 kJ less"; the H2 sentence in the ladder subsection says "In this harmonic description" |
| Physics wording | S4, S5, S6, S7, P10 | Box levels "rise as n², and the gaps between neighbors widen as 2n + 1"; frequency "inversely proportional to the square root of that mass"; nitrogen "near room temperature"; continuity clause for the turning point; Hermite properties attributed to these polynomials (even/odd powers by v) |
| Repeats of 15.2, 15.1, 11.1 and within the section | P1, P2, P3, P4, P15, ST4, ST7, ST8, ST14, ST17, ST19 | Curvature argument cut to a citation of 15.2 plus the continuity clause (display dropped); uncertainty argument replaced by "for the reason Section 15.1 gave for the box"; everyday spring tied to 15.1's nitrogen in a flask, last two sentences trimmed; reduced-mass limits opened with the citation of 11.1; misconception reply cut to its new point; "moves fastest through the center" sentence deleted; parity paragraph merged after the Math note; "comes to resemble" sentence reworded; the Example's "describes the parabola" phrase reworded |
| Missing steps | P5, P6, P7, P8, P9, P11, P12 | Integral of k_f x by the power rule; the kinetic plus potential sum shown before m omega² -> k_f; r_e constant and the common denominator for mu; |psi0|² written out, reason for the substitution, limits on the integrals; even x even and odd x odd in the Math note; where 2/pi^(1/2) comes from; <x> written as an integral |
| Practice | P13, P14 | P15.2 (was P15.1) now predicts the harmonic wavenumber of D35Cl from HCl (2145 cm-1, factor 1.394, not 2^(1/2)); P15.5 (was P15.4) asks for the temperature at which k_BT equals one step for I2 (309 K) and O2 (2.27e3 K); new P15.1 on k_f = V'' for the argon Lennard-Jones pair (C0.4's curvature; 0.587 N m-1; zero-point energy 17% of the well depth). Registry: kinetics.collision_parameters.lennard_jones_svehla (Ar), species.Ar.molar_mass |
| Words | ST1, ST2, ST6, ST11, ST12, ST13 | block/mass and oscillate for weight and swing; serial comma and "reveals" in the lead; "used only in this box" deleted; Table caption "and for D2", note "from nuclide masses"; the two broken sentences rewritten |
| Numbers | N3-N9 | Vibration range read from the registry; HCl masses printed at six figures (1.00783, 34.9689 u, which give 0.9796 u); CO v = 1 turning point 8.25 pm; "per unit of y"; "7.7 kJ less"; k_B from const(); 1H at one precision (1.00783 u) throughout 15.3 |
| Build | B1-B6 | Labels on the box's first text line; Figure 15.2(b) y axis to 0.48 with ticks to 0.4, "(b)" above the 0.4 tick; v = 15 curve 1.2 pt, "forbidden" 8 pt; italic v in all figure labels; CSV at step 0.1 in y, center row "0.0" |

## One row per flag

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | "a few percent" contradicts the section's 8.4-17% | Sentence states 8.4% (HCl) and 17% (H2), with HCl's 0.9% anharmonic difference as support |
| S2 | accept | 7.63 printed beside "8" | rmin at two figures (7.6), text and solution |
| S3 | accept | Lead and H2 sentence printed harmonic values as facts | Labeled as harmonic in both places; the measured 1.389 and 7.5 not added (the last subsection compares harmonic with harmonic) |
| S4 | accept | Levels rise as n², gaps as 2n + 1 | Box sentence rewritten |
| S5 | accept | Ambiguous scaling | "inversely proportional to the square root of that mass" |
| S6 | accept | 2.3 shows N2 vibration taking up energy at higher T | "near room temperature" |
| S7 | accept | psi is not zero at the turning point; continuity needed | Continuity clause added (with P1) |
| N1 | accept | "at least 8" false for O2 (7.63) | rmin = 7.6 |
| N2 | accept | Same as S1 | See S1 |
| N3 | accept | Hand-typed 10-100 fs | Read from materials.femtochemistry, asserted |
| N4 | accept | 1.008 and 34.97 give 0.9798 u | rm-mh, rm-mcl at six figures; assertion that the printed masses give the printed mu |
| N5 | accept | 8.24 against 8.25 pm | x1 from the full-precision turning point |
| N6 | accept | Density per unit of y | Text, C15.3(c) and its solution |
| N7 | accept | mole counted twice | "about 7.7 kJ less" |
| N8 | accept | k_B typed | From const("k_B") via sci(); exponent key added |
| N9 | accept (15.3 side) | 1H printed at 4 and 6 figures in 15.3 | 15.3 now prints 1.00783 u everywhere. 15.2 prints 1.0078 and 2.0141; six figures are needed here because HF's printed mu (0.9571) does not follow from 1.0078 u. Aligning 15.2 is for the chapter reader |
| ST1 | accept | weight/swing are odd for a mass on a spring | block, mass, oscillate (lines 13-207) |
| ST2 | accept | Missing serial comma; ladder does not give stiffness | "the ladder reveals the stiffness of every bond, an energy ..., and a stretch ..., and it resolves the puzzle of the two hydrogen molecules" |
| ST3 | accept | Same as S1 | See S1 |
| ST4 | accept | Said twice (also at the classical density) | Sentence deleted |
| ST5 | accept | Empty short sentence | Merged into the definition of y |
| ST6 | accept | a is used outside the box | "used only in this box" deleted |
| ST7 | accept | Thin paragraph; even/odd used before defined | Math note first (examples y², y), alternation sentence after it, merged into the parity paragraph |
| ST8 | accept | First and last sentences said the same | "oscillates about the classical one" |
| ST9 | accept | Within-section promises | "as the numbers below show" sentence deleted; "as we show below" removed |
| ST10 | accept | Same as N6 | See N6 |
| ST11 | accept | D2 is not the most common form | Caption "and for D2"; note "from nuclide masses" |
| ST12 | accept | Clause attached to the section | "explains what Section 2.3 found, that its stiff bond ..." |
| ST13 | accept | Sentence did not parse | Split as suggested; "measured" added to the bond lengths |
| ST14 | accept | Reply repeated the text | Reply keeps one sentence of answer and the two new points, no repeated numbers |
| ST15 | accept | Long insertions | Line 159 and line 28 reworded as suggested |
| ST16 | accept | Split verb and complement | "so it leaves every step unchanged, and with the steps Einstein's account" |
| ST17 | accept | Repeats 15.1 | See P2 |
| ST18 | accept | "7 times" beside "3.7 times" | co-muratio at two figures, 7.0 |
| ST19 | accept | Odd construction; phrase repeated in the Example | "Among these constants is ..."; Example: "because the parabola is what our model describes" |
| ST20 | accept | Two short sentences in a row | Joined |
| ST21 | accept | "weaker" invites bond strength, which the reply does not address | "less stiff than that of H2" |
| ST22 | accept | Imperative in running text | "We place two atoms ..." |
| ST23 | accept | "therefore" drew on the wrong sentence | Center-of-mass sentence moved before the subtraction; "With this mass, ..." |
| ST24 | accept | Paragraph of eight sentences and three ideas | u defined at the top; new paragraph at "Because the center of mass stays put" |
| ST25 | accept | Unit with a slash | kg s-1 J-1 s-1 = kg s-2 J-1 = m-2, because J = kg m² s-2 |
| ST26 | accept (superseded) | The item was replaced under P13 | New item writes the masses as "the masses 2.01410 u for 2H and 34.9689 u for 35Cl" |
| P1 | accept | Re-teaches 15.2's curvature argument | Display dropped; one sentence cites 15.2, then the continuity clause (S7) |
| P2 | accept | Uncertainty argument is 15.1's | Clause citing 15.1 |
| P3 | accept | Everyday spring repeats 15.1's lesson uncited | Tied to 15.1's nitrogen in a flask; last two sentences trimmed |
| P4 | accept | Limits already in 11.1 | Opened with the citation of 11.1 |
| P5 | accept | Integration step missing | Power rule run in reverse, in the sentence |
| P6 | accept | Two steps merged | Intermediate sum displayed (aligned for 320 px) |
| P7 | accept | Reason for the acceleration and the algebra for mu missing | Both added in one sentence each |
| P8 | accept | |psi0|², reason for substitution and limits missing | All three added |
| P9 | accept | Products of two even or two odd missing | Added to the Math note |
| P10 | accept | False as a rule for all polynomials | Attributed to the Hermite polynomials (zero crossings; even or odd powers by v) |
| P11 | accept | Prefactor unexplained | "follows from the density pi^(-1/2) e^(-y²) per unit of y found above. The two tails are equal, so ..." |
| P12 | accept | <x> integral not written | Written once |
| P13 | accept | P15.1 and P15.4 asked for printed results | Replaced (D35Cl prediction; temperatures for I2 and O2) |
| P14 | accept | No item on k_f = V'' | New P15.1 on the argon pair, building on C0.4 |
| P15 | accept | Reply repeated the paragraphs above | See ST14 |
| P16 | accept | Height of the wavefunctions could be read as energy | Caption: "its height to an arbitrary scale" |
| P17 | accept | Lead reversed cause and effect | See ST2 ("reveals") |
| P18 | accept | Same as N1 | See N1 |
| P19 | accept | Same as N6 | See N6 |
| B1 | accept | Title alone at a column foot | \label on the box's first text line. In the current layout the box starts at the top of a column (printed page 7), so the cure is untested at a column foot |
| B2 | accept | Same as B1 | Same; Example 15.1 now starts at the top of printed page 9 |
| B3 | accept | "(b)" touched the 0.4 tick and the curves | y limit 0.48, ticks to 0.4, label at 0.452; rendered and checked |
| B4 | accept | Line and font below the spec | 1.2 pt; 8 pt; peaks still separate |
| B5 | accept | v upright in figure labels | "$v$" in mathtext with the Arial italic set |
| B6 | accept | Table sampled too coarsely; "-0.0" | Step 0.1 in y (145 rows, about seven per peak); integer stepping prints 0.0 |

## Counts

Science 7 accepted, 0 rejected, 0 deferred. Numbers 9 accepted (N9 on the 15.3 side; aligning 15.2 is
the chapter reader's), 0 rejected, 0 deferred. Style 26 accepted (ST26 superseded), 0 rejected, 0
deferred. Pedagogy 19 accepted, 0 rejected, 0 deferred. Build 6 accepted, 0 rejected, 0 deferred.

## Builds and checks (2026-11-15)

- `compute/ch15/ch15_03.py`: all assertions pass (new ones: printed HCl masses give 0.9796 u; D35Cl
  chain; I2 and O2 temperatures; argon chain; k_B exact from the registry). Both figures rendered and
  inspected. `si_comma_check.py`: 0 hits. All 235 `\val` keys used are defined.
- `build_print.ps1`: `PASS ...\sandboxes\s153\book_print.pdf ua2`; no undefined references; the two
  overfull boxes are the Chapter 19 and 20 opener stubs, as before. Derivation 15.1 and Example 15.1
  now open at the top of a column (printed pages 7 and 9). `column_gaps.py`: 0 columns over 10%.
- `build_html.ps1`: "Conversion complete: No obvious problems".
- axe (`audit_all.js`, FILTER `/^(Ch15\.S3|Ch15|Ch15\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages,
  76 runs, 0 violations; at 320 px only `Chx1.html` (front matter, known). `axe.min.js` removed.
- `prose_stats`: 3,712 words (target 4,000; range 3,200-4,800), median 19, 3.0 short sentences per
  1,000 words, 0 short paragraph openers, 0.3 colons per 1,000 words, 0 short pairs.

## Notes for the chapter reader

- The 1H and 2H masses: 15.3 prints 1.00783 and 2.01410 u; 15.2 prints 1.0078 and 2.0141 u (N9).
- P15.1 uses sigma and epsilon of the Lennard-Jones potential (notation.md §3, Part I symbols) in Part III,
  citing C0.4; no other symbol of the section meets them.
- No heading renamed. No forward pointer to another section (the Challenge reference in the text is
  within the section's own set).
