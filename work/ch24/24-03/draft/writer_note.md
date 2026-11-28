# Writer note: Section 24.3 Pulsed NMR, MRI and EPR

Writer agent (claude-opus-5-5), 2026-11-15. Sandbox `sandboxes/s243`. Prompts: `writer_common_v4.md`,
`writer_part4_2026-11-15.md`, packet `work/ch24/24-03/packet.md`.

## Storyline (written before drafting)

- **Question:** How does an MRI scanner tell gray matter from white matter without any dye, using only the
  protons of water?
- **Answer:** The small excess of aligned nuclear moments adds to a net magnetization along the field. A
  short radio pulse tips it across the field, where it precesses and decays; the decaying signal holds every
  frequency of the sample at once, and a Fourier transform sorts them into a spectrum. The magnetization then
  recovers with two times, *T*1 along the field and *T*2 across it, that depend on how the water moves in each
  tissue. A field gradient turns frequency into position, and the timing of the pulses turns the two
  relaxation times into contrast. Unpaired electrons obey the same physics about 658 times higher in
  frequency, which is EPR.
- **Steps** (one subsection each):
  1. Tipping the magnetization (net magnetization, rotating frame, 90° and 180° pulses; Figure 1).
  2. A signal that holds every frequency (FID; the Fourier transform taught in four steps; Figure 2: water
     and fat at 3 T).
  3. Forgetting a pulse (*T*1, *T*2, the Math note, spin echo in one sentence, inversion recovery; Worked
     example: gray matter).
  4. Pictures from spins (gradient, *T*1- and *T*2-weighted contrast delivering the entry; misconception;
     In practice: gadoterate).
  5. Unpaired electrons (EPR condition, g positive, the 658 ratio, X band; hyperfine coupling, methyl
     radical 1:3:3:1 with *a* as a symbol; spin labels; Figure 3).
- **Entry:** the striking application of the packet: the two stored *T*1 values of gray and white matter at
  3 T in the first paragraph, and that a scanner turns this difference into contrast with no dye. The first
  page names the pulse, the signal, the recovery and the electron case.

(The numbers in this storyline, 658 and 3 T, are notes to myself; in the section they come through `\val`.)
The first subsection kept the packet's working title "The net magnetization and the rotating frame".

## Files

- `sandboxes/s243/src/ch24_03.tex` (section), `ch24_03_practice.tex` (7 Practice items, 3 Challenges),
  `ch24_03_solutions.tex` (10 solutions, each ending with a line "Answer: …" for the orchestrator to convert
  to `\answer{…}`; the macro does not exist in the sandbox).
- `sandboxes/s243/compute/ch24/ch24_03.py` → `compute/out/ch24_03.tex` (136 values), figures
  `ch24_03_fid.{pdf,svg,csv}`, `ch24_03_epr.{pdf,svg,csv}`.
