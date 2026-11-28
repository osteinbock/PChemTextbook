# Chapter 1 storyline pilot: reading notes (2026-11-14)

Companion to `pilot_reading_copy_2026-11-14.pdf` (before and after pages of 1.1 and 1.2). The pilot asked each editor for a private storyline (question, answer, three to six steps), an entry that tells the reader by the end of the first page where the section is going, detours moved to boxes, different openings for 1.1 and 1.2, and two checks before and after: the paragraph first sentences in order, and the share of words before the main result. Nothing in spec/ changed; the revisions sit in sandboxes/e11 and e12 until the editor-in-chief decides. Extracted verbatim from the two revision logs.

---

# Section 1.1

## Section 1.1: Storyline (private map, written before editing)

- **Question.** What one equation describes every gas at low pressure, and what must its pressure
  and temperature mean for it to hold?
- **Answer.** The equation of state pV = nRT (per molecule pV = N k_B T, R = N_A k_B, exact since
  2019), a limiting law whose special cases are Boyle's, Charles's and Avogadro's laws; p is the
  absolute pressure, measured for instance by the height of a liquid column (p = ρgh), T is
  counted from absolute zero, and in a mixture each gas contributes the partial pressure x_B p.
- **Steps** (one subsection each, after the lead):
  0. Lead: the four quantities of a gas are tied together, and at low pressure the tie is the same
     for every gas (one mole of H2 and of CO2 fill the same 25 L); that tie is pV = nRT; it needs
     absolute p and T from absolute zero, and extends to mixtures.
  1. *The ideal gas law*: what an equation of state is, then pV = nRT and R, its per-molecule form,
     R exact since 2019 (history aside), then the general-chemistry laws as consequences
     (∝ explained), the limiting law, the ideal gas, the molar volume, examples.
  2. *Pressure*: what the p in the law is and how it is measured: force per area, the atmosphere as
     the weight of the air above (Guericke), a liquid column p = ρgh and the barometer (0.76 m of
     mercury, 10.4 m of water, mmHg and torr), absolute against gauge pressure, and hence which R.
  3. *Temperature*: why the T in the law starts at absolute zero: gas volumes at fixed pressure
     extrapolate to zero at −273.15 °C; kelvin, and Celsius in one equation; the misconception.
  4. *Mixtures and partial pressures*: each gas contributes x_B p (Dalton); air, Everest, a diver
     (ρgh returns: 10.2 m of water per bar).

**How 1.1 opens.** With a plain claim, not a puzzle and not the bare result: the pressure, volume,
temperature and amount of a gas are tied together, so fixing three fixes the fourth (the idea of an
equation of state). The striking number (H2 and CO2, a factor of 22 in mass, the same 25 L) comes
second as evidence that the tie is the same for every gas, and the lead names pV = nRT in its fourth
sentence; the equation is displayed in the first subsection, on the first printed page. The old
opening led with the number; Section 1.2's current opening also leads with a striking number (one
nitrogen molecule, fast but going nowhere), so 1.1 no longer opens like it.

## Section 1.1: Checks before editing

Measured with a script that follows `tools/prose_stats.py` (key idea excluded, floats dropped);
the share counts words before the first pV = nRT outside the key idea.

First sentences of the paragraphs, in order (before):

