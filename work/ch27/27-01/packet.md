# Section packet: 27.1 Rate constants from partition functions

Part V wave (Chapters 26–27), built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–24 are
merged and edited (Parts I–IV are complete in draft). Part V (Chapters 25–27) is being packeted and
written in parallel, so no Part V section exists in `book/` yet. You work only in your sandbox
`sandboxes/s271/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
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

- **Section:** 27.1 *Rate constants from partition functions*, Chapter 27 *Transition-state theory*, the
  first of two sections. It keeps the promise of Section 11.1, which stated the Eyring equation
  "without derivation", and lays the floor for the chapter's "Why it matters" (deuterium slows a reaction
  through the quantum states of the activated complex), which 27.2 delivers.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 words on the lead and the entry; 550 on the activated complex as a
  molecule with Figure 1; 450 on the motion over the pass with its Math note; 600 on the rate constant with
  the Derivation and the transmission coefficient; 550 on two atoms; 800 on the steric factor counted with
  Table 1 and the Worked example; 400 on the Eyring equation derived; 200 on the misconception; 150 on A
  look back.
- **Outline row, verbatim** (`outline/part5_statmech.md`, draft 0.2, approved by the editor-in-chief on
  2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 27.1 | Rate constants from partition functions | 5 | The activated complex of Section 11.1 in quasi-equilibrium with the reactants; *K*<sup>‡</sup> from partition functions (Section 26.3); motion along the reaction coordinate as a very loose vibration or a translation over the top, giving the factor *k*<sub>B</sub>*T*/*h*; derivation of *k* = *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup>; the transmission coefficient; two atoms: collision theory (Eq. 11.3) recovered; the steric factor as a ratio of partition functions, estimated by counting and compared with Table 11.1; the thermodynamic form, Eq. 11.5, now derived | The limit of a vibrational partition function for a very low frequency |

- **Section structure** (`outline/part5_sections.md`, approved): Key idea "Treating the activated complex
  as being in equilibrium with the reactants, with motion along the reaction coordinate crossing the top at
  a rate set by *k*<sub>B</sub>*T*/*h*, makes a rate constant a ratio of partition functions." Entry (result
  first): for two atoms that react on contact, the partition-function formula gives back, term for term, the
  collision-theory rate constant of Section 11.1; for molecules it gives the steric factor that collision
  theory could only measure. Six subsections, kept in this order (§10). The Key idea may be reworded (at most
  about 30 words), not changed in substance.
- **What this packet changes in the section structure, and why.** (1) **What *K*<sup>‡</sup> means is fixed
  here** (§4): *K*<sup>‡</sup> is the equilibrium constant of the complex with the factor of its motion along
  the reaction coordinate taken out, so that *k* = *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup> holds as the outline
  writes it; the full constant is written (*k*<sub>B</sub>*T*/*hν*<sup>‡</sup>)*K*<sup>‡</sup>, with no second symbol.
  (2) **No standard concentration in this section.** For a bimolecular gas reaction, *K*<sup>‡</sup> is written
  with partition functions per unit volume, so it carries the unit of a volume per molecule and *k* comes out
  in cm³ molecule⁻¹ s⁻¹, as in Section 11.1; the standard concentration and Δ<sup>‡</sup>*G*° belong to 27.2.
  The thermodynamic form, Eq. 11.5, is derived for the first-order case, where *K*<sup>‡</sup> is a pure number
  and no standard state enters (Section 11.1 said so). (3) **The counting estimates use real numbers.** The
  steric factors come from the stored rotational constants of the reactants and a stated, sourced (or
  stated as assumed) geometry of the complex, not from generic per-mode values; and the comparison with
  Table 11.1 prints what the script gives, including a reaction where counting misses by more than a factor
  of ten, if it does, with its likely reason in one hedged clause (an electronic factor, a loose complex, the
  uncertainty of the measured *A*).
- **Titles.** Under the revised rule 4 (2026-11-15) standard names stay ("transition-state theory",
  "activated complex", "transmission coefficient", "Eyring equation", "steric factor"). The section title
  was kept in the outline's title check (Atkins 18C.1 reads "The Eyring equation"). From memory (the style
  checker checks), Atkins 18C.1 has subsections "The formulation of the equation", "The rate of decay of the
  activated complex", "The concentration of the activated complex" and "The rate constant", and Atkins 18C.2
  "Thermodynamic aspects"; do not use those as headings. The working titles below are better.
- **Chapter idea.** The opener stub is the orchestrator's and the chapter editor writes both fields; do not
  edit `SB/src/ch27_opener.tex`. The outline's idea ("replacing hydrogen by deuterium in a C–H bond can slow
  a reaction several-fold without changing the electronic structure at all; only a theory that counts the
  quantum states of the activated complex explains it") is 27.2's to deliver; you build the theory and do
  not compute an isotope effect.

## 2. Neighbors

**After this section (Chapter 27):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 27.2 | Entropy of activation and isotope effects | 4 | Δ<sup>‡</sup>*S* read as a ratio of state counts; bimolecular reactions: the standard concentration in Δ<sup>‡</sup>*G*° and *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT* in the gas (the unimolecular case of Section 11.1 cited); primary kinetic isotope effects from zero-point energies and their upper limit at room temperature; secondary effects in a sentence; tunneling (Section 15.2) as a transmission coefficient above 1; where transition-state theory fails (recrossing, κ below 1, nonequilibrium reactant populations); the temperature dependence of an isotope effect compared with a measured case | Ratio of two exponentials; d ln *k*/d*T* applied to the Eyring equation |

27.2 is written at the same time and is a placeholder in SB. Its planned Key idea (not final): the entropy
of activation counts the states the reactants lose in forming the complex, and the zero-point energies in
the same partition functions make bonds to hydrogen break several times faster than bonds to deuterium.
**27.2 builds on your *k* = *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup> and your transmission coefficient**: it adds
the standard concentration, reads Δ<sup>‡</sup>*S* as a count, takes the ratio *K*<sup>‡</sup>(H)/*K*<sup>‡</sup>(D), and
treats *κ* above and below 1 (tunneling, recrossing). It cannot cite your equations (parallel writing); it
restates the formula in a clause and cites this section. So: define *κ* properly and say in one sentence
that it is close to 1 for most reactions and that 27.2 deals with the exceptions only if you need the
pointer (§10).

**Before this section (Chapters 25–26, written at the same time; placeholders in SB).** 26.3
(`sec-ch26-equilibrium`) owns *K* = ∏(*q*<sub>B,m</sub>°/*N*<sub>A</sub>)<sup>*ν*<sub>B</sub></sup> e<sup>−Δ*E*<sub>0</sub>/*RT*</sup>
and the term standard molar partition function; you write *K*<sup>‡</sup> "exactly as in Section 26.3"
(restate the structure in a clause: a ratio of partition functions of the complex and the reactants times
the Boltzmann factor of the difference in their lowest energies), but with partition functions per unit
volume (§1 change 2). 25.2 owns *q*<sub>V</sub> = 1/(1 − e<sup>−*Θ*<sub>V</sub>/*T*</sup>) and the zero of energy at
*v* = 0; 25.3 owns *q*<sub>T</sub> = *V*/*Λ*<sup>3</sup>, *q*<sub>R</sub> and *σ*. Restate each formula you use in a
clause, citing the section.

**Who owns what in Part V.** All nine sections are written in parallel, each in its own sandbox. Cite the
others only by section label, never their equations, figures, tables, boxes or `\val` keys. The owners in
this table are the same in all five Chapter 26–27 packets.

| Topic | Owner |
| --- | --- |
| Configurations and weights over energy levels; the ratio argument for the Boltzmann distribution; *β* as the name of 1/*k*<sub>B</sub>*T*; terms Boltzmann distribution, configuration, weight, most probable configuration | 25.1 (`sec-ch25-boltzmann`) |
| Definition of *q*, its reading as the effective number of states, its limits; the zero of energy; electronic and vibrational partition functions; *Θ*<sub>V</sub>; the two-level system (a halogen atom's fine-structure doublet) | 25.2 (`sec-ch25-partition`) |
| Factorization of *q*; *q*<sub>T</sub> and the thermal wavelength *Λ*; *q*<sub>T</sub>/*N*; *q*<sub>R</sub>, *Θ*<sub>R</sub>, the symmetry number *σ*; ortho- and para-hydrogen; the Maxwell–Boltzmann distribution derived (a Challenge) | 25.3 (`sec-ch25-transrot`) |
| ⟨*ε*⟩ = −d ln *q*/d*β*; equipartition as a limit (term *equipartition theorem*); molecular heat capacities of gases, hydrogen's anomaly, the Schottky peak | 25.4 (`sec-ch25-energy`) |
| Ensembles, *Q*, *U* = −∂ln *Q*/∂*β*, energy fluctuations, *Q* = *q*<sup>*N*</sup> and *q*<sup>*N*</sup>/*N*!, the statistical route to *B*(*T*); terms ensemble, canonical ensemble, canonical partition function | 26.1 (`sec-ch26-canonical`) |
| *S* from *Q*; the Sackur–Tetrode equation; rotational and vibrational entropies; statistical against calorimetric entropy; terms statistical entropy, Sackur–Tetrode equation | 26.2 (`sec-ch26-entropy`) |
| *A*, *p*, *H* and *G* from *Q*; *G*<sub>m</sub>° from *q*; *K* from partition functions; Δ*E*<sub>0</sub>; the iodine and isotope-exchange cases; term standard molar partition function | 26.3 (`sec-ch26-equilibrium`) |
| **Derivation of the Eyring equation; *K*<sup>‡</sup>; the transmission coefficient *κ*; the steric factor as a ratio of partition functions; terms transition-state theory, transmission coefficient** | **27.1** (`sec-ch27-rates`) |
| Δ<sup>‡</sup>*S* as a count; the standard concentration in transition-state theory; *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*; primary and secondary isotope effects; the limits of transition-state theory; terms primary isotope effect, secondary isotope effect | 27.2 (`sec-ch27-activation`) |

So in this section: the theory and its two tests (two atoms, the steric factor), and Eq. 11.5 for a
first-order step. No standard concentration and no Δ<sup>‡</sup>*G*° (27.2); no entropy of activation read as a
count (27.2; you may name Δ<sup>‡</sup>*S* in the Eq. 11.5 subsection only as 11.1 did); no isotope effect, no
tunneling, no recrossing beyond the definition of *κ* and one sentence (27.2). Section 11.1 owns collision
theory, *A*<sub>coll</sub>, the steric factor *P* and its measured values, the Eyring equation as a statement,
*E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT* for a first-order reaction and the activated-complex misconception about
intermediates: cite, never repeat.

**Part V's shared examples, so that no calculation is done twice.** 25.1: a few molecules sharing a few
quanta. 25.2: a halogen atom's electronic partition function, *q*<sub>V</sub> of N<sub>2</sub> and I<sub>2</sub>. 25.3:
*q*<sub>T</sub> and *q*<sub>R</sub> of N<sub>2</sub> in room air, helium at its boiling point, para-hydrogen. 25.4:
*C*<sub>*V*,m</sub> of N<sub>2</sub>. 26.1: argon's energy spread, *B*(*T*). 26.2: argon, N<sub>2</sub>, CO and ice. 26.3:
CO's and N<sub>2</sub>'s Gibbs functions, I<sub>2</sub> ⇌ 2I, H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD. **27.1: two atoms (a stated
atom pair, symbolically and with one number), the steric factors of Table 11.1's three reactions by counting
(Table 1; one in the Worked example, a second in Your turn), *k*<sub>B</sub>*T*/*h* at two temperatures (P1),
F + H<sub>2</sub> with a complex geometry (C2).** 27.2: OH + CH<sub>4</sub>'s Δ<sup>‡</sup>*S*, a C–H/C–D isotope effect,
OH + CD<sub>4</sub>, sucrose's activation parameters read as a count. Section 11.1's Example (F + CH<sub>4</sub>'s
*A*<sub>coll</sub>) and Your turn (F + H<sub>2</sub>) are its own: recompute their numbers in your script with 11.1's
keys and assert them; do not redo their steps in the text.

**Chapter-wide rules for Chapters 26 and 27** (all five packets carry them):

- **Units.** Energies per molecule in J (or in units of *k*<sub>B</sub>*T*), molar energies in kJ mol⁻¹; entropies
  in J K⁻¹ mol⁻¹; wavenumbers in cm⁻¹; temperatures in K; pressures in bar; rate constants of bimolecular gas
  reactions in cm³ molecule⁻¹ s⁻¹ (as Section 11.1) with L mol⁻¹ s⁻¹ beside them where a standard
  concentration enters (27.2), first-order rate constants in s⁻¹.
- **Characteristic temperatures, one convention for Part V** (the Chapter 25 packets'): *Θ*<sub>V</sub> = *hcν̃*<sub>e</sub>/*k*<sub>B</sub>
  from the harmonic wavenumber and *Θ*<sub>R</sub> = *hcB̃*<sub>e</sub>/*k*<sub>B</sub> from the equilibrium rotational constant, both from
  `diatomic_constants_X_huber_herzberg` (harmonic oscillator and rigid rotor as models), said once; the anharmonic and
  distortion corrections are named in a clause where a comparison with tabulated data needs them. `\Theta_\mathrm{V}`, as 13.3 writes *Θ*<sub>E</sub>.
  The populations equation of Section 22.1 is Eq. 22.3 (`eq-ch22-lig-pop`); Eq. 22.1 is the Beer–Lambert law.
- **Part III–IV conventions.** Constants in the text at four figures; more digits only inside a chain that
  needs them, said where it happens. Four-digit numbers ungrouped (2500, not 2,500; thousands commas in prose
  from 10,000 up). Never a `\val` key whose value has a thousands comma inside `\SI` or `\num`: write
  `\val{key}~\si{unit}`, and run `python -I tools/si_comma_check.py SB` before your final builds.
- **Heat is written in words** wherever *q* means a partition function; the reaction quotient, if it
  appears, is *Q*<sub>r</sub>.
- **Measured, computed by our script, or computed elsewhere:** text and captions say which. Evaluated rate
  constants (JPL, IUPAC) are "measured (evaluated)" as Section 11.1 wrote them; a published
  activated-complex geometry or frequency is "computed" by its source (say "a published quantum-chemical
  calculation").
- **One evaluation per reaction.** Section 11.1 kept every number for OH + CH<sub>4</sub> and the fluorine
  reactions from the JPL evaluation, while Section 10.4 used IUPAC for OH + CH<sub>4</sub>; compare with Table
  11.1, so use JPL, as 11.1 did, and say so once.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9.
- **History** (names, dates, "first") only with a checked source in the registry's `history` section.
- **Proportion.** The editor-in-chief removed an overgrown In practice box and a figure from Part III: keep
  boxes short, and let every figure do one job.

## 3. Prerequisites the reader brings

Part II: the Arrhenius equation and *E*<sub>a</sub> = *RT*<sup>2</sup> d ln *k*/d*T* (10.4, Eqs. 10.18 and 10.20);
elementary bimolecular steps and the rate in number densities (10.1, 10.5); collision theory, *v*<sub>rel</sub>,
the reduced mass of a pair, *σ* = π*d*<sub>AB</sub><sup>2</sup>, *E*<sub>min</sub>, *k* = *σv*<sub>rel</sub> exp(−*E*<sub>min</sub>/*RT*)
(Eq. 11.3), the steric factor *P* and Table 11.1 (F + CH<sub>4</sub>, F + H<sub>2</sub>, OH + CH<sub>4</sub>), the
potential-energy surface, reaction coordinate and activated complex of Figure 11.2, the Eyring equation
(Eq. 11.5) and its *H*–*S* form (Eq. 11.6), *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT* for a first-order reaction in
solution, *k*<sub>B</sub>*T*/*h* at 298 K and its inverse, sucrose (11.1); the order-of-magnitude Math note (11.1,
from 0.3). Part I: *K* = exp(−Δ<sub>r</sub>*G*°/*RT*) (8.1). Part III: box levels (15.1), the oscillator (15.3),
the rotor and *I* = *μr*<sup>2</sup> (16.3). Chapter 0: e<sup>*x*</sup> ≈ 1 + *x* (0.3, Eq. 0.9). Part V (parallel):
*q*<sub>V</sub> (25.2), *q*<sub>T</sub>, *Λ*, *q*<sub>R</sub>, *σ* (25.3), *K* from partition functions (26.3).

## 4. Notation (`spec/notation.md`)

**Listed:** *k* rate constant, *E*<sub>a</sub>, *A* pre-exponential factor (§4); Δ<sup>‡</sup>*G*, Δ<sup>‡</sup>*H*,
Δ<sup>‡</sup>*S* (§4, Δ<sup>‡</sup> as the activation subscript of §1); *k*<sub>B</sub>, *h*, *N*<sub>A</sub>, *R* (§2); *μ*
reduced mass (§5); *q*, *Q*, *β*, *g*<sub>*i*</sub>, *Θ*<sub>R</sub>, *Θ*<sub>V</sub> (§7); *ν* frequency, *ν̃* wavenumber
(§5, §6). From Section 11.1 (not in notation.md, used as 11.1 does): *σ* the collision cross-section,
*d*<sub>AB</sub>, *v*<sub>rel</sub>, *E*<sub>min</sub>, *P* the steric factor, *A*<sub>coll</sub>.

**Decision 8 of the outline (approved 2026-11-15), as used here:**

- ***K*<sup>‡</sup>**: the equilibrium constant of the activated complex with the factor of its motion along the
  reaction coordinate taken out (§1 change 1). Say so in one sentence where it is defined; for a bimolecular
  gas reaction it is written with partition functions per unit volume and has the unit of a volume per
  molecule (§1 change 2).
- ***κ***: the transmission coefficient, the fraction of complexes reaching the top that go on to products
  (`\term` transmission coefficient). *κ* is the thermal conductivity in Chapter 12 and the decay constant
  of a wavefunction in a barrier in Section 15.2 (Eq. 15.5); neither appears here.
- ***β*** = 1/*k*<sub>B</sub>*T*; *ε*<sub>*i*</sub> molecular levels; *Λ* (25.3's).

**Not in notation.md; use these forms and list them in your note:**

- ***ν*<sup>‡</sup>** for the frequency of the very loose vibration along the reaction coordinate, which cancels.
  (The rate of crossing is *ν*<sup>‡</sup> times the number of complexes in a vibration-based argument.)
- **Δ<sup>‡</sup>*E*<sub>0</sub>** for the molar energy of the complex's lowest level above the reactants' lowest
  levels (zero-point energies included), the activation counterpart of 26.3's Δ*E*<sub>0</sub>; it plays the
  part of 11.1's *E*<sub>min</sub>, and you say how the two relate (they are close, not identical; the
  difference is the zero-point energies and the factors of *T* in front, one clause).
- ***q*<sup>‡</sup>** for the partition function of the complex without the reaction-coordinate factor, and
  ***r*<sup>‡</sup>** for the distance between the two atoms in a diatomic complex (two atoms subsection).
- Partition functions per unit volume as *q*/*V* (written out, no new symbol).

**Collisions:**

- ***σ***: the **collision cross-section** of Sections 1.2 and 11.1 (Eq. 1.16) appears in this section, so the
  **symmetry number is written in words** throughout ("the symmetry number of H<sub>2</sub>, 2"), as the section
  structure requires. Never *σ* for both.
- ***v***: *v*<sub>rel</sub> is the relative speed of 11.1; write the lowest vibrational level in words, not as
  *v* = 0, and no rate of reaction *v* in this section.
- ***A***: the pre-exponential factor only (no Helmholtz energy; 26.3's *A* does not appear).
- ***p***: pressure only; Challenge C1 needs a momentum along the reaction coordinate: define a local symbol
  inside the Challenge or write it in words.
- ***E*<sub>0</sub>**: do not use alone (zero-point energy in 15.3 and 19.1); only inside Δ<sup>‡</sup>*E*<sub>0</sub>.
- ***P***: the steric factor (11.1), never a probability.
- ***K*** and ***K*<sup>‡</sup>**: *K* dimensionless, *K*<sup>‡</sup> as defined above.

**Terms** (`\term` once each): transition-state theory (named in Section 11.1 but not marked as a term
there; checked 2026-11-15, so the index's defining place is here), transmission coefficient. Do not `\term`
activated complex, reaction coordinate, potential-energy surface, collision theory, steric factor, Eyring
equation, Gibbs energy, enthalpy and entropy of activation (11.1), partition function (25.2), symmetry number
(25.3), standard molar partition function (26.3).

## 5. Registry values (`SB/registry/data.json`)

The Part V values are being added now by a registry agent: read **in full**
`work/ch25/registry_values.md` (it covers all of Part V) and its numbers check
`work/ch25/flags_registry.json` as soon as it exists and **before you finalize any number**; every finding
concerns every section, so decide in your script how to handle any that touch you and say so in your note.
Earlier notes: the Chapter 11 registry notes for the kinetics entries, `work/ch19/registry_values.md`,
`work/ch21/registry_values.md`. No values are copied into this packet; the data you need:

- **Table 11.1's reactions** (Worked example, Your turn, Table 1): `kinetics.F_CH4`, `kinetics.F_H2`,
  `kinetics.OH_CH4` (the JPL entries, `arrhenius_jpl`), `kinetics.collision_parameters` (the diameters 11.1
  used, the F and OH estimates included). Recompute 11.1's *A*<sub>coll</sub> and *P* with its keys and rounding
  (`book/compute/ch11/ch11_01.py`) and assert them.
- **Rotational constants of the reactants:** H<sub>2</sub> (`diatomic_constants_X_huber_herzberg`, E), CH<sub>4</sub>
  (`rotational_constants_cccbdb`, E), OH (N, Huber–Herzberg; check), and their symmetry numbers (25.3's rule,
  from the point groups of 21.1). Electronic degeneracies: the F atom's ground ²P<sub>3/2</sub> and excited
  ²P<sub>1/2</sub> levels (N, NIST ASD, if the registry adds the halogen levels for 25.2), OH's ground ²Π
  levels (N), and the complexes' (doublets, stated from the source or as assumed).
- **An activated-complex geometry and frequencies** for F + H<sub>2</sub> (or H + H<sub>2</sub>) from a published
  calculation (N, for the Worked example if you use a geometry, P2 and C2). If none is added, the counting
  estimate uses stated assumptions (a linear or bent complex, bond lengths stated as assumed, the stiff
  modes in their lowest level), and C2 is replaced by another challenge (§10).
- **Two atoms** (the subsection's number): a reaction of two atoms is rare at a barrier; use the formula
  symbolically, and give one number for a stated pair (for example the collision-theory and TST rate
  constants of a pair with a chosen *r*<sup>‡</sup> equal to the pair diameter), said as chosen. No data needed
  beyond masses.
- **Temperatures** (P1): body temperature (`materials.human_body`, E), a combustion temperature (the
  `diesel_engine` or a flame entry, E or N).
- **History** (A look back): Eyring 1935 and Evans and Polanyi 1935 (N). Only with a checked source;
  otherwise leave the box out.
- **Constants:** `constants.k_B`, `N_A`, `h`, `m_u`, `c`.

**Missing, probably.** A value you need that is not there is proposed in your note with its source and added
to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s271-…}` from `compute/ch27/ch27_01.py`. Values earlier chapters
printed are recomputed from the registry in your own script and asserted. In matplotlib labels write ‡, ν,
subscripts and superscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use (in Chapter 27)

