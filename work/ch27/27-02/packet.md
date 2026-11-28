# Section packet: 27.2 Entropy of activation and isotope effects

Part V wave (Chapters 26–27), built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–24 are
merged and edited (Parts I–IV are complete in draft). Part V (Chapters 25–27) is being packeted and
written in parallel, so no Part V section exists in `book/` yet. You work only in your sandbox
`sandboxes/s272/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part V only, and its references into Chapters 0–24 print the right numbers as
plain text, without links. Read Chapters 0–24 in `ROOT/book/src`. Every other Part V section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Values of earlier
chapters do not load in a short book: a value an earlier chapter printed and you print again is
computed in your own script from the registry with the same keys and rounding, and the script asserts
that it matches what that chapter printed (read the chapter's script in `book/compute/`). Your prompt
carries the common block `work/prompts/writer_common_v4.md` (and any Part V addendum the orchestrator
names); where this packet and the rule files differ, the rule files win. Part V belongs to semester 2;
**this is the last section of the book**, but it ends like any other section (no summary, no farewell).

## 1. Assignment

- **Section:** 27.2 *Entropy of activation and isotope effects*, Chapter 27 *Transition-state theory*,
  the second and last section. **It delivers the chapter's "Why it matters"**: replacing hydrogen by
  deuterium slows a reaction several-fold without changing the electronic structure, because of the
  zero-point energies in the partition functions of the reactant and the activated complex.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 words on the lead and the entry; 500 on what the entropy of activation
  counts; 550 on bimolecular reactions in the gas with the Math note and the Quick example; 850 on heavy
  hydrogen with the Math note, Figure 1, the Worked example and the misconception; 350 on tunneling; 450 on
  where the theory fails; 200 to spare (or an optional In practice, §10).
- **Outline row, verbatim** (`outline/part5_statmech.md`, draft 0.2, approved by the editor-in-chief on
  2026-11-15, with decision 7: the kinetic salt effect is dropped, and its half page goes to isotope effects
  and where transition-state theory fails):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 27.2 | Entropy of activation and isotope effects | 4 | Δ<sup>‡</sup>*S* read as a ratio of state counts; bimolecular reactions: the standard concentration in Δ<sup>‡</sup>*G*° and *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT* in the gas (the unimolecular case of Section 11.1 cited); primary kinetic isotope effects from zero-point energies and their upper limit at room temperature; secondary effects in a sentence; tunneling (Section 15.2) as a transmission coefficient above 1; where transition-state theory fails (recrossing, κ below 1, nonequilibrium reactant populations); the temperature dependence of an isotope effect compared with a measured case | Ratio of two exponentials; d ln *k*/d*T* applied to the Eyring equation |

- **Section structure** (`outline/part5_sections.md`, approved): Key idea "The entropy of activation counts
  the states the reactants lose in forming the complex, and the zero-point energies in the same partition
  functions make bonds to hydrogen break several times faster than bonds to deuterium." Entry (striking
  application): a drug whose C–H bonds at the site of metabolism are replaced by C–D bonds lasts longer in
  the body, and one such deuterated drug is approved for use; the reason is a zero-point energy (registry
  source; numbers from the script). Five subsections, kept in this order (§10). The Key idea may be reworded
  (at most about 30 words), not changed in substance.
- **What this packet changes in the section structure, and why.** (1) **The deuterated drug appears once.**
  The section structure used it twice, as the entry and as the In practice box ("a deuterated drug and its
  longer half-life"). It stays the entry, with its numbers there; the In practice box on the drug is
  dropped. An optional In practice on a different subject (isotope effects as a test of mechanism, §10) may
  take its place only if the registry holds a measured case other than the Worked example's; otherwise the
  section has three boxes and the freed words go to the temperature dependence and the failures (decision 7).
  (2) **The standard state of Δ<sup>‡</sup>*H* is said.** *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT* holds with
  Δ<sup>‡</sup>*G*° referred to a standard concentration *c*° and Δ<sup>‡</sup>*H* the enthalpy of activation of an
  ideal gas, Δ<sup>‡</sup>*H* = Δ<sup>‡</sup>*U* − *RT* for two molecules becoming one; derive it in that form (the
  same Δ*ν*<sub>g</sub>*RT* bookkeeping as Eq. 10.22, cite), and let the script check the 2*RT* by differentiating
  ln *k* numerically. (3) **The temperature dependence** is compared with a measured case only if the registry
  holds measured isotope effects at more than one temperature; then an optional Figure 2 shows it, otherwise
  numbers in the text suffice.
- **Titles.** Under the revised rule 4 (2026-11-15) standard names stay ("entropy of activation",
  "kinetic isotope effect", "primary isotope effect", "tunneling", "transmission coefficient"). The outline's
  title check records Atkins 18C.2(a) "Activation parameters" and 18C.3 "The kinetic isotope effect" (not
  joined in the title). From memory (the style checker checks), Atkins 18C.3 has "Primary kinetic isotope
  effects" and "Secondary kinetic isotope effects" as headings; do not use those as subsection headings. The
  working titles below are better.
- **Chapter idea.** The opener stub is the orchestrator's and the chapter editor writes both fields; do not
  edit `SB/src/ch27_opener.tex`. The outline's idea: "replacing hydrogen by deuterium in a C–H bond can slow a
  reaction several-fold without changing the electronic structure at all; only a theory that counts the
  quantum states of the activated complex explains it." You deliver it in numbers (the zero-point limit of
  the isotope effect at room temperature, against a measured value), without quoting the opener.

## 2. Neighbors

**Before this section (Chapter 27):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 27.1 | Rate constants from partition functions | 5 | The activated complex of Section 11.1 in quasi-equilibrium with the reactants; *K*<sup>‡</sup> from partition functions (Section 26.3); motion along the reaction coordinate as a very loose vibration or a translation over the top, giving the factor *k*<sub>B</sub>*T*/*h*; derivation of *k* = *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup>; the transmission coefficient; two atoms: collision theory (Eq. 11.3) recovered; the steric factor as a ratio of partition functions, estimated by counting and compared with Table 11.1; the thermodynamic form, Eq. 11.5, now derived | The limit of a vibrational partition function for a very low frequency |

27.1 is written at the same time and is a placeholder in SB. Its planned Key idea (not final): treating the
activated complex as being in equilibrium with the reactants, with motion along the reaction coordinate
crossing the top at a rate set by *k*<sub>B</sub>*T*/*h*, makes a rate constant a ratio of partition functions.
**You build on 27.1**: restate *k* = *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup> in a clause, with *K*<sup>‡</sup> the
complex's equilibrium constant with the reaction-coordinate factor taken out, written for a bimolecular gas
reaction with partition functions per unit volume (so it has the unit of a volume per molecule), and cite
27.1. **27.1 may point to you** (its one forward pointer): either for recrossing and tunneling as values of
*κ* or for the standard concentration in bimolecular reactions. Deliver both: your tunneling and failures
subsections and your bimolecular subsection. 27.1 derives Eq. 11.5 for a first-order step and owns the
steric factor as a count; your Δ<sup>‡</sup>*S* as a count is its entropy reading, with a standard state, not a
second steric-factor estimate.

From Chapters 25–26 (parallel, placeholders): 25.2 owns *q*<sub>V</sub> and the zero of energy at *v* = 0; 25.3
owns *q*<sub>T</sub>, *q*<sub>R</sub>, *σ*; 26.2 owns entropies from partition functions (*S* = *U*/*T* +
*k*<sub>B</sub> ln *Q*); 26.3 owns *K* from partition functions with Δ*E*<sub>0</sub> measured between lowest levels.
Restate each formula you use in a clause, citing the section.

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
| Derivation of the Eyring equation; *K*<sup>‡</sup>; the transmission coefficient *κ*; the steric factor as a ratio of partition functions; terms transition-state theory, transmission coefficient | 27.1 (`sec-ch27-rates`) |
| **Δ<sup>‡</sup>*S* as a count; the standard concentration in transition-state theory; *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*; primary and secondary isotope effects; the limits of transition-state theory; terms primary isotope effect, secondary isotope effect** | **27.2** (`sec-ch27-activation`) |

So in this section: activation parameters read as counts, with their standard state; isotope effects;
tunneling and failures in outline. No derivation of *k* = *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup> (27.1), no steric
factor estimate (27.1), no equilibrium isotope effect (26.3's HD exchange: cite it in one clause as the
equilibrium counterpart, if useful). Section 15.2 owns the term *kinetic isotope effect*, tunneling, the
decay constant inside a barrier and the lipoxygenase case: cite, do not repeat. Section 11.1 owns
*E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT* for a first-order reaction, *A* = e(*k*<sub>B</sub>*T*/*h*)exp(Δ<sup>‡</sup>*S*/*R*)
and the sucrose numbers: cite, do not derive again.

**Part V's shared examples, so that no calculation is done twice.** 25.1–25.4, 26.1, 26.2 as in the other
packets (N<sub>2</sub>, chlorine and iodine atoms, hydrogen, argon, CO, ice). 26.3: I<sub>2</sub> ⇌ 2I, H<sub>2</sub> +
D<sub>2</sub> ⇌ 2HD (an equilibrium isotope effect from zero-point energies). 27.1: two atoms, the steric factors
of Table 11.1 counted, *k*<sub>B</sub>*T*/*h* at two temperatures, F + H<sub>2</sub> with a complex geometry. **27.2: the
deuterated drug (entry), OH + CH<sub>4</sub>'s Δ<sup>‡</sup>*S*° from its measured *A* (Quick example), the zero-point
limit of a C–H/C–D primary isotope effect at room temperature against a measured case (Worked example, Figure
1), its value at a higher temperature (Your turn), lipoxygenase's isotope effect against the limit (cited
from 15.2), OH + CD<sub>4</sub> (C1), sucrose read as a count (C2).** OH + CH<sub>4</sub> was Section 10.4's Arrhenius plot
(IUPAC values) and a row of Table 11.1 (JPL values): your Δ<sup>‡</sup>*S*° is a new quantity from the JPL *A*, as
27.1 and 11.1 use; recompute 11.1's printed *A* with its keys and assert it.

**Chapter-wide rules for Chapters 26 and 27** (all five packets carry them):

- **Units.** Energies per molecule in J (or in units of *k*<sub>B</sub>*T*), molar energies in kJ mol⁻¹; entropies
  in J K⁻¹ mol⁻¹; wavenumbers in cm⁻¹; temperatures in K; rate constants of bimolecular gas reactions in
  cm³ molecule⁻¹ s⁻¹ (as Section 11.1) with **L mol⁻¹ s⁻¹ beside them where the standard concentration
  enters (here)**, first-order rate constants in s⁻¹; *c*° = 1 mol L⁻¹.
- **Characteristic temperatures, one convention for Part V** (the Chapter 25 packets'): *Θ*<sub>V</sub> =
  *hcν̃*<sub>e</sub>/*k*<sub>B</sub> from the harmonic wavenumber and *Θ*<sub>R</sub> = *hcB̃*<sub>e</sub>/*k*<sub>B</sub>, said
  once; for polyatomic stretches (C–H in CH<sub>4</sub>) the stored fundamentals are measured band centers, not
  harmonic wavenumbers: say which you use. The populations equation of Section 22.1 is Eq. 22.3
  (`eq-ch22-lig-pop`); Eq. 22.1 is the Beer–Lambert law.
- **Part III–IV conventions.** Constants in the text at four figures; more digits only inside a chain that
  needs them, said where it happens. Four-digit numbers ungrouped (2500, not 2,500; thousands commas in prose
  from 10,000 up). Never a `\val` key whose value has a thousands comma inside `\SI` or `\num`: write
  `\val{key}~\si{unit}`, and run `python -I tools/si_comma_check.py SB` before your final builds.
- **Heat is written in words** wherever *q* means a partition function; the reaction quotient, if it
  appears, is *Q*<sub>r</sub>.
- **Measured, computed by our script, or computed elsewhere:** text and captions say which. Evaluated rate
  constants (JPL, IUPAC) are "measured (evaluated)"; pharmacokinetic numbers are "measured in patients" or as
  the source states.
- **One evaluation per reaction.** OH + CH<sub>4</sub>: JPL, as 11.1 and 27.1; OH + CD<sub>4</sub> from the same
  evaluation (N).
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9.
- **History** (names, dates, "first", "approved") only with a checked source in the registry.
- **Proportion.** The editor-in-chief removed an overgrown In practice box and a figure from Part III: keep
  boxes short, and let every figure do one job.

## 3. Prerequisites the reader brings

Part II: the Arrhenius equation and *E*<sub>a</sub> = *RT*<sup>2</sup> d ln *k*/d*T* (10.4, Eqs. 10.18, 10.20), the two
activation energies and Δ*ν*<sub>g</sub>*RT* (Eq. 10.22), *K*<sub>c</sub>, *K* and *c*° (10.3, 10.4); the Lindemann
mechanism and falloff (10.5, Eqs. 10.26–10.27); collision theory, Table 11.1, the activated complex,
the Eyring equation (Eq. 11.5), Eq. 11.6, *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT* and *A* =
e(*k*<sub>B</sub>*T*/*h*)exp(Δ<sup>‡</sup>*S*/*R*) for a first-order reaction in solution, Δ<sup>‡</sup>*S* read as the width
of the pass, sucrose's activation parameters (11.1); enzymes (11.2). Part I: *S* = *k*<sub>B</sub> ln *W* (4.1).
Part III: tunneling, the decay inside a barrier, the term kinetic isotope effect, soybean lipoxygenase and its
large isotope effect (15.2); the oscillator, reduced mass, zero-point energy, the H<sub>2</sub>/D<sub>2</sub> comparison
(15.3). Part IV: the C–H group frequency (22.5). Part V (parallel): *q*<sub>V</sub> and the zero of energy (25.2),
*q*<sub>T</sub>, *q*<sub>R</sub> (25.3), entropies from *Q* (26.2), Δ*E*<sub>0</sub> and *K* (26.3), *k* =
*κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup> (27.1).

## 4. Notation (`spec/notation.md`)

**Listed:** *k* rate constant, *E*<sub>a</sub>, *A* pre-exponential factor (§4); Δ<sup>‡</sup>*G*, Δ<sup>‡</sup>*H*, Δ<sup>‡</sup>*S*
(§4); *k*<sub>B</sub>, *h*, *c*, *N*<sub>A</sub>, *R* (§2); *μ* reduced mass (§5); *v* vibrational quantum number, *ν̃*
wavenumber (§6); *q*, *Q*, *β* (§7); *K* (§3); Δ*ν*<sub>g</sub> (3.1's change in the amount of gas, as Eq. 10.22).

**Decision 8 of the outline (approved 2026-11-15), as used here:**

- ***K*<sup>‡</sup>** as 27.1 defines it (reaction-coordinate factor taken out; per unit volume for a bimolecular
  gas reaction).
- **Δ<sup>‡</sup>*G*° with *c*°**: for a bimolecular reaction the Gibbs energy of activation refers to a
  standard concentration, *c*° = 1 mol L⁻¹ (used in Sections 10.3 and 10.4; cite, do not `\term` it), and
  carries the ° mark; Δ<sup>‡</sup>*S*° likewise, and its value depends on the choice of *c*° (say so, one
  sentence). For first-order steps, Section 11.1's unmarked Δ<sup>‡</sup>*G* stands (no standard state enters).
- ***κ***: transmission coefficient. **The decay constant *κ* of Section 15.2 (Eq. 15.5) is not written in this
  section** (the section structure's rule): describe tunneling in words and cite 15.2.
- ***β*** = 1/*k*<sub>B</sub>*T*, if needed.

**Not in notation.md; use these forms and list them in your note:**

- ***k*<sub>H</sub>/*k*<sub>D</sub>** for the isotope effect, the ratio of the rate constants for the light and the
  heavy isotope (15.2 wrote *k*<sub>cat,H</sub>/*k*<sub>cat,D</sub> for the enzyme; same convention).
- ***ν̃*(C–H)** and ***ν̃*(C–D)** for the stretching wavenumbers, or *ν̃*<sub>CH</sub>, *ν̃*<sub>CD</sub>; propose the form.
- **Δ<sup>‡</sup>*E*<sub>0</sub>** as 27.1 proposes it (the complex's lowest level above the reactants' lowest
  levels), for the barrier measured from the ground levels; the same form in both Chapter 27 sections.

**Collisions:**

- ***E*<sub>0</sub>**: never alone (zero-point energy in 15.3 and 19.1); write zero-point energies as ½*hcν̃* or in
  words, and the barrier as Δ<sup>‡</sup>*E*<sub>0</sub>.
- ***v***: the vibrational quantum number (*v* = 0) may appear; no rate of reaction *v* and no speed
  *v*<sub>rel</sub> in this section.
- ***σ***: no cross-section here; a symmetry number may appear in Δ<sup>‡</sup>*S*, as *σ* (25.3).
- ***A***: pre-exponential factor only (no Helmholtz energy).
- ***μ***: reduced mass only.
- ***k* and *k*<sub>B</sub>**: rate constant and Boltzmann constant; *k*<sub>f</sub> the force constant of 15.3 if needed.
- ***p***: pressure only (falloff at low pressure, 10.5).

**Terms** (`\term` once each): primary isotope effect, secondary isotope effect. Do not `\term` kinetic isotope
effect, tunneling (15.2), zero-point energy (15.1), reduced mass (15.3), entropy and enthalpy of activation,
Eyring equation (11.1), transition-state theory, transmission coefficient (27.1), falloff,
Lindemann–Hinshelwood mechanism (10.5), group frequency (22.5). If you name variational transition-state
theory or recrossing, do so in plain text.

## 5. Registry values (`SB/registry/data.json`)

The Part V values are being added now by a registry agent: read **in full** `work/ch25/registry_values.md`
(it covers all of Part V) and its numbers check `work/ch25/flags_registry.json` as soon as it exists and
**before you finalize any number**; every finding concerns every section, so decide in your script how to
handle any that touch you and say so in your note. Earlier notes: the Chapter 11 and Chapter 15 registry
notes for the kinetics and nuclide entries, `work/ch21/registry_values.md` (C–H stretches). No values are
copied into this packet; the data you need:

- **OH + CH<sub>4</sub>** (Quick example, C1): `kinetics.OH_CH4.arrhenius_jpl` (E, as 11.1); recompute 11.1's
  printed *A* and assert it. **OH + CD<sub>4</sub>** rate constants from the same JPL evaluation (N).
- **C–H and C–D stretches** (Worked example, Figure 1, C1): CH<sub>4</sub>
  (`species.CH4.vibrational_frequencies_cccbdb`, E; 22.5 printed C–H ranges, recompute what you reprint), a C–D
  stretch of CD<sub>4</sub> or CHD<sub>3</sub> (N); nuclide masses H-1, H-2, C-12 (E) for the reduced-mass scaling.
- **A measured primary C–H/C–D isotope effect without tunneling** (Worked example; N), at room temperature
  and, if available, at a second temperature (optional Figure 2, §1 change 3).
- **The deuterated drug** (entry; N, `materials`): the approved drug, the year of approval, and a measured
  pharmacokinetic comparison (half-lives or exposures of the deuterated and the ordinary compound) as the
  source states it. Print only what the source supports, with its hedges.
- **Soybean lipoxygenase** (`kinetics.soybean_lipoxygenase`, E): 15.2 printed its isotope effect and
  temperature; recompute with 15.2's keys and assert (`book/compute/ch15/ch15_02.py`).
- **Sucrose hydrolysis** (`kinetics.sucrose_hydrolysis`, E, C2): 11.1 printed Δ<sup>‡</sup>*H*, Δ<sup>‡</sup>*S* and the
  temperature; recompute and assert.
- **The standard concentration** *c*° (N, `standards`: a definition, not a measurement; 10.3's script set it to 1
  mol L⁻¹ in code; use the registry key if the agent adds it).
- **Body temperature** (P3, `materials.human_body`, E).
- **Constants:** `constants.k_B`, `N_A`, `h`, `c`, `m_u`, `R`.

**Missing, probably.** A value you need that is not there is proposed in your note with its source and added
to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s272-…}` from `compute/ch27/ch27_02.py`. Values earlier chapters
printed are recomputed from the registry in your own script and asserted. In matplotlib labels write ‡, ν̃,
subscripts and superscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use (in Chapter 27)

