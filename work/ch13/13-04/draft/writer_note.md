# Writer note: Section 13.4 Electrons as waves

Writer agent (claude-opus-5-5), 2026-11-14, prompt `work/prompts/writer_common_v4.md`, packet
`work/ch13/13-04/packet.md`, sandbox `sandboxes/s134`.

## Storyline (written before drafting)

- **Question:** If light, long known as a wave, arrives in packets, do particles such as electrons
  travel as waves, and if so, why does nothing we can hold show it?
- **Answer:** Every particle of momentum *p* has the wavelength *λ* = *h*/*p* (*p* = *ħk*). Electrons
  accelerated through tens of volts have wavelengths close to the spacing of atoms, and a crystal
  surface diffracts them at the angle the relation predicts (Davisson and Germer); single electrons
  build up two-slit fringes one dot at a time, and closing one slit removes them; a baseball's
  wavelength, about 10⁻³⁴ m, is far too short to show.
- **Entry:** a historical episode (Bell Telephone Laboratories, 1927: 54 V electrons come back
  strongly at one angle, 50°), turned at once into the question. 13.1 opens with an everyday
  observation, 13.2 with a puzzle, 13.3 with a striking number.
- **Steps (one subsection each):**
  1. *A wavelength for every moving particle*: de Broglie reads the photon's *p* = *h*/*λ*
     (13.2) backward; *p* = *ħk*; an electron accelerated through *V*; Quick example (the
     constants collected, 600 V); Math note 1 (orders of magnitude); a proton at the same voltage.
  2. *Electrons bent by a crystal*: the path difference *d* sin *θ* between neighboring rows of
     surface atoms (sketch, Eq. *nλ* = *d* sin *θ*); why a crystal and not a ruled grating; Worked
     example (Davisson and Germer); Thomson and Reid; an X-ray photon and an electron of the same
     wavelength; In practice (the electron microscope).
  3. *One electron at a time*: two slits obey the same rule; Math note 2 (small angles,
     *θ* ≈ *nλ*/*d*); dark fringes; the 2013 experiment; the pattern built dot by dot (Figure);
     misconception (the electrons do not interfere with each other).
  4. *Wave and particle in one experiment*: closing one slit (Figure); wave–particle duality;
     complementarity; the one forward pointer (Section 14.2).
  5. *Why a baseball goes straight*: its wavelength and its diffraction angle; an electron as slow
     as the ball; close on the consequence (only tiny momenta show the wave).

**Change from the packet's order.** The packet puts the derivation of *d* sin *θ* with the double
slit (Math note 2), after the Worked example, but the Worked example needs *nλ* = *d* sin *θ*
first. I derive the path difference for two neighboring rows of atoms in step 2 (one paragraph and
the sketch, Eq. `eq-ch13-mat-grating`), and the double slit in step 3 reuses it ("the geometry
applies unchanged"); Math note 2 carries only the small-angle step to `eq-ch13-mat-fringe`. The
packet's "what the student would ask" (why does the surface act like a pair of slits?) is
therefore answered in the text before the example; the example's title is the student's question.

## Files

- `sandboxes/s134/src/ch13_04.tex`, `ch13_04_practice.tex` (6 practice items, 3 challenges),
  `ch13_04_solutions.tex`.
- `sandboxes/s134/compute/ch13/ch13_04.py` → `compute/out/ch13_04.tex` (every number, alt texts,
  long descriptions), `figures/ch13_04_buildup.{pdf,svg,csv}`, `figures/ch13_04_slits.{pdf,svg,csv}`.
- `sandboxes/s134/figures/src/ch13_04_paths.tex` (TikZ schematic; PDF and SVG built by
  `build_figures.ps1`). **Needs the editor's review** (every schematic does).

## Length

3,445 words including boxes and captions (my count, LaTeX stripped, math and `\SI` as one word
each); `prose_stats.py` counts 3,091 words of running prose. Target 4,000 (5 pages × 800); the
band is 3,200–4,800, so the section is inside the band but 14 percent below the target. It prints
on about 3.7 pages of the sandbox (from the middle of p. 3 to the top of p. 7). The outline's scope
is covered in full, and the words were added where the scope gains (the Quick example, the reason
a crystal is needed, dark fringes, the screen distance and the millimeter slits, a proton at 54 V,
what duality does not mean, complementarity beyond the mask, an electron as slow as the ball, an In
practice box). Every further addition I considered either needed an unsourced statement (Thomson's
energies and film, how Bach et al. magnified the pattern, molecule or neutron diffraction, LEED
energies) or repeated a point. Some of the short split in the packet (Thomson and Reid, In
practice) is limited by what the registry holds.

## Prose checks

`prose_stats.py`: 3,091 words, 155 sentences, median 19, 8 short sentences (2.6 per 1k),
38 paragraphs, **0 short openers**, **2 colons (0.6 per 1k)**, no short pairs. "hence" once,
"accordingly" 3, "thus" 3, "therefore" 1; no "notice", "very", "really". No paragraph above six
sentences (displays counted inside their paragraph); one sentence of 50 words counted by my script
is the de Broglie sentence with its display and "where" clause. No sentence opens with a
cross-reference; no number of 10,000 or more without a comma (30,000 is printed with one).
The section does not end with a summary; it ends on the consequence (only tiny momenta show it).

**Share of words before the main result:** the de Broglie relation (Eq. 13.1) appears after
7 percent of the section's words.

**First sentences of the paragraphs, in order** (boxes and captions marked):

1. Early in 1927, at the Bell Telephone Laboratories in New York, Clinton Davisson and Lester Germer directed a beam of electrons, accelerated through 54 V, onto the face of a nickel crystal.
2. Light, long known as a wave, arrives in packets (Section 13.2); the electrons at Bell Laboratories showed the reverse, particles that travel as waves.
3. A photon of wavelength λ carries the momentum p = h/λ (Section 13.2).
4. The relation turns a property of particles, the momentum, into a property of waves, the wavelength.
5. The wavelength falls as the inverse square root of the potential difference, so four times the voltage halves it.
6. [Quick example] Collecting the constants of Eq. 13.3 gives h²/2mₑe = 1.504 V nm².
7. The power of ten of a de Broglie wavelength follows from the powers of ten of h, m and v alone, and for the electrons of Davisson and Germer it lands on a telling value.
8. [Math note] An order-of-magnitude estimate keeps the power of ten of each factor (Section 11.1).
9. A length of 10⁻¹⁰ m is the scale of the distances between atoms in molecules and crystals.
10. Nothing in Eq. 13.1 is special to electrons, but the mass matters.
11. The beam in Davisson and Germer's experiment struck the crystal face head-on, along its normal, and the face acted as a grating.
12. By the rule of Section 13.1, waves that meet in step reinforce each other.
13. With many equally spaced rows instead of two, every pair of neighbors obeys the same condition.
14. The same condition tells us why a crystal, and not a ruled grating of the kind used for light, can show the electron's wave.
15. [Worked example] Did Davisson and Germer's electrons have de Broglie's wavelength?
16. Electrons with de Broglie's wavelength were found a second time in the same year.
17. Electrons and X-rays diffract by the same geometry, but at wavelengths of the same size their energies differ greatly.
18. [In practice] The electron microscope forms images with electrons in place of light, and Ernst Ruska shared the Nobel Prize in Physics of 1986 for electron optics and the first electron microscope.
19. Two slits in place of two rows of atoms give the two-slit experiment, which shows the wave of a particle in its plainest form.
20. [Math note] For an angle far below one radian, sin θ ≈ θ when θ is measured in radians (Section 0.3).
21. The bright fringes then lie at θ ≈ nλ/d, evenly spaced, λ/d apart in angle.
22. An experiment reported in 2013 carried out the two-slit experiment with single electrons and recorded every arrival.
23. Each electron arrives at the detector as a single dot, at one place, and no single dot shows anything of a wave.
24. The pattern is accordingly a property of many arrivals, not of one.
25. [Misconception] A natural first guess is that the fringes form because the electrons in the beam interfere with one another, as the ripples from two stones dropped into a pond do.
26. The 2013 apparatus also carried a movable mask that could close either slit, so that one experiment could compare one open slit with two.
27. Surprisingly, at the dark fringes fewer electrons arrive with two slits open than with one.
28. In a single experiment, electrons thus show two behaviors that classical physics keeps apart.
29. Duality does not mean that some electrons are waves and others particles, or that one electron switches between the two.
30. Which of the two behaviors we see depends on how the experiment is arranged.
31. Complementarity also says that the exclusion is not a weakness of this particular mask.
32. These statements describe what the experiments show, and they stop short of saying what an electron is between source and detector.
33. The rules of baseball allow a ball of 141.7 to 148.8 g, and we take a mass of 145 g, the middle of that range.
34. The wave of the ball is there, but nothing could reveal it.
35. An electron slowed to the speed of the ball, 40 m s⁻¹, has a de Broglie wavelength of 18 µm, about 360 times the width of the slits of Figure 13.2.

## Boxes, figures, equations, labels

- Boxes: Quick example, Worked example `ex-ch13-mat-davisson`, In practice "Seeing with electron
  waves", Common misconception (opener "A natural first guess is that …", as assigned); two Math
  notes. Four boxes, none adjacent to one of its own type.
- Figures: `fig-ch13-mat-paths` (TikZ schematic, path difference), `fig-ch13-mat-buildup` (computed,
  four strips, 10/100/1,000/7,000 electrons of one seeded run, dots rasterized inside the SVG for
  the 1,000 and 7,000 strips; SVG 200 KB), `fig-ch13-mat-slits` (computed histograms, both slits and
  one slit, 7,000 each, 20 µrad bins). Captions say "computed" and give the model (ideal far-field
  pattern: single-slit envelope of width 50 nm times two-slit fringes of spacing 280 nm, seed 134).
  CSVs: binned counts (120 rows each), not the 7,000 angles, to keep the HTML data table small.
- No table (the optional comparison table would repeat the numbers of the text).
- Equations: `eq-ch13-mat-debroglie`, `eq-ch13-mat-hbark`, `eq-ch13-mat-electron`,
  `eq-ch13-mat-grating`, `eq-ch13-mat-fringe`, as suggested.
- Terms: de Broglie relation, de Broglie wavelength, diffraction, electron diffraction, fringe
  (`\opchemterm{fringes}\index{fringe}`, because `\term` has no optional argument), wave–particle
  duality, complementarity. The chapter reader should resolve "diffraction" if 13.1 also terms it.
- The one forward pointer: "The theory turns this reading into a general rule in Section 14.2"
  (14.2's packet delivers it). No ψ, |ψ|², Schrödinger equation or uncertainty principle.
- Interactive (not added, per the rules): the build-up with a running count of electrons and a
  switch that closes one slit would help; Figures 13.2 and 13.3 are its static equivalent.

## Registry

**Values used** (all through `ch13_04.py`): constants h, e, m_e, c, N_A, k_B, a_0, **m_p** (for the
proton at 54 V); history.davisson-germer-1927 (data block), history.de-broglie-matter-waves-1924,
history.thomson-reid-electron-diffraction-1927, **history.stm-nobel-1986** (Ruska's half of the 1986
prize, In practice; added by the Chapters 15–16 registry agent), materials.double_slit_electrons,
species.Cu.K_alpha1_xray_nist, species.C2H6.bond_length_CC_cccbdb, species.N2/He/Ar molar_mass,
materials.baseball, standards.ounce_avoirdupois, standards.foot, **materials.visible_light**
(380–700 nm, In practice). **No registry value added.**

**Registry-check findings** (`work/ch13/flags_registry.json`), handled in the script's docstring:
- **N2** (spacing between electrons): the paper's 2.3 × 10⁶ m is printed as "the authors
  estimated"; the computed v/(1 Hz) is not printed, and nothing calls the paper wrong. The
  misconception box adds the computed flight time through the stored 30.5 cm (21 ns), which needs no
  rate, against "the next electron, on average, about 1 s later" (the detection rate).
- **N1** (air against vacuum): not relevant; Cu Kα1 is a vacuum value.
- **N8** (floats drop printed zeros): Cu Kα1 formatted to 154.06 pm explicitly.
- N3–N7, N9–N12 do not touch this section.

**Proposed registry additions (not made):**
1. The Davisson–Germer entry should state the normal incidence of the beam with a locator. The text
   says the beam "struck the crystal face head-on, along its normal", as the packet instructs; the
   registry statement implies it only through the grating formula 2.15 × sin 50° in `exact_wording`.
2. Bach et al. (2013): the observed result with one slit masked (the paper's own figure or wording).
   The text presents the one-slit comparison only as computed ("computed for the same parameters")
   and never claims what the experiment measured with one slit closed.
3. The relation λ = (150/V)^½ Å is quoted in the Davisson entry's source field (BSTJ p. 99); the
   Quick example says "Davisson wrote the same shortcut in … the angstrom" on that basis. A data
   field for it would make the check easier.

## Decisions and uncertainties

- **Degree sign.** Davisson's 50° (three times), the Bach fringe spacing 0.0102° and the 90° of
  C13.2 are printed as `\SI{…}{\degree}`, following Section 0.3's precedent; every calculation uses
  radians. The editor-in-chief's decision on ° for angles (notation.md §1 reserves ° for standard
  states) is pending; this section follows the instruction to use `\degree`.
- **Å.** Not printed as a unit; Davisson's 2.15 Å is printed as 0.215 nm, and "angstrom" appears once
  in words (Quick example).
- **Baseball mass and speed:** the middle of the rule's range (5.125 oz = 145 g, said so); 40 m s⁻¹
  "chosen as illustrative"; diameter 7.38 cm from the middle circumference. P13.6 uses 20 m s⁻¹
  (chosen, "tossed gently").
- **Chosen values, all said so in the text:** the 1 m opening for the ball, the 1 m screen
  distance, the 1 mm slit spacing, 10 kV for the microscope, the electron counts of the figures
  (7,000 is the stored 2 h × 1 Hz rounded to one figure, stated as "about as many as two hours at
  one electron per second deliver"), 100 V (P13.1), 0.200 nm (P13.3), 298 K and 20 K (C13.1).
- **Order-of-magnitude rule:** a mantissa above 10^½ rounds up (Section 11.1); hence the electron
  after 54 V (4.4 × 10⁶ m s⁻¹) is "about 10⁷", not the packet's 10⁶; the estimate then gives
  10⁻¹⁰ m, the true power of ten of 0.167 nm.
- **Interpretive statements** are hedged: "the plainest reading of the experiment", "these
  statements describe what the experiments show, and they stop short of saying what an electron
  is". The complementarity paragraph about "marking" the slit argues from the sum of two one-slit
  patterns; it names no experiment.
- **Thomson's rings** are explained generically ("rings … are what diffraction gives when the
  electrons cross many small crystals turned in all directions"), without claiming what Thomson's
  film was made of (not stored).
- **Electron microscope (In practice):** only Ruska's prize (registry), the diffraction limit as
  physics, a chosen 10 kV and the computed 12 pm (relativistic correction 0.5 percent, computed). No
  instrument specification.
- **Historical image:** none used. Proposal: the build-up figure of Bach et al., New J. Phys. 15,
  033018 (2013), which Crossref lists as CC BY 3.0; I did not verify the license on the publisher's
  article page or check the figure for third-party credits, so I did not add it. If added, Figure
  13.2 (computed) could stay as the second panel or be dropped.

## Notation used that is not in notation.md (for the chapter batch, format of §9)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *k* = 2π/*λ* | angular wavenumber; *p* = *ħk* | 13.1, 13.4 | proposed (as 13.1) |
| *m*, *v* | mass and speed of a particle (*m*<sub>e</sub> for the electron) | 13.4 | proposed |
| *E*<sub>k</sub> | kinetic energy, *E*<sub>k</sub> = *p*²/2*m* | 13.4 | proposed |
| *V* | accelerating potential difference, *E*<sub>k</sub> = *eV* (unit V kept apart: "54 V") | 13.4 | proposed |
| *d* | spacing of two slits (center to center) or of rows of surface atoms | 13.4 | proposed |
| *w* | width of one slit (C13.3, envelope zero at sin *θ* = *λ*/*w*) | 13.4 | proposed |
| *θ* | angle of a diffracted beam or fringe from the straight-through direction (from the normal for the crystal) | 13.4 | proposed |
| *n* = 0, ±1, … | order of a fringe or diffracted beam | 13.4 | proposed |
| *L* | distance from the slits to a screen (one sentence, *Lθ*) | 13.4 | proposed |
| *a*<sub>0</sub>, *m*<sub>p</sub> | Bohr radius (listed); proton mass (named in words only, not as a symbol) | 13.4 | — |

