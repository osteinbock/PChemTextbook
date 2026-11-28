# Section packet: 25.2 The molecular partition function

Chapter 25 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–24 are
merged and edited (Parts I–IV are complete in draft). Part V (Chapters 25–27) is being packeted and
written in parallel, so no Part V section exists in `book/` yet. You work only in your sandbox
`sandboxes/s252/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part V only, and its references into Chapters 0–24 print the right numbers as
plain text, without links. Read Chapters 0–24 in `ROOT/book/src`. Every other Part V section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Values of
earlier chapters do not load in a short book: if you print a value an earlier chapter printed,
compute it in your own script from the registry with the same keys and rounding, and assert in the
script that it matches what that chapter prints. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part V belongs to semester 2 and closes the book.

## 1. Assignment

- **Section:** 25.2 *The molecular partition function*, Chapter 25 *Partition functions*, the second of
  four sections. **It delivers the first clause of the chapter's "Why it matters"**: almost every
  N<sub>2</sub> molecule in the air is in its lowest vibrational level (the fraction from your script).
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 on the lead and the entry; 450 on the sum that normalizes the
  populations; 500 on how many states are within reach with its Math note; 550 on two levels with
  Figure 1; 350 on the Worked example; 350 on electronic states; 550 on the vibrational ladder with
  its Math note, the Quick example, Figure 2 and Table 1; 150 on the misconception.
- **Outline row, verbatim** (`outline/part5_statmech.md`, draft 0.2, approved by the
  editor-in-chief on 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 25.2 | The molecular partition function | 4 | Definition of *q* as the normalizing sum; *q* as the effective number of accessible states; degeneracies *g*<sub>*i*</sub>; the limits *T* → 0 and *T* → ∞; the zero of energy; a two-level system with degeneracies (a halogen atom's fine-structure doublet; levels and *J* from Section 18.4); electronic partition functions and degenerate ground states (O<sub>2</sub>'s triplet, Section 19.3); the uniform ladder as the vibrational partition function, *Θ*<sub>V</sub>, and why N<sub>2</sub> sits in *v* = 0 while I<sub>2</sub> does not (the sum is that of Section 13.2, now given a name); polyatomic molecules as a product over normal modes (Section 22.5) | The sum of a geometric series; e<sup>−*x*</sup> for large and small *x* (Eq. 0.9) |

- **Section structure** (`outline/part5_sections.md`, approved): Key idea "The partition function *q*,
  the sum of the Boltzmann factors of a molecule's states, is the number of states the molecule can
  effectively reach at a given temperature; for widely spaced levels it is a short sum that grows from
  the ground degeneracy toward the number of states." Entry (striking number): at room temperature an
  iodine molecule spreads over a few vibrational levels while a nitrogen molecule sits almost entirely
  in its lowest one; one number per molecule, computed here, says how many vibrational states each one
  uses. Five subsections, kept in this order (§10). The Key idea may be reworded (at most about 30
  words), not changed in substance. **Section 15.3 already said that iodine is the one molecule of
  Table 15.3 whose vibrational step is near *k*<sub>B</sub>*T* (`prc-ch15-osc-iodine` too)**: your entry
  goes one step further, to the number of states each uses (*q*<sub>V</sub>) and the fraction above
  *v* = 0, and cites 15.3 in a clause.
- **Titles.** Under the revised rule 4 the standard name stays: "The molecular partition function"
  (Atkins 13B reads "Molecular partition functions"; approved). Do not use Atkins 13B.2's "The
  vibrational contribution" or "The electronic contribution", or 13B.1's "The significance of the
  partition function", as headings. The working subsection titles below are fine.
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "at room temperature almost
  every N<sub>2</sub> molecule in the air is in its lowest vibrational level but spread over many
  rotational levels; one formula, the Boltzmann distribution, predicts these populations and with them
  the heat capacity of air." **You deliver the first clause** (the fraction of N<sub>2</sub> in *v* = 0 at
  room temperature, from your script); 25.3 delivers the rotational spread and 25.4 the heat capacity.
  Do not repeat the opener's sentence; refer back to it in a clause.

## 2. Neighbors

**Before this section (Chapter 25):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 25.1 | The Boltzmann distribution | 4 | Configurations of molecules over levels at fixed number and energy; the weight *W* = *N*!/∏*N*<sub>*i*</sub>!; why one configuration dominates when *N* is large; the Boltzmann distribution from the ratio of two populations (Derivation): the surroundings' count of microstates changes by exp(−Δ*ε*/*k*<sub>B</sub>*T*), so *N*<sub>*i*</sub>/*N*<sub>*j*</sub> = (*g*<sub>*i*</sub>/*g*<sub>*j*</sub>) exp(−(*ε*<sub>*i*</sub> − *ε*<sub>*j*</sub>)/*k*<sub>B</sub>*T*); *β* = 1/*k*<sub>B</sub>*T*; the Boltzmann factor of Section 11.1 recovered | Factorials and Stirling's approximation; the exponential and the logarithm as inverse functions |

**After this section (Chapter 25):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 25.3 | Translation and rotation | 4 | Factorizing *q*; *q*<sub>T</sub> from the levels of Section 15.1 and the thermal wavelength *Λ*; *q*<sub>T</sub>/*N*, small for a cold light vapor (the promise of Section 4.2); *q*<sub>R</sub>, its high-temperature form and *Θ*<sub>R</sub>; normalized rotational populations; the symmetry number; ortho- and para-hydrogen | Replacing a sum by an integral; the Gaussian integral |
| 25.4 | Mean energy and heat capacity | 5 | ⟨*ε*⟩ = −d ln *q*/d*β*; 3/2 *k*<sub>B</sub>*T* and Eq. 13.9 recovered; equipartition; *C*<sub>*V*,m</sub>; N<sub>2</sub> and CO<sub>2</sub>; a diatomic gas from a few kelvin to thousands; Einstein's function; the two-level (Schottky) peak; hydrogen | Derivative of the logarithm of a function; the chain rule from *β* to *T* |

25.1, 25.3 and 25.4 are written at the same time and are placeholders in SB. Planned Key ideas (not
final): 25.1, of all the ways that many molecules can share a fixed energy, the configuration with
populations falling exponentially with energy has by far the most microstates, and the ratio of two
populations is exp(−Δ*ε*/*k*<sub>B</sub>*T*); 25.3, translational and rotational levels lie so close that
their sums become integrals, and symmetry and nuclear spin decide which rotational states exist; 25.4,
the mean energy is −d ln *q*/d*β*, so each motion adds its share to the heat capacity once
*k*<sub>B</sub>*T* reaches its spacing. **You build on 25.1** (its ratio, its *β* and its "normalizing sum,
which Section 25.2 names the partition function"): restate the distribution in a sentence and cite
`sec-ch25-boltzmann`, never its equations. **25.3 and 25.4 build on you**: 25.3 multiplies your
*q*<sub>V</sub> and *q*<sub>E</sub> with its *q*<sub>T</sub> and *q*<sub>R</sub>; 25.4 takes the mean energy and
heat capacity of your ladder and your two-level atom (the Schottky peak of your chlorine atom). Neither
can cite your equations; they restate your formulas in words and cite this section. 26.3 uses your
electronic partition function of a halogen atom for a dissociation equilibrium (it computes its own
numbers for iodine).

**Who owns what in Part V.** All nine sections are written in parallel, each in its own sandbox. Cite
the others only by section label, never their equations, figures, tables, boxes or `\val` keys. The
owners in this table are the same in all four Chapter 25 packets.

| Topic | Owner |
| --- | --- |
| Microstates and macrostates of two dice (a bridge, not new terms); configurations and weights over energy levels, *W* = *N*!/∏*N*<sub>*i*</sub>!; the dominance of the most probable configuration; the ratio argument for the Boltzmann distribution; *β* as the name of 1/*k*<sub>B</sub>*T*; terms *Boltzmann distribution*, *configuration*, *weight*, *most probable configuration*; the chapter's A look back (Boltzmann's counting and the grave) | 25.1 (`sec-ch25-boltzmann`) |
| **Definition of *q* and its reading as the effective number of states; the zero of energy; electronic and vibrational partition functions; *Θ*<sub>V</sub>; the two-level system (its *q* and populations); a polyatomic *q*<sub>V</sub> as a product over modes; term *partition function* (*molecular partition function*)** | **25.2** (`sec-ch25-partition`) |
| Factorization of *q*; *q*<sub>T</sub>, *Λ*; *q*<sub>T</sub>/*N*; *q*<sub>R</sub>, *Θ*<sub>R</sub>, symmetry number *σ*; normalized rotational populations; ortho- and para-hydrogen and their equilibrium; the Maxwell–Boltzmann distribution derived (a Challenge) | 25.3 (`sec-ch25-transrot`) |
| ⟨*ε*⟩ = −d ln *q*/d*β*; equipartition as a limit (term *equipartition theorem*); molecular heat capacities of gases; the two-level (Schottky) peak; hydrogen's heat capacity | 25.4 (`sec-ch25-energy`) |
| Ensembles, *Q*, energy fluctuations, *Q* = *q*<sup>*N*</sup>/*N*!, *B*(*T*) from the potential | 26.1 (`sec-ch26-canonical`) |
| *S* from *Q*, the Sackur–Tetrode equation, statistical against calorimetric entropy, mixing as a count | 26.2 (`sec-ch26-entropy`) |
| *A*, *p*, *H*, *G* from *Q*; *G*<sub>m</sub>° from *q*; *K* from partition functions; Δ*E*<sub>0</sub>; I<sub>2</sub> dissociation, H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD | 26.3 (`sec-ch26-equilibrium`) |
| *K*<sup>‡</sup>, *k*<sub>B</sub>*T*/*h*, the Eyring equation derived, *κ*, steric factor counted | 27.1 (`sec-ch27-rates`) |
| Δ<sup>‡</sup>*S* as a count, *c*°, *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*, isotope effects, limits of TST | 27.2 (`sec-ch27-activation`) |

So in this section: *q* for discrete, widely spaced levels, and the populations it gives. No mean
energy or heat capacity of the two-level atom or the ladder (25.4: do not differentiate *q*); no
translational or rotational partition function (25.3; mention in one clause that closely spaced levels
make *q* large, and that the next section counts them); no product of factors for translation,
rotation, vibration and electronic motion as a general statement (25.3 owns the factorization; your
product over normal modes is a product of vibrational factors only, which needs only "the modes are
independent", 22.5); no zero-point energy in *K* (26.3); no *Q*.

**Chapter 25's shared examples, so that no calculation is done twice.** 25.1: two dice, a small model
ladder enumerated, population ratios at two temperatures, a laser's inversion in words. **25.2: a
chlorine atom's fine-structure doublet (Figure 1, the Worked example; the registry decides between Cl
and another halogen, §5), O<sub>2</sub>'s triplet ground state and its a state (Your turn), the vibrational
ladders of N<sub>2</sub> and I<sub>2</sub> (entry, Quick example, Figure 2), Table 1 of *Θ*<sub>V</sub> and
*q*<sub>V</sub>, CO<sub>2</sub>'s *q*<sub>V</sub> as a product (a Practice item).** 25.3: N<sub>2</sub> in room air
(*q*<sub>T</sub>, *q*<sub>R</sub>), helium at its boiling point, HCl (Your turn), ortho- and para-hydrogen.
25.4: N<sub>2</sub>'s heat capacity term by term, CO<sub>2</sub>'s bend, the two-level peak of your atom,
hydrogen's heat capacity. 26.3: iodine atoms and I<sub>2</sub> dissociation, Cl<sub>2</sub> in a flame (a
Practice item there).

**Chapter-wide rules for Chapter 25** (all four packets carry them):

- **Heat in words.** *q* is the partition function in every Part V section, so heat is written in
  words ("the energy transferred as heat", "the heat supplied"); quote Eq. 4.8 and Eq. 4.4 in that form,
  never as *q*<sub>rev</sub>/*T*. The reaction quotient, where needed, is *Q*<sub>r</sub>.
- **Units.** Level energies of molecules as wavenumbers in cm⁻¹ or as characteristic temperatures in K
  where a spectroscopic constant is the input, in J per molecule where *k*<sub>B</sub>*T* is the
  comparison, and in kJ mol⁻¹ beside them where a Part I quantity is compared; temperatures in K.
- **Characteristic temperatures, one convention for the chapter:** *Θ*<sub>V</sub> = *hc*ν̃<sub>e</sub>/*k*<sub>B</sub>
  from the harmonic wavenumber ν̃<sub>e</sub> (22.3's Eq. 22.12, the ν̃ of Table 15.3) and
  *Θ*<sub>R</sub> = *hcB̃*<sub>e</sub>/*k*<sub>B</sub> from the equilibrium rotational constant, both from
  `diatomic_constants_X_huber_herzberg`, said once in each section that uses them (harmonic oscillator
  and rigid rotor as models; the anharmonic and distortion corrections named in a clause where a
  comparison with tabulated data needs them).
- **Part III–IV conventions.** Vectors with `\vect{}`. Constants in the text at four figures; more digits
  only inside a chain that needs them, said where it happens. Measured ionization energies at
  0.001 eV. Four-digit numbers ungrouped (2500, not 2,500; thousands commas in prose from 10,000 up).
  Never a `\val` key whose value has a thousands comma inside `\SI` or `\num`: write
  `\val{key}~\si{unit}`, and run `python -I tools/si_comma_check.py SB` before your final builds.
- **Measured, computed by our script, or computed elsewhere:** text and captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms
  of §4 below.
- **History** (names, dates, "first") only with a checked source in the registry's `history` section.
- **Proportion.** The editor-in-chief removed an overgrown In practice box and a figure from Part III:
  keep boxes short, and let every figure do one job.

## 3. Prerequisites the reader brings

Part V (parallel): the Boltzmann distribution, the ratio of two populations with degeneracies, *β* and
the normalizing sum (25.1). Part III: energy levels and degeneracy (13.3, 15.2); the oscillator ladder
(*v* + ½)*hν* and zero-point energy (15.3, Eq. 15.10), Table 15.3 with *hν*/*k*<sub>B</sub>*T* for eight
molecules; the oscillator's mean energy (13.2, Eq. 13.9) and the geometric series of its Challenge
(`chl-ch13-pho-mean`); the Einstein temperature as a characteristic temperature (13.3); term symbols,
levels of 2*J* + 1 states and the interval rule (18.4); O<sub>2</sub>'s triplet ground state (19.3). Part IV:
populations with numbers of states (22.1, Eq. 22.3); vibrational terms in wavenumbers (22.3, Eq. 22.12);
normal modes, 3*N* − 6 (22.5, Eq. 22.21) and CO<sub>2</sub>'s modes; O<sub>2</sub>'s three lowest states named
X, a and b (23.1); the population excess of nuclear spins (24.1). Chapter 0: e<sup>*x*</sup> ≈ 1 + *x*
(0.3, Eq. 0.9); logarithm and exponential rules (0.2).

## 4. Notation (`spec/notation.md`)

**Listed:** *q* molecular partition function, *g*<sub>*i*</sub> degeneracy of level *i*, *β* = 1/*k*<sub>B</sub>*T*,
*Θ*<sub>V</sub> characteristic vibrational temperature (§7); *k*<sub>B</sub>, *h*, *c*, *N*<sub>A</sub> (§2);
*v* vibrational quantum number, ν̃ wavenumber (§6); *J* (as the atomic total angular momentum quantum
number of 18.4, here, not the rotational *J*; say so in a clause); *T*.

**Approved for Part V (outline decision 8; not yet in notation.md, list them in your note as used):**
*N*<sub>*i*</sub> populations and *N*<sub>*i*</sub>/*N* fractions (no *p*<sub>*i*</sub>); *ε*<sub>*i*</sub> molecular
levels, Δ*ε* differences; *β*.

**Not in notation.md; use these forms and list them in your note:**

- ***q*<sub>E</sub>** and ***q*<sub>V</sub>** (upright subscripts) for the electronic and vibrational
  partition functions; 25.3 uses *q*<sub>T</sub> and *q*<sub>R</sub> in the same style, matching
  *Θ*<sub>R</sub> and *Θ*<sub>V</sub>.
- ***g*<sub>0</sub>** for the degeneracy of the ground level (levels numbered from *i* = 0).
- **Sum over states and over levels:** write *q* first as a sum over states (one term per state) and
  then over levels with *g*<sub>*i*</sub>; use the index *i* for levels and say in words when a sum runs
  over states.
- ***x* = *Θ*<sub>V</sub>/*T*** (or *hcν̃*<sub>e</sub>/*k*<sub>B</sub>*T*) inside the geometric series and the
  Math note; the ratio of successive terms is e<sup>−*x*</sup>. **Do not write the ratio as *q***, as
  13.2's Challenge did locally: *q* is the partition function now.
- **Writing *Θ*:** `\Theta_\mathrm{V}` as 13.3 writes `\Theta_\mathrm{E}` (the book's default upright
  capital Greek; no `\mathit`).

**Collisions:** *q* (heat in words, above); *β* (spin labels: your Challenge on nuclear spins writes the
two spin states in words, "the lower and the upper spin state", never α and β; β-carotene does not
appear); *J* atomic here, rotational in 25.3 (one clause); *g*<sub>*i*</sub> degeneracy, not the *g*-factor
(your nuclear-spin Challenge needs no *g*-factor: take the gap or the frequency from 24.1's Worked
example or Table 24.1 and state it, or use *γ* with its name; the heat-capacity ratio *γ* does not appear
in 25.2); *ε*<sub>0</sub> (ground level, if written; the permittivity does not appear); *N* molecules versus
22.5's *N* atoms in 3*N* − 6: do not write 3*N* − 6 here; say "one factor for each normal mode
(Eq. 22.21)" and give the number of modes of CO<sub>2</sub> from your script; *v* vibrational quantum
number (speed does not appear in 25.2); term-symbol letters Σ, Δ, Π upright as 23.1 prints them, and do
not write the symbol *Λ* (23.1's axial quantum number, and 25.3's thermal wavelength).

**Terms** (`\term` once each): partition function (with "molecular partition function" in the same
sentence), electronic partition function, vibrational partition function, characteristic vibrational
temperature (or vibrational temperature, one name, the other mentioned once). Do not `\term`
degeneracy (15.2), level, term symbol, multiplicity (18.4), zero-point energy (15.1), harmonic
oscillator (15.3), normal mode (22.5), Boltzmann distribution (25.1).

## 5. Registry values (`SB/registry/data.json`)

The Part V values are being added now by a registry agent: read **in full**
`work/ch25/registry_values.md` (it covers all of Part V) and its numbers check
`work/ch25/flags_registry.json` as soon as it exists and **before you finalize any number**; every
finding concerns every section, so decide in your script how to handle any that touch you and say so in
your note. Earlier notes, for keys you share: `work/ch21/registry_values.md` (Part IV: CO<sub>2</sub>
modes, electronic states), `work/ch19/registry_values.md` (O<sub>2</sub>, *D*<sub>0</sub>),
`work/ch15/registry_values.md` (diatomic wavenumbers of Table 15.3). No values are copied into this
packet; the data you need:

- **Diatomic constants** (Table 1, entry, Figure 2, Practice items): N<sub>2</sub>, I<sub>2</sub>,
  Cl<sub>2</sub>, HCl, CO, F<sub>2</sub>, HF, O<sub>2</sub> (E: `species.X.diatomic_constants_X_huber_herzberg`,
  harmonic wavenumber ν̃<sub>e</sub>). Table 15.3 used the same harmonic wavenumbers: if you print a
  molecule's *hν*/*k*<sub>B</sub>*T* at the temperature of Table 15.3, recompute it and assert that it
  matches `s153-tab-…`.
- **O<sub>2</sub> electronic states** (Your turn, the electronic subsection): the a state's term energy
  (E: `species.O2.electronic_states_huber_herzberg`); 23.1 printed it in eV (`s231-o2-a-ev`):
  recompute and match if you print it in eV.
- **CO<sub>2</sub> fundamentals** (a Practice item): E, `species.CO2.vibrational_frequencies_cccbdb`
  (four modes, the bend doubly degenerate; 22.5 printed them, recompute and match).
- **Halogen atom fine structure** (Figure 1, the Worked example, a Challenge): the ground and first
  excited levels with their *J*, for Cl and I (N: NIST ASD, being added under `atomic_data` or the
  species). **Use chlorine** for the Worked example and Figure 1: its excited level is close enough to
  *k*<sub>B</sub>*T* of a flame to be well populated there, so the fraction rises from very small to a large
  share across the figure (check with the script); iodine's excited level lies much higher, which
  makes iodine a good Practice-item contrast. 26.3 computes iodine's *q*<sub>E</sub> for itself.
- **A flame temperature** (Worked example, a Challenge): N, `materials`, being added; a temperature
  you choose is said to be chosen.
- **Constants:** `constants.k_B`, `h`, `c`, `N_A`.

**Missing, probably.** If the fine-structure entry is missing by your final build, propose it in your
note with its source (NIST ASD energy levels) and add it to SB's registry with full source, never typed
into the text. A value you need that is not there is proposed the same way.

Every number reaches the text through `\val{s252-…}` from `compute/ch25/ch25_02.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write °, *,
Greek letters and subscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

