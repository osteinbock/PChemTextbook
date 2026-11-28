# Section packet: 26.3 Equilibrium constants from partition functions

Part V wave (Chapters 26–27), built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–24 are
merged and edited (Parts I–IV are complete in draft). Part V (Chapters 25–27) is being packeted and
written in parallel, so no Part V section exists in `book/` yet. You work only in your sandbox
`sandboxes/s263/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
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

- **Section:** 26.3 *Equilibrium constants from partition functions*, Chapter 26 *Thermodynamics from
  molecular properties*, the last of three sections. **It delivers the second half of the chapter's "Why
  it matters"**: an equilibrium constant, measured in Part I, computed from a molecule's mass, bond length,
  vibrational wavenumber and dissociation energy.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 words on the lead and the entry; 550 on the Helmholtz energy and what
  follows; 450 on the standard molar Gibbs energy; 650 on *K* from partition functions with its Math
  notes; 750 on iodine with Figure 1 and the Worked example; 700 on the isotope exchange with Figure 2, the
  Quick example and the misconception; 350 on *K* and temperature; 150 on the In practice; 100 to spare.
- **Outline row, verbatim** (`outline/part5_statmech.md`, draft 0.2, approved by the editor-in-chief on
  2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 26.3 | Equilibrium constants from partition functions | 5 | *A* = −*k*<sub>B</sub>*T* ln *Q*; pressure, enthalpy and Gibbs energy from *Q*; the standard molar Gibbs energy from *q* (Section 5.3's *G*<sub>m</sub>° now computed) checked against tables; *K* from standard molar partition functions and the difference in ground-state energies, Δ*E*<sub>0</sub> from *D*<sub>0</sub> (Section 19.1); worked cases: the dissociation of I<sub>2</sub> and the isotope exchange H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD (symmetry numbers and zero-point energies); why *K* changes with *T* as the van 't Hoff equation (Section 8.2) says | Exponentials of energy differences; ratios of partition functions |

- **Section structure** (`outline/part5_sections.md`, approved): Key idea "The equilibrium constant of a
  gas reaction is a ratio of standard molar partition functions times the Boltzmann factor of the
  difference in ground-state energies, so spectra and a dissociation energy fix *K* at every
  temperature." Entry (result first): iodine vapor heated in a quartz bulb dissociates into atoms as the
  temperature rises, and the fraction dissociated can be predicted from its vibrational wavenumber, its
  bond length and its dissociation energy alone (comparison with tabulated *K* from the script). Six
  subsections, kept in this order (§10). The Key idea may be reworded (at most about 30 words), not
  changed in substance.
- **What this packet changes in the section structure, and why.** (1) **The misconception's opener**
  becomes "A common reading of …", because 26.1's box opens "It is tempting to think …" and the chapter
  varies its openers (`spec/style_guide.md` §9). (2) **The isotope exchange's high-temperature limit.**
  K → 4 holds exactly only when every motion, vibration included, is classical (the mass factors of
  translation, rotation and vibration then cancel); with the vibrations still in *v* = 0, the translational
  and rotational mass factors alone multiply the symmetry-number 4 by a factor a few percent above 1 (your
  script gives it). The Quick example states the symmetry-number limit of 4 as the value *K* approaches when
  the masses' effects cancel, and Figure 2 shows the separate factors; no sentence claims that the masses
  drop out at ordinary temperatures. (3) **A different In practice subject (orchestrator, 2026-11-15).**
  The section structure's In practice ("where the gas-phase entries of thermodynamic tables come from, with
  N<sub>2</sub>'s tabulated Gibbs-energy function reproduced") overlaps Section 25.4's In practice ("Heat
  capacities from spectra": tables computed from spectroscopic constants, the N<sub>2</sub> agreement in one
  number). Your In practice is instead **isotope exchange as a thermometer**: equilibrium constants of
  isotope-exchange reactions, computed from partition functions as in this section, change slightly with
  temperature, and geochemists read past temperatures from the measured isotope ratios of minerals formed in
  equilibrium with water (§10; registry source required, §5). It sits after the last subsection, where the
  temperature dependence of *K* has just been derived. The tables' Gibbs-energy functions appear only as the
  **CO check of subsection 2**, one sentence on what the tables are for, and no claim about how the tables
  are made beyond "tabulated" (25.4 owns that point; do not cite its box). No N<sub>2</sub> Gibbs-function check
  is needed. (4) **Reference energies without *E*<sub>0</sub>** (§4): the standard molar Gibbs energy is
  written relative to the enthalpy at absolute zero, *G*<sub>m</sub>°(*T*) − *H*<sub>m</sub>°(0), the form the
  tables use, and Δ*E*<sub>0</sub> equals Δ<sub>r</sub>*H*°(0), said once.
- **Titles.** Under the revised rule 4 (2026-11-15) standard names stay ("equilibrium constant",
  "partition function", "Helmholtz energy", "van 't Hoff equation"). The outline's title check records
  McQuarrie & Simon 24-8 as a sentence ("We Can Calculate Equilibrium Constants in Terms of Partition
  Functions") and Atkins 13F.2 "Equilibrium constants"; the title is approved. From memory (the style
  checker checks), Atkins 13F has "The relation between K and the partition function" and "Contributions
  to the equilibrium constant"; do not use those as headings. The working titles below are better.
- **Chapter idea.** The opener stub is the orchestrator's and the chapter editor writes both fields; do
  not edit `SB/src/ch26_opener.tex`. You deliver its second half in numbers (iodine's *K*, the isotope
  exchange), without quoting the opener.

## 2. Neighbors

**Before this section (Chapter 26):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 26.1 | The canonical ensemble | 4 | Ensembles in words; the canonical ensemble and its partition function *Q*; *U* = −∂ln *Q*/∂*β*; why the energy of a macroscopic sample is sharp (relative fluctuations falling as *N*<sup>−1/2</sup>); *Q* = *q*<sup>*N*</sup> for distinguishable and *q*<sup>*N*</sup>/*N*! for indistinguishable independent molecules (indistinguishability from Section 18.3); interacting molecules in principle: the second virial coefficient from the intermolecular potential (Section 1.3), one paragraph and a challenge | Stirling's approximation (again, briefly); the logarithm of a power; a partial derivative with the volume held fixed |
| 26.2 | Statistical entropy | 4 | Entropy from *Q*; the Sackur–Tetrode equation and the standard molar entropies of the noble gases; rotational and vibrational contributions and the entropy of N<sub>2</sub> against tabulated values; statistical and calorimetric entropies compared, and the residual entropies of CO and ice (Section 4.4) as their difference; the entropy of mixing (Section 7.2) seen as a count; the Trouton exceptions of Section 4.2 in numbers. *U* and *C*<sub>*V*</sub> are cited from Section 25.4, not derived again | Logarithms of products and powers; derivatives of ln *T*<sup>*n*</sup> with respect to temperature |

26.1 and 26.2 are written at the same time and are placeholders in SB. Planned Key ideas (not final):
26.1, a sample at fixed temperature has a canonical partition function *Q*, *U* = −(∂ln *Q*/∂*β*)<sub>*V*</sub>,
and for independent identical molecules *Q* = *q*<sup>*N*</sup>/*N*!; 26.2, *S* = *U*/*T* + *k*<sub>B</sub> ln *Q*,
which for most gases agrees with the calorimetric entropy, and the residual entropies of CO and ice are the
difference. **You build on 26.1**: restate *Q* = *q*<sup>*N*</sup>/*N*! and *U* = −∂ln *Q*/∂*β* in a clause
each and cite 26.1. **From 26.2 you take only the words** "entropy from *Q*"; derive *A* = −*k*<sub>B</sub>*T*
ln *Q* yourself in two lines from *A* = *U* − *TS* (5.1) with *S* = *U*/*T* + *k*<sub>B</sub> ln *Q* stated as
26.2's result (cite) and *U* as 26.1's, or from the ensemble directly; say which in your note.

**After this section (Chapter 27):** 27.1 (`sec-ch27-rates`) writes the activated complex's *K*<sup>‡</sup>
"exactly as in Section 26.3", and 27.2 takes zero-point energies into a ratio of rate constants. Both
restate your *K* formula in a clause and cite this section. Your *K* = ∏(*q*<sub>B,m</sub>°/*N*<sub>A</sub>)<sup>*ν*<sub>B</sub></sup>
e<sup>−Δ*E*<sub>0</sub>/*RT*</sup> is the equation they rely on: number it (§8).

From Chapter 25 (parallel, placeholders): 25.2 owns *q*<sub>E</sub> and the halogen atom's fine-structure
doublet (its Worked example and Figure 1 are the chlorine atom, `ex-ch25-par-chlorine`: do not redo
chlorine's electronic partition function as a worked result, only use it inside *K* in P3, citing 25.2;
iodine's doublet is yours to compute inside the iodine *K*), *q*<sub>V</sub>, *Θ*<sub>V</sub>,
the zero of energy at *v* = 0 and the promise that the zero-point energy "returns in Section 26.3"; 25.3 owns
*q*<sub>T</sub> = *V*/*Λ*<sup>3</sup>, *q*<sub>R</sub>, *Θ*<sub>R</sub> and *σ*. Restate each formula you use in a
clause, citing the section. **Deliver 25.2's promise**: say where the zero-point energy comes back (in
Δ*E*<sub>0</sub>, measured from the lowest levels of the molecules, not from the bottoms of their wells).

**Who owns what in Part V.** All nine sections are written in parallel, each in its own sandbox. Cite
the others only by section label, never their equations, figures, tables, boxes or `\val` keys. The owners
in this table are the same in all five Chapter 26–27 packets.

| Topic | Owner |
| --- | --- |
| Configurations and weights over energy levels; the ratio argument for the Boltzmann distribution; *β* as the name of 1/*k*<sub>B</sub>*T*; terms Boltzmann distribution, configuration, weight, most probable configuration | 25.1 (`sec-ch25-boltzmann`) |
| Definition of *q*, its reading as the effective number of states, its limits; the zero of energy; electronic and vibrational partition functions; *Θ*<sub>V</sub>; the two-level system (a halogen atom's fine-structure doublet) | 25.2 (`sec-ch25-partition`) |
| Factorization of *q*; *q*<sub>T</sub> and the thermal wavelength *Λ*; *q*<sub>T</sub>/*N*; *q*<sub>R</sub>, *Θ*<sub>R</sub>, the symmetry number *σ*; ortho- and para-hydrogen; the Maxwell–Boltzmann distribution derived (a Challenge) | 25.3 (`sec-ch25-transrot`) |
| ⟨*ε*⟩ = −d ln *q*/d*β*; equipartition as a limit (term *equipartition theorem*); molecular heat capacities of gases, hydrogen's anomaly, the Schottky peak | 25.4 (`sec-ch25-energy`) |
| Ensembles, *Q*, *U* = −∂ln *Q*/∂*β*, energy fluctuations, *Q* = *q*<sup>*N*</sup> and *q*<sup>*N*</sup>/*N*!, the statistical route to *B*(*T*); terms ensemble, canonical ensemble, canonical partition function | 26.1 (`sec-ch26-canonical`) |
| *S* from *Q*; the Sackur–Tetrode equation; rotational and vibrational entropies; statistical against calorimetric entropy; terms statistical entropy, Sackur–Tetrode equation | 26.2 (`sec-ch26-entropy`) |
| ***A*, *p*, *H* and *G* from *Q*; *G*<sub>m</sub>° from *q*; *K* from partition functions; Δ*E*<sub>0</sub>; the iodine and isotope-exchange cases; term standard molar partition function** | **26.3** (`sec-ch26-equilibrium`) |
| Derivation of the Eyring equation; *K*<sup>‡</sup>; the transmission coefficient *κ*; the steric factor as a ratio of partition functions; terms transition-state theory, transmission coefficient | 27.1 (`sec-ch27-rates`) |
| Δ<sup>‡</sup>*S* as a count; the standard concentration in transition-state theory; *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*; primary and secondary isotope effects; the limits of transition-state theory; terms primary isotope effect, secondary isotope effect | 27.2 (`sec-ch27-activation`) |

So in this section: *A* and everything that follows from it, *G*<sub>m</sub>°, *K*. No entropy formula derived
(26.2), no *U* (26.1), no heat capacity (25.4). Kinetic isotope effects are 27.2's: your isotope exchange
is an equilibrium; do not mention rate effects beyond one clause, if any.

**Part V's shared examples, so that no calculation is done twice.** 25.1: a few molecules sharing a few
quanta. 25.2: a halogen atom's electronic partition function, *q*<sub>V</sub> of N<sub>2</sub> and
I<sub>2</sub>. 25.3: *q*<sub>T</sub> and *q*<sub>R</sub> of N<sub>2</sub> in room air, *q*<sub>T</sub>/*N* of
helium at its boiling point, para-hydrogen. 25.4: *C*<sub>*V*,m</sub> of N<sub>2</sub>, CO<sub>2</sub>'s bend,
hydrogen's heat capacity, heat-capacity tables computed from spectroscopic constants with N<sub>2</sub>'s
agreement (In practice, "Heat capacities from spectra"). 26.1: argon's energy spread, *B*(*T*) of argon.
26.2: argon and neon by Sackur–Tetrode, N<sub>2</sub>, CO and CO<sub>2</sub> by motion, CO and ice against
calorimetry, HD's entropy (C2). **26.3: CO's Gibbs-energy function (subsection 2), isotope-exchange
paleothermometry (In practice), I<sub>2</sub> ⇌ 2I (entry, Worked example, Figure 1), H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD (Quick example,
misconception, Figure 2), Cl<sub>2</sub> ⇌ 2Cl, argon's *G*<sub>m</sub>°, ¹⁶O¹⁸O.** 27.1: the reactions of Table 11.1
counted. 27.2: OH + CH<sub>4</sub>, a C–H/C–D isotope effect. 25.2's entry uses I<sub>2</sub>'s *q*<sub>V</sub> at room
temperature: your I<sub>2</sub> is at high temperature and inside *K*; cite 25.2 once.

**Chapter-wide rules for Chapters 26 and 27** (all five packets carry them):

- **Units.** Energies per molecule in J (or in units of *k*<sub>B</sub>*T*), molar energies in kJ mol⁻¹; entropies
  and heat capacities in J K⁻¹ mol⁻¹; wavenumbers in cm⁻¹; temperatures in K; pressures in bar, with
  *p*° = 1 bar; equilibrium constants dimensionless; rate constants of bimolecular gas reactions in
  cm³ molecule⁻¹ s⁻¹ (as Section 11.1) with L mol⁻¹ s⁻¹ beside them where a standard concentration enters
  (27.2), first-order rate constants in s⁻¹.
- **Characteristic temperatures, one convention for Part V** (the Chapter 25 packets'): *Θ*<sub>V</sub> = *hcν̃*<sub>e</sub>/*k*<sub>B</sub>
  from the harmonic wavenumber and *Θ*<sub>R</sub> = *hcB̃*<sub>e</sub>/*k*<sub>B</sub> from the equilibrium rotational constant, both from
  `diatomic_constants_X_huber_herzberg` (harmonic oscillator and rigid rotor as models), said once; the anharmonic and
  distortion corrections are named in a clause where a comparison with tabulated data needs them. `\Theta_\mathrm{V}`, as 13.3 writes *Θ*<sub>E</sub>.
  The populations equation of Section 22.1 is Eq. 22.3 (`eq-ch22-lig-pop`); Eq. 22.1 is the Beer–Lambert law.
- **Part III–IV conventions.** Constants in the text at four figures; more digits only inside a chain that
  needs them, said where it happens. Formation and reaction enthalpies and Gibbs energies print to
  0.1 kJ mol⁻¹ (`spec/formatting.md` §7). Four-digit numbers ungrouped (2500, not 2,500; thousands commas in
  prose from 10,000 up). Never a `\val` key whose value has a thousands comma inside `\SI` or `\num`: write
  `\val{key}~\si{unit}`, and run `python -I tools/si_comma_check.py SB` before your final builds.
- **Heat is written in words** wherever *q* means a partition function; **the reaction quotient is
  *Q*<sub>r</sub>** (Eq. 8.2 of Section 8.1 writes *Q*; quote it with *Q*<sub>r</sub> and say so in a clause).
- **Measured, computed by our script, or computed elsewhere:** text and captions say which. Tabulated
  gas-phase Gibbs-energy functions and equilibrium constants (JANAF, NIST, CODATA) are themselves computed
  from spectroscopic constants and thermochemical anchors; say "tabulated", never "measured", for them. A
  measured *K* (the isotope exchange, a historical iodine measurement) is "measured".
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9.
- **History** (names, dates, "first") only with a checked source in the registry's `history` section.
- **Proportion.** The editor-in-chief removed an overgrown In practice box and a figure from Part III: keep
  boxes short, and let every figure do one job.

## 3. Prerequisites the reader brings

Part I: *A* = *U* − *TS* (5.1, Eq. 5.2, term Helmholtz energy), *G* = *H* − *TS* (Eq. 5.5), *H* = *U* + *pV*
(2.3, Eq. 2.8); the standard molar Gibbs energy of an ideal gas, *G*<sub>m</sub>(*p*) = *G*<sub>m</sub>° +
*RT* ln(*p*/*p*°) (5.3, Eq. 5.27, term standard molar Gibbs energy) and the Gibbs–Helmholtz equation
(Eq. 5.29); Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q*<sub>r</sub> (8.1, Eq. 8.2), *K* =
exp(−Δ<sub>r</sub>*G*°/*RT*) (Eq. 8.4), activities of gases *p*<sub>B</sub>/*p*° (8.1, 8.2 Eq. 8.6), the van 't Hoff
equation (8.2, Eqs. 8.7 and 8.8), equilibrium compositions from *K* (8.4); standard enthalpies of
formation (3.2); stoichiometric numbers *ν*<sub>B</sub> and sums over species (3.1, 5.1's Math note).
Part III: zero-point energy (15.1, 15.3), the oscillator and reduced mass (15.3, Eqs. 15.8–15.10), the
rigid rotor (16.3), *D*<sub>0</sub> and *D*<sub>e</sub> with *D*<sub>e</sub> = *D*<sub>0</sub> + *E*<sub>0</sub> (19.1,
Eq. 19.3), term symbols and 2*J* + 1 (18.4). Part IV: point groups (21.1). Part V (parallel): *β* (25.1);
*q*<sub>E</sub>, *q*<sub>V</sub>, the zero of energy (25.2); *q*<sub>T</sub>, *Λ*, *q*<sub>R</sub>, *σ* (25.3); *Q*,
*Q* = *q*<sup>*N*</sup>/*N*! (26.1); *S* = *U*/*T* + *k*<sub>B</sub> ln *Q* (26.2).

## 4. Notation (`spec/notation.md`)

**Listed:** *A* Helmholtz energy, *G*, *H*, *U*, *G*<sub>m</sub>° (§3, §1); *K* (dimensionless equilibrium
constant, §3); *ν*<sub>B</sub> signed stoichiometric number, always with its species label (§3); *p*, *V*, *T*,
*n*; *q*, *Q*, *β*, *g*<sub>*i*</sub>, *Θ*<sub>R</sub>, *Θ*<sub>V</sub> (§7); *ν̃* wavenumber (§6); *D*<sub>0</sub>,
*D*<sub>e</sub> (19.1); *μ* reduced mass (§5).

**Decision 8 of the outline (approved 2026-11-15), as used here:** *Λ* (25.3's); *σ* symmetry number (no
cross-section in this section); *ε*<sub>*i*</sub> molecular levels; ***Δ*E*<sub>0</sub>*** for the difference in
ground-state energies, products minus reactants, molar (the energy of the lowest levels, zero-point energies
included, measured from a common zero such as separated atoms at rest); *β* = 1/*k*<sub>B</sub>*T*.

**Not in notation.md; use these forms and list them in your note:**

- ***q*<sub>m</sub>°** (or *q*<sub>B,m</sub>° with the species), the **standard molar partition function**
  (`\term`), *q* per amount of substance at *p*°, so that *q*<sub>m</sub>°/*N*<sub>A</sub> is the number of
  states per molecule at the standard pressure. Propose it; only the translational factor depends on *p*°.
  (A form with ⦵ is used elsewhere; the book's ° is the standard-state mark, `spec/notation.md` §1.)
- ***H*<sub>m</sub>°(0)** for the standard molar enthalpy at absolute zero, as the reference of the
  Gibbs-energy function: *G*<sub>m</sub>°(*T*) − *H*<sub>m</sub>°(0) = −*RT* ln(*q*<sub>m</sub>°/*N*<sub>A</sub>). This is
  the form the JANAF and NIST tables use (with *H*° at 298.15 K as an alternative reference: convert with
  *H*°(298.15 K) − *H*°(0), said where it happens). Not a new symbol, a temperature argument; say once that
  Δ*E*<sub>0</sub> = Δ<sub>r</sub>*H*°(0).

**Collisions:**

- ***E*<sub>0</sub>**: the zero-point energy in Sections 15.3 and 19.1 (Eq. 19.3, *D*<sub>e</sub> = *D*<sub>0</sub> +
  *E*<sub>0</sub>). In this section, write zero-point energies as ½*hcν̃* (harmonic, with the anharmonic
  correction from the registry's *ω*<sub>e</sub>*x*<sub>e</sub> if you use it) or in words, and keep the symbol
  *E*<sub>0</sub> only inside Δ*E*<sub>0</sub>. When you cite Eq. 19.3, say "the zero-point energy" in words.
- ***Q* and *Q*<sub>r</sub>**: canonical partition function and reaction quotient (§2).
- ***A***: Helmholtz energy only (no pre-exponential factor, no absorbance here).
- ***ν***: write vibrational quantities through *ν̃* or *Θ*<sub>V</sub>, never a bare *ν* next to *ν*<sub>B</sub>; the
  stoichiometric number always carries its species label.
- ***μ***: the reduced mass of H<sub>2</sub>, HD, D<sub>2</sub> (15.3); no chemical potential symbol in this section
  (write "chemical potential" in words if you need it; *μ*<sub>B</sub> would read as a reduced mass of B).
- ***σ***: symmetry number only.
- ***q***: partition function only; heat in words.

**Terms** (`\term` once each): standard molar partition function. Do not `\term` Helmholtz energy, Gibbs
energy, standard molar Gibbs energy, Gibbs–Helmholtz equation (5.1, 5.3), equilibrium constant, reaction
quotient (8.1), van 't Hoff equation (8.2), dissociation energy, well depth (19.1), zero-point energy (15.1),
symmetry number (25.3), canonical partition function (26.1).

## 5. Registry values (`SB/registry/data.json`)

The Part V values are being added now by a registry agent: read **in full**
`work/ch25/registry_values.md` (it covers all of Part V) and its numbers check
`work/ch25/flags_registry.json` as soon as it exists and **before you finalize any number**; every finding
concerns every section, so decide in your script how to handle any that touch you and say so in your note.
Earlier notes: `work/ch19/registry_values.md` (dissociation energies, 0 K formation enthalpies),
`work/ch21/registry_values.md`, `work/ch23/registry_values.md`. No values are copied into this packet; the
data you need:

- **Iodine** (entry, Worked example, Figure 1, P4, C1): I<sub>2</sub> constants
  (`species.I2.diatomic_constants_X_huber_herzberg`: *ω*<sub>e</sub>, *ω*<sub>e</sub>*x*<sub>e</sub>, *B*<sub>e</sub> or
  *r*<sub>e</sub>), the 0 K formation enthalpies of I<sub>2</sub>(g) and I(g) (`dHf_0_g_cccbdb`, E) for
  Δ*E*<sub>0</sub>, the I atom's ground and first excited fine-structure levels with *J* (N, NIST ASD, shared
  with 25.2), the JANAF Gibbs table of I<sub>2</sub>(g) (`species.I2.janaf_gibbs_table_gas`, E) and of I(g)
  (N) for the tabulated *K*. **JANAF pitfall:** the formation entries of I(g) refer to iodine's reference
  state, which is the crystal, then the liquid, then I<sub>2</sub>(g) above its boiling point; above that
  temperature log *K*<sub>f</sub>(I<sub>2</sub>, g) = 0 and log *K* for I<sub>2</sub> ⇌ 2I is twice log
  *K*<sub>f</sub>(I, g). Check the registry note for the reference state before you build the comparison. The
  nuclide mass of ¹²⁷I (`nuclides.I-127`, E).
- **Chlorine** (P3): Cl<sub>2</sub> constants (E), Cl and Cl<sub>2</sub> 0 K formation enthalpies (E for Cl; check
  Cl<sub>2</sub>, the element in its reference state, zero by definition), Cl fine-structure levels (N, shared
  with 25.2), a flame temperature (N, `materials`, shared with 25.2).
- **The isotope exchange** (Quick example, misconception, Figure 2, P5): H<sub>2</sub> and D<sub>2</sub>
  constants (E), HD constants (N, Huber–Herzberg), nuclide masses H-1, H-2 (E), a measured *K* of
  H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD near room temperature (N). Compute zero-point energies from the stored
  *ω*<sub>e</sub> and *ω*<sub>e</sub>*x*<sub>e</sub> (and *Y*<sub>00</sub> if stored), said which; the harmonic estimate
  and the anharmonic one differ at the level that matters for this *K*.
- **Gibbs-energy function** (subsection 2): CO (`species.CO.janaf_gibbs_table`, E). Read the table's
  reference (*H*° at 0 or at 298.15 K) in its registry note.
- **Isotope paleothermometry** (In practice, N, `materials` or `history`): a sourced statement that
  isotope-exchange equilibrium constants computed from partition functions (Urey's 1947 calculation is the
  classic source, if the registry agent confirms it) underlie oxygen-isotope thermometry of carbonates
  formed in water, and one number: the measured or evaluated change of the calcite–water ¹⁸O/¹⁶O
  fractionation per kelvin near ocean temperatures (from an evaluated calibration). If no source is added,
  leave the box out (three boxes) and say so in your note; do not substitute the tables subject.
- **Argon** (P2): molar mass (E).
- **Oxygen isotopologues** (C2, optional): ¹⁶O<sub>2</sub> constants (E), the ¹⁸O nuclide mass and a measured or
  evaluated equilibrium for ¹⁶O<sub>2</sub> + ¹⁸O<sub>2</sub> ⇌ 2 ¹⁶O¹⁸O (N); drop C2 if not found.
- **A halogen-lamp temperature** (P4, optional, N, `materials`); otherwise state a chosen temperature.
- **Constants:** `constants.k_B`, `N_A`, `h`, `c`, `m_u`; `standards.p_standard`.

**Missing, probably.** A value you need that is not there is proposed in your note with its source and
added to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s263-…}` from `compute/ch26/ch26_03.py`. Values earlier
chapters printed are recomputed from the registry in your own script and asserted. In matplotlib labels write
°, ⇌, ¹, ² and subscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use (in Chapter 26)

