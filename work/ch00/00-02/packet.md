# Section packet: 0.2 Functions, derivatives and integrals in physical chemistry

Chapter 0 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 (Part I) are merged in draft and Chapter 10 is being written; you work
only in your sandbox `sandboxes/s02/` (called SB below), a copy of `book/` prepared by the
orchestrator. Sections 0.1 and 0.3 are written at the same time in `sandboxes/s01/` and `s03/`; the
orchestrator merges all three into `book/` afterward. In SB, `src/ch00.tex` inputs all three sections,
the other two as heading-only placeholders; Chapters 1–9 are real. Your prompt carries the common block
`work/prompts/writer_common_v4.md` if it exists when you start, otherwise `writer_common_v3.md`; where
this packet and the rule files differ, the rule files win.

## 1. Assignment

- **Section:** 0.2 *Functions, derivatives and integrals in physical chemistry*, Chapter 0
  *Foundations*, the second of three.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting practice items and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 1,600 words on exponentials and logarithms (the picture and the exponential 450, a Quick example
  100, logarithms and their rules 400, the Worked example 400, ln against log<sub>10</sub> with pH 250,
  but see the In practice box below, which takes part of that); 1,000 on derivatives (slope and rate
  with the figure 400, the rules with physical uses 400, the chain rule through *T*(*t*) 200); 700 on
  integrals; 250 on partial derivatives; 450 on straight-line plots with the misconception.