1. A mole of hydrogen and a mole of carbon dioxide differ in mass by a factor of 22, yet at 300 K and 1.00 bar each fills about 25 L.
2. A gas pushes on every surface it touches, and the force on a piece of wall divided by the area of that piece is the pressure p.
3. The pascal is a small unit for gas pressures, so this book uses the bar, which is exactly 100,000 Pa.
4. Pressure gauges measure the bending of a diaphragm or of a curved metal tube, or the height of a liquid column.
5. When a warm body touches a cool one, energy flows from the warmer to the cooler until the flow stops and the two reach thermal equilibrium.
6. Gases make particularly good thermometers, because at low pressure they all respond to temperature in the same way.
7. The thermodynamic temperature T starts from absolute zero and is measured in kelvin.
8. (Math note) Two quantities are proportional, V ∝ T, when their ratio stays constant, so that V = constant × T and the graph of V against T is a straight line through the origin.
9. Accordingly, once the temperature is counted from absolute zero, the straight lines of Figure 1.2 become proportionalities, and this proportionality is Charles's law.
10. (Misconception) Many students expect that heating a gas from 20.0 °C to 40.0 °C at constant pressure doubles its volume, because the temperature has doubled.
11. General chemistry describes the behavior of gases at low pressure with three proportionalities, each found with two of the four variables held fixed.
12. We now combine the first two into a single statement for a fixed amount of gas.
13. The gas constant is the product of the Avogadro constant N_A and the Boltzmann constant k_B, which is the gas constant per molecule.
14. (Math note) To solve pV = nRT for one variable, apply the same operation to both sides.
15. The ideal gas law contains the gas laws of general chemistry as special cases.
16. Real gases obey Eq. 1.3 only approximately; the ideal gas law is a limiting law, which every gas approaches more closely the lower its pressure.
17. Dividing Eq. 1.3 by n removes the size of the sample and gives the molar volume V_m = V/n, which for an ideal gas is …
18. (Quick example) With R in liter-bar units, the product RT at 273.15 K is 22.711 L bar mol⁻¹.
19.–22. (Worked example) A cylinder in a welding shop has lost its label. / Method / Answer / Your turn
23. Air, natural gas, exhaled breath, and the gas in a reactor are all mixtures, and their composition is best stated by amount.
24. The definition in Eq. 1.7 holds for any gas mixture, and for a mixture of ideal gases it acquires a physical meaning.
25. The most familiar gas mixture is the atmosphere, whose main components at sea level are listed in Table 1.1 for dry air.
26. (Quick example) On the summit of Mount Everest the air pressure was measured as 253.0 Torr.
27. A climber on the summit therefore breathes air of normal composition at a much lower oxygen partial pressure, and the lungs respond to the partial pressure, not to the mole fraction.

Read as an argument, sentences 2–12 build pressure, temperature, absolute zero and a two-step
combination of Boyle and Charles without saying what they are for; the equation arrives at 13.

**Share before pV = nRT (before): 1,190 of 2,353 words = 51%.**
`prose_stats` (before): 2,447 words, 110 sentences, median 22, 1 colon (0.4 per 1k), 0 short
openers in running text.

## Section 1.1: What changed, by note item

