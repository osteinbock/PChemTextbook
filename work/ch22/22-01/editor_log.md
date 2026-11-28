# Editor log: Section 22.1 Absorbing and scattering light

Editor agent (claude-opus-5-5), 2026-11-15. Brief `work/prompts/part4_checks/22.1_editor.md` with
`editor_common_v4.md` and `writer_part4_2026-11-15.md`. Sandbox `sandboxes/s221`.

## Orchestrator's root points

| Point | What changed |
| --- | --- |
| Figure 22.2 from the measured spectrum | `species.C40H56.uv_vis_spectrum_hexane_photochemcad` (PhotochemCAD 041, 840 rows, full source, added by the 23.1 writer) copied unchanged from the s231 registry into the s221 registry with `registry_json.dump()` (the rest of the file byte-identical; the entry equals s231's, so a merge has no conflict). Figure 22.2 now plots the measured band scaled to Example 22.1's solution (every fourth row, 1 nm steps through the 450.99 nm maximum, to 550 nm; beyond that the file is baseline noise). Caption: "The band is the measured spectrum of β-carotene in hexane, scaled to the concentration of that solution." Long description, alt text and CSV rebuilt from the data; the Gaussian and `s221-fig2-fwhm` are gone. |
| Science S1–S5, S9 and the suggestions | See the science rows below. |
| Numbers | C22.3 denominator 3167.3; [Hb] for the total hemoglobin concentration; Table 22.1 ratio column at four figures. |
| Pedagogy | C22.1 moved from benzene to anthracene (the misconception keeps benzene); C22.2 replaced by an item on net absorption. |
| Build | Figure 2 A and L italic; B5 and B6 left (book-level). |

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Band area goes as wavenumber times \|μ_fi\|² | "measured by the area under its band …, is proportional to the wavenumber of the band times \|μ_fi\|²"; "Apart from a factor of its wavenumber, we can now see the strength of a line as the product of two factors"; misconception: the gap "enters the strength only through a factor of the wavenumber", strength "depends mainly on" the transition dipole and population |
| S2 | accept | 1/(2πτ) needs τ as the 1/e population time; 24.3 uses the amplitude time | Eq. 22.5 now "="; one sentence after it: τ is the 1/e time of the upper level's population, the amplitude falls in twice that time, so a width written with the amplitude's decay time carries π in place of 2π (no symbol T, which is temperature here) |
| S3 | accept | Doppler dominates only at low pressure | "Accordingly, in a gas at room temperature and low pressure the Doppler width usually dominates"; last sentence adds "at atmospheric pressure this collisional width is usually larger than the Doppler width" |
| S4 | accept | Two-photon 1s→2s exists | "a single photon cannot drive the jump from 1s to 2s" |
| S5 | accept | Interstellar CO line is seen in emission and contradicts the weak-microwave point | Two sentences on CO across the Galaxy removed from the misconception box |
| S6 | accept | 17.3 qualifies its rule the same way | "means no electric-dipole absorption, the kind that gives the ordinary strong bands"; P22.4 solution and Answer: "forbidden for a single photon" |
| S7 | accept | μ_fi sets the amplitude; factor −e omitted | "The transition dipole moment, which sets the amplitude of the oscillating dipole, is"; "is then −e times an integral of …" |
| S8 | accept | ν³ law holds relative to stimulated emission | "compared with stimulated emission, this rate grows with the cube of the frequency" |
| S9 | accept | Bare c is the speed of light | C22.3 and its solution: [Hb], "the sum of both forms" |
| N1 | accept | Printed result must follow from printed inputs | Script computes the denominator from the printed 2907.0 and −520.56: 3167.3 (s = 0.909 unchanged) |
| N2 | accept | Consistent precision in a column | Ratios at four figures: 0.01857, 10.35, 312.6 (from the printed step and k_BT/hc; the rotational one is checked at three figures against the unrounded inputs, 0.018564); text follows through the keys |
| N3 | accept | Alt text values typed in a string | Alt text built with an f-string from A_EX and the peak wavelength |
| N4 | accept | Inputs justify the three-figure answers | P22.1 prints 0.100, 1.00, 3.00 |
| N5 | accept | 11,158 over-precise | Answer line uses 1.116 × 10⁴; "which is 11,158" removed from the solution and its key dropped |
| N6 | accept | Same as S9 | [Hb] |
| St1 | accept | "hence"/"accordingly" should lead | Three changed: entry "hence differ", slice "is hence proportional", widths "Accordingly, in a gas …" |
| St2 | accept | Serial comma (style_guide §7) | Table 22.1 caption, lead, Figure 22.1 caption and alt text, "x, y, or z", P22.1, C22.1, P22.1 and C22.1 solutions |
| St3 | accept | Awkward | "equal for a single lower and a single upper state" |
| St4 | accept | Mechanical twin "which is \term" | "…incoming light; this is Rayleigh scattering. In Raman scattering a small part comes back shifted …" |
| St5 | accept | Announcing sentence | Merged: "Its physical origin also explains why …" |
| St6 | accept | I, I₀, L were defined in the derivation | "The quantity A is the absorbance, L is the path length, and ε is the molar absorption coefficient …" |
| St7 | accept | Repeats the Math note | Last sentence of the Example's student-question paragraph removed |
| St8 | accept | Permanent dipole said twice; three "For …" openers | Specific rule "in such a spectrum"; rotation sentence gives both rules with the one forward pointer to 22.2; CO's dipole after it; vibration sentence kept |
| St9 | accept | Hard to parse | "holds this share once for each of its states" |
| St10 | accept | Odd word | "one-dimensional form" |
| St11 | accept | Circular | "as the name says" removed; "Nitrogen fails the first test …" |
| St12 | accept | Antenna analogy slightly off | "much as a radio receives only the station it is tuned to. A molecule in a mixture of its initial and final states …" |
| St13 | accept | "times more" ambiguous | "times as strongly"; P22.6 solution and Answer "about 10 times as long" |
| St14 | accept | Key idea 38 words | "Light is absorbed or emitted only between two levels whose gap matches the photon and whose transition dipole is not zero; the Boltzmann population of the lower level sets how many molecules absorb." (33 words; meaning unchanged) |
| St15 | accept | Second idea in the conditions paragraph | New paragraph at "When two species absorb …" |
| St16 | accept | "of a gas" three times | Two sentences merged as suggested |
| St17 | accept | Same as S9 | [Hb] |
| P1 | accept | Log rule step skipped | ln I − ln I₀ = ln(I/I₀), then ln(1/y) = −ln y named before ln(I₀/I) |
| P2 | accept | Origin of the factor 2 hidden | One sentence: e^(−y) = 1/2 at y = ln 2, half-height points at ±(2k_BT ln2/m)^½, each shifts the line by ν̃v_x/c, the full width spans both |
| P3 | accept | 14.1 teaches the beat frequency | Cites Section 14.1; "each state carries its own time dependence" removed |
| P4 | accept | Math note lacked odd × odd = even | Added, with the rule for more factors |
| P5 | accept | C22.1's answer was printed in the box | C22.1 now uses anthracene in cyclohexane at 356.2 nm (registry, absorption only; four solutions 20.0–80.0 µmol/L, %T printed to two decimals so the fit returns 9700); the misconception keeps benzene |
| P6 | accept | C22.2 repeated P22.3; net absorption untrained | New C22.2 `chl-ch22-lig-net`: surviving fraction 1 − exp(−ΔE/k_BT) for CO's J = 0→1 line at 1500 K (0.00368, approximation 0.00369) and its fundamental at 298 K and 1500 K (0.872; the linear approximation fails), with Eq. 0.9 tested; no new temperatures (298 K, P22.3's 1500 K) |
| P7 | accept | Bare c; s collided with C22.1's slope s | [Hb]; C22.1's slope no longer has a symbol, so s is only the saturation |
| P8 | accept | Power of e to power of ten | "the Boltzmann factor exp(−312.6) is near 10⁻¹³⁶, since dividing the exponent by ln 10 turns a power of e into a power of ten (Eq. 0.3)" |
| P9 | reject | The packet asks for the Doppler width stated with one line of reason, not derived; P2's sentence already covers the step that matters | none |
| P10 | accept | Reason given was collisions | "because its rotational steps are small against k_BT and many levels above J = 1 are well filled" |
| P11 | accept | Same as St11 | as St11 |
| P12 | accept | Same as St8 | as St8 |
| P13 | accept | Same as St14 | as St14 |
| P14 | accept | Conversion step missing | "Since a liter is 10⁻³ m³ and a centimeter 10⁻² m, one such unit is 0.1 m² mol⁻¹" |
| B1 | accept | Latin quantity symbols italic | Figure 2: axis label, annotations A, L in mathtext italic (Arial italic); ε, λ stay Unicode |
| B2 | accept | Space before the slash | Slash term joined to the piece before it; 320 px audit shows no overflow |
| B3 | accept | Number split at × | P22.6's Doppler width set as one math group, `{…\times10^{…}}` |
| B4 | accept | Underfull line | P22.5 solution split at the equals sign |
| B5 | defer | Book-level TikZ font setup (orchestrator: leave) | none |
| B6 | defer | Opener stub, style-file owner (orchestrator: leave) | none |

