# Writer note: Section 25.4 Mean energy and heat capacity

Writer agent (claude-opus-5-5), 2026-11-15, sandbox `sandboxes/s254`. Files: `src/ch25_04.tex`,
`src/ch25_04_practice.tex`, `src/ch25_04_solutions.tex`, `compute/ch25/ch25_04.py` (writes
`compute/out/ch25_04.tex`, `figures/ch25_04_n2.{pdf,svg,csv}`, `figures/ch25_04_hydrogen.{pdf,svg,csv}`),
`audit_s254.js` (filtered copy of the axe script).

## Storyline (written before drafting)

- **Question:** How much energy does a molecule hold at a given temperature, how much more does it take
  up per kelvin, and why did hydrogen's heat capacity resist the theory of molecular rotation until its
  two forms were treated as separate gases?
- **Answer:** The mean energy is −d ln *q*/d*β* at fixed volume, a sum of one term per motion. Each term
  reaches its equipartition value only once *k*<sub>B</sub>*T* exceeds its level spacing, so the heat
  capacity climbs in smooth steps (translation at once, rotation above *Θ*<sub>R</sub>, vibration above
  *Θ*<sub>V</sub>); a set of levels with a top gives a peak instead; and hydrogen, whose ortho and para
  forms do not interconvert, follows the curve of a mixture frozen at its room-temperature ratio.