- **d ln *k*/d*T* applied to the Eyring equation** (outline). ln *k* = ln *T* + const − Δ<sup>‡</sup>*U*°/*RT* + …;
  d ln *T*/d*T* = 1/*T* and d(1/*T*)/d*T* = −1/*T*<sup>2</sup>, then multiply by *RT*<sup>2</sup> (Eq. 10.20, cite). Section
  11.1 explained the same rules in Chapter 11; Chapter 27 needs its own short note (first use in this chapter),
  two or three sentences, at the bimolecular derivation.
- **The ratio of two exponentials** (outline). e<sup>−*a*</sup>/e<sup>−*b*</sup> = e<sup>*b*−*a*</sup>, so in
  *k*<sub>H</sub>/*k*<sub>D</sub> the barrier heights enter only through their difference, the difference of the
  zero-point energies of the stretch that is lost; everything common to both cancels. One to three sentences
  where the isotope effect is assembled.
- **A square-root ratio of reduced masses** (15.3's Eq. 15.9, cite): *ν̃*(C–D)/*ν̃*(C–H) =
  [*μ*(C–H)/*μ*(C–D)]<sup>1/2</sup> for the same force constant; say which model of the C–H oscillator gives the
  masses (a C–H pair, or H against a much heavier rest, which gives 1/√2), in one sentence, no new note.

## 7. References to imitate for form, not content

`book/src/ch11_01.tex` (activation parameters, the sucrose Quick example, the Math notes on ln *k*),
`book/src/ch15_02.tex` (tunneling, lipoxygenase), `book/src/ch15_03.tex` (zero-point energies of H<sub>2</sub> and
D<sub>2</sub>), `book/src/ch10_04.tex` (*E*<sub>a</sub> from d ln *k*/d*T*, Eq. 10.22), their practice and solution
files, and `book/compute/ch11/ch11_01.py`, `book/compute/ch15/ch15_02.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch27_02.tex` | replace the placeholder; starts `\section{Entropy of activation and isotope effects}\label{sec-ch27-activation}` (numbers as 27.2) |
| `SB/src/ch27_02_practice.tex` | `\practicegroup{sec-ch27-activation}`, then `\practiceitem{prc-ch27-act-…}{…}` and `\challengeitem{chl-ch27-act-…}{…}` |
| `SB/src/ch27_02_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch27/ch27_02.py` | every number; writes `SB/compute/out/ch27_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch27_02_*` |
| `work/ch27/27-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P27.n and C27.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). Write **4–8 Practice items and
1–3 Challenges**, each with a full worked solution whose last line is a one-line answer, `\answer{…}`
(`spec/formatting.md` §10, 2026-11-15). The macro may not be defined in SB yet: then end each solution with a
line "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `act-`: `eq-ch27-act-…`, `fig-ch27-act-…`, `tab-ch27-act-…`,
`ex-ch27-act-…`, `der-ch27-act-…`, `prc-ch27-act-…`, `chl-ch27-act-…`. `\val` keys start with `s272-`. Number the
bimolecular Eyring equation with *c*° (`eq-ch27-act-bimol`), *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*
(`eq-ch27-act-ea`), the pre-exponential factor in terms of Δ<sup>‡</sup>*S*° (`eq-ch27-act-A`) and the primary
isotope effect from zero-point energies (`eq-ch27-act-kie`); the chapter reader may cite them. Do not edit the
chapter file `SB/src/ch27.tex`, the opener stub, the placeholders, Chapters 0–26, the style files or the build
scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`,
`quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`; copy
`tools/axe/audit_all.js` to `SB/audit_s272.js` and set its `FILTER` line there to
`/^(Ch27\.S2|Ch27|Ch27\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s272/html/index.html SB\audit_s272.js SB\axe_s272.json`;
read the result file; remove `axe.min.js` afterward. Pass: 0 violations, no page wider than 320 px. The
`static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and
never stop a server you did not start. Run `python -I tools/column_gaps.py sandboxes/s272/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text height
short because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s272/src/ch27_02.tex` and
meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write and Edit
tools. If the print build stops at `\chaptersummary` with "perhaps a missing \item", your section lacks its
`\keyidea`. Set the bimolecular Eyring equation and the *E*<sub>a</sub> derivation as aligned lines so they reflow
at 320 px; check that MathML reads ‡ with °, *k*<sub>H</sub>/*k*<sub>D</sub>, *ν̃*(C–H) and the isotope labels sensibly
(C–D, CD<sub>4</sub>; ²H as `${}^{2}\mathrm{H}$`). Wait for every build to finish before reporting. Render every
figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the section
introduces quantitative relations: *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*, the isotope effect from zero-point
energies). In this order:

- **Lead, as text.** After the entry (§11): the entropy of activation is the logarithm of a ratio of state
  counts, negative when two molecules become one complex; for a bimolecular reaction it needs a standard
  concentration, and *E*<sub>a</sub> exceeds Δ<sup>‡</sup>*H* by 2*RT*; in the ratio of the rate constants for H and D
  almost everything cancels except the zero-point energy of the bond that breaks, which sets an upper limit of
  several-fold at room temperature; tunneling can exceed it, and the theory fails where its assumptions do.
- **What the entropy of activation counts, as text.** "When two molecules join into one activated complex,
  the states of their separate translations and rotations are lost, and the entropy of activation is
  negative." Δ<sup>‡</sup>*S*° = *R* ln of the ratio of the complex's states to the reactants' (26.2's entropy from
  partition functions, cite; 4.1's *S* = *k*<sub>B</sub> ln *W*, cite), with the energy factors removed; 11.1's
  reading as the width of the pass (cite) for a first-order step is the same count, now with numbers in
  principle. Why the standard concentration enters: the translational partition function per unit volume of a
  reactant is a count of states per volume, so a ratio of counts for two molecules becoming one carries a
  volume, and a stated *c*° turns it into a number (`eq-ch27-act-bimol`: *k* = *κ*(*k*<sub>B</sub>*T*/*h*)(*c*°)<sup>−1</sup>
  exp(−Δ<sup>‡</sup>*G*°/*RT*), in L mol⁻¹ s⁻¹ with *c*° in mol L⁻¹). A different *c*° changes Δ<sup>‡</sup>*S*° but not
  *k* (one sentence).
- **Bimolecular reactions in the gas, as text with the Math note and the Quick example.** Apply
  d ln *k*/d*T* (the Math note of §6) to `eq-ch27-act-bimol`: the *T* in front gives *RT*, and the
  concentration standard state gives Δ<sup>‡</sup>*U*°; with Δ<sup>‡</sup>*H* = Δ<sup>‡</sup>*U* + Δ*ν*<sub>g</sub>*RT* and
  Δ*ν*<sub>g</sub> = −1 (cite Eq. 10.22 for the same bookkeeping), *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*
  (`eq-ch27-act-ea`), against *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT* for a first-order reaction (11.1, cite, not
  derived again). Then *A* = e<sup>2</sup>(*k*<sub>B</sub>*T*/*h*)(*c*°)<sup>−1</sup>exp(Δ<sup>‡</sup>*S*°/*R*) (`eq-ch27-act-A`).
  The script checks the 2*RT* numerically (§1 change 2). The Quick example follows.
- a **Quick example**: Δ<sup>‡</sup>*S*° of OH + CH<sub>4</sub> from its measured (JPL) *A* at 298 K, converted from
  cm³ molecule⁻¹ s⁻¹ to L mol⁻¹ s⁻¹ (the conversion of Section 10.1, cite), in four or five lines; the sign and size
  read in one sentence after the box (a count of states lost: three translations become rotations and
  vibrations, and the OH rotation is pinned). Keep it whole.
- **Heavy hydrogen reacts more slowly, as text with the Math note, Figure 1, the Worked example and the
  misconception.** In *K*<sup>‡</sup>(H)/*K*<sup>‡</sup>(D) the translational and rotational factors nearly cancel (the
  masses differ by little in a large molecule; one clause, with the script's size for CH<sub>4</sub> against CD<sub>4</sub>
  if you use them), the electronic structure is the same, and the barrier differs only through zero-point
  energies: the C–H stretch of the reactant becomes the motion over the pass and loses its zero-point energy,
  which is larger for C–H than for C–D (15.3, cite; its misconception about D<sub>2</sub>'s force constant, cite in a
  clause, not repeated). With the stretch's zero-point energy lost and the other modes unchanged,
  *k*<sub>H</sub>/*k*<sub>D</sub> ≈ exp[*hc*(*ν̃*(C–H) − *ν̃*(C–D))/2*k*<sub>B</sub>*T*] (`eq-ch27-act-kie`; the Math note on
  the ratio of exponentials), an upper limit of several-fold at room temperature for a **primary isotope
  effect** (`\term`), the bond to the isotope broken. Its temperature dependence: ln(*k*<sub>H</sub>/*k*<sub>D</sub>) falls
  as 1/*T*, so the effect shrinks on heating (the Your turn; optional Figure 2, §1 change 3). A **secondary
  isotope effect** (`\term`), with the isotope on a bond that is not broken, is much smaller, in one sentence
  with no number unless sourced. Limiting case: at high *T* the ratio approaches the small mass factors alone.
- **Figure 1** (`fig-ch27-act-zpe`, matplotlib, computed levels on a schematic profile): the potential energy
  along the reaction coordinate as a smooth model curve (said "schematic" in the caption), with the zero-point
  levels of the C–H and C–D stretches in the reactant valley drawn at their computed heights above the bottom,
  and the complex's levels at the top drawn equal for H and D (the stretch is gone there); the two barriers
  measured between lowest levels, Δ<sup>‡</sup>*E*<sub>0</sub>(H) < Δ<sup>‡</sup>*E*<sub>0</sub>(D), marked. Message: the
  difference in zero-point energy becomes a difference in barrier. Energies in kJ mol⁻¹ on the axis only for the
  levels (the curve has no numbers); alt text and long description in literal Unicode. CSV of the levels.
  Distinct from 27.1's Figure 1 (a pass with the complex's ladder): this one compares two isotopes.
- a **Worked example** (`ex-ch27-act-kie`): "How large can the primary isotope effect be for breaking a C–H
  bond at room temperature, and how does it compare with a measured value?" Method in a sentence; *ν̃*(C–H) from
  the stored CH<sub>4</sub> stretch (or the group-frequency range of 22.5, cite, said which), *ν̃*(C–D) from the
  reduced-mass scaling (the §6 note; the model stated), the zero-point difference in kJ mol⁻¹, the ratio; the
  measured value (§5) and what the comparison says (near the limit: the C–H bond breaks in the rate-determining
  step; well below: a bent or early complex keeps part of the zero-point energy; hedged as the source allows).
  *Your turn:* the same limit at a higher stated temperature, and why it shrinks, answer in brackets from the
  script.
- a **Common misconception** worded as the wrong idea: "It is tempting to think that deuterium reacts more
  slowly because the heavier atom moves more slowly over the barrier." Reply: in transition-state theory the
  rate of crossing is *k*<sub>B</sub>*T*/*h* for every complex, with no mass in it (27.1, cite); the main cause is the
  lower zero-point energy of the C–D bond, which leaves the deuterated molecule lower in its well and so raises
  the barrier measured from the lowest level (Figure 1). The mass enters the motion through the barrier, not
  over it (tunneling, next). The chapter varies its openers: 27.1 "Some students read …", 27.2 "It is tempting
  to think …". Not adjacent to the Worked example (text between them).
- **Through the barrier, as text.** Section 15.2 (cite) showed that a light particle can pass through a thin
  barrier and that deuterium does so far less readily; in the language of 27.1 tunneling makes the
  transmission coefficient *κ* larger than 1, more for H than for D, so isotope effects can exceed the
  zero-point limit. Soybean lipoxygenase's isotope effect (15.2, recomputed and asserted) against the limit of
  the Worked example at the same temperature, as a ratio, in one sentence; a small activation energy together
  with an isotope effect far above the limit is the sign 15.2 described (cite, in words; its decay constant is
  not written, §4).
- **Where the theory fails, as text.** Three assumptions and their failures, a few sentences each, hedged:
  recrossing, when complexes that reach the top turn back, makes *κ* < 1 (a flat, broad pass, collisions with
  solvent); nonequilibrium populations, when the reactants are not in thermal equilibrium among their own
  states, as in the low-pressure falloff of a unimolecular reaction (10.5, cite), where energized molecules react
  faster than collisions replace them; and complexes too floppy to count, when the pass has no single top (a
  radical recombination with no barrier), so the location of the "complex" must be chosen at the narrowest
  point of the flow (one clause; named in plain text if at all). Close with what the theory still gives: the
  order of magnitude of *A*, the sign and size of Δ<sup>‡</sup>*S*, and isotope effects within their limit (one
  balanced sentence, the section's last; no summary of the chapter or the book).
- an **In practice** box (optional, about 120 words; §1 change 1): "Isotope effects as a test of mechanism" — a
  measured primary isotope effect near the zero-point limit tells a chemist that the C–H bond breaks in the
  rate-determining step, and one near 1 that it does not; one sourced case **other than** the Worked example's
  measured value and other than the drug. Only with a registry source; otherwise leave it out.

Box count: Quick example, Worked example, Common misconception, optional In practice (three or four); never two
of a type adjacent and never two boxes back to back without text between. No A look back (Chapter 27's is in
27.1). No Derivation box (the *E*<sub>a</sub> derivation is short; keep it in the text). **No forward pointer** (this is
the last section).

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example: Δ<sup>‡</sup>*S* from
a measured *A* for a unimolecular gas reaction (a reaction of Chapter 10's registry, for example
N<sub>2</sub>O<sub>5</sub> or N<sub>2</sub>O<sub>4</sub> dissociation at its high-pressure limit) and Δ<sup>‡</sup>*S*° for a bimolecular one,
and the sign of each; Δ<sup>‡</sup>*H* from *E*<sub>a</sub> for a gas-phase bimolecular reaction at a stated temperature
(the 2*RT*, against the *RT* of a first-order step); the maximum primary isotope effect for O–H against O–D at
body temperature from a stated O–H stretch (enzyme catalysis); the isotope effect of the Worked example at two
temperatures and the ratio of the two (Math skill: the ratio of exponentials); whether a measured isotope
effect well above the zero-point limit points to tunneling (Section 15.2), with lipoxygenase or a stated case;
how Δ<sup>‡</sup>*S*° of OH + CH<sub>4</sub> changes if the standard concentration were 1 mol m⁻³ instead of 1 mol L⁻¹,
while *k* does not. **Challenges** (1–3): C1 the isotope effect of OH + CH<sub>4</sub> against OH + CD<sub>4</sub> computed
from the C–H and C–D stretches, compared with the evaluated rate constants (§5), and what the difference suggests
(several stretches change, tunneling, the complex keeps part of the zero-point energy; hedged); C2 the activation
parameters of the uncatalyzed sucrose hydrolysis of Section 11.1 read as a count of states lost, the factor
exp(Δ<sup>‡</sup>*S*/*R*) as a ratio of numbers of arrangements, stated with its limits (water held near the reacting
site is a hypothesis, as 11.1 said). Vary contexts (pharmacology, the atmosphere, enzymes, organic mechanism).
Each with a full worked solution whose numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: the isotope effect against
temperature with sliders for *ν̃*(C–H) and a tunneling factor, with the zero-point limit and the measured points
(the Worked example, Figure 1 and the optional Figure 2 are its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put
long qualifications after it rather than between subject and verb or verb and object; short fronted phrases and
varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Why does replacing hydrogen by deuterium slow a reaction several-fold, when the two isotopes have
  the same electrons and form the same bonds, and what else does the count of states in transition-state
  theory say about rates?
- **Answer:** The entropy of activation is a count of the states lost in forming the complex (negative when two
  molecules become one, with a standard concentration stated); in the ratio *k*<sub>H</sub>/*k*<sub>D</sub> almost
  everything cancels except the zero-point energy of the bond that breaks, which is larger for C–H, so the
  barrier from the lowest level is higher for C–D and the effect reaches several-fold at room temperature;
  tunneling can push it further, and the theory fails where complexes recross, reactants are out of
  equilibrium, or no single pass exists.
- **Steps** (one per subsection):
  1. What the entropy of activation counts (Δ<sup>‡</sup>*S*° as a ratio of states; *c*°).
  2. Bimolecular reactions in the gas (*E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*; the Quick example).
  3. Heavy hydrogen reacts more slowly (the zero-point limit; Figure 1; the Worked example; the misconception).
  4. Through the barrier (tunneling as *κ* > 1; lipoxygenase cited).
  5. Where the theory fails (recrossing, nonequilibrium populations, floppy complexes).
- **Entry: a striking application** (the section structure's). A drug in which the hydrogen atoms at the site
  where the liver attacks it are replaced by deuterium is broken down more slowly and lasts longer in the body,
  and such a drug has been approved (registry source and numbers, worded as the source states). The reason is a
  zero-point energy. By the end of the first page the reader knows that the section explains this, and that the
  same counting gives the entropy of activation. The other Chapter 27 entry differs: 27.1 opens with its result
  (collision theory recovered for two atoms).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20; Part IV from `book/src`)

Cite by label; never teach again; never reuse an earlier worked example.

- **11.1** (`sec-ch11-collisions`): Eqs. 11.5, 11.6 (`eq-ch11-cls-eyring`, `eq-ch11-cls-eyringhs`); entropy and
  enthalpy of activation (terms); *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT* and *A* = e(*k*<sub>B</sub>*T*/*h*)exp(Δ<sup>‡</sup>*S*/*R*)
  for a first-order reaction in solution (text, with a Math note on ln and derivatives); "no standard
  concentration enters, so Δ<sup>‡</sup>*G* carries no standard-state mark" for first order; a negative Δ<sup>‡</sup>*S*
  read as a narrow pass; sucrose's Δ<sup>‡</sup>*H*, Δ<sup>‡</sup>*S*, Quick example and half-life (not yours to redo);
  Table 11.1 (`tab-ch11-cls-steric`, OH + CH<sub>4</sub> on JPL values).
- **10.1, 10.3, 10.4, 10.5** (`sec-ch10-rates`, `sec-ch10-sequence`, `sec-ch10-arrhenius`,
  `sec-ch10-mechanisms`): units of rate constants and their conversion; *K*<sub>c</sub>, *K* and *c*°; Eq. 10.20
  (`eq-ch10-arr-ea`), Eq. 10.22 (`eq-ch10-arr-diff`, Δ*ν*<sub>g</sub>*RT*), Figure 10.7 (OH + CH<sub>4</sub>, IUPAC);
  the Lindemann–Hinshelwood mechanism (`eq-ch10-mec-lind`), falloff (`eq-ch10-mec-falloff`, Figure 10.10).
- **15.2** (`sec-ch15-tunneling`): tunneling, the decay inside a barrier (Eq. 15.5, *κ*, not written here),
  Eq. 15.6, the kinetic isotope effect (term), soybean lipoxygenase and its double mutant, "a small activation
  energy together with a large isotope effect is usually read as a sign of hydrogen tunneling",
  `chl-ch15-tun-kie`.
- **15.3** (`sec-ch15-oscillator`): reduced mass (`eq-ch15-osc-mu`), Eq. 15.9 (`eq-ch15-osc-omega`), Eq. 15.10
  (`eq-ch15-osc-energy`), zero-point energies of H<sub>2</sub> and D<sub>2</sub> and their difference, the misconception
  about D<sub>2</sub>'s force constant, `prc-ch15-osc-isotope` (DCl's wavenumber from HCl's; not yours).
- **22.5** (`sec-ch22-normalmodes`): group frequency (term), Table `tab-ch22-nor-groups` with C–H stretches.
- **4.1** (`sec-ch04-spontaneous`): *S* = *k*<sub>B</sub> ln *W*.
- **11.2** (`sec-ch11-catalysis`): enzymes and *k*<sub>cat</sub> (context for O–H/O–D).

Molecules and data already used elsewhere: OH + CH<sub>4</sub> (10.4 IUPAC Arrhenius plot; 11.1 JPL steric factor);
sucrose (11.1); lipoxygenase and its isotope effect (15.2); H<sub>2</sub>/D<sub>2</sub> zero-point energies (15.3); DCl
(15.3 practice); HD exchange equilibrium (26.3, parallel). Nothing on primary or secondary isotope effects from
zero-point energies, *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT* or the standard concentration in transition-state theory exists
before Part V.
