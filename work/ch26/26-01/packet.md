# Section packet: 26.1 The canonical ensemble

Part V wave (Chapters 26–27), built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–24 are
merged and edited (Parts I–IV are complete in draft). Part V (Chapters 25–27) is being packeted and
written in parallel, so no Part V section exists in `book/` yet. You work only in your sandbox
`sandboxes/s261/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part V only, and its references into Chapters 0–24 print the right numbers as
plain text, without links. Read Chapters 0–24 in `ROOT/book/src`. Every other Part V section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Values of earlier
chapters do not load in a short book: a value an earlier chapter printed and you print again is
computed in your own script from the registry with the same keys and rounding, and the script asserts
that it matches what that chapter printed (read the chapter's script in `book/compute/`). Your prompt
carries the common block `work/prompts/writer_common_v4.md` (and any Part V addendum the orchestrator
names); where this packet and the rule files differ, the rule files win. Part V belongs to semester 2
and closes the book.

## 1. Assignment

- **Section:** 26.1 *The canonical ensemble*, Chapter 26 *Thermodynamics from molecular properties*,
  the first of three sections. It lays the floor for the chapter's "Why it matters" (entropies and
  equilibrium constants computed from molecular properties): the partition function of a whole sample,
  from which 26.2 takes the entropy and 26.3 the Helmholtz energy.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 words on the lead and the entry; 400 on copies of a sample; 550 on the
  partition function of the sample with its Math note; 500 on why the energy is sharp with Figure 1;
  350 on the Worked example; 600 on independent molecules with the Derivation and the Math notes; 200 on
  the misconception; 300 on molecules that interact with Figure 2.
- **Outline row, verbatim** (`outline/part5_statmech.md`, draft 0.2, approved by the editor-in-chief on
  2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 26.1 | The canonical ensemble | 4 | Ensembles in words; the canonical ensemble and its partition function *Q*; *U* = −∂ln *Q*/∂*β*; why the energy of a macroscopic sample is sharp (relative fluctuations falling as *N*<sup>−1/2</sup>); *Q* = *q*<sup>*N*</sup> for distinguishable and *q*<sup>*N*</sup>/*N*! for indistinguishable independent molecules (indistinguishability from Section 18.3); interacting molecules in principle: the second virial coefficient from the intermolecular potential (Section 1.3), one paragraph and a challenge | Stirling's approximation (again, briefly); the logarithm of a power; a partial derivative with the volume held fixed |

- **Section structure** (`outline/part5_sections.md`, approved): Key idea "A sample at fixed temperature
  has a canonical partition function *Q*, from which its energy follows as from *q*; for independent
  identical molecules *Q* = *q*<sup>*N*</sup>/*N*!, because swapping two molecules does not make a new
  state." Entry (puzzle): Chapter 25 treated one molecule at a time; how does the counting extend to a
  whole sample, and why does a macroscopic sample at fixed temperature have one definite energy when its
  molecules do not? Five subsections, kept in this order (§10). The Key idea may be reworded (at most
  about 30 words), not changed in substance.
- **What this packet changes in the section structure, and why.** (1) The entry's puzzle said "a
  liquid's molecules interact"; the section treats interactions only through the second virial
  coefficient of a gas, so the entry speaks of a gas sample whose molecules collide and share energy,
  not of liquids, and promises nothing about liquids. (2) The outline lists the Lennard-Jones potential
  as taught in Section 1.3. It is not: Section 1.3 draws the pair potential only as a schematic
  (Figure 1.6) and never names the Lennard-Jones form, which appears only in \ref{chl-ch00-clc-lj} and
  \ref{prc-ch15-osc-argon}. So the text writes the pair potential as *E*<sub>p</sub>(*r*), the
  symbol of `chl-ch00-clc-lj`, describes its shape by Figure 1.6, and names the Lennard-Jones form in
  one sentence; its formula with *ε* and *σ* appears only inside the Challenge (§4). (3) Challenge C2
  is recast in ln *Q* (the entropy from *Q* is Section 26.2's), with the section's one forward pointer
  to 26.2. (4) Figure 2 stays in the text next to the paragraph on interactions, not "with the
  challenge" (figures belong to the text); cut it only if the section runs over the upper edge.
- **Titles.** Under the revised rule 4 (2026-11-15) standard names stay ("canonical ensemble",
  "canonical partition function", "second virial coefficient"). The outline's title check records the
  section title as word for word Atkins 13D, Engel & Reid 14.1 and Levine 22.2 and approved as a standard
  name. From memory (the style checker checks), Atkins 13D has subsections "The canonical
  distribution" and "Fluctuations from the most probable distribution", and Engel & Reid 14 "Energy and
  the Canonical Partition Function"; do not use those as headings. The working titles below are better.
- **Chapter idea.** The opener stub is the orchestrator's and the chapter editor writes both fields; do
  not edit `SB/src/ch26_opener.tex`. The outline's idea: "the entropy of a gas and the equilibrium
  constant of a reaction, measured in Part I by calorimetry, can be computed from a molecule's mass, bond
  length and vibrational frequency; for simple gases the two routes agree within the experimental error,
  and where they disagree, as for CO, the difference is the residual entropy of Section 4.4." You
  deliver none of its numbers; your section makes them possible. Do not restate it.

## 2. Neighbors

**After this section (Chapter 26):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 26.2 | Statistical entropy | 4 | Entropy from *Q*; the Sackur–Tetrode equation and the standard molar entropies of the noble gases; rotational and vibrational contributions and the entropy of N<sub>2</sub> against tabulated values; statistical and calorimetric entropies compared, and the residual entropies of CO and ice (Section 4.4) as their difference; the entropy of mixing (Section 7.2) seen as a count; the Trouton exceptions of Section 4.2 in numbers. *U* and *C*<sub>*V*</sub> are cited from Section 25.4, not derived again | Logarithms of products and powers; derivatives of ln *T*<sup>*n*</sup> with respect to temperature |
| 26.3 | Equilibrium constants from partition functions | 5 | *A* = −*k*<sub>B</sub>*T* ln *Q*; pressure, enthalpy and Gibbs energy from *Q*; the standard molar Gibbs energy from *q* (Section 5.3's *G*<sub>m</sub>° now computed) checked against tables; *K* from standard molar partition functions and the difference in ground-state energies, Δ*E*<sub>0</sub> from *D*<sub>0</sub> (Section 19.1); worked cases: the dissociation of I<sub>2</sub> and the isotope exchange H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD (symmetry numbers and zero-point energies); why *K* changes with *T* as the van 't Hoff equation (Section 8.2) says | Exponentials of energy differences; ratios of partition functions |

Their planned Key ideas (not final): 26.2, the entropy of an ideal gas follows from its partition
function alone, and for most gases it agrees with the calorimetric entropy of Chapter 4, while where it
is larger, as for CO and ice, the difference is the residual entropy the crystal kept; 26.3, the
equilibrium constant of a gas reaction is a ratio of standard molar partition functions times the
Boltzmann factor of the difference in ground-state energies. **Both build on your *Q* and your
*Q* = *q*<sup>*N*</sup>/*N*!**: 26.2 writes *S* = *U*/*T* + *k*<sub>B</sub> ln *Q*, 26.3 writes
*A* = −*k*<sub>B</sub>*T* ln *Q*. Neither can cite your equations (parallel writing); they restate *Q* in
a clause and cite this section.

**Before this section (Chapter 25, written at the same time; placeholders in SB).** Planned Key ideas:
25.1, of all the ways many molecules can share a fixed energy, the configuration with populations falling
exponentially with energy has by far the most microstates, and the ratio of two populations is
exp(−Δ*ε*/*k*<sub>B</sub>*T*), derived from the surroundings' count of microstates (no Lagrange
multipliers); 25.2, *q* is the number of states a molecule can effectively reach; 25.3, translational and
rotational sums become integrals, *q*<sub>T</sub> = *V*/*Λ*<sup>3</sup>, and *q*<sub>T</sub>/*N* is
enormous for an ordinary gas; 25.4, ⟨*ε*⟩ = −d ln *q*/d*β* and the heat capacities that follow. You
cite them by label only and restate in a clause what you use: the ratio argument (25.1), *q* as a sum over
states (25.2), *q*<sub>T</sub> = *V*/*Λ*<sup>3</sup> and *q*<sub>T</sub>/*N* ≫ 1 (25.3), ⟨*ε*⟩ and
*C*<sub>*V*,m</sub> of a monatomic gas (25.4).

**Who owns what in Part V.** All nine sections are written in parallel, each in its own sandbox. Cite
the others only by section label, never their equations, figures, tables, boxes or `\val` keys. The
owners in this table are the same in all five Chapter 26–27 packets.

| Topic | Owner |
| --- | --- |
| Configurations and weights over energy levels; the ratio argument for the Boltzmann distribution; *β* as the name of 1/*k*<sub>B</sub>*T*; terms Boltzmann distribution, configuration, weight, most probable configuration | 25.1 (`sec-ch25-boltzmann`) |
| Definition of *q*, its reading as the effective number of states, its limits; the zero of energy; electronic and vibrational partition functions; *Θ*<sub>V</sub>; the two-level system (a halogen atom's fine-structure doublet) | 25.2 (`sec-ch25-partition`) |
| Factorization of *q*; *q*<sub>T</sub> and the thermal wavelength *Λ*; *q*<sub>T</sub>/*N*; *q*<sub>R</sub>, *Θ*<sub>R</sub>, the symmetry number *σ*; ortho- and para-hydrogen; the Maxwell–Boltzmann distribution derived (a Challenge) | 25.3 (`sec-ch25-transrot`) |
| ⟨*ε*⟩ = −d ln *q*/d*β*; equipartition as a limit (term *equipartition theorem*); molecular heat capacities of gases, hydrogen's anomaly, the Schottky peak | 25.4 (`sec-ch25-energy`) |
| **Ensembles, *Q*, *U* = −∂ln *Q*/∂*β*, energy fluctuations, *Q* = *q*<sup>*N*</sup> and *q*<sup>*N*</sup>/*N*!, the statistical route to *B*(*T*); terms ensemble, canonical ensemble, canonical partition function** | **26.1** (`sec-ch26-canonical`) |
| *S* from *Q*; the Sackur–Tetrode equation; rotational and vibrational entropies; statistical against calorimetric entropy; terms statistical entropy, Sackur–Tetrode equation | 26.2 (`sec-ch26-entropy`) |
| *A*, *p*, *H* and *G* from *Q*; *G*<sub>m</sub>° from *q*; *K* from partition functions; Δ*E*<sub>0</sub>; the iodine and isotope-exchange cases; term standard molar partition function | 26.3 (`sec-ch26-equilibrium`) |
| Derivation of the Eyring equation; *K*<sup>‡</sup>; the transmission coefficient *κ*; the steric factor as a ratio of partition functions; terms transition-state theory, transmission coefficient | 27.1 (`sec-ch27-rates`) |
| Δ<sup>‡</sup>*S* as a count; the standard concentration in transition-state theory; *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*; primary and secondary isotope effects; the limits of transition-state theory; terms primary isotope effect, secondary isotope effect | 27.2 (`sec-ch27-activation`) |

So in this section: *Q* and what follows from it by one derivative, *U* and the spread of *E*. No
entropy from *Q* (26.2; at most one clause that 26.2 builds it from ln *Q*), no Helmholtz energy, no
pressure from *Q* (26.3), no heat capacity derived from *q* (25.4: cite *C*<sub>*V*,m</sub> = 3/2 *R* of
a monatomic gas from 25.4 and Section 2.3). The sample's Boltzmann distribution is 25.1's ratio argument
applied to a whole sample in a bath; you do not derive the Boltzmann distribution again.

**Part V's shared examples, so that no calculation is done twice.** 25.1: a few molecules sharing a few
quanta. 25.2: a halogen atom's electronic partition function, *q*<sub>V</sub> of N<sub>2</sub> and
I<sub>2</sub>. 25.3: *q*<sub>T</sub> and *q*<sub>R</sub> of N<sub>2</sub> in room air, *q*<sub>T</sub>/*N*
of helium at its boiling point, para-hydrogen. 25.4: *C*<sub>*V*,m</sub> of N<sub>2</sub>, CO<sub>2</sub>'s
bend, hydrogen's heat capacity. **26.1: the energy spread of a mole of argon (Worked example) and of a
nanoparticle (Your turn); the probability distribution of the energy for growing *N* (Figure 1); *B*(*T*)
of argon from its pair potential (Figure 2, C1).** 26.2: argon (Sackur–Tetrode), neon, N<sub>2</sub> by
motion, CO and ice. 26.3: CO's Gibbs-energy function, I<sub>2</sub> ⇌ 2I, H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD.
27.1: the reactions of Table 11.1 counted. 27.2: OH + CH<sub>4</sub>, a C–H/C–D isotope effect. Argon
appears in 26.1 and 26.2 for different quantities; do not compute its entropy here.

**Chapter-wide rules for Chapters 26 and 27** (all five packets carry them):

- **Units.** Energies per molecule in J (or in units of *k*<sub>B</sub>*T*), molar energies in
  kJ mol⁻¹; entropies and heat capacities in J K⁻¹ mol⁻¹; wavenumbers in cm⁻¹; temperatures in K;
  pressures in bar, with *p*° = 1 bar; equilibrium constants dimensionless; rate constants of
  bimolecular gas reactions in cm³ molecule⁻¹ s⁻¹ (as Section 11.1) with L mol⁻¹ s⁻¹ beside them where a
  standard concentration enters (27.2), first-order rate constants in s⁻¹.
- **Characteristic temperatures, one convention for Part V** (the Chapter 25 packets'): *Θ*<sub>V</sub> = *hcν̃*<sub>e</sub>/*k*<sub>B</sub>
  from the harmonic wavenumber and *Θ*<sub>R</sub> = *hcB̃*<sub>e</sub>/*k*<sub>B</sub> from the equilibrium rotational constant, both from
  `diatomic_constants_X_huber_herzberg` (harmonic oscillator and rigid rotor as models), said once; the anharmonic and
  distortion corrections are named in a clause where a comparison with tabulated data needs them. `\Theta_\mathrm{V}`, as 13.3 writes *Θ*<sub>E</sub>.
  The populations equation of Section 22.1 is Eq. 22.3 (`eq-ch22-lig-pop`); Eq. 22.1 is the Beer–Lambert law.
- **Part III–IV conventions.** Vectors with `\vect{}` (if any). Constants in the text at four figures;
  more digits only inside a chain that needs them, said where it happens. Four-digit numbers ungrouped
  (2500, not 2,500; thousands commas in prose from 10,000 up). Never a `\val` key whose value has a
  thousands comma inside `\SI` or `\num`: write `\val{key}~\si{unit}`, and run
  `python -I tools/si_comma_check.py SB` before your final builds.
- **Heat is written in words** wherever *q* means a partition function ("the energy transferred as
  heat"; `spec/notation.md` §8). The reaction quotient, if it appears, is *Q*<sub>r</sub>.
- **Measured, computed by our script, or computed elsewhere:** text and captions say which. Tabulated
  gas-phase entropies and Gibbs-energy functions (CODATA, JANAF, NIST) are themselves computed from
  spectroscopic constants; say "tabulated", never "measured", for them.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9.
- **History** (names, dates, "first") only with a checked source in the registry's `history` section.
- **Proportion.** The editor-in-chief removed an overgrown In practice box and a figure from Part III:
  keep boxes short, and let every figure do one job.

## 3. Prerequisites the reader brings

Part I: *S* = *k*<sub>B</sub> ln *W*, microstates and the count *W* = *N*!/(*N*<sub>L</sub>!(*N* − *N*<sub>L</sub>)!)
(4.1); d*S* = (heat)/*T* (4.2, Eq. 4.8); the internal energy and *C*<sub>*V*</sub> = (∂*U*/∂*T*)<sub>*V*</sub>
(2.3, Eq. 2.7); the partial derivative with other variables held fixed (2.5's Math notes); the entropy
of mixing (7.2, Eq. 7.9) and Stirling's approximation, a Math note in 7.2; the compression factor, the
virial expansion and the second virial coefficient *B*, Table 1.3, Figure 1.7 with *B*(*T*) of argon
and nitrogen, the Boyle temperature, the pair potential of Figure 1.6 (1.3); ⟨½*mv*²⟩ = 3/2 *k*<sub>B</sub>*T*
(1.2, Eq. 1.11). Chapter 0: the chain rule (0.2, Eq. 0.4); the linear approximation (0.3); the
Lennard-Jones potential as a Challenge (`chl-ch00-clc-lj`). Part III: indistinguishable particles (18.3);
the Einstein solid, 3*N* oscillators on fixed sites (13.3). Part V (parallel): the ratio argument and
*β* (25.1), *q* (25.2), *q*<sub>T</sub> = *V*/*Λ*<sup>3</sup> and *q*<sub>T</sub>/*N* (25.3), ⟨*ε*⟩ (25.4).

## 4. Notation (`spec/notation.md`)

**Listed:** *Q* canonical partition function and *q* molecular partition function (§7; heat in words,
§8); *β* = 1/*k*<sub>B</sub>*T* (§7); *W* microstates (§7); *g*<sub>*i*</sub> degeneracy (§7); *U*, *C*<sub>*V*</sub>,
*C*<sub>*V*,m</sub> (§3); *k*<sub>B</sub>, *N*<sub>A</sub>, *R*, *h* (§2); *B* second virial coefficient,
*T*<sub>B</sub> Boyle temperature, *Z* compression factor (§3); *V*<sub>m</sub>; *p*, *V*, *T*, *n*.

**Decision 8 of the outline (approved 2026-11-15), as used here:**

- ***E*<sub>*i*</sub>** for the energy of state *i* of the **whole sample** (the system), and
  ***ε*<sub>*i*</sub>** for a **molecular** level, as in Chapter 25; ⟨*E*⟩ = *U* for the ensemble average.
  Say in one sentence which is which, where *Q* is first written. Do not write *E*<sub>0</sub> for the
  lowest state of the sample: *E*<sub>0</sub> is the zero-point energy in Sections 15.3 and 19.1
  (Eq. 19.3), and 26.3 uses Δ*E*<sub>0</sub> for a difference of ground-state energies.
- ***N*** for the number of molecules in the sample, ***N*<sub>*i*</sub>** for populations if you need
  them (no *p*<sub>*i*</sub>, which reads as a pressure). For the probability that the sample is in state
  *i*, write the fraction in words or as *N*<sub>*i*</sub>/𝒩 over the 𝒩 copies of the ensemble; *propose*
  a script letter for the number of copies in your note (for example 𝒩, `\mathcal{N}`) if you use one, and
  keep it to the subsection on copies.
- ***β*** = 1/*k*<sub>B</sub>*T*, a name only (25.1).
- ***Λ*** (thermal wavelength) only as 25.3's *q*<sub>T</sub> = *V*/*Λ*<sup>3</sup>, cited.

**Not in notation.md; use these forms and list them in your note:**

- The **spread of the energy**: the variance ⟨*E*<sup>2</sup>⟩ − ⟨*E*⟩<sup>2</sup> and its square root, written
  as Δ*E*<sub>rms</sub> or in words ("the root-mean-square spread"); propose the form you use. Do not use
  *σ*<sub>*E*</sub>: *σ* is the Lennard-Jones size parameter of this section's Challenge and the symmetry
  number of Chapter 25.
- The **pair potential** as *E*<sub>p</sub>(*r*), the symbol of `chl-ch00-clc-lj`, with *r* the distance
  between centers.

**Collisions:**

- ***ε***: the Lennard-Jones well depth (§3) and Part V's molecular levels *ε*<sub>*i*</sub>. The text of
  this section uses *ε*<sub>*i*</sub> (in the Derivation of *Q* = *q*<sup>*N*</sup>/*N*!), so the **well
  depth is written in words** in the text. The Lennard-Jones formula 4*ε*[(*σ*/*r*)<sup>12</sup> −
  (*σ*/*r*)<sup>6</sup>] appears only inside Challenge C1, where *ε* and *σ* are defined for that Challenge
  alone (decision 8 allows a symbol defined inside one Challenge).
- ***σ***: Lennard-Jones size (C1 only); the symmetry number does not appear in this section.
- ***q***: partition function only; heat in words (§2 above).
- ***Q***: canonical partition function only; no reaction quotient here.
- ***Z***: the compression factor of Section 1.3 may appear in the paragraph on interactions; never use
  *Z* for a partition function (many books do; this one uses *Q*). The configuration integral is written
  in words, with no symbol.
- ***p***: pressure only.

**Terms** (`\term` once each): ensemble, canonical ensemble, canonical partition function. Do not
`\term` Boltzmann distribution, configuration, weight, most probable configuration (25.1), partition
function or molecular partition function (25.2), thermal wavelength (25.3), equipartition (13.2, 25.4),
microstate, macrostate (4.1), indistinguishable particles (18.3), virial coefficients, Boyle temperature
(1.3), Einstein model (13.3). If you mention the grand canonical or microcanonical ensemble, name them in
plain text without `\term`.

## 5. Registry values (`SB/registry/data.json`)

The Part V values are being added now by a registry agent: read **in full**
`work/ch25/registry_values.md` (it covers all of Part V) and its numbers check
`work/ch25/flags_registry.json` as soon as it exists and **before you finalize any number**; every
finding concerns every section, so decide in your script how to handle any that touch you and say so in
your note. Earlier notes: `work/ch19/registry_values.md`, `work/ch21/registry_values.md`,
`work/ch23/registry_values.md`. No values are copied into this packet; the data you need:

- **Argon** (Worked example, Figure 2, C1): molar mass, *C*<sub>*V*,m</sub> at 298 K (`species.Ar.cv_298K_1bar`,
  or 3/2 *R* from 25.4 and Section 2.3, said which; compare the two in a clause), the Lennard-Jones
  parameters fitted to viscosity (`kinetics.collision_parameters.lennard_jones_svehla`, the source that
  `chl-ch00-clc-lj` and Section 11.1 use; recompute their printed values and assert), and the
  second virial coefficients behind Table 1.3 and Figure 1.7 (`species.Ar.low_pressure_isotherms`,
  `boyle_isotherms`, `eos`; read `book/compute/ch01/ch01_03.py` to reproduce 1.3's *B* values with the same
  method and rounding, and assert them).
- **A nanoparticle** (Your turn): a stated number of atoms of a stated metal, chosen and said to be
  chosen, with the molar heat capacity of the solid from the registry (copper or gold if held; otherwise
  Dulong–Petit 3*R* of Section 13.3, said so).
- **Practice items:** a conduction-electron density for a metal (from a stored density and molar mass,
  one electron per atom for sodium or copper, said so) and the electron mass; nitrogen at room
  conditions; the number of water molecules in a stated hydration shell (chosen, said so) with the heat
  capacity of liquid water (`species.H2O.cp_liquid_298K_1bar`).
- **Constants:** `constants.k_B`, `N_A`, `h`, `m_e`, `m_u`; `standards.p_standard`.

**Missing, probably.** A value you need that is not there is proposed in your note with its source and
added to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s261-…}` from `compute/ch26/ch26_01.py`. Values earlier
chapters printed are recomputed from the registry in your own script and asserted. In matplotlib labels
write ⟨, ⟩, ε, β and superscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use (in Chapter 26)