- **Entry:** the historical episode (the section structure's), worded only as far as
  `history.dennison-hydrogen-1927` supports: an early calculation fitted only with one set of states
  given twice the weight of the other (Hund, from Dennison's abstract; not named), Dennison 1927, and
  agreement of computed and measured heat capacities since. The second lead paragraph says where the
  section goes and that it ends with hydrogen.
- **Steps (one subsection each):** (1) the mean energy from ln *q* (Math note); (2) two known results
  recovered, 3/2 *k*<sub>B</sub>*T* and Eq. 13.9; (3) equipartition as a limit (Quick example: N<sub>2</sub>
  rotation); (4) heat capacity, motion by motion (Math note, Figure 1, misconception, Worked example,
  solids paragraph, In practice); (5) a peak instead of a step (chlorine atom); (6) the heat capacity of
  hydrogen (Figure 2, the puzzle closed).

## First sentences of the paragraphs, in order

Lead: Hydrogen gas loses its rotational heat capacity on cooling, long before it liquefies. / The mean
energy of a molecule is one derivative of the logarithm of its partition function, and the heat capacity
is a second derivative, taken motion by motion.
*Mean energy:* A molecule in thermal equilibrium occupies level *i* … with the probability of Section
25.2. / [Math note] / This result gives the mean energy of one molecule from its partition function
alone. / The derivative has a plain physical reading. / The partition function of a molecule is a
product … (so ⟨ε⟩ is a sum over motions).
*Two known results:* The translational partition function … contains the temperature only through Λ. /
The vibrational partition function of Section 25.2 … is measured from the lowest level.
*Equipartition:* Both results take a simple form once the levels lie close together compared with
*k*<sub>B</sub>*T*. / Rotation of a linear molecule shows the limit at work. / [Quick example] / A vibration
reaches the limit only when its step is small. / The quantum oscillator also keeps its zero-point
energy. / Counting square terms gives the classical energy of any molecule.
*Heat capacity:* For a gas of independent molecules the energy of the gas is the sum of the energies of
its molecules. / [Math note] / For vibration we write ⟨ε⟩<sub>V</sub> = … and differentiate. / Adding the
three shares gives the heat capacity of a diatomic gas at every temperature. / Above about 1000 K the
tabulated points rise above the computed curve. / [Figure 1, misconception] / The vibrational term
completes the account of Section 2.3. / [Worked example] / The same formula also describes the vibrations
of a crystal. / [In practice]
*Peak:* A motion whose levels go on without end takes up more energy at every higher temperature. / The
heat capacity follows with the chain rule, as for vibration.
*Hydrogen:* In hydrogen, rotation freezes out while the gas is still a gas. / The levels of hydrogen come
in two sets that do not mix. / [Figure 2] / An equilibrium mixture of the two forms has the partition
function *q*<sub>para</sub> + 3*q*<sub>ortho</sub>. / The frozen mixture and the equilibrium mixture differ
most where the puzzle lay.

Share of words before the main result (Eq. 25.1, ⟨ε⟩ = −d ln *q*/d*β*): about 270 of 3230, 8%.

## Length

`prose_stats`: 3230 words (target 4000, range 3200–4800), 157 sentences, median 20 words, 1 short
opener ("The derivative has a plain physical reading."), 0.3 colons per 1,000 words. I end below the
target because the scope of the outline row is covered: the derivations are short (each partition
function is restated, not rederived), the boxes are kept short (proportion rule), and the
two-level and hydrogen subsections need no more than their equations, one figure and a few numbers.
Padding the checks or the lead would repeat Sections 1.2, 13.2 and 13.3. If the editor wants the
target, the natural additions are a short paragraph on O<sub>2</sub> (its low-lying electronic states, from
`electronic_states_huber_herzberg`) as a third case in "A peak instead of a step", or a sentence pair on
D<sub>2</sub>.

## Decisions and things I was unsure about

- **Derivative notation:** −d ln *q*/d*β* as in the outline, with one sentence that the derivative is taken
  at constant volume (not ∂).
- **Hydrogen uses B̃<sub>0</sub>, not B̃<sub>e</sub> (an exception to the chapter convention).** With
  B̃<sub>e</sub> (Θ<sub>R</sub> = 87.55 K) the para curve misses the tabulated para values by up to 0.06*R*
  near 100 K; with B̃<sub>0</sub> = B̃<sub>e</sub> − α<sub>e</sub>/2 = 59.32 cm⁻¹ (Θ<sub>R</sub> = 85.35 K, the
  constant the registry check also used for 25.3) every curve stays within 0.01*R* of the tables. The text
  says in one sentence that it uses the constant of the lowest vibrational level, citing 22.2, where
  B̃<sub>0</sub> is defined. α<sub>e</sub> is never printed. 25.3 should use the same Θ<sub>R</sub> for hydrogen
  (the chapter reader may want to check).
- **Registry check N7 (WebBook hydrogen Cp are computed):** the points in Figure 2 are labeled
  "tabulated (computed)" on the plot; the caption says they come from an equation of state whose
  ideal-gas part is computed from the same levels, not from measurement; the text says they "show what
  the tables assume rather than test it". The statement that measured heat capacities follow the frozen
  mixture rests on `history.dennison-hydrogen-1927` (Woolley et al. 1948, p. 391: theory and experiment
  agree since Dennison's treatment). Nothing digitized. The entry also prints the tabulated
  *C*<sub>*V*,m</sub>/*R* of normal hydrogen at 300 K and 50 K, labeled "in the tables".
- **Dennison's 3 : 1 non-interconverting mixture** is, per the registry note, the standard account but
  not read in his text. I attribute to him only "the treatment of the two forms, ortho and para, with
  which computed and measured heat capacities have agreed ever since" and "treatment of ortho and para
  hydrogen as separate forms"; the frozen-mixture physics is presented as the book's own calculation.
- **Figure 1 rotation band** is the rigid-rotor sum over all *J* without the nuclear-spin weights of
  <sup>14</sup>N<sub>2</sub>; the caption says these matter only below the boiling point (the hypothetical
  region). The small overshoot to 1.1*R* near 2.3 K is in the long description, not in the text.
- **Figure 2 omits ortho-hydrogen alone** (crowding); the caption says so. The text gives one ortho
  number (0.03*R* at 100 K).
- **Your turn (CO<sub>2</sub>):** I include the two stretches (given as 0.068*R*). The ideal-gas ratio 1.288
  lies 0.5% below Table 2.2's measured 1.294, which is for the real gas at 1 bar; with the bend alone the
  ratio would be 1.294 by coincidence, so I did not use that version.
- **Worked example temperatures:** 298.15 K (the table's row; also the standard temperature) and 2000 K.
  Model against table: 0.06% low at 298.15 K, 1.1% low at 2000 K, 3.6% low at 6000 K (caption).
- **In practice:** worded from `history.thermochemical-tables-from-spectra` (JANAF CO page; Woolley 1948
  for hydrogen, "a careful compilation", unnamed). The sentence on why the spectroscopic route wins (a
  gas-filled calorimeter holds little substance) is my explanation, not a quotation; the editor may cut it.
- **Schottky in solids:** one hedged sentence, no data ("often at a few kelvin").
- **Translation levels:** "lie so close together that this holds at every temperature at which the
  substance is a gas (Section 25.3)" relies on 25.3 showing *q*<sub>T</sub> is huge; check against 25.3's
  final text.
- **No forward pointer.** The opener's "heat capacity of air" is delivered in the Worked example
  (N<sub>2</sub> at 298.15 K, one clause on O<sub>2</sub> and Ar).
- **Practice P25.6 (paramagnetic ion):** the gap 5.00 cm⁻¹ and the equal degeneracies are stated as chosen.
  The packet's Einstein-solid item is not included: no solid other than graphite, copper and lead has a
  heat capacity in the registry, and a chosen Θ<sub>E</sub> for a named solid would be an invented fact.
- **Challenge C25.2** compares normal → equilibrium at 77.4 K (354 J/mol) and 20.4 K (1061 J/mol); I
  dropped the comparison with Δ<sub>vap</sub>*H* because 25.3's In practice makes it.

## Earlier values recomputed and asserted (in the script)

`s23-cp-n2` = 29.12 (JANAF 29.124 at 298.15 K, four figures); `s24-tab-co2-g` = 1.294 and
`s24-tab-{ar,n2,co2}-cvR` (from `cp_298K_1bar`, `cv_298K_1bar`); `s225-bend-x` = 3.22. Woolley's
equilibrium para fractions are reproduced to 0.6 percentage points from 20 K up (assert, not printed).

## Registry

No values added. Used: N2 `diatomic_constants_X_huber_herzberg`, `janaf_table_to_6000K`,
`saturation_enthalpies`, `cv_298K_1bar`; H2 `diatomic_constants_X_huber_herzberg`,
`cp_low_pressure_normal_webbook`, `cp_low_pressure_para_webbook`, `saturation_enthalpies`,
`ortho_para_equilibrium_wsb1948` (check only); CO2 `vibrational_frequencies_cccbdb`, `cp_298K_1bar`,
`cv_298K_1bar`; Ar `cv_298K_1bar`; H2O `vibrational_frequencies_cccbdb`, `janaf_table_gas`; Cl
`energy_levels_asd`, `janaf_table_gas`; I2 `diatomic_constants_X_huber_herzberg`,
`janaf_table_gas_to_6000K`; `materials.flat_flame_ch4_air` (flame 22, 2100 K); history
`dennison-hydrogen-1927`, `thermochemical-tables-from-spectra`. Flags N1–N6, N8–N10 do not touch this
section.

## Notation to propose (spec/notation.md §9 format)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| ⟨*ε*⟩ | mean energy of one molecule, from the ground level (outline decision 8) | 25.4 | approved for Part V |
| ⟨*ε*⟩<sub>T</sub>, ⟨*ε*⟩<sub>R</sub>, ⟨*ε*⟩<sub>V</sub>, ⟨*ε*⟩<sub>E</sub> | contributions by motion, labels as on *q* | 25.4 | proposed |
| *C*<sub>*V*,m</sub>(trans), (rot), (vib), (el); *C*<sub>*V*,m</sub>(para), (ortho) | heat-capacity contributions, a word in parentheses (a superscript T would read as a transpose or temperature, and "(R)" as the gas constant) | 25.4 | proposed |
| *x* = *Θ*<sub>V</sub>/*T*, *x* = *ε*<sub>1</sub>/*k*<sub>B</sub>*T* | reduced variable, defined at each use | 25.4 | as in 13.3 |
| *q*<sub>para</sub>, *q*<sub>ortho</sub> | rotational sums over even and odd *J* | 25.4 | proposed (25.3 may name them first) |
| *ε*<sub>1</sub>, *g*<sub>0</sub>, *g*<sub>1</sub> | upper-level energy and degeneracies of a two-level system | 25.4 | uses §7's *ε*<sub>*i*</sub>, *g*<sub>*i*</sub> |

*hν* = *k*<sub>B</sub>*Θ*<sub>V</sub> is used for the vibrational step (Part III notation).

## Interactives (none in the text)

Two would fit: *C*<sub>*V*,m</sub>(*T*) of a diatomic gas with Θ<sub>R</sub> and Θ<sub>V</sub> sliders (Figure 25.1 is
its static equivalent), and the hydrogen curves with a slider for the frozen ortho fraction (Figure 25.2).

## Photographs

None (none assigned to 25.4).

## Build results

- `build_figures.ps1`: both figures rendered (PDF, SVG, CSV) and inspected; labels fixed in two rounds
  (rotation sum extended to J < 400 after the first render showed a falling total at high T; the
  "classical value" label in Figure 2 removed because it sat on the para curve; the caption names the
  dotted line instead).
- `build_print.ps1`: veraPDF PDF/UA-2 **PASS**; no undefined references; `column_gaps.py` on the section
  pages (13–17): 0 columns short by more than 10%.
- `build_html.ps1` + headless axe (`audit_s254.js`, FILTER as in the packet): 24 pages, 96 runs,
  **0 violations, no overflow at 320 px**. The first audit found two 320-px overflows (the first display
  of the Worked example, now `align*`, and a long inline chain in the P25.5 solution, now split; the same
  change made in the C25.1 solution); both gone in the rerun.
- `si_comma_check.py`: 0 siunitx hits in my files (the one plain-math hit is in ch01_01, not mine).
- `prose_stats`: 3230 words, median sentence 20, 1 short opener, 0.3 colons per 1,000 words; "hence"
  once; no "notice", "very", "really".