- **Exponentials of energy differences** (outline). e<sup>−(*a*−*b*)</sup> = e<sup>−*a*</sup>/e<sup>−*b*</sup>, so
  moving the zero of energy multiplies every Boltzmann factor by the same number and cancels from any ratio
  of populations, but not from *K* when products and reactants have different lowest levels; that
  difference is Δ*E*<sub>0</sub>, and it stays as one factor e<sup>−Δ*E*<sub>0</sub>/*RT*</sup>. One to three sentences
  where *K* is assembled.
- **Ratios of partition functions** (outline). A product of powers, ∏*x*<sub>B</sub><sup>*ν*<sub>B</sub></sup>, with
  negative *ν*<sub>B</sub> for reactants, is products over reactants (5.1's Math note on the sum over species,
  cite; 8.2's Math note on splitting powers, cite); applied to *q* = *q*<sub>T</sub>*q*<sub>R</sub>*q*<sub>V</sub>*q*<sub>E</sub>
  it splits *K* into one factor per motion, which is how the isotope exchange is read. One to three
  sentences.
- **The Helmholtz energy's derivative with respect to volume**, *p* = −(∂*A*/∂*V*)<sub>*T*</sub>: a partial
  derivative with *T* held fixed (26.1's Math note in this chapter covers the idea; cite 2.5 once, no new
  note), and the derivative of ln *V* (only *q*<sub>T</sub> depends on *V*).
