# Section packet: 25.3 Translation and rotation

Chapter 25 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–24 are
merged and edited (Parts I–IV are complete in draft). Part V (Chapters 25–27) is being packeted and
written in parallel, so no Part V section exists in `book/` yet. You work only in your sandbox
`sandboxes/s253/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part V only, and its references into Chapters 0–24 print the right numbers as
plain text, without links. Read Chapters 0–24 in `ROOT/book/src`. Every other Part V section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Values of
earlier chapters do not load in a short book: if you print a value an earlier chapter printed,
compute it in your own script from the registry with the same keys and rounding, and assert in the
script that it matches what that chapter prints. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part V belongs to semester 2 and closes the book.

## 1. Assignment

- **Section:** 25.3 *Translation and rotation*, Chapter 25 *Partition functions*, the third of four
  sections. **It delivers the second clause of the chapter's "Why it matters"**: an N<sub>2</sub> molecule
  in room air is spread over many rotational levels (the number of levels holding most molecules, or
  *q*<sub>R</sub>, from your script). It also keeps **Section 4.2's promise** that "light molecules
  boiling at a few kelvin are a special case that the statistical treatment of Chapter 25 explains".
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. Six subsections and four boxes in 4 pages are tight; a fair split: 250 on the lead and
  the entry; 200 on the product of four factors; 600 on translation with its two Math notes; 400 on
  states per molecule with the Quick example; 550 on rotation with Figure 1; 350 on the Worked example;
  350 on symmetry numbers with the misconception; 400 on two kinds of hydrogen with Figure 2; 150 on
  the In practice.
- **Outline row, verbatim** (`outline/part5_statmech.md`, draft 0.2, approved by the
  editor-in-chief on 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 25.3 | Translation and rotation | 4 | Factorizing *q* into translational, rotational, vibrational and electronic parts; the translational partition function from the levels of Section 15.1 and the thermal wavelength *Λ*; *q*<sub>T</sub>/*N* as the number of states per molecule, and why it is small for a cold light vapor (He and H<sub>2</sub> at their boiling points, keeping the promise of Section 4.2); the rotational partition function, its high-temperature form and *Θ*<sub>R</sub>; normalized rotational populations (the unnormalized ratio and *J*<sub>max</sub> are cited from Section 22.2); the symmetry number as the count of rotations of the point group (Section 21.1); ortho- and para-hydrogen from the spin counts of Section 18.3 and the spin statistics of Section 22.4, their equilibrium ratio against temperature and their slow conversion | Replacing a sum by an integral; the Gaussian integral |

- **Section structure** (`outline/part5_sections.md`, approved): Key idea "Translational and rotational
  levels lie so close together that their sums become integrals; a molecule in an ordinary gas reaches
  an enormous number of translational states, a cold light atom only a few, and symmetry and nuclear
  spin decide which rotational states exist." Entry (result first): a nitrogen molecule in a liter of
  room air can reach a number of translational states so large that the chance of two molecules sharing
  one is negligible, while a helium atom at its boiling point has only a few to choose from (ratios
  from the script); this is the reason Section 4.2 found helium and hydrogen far below Trouton's rule.
  Six subsections, kept in this order (§10). The Key idea may be reworded (at most about 30 words),
  not changed in substance. **Word the Trouton link with care**: the vapor of a cold light substance
  has few states per molecule to spread over, which is why its entropy of vaporization is low; the
  entropy numbers belong to 26.2 (a Practice item there). Say "much of the shortfall" or what the
  physics supports, not that this alone explains it, and cite 4.2's own volume correction (nitrogen)
  in a clause, since part of the low-temperature shortfall is the vapor's small volume that 4.2 already
  removed.
- **Titles.** Under the revised rule 4 standard names stay: "Translation and rotation" (approved).
  Do not use Atkins 13B.2's "The translational contribution" or "The rotational contribution", or its
  13B.2(a) and (b) subheadings, as headings. Working subsection titles below; "Two kinds of hydrogen" is
  fine, "Ortho- and para-hydrogen" is a standard name and also fine.
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "at room temperature almost
  every N<sub>2</sub> molecule in the air is in its lowest vibrational level but spread over many
  rotational levels; one formula, the Boltzmann distribution, predicts these populations and with them
  the heat capacity of air." **You deliver "spread over many rotational levels"** with a number from
  your script (in the Worked example or the rotation subsection). Do not repeat the opener's sentence;
  refer back to it in a clause.

## 2. Neighbors

**Before this section (Chapter 25):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 25.1 | The Boltzmann distribution | 4 | Configurations and weights; dominance of the most probable configuration; the ratio *N*<sub>*i*</sub>/*N*<sub>*j*</sub> = (*g*<sub>*i*</sub>/*g*<sub>*j*</sub>) exp(−(*ε*<sub>*i*</sub> − *ε*<sub>*j*</sub>)/*k*<sub>B</sub>*T*) from the surroundings' count; *β* = 1/*k*<sub>B</sub>*T* | Factorials and Stirling's approximation; the exponential and the logarithm as inverse functions |
| 25.2 | The molecular partition function | 4 | *q* as the normalizing sum and the effective number of states; *g*<sub>*i*</sub>; limits; zero of energy; a halogen atom's doublet; electronic partition functions; *q*<sub>V</sub> and *Θ*<sub>V</sub>; a product over normal modes | The sum of a geometric series; e<sup>−*x*</sup> for large and small *x* |

**After this section (Chapter 25):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 25.4 | Mean energy and heat capacity | 5 | ⟨*ε*⟩ = −d ln *q*/d*β*; 3/2 *k*<sub>B</sub>*T* and Eq. 13.9 recovered; equipartition; *C*<sub>*V*,m</sub>; N<sub>2</sub> and CO<sub>2</sub>; a diatomic gas from a few kelvin to thousands; Einstein's function; the two-level (Schottky) peak; the heat capacity of hydrogen and the ortho–para puzzle | Derivative of the logarithm of a function; the chain rule from *β* to *T* |

25.1, 25.2 and 25.4 are written at the same time and are placeholders in SB. Planned Key ideas (not
final): 25.1, the configuration with populations falling exponentially has by far the most
microstates, and the ratio of two populations is exp(−Δ*ε*/*k*<sub>B</sub>*T*); 25.2, *q*, the sum of the
Boltzmann factors of a molecule's states, is the number of states it can effectively reach, and for
widely spaced levels it is a short sum (*q*<sub>V</sub> = 1/(1 − e<sup>−*Θ*<sub>V</sub>/*T*</sup>), *q*<sub>E</sub> ≈ the
ground degeneracy); 25.4, the mean energy is −d ln *q*/d*β*, so each motion adds its share to the heat
capacity once *k*<sub>B</sub>*T* reaches its spacing. **You build on 25.1 and 25.2**: restate *q* as the sum
of Boltzmann factors in a sentence and cite `sec-ch25-partition` for its definition and the vibrational
and electronic factors, never their equations. **25.4 builds on you**: it differentiates your
*q*<sub>T</sub> (3/2 *k*<sub>B</sub>*T*) and *q*<sub>R</sub> (rotational heat capacity) and computes hydrogen's
heat capacity from your ortho and para level sets; 26.1 uses your *q*<sub>T</sub>/*N* ≫ 1 as the condition
for *Q* = *q*<sup>*N*</sup>/*N*!; 26.2 builds the Sackur–Tetrode equation on your *Λ*; 26.3 uses your
symmetry numbers for H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD. None of them can cite your equations.

**Who owns what in Part V.** All nine sections are written in parallel, each in its own sandbox. Cite
the others only by section label, never their equations, figures, tables, boxes or `\val` keys. The
owners in this table are the same in all four Chapter 25 packets.

| Topic | Owner |
| --- | --- |
| Microstates and macrostates of two dice (a bridge, not new terms); configurations and weights over energy levels, *W* = *N*!/∏*N*<sub>*i*</sub>!; the dominance of the most probable configuration; the ratio argument for the Boltzmann distribution; *β* as the name of 1/*k*<sub>B</sub>*T*; terms *Boltzmann distribution*, *configuration*, *weight*, *most probable configuration*; the chapter's A look back (Boltzmann's counting and the grave) | 25.1 (`sec-ch25-boltzmann`) |
| Definition of *q* and its reading as the effective number of states; the zero of energy; electronic and vibrational partition functions; *Θ*<sub>V</sub>; the two-level system (its *q* and populations); a polyatomic *q*<sub>V</sub> as a product over modes; term *partition function* (*molecular partition function*) | 25.2 (`sec-ch25-partition`) |
| **Factorization of *q*; *q*<sub>T</sub>, *Λ*; *q*<sub>T</sub>/*N*; *q*<sub>R</sub>, *Θ*<sub>R</sub>, symmetry number *σ*; normalized rotational populations; ortho- and para-hydrogen and their equilibrium; the conversion heat of normal hydrogen (In practice); the Maxwell–Boltzmann distribution derived (a Challenge)** | **25.3** (`sec-ch25-transrot`) |
| ⟨*ε*⟩ = −d ln *q*/d*β*; equipartition as a limit (term *equipartition theorem*); molecular heat capacities of gases; the two-level (Schottky) peak; hydrogen's heat capacity | 25.4 (`sec-ch25-energy`) |
| Ensembles, *Q*, energy fluctuations, *Q* = *q*<sup>*N*</sup>/*N*!, *B*(*T*) from the potential | 26.1 (`sec-ch26-canonical`) |
| *S* from *Q*, the Sackur–Tetrode equation, statistical against calorimetric entropy, mixing as a count | 26.2 (`sec-ch26-entropy`) |
| *A*, *p*, *H*, *G* from *Q*; *G*<sub>m</sub>° from *q*; *K* from partition functions; Δ*E*<sub>0</sub>; I<sub>2</sub> dissociation, H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD | 26.3 (`sec-ch26-equilibrium`) |
| *K*<sup>‡</sup>, *k*<sub>B</sub>*T*/*h*, the Eyring equation derived, *κ*, steric factor counted | 27.1 (`sec-ch27-rates`) |
| Δ<sup>‡</sup>*S* as a count, *c*°, *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*, isotope effects, limits of TST | 27.2 (`sec-ch27-activation`) |

So in this section: the translational and rotational sums, their meaning as counts, symmetry and
hydrogen's two forms. No mean energy, no heat capacity (25.4; hydrogen's heat capacity is 25.4's
figure, do not draw it), no entropy (26.2: no Sackur–Tetrode, no entropy of vaporization in numbers),
no *N*! and no *Q* (26.1; do not say that *q*<sub>T</sub>/*N* ≫ 1 justifies dividing by *N*!), no *K*
(26.3). The unnormalized rotational populations and *J*<sub>max</sub> are 22.2's; you normalize them.
Nuclear spin statistics for N<sub>2</sub> and O<sub>2</sub> are 22.4's: cite, do not repeat.

**Chapter 25's shared examples, so that no calculation is done twice.** 25.1: two dice, a small model
ladder, population ratios. 25.2: a chlorine atom's doublet, O<sub>2</sub>'s electronic states, the
vibrational ladders of N<sub>2</sub> and I<sub>2</sub>, Table of *Θ*<sub>V</sub>, CO<sub>2</sub>'s *q*<sub>V</sub>. **25.3:
N<sub>2</sub> in room air (*q*<sub>T</sub>, *q*<sub>R</sub>, states per molecule: the entry and the Worked example),
helium at its boiling point (Quick example), hydrogen at its boiling point (text), HCl (Your turn),
Table 1 of *Θ*<sub>R</sub>, *σ* and *q*<sub>R</sub>, ortho- and para-hydrogen (Figure 2, the In practice).**
25.4: N<sub>2</sub>'s heat capacity term by term, CO<sub>2</sub>'s bend, the two-level peak, hydrogen's heat
capacity (it uses your level sets, computes its own numbers). 26.2: argon and the noble gases
(Sackur–Tetrode), N<sub>2</sub>'s entropy. Your N<sub>2</sub> numbers are not 25.4's: you compute *q*, it computes
energies and heat capacities.

**Chapter-wide rules for Chapter 25** (all four packets carry them):

- **Heat in words.** *q* is the partition function in every Part V section, so heat is written in
  words ("the energy transferred as heat", "the heat released"); in the In practice write "the heat
  released by the conversion". The reaction quotient, where needed, is *Q*<sub>r</sub>.
- **Units.** Level energies of molecules as wavenumbers in cm⁻¹ or as characteristic temperatures in K
  where a spectroscopic constant is the input, in J per molecule where *k*<sub>B</sub>*T* is the
  comparison, and in kJ mol⁻¹ beside them where a Part I quantity is compared (the In practice);
  temperatures in K; volumes in L for samples, m³ inside *Λ*³.
- **Characteristic temperatures, one convention for the chapter:** *Θ*<sub>V</sub> = *hc*ν̃<sub>e</sub>/*k*<sub>B</sub>
  from the harmonic wavenumber ν̃<sub>e</sub> (22.3's Eq. 22.12, the ν̃ of Table 15.3) and
  *Θ*<sub>R</sub> = *hcB̃*<sub>e</sub>/*k*<sub>B</sub> from the equilibrium rotational constant, both from
  `diatomic_constants_X_huber_herzberg`, said once in each section that uses them (harmonic oscillator
  and rigid rotor as models; the anharmonic and distortion corrections named in a clause where a
  comparison with tabulated data needs them). Table 22.2 printed *B̃*<sub>0</sub>; say in a clause that you
  use *B̃*<sub>e</sub> and that the two differ slightly (cite 22.2).
- **Part III–IV conventions.** Vectors with `\vect{}`. Constants in the text at four figures; more digits
  only inside a chain that needs them, said where it happens. Measured ionization energies at
  0.001 eV. Four-digit numbers ungrouped (2500, not 2,500; thousands commas in prose from 10,000 up).
  Never a `\val` key whose value has a thousands comma inside `\SI` or `\num`: write
  `\val{key}~\si{unit}`, and run `python -I tools/si_comma_check.py SB` before your final builds.
  Very large counts (*q*<sub>T</sub>) in scientific notation in math mode.
- **Measured, computed by our script, or computed elsewhere:** text and captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms
  of §4 below.
- **History** (names, dates, "first") only with a checked source in the registry's `history` section.
- **Proportion.** The editor-in-chief removed an overgrown In practice box and a figure from Part III:
  keep boxes short, and let every figure do one job.

## 3. Prerequisites the reader brings

Part V (parallel): the Boltzmann distribution (25.1); *q*, its reading as a count, *q*<sub>V</sub>,
*q*<sub>E</sub> (25.2). Part I: the ideal gas, *pV* = *Nk*<sub>B</sub>*T* (1.1); the Maxwell–Boltzmann
distribution stated without derivation (1.2, Eq. 1.13); Trouton's rule and its exceptions, with
helium and hydrogen far below it and the volume correction for nitrogen (4.2, Figure 4.4). Part III:
the particle in a box, *E*<sub>*n*</sub> = *n*²*h*²/8*mL*² (15.1, Eq. 15.1); energies that add direction by
direction in a box (15.2, Eq. 15.4); matter waves, the de Broglie wavelength (13.4); the rigid rotor,
*E*<sub>*J*</sub> = *J*(*J* + 1)ħ²/2*I* and 2*J* + 1 states per level (16.3, Eq. 16.18); indistinguishable
particles, symmetric and antisymmetric spin functions of two spin-½ particles, and that protons obey the
same antisymmetry as electrons (18.3); the Gaussian (12.2, 15.3's Math note). Part IV: point groups and
their rotations (21.1); rotational terms *F̃*(*J*) = *B̃J*(*J* + 1) (22.2, Eq. 22.6), *B̃* from the moment of
inertia (Eq. 22.7), the three kinds of rotor and the constants *B̃* and *C̃* of ammonia, unnormalized
populations (Eq. 22.10) and *J*<sub>max</sub> (Eq. 22.11), Table 22.2; exchange of two nuclei as an
inversion, nuclear spin statistics of N<sub>2</sub> and ¹⁶O<sub>2</sub> (22.4); nuclear spin quantum number
*I* (24.1).

## 4. Notation (`spec/notation.md`)

**Listed:** *q* (§7), *Θ*<sub>R</sub> (§7), *g*<sub>*i*</sub> (§7), *k*<sub>B</sub>, *h*, *c*, *N*<sub>A</sub> (§2); *J*
rotational quantum number and *B̃* (§6); *p*, *V*, *T* (§3); *m* mass of a molecule; *M* molar mass.

**Approved for Part V (outline decision 8; not yet in notation.md, list them in your note as used):**

- ***Λ*** for the **thermal wavelength**, *Λ* = *h*/(2π*mk*<sub>B</sub>*T*)<sup>1/2</sup> (`eq-ch25-trr-lambda`),
  written `\Lambda` (the book's default upright capital Greek, as 13.3's `\Theta_\mathrm{E}` and 7.3's
  `\Pi`; no `\mathit`). 23.1 used Λ as an upright axial quantum-number label for molecular states; it
  does not appear here.
- ***σ*** for the **symmetry number**. *σ* is 1.2's collision cross-section (does not appear here), the
  Lennard-Jones size parameter (Part I, does not appear), σ orbitals and bonds (19.x, do not mention),
  and **the mirror planes σ, σ<sub>v</sub>, σ<sub>h</sub> of 21.1, which this section must not print**: write
  "mirror planes" in words when you count operations, and give the point groups by their labels
  (C<sub>2v</sub>, C<sub>3v</sub>, T<sub>d</sub>, D<sub>∞h</sub>), whose subscripts are not symbols.
- *N*<sub>*J*</sub>/*N* for the fraction in rotational level *J* (populations *N*<sub>*i*</sub>, no *p*<sub>*i*</sub>);
  *ε* for molecular energies.

**Not in notation.md; use these forms and list them in your note:**

- ***q*<sub>T</sub>, *q*<sub>R</sub>** (upright subscripts), as 25.2's *q*<sub>V</sub>, *q*<sub>E</sub>; *q*<sub>T</sub>/*N* in
  words "the number of translational states per molecule".
- ***Θ*<sub>R</sub> = *hcB̃*/*k*<sub>B</sub>** (`eq-ch25-trr-thetar`), `\Theta_\mathrm{R}`.
- **Three rotational constants of a nonlinear molecule:** *Ã*, *B̃*, *C̃* in cm⁻¹ (22.2 used *B̃* and *C̃* for
  ammonia; *Ã* is new: propose it; the tilde separates it from the Helmholtz energy *A* and the
  absorbance *A*, which do not appear).
- **Box quantum numbers** *n*<sub>*x*</sub>, *n*<sub>*y*</sub>, *n*<sub>*z*</sub> (15.2's form) and the box length *L*
  (15.1); *V* = *L*³.

**Collisions to resolve in this section:**

- ***β*:** do not write *β* = 1/*k*<sub>B</sub>*T* in this section; write Boltzmann factors with
  *k*<sub>B</sub>*T*, so that the two-proton spin states can be described as 18.3 does. Even so, name the
  spin states in words ("the three symmetric spin states", "the one antisymmetric spin state") rather
  than printing α and β, which keeps the section safe for a later edit.
- ***I*:** the moment of inertia (16.3, 22.2) and the nuclear spin quantum number (24.1, your D<sub>2</sub>
  Challenge) would meet. Write *Θ*<sub>R</sub> and *q*<sub>R</sub> through *B̃* only (Eq. 22.7 links *B̃* to the
  moment of inertia: cite it in words) and do not print the symbol *I* for the moment of inertia; the
  nuclear spin quantum number may then be *I* as in 24.1, defined at its use.
- ***v*:** speed (your Maxwell–Boltzmann Challenge, *v*, *v*<sub>*x*</sub>) and the vibrational quantum number
  would meet; write the vibrational factor only as *q*<sub>V</sub> and "the vibrational ground level", never
  "*v* = 0".
- ***σ*** (above); ***Λ*** (above); ***m*** mass of one molecule, ***M*** molar mass (1.2's usage); ***L***
  box length (not the Avogadro constant, which is *N*<sub>A</sub>).
- ***J*** is the rotational quantum number here; 25.2's atomic *J* does not appear.

**Terms** (`\term` once each): translational partition function, thermal wavelength, rotational
partition function, characteristic rotational temperature (or rotational temperature, one name, the
other once), symmetry number, ortho-hydrogen, para-hydrogen. Do not `\term` particle in a box (15.1),
rigid rotor (16.3), rotational constant (22.2), nuclear spin statistics (22.4), point group (21.1),
indistinguishable particles, antisymmetric wavefunction (18.3), Gaussian, Maxwell–Boltzmann distribution
(1.2), Trouton's rule (4.2), partition function (25.2).

## 5. Registry values (`SB/registry/data.json`)

The Part V values are being added now by a registry agent: read **in full**
`work/ch25/registry_values.md` (it covers all of Part V) and its numbers check
`work/ch25/flags_registry.json` as soon as it exists and **before you finalize any number**; every
finding concerns every section, so decide in your script how to handle any that touch you and say so in
your note. Earlier notes, for keys you share: `work/ch21/registry_values.md` (Part IV: rotational
constants, nuclear spins), `work/ch15/registry_values.md` (nuclide masses), `work/ch23/registry_values.md`
(nuclear spins of 24.1). No values are copied into this packet; the data you need:

- **Diatomic constants** (*Θ*<sub>R</sub>, Table 1, Figure 1, the Worked example, Your turn, Figure 2):
  N<sub>2</sub>, HCl, CO, O<sub>2</sub>, H<sub>2</sub>, D<sub>2</sub> (E: `species.X.diatomic_constants_X_huber_herzberg`,
  *B̃*<sub>e</sub>). Table 22.2 printed *B̃*<sub>0</sub> of HF, HCl, HBr, HI, CO and N<sub>2</sub>: if you print any of
  those, recompute and match.
- **Nonlinear molecules** (symmetry numbers, a Practice item): NH<sub>3</sub>, CH<sub>4</sub>, CO<sub>2</sub>
  rotational constants (E: `rotational_constants_cccbdb`); **H<sub>2</sub>O rotational constants** (N, being
  added); 22.2 printed ammonia's and methane's constants (`s222-nh3-b`, `s222-nh3-c`, `s222-ch4-b`):
  recompute and match if you print them.
- **Masses** (*Λ*): molar masses of He, Ar, N<sub>2</sub>, H<sub>2</sub> (E: `species.X.molar_mass`) or nuclide
  masses (`nuclides`); `constants.m_u` if you go from u to kg.
- **Boiling points** (entry, Quick example): normal boiling points of He and H<sub>2</sub> (E:
  `species.X.saturation_enthalpies`, which also holds the enthalpies of vaporization for the In
  practice); 4.2 printed them (`s42-tr-he-…`, `s42-tr-h2-…`): recompute and match. The pressure at the
  boiling point is the one the entry was measured at (1 atm = 101.325 kPa, from `standards` or the
  entry; say so).
- **Nuclear spins** of ¹H and ²H (E: `nuclides.H-1.spin_parity_nubase2020`, `H-2`).
- **Ortho–para conversion in liquid-hydrogen storage** (In practice): N, `materials`, being added
  (the boil-off problem and the use of a catalyst in liquefaction, with a source). The heat itself you
  compute (§10).
- **Photograph (chosen by the editor-in-chief, recorded):**
  `book/figures/thirdparty/lh2_sphere_artemis2_lc39b_2026.jpg` (copy it into `SB/figures/thirdparty/`
  if the sandbox lacks it), NASA, public domain, 2026; its `registry/images.json` entry says
  `"used_in": "Section 25.3 (planned)"`. It shows a liquid-hydrogen storage sphere at Launch Complex 39B
  with the Artemis II rocket behind it, landscape (1800 × 1191 pixels). The sphere's capacity is a
  number: print it only through `\val` from a registry entry (the images.json record or a `materials`
  entry; if neither holds it with a source, leave the capacity out of the caption and say so in your
  note). Use it as a numbered figure (`fig-ch25-trr-sphere`) with `\figphoto{file}{short alt}{long
  description}`, inside the In practice box or directly beside it; full text width (`figure*`) is fine
  if one column makes the sphere too small. Finding-first caption that carries the point of the box
  (stored liquid hydrogen must be converted to para before storage, or the heat of conversion boils it
  off), alt text and a long description (literal Unicode) that names the sphere, the rocket and the
  setting. The credit is generated from images.json. Update the images.json entry's `used_in` in SB to
  the final figure number and say so in your note. Look at the image before using it (§1a).
- **Room conditions** for the entry and the Worked example: a temperature and pressure chosen and said
  so (298.15 K only where the standard temperature is meant; `standards.p_standard` for 1 bar), or the
  `materials.dry_air` entry that earlier sections used.
- **Constants:** `constants.k_B`, `h`, `c`, `N_A`, `m_u`.

**Missing, probably.** A source that names the catalysts of ortho–para conversion (iron oxide or
other paramagnetic catalysts): only if the registry entry gives it; otherwise "a catalyst" in words. A
value you need that is not there is proposed in your note with its source and added to SB's registry
with full source, never typed into the text.

Every number reaches the text through `\val{s253-…}` from `compute/ch25/ch25_03.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write °, *,
Greek letters and subscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

