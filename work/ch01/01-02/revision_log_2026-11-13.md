# Section 1.2 revision log, 2026-11-13 (pilot on the editor-in-chief's notes)

Editor: Section 1.2 revision editor (claude-opus-5-5), sandbox `sandboxes/e12`. Input:
`work/ch01/os_notes_2026-11-13.md`, item 7 (Waterston). Items 1-6 belong to Section 1.1's editor.

## Storyline (private map; nothing of it is printed)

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

## Check 1 (before editing): paragraph first sentences, in order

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

## Check 2 (before editing): share of the section before the main result

Main result: Eq. 1.x `eq-ch01-spd-pressure`, p = Nm<v^2>/3V. Words before it: 304 of 3,015
(10.1%). The lead paragraph and the whole "Four assumptions" subsection came first.
`prose_stats`: 3,137 words, median sentence 22, 1 short opener (a table row, false positive),
3 colons (1.0 per 1k).

## What changed (sandbox e12)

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

## Sources for the Waterston passages (all opened 2026-11-13)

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

## Check 1 (after editing): paragraph first sentences, in order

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

## Check 2 (after editing): share of the section before the main result

Words before Eq. `eq-ch01-spd-pressure`: 256 of 3,242 (7.9%), down from 304 of 3,015 (10.1%),
although the Waterston paragraph (about 75 words) now comes first: the four assumptions moved
behind the result. The main result is on the first printed page of the section (page 7, right
column); v_rms (Eq. 1.11) is on page 8.

**Length.** `prose_stats`: 3,364 words (was 3,137; +227, +7.2%), all of it the two Waterston
passages (about 230 words); the rest of the section is unchanged in length. Median sentence 22,
1 short opener (the table-row false positive), 3 colons (0.9 per 1k), 1 short pair (unchanged).
One new short sentence, "Waterston's picture was right nonetheless.", closes the first
paragraph as a turn, not as an opener.

## Builds and checks (sandbox e12, 2026-11-13)

- `python -I compute/ch01/ch01_02.py`: runs, values unchanged (N2 at 298 K: v_mean 474.58 m/s,
  z 7.016e9 /s, lambda 67.64 nm). `build_figures.ps1`: done, no errors.
- `build_print.ps1`: veraPDF `PASS ...\sandboxes\e12\book_print.pdf ua2`. One overfull box
  (1.3 pt, in Chapter 10, not this section). 240 pages; Section 1.2 on printed pages 7-11.
- `tools/column_gaps.py --pages 7-11`: 0 columns with a gap over 10%.
- HTML (copy of `build_html.ps1` with `--timeout=2400`, started when one Perl process was
  running): "Conversion complete: No obvious problems" (only image-size warnings).
- axe-core (`tools/axe/audit_all.js`, FILTER `/^(Ch1\.S2|Ch1|Ch1\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  17 pages, 68 runs (320 px and 1000 px, details closed and open), 0 violations, no horizontal
  overflow at 320 px. `axe.min.js` removed afterward.
- Printed pages rendered at 110 dpi: `work/ch01/01-02/revision_pages/ch01_02_p007.png` to `_p011.png`
  (page 7 also shows the end of 1.1, page 11 the start of 1.3).

## Open points for the editor-in-chief

- The Waterston story is split in two: the rejection opens the section, the rediscovery closes
  the kinetic-theory part. Nothing is told twice. If one place is preferred, the closing
  paragraph can absorb the referee's words and the opening can return to the nitrogen numbers.
- The book does not name the referee; Brush names Lubbock, Rayleigh names nobody, and the
  manuscript reports were not read.
- No `A look back` box: the history runs in the text, as in Sections 1.4 and 4.3, keeping the
  section at four boxes.