- **A partial derivative with the volume held fixed** (outline). *U* = −(∂ln *Q*/∂*β*)<sub>*V*</sub>:
  *Q* depends on *β* and, through the energies of the states, on *V* (and *N*); the subscript says that
  the energies are held fixed while *β* changes. Recall 2.5's Math note in one sentence (cite); one more
  sentence on why the volume matters here (the box levels of Section 15.1 move when *V* changes, which is
  how 26.3 will get the pressure; no pointer needed).
- **The logarithm of a power** (outline): ln *q*<sup>*N*</sup> = *N* ln *q*, so ln *Q* of independent
  molecules is *N* ln *q* − ln *N*!; cite 2.4's Math note on powers and logarithms.
- **Stirling's approximation, again, briefly** (outline): ln *N*! ≈ *N* ln *N* − *N*, recalled from 7.2's
  Math note (cite), used once to show that ln *Q* = *N* ln(*q*/*N*) + *N* grows in proportion to *N* when
  *q* grows in proportion to *V*. One or two sentences.
- **The chain rule from *β* to *T*** (not in the outline's column; needed if you derive the fluctuation
  formula): d*β*/d*T* = −1/*k*<sub>B</sub>*T*<sup>2</sup>, so ∂/∂*β* = −*k*<sub>B</sub>*T*<sup>2</sup> ∂/∂*T*
  (Eq. 0.4, cite). Section 25.4 explains the same step in Chapter 25; Chapter 26 needs its own short note
  (`spec/formatting.md` §5a: first use in each chapter).
- **The derivative of a quotient**, only if you derive the variance as −∂*U*/∂*β* in the text: one
  sentence (∂/∂*β* of Σ*E*<sub>*i*</sub>e<sup>−*βE*<sub>*i*</sub></sup>/*Q*). Otherwise state the result
  ⟨*E*<sup>2</sup>⟩ − ⟨*E*⟩<sup>2</sup> = *k*<sub>B</sub>*T*<sup>2</sup>*C*<sub>*V*</sub> with a one-line reason and put
  the full step in a Practice item; say which in your note.

## 7. References to imitate for form, not content

`book/src/ch04_01.tex` (counting microstates, *S* = *k*<sub>B</sub> ln *W*, the narrowing of Figure 4.2 as
*N* grows, which your Figure 1 echoes for energies), `book/src/ch07_02.tex` (Stirling's Math note, a
Derivation with factorials), `book/src/ch01_03.tex` (*B*, Table 1.3, Figure 1.7), their practice and
solution files, and `book/compute/ch01/ch01_03.py`, `book/compute/ch04/ch04_01.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch26_01.tex` | replace the placeholder; starts `\section{The canonical ensemble}\label{sec-ch26-canonical}` (numbers as 26.1) |
| `SB/src/ch26_01_practice.tex` | `\practicegroup{sec-ch26-canonical}`, then `\practiceitem{prc-ch26-can-…}{…}` and `\challengeitem{chl-ch26-can-…}{…}` |
| `SB/src/ch26_01_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch26/ch26_01.py` | every number; writes `SB/compute/out/ch26_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch26_01_*` |
| `work/ch26/26-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P26.n and C26.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). Write **4–8 Practice
items and 1–3 Challenges**, each with a full worked solution whose last line is a one-line answer,
`\answer{…}` (`spec/formatting.md` §10, 2026-11-15). The macro may not be defined in SB yet: then end each
solution with a line "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `can-`: `eq-ch26-can-…`, `fig-ch26-can-…`,
`tab-ch26-can-…`, `ex-ch26-can-…`, `der-ch26-can-…`, `prc-ch26-can-…`, `chl-ch26-can-…`. `\val` keys
start with `s261-`. Number the canonical partition function (`eq-ch26-can-Q`, *Q* = Σ<sub>*i*</sub>
e<sup>−*βE*<sub>*i*</sub></sup>), the energy (`eq-ch26-can-U`, *U* = −(∂ln *Q*/∂*β*)<sub>*V*</sub>), the
fluctuation (`eq-ch26-can-fluct`), *Q* = *q*<sup>*N*</sup> (`eq-ch26-can-dist`) and *Q* = *q*<sup>*N*</sup>/*N*!
(`eq-ch26-can-indist`), and the virial coefficient from the potential (`eq-ch26-can-virial`); the chapter
reader and the chapter editor may cite them. Do not edit the chapter file `SB/src/ch26.tex`, the opener
stub, the placeholders, Chapters 0–25, the style files or the build scripts; if you need a new command,
ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice`
(In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`,
no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the
axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`; copy
`tools/axe/audit_all.js` to `SB/audit_s261.js` and set its `FILTER` line there to
`/^(Ch26\.S1|Ch26|Ch26\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s261/html/index.html SB\audit_s261.js SB\axe_s261.json`;
read the result file; remove `axe.min.js` afterward. Pass: 0 violations, no page wider than 320 px. The
`static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it,
and never stop a server you did not start. Run `python -I tools/column_gaps.py sandboxes/s261/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text
height short because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s261/src/ch26_01.tex`
and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write
and Edit tools. If the print build stops at `\chaptersummary` with "perhaps a missing \item", your section
lacks its `\keyidea`. Check that MathML and the HTML read ⟨*E*<sup>2</sup>⟩ − ⟨*E*⟩<sup>2</sup>,
*q*<sup>*N*</sup>/*N*!, the partial derivative with its subscript *V* and *N*<sup>−1/2</sup> sensibly; split
long chains at relation signs for the 320 px reflow (`spec/formatting.md`). Wait for every build to finish
before reporting. Render every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: *U* from *Q*, the fluctuation). In this order:

- **Lead, as text.** After the entry (§11): a whole sample at a fixed temperature, imagined as one of many
  copies in a large bath, is in each of its states with the Boltzmann probability of that state's energy;
  the sum of those factors is the sample's partition function *Q*, its energy follows by one derivative,
  the spread of that energy is far below anything measurable for a mole, and for independent molecules
  *Q* is built from *q* with a factor 1/*N*! for identical molecules.
- **Copies of a sample, as text.** An **ensemble** (`\term`) is an imagined collection of a very large
  number of copies of the sample, each with the same *N*, *V* and *T* and each free to be in any of its
  states; in the **canonical ensemble** (`\term`) every copy is in thermal contact with the others, which
  act as the bath. The state of a whole sample: a list of the states of all its molecules, with energy
  *E*<sub>*i*</sub> (§4); its count of states is astronomically larger than a molecule's. Apply 25.1's
  ratio argument (cite, in a sentence) to one copy in the bath of all the others: a copy moving from state
  *j* to state *i* takes *E*<sub>*i*</sub> − *E*<sub>*j*</sub> from the bath, so the ratio of the numbers of
  copies is exp[−*β*(*E*<sub>*i*</sub> − *E*<sub>*j*</sub>)]. Nothing in the argument needed the copy to be
  small, which is the point. (Ensembles of other kinds in one sentence at most, without `\term`.)
- **The partition function of the sample, as text with the Math note.** The **canonical partition
  function** (`\term`) *Q* = Σ<sub>*i*</sub> e<sup>−*βE*<sub>*i*</sub></sup> (`eq-ch26-can-Q`), a sum over
  states of the whole sample, normalizes the probabilities as *q* did for a molecule (25.2, cite). The
  energy is the average over the copies, *U* = ⟨*E*⟩ = −(∂ln *Q*/∂*β*)<sub>*V*</sub> (`eq-ch26-can-U`):
  show the two lines (derivative of ln *Q* is (1/*Q*)∂*Q*/∂*β*, and ∂*Q*/∂*β* = −Σ*E*<sub>*i*</sub>
  e<sup>−*βE*<sub>*i*</sub></sup>), then the Math note (§6) on the fixed volume. Name the parallel: for one
  molecule 25.4 found ⟨*ε*⟩ = −d ln *q*/d*β* (cite); here the same rule acts on the whole sample. Limiting
  case: *T* → 0 puts every copy in the lowest state of the sample.
- **Why the energy is sharp, as text with Figure 1, the Worked example.** The spread of the energy over
  the copies follows from a second derivative: ⟨*E*<sup>2</sup>⟩ − ⟨*E*⟩<sup>2</sup> =
  −(∂*U*/∂*β*)<sub>*V*</sub> = *k*<sub>B</sub>*T*<sup>2</sup>*C*<sub>*V*</sub> (`eq-ch26-can-fluct`; the chain-rule
  Math note of §6). Both *U* and *C*<sub>*V*</sub> grow in proportion to *N*, so the relative spread falls as
  *N*<sup>−1/2</sup>: for a monatomic ideal gas, √(2/3*N*) exactly (with *U* = 3/2 *Nk*<sub>B</sub>*T* and
  *C*<sub>*V*</sub> = 3/2 *Nk*<sub>B</sub>, Sections 1.2 and 25.4, cite). This is why thermodynamics may speak
  of *the* energy of a sample at fixed temperature; the canonical sample and an isolated one of the same
  mean energy are then indistinguishable in practice (one sentence, hedge-free; no microcanonical term).
  Figure 1 shows it. The Worked example follows; keep its numbers out of the paragraph before it.
- **Figure 1** (`fig-ch26-can-spread`, matplotlib, computed): the probability distribution of the energy
  of a monatomic ideal gas of *N* atoms in the canonical ensemble, against *E*/⟨*E*⟩, for three or four
  values of *N* (for example 10, 100, 1000, 10,000, chosen and said so). For this gas the distribution is
  known exactly: the number of states up to energy *E* grows as *E*<sup>3*N*/2</sup>, so the density is
  proportional to *E*<sup>3*N*/2 − 1</sup>e<sup>−*βE*</sup> (a gamma distribution); say so in one sentence
  in the caption or the text, hedged as "for this gas", and compute it with `scipy.stats.gamma` or the
  logarithm of the formula (the factorials overflow otherwise). Each curve normalized to unit peak height
  or to unit area (say which). Message: the peak narrows as *N*<sup>−1/2</sup>, so for a mole it is a spike.
  Not a copy of Figure 4.2 (positions in a box); cite it in the text as the same narrowing for a different
  count. CSV of the curves.
- a **Worked example** (`ex-ch26-can-argon`): "How sharp is the energy of a mole of argon at room
  temperature?" Method in a sentence; *U* and *C*<sub>*V*</sub> from the registry's *C*<sub>*V*,m</sub> (or
  3/2 *R*, said which), the root-mean-square spread in J and as a fraction of *U*; a comparison that a
  student can feel (the spread against the energy a stated sensitive calorimeter could resolve, only if
  the registry holds such a number; otherwise against *k*<sub>B</sub>*T* of one atom, or the number of
  decimal places it would take to see it). What the student would ask: the energy of one atom is not sharp
  at all; why the sample's is (the relative spread for *N* = 1 from the same formula, one clause). *Your
  turn:* a metal nanoparticle of a stated number of atoms (§5), the relative spread of its thermal energy,
  answer in brackets from the script, worded "large enough to notice" only if the number supports it.
