# Writer note: Section 23.3 Lasers and photochemistry

Writer agent (claude-opus-5-5), 2026-11-15. Sandbox `sandboxes/s233`. Prompts: `writer_common_v4.md` and
`writer_part4_2026-11-15.md`; packet `work/ch23/23-03/packet.md`.

## Storyline (written before drafting)

- **Question:** How did a ruby rod lit by a flash lamp in 1960 give a beam of one color and one
  direction that no lamp could match, and what does an absorbed photon do when it changes a molecule
  instead of being copied?
- **Answer:** Stimulated emission adds photons that copy the one that triggered them, so light grows
  in a medium only where more molecules sit in the upper level than in the lower; thermal populations
  never invert and pumping two levels at best equalizes them, so a laser needs a third or fourth
  level; four levels make inversion easy because the lower laser level drains at once, while ruby's
  three force the flash to empty more than half of the ground level. Absorbed photons can also break
  or twist bonds, and the quantum yield counts the molecules changed per photon absorbed: 0.90 for
  the excited oxygen atoms from ozone, 0.65 for retinal, far above one only when the photon starts a
  chain.
- **Entry:** a historical episode, the ruby laser of May 16, 1960 (registry history entry), and the
  question it poses: its red line ends on the ground level.
- **Steps (one subsection each):**
  1. Turning a population upside down: stimulated emission against absorption; Boltzmann populations
     never invert (ruby's line at room temperature); the Math note on steady states; two levels at
     best equalize.
  2. Three-level and four-level lasers: ruby against He–Ne; Figures 1 and 2; the rate equations and
     the steady-state ratio N1/N2 = k21/k10; the misconception on energy bookkeeping (He–Ne levels).
  3. What makes laser light special: coherence, monochromaticity (cavity standing waves), the barcode
     scanner (1974), short pulses as the flash of flash photolysis and of femtochemistry.
  4. Light-driven reactions: the quantum yield of a reaction, photons from power and time, the
     absorbed share; limiting cases; the Worked example (mercury lamp, ozone, excited O atoms);
     chemical actinometry in words.
  5. Ozone and vision: the Chapman cycle with O2's threshold wavelength from D0; In practice box on the
     ozone column; retinal.

## Files

- `sandboxes/s233/src/ch23_03.tex`, `ch23_03_practice.tex`, `ch23_03_solutions.tex`
- `sandboxes/s233/compute/ch23/ch23_03.py` (writes `compute/out/ch23_03.tex`, Figure 2 PDF/SVG/CSV)
- `sandboxes/s233/figures/src/ch23_03_schemes.tex` (Figure 1, TikZ) and `figures/ch23_03_schemes.{pdf,svg}`
- `sandboxes/s233/figures/ch23_03_inversion.{pdf,svg,csv}` (Figure 2)
- `sandboxes/s233/audit_s233.js` (copy of the shared audit script with this section's FILTER)

## Length

prose_stats: **2,932 words** (section with boxes, without practice and solutions) against the target of
3,200 (range 2,560–3,840); 92% of target. Below the target because several planned items had no
registry source and were left out rather than padded: the neodymium laser's line and diode-pump
wavelength (one sentence in words remains, no numbers), ruby's metastable lifetime and pump bands, a
measured chain yield for H2 + Cl2 (in words only, as the brief says), the ferrioxalate actinometer
(described in words only), and the retinal isomerization time (see below). Median sentence 21 words,
6 short sentences (2.0 per 1,000), 0 short paragraph openers, 3 colons (1.0 per 1,000), no "hence",
"very", "really" or "notice" in the section. Paragraphs at most six sentences. The main result (the
term population inversion) first appears after 324 words, 11% of the section.

## Paragraph first sentences, in order

- On May 16, 1960, at Hughes Research Laboratories in Malibu, California, Theodore Maiman and his co-workers ... fired a coiled flash lamp around a rod of synthetic ruby.
- Light grows as it crosses a medium only when stimulated emission adds photons faster than absorption removes them.
- *Turning a population upside down*
- Stimulated emission (Section 22.1) is the process a laser is built on.
- Thermal equilibrium never provides an inversion, because the Boltzmann populations ... stay below one at every temperature.
- The obvious pump is intense light at the laser transition itself, and rate equations show why it fails.
- (Math note) Once the pump has run for a while, each population is constant, so its derivative is zero.
- With dN1/dt = 0, the gain k_p N0 equals the loss (k_p + k10) N1 ... The denominator always exceeds the numerator.
- *Three-level and four-level lasers*
- Ruby, the laser of 1960, is a three-level laser (Figure 23.1a).
- The price is that the lower laser level is the ground level itself.
- A four-level laser avoids that price by ending its transition on a level above the ground level, one that empties quickly.
- After the pump is switched on, the populations evolve as Figure 23.2 shows.
- The helium–neon laser, whose red line at 632.8 nm appeared in Section 13.1, is a four-level laser.
- In every laser, two mirrors at the ends of the medium send the light back through the medium many times.
- (Common misconception) A common reading of "light amplification" is that a laser makes light out of nothing ... Every laser photon is paid for by the pump.
- *What makes laser light special*
- Because every stimulated photon copies the phase and the direction of the photon that triggered it, the light of a laser is coherent light.
- Laser light is also monochromatic light, confined to a band of wavelengths far narrower than the line widths of Section 22.1.
- A laser can, in addition, deliver its energy in short pulses, because an inversion stored in a long-lived upper level can be released all at once.
- *Light-driven reactions*
- A photochemical reaction starts when a molecule absorbs a photon whose energy can break one of its bonds or carry it over a barrier.
- The quantum yield of Section 23.2 counted emitted photons per absorbed photon.
- The yield tells us what the excited molecule does next.
- A yield far above one appears when the first step starts a chain (Section 10.5).
- (Worked example 23.1) Excited oxygen atoms from a mercury lamp.
- Laboratories often count photons chemically instead of with a power meter.
- *Ozone and vision*
- High in the atmosphere, sunlight makes and destroys ozone through four steps, the Chapman cycle.
- Steps 2 and 3 then pass oxygen atoms back and forth between O and O3.
- Step 4 is slow, with k = 8.0 × 10⁻¹⁵ cm³ molecule⁻¹ s⁻¹ at 298 K ..., and it removes oxygen atoms and ozone together.
- (In practice) Over an average point of the Earth, the ozone above each square centimeter amounts to 300 Dobson units.
- Vision, too, begins with a photochemical step, in the rod cells of the retina.
- The yield hardly depends on the color of the light that is absorbed.

## Figures

1. `fig-ch23-las-schemes` (TikZ schematic, **needs a human editor's review**): three-level and four-level
   schemes side by side at column width; levels numbered as in the packet (§4); pump = thin solid arrow
   with open head, fast steps = wavy arrows, laser = thick straight garnet arrow; every arrow also
   labeled in words ("pump", "fast", "laser, slow"). Long description lists every level and arrow.
   Rendered and checked; one label fix (the three-line ground-level label in panel a).
2. `fig-ch23-las-inversion` (matplotlib): N2/N and N1/N against time after the pump starts, from
   Eq. 23.1 by the Euler method in 0.1 μs steps, illustrative rate constants k_p = 1.0e3, k32 = k10 =
   1.0e6, k21 = 1.0e4 s⁻¹ (stated in the caption as chosen, not those of a real laser). Logarithmic
   vertical axis so that the factor k10/k21 = 100 between the two curves is visible. CSV written.
   If the section must shrink, this figure can go; one sentence (the 270 μs and the ratio 0.010)
   carries its point.

## Registry: values used, findings, nothing added

No registry values were added. Used: history.first-laser-ruby-1960 and laser-barcode-scanner-1974;
materials.ruby_laser (6943 Å converted to 694.3 nm: check N5); species.Ne line and laser levels;
species.Hg.strong_lines_nist_handbook (253.7 nm to four figures, the wavelength of the IUPAC
cross-section; 18.4 prints 253.65 nm in air); species.O3 IUPAC cross-section (298 K), O(¹D) yields;
kinetics.O_O2_termolecular (M = N2) and O_O3 (IUPAC); standards.dobson_unit (the derived 2.687e16, as
the entry says); ozone column 300 DU; species.O.dHf_0_g_cccbdb (D0(O2) = 493.7 kJ/mol, 19.3's rule);
species.O and O3 dHf_298 (P23.3); 3.2's alkane C–C bond enthalpy (347.8) and C=C increment (253.5),
recomputed with 3.2's rule and asserted; species.rhodopsin (0.65, the 450–500 nm constancy, the 5% drop
at 570 nm, ε = 40,600); dry-air O2 fraction; constants.

**Ozone cross-section:** one per calculation, as the registry note asks: the IUPAC value everywhere
(Worked example, In practice, P23.6), consistent with the IUPAC yields and Chapman rate constants;
Hodges is not used. Registry check findings N1–N8 do not touch this section except N5 (ångström), which
the script handles by converting to nm.

**Not stored, proposed for the registry if the editor wants them back in the text:**
- Retinal isomerization time (the registry's rhodopsin "derive" field says Kim et al.'s introduction
  quotes 200 fs from Schoenlein et al., Science 254, 412 (1991), and 35 kcal/mol stored energy from
  Cooper, Nature 282, 531 (1979)). I could not open the PMC page (bot check) to confirm the wording, so
  neither number is printed; the vision paragraph gives the yield and its wavelength dependence instead.
- Neodymium laser line and pump wavelength; ruby's metastable lifetime and pump bands; the H2 + Cl2
  quantum yield; the ferrioxalate actinometer yield (the registry note says the IUPAC actinometry report
  sits behind a bot check).

## Departures from the packet, and why

- **Worked example direction.** The packet asked for a measured product amount from which Φ follows.
  No actinometer or photoreaction with a measured amount is stored, so, as the Chapter 23 registry note
  suggests, the example runs forward: a mercury lamp on ozone, stored ε (from the IUPAC σ) and the stored
  primary yield 0.90, giving the excited O atoms formed. It still goes beyond 13.2's photon counting
  (absorbed share, yield) and uses another light source. The Your turn asks for an irradiation time.
- **Chain reaction** in words only (H2 + Cl2 named, no number), per the brief.
- **Neodymium** in one sentence without numbers; no Practice item on it. The misconception's energy
  bookkeeping uses the stored He–Ne levels instead (20.66 eV upper level, 1.959 eV photon, at best 9.5%).
- **Chapter opener's barcode scanner:** the registry stores the 1974 date and "first practical
  application" (Baer), not which laser early scanners used, so the text speaks of lasers in general.
  The opener's example is sourced as far as that.
- **Einstein A and B:** not used; every rate is a rate constant. The two-level argument states that,
  for levels of equal degeneracy, light stimulates emission per upper-level molecule as often as it is
  absorbed per lower-level molecule. 22.1 is a placeholder here: **the chapter reader should check that
  22.1 says this (or something compatible) and does not introduce A and B symbols.**
- **23.2's pointer:** 23.2 is a placeholder, so the first subsection delivers the inversion argument
  regardless; it also cites 23.2 for Kasha's rule (vision paragraph) and for lifetimes measured with
  short pulses. Chapter reader: check that 23.2 names Kasha's rule.
- **Equation numbering:** Eq. 23.1 = `eq-ch23-las-rate` (four-level rate equations, one number for the
  set), Eq. 23.2 = `eq-ch23-las-ss` (the four-level ratio N1/N2 = k21/k10), Eq. 23.3 =
  `eq-ch23-las-yield`. The two-level steady state is unnumbered.
- **Cavity spacing:** the monochromaticity paragraph computes the spacing c/2L of a 30.0 cm cavity
  (chosen length) against the He–Ne frequency (13.1's 4.74e14 Hz recomputed): 5.00e8 Hz, 1.05e-6 of the
  frequency. This links 13.1's standing waves to the cavity; it is the one number in that paragraph,
  since no line width is stored.
- **History image:** none. The text tells the 1960 story, but I did not look for or verify a licensed
  image of Maiman's laser; one could be proposed by the editor (an image of the original ruby laser
  head, if a PD/CC BY one exists).

## Notation (proposals, in the forms of notation.md §9)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *N*<sub>0</sub>, *N*<sub>1</sub>, *N*<sub>2</sub>, *N*<sub>3</sub>, *N* | populations of laser levels (number per unit volume), levels numbered upward from the ground level 0; *N* the total | 23.3 | proposed (packet §4) |
| *k*<sub>p</sub>, *k*<sub>32</sub>, *k*<sub>21</sub>, *k*<sub>10</sub> | pump rate constant (upright p) and first-order rate constants between levels (italic numeral subscripts, as 10.3 writes *k*<sub>1</sub>, *k*<sub>2</sub>) | 23.3 | proposed |
| *Φ* | quantum yield of a reaction (23.2 writes *Φ*<sub>F</sub>); *Φ* is also 13.2's work function, a different chapter | 23.3 | proposed |
| *n*<sub>ph</sub> | amount of photons absorbed, in mol | 23.3 | proposed |
| *P* | power of a light source, W | 23.3 | proposed |
| *σ* | absorption cross-section, cm² (In practice box and P23.6 only); the registry note lists symbols for 24.x but not this one | 23.3 | proposed; check against 22.1 |

## Practice items and challenges (7 + 2)

P23.1 Boltzmann ratio for ruby's line at 298 K and the temperature for a ratio of 0.01 (4.50e3 K);
P23.2 photons in a 1.00 J ruby pulse; P23.3 longest wavelength to split O3 from 298 K enthalpies
(1123 nm, against O2's 242.3 nm); P23.4 (Math skill) two-level steady state, never above one half;
P23.5 retinal: 500 nm photon (239.2 kJ/mol) against 3.2's C=C increment (253.5), and molecules
isomerized; P23.6 ozone column that transmits 1.00% at 253.7 nm (15.0 DU); P23.7 lifetime of an O atom
against O + O2 + M in cold, thin air (5.6 ms). C23.1 three-level steady state and threshold;
C23.2 bleaching rhodopsin by Euler steps with the absorbed share falling (353 s against 303 s at a
constant share; 375 s with small steps). Every solution ends with an "Answer: …" line after
`\newline` (no `\answer` macro in SB; `\solution` is not `\long`, so no `\par`).

## Interactive (not added)

A four-level scheme with pump and decay sliders, showing the populations as Figure 23.2 does and the
moment inversion appears; Figure 23.2 is its static equivalent.

## Builds (final, 2026-11-15)

- `build_figures.ps1`: compute script runs (all asserts pass); Figure 1 PDF + SVG (19 text elements);
  Figure 2 PDF, SVG, CSV (CSV cut to the two plotted curves after a 320 px overflow of its data table).
  Both figures rendered and inspected.
- `si_comma_check.py`: 0 hits. `build_print.ps1`: veraPDF **PASS** (PDF/UA-2), no undefined references.
  The section prints on pages 11–14 of the short book (about 3.5 pages). `column_gaps.py` pages 11–14:
  0 columns with a gap over 10%. Cosmetic: the Common misconception box currently breaks with its last
  line alone at the top of page 7 (book page 13); this will move once 23.1 and 23.2 replace their
  placeholders.
- `build_html.ps1` and the headless axe audit (`audit_s233.js`, FILTER for Ch23.S3, Ch23, the
  Ch23 practice pages, the back-matter pages and the index): 19 pages, 76 runs, **0 violations, no page
  wider than 320 px**. Two overflows found on the way and fixed: the Worked example's photon-count
  display (now four aligned lines) and long inline chains in the solutions (split at relation and
  operator signs). `axe.min.js` removed from `html/` afterward.
- prose_stats: 2,932 words, median sentence 21, 0 short openers, 1.0 colons per 1,000 words.