- **The sum of a geometric series** (Math note, outline): 1 + *y* + *y*² + ⋯ = 1/(1 − *y*) for
  0 < *y* < 1, shown in two lines (multiply the sum by *y* and subtract), with *y* = e<sup>−*x*</sup> and
  *x* = *Θ*<sub>V</sub>/*T*. 13.2 left the sum to a Challenge (`chl-ch13-pho-mean`, cite); this is its
  first use in Chapter 25, so the note is needed. Do not call the ratio *q*.
- **e<sup>−*x*</sup> for large and small *x*** (Math note, outline): for *x* ≫ 1 the factor is tiny and the
  sum is its first term (*q* → *g*<sub>0</sub>); for *x* ≪ 1, e<sup>−*x*</sup> ≈ 1 − *x* (Eq. 0.9, cite), so
  every term is close to 1 and *q* → the number of states; for the ladder, 1/(1 − e<sup>−*x*</sup>) ≈ 1/*x*
  = *T*/*Θ*<sub>V</sub>. Place it in "How many states are within reach", and use its small-*x* result again
  for the ladder without repeating the note (`spec/voice_textbook.md` §6 item 5).
- **A product of independent factors** for the normal modes needs no Math note: the multiplication rule
  of 4.1's Math note, cited in a clause.

## 7. References to imitate for form, not content