The path difference is kept in words. Collisions: *V* (volume in Part I, potential energy from
14.1), *d* (molecular diameter in Parts I–II), *θ* (Celsius temperature, contact angle, coverage),
*k* (rate constant), *n* (amount, quantum number), *L*: none meets its other meaning in this
section. *w* is work in Part I as lowercase *w*; it does not appear here.

## Builds and checks

- `build_figures.ps1`: compute script and `ch13_04_paths` (PDF + SVG, 6 text elements). All three
  figures rendered and looked at; label placement fixed in Figure 13.3 (leader to the dashed curve
  at a dark fringe) and the sketch made flatter.
- `build_print.ps1`: no undefined references; veraPDF
  `PASS …\sandboxes\s134\book_print.pdf ua2`. The two overfull boxes in the log are in the
  Chapter 19 and 20 opener stubs, not in this section.
- `tools/column_gaps.py … --pages 9-13`: 0 columns with a gap over 10 percent.
- `build_html.ps1`: "Conversion complete: No obvious problems"; Ch13.S4: 1 h1, 4 box titles,
  0 leftovers.
- axe (`tools/axe/audit_all.js`, FILTER `/^(Ch13\.S4|Ch13|Ch13\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  19 pages, 76 runs, **0 violations**; only `Chx1.html` (About the authors, the known front-matter
  overflow) is wider than 320 px. **How it was run:** the browser pane refused a new tab for about
  ten minutes (tab cap reached by other agents), so I ran the unchanged `audit_all.js` (FILTER line
  substituted) in a separate headless Chrome over the DevTools protocol, against the same
  `http://localhost:8770/sandboxes/s134/html/index.html` (scratch script
  `s134_axe_cdp.mjs`, own profile folder). The first run found the section page and the Chapter 13
  solutions page wider than 320 px (Eq. 13.4 with "n = 0, ±1, …" in the display, the 2mₑeV align,
  and ten long inline chains in the solutions); all were split, and the final run is clean.
  `axe.min.js` removed afterward.
- MathML: ħ is `ℏ`, mₑ is `<msub><mi>m</mi><mi mathvariant="normal">e</mi></msub>`, the square root
  is written as a power ½ (no radical sign), sin is an operator. Ch13.S4.html is 116 KB; the
  build-up SVG is 200 KB (dots of the two dense strips rasterized at 600 dpi inside the SVG).