- **Outline row, verbatim** (`outline/part0_foundations.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 0.2 | Functions, derivatives and integrals in physical chemistry | 5 | Each technique with a physical picture: exponentials and logarithms (radioactive decay, drug elimination, pH and the factor 2.303); derivatives (speed, a reaction rate from a concentration curve, the chain rule through a temperature that changes in time, *T*(*t*)); integrals (work as the area under *p*(*V*); ∫d*V*/*V* for a volume that doubles); partial derivatives (the pressure of a gas against temperature at fixed volume, a first look; Section 2.5 develops them); straight-line plots (half-lives on a semi-log plot) | Taught here: the rules for exponents and logarithms, ln against log<sub>10</sub>; the derivative as a slope and a rate, with the sum, product, quotient and chain rules and the derivatives of *x*<sup>*n*</sup>, e<sup>*ax*</sup> and ln *x*; the integral as an area and as the inverse of the derivative, ∫*x*<sup>*n*</sup>d*x*, ∫d*x*/*x*, ∫e<sup>*ax*</sup>d*x*, definite integrals; partial derivatives, a first look; linearizing an exponential |

  The title is the editor-in-chief's own. The title check of draft 0.1 found "Differentiation and
  Integration" (Engel & Reid, Math Essential 2) and "Integration", "Differentiation" (Atkins, Resource
  section 1): **do not use these as subsection headings.** Plain descriptive headings that a later Math
  note can point to work, for example "Exponentials and logarithms", "The derivative as a slope and a
  rate", "The integral as an area", "A first look at partial derivatives", "Straight lines from
  exponentials".
- **Chapter idea** (the opener stub `SB/src/ch00_opener.tex`, written by the orchestrator; do not edit
  it): "A spoonful of oil spread on a pond, two measured numbers and one assumption give the size of a
  molecule. Physical chemistry runs on reasoning of this kind: units that check every result, a small
  set of mathematical tools, and estimates that tell us what size of answer to expect." Its "Before you
  start" reads "Students comfortable with units, logarithms, derivatives and integrals can skim this
  chapter and come back when a Math note sends them." This section supplies the second of the three:
  the small set of mathematical tools, each met through something physical that changes.
- **What "refresher" means here.** Chapter 0 is where every later Math note points when a technique
  needs more than four sentences (`spec/formatting.md` §5a), and this section is the one most of them
  will point to. Part I is already written, and its 58 Math notes (in 33 of its 36 sections, grepped 2026-11-13)
  use the techniques in the table below. A student sent back from any of them must find the technique
  here, stated plainly, with a physical case, under a heading that names it. Teach in the running text;
  Chapter 0 teaches its techniques in the prose, so a `mathnote` box is needed only for a side technique
  you use but do not teach (probably none).
- **No bare math examples.** State each rule in general symbols (*x*, *a*, *n*) once, then use it at
  once on a physical quantity; every example, Quick example, Worked example and practice item is a
  physical chemistry, physics or science situation (outline, "Throughout the chapter").

**What Part I's Math notes send students back for** (from `\begin{mathnote}` in
`book/src/ch0[1-9]_0*.tex`; sections in brackets):

| Technique used in Part I | Where | In 0.2? |
| --- | --- | --- |
| The exponential; its argument a pure number; exp of a sum is a product; ratio of exponentials | 1.2, 8.1 | yes, fully |
| Rules for logarithms: product, quotient, power; ln 1 = 0; ln *x* < 0 for 0 < *x* < 1; ln(1/*x*) = −ln *x* | 2.2, 2.4, 4.1, 4.3, 7.2, 7.5 | yes, fully |
| Exponential and logarithm as inverses, e<sup>ln *x*</sup> = *x*, ln e<sup>*y*</sup> = *y* | 2.4, 8.1 | yes |
| Rules for powers: *x*<sup>*a*</sup>*x*<sup>*b*</sup> = *x*<sup>*a*+*b*</sup>, (*x*/*y*)<sup>*a*</sup>, (*x*<sup>*a*</sup>)<sup>*b*</sup>, 1/*x*<sup>*a*</sup> = *x*<sup>−*a*</sup> | 2.4, 8.2 | yes, with the exponential rules |
| ln *x* = (ln 10) log<sub>10</sub> *x*, the factor 2.303 | 8.3, 9.2 | yes, fully (8.3 has a full Math note; 0.2 is the home) |
| Reading a logarithmic axis, decades | 6.1 | in passing, with the semi-log plot |
| The derivative as a slope and the limit of Δ*y*/Δ*x*; units of a slope | 2.3 | yes |
| Power, product and chain rules; derivative of ln *u*; quotient as a product with *u*<sup>−1</sup> | 1.2, 5.3, 6.4, 7.2, 7.3, 8.2 | yes (sum, product, quotient, chain; *x*<sup>*n*</sup>, e<sup>*ax*</sup>, ln *x*) |
| d ln *p* = d*p*/*p* (a small step in a logarithm) | 5.4 | one sentence with the derivative of ln *x* |
| A maximum where the first derivative is zero; the sign of the second derivative; inflection point | 1.2, 1.4, 6.4 | **not in the outline's list; two or three sentences in passing are recommended** |
| The integral as an area, summed strips; definite integrals evaluated at the limits | 1.2, 2.2, 2.3, 4.4, 5.4 | yes |
| ∫d*x*/*x* = ln *x*, the area ln(*b*/*a*) | 2.2, 4.2, 5.3, 6.3 | yes, fully |
| Power rule ∫*x*<sup>*k*</sup>d*x*; integral of a sum; constants in front | 2.3, 3.3, 4.4, 6.3 | yes |
| The integral as the inverse of the derivative (read a derivative backward) | 2.2, 5.3, 6.3 | yes |
| Partial derivative with the held variable as subscript | 2.5, 7.1 | a first look only; Section 2.5 develops it |
| Total differential, exact and inexact differentials, cyclic, inverse and Euler rules, mixed second derivatives | 2.5, 5.2 | no (2.5, 5.2) |
| ∮ for state functions | 2.1, 4.3 | no (2.1) |
| Separating variables | 2.4, 6.3 (and 10.2) | no; taught where it is used |
| Trapezoid rule, bisection, numerical roots | 4.4, 1.4, 8.4 | no |
| Σ over species, counting and factorials, Stirling, Legendre transform, lever rule, proportionality, geometric mean | 3.1, 4.1, 4.4, 5.1, 7.2, 7.4, 1.1, 7.5 | no |
| Series expansions, the tangent-line approximation | 1.3, 7.3 | no: Section 0.3 |
| A pure-number argument of exp and ln; units of a slope; unit checks | 1.2, 2.3, 2.4 | Section 0.1 owns units; use them here without re-teaching |

## 2. Neighbors

**Who owns what in Chapter 0.** All three sections are written at the same time. In SB, Sections 0.1
and 0.3 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch00-units}` and `Section~\ref{sec-ch00-estimates}`, never to their equations,
figures or boxes.

| Topic | Owner |
| --- | --- |
| Powers of ten and scientific notation; SI prefixes and the 2019 SI; converting units; units in tables and graphs; logarithms and exponentials only of pure numbers; checking units; energy scales against *RT* | 0.1 |
| **The exponential function and the rules for exponents; the natural logarithm as its inverse and the rules for logarithms; ln against log<sub>10</sub> and the factor 2.303 (ln 10); the derivative as a slope and a rate; the sum, product, quotient and chain rules; the derivatives of *x*<sup>*n*</sup>, e<sup>*ax*</sup> and ln *x*; maxima in passing; the integral as an area and as the inverse of the derivative; ∫*x*<sup>*n*</sup>d*x*, ∫d*x*/*x*, ∫e<sup>*ax*</sup>d*x*; definite integrals; partial derivatives, a first look; linearizing an exponential and the semi-log plot** | **0.2** |
| Why approximations are deliberate; order-of-magnitude estimates; linear approximations e<sup>*x*</sup> ≈ 1 + *x*, ln(1 + *x*) ≈ *x* and the Taylor series, which use your derivatives of e<sup>*x*</sup> and ln *x* | 0.3 |

So in this section: when an argument needs a pure number, say so in a clause and cite
`Section~\ref{sec-ch00-units}` (a backward reference, not a forward pointer); do not re-teach units. Do
not approximate e<sup>*x*</sup> or ln(1 + *x*) by a straight line or write a series (0.3's); the tangent
line drawn as a slope in your figure is fine.

**Chapter 0's shared examples, so that no calculation is done twice.** Yours: iodine-131 (radioactive
decay; its half-life, the constant *k*, the time to fall to a stated fraction); ibuprofen (drug
elimination; the fraction left after a day; the area under its concentration curve if you use
∫e<sup>*ax*</sup>d*x*); blood pH and the factor 2.303; the rms speed or another quantity carried
through *T*(*t*) by the chain rule; a gas whose volume doubles at constant temperature (the area under
*p*(*V*)); the isochore of nitrogen at 1 mol L⁻¹ for the partial derivative. 0.1 uses bond lengths,
light, femtoseconds, food energy, *RT* against bonds and photons; 0.3 uses Franklin's oil film, Rayleigh
and Pockels, the Trinity test, a breath of air, a glass of water, pressure against altitude and a
pendulum. Do not use pressure against altitude for your exponential: it is 0.3's linear approximation.

**Overlap with Chapters 1–9 to avoid.** These chapters come after Chapter 0 in the book but are already
written. A reference from Chapter 0 to them is a forward pointer. The outline allows exactly one in this
section, "Section 2.5 develops them" for partial derivatives (`Section~\ref{sec-ch02-dependence}`);
spend no other. Their examples you must not repeat:

- 2.2 (`sec-ch02-work`) owns expansion work, reversibility and *w* = −*nRT* ln(*V*<sub>f</sub>/*V*<sub>i</sub>),
  with the sign convention of 2.1 (work done on the system). Your doubling volume is the area picture
  only: a gas held at constant temperature, expanded slowly enough that its pressure stays *nRT*/*V*; the
  work it does on its surroundings is the area under the curve, written in words. Do not write *w*,
  do not use the words "reversible" or "irreversible", and do not compare paths.
- 2.3 (`sec-ch02-heatcap`) has the Math note on the derivative as a slope (*C*<sub>*V*</sub>) and on the
  power rule for integrals with a heat-capacity polynomial; do not use heat capacities as your example.
- 2.5 (`sec-ch02-dependence`) owns partial derivatives in full, total differentials, the rigid vessel of
  liquid water and the cyclic rule. Your first look is a gas in a closed rigid container, (∂*p*/∂*T*)<sub>*V*</sub>
  = *nR*/*V* for the ideal gas, one number against the registry's nitrogen isochore, and the pointer.
- 5.2 (`sec-ch05-maxwell`) uses `species.N2.isochores_300K` at 10 mol L⁻¹ for the internal pressure.
  Use the 1 mol L⁻¹ rows (or 4 mol L⁻¹) and only the slope; no internal pressure.
- 1.2 (`sec-ch01-speeds`) owns the rms speed (3*RT*/*M*)<sup>1/2</sup> and the Maxwell–Boltzmann
  distribution. If your chain-rule example uses the rms speed, quote the formula as general chemistry
  gives it and differentiate it; do not discuss the distribution.