`book/src/ch13_02.tex` (the oscillator's Boltzmann factors and its mean energy, the Math note on
*x* = *hν*/*k*<sub>B</sub>*T*), `book/src/ch13_03.tex` (a characteristic temperature, *Θ*<sub>E</sub>, and its
limits), `book/src/ch15_03.tex` (Table 15.3 and the iodine paragraph you build on),
`book/src/ch18_04.tex` (levels of 2*J* + 1 states, term symbols), `book/src/ch22_01.tex` (Eq. 22.3 and a
three-ladder comparison: form only, CO is not yours), their practice and solution files, and
`book/compute/ch15/ch15_03.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch25_02.tex` | replace the placeholder; starts `\section{The molecular partition function}\label{sec-ch25-partition}` (numbers as 25.2) |
| `SB/src/ch25_02_practice.tex` | `\practicegroup{sec-ch25-partition}`, then `\practiceitem{prc-ch25-par-…}{…}` and `\challengeitem{chl-ch25-par-…}{…}` |
| `SB/src/ch25_02_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch25/ch25_02.py` | every number; writes `SB/compute/out/ch25_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch25_02_*` |
| `work/ch25/25-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P25.n and C25.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). In your prose call them
Practice items and Challenges. Write **4–8 Practice items and 1–3 Challenges**, each with a full worked
solution whose last line is a one-line answer, `\answer{…}` (`spec/formatting.md` §10, 2026-11-15). The
macro is not defined in SB yet: end each solution with a line "Answer: …" and the orchestrator
converts it.

Labels, hyphens only, free part starting with `par-`: `eq-ch25-par-…`, `fig-ch25-par-…`,
`tab-ch25-par-…`, `ex-ch25-par-…`, `der-ch25-par-…`, `prc-ch25-par-…`, `chl-ch25-par-…`. `\val` keys
start with `s252-`. Number the definition of *q* over levels (`eq-ch25-par-q`), the fraction in a level
(`eq-ch25-par-pop`, *N*<sub>*i*</sub>/*N* = *g*<sub>*i*</sub>e<sup>−*βε*<sub>*i*</sub></sup>/*q*), the two-level
*q* (`eq-ch25-par-two`), the vibrational temperature (`eq-ch25-par-thetav`) and the vibrational
partition function (`eq-ch25-par-vib`); later sections and the chapter reader may cite them. Do not
edit the chapter file `SB/src/ch25.tex`, the opener stub, the placeholders, Chapters 0–24, the style
files or the build scripts; if you need a new command, ask in your note. The box environments are
`derivation`, `example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`),
`lookback` and `mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`;
copy `tools/axe/audit_all.js` to `SB/audit_s252.js` and set its `FILTER` line there to
`/^(Ch25\.S2|Ch25|Ch25\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s252/html/index.html SB\audit_s252.js SB\axe_s252.json`;
read the result file; remove `axe.min.js` afterward. The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s252/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s252/src/ch25_02.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read the
term symbols (${}^{2}\mathrm{P}_{3/2}$, X ${}^{3}\Sigma_\mathrm{g}^{-}$), the sums with their limits,
e<sup>−*Θ*<sub>V</sub>/*T*</sup> and *q*<sub>V</sub> sensibly. Table 1 needs a marked header row, at most six
or seven columns, quantity-calculus headings (*Θ*<sub>V</sub>/K, ν̃<sub>e</sub>/cm⁻¹) and right-aligned
numeric cells in HTML. Figure 1 may need two panels or a second axis (*q* and the upper fraction): one
message per panel, panels labeled (a), (b). Wait for every build to finish before reporting. Render
every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: *q*, the fractions, *q*<sub>V</sub>). In this order:

- **Lead, as text, with the entry** (§11). The number of vibrational states N<sub>2</sub> and I<sub>2</sub>
  effectively use at room temperature (*q*<sub>V</sub> from the script, said in words that match its size)
  and the fraction of N<sub>2</sub> in *v* = 0 (the opener's first clause, as a number); then what the
  section establishes: the normalizing sum of 25.1 is a count of the states within reach.
- **The sum that normalizes the populations, as text** ("The fraction of molecules in state *i* is its
  Boltzmann factor divided by the sum over all states, and that sum is the partition function.").
  25.1's distribution restated in a sentence (cite); *q* as a sum over states, then over levels with
  *g*<sub>*i*</sub> (`eq-ch25-par-q`), and *N*<sub>*i*</sub>/*N* = *g*<sub>*i*</sub>e<sup>−*βε*<sub>*i*</sub></sup>/*q*
  (`eq-ch25-par-pop`). **Partition function** (`\term`) named; the name (from the German
  *Zustandssumme*, "sum over states") only if the registry has a source, otherwise leave it out.
- **How many states are within reach, as text with the Math note.** The two limits: *T* → 0 gives
  *q* → *g*<sub>0</sub>, *T* → ∞ gives *q* → the total number of states (infinite for a ladder, finite for
  two levels); the zero of energy at the lowest state, so that *q* is a pure count and ≥ *g*<sub>0</sub>;
  moving the zero multiplies every term by one factor and leaves every fraction unchanged (one sentence;
  a Practice item works it out). The reading as "the number of states the molecule can effectively
  reach" follows: states far above *k*<sub>B</sub>*T* contribute almost nothing, states far below it
  contribute almost 1 each.
- **Two levels, as text with Figure 1 and the Worked example.** A chlorine atom (§5): its ground and
  first excited fine-structure levels from 18.4's term symbols (cite; the levels and their *J* from the
  registry), degeneracies 2*J* + 1 (18.4, cite); *q*<sub>E</sub> = *g*<sub>0</sub> + *g*<sub>1</sub>e<sup>−Δ*ε*/*k*<sub>B</sub>*T*</sup>
  (`eq-ch25-par-two`); the fraction in the upper level, rising from zero toward
  *g*<sub>1</sub>/(*g*<sub>0</sub> + *g*<sub>1</sub>) and never past it, so no temperature inverts the populations
  (cite 23.3's inversion in a clause). This is also the electronic partition function of the atom that
  26.3 needs; no forward pointer needed.
- **Figure 1** (`fig-ch25-par-two`, matplotlib, computed): for the chlorine atom, (a) *q*<sub>E</sub> against
  *T* from room temperature to a few thousand kelvin (chosen and said so), climbing from *g*<sub>0</sub>
  toward *g*<sub>0</sub> + *g*<sub>1</sub>, with both limits marked as dashed lines; (b) the fraction in the
  upper level against *T*, with the room and flame temperatures of the Worked example marked. Message: *q*
  climbs from the ground degeneracy toward the total number of states. CSV. One panel is enough if the
  fraction can be read from *q* (say which in your note).
- a **Worked example** (`ex-ch25-par-chlorine`): "What fraction of chlorine atoms is in the upper
  fine-structure level at room temperature and in a flame, and what is *q*<sub>E</sub> at each?" Method in
  a sentence; Δ*ε* from the wavenumber; *x* at each temperature; *q*<sub>E</sub> and the fraction. What the
  student would ask: why does the fraction stay below a third (or the script's limit) even in a flame?
  (The degeneracies set the ceiling.) Your turn: the fraction of O<sub>2</sub> molecules in the a state at a
  stated high temperature, with the degeneracies of X and a (answer in brackets from the script).
- **Electronic states, as text.** Aim: why *q*<sub>E</sub> of most molecules is the ground degeneracy:
  first excited states lie electronvolts up, *k*<sub>B</sub>*T* is hundredths of an electronvolt at room
  temperature (numbers from the script). O<sub>2</sub>'s triplet ground state (19.3, 23.1, cite) gives
  *q*<sub>E</sub> = 3 (from its multiplicity, 18.4's 2*S* + 1), and its a state is the test: its Boltzmann
  factor at room temperature (script) shows the second term is negligible. The degeneracy of a Δ state
  (two, from the two directions of the orbital motion about the axis) said in one clause, checked
  against 23.1's description; if 23.1 does not support it, state it with a hedge-free sentence and cite
  23.1 for the label only. Molecules with low-lying excited states (NO, a halogen atom) are the
  exceptions; one sentence, and the atom of the last subsection is one.
- **An evenly spaced ladder: vibration, as text with the Math note, the Quick example, Figure 2 and
  Table 1.** "The levels of a harmonic oscillator, counted from *v* = 0, form a ladder with equal steps,
  and its partition function is a geometric series." The levels of 15.3 (Eq. 15.10, cite) measured from
  the ground level, so the zero-point energy is kept out of *q* (said once; 26.3 returns it); the
  **characteristic vibrational temperature** (`\term`) *Θ*<sub>V</sub> = *hcν̃*<sub>e</sub>/*k*<sub>B</sub>
  (`eq-ch25-par-thetav`; it plays the role of 13.3's *Θ*<sub>E</sub>, cite); Math note (geometric series);
  *q*<sub>V</sub> = 1/(1 − e<sup>−*Θ*<sub>V</sub>/*T*</sup>) (`eq-ch25-par-vib`), the sum that 13.2 used for the
  oscillator's mean energy, now named (cite Eq. 13.9 and `chl-ch13-pho-mean`). Limits: *T* ≪ *Θ*<sub>V</sub>
  gives 1, *T* ≫ *Θ*<sub>V</sub> gives *T*/*Θ*<sub>V</sub> (the Math note's small-*x* result). N<sub>2</sub> and
  I<sub>2</sub> stand at the two ends (Table 15.3's ratio, cite). A polyatomic molecule has one factor for
  each normal mode, because the modes are independent (22.5, cite; do not write 3*N* − 6, §4); a doubly
  degenerate bend gives the factor twice (CO<sub>2</sub>, a Practice item).
- a **Quick example** (no title): *q*<sub>V</sub> of N<sub>2</sub> and I<sub>2</sub> at room temperature from
  *Θ*<sub>V</sub> (2–5 lines; the entry's numbers derived). Not adjacent to the Worked example (the
  electronic subsection lies between).
- **Figure 2** (`fig-ch25-par-ladder`, matplotlib, computed): the fractions in *v* = 0, 1, 2, … of
  N<sub>2</sub> and I<sub>2</sub> at room temperature as bars (two panels or side-by-side bars, the same
  vertical scale). Message: a low frequency spreads molecules over many levels. CSV.
- **Table 1** (`tab-ch25-par-thetav`, computed): for five to seven diatomic molecules (N<sub>2</sub>, CO,
  HCl, HF, Cl<sub>2</sub>, F<sub>2</sub>, I<sub>2</sub>, or what the registry holds), ν̃<sub>e</sub>, *Θ*<sub>V</sub>,
  *q*<sub>V</sub> at room temperature and at one stated high temperature (or the fraction above *v* = 0).
  **Table 15.3 already gives *hν*/*k*<sub>B</sub>*T* at room temperature** (that is *Θ*<sub>V</sub>/*T*): do
  not reprint that ratio; the new information is *Θ*<sub>V</sub> as a temperature scale and *q*<sub>V</sub> at
  two temperatures, and the caption says so in a clause citing Table 15.3. Finding-first caption (for
  example: only molecules with *Θ*<sub>V</sub> near or below room temperature use more than one
  vibrational state). If the page budget is tight, drop Table 1 before Figure 2 and say so in your note.
- a **Common misconception**: "Some students expect the partition function to count all the states a
  molecule has." Reply: it counts only those within reach of *k*<sub>B</sub>*T*, weighted by their
  Boltzmann factors, so it changes with temperature: the ladder of N<sub>2</sub> has infinitely many
  states, yet *q*<sub>V</sub> at room temperature is barely above 1 (script). Place it after Table 1 or at
  the end of the vibrational subsection, never beside the Quick example. The chapter's openers: 25.1
  "It is tempting to think …", 25.2 "Some students expect …", 25.3 "A common reading of …", 25.4 "Some
  students picture …".

Box count: Worked example, Quick example, Common misconception (three); no In practice or A look back
(Chapter 25's A look back is 25.1's). Never two of a type adjacent. No forward pointer is needed; at
most one, to 25.3 ("closely spaced levels, Section 25.3") or 25.4, delivered by its target.

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example:
*q*<sub>E</sub> of an atom from its ground term (18.4, cite; a different atom from the Worked example, for
example a ground term whose *J* gives a degeneracy above 2); the fraction of Cl<sub>2</sub> molecules in
*v* = 1 in a chlorination reactor at a stated temperature; (Math skill) the geometric sum for a ladder of
five levels and for an infinite ladder, and the temperature at which they differ by a stated fraction;
*Θ*<sub>V</sub> from a wavenumber and the temperature at which a stated fraction leaves *v* = 0 (an
atmospheric or combustion context); *q*<sub>V</sub> of CO<sub>2</sub> as a product over its four modes at
room temperature (registry wavenumbers, the bend counted twice; a greenhouse-gas context, 22.5 cited);
the effect of moving the zero of energy to the bottom of the well on *q* and on the populations; the
fraction of iodine atoms in their upper fine-structure level at a flame temperature against chlorine's
(the contrast of §5). **Challenges** (1–3), for example: the two-level *q* and populations of proton
spins in a stated magnet at room temperature, compared with the excess of Section 24.1 (Eq. 24.5, cite;
the spin states written in words, because *β* is 1/*k*<sub>B</sub>*T* here); the temperature of a flame from
a measured ratio of the two fine-structure populations of an atom (a value from the registry, or a
ratio stated as chosen and said so); for a ladder whose levels stop at a finite number (a model of a
bond that breaks), how *q* differs from the infinite ladder at low and high *T*. Vary contexts
(combustion, the atmosphere, materials, biology). Avoid mean energies and heat capacities (25.4),
translation and rotation (25.3), and equilibrium constants (26.3). Each with a full worked solution whose
numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: a temperature slider that
moves the bars of Figure 2 and the *q* of Figure 1, with a choice of molecule (Figures 1 and 2 and Table 1
are its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** How many of its states does a molecule actually use at a given temperature, and why
  does nitrogen stay in its lowest vibrational level while iodine does not?
- **Answer:** The sum of the Boltzmann factors, the partition function *q*, is the number of states
  within reach: it grows from the ground degeneracy toward the number of states as *T* rises; for
  widely spaced electronic and vibrational levels it is a short sum, the ground degeneracy for most
  electronic states and 1/(1 − e<sup>−*Θ*<sub>V</sub>/*T*</sup>) for a vibration, near 1 for N<sub>2</sub> and
  several for I<sub>2</sub> at room temperature.
- **Steps** (one per subsection):
  1. The sum that normalizes the populations (*q* defined; fractions).
  2. How many states are within reach (limits, the zero of energy; Math note).
  3. Two levels (the chlorine atom; Figure 1; the Worked example).
  4. Electronic states (the ground degeneracy; O<sub>2</sub>).
  5. An evenly spaced ladder: vibration (*Θ*<sub>V</sub>, *q*<sub>V</sub>; Quick example, Figure 2, Table 1;
     normal modes; the misconception).
- **Entry: a striking number** (the section structure's). The number of vibrational states N<sub>2</sub> and
  I<sub>2</sub> effectively use at room temperature, from the script, in words that match their size,
  building on 15.3's observation that iodine's step is near *k*<sub>B</sub>*T*. By the end of the first page
  the reader knows that the section defines that number and shows how it grows with temperature. The
  other Chapter 25 entries differ: 25.1 opens with a puzzle (why exponential?), 25.3 with its result
  (the states a nitrogen molecule can reach in a liter of air), 25.4 with a historical episode
  (hydrogen's heat capacity).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20; Part IV in `book/src/ch21_*`–`ch24_*`)

Cite by label; never teach again; never reuse an earlier worked example.

- **13.2** (`sec-ch13-photons`): `eq-ch13-pho-mean` (Eq. 13.9, ⟨*E*⟩ = *hν*/(e<sup>*hν*/*k*<sub>B</sub>*T*</sup> − 1)),
  the Math note on *x* = *hν*/*k*<sub>B</sub>*T* with its limits, `chl-ch13-pho-mean` (the geometric series
  summed, with a local *q* for the ratio), the term equipartition of energy.
- **13.3** (`sec-ch13-discrete`): the Einstein temperature *Θ*<sub>E</sub> = *hν*/*k*<sub>B</sub> (term),
  `eq-ch13-dis-einstein` (Eq. 13.19), the Math note calling e<sup>−*Θ*<sub>E</sub>/*T*</sup> a Boltzmann factor;
  Example 13.3 is graphite (not yours).
- **15.3** (`sec-ch15-oscillator`): `eq-ch15-osc-energy` (Eq. 15.10), zero-point energy, **Table 15.3**
  (`tab-ch15-osc-molecules`: H<sub>2</sub>, D<sub>2</sub>, HF, HCl, CO, N<sub>2</sub>, O<sub>2</sub>, I<sub>2</sub>, with
  *hν*/*k*<sub>B</sub>*T* at room temperature, "in every molecule but iodine one vibrational step is many
  times *k*<sub>B</sub>*T*"), the paragraph that nitrogen hardly takes up vibrational energy and iodine is
  the exception, `prc-ch15-osc-iodine` (the temperature at which *k*<sub>B</sub>*T* equals a step for I<sub>2</sub>
  and O<sub>2</sub>); Example 15.3 is HCl's force constant (not yours).
- **15.1, 15.2** (`sec-ch15-box`, `sec-ch15-tunneling`): zero-point energy (term); degeneracy (term).
- **18.4** (`sec-ch18-terms`): `eq-ch18-ter-j` (Eq. 18.16), `eq-ch18-ter-symbol` (Eq. 18.17), a level of
  2*J* + 1 states, multiplicity, term, level (terms), the interval rule; Example 18.4 is carbon's terms
  (not yours; carbon's ground term is also not a good choice for your Practice item, pick another atom).
- **19.3** (`sec-ch19-diatomics`): O<sub>2</sub>'s two unpaired electrons and triplet ground state;
  **23.1** (`sec-ch23-transitions`): the state labels X ${}^{3}\Sigma_\mathrm{g}^{-}$, a
  ${}^{1}\Delta_\mathrm{g}$, b ${}^{1}\Sigma_\mathrm{g}^{+}$ and the energies of a and b in eV (`s231-o2-a-ev`).
- **22.1** (`sec-ch22-light`): `eq-ch22-lig-pop` (Eq. 22.3), CO's three ladders filled at room
  temperature (not yours; do not compare three ladders of one molecule again). **22.3**
  (`sec-ch22-vibration`): `eq-ch22-vib-harm` (Eq. 22.12), the harmonic wavenumber ν̃<sub>e</sub>.
  **22.5** (`sec-ch22-normalmodes`): `eq-ch22-nor-count` (Eq. 22.21), CO<sub>2</sub>'s and water's modes,
  greenhouse gases. **23.3** (`sec-ch23-lasers`): population inversion. **24.1** (`sec-ch24-nuclear`):
  `eq-ch24-nuc-excess` (Eq. 24.5).
- **0.3** (`sec-ch00-estimates`): `eq-ch00-est-exp` (Eq. 0.9); **0.2** (`sec-ch00-calculus`): exponent
  rules. **4.1** (`sec-ch04-spontaneous`): the multiplication rule (Math note).

Molecules and data already used elsewhere: CO's three ladders (22.1), the eight molecules of Table 15.3
and its *hν*/*k*<sub>B</sub>*T* column, I<sub>2</sub> and O<sub>2</sub> in `prc-ch15-osc-iodine`, carbon's terms (18.4),
sodium's doublet (17.3; its fine structure is the electron's spin–orbit doublet, a model for your
atom's doublet, cite in a clause if useful). No partition function, *Θ*<sub>V</sub> or fine-structure
populations of a halogen exist in the book.
