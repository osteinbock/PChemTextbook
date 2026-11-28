# Writer note: Section 13.2 Light comes in packets

Writer s132, 2026-11-14. Sandbox `sandboxes/s132` (short book, Part III). Files: `src/ch13_02.tex`,
`src/ch13_02_practice.tex`, `src/ch13_02_solutions.tex`, `compute/ch13/ch13_02.py` (writes
`compute/out/ch13_02.tex` and `figures/ch13_02_{classical,stars,cmb}.{pdf,svg,csv}`).

## Storyline (written before drafting; kept)

- **Question:** Why does a hot body glow with a color fixed by its temperature alone, and why does
  light free electrons from a metal only above a certain frequency, however bright it is?
- **Answer:** Light exchanges energy with matter only in packets of *hν*. Planck's steps starve the
  short waves that classical physics overfeeds, which gives a spectrum that peaks at
  *λ*<sub>max</sub> = *b*/*T* (stars, the cosmic background); Einstein's photons, each giving its
  whole packet to one electron, give *E*<sub>k,max</sub> = *hν* − *Φ*; each packet also carries
  momentum *h*/*λ*.
- **Entry (a puzzle with a number):** classical physics puts 0.53 J m⁻³ of visible light into a
  closed box at 300 K, 1.6 times what Planck's law gives for a box at the Sun's 5772 K, and an infinite
  energy in all; a room is dark. The second paragraph names the answer (packets of *hν*) and its two
  tests (the glow of hot bodies, electrons knocked out by light), so the reader knows the route by the
  end of the first printed page. (13.1 opens with an everyday observation, 13.3 with a number,
  13.4 with history; this one is a puzzle.)
- **Steps (one subsection each):**
  1. A prediction that runs away: blackbody and cavity; why the spectrum is universal (second law,
     Section 4.1); standing waves, the 1/λ⁴ count sketched; equipartition (its success for
     *C*<sub>*V*,m</sub> of a monatomic gas); the Rayleigh–Jeans law and its divergence.
  2. Energy in steps of *hν*: quanta, Boltzmann weights, the mean energy (Eq. 13.2), Math note 1 on the
     two limits, the Planck distribution (Eq. 13.3), Figure 13.1, the 0.7% of standing waves at 500 nm
     that hold even one quantum, history (1901, Nobel 1918).
  3. The peak moves with temperature: Wien's law (Eq. 13.4), why λ*T* scaling makes it simple, Math
     note 2 (numerical maximum, bisection), Derivation 13.1, the per-frequency peak (2.821, factor 1.76).
  4. Starlight and the cold glow of space: effective temperature, Table 13.1 and Figure 13.2 (three
     stars), the white Sun with a green peak, the cosmic microwave background and FIRAS (Figure 13.3),
     In practice (warm bodies in the infrared).
  5. Light that knocks out electrons: the observations, why a wave fails (including an illustrative
     8.1-hour wait), Einstein's photon, *E* = *hν* = *ħω* (Eq. 13.5), *E*<sub>k,max</sub> = *hν* − *Φ*
     (Eq. 13.6), Millikan's line, Worked example 13.1, a note on what his threshold is, the misconception.
  6. The momentum of a photon (Eq. 13.7), the He–Ne beam, a photon against a nitrogen molecule, *h*
     against *ħ*; the section closes on "the same packet, counted in cycles or in radians".

## Paragraph first sentences, in order

1. A closed box at room temperature is dark inside, yet the physics of the nineteenth century, applied
   with care, fills it with light.
2. The way out, found by Max Planck and carried further by Albert Einstein, is that light exchanges
   energy with matter only in packets of size *hν*.
3. A body that absorbs all the light that falls on it, at every wavelength, is a blackbody.
4. That the radiation in a cavity cannot depend on the walls follows from the second law.
5. Classical physics treats the radiation inside a cavity as a set of standing waves, each a pattern of
   the electric field that fits between the walls.
6. Classical physics also says how much energy each standing wave holds.
7. Multiplying the number of standing waves by the energy of each gives the Rayleigh–Jeans law.
8. Planck found the law that fits the measured spectra by assuming that the energy of an oscillator of
   frequency *ν* changes only in whole steps of *hν*.
