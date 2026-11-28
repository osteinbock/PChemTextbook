# Section packet: 18.4 Labeling atomic states: term symbols and Hund's rules

Chapters 17–18 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You work only
in your sandbox `sandboxes/s184/` (called SB below), a short book prepared by the orchestrator with
`tools/make_sandbox.py 18.4 --short III` (`work/short_sandbox_2026-11-14.md`): it builds the front matter and
Part III only, in under a minute (print) and about two minutes (HTML). References into Chapters 0–12 print the
right numbers as plain text without links; read those chapters in `book/src`. All other Part III sections,
including 18.1–18.3, are heading-only placeholders while they are written in parallel: cite them only by their
section labels, never their equations, figures or `\val` keys. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win. Part III
belongs to semester 2. This section closes Chapter 18.

## 1. Assignment

- **Section:** 18.4 *Labeling atomic states: term symbols and Hund's rules*, Chapter 18 *Electron configurations
  and the periodic table*, the fourth of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840), including
  boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for the target itself.
  A fair split: about 500 words on coupling the electrons' angular momenta to *L*, *S* and *J* (Russell–Saunders); 300 on
  the term symbol and on counting microstates (Math note); 650 on the Worked example (carbon 2p<sup>2</sup>) with its table;
  450 on Hund's rules against carbon's measured levels with Figure 1; 550 on selection rules, singlet and triplet helium
  and mercury's intercombination line with Figure 2; 250 on the misconception; 500 on the In practice box (atomic
  emission and absorption in analysis).
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 18.4 | Labeling atomic states: term symbols and Hund's rules | 4 | Russell–Saunders coupling; total *L*, *S*, *J*; term symbols for a configuration (carbon 2p<sup>2</sup>); Hund's rules; selection rules; singlet and triplet helium; atomic emission and absorption spectrometry in analysis | Counting microstates of a configuration |

  The title was renamed by the title check (it was "Term symbols and atomic spectra", close to McQuarrie & Simon 8
  "Atomic Term Symbols Are Used to Describe Atomic Spectra" and Atkins 8C "Atomic spectra"). Avoid these subsection
  headings (Atkins 8C, Engel & Reid 11, McQuarrie & Simon 8, from memory, not from a checked contents page; the style
  checker checks): "Term symbols" alone, "Atomic spectra", "Russell–Saunders coupling" alone, "Hund's rules" alone,
  "Selection rules" alone, "The spectra of complex atoms", "Singlet and triplet terms", "Spin–orbit coupling", "Atomic
  Term Symbols". Standard names are acceptable under the title principle (`spec/CHANGELOG.md`, 2026-11-12) when joined
  with our own words; headings that state the physics are better ("Adding the electrons' angular momenta", "One
  configuration, several terms", "Which term lies lowest", "Lines allowed and lines forbidden", "Atoms as analytical
  probes").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch18_opener.tex` is the orchestrator's, do
  not edit it): "the periodic table, written down from chemical behavior decades before the electron was known, follows
  from two quantum rules: electrons repel each other, and no two can share a state." Your section shows both rules
  at work inside one configuration: the Pauli principle limits which microstates exist, and the repulsion (through
  exchange) sorts them in energy. Do not repeat the opener's history (no `history` entry supports its dates).

## 2. Neighbors

**Who owns what in Chapter 18 and the chapters it builds on.** Chapters 13–17 and the other three sections of
Chapter 18 are written at the same time. In SB they are placeholders, so cite them only as
`Section~\ref{sec-ch18-...}` and so on (labels below), never their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| The vector model, space quantization, only *L*<sup>2</sup> and *L*<sub>*z*</sub> sharp together (`sec-ch16-angmom`); *l*, *m*<sub>*l*</sub>, *l*(*l* + 1)*ħ*<sup>2</sup> (`sec-ch16-rotor`) | 16.2–16.3 |
| Hydrogen's levels and lines (`sec-ch17-hydrogen`); orbital labels (`sec-ch17-orbitals`) | 17.1–17.2 |
| **Spin *s*, *m*<sub>*s*</sub>; the Bohr magneton *μ*<sub>B</sub>; spin–orbit coupling and *j* = *l* ± 1/2; the Math note on adding two angular momenta in the vector model; the spin–orbit energy ∝ [*j*(*j* + 1) − *l*(*l* + 1) − *s*(*s* + 1)]; the sodium D doublet (3p splitting 17.2 cm⁻¹; Worked example); Δ*l* = ±1 and Δ*j* = 0, ±1; one-electron term symbols <sup>2</sup>S<sub>1/2</sub>, <sup>2</sup>P<sub>3/2</sub>** (`sec-ch17-spin`) | 17.3 |
| Variation and perturbation (`sec-ch18-approx`); helium's ground state, *Z*<sub>eff</sub>, shielding and penetration (`sec-ch18-helium`) | 18.1–18.2 |
| **Antisymmetry *ψ*(2, 1) = −*ψ*(1, 2), the spin functions *α* and *β*, the Slater determinant, helium's 1s<sup>2</sup> as space times a spin part "with no net spin", the Pauli principle (at most two electrons per orbital), exchange qualitatively ("parallel spins keep apart, and the energy is lower"), the building-up order, general chemistry's Hund's rule in a clause (pointer to 18.4, which you deliver), Cr and Cu, ionization-energy trends** (`sec-ch18-pauli`) | 18.3 |
| **Russell–Saunders coupling; *L*, *S*, *J* and *M*<sub>*L*</sub>, *M*<sub>*S*</sub>; term symbols <sup>2*S*+1</sup>*L*<sub>*J*</sub> of a configuration; closed shells contribute nothing; counting microstates (Math note); carbon 2p<sup>2</sup> (Worked example); Hund's rules, checked against carbon's measured levels and the stored ground levels of B–Ne; the interval rule; when Russell–Saunders coupling holds (light atoms, against mercury); selection rules Δ*S* = 0, Δ*L* = 0, ±1, Δ*J* = 0, ±1; singlet and triplet helium (1s2s, 1s2p) with numbers; mercury's intercombination line; atomic emission and absorption spectrometry (In practice)** | **18.4** |
| Transition dipoles and intensities, Beer–Lambert absorbance, line widths, molecular term symbols (Part IV, Chapters 21–24); EPR (Chapter 24) | Part IV |