- **The derivative of ln *K* with respect to *T***, for the van 't Hoff slope: d ln *T*<sup>*n*</sup>/d*T* =
  *n*/*T* (26.2 explains it in this chapter; cite in a clause) and d(1/*T*)/d*T* = −1/*T*<sup>2</sup>.

## 7. References to imitate for form, not content

`book/src/ch08_01.tex` and `ch08_02.tex` (*K* from Δ<sub>r</sub>*G*°, the van 't Hoff equation, Figure 8.2),
`book/src/ch08_04.tex` (an equilibrium composition from *K*), `book/src/ch05_03.tex` (*G*<sub>m</sub>° of a gas),
`book/src/ch19_01.tex` (*D*<sub>0</sub> from 0 K formation enthalpies), their practice and solution files, and
`book/compute/ch08/ch08_02.py`, `book/compute/ch19/ch19_01.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch26_03.tex` | replace the placeholder; starts `\section{Equilibrium constants from partition functions}\label{sec-ch26-equilibrium}` (numbers as 26.3) |
| `SB/src/ch26_03_practice.tex` | `\practicegroup{sec-ch26-equilibrium}`, then `\practiceitem{prc-ch26-equ-…}{…}` and `\challengeitem{chl-ch26-equ-…}{…}` |
| `SB/src/ch26_03_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch26/ch26_03.py` | every number; writes `SB/compute/out/ch26_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch26_03_*` |
| `work/ch26/26-03/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P26.n and C26.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). Write **4–8 Practice items
and 1–3 Challenges**, each with a full worked solution whose last line is a one-line answer, `\answer{…}`
(`spec/formatting.md` §10, 2026-11-15). The macro may not be defined in SB yet: then end each solution with
a line "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `equ-`: `eq-ch26-equ-…`, `fig-ch26-equ-…`, `tab-ch26-equ-…`,
`ex-ch26-equ-…`, `der-ch26-equ-…`, `prc-ch26-equ-…`, `chl-ch26-equ-…`. `\val` keys start with `s263-`.
Number *A* = −*k*<sub>B</sub>*T* ln *Q* (`eq-ch26-equ-A`), the standard molar Gibbs energy from *q*
(`eq-ch26-equ-Gm`), the equilibrium constant from partition functions (`eq-ch26-equ-K`, the one Chapter 27
relies on), and the van 't Hoff slope from it (`eq-ch26-equ-vth`); the chapter reader and Chapter 27 may
cite them. Do not edit the chapter file `SB/src/ch26.tex`, the opener stub, the placeholders, Chapters 0–25,
the style files or the build scripts; if you need a new command, ask in your note. The box environments are
`derivation`, `example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`),
`lookback` and `mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the
axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`; copy
`tools/axe/audit_all.js` to `SB/audit_s263.js` and set its `FILTER` line there to
`/^(Ch26\.S3|Ch26|Ch26\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s263/html/index.html SB\audit_s263.js SB\axe_s263.json`;
read the result file; remove `axe.min.js` afterward. Pass: 0 violations, no page wider than 320 px. The
`static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it,
and never stop a server you did not start. Run `python -I tools/column_gaps.py sandboxes/s263/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text
height short because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s263/src/ch26_03.tex`
and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write and
Edit tools. If the print build stops at `\chaptersummary` with "perhaps a missing \item", your section lacks
its `\keyidea`. The *K* formula and the iodine chain are long: set them as aligned lines so they reflow at
320 px; check that MathML reads ∏, the exponent *ν*<sub>B</sub>, *q*<sub>m</sub>°/*N*<sub>A</sub>, ⇌ and the isotope labels
(HD, D<sub>2</sub>; ¹⁶O¹⁸O as `${}^{16}\mathrm{O}{}^{18}\mathrm{O}$`) sensibly. Wait for every build to finish
before reporting. Render every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: *G*<sub>m</sub>° from *q*, *K* from partition functions). In this
order:

- **Lead, as text.** After the entry (§11): the Helmholtz energy is −*k*<sub>B</sub>*T* ln *Q*, the Gibbs
  energy follows, and through Δ<sub>r</sub>*G*° = −*RT* ln *K* the equilibrium constant becomes a ratio of
  standard molar partition functions times one Boltzmann factor of the difference in the lowest energies;
  iodine's dissociation shows the parts at work, and the isotope exchange shows a reaction whose *K* is set
  by counting, not by bonds.
- **The Helmholtz energy and everything that follows, as text.** "The Helmholtz energy is −*k*<sub>B</sub>*T*
  times the logarithm of the partition function, and its derivatives give the pressure and the entropy."
  *A* = *U* − *TS* (5.1, cite) with 26.2's *S* and 26.1's *U* (cite) gives *A* = −*k*<sub>B</sub>*T* ln *Q*
  (`eq-ch26-equ-A`). *p* = −(∂*A*/∂*V*)<sub>*T*</sub>: only *q*<sub>T</sub> = *V*/*Λ*<sup>3</sup> (25.3, cite) depends
  on *V*, so *p* = *Nk*<sub>B</sub>*T*/*V*, the ideal gas law recovered (the check of the subsection; one
  sentence on why: the molecules' states in the box are all that the walls feel). *H* = *U* + *pV* and
  *G* = *A* + *pV* = −*k*<sub>B</sub>*T* ln *Q* + *Nk*<sub>B</sub>*T*; with *Q* = *q*<sup>*N*</sup>/*N*! and Stirling,
  *G* = −*Nk*<sub>B</sub>*T* ln(*q*/*N*). Keep this to the lines it needs; it is the floor for the next steps.