9. In thermal equilibrium, the probability that a standing wave holds *n* steps is proportional to the
   Boltzmann factor.
10. (Math note 1) Writing *x* = *hν*/*k*<sub>B</sub>*T* for the size of a step in units of the thermal
    energy, we can read Eq. 13.2 as ⟨*E*⟩/*k*<sub>B</sub>*T* = *x*/(e<sup>*x*</sup> − 1).
11. Multiplying the number of standing waves by this mean energy gives the Planck distribution.
12. The two laws stand side by side in Figure 13.1, at the temperature of the Sun's surface.
13. At 300 K the steps of visible light are far larger still compared with *k*<sub>B</sub>*T*.
14. Every curve of the Planck distribution has a single peak, and its position moves with the
    temperature in the simplest possible way.
15. The reason for so simple a law lies in the exponent of Eq. 13.3, where the wavelength and the
    temperature appear only as the product λ*T*.
16. At the peak the slope of the curve is zero, as for the speed distribution of Section 1.2.
17. (Math note 2) A maximum of a smooth function lies where its derivative is zero.
18. (Derivation) We take the Planck distribution per unit wavelength at a fixed temperature and ask at
    which wavelength it is largest.
19. The spectrum can also be written per unit frequency, as an energy density *ρ*(*ν*, *T*).
20. Stars are not perfect blackbodies, and their spectra only roughly follow Planck's curve, but a
    star's color still tells its temperature.
21. The Sun's peak per unit wavelength, at 502.0 nm, lies in the green, yet sunlight is white.
22. The coldest blackbody we know is not a star at all but rather a faint glow that fills the whole sky.
23. Wien's law puts the peak of the background per unit wavelength at 1.06 mm, near one millimeter.
24. (In practice) At the normal body temperature of 37 °C (310 K), Wien's law puts the peak at 9.3 µm.
25. The second test of the packets comes from electrons that light frees from a metal, the
    photoelectric effect.
26. These observations contradict the picture of light as a wave.
27. In 1905 Einstein proposed that light itself consists of such packets.
28. Divided by *e*, Eq. 13.6 predicts a straight line.
29. (Worked example) On the graph of Millikan's sodium measurements, the stopping potential rises with
    frequency along a straight line.
30. Notice that 1.82 eV is the threshold that Millikan found for his own sodium surface in 1916, not a
    tabulated work function of sodium.
31. (Misconception) Some students expect brighter light to eject faster electrons, as a stronger wave
    hits harder.
32. A packet of light carries momentum as well as energy.
33. On the scale of molecules, too, a photon carries little momentum.
34. Two forms of the Planck constant appear from here on, and the book writes each where it belongs.

**Share of words before the main result.** The answer, "packets of *hν*", is stated in the second
paragraph, after about 120 words (3% of the section). Its first equation, the mean energy of an
oscillator (Eq. 13.2), comes at about 1,000 words (27%); the Planck distribution at about 1,150 (31%).

## Length

`prose_stats.py`: **3,670 words** of running text (it skips displays and figure captions; it counts
the table), median sentence 20 words, 0 short paragraph openers, 1 colon (0.3 per 1,000 words). The
three figure captions add about 290 words, so the section is about **3,960 words against the target of
4,000** (5 pages × 800). In print it fills pages 3–7 of the short book (4.4 pages, from the section
heading to the end of the last paragraph).

## Boxes and figures

