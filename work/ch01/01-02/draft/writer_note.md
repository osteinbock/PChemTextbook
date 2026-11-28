# Writer note: Section 1.2 Molecular speeds and collisions

Writer, sprint wave 1, 2026-11-11. Sandbox `sandboxes/s12`.

## Files

| File | Contents |
| --- | --- |
| `src/ch01_02.tex` | the section (label `sec-ch01-speeds`) |
| `src/ch01_02_exercises.tex` | E1.1–E1.6, P1.1–P1.2 (numbers will shift when the chapter is merged) |
| `src/ch01_02_solutions.tex` | full worked solutions |
| `compute/ch01/ch01_02.py` | every number; writes `compute/out/ch01_02.tex`, the figure and its CSV |
| `figures/ch01_02_mb_speeds.{pdf,svg,csv}` | Maxwell–Boltzmann distribution of N2 at 298 K and 1000 K, tails above 1000 m/s shaded (matplotlib) |
| `figures/src/ch01_02_cylinder.tex` → `figures/ch01_02_cylinder.{pdf,svg}` | collision cylinder (TikZ schematic) |

Boxes (four): Derivation 1.1 (pressure from impacts), Common misconception (temperature as the
speed of every molecule), Quick example (numerical check of the mean and rms speeds), Example 1.1
(mean speed, collision frequency and mean free path of N2 at 298 K and 1 bar). Four Math notes:
probability distributions, the exponential function, reading an integral as an area (required by
Section 2.2), and the product and chain rules (used for the most probable speed). One table
(molar mass, mean speed, collision diameter, mean free path for five gases).

## Things Chapter 2 relies on, all present

- 3/2 k_B T per molecule and 3/2 RT per mole, from comparing the pressure of the kinetic model with
  pV = nRT (Eq. for the mean kinetic energy).
- A plain statement that with no forces between the molecules the energy of an ideal gas is the
  energy of molecular motion, fixed by T.
- The Math note "reading an integral as an area".
- "kinetic model" is a defined term (`\term`). Nothing on heat capacities, rotation or vibration
  beyond one sentence saying polyatomic molecules also rotate and vibrate and that this energy
  depends on T alone in an ideal gas.

## Notation proposals (spec/notation.md §9; none of these is in the registry)

| Symbol | Meaning | Collision / remark |
| --- | --- | --- |
| *M* | molar mass (kg mol⁻¹ in the speed formulas) | none |
| *N* | number of molecules | none |
| *v*<sub>*x*</sub>, *v*<sub>*y*</sub>, *v*<sub>*z*</sub> | velocity components | none |
| ⟨…⟩ | average over all molecules (⟨*v*²⟩, ⟨*v*<sub>*x*</sub>²⟩) | none |
| *v*<sub>mp</sub>, *v*<sub>mean</sub>, *v*<sub>rms</sub> | most probable, mean and root-mean-square speeds; *v*<sub>mean</sub> = ⟨*v*⟩ | none |
| *f*(*v*) | Maxwell–Boltzmann distribution of speeds | *f* is fugacity in Chapter 5 (different chapter) |
| *d* | collision diameter (italic; differential d is upright) | none |
| *σ* | collision cross-section, π*d*² | **same chapter as the Lennard-Jones *σ*** if Section 1.3 uses it; please decide (alternative: spell out "collision cross-section" in 1.3, or use *σ*<sub>LJ</sub> there) |
| *v*<sub>rel</sub> | mean relative speed, √2 *v*<sub>mean</sub> for one gas | none |
| *z* | collision frequency | *z* is the charge number in Chapter 9 (different chapter) |
| *λ* | mean free path | wavelength in Part III (different part) |
| *A* | area of a patch of wall, in Derivation 1.1 only | Helmholtz energy from Chapter 3, pre-exponential factor in Part II (different chapters). If the part editor prefers, rename to a word |
| *t*, Δ*t* | time, short time interval | *t* is not in notation.md at all; *t*<sub>1/2</sub> is |
| *x*<sub>1</sub>, *x*<sub>2</sub> | dummy arguments in the exponential Math note | chosen to avoid *a*, *b* |
| *m* | mass of one molecule | listed in the packet as available |

## Registry

No values added. Used: k_B, N_A (R = k_B N_A), molar masses of He, N2, O2, Ar, CO2, and the
viscosities at 298.15 K and 1 bar (`species.*.viscosity_298K_1bar`). Collision diameters are
derived in the compute script with the hard-sphere Chapman–Enskog formula given in the registry's
`derive` note, η = (5/16)(π m k_B T)^½/(π d²), rounded to 3 significant figures (He 0.216, N2
0.370, O2 0.356, Ar 0.359, CO2 0.453 nm), and used at that precision everywhere, so the table,
the worked example and the solutions agree digit for digit. The text says the diameters come from
viscosities with the hard-sphere model and depend on that model. Helium's viscosity correlation
carries a stated 10% uncertainty (registry note); not mentioned in the text. The viscosities are
at 298.15 K while the section works at 298 K; the diameter is treated as a property of the
molecule. The U.S. Standard Atmosphere air diameter (3.65e-10 m) is not used.