- 6.3 (`sec-ch06-boundaries`) owns the Clausius–Clapeyron equation and boiling in the mountains; 8.2
  (`sec-ch08-shifting`) owns the van 't Hoff plot of ln *K* against 1/*T*; do not use either as a
  straight-line-plot example.
- 8.3 (`sec-ch08-solution`) defines pH = −log<sub>10</sub> *a*<sub>H⁺</sub> through the activity,
  `\term`s pH and owns the blood buffer. You may use pH as general chemistry knows it, the negative base-10
  logarithm of the hydrogen-ion concentration (one clause that the precise definition uses an activity,
  without citing 8.3), and the blood's pH range from the registry, but no buffer chemistry, no
  Henderson–Hasselbalch, no CO₂. Do not `\term` pH.
- 7.3 (`sec-ch07-colligative`) has ln(1 − *x*) ≈ −*x*; 1.3 the geometric series: both are 0.3's ground.

**Chapter 10** (Part II, being written in parallel; do not cite it). Its outline gives 10.1 the rate of
reaction *v*, rate laws, orders and the rate constant (with "the derivative as the slope of a tangent" as
its Math note) and 10.2 first-order decay, the half-life, the semi-log plot, drug elimination and
radioactive dating (with separating variables and "the exponential as the solution of d*x*/d*t* = −*kx*").
The outline gives you the same pictures to teach the mathematics, so keep to the mathematics:

- Describe decay as an amount that falls by the same fraction in each equal interval of time and write
  it as an exponential, *N* = *N*<sub>0</sub>e<sup>−*kt*</sup>; check by differentiating that its slope
  is proportional to *N*. Do not derive it from a rate law, do not separate variables, and do not use the
  words "first-order", "rate law" or "order".
- Do not `\term` half-life, rate constant, rate of reaction or rate law; Chapter 10 defines them.
- Leave Chapter 10's examples alone: carbon-14 dating (`kinetics.C14_decay`; the ages for 50, 25 and 10
  percent remaining), amoxicillin, ethanol elimination, N₂O₅, the Arrhenius plot. If you use carbon-14 at
  all (for example in one practice item), read `nuclides.C-14.half_life` (registry flag N2) and do not
  compute those ages.

**Key ideas you build on:** none written yet in Chapter 0; Section 0.1 (written in parallel) will cover
units, scientific notation, and the rule that a logarithm or exponential takes a pure number.

**After this section (forward links).** The one the outline names: partial derivatives, "Section 2.5
develops them" (`Section~\ref{sec-ch02-dependence}`). No other forward pointer, also not to Section 0.3.

## 3. Prerequisites the reader brings

