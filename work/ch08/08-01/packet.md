# Section packet: 8.1 Reaction Gibbs energy and the equilibrium constant

Chapter 8 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–6 are merged and edited and Chapter 7 is with its editors; you work
only in your sandbox `sandboxes/s81/` (called SB below), a copy of `book/` prepared by the
orchestrator. Sections 8.2, 8.3 and 8.4 are written at the same time in `sandboxes/s82/`, `s83/`
and `s84/`; the orchestrator merges all four into `book/` afterward. In SB, Chapters 1–6 are real;
Chapter 7 may still be a heading-only placeholder.

## 1. Assignment

- **Section:** 8.1 *Reaction Gibbs energy and the equilibrium constant*, Chapter 8 *Chemical
  equilibrium*, the first of four sections.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 700 words on the Gibbs energy of a reacting mixture as a function of the extent of reaction
  and its slope (with the figure), 900 on Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q*
  (Derivation, what each term means, the direction of change from *Q* against *K*), 800 on
  *K* = exp(−Δ<sub>r</sub>*G*°/*RT*) (Math note, how steeply *K* depends on Δ<sub>r</sub>*G*°, the
  Worked example), 1,000 on activities in *K* (gases ideal and real, solutes, solvent, pure solids and
  liquids, why *K* is a pure number, heterogeneous equilibria with the Quick example), 600 on the
  misconception, reversed and combined equations, and the pointer to Chapter 9.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 8.1 | Reaction Gibbs energy and the equilibrium constant | 5 | *G* as a function of the extent of reaction; Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q*; *K* = exp(−Δ<sub>r</sub>*G*°/*RT*); *K* in terms of activities (dimensionless) | Exponential and logarithm as inverse functions |

- **Chapter idea** (the opener stub `SB/src/ch08_opener.tex`, written by the orchestrator; do not
  edit it): "The yield of ammonia that feeds half the world, the pH of blood and the energy budget of
  a cell are all set by equilibrium constants computed from tables." Its "Before you start" reads
  "Gibbs energy (Chapter 5); activities (Section 7.5)." This section is the foundation the other
  three stand on: one slope, Δ<sub>r</sub>*G*, decides the direction of every reaction, and its
  standard value, read from the tables of Chapters 3–5, fixes *K*.

## 2. Neighbors

**Who owns what in Chapter 8.** All four sections are written at the same time. In SB, Sections
8.2, 8.3 and 8.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch08-shifting}`, `Section~\ref{sec-ch08-solution}` and
`Section~\ref{sec-ch08-compositions}`, never to their equations, figures or boxes. (Earlier
placeholders in `book/` carried the labels `sec-ch08-response` and `sec-ch08-composition`. If your
SB still shows them, the reference prints as ?? in your build; say so in your note and do not edit
the placeholders.)

| Topic | Owner |
| --- | --- |
| **The Gibbs energy of a reacting mixture as a function of the extent of reaction *ξ*; the reaction Gibbs energy Δ<sub>r</sub>*G* = (∂*G*/∂*ξ*)<sub>*T*,*p*</sub> = Σ<sub>B</sub>*ν*<sub>B</sub>*μ*<sub>B</sub> as a slope; why *G* has a minimum between pure reactants and pure products (the mixing term); Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q* with *Q* in activities; *K* = exp(−Δ<sub>r</sub>*G*°/*RT*) and Δ<sub>r</sub>*G* = *RT* ln(*Q*/*K*); the direction of change from *Q* against *K*; how steeply *K* depends on Δ<sub>r</sub>*G*°; activities in *K* for ideal and real gases, solutes, the solvent, pure solids and liquids; *K* as a pure number tied to the standard state; general chemistry's *K*<sub>c</sub> and *K*<sub>p</sub> as approximations; heterogeneous equilibria (limestone); *K* of a reversed, multiplied or combined equation** | **8.1** |
| The response to added or removed species, reasoned through *Q* against *K*; pressure and Δ*ν*<sub>g</sub>; inert gases; Le Chatelier's principle as a summary and where its naive reading fails; catalysts do not change *K*; the van 't Hoff equation, ln *K* against 1/*T*, Δ<sub>r</sub>*H*° from the slope | 8.2 |
| *K*<sub>a</sub>, *K*<sub>b</sub>, *K*<sub>w</sub> and p*K*<sub>a</sub> from Δ<sub>r</sub>*G*°; pH with activities; buffers; solubility products with mean activity coefficients; coupled reactions; the biochemical standard state and ATP hydrolysis; the Math note on base-10 and natural logarithms | 8.3 |
| Extent-of-reaction tables; reducing an equilibrium to one equation in *ξ*; closed-form and numerical solutions; compositions against *p* and *T*; simultaneous equilibria; ammonia synthesis at converter conditions and the departure from ideal gases there; Haber–Bosch | 8.4 |

So in this section: introduce and number the reaction Gibbs energy as a slope (suggested
`eq-ch08-rgk-slope`), the reaction quotient (`eq-ch08-rgk-q`), Δ<sub>r</sub>*G* =
Δ<sub>r</sub>*G*° + *RT* ln *Q* (`eq-ch08-rgk-drg`), the equilibrium constant (`eq-ch08-rgk-k`,
either *K* = exp(−Δ<sub>r</sub>*G*°/*RT*) or Δ<sub>r</sub>*G*° = −*RT* ln *K*, with the other form
unnumbered beside it) and Δ<sub>r</sub>*G* = *RT* ln(*Q*/*K*) (`eq-ch08-rgk-qk`); the other three
sections will cite them after the merge. Do not compute an equilibrium composition from *K* by
algebra: the minimum of the figure's *G*(*ξ*) is found by the script, and the text reads it off the
curve and points to Section 8.4, which owns the method. Do not move *K* with temperature (8.2): every
*K* in this section is at 298.15 K, and the lime example of Section 5.1 at kiln temperature is
discussed only through its crossover, below. Do not write *K*<sub>a</sub>, *K*<sub>sp</sub> or pH
(8.3); a solute's activity appears in the general list, with one aqueous example if you like, but
no acid–base or solubility calculation.

