# Section packet: 26.2 Statistical entropy

Part V wave (Chapters 26–27), built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–24 are
merged and edited (Parts I–IV are complete in draft). Part V (Chapters 25–27) is being packeted and
written in parallel, so no Part V section exists in `book/` yet. You work only in your sandbox
`sandboxes/s262/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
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

- **Section:** 26.2 *Statistical entropy*, Chapter 26 *Thermodynamics from molecular properties*, the
  second of three sections. **It delivers the first half of the chapter's "Why it matters"**: the entropy
  of a gas computed from molecular properties agrees with the calorimetric entropy of Chapter 4, and where
  it does not (CO, ice), the difference is the residual entropy of Section 4.4.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 words on the lead and the entry; 550 on entropy from the partition
  function with its Math note; 650 on the Sackur–Tetrode equation with its Math note and the Worked
  example; 500 on rotation and vibration with Table 1, the Quick example and the misconception; 650 on two
  routes to the same entropy with Figure 1; 300 on mixing as a count; 200 on A look back.
- **Outline row, verbatim** (`outline/part5_statmech.md`, draft 0.2, approved by the editor-in-chief on
  2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 26.2 | Statistical entropy | 4 | Entropy from *Q*; the Sackur–Tetrode equation and the standard molar entropies of the noble gases; rotational and vibrational contributions and the entropy of N<sub>2</sub> against tabulated values; statistical and calorimetric entropies compared, and the residual entropies of CO and ice (Section 4.4) as their difference; the entropy of mixing (Section 7.2) seen as a count; the Trouton exceptions of Section 4.2 in numbers. *U* and *C*<sub>*V*</sub> are cited from Section 25.4, not derived again | Logarithms of products and powers; derivatives of ln *T*<sup>*n*</sup> with respect to temperature |

- **Section structure** (`outline/part5_sections.md`, approved): Key idea "The entropy of an ideal gas
  follows from its partition function alone, and for most gases it agrees with the calorimetric entropy
  of Chapter 4; where it is larger, as for CO and ice, the difference is the residual entropy the crystal
  kept." Entry (striking result): the standard molar entropy of argon in the CODATA tables can be
  reproduced, to the figures printed there, from nothing but its mass and the temperature (agreement from
  the script). Five subsections, kept in this order (§10). The Key idea may be reworded (at most about 30
  words), not changed in substance.
- **What this packet changes in the section structure, and why.** (1) **Tabulated entropies of CO and
  H<sub>2</sub>O gas are themselves statistical.** The CODATA *S*° of CO and of water vapor is computed
  from spectroscopic constants (Section 4.4 says so for water: "anchored to the entropy of the vapor
  computed from molecular properties"). Your statistical value must therefore *agree* with the tabulated
  one, and the residual entropy appears only against a **calorimetric** value, which is a separate datum
  (Clayton and Giauque, 1932, for CO; Giauque and Stout, 1936, for ice, already in the registry as the
  difference). Never call a tabulated gas entropy "calorimetric". (2) **Figure 1 shows calorimetric bars
  only where the registry holds a calorimetric value.** For gases without one, the figure compares the
  statistical value with the tabulated one, says so in the caption, or leaves the gas out; it does not
  invent a "calorimetric" bar. (3) **The CO difference is printed as the data give it.** Whether the
  measured excess for CO equals *R* ln 2 or falls short of it is for the registry to decide; the text
  prints both numbers and says "close to" or "somewhat below" accordingly (a crystal partly ordered before
  the molecules lock in would keep less than *R* ln 2; one clause, hedged). (4) The Trouton practice item
  treats hydrogen through translation only, said so (§10).
- **Titles.** Under the revised rule 4 (2026-11-15) standard names stay ("Sackur–Tetrode equation",
  "residual entropy", "entropy of mixing"). The title "Statistical entropy" was checked (no commercial
  title found). From memory (the style checker checks), Atkins 13E has "The statistical entropy" and
  "The entropy of a monatomic perfect gas" (British "perfect"), and Engel & Reid 15 has "Entropy" and
  "Residual Entropy"; do not use those as headings. The working titles below are better.
- **Chapter idea.** The opener stub is the orchestrator's and the chapter editor writes both fields; do
  not edit `SB/src/ch26_opener.tex`. You deliver its first half in numbers (argon, N<sub>2</sub>, CO, ice)
  without quoting the opener.

## 2. Neighbors

**Around this section (Chapter 26):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 26.1 | The canonical ensemble | 4 | Ensembles in words; the canonical ensemble and its partition function *Q*; *U* = −∂ln *Q*/∂*β*; why the energy of a macroscopic sample is sharp (relative fluctuations falling as *N*<sup>−1/2</sup>); *Q* = *q*<sup>*N*</sup> for distinguishable and *q*<sup>*N*</sup>/*N*! for indistinguishable independent molecules (indistinguishability from Section 18.3); interacting molecules in principle: the second virial coefficient from the intermolecular potential (Section 1.3), one paragraph and a challenge | Stirling's approximation (again, briefly); the logarithm of a power; a partial derivative with the volume held fixed |
| 26.3 | Equilibrium constants from partition functions | 5 | *A* = −*k*<sub>B</sub>*T* ln *Q*; pressure, enthalpy and Gibbs energy from *Q*; the standard molar Gibbs energy from *q* (Section 5.3's *G*<sub>m</sub>° now computed) checked against tables; *K* from standard molar partition functions and the difference in ground-state energies, Δ*E*<sub>0</sub> from *D*<sub>0</sub> (Section 19.1); worked cases: the dissociation of I<sub>2</sub> and the isotope exchange H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD (symmetry numbers and zero-point energies); why *K* changes with *T* as the van 't Hoff equation (Section 8.2) says | Exponentials of energy differences; ratios of partition functions |

26.1 and 26.3 are written at the same time and are placeholders in SB. Planned Key ideas (not final):
26.1, a sample at fixed temperature has a canonical partition function *Q*, *U* = −(∂ln *Q*/∂*β*)<sub>*V*</sub>,
and for independent identical molecules *Q* = *q*<sup>*N*</sup>/*N*!; 26.3, the equilibrium constant of a gas
reaction is a ratio of standard molar partition functions times the Boltzmann factor of the difference in
ground-state energies. **You build on 26.1**: restate *Q* = Σ e<sup>−*βE*<sub>*i*</sub></sup>,
*U* = −∂ln *Q*/∂*β* and *Q* = *q*<sup>*N*</sup>/*N*! in a clause each and cite 26.1. **26.1's misconception
points to you** (its one forward pointer): without the *N*!, ln *Q* of two joined samples of one gas
exceeds twice that of either, and "the entropy of Section 26.2 contains *k*<sub>B</sub> ln *Q*". Deliver it:
your *S* = *U*/*T* + *k*<sub>B</sub> ln *Q* and your mixing subsection, where one sentence notes that two
samples of the *same* gas gain nothing (the *N*! sees to it; cite 26.1). 26.3 uses your entropy only in
words; it derives *G* from *A*, not from your *S*.

From Chapter 25 (parallel, placeholders): 25.3 owns *q*<sub>T</sub> = *V*/*Λ*<sup>3</sup>, *Λ* =
*h*/(2π*mk*<sub>B</sub>*T*)<sup>1/2</sup>, *q*<sub>T</sub>/*N* for helium and hydrogen at their boiling points
(the link to Trouton's exceptions, in states per molecule, not in entropies), *q*<sub>R</sub> = *T*/*σΘ*<sub>R</sub>
and *σ*; 25.2 owns *q*<sub>V</sub> and *Θ*<sub>V</sub>, *q*<sub>E</sub> as the ground degeneracy; 25.4 owns
*U* and *C*<sub>*V*</sub> of each motion. Restate each formula you use in a clause, citing the section.

**Who owns what in Part V.** All nine sections are written in parallel, each in its own sandbox. Cite
the others only by section label, never their equations, figures, tables, boxes or `\val` keys. The
owners in this table are the same in all five Chapter 26–27 packets.

| Topic | Owner |
| --- | --- |
| Configurations and weights over energy levels; the ratio argument for the Boltzmann distribution; *β* as the name of 1/*k*<sub>B</sub>*T*; terms Boltzmann distribution, configuration, weight, most probable configuration | 25.1 (`sec-ch25-boltzmann`) |
| Definition of *q*, its reading as the effective number of states, its limits; the zero of energy; electronic and vibrational partition functions; *Θ*<sub>V</sub>; the two-level system (a halogen atom's fine-structure doublet) | 25.2 (`sec-ch25-partition`) |
| Factorization of *q*; *q*<sub>T</sub> and the thermal wavelength *Λ*; *q*<sub>T</sub>/*N*; *q*<sub>R</sub>, *Θ*<sub>R</sub>, the symmetry number *σ*; ortho- and para-hydrogen; the Maxwell–Boltzmann distribution derived (a Challenge) | 25.3 (`sec-ch25-transrot`) |
| ⟨*ε*⟩ = −d ln *q*/d*β*; equipartition as a limit (term *equipartition theorem*); molecular heat capacities of gases, hydrogen's anomaly, the Schottky peak | 25.4 (`sec-ch25-energy`) |
| Ensembles, *Q*, *U* = −∂ln *Q*/∂*β*, energy fluctuations, *Q* = *q*<sup>*N*</sup> and *q*<sup>*N*</sup>/*N*!, the statistical route to *B*(*T*); terms ensemble, canonical ensemble, canonical partition function | 26.1 (`sec-ch26-canonical`) |
| ***S* from *Q*; the Sackur–Tetrode equation; rotational and vibrational entropies; statistical against calorimetric entropy; terms statistical entropy, Sackur–Tetrode equation** | **26.2** (`sec-ch26-entropy`) |
| *A*, *p*, *H* and *G* from *Q*; *G*<sub>m</sub>° from *q*; *K* from partition functions; Δ*E*<sub>0</sub>; the iodine and isotope-exchange cases; term standard molar partition function | 26.3 (`sec-ch26-equilibrium`) |
| Derivation of the Eyring equation; *K*<sup>‡</sup>; the transmission coefficient *κ*; the steric factor as a ratio of partition functions; terms transition-state theory, transmission coefficient | 27.1 (`sec-ch27-rates`) |
| Δ<sup>‡</sup>*S* as a count; the standard concentration in transition-state theory; *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*; primary and secondary isotope effects; the limits of transition-state theory; terms primary isotope effect, secondary isotope effect | 27.2 (`sec-ch27-activation`) |

So in this section: entropies, from *Q* and by motion. No *U* or *C*<sub>*V*</sub> derived from *q* (cite
25.4; a one-line check with the Math note on ln *T*<sup>*n*</sup> is fine), no Helmholtz or Gibbs energy
(26.3), no *q*<sub>T</sub>/*N* argument for Trouton's exceptions (25.3 has it in states per molecule; you
give the entropies). The residual entropy of CO and Pauling's count for ice are 4.4's: cite them, do not
count again.

**Part V's shared examples, so that no calculation is done twice.** 25.1: a few molecules sharing a few
quanta. 25.2: a halogen atom's electronic partition function, *q*<sub>V</sub> of N<sub>2</sub> and
I<sub>2</sub>. 25.3: *q*<sub>T</sub> and *q*<sub>R</sub> of N<sub>2</sub> in room air, *q*<sub>T</sub>/*N* of
helium at its boiling point, para-hydrogen. 25.4: *C*<sub>*V*,m</sub> of N<sub>2</sub>, CO<sub>2</sub>'s bend,
hydrogen's heat capacity. 26.1: the energy spread of a mole of argon, *B*(*T*) of argon. **26.2: argon by
Sackur–Tetrode (entry and Worked example), neon (Your turn), the noble gases against the tables, N<sub>2</sub>
by motion (Quick example, misconception), Table 1 for N<sub>2</sub>, CO and CO<sub>2</sub>, CO and ice
against calorimetry (Figure 1), krypton or xenon, helium's entropy of vaporization, HCl and
H<sub>2</sub>O rotational entropies, I<sub>2</sub>'s vibrational entropy, HD.** 26.3: CO's Gibbs-energy
function, I<sub>2</sub> ⇌ 2I, H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD. 27.1, 27.2: kinetics. 25.3's N<sub>2</sub>
*q*<sub>R</sub> at room temperature is 25.3's number: your rotational entropy of N<sub>2</sub> is a new
quantity; recompute *q*<sub>R</sub> in your script, do not print it as a result of your own.

**Chapter-wide rules for Chapters 26 and 27** (all five packets carry them):

- **Units.** Energies per molecule in J (or in units of *k*<sub>B</sub>*T*), molar energies in
  kJ mol⁻¹; entropies and heat capacities in J K⁻¹ mol⁻¹; wavenumbers in cm⁻¹; temperatures in K;
  pressures in bar, with *p*° = 1 bar; equilibrium constants dimensionless; rate constants of bimolecular
  gas reactions in cm³ molecule⁻¹ s⁻¹ (as Section 11.1) with L mol⁻¹ s⁻¹ beside them where a standard
  concentration enters (27.2), first-order rate constants in s⁻¹.
- **Characteristic temperatures, one convention for Part V** (the Chapter 25 packets'): *Θ*<sub>V</sub> = *hcν̃*<sub>e</sub>/*k*<sub>B</sub>
  from the harmonic wavenumber and *Θ*<sub>R</sub> = *hcB̃*<sub>e</sub>/*k*<sub>B</sub> from the equilibrium rotational constant, both from
  `diatomic_constants_X_huber_herzberg` (harmonic oscillator and rigid rotor as models), said once; the anharmonic and
  distortion corrections are named in a clause where a comparison with tabulated data needs them. `\Theta_\mathrm{V}`, as 13.3 writes *Θ*<sub>E</sub>.
  The populations equation of Section 22.1 is Eq. 22.3 (`eq-ch22-lig-pop`); Eq. 22.1 is the Beer–Lambert law.
- **Part III–IV conventions.** Constants in the text at four figures; more digits only inside a chain that
  needs them, said where it happens. Four-digit numbers ungrouped (2500, not 2,500; thousands commas in
  prose from 10,000 up). Never a `\val` key whose value has a thousands comma inside `\SI` or `\num`: write
  `\val{key}~\si{unit}`, and run `python -I tools/si_comma_check.py SB` before your final builds.
- **Heat is written in words** wherever *q* means a partition function; the reaction quotient, if it
  appears, is *Q*<sub>r</sub>.
- **Measured, computed by our script, or computed elsewhere:** text and captions say which. Tabulated
  gas-phase entropies and Gibbs-energy functions (CODATA, JANAF, NIST) are themselves computed from
  spectroscopic constants; say "tabulated", never "measured", for them. **This matters most in your
  section** (§1, change 1).
- **Conventional entropies.** Tabulated entropies leave out the entropy of nuclear spins and of the mixing
  of isotopes, which no chemical change alters; say so once, in one sentence, where the symmetry number
  divides *q*<sub>R</sub> (it is the reason that division is the convention: 25.3 owns *σ*).
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9.
- **History** (names, dates, "first") only with a checked source in the registry's `history` section.
- **Proportion.** The editor-in-chief removed an overgrown In practice box and a figure from Part III: keep
  boxes short, and let every figure do one job.

## 3. Prerequisites the reader brings

Part I: *S* = *k*<sub>B</sub> ln *W* (4.1, Eq. 4.2) and the promise of 4.1 that Chapter 25 develops it and of
4.4 that "the entropy of the gas computed from molecular properties (Chapter 26)" exceeded the calorimetric
one for CO; ΔS = *nR* ln(*V*<sub>f</sub>/*V*<sub>i</sub>) (4.2, Eq. 4.9), Δ*S* = *C*<sub>*p*</sub> ln(*T*<sub>f</sub>/*T*<sub>i</sub>)
(Eq. 4.10), Trouton's rule and its exceptions, with hydrogen and helium "a special case that the
statistical treatment … explains" (4.2, Figure 4.4); calorimetric absolute entropies (4.4, Eq. 4.19),
standard molar entropies (Table 4.2), residual entropy of CO (*R* ln 2) and Pauling's count for ice
(Derivation 4.4, *R* ln 3/2) with Giauque and Stout's measurement; the entropy of mixing (7.2, Eq. 7.9);
*C*<sub>*p*,m</sub> = 5/2 *R* for a monatomic gas (2.3). Part III: box levels (15.1), the rigid rotor and
2*J* + 1 (16.3), the oscillator and zero-point energy (15.3). Part IV: point groups (21.1), nuclear spin
statistics of N<sub>2</sub> (22.4). Part V (parallel): *β* (25.1); *q*<sub>V</sub>, *Θ*<sub>V</sub>,
*q*<sub>E</sub> (25.2); *q*<sub>T</sub>, *Λ*, *q*<sub>R</sub>, *Θ*<sub>R</sub>, *σ* (25.3); ⟨*ε*⟩ and *U* of each
motion (25.4); *Q*, *U* = −∂ln *Q*/∂*β*, *Q* = *q*<sup>*N*</sup>/*N*! (26.1).

## 4. Notation (`spec/notation.md`)

**Listed:** *S*, *S*<sub>m</sub>, *S*<sub>m</sub>° (§3; ° for the standard state at *p*° = 1 bar, §1); *U*,
*C*<sub>*V*,m</sub>, *C*<sub>*p*,m</sub>; *q* and *Q* (§7; heat in words, §8); *β*; *W*; *g*<sub>*i*</sub>;
*Θ*<sub>R</sub>, *Θ*<sub>V</sub> (§7); *k*<sub>B</sub>, *N*<sub>A</sub>, *R*, *h* (§2); Δ<sub>vap</sub>*S*,
Δ<sub>mix</sub>*S* (§1, process subscripts); *x*<sub>B</sub> mole fraction (§3; 7.2 printed Eq. 7.9 with
*y*<sub>J</sub> for gas mixtures before the 2026-11-13 decision; write *x*<sub>J</sub> and cite Eq. 7.9 as
"the entropy of mixing", or keep 7.2's *y*<sub>J</sub> if you quote the equation itself; say which in your
note).

**Decision 8 of the outline (approved 2026-11-15), as used here:** *Λ* thermal wavelength (25.3's); *σ*
symmetry number (25.3's; no cross-section and no Lennard-Jones size in this section); *ε*<sub>*i*</sub>
molecular levels, *E*<sub>*i*</sub> states of the sample (26.1's); *N*<sub>*i*</sub> populations and
*N*<sub>*i*</sub>/*N* fractions, never *p*<sub>*i*</sub> (the Gibbs form −*k*<sub>B</sub>Σ *P* ln *P* is written
with *N*<sub>*i*</sub>/*N* or with the fraction in words); *β* = 1/*k*<sub>B</sub>*T*.

**Not in notation.md; use these forms and list them in your note:**

- Contributions to the molar entropy by motion: ***S*<sub>T</sub>, *S*<sub>R</sub>, *S*<sub>V</sub>,
  *S*<sub>E</sub>** (subscripts upright, as *q*<sub>T</sub>, *q*<sub>R</sub> of Chapter 25), or the same with
  m (*S*<sub>m,T</sub>); choose one form and propose it. Upright subscripts, never the italic *T* of
  temperature.
- **Statistical and calorimetric** values of one entropy: *S*<sub>m</sub>°(stat) and *S*<sub>m</sub>°(cal) in
  words or as labels in parentheses; propose the form.

**Collisions:**

- ***q***: partition function only; heat in words (Eq. 4.8 cited as "d*S* is the energy transferred
  reversibly as heat divided by *T*").
- ***S***: entropy only (the overlap integral of Part III does not appear).
- ***σ***: symmetry number only.
- ***Θ***: *Θ*<sub>R</sub>, *Θ*<sub>V</sub> (and 13.3's *Θ*<sub>E</sub> if you mention Einstein); italic, with
  upright subscripts.
- ***E*<sub>0</sub>**: do not use (zero-point energy in 15.3 and 19.1; 26.3's Δ*E*<sub>0</sub>); measure
  vibrational energies from *v* = 0 as 25.2 does, said once.

**Terms** (`\term` once each): statistical entropy, Sackur–Tetrode equation. Do not `\term` residual
entropy, standard molar entropies, absolute entropy, third law (4.4), entropy of mixing (7.2), Trouton's
rule (4.2), symmetry number, thermal wavelength (25.3), partition function (25.2), canonical partition
function (26.1).

## 5. Registry values (`SB/registry/data.json`)

The Part V values are being added now by a registry agent: read **in full**
`work/ch25/registry_values.md` (it covers all of Part V) and its numbers check
`work/ch25/flags_registry.json` as soon as it exists and **before you finalize any number**; every finding
concerns every section, so decide in your script how to handle any that touch you and say so in your note.
Earlier notes: `work/ch19/registry_values.md`, `work/ch21/registry_values.md`, `work/ch23/registry_values.md`,
and the Chapter 4 registry notes for `S_298_g` and `ice_residual_entropy_measured`. No values are copied
into this packet; the data you need:

- **Tabulated standard entropies** (`species.X.S_298_g`, CODATA Key Values at 298.15 K and 1 bar) of Ar,
  He, Ne (E), Kr and Xe (N, with molar masses), N<sub>2</sub>, CO, CO<sub>2</sub>, HCl, H<sub>2</sub>O,
  Cl<sub>2</sub>, I<sub>2</sub> (E). Molar masses (E for the noble gases held, N<sub>2</sub>; the rest from
  nuclide or element masses, said which).
- **Calorimetric entropies** (Figure 1, §1 change 2): CO gas at 298.15 K or at its boiling point from
  Clayton and Giauque (1932) (N; the history entry `giauque-co-residual` holds the source but no value);
  the residual entropy of ice measured by Giauque and Stout (`species.H2O.ice_residual_entropy_measured`,
  E, a secondary quotation per its note; in cal K⁻¹ mol⁻¹, convert with `standards.cal_th`); any other
  calorimetric gas entropy the registry agent adds (for example N<sub>2</sub>, HCl from Giauque's
  third-law papers). Use only what is held.
- **Spectroscopic constants:** N<sub>2</sub>, CO, HCl, Cl<sub>2</sub>, I<sub>2</sub>, H<sub>2</sub>, D<sub>2</sub>
  (`diatomic_constants_X_huber_herzberg`, E); HD (N, Huber–Herzberg); CO<sub>2</sub> rotational constant
  and vibrational wavenumbers (`rotational_constants_cccbdb`, `vibrational_frequencies_cccbdb`, E per the
  section structure; check); H<sub>2</sub>O rotational constants (N, shared with 25.3) and wavenumbers
  (`species.H2O.vibrational_frequencies_cccbdb`, E).
- **Helium and hydrogen at their normal boiling points** (P3): boiling points and the liquid's entropy, or
  the entropies of vaporization (`species.He.saturation_enthalpies`, `species.H2.saturation_enthalpies`, E;
  read their `derive` and `eos_R_note` fields). Section 4.2 printed their Δ<sub>vap</sub>*S*: recompute with
  4.2's keys and rounding and assert (`book/compute/ch04/ch04_02.py`).
- **History** (A look back): Sackur (1911–1912) and Tetrode (1912), and the use of the equation to
  extract a value of the Planck constant from vapor-pressure data (N). Only with a checked source;
  otherwise leave the box out.
- **Constants:** `constants.k_B`, `N_A`, `h`, `m_u`, `R` as the book uses it; `standards.p_standard`,
  `standards.cal_th`. Sections 4.1 and 4.4 printed *R* ln 2 and *R* ln 3/2: recompute and assert.

**Missing, probably.** A value you need that is not there is proposed in your note with its source and
added to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s262-…}` from `compute/ch26/ch26_02.py`. Values earlier
chapters printed are recomputed from the registry in your own script and asserted. In matplotlib labels
write °, ⟨, ⟩, Λ, σ, subscripts and superscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use (in Chapter 26)