- **The limit of a vibrational partition function for a very low frequency** (outline). *q*<sub>V</sub> =
  1/(1 − e<sup>−*x*</sup>) with *x* = *hν*/*k*<sub>B</sub>*T* (25.2, cite); for *x* ≪ 1, e<sup>−*x*</sup> ≈ 1 − *x*
  (Eq. 0.9 with *x* replaced by −*x*, cite), so 1 − e<sup>−*x*</sup> ≈ *x* and *q*<sub>V</sub> ≈ *k*<sub>B</sub>*T*/*hν*.
  Read it: a ladder whose steps are far below *k*<sub>B</sub>*T* has about *k*<sub>B</sub>*T*/*hν* rungs within reach.
  Check the condition with one number (a loose mode of a stated low wavenumber at room temperature).
- **Canceling factors in a ratio of partition functions** (for the two-atom case; not in the outline's
  column, but the Math skill of P3): write each factor with its powers of *m*, *T* and *h* and cancel
  like terms; *m*<sub>A</sub> + *m*<sub>B</sub> in the complex's translation against *m*<sub>A</sub>*m*<sub>B</sub> in the
  reactants' leaves the reduced mass. One or two sentences, in the flow.
- **Order-of-magnitude estimates** for the steric factor: cite 11.1's Math note (from 0.3) in a clause; no
  new note.
- **The logarithm of the Eyring equation**, if you need it for Eq. 11.5's form: ln(e<sup>−*a*</sup>) = −*a*;
  11.1's Math note covered it in Chapter 11; Chapter 27 needs at most one sentence (27.2 explains
  d ln *k*/d*T* in this chapter).