- `sandboxes/s243/figures/src/ch24_03_frame.tex` (TikZ schematic, Figure 24.1) → `ch24_03_frame.{pdf,svg}`.
- `sandboxes/s243/registry/data.json`: two entries added (below).
- `sandboxes/s243/audit_s243.js` (copy of `tools/axe/audit_all.js` with the packet's FILTER).

## Length

2985 words in the section (prose_stats), against the target 3200 (band 2560–3840): 6.7 percent below.
Reason: the packet calls the section the fullest of the part and asks every part to be lean; all five
subsections, three figures and three boxes are in, and I added limiting cases and one clarifying sentence on
*T*1 weighting rather than padding. Printed: four pages of the short book including the chapter opener band
(PDF pages 12–15), no column gap over 10 percent (`tools/column_gaps.py`, pages 12–16).

Prose statistics: median sentence 22 words (17.3 and 20.4 also measure 22), short sentences 2.3 per 1k,
0 short paragraph openers, 5 colons (1.7 per 1k), 0 short pairs. "hence" once, "accordingly" once, "Notice"
once, no "very", "really", "notice that" chains. No sentence opens with a cross-reference.

## Figures

1. **Figure 24.1 `fig-ch24-pul-frame`** (TikZ schematic, **needs the human editor's review**): oblique view,
   *z* up along **B**0 (also drawn as a separate arrow at the left), *y*′ to the right, *x*′ toward the reader;
   pale disk for the *x*′*y*′ plane; **B**1 along *x*′; **M** dashed along *z* before the pulse, solid along
   +*y*′ after it, with a curved arrow "θ = 90°". Sign convention said in the caption: for positive γ the torque
   γ**M** × **B**1 with **M** along *z* and **B**1 along *x*′ points along +*y*′. (Many NMR texts draw the
   90°x pulse ending on −*y*′ by a rotation-sense convention; if the editor prefers that drawing, flip the
   arrow and the caption sentence.)
2. **Figure 24.2 `fig-ch24-pul-fid`** (computed): (a) FID of water (4.70 ppm) and fat CH2 (1.30 ppm) at 3.00 T
   in a frame turning at the frequency of δ = 0 (600 and 166 Hz), water:fat 2:1 and *T*2 = 25.0 ms both chosen;
   (b) its cosine transform (Eq. 24.3) as a discrete trapezoid sum over a 400 ms record; line width 12.7 Hz
   checked against 1/π*T*2 in the script. I chose the δ = 0 frame because a frame between the two lines would
   fold them onto ± the same frequency of a real signal.
3. **Figure 24.3 `fig-ch24-pul-epr`** (computed): first-derivative spectrum of the methyl radical in units of
   *a* (axis (*B* − *B*c)/*a*), Lorentzian lines of half-width 0.10 *a* (chosen), 1:3:3:1 marked below the
   lines. No *g* and no *a* value: not sourced (see below).

All three rendered and inspected; labels do not overlap. CSV for both data figures; alt text and long
descriptions for all three (Figure 1's in the .tex file, Figures 2 and 3 from the script).

## Registry values added to the sandbox registry (with source)

- `species.H2O.t1_pure_water_diakova`: 1/*T*1 of oxygen-free pure water, 0.28 s⁻¹ at 25 °C and 0.22 s⁻¹ at
  37 °C. Diakova, Korb and Bryant, Magn. Reson. Med. 68, 272–277 (2012), doi:10.1002/mrm.23229, read by me in
  the NIH author manuscript PMC3297724 (text after Eq. 2 and the Discussion). Printed: *T*1 = 4.5 s "at body
  temperature" (from 0.22 s⁻¹). This is the numbers-check finding N8.
- `materials.liver_fat_1H_spectrum.shifts_hamilton`: water 4.70 ppm, fat methylene –(CH2)n– 1.30 ppm, at body
  temperature, 3 T. Hamilton et al., NMR Biomed. 24, 784–790 (2011), doi:10.1002/nbm.1622, NIH author
  manuscript PMC3860876, Table 1. The packet asked for a sourced water–fat shift; none was stored. (The page
  does not name the shift reference; the CH2 peak is fixed at 1.3 ppm in their fits.) Printed: 4.70, 1.30 and
  their difference 3.40 ppm.

Both written with `tools/registry_json.py` `dump()` (a re-dump of the original file was byte-identical before
the edit; a script asserted that no existing entry changed).

## Values not found

- **Methyl radical *g* and *a*:** still unsourced. I searched once more for an open source. The open
  (UCL Discovery) copy of Adam, Yachmenev, Yurchenko and Jensen, J. Chem. Phys. 143, 244306 (2015), quotes only
  the ¹³C coupling of CH3 (Table III, experiment 38.3 G), not the proton coupling or *g*. As the brief allows,
  the pattern is drawn as 1:3:3:1 with the spacing as the symbol *a*, and the text gives no *g* for the radical.
- **Nitroxide ¹⁴N coupling:** not stored; the text and P24.7 describe three equal lines with no number.
- **Blood concentration of gadolinium after a dose:** not stored; 0.50 mmol L⁻¹ is chosen (said so in the box;
  it is the lowest blood concentration in the Szomolanyi relaxivity study, per the registry conditions).
- **X-band frequency:** chosen, 9.50 GHz (said so). P24.6 uses 94.0 GHz (chosen, stated as "near").

## How the registry-check findings are handled (`work/ch23/flags_registry.json`)

- N1 (γp uncertainty 100× too large): already corrected in the sandbox registry; the value used is unaffected.
- N6 (Kang 2018/2019): source field only; no printed number depends on it.
- N8 (pure water *T*1, Diakova): used and added, as above.
- N2–N5, N7: data this section does not use.

## Choices worth checking

- **γ/2π printed as 42.58 MHz T⁻¹** as its own constant (registry/CODATA), not derived on the page from the
  printed γ = 2.675 × 10⁸ (that route gives 42.57). The script asserts all other printed-input routes.
- **Field 3.00 T** for every NMR/MRI number, the field of the tissue data (Kang: "3 T" scanner).
- **Worked example**: delays 200, 600, 1000, 1400 ms (chosen), signals computed from Kang's gray-matter *T*1 and
  printed to 0.001 (said "computed, not measured"); *T*1 from the two end points = 1.20 s (stored 1206 ms);
  null point 832 ms; Your turn from white matter's computed null point, 509 ms → 734 ms.
- **In practice**: gadoterate relaxivity in blood at 3 T applied to tissue water with gray matter's *T*1; the box
  says only "if it meets the agent". The gadolinium configuration is given in words ("seven unpaired electrons,
  one in each 4f orbital"); 19.3 is cited for paramagnetism.
- **Spin echo** got one short paragraph (`\term`), because the *T*2-weighted image and the line width would
  otherwise imply that an FID decays with *T*2 alone in a real magnet.
- ***T*2 ≤ *T*1** is stated for liquids and tissue only, with the reason (every process that restores *M*z also
  scrambles phases), not as a law.
- The rule "relaxation rates add" cites 23.2 (`sec-ch23-fluorescence`, competing rate constants), as the
  packet says; 23.2 must deliver rate constants that add.
- 24.1 must deliver: γ, ν_L = γ*B*0/2π, precession, the population excess, and the sentence on the sign of γ
  (cited in the EPR paragraph). 24.2 must deliver δ, the *n* + 1 rule and Pascal's triangle. 22.1 must deliver
  lifetime broadening.
- No forward pointer (last section of Part IV).

## Builds and checks (final, 2026-11-15)

- `build_figures.ps1`: compute script and TikZ figure build (Figure 24.1: PDF + SVG, 17 text elements).
- `build_print.ps1`: no LaTeX warnings; veraPDF `PASS … book_print.pdf ua2`.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch24.S3.html with 3 box titles.
- Headless axe (`audit_s243.js`, packet FILTER): 19 pages, 76 runs, **0 violations, no overflow at 320 px**.
  The first run found overflow at 320 px in Ch24.S3 and in the Chapter 24 solutions page (three wide displays,
  two long inline chains); fixed by printing the intermediate products γ*B*1, *h*ν and *g*μB (four figures,
  asserted in the script to give the same printed results), splitting Eq. 24.4 over two lines as 10.3 does,
  and splitting long inline math at relation signs.
- MathML: *M*xy is written `M_{\mathit{xy}}` so it reads as one subscript, not *x* times *y*; e^(−*t*/*T*2),
  bold **M** (𝑴) and the transform integral render as MathML. The Figure 24.1 alt text uses Unicode primes.
- `si_comma_check.py`: 0 hits. `column_gaps.py` pages 12–16: 0 gaps over 10 percent.

## Symbols (not in `spec/notation.md`; proposed in the forms of the packet)

| Proposed | Meaning | Status |
| --- | --- | --- |
| **M** (`\vect{M}`), *M*0, *M*z, *M*xy | net magnetization per unit volume; equilibrium value; components along and across the field | proposed (packet form) |
| *B*0, *B*1 (and **B**0, **B**1) | static field; amplitude of the radio-frequency field | proposed (24.1 uses *B*0) |
| *x*′, *y*′ | axes of the rotating frame | proposed |
| θ, *t*p | flip angle, pulse duration | proposed |
| *T*1, *T*2 | longitudinal and transverse relaxation times | proposed (outline decision 7) |
| *S*(*t*), *S*0 | free-induction-decay signal and its starting amplitude | proposed |
| *F*(ν) | Fourier (cosine) transform of *S*(*t*) | proposed |
| d*B*/d*x* | field gradient (no new letter) | — |
| *g*, *a* | EPR *g*-value (positive); hyperfine coupling constant | proposed (packet form) |
| *B*c | field at the center of an EPR pattern (Figure 24.3 only) | proposed |
| *T*1,w, *T*1,g | *T*1 of white and gray matter (C24.2 only) | proposed |
| *a*1, *a*2 | two coupling constants (C24.3 only) | proposed |
| ν_L, γ | Larmor frequency, magnetogyric ratio | from 24.1 |

## Interactives (none in the text)

1. An FID with sliders for the two frequencies and *T*2, its Fourier transform updating beside it (Figure 24.2
   is the static equivalent).
2. A rotating-frame view of **M** tipped by a pulse of chosen length (θ = γ*B*1*t*p), Figure 24.1 its static
   equivalent.

## First sentences of the paragraphs, in order

- An MRI scan of the head shows gray matter and white matter in two distinct shades, although no dye marks
  either and both are mostly water.
- *The net magnetization and the rotating frame*
- Each proton in a static field *B*0 carries a magnetic moment that precesses about the field at the Larmor
  frequency, and slightly more of the moments lie along the field than against it.
- Because **M** is the sum of the moments of an enormous number of nuclei, it behaves as a classical vector.
- To tip **M**, a coil around the sample produces a weak magnetic field **B**1, perpendicular to the static
  field **B**0, that turns about the *z* axis at the Larmor frequency.
- A pulse that turns **M** through θ = π/2 is called a 90° pulse, and it lays **M** in the *x*′*y*′ plane,
  across the field.
- *A signal that holds every frequency*
- After a 90° pulse, **M** lies across the field and, seen from the laboratory, precesses about **B**0 at the
  Larmor frequency.
- Water and fat show what such a sum looks like.
- To find which frequencies a signal holds, we ask how much of a trial frequency ν it contains.
- Repeating this for every trial ν turns the signal into a spectrum, with a peak at each frequency present.
- One pulse excites every proton in the sample at once, and the FID lasts a fraction of a second, so it can be
  repeated many times and added to lift a weak signal out of the noise.
- *Forgetting a pulse*
- After a pulse, **M** returns to equilibrium in two distinct ways.
- The component across the field decays to zero as the moments lose their common phase, by transverse
  relaxation.
- [Math note] Both laws have the form of the relaxation in Section 10.3, in which the gap to equilibrium
  shrinks by the factor e in each relaxation time.
- Both times depend on how fast the molecules around a spin tumble and diffuse.
- In a real magnet the field also varies slightly across the sample, so the FID decays somewhat faster than
  *T*2 alone would make it.
- The longitudinal relaxation time is measured by inversion recovery, a sequence of two pulses separated by a
  chosen delay *t*.
- [Example 24.1] How long does gray matter take to forget a pulse?
- *Pictures from spins*
- A spectrum tells which frequencies are present, but an image must also say where each signal comes from.
- The brightness of each point depends on more than the number of protons there, because the timing of the
  pulses decides how much of each tissue's magnetization is available when the signal is read.
- [Misconception] A common reading of an MRI image is that its brightness shows where the protons are.
- A compound that shortens *T*1 where it collects can add contrast that the tissue lacks.
- [In practice] The gadolinium(III) ion has seven unpaired electrons, one in each 4f orbital, and is strongly
  paramagnetic.
- *Unpaired electrons*
- An unpaired electron is a magnet too, and in a field *B* its two spin states split as well.
- The electron's moment is so much larger than the proton's that in one field it resonates at 658 times the
  proton frequency.
- The magnetic nuclei of a radical add their own small fields to the applied one.
- A spin label turns this pattern into a probe of large molecules.

**Share of words before the main result.** The lead states the answer on the first page. The first result
the reader can use, the Fourier transform (Eq. 24.3), starts at about 31 percent of the words; the relaxation
laws (Eq. 24.4) at about 43 percent; the contrast that answers the opening question at about 68 percent.