**Chapter 8's shared examples, so that no calculation is done twice.** Dinitrogen tetroxide,
N<sub>2</sub>O<sub>4</sub>(g) ⇌ 2 NO<sub>2</sub>(g): you give its *G*(*ξ*) curve and its *K* at
298.15 K; 8.2 moves *K* with temperature; 8.4 computes its composition at stated pressures. Ammonia,
N<sub>2</sub>(g) + 3 H<sub>2</sub>(g) ⇌ 2 NH<sub>3</sub>(g): you give *K* at 298.15 K (Your turn);
8.2 its pressure and temperature dependence; 8.4 its composition at converter conditions. Limestone,
CaCO<sub>3</sub>(s) ⇌ CaO(s) + CO<sub>2</sub>(g): yours only. **One rule for the whole chapter:**
Δ<sub>r</sub>*G*° at 298.15 K comes from the registry's Δ<sub>f</sub>*H*° and *S*° by Δ<sub>r</sub>*G*°
= Δ<sub>r</sub>*H*° − *T*Δ<sub>r</sub>*S*°, as Section 5.1 did; it is printed to 0.01 kJ mol⁻¹, and *K*
is computed from the printed Δ<sub>r</sub>*G*° and printed to two significant figures. All four
writers follow this rule, so the same *K* prints the same in every section. (Values from the JANAF
Gibbs-energy tables, used by 8.2 and 8.4 above 298.15 K, differ slightly; the chapter uses them only
at higher temperatures.)

**Overlap with Chapters 3–6 to avoid.** Cite Chapters 1–6 with `\ref`; their labels are final.

- 3.1 (`sec-ch03-transitions`) `\term`s the standard state, the standard pressure *p*° = 1 bar, the
  stoichiometric number *ν*<sub>B</sub> and the extent of reaction *ξ*, with Δ*n*<sub>B</sub> =
  *ν*<sub>B</sub>Δ*ξ* and the "mole of reaction" (Δ*ξ* = 1 mol), and mentions the plimsoll sign once.
  Do not `\term` any of them again or repeat the plimsoll remark. Its Math note on stoichiometric sums
  with signed coefficients (reversing an equation flips every *ν*<sub>B</sub>, adding equations adds
  them) is what makes *K* of a reversed equation 1/*K* and *K* of a sum the product: cite it.
  Its Δ*ν*<sub>g</sub> (`eq-ch03-trn-dnug`) is 8.2's tool; you need it only in the clause on *K*<sub>p</sub>.
- 3.2 (`sec-ch03-formation`) and 4.4 (`sec-ch04-thirdlaw`) give Δ<sub>r</sub>*H*° and
  Δ<sub>r</sub>*S*° from tables (`eq-ch03-frm-sum`, `eq-ch04-thl-rxn`), the inputs of the Worked
  example.
- 5.1 (`sec-ch05-gibbs`) `\term`s the standard reaction Gibbs energy and the standard Gibbs energy of
  formation, gives Δ<sub>r</sub>*G*° = Σ<sub>B</sub>*ν*<sub>B</sub>Δ<sub>f</sub>*G*°(B)
  (`eq-ch05-gib-rg`) with its table (`tab-ch05-gib-table`), and says, verbatim in substance, that
  Δ<sub>r</sub>*G*° "compares the pure reactants with the pure products, each in its standard state,
  and so it does not by itself say that a reaction goes to completion", and that the direction is
  decided "by the reaction Gibbs energy at its actual composition, which
  Section~\ref{sec-ch08-constant} relates to Δ<sub>r</sub>*G*°". You keep that promise. Its Example
  "Lime from limestone" (`ex-ch05-gib-lime`) found the temperature at which Δ<sub>r</sub>*G*° of
  CaCO<sub>3</sub> → CaO + CO<sub>2</sub> changes sign; you show what that crossover means (*K* = 1,
  an equilibrium CO<sub>2</sub> pressure of 1 bar) in one or two sentences, without recomputing it.
  Show once that Σ<sub>B</sub>*ν*<sub>B</sub>*μ*<sub>B</sub>° is the same Δ<sub>r</sub>*G*° that
  Eq. 5.x computes from formation values (the elements cancel, as in Section 3.2).
- 5.3 (`sec-ch05-gtp`) gives *G*<sub>m</sub>(*p*) = *G*<sub>m</sub>° + *RT* ln(*p*/*p*°) for an ideal
  gas (`eq-ch05-gtp-ideal`) and *G*<sub>m</sub>(*p*) ≈ *G*<sub>m</sub>° + *V*<sub>m</sub>(*p* − *p*°)
  for a liquid or solid (`eq-ch05-gtp-cond`): the second is your reason, with one number, that the
  activity of a pure solid or liquid stays 1 at ordinary pressures. Its ammonia Example
  (`ex-ch05-gtp-ammonia`) computed Δ<sub>r</sub>*G*° at 700 K; do not repeat it.