## 7. References to imitate for form, not content

`book/src/ch11_01.tex` (collision theory, Example 11.1, Table 11.1, Derivation 11.1 for a careful count,
the Eyring statement and its *H*–*S* form), `book/src/ch10_04.tex` (*E*<sub>a</sub> from d ln *k*/d*T*),
`book/src/ch15_03.tex` (an oscillator's levels), their practice and solution files, and
`book/compute/ch11/ch11_01.py`. For the TikZ figure, the pipeline in `spec/figures_and_accessibility.md` §1 and
an existing TikZ source in `book/figures/src/` (for example `ch16_02_cross.tex`) for form. The voice comes
from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch27_01.tex` | replace the placeholder; starts `\section{Rate constants from partition functions}\label{sec-ch27-rates}` (numbers as 27.1) |
| `SB/src/ch27_01_practice.tex` | `\practicegroup{sec-ch27-rates}`, then `\practiceitem{prc-ch27-rat-…}{…}` and `\challengeitem{chl-ch27-rat-…}{…}` |
| `SB/src/ch27_01_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch27/ch27_01.py` | every number; writes `SB/compute/out/ch27_01.tex`, Table 1, CSV |
| `SB/figures/` | figures named `ch27_01_*`; the TikZ source in `SB/figures/src/` |
| `work/ch27/27-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P27.n and C27.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). Write **4–8 Practice items and
1–3 Challenges**, each with a full worked solution whose last line is a one-line answer, `\answer{…}`
(`spec/formatting.md` §10, 2026-11-15). The macro may not be defined in SB yet: then end each solution with a
line "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `rat-`: `eq-ch27-rat-…`, `fig-ch27-rat-…`, `tab-ch27-rat-…`,
`ex-ch27-rat-…`, `der-ch27-rat-…`, `prc-ch27-rat-…`, `chl-ch27-rat-…`. `\val` keys start with `s271-`. Number
*K*<sup>‡</sup> in partition functions (`eq-ch27-rat-Kdag`), the low-frequency limit (`eq-ch27-rat-loose`), the
rate constant *k* = *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup> (`eq-ch27-rat-tst`), the two-atom result
(`eq-ch27-rat-atoms`) and the steric factor as a ratio (`eq-ch27-rat-steric`); the chapter reader and the
chapter editor may cite them. Do not edit the chapter file `SB/src/ch27.tex`, the opener stub, the
placeholders, Chapters 0–26, the style files or the build scripts; if you need a new command, ask in your
note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no
code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`; copy
`tools/axe/audit_all.js` to `SB/audit_s271.js` and set its `FILTER` line there to
`/^(Ch27\.S1|Ch27|Ch27\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s271/html/index.html SB\audit_s271.js SB\axe_s271.json`;
read the result file; remove `axe.min.js` afterward. Pass: 0 violations, no page wider than 320 px. The
`static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and
never stop a server you did not start. Run `python -I tools/column_gaps.py sandboxes/s271/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text height
short because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s271/src/ch27_01.tex` and
meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write and Edit
tools. If the print build stops at `\chaptersummary` with "perhaps a missing \item", your section lacks its
`\keyidea` (Chapter 27 has two sections; both are needed for a clean chapter summary, but your own suffices
for the build). The two-atom chain and the TST formula are long: set them as aligned lines so they reflow at
320 px; check that MathML reads ‡ as a superscript, *k*<sub>B</sub>*T*/*h* and the partition functions per
volume sensibly. Table 1 needs a marked header row, at most six columns, quantity-calculus headings and
right-aligned numeric cells in HTML. The TikZ figure is built with the pipeline of
`spec/figures_and_accessibility.md` §1 (XeLaTeX and dvisvgm for the SVG, text kept as text) and **flagged for
human review** in your note. Wait for every build to finish before reporting. Render every figure and look at
it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the section
introduces quantitative relations: the TST rate constant, the steric factor as a ratio). In this order:

- **Lead, as text.** After the entry (§11): **transition-state theory** (`\term`) treats the activated
  complex of Section 11.1 as a molecule in equilibrium with the reactants, except for its one motion over the
  pass, which crosses the top at a rate fixed by *k*<sub>B</sub>*T*/*h*; the rate constant is therefore
  *k*<sub>B</sub>*T*/*h* times a ratio of partition functions, which reproduces collision theory for two atoms,
  explains the steric factor for molecules, and yields the Eyring equation that Section 11.1 stated.
- **The activated complex as a molecule, as text with Figure 1.** "Transition-state theory treats the
  activated complex as a molecule in equilibrium with the reactants, except for one motion that carries it
  over the pass." Recall the saddle point of Figure 11.2 (cite) in a clause; the complex has translation,
  rotation and vibrations like a molecule, but along the reaction coordinate (cite 11.1's term) its energy is
  a maximum, so that one "vibration" has no restoring force. The assumption of quasi-equilibrium stated plainly
  (complexes formed from reactants are as numerous as if they were in equilibrium with them, even though they
  are being drained toward products; hedge the justification in one clause). *K*<sup>‡</sup> from partition
  functions as in 26.3 (cite), per unit volume, with Δ<sup>‡</sup>*E*<sub>0</sub> (`eq-ch27-rat-Kdag`), and the
  meaning of the ‡ (§4).
- **Figure 1** (`fig-ch27-rat-pass`, TikZ schematic, flagged for review): the potential energy along the
  reaction coordinate (as 11.1's Figure 11.2b, cite, but drawn new), with the reactants' lowest level in the
  valley and, at the top, a short ladder of horizontal lines for the complex's vibrations across the pass,
  and a double arrow along the path at the top marked as the motion over the pass; Δ<sup>‡</sup>*E*<sub>0</sub> marked
  between the lowest levels, not between the bottoms. Message: one vibration of the complex is the motion over
  the top, and the barrier that counts is measured between lowest levels. No invented numbers on the axes;
  alt text and long description (literal Unicode).
- **The motion over the pass, as text with the Math note.** Treated as a vibration of very low frequency
  *ν*<sup>‡</sup>, the reaction-coordinate factor of the complex's partition function is *k*<sub>B</sub>*T*/*hν*<sup>‡</sup>
  (the Math note of §6; `eq-ch27-rat-loose`). Each complex that moves forward along that coordinate crosses
  the top at a rate of about *ν*<sup>‡</sup>, so the frequency cancels and leaves *k*<sub>B</sub>*T*/*h*, a rate common
  to every reaction at a given temperature (11.1 printed its value at 298 K; recompute and assert). A second
  route, treating the top as a short box crossed by a free translation at the mean one-way speed, gives the
  same factor (C1; name it in a clause only).
- **The rate constant, as text with the Derivation.** Rate = (rate of crossing) × (number density of
  complexes), so *k* = *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup> (`eq-ch27-rat-tst`). The **transmission
  coefficient** (`\term`) *κ*: the fraction of complexes reaching the top that continue to products; it is
  set to 1 unless something sends complexes back (recrossing) or lets them through below the top
  (tunneling), both for 27.2 (one sentence; this may be the section's one forward pointer, delivered by
  27.2). Units: for A + B the rate constant comes out in cm³ molecule⁻¹ s⁻¹, as in 11.1 (§1 change 2).
- a **Derivation** (`der-ch27-rat-tst`, "The rate constant from the activated complex"): assumptions first
  (quasi-equilibrium, a separable reaction coordinate, no recrossing until *κ* is added, molecules in their
  ground electronic state unless stated); the equilibrium of A + B with the complex in number densities; the
  reaction-coordinate factor taken out with the low-frequency limit; the crossing rate; the cancellation;
  *κ* added. Dimension check: *K*<sup>‡</sup> in volume per molecule times s⁻¹ gives cm³ molecule⁻¹ s⁻¹.
  Skippable. Do not restate its steps in the paragraph before or after it (`spec/voice_textbook.md` §6 item 5).
- **Two atoms: collision theory again, as text.** For A + B → AB<sup>‡</sup>, a diatomic complex whose one
  vibration is the reaction coordinate, the complex has only translation (total mass) and rotation
  (*I*<sup>‡</sup> = *μ*(*r*<sup>‡</sup>)<sup>2</sup>, 16.3, cite), the atoms only translation; the masses cancel to the
  reduced mass (the Math note of §6), and *k* = π(*r*<sup>‡</sup>)<sup>2</sup>(8*k*<sub>B</sub>*T*/π*μ*)<sup>1/2</sup>
  e<sup>−Δ<sup>‡</sup>*E*<sub>0</sub>/*RT*</sup> (`eq-ch27-rat-atoms`), which is Eq. 11.3 (cite) with *σ* =
  π(*r*<sup>‡</sup>)<sup>2</sup> and *v*<sub>rel</sub> of Eq. 11.1 (cite), term for term. The entry's promise is kept
  here. One number for the stated pair (§5). Electronic degeneracies, if any, multiply the result (one
  clause). The symmetry number in words if identical atoms are mentioned (§4).
- **Molecules: the steric factor counted, as text with Table 1 and the Worked example.** For molecules, the
  reactants' free rotations become vibrations of the complex (bends) when the two join; each exchange of a
  rotation for a stiff vibration multiplies *K*<sup>‡</sup>, against the two-atom formula, by roughly
  *q*<sub>V</sub>/*q*<sub>R</sub> per degree of freedom, a number below 1, and the product is the steric factor
  (`eq-ch27-rat-steric`). Use the stored rotational constants of the reactants (per degree of freedom, from
  25.3's *q*<sub>R</sub>, cite) and stiff modes with *q*<sub>V</sub> ≈ 1 unless the registry gives frequencies (§1
  change 3); state the counting rule for a linear and a nonlinear complex and which degrees are exchanged.
  Compare with Table 11.1 (cite) by order of magnitude (11.1's Math note). Read the result: the steric factor
  is the count of orientations lost, which is why an attacker that must itself be oriented (OH) loses more
  than an atom (F), as 11.1 suggested in words (cite), now in numbers.
- a **Worked example** (`ex-ch27-rat-steric`): "How large is the steric factor of a reaction of Table 11.1,
  estimated by counting the rotational states lost and the vibrational states gained, and how does it compare
  with the measured one?" Choose the reaction whose complex the registry describes best (F + H<sub>2</sub> if a
  geometry is held; otherwise OH + CH<sub>4</sub>, the reaction with the smallest measured *P*). Method in a
  sentence; the degrees of freedom before and after; the per-degree factors from the script; the product;
  the measured *P* from 11.1 (recomputed and asserted). What the student would ask: why the estimate is only an
  order of magnitude (stiff modes are not fully frozen, the complex's geometry is uncertain, the measured *A*
  has its own uncertainty, 11.1's range). *Your turn:* a second reaction of the table, answer in brackets
  from the script.
- **Table 1** (`tab-ch27-rat-steric`): for the three reactions of Table 11.1, the rotational degrees of
  freedom exchanged, the counting estimate of *P*, and the measured *P* (from 11.1, recomputed). Finding-first
  caption: counting states gets the order of magnitude of the steric factor (or what the script shows,
  §1 change 3). Three rows; five or six columns.
- **The Eyring equation, derived, as text.** For a first-order step (a unimolecular rearrangement, or a
  reaction in solution treated as 11.1 did), *K*<sup>‡</sup> is a pure number, and writing it as
  exp(−Δ<sup>‡</sup>*G*/*RT*), the form of *K* = exp(−Δ<sub>r</sub>*G*°/*RT*) of 8.1 (cite), gives Eq. 11.5
  (cite) with *κ* = 1, the equation Section 11.1 stated without derivation (keep the promise in one clause).
  The *H*–*S* split of Eq. 11.6 then follows as in 11.1 (cite, do not repeat). One sentence that for a
  bimolecular reaction a standard concentration enters, which 27.2 treats (no pointer needed if 27.2 is
  already pointed to above; never two pointers).
- a **Common misconception** worded as the wrong idea: "Some students read *k*<sub>B</sub>*T*/*h* as a vibrational
  frequency of the activated complex, so that a stiffer complex would cross faster." Reply: the frequency
  *ν*<sup>‡</sup> of the loose motion cancels; *k*<sub>B</sub>*T*/*h* is the same for every reaction at a given
  temperature and depends on nothing but *T*; the properties of the complex enter only through *K*<sup>‡</sup>.
  The chapter varies its openers: 27.1 "Some students read …", 27.2 "It is tempting to think …". Place it
  after the Eyring subsection or after the motion over the pass, never adjacent to the Derivation.
- an **A look back** (Chapter 27's only one): Eyring's paper and Evans and Polanyi's of 1935, which built the
  theory at the same time from the potential-energy surface, about 150 words, text only, **only if the
  registry history entries exist with checked sources**; otherwise leave the box out and say so. Tell what the
  episode teaches (that a rate could be computed from the properties of one configuration, which needed both
  the quantum counting of Part V and the potential-energy surfaces of 11.1), not biographies. Place it at the
  end of the section or after the two-atom subsection, never adjacent to another box.

Box count: Derivation, Worked example, Common misconception, A look back (optional): four at most; never two
of a type adjacent and never two boxes back to back without text between. No Quick example and no In practice
unless a box above is dropped. **Forward pointer:** at most one, to 27.2, delivered there (recrossing and
tunneling as values of *κ*, or the standard concentration). No other.

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example:
*k*<sub>B</sub>*T*/*h* at body temperature and at a stated combustion temperature, and the time scale it implies
(biology, engines); the translational and rotational partition functions per unit volume of a linear
activated complex from a stated geometry (the registry's F–H–H or a stated one, said so); (Math skill) show
that for two atoms the TST rate constant reduces to Eq. 11.3 by canceling factors, and identify *σ*; the
steric-factor estimate for a reaction of two nonlinear molecules (an atmospheric radical reaction with a
stated count), and why it is smaller; how *k* changes if *κ* is a stated fraction below 1; a first-order
rate constant from a given Δ<sup>‡</sup>*G* at two temperatures, with Δ<sup>‡</sup>*G* taken as constant (an
enzyme-catalyzed step in the context of Section 11.2; not sucrose, which is 11.1's and 27.2's); the
frequency of a loose mode below which the limit *k*<sub>B</sub>*T*/*hν* is good to a stated percentage at room
temperature. **Challenges** (1–3): C1 derive *k*<sub>B</sub>*T*/*h* by treating the top of the pass as a short
one-dimensional box (Section 15.1) of length *δ* crossed at the mean one-way speed (*k*<sub>B</sub>*T*/2π*m*)<sup>1/2</sup>
(both stated in the item, local symbols defined there), showing that *δ* and *m* cancel; C2 compare the TST
and collision-theory rate constants for F + H<sub>2</sub> with a stated activated-complex geometry and
frequencies (the registry's published values) and the measured value of Section 11.1 (drop or replace C2 if
no geometry is held, §5); optionally C3 the effect of the electronic degeneracies of F and of the complex on
the F + H<sub>2</sub> estimate. Vary contexts (atmosphere, combustion, biology). Avoid isotope effects, entropies
of activation read as counts, and the standard concentration (27.2). Each with a full worked solution whose
numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: a counting calculator in which the
reader picks the reactants' shapes and the complex's geometry and sees the steric factor, with Table 11.1's
values marked (Table 1 and the Worked example are its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put
long qualifications after it rather than between subject and verb or verb and object; short fronted phrases
and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Section 11.1 stated that the Gibbs energy of the activated complex fixes the rate constant and
  measured steric factors it could not explain; where do *k*<sub>B</sub>*T*/*h* and the steric factor come from?
- **Answer:** Treat the activated complex as a molecule in equilibrium with the reactants, with one vibration
  replaced by the motion over the pass; that motion contributes *k*<sub>B</sub>*T*/*hν*<sup>‡</sup> to the partition
  function and crosses at *ν*<sup>‡</sup>, so *k* = *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup>; for two atoms this is
  collision theory term for term, for molecules the rotations lost on forming the complex give the steric
  factor, and writing *K*<sup>‡</sup> as a Gibbs energy gives the Eyring equation.
- **Steps** (one per subsection):
  1. The activated complex as a molecule (*K*<sup>‡</sup>, Figure 1).
  2. The motion over the pass (the low-frequency limit, *k*<sub>B</sub>*T*/*h*).
  3. The rate constant (the Derivation, *κ*).
  4. Two atoms: collision theory again (Eq. 11.3 recovered).
  5. Molecules: the steric factor counted (Table 1, the Worked example).
  6. The Eyring equation, derived (Eq. 11.5; the misconception).
- **Entry: the result first** (the section structure's). For two atoms the formula of this section returns
  Eq. 11.3 term for term, and for molecules it returns the steric factors of Table 11.1 that collision theory
  could only measure (an order-of-magnitude comparison from the script, in words that match it). By the end of
  the first page the reader knows that the section derives one formula and tests it twice. The other Chapter
  27 entry differs: 27.2 opens with a striking application (a deuterated drug that lasts longer in the body).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20; Part IV from `book/src`)

Cite by label; never teach again; never reuse an earlier worked example.

- **11.1** (`sec-ch11-collisions`): Eq. 11.1 (`eq-ch11-cls-vrel`, *v*<sub>rel</sub> with the reduced mass of the
  pair), Eq. 11.2 (`eq-ch11-cls-frac`), Eq. 11.3 (`eq-ch11-cls-coll`), Eq. 11.4 (`eq-ch11-cls-steric`, *P*),
  Eq. 11.5 (`eq-ch11-cls-eyring`, "which this section states without derivation"), Eq. 11.6
  (`eq-ch11-cls-eyringhs`); Table 11.1 (`tab-ch11-cls-steric`, F + CH<sub>4</sub>, F + H<sub>2</sub>, OH + CH<sub>4</sub>, JPL
  values, F and OH diameters estimated); Figure 11.2 (`fig-ch11-cls-surface`, contour map and profile of a model
  surface); Derivation 11.1 (`der-ch11-cls-fraction`); Example 11.1 (`ex-ch11-cls-fch4`, F + CH<sub>4</sub>'s
  *A*<sub>coll</sub>, Your turn F + H<sub>2</sub>); *E*<sub>a</sub> = *E*<sub>min</sub> + ½*RT* (`chl-ch11-cls-halfrt`); the
  name transition-state theory without `\term`; *k*<sub>B</sub>*T*/*h* at 298 K and *h*/*k*<sub>B</sub>*T*; the
  misconception "Some students picture the activated complex as a short-lived intermediate" (not repeated);
  terms collision theory, steric factor, potential-energy surface, reaction coordinate, activated complex,
  Eyring equation, Gibbs energy, enthalpy and entropy of activation; *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT* for a
  first-order reaction in solution; sucrose's activation parameters (Quick example).
- **10.4, 10.5** (`sec-ch10-arrhenius`, `sec-ch10-mechanisms`): Eqs. 10.18, 10.20 (`eq-ch10-arr-arrhenius`,
  `eq-ch10-arr-ea`), the energy profile (term), Figure 10.7 (OH + CH<sub>4</sub> on IUPAC values); elementary
  bimolecular steps (terms).
- **1.2** (`sec-ch01-speeds`): *σ* = π*d*<sup>2</sup> (`eq-ch01-spd-sigma`, term collision cross-section),
  the mean speed (`eq-ch01-spd-vmean`).
- **8.1** (`sec-ch08-constant`): Eq. 8.4 (`eq-ch08-rgk-k`).
- **15.1, 15.3, 16.3** (`sec-ch15-box`, `sec-ch15-oscillator`, `sec-ch16-rotor`): box levels (Eq. 15.1), the
  oscillator, *I* = *μr*<sub>e</sub><sup>2</sup> (`eq-ch16-rot-inertia`).
- **21.1** (`sec-ch21-pointgroups`): point groups, the rotations that 25.3 counts for symmetry numbers.
- **0.3** (`sec-ch00-estimates`): Eq. 0.9 (`eq-ch00-est-exp`), order-of-magnitude estimates (term).

Molecules and data already used elsewhere: Table 11.1's three reactions with their *A*<sub>coll</sub> and *P* (11.1);
F + CH<sub>4</sub> and F + H<sub>2</sub> collision numbers (Example 11.1); OH + CH<sub>4</sub>'s Arrhenius plot (10.4, IUPAC);
*k*<sub>B</sub>*T*/*h* at 298 K (11.1). Nothing on partition functions of activated complexes, *K*<sup>‡</sup>, the
transmission coefficient or the derivation of Eq. 11.5 exists before Part V.
