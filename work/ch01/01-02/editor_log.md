# Editor log: Section 1.2 Molecular speeds and collisions

Editor, sprint wave 1, 2026-11-11. Sandbox `sandboxes/s12`. Files edited: `src/ch01_02.tex`,
`src/ch01_02_solutions.tex`, `compute/ch01/ch01_02.py`, `figures/src/ch01_02_cylinder.tex`.
Where several checkers flagged the same thing, one edit resolves them all; the rows say which.

## Science

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | False claim: the ratios compare points at unequal distances from the peak | E1.4 solution: last sentence deleted (also N1, style S23) |
| S2 | accept | Averaging over directions alone gives 4v/3, not √2 | v_rel sentence now says the average is over speeds and directions of both molecules in the Maxwell–Boltzmann distribution; Pythagoras sentence hedged as plausibility (with style S19) |
| S3 | accept | 3/2 k_B T is the translational part only | Key idea: "mean translational kinetic energy" (also pedagogy P3) |
| S4 | accept | Same as S3 | "a measure of the mean translational kinetic energy" (also P3); lead sentence also says "translational" |
| S5 | accept | z also grows with the mean speed; size and number density set the mean free path | Key idea: "set how far the molecules travel between collisions" |
| S6 | accept | 400–500 m/s contains the peak; the curve is not nearly straight there | E1.3(c) reason rewritten: narrow interval on the flat top of the peak, slightly high because the curve bends downward (also N9, P5) |
| S7 | accept | Condition of the proportionality was missing | "At a given pressure and temperature, ... proportional to the mean speed" |
| S8 | accept | M given in g/mol right before an equation that needs kg/mol | P1.2(c) solution uses new key `s12-p2-Ar-M-kg` (0.039948 kg mol⁻¹) (also N2) |

## Numbers

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| N1 | accept | Same as science S1 | Sentence deleted |
| N2 | accept | Same as science S8 | New key `s12-p2-Ar-M-kg` |
| N3 | accept | "a hundred" typed by hand, and CO2 is 99.6 | Table caption: "from about \val{s12-tab-lod-min} to \val{s12-tab-lod-max}"; both keys now rounded to two figures (100, 920), so "about" fits the text sentence too |
| N4 | accept | 1.0% and 34% do not give 33 | `s12-fig-cold-pct`, `s12-fig-hot-pct` to three figures (1.02%, 33.8%); figure labels and alt text keep two figures |
| N5 | accept | Stated answer had four figures | "(475 m s⁻¹ to three figures)" after the 474.6 intermediate, via `s12-n2-vmean` |
| N6 | accept | Mixed precision in the λ column | λ column printed to one decimal (198.5, 67.6, 73.1, 71.9, 45.1); note that helium's value then carries four figures |
| N7 | accept | The four-figure formula values were not shown | Quick example prints the strip sums next to the formula values (`s12-qe-mean-formula`, `s12-qe-rms-formula`) |
| N8 | accept | "m/s" in alt text and long description | Spelled "meters per second"; alt text shortened to 140 characters |
| N9 | accept | Same as science S6 | See S6 |

## Style

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | Heading echoes Atkins; the packet forbids it | Renamed "Four assumptions about molecules in motion"; `\term{kinetic model}` stays in the text |
| S2 | accept | Heading matches a commercial subsection title; a clean rename exists | Renamed "How molecular speeds are distributed"; the term stays bold in the text |
| S3 | accept | "Real gas" is Section 1.3's term | "In an actual gas" (derivation); "In fact the other molecules move too" (also P7) |
| S4 | accept | Sentence started with a cross-reference | "Carrying out this average (Derivation 1.1) gives" |
| S5 | accept | Circular list; blurred wall impacts and intermolecular collisions | Lead: "Impacts on the walls account for the pressure ... while the speed and size of the molecules and their number per unit volume decide how often they meet one another" (also P2; speed added per science S5) |
| S6 | accept | Lead promised a derived distribution | Lead: "yields the mean translational kinetic energy ...; together with the distribution of their speeds, it also gives the rate at which they collide" |
| S7 | accept | Factor 33 said twice | "33 times more" removed; the Accordingly sentence carries it once |
| S8 | accept | Agreement error | "The distribution and the pressure argument thus agree, as they must, because ..." |
| S9 | accept | The most probable speed is not an average | "three typical speeds" |
| S10 | accept | Averaged an equation "weighted by speed" | "the average of the speed over the distribution of Eq. (f)" |
| S11 | accept | ⟨v²⟩ is the square of v_rms | "the square of the root-mean-square speed" |
| S12 | accept | Dangling modifier, flip aside | Sentence rewritten as suggested |
| S13 | accept | Two numbers jammed in one sentence | Split; "Conversely, 14% of the molecules at 1000 K ..." |
| S14 | accept | Not limiting cases | "Both the collision frequency and the mean free path follow the number density, N/V = p/k_BT." |
| S15 | accept | Imperative in running text | "We follow one molecule through the gas and for the moment hold the others still ..." |
| S16 | accept | "Enormous" stands in for a number | "receives a rapid succession of such pushes" |
| S17 | accept | Seven sentences, two ideas | New paragraph at "Because the molecules of the kinetic model ..." |
| S18 | accept | Nine-sentence paragraph | New paragraph "The distribution has two factors that depend on the speed, and each has a physical reading." |
| S19 | accept | Plausibility picture stated as origin | "The factor √2 is plausible, because the Pythagorean theorem gives it ..." (with science S2) |
| S20 | accept | US form is "Pythagorean theorem" | Both places |
| S21 | accept | "add up" twice | "sum them in a short program. Their total area is 1.0000." |
| S22 | accept | Same as numbers N3 | See N3 |
| S23 | accept | Same as science S1 | See S1 |
| S24 | accept | "still at ... at" reads badly aloud | "...; at 2000 meters per second it is still 0.023 thousandths." |
| S25 | reject | General median-length worry with no specific error; the accepted S12, S13 and P4 edits split long sentences; no sentence of prose exceeds 40 words | None |