- **The standard molar Gibbs energy of a gas, as text.** *G*<sub>m</sub>°(*T*) −
  *H*<sub>m</sub>°(0) = −*RT* ln(*q*<sub>m</sub>°/*N*<sub>A</sub>) (`eq-ch26-equ-Gm`), with the **standard molar
  partition function** (`\term`) *q*<sub>m</sub>° = *q*/*n* at *p*° (only the translational factor changes with
  pressure, through *V*<sub>m</sub> = *RT*/*p*). This is 5.3's *G*<sub>m</sub>° (Eq. 5.27, cite) now with a value:
  the *RT* ln(*p*/*p*°) of Eq. 5.27 is the pressure dependence of *q*<sub>T</sub> (one sentence). The reference
  *H*<sub>m</sub>°(0): the energy of the molecule's lowest level, which carries its zero-point energy (25.2's
  promise, delivered, §2). Check for **CO** at two temperatures against the tabulated Gibbs-energy function
  (`janaf_gibbs_table`), with the conversion between references said where it happens; the agreement in
  the last printed figure or the difference in J K⁻¹ mol⁻¹. One sentence on use: with such functions for
  every species, *K* of any gas reaction follows at any tabulated temperature (the next subsection makes it
  explicit). No claim about how the tables are compiled (§1 change 3).