Derivation 13.1 ("Where the glow peaks"), In practice ("Warm bodies glow in the infrared"), Worked
example 13.1 ("The Planck constant from Millikan's sodium"), Common misconception; two Math notes. No two
boxes of a type adjacent; the Worked example and the misconception are separated by a paragraph.
Table 13.1 (three stars). Figures 13.1 (classical against Planck at 5772 K), 13.2 (three stars, each
scaled to its own peak), 13.3 (FIRAS points against Planck's law per unit frequency at 2.725 K, scaled
to the curve's maximum, top axis in GHz). Each figure has alt text, a long description and a CSV, all
through `\val`. No historical image (packet: none for this section).

**Interactive (not added, per the rules):** a Planck curve with a temperature slider, the peak marked
and its wavelength read out, from 2.7 K to 12,000 K on a log wavelength axis. Static equivalent:
Figure 13.2 (with Table 13.1).

## Registry findings (work/ch13/flags_registry.json), handled in the compute script

- **N1** (air against vacuum): every photon energy, frequency, momentum and Wien temperature computed
  from a NIST air wavelength is printed to three figures, and `assert_air_safe()` checks that each
  printed value rounds the same when the wavelength is lengthened by 0.03 percent (the air–vacuum
  difference). The 0.03 percent enters only this check. This check caught one case: the sodium D2 line
  (589.0 nm) gives 2.11 eV from the air wavelength but 2.10 eV in vacuum, so P13.4 uses D1 (589.6 nm,
  2.10 eV either way). Line wavelengths printed to four figures are labeled "wavelength in air". P13.1
  asks for three figures and says why. No air–vacuum formula was added to the registry.
- **N3:** the background's peak is given as 1.06 mm per unit wavelength and 5.34 cm⁻¹ (160 GHz,
  1.87 mm) per unit frequency; the caption of Figure 13.3 names the distribution it plots. 5.45 cm⁻¹
  is never printed.
- **N4:** Figure 13.3 is linear, and the caption's "error bars smaller than the symbols" holds there
  (the script asserts σ/peak < 10⁻³ at every point). The text gives the departures from the curve
  as about 1 × 10⁻⁴ of the maximum near the peak and at most 1 × 10⁻³ (the last point, 21.33 cm⁻¹).
- **N5:** 1.82 eV and 683 nm are presented as "the threshold Millikan found for his sodium surface in
  1916", with a paragraph after the Worked example saying it is not a tabulated work function and that
  he corrected his line for a field of the apparatus (I did not give the 2.51 V: the sandbox registry
  entry still carries the old note that the contact potential was not read; the check settles it on
  p. 380, and the registry entry should be updated).
- **N6:** not used (the six lines are not listed). **N7:** the Wien constant is written *b* (proposed
  below). **N8:** wavelengths are formatted to the decimals NIST prints. **N9:** Betelgeuse 3600 K
  (2020) only; variability is not mentioned.
- N2, N10–N12 do not touch this section.

## Values

