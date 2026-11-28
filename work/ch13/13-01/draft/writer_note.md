# Writer note: Section 13.1 Waves: wavelength, frequency and speed

Writer agent (claude-opus-5-5), 2026-11-14, sandbox `sandboxes/s131`.

## Storyline (written before drafting)

- **Question:** How do a wave's wavelength, frequency and speed fit together, and how do we write a
  wave so that waves can be added and confined?
- **Answer:** A wave repeats every wavelength in space and every period in time, so it advances one
  wavelength per period, v = λν (c for all light in vacuum); written as y = A sin(kx − ωt) with
  k = 2π/λ and ω = 2πν it moves at ω/k; the spectroscopist counts the same wave as ν̃ = 1/λ in cm⁻¹;
  waves add, so they interfere by their path difference, and a wave held at both ends keeps only
  the wavelengths that fit, λ = 2L/n.
- **Entry:** an everyday observation, a buoy on a lake seen from a dock (chosen numbers: crests
  6.0 m apart, the buoy rises every 2.0 s), where both pictures are seen at once.
- **Steps (one subsection each):**
  1. *A snapshot and a history*: λ from the photograph, T and ν = 1/T from the buoy's record;
     y(x, t) read two ways (Math note 2), the snapshot as a sine (Math note 1); Figure 1.
  2. *One wavelength per period*: in one period a crest moves one wavelength, v = Δx/Δt = λ/T = λν;
     at fixed speed a shorter wavelength means a higher frequency; light: c = λν for every
     wavelength; Quick example (the sodium line's frequency).
  3. *Counting in radians*: k = 2π/λ and ω = 2πν (Math note 3); the traveling wave
     y = A sin(kx − ωt) and the crest that moves at ω/k = λν; why physicists use ω and k;
     Common misconception (ω and ν are not the same quantity in two units).
  4. *Wavelengths per centimeter*: ν̃ = 1/λ in cm⁻¹ (Math note 4), ν̃ = ν/c, kept apart from k = 2πν̃;
     Worked example (the cesium microwave, four quantities; Your turn: the He–Ne line).
  5. *Waves that add*: superposition; two sources in step, path difference nλ against (n + ½)λ;
     two waves traveling in opposite directions on a string held at both ends make a standing wave,
     λ = 2L/n, with fixed nodes; Figure 2.
  6. *One speed for all light*: the electromagnetic spectrum from FM radio to Cu Kα1, all at c;
     Figure 3.

The packet's six steps put superposition, interference and standing waves into one step; I kept
that, so standing waves are the second half of "Waves that add" rather than a seventh subsection.

## Files

- `sandboxes/s131/src/ch13_01.tex`, `ch13_01_practice.tex` (7 practice items, 3 challenges),
  `ch13_01_solutions.tex`
- `sandboxes/s131/compute/ch13/ch13_01.py` → `compute/out/ch13_01.tex`; figures
  `figures/ch13_01_snaphist.{pdf,svg,csv}`, `ch13_01_standing.{pdf,svg}` (schematic plot, no CSV),
  `ch13_01_spectrum.{pdf,svg,csv}`
- `sandboxes/s131/registry/data.json`: one entry added (below)

## Builds and checks

- `build_figures.ps1`, then `build_print.ps1`: no undefined references, no missing characters in my
  files; veraPDF `PASS ...\sandboxes\s131\book_print.pdf ua2`. The only overfull boxes are in the
  stub openers of Chapters 19 and 20 (not mine). Section 13.1 runs from printed page 3 to the middle
  of page 6 (about 3.7 pages with its three figures).
- `column_gaps.py --pages 9-13` (PDF pages of the section and its practice page): 0 columns with a
  gap over 10 percent.
- `prose_stats.py`: 2,854 words, median sentence 20 words, 0 short paragraph openers, 1.8 colons per
  1,000 words, no short pairs; "hence" once, "notice"/"very"/"really" never; no sentence over 40
  words (checked by script).
- `build_html.ps1`: "Conversion complete: No obvious problems" (image-size warnings only). MathML
  writes ν̃ as an accent over ν (8 occurrences); rad s⁻¹ and cm⁻¹ are upright units.
- Every figure rendered and inspected (labels clear of curves after two rounds of fixes).
- **axe audit not run.** From 22:07 to about 22:30 the browser pane refused every `tabs_create`
  ("tab cap reached": nine tabs held by other agents), and the brief forbids using or closing another
  agent's tab. `axe.min.js` was copied into `html/` and removed again. The audit
  (`tools/axe/audit_all.js`, FILTER `/^(Ch13\.S1|Ch13|Ch13\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`,
  `http://localhost:8770/sandboxes/s131/html/index.html`) and the 320 px reflow check are still to
  do; the HTML from the build of 22:06 is current with the source.

## Words against the target

`prose_stats.py`: about 2,860 words of running text (Math notes and boxes included), against the
target of 3,200 (range 2,560–3,840). Below the target, inside the range. Reasons: the scope is
covered (every item of the outline row and packet §10), and the section already fills about 3.7
printed pages because its three figures are tall (Figure 1 has two stacked panels); padding the
text to 3,200 would push it past the four-page budget. I added material only where it teaches
(the history as the snapshot read backward, the angle at λ/4, λ/2 and λ, numbers for constructive
and destructive interference, the frequencies of the standing waves).

## Paragraph first sentences, in order

Lead: From a dock on a lake, a passing row of waves can be watched in two ways at once.
*A snapshot and a history*
- A photograph of the lake taken at one instant freezes the surface into a row of crests and troughs.
- The buoy, held in place by its anchor, records the other half of the story.
- The two pictures belong to one function, because the height of the surface depends both on where we look and on when.
- [Math note] A function of two variables can be read with one of them held fixed.
- For the wave of Figure 13.1, the photograph at t = 0 is a sine curve, y(x, 0) = A sin(2πx/λ).
- [Math note] The angle inside a sine is measured in radians whenever the sine describes a wave.
- Inside the sine, the angle 2πx/λ grows by 2π whenever x grows by one wavelength.
- The history at the buoy is the snapshot read backward.
*One wavelength per period*
- The speed of a wave is the distance a crest travels divided by the time it takes, v = Δx/Δt.
- A general rule follows when we watch the buoy for a single period. [→ v = λ/T = λν, Eq. 13.1]
- The relation v = λν of Eq. 13.1 can be read in two directions.
- Light is a wave in the electric and magnetic fields, and in vacuum it travels at the same speed c for every wavelength.
- [Quick example] The yellow light of a sodium lamp has a wavelength of 589.0 nm in air.
*Counting in radians*
- Inside the sine of the snapshot, the angle advances by 2π with every wavelength.
- In time, the angle must advance by 2π with every period.
- [Math note] The frequency ν counts cycles per second, and the angular frequency ω counts radians per second.
- With both counts in place, the whole wave is y(x, t) = A sin(kx − ωt).
- The sine also tells us how fast the wave moves.
- Physicists prefer ω and k to ν and λ because the sine takes them as they are.
- [Common misconception] It is tempting to think that ω and ν are the same quantity in two units.
*Wavelengths per centimeter*
- Spectroscopists count a wave in yet another way, by the number of wavelengths that fit into one centimeter.
- [Math note] A quantity in cm⁻¹ counts how many of something fit into one centimeter.
- The wavenumber is proportional to the frequency, because ν̃ = ν/c.
- The wavenumber and the angular wavenumber both count waves per length, but they are not the same quantity.
- [Worked example 13.1] The microwave that defines the second.
*Waves that add*
- Two waves that pass through the same place add their displacements.
- Two sources that move in step fix this pattern in space.
- Ripples of wavelength 2.0 cm, a value we choose, show both cases.
- A string held at both ends, as on a musical instrument, shows superposition in another form.
- Neighboring nodes are half a wavelength apart.
- Each allowed wavelength comes with its own frequency, fixed by the speed v at which waves travel along the string.
- The standing wave is itself a superposition, the sum of two traveling waves that move in opposite directions.
*One speed for all light*
- Visible light is a narrow slice of a family of waves that differ only in wavelength.
- The examples of this section fall into place along the scale.
- From the FM band to the copper line the wavelength shrinks by more than a factor of 10¹⁰, while the speed stays c.

**Share of words before the main result** (v = λν, Eq. 13.1, in the second subsection): about 30%
(lead and the snapshot-and-history subsection). The lead says by its fourth sentence where the
section goes (speed from the two pictures, light as a wave, waves added).

## Registry: value added (sandbox registry only)

- `materials.fm_broadcast_band_us.frequency_range_47cfr73201`: 88–108 MHz, exact (regulatory).
  Source: 47 CFR § 73.201, "The FM broadcast band consists of that portion of the radio frequency
  spectrum between 88 MHz and 108 MHz", read on 2026-11-14 at
  https://www.law.cornell.edu/cfr/text/47/73.201 (eCFR itself refused the automated request). Why:
  the registry had no radio-band example; the 4080 MHz of Penzias and Wilson (the packet's
  suggestion) is 7.35 cm, a microwave, two cesium wavelengths away, and would have made a misleading
  "radio" example; it is also 13.2's story. Written with `tools/registry_json.py dump()`; a diff
  against a copy taken before shows 14 added lines and no other change.

## Registry-check findings (work/ch13/flags_registry.json), handled in the script

- **N1 (air and vacuum)**: every frequency, wavenumber, ω and k of the sodium and He–Ne lines is
  printed to three figures. For sodium D2 the script takes the vacuum wavenumber from the ASD levels
  (`species.Na.energy_levels_asd`, 3p ²P₃/₂ − 3s = 16973.366 cm⁻¹) and asserts that the air-based and
  vacuum values agree at three figures (ν = 509 THz, ν̃ = 1.70 × 10⁴ cm⁻¹, k = 1.07 × 10⁷ m⁻¹). For
  He–Ne no vacuum value is stored; the script applies sodium's vacuum/air ratio (1.000277) as an
  estimate, in an assertion only, and asserts three-figure agreement for ν, ν̃, ω and k. The same
  ratio gives the "about 0.03%" that the Quick example and C13.3 print (computed, rounded to one
  figure). No photon energy is computed anywhere.
- **N8 (printed decimals)**: the script asserts the NIST-printed strings (5889.950, 6328.1646) and
  prints the lines to four figures with "in air" (589.0 nm, 632.8 nm). No ångström is printed.
- **N12 (region boundaries)**: not stored; I did not read the IUPAC glossary. Figure 13.3 names the
  regions in order without limits, and caption and text say so. Cu Kα1 is printed from its vacuum
  value (0.1540593 nm in P13.2, 0.154 nm elsewhere).
- N2–N7 and N9–N11 concern 13.2–13.4 only; no value of mine uses them.

## Decisions and deviations from the packet

- **Sodium in the text, He–Ne in Your turn.** The packet suggests the He–Ne line for the text's
  frequency and wavenumber numbers and the same line for Your turn. To keep Your turn from repeating
  the text, the text uses sodium D2 (Quick example: 509 THz; wavenumber 1.70 × 10⁴ cm⁻¹; k against
  ν̃), and Your turn asks for the four He–Ne quantities. Sodium therefore does not appear in the
  practice items (only C13.3 reuses its wavelength in a new setting).
- **Chosen numbers**, all said to be chosen in the text: the lake wave (λ = 6.0 m, T = 2.0 s,
  A = 0.20 m; consistent with deep-water waves, though no claim is made), the string (L = 0.60 m,
  wave speed 264 m s⁻¹), ripples of 2.0 cm. Practice: 100.0 MHz FM station (inside the sourced band),
  1715 cm⁻¹ infrared band, k = 4.00 m⁻¹ and ω = 10.0 rad s⁻¹, strings of 0.80 and 0.40 m, sound of
  0.50 m, ω = 2.00 × 10¹⁵ rad s⁻¹, dippers 2.00 m apart with λ = 0.800 m, the factor 1.50. No
  temperature appears anywhere (period T).
- **The degree sign**: one use, "a full turn of 360°" in Math note 1, as `\SI{…}{\degree}`,
  following Section 0.3's precedent (packet §4); 360 comes through `\val`.
- **Interference schematic**: none; the two-source case is told in words with numbers. A two-source
  TikZ schematic could be added if the editor wants one (it would push the section past four pages).
- **No wave equation**, no photon, no h, no double-slit geometry, no particle in a box. One forward
  pointer: "Light from two sources in step interferes in the same way, and so, as Section 13.4 shows,
  do electrons" (the packet's allowed pointer).
- **Section 11.3** is cited once: its chemical fronts annihilate, unlike superposing waves (its own
  last sentence draws that contrast).
- **Interactive**: none. The outline's traveling wave with sliders for λ and ν would sit beside
  Figure 13.1, which is its static equivalent (snapshot and history side by side, with the marked
  crest giving Δx/Δt).
- `\term{nodes}` is plural (it prints in the sentence); the index entry reads "nodes".
- Figure 13.3's top axis is labeled "Frequency/Hz" without the symbol: in Arial italic, ν is hard to
  tell from v.

## Notation used that is not yet in spec/notation.md (for the chapter batch, §9 format)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *T* | period of a wave (Section 13.1 only; no temperature appears there; from 13.2 on the period is 1/ν or words) | 13.1 | proposed |
| *v* | speed of a wave (as for molecular speeds in 1.2); *c* for light | 13.1 | proposed |
| *ω* | angular frequency 2πν, in rad s⁻¹ (outline decision 9) | 13.1 | proposed |
| *k* | angular wavenumber 2π/λ, in m⁻¹ (never meets the rate constant; the text says so once) | 13.1 | proposed |
| *y*(*x*, *t*) | displacement of a wave | 13.1 | proposed |
| *A* | amplitude (Helmholtz energy, pre-exponential factor and absorbance do not appear in Ch. 13) | 13.1 | proposed |
| *L* | length of a string held at both ends (as 15.1's box length) | 13.1 | proposed |
| *n* | counting integer (half-wavelengths on a string; wavelengths in a path difference), said each time | 13.1 | proposed |
| Δ*s*, *s*₁, *s*₂ | path difference and distances from two sources | 13.1 | proposed |

Δν_Cs follows Section 0.1. Notation collision noted, not resolved here: ° for angles (above).
