# Editor log: Section 13.4 Electrons as waves

Editor agent (claude-opus-5-5), 2026-11-14, prompt `work/prompts/editor_common_v4.md` plus the
orchestrator's root-cause points; sandbox `sandboxes/s134`. Files edited: `src/ch13_04.tex`,
`src/ch13_04_practice.tex`, `src/ch13_04_solutions.tex`, `compute/ch13/ch13_04.py` (and its outputs:
`compute/out/ch13_04.tex`, `figures/ch13_04_{buildup,slits}.{pdf,svg,csv}`). No registry entry, style
file, build script or other section touched.

## Root causes fixed once

- **Comma-grouped \val inside \SI** (N1–N4 = B1–B4): the four keys (8,048 eV; 1,000 µrad; 6,200 eV;
  2,400 eV) are now written `\val{key}~\si{unit}`; `si_comma_check.py` reports 0 hits. The two of
  them that sat inside math mode (8,048 and 6,200) are now in running text ("carries the energy
  hc/λ, 8,048 eV"; "37.6 eV divided by 6,200 eV is …"), because a comma in math prints "8, 048" in
  the PDF and splits the number in MathML (seen in the first rebuilds). The photon sentence now reads "8,048 eV … 63.4 eV, about 130 times smaller" ("times
  less" replaced).
- **Duality and complementarity** (science S5, style S19/S20, pedagogy P6/P15): rewritten once.
  Duality ties the particle description to the single whole dot and the wave description to the odds
  of each landing place (no stages of a journey, no switching). A new paragraph separates the second
  meaning of "particle", a definite path, and complementarity is defined without circularity: a
  definite path and the fringes are each shown by an arrangement of their own, and no single
  arrangement shows both. The which-slit argument is stated as what complementarity holds.
- **Figure 13.3** (P10, P11, S11, B6, B7): both curves now for the same running time; the one-slit
  curve is the expected count per bin (smooth), about 3,500 electrons in all, because one slit lets
  through half as many; labels have leaders to their curves; caption, long description and CSV match.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | single-molecule fluorescence shows molecules | "can therefore never resolve the atoms of a molecule" |
| science S2 | accept | the wave still limits through the aperture angle | "short enough in principle for an electron image to show single atoms" |
| science S3 | accept | the section's own slits are 5,600 wavelengths apart and give fringes | "why a crystal suited Davisson and Germer's experiment"; coarse gratings crowd beams "within tiny angles", "where they merge" dropped |
| science S4 | accept | λ = h/p grows without limit | limiting case rewritten |
| science S5 | accept | see root causes | duality and complementarity rewritten |
| science S6 | accept | Mercury's perihelion | "with no measurable trace of the wave" |
| science S7 | accept | the 20% counted only ±1,200 µrad | central-fringe share integrated over all angles (checked against the analytic total λ/2w): 18%, "of all the electrons, counted over every angle" |
| science S8 | accept | registry says "at the same time", nothing about de Broglie's wavelength | "At the same time, in Aberdeen, … reported in June 1927" |
| science S9 | accept | interpretation stated as fact | "Nothing in the pattern tells where …" |
| science S10 | accept | "not much wider than the wavelength" false; single opening is w, not d | spacing for fringes as far apart as the electrons': about 10⁻³⁰ m (script); angle λ/w with w defined |
| science S11 | accept | noisy histogram called smooth | one-slit curve now the expected (smooth) counts; description matches |
| numbers N1 | accept | 8,048 printed 8.048 | `\val~\si` |
| numbers N2 | accept | 1,000 printed 1.000 | `\val~\si` |
| numbers N3 | accept | 6,200 printed 6.200 | `\val~\si` |
| numbers N4 | accept | 2,400 printed 2.400 | `\val~\si` |
| numbers N5 | accept | 282.4 pm printed "280" | C13.1 wavelengths to three figures (73.2, 23.2, 282 pm), and the chosen 20 K printed 20.0 K so the inputs carry three figures |
| numbers N6 | accept | same as science S7 | 18% over all angles |
| numbers N7 | accept | 153.6 pm against 0.167 nm | electron wavelength printed as 167 pm (new key) |
| style S1 | accept | second forward pointer | "the form that the next chapter uses" removed |
| style S2 | accept | says the next sentence twice; odd wording | "tightly wound wave" sentence removed |
| style S3 | accept | = science S4 | as science S4 |
| style S4 | accept | "after 54 V" is lab shorthand | "Accelerated through 54 V, an electron …"; Math note likewise |
| style S5 | accept | teaser paragraph | ends "… it is the power of ten of the spacing of atoms" |
| style S6 | accept | comparisons in two units | 167 pm beside 153.6 pm; Quick example adds "or 50.1 pm" |
| style S7 | accept | empty definition; spacing, not size | diffraction defined by the array's spacing; electron diffraction defined as diffraction of an electron beam by the rows of atoms in a solid |
| style S8 | accept | journal and date read as a citation | "which they reported in June 1927" |
| style S9 | accept | two claims stitched | "…; Ernst Ruska, who built the first one, shared the Nobel Prize … for this work and for electron optics" |
| style S10 | accept | = science S1 | as science S1 |
| style S11 | accept | term not defined | "bright and dark bands, called fringes; the bright fringes appear where …" |
| style S12 | accept | "experiment carried out the experiment" | "In an experiment reported in 2013, electrons passed two slits one at a time, and every arrival was recorded." |
| style S13 | accept | digits for one and two; hand-typed words | words through new keys `s134-ds-rate-w`, `s134-ds-hours-w`, used in both places |
| style S14 | accept | noun chain | "as Figure 13.2 shows for arrivals computed with the parameters of this experiment" |
| style S15 | accept | = science S9 | as science S9 |
| style S16 | accept | speed and "1 s later" imply 6× the printed spacing (registry N2) | "about 1 s later" clause dropped; the authors' estimate kept |
| style S17 | accept | collimating slit unintroduced | "the narrow slit that shapes the beam" |
| style S18 | accept | evidence pointed to a Practice item | points to Eq. 13.5 |
| style S19 | accept | circular definition | see root causes |
| style S20 | accept | awkward phrase | rewritten away ("electrons whose slit is known") |
| style S21 | accept | restated 10⁻³³ | see science S10 |
| style S22 | accept | = science S10 (d vs w) | λ/w |
| style S23 | accept | = science S6 | as science S6 |
| style S24 | accept | "a value we choose for illustration" four times | "a chosen 10 kV", "(our choice)", "an illustrative choice"; the baseball speed keeps the packet's wording |
| style S25 | accept | "thus" outnumbers "hence" | "Size alone hence does not decide" (one "thus" also left with the rewritten paragraph) |
| style S26 | accept | grammar | "would show its wave character only at speeds so low that no ball could ever be seen to move" |
| style S27 | accept | a wave character has no size | "wavelength of whole atoms" |
| pedagogy P1 | accept | rounding up unexplained; product step unnamed | Math note cites 11.1's rule (mantissa above √10, about 3.2, rounds up; new key) and "multiplication adds exponents" |
| pedagogy P2 | accept | which angle is θ | two sentences: the dotted side and the face are each at right angles to the ray and the normal, so the angle at the right row is θ |
| pedagogy P3 | accept | skipped steps of Eq. 13.3 | v = p/mₑ substitution, multiply by 2mₑ, square root, each said |
| pedagogy P4 | accept | squaring behind the shortcut | "Squaring Eq. 13.3 gives λ² = (h²/2mₑe)/V, and the constants in parentheses come to …" |
| pedagogy P5 | accept | = style S1 | removed |
| pedagogy P6 | accept | stages read as switching | see root causes |
| pedagogy P7 | accept | = science S1 | as science S1 |
| pedagogy P8 | accept | repeats 13.2's nitrogen momentum | replaced by P13.2 `prc-ch13-mat-wavenumber`: an electron through a chosen 150 V, its momentum, k = p/ħ (62.7 nm⁻¹), λ = 2π/k = 0.100 nm against the Quick example's shortcut; full solution from the script |
| pedagogy P9 | accept (part) | no item used p = ħk | the replacement item trains p = ħk; no separate complementarity item (the set stays at six items and three challenges) |
| pedagogy P10 | accept | figure and argument disagreed | Figure 13.3 for the same running time (see root causes); text says "the same running time" |
| pedagogy P11 | accept | noise ripples read as fringes | expected (smooth) one-slit curve |
| pedagogy P12 | accept | 5 × 10⁻⁹ uncheckable | "differ by only θ²/6 of their value, the relative error found there, here 5 × 10⁻⁹" |
| pedagogy P13 | defer | Δs is 13.1's proposed symbol, not yet in notation.md | path difference stays in words; the chapter reader and the notation batch decide |
| pedagogy P14 | accept | fringe and grating undefined | fringe as in style S11; "a grating, a regular array of lines that scatters a wave into sharp beams" |
| pedagogy P15 | accept | circular "because" | stated as what complementarity holds |
| pedagogy P16 | accept | p/mₑ = v left to the reader | "which with p/mₑ = v is v/2c" |
| pedagogy P17 | accept | = style S17 | as style S17 |
| pedagogy P18 | reject | 154.06 pm is the same value as 13.1's 0.154 nm at more precision, and the four-figure photon energy needs it | none |
| build B1 | accept | = N1 | `\val~\si` |
| build B2 | accept | = N2 | `\val~\si` |
| build B3 | accept | = N3 | `\val~\si` |
| build B4 | accept | = N4 | `\val~\si` |
| build B5 | accept | dots clipped by the frames | vertical positions drawn from 0.16 to 0.93 of each strip (clear of the frame and the inward ticks); same seed, same angles |
| build B6 | accept | label away from its curve | both labels carry leaders: "both slits open" to the top of the first left fringe, "one slit closed" down a dark fringe to the dashed curve |
| build B7 | accept | "smooth" for a noisy histogram | the dashed curve is now the expected count, which is smooth |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| science | 11 | 0 | 0 |
| numbers | 7 | 0 | 0 |
| style | 27 | 0 | 0 |
| pedagogy | 16 | 1 | 1 |
| build | 7 | 0 | 0 |

**Deferred question:** P13, whether 13.4 adopts 13.1's proposed Δs for the path difference (notation
batch, chapter reader).

**Headings:** no rename (the five subsection headings are the packet's suggestions and are not
commercial headings).

**Left as is:** the Figure 13.2 caption and alt texts (still true); the Quick example is now six lines
(the squaring step the pedagogy flag asked for).

## Builds and checks (after editing)

- `python -I tools/si_comma_check.py sandboxes/s134`: 0 hits.
- `build_figures.ps1`, then `build_print.ps1`: no undefined references; veraPDF
  `PASS …\sandboxes\s134\book_print.pdf ua2` (the two overfull boxes are in the Chapter 19/20 stubs).
  Printed text checked: "8,048 eV", "1,000 µrad", "6,200 eV", "2,400 eV", "282 pm", "18%", "167 pm".
- `tools/column_gaps.py … --pages 9-13`: 0 columns with a gap over 10 percent.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch13.S4: 1 h1, 4 box titles, 0 leftovers.
- axe (`audit_all.js`, FILTER `/^(Ch13\.S4|Ch13|Ch13\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, own tab):
  19 pages, 76 runs, 0 violations; only Chx1.html (known front-matter case) wider than 320 px.
  `axe.min.js` removed.
- `prose_stats.py`: 3,189 words, median 20, 0 short openers, 2 colons (0.6 per 1k), no short pairs.
- Figures re-rendered and looked at (Figure 13.2 dots clear of frames and ticks; Figure 13.3 labels on
  their curves, leaders crossing no curve).