No registry entry was added. Every number comes from the registry or from a value I chose, each said
to be chosen in the text: 300 K (the dark box), 500 nm (the comparison at the Sun's temperature),
1.0 mW (the He–Ne beam), 1.0 mW m⁻² and a 0.10 nm square (the illustrative wait of a wave), 2700 K
(the filament of P13.2), 5.0 mW at 405 nm (P13.5), the arguments of Math note 1 and P13.6. Other
choices worth checking:

- Worked example: the Fig. 6 slope (4.124 × 10⁻¹⁵ V s) with today's exact *e* gives
  6.607 × 10⁻³⁴ J s, **0.29% below** today's *h*, computed from the printed four-figure values
  (6.607 and 6.626); from unrounded values it is 0.28%, as the registry derive says. Millikan's own
  adopted 6.569 × 10⁻²⁷ erg s is printed as 6.569 × 10⁻³⁴ J s, 0.86% low; his *e* is 0.61% low,
  computed with 1 C = 10*c* statC (exact).
- *hν*<sub>0</sub> = 1.82 eV uses today's *h* (4.136 × 10⁻¹⁵ eV s); Millikan's own slope would give
  1.81 eV.
- The force of the beam is computed as *P*/*c* (3.3 × 10⁻¹² N), not as photons per second times the
  momentum per photon, because the rounded 3.2 × 10¹⁵ × 1.05 × 10⁻²⁷ gives 3.4.
- Penzias and Wilson's 4080 MHz is read from the history entry's statement by the script.

## Notation used that is not in spec/notation.md (proposals for the chapter batch)

| Proposed | Meaning | Note |
| --- | --- | --- |
| *ρ*(*λ*, *T*) | spectral energy density per unit wavelength | *ρ*(*ν*, *T*) per unit frequency, said once to be a different function; *ρ* is the mass density only in Parts I–II |
| *b* | Wien constant, *λ*<sub>max</sub>*T* = *b* | CODATA's symbol; the per-frequency peak is written 2.821 *k*<sub>B</sub>*T*/*h* (no *b*′) |
| *λ*<sub>max</sub>, *ν*<sub>max</sub> | peak wavelength, peak frequency | upright max |
| *T*<sub>eff</sub> | effective temperature of a star | upright eff |
| *Φ* | work function | capital phi; *φ* is the fugacity coefficient and an angle |
| *ν*<sub>0</sub>, *λ*<sub>0</sub> | threshold frequency and wavelength | |
| *E*<sub>k,max</sub> | largest kinetic energy of the ejected electrons | upright k, max |
| *V*<sub>s</sub> | stopping potential | upright s |
| ⟨*E*⟩ | mean energy of an oscillator | angle brackets as in Section 1.2 |
| *ω* | angular frequency (13.1's form) | *k* (angular wavenumber) is named in words only |
| *x* | generic dimensionless ratio *hν*/*k*<sub>B</sub>*T* or *hc*/*λk*<sub>B</sub>*T* | only in the Math notes, the Derivation, the text right after it, and the practice items, each time said what it stands for |

## Unsure, or for the checkers

- The sketch of the 1/λ⁴ count (half-wavelengths along three edges, then a derivative) is a
  plausibility argument, not a derivation; the text says the full count is stated without derivation.
- The misconception ends with "two photons do not pool their energy on one electron in ordinary light".
  True for ordinary intensities (two-photon emission needs intense lasers); I kept the qualifier rather
  than explain multiphoton processes.
- The illustrative "8.1 hours" for a wave to deliver 1.82 eV to an atom-sized square uses chosen values;
  the text says no experiment, only that a packet needs no wait.
- History statements are limited to the registry entries (Planck 1901 and Nobel 1918 with its
  motivation quoted; Einstein 1905 and Nobel 1921 paraphrased; Millikan 1916; Penzias and Wilson 1965 and
  the 1978 prize; Mather and Smoot 2006). "Betelgeuse and Rigel are both in Orion" comes from the Rigel
  entry's derive note. Soot and the furnace opening as near-blackbodies, and infrared cameras, are stated
  as general knowledge without a source.
- Section 0.1's "energy comparable with a chemical bond" (a 1.96 eV photon is 189 kJ mol⁻¹) is a
  qualitative echo of Figure 0.1 without a new number.
- Only one forward pointer-like reference exists, to Example 13.1 inside this section; none to other
  sections.

## Builds (final, 2026-11-14)

- `compute/ch13/ch13_02.py` runs clean (all asserts pass); three figures rendered and looked at
  (labels moved twice in Figure 13.2 and once in Figure 13.3 to clear the curves).
- Print: `PASS ...\sandboxes\s132\book_print.pdf ua2`; no undefined references; the two overfull
  boxes in the log come from the Chapter 19 and 20 stub openers, not this section. The section is on
  PDF pages 9–13; `column_gaps.py --pages 9-13`: 0 columns over 10 percent.
- HTML: "Conversion complete: No obvious problems". Three displays (Planck distribution, the
  Derivation's last chain, the threshold wavelength in the Example) and the inline chains of the
  solutions overflowed 320 px on the first build; they are now split, and Ch13.S2 and the solutions
  page are 305 px wide at a 320 px viewport.
- axe: FILTER `/^(Ch13\.S2|Ch13|Ch13\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, 19 pages, 76 runs,
  **0 violations**; the only page wider than 320 px is Chx1.html (front matter, known). **How it was
  run:** the browser pane refused a new tab (tab cap reached by other agents' tabs, which I did not
  close), so I ran `tools/axe/audit_all.js` unchanged except for the FILTER line in headless Edge
  through the DevTools protocol (a small Node script in my scratch folder,
  `s132_axe_cdp.mjs`), against the same server at port 8770. `axe.min.js` removed afterward.
- MathML: ħ is `<mi>ℏ</mi>`, *Φ* `<mi mathvariant="normal">Φ</mi>` (capital Greek is upright, as
  LaTeX sets it in print too), *ν*<sub>0</sub>, *λ*<sub>max</sub> and *E*<sub>k,max</sub> as
  `msub` with an upright subscript; the stars table has a `thead` row and right-aligned numeric cells.
- `prose_stats.py` (final): 3,673 words, median sentence 20 words, 0 short openers, 1 colon. "hence"
  2, "Notice" 3, "accordingly" 3, "very"/"really" 0.