- **Logarithms of products and powers** (outline). ln(*ab*) = ln *a* + ln *b*, ln *a*<sup>*n*</sup> =
  *n* ln *a*, ln(*a*/*b*) = ln *a* − ln *b*; used where *S* splits into one term per motion (because *q* is a
  product, 25.3) and where the Sackur–Tetrode logarithm gathers *T*<sup>5/2</sup>, *m*<sup>3/2</sup> and
  1/*p*. Cite 4.1's Math note on ln(*xy*) and 2.4's on powers; one or two sentences at the point of use.
- **Derivatives of ln *T*<sup>*n*</sup>** (outline). d ln *T*<sup>*n*</sup>/d*T* = *n*/*T* (power rule for
  logarithms, then d ln *T*/d*T* = 1/*T*). Use it for the one-line check that *T*(∂ln *q*<sub>T</sub>/∂*T*) =
  3/2 gives 25.4's *U* = 3/2 *Nk*<sub>B</sub>*T* (cite 25.4, do not derive the energy as new), and for the
  slope of the Sackur–Tetrode entropy, (∂*S*<sub>m</sub>°/∂*T*)<sub>*p*</sub> = 5/2 *R*/*T* = *C*<sub>*p*,m</sub>/*T*,
  which is Section 4.2's Eq. 4.10 in differential form, a check worth one sentence.
- **The entropy from the dominant configuration** uses Stirling's approximation once (cite 26.1 and 7.2's
  Math note; no new note), if you derive *S* = *U*/*T* + *k*<sub>B</sub> ln *Q* through the ensemble's *W*.

## 7. References to imitate for form, not content

`book/src/ch04_04.tex` (residual entropy, Derivation 4.4, a measured value against a count),
`book/src/ch04_02.tex` (Trouton's rule and the exceptions), `book/src/ch07_02.tex` (mixing, a Derivation
with factorials), their practice and solution files, and `book/compute/ch04/ch04_04.py`,
`book/compute/ch04/ch04_02.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds
wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch26_02.tex` | replace the placeholder; starts `\section{Statistical entropy}\label{sec-ch26-entropy}` (numbers as 26.2) |
| `SB/src/ch26_02_practice.tex` | `\practicegroup{sec-ch26-entropy}`, then `\practiceitem{prc-ch26-ent-…}{…}` and `\challengeitem{chl-ch26-ent-…}{…}` |
| `SB/src/ch26_02_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch26/ch26_02.py` | every number; writes `SB/compute/out/ch26_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch26_02_*` |
| `work/ch26/26-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P26.n and C26.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). Write **4–8 Practice items
and 1–3 Challenges**, each with a full worked solution whose last line is a one-line answer, `\answer{…}`
(`spec/formatting.md` §10, 2026-11-15). The macro may not be defined in SB yet: then end each solution with
a line "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `ent-`: `eq-ch26-ent-…`, `fig-ch26-ent-…`, `tab-ch26-ent-…`,
`ex-ch26-ent-…`, `der-ch26-ent-…`, `prc-ch26-ent-…`, `chl-ch26-ent-…`. `\val` keys start with `s262-`.
Number the entropy from *Q* (`eq-ch26-ent-SQ`, *S* = *U*/*T* + *k*<sub>B</sub> ln *Q*), the entropy of an
ideal gas of independent molecules (`eq-ch26-ent-Sq`, *S* = *U*/*T* + *Nk*<sub>B</sub>[ln(*q*/*N*) + 1]), the
Sackur–Tetrode equation (`eq-ch26-ent-st`, molar standard form), the rotational and vibrational entropies
(`eq-ch26-ent-rot`, `eq-ch26-ent-vib`); the chapter reader and Chapter 27 may cite them. Do not edit the
chapter file `SB/src/ch26.tex`, the opener stub, the placeholders, Chapters 0–25, the style files or the
build scripts; if you need a new command, ask in your note. The box environments are `derivation`,
`example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and
`mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the
axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`; copy
`tools/axe/audit_all.js` to `SB/audit_s262.js` and set its `FILTER` line there to
`/^(Ch26\.S2|Ch26|Ch26\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s262/html/index.html SB\audit_s262.js SB\axe_s262.json`;
read the result file; remove `axe.min.js` afterward. Pass: 0 violations, no page wider than 320 px. The
`static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it,
and never stop a server you did not start. Run `python -I tools/column_gaps.py sandboxes/s262/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text
height short because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s262/src/ch26_02.tex`
and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write and
Edit tools. If the print build stops at `\chaptersummary` with "perhaps a missing \item", your section
lacks its `\keyidea`. The Sackur–Tetrode equation is long: set it as aligned lines (`align`, numbered once)
so it reflows at 320 px, and check that MathML reads the logarithm's argument, *Λ*<sup>3</sup> and the
subscripts T, R, V sensibly. Table 1 needs a marked header row, at most six columns, quantity-calculus
headings (*S*<sub>m</sub>/(J K⁻¹ mol⁻¹)) and right-aligned numeric cells in HTML. Wait for every build to
finish before reporting. Render every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: *S* from *Q*, Sackur–Tetrode). In this order:

- **Lead, as text.** After the entry (§11): the entropy of an ideal gas is its energy over *T* plus
  *k*<sub>B</sub> times the logarithm of its partition function; for atoms that is the Sackur–Tetrode
  equation, which reproduces the tables; molecules add rotation and vibration, a small share; and where the
  statistical and the calorimetric entropies disagree, the crystal kept a residual entropy, which is how
  residual entropy was found.
- **Entropy from the partition function, as text with the Math note.** "The entropy of a sample is its
  energy divided by the temperature plus *k*<sub>B</sub> times the logarithm of its partition function."
  Derive it in a few lines from *S* = *k*<sub>B</sub> ln *W* (4.1, cite): the ensemble of 26.1 (cite) has its
  copies distributed over the states of the sample in the dominant configuration (25.1, cite), so
  *W* of the ensemble follows from 4.1's count generalized as 25.1 does, Stirling turns ln *W* into a sum,
  and the Boltzmann probabilities turn that sum into *βU* + ln *Q* per copy. Result *S* = *U*/*T* +
  *k*<sub>B</sub> ln *Q* (`eq-ch26-ent-SQ`), which completes the formula of Section 4.1 (that section
  promised Chapter 25 would develop it; 25.1 began, you finish; one clause). In text, or as a short
  Derivation box if it grows past a paragraph (then drop the Quick example, §box count). With
  *Q* = *q*<sup>*N*</sup>/*N*! (26.1, cite) and Stirling, *S* = *U*/*T* + *Nk*<sub>B</sub>[ln(*q*/*N*) + 1]
  (`eq-ch26-ent-Sq`); the Math note on logarithms of products and powers (§6) splits it into one term per
  motion because *q* is a product (25.3, cite), and the "+1" and the 1/*N* belong to translation. Name the
  **statistical entropy** (`\term`) here. Limiting case: *T* → 0 leaves *S* = *k*<sub>B</sub> ln *g*<sub>0</sub>
  for the sample's ground state, which is zero for a single lowest state, the third law of Section 4.4
  (cite), and *k*<sub>B</sub> ln 2<sup>*N*</sup> for CO's two orientations (one clause, so the residual
  entropy is visibly the same formula).
- **A monatomic gas: the Sackur–Tetrode equation, as text with the Math note and the Worked example.**
  With *q* = *q*<sub>T</sub> = *V*/*Λ*<sup>3</sup> (25.3, cite), *U* = 3/2 *Nk*<sub>B</sub>*T* (25.4, cite; the
  ln *T*<sup>*n*</sup> check of §6), and *V*/*N* = *k*<sub>B</sub>*T*/*p*, the molar entropy is the
  **Sackur–Tetrode equation** (`\term`), *S*<sub>m</sub>° = *R*{ln[*k*<sub>B</sub>*T*/(*p*°*Λ*<sup>3</sup>)] + 5/2}
  (`eq-ch26-ent-st`). Read it: the logarithm is the number of translational states per molecule at *p*°
  (25.3's *q*<sub>T</sub>/*N*, cite), so entropy grows with mass (as 3/2 *R* ln *M*), temperature (5/2 *R* ln *T*)
  and falls with pressure (*R* ln *p*, which is 4.2's isothermal result, Eq. 4.9, cite, in other clothes).
  The slope check (∂*S*<sub>m</sub>°/∂*T*)<sub>*p*</sub> = *C*<sub>*p*,m</sub>/*T* (§6). The noble gases against
  the tables: He, Ne, Ar (and Kr, Xe if held) computed and tabulated, side by side in a sentence or a small
  inline comparison (not a second table; the agreement in the last printed figure is the point).
- a **Worked example** (`ex-ch26-ent-argon`): "What is the standard molar entropy of argon at 298.15 K,
  computed from its mass alone, and how does it compare with the tabulated value?" Method in a sentence;
  *m*, *Λ*, *k*<sub>B</sub>*T*/(*p*°*Λ*<sup>3</sup>), the logarithm, *S*<sub>m</sub>°; the tabulated value and the
  difference against its stated uncertainty. What the student would ask: argon is a mixture of isotopes;
  does the average mass do? (One clause: by the convention of §2 the isotope mixing is left out, and the
  mass enters only through a logarithm; give the size of the effect from the script if it shows in the
  printed figures.) *Your turn:* neon, answer in brackets from the script, and why it is lower (lighter,
  so a longer *Λ* and fewer states).
- **Rotation and vibration, as text with Table 1, the Quick example and the misconception.** *S*<sub>R</sub> =
  *R*[ln(*T*/*σΘ*<sub>R</sub>) + 1] for a linear molecule well above *Θ*<sub>R</sub> (`eq-ch26-ent-rot`; from
  *q*<sub>R</sub> of 25.3 and *U*<sub>R</sub> = *RT* of 25.4, cite both); *S*<sub>V</sub> per mode (`eq-ch26-ent-vib`)
  from *q*<sub>V</sub> of 25.2 (cite), zero when *Θ*<sub>V</sub> ≫ *T*; *S*<sub>E</sub> = *R* ln *g*<sub>0</sub>. The
  symmetry number's place and the convention sentence of §2. N<sub>2</sub> against the table, term by term:
  translation dominates. Table 1 and the Quick example give the numbers; the misconception reads them.
- a **Quick example**: the rotational entropy of N<sub>2</sub> at 298.15 K from *Θ*<sub>R</sub> and *σ* = 2, in
  two or three lines (*q*<sub>R</sub>, its logarithm, *S*<sub>R</sub>). Keep it to five lines; it never splits
  across a column.
- **Table 1** (`tab-ch26-ent-motions`): contributions *S*<sub>T</sub>, *S*<sub>R</sub>, *S*<sub>V</sub>, *S*<sub>E</sub>
  (if nonzero) and their sum for N<sub>2</sub>, CO and CO<sub>2</sub> at 298.15 K and 1 bar, with the tabulated
  *S*<sub>m</sub>° in the last column (computed, said so in the caption; "tabulated" for the last column).
  Finding-first caption: translation supplies most of the entropy of each gas, and the sums reproduce the
  tables (or what the numbers show). CO<sub>2</sub>: *σ* = 2, four modes with the bend doubly degenerate
  (22.5, cite), which gives a visible vibrational share, unlike N<sub>2</sub>. Three rows; six columns at
  most.
- a **Common misconception** worded as the wrong idea: "Some students expect most of a gas's entropy to sit
  in its rotations and vibrations, because those are its molecular features." Reply with Table 1's shares
  for N<sub>2</sub>: translation supplies the large majority (the script's percentage), because a molecule in
  a liter of gas reaches vastly more translational than rotational states (25.3, cite), and vibration adds
  almost nothing at room temperature. Where vibration matters (CO<sub>2</sub>'s bend, I<sub>2</sub> in P6) it
  is because *Θ*<sub>V</sub> is not far above *T*. The chapter varies its openers: 26.1 "It is tempting to
  think …", 26.2 "Some students expect …", 26.3 "A common reading of … is …". Not adjacent to the Quick
  example (text between them).
- **Two routes to the same entropy, as text with Figure 1.** Statistical against calorimetric (Eq. 4.19,
  cite): for most gases the two agree within the calorimetric uncertainty; for CO the statistical value is
  larger, and the excess is the residual entropy that Section 4.4 counted as *R* ln 2 (cite; do not count
  again), with the measured difference printed beside *R* ln 2 (§1 change 3). For water the excess matches
  Pauling's count, Derivation 4.4 (cite), with Giauque and Stout's value (4.4 printed it; recompute and
  assert). The history in one or two sentences, already told in 4.4: Giauque found residual entropy by
  exactly this comparison, which keeps 4.4's promise (cite, no new history beyond the registry). The
  reading for the student: the calorimetric route misses what a crystal never gave up; the statistical route
  counts the gas directly. Tabulated values of CO and water vapor are statistical (§1 change 1), which is
  why the tables carry the residual entropy in liquid water (4.4 said so; cite).
- **Figure 1** (`fig-ch26-ent-routes`, matplotlib, computed): statistical (from the script) and calorimetric
  standard entropies of a few gases as paired bars or paired points, with CO and H<sub>2</sub>O standing out;
  gases without a calorimetric value in the registry are left out or shown with the tabulated value
  labeled as such (§1 change 2). A horizontal axis of gases; a vertical axis *S*<sub>m</sub>°/(J K⁻¹ mol⁻¹)
  that may start well above zero only if the caption says so; or, better for the message, the difference
  statistical minus calorimetric with *R* ln 2 and *R* ln 3/2 drawn as dashed lines. Message: the two routes
  agree except where a crystal kept a residual entropy. CSV.
- **Mixing as a count, as text.** Eq. 7.9 (cite) from the Sackur–Tetrode logarithm: each gas, at fixed
  *T* and total *p*, goes from its own volume to the whole volume, so its *q*<sub>T</sub> grows by
  1/*x*<sub>J</sub> and its entropy by −*R* ln *x*<sub>J</sub> per mole; the sum is Eq. 7.9. One sentence: two
  samples of the same gas gain nothing on joining, because the *N*! counts the swaps as one state (26.1,
  cite), which delivers 26.1's pointer. No new figure.
- an **A look back** (Chapter 26's only one): Sackur and Tetrode, 1912, and the check of the Planck
  constant against an entropy (an equation with *h* inside a logarithm, fitted to vapor-pressure data of a
  monatomic vapor, gave a value of *h* close to Planck's), about 150 words, text only, **only if the registry
  history entry exists with a checked source**; otherwise leave the box out and say so in your note. Tell
  what the episode teaches (that quantum mechanics sets the size of a classical-looking entropy through
  *Λ*), not biographies. Place it at the end of the Sackur–Tetrode subsection or at the end of the section,
  never adjacent to the Worked example without text between.

Box count: Worked example, Quick example, Common misconception, A look back (optional): four at most; never
two of a type adjacent. No In practice. **Forward pointer:** none needed; at most one, delivered by its
target (26.3 uses entropies only in words, so a pointer there is not useful).

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example:
*S*<sub>m</sub>° of krypton or xenon from Sackur–Tetrode (the gas in an insulating window), against the table
if held; how *S*<sub>m</sub> of argon changes when the pressure is raised tenfold at constant temperature,
compared with Section 4.2's isothermal result (the same number by two routes); the entropy of vaporization
of helium at its normal boiling point from the vapor's Sackur–Tetrode entropy and the liquid's tabulated
entropy (or Δ<sub>vap</sub>*S* from the registry), compared with Trouton's value and with 4.2's number, and
for hydrogen the translational part only, said so, because rotation and the ortho–para mixture of the liquid
complicate it (25.3, 25.4; the Trouton promise of Section 4.2, in numbers); the rotational entropy of HCl and
of H<sub>2</sub>O at 298.15 K (*σ* = 1 and 2; the nonlinear rotor of 25.3 stated in the item); the residual
entropy of CO from the statistical value and the calorimetric value, and the fraction of *R* ln 2 it
represents (not a repeat of `prc-ch04-thl-co`, which asked for a percentage of *S*°); the vibrational entropy
of I<sub>2</sub> at room temperature, and why it is large (low *Θ*<sub>V</sub>, 25.2). **Challenges** (1–3):
C1 the statistical entropy of water vapor at 298.15 K from its rotational constants and wavenumbers, and
the measured residual entropy of ice against Pauling's count (Derivation 4.4), with the size of the
uncertainties; C2 the entropies of HD, H<sub>2</sub> and D<sub>2</sub> at 298.15 K, separating the effect of mass
from that of the symmetry number (HD constants from the registry; if not held, drop C2 and say so).
Vary contexts (materials, cryogenics, the atmosphere, the laboratory). Avoid Gibbs energies and equilibrium
constants (26.3). Each with a full worked solution whose numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: a mass and temperature slider for
the Sackur–Tetrode entropy with the tabulated noble gases as fixed points (the Worked example and the
comparison in the text are its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and
put long qualifications after it rather than between subject and verb or verb and object; short fronted
phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Chapter 4 built entropies from heat capacities measured from a few kelvin upward; can the
  entropy of a gas be computed instead from what spectroscopy tells about its molecules, and what does it
  mean when the two disagree?
- **Answer:** The entropy is *U*/*T* + *k*<sub>B</sub> ln *Q*; for atoms that is the Sackur–Tetrode equation,
  which reproduces the tables from the mass alone, and molecules add a smaller rotational and vibrational
  share; the computed and the calorimetric entropies agree except where a crystal froze in disorder, and the
  difference is the residual entropy that this comparison revealed.
- **Steps** (one per subsection):
  1. Entropy from the partition function (*S* = *U*/*T* + *k*<sub>B</sub> ln *Q*; the Math note).
  2. A monatomic gas (Sackur–Tetrode; the Worked example; the noble gases).
  3. Rotation and vibration (Table 1, the Quick example, the misconception).
  4. Two routes to the same entropy (CO, ice; Figure 1).
  5. Mixing as a count (Eq. 7.9 from the logarithm).
- **Entry: a striking result** (the section structure's). The tabulated standard molar entropy of argon,
  printed to about six figures, reproduced from argon's mass, *T*, *p*° and three constants (both from the
  script, with the difference against the stated uncertainty). By the end of the first page the reader
  knows that the section turns the partition function into an entropy, that the agreement is the test, and
  that the interesting cases are where it fails. The other Chapter 26 entries differ: 26.1 opens with a
  puzzle (why a sample's energy is sharp), 26.3 with its result (iodine's dissociation predicted from its
  spectrum).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20; Part IV from `book/src`)

Cite by label; never teach again; never reuse an earlier worked example.

- **4.1** (`sec-ch04-spontaneous`): *S* = *k*<sub>B</sub> ln *W* (`eq-ch04-spo-boltzmann`, term entropy), the
  count *W* (`eq-ch04-spo-binom`), Δ*S* = *nR* ln 2 for doubling the volume (`eq-ch04-spo-double`,
  Derivation 4.1); the promise "Chapter 25 develops the formula in full"; Math note ln(*xy*).
- **4.2** (`sec-ch04-entropy`): Eq. 4.8 (`eq-ch04-ent-def`), Eq. 4.9 (`eq-ch04-ent-iso`), Eq. 4.10
  (`eq-ch04-ent-heat`), Eq. 4.12 (`eq-ch04-ent-trs`); Trouton's rule (term), Figure 4.4
  (`fig-ch04-ent-trouton`); the exceptions: nitrogen, argon and methane corrected by *R* ln(*T*<sub>b</sub> ratio),
  hydrogen and helium "a special case that the statistical treatment of Chapter 25 explains" (25.3 gives
  states per molecule; your P3 gives the entropies). Example 4.2 is ice melting.
- **4.4** (`sec-ch04-thirdlaw`): third law, absolute entropy, standard molar entropies, residual entropy
  (terms); Eq. 4.19 (`eq-ch04-thl-abs`); Table 4.2 (`tab-ch04-thl-entropies`); the CO count *R* ln 2 with
  Clayton and Giauque's 1932 measurement and the promise "the entropy of the gas computed from molecular
  properties (Chapter 26) exceeded the calorimetric entropy"; Derivation 4.4 (`der-ch04-thl-ice`, Pauling's
  *R* ln 3/2); Giauque and Stout 1936 and the refined count; "tabulated entropies of water include the
  residual entropy"; `prc-ch04-thl-co` (the percentage of *S*°(CO) a calorimetric value would miss). Example
  4.4 is *n*-heptane.
- **7.2** (`sec-ch07-ideal`): Eq. 7.9 (`eq-ch07-idl-smix`), entropy of mixing (term), Derivation 7.2
  (`der-ch07-idl-gmix`), Stirling's Math note.
- **2.3** (`sec-ch02-heatcap`): *C*<sub>*p*,m</sub> − *C*<sub>*V*,m</sub> = *R* (`eq-ch02-cap-cpcv`).
- **15.1, 16.3, 15.3** (`sec-ch15-box`, `sec-ch16-rotor`, `sec-ch15-oscillator`): the levels behind
  *q*<sub>T</sub>, *q*<sub>R</sub>, *q*<sub>V</sub>; Table 15.3 (`tab-ch15-osc-molecules`) with iodine's small
  vibrational step.
- **21.1, 22.4, 22.5** (`sec-ch21-pointgroups`, `sec-ch22-bands`, `sec-ch22-normalmodes`): point groups,
  nuclear spin statistics of N<sub>2</sub> (term), 3*N* − 5 modes of CO<sub>2</sub> with the degenerate bend.
- **0.2** (`sec-ch00-calculus`): rules for logarithms.

Molecules and data already used elsewhere: the CODATA *S*° values of Table 4.2; CO's *R* ln 2 and its share
of *S*°(CO) (4.4 and its P item); ice's residual entropy (4.4); the Trouton numbers of N<sub>2</sub>, Ar, CH<sub>4</sub>,
H<sub>2</sub> and He (4.2). Nothing on entropies computed from partition functions exists before Part V.