- **Independent molecules, as text with the Derivation, the Math notes and the misconception.** When the
  molecules do not interact, the energy of a state of the sample is a sum of molecular energies,
  *E* = *ε*<sub>*a*</sub> + *ε*<sub>*b*</sub> + …, and the sum over states of the sample factors. For
  molecules that can be told apart by where they sit (atoms on the sites of a crystal, Einstein's solid of
  Section 13.3, cite) *Q* = *q*<sup>*N*</sup> (`eq-ch26-can-dist`). For identical molecules free to move,
  swapping two of them gives the same state of the sample (Section 18.3's indistinguishable particles,
  cite), so *q*<sup>*N*</sup> counts each state *N*! times when the molecules sit in different molecular
  states, and *Q* = *q*<sup>*N*</sup>/*N*! (`eq-ch26-can-indist`). The condition: almost never two molecules
  in one state, which holds because *q*<sub>T</sub>/*N* is enormous in an ordinary gas (25.3, cite; P3
  shows where it fails). The two Math notes of §6 (power, Stirling) give ln *Q* = *N* ln(*q*/*N*) + *N*, in
  proportion to *N* when *q* ∝ *V*; without the *N*!, ln *Q* = *N* ln *q* would not be.
- a **Derivation** (`der-ch26-can-indist`, "*Q* for identical molecules that do not interact"): state the
  assumptions first (no interactions; molecular states far more numerous than molecules); expand
  *q*<sup>*N*</sup> for *N* = 2 as a check (*q*<sup>2</sup> = Σ<sub>*a*</sub>Σ<sub>*b*</sub>
  e<sup>−*β*(*ε*<sub>*a*</sub>+*ε*<sub>*b*</sub>)</sup>, where the terms with *a* ≠ *b* appear twice and the
  terms *a* = *b* once), then the general count of *N*! orderings; the terms with two molecules in one
  state are the error, negligible under the condition. Dimension check: *Q* is a pure number. Skippable.