## Pedagogy

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| P1 | accept | Integral used before the area Math note | Integral-as-area Math note moved up to directly after the definition of f(v)dv, ahead of the probability-distribution note; the figure paragraph's restating first sentence removed |
| P2 | accept | Lead implied intermolecular collisions make the pressure | See style S5 |
| P3 | accept | Same as science S3/S4 | See S3, S4 |
| P4 | accept | k_B used but never named | "where k_B is the Boltzmann constant, the gas constant per molecule" (plain text, not `\term`, in case Section 1.1 also defines it) |
| P5 | accept | Same as science S6 | See S6 |
| P6 | accept | Step to 3RT/M skipped | Added: solving gives ⟨v²⟩ = 3k_BT/m; multiplying numerator and denominator by N_A gives 3RT/M |
| P7 | accept | Same as style S3 | See S3 |
| P8 | accept | Splitting into components is never used; E1.4 needs the quotient rule | Exponential Math note ends with exp x₁/exp x₂ = exp(x₁ − x₂) (keeps exp of a sum, which the packet asks for) |
| P9 | accept | Velocity space unexplained | "If every velocity is drawn as an arrow from one common point, the tips of all arrows of length v lie on a sphere ..." |
| P10 | accept | Reason the bracket alone vanishes was missing | "the factor 2v is not zero and an exponential is never zero, so ..." |
| P11 | accept | Cancellation of v_mean not shown | "Substituting Eq. (z), the mean speed cancels, and" |
| P12 | accept | "Number density" never defined | Defined after the derivation, "N/V, called the \term{number density}"; collision paragraph uses "With the number density N/V" |

## Build

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| B1 | accept, fixed upstream | Fault of the shared LaTeXML binding; the orchestrator fixed it in the book's wrapper | Nothing in the section |
| B2 | accept | Area labels touched the dashed curve; 0.010 label sat in the gold area | "area 0.34" moved lower, clear of the dashed curve; "area 0.010" moved left of the dotted line under the 298 K curve with a visible leader into the hatched tail; rendered and checked |
| B3 | accept | Curve labels typed by hand | f"{T:.0f} K", f"{T_HOT:.0f} K" |
| B4 | accept | Leader crossed the end face; superscript crowded d; long description said all circles were labeled | Upper struck molecule moved up so its top clears the cylinder; "center inside: collision" label placed above left with a leader that crosses no outline; `d^{\,2}`; long description says "one of them is labeled"; rendered and checked |

## Totals

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 8 | 0 | 0 |
| Numbers | 9 | 0 | 0 |
| Style | 24 | 1 | 0 |
| Pedagogy | 12 | 0 | 0 |
| Build | 4 (B1 fixed upstream) | 0 | 0 |

## Questions for the editor-in-chief (from the writer's note; not flags, deferred, not guessed)

1. **σ for the collision cross-section** collides with the Lennard-Jones size parameter σ, which
   Section 1.3 may use in the same chapter. Options: keep σ here and spell out or subscript
   (σ_LJ) in 1.3, or the reverse.
2. **The other notation proposals of this section** for `spec/notation.md`: M (molar mass), N
   (number of molecules), v_x, v_y, v_z, ⟨…⟩ for averages, v_mp, v_mean, v_rms, f(v) (fugacity is
   f in Chapter 5), d (collision diameter), v_rel, z (charge number in Chapter 9), λ (wavelength
   in Part III), A for the wall patch in Derivation 1.1 (Helmholtz energy from Chapter 3), t and
   Δt (t not yet listed).
3. **In practice box:** `formatting.md` §5 lists `\begin{practice}{title}` but neither
   `opchem-print.sty` nor the HTML binding defines it; the vacuum-chamber application stays in the
   running text until the environment exists.
4. **Boltzmann constant:** named here in plain text (P4). If Section 1.1 does not define it,
   should 1.2 make it a `\term`?

## Checks after editing

- Compute script rerun; all asserts pass.
- `build_figures.ps1`: both figures rebuilt and inspected (PDF renders and SVGs in the browser).
- `build_print.ps1`: no overfull boxes or undefined references; veraPDF `PASS book_print.pdf ua2`.
- `build_html.ps1`: "Conversion complete: No obvious problems".
- axe-core (`tools/axe/audit_all.js`, FILTER `/^(Ch1\.S2|Ch1|Ch1\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  8 pages, 32 runs, no violations, no overflow at 320 px.
- prose_stats: 3,094 words, median sentence 22, 6 short sentences (1.9 per 1k), 1 short opener
  (the false hit on the table header row), colons 1.0 per 1k, 1 short pair.