General chemistry: exponential decay and half-lives in words, pH, the ideal gas law, the rms speed
formula. Two semesters of calculus (`spec/style_guide.md` §1): assume the words are familiar and the
skills are not. Never skip "obvious" algebra; name the rule each step uses. From Section 0.1 (parallel):
scientific notation, units, pure-number arguments.

## 4. Notation (`spec/notation.md`)

**Listed:** *p*, *V*, *T*, *n*, *R* (§3); *k* as the constant of an exponential decay (§4 lists *k* as
the rate constant; Chapter 10 will call it that; here say "the constant *k*" or "the decay constant"
without `\term`); *t*<sub>1/2</sub> the half-life (§4); upright d, e (Euler's number) and the italic
*e* only for the elementary charge (§1–2); ln for natural logarithms, log<sub>10</sub> written
`\log_{10}` (never bare log); partial derivatives with the held variable as subscript,
(∂*p*/∂*T*)<sub>*V*</sub>; concentrations *c*<sub>B</sub> or [B], **always with a species label**.

**Not in notation.md; use these forms and mention them in your note** (the chapter reader collects one
batch for Chapter 0):

- ***N*, *N*<sub>0</sub>** for the number of radioactive nuclei now and at the start (*N* as in Section
  4.1, a number of particles); or the activity, in words.
- **A drug concentration** with a label, for example *c*<sub>ibu</sub> or [ibuprofen], never a bare *c*
  (which is the speed of light).
- ***x*, *y*, *a*, *n*, *f*(*x*)** in the general statement of a rule, each followed at once by a physical
  use.
- **The heating rate** d*T*/d*t* written out, no new symbol.
- **pH** with an upright p (`\mathrm{pH}`), as Section 8.3 writes it.
- **The rms speed** *v*<sub>rms</sub> as Section 1.2 writes it, if you use it.

**Collisions:**

- ***v***: Section 1.2 writes a molecular speed *v*; Part II writes the rate of reaction *v*. Both
  "speed" and "a reaction rate" appear in your derivative subsection, so **never write the rate as *v*:
  write it as −d*c*<sub>B</sub>/d*t* or "the rate at which the concentration falls"**. If you use a speed
  symbol, it is *v* for a speed only (or *v*<sub>rms</sub>).
- ***k*** bare is the decay constant; the Boltzmann constant is *k*<sub>B</sub>.
- ***e*** upright is Euler's number (`\mathrm{e}`), italic *e* the elementary charge; in e<sup>−*kt*</sup>
  the e is upright.
- ***c*** bare is the speed of light; a concentration always carries its label.
- ***w*** is not written (the sign convention is Section 2.1's); the area is "the work the gas does" in
  words.
- **° only for standard states.** Temperatures in kelvin; write 298.15 K only where the exact standard
  temperature is meant; 37 °C is 310 K if you mention body temperature (`spec/formatting.md` §7).
- ***γ*** is not used (heat-capacity ratio and activity coefficients belong to later chapters).

**Terms** (`\term` once each; they become the index entries a student uses to find the refresher):
exponential function, natural logarithm, derivative, chain rule (and perhaps product rule), integral,
definite integral, partial derivative, semi-log plot (or "semilogarithmic plot"). Do not `\term` pH
(8.3), half-life, rate constant, rate of reaction (Chapter 10), total differential, exact differential,
cyclic rule (2.5), or any unit (0.1).

## 5. Registry values (`SB/registry/data.json`)

The registry agent filled Chapter 0's values on 2026-11-13; they are merged into `book/registry/data.json`
and copied into SB. The keys for each section are listed in `work/ch00/registry_values.md`, and the
registry agent's numbers check is `work/ch00/flags_registry.json` (0 errors, 5 should-fix). Read **both
in full**: a finding there may concern every section. Findings that touch this section:

- **N2, carbon-14 stored twice:** `nuclides.C-14.half_life` (LNHB) and `kinetics.C14_decay.half_life`
  (NNDC) agree. If you use carbon-14, read `nuclides.C-14`.
- **N3, iodine-131:** LNHB gives 8.0233 d, NNDC 8.0252 d; print the half-life to three figures
  (8.02 d), so the choice of evaluation does not show, and compute *k* and every derived time from the
  printed value (printed results follow from printed inputs).

Available for this section:

- `nuclides.I-131.half_life` (8.0233 ± 0.0019 d, medical); `nuclides.C-14.half_life` (5700 ± 30 a).
- `materials.ibuprofen.serum_half_life_fda`: a **range, 1.8–2.0 h, with no single value** (MOTRIN label,
  2007); the same page says peak serum levels come one to two hours after a dose and that excretion is
  "virtually complete 24 hours after the last dose". Use one end of the range and say so ("taking the
  half-life as 2.0 h"), or work with both ends; never invent a midpoint as data.
- `materials.blood_acid_base.reference_ranges_arterial` (arterial pH, women 7.38–7.44, men 7.37–7.43);
  `materials.ph_standard_buffers` (phthalate 4.005, phosphate 6.864 at 25 °C); `species.H2O.pKw_iapws_table`
  (p*K*<sub>w</sub> 13.99 at 25 °C), if you want one more pH.
- `species.N2.isochores_300K` (pressure at 299, 300 and 301 K at amount densities 1, 4 and 10 mol L⁻¹;
  WebBook) for the slope (∂*p*/∂*T*)<sub>*V*</sub> by a centered difference; `species.N2.molar_mass` for
  an rms speed.
- `constants.k_B`, `constants.N_A` (*R* = *k*<sub>B</sub>*N*<sub>A</sub>; there is no `constants.R`).
- **Not sourced:** a measured concentration–time curve and a measured *T*(*t*) (registry note, "Missing or
  uncertain"). You need neither. The concentration curve is computed from the exponential with a registry
  half-life (say "computed" in the caption); the heating rate of the chain-rule example is a stated
  condition, a number you choose in the script and state as given (for example "a sample warmed at a
  steady rate of … K per minute"), not a measured value. If you want a measured curve instead, propose it
  with a source in your note; do not borrow Chapter 10's data.

Orders of magnitude for planning (from the registry note and a trial run, not numbers to type): *k* for
iodine-131 is about 0.0864 d⁻¹; ibuprofen at a 2.0 h half-life leaves 2⁻¹² ≈ 2.4 × 10⁻⁴ of a dose after
24 h; ln 10 ≈ 2.303; the arterial pH window of 0.06 is a factor of about 1.15 in hydrogen-ion
concentration; the work done by one mole of gas doubling its volume at 298.15 K is about 1.72 kJ; for
nitrogen at 1 mol L⁻¹ near 300 K the measured (∂*p*/∂*T*)<sub>*V*</sub> is about 0.0876 bar K⁻¹ against
0.0831 for the ideal gas, about 5 percent more.

Every number, including temperatures, alt text and solutions, reaches the text through `\val{s02-…}` from
`compute/ch00/ch00_02.py`. Round with the shared `sig()` in `SB/compute/registry.py`; printed results
follow from printed inputs. Small fractions such as 2.4 × 10⁻⁴ go into math mode as two keys, mantissa
and exponent. Write 298.15 K only where the exact standard temperature is meant. In matplotlib labels
write ° as the Unicode character and an asterisk as a plain *. A needed value not in the registry is
proposed with its source in your note and added by you with a full source entry, never typed into the
text.

## 6. Math to explain at first use

Everything in the outline's Math-notes column is this section's **subject**, taught in the running text
in this order (each with its physical picture first, `spec/style_guide.md` §5):

1. **Exponentials and the rules for exponents.** An amount that falls by the same fraction in every equal
   time interval: *N* = *N*<sub>0</sub>e<sup>−*kt*</sup>; e<sup>*a*</sup>e<sup>*b*</sup> =
   e<sup>*a*+*b*</sup>, (e<sup>*a*</sup>)<sup>*b*</sup> = e<sup>*ab*</sup>, e<sup>−*a*</sup> =
   1/e<sup>*a*</sup>, e⁰ = 1, and the same rules for any base (2<sup>−*t*/*t*½</sup>, 10<sup>−pH</sup>);
   the argument is a pure number (*kt*), citing Section 0.1 in a clause.
2. **The natural logarithm as the inverse of the exponential, and its rules.** e<sup>ln *x*</sup> = *x*,
   ln e<sup>*y*</sup> = *y*; ln(*xy*) = ln *x* + ln *y*, ln(*x*/*y*) = ln *x* − ln *y*,
   ln *x*<sup>*n*</sup> = *n* ln *x*, ln 1 = 0, ln(1/*x*) = −ln *x*; ln *x* is negative for 0 < *x* < 1.
   Each rule with a reason in one clause (because e<sup>*a*</sup>e<sup>*b*</sup> = e<sup>*a*+*b*</sup>),
   and used at once: *k* = ln 2/*t*<sub>1/2</sub> from e<sup>−*kt*½</sup> = ½.
3. **ln against log<sub>10</sub>, the factor 2.303.** 10 = e<sup>ln 10</sup>, so
   ln *x* = (ln 10) log<sub>10</sub> *x*, with ln 10 ≈ 2.303 from the script; pH as −log<sub>10</sub> of
   the hydrogen-ion concentration (general chemistry's form) and its ln form. This is the home of the base
   change: 8.3 and 9.2 repeat it briefly.
4. **The derivative as a slope and a rate.** The slope of a tangent as the limit of Δ*y*/Δ*x*; its units
   are those of *y* over those of *x*; speed as the slope of position against time, and the rate at which
   a concentration falls as minus the slope of the concentration curve (the figure: a tangent drawn at one
   time). Then the rules, each with a physical use: sum and constant factor; d*x*<sup>*n*</sup>/d*x* =
   *nx*<sup>*n*−1</sup>; de<sup>*ax*</sup>/d*x* = *a*e<sup>*ax*</sup> (so the slope of the decay curve is −*k*
   times the amount); d ln *x*/d*x* = 1/*x* (and so a small step d ln *x* = d*x*/*x*); the product rule; the
   quotient rule (or a quotient as a product with *u*<sup>−1</sup>, which Section 5.3 uses); the chain rule,
   through a temperature that changes in time: d*f*/d*t* = (d*f*/d*T*)(d*T*/d*t*). **In passing,** two or
   three sentences on a maximum: the slope is zero at the top of a smooth peak, and the second derivative,
   the slope of the slope, is negative there (Part I uses this in 1.2, 1.4 and 6.4); a physical case you
   already have, or the peak of a stated curve.
5. **The integral as an area and as the inverse of the derivative.** The area under *p*(*V*) for a gas at
   constant temperature as the work it does (in words), summed from strips; the integral as the reverse of
   a derivative; ∫*x*<sup>*n*</sup>d*x* = *x*<sup>*n*+1</sup>/(*n* + 1) for *n* ≠ −1; ∫d*x*/*x* = ln *x*,
   and the definite integral ∫<sub>*a*</sub><sup>*b*</sup>d*x*/*x* = ln(*b*/*a*), which gives *nRT* ln 2
   for a doubled volume; ∫e<sup>*ax*</sup>d*x* = e<sup>*ax*</sup>/*a* (for example the area under a drug
   concentration curve from zero to a long time, *c*<sub>0</sub>/*k*, or the total number of decays); a
   constant of integration that cancels between the limits (one sentence).
6. **Partial derivatives, a first look.** A function of two variables; the slope against one with the
   other held fixed, the held variable written as a subscript; (∂*p*/∂*T*)<sub>*V*</sub> = *nR*/*V* for the
   ideal gas in a closed rigid container, against the nitrogen isochore; the pointer to Section 2.5.
7. **Linearizing an exponential.** Taking ln of *N* = *N*<sub>0</sub>e<sup>−*kt*</sup> gives a straight line,
   ln *N* = ln *N*<sub>0</sub> − *kt*, with slope −*k*; on a semi-log plot (base-10 axis) the same data fall on
   a line whose slope in decades per unit time is −*k*/ln 10; one sentence on reading a logarithmic axis
   (each labeled tick ten times the one below). Each half-life is the same horizontal distance.

These seven are the section's subject, so they are not Math notes; a step explained once is not explained
again (`spec/voice_textbook.md` §6.5). Where a Part I Math note covers the same rule, make sure yours is
the fuller, findable version, with the same name for the rule ("the product rule", "the chain rule", "the
power rule"), so that a later pointer reads naturally.

## 7. References to imitate for form, not content

`book/src/ch02_02.tex` (the Math note on ∫d*x*/*x* and the integral as an area; an area figure),
`book/src/ch02_03.tex` (the derivative as a slope), `book/src/ch06_01.tex` (a logarithmic axis),
`book/src/ch08_03.tex` (the base change ln *x* = (ln 10) log<sub>10</sub> *x*), `book/src/ch05_04.tex` (a
Common misconception answered with a number, an In practice box), their `_practice.tex` and
`_solutions.tex`, and `book/compute/ch05/ch05_01.py` (a compute script). Read those Math notes to see what
a pointer to you will expect; do not copy their wording. The voice comes from `spec/voice_textbook.md` (§5
samples, §6 what sounds wrong), not from Chapters 1–9. The voice file's §5 sample includes an egg on
Everest; do not borrow it or its setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch00_02.tex` | replace the placeholder; starts `\section{Functions, derivatives and integrals in physical chemistry}\label{sec-ch00-calculus}` (numbers as 0.2) |
| `SB/src/ch00_02_practice.tex` | replace the placeholder; Practice items, then Challenges, for this section |
| `SB/src/ch00_02_solutions.tex` | replace the placeholder; `\solution{…}{…}` entries |
| `SB/compute/ch00/ch00_02.py` | every number; writes `SB/compute/out/ch00_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch00_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch00/00-02/draft/writer_note.md` | your note |

**Practice items and Challenges.** The end-of-chapter sets were renamed on 2026-11-12: "Practice" items
(printed P0.1, P0.2, …) and "Challenges" (C0.1, …). A conversion of macros and label prefixes is being
made in the book now; its record is `work/practice_challenges_conversion.md`. **Use the macros and label
prefixes that record names.** In `book/` on 2026-11-13 the converted chapters use `\practicegroup{sec-…}`
at the top of the file, `\practiceitem{prc-ch01-ide-…}{…}` for a Practice item,
`\challengeitem{chl-ch01-ide-…}{…}` for a Challenge, and `\solution{label}{…}` in the solutions file; if
the record says the same, your labels are `prc-ch00-clc-…` and `chl-ch00-clc-…`. If the record is
missing when you start, use these book forms and say so in your note. Cross-reference an item with
`\ref{…}` (prints P0.n or C0.n; it works in both editions). If SB's `src/ch00.tex` or
`src/solutions.tex` does not yet input the Chapter 0 practice and solutions files (the scaffolding was
still in progress on 2026-11-13), do not edit them: report it in your note and to the orchestrator.

Labels, hyphens only, free part starting with `clc-`: `eq-ch00-clc-…`, `fig-ch00-clc-…`,
`tab-ch00-clc-…`, `ex-ch00-clc-…`, and the Practice and Challenge prefixes above. Number only equations a
later section will cite: likely the exponential decay (`eq-ch00-clc-exp`), the base change
(`eq-ch00-clc-ln10`), the chain rule (`eq-ch00-clc-chain`), ∫d*x*/*x* (`eq-ch00-clc-lnint`) and the
linearized form (`eq-ch00-clc-lin`); the editor-in-chief or a chapter editor may later add pointers to
them from Part I's Math notes. `\val` keys start with `s02-`. Do not edit the chapter file
`SB/src/ch00.tex`, the opener, the placeholders for 0.1 and 0.3, Chapters 1–9, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the
build scripts; if you need a new command, ask in your note. The box environments are those the style files
define: `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s02/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch0\.S2|Ch0|Ch0\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the practice
and solution pages, the index), unless `work/practice_challenges_conversion.md` gives other HTML file
names for Chapter 0 (the scaffolding pass is settling them; look in `SB/html/` for the names actually
built). Read `window.__axeResult` when it is done, and remove `axe.min.js` afterward
(`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves
ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s02/book_print.pdf --pages a-b` from ROOT on your section's
printed pages and fix any column that ends more than 10 percent above the bottom. Run
`python -X utf8 -I tools/prose_stats.py sandboxes/s02/src/ch00_02.tex` from ROOT and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words). Run
Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.

Check that the chapter numbers print as 0 (Eq. 0.1, Figure 0.1, Example 0.1, P0.1) in both editions; if
they do not, report it rather than patching the style files. Wide displays: the chain of rules for
logarithms, the definite integral ∫<sub>*V*</sub><sup>2*V*</sup>(*nRT*/*V*′)d*V*′ = *nRT* ln 2 with its
steps, the chain rule written out with *T*(*t*), and the linearized decay: set them as `align*` lines and
check the 320 px reflow; split long inline chains at relation signs. Check that MathML reads the upright e,
the partial derivative with its subscript, log<sub>10</sub>, the integral with limits and the upright p of
pH sensibly. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and practice items

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **Exponentials, as text.** Lead with a physical picture: a sample of iodine-131, a medical
  radionuclide (its use for the thyroid is not in the registry: add a source entry if you name it), in
  which half the nuclei decay in each half-life, and ibuprofen in the blood, whose
  concentration falls the same way. The exponential function, its rules (§6.1), and the base-2 form
  2<sup>−*t*/*t*½</sup> next to e<sup>−*kt*</sup>.
- a **Quick example** (`\begin{quick}`, 3–5 lines): the fraction of an ibuprofen dose left after 24 h, from
  the exponent rule (2⁻¹² with a 2.0 h half-life, said so), which agrees with the label's "virtually
  complete" (registry wording; quote at most a few words).
- **Logarithms, as text.** The natural logarithm as the inverse (§6.2); the rules, each with a one-clause
  reason; *k* = ln 2/*t*<sub>1/2</sub>.
- a **Worked example**: how long a patient's iodine-131 takes to fall to a stated small fraction (for
  example 1 percent, or the fraction at which a stated rule applies, if sourced; otherwise a stated
  fraction). Method: take ln of both sides, use the rules by name, solve for *t*; check with powers of 2.
  What the student would ask: how long until the activity is negligible. Your turn: the same question for
  ibuprofen (time to fall to 10 percent of the peak), or carbon-14 at a fraction Chapter 10 does not use;
  answer in brackets.
- **ln against log<sub>10</sub> and pH, as text with the In practice box.** §6.3: 10 = e<sup>ln 10</sup>,
  ln *x* = (ln 10) log<sub>10</sub> *x*, the factor 2.303; pH as general chemistry writes it.
- an **In practice** box (`\begin{practice}{…}`): the narrow window of blood pH. The arterial reference
  range (registry; women's or men's, said which) spans 0.06 pH units, which is a factor of
  10<sup>0.06</sup> in hydrogen-ion concentration, about 15 percent, and a fall of 0.3 doubles it (numbers
  from the script). One sentence that clinical laboratories report pH because a logarithmic scale turns
  such factors into small differences. No buffer chemistry (8.3).
- **The derivative as a slope and a rate, as text with the figure.** Speed as d*x*/d*t*; the rate at which
  the ibuprofen concentration falls as −d*c*<sub>ibu</sub>/d*t*, read from a tangent (figure); the limit of
  Δ*y*/Δ*x*; the rules (§6.4) with physical uses (the slope of the decay curve is −*k* times the amount at
  that moment, so the curve flattens as it falls); maxima in passing.
- **The chain rule through *T*(*t*), as text.** A gas warmed at a steady stated rate: how fast its rms
  speed rises, d*v*<sub>rms</sub>/d*t* = (d*v*<sub>rms</sub>/d*T*)(d*T*/d*t*), with the power rule for
  *T*<sup>1/2</sup> (nitrogen, a number from the script). Any other physical quantity of *T* that general
  chemistry knows is fine, but not Clausius–Clapeyron (6.3) or van 't Hoff (8.2).
- **The integral as an area, as text with the second figure.** The gas at constant temperature whose volume
  doubles: the work it does is the area under *p* = *nRT*/*V* from *V* to 2*V*, *nRT* ln 2, the same for
  every starting volume because only the ratio enters (one mole at 298.15 K, a number); the integral as the
  reverse of the derivative; the power rule; ∫e<sup>*ax*</sup>d*x* on the drug curve (the area under the
  concentration curve, which pharmacologists use as a measure of the total exposure; one clause, no number
  unless sourced); definite integrals and the cancelling constant.
- **A first look at partial derivatives, as text.** §6.6, with one number (the nitrogen isochore against
  *nR*/*V*), and "Section 2.5 develops them."
- **Straight lines from exponentials, as text with the misconception.** §6.7: ln *N* against *t* is a line of
  slope −*k*; on a base-10 semi-log plot the half-lives are equal steps; the first figure's right panel.
- a **Common misconception**, worded as the wrong idea. The outline offers two; pick one: (a) "Many students
  read the slope of a base-10 semi-log plot as −*k*." The reply, with numbers from the script for
  iodine-131: the slope of log<sub>10</sub> *N* against *t* is −*k*/ln 10, and reading it as −*k* gives a
  half-life about 2.3 times too long (about 18.5 d instead of 8.02 d). (b) "Many students treat
  d(ln *c*)/d*t* as if it were ln(d*c*/d*t*)." The reply: d ln *c*/d*t* = (1/*c*)(d*c*/d*t*) by the chain
  rule, a pure rate per unit time (−*k* for the decay), while ln(d*c*/d*t*) takes the logarithm of a
  quantity with units and of a negative number. Option (a) fits the semi-log plot better and carries a
  number; it is the suggested choice. Place it after the straight-line text, not next to the Quick example.

Box count: Quick example, Worked example, In practice, Common misconception; four, no two of a type
adjacent.

**History.** None needed, and no historical image: the section tells no history.

Figures (two at most): (1) the ibuprofen concentration (or iodine-131 amount) computed from the exponential,
in two panels compared directly: (a) on a linear axis with the tangent at one time drawn and its slope
labeled as the rate; (b) the same curve on a base-10 logarithmic axis, a straight line with the half-lives
marked as equal steps. Message: an exponential fall is a straight line on a semi-log plot, and its slope at
any moment is proportional to the amount left. Computed, said so in the caption; for ibuprofen, start the
curve at the peak concentration and say so (the label puts the peak one to two hours after a dose, so the
first hours do not follow the exponential); panel labels (a), (b) in the
upper left; axis "Time, *t*/h" and "Concentration relative to the start" (a pure ratio, so no unit is needed,
or "*c*/*c*<sub>0</sub>"); brand colors (`spec/figures_and_accessibility.md` §3). (2) The area under
*p*(*V*) for one mole of gas at 298.15 K from *V* to 2*V*, shaded, with the value of the area written on
it. Message: the work a gas does while its volume doubles at constant temperature is the area under its
pressure curve, *nRT* ln 2. Axis "Volume, *V*/L" and "Pressure, *p*/bar". Section 2.2 has a work-as-area
figure (`ch02_02_work_area`): look at it and make yours plainly different (one isotherm, one shaded
strip, no comparison of paths). Each figure with caption (finding first), alt text and long description
through `\val`, and CSV of the plotted data.

Practice items 4–8 (aim for the lower end; the chapter's page budget is tight, `work/os_queue.md`
item 7), practicing the section's math inside physical questions (a "(Math skill)" label only where it
really helps), for example: the fraction of iodine-131 left after a stated number of days, and the time to a
stated fraction; a pH change turned into a factor in hydrogen-ion concentration, and back; ln against
log<sub>10</sub> for a stated pH or a stated decade; the rate at which a stated quantity changes, from a
derivative rule (the area of a growing spherical drop is 6.4's; prefer, for example, the speed of a falling
object, the slope of an exponential at a stated time, or a quantity proportional to *T*<sup>1/2</sup> as the
temperature rises); the chain rule for a gas in a sealed rigid container warmed at a stated rate (d*p*/d*t*);
the work done by a gas at constant temperature whose volume triples, or that is compressed to a third, as an
area (sign stated in words); a half-life read from a semi-log line through two stated points. Challenges 1–3,
for example: the area under an ibuprofen concentration curve (relative to the peak) for the two half-lives at
the ends of the label's range, and how the difference between them carries into the area; show by the product and chain rules
that a stated physical function has its maximum where the slope is zero, and find it (not the
Maxwell–Boltzmann peak, which is 1.2's). Each with a full worked solution whose numbers come from the compute
script. Vary contexts (medicine and the clinic, radiation and nuclear medicine, gases in the laboratory,
everyday physics). Avoid Chapter 10's examples (carbon-14 ages, amoxicillin, ethanol, N₂O₅, Arrhenius plots),
heat capacities (2.3), Clausius–Clapeyron and boiling at altitude (6.3), van 't Hoff (8.2), buffers (8.3), and
pressure against altitude and series approximations (0.3).

**Orchestrator note (2026-11-13):** the editor-in-chief raised Chapter 0 to 15 pages: the opener, summary and Practice and Challenges now have about 3 pages, as in other chapters; write 4–6 Practice items and 1–2 Challenges per section, not the low end this packet asked for. Formation and reaction enthalpies and Gibbs energies print to 0.1 kJ/mol (formatting §7, 2026-11-13).