- a **Common misconception** worded as the wrong idea: "It is tempting to think that the *N*! in *Q* is a
  bookkeeping trick that changes nothing that can be measured." Reply: without it, ln *Q* of two equal
  samples joined into one exceeds twice the ln *Q* of either by 2*N* ln 2 (the script's check), so every
  property built from ln *Q* would depend on whether we imagine the wall between them; the entropy of
  Section 26.2 contains *k*<sub>B</sub> ln *Q* and would gain the mixing entropy of Section 7.2 (Eq. 7.9,
  cite) for two samples of the *same* gas, which no measurement finds. This is the section's one forward
  pointer, delivered by 26.2 (§10 end). The chapter varies its openers: 26.1 "It is tempting to think
  …", 26.2 "Some students expect …", 26.3 "A common reading of … is …". Place it after the Derivation with
  text between them.
- **Molecules that interact, as text with Figure 2.** One paragraph (two at most): with interactions the
  energy of the sample holds the potential energy of every pair, the sum over the positions no longer
  factors, and *Q* gains a factor that is an integral over all positions of the Boltzmann factor of the
  total potential energy (named in words, no symbol, §4). At low density only pairs matter, and the second
  virial coefficient of Section 1.3 (Eq. 1.21, cite) follows from the pair potential *E*<sub>p</sub>(*r*):
  *B*(*T*) = −2π*N*<sub>A</sub> ∫<sub>0</sub><sup>∞</sup> (e<sup>−*E*<sub>p</sub>(*r*)/*k*<sub>B</sub>*T*</sup> − 1)
  *r*<sup>2</sup> d*r* (`eq-ch26-can-virial`), stated, with the derivation in C1 or named as beyond the
  section (say which in your note). Read the integrand physically (§11 step 5): where the potential is
  strongly repulsive the factor is −1 and the region adds a positive excluded volume; where the well
  attracts, the factor is positive and *B* falls, more so at low temperature. That is the sign change at
  the Boyle temperature (Figure 1.7, cite), now from the potential. Name the Lennard-Jones form in one
  sentence (with its well depth and size in words) and cite `chl-ch00-clc-lj`.
- **Figure 2** (`fig-ch26-can-virial`, matplotlib, computed): *B*(*T*) of argon computed from the
  Lennard-Jones potential with the viscosity-fitted parameters (numerical integration in the script),
  against the values behind Figure 1.7 and Table 1.3 (points, from the reference equation of state, as
  1.3 obtained them; say so). Temperature range as wide as the stored data allow. Message: a potential
  fitted to a different property, the viscosity, predicts the virial coefficient and the Boyle
  temperature. Report the computed and the 1.3 Boyle temperature in the text or caption. CSV of both. If
  the computed curve misses badly, say so plainly and by how much; do not tune parameters.

Box count: Worked example, Derivation, Common misconception (three); never two of a type adjacent. No
A look back (Chapter 26's is in 26.2), no Quick example unless a step needs one. **Forward pointer:** one,
in the misconception, to Section 26.2, delivered there (26.2 writes *S* = *U*/*T* + *k*<sub>B</sub> ln *Q*
and discusses mixing as a count). No other pointer.

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example: ln *Q*
for a mole of argon in a stated volume with and without the *N*! (the size of the difference, through
Stirling); *Q* and *U* for a crystal of distinguishable two-level sites with a stated gap (a paramagnetic
salt in a field or a defect with two orientations), from *Q* = *q*<sup>*N*</sup>; the condition
*q*<sub>T</sub>/*N* ≫ 1 checked for the conduction electrons of a metal (fails, so electrons in metals need
other counting, one clause) and for nitrogen in air (holds), with *Λ* from 25.3 stated in the item; (Math
skill) −(∂ln *Q*/∂*β*)<sub>*V*</sub> for *Q* = *q*<sup>*N*</sup>/*N*! with *q* = *aV*/*β*<sup>3/2</sup>, giving
3/2 *Nk*<sub>B</sub>*T*; the root-mean-square energy spread of the water in a protein's hydration shell of
stated size (biology); the relative spread for one molecule against a mole (why a single molecule has no
sharp energy). **Challenges** (1–3): C1 *B*(*T*) of argon from the Lennard-Jones potential by numerical
integration (the formula with *ε* and *σ* defined in the item), compared with the values of Section 1.3
and its Boyle temperature, and what changes if the well depth is 10 percent larger; C2 the extra 2*N* ln 2
in ln *Q* when two samples of one gas are joined without the *N*!, and with it, shown with Stirling's
approximation (only ln *Q*, no entropy formula; the item may say that Section 26.2 turns this into an
entropy); optionally C3 the derivation of ⟨*E*<sup>2</sup>⟩ − ⟨*E*⟩<sup>2</sup> = *k*<sub>B</sub>*T*<sup>2</sup>*C*<sub>*V*</sub> if
the text states it without the full step. Vary contexts (laboratory gases, materials, biology). Avoid
entropies from *Q* (26.2) and pressures or Gibbs energies from *Q* (26.3). Each with a full worked solution
whose numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: a slider for *N* that narrows
the energy distribution of Figure 1, with the relative spread printed beside it (Figure 1 and the Worked
example are its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and
put long qualifications after it rather than between subject and verb or verb and object; short fronted
phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Chapter 25 counted the states of one molecule; how do we count the states of a whole
  sample, whose molecules collide and trade energy all the time, and why does such a sample at a fixed
  temperature have one definite energy?
- **Answer:** A sample in a bath is in each of its own states with the Boltzmann probability of that
  state's energy, so it has a partition function *Q* from which its energy follows by one derivative; the
  spread of that energy relative to its mean falls as *N*<sup>−1/2</sup>, invisible for a mole; for
  independent identical molecules *Q* = *q*<sup>*N*</sup>/*N*!, and interactions enter *Q* through the pair
  potential, which is where the second virial coefficient comes from.
- **Steps** (one per subsection):
  1. Copies of a sample (ensembles; 25.1's ratio applied to a whole sample).
  2. The partition function of the sample (*Q*, *U* = −∂ln *Q*/∂*β*, the Math note).
  3. Why the energy is sharp (the fluctuation, Figure 1, the Worked example).
  4. Independent molecules (*Q* = *q*<sup>*N*</sup> and *q*<sup>*N*</sup>/*N*!, the Derivation, the
     misconception).
  5. Molecules that interact (*B*(*T*) from the potential, Figure 2).
- **Entry: a puzzle** (the section structure's, narrowed to gases, §1). Chapter 25 followed one molecule
  in a bath; a real sample is a crowd whose members exchange energy at every collision, and a single
  molecule's energy jumps about by many times *k*<sub>B</sub>*T*, yet a calorimeter finds one value for the
  energy of a mole at a fixed temperature. By the end of the first page the reader knows that the answer is
  to treat the whole sample as the "molecule" of Chapter 25, and that its energy is sharp because the
  sample is large. The other Chapter 26 entries differ: 26.2 opens with a striking result (argon's tabulated
  entropy reproduced from its mass alone), 26.3 with its result (iodine's dissociation predicted from its
  spectrum).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20; Part IV from `book/src`)

Cite by label; never teach again; never reuse an earlier worked example.

- **4.1** (`sec-ch04-spontaneous`): microstates, macrostates (terms); *W* for two halves of a box
  (`eq-ch04-spo-binom`); *S* = *k*<sub>B</sub> ln *W* (`eq-ch04-spo-boltzmann`); Figure 4.2
  (`fig-ch04-spo-narrow`), the even split dominating as *N* grows (positions, not energies); Math notes on
  counting independent choices (*a* × *b*) and ln(*xy*); Example 4.1 is coffee cooling (not yours).
- **4.2** (`sec-ch04-entropy`): d*S* = đ*q*<sub>rev</sub>/*T* (`eq-ch04-ent-def`); not needed beyond 25.1's
  use of it.
- **2.3, 2.5** (`sec-ch02-heatcap`, `sec-ch02-dependence`): *C*<sub>*V*</sub> = (∂*U*/∂*T*)<sub>*V*</sub>
  (`eq-ch02-cap-cv`); the Math note "a partial derivative is the slope … with all the others held fixed";
  argon's *C*<sub>*V*</sub> in 2.3's Quick example (a flask of argon; not yours).