| Item | Decision | What changed |
| --- | --- | --- |
| 1 The ∝ sign | done | The proportionality Math note now sits at the first use of ∝ (Boyle's law, p ∝ 1/V, in *The ideal gas law*) and reads the sign: "written V ∝ T, where the sign ∝ reads "is proportional to."" Three sentences; the old fifth sentence (V against θ is linear but not proportional) moved to the Temperature subsection, where the figure is. |
| 2 Opening of the ideal gas law | done, with a reorder | *The ideal gas law* is now the first subsection and opens with what an equation of state is, then displays pV = nRT (Eq. ideal-gas law), then derives Boyle's (with its i/f form), Charles's and Avogadro's laws, the gas thermometer and the combined form p_f V_f/T_f = p_i V_i/T_i as consequences. The two-step Boyle-then-Charles derivation and the paragraph "General chemistry describes … three proportionalities" are gone. History: a two-sentence aside on R, a measured constant until the SI revision of May 20, 2019, exact since (registry history `si-2019-defining-constants`; no new entry). Pressure and Temperature now follow as "what p and T in the law must mean". |
| 3 R = N_A k_B paragraph | done | Rewritten plainly: written for the number of molecules N, with N = n N_A, the law reads pV = N k_B T, where k_B is the Boltzmann constant and R = N_A k_B (k_B is the gas constant per molecule). The liter-bar derivation of R shrank to one clause ("a liter-bar is 100 J"). |
| 4 Which R | done | New paragraph closing *Pressure*, after atm is defined: 8.3145 J K⁻¹ mol⁻¹, 0.083145 L bar K⁻¹ mol⁻¹ and 0.082057 L atm K⁻¹ mol⁻¹ are one constant in different units; pick the one matching the units of p and V, or work in SI; this book uses the first two. The L atm value is new (`s11-R-latm`, 5 significant figures like the other two; OS's note wrote 0.08206). |
| 5 Mole fraction x_B | done | y_B → x_B in Eq. mole fraction, Eq. partial pressure, the sum, Table 1.1 header and note, the Everest Quick example, and the heliox solution (`ch01_01_solutions.tex`). Compute keys keep their old names (`s11-air-y-…`, not printed). Not touched: 7.4 and 8.4, and any 1.2–1.4 uses (other sections). |
| 6 Hydrostatic pressure | done | New paragraph in *Pressure*: a column of height h and density ρ presses on its base with p = ρgh (new label `eq-ch01-ide-hydrostatic`, for 6.3 and 6.4 to cite), the excess pressure at depth, the mercury barometer (ρ = 13,533 kg m⁻³ at 298 K from the registry's molar mass and molar volume, as in 6.4; 1 atm holds about 0.76 m), a water barometer would need 10.4 m, mmHg and the torr (760 Torr = 1 atm, close to 1 mmHg). The term "hydrostatic pressure" is \term-ed (index entry). It returns in the last Mixtures paragraph: every 10.2 m of fresh water adds 1 bar for a diver. All numbers through `\val` from the script (`s11-g`, `s11-hg-rho`, `s11-w-rho`, `s11-hg-h`, `s11-w-h`, `s11-w-hbar`, `s11-w-dp`), computed from the printed inputs. The column height is printed to two figures ("about 0.76 m") on purpose: with mercury at 298 K the column is 0.763 m, and the registry has no 0 °C mercury density, so the text does not claim that 760 mm follows from it. |

Other changes, for the pilot goals and the common brief:

- (c) Detours shrunk: the θ/°C passage lost the quantity-calculus explanation, the reverse
  conversion and the triple point in °C (Eq. Celsius and its label stay); pressure units now serve
  the barometer step (atm → mercury column → mmHg → torr). No box fits unit conventions under the
  fixed box types, so they shrank rather than moved.
- Misconception box opener "Many students expect" → "It is tempting to think that" (spec
  2026-11-13: never "Many students"; 1.2–1.4 boxes still open with "Many students", for their
  editors and the chapter editor).
- Molar volume is now defined (\term) in the limiting-law paragraph, where it is first used; the
  ideal-gas definition and Eq. molar volume follow it. The "small spread of the meeting points"
  clause went, because the figure now comes later.
- Compute script: the local `sig()` replaced by the shared one in `compute/registry.py` (output
  checked identical before the new values were added); new values listed above; docstring updated.
- Labels: every existing label kept (`sec-ch01-ideal`, `eq-ch01-ide-law/-boyle/-combined/-vm/
  -celsius/-molefrac/-partial/-dalton`, `fig-ch01-ide-hemispheres/-charles`, `tab-ch01-ide-air`,
  `ex-ch01-ide-density`); one added (`eq-ch01-ide-hydrostatic`). Equation numbers shift (the law
  is now Eq. 1.1), which only matters for printed references, all via \ref.
- Symbols ρ (density) and g (acceleration of free fall) are not in `spec/notation.md`; 6.3 and 6.4
  already use them the same way. Noted for the editor-in-chief, no spec change proposed (pilot rule).
- Length: 2,353 → 2,344 words by the arc script (prose_stats 2,447 → 2,438), within 1%.

## Section 1.1: Checks after editing

First sentences of the paragraphs, in order (after):

1. The pressure, volume, temperature, and amount of a gas are tied to one another, so that fixing any three of them fixes the fourth.
2. *(The ideal gas law)* A relation that ties the pressure of a substance to its volume, temperature, and amount is an equation of state.
3. (Math note) To solve pV = nRT for one variable, apply the same operation to both sides.
4. The ideal gas law can also be written for the number of molecules N instead of the amount.
5. The gas laws of general chemistry follow from Eq. 1.1 when two of the four variables are held fixed.
6. (Math note) Two quantities are proportional when their ratio stays constant, written V ∝ T, where the sign ∝ reads "is proportional to."
7. Real gases obey Eq. 1.1 only approximately; the ideal gas law is a limiting law, which every gas approaches more closely the lower its pressure.
8. (Quick example) With R in liter-bar units, the product RT at 273.15 K is 22.711 L bar mol⁻¹.
9.–12. (Worked example) A cylinder in a welding shop has lost its label. / Method / Answer / Your turn
13. *(Pressure)* A gas pushes on every surface it touches, and the force on a piece of wall divided by the area of that piece is the pressure p that enters the ideal gas law.
14. Air at sea level is at a pressure close to the standard atmosphere, defined as 1 atm = 101,325 Pa, or 1.01325 bar.
15. A column of liquid presses on its base in the same way, by its weight.
16. Most other pressure gauges measure the bending of a diaphragm or of a curved metal tube.
17. Because pressure comes in several units, so does the gas constant.
18. *(Temperature)* When a warm body touches a cool one, energy flows from the warmer to the cooler until the flow stops and the two reach thermal equilibrium.
19. Gases make particularly good thermometers, because at low pressure they all respond to temperature in the same way, and they also show where the temperature in the ideal gas law must start.
20. The thermodynamic temperature T is counted from absolute zero and measured in kelvin, and on this scale the triple point of water, where ice, liquid water, and water vapor coexist, lies at 273.16 K.
21. (Misconception) It is tempting to think that heating a gas from 20.0 °C to 40.0 °C at constant pressure doubles its volume, because the temperature has doubled.
22. *(Mixtures)* Air, natural gas, exhaled breath, and the gas in a reactor are all mixtures, and their composition is best stated by amount.
23. The definition in Eq. 1.8 holds for any gas mixture, and for a mixture of ideal gases it acquires a physical meaning.
24. The most familiar gas mixture is the atmosphere, whose main components at sea level are listed in Table 1.1 for dry air.
25. (Quick example) On the summit of Mount Everest the air pressure was measured as 253.0 Torr.
26. A climber on the summit therefore breathes air of normal composition at a much lower oxygen partial pressure, and the lungs respond to the partial pressure, not to the mole fraction.

Read as an argument: the tie (1), the equation that is the tie (2–7), using it (8–12), what its p
is and how it is measured (13–17), why its T starts at absolute zero (18–21), mixtures (22–26).
Weakest link: 18, the thermal-equilibrium opener of *Temperature*, still reads as a definition
rather than a step; 19 carries the step ("show where the temperature in the ideal gas law must
start").

**Share before pV = nRT (after): 169 of 2,343 words = 7%** (before: 51%). The formula is displayed
as Eq. 1.1 on the first printed page (printed p. 4, left column); the key idea above the lead also
carries it, in both versions.
`prose_stats` (after): 2,437 words (before 2,447), 105 sentences, median 22, 7 short sentences
(2.9 per 1k), 1 colon (0.4 per 1k), 0 short openers in running text (the two it lists are the table
header and table note, as before).

## Section 1.1: For the editor-in-chief

- The section now runs the law first and its variables after: lead → the ideal gas law (with the
  general-chemistry laws as consequences) → Pressure → Temperature → Mixtures. That reverses the
  outline's "pressure and temperature as measured quantities; the gas laws combined" order; the
  scope is unchanged.
- ρ and g are used without a notation.md row (as in 6.3 and 6.4).
- "Before you start" of Chapter 1 and the misconception openers in 1.2–1.4 ("Many students") are
  outside this section.


---

# Section 1.2

## Section 1.2: Storyline (private map; nothing of it is printed)

- **Question.** What are the molecules of a gas doing, that the gas has a pressure and a
  temperature, and how fast and how far do they move?
- **Answer.** They fly at hundreds of meters per second with speeds spread over the
  Maxwell-Boltzmann distribution; their impacts on the walls are the pressure, their mean
  translational kinetic energy is (3/2)k_B T, and at 1 bar each one collides billions of times a
  second, covering only a few hundred of its own diameters between collisions.
- **Steps, one per subsection.**
  1. *Pressure from molecular impacts*: the momentum delivered to a wall gives
     pV = (1/3)Nm<v^2>; the kinetic model is stated as the conditions of that result.
  2. *Temperature as molecular motion*: comparing with pV = nRT gives (1/2)m<v^2> = (3/2)k_B T and
     v_rms; Waterston's story closes the kinetic-theory part (he had this result in 1845; what he
     missed, the distribution, is the next step).
  3. *How molecular speeds are distributed*: speeds spread; the Maxwell-Boltzmann distribution and
     its steep high-speed tail.
  4. *Three measures of molecular speed*: v_mp, v_mean and v_rms, and which question calls for which.
  5. *Collisions and the mean free path*: sigma, z and lambda, ending on the nitrogen numbers the
     section opens with.

**How 1.2 opens.** With a historical episode: Waterston's paper reaching the Royal Society on
December 11, 1845, and a referee's verdict that it was "nothing but nonsense". The next paragraph
says where the section is going (pressure from impacts, temperature as kinetic energy, speeds
and collisions) and gives the striking nitrogen numbers (fast, yet only about 200 diameters
between collisions). Section 1.1 opens with what an equation of state is and pV = nRT; 1.2
neither opens that way nor follows that arc (it states its result on the first page and derives
it from a mechanism).

## Section 1.2: Check 1 (before editing): paragraph first sentences, in order

From `src/ch01_02.tex` as merged (commit db3e651), by a scratch script that strips math the
way `tools/prose_stats.py` does (X = inline math, EQ = display; boxes included).

     1. A nitrogen molecule in the air around us moves fast but gets almost nowhere.
     2. The kinetic model of a gas rests on four assumptions.
     3. A molecule that strikes a wall and bounces back pushes on it briefly, and the wall of a container receives a rapid succession of such pushes.
     4. We assume the kinetic model and consider a flat patch of wall of area X, perpendicular to the X axis, in a container of volume X that holds X molecules.
     5. A molecule that hits the wall with X leaves it elastically with X, so its momentum along X changes from X to X.
     6. According to Eq. eq-ch01-spd-pressure, the pressure has two ingredients, the number of molecules per unit volume, X, called the number density, and their mean squared speed.
     7. The ideal gas law of Section sec-ch01-ideal gives the pressure in terms of temperature, and Eq. eq-ch01-spd-pressure gives it in terms of molecular motion.
     8. Accordingly, the temperature of an ideal gas is a measure of the mean translational kinetic energy of its molecules, and of nothing else.
     9. Because the molecules of the kinetic model exert no forces on one another between collisions, no energy is stored in their interactions.
    10. A typical molecular speed follows from Eq. eq-ch01-spd-ke as well, because the square root of X, the root-mean-square speed, is itself a speed.
    11. Collisions exchange energy between molecules all the time, so their speeds are not equal but spread out.
    12. The integral X adds up strips of width X and height X, so it is the area under the curve of X between the speeds X and X.
    13. A distribution function such as X is a probability density, with units of inverse speed (X); only the product of X and a width of speed is a fraction.
    14. For an ideal gas at temperature X, the distribution of speeds is the Maxwell--Boltzmann distribution, EQ where X is again the molar mass in kilograms per mole.
    15. The distribution has two factors that depend on the speed, and each has a physical reading.
    16. The exponential function X equals 1 at X and falls toward 0 as X grows, to s12-exp1 at X and s12-exp4 at X.
    17. The two factors compete, and their product has a single peak (Figure fig-ch01-spd-mb).
    18. In Figure fig-ch01-spd-mb the area under the \val{s12-T}{} curve beyond \val{s12-vcut}{} is only s12-fig-cold-pct\% of the total, while at \val{s12-Thot}{} it is s12-fig-hot-pct\%.
    19. Many students picture the temperature of a gas as the speed of its molecules, as if every molecule in a warm gas moved faster than every molecule in a cold one.
    20. A distribution as broad as that of Figure fig-ch01-spd-mb has no single speed, and three typical speeds are in common use.
    21. At a peak of a smooth curve the tangent is horizontal, so the derivative there is zero.
    22. For X the factor X is not zero and an exponential is never zero, so the derivative vanishes only where X; the exponent at the peak equals 1 and EQ The mean speed is the average of the speed over the distribution of Eq. eq-ch01-spd-mb, X, and the integral gives EQ The same kind of integral of X returns X, the square of the root-mean-square speed of Eq. eq-ch01-spd-vrms.
    23. The three speeds stand in the fixed ratio X, and for nitrogen at \val{s12-T}{} they are \val{s12-n2-vmp}{}, \val{s12-n2-vmean}{}, and \val{s12-n2-vrms}{}.
    24. To check Eqs. eq-ch01-spd-vmean and eq-ch01-spd-vrms without the integrals, we cut the area under the \val{s12-T}{} curve of nitrogen into s12-qe-nstrips strips \val{s12-qe-width}{} wide, from 0 to \val{s12-qe-top}{}, and sum them in a short program.
    25. For collisions the size of the molecules matters, and we now treat them as hard spheres of diameter X.
    26. We follow one molecule through the gas and for the moment hold the others still while it moves past them at the speed X.
    27. In fact the other molecules move too, and the speed that matters is the speed at which two molecules approach each other.
    28. The collision diameters in Table tab-ch01-spd-collisions cannot be measured directly; they come from the measured viscosity of each gas, which depends on how far its molecules travel between collisions, converted to a diameter with the hard-sphere model.
    29. Calculate the mean speed, the collision frequency, and the mean free path of nitrogen molecules at \val{s12-T}{} and \val{s12-p}{}, taking the collision diameter as \val{s12-n2-d-nm}{}.
    30. Find X from Eq. eq-ch01-spd-vmean, the cross-section from Eq. eq-ch01-spd-sigma, and the number density from the ideal gas law, X.
    31. With X from the calculation of X above, Eq. eq-ch01-spd-vmean gives EQ so X (\val{s12-n2-vmean}{} to three figures) and X X.
    32. Calculate the collision frequency and the mean free path of carbon dioxide at \val{s12-yt-T}{} and \val{s12-yt-p}{}, with the collision diameter of Table tab-ch01-spd-collisions. [Answer: X \per\second, X]
    33. Both the collision frequency and the mean free path follow the number density, X.

## Section 1.2: Check 2 (before editing): share of the section before the main result

Main result: Eq. 1.x `eq-ch01-spd-pressure`, p = Nm<v^2>/3V. Words before it: 304 of 3,015
(10.1%). The lead paragraph and the whole "Four assumptions" subsection came first.
`prose_stats`: 3,137 words, median sentence 22, 1 short opener (a table row, false positive),
3 colons (1.0 per 1k).

## Section 1.2: What changed (sandbox e12)

| Where | Change | Why |
| --- | --- | --- |
| `src/ch01_02.tex`, opening | New first paragraph: Waterston's paper received by the Royal Society on December 11, 1845, the referee's "nothing but nonsense, unfit even for reading before the Society", not published; "Waterston's picture was right nonetheless." Second paragraph states where the section goes (pressure from impacts, temperature as mean translational kinetic energy, speeds and collisions) and keeps the nitrogen numbers. The old closing sentences of the lead ("A simple model of molecules in motion ... yields ...") are folded into it | Note 7; goals (b) and (d) |
| `src/ch01_02.tex`, "Four assumptions about molecules in motion" | Subsection heading removed; the paragraph (unchanged apart from its first sentence, "The average rests on the kinetic model of a gas, which makes four assumptions") now follows Eq. `eq-ch01-spd-pressure` inside "Pressure from molecular impacts", as the conditions of the result, before the Derivation box | Goal (c): the assumptions were a bottom-up step before the result; now result first, conditions after. `\term{kinetic model}` kept (Section 2.3 cites "the kinetic model of Section 1.2") |
| `src/ch01_02.tex`, end of "Temperature as molecular motion" | New paragraph after the v_rms / Graham paragraph: Waterston's paper already held Eq. `eq-ch01-spd-ke`'s message (equal mean kinetic energies of light and heavy molecules); he died in 1883; Rayleigh, secretary of the Royal Society, found the manuscript through Waterston's later article on sound and published it in the Philosophical Transactions in 1892, judging that the omission "probably retarded the development of the subject by ten or fifteen years"; Waterston did not anticipate the distribution of speeds that Maxwell established | Note 7 ("perhaps at the end of the kinetic theory section"); its last sentence hands over to the next subsection (the distribution) |
| `src/ch01_02.tex`, Common misconception | "Many students picture ..." becomes "It is tempting to picture ..." | `spec/style_guide.md` §9 and `formatting.md` §5 (never "Many students"; vary the opener; 1.1, 1.3 and 1.4 open with "Many/Some students") |
| `registry/data.json`, `history` | Five new keys: `waterston-life`, `waterston-memoir-1845`, `waterston-referee-1846`, `waterston-equal-energies`, `rayleigh-waterston-1892`, each with source, locator, exact wording and `added_by` | Every date and quotation in the new passages; no existing entry touched |

Not changed: every label (none renamed; `grep` of `book/src` shows other sections cite
`sec-ch01-speeds`, `fig-ch01-spd-mb`, and the practice and solutions files cite eight equation, table and example
labels); the compute script (no new number is needed; years and quotations are history from
the registry, typed as in Sections 1.4 and 4.3); practice items and solutions. **Mole fraction:**
Section 1.2 uses no mole fraction (no y_B or x_B in the text, practice, solutions or script), so
nothing to change. Item 7 asks for no image, and no instructive free image exists: the only
Waterston images found are portraits (not allowed bare, `figures_and_accessibility.md` §1a).
*Proposal only, not downloaded:* the first page of the 1892 paper (archive.org item
`philtrans04661231`, public-domain mark, published 1892), which shows "Received December 11,
1845,—Read March 5, 1846" above "Introduction by Lord Rayleigh"; I would not add it, since it is
a page of type rather than an experiment or result.

## Section 1.2: Sources for the Waterston passages (all opened 2026-11-13)

1. **Primary.** J. J. Waterston, "On the Physics of Media that are Composed of Free and Perfectly
   Elastic Molecules in a State of Motion", with an introduction by Lord Rayleigh, Sec.R.S.,
   *Phil. Trans. R. Soc. Lond. A* 183, 1–79 (1892), doi:10.1098/rsta.1892.0001. The publisher's
   PDF sits behind a bot-check page (not bypassed); read instead in the free scan at
   https://archive.org/details/philtrans04661231 (public-domain mark). Quotations checked on the
   page images: p. 1 (received December 11, 1845, read March 5, 1846; Sec.R.S.; the 1858 paper on
   sound), p. 2 ("the paper is nothing but nonsense, unfit even for reading before the Society";
   "probably retarded the development of the subject by ten or fifteen years"), p. 3 (vis viva;
   statement VII on mean square velocity; law of equal energies published 1851), p. 4 ("no
   anticipation of the law of distribution of velocities established by Maxwell"). Introduction
   dated December 1891 (p. 5, OCR text).
2. **Reliable secondary.** S. G. Brush, "Waterston, John James", *Complete Dictionary of
   Scientific Biography* (Scribner's, 2008), open copy at
   https://mathshistory.st-andrews.ac.uk/DSB/Waterston.pdf: born Edinburgh 1811, died near
   Edinburgh June 18, 1883; civil-engineering training; naval instructor to the East India
   Company's cadets at Bombay from 1839 to 1857; attributes "nothing but nonsense" to John William
   Lubbock and the milder report to Baden Powell.
3. **Archive catalog.** Royal Society, Science in the Making, RR/1/76 and RR/1/77 (referees'
   reports, 1846; RR/1/77 "Not recommended for publication in Philosophical Transactions"). The
   catalog description was read; the manuscript reports themselves were not transcribed, so the
   book does not name the referee (Rayleigh does not either).

## Section 1.2: Check 1 (after editing): paragraph first sentences, in order

     1. On December 11, 1845, the Royal Society of London received a paper by John James Waterston, a Scottish engineer who was then teaching naval cadets in Bombay.
     2. Impacts of molecules on the walls account for the pressure of a gas, and comparing that pressure with the ideal gas law of Section sec-ch01-ideal shows that temperature measures the mean translational kinetic energy of the molecules.
     3. A molecule that strikes a wall and bounces back pushes on it briefly, and the wall of a container receives a rapid succession of such pushes.
     4. The average rests on the kinetic model of a gas, which makes four assumptions.
     5. We assume the kinetic model and consider a flat patch of wall of area X, perpendicular to the X axis, in a container of volume X that holds X molecules.
     6. A molecule that hits the wall with X leaves it elastically with X, so its momentum along X changes from X to X.
     7. According to Eq. eq-ch01-spd-pressure, the pressure has two ingredients, the number of molecules per unit volume, X, called the number density, and their mean squared speed.
     8. The ideal gas law of Section sec-ch01-ideal gives the pressure in terms of temperature, and Eq. eq-ch01-spd-pressure gives it in terms of molecular motion.
     9. Accordingly, the temperature of an ideal gas is a measure of the mean translational kinetic energy of its molecules, and of nothing else.
    10. Because the molecules of the kinetic model exert no forces on one another between collisions, no energy is stored in their interactions.
    11. A typical molecular speed follows from Eq. eq-ch01-spd-ke as well, because the square root of X, the root-mean-square speed, is itself a speed.
    12. Waterston's rejected paper of 1845 already held the central message of Eq. eq-ch01-spd-ke.
    13. Collisions exchange energy between molecules all the time, so their speeds are not equal but spread out.
    14. The integral X adds up strips of width X and height X, so it is the area under the curve of X between the speeds X and X.
    15. A distribution function such as X is a probability density, with units of inverse speed (X); only the product of X and a width of speed is a fraction.
    16. For an ideal gas at temperature X, the distribution of speeds is the Maxwell--Boltzmann distribution, EQ where X is again the molar mass in kilograms per mole.
    17. The distribution has two factors that depend on the speed, and each has a physical reading.
    18. The exponential function X equals 1 at X and falls toward 0 as X grows, to s12-exp1 at X and s12-exp4 at X.
    19. The two factors compete, and their product has a single peak (Figure fig-ch01-spd-mb).
    20. In Figure fig-ch01-spd-mb the area under the \val{s12-T}{} curve beyond \val{s12-vcut}{} is only s12-fig-cold-pct\% of the total, while at \val{s12-Thot}{} it is s12-fig-hot-pct\%.
    21. It is tempting to picture the temperature of a gas as the speed of its molecules, as if every molecule in a warm gas moved faster than every molecule in a cold one.
    22. A distribution as broad as that of Figure fig-ch01-spd-mb has no single speed, and three typical speeds are in common use.
    23. At a peak of a smooth curve the tangent is horizontal, so the derivative there is zero.
    24. For X the factor X is not zero and an exponential is never zero, so the derivative vanishes only where X; the exponent at the peak equals 1 and EQ The mean speed is the average of the speed over the distribution of Eq. eq-ch01-spd-mb, X, and the integral gives EQ The same kind of integral of X returns X, the square of the root-mean-square speed of Eq. eq-ch01-spd-vrms.
    25. The three speeds stand in the fixed ratio X, and for nitrogen at \val{s12-T}{} they are \val{s12-n2-vmp}{}, \val{s12-n2-vmean}{}, and \val{s12-n2-vrms}{}.
    26. To check Eqs. eq-ch01-spd-vmean and eq-ch01-spd-vrms without the integrals, we cut the area under the \val{s12-T}{} curve of nitrogen into s12-qe-nstrips strips \val{s12-qe-width}{} wide, from 0 to \val{s12-qe-top}{}, and sum them in a short program.
    27. For collisions the size of the molecules matters, and we now treat them as hard spheres of diameter X.
    28. We follow one molecule through the gas and for the moment hold the others still while it moves past them at the speed X.
    29. In fact the other molecules move too, and the speed that matters is the speed at which two molecules approach each other.
    30. The collision diameters in Table tab-ch01-spd-collisions cannot be measured directly; they come from the measured viscosity of each gas, which depends on how far its molecules travel between collisions, converted to a diameter with the hard-sphere model.
    31. Calculate the mean speed, the collision frequency, and the mean free path of nitrogen molecules at \val{s12-T}{} and \val{s12-p}{}, taking the collision diameter as \val{s12-n2-d-nm}{}.
    32. Find X from Eq. eq-ch01-spd-vmean, the cross-section from Eq. eq-ch01-spd-sigma, and the number density from the ideal gas law, X.
    33. With X from the calculation of X above, Eq. eq-ch01-spd-vmean gives EQ so X (\val{s12-n2-vmean}{} to three figures) and X X.
    34. Calculate the collision frequency and the mean free path of carbon dioxide at \val{s12-yt-T}{} and \val{s12-yt-p}{}, with the collision diameter of Table tab-ch01-spd-collisions. [Answer: X \per\second, X]
    35. Both the collision frequency and the mean free path follow the number density, X.

Read as the argument: 1-2 (a rejected paper; what its picture explains, and the striking
nitrogen numbers), 3-7 (pressure from impacts, its conditions, its derivation, its meaning),
8-12 (temperature as kinetic energy, the energy of an ideal gas, v_rms, Waterston's result and
Rayleigh's rediscovery, ending on the missing distribution), 13-21 (the distribution),
22-26 (three speeds), 27-35 (collisions, back to the nitrogen numbers).

## Section 1.2: Check 2 (after editing): share of the section before the main result

Words before Eq. `eq-ch01-spd-pressure`: 256 of 3,242 (7.9%), down from 304 of 3,015 (10.1%),
although the Waterston paragraph (about 75 words) now comes first: the four assumptions moved
behind the result. The main result is on the first printed page of the section (page 7, right
column); v_rms (Eq. 1.11) is on page 8.

**Length.** `prose_stats`: 3,364 words (was 3,137; +227, +7.2%), all of it the two Waterston
passages (about 230 words); the rest of the section is unchanged in length. Median sentence 22,
1 short opener (the table-row false positive), 3 colons (0.9 per 1k), 1 short pair (unchanged).
One new short sentence, "Waterston's picture was right nonetheless.", closes the first
paragraph as a turn, not as an opener.

## Section 1.2: Open points for the editor-in-chief

- The Waterston story is split in two: the rejection opens the section, the rediscovery closes
  the kinetic-theory part. Nothing is told twice. If one place is preferred, the closing
  paragraph can absorb the referee's words and the opening can return to the nitrogen numbers.
- The book does not name the referee; Brush names Lubbock, Rayleigh names nobody, and the
  manuscript reports were not read.
- No `A look back` box: the history runs in the text, as in Sections 1.4 and 4.3, keeping the
  section at four boxes.