## Conditions chosen in the script (inputs, written once, reach the text through \val)

298 K and 1.00 bar (running case); 1000 K and 1000 m/s for the figure; strips 1 m/s wide to
2000 m/s for the numerical check; 1.00e-8 bar for the vacuum chamber; CO2 at 350 K and 2.00 bar
(Your turn); exercise conditions (310 K, 0.500 bar, 300 → 600 K, 0.500 m chamber, 10.0 L flask
at 2.00 bar).

## Things I was unsure about or could not follow

1. **No In practice box.** `formatting.md` §5 lists `\begin{practice}{title}`, but neither
   `opchem-print.sty` nor `book_html.tex` defines it, and I may not edit the style files. The
   vacuum-chamber application went into the running text (the last paragraph) and P1.1 instead.
   If the environment is added, that paragraph could become the box.
2. **Gaussian integrals.** The mean speed and ⟨v²⟩ from f(v) are stated without proof, as the
   packet asks; the compute script checks both, the normalization, the peak position and the tail
   areas numerically (asserts), and the Quick example reports the strip sums (area 1.0000, 474.6
   and 515.1 m/s, equal to the formulas to four figures).
3. **v_rel = √2 v_mean** is stated without derivation, with the right-angle picture as a
   plausibility argument (labeled as such: "the one the theorem of Pythagoras gives for two
   molecules of equal speed that cross at right angles"). A science checker may want this
   wording looked at.
4. **The Maxwell–Boltzmann distribution is stated, not derived**, with a physical reading of its
   two factors (the 4πv² sphere of directions, the exponential comparing ½Mv² with RT). No energy
   levels; no pointer to Part V.
5. **Forward pointers:** one, to Section 1.3 (next section) for the failure of the assumptions.
   No pointer to Chapters 2, 11, 12 or Part V. Collision frequency and mean free path are given in
   general form with the assumptions stated (hard spheres, one gas, mean relative speed) and a
   sentence that mixtures need the pair values.
6. **Word count.** `prose_stats.py` reports about 3,000 words of prose (it drops equations,
   tables and figure text), below the 3,200–4,800 window. The outline's scope is covered; I did
   not pad. The unused budget can return to the chapter.
7. **Median sentence length** is about 22 words (target about 18). Long sentences over 40 words
   were split; the remaining median comes mostly from sentences carrying equations and numbers.
8. **Graham's law** is named once ("from general chemistry"), with no history and no date.
9. **"The exponential of a sum is a product"** in the Math note is applied to the splitting of
   exp(−Mv²/2RT) into three velocity-component factors. That is an identity, not a derivation of
   the distribution.
10. The chapter file inputs only `ch01_02_exercises` under the exercises heading, so in the
    sandbox my exercises print as E1.1–E1.6 and P1.1–P1.2; they will renumber when 1.1 is merged.

11. **E1.3 rounding.** The rectangle estimate and the strip value are printed to four figures
    (0.1955, 0.1938) so that the stated difference (0.9%) follows from the printed numbers.
12. **Reflow at 320 px.** The first HTML builds overflowed at phone width because of three wide
    displays (the rms-speed and mean-speed arithmetic, the collision-frequency product). I
    rewrote them as shorter steps via RT/M = 8.845×10⁴ m² s⁻² (rounded intermediates at four
    figures), and split a P1.1 inline chain whose parentheses crossed math pieces (LaTeXML
    MathParser warning).

## Build results (final, 2026-11-11)

- `build_figures.ps1`: compute script runs, all asserts pass (normalization, mean, rms, peak,
  tail areas, E1.3 strip sum, E1.4 ratios); TikZ cylinder PDF + SVG (14 text elements). Both
  figures rendered and inspected; labels moved until nothing overlapped.
- `build_print.ps1`: no overfull boxes; veraPDF `PASS ... book_print.pdf ua2`. Section 1.2 runs
  about five printed pages (pp. 3–7 of the sandbox PDF).
- `build_html.ps1`: "Conversion complete: No obvious problems".
- axe-core (tools/axe/audit_all.js, FILTER for the Chapter 1 pages plus the solutions page,
  8 pages × 320/1000 px × details closed/open = 32 runs): **0 violations, no overflow at 320 px**.
- `prose_stats.py`: 3,008 words, median sentence 22 words, 1 short paragraph opener (a false hit
  on the table row), 1.0 colons per 1,000 words, 1 short pair.