- **7.2** (`sec-ch07-ideal`): Stirling's approximation (Math note, with a numerical check at one *N*);
  Eq. 7.9 (`eq-ch07-idl-smix`), the entropy of mixing ideal gases. 7.2 does **not** discuss two samples of
  the same gas; your misconception says it.
- **1.2** (`sec-ch01-speeds`): ⟨½*mv*²⟩ = 3/2 *k*<sub>B</sub>*T* (`eq-ch01-spd-ke`).
- **1.3** (`sec-ch01-real`): *Z*, the virial expansion (`eq-ch01-rea-virial`), Table 1.3 (`tab-ch01-rea-b`,
  *B* of six gases at 300 K, argon among them), the pair potential as a schematic (`fig-ch01-rea-potential`),
  *B*(*T*) of nitrogen and argon with Boyle temperatures (`fig-ch01-rea-boyle`), the Boyle temperature as
  a measure of the well depth against thermal energy (text). The Lennard-Jones potential is **not** in
  1.3: it is `chl-ch00-clc-lj` (argon, viscosity-fitted parameters, *r*<sub>min</sub> and the well depth)
  and `prc-ch15-osc-argon` (the argon pair as an oscillator). Example 1.3 is methane in a cylinder.
- **13.3** (`sec-ch13-discrete`): the Einstein model (term), 3*N* oscillators on fixed sites, Eq. 13.19;
  the distinguishable case of *Q* = *q*<sup>*N*</sup>.
- **18.3** (`sec-ch18-pauli`): indistinguishable particles (term), exchange of two particles
  (`eq-ch18-pau-anti`).
- **15.1** (`sec-ch15-box`): box levels, Eq. 15.1, which move when the box changes size.
- **0.2, 0.3** (`sec-ch00-calculus`, `sec-ch00-estimates`): the chain rule (`eq-ch00-clc-chain`), partial
  derivatives in a first look; the linear approximation.
- **22.1** (`sec-ch22-light`): level populations with degeneracy (`eq-ch22-lig-pop`); molecules only.

Molecules and data already used elsewhere: argon's *B* at 300 K (Table 1.3) and *B*(*T*) (Figure 1.7);
argon's Lennard-Jones parameters (C0 challenge, P15 item); argon's *C*<sub>*V*</sub> (2.3). Nothing on
ensembles, *Q*, energy fluctuations or the *N*! exists before Part V.