- 5.4 (`sec-ch05-fugacity`) `\term`s the chemical potential (`eq-ch05-fug-mu`), gives
  *μ*<sub>B</sub> = *μ*<sub>B</sub>° + *RT* ln(*p*/*p*°) for a pure ideal gas (`eq-ch05-fug-muid`)
  and *μ*<sub>B</sub> = *μ*<sub>B</sub>° + *RT* ln(*f*/*p*°) for a real one (`eq-ch05-fug-f`), and
  promised in its misconception box that in Chapter 8 the fugacity decides "how far a reaction
  between gases at high pressure proceeds". You write the activity of a real gas as
  *f*<sub>B</sub>/*p*° in the general list; the number at high pressure is 8.4's.
- 6.2 (`sec-ch06-criterion`) gives equal chemical potentials in coexisting phases; a phase
  transition is the simplest "reaction", and vaporization has *K* = *p*\*/*p*° (one sentence or an
  exercise, citing Section 6.3 for the vapor pressure; no Clausius–Clapeyron, which is 8.2's link).

**Chapter 7** (with its editors; cite only by section label, never its equations, figures or
numbers). From the Chapter 7 packets:

- **7.1 Partial molar quantities** (`sec-ch07-partial`) owns the chemical potential in a mixture,
  the fundamental equation with composition terms, d*G* = *V* d*p* − *S* d*T* +
  Σ<sub>J</sub>*μ*<sub>J</sub> d*n*<sub>J</sub>, and *G* = Σ<sub>J</sub>*n*<sub>J</sub>*μ*<sub>J</sub>.
  Your first step, d*G* = Σ<sub>B</sub>*μ*<sub>B</sub> d*n*<sub>B</sub> at constant *T* and *p*, is
  that equation; display it unnumbered, citing the section.
- **7.2 Ideal mixtures and ideal solutions** (`sec-ch07-ideal`) owns *μ*<sub>B</sub> =
  *μ*<sub>B</sub>° + *RT* ln(*p*<sub>B</sub>/*p*°) for a gas in an ideal mixture, Δ<sub>mix</sub>*G*
  = *nRT* Σ *x*<sub>J</sub> ln *x*<sub>J</sub> and its Math note on why *x* ln *x* is negative. The
  mixing term is why *G*(*ξ*) dips below the straight line joining pure reactants and pure products:
  cite the section, do not re-derive Δ<sub>mix</sub>*G*. Its packet promised that "the same *RT* ln
  of a composition becomes the reaction quotient" in Chapter 8.
- **7.3 Colligative properties** (`sec-ch07-colligative`): not needed (its *K*<sub>b</sub> and
  *K*<sub>f</sub> do not appear here).
- **7.5 Real solutions and activities** (`sec-ch07-activities`) `\term`s activity and activity
  coefficient and owns *μ*<sub>A</sub> = *μ*<sub>A</sub>\* + *RT* ln *a*<sub>A</sub> for the solvent,
  *μ*<sub>B</sub> = *μ*<sub>B</sub>° + *RT* ln *a*<sub>B</sub> with *a*<sub>B</sub> =
  *γ*<sub>B</sub>*b*<sub>B</sub>/*b*° for a solute, the solute's standard state, *γ*<sub>±</sub> and
  the Debye–Hückel law. Its last sentence points to you ("activities, not concentrations, enter
  equilibrium constants"). Use its forms; do not re-teach activity.

**Chapters 1–6, key ideas you build on, verbatim:**

- 3.1 (`sec-ch03-transitions`): "Tabulated enthalpy changes refer to substances in standard states;
  because enthalpy is a state function, they change sign when a process is reversed and add as their
  equations add."
- 4.1 (`sec-ch04-spontaneous`): "A change runs by itself when it raises the total entropy of system
  and surroundings; entropy, $S=k_\mathrm{B}\ln W$, counts the microstates over which matter and
  energy can spread."
- 5.1 (`sec-ch05-gibbs`): "At constant temperature and pressure a change can run by itself only if it
  lowers the Gibbs energy $G=H-TS$, and the decrease $-\Delta G$ is the most non-expansion work the
  change can deliver."
- 5.3 (`sec-ch05-gtp`): "Gibbs energy falls with rising temperature at a rate equal to the entropy and
  rises with pressure at a rate equal to the volume, which is large only for gases."
- 5.4 (`sec-ch05-fugacity`): "The chemical potential of a pure substance is its molar Gibbs energy;
  in the chemical potential of a real gas the fugacity, obtained from the compression factor, takes
  the place of the pressure."
- 6.2 (`sec-ch06-criterion`): "A pure substance takes the phase of lowest chemical potential, and two
  phases coexist only where their chemical potentials are equal; the slopes $-S_\mathrm{m}$ and $\Vm$
  decide where that happens."

**After this section (forward links).** Pointers to 8.2 (temperature), 8.3 (acids, solubility,
biochemistry) and 8.4 (compositions) are fine, one each at most. Outside Chapter 8 you may spend
the one allowed forward pointer (`spec/voice_textbook.md` §6.4) on Chapter 9: an electrochemical
cell measures Δ<sub>r</sub>*G* directly as a voltage, Δ<sub>r</sub>*G* = −*zFE* (one sentence, no
equation number, no Nernst equation).

## 3. Prerequisites the reader brings

General chemistry: *K*<sub>c</sub> and *K*<sub>p</sub> as ratios of concentrations or pressures
raised to their coefficients; *Q* against *K* for the direction of a reaction; pure solids and
liquids left out of *K*; Δ*G*° = −*RT* ln *K* as a formula. Chapter 2: rules for logarithms (2.2),
ln of a power (2.4). Chapter 3: standard states, *ν*<sub>B</sub>, *ξ*, sums over species. Chapter 4:
ln of a product (4.1), standard reaction entropies (4.4). Chapter 5: *G*, the spontaneity criterion
Δ*G* ≤ 0, Δ<sub>r</sub>*G*° from formation values, *G* of an ideal gas and of a condensed phase
against pressure, *μ*<sub>B</sub> and the fugacity. Chapter 7: *μ* in a mixture, *G* =
Σ*n*<sub>J</sub>*μ*<sub>J</sub>, the ideal-mixture chemical potential, Δ<sub>mix</sub>*G*,
activities and activity coefficients.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** ***ξ*** extent of reaction in mol and
***ν*<sub>B</sub>*** signed stoichiometric number (§3; both `\term`ed in 3.1). The brief wrote
*ν*<sub>J</sub>; the book's sums over the species of a reaction use B as the running label
(Σ<sub>B</sub>*ν*<sub>B</sub>, as in `eq-ch03-trn-rh` and `eq-ch05-gib-rg`), so write
Σ<sub>B</sub>*ν*<sub>B</sub>*μ*<sub>B</sub>; J is 7.1's running label in *G* =
Σ<sub>J</sub>*n*<sub>J</sub>*μ*<sub>J</sub>, and either is fine where you quote 7.1. ***K***, ***Q***
thermodynamic equilibrium constant (dimensionless) and reaction quotient (§3). Δ<sub>r</sub>*G*
(the reaction Gibbs energy at the actual composition) and Δ<sub>r</sub>*G*° (standard), process
subscript on the Δ (§1); *μ*<sub>B</sub>, *μ*<sub>B</sub>° always with a species label (§3, §8);
***a*<sub>B</sub>, *γ*<sub>B</sub>*** always with a species label; *p*<sub>B</sub> partial pressure,
*p*° = 1 bar (`p^\circ`); *f*<sub>B</sub> fugacity of B in a mixture (5.4's *f* with a label);
*x*<sub>B</sub>, *y*<sub>B</sub> mole fractions; *b*<sub>B</sub> molality; *c*<sub>B</sub> or [B]
concentration; *R*, *T*, *G*, *H*, *S*. Typography of the reaction Gibbs energy:
`\Delta_\mathrm{r}G` and `\Delta_\mathrm{r}G^\circ`.

**Say once, in words, what Δ<sub>r</sub> means here.** In Δ<sub>r</sub>*G* =
(∂*G*/∂*ξ*)<sub>*T*,*p*</sub> the Δ<sub>r</sub> is a derivative per mole of reaction at fixed
composition, not the difference between the Gibbs energies of the final and initial mixtures; the
same reading holds for Δ<sub>r</sub>*H* in Section 3.1. Students who read it as a finite difference
cannot make sense of Δ<sub>r</sub>*G* = 0 at equilibrium.

**Not in notation.md; use these forms and mention them in your note** (the four Chapter 8 writers
use the same forms; the chapter reader collects one batch):

- ***b*°** = 1 mol kg⁻¹ (`b^\circ`) and ***c*°** = 1 mol L⁻¹ (`c^\circ`), the standard molality
  and concentration, from the Chapter 7 batch (Section 7.5's form). The degree sign marks a standard
  state, as notation.md §1 requires.
- **Superscript \*** for a pure substance (Chapters 6 and 7): *μ*<sub>A</sub>\*, *p*\*.
- **Δ*ν*<sub>g</sub>** is already in the book (3.1); use it only in the *K*<sub>p</sub> clause.
- ***K*<sub>c</sub>, *K*<sub>p</sub>** (upright subscripts, `K_\mathrm{c}`, `K_\mathrm{p}`) only in
  the sentence or two that place general chemistry's constants against *K*; never as working
  symbols. If you would rather not give them symbols, say "the concentration and pressure ratios of
  general chemistry" in words.
- If you write *G* as a function, use the functional form *G*(*ξ*), as Chapter 6 wrote
  *p*\*(*T*); the equilibrium extent, if you need a symbol, is *ξ*<sub>eq</sub> (`\xi_\mathrm{eq}`,
  upright subscript; proposed).

**Collisions:**

- ***K* the constant against K the kelvin.** The constant is always italic *K* in math mode; the unit
  is always `\kelvin` inside `\SI` (upright). In sentences that hold both, prefer "*K* at
  \SI{298.15}{\kelvin}" to anything that puts the two letters side by side without a number between
  them. In alt text and long descriptions, which are plain text and read aloud, write "equilibrium
  constant K" at the first mention in each and spell the unit "kelvin" in any sentence that also
  holds the constant. In axis labels write the unit as K only where the other axis is not ln *K*,
  or write 1/*T* in units of 10⁻³ K⁻¹ and keep "ln K" on the other axis in italic (matplotlib math).
- Other K-symbols in the book keep their subscripts and never meet yours: *K*<sub>H</sub> (Henry's
  law, 7.2), *K*<sub>b</sub>, *K*<sub>f</sub> (ebullioscopic and cryoscopic constants, 7.3; *K*<sub>b</sub>
  is also 8.3's base constant), *K*<sub>M</sub> (Michaelis, Part II). Never a bare *K* for anything
  but the equilibrium constant.
- ***Q*** is the reaction quotient; *q* is heat (Chapter 2). The canonical partition function is
  Chapter 24's and is not your concern.
- ***ν*<sub>B</sub>** always with a species label. A bare *ν* is a frequency (Parts III–IV), and
  7.5's *ν*<sub>+</sub>, *ν*<sub>−</sub> count ions per formula unit; neither appears here.
- ***γ*<sub>B</sub>** always with a label; a bare *γ* is Chapter 2's heat-capacity ratio and 6.4's
  surface tension.
- **No *α*** for a degree of dissociation: *α* is the expansion coefficient (notation.md §3,
  Section 2.5). Use *ξ* or "the fraction of N<sub>2</sub>O<sub>4</sub> dissociated" in words.
- ***A*** is the Helmholtz energy only; the upright subscript A is a species label.
- ***θ*** is the Celsius temperature; write "25 °C (298 K)" in words with kelvin alongside, without
  the symbol.

**Terms** (`\term` once each): reaction Gibbs energy, reaction quotient, equilibrium constant (if
you prefer "thermodynamic equilibrium constant" at first use, `\term` that phrase and use "equilibrium
constant" after), heterogeneous equilibrium (if used). Do not `\term` extent of reaction,
stoichiometric number, standard state, standard pressure (3.1), standard reaction Gibbs energy,
standard Gibbs energy of formation (5.1), chemical potential, fugacity (5.4), activity, activity
coefficient (7.5). Exergonic and endergonic are 8.3's if used at all; do not use them here.

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 8 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch08/registry_values.md`, and the
registry agent's numbers check is `work/ch08/flags_registry.json`. Read **both in full**: a finding
there may concern every section. If either file is missing when you start, say so in your note and
add the values you need yourself, with sources.

Already in the registry (checked 2026-11-12): Δ<sub>f</sub>*H*° and *S*° at 298.15 K of NO<sub>2</sub>(g)
and N<sub>2</sub>O<sub>4</sub>(g) (JANAF), NH<sub>3</sub>(g), CaCO<sub>3</sub>(s), CaO(s),
CO<sub>2</sub>(g), CO(g), CH<sub>4</sub>(g), H<sub>2</sub>O(l) and H<sub>2</sub>O(g); *S*° of the
elements (`N2`, `H2`, `O2`, `C`, `Ca`); `materials.dry_air.co2_mole_fraction_2025` (the CO<sub>2</sub>
mole fraction of today's air); the history entry `standard-pressure-1982` (1 bar since 1982, 1 atm
before); `standards.atm`, `standards.p_standard`. *R* comes from `gas_constant()` in
`SB/compute/registry.py`. A trial with these values gives Δ<sub>r</sub>*G*° ≈ +4.7 kJ mol⁻¹ and
*K* ≈ 0.15 for N<sub>2</sub>O<sub>4</sub> ⇌ 2 NO<sub>2</sub> at 298.15 K, and *K* ≈ 6 × 10⁵ for the
ammonia synthesis; these are orders of magnitude for your planning, not numbers to type. Likely
needs, from the Chapter 8 fill: a measured *K* (or measured equilibrium composition) for
N<sub>2</sub>O<sub>4</sub> ⇌ 2 NO<sub>2</sub> near 298 K, if you compare the computed *K* with
experiment; water's vapor-pressure curve is already in the registry (`H2O.vapor_pressure_curve`,
Chapter 6) for an exercise on *K* = *p*\*/*p*°; molar volumes or densities of CaCO<sub>3</sub> and CaO (or of one solid)
for the one number on the activity of a solid under pressure.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s81-…}` from `compute/ch08/ch08_01.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (the chapter rule in §2:
*K* from the printed Δ<sub>r</sub>*G*°). An exponential magnifies rounding: 0.01 kJ mol⁻¹ in
Δ<sub>r</sub>*G*° moves *K* by about 0.4 percent at 298 K, which is why two significant figures are
honest for *K*. Large and small *K* go into scientific notation in math mode
(`$5.6\times10^{5}$`): write the mantissa and the exponent as two keys (for example
`s81-nh3-K-m`, `s81-nh3-K-e`), because `sig()` returns plain decimals. Write 298.15 K only where the
exact standard temperature is meant; a converted temperature keeps the decimals of its input
(`spec/formatting.md` §7). Values earlier chapters printed (Δ<sub>r</sub>*G*° of the lime reaction,
Δ<sub>f</sub>*G*° of ammonia) are recomputed from the registry in your own script, never read from
their `\val` keys. In matplotlib labels write ° as the Unicode character.

## 6. Math to explain at first use

1. **Exponential and logarithm as inverse functions** (the outline's Math note), at the step from
   ln *K* = −Δ<sub>r</sub>*G*°/*RT* to *K* = exp(−Δ<sub>r</sub>*G*°/*RT*): exp undoes ln and ln undoes
   exp, e<sup>ln *x*</sup> = *x* and ln e<sup>*y*</sup> = *y*, so taking the exponential of both sides
   frees *K*; exp is positive for every argument, so *K* is positive whatever the sign of
   Δ<sub>r</sub>*G*°, and *K* > 1 exactly when Δ<sub>r</sub>*G*° < 0; a change of *RT* in
   Δ<sub>r</sub>*G*° (one number from the script, about 2.5 kJ mol⁻¹ at 298.15 K) multiplies or divides
   *K* by e, and the exponential of a sum is a product (Section 1.2's Math note; cite it rather than
   restate). One to four sentences; Section 2.4's Math note already said e<sup>ln *x*</sup> = *x* in
   passing, so this note is about reading the pair as inverses, with the sign and size of *K*.
2. **Elementary steps in the Derivation, named in one clause each** (not new Math notes): the sum of
   logarithms is the logarithm of a product and *ν* ln *a* = ln *a*<sup>*ν*</sup> (Sections 4.1 and
   2.4), which turn Σ<sub>B</sub>*ν*<sub>B</sub> ln *a*<sub>B</sub> into ln Π<sub>B</sub>
   *a*<sub>B</sub><sup>*ν*<sub>B</sub></sup>; the product sign Π read like Σ, one factor per species
   (one sentence where it first appears: Chapters 1–6 never use `\prod`, checked 2026-11-12, so this is
   its first appearance unless Chapter 7 uses one); a negative exponent puts a reactant in the
   denominator.
3. **The slope of G(*ξ*)** uses the derivative as a slope (Section 2.3's Math note) and the minimum of
   a smooth curve where the slope is zero (Section 1.4's Math note): cite them in a clause; the
   slope −∞ at *ξ* = 0, where ln *x*<sub>B</sub> of an absent product falls without bound, is worth one
   sentence, because it is why a reaction always starts.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch05_01.tex` (Δ<sub>r</sub>*G*° from a table, the Worked example "Lime from limestone", a
table of formation values), `book/src/ch05_04.tex` (a chemical potential with a logarithm, a
Derivation, a Common misconception and an In practice box), `book/src/ch03_01.tex` (stoichiometric
sums, the Math note on signed coefficients), their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch05/ch05_01.py` (how Δ<sub>f</sub>*G*° is formed from Δ<sub>f</sub>*H*° and the
entropies of the elements). For a computed curve with CSV and a long description:
`fig-ch05-fug-phi` in `book/src/ch05_04.tex` or `fig-ch06-coe-three` in `book/src/ch06_02.tex` (lines
that cross, a minimum marked). The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from Chapters 1–6. The voice file's §5 sample includes a cooking story; do not
borrow it or its setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch08_01.tex` | replace the placeholder; starts `\section{Reaction Gibbs energy and the equilibrium constant}\label{sec-ch08-constant}` (numbers as 8.1) |
| `SB/src/ch08_01_exercises.tex` | starts `\exgroup{sec-ch08-constant}`, then exercises and problems |
| `SB/src/ch08_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch08/ch08_01.py` | every number; writes `SB/compute/out/ch08_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch08_01_*`; TikZ sources in `SB/figures/src/` |
| `work/ch08/08-01/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `rgk-`: `eq-ch08-rgk-…`, `fig-ch08-rgk-…`,
`tab-ch08-rgk-…`, `ex-ch08-rgk-…`, `der-ch08-rgk-…`, `exr-ch08-rgk-…`. `\val` keys start with
`s81-`. Cross-reference an exercise with `\ref{exr-ch08-rgk-…}` (prints as E8.n; it works in both
editions). Do not edit the chapter file `SB/src/ch08.tex`, the placeholders for 8.2–8.4, the opener,
Chapters 1–7, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s81/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch8\.S1|Ch8|Ch8\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s81/src/ch08_01.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The Derivation's chain Σ<sub>B</sub>*ν*<sub>B</sub>*μ*<sub>B</sub> = Σ<sub>B</sub>*ν*<sub>B</sub>*μ*<sub>B</sub>°
+ *RT* Σ<sub>B</sub>*ν*<sub>B</sub> ln *a*<sub>B</sub> = …, the reaction quotient written out for the
ammonia synthesis, and *G*(*ξ*) for the N<sub>2</sub>O<sub>4</sub> mixture are wide: set them as
`align` lines and check the 320 px reflow; check also that MathML reads the product sign Π and the
exponents *ν*<sub>B</sub> sensibly in the HTML. Wait for every build to finish before reporting.
Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Derivation**: from d*G* to *K*. Assumptions first (constant *T* and *p*; a single reaction;
  each species' chemical potential written with its activity, *μ*<sub>B</sub> = *μ*<sub>B</sub>° +
  *RT* ln *a*<sub>B</sub>, Sections 7.2 and 7.5). Steps: d*G* = Σ<sub>B</sub>*μ*<sub>B</sub>
  d*n*<sub>B</sub> (Section 7.1) with d*n*<sub>B</sub> = *ν*<sub>B</sub> d*ξ* (Section 3.1) gives
  (∂*G*/∂*ξ*)<sub>*T*,*p*</sub> = Σ<sub>B</sub>*ν*<sub>B</sub>*μ*<sub>B</sub>; insert the chemical
  potentials; Σ<sub>B</sub>*ν*<sub>B</sub>*μ*<sub>B</sub>° = Δ<sub>r</sub>*G*° (the same quantity as
  Eq. 5.x from formation values, because the elements' terms cancel); the logarithm rules collect the
  rest into *RT* ln *Q*; at the minimum of *G* the slope is zero, so Δ<sub>r</sub>*G*° = −*RT* ln *K*;
  subtracting gives Δ<sub>r</sub>*G* = *RT* ln(*Q*/*K*). Units at the end: every term in
  J mol⁻¹ (per mole of reaction), *Q* and *K* pure numbers because every activity is. The physical
  picture goes before the box: the mixture slides downhill on *G*(*ξ*) at constant *T* and *p*
  (Section 5.1's criterion), and stops where the slope is zero.
- a **Worked example**: *K* for N<sub>2</sub>O<sub>4</sub>(g) ⇌ 2 NO<sub>2</sub>(g) at 298.15 K from
  the registry's Δ<sub>f</sub>*H*° and *S*° (Δ<sub>r</sub>*H*°, Δ<sub>r</sub>*S*°, Δ<sub>r</sub>*G*°,
  then *K*), and what *K* says about a flask of the gas at 1 bar: Δ<sub>r</sub>*G*° is positive, yet
  *K* is not small, so an appreciable part of the gas is NO<sub>2</sub> (read the composition off the
  figure, from the script's minimum; the algebra is 8.4's). If the registry holds a measured *K* or
  equilibrium composition near room temperature, compare. Your turn: *K* of the ammonia synthesis
  at 298.15 K from Δ<sub>f</sub>*G*°(NH<sub>3</sub>) (Section 5.1's route, recomputed), which comes
  out of order 10⁵ although the plant runs hot (one clause; why is 8.2's and 5.3's);
- a **Quick example** (2–5 lines): limestone. *K* = *a*<sub>CaO</sub>*a*<sub>CO<sub>2</sub></sub>/*a*<sub>CaCO<sub>3</sub></sub>
  = *p*<sub>CO<sub>2</sub></sub>/*p*° with both solids pure; at 298.15 K, Δ<sub>r</sub>*G*° (recomputed
  from the registry) gives an equilibrium CO<sub>2</sub> pressure far below the CO<sub>2</sub> partial
  pressure of today's air (registry), so limestone in air does not decompose, and quicklime left in
  air takes up CO<sub>2</sub>. One sentence after the box: the crossover temperature of Section 5.1's
  Example is where *K* = 1, the temperature at which the CO<sub>2</sub> over the two solids reaches
  1 bar (in words; how *K* climbs toward 1 with temperature is 8.2's);
- a **Common misconception**, worded as the wrong idea: "Many students think that at equilibrium the
  standard reaction Gibbs energy Δ<sub>r</sub>*G*° is zero." The reply: Δ<sub>r</sub>*G*° is a fixed
  number at a given temperature, the slope of *G* between pure, standard-state species; what vanishes
  at equilibrium is the slope at the actual composition, Δ<sub>r</sub>*G*. Number: for
  N<sub>2</sub>O<sub>4</sub>, Δ<sub>r</sub>*G*° = +4.7 kJ mol⁻¹ (from the script) at every composition,
  while Δ<sub>r</sub>*G* runs from −∞ at pure N<sub>2</sub>O<sub>4</sub> through zero at the minimum of
  the figure. Δ<sub>r</sub>*G*° = 0 means only *K* = 1. Place it after the Worked example, not next to
  the Quick example if that would make the reading choppy.

**The direction of change** is text, with numbers: for a stated mixture of N<sub>2</sub>O<sub>4</sub>
and NO<sub>2</sub> at 1 bar (a stated, typical composition in the script), *Q* against *K* and the sign
of Δ<sub>r</sub>*G* = *RT* ln(*Q*/*K*), so the reader sees the sign rule work once.

**Activities in *K*** is text, organized by phase, each with its activity and the condition under
which it reduces to the general-chemistry form: an ideal gas, *a*<sub>B</sub> = *p*<sub>B</sub>/*p*°;
a real gas, *f*<sub>B</sub>/*p*° (Section 5.4; one clause that the correction matters at high
pressure, Section 8.4); a solute, *γ*<sub>B</sub>*b*<sub>B</sub>/*b*° (Section 7.5), close to
*b*<sub>B</sub>/*b*° when dilute and, in dilute water, numerically close to *c*<sub>B</sub>/*c*°; the
solvent, *a*<sub>A</sub> ≈ 1 in a dilute solution; a pure solid or liquid, *a* = 1 at *p*°, and
within a fraction of a percent of 1 up to many bar (one number from Section 5.3's
*V*<sub>m</sub>(*p* − *p*°)/*RT* for one solid, from the script). Then why *K* is a pure number and
why its value depends on the choice of standard state (the 1 bar against 1 atm history in one
sentence, registry `standard-pressure-1982`, with the factor (1.01325)<sup>Δ*ν*<sub>g</sub></sup> in
words or one line). Then *K*<sub>c</sub> and *K*<sub>p</sub> of general chemistry as the ideal,
dilute approximations to *K* (two sentences). Then *K* of a reversed equation (1/*K*), of a multiplied
equation (*K*<sup>*n*</sup>) and of a sum of equations (the product), from the stoichiometric sums of
Section 3.1 (one short paragraph, or an exercise).

**History.** None needed, and no historical image: this section tells no history.

Figures (one, or two at most): (1) *G* of a mixture made from 1 mol of N<sub>2</sub>O<sub>4</sub> at
298.15 K and 1 bar, against *ξ* from 0 to 1 mol, computed from the registry for ideal gases, relative
to pure N<sub>2</sub>O<sub>4</sub>; with the straight line from pure N<sub>2</sub>O<sub>4</sub> to
pure NO<sub>2</sub> (each at 1 bar, unmixed), whose slope is Δ<sub>r</sub>*G*°; the minimum marked.
Message: mixing pulls *G* below the straight line, so the minimum, equilibrium, lies between pure
reactant and pure product even though the straight line rises. A second panel, if it helps, shows
Δ<sub>r</sub>*G* against *ξ* crossing zero at the same *ξ*; one message per panel; brand colors for
one or two series (`spec/figures_and_accessibility.md` §3). (2) Optional: a schematic or small table of
*K* against Δ<sub>r</sub>*G*° at 298.15 K over a wide range (say ±60 kJ mol⁻¹), showing that a few
tens of kJ mol⁻¹ separate "nothing happens" from "goes to completion"; a table with five rows from the
script is enough. Each figure with caption (finding first, "computed" for lines), alt text and long
description through `\val`, and CSV of the plotted data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: *K* at 298.15 K for a reaction from registry
Δ<sub>f</sub>*H*° and *S*° in a new context (water-gas shift for hydrogen, or the formation of
NO in air, which explains why air does not burn at room temperature); Δ<sub>r</sub>*G* of a stated
nonequilibrium mixture and the direction it reacts; *K* of the reversed and of the doubled equation,
and the same written for one mole of ammonia (Math skill, if it helps: powers and logarithms);
Δ<sub>vap</sub>*G*° of water at 298.15 K from its vapor pressure (*K* = *p*\*/*p*°, registry), with
one sentence on why it is positive although water evaporates from an open glass; the activity of a
pure solid at a stated high pressure (Section 5.3's term) and why it can be set to 1; what Δ<sub>r</sub>*G*°
would have to be for *K* to reach 10⁶ (exponential and logarithm as inverses). Problems 1–3, for
example: for an isomerization A ⇌ B of ideal gases (a registry pair if one exists, such as
*n*-butane and isobutane, otherwise stated illustrative values), write *G*(*ξ*), differentiate, and
show that the minimum lies at *x*<sub>B</sub>/*x*<sub>A</sub> = *K*, so the mixing term alone sets the
position; show that the slope of *G*(*ξ*) goes to −∞ as *ξ* → 0, so no reaction can be stopped at pure
reactants; the factor by which *K* of the ammonia synthesis changes when the standard pressure is
1 atm instead of 1 bar, and why the factor is so close to 1. Each with a full worked solution whose
numbers come from the compute script. Vary contexts (air and combustion, industry, geology and
building materials, the atmosphere, the laboratory). Avoid temperature dependence of *K* (8.2),
acids, bases and solubility (8.3), and equilibrium compositions from *K* beyond a one-variable
isomerization (8.4).