- **K from partition functions, as text with the Math notes.** Insert *G*<sub>m</sub>° of each species into
  Δ<sub>r</sub>*G*° = Σ*ν*<sub>B</sub>*G*<sub>m</sub>°(B) and *K* = exp(−Δ<sub>r</sub>*G*°/*RT*) (8.1, Eq. 8.4, cite):
  *K* = ∏<sub>B</sub>(*q*<sub>B,m</sub>°/*N*<sub>A</sub>)<sup>*ν*<sub>B</sub></sup> e<sup>−Δ*E*<sub>0</sub>/*RT*</sup>
  (`eq-ch26-equ-K`), with Δ*E*<sub>0</sub> = Σ*ν*<sub>B</sub>*H*<sub>m</sub>°(B, 0) = Δ<sub>r</sub>*H*°(0) (§4). The two
  Math notes of §6. For a dissociation, Δ*E*<sub>0</sub> = *N*<sub>A</sub>*D*<sub>0</sub> (19.1, cite; Eq. 19.3 with the
  zero-point energy in words), which is why *D*<sub>0</sub> and not *D*<sub>e</sub> belongs here (P6). Read the
  formula: each factor is a count of states per molecule, the exponential is the energy cost, and *K*
  balances the two, which is Δ<sub>r</sub>*G*° = Δ<sub>r</sub>*H*° − *T*Δ<sub>r</sub>*S*° (5.1) seen as states against
  energy. Limiting cases: *T* → 0, *K* → 0 for an endothermic dissociation; high *T*, the count wins.
- **Iodine falls apart, as text with Figure 1 and the Worked example.** The atoms bring translation (a
  factor per atom) and their electronic degeneracy (the ²P<sub>3/2</sub> ground level and the excited
  ²P<sub>1/2</sub>, from 25.2, cite, upright term labels); the molecule brings rotation (*σ* = 2) and a
  vibration with a low *Θ*<sub>V</sub> (25.2's I<sub>2</sub>, cite), and its electronic ground state is single;
  *D*<sub>0</sub> sets the temperature scale. The harmonic *q*<sub>V</sub> is an approximation for I<sub>2</sub> at
  high temperature (many levels filled, the anharmonicity of 22.3 visible); the script gives the size of
  the correction with the stored *ω*<sub>e</sub>*x*<sub>e</sub> (a sum over levels up to the dissociation limit,
  or the first-order correction), said in one sentence, kept or dropped as the comparison warrants.
- **Figure 1** (`fig-ch26-equ-iodine`, matplotlib, computed): ln *K* (or log<sub>10</sub> *K*, said which) of
  I<sub>2</sub>(g) ⇌ 2I(g) against 1/*T*, computed from partition functions as a line, with tabulated JANAF
  points (§5 pitfall), over the range of the table above iodine's boiling point. Message: spectra and a
  dissociation energy predict the equilibrium constant over the whole range. If a historical measurement is
  in the registry (iodine in a heated bulb), add it as a third marker, said "measured". CSV.
- a **Worked example** (`ex-ch26-equ-iodine`): "What is *K* for I<sub>2</sub>(g) ⇌ 2I(g) at a stated high
  temperature, computed from molecular data, and what fraction of the iodine is dissociated at a stated
  total pressure?" Method in a sentence; the four factors (translation from the masses; rotation of
  I<sub>2</sub>; its vibration; the atoms' electronic factor) and Δ*E*<sub>0</sub>; *K* against the tabulated
  value; the fraction dissociated from *K* and the pressure by the route of Section 8.4 (cite; the quadratic
  solved, not approximated, unless the approximation is stated with its condition). What the student would
  ask: why the atoms win at high temperature although the bond costs energy (two particles have far more
  translational states than one). *Your turn:* the same at a second temperature, and the Δ<sub>r</sub>*H*°
  implied by the two values through Eq. 8.8 (cite), answers in brackets from the script.
- **Isotopes trade places, as text with Figure 2, the Quick example and the misconception.** For
  H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD no bond is broken and the electronic structure is the same; *K* is the product
  of a symmetry factor *σ*(H<sub>2</sub>)*σ*(D<sub>2</sub>)/*σ*(HD)<sup>2</sup> = 4 (25.3, cite), mass factors of
  translation and rotation, a vibrational factor near 1 at room temperature, and the Boltzmann factor of
  Δ*E*<sub>0</sub>, which is the zero-point energies (two HD against one H<sub>2</sub> and one D<sub>2</sub>; the
  harmonic part nearly cancels, so the anharmonic terms matter, said once). At room temperature *K* falls
  below 4; compare with the measured value (§5). As *T* rises the zero-point term fades and the mass
  factors of all motions together approach 1 (§1 change 2), so *K* approaches 4.
- a **Quick example**: the limit *K* → 4 from the symmetry numbers alone, as the value reached when the
  mass factors cancel and Δ*E*<sub>0</sub>/*RT* → 0, in three or four lines. Keep it whole (never split).
- **Figure 2** (`fig-ch26-equ-exchange`, matplotlib, computed): the contributions to ln *K* of the isotope
  exchange against temperature, from about room temperature to a few thousand kelvin (chosen): ln 4 (a
  constant line), the translational and rotational mass terms, the vibrational term, the zero-point term
  −Δ*E*<sub>0</sub>/*RT*, and their sum, with the measured point(s). Message: the zero-point term fades as *T*
  rises, and ln *K* approaches ln 4. Labels next to the lines; at most five lines. CSV.
- a **Common misconception** worded as the wrong idea: "A common reading of an isotope exchange such as
  H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD is that it must have *K* = 1, because it breaks no bond and the bonds are the
  same on both sides." Reply: *K* counts states as well as energies; HD, with no symmetry number, has twice
  the rotational states of each homonuclear molecule, which alone gives 4, and the zero-point energies tilt
  it below 4 at room temperature (the script's value and the measured one). The chapter varies its openers:
  26.1 "It is tempting to think …", 26.2 "Some students expect …", 26.3 "A common reading of …". Place it
  after Figure 2's discussion, not adjacent to the Quick example (text between them).
- **K and temperature again, as text.** The slope of ln *K* in 1/*T* from Eq. `eq-ch26-equ-K`:
  d ln *K*/d*T* = Δ*E*<sub>0</sub>/*RT*<sup>2</sup> + Σ*ν*<sub>B</sub> d ln *q*<sub>B,m</sub>°/d*T*, and the second term is the
  thermal energy and *pV* of each species over *RT*<sup>2</sup> (25.4's ⟨*ε*⟩, cite), so the sum is
  Δ<sub>r</sub>*H*°/*RT*<sup>2</sup>, the van 't Hoff equation of Section 8.2 (Eq. 8.7, cite) derived from the
  molecules (`eq-ch26-equ-vth`). One numerical check on iodine: Δ<sub>r</sub>*H*° at one temperature from the
  slope of Figure 1 against Δ*E*<sub>0</sub> plus the thermal terms. Then the In practice box, which turns this
  slope into a use; no summary after it.
- an **In practice** box ("Isotopes as a thermometer" or a better title; about 150 words), only with the
  registry source of §5: isotope-exchange constants such as that of the subsection on HD differ from their
  symmetry-number value by a zero-point term that shrinks as *T* rises, so a mineral that formed in
  equilibrium with water records the temperature in its isotope ratio; one number from the script (the
  change of the fractionation per kelvin, from the stored calibration, said "measured" or "evaluated" as the
  source states), and one hedged clause on what such a thermometer has told about past oceans, only as the
  source states it. No new calculation of an oxygen-isotope *K* (C2 is atmospheric O<sub>2</sub>, a different
  exchange); keep it a reading of the section's ideas. Text between it and the misconception (the
  temperature subsection is).

Box count: Worked example, Quick example, Common misconception, In practice (four); never two of a type
adjacent, and no two boxes back to back without text between. No A look back (Chapter 26's is in 26.2). **No
forward pointer is needed**; at most one, to 27.1 ("the same formula, applied to an activated complex, gives a
rate constant, Section 27.1"), delivered by its target.

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example:
*p* = *Nk*<sub>B</sub>*T*/*V* from *A* = −*k*<sub>B</sub>*T* ln *Q* with *Q* = *q*<sup>*N*</sup>/*N*! (Math skill:
which factor depends on *V*); *G*<sub>m</sub>°(*T*) − *H*<sub>m</sub>°(0) of argon at 298.15 K from *q*, against the
tabulated function if held; *K* for Cl<sub>2</sub> ⇌ 2Cl at a stated flame temperature, including the chlorine
atom's excited fine-structure level (25.2), and the fraction of chlorine present as atoms at 1 bar (flames
and chlorination); the fraction of I<sub>2</sub> dissociated in a halogen lamp at a stated temperature and
pressure (the registry's or a chosen value, said so); *K* for H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD at a stated
temperature from the factors of the text; how ln *K* of a dissociation changes when *D*<sub>0</sub> is replaced
by *D*<sub>e</sub>, and why only *D*<sub>0</sub> is right (the zero-point energy of 19.1); the effect on *K* of
I<sub>2</sub> dissociation of leaving out the atoms' electronic degeneracy. **Challenges** (1–3): C1 Δ<sub>r</sub>*H*°
and Δ<sub>r</sub>*S*° of I<sub>2</sub> dissociation from the temperature dependence of the computed *K* (8.2's
route), compared with the tables; C2 the equilibrium ¹⁶O¹⁸O fraction of an isotopically mixed oxygen sample
(atmospheric isotope chemistry) by the same reasoning as HD, with O<sub>2</sub>'s triplet ground state the same
for all three (drop C2 if the registry lacks the data, §5). Vary contexts (flames and lamps, the atmosphere,
isotope chemistry, the laboratory). Avoid rate constants and isotope effects on rates (27.1, 27.2). Each with
a full worked solution whose numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: ln *K* of I<sub>2</sub> dissociation
against 1/*T* with sliders for *D*<sub>0</sub> and *ν̃*, and the isotope-exchange factors with a temperature
slider (Figures 1 and 2 are their static equivalents).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and
put long qualifications after it rather than between subject and verb or verb and object; short fronted
phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Part I measured equilibrium constants and tabulated Gibbs energies; can *K* be computed
  instead from what a spectrum and a dissociation energy say about the molecules, at any temperature?
- **Answer:** The Helmholtz energy is −*k*<sub>B</sub>*T* ln *Q*, so the standard molar Gibbs energy of a gas
  follows from *q*; inserted into Δ<sub>r</sub>*G*° = −*RT* ln *K*, it makes *K* a ratio of standard molar
  partition functions times e<sup>−Δ*E*<sub>0</sub>/*RT*</sup>, which reproduces the tabulated *K* of iodine's
  dissociation over a wide range and explains why an isotope exchange that breaks no bond has *K* near 4.
- **Steps** (one per subsection):
  1. The Helmholtz energy and everything that follows (*A*, *p*, *H*, *G*).
  2. The standard molar Gibbs energy of a gas (*q*<sub>m</sub>°, CO checked).
  3. *K* from partition functions (the formula, Δ*E*<sub>0</sub>, the Math notes).
  4. Iodine falls apart (Figure 1, the Worked example).
  5. Isotopes trade places (Figure 2, the Quick example, the misconception).
  6. *K* and temperature again (the van 't Hoff slope from the molecules; the In practice).
- **Entry: the result first** (the section structure's). Iodine vapor heated in a sealed quartz bulb turns
  partly into atoms, and the fraction at a stated temperature and pressure follows from three numbers of its
  spectrum and its dissociation energy, in agreement with the tables (both from the script). Keep any
  history (who heated iodine in a bulb, and when) only with a registry source; otherwise describe the
  experiment without names. By the end of the first page the reader knows that the section turns partition
  functions into *K* and tests it on iodine. The other Chapter 26 entries differ: 26.1 opens with a puzzle
  (why a sample's energy is sharp), 26.2 with a striking result (argon's tabulated entropy from its mass).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20; Part IV from `book/src`)

Cite by label; never teach again; never reuse an earlier worked example.

- **5.1** (`sec-ch05-gibbs`): *A* = *U* − *TS* (`eq-ch05-gib-a`, term Helmholtz energy, Legendre transform),
  *G* = *H* − *TS* (`eq-ch05-gib-g`), Eq. 5.11 (`eq-ch05-gib-rg`) and its Math note on the signs of
  stoichiometric numbers; Example 5.1 is lime from limestone.
- **5.3** (`sec-ch05-gtp`): Eq. 5.27 (`eq-ch05-gtp-ideal`, term standard molar Gibbs energy), the
  Gibbs–Helmholtz equation (`eq-ch05-gtp-gh`, Derivation 5.3); Example 5.3 is the ammonia synthesis at
  converter temperature.
- **8.1** (`sec-ch08-constant`): Eq. 8.2 (`eq-ch08-rgk-drg`, written with *Q*), Eq. 8.3 (`eq-ch08-rgk-q`),
  Eq. 8.4 (`eq-ch08-rgk-k`); Table 8.1 (*K* against Δ<sub>r</sub>*G*°); Math note "the exponential and the natural
  logarithm undo each other"; Example 8.1 is N<sub>2</sub>O<sub>4</sub>.
- **8.2** (`sec-ch08-shifting`): Eq. 8.6 (`eq-ch08-shf-qp`), the van 't Hoff equation (`eq-ch08-shf-vth`,
  term) and its integrated form (`eq-ch08-shf-vthint`), Figure 8.2 (ammonia), the Math note on the chain rule
  with *u* = 1/*T*; Example 8.2 is the brown gas in a sealed tube.
- **8.4** (`sec-ch08-compositions`): equilibrium compositions from *K* (the route for the fraction
  dissociated).
- **19.1** (`sec-ch19-pairbond`): dissociation energy and well depth (terms), Eq. 19.3 (`eq-ch19-pai-de`,
  *D*<sub>e</sub> = *D*<sub>0</sub> + *E*<sub>0</sub>, with *E*<sub>0</sub> the zero-point energy), *D*<sub>0</sub> of H<sub>2</sub> from 0 K
  formation enthalpies, Figure 19.1; Example 19.1 is HF's well.
- **15.3** (`sec-ch15-oscillator`): reduced mass (`eq-ch15-osc-mu`), Eq. 15.10 (`eq-ch15-osc-energy`), Table
  15.3 (`tab-ch15-osc-molecules`, iodine's small step, H<sub>2</sub> and D<sub>2</sub> zero-point energies); the
  H<sub>2</sub>/D<sub>2</sub> comparison and its misconception (same force constant, lower zero-point energy for
  D<sub>2</sub>); Example 15.3 is HCl.
- **16.3, 18.4** (`sec-ch16-rotor`, `sec-ch18-terms`): the rotor and *I* = *μr*<sub>e</sub><sup>2</sup>
  (`eq-ch16-rot-inertia`); term symbols, *J* and 2*J* + 1.
- **22.3** (`sec-ch22-vibration`): anharmonicity, *x*<sub>e</sub>, the Morse potential (terms); the measured
  levels crowd below a harmonic ladder.
- **23.1** (`sec-ch23-transitions`): iodine's B ← X band in its Franck–Condon Worked example (not yours).
- **10.3, 10.4** (`sec-ch10-sequence`, `sec-ch10-arrhenius`): *K*<sub>c</sub> and *K* with *c*°; Eq. 10.22.

Molecules and data already used elsewhere: iodine's vibrational step (15.3), its B ← X band (23.1), its
*q*<sub>V</sub> at room temperature (25.2, parallel); H<sub>2</sub> and D<sub>2</sub> zero-point energies (15.3);
*D*<sub>0</sub>(H<sub>2</sub>) (19.1); N<sub>2</sub>O<sub>4</sub> and ammonia equilibria (Chapter 8). Nothing on *K* from
partition functions, on iodine's dissociation equilibrium or on isotope-exchange equilibria exists before
Part V.