So in this section: cite 17.3 for *j*, the vector-model addition (its Math note: you extend it to many electrons in one
sentence, not a new Math note), the spin–orbit energy and the one-electron term symbols (you generalize the symbol; do not
re-explain its parts for one electron); cite 18.3 for antisymmetry, the spin functions and exchange, and deliver 18.3's
pointer (Hund's rules stated with terms); cite 16.2 for the vector model. The sodium D lines are 17.3's: in the In practice
box use them as the analytical line without recomputing the splitting. Intensities, absorbance and line shapes are Part
IV's: say "strong" and "weak" with the stored A values as ratios, and use no absorbance or Beer–Lambert law (one clause at
most, without the equation, if the In practice box needs it, and no pointer). Molecular term symbols are Chapter 19's or
Part IV's: none here.

Number these equations (suggested labels): the allowed values of *L* and *S* for two electrons (`eq-ch18-ter-ls`), the
allowed *J* (`eq-ch18-ter-j`, the many-electron form of 17.3's rule), the term symbol <sup>2*S*+1</sup>*L*<sub>*J*</sub>
(`eq-ch18-ter-symbol`, as a display of the pattern), the number of microstates (`eq-ch18-ter-count`, citing
`eq-ch04-spo-binom`), and the interval rule (`eq-ch18-ter-interval`, if you state it as an equation). Part IV may cite
`eq-ch18-ter-symbol`.

**One set of rules for Chapter 18** (all four packets carry them):

- **Energies.** Model calculations in units of the model's natural energy, with eV beside them where an atom is compared
  with experiment; ionization energies in eV as stored; **atomic levels in cm⁻¹ and eV** (the registry stores levels in
  cm⁻¹; convert with *hc*/*e* in the script, never by a typed factor). Fine-structure intervals in cm⁻¹.
- **Model against experiment.** 18.3 and 18.4 use measured levels and say "measured". The He I levels are bracketed in
  ASD (semi-empirical values from Drake's calculations; flag N6): say "evaluated" or "tabulated" once if precision is the
  point, otherwise "measured" is not wrong for their differences at the digits you print; check flag N6 and decide.
- **Configurations** typeset as 1s<sup>2</sup>2s<sup>2</sup>2p<sup>2</sup> or [Xe]4f<sup>14</sup>5d<sup>10</sup>6s<sup>2</sup> with upright letters (the registry
  prints "2s2.2p2"; convert, consistently, as 18.2 and 18.3 do).
- **Vacuum and air.** ASD prints wavelengths in vacuum below 200 nm and in standard air above. Mercury's 184.9 nm line is a
  vacuum wavelength and its 253.7 nm line an air wavelength (253.728 nm in vacuum, registry check): say which, and compare
  vacuum with vacuum.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs; numbers of
  10,000 or more take thousands commas in prose (10,192.66 cm⁻¹) or scientific notation in math mode.

**Overlap with Chapters 0–12 to avoid.** Cite Chapters 0–12 with `\ref`; their labels are final.

- **4.1** (`sec-ch04-spontaneous`): **the binomial coefficient** *W* = *N*!/[*N*<sub>L</sub>!(*N* − *N*<sub>L</sub>)!]
  (`eq-ch04-spo-binom`), the number of ways to choose which of *N* molecules sit in the left half, with factorials defined
  there; and **microstate** as a term (`\term` there: do not `\term` it again; say "microstate of a configuration" and cite
  4.1 for the word, adding that here a microstate is one assignment of electrons to spin–orbitals). Your Math note cites
  `eq-ch04-spo-binom`: choosing which 2 of the 6 spin–orbitals of a p subshell are filled is the same count, 15.
- **11.1** (`sec-ch11-collisions`): **the Boltzmann factor** (its Math note: "A factor of the form exp(−*E*<sub>min</sub>/*RT*) is a
  Boltzmann factor, and it measures an energy in units of *RT*"): cite it in the In practice box for the fraction of atoms
  excited in a hot source. Write it per atom with *k*<sub>B</sub>*T* (as 0.1 relates *k*<sub>B</sub>*T* and *RT*), and give the ratio of
  the numbers of states in words ("three times as many 3p states as 3s states"), never with a degeneracy symbol *g* (Part
  V's).
- **0.1** (`sec-ch00-units`): the electronvolt; comparing an energy with thermal energy (Figure 0.1 `fig-ch00-uni-energies`).

**Key ideas you build on, verbatim:**

- 4.1 (`sec-ch04-spontaneous`): "A change runs by itself when it raises the total entropy of system and surroundings;
  entropy, $S=k_\mathrm{B}\ln W$, counts the microstates over which matter and energy can spread." (For the word
  microstate and the counting.)
- 11.1 (`sec-ch11-collisions`): read its Key idea in `book/src/ch11_01.tex` or `work/book_map.md` before citing it; you need
  only its Boltzmann-factor Math note.
- Chapters 13–18.3 have no Key ideas yet. What they will establish, from the outline: 16.2, the vector model; 17.3, spin,
  *j*, spin–orbit coupling, one-electron term symbols, Δ*l* = ±1; 18.3, antisymmetry, the spin functions, exchange,
  configurations.

**After this section (forward links).** Chapter 19 uses σ, π and molecular configurations; Part IV treats intensities. No
forward pointer is needed; if you use one, deliver it to the next few sections only. You **deliver** 18.3's pointer and 17.3's
groundwork (the one-electron term symbol extended).

## 3. Prerequisites the reader brings

General chemistry: configurations, "Hund's rule" as "fill orbitals singly with parallel spins first", unpaired electrons
and paramagnetism, flame tests and line spectra of the elements; perhaps atomic absorption from an analytical course.
Combinatorics: factorials and the binomial coefficient (4.1). Chapters 16–18.3 (parallel): the vector model, spin, *j*,
one-electron term symbols, Δ*l* = ±1, antisymmetry, spin functions, exchange, configurations.

## 4. Notation (`spec/notation.md`)

**Listed:** ***l*, *m*<sub>*l*</sub>, *s*, *m*<sub>*s*</sub>, *j*, *n*, *E*** (§5); ***h*, *c*, *e*, *k*<sub>B</sub>** (§2); ***ν̃*** (§6);
***W*** (number of microstates, §7, Part V; 4.1 uses it in Part I) for the count, if you write a symbol at all.

**Not in notation.md; use these forms and list them in your note** (the Chapter 18 writers use the same forms where they
overlap; the chapter reader collects one batch for `spec/notation.md` §9; Decision 9 names *L*, *S*, *J*):

- ***L*, *S*, *J*** (italic), the total orbital, spin and total angular momentum quantum numbers (Decision 9), and ***M*<sub>*L*</sub>,
  *M*<sub>*S*</sub>, *M*<sub>*J*</sub>** their *z*-component quantum numbers (propose; italic subscripts). ***l*<sub>1</sub>, *l*<sub>2</sub>, *s*<sub>1</sub>,
  *s*<sub>2</sub>** for the individual electrons (propose).
- **Term symbols** <sup>2*S*+1</sup>*L*<sub>*J*</sub> with the **letter upright** (S, P, D, F for *L* = 0, 1, 2, 3; `{}^{3}\mathrm{P}_{0}`), the
  multiplicity 2*S* + 1 as a prescript, *J* as a subscript; "term" for <sup>2*S*+1</sup>*L* and "level" for <sup>2*S*+1</sup>*L*<sub>*J*</sub>
  (say once). **Typography trap:** the upright letter S (a term with *L* = 0) and the italic quantum number *S* (total spin)
  must never be confused; write "the <sup>1</sup>S term" and "spin *S* = 0" and check both in print and MathML. 17.3 uses the
  same upright letters for one electron.
- **Bold vectors** **L**, **S**, **J** for the vector model (16.2's **L**); the magnitude of **S** is (*S*(*S* + 1))<sup>1/2</sup>*ħ*.
- **Spin functions** *α*, *β* and the singlet and triplet combinations as 18.3 writes them.
- **The spin–orbit constant** as 17.3 writes it (proposed there as *ζ*, a wavenumber); for the interval rule you may write
  "the interval between levels *J* and *J* − 1 is proportional to *J*" in words and avoid the symbol.
- **Configurations and levels** as in the registry, typeset: "2p<sup>2</sup> <sup>3</sup>P<sub>0</sub>", "1s2s <sup>3</sup>S<sub>1</sub>", "6s6p
  <sup>3</sup>P<sub>1</sub>".
- **Spontaneous emission rates** A (the registry's Aki): write "the rate of spontaneous emission" in words and give ratios
  only; no symbol (*A* collides with the Helmholtz energy, the pre-exponential factor and absorbance; Part IV will introduce
  the Einstein coefficients).

**Collisions:**

- ***S*:** total spin here (Decision 9; the overlap integral *S* is 19.2's and entropy Part I's; never in this section). The
  term letter S is upright.
- ***L*:** total orbital angular momentum quantum number here (18.1 uses *L* for a box length; 16.x for an angular momentum
  magnitude: other sections). **L** bold is the vector.
- ***J*:** total angular momentum quantum number here (the rotational quantum number *J* is Part IV's; the flux *J* is
  12.1's).
- ***g*:** never (degeneracy is Part V's, the *g*-factor 17.3's and Part IV's): say "2*J* + 1 states" in words or as an
  expression.
- ***A*:** not used for emission rates (above).
- ***α*, *β*:** spin functions only (18.3's); the fine-structure constant does not appear.
- ***K*:** no exchange integral symbol (equilibrium constant in Part I): say "exchange" in words.
- **° only for standard states;** temperatures in K.

**Terms** (`\term` once each): Russell–Saunders coupling (or *LS* coupling, named once), total orbital angular momentum
quantum number, total spin quantum number, total angular momentum quantum number (or name *L*, *S*, *J* together in one
`\term` if that reads better), multiplicity, term and level (if you distinguish them), singlet and triplet (17.3 uses
"doublet" in plain words for the D lines; do not `\term` doublet), Hund's rules, interval rule (optional),
intercombination line, selection rule (17.3 terms it: cite instead), atomic emission spectrometry, atomic absorption
spectrometry. Do not `\term` term symbol (17.3), microstate (4.1), spin–orbit coupling (17.3), exchange (18.3).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 17 and 18 values are in the registry (merged 2026-11-14). Read **in full** `work/ch17/registry_values.md` (it
covers Chapters 17 and 18) and its numbers check `work/ch17/flags_registry.json` (complete: 0 errors, 3 should-fix, 9
suggestions; every finding concerns every section; read it again before you finalize any number, decide in your script how
to handle each finding that touches you, and say so in your note). **Yours:**

- **N6 (suggestion): conditions.** He I levels refer to helium-4, are bracketed (semi-empirical, from Drake's
  calculations) and carry uncertainties relative to the ionization limit; the Hg I levels were re-optimized by Kramida (2010)
  as well as compiled by Saloman (2006). Neither affects the digits you print; say nothing about sources in the text.
- **N4 (suggestion):** A values of hydrogen's shell rows are averages; the mercury A values (`resonance_lines_asd`) are per
  line and fine to use as a ratio.

Your keys:

- **Carbon:** `species.C.energy_levels_asd` (C I 2s<sup>2</sup>2p<sup>2</sup>: <sup>3</sup>P<sub>0</sub> 0, <sup>3</sup>P<sub>1</sub> 16.4167130, <sup>3</sup>P<sub>2</sub>
  43.4134567, <sup>1</sup>D<sub>2</sub> 10,192.657, <sup>1</sup>S<sub>0</sub> 21,648.030 cm⁻¹; limit). Registry check: <sup>3</sup>P lowest; <sup>1</sup>D at 1.2637 eV
  and <sup>1</sup>S at 2.6840 eV; <sup>3</sup>P<sub>0</sub> lowest (the shell less than half full); intervals <sup>3</sup>P<sub>2</sub> − <sup>3</sup>P<sub>1</sub> = 26.997
  and <sup>3</sup>P<sub>1</sub> − <sup>3</sup>P<sub>0</sub> = 16.417 cm⁻¹, ratio 1.64 against the interval rule's 2 (an approximate rule; hedged).
- **Ground levels of B–Ne for checking Hund's rules:** `atomic_data.ionization_energies_asd` stores the ground level of
  every element H–Kr (B <sup>2</sup>P<sub>1/2</sub>, C <sup>3</sup>P<sub>0</sub>, N <sup>4</sup>S<sub>3/2</sub>, O <sup>3</sup>P<sub>2</sub>, F <sup>2</sup>P<sub>3/2</sub>, Ne <sup>1</sup>S<sub>0</sub>; the
  registry prints them as "2P*<1/2>", "3P<2>": the asterisk marks odd parity, which you may ignore or explain in a clause).
  Oxygen's <sup>3</sup>P<sub>2</sub> shows the third rule reversed for a shell more than half full; no oxygen or nitrogen excited levels
  are stored (only the ground levels).
- **Helium:** `species.He.energy_levels_asd` (1s<sup>2</sup> <sup>1</sup>S<sub>0</sub>; 1s2s <sup>3</sup>S<sub>1</sub> 159,855.971776 and <sup>1</sup>S<sub>0</sub>
  166,277.437635 cm⁻¹; 1s2p <sup>3</sup>P<sub>2,1,0</sub> near 169,086.8 and <sup>1</sup>P<sub>1</sub> 171,134.894441 cm⁻¹; limit). Registry check:
  1s2s <sup>1</sup>S<sub>0</sub> − <sup>3</sup>S<sub>1</sub> = 6,421.47 cm⁻¹ (0.796 eV); 1s2p <sup>1</sup>P<sub>1</sub> − <sup>3</sup>P<sub>1</sub> = 2,048.05 cm⁻¹; the triplets
  lie lower in both. **Physics trap:** helium's 1s2p <sup>3</sup>P levels are inverted and nearly degenerate (*J* = 2 lowest,
  spread about 1 cm⁻¹, stored), so do not use them to illustrate the third rule or the interval rule; use carbon.
- **Mercury:** `species.Hg.energy_levels_asd` (6s<sup>2</sup> <sup>1</sup>S<sub>0</sub>; 6s6p <sup>3</sup>P<sub>0,1,2</sub>, with <sup>3</sup>P<sub>1</sub> 39,412.237 cm⁻¹;
  <sup>1</sup>P<sub>1</sub> 54,068.6829 cm⁻¹; limit) and `species.Hg.resonance_lines_asd` (184.9 nm, <sup>1</sup>P<sub>1</sub> → <sup>1</sup>S<sub>0</sub>, vacuum,
  rate 7.46 × 10<sup>8</sup> s⁻¹; 253.7 nm, <sup>3</sup>P<sub>1</sub> → <sup>1</sup>S<sub>0</sub>, the intercombination line, in air, rate 8.40 × 10<sup>6</sup>
  s⁻¹). Registry check: <sup>1</sup>P<sub>1</sub> − <sup>3</sup>P<sub>1</sub> = 14,656.45 cm⁻¹; <sup>3</sup>P<sub>2</sub> − <sup>3</sup>P<sub>0</sub> = 6,397.93 cm⁻¹ (against carbon's
  43.4 cm⁻¹: spin–orbit coupling grows with the nuclear charge, 17.3, and in mercury it is no longer small next to the
  singlet–triplet separation, so Russell–Saunders labels become approximate; hedged); the rate ratio 89; vacuum
  wavelengths 253.728 and 184.950 nm. Also `species.Hg.strong_lines_nist_handbook` (Chapter 13's key: the lamp lines of
  mercury in air, with the relative intensities printed by the NIST Handbook; 253.65 nm carries the highest printed
  intensity, 1000, shared with 435.83 nm): you may say that the intercombination line is among the strongest lines of a
  mercury lamp, citing nothing, if you read the entry and its conditions first.
- **Sodium for analysis:** `species.Na.d_lines_asd` and `species.Na.energy_levels_asd` (17.3's keys; the 3p levels for the
  photon energy of about 2.1 eV, recomputed); `constants.k_B`, `h`, `c`, `e` for the Boltzmann factor.
- **Magnetic comparison for the misconception:** `constants.mu_B`, `constants.epsilon_0`, `constants.c` (the magnetic
  constant *μ*<sub>0</sub> = 1/(*ε*<sub>0</sub>*c*<sup>2</sup>), computed; do not write the symbol *μ*<sub>0</sub> if you can say "the magnetic
  constant" in words, and if you write it, list it). Orchestrator check: the magnetic energy of two Bohr magnetons 100 pm
  apart, of order *μ*<sub>0</sub>*μ*<sub>B</sub><sup>2</sup>/(4π*r*<sup>3</sup>) ≈ 5 × 10<sup>−5</sup> eV (a stated distance, said to be chosen as a typical size), is
  more than 10<sup>4</sup> times smaller than carbon's <sup>1</sup>D − <sup>3</sup>P separation of 1.26 eV.

**Missing.** **No flame temperature** and no plasma temperature are stored: for the Boltzmann factor in the In practice box,
use a stated temperature said to be chosen as illustrative ("a flame at 2500 K, a chosen value") or add a sourced value
first. **No analytical method data** (detection limits, instrument designs, hollow-cathode lamps, the cold-vapor method for
mercury): the In practice box may describe the technique in general terms; any specific claim (for example that mercury in
water is measured at 253.7 nm by cold-vapor atomic absorption) needs a registry entry from a source you have read (a public
method document such as a US EPA method would do; record it with full source), otherwise describe it without naming a
method or a standard. No oxygen, nitrogen or other excited levels besides C, He, Hg and Na. No history entries (Russell,
Saunders, Hund are named only as the names of coupling schemes and rules; no dates, no biography). A value you need that is
not there is proposed in your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s184-…}` from `compute/ch18/ch18_04.py`.
Values other sections print (17.3's sodium splitting, 18.3's ionization energies) are recomputed from the registry in your
own script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **Counting microstates of a configuration**, at the Worked example: a p subshell has six spin–orbitals (three *m*<sub>*l*</sub>
   values times two *m*<sub>*s*</sub> values); a configuration p<sup>2</sup> fills two of them, and because electrons are
   indistinguishable (18.3, cite) only the choice of which two matters, not their order, so the count is the binomial
   coefficient of 4.1, 6!/(2!4!) = 15 (`eq-ch04-spo-binom`, cite; the same count as choosing which molecules sit on the left).
   Check: the terms found must hold 15 states in all, (2*S* + 1)(2*L* + 1) each. One to four sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text
(`spec/voice_textbook.md` §6.5). The addition of several angular momenta extends 17.3's Math note (cite, one sentence): for
two electrons *L* runs from *l*<sub>1</sub> + *l*<sub>2</sub> down to |*l*<sub>1</sub> − *l*<sub>2</sub>| and *S* is 1 or 0; then *J* from *L* + *S* down
to |*L* − *S*|. No new Math note for it.

## 7. References to imitate for form, not content

`book/src/ch04_01.tex` (counting microstates with a table of arrangements and the binomial coefficient; Table 4.1
`tab-ch04-spo-counts`), `book/src/ch11_01.tex` (the Boltzmann factor in its Math note), `book/src/ch05_04.tex` and
`book/src/ch00_01.tex` (In practice boxes with a number attached), their practice and solution files, and
`book/compute/ch04/ch04_01.py` (compute script). The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds
wrong), not from Chapters 1–12. Do not borrow the voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch18_04.tex` | replace the placeholder; starts `\section{Labeling atomic states: term symbols and Hund's rules}\label{sec-ch18-terms}` (numbers as 18.4) |
| `SB/src/ch18_04_practice.tex` | `\practicegroup{sec-ch18-terms}`, then `\practiceitem{prc-ch18-ter-…}{…}` and `\challengeitem{chl-ch18-ter-…}{…}` |
| `SB/src/ch18_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch18/ch18_04.py` | every number; writes `SB/compute/out/ch18_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch18_04_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch18/18-04/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P18.n and C18.n); the record of the macros,
file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is authoritative). In your prose call
them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `ter-`: `eq-ch18-ter-…`, `fig-ch18-ter-…`, `tab-ch18-ter-…`, `ex-ch18-ter-…`,
`der-ch18-ter-…`, `prc-ch18-ter-…`, `chl-ch18-ter-…`. `\val` keys start with `s184-`. Cross-reference a Practice item or
Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch18.tex`, the placeholders of
other sections, the opener, Chapters 0–17, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`), the build scripts or `src/short_refs.tex`; if you need a new command, ask in your note.
The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`, no code listings.
Name in your note where an interactive would go (a candidate: a microstate table builder in which the student places two
electrons in the six p spin–orbitals and watches the *M*<sub>*L*</sub>, *M*<sub>*S*</sub> table fill and split into terms; static
equivalent: the Worked example's table).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. The short book builds in
under a minute (print) and about two minutes (HTML). Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s184/html/index.html` in the browser pane (your own tab, `tabs_create`, and pass its tabId
to every call; other agents use the pane at the same time), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch18\.S4|Ch18|Ch18\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary and practice pages,
the solutions and the index); read `window.__axeResult` when it is done, and remove `axe.min.js` afterward
(`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing
answers, start it, and never stop a server you did not start. Two front-matter pages (index.html, Chx1.html) are known to be
wider than 320 px; that is not yours. Run `python -I tools/column_gaps.py sandboxes/s184/book_print.pdf --pages a-b` from
ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text height short because of
your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s184/src/ch18_04.tex` and meet `spec/voice_textbook.md` §6
(at most one short paragraph opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with
the Write and Edit tools. **The microstate table** (rows *M*<sub>*L*</sub> = 2 … −2, columns *M*<sub>*S*</sub> = 1, 0, −1, cells the number of
microstates) is the section's widest object: a table with a marked header row, at most four columns, quantity headings
(*M*<sub>*L*</sub>, *M*<sub>*S*</sub>), right-aligned numeric cells in HTML, and no merged cells; listing the 15 microstates one by one
belongs in the solution of a Practice item or a long description, not in the text. Term symbols in tables must read
sensibly in MathML; check prescript superscripts. Any other table (for example carbon's levels: term, *J*, level/cm⁻¹,
level/eV) has the same requirements. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this order:

- **Adding the electrons' angular momenta: *L*, *S* and *J*, as text.** After the entry: in a light atom the electrons'
  orbital angular momenta add to a total **L**, their spins to **S**, because the repulsion between electrons depends on how
  their orbits and spins are arranged and is much larger than spin–orbit coupling (carbon's numbers: thousands of cm⁻¹
  against tens, registry); only then do **L** and **S** couple to **J** (Russell–Saunders coupling, term). The allowed
  values (`eq-ch18-ter-ls`, `eq-ch18-ter-j`), extended from 17.3's addition (cite). Closed shells and subshells have *L* = *S*
  = 0 and contribute nothing (one sentence with a reason: their *M*<sub>*L*</sub> and *M*<sub>*S*</sub> add to zero), so carbon's term
  symbols come from its two 2p electrons alone. The term symbol (`eq-ch18-ter-symbol`): multiplicity, letter, *J*, the
  extension of 17.3's one-electron symbol (cite).
- a **Worked example** (`ex-ch18-ter-carbon`): "Which terms arise from carbon's 2p<sup>2</sup> configuration?" Method: count the
  microstates (Math note: 15); tabulate them by *M*<sub>*L*</sub> and *M*<sub>*S*</sub> (the table, with the Pauli principle removing the
  arrangements with both electrons in the same spin–orbital, 18.3, cite); peel off the largest *M*<sub>*L*</sub> (2, with *M*<sub>*S*</sub> = 0
  only): a <sup>1</sup>D term, 5 states; then the largest remaining (*M*<sub>*L*</sub> = 1, *M*<sub>*S*</sub> = 1): a <sup>3</sup>P term, 9 states;
  the one left: <sup>1</sup>S. Check 5 + 9 + 1 = 15. The levels: <sup>3</sup>P<sub>0,1,2</sub>, <sup>1</sup>D<sub>2</sub>, <sup>1</sup>S<sub>0</sub>, five in all, the five
  levels of the entry. What the student would ask: why no <sup>3</sup>D or <sup>1</sup>P, which the vector model alone would allow for
  two p electrons? (Those would need two electrons with the same *m*<sub>*l*</sub> and the same *m*<sub>*s*</sub>, or a symmetry the
  antisymmetric wavefunction forbids; the table shows it directly.) Your turn: the terms of 2p<sup>4</sup> (oxygen), by noting
  that four electrons in six spin–orbitals leave two holes, which count like two electrons (answer in brackets: the same
  <sup>3</sup>P, <sup>1</sup>D, <sup>1</sup>S; the stored ground level of oxygen is <sup>3</sup>P<sub>2</sub>).
- **Which term lies lowest: Hund's rules, as text with Figure 1.** The three rules, stated as rules for the ground term of a
  configuration (term Hund's rules; deliver 18.3's pointer): (1) the largest *S* lies lowest; (2) for equal *S*, the largest
  *L*; (3) for a subshell less than half full the smallest *J*, for one more than half full the largest. Checked against carbon's
  measured levels: <sup>3</sup>P lowest, <sup>1</sup>D at 1.26 eV, <sup>1</sup>S at 2.68 eV (script); <sup>3</sup>P<sub>0</sub> lowest, then <sup>3</sup>P<sub>1</sub> and
  <sup>3</sup>P<sub>2</sub> (16.4 and 43.4 cm⁻¹); and against the stored ground levels of B–Ne (one sentence or a Practice item: all six
  agree). The reason for rule 1 in one sentence: exchange (18.3, cite; same hedged wording, "parallel spins keep apart, and
  the energy is lower"). The interval rule (optional, hedged as approximate): the gaps scale as *J*, 2:1 expected, 1.64
  measured. Limiting case: in mercury the <sup>3</sup>P levels spread over 6,398 cm⁻¹, almost half the gap to <sup>1</sup>P<sub>1</sub>, so the
  scheme that keeps **L** and **S** separate starts to fail in heavy atoms (hedged; 17.3's growth of spin–orbit coupling with
  nuclear charge, cite).
- a **Common misconception** worded as the wrong idea, with a fourth opener (18.1 uses "It is tempting to think that …",
  18.2 "Some students …", 18.3 "A common reading of … is …"; here, for example, "A natural guess is that …" or "One might
  expect …"): "A natural guess is that parallel spins lie lowest because the electrons' magnetic moments attract each other
  when they point the same way." Reply with the number: the magnetic energy of two Bohr magnetons at a typical atomic
  separation is of order 10<sup>−5</sup> eV (script, with the distance stated and the estimate hedged), more than ten thousand
  times smaller than carbon's 1.26 eV between <sup>1</sup>D and <sup>3</sup>P; the ordering comes from the electrostatic energy of the
  electrons, sorted by the antisymmetry of the wavefunction (18.3's exchange), not from magnetism. "Not X but rather Y" if
  it reads naturally.
- **Lines allowed and lines forbidden: selection rules, singlet and triplet helium, and mercury, as text with Figure 2.**
  The rules for Russell–Saunders levels: Δ*S* = 0; Δ*L* = 0, ±1 and Δ*J* = 0, ±1, with 0 ↮ 0 for both; and the electron that
  jumps changes *l* by ±1 (17.3, cite). Δ*S* = 0 in words: light interacts with the electrons' charge, not their spin, so a
  transition does not change the total spin (hedged as the reason "in a light atom"). Helium: its excited states fall into a
  singlet family and a triplet family (the spin parts of 18.3: one antisymmetric combination for *S* = 0, three symmetric ones
  for *S* = 1, cite `eq-ch18-pau-anti` by section); the triplet lies lower in both 1s2s (by 0.796 eV) and 1s2p (by 2,048 cm⁻¹)
  (script), and lines join levels within one family only, so the two families give two separate spectra (hedged; no history
  of "ortho" and "para" helium). The triplet 1s2s level cannot reach the singlet ground state by any allowed line (one
  clause, no lifetime). Mercury: the line 6s6p <sup>3</sup>P<sub>1</sub> → 6s<sup>2</sup> <sup>1</sup>S<sub>0</sub> at 253.7 nm (in air) breaks Δ*S* = 0, because
  in a heavy atom spin–orbit coupling mixes singlet and triplet character (hedged); its rate is 89 times smaller than that of
  the allowed <sup>1</sup>P<sub>1</sub> line at 184.9 nm (vacuum), "forbidden" in name and weak per atom, yet among the strongest lines
  of a mercury lamp (only if you read Chapter 13's entry; §5).
- an **In practice** box (`\begin{practice}{…}`, for example "Counting atoms by their lines"): atomic emission and
  absorption spectrometry. An element is identified by the wavelengths of its lines, which no other element shares, and its
  amount by how strongly it emits or absorbs at one of them; sodium's D lines (17.3, cite; about 589 nm) and mercury's
  253.7 nm line as the examples. The number that shapes the methods: in a hot source at a chosen 2500 K (said to be chosen as
  illustrative; §5) the fraction of sodium atoms in the 3p levels is about 2 × 10<sup>−4</sup> (script: three times as many 3p
  states as 3s states, times the Boltzmann factor for 2.1 eV, cite 11.1's Math note), so almost all atoms stay in the ground
  state: absorption by ground-state atoms depends little on the temperature, while emission from the few excited atoms
  depends on it steeply (a second temperature, also chosen, shows how steeply: script ratio). Any named method or standard
  needs a registry source (§5).

Box count: Worked example, Common misconception, In practice, plus one Math note; no two of a type adjacent.

**History.** None needed, and no historical image. Russell, Saunders and Hund only as the names of the coupling scheme and
the rules; no dates or biography without a `history` entry.

Figures (two):

1. **One configuration, three terms, five levels** (`fig-ch18-ter-carbon`): carbon's measured levels in three columns,
   configuration 2s<sup>2</sup>2p<sup>2</sup> (one line), the terms <sup>3</sup>P, <sup>1</sup>D, <sup>1</sup>S (at their measured energies in eV), and the
   <sup>3</sup>P term split into <sup>3</sup>P<sub>0</sub>, <sup>3</sup>P<sub>1</sub>, <sup>3</sup>P<sub>2</sub> on a magnified scale (state the magnification in the caption),
   with thin connecting lines and labels on the levels. Message: repulsion splits the configuration into terms by electron-volts,
   spin–orbit coupling splits a term into levels by tens of cm⁻¹, and Hund's rules pick the lowest. TikZ or matplotlib from
   the stored levels (the script writes the positions); "measured levels" in the caption.
2. **Two families of levels in helium** (`fig-ch18-ter-helium`): the singlet ladder (1s<sup>2</sup> <sup>1</sup>S<sub>0</sub>, 1s2s <sup>1</sup>S<sub>0</sub>,
   1s2p <sup>1</sup>P<sub>1</sub>) beside the triplet ladder (1s2s <sup>3</sup>S<sub>1</sub>, 1s2p <sup>3</sup>P, drawn as one level with a note that its three
   *J* levels lie within about 1 cm⁻¹), with the allowed lines drawn within each ladder and none between them, energies in eV
   from the stored levels, and the energy axis broken between the ground state and the excited states (state the break).
   Message: each triplet lies below its singlet, and lines stay within one family. A mercury panel is optional; prefer the
   text.

Each figure with caption (finding first; "measured levels"), alt text and long description through `\val`, and CSV of the
plotted data (the level energies).

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it really
helps), for example: the number of microstates of p<sup>3</sup> (nitrogen), d<sup>2</sup> and d<sup>5</sup> (Math skill: the binomial coefficient of
4.1); the ground terms of B, N, O and F from Hund's rules, checked against the stored ground levels; the possible *J* values and
the number of states of a <sup>4</sup>S and a <sup>3</sup>D term; which of a list of helium and carbon transitions are allowed by the
selection rules (from the stored levels); the wavelength in vacuum of the line carbon would emit from <sup>1</sup>D<sub>2</sub> to
<sup>3</sup>P<sub>2</sub> (computed from the stored levels, about 985 nm; a forbidden line, which is why it is weak: Δ*S* ≠ 0) and its region
of the spectrum; the singlet–triplet separations of helium's 1s2s and 1s2p in eV, and the observation that the 2s pair is split
more (a hedged sentence on why: the 2s electron penetrates and overlaps the 1s more, 18.2, cite). Challenges 1–3, for example:
build the full *M*<sub>*L*</sub>–*M*<sub>*S*</sub> table for the excited configuration 2p3p (two inequivalent p electrons), which has no Pauli
restriction, and show that it gives all six terms <sup>1,3</sup>S, <sup>1,3</sup>P, <sup>1,3</sup>D (36 microstates); the interval rule for carbon's
<sup>3</sup>P term against the measured levels, and the spin–orbit constant it implies in 17.3's form (cite); the Boltzmann fraction of
mercury atoms in 6s6p <sup>3</sup>P<sub>1</sub> at two chosen temperatures and what it means for mercury's emission against its absorption
(three states, the stored level energy). Each with a full worked solution whose numbers come from the compute script. Vary
contexts (analytical chemistry, lamps, astronomy in words only, the laboratory). Avoid line intensities beyond rate ratios,
absorbance and Beer–Lambert (Part IV), molecular term symbols (Chapter 19 and Part IV), and EPR (Chapter 24).

**Orchestrator notes (2026-11-14).** Common misconception boxes open with "Some students …", never "Many students …", or
another opener ("It is tempting to think that …", "A common reading of … is …"), varied within the chapter
(`spec/style_guide.md` §9); the four Chapter 18 boxes are assigned different openers, and yours is the fourth form. Keep the main
clause of a sentence together: long insertions between subject and verb or verb and object go after the main clause
(`spec/style_guide.md` §3, 2026-11-14), without overcorrecting into monotonous short sentences. Forward pointers: at most one per
section, delivered by its target.

## 11. Storyline (proposal; the writer may improve it)

- **Question:** One configuration of carbon gives five levels; how do we label them, and which lies lowest?
- **Answer:** In a light atom the electrons' orbital angular momenta add to *L* and their spins to *S*, which then couple to
  *J*; counting the microstates the Pauli principle allows gives the terms of a configuration (carbon 2p<sup>2</sup>: <sup>3</sup>P, <sup>1</sup>D,
  <sup>1</sup>S, five levels), Hund's rules pick the lowest (<sup>3</sup>P<sub>0</sub>), and selection rules decide which levels a line can join,
  which explains helium's two families and makes each element's lines a fingerprint for analysis.
- **Steps** (one per subsection):
  1. Adding the electrons' angular momenta: *L*, *S*, *J* and the term symbol.
  2. One configuration, several terms: counting microstates and the carbon Worked example (the main result; the entry
     resolved).
  3. Which term lies lowest: Hund's rules against carbon's measured levels, with the misconception and the limit of the scheme
     in mercury.
  4. Lines allowed and lines forbidden: selection rules, singlet and triplet helium, mercury's intercombination line.
  5. Atoms as analytical probes: the In practice box.
- **Entry (a laboratory observation):** carbon atoms in their lowest configuration, 2s<sup>2</sup>2p<sup>2</sup>, do not have one energy but
  five, spread over 2.68 eV (script, from the stored levels), three of them within 43 cm⁻¹ of each other and two far above;
  general chemistry's arrows in boxes cannot tell them apart. The first page should say that the section labels these levels and
  finds which is lowest. The other Chapter 18 entries are the result itself (18.1), a striking number (18.2) and a puzzle (18.3);
  do not open with any of them.

## 12. What the book already has (from `work/book_map.md`, Chapters 0–12)

Cite; do not re-teach; do not reuse an example.

- **Counting microstates** (`sec-ch04-spontaneous`, "Counting microstates" subsection; `eq-ch04-spo-binom`; Figure 4.1
  `fig-ch04-spo-four` "The even split of four molecules between two halves can be realized in the most ways"; Table 4.1
  `tab-ch04-spo-counts`; terms microstate and macrostate): the binomial coefficient and the word microstate come from here.
  Do not reuse its molecules-in-halves example; use it only as the citation for the count.
- **The Boltzmann factor** (`sec-ch11-collisions`, its Math note, and Example 11.1 `ex-ch11-cls-fch4` on fluorine and methane
  encounters, taken): cite the Math note for the excited fraction in a hot source.
- **Energies against thermal energy** (`sec-ch00-units`, Figure 0.1 `fig-ch00-uni-energies`).
- **Molecules and data sets already used:** mercury as a liquid (Chapters 1 and 6), not as an emitter; Chapter 13 (parallel)
  uses the NIST Handbook's mercury lamp lines (Millikan's photoelectric data, 13.2) and the sodium D lines (13.1, 13.3); 17.3
  (parallel) uses the sodium 3p levels and D lines for spin–orbit coupling: you use the D lines only as an analytical line.
  Carbon appears in Part I as graphite and diamond (Chapters 3–6), never as an atom with levels; helium as a gas.
- Nothing in Chapters 0–12 teaches quantum ideas beyond the plain words of `spec/style_guide.md` §1.