- **Replacing a sum by an integral** (Math note, outline): when the terms change little from one *n* to
  the next, the sum Σ*f*(*n*) is the area of unit-width bars and equals ∫*f*(*n*)d*n* to a good
  approximation (0.2's integral as an area, cite); the condition is that the step in the exponent is far
  below 1 (for translation, *h*²/8*mL*²*k*<sub>B</sub>*T* ≪ 1, a number from the script). Used twice:
  translation, then rotation (for rotation, substitute *u* = *J*(*J* + 1), d*u* = (2*J* + 1)d*J*, and say
  the condition *T* ≫ *Θ*<sub>R</sub>); explain once, at translation, and only name the substitution at
  rotation (`spec/voice_textbook.md` §6 item 5).
- **The Gaussian integral** (Math note, outline): ∫<sub>0</sub><sup>∞</sup>e<sup>−*an*²</sup>d*n* = ½(π/*a*)<sup>1/2</sup>,
  stated with its picture (half the area under 12.2's bell, cite Eq. 12.8 and 15.3's Math note); no
  derivation (the polar-coordinate trick stays out, or goes to a Challenge if you want).
- **Powers of a product:** *q*<sub>T</sub> = (one-dimensional factor)³ uses (*ab*)³ = *a*³*b*³ and *L*³ = *V*,
  one clause.

## 7. References to imitate for form, not content

`book/src/ch15_01.tex` and `book/src/ch15_02.tex` (box levels, energies that add direction by
direction), `book/src/ch16_03.tex` (the rotor; Example 16.3 is HCl's first step: not yours, but your Your
turn on HCl cites it), `book/src/ch22_02.tex` (rotational terms, Eq. 22.10 and *J*<sub>max</sub>, Table 22.2
and its misconception), `book/src/ch22_04.tex` (the subsection "Lines that alternate in strength": the
exchange argument you extend to fermions), `book/src/ch18_03.tex` (spin functions and the antisymmetry
of protons), `book/src/ch21_01.tex` (point groups; how 21.1 counts rotations), `book/src/ch04_02.tex`
(Trouton's exceptions and the promise you keep), their practice and solution files, and
`book/compute/ch22/ch22_02.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch25_03.tex` | replace the placeholder; starts `\section{Translation and rotation}\label{sec-ch25-transrot}` (numbers as 25.3) |
| `SB/src/ch25_03_practice.tex` | `\practicegroup{sec-ch25-transrot}`, then `\practiceitem{prc-ch25-trr-…}{…}` and `\challengeitem{chl-ch25-trr-…}{…}` |
| `SB/src/ch25_03_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch25/ch25_03.py` | every number; writes `SB/compute/out/ch25_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch25_03_*` |
| `work/ch25/25-03/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P25.n and C25.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). In your prose call them
Practice items and Challenges. Write **4–8 Practice items and 1–3 Challenges**, each with a full worked
solution whose last line is a one-line answer, `\answer{…}` (`spec/formatting.md` §10, 2026-11-15). The
macro is not defined in SB yet: end each solution with a line "Answer: …" and the orchestrator
converts it.

Labels, hyphens only, free part starting with `trr-`: `eq-ch25-trr-…`, `fig-ch25-trr-…`,
`tab-ch25-trr-…`, `ex-ch25-trr-…`, `der-ch25-trr-…`, `prc-ch25-trr-…`, `chl-ch25-trr-…`. `\val` keys
start with `s253-`. Number the product of factors (`eq-ch25-trr-product`), the thermal wavelength
(`eq-ch25-trr-lambda`), *q*<sub>T</sub> = *V*/*Λ*³ (`eq-ch25-trr-qt`), *Θ*<sub>R</sub> (`eq-ch25-trr-thetar`),
the rotational sum (`eq-ch25-trr-qrsum`) and its high-temperature form *q*<sub>R</sub> = *T*/*σΘ*<sub>R</sub>
(`eq-ch25-trr-qr`); later sections and the chapter reader may cite them. Do not edit the chapter file
`SB/src/ch25.tex`, the opener stub, the placeholders, Chapters 0–24, the style files or the build
scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`,
`quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and
`mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`;
copy `tools/axe/audit_all.js` to `SB/audit_s253.js` and set its `FILTER` line there to
`/^(Ch25\.S3|Ch25|Ch25\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s253/html/index.html SB\audit_s253.js SB\axe_s253.json`;
read the result file; remove `axe.min.js` afterward. The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s253/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s253/src/ch25_03.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read *Λ*,
*Λ*³, the integral with its limits, the sum over *J* with (2*J* + 1), the point-group labels and the
isotope labels (${}^{1}\mathrm{H}$) sensibly; set the nonlinear-rotor *q*<sub>R</sub> and the Gaussian
result as `align` lines if they exceed about 300 px. Table 1 needs a marked header row, at most six or
seven columns, quantity-calculus headings (*Θ*<sub>R</sub>/K) and right-aligned numeric cells in HTML.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: *Λ*, *q*<sub>T</sub>, *q*<sub>R</sub>). In this order:

- **Lead, as text, with the entry** (§11): the number of translational states an N<sub>2</sub> molecule in a
  liter of room air can reach, per molecule (*q*<sub>T</sub>/*N*, enormous), against the few of a helium
  atom at its boiling point (script), and the link to 4.2's Trouton exceptions (worded as in §1). Then
  what the section establishes, in a sentence: closely spaced levels turn the sum into an integral, and
  symmetry and nuclear spin decide which rotational states exist.
- **A product of four factors, as text** ("When a molecule's energy is a sum of independent parts, its
  partition function is the product of one factor per part."). One short paragraph: e<sup>−(*a*+*b*)</sup> =
  e<sup>−*a*</sup>e<sup>−*b*</sup> and every combination of states counted once (4.1's multiplication rule,
  cite), *q* = *q*<sub>T</sub>*q*<sub>R</sub>*q*<sub>V</sub>*q*<sub>E</sub> (`eq-ch25-trr-product`) with *q*<sub>V</sub> and
  *q*<sub>E</sub> from 25.2 (cite); the separation is an approximation (rotation and vibration interact a
  little, 22.4's two rotational constants, cite in a clause).
- **Translation: the thermal wavelength, as text with the two Math notes.** From the box levels of 15.1
  (Eq. 15.1, cite) and their sum over three directions (15.2, Eq. 15.4, cite): the one-dimensional sum,
  the condition for an integral (Math note), the Gaussian integral (Math note), and
  *q*<sub>T</sub> = *V*/*Λ*³ (`eq-ch25-trr-qt`) with the **thermal wavelength** (`\term`) *Λ*
  (`eq-ch25-trr-lambda`). Show the steps in the text (a Derivation box would add a fifth box; keep it in
  the flow, or move it into a Derivation only if you drop the Quick example). Meaning: *Λ* is roughly the
  de Broglie wavelength of a molecule moving at a thermal speed (13.4, 1.2, cite), the quantum size of
  a molecule; *q*<sub>T</sub> counts how many boxes of side *Λ* fit into the volume. Limits: *T* → 0 or a
  tiny volume make *Λ*³ comparable with *V*, where the integral fails; heavier molecules have shorter
  *Λ*. **Translational partition function** (`\term`) named. The zero of energy at the lowest box level
  is a negligible shift (one clause).
- **How many states per molecule, as text with the Quick example.** *q*<sub>T</sub>/*N* = *V*/*NΛ*³
  = *k*<sub>B</sub>*T*/*pΛ*³ for an ideal gas (1.1, cite): the number of translational states per molecule;
  for N<sub>2</sub> in room air it is enormous, so the chance that two molecules share a state is
  negligible (that sentence and no more about counting identical molecules; 26.1 owns the *N*!). For a
  cold light vapor it is small: helium at its boiling point (Quick example) and hydrogen at its boiling
  point (one sentence, script). Then 4.2's promise kept (cite `sec-ch04-entropy` and its sentence):
  the vapor has few states per molecule to spread over, so it gains little entropy on boiling; the
  numbers are Section 26.2's (no forward pointer needed; if you add one, it is the section's only one).
- a **Quick example** (no title): *q*<sub>T</sub>/*N* of helium at its normal boiling point and the
  boiling-point pressure, from *Λ* (2–5 lines).
- **Rotation, as text with Figure 1 and the Worked example.** The rotor levels of 16.3 in 22.2's terms
  (Eq. 22.6, cite), *q*<sub>R</sub> as the sum Σ(2*J* + 1)e<sup>−*J*(*J*+1)*Θ*<sub>R</sub>/*T*</sup>
  (`eq-ch25-trr-qrsum`) with the **characteristic rotational temperature** (`\term`) *Θ*<sub>R</sub>
  (`eq-ch25-trr-thetar`); the integral (Math note named only, the substitution in one line) gives
  *T*/*Θ*<sub>R</sub> for a heteronuclear molecule, accurate once *T* is several times *Θ*<sub>R</sub>
  (Figure 1). **Rotational partition function** (`\term`). Fractions in each level: 22.2's populations
  (Eq. 22.10, cite) divided by *q*<sub>R</sub>, *N*<sub>*J*</sub>/*N*; *J*<sub>max</sub> cited from Eq. 22.11, not
  derived; 22.2's misconception about *J* = 0 cited, not repeated. A number: the fraction of N<sub>2</sub> in
  its most populated level and the number of levels that hold most molecules at room temperature (the
  opener's "spread over many rotational levels"). Limit: *T* ≪ *Θ*<sub>R</sub> gives *q*<sub>R</sub> → 1.
- **Figure 1** (`fig-ch25-trr-qr`, matplotlib, computed): *q*<sub>R</sub> as the exact sum and as
  *T*/*Θ*<sub>R</sub> against *T*/*Θ*<sub>R</sub> (from 0 to about 10), for a heteronuclear rigid rotor, with the
  ratio of the two in the caption or a second panel. **Plot against *T*/*Θ*<sub>R</sub>, not *T***: N<sub>2</sub>
  at a few kelvin is a solid, so a temperature axis for N<sub>2</sub> would show an unobservable gas; on the
  reduced axis the curve holds for every heteronuclear rotor, and the caption says where N<sub>2</sub> and
  HCl lie at room temperature (far to the right). Message: the integral is accurate once *T* is several
  times *Θ*<sub>R</sub>. CSV. (Changed from the section structure's "*q*<sub>R</sub> of N<sub>2</sub> against
  temperature"; say so in your note.)
- a **Worked example** (`ex-ch25-trr-nitrogen`): "How many translational and rotational states can a
  nitrogen molecule in room air reach?" Method in a sentence; *Λ*, *q*<sub>T</sub> for a stated volume (a
  liter) and per molecule; *Θ*<sub>R</sub> and *q*<sub>R</sub> with *σ* = 2 (forward reference to the symmetry
  subsection, so place the example after it, or state *σ* in the Method with "the next subsection
  explains the factor 2"; better, place the Worked example after the symmetry subsection and before
  hydrogen). What the student would ask: why does rotation give so few states compared with translation?
  (Rotational steps are larger and there are only two rotational coordinates.) Your turn: the same for
  HCl, whose *Θ*<sub>R</sub> is larger (Example 16.3's molecule, cite; answer in brackets from the script).
- **Symmetry numbers, as text with Table 1 and the misconception.** Aim: a homonuclear diatomic molecule
  has half the rotational states, because exchanging its identical nuclei is a half turn (22.4, cite)
  and only levels whose combined rotation–spin wavefunction has the right symmetry exist; the
  **symmetry number** (`\term`) *σ* is the number of proper rotations, the identity included, that turn
  the molecule into itself (21.1's point groups, cite; H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub> from 21.1's
  examples; mirror planes in words, §4). *q*<sub>R</sub> = *T*/*σΘ*<sub>R</sub> (`eq-ch25-trr-qr`); the nonlinear
  rotor stated with its three constants (one display, `align` if long; no derivation).
- **Table 1** (`tab-ch25-trr-rot`, computed): *Θ*<sub>R</sub>, *σ* and *q*<sub>R</sub> at room temperature for
  five to seven molecules (H<sub>2</sub>, N<sub>2</sub>, O<sub>2</sub>, CO, HCl, and one or two nonlinear: NH<sub>3</sub>,
  CH<sub>4</sub>, or H<sub>2</sub>O if registered; leave *Θ*<sub>R</sub> blank or give the constants' combination for
  nonlinear molecules, with a table note). Do not reprint Table 22.2's *B̃*<sub>0</sub>. Finding-first
  caption (for example: hydrogen, the lightest rotor, reaches only a few rotational states at room
  temperature, while heavier molecules reach hundreds). If the page budget is tight, put the
  nonlinear molecules in a Practice item and keep the table to diatomics, or drop the table and give
  three values in the text (say which in your note).
- a **Common misconception**, reworded from the section structure because its version is not clearly
  wrong (the classical "do not count an orientation twice" argument gives the same *σ* in the
  high-temperature limit): "A common reading of the symmetry number is that it only corrects the count,
  so that every rotational level of a homonuclear molecule still exists and each is simply counted with
  half its weight." Reply: for ¹⁶O<sub>2</sub>, whose nuclei have no spin, every other level is missing
  altogether (22.4, cite); for H<sub>2</sub> the levels fall into two sets with different spin weights,
  the next subsection; 1/*σ* is what both cases give on average once many levels are populated, and only
  then. The chapter's openers: 25.1 "It is tempting to think …", 25.2 "Some students expect …", 25.3 "A
  common reading of …", 25.4 "Some students picture …". Not adjacent to the Quick example.
- **Two kinds of hydrogen, as text with Figure 2 and the In practice.** Aim: protons obey the same
  antisymmetry under exchange as electrons (18.3, cite); exchanging the two nuclei of H<sub>2</sub> changes
  the sign of the rotational wavefunction for odd *J* and keeps it for even *J* (22.4, cite); so even *J*
  pairs with the one antisymmetric spin state and odd *J* with the three symmetric ones (18.3's count for
  two spin-½ particles, cite; spin states in words, §4). **Para-hydrogen** (`\term`, even *J*, spin weight
  1) and **ortho-hydrogen** (`\term`, odd *J*, spin weight 3) are two gases; the equilibrium ortho:para
  ratio from the two sums with their weights, approaching the spin-count ratio when warm and pure para
  when cold (Figure 2). Conversion needs the nuclear spins to change, which collisions in pure hydrogen
  almost never do, so the room-temperature mixture persists for a long time when cooled unless a
  catalyst is present (hedge the mechanism; the catalyst named only with a registry source). This is
  the fermion case; 22.4 did the boson case, N<sub>2</sub> (cite, one clause).
- **Figure 2** (`fig-ch25-trr-para`, matplotlib, computed from the H<sub>2</sub> constants, rigid rotor): the
  equilibrium fraction of para-hydrogen against *T* (from a few kelvin to room temperature or above),
  with the high-temperature limit as a dashed line and the normal boiling point of H<sub>2</sub> and of
  N<sub>2</sub> marked. Message: cold hydrogen is mostly para, warm hydrogen settles at the spin-count ratio.
  CSV.
- an **In practice** (`\begin{practice}{Storing liquid hydrogen}` or a title of your own), with the
  photograph of the storage sphere (§5, `fig-ch25-trr-sphere`, chosen by the editor-in-chief) inside
  the box or beside it. The point: liquid hydrogen made from room-temperature gas is about three
  quarters ortho (the fraction from your script, the high-temperature limit of Figure 2); in the tank it
  converts slowly to para, and the heat released by the conversion boils off stored liquid, so producers
  convert it with a catalyst during liquefaction, before storage (registry source). Compute that heat per
  mole of normal hydrogen from your levels (the ortho fraction of the warm gas times the step from the
  lowest ortho level to the lowest para level, per mole) and compare it with the enthalpy of
  vaporization at the boiling point (registry): one number pair, every number from the script and the
  registry, none typed. About 120–150 words plus the figure. **This calculation is yours** (it is a
  difference of rotational levels); 25.4 no longer repeats it (its Challenge moves to a different
  temperature, see the 25.4 packet). With the photograph the section has three figures and a table in
  4 pages: if the pages overflow, move Table 1's nonlinear molecules to a Practice item or give the table's
  values in the text (say which in your note); keep the photograph, Figure 2 and Figure 1 in that order of
  priority.

Box count: Quick example, Worked example, Common misconception, In practice (four). Never two of a type
adjacent; keep a paragraph between the Quick example and the misconception. At most one forward
pointer (to 25.4 for hydrogen's heat capacity, or to 26.2 for the entropy numbers), delivered by its
target.

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example: *Λ*
for an electron, a helium atom and a protein at body temperature, compared with the sizes of an atom
and a cell (scale of quantum effects; a biology context); *q*<sub>T</sub>/*N* for argon in an incandescent
light bulb at a stated fill pressure and temperature (said as chosen, or from the registry); the
symmetry numbers of NH<sub>3</sub>, C<sub>6</sub>H<sub>6</sub>, CO<sub>2</sub> and CH<sub>4</sub> from their point groups
(21.1, cite); the fraction of N<sub>2</sub> molecules in one named *J* level of room air (a level other
than the most populated one of the text); *q*<sub>R</sub> of H<sub>2</sub>O from its rotational constants
(registry, with *σ*); the equilibrium ortho fraction of hydrogen at the boiling point of liquid nitrogen
(a liquefaction context). **Challenges** (1–3), for example: derive the Maxwell–Boltzmann distribution of
Section 1.2 (Eq. 1.13) from the translational Boltzmann distribution, one direction first (a Gaussian in
*v*<sub>*x*</sub>), then the sphere of directions (4π*v*²d*v*), and check against Eq. 1.13 (this keeps 1.2's
"stated here without derivation"); the ortho:para ratio of D<sub>2</sub> (nuclear spin quantum number 1,
registry) at high temperature, and why it differs from that of H<sub>2</sub> (deuterons are bosons, as 22.4's
¹⁴N nuclei; cite). Vary contexts (biology, lighting, cryogenics, the atmosphere). Avoid mean energies and
heat capacities (25.4) and entropies (26.2). Each with a full worked solution whose numbers come from
the compute script.

**Interactives.** None in the text. In your note, name where one would go: a temperature slider for the
equilibrium para fraction of Figure 2, and one for the rotational populations of N<sub>2</sub> normalized by
*q*<sub>R</sub> (Figure 2 and Table 1 are their static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** How many translational and rotational states can a molecule reach, why are there so
  few for a cold light atom, and which rotational states does a molecule of identical nuclei actually
  have?
- **Answer:** Their levels lie so close that the sums become integrals: *q*<sub>T</sub> = *V*/*Λ*³, enormous
  per molecule in an ordinary gas and only a few for helium at its boiling point, and
  *q*<sub>R</sub> = *T*/*σΘ*<sub>R</sub>, where the symmetry number counts the rotations of the point group
  and, for hydrogen, reflects that the nuclear spins allow even and odd levels only in two separate,
  slowly converting forms.
- **Steps** (one per subsection):
  1. A product of four factors.
  2. Translation: the thermal wavelength (the two Math notes).
  3. How many states per molecule (Quick example; 4.2's promise).
  4. Rotation (*Θ*<sub>R</sub>, Figure 1, fractions).
  5. Symmetry numbers (Table 1, the misconception, then the Worked example).
  6. Two kinds of hydrogen (Figure 2, the In practice).
- **Entry: the result first** (the section structure's). The enormous number of translational states
  per N<sub>2</sub> molecule in room air against the few of helium at its boiling point, from the script, and
  the Trouton link. By the end of the first page the reader knows that the section computes these
  counts and goes on to rotation. The other Chapter 25 entries differ: 25.1 opens with a puzzle (why
  exponential?), 25.2 with a striking number (iodine against nitrogen), 25.4 with a historical episode
  (hydrogen's heat capacity).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20; Part IV in `book/src/ch21_*`–`ch24_*`)

Cite by label; never teach again; never reuse an earlier worked example.

- **15.1** (`sec-ch15-box`): `eq-ch15-box-energy` (Eq. 15.1), quantum number, zero-point energy (terms);
  Example 15.1 is a cyanine dye (not yours). **15.2** (`sec-ch15-tunneling`): `eq-ch15-tun-2d`
  (Eq. 15.4, energies add direction by direction), degeneracy (term).
- **16.3** (`sec-ch16-rotor`): `eq-ch16-rot-rotor` (Eq. 16.18), `eq-ch16-rot-inertia` (Eq. 16.17),
  rigid rotor, rotational quantum number (terms); Example 16.3 is HCl's first rotational step (your Your
  turn uses HCl's *q*<sub>R</sub>, a different question; cite it).
- **22.2** (`sec-ch22-rotation`): `eq-ch22-rot-terms` (Eq. 22.6), `eq-ch22-rot-B` (Eq. 22.7),
  `eq-ch22-rot-pop` (Eq. 22.10), `eq-ch22-rot-jmax` (Eq. 22.11), Table 22.2 (`tab-ch22-rot-constants`,
  *B̃*<sub>0</sub> of HF, HCl, HBr, HI, CO, N<sub>2</sub>), the linear, symmetric, spherical and asymmetric rotors
  (terms), ammonia's *B̃* and *C̃*, CO's populations and Example 22.2 (CO's bond length; not yours), the
  misconception "the most populated level is *J* = 0".
- **22.4** (`sec-ch22-bands`): nuclear spin statistics (term), the exchange of two nuclei as an inversion,
  N<sub>2</sub>'s weights and ¹⁶O<sub>2</sub>'s missing levels, `chl-ch22-ban-counting`; also two rotational
  constants for two vibrational levels (`chl-ch22-ban-equilibrium`).
- **18.3** (`sec-ch18-pauli`): indistinguishable particles, antisymmetric wavefunction, spin functions
  (terms), "Protons and neutrons obey the same condition", the three symmetric spin parts and the one
  antisymmetric spin part of two spin-½ particles.
- **21.1** (`sec-ch21-pointgroups`): symmetry operations and point groups, C<sub>2v</sub> (water) and
  C<sub>3v</sub> (ammonia), methane's improper rotation, D<sub>∞h</sub> and C<sub>∞v</sub>, the mirror-plane symbol σ.
- **24.1** (`sec-ch24-nuclear`): nuclear spin quantum number *I* (term), Table 24.1 (¹H and ²H spins).
- **1.1, 1.2** (`sec-ch01-ideal`, `sec-ch01-speeds`): the ideal gas law with *k*<sub>B</sub>,
  `eq-ch01-spd-mb` (Eq. 1.13, stated without derivation), Example 1.2 (collisions in nitrogen; not
  yours). **13.4** (`sec-ch13-matterwaves`): the de Broglie wavelength.
- **4.2** (`sec-ch04-entropy`): Trouton's rule (term), Figure 4.4, the nitrogen volume correction, and
  "light molecules boiling at a few kelvin are a special case that the statistical treatment of
  Chapter~25 explains" (line 419). **4.1**: the multiplication rule (Math note).
- **12.2** (`sec-ch12-liquids`): the Gaussian (Math note, Eq. 12.8); **15.3**: the Gaussian ground state
  (Math note). **0.2** (`sec-ch00-calculus`): the integral as an area.

Molecules and data already used elsewhere: CO's rotational populations and *J*<sub>max</sub> (22.2), N<sub>2</sub>'s
Raman alternation (22.4), HCl's rotational step (16.3) and band (22.4), nitrogen's collisions (1.2). No
translational or rotational partition function, thermal wavelength, symmetry number or ortho- and
para-hydrogen exist in the book.