## Counts

Science 9 accepted. Numbers 6 accepted. Style 17 accepted. Pedagogy 13 accepted, 1 rejected. Build 4
accepted, 2 deferred.

## Deferred questions for the editor-in-chief

- B5: Fira Math ν next to Heros h reads as "hv" in TikZ figures (book-wide figure font setup).
- B6: the chapter opener's Sections list is justified with wide gaps; set it ragged right in the style files.

## Notes

- No heading renamed (the five subsection headings are the packet's descriptive ones).
- Registry: one entry copied (above); nothing typed. Anthracene (`species.C14H10.uv_absorption_cyclohexane_photochemcad`)
  is used for its ε only; its vibronic peaks and emission are not touched.
- The sentence that collisional broadening exceeds the Doppler width at atmospheric pressure carries no number
  (no pressure-broadening coefficient in the registry).

## Checks after editing

- `compute/ch22/ch22_01.py` rerun (all asserts pass); `tools/si_comma_check.py`: 0 hits.
- `build_figures.ps1`; Figure 2 rendered and inspected (no overlaps).
- `build_print.ps1`: no undefined references; `PASS …\sandboxes\s221\book_print.pdf ua2`. Section still on
  pages 4–8 of the short book (PDF 10–14); `column_gaps.py --pages 10-15`: 0 columns over 10 percent.
- `build_html.ps1`: "Conversion complete: No obvious problems".
- Headless axe (`tools/axe/audit_all.js`, every page of the short book): 39 pages, 156 runs, 0 violations, 0 pages
  overflowing at 320 px; axe.min.js removed afterward.
- `prose_stats.py`: 3849 words, median sentence 19, 1 short opener (the table row, a false positive), 0.3 colons
  per 1,000 words, no short pairs.
