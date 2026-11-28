# Section packet: 25.4 Mean energy and heat capacity

Chapter 25 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–24 are
merged and edited (Parts I–IV are complete in draft). Part V (Chapters 25–27) is being packeted and
written in parallel, so no Part V section exists in `book/` yet. You work only in your sandbox
`sandboxes/s254/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part V only, and its references into Chapters 0–24 print the right numbers as
plain text, without links. Read Chapters 0–24 in `ROOT/book/src`. Every other Part V section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Values of
earlier chapters do not load in a short book: if you print a value an earlier chapter printed,
compute it in your own script from the registry with the same keys and rounding, and assert in the
script that it matches what that chapter prints. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part V belongs to semester 2 and closes the book.

## 1. Assignment

- **Section:** 25.4 *Mean energy and heat capacity*, Chapter 25 *Partition functions*, the last of four
  sections. **It delivers the last clause of the chapter's "Why it matters"**: the populations predict
  the heat capacity of air (N<sub>2</sub>'s *C*<sub>*V*,m</sub> at room temperature, term by term, against
  the tabulated value). It also closes the accounts of Sections 2.3 and 2.4 (vibrations "take up energy
  only once the temperature is high enough"; CO<sub>2</sub>'s low heat-capacity ratio) and is the payoff
  that connects the levels of Parts III and IV to the measurements of Part I.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 on the lead and the historical entry; 450 on the mean energy from
  ln *q* with its Math note; 400 on the two checks; 450 on equipartition and where it fails with the
  Quick example; 900 on heat capacity motion by motion (chain-rule Math note, Figure 1, N<sub>2</sub> and
  CO<sub>2</sub>, the Einstein paragraph); 450 on the Worked example; 400 on the two-level peak; 450 on
  hydrogen with Figure 2; 150 on the misconception; 150 on the In practice.
- **Outline row, verbatim** (`outline/part5_statmech.md`, draft 0.2, approved by the
  editor-in-chief on 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 25.4 | Mean energy and heat capacity | 5 | The mean energy ⟨*ε*⟩ = −d ln *q*/d*β*; 3/2 *k*<sub>B</sub>*T* of Section 1.2 and the oscillator energy of Eq. 13.9 recovered in one line each; equipartition as the high-temperature limit; *C*<sub>*V*,m</sub> from d⟨*ε*⟩/d*T*; why vibrations add little to the heat capacity of N<sub>2</sub> at room temperature and much to that of CO<sub>2</sub> (Sections 2.3 and 2.4); the heat capacity of a diatomic gas from a few kelvin to thousands, compared with tabulated data; the vibrational term as Einstein's function of Section 13.3 for one oscillator; the two-level (Schottky) peak; the heat capacity of hydrogen and the ortho–para puzzle | Derivative of the logarithm of a function; changing the variable from *β* to *T* (chain rule) |

- **Section structure** (`outline/part5_sections.md`, approved): Key idea "The mean energy of a molecule
  is the slope −d ln *q*/d*β*, so each kind of motion adds its share to the heat capacity only once
  *k*<sub>B</sub>*T* reaches its level spacing, and equipartition is the high-temperature limit." Entry
  (historical episode): in the 1920s the measured heat capacity of hydrogen gas fell below every model
  as it was cooled, and the puzzle was solved only when Dennison treated ortho- and para-hydrogen as two
  gases that do not interconvert (registry history entry). Six subsections, kept in this order (§10).
  The Key idea may be reworded (at most about 30 words), not changed in substance. **Outline decision 5
  (2026-11-15):** heat capacities of solids get one paragraph here (Einstein's solid as three
  oscillators per atom); Debye's model stays out.
- **Titles.** Under the revised rule 4 standard names stay: "Mean energy and heat capacity" (approved;
  Atkins 13D.2 reads "The mean energy of a system", Engel & Reid 15.3 "Heat Capacity"). Do not use
  Atkins 13E.1(b) "The heat capacity" or 13D.2's "The mean energy of a system" as headings. The working
  subsection titles below are fine; "Equipartition" and "Ortho- and para-hydrogen" are standard names.
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "… one formula, the Boltzmann
  distribution, predicts these populations and with them the heat capacity of air." **You deliver "the
  heat capacity of air"**, as N<sub>2</sub>'s *C*<sub>*V*,m</sub> at room temperature computed term by term and
  compared with the tabulated value (the Worked example); one clause may add that O<sub>2</sub> and argon,
  the other main components of air, follow the same rules (no new calculation). Do not repeat the
  opener's sentence; refer back to it in a clause.

## 2. Neighbors

**Before this section (Chapter 25):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 25.1 | The Boltzmann distribution | 4 | Configurations and weights; dominance; the ratio *N*<sub>*i*</sub>/*N*<sub>*j*</sub> = (*g*<sub>*i*</sub>/*g*<sub>*j*</sub>) exp(−(*ε*<sub>*i*</sub> − *ε*<sub>*j*</sub>)/*k*<sub>B</sub>*T*); *β* = 1/*k*<sub>B</sub>*T* | Stirling; exponential and logarithm as inverses |
| 25.2 | The molecular partition function | 4 | *q* and its limits; zero of energy at the ground level; a chlorine atom's fine-structure doublet (*q*<sub>E</sub>, populations); O<sub>2</sub>'s electronic states; *q*<sub>V</sub> = 1/(1 − e<sup>−*Θ*<sub>V</sub>/*T*</sup>), *Θ*<sub>V</sub>; a product over normal modes | Geometric series; e<sup>−*x*</sup> for large and small *x* |
| 25.3 | Translation and rotation | 4 | *q* = *q*<sub>T</sub>*q*<sub>R</sub>*q*<sub>V</sub>*q*<sub>E</sub>; *q*<sub>T</sub> = *V*/*Λ*³; *q*<sub>T</sub>/*N*; *q*<sub>R</sub> as a sum and as *T*/*σΘ*<sub>R</sub>; normalized rotational populations; the symmetry number; ortho- and para-hydrogen (even and odd *J*, spin weights 1 and 3), their equilibrium ratio and slow conversion; the conversion heat of liquid hydrogen (In practice) | Replacing a sum by an integral; the Gaussian integral |

25.1–25.3 are written at the same time and are placeholders in SB. Planned Key ideas (not final):
25.1, the configuration with populations falling exponentially has by far the most microstates, and
the ratio of two populations is exp(−Δ*ε*/*k*<sub>B</sub>*T*); 25.2, *q* is the number of states a molecule
can effectively reach, and for widely spaced levels it is a short sum; 25.3, translational and
rotational sums become integrals, and symmetry and nuclear spin decide which rotational states exist.
**You build on all three**: restate each partition function you differentiate in words or as a display
attributed to its section ("the vibrational partition function of Section 25.2,
*q*<sub>V</sub> = 1/(1 − e<sup>−*Θ*<sub>V</sub>/*T*</sup>)"), never by their equation numbers; the same for
*q*<sub>T</sub> ∝ *V*/*Λ*³ and *q*<sub>R</sub> = *T*/*σΘ*<sub>R</sub> (25.3), the two-level *q*<sub>E</sub> of the chlorine
atom (25.2) and the even-*J* and odd-*J* sums of hydrogen with spin weights 1 and 3 (25.3). Writing a
known formula again with its source is allowed; deriving it again is not. **26.1 and 26.2 cite you**:
26.1 writes *U* = −∂ln *Q*/∂*β* by analogy with your ⟨*ε*⟩; 26.2 takes *U* and *C*<sub>*V*</sub> from you.

**Who owns what in Part V.** All nine sections are written in parallel, each in its own sandbox. Cite
the others only by section label, never their equations, figures, tables, boxes or `\val` keys. The
owners in this table are the same in all four Chapter 25 packets.

| Topic | Owner |
| --- | --- |
| Microstates and macrostates of two dice (a bridge, not new terms); configurations and weights over energy levels, *W* = *N*!/∏*N*<sub>*i*</sub>!; the dominance of the most probable configuration; the ratio argument for the Boltzmann distribution; *β* as the name of 1/*k*<sub>B</sub>*T*; terms *Boltzmann distribution*, *configuration*, *weight*, *most probable configuration*; the chapter's A look back (Boltzmann's counting and the grave) | 25.1 (`sec-ch25-boltzmann`) |
| Definition of *q* and its reading as the effective number of states; the zero of energy; electronic and vibrational partition functions; *Θ*<sub>V</sub>; the two-level system (its *q* and populations); a polyatomic *q*<sub>V</sub> as a product over modes; term *partition function* (*molecular partition function*) | 25.2 (`sec-ch25-partition`) |
| Factorization of *q*; *q*<sub>T</sub>, *Λ*; *q*<sub>T</sub>/*N*; *q*<sub>R</sub>, *Θ*<sub>R</sub>, symmetry number *σ*; normalized rotational populations; ortho- and para-hydrogen and their equilibrium; the conversion heat of normal hydrogen (In practice); the Maxwell–Boltzmann distribution derived (a Challenge) | 25.3 (`sec-ch25-transrot`) |
| **⟨*ε*⟩ = −d ln *q*/d*β*; equipartition as a limit (term *equipartition theorem*); molecular heat capacities of gases; the two-level (Schottky) peak; hydrogen's heat capacity; one paragraph on solids (Einstein's three oscillators per atom); gas-phase heat-capacity tables computed from spectroscopic constants (In practice)** | **25.4** (`sec-ch25-energy`) |
| Ensembles, *Q*, energy fluctuations, *Q* = *q*<sup>*N*</sup>/*N*!, *B*(*T*) from the potential | 26.1 (`sec-ch26-canonical`) |
| *S* from *Q*, the Sackur–Tetrode equation, statistical against calorimetric entropy, mixing as a count | 26.2 (`sec-ch26-entropy`) |
| *A*, *p*, *H*, *G* from *Q*; *G*<sub>m</sub>° from *q*; *K* from partition functions; Δ*E*<sub>0</sub>; I<sub>2</sub> dissociation, H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD | 26.3 (`sec-ch26-equilibrium`) |
| *K*<sup>‡</sup>, *k*<sub>B</sub>*T*/*h*, the Eyring equation derived, *κ*, steric factor counted | 27.1 (`sec-ch27-rates`) |
| Δ<sup>‡</sup>*S* as a count, *c*°, *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*, isotope effects, limits of TST | 27.2 (`sec-ch27-activation`) |

So in this section: energies and heat capacities of one molecule and of a mole of independent
molecules. No *Q*, no ensembles, no energy fluctuations (26.1); write *U*<sub>m</sub> = *N*<sub>A</sub>⟨*ε*⟩ for
independent molecules in one clause (2.3's internal energy, cite) and leave the general route to 26.1.
No entropy (26.2). No *C*<sub>*p*</sub> beyond *C*<sub>*p*,m</sub> = *C*<sub>*V*,m</sub> + *R* for an ideal gas (2.3's
Eq. 2.11, cite) where the tables give *C*<sub>*p*,m</sub>. The ortho–para equilibrium itself and its
conversion heat at the boiling point are 25.3's; you use its level sets for the heat capacity.

**Chapter 25's shared examples, so that no calculation is done twice.** 25.1: two dice, a small model
ladder. 25.2: the chlorine atom's doublet (its *q* and populations), O<sub>2</sub>'s states, the
vibrational ladders of N<sub>2</sub> and I<sub>2</sub>, CO<sub>2</sub>'s *q*<sub>V</sub>. 25.3: *q*<sub>T</sub> and *q*<sub>R</sub>
of N<sub>2</sub> in room air, helium at its boiling point, HCl, ortho- and para-hydrogen, the conversion heat
of liquid hydrogen. **25.4: N<sub>2</sub>'s *C*<sub>*V*,m</sub> term by term at room temperature and at a high
temperature (the Worked example, Figure 1), CO<sub>2</sub>'s bend and heat-capacity ratio (Your turn), the
two-level heat capacity of 25.2's chlorine atom (the Schottky subsection), hydrogen's rotational heat
capacity (Figure 2), the rotational contribution of N<sub>2</sub> (Quick example).** 26.1: argon's energy
fluctuation; 26.2: argon's and N<sub>2</sub>'s entropies.

**Chapter-wide rules for Chapter 25** (all four packets carry them):

- **Heat in words.** *q* is the partition function in every Part V section, so heat is written in
  words ("the energy transferred as heat", "the heat released"); "heat capacity" is a name and stays.
  Quote 2.3's definitions without *q*<sub>*V*</sub>: *C*<sub>*V*</sub> = (∂*U*/∂*T*)<sub>*V*</sub> (Eq. 2.7) is enough.
  The reaction quotient, where needed, is *Q*<sub>r</sub>.
- **Units.** Level energies of molecules as wavenumbers in cm⁻¹ or as characteristic temperatures in K
  where a spectroscopic constant is the input, in J per molecule where *k*<sub>B</sub>*T* is the
  comparison, and in kJ mol⁻¹ beside them where a Part I quantity is compared; heat capacities in
  J K⁻¹ mol⁻¹ and as multiples of *R* (say which in each figure); temperatures in K.
- **Characteristic temperatures, one convention for the chapter:** *Θ*<sub>V</sub> = *hc*ν̃<sub>e</sub>/*k*<sub>B</sub>
  from the harmonic wavenumber ν̃<sub>e</sub> (22.3's Eq. 22.12, the ν̃ of Table 15.3) and
  *Θ*<sub>R</sub> = *hcB̃*<sub>e</sub>/*k*<sub>B</sub> from the equilibrium rotational constant, both from
  `diatomic_constants_X_huber_herzberg`, said once in each section that uses them (harmonic oscillator
  and rigid rotor as models; the anharmonic and distortion corrections named in a clause where a
  comparison with tabulated data needs them: your Worked example's high temperature and Figure 1 above
  about a thousand kelvin are such places; say how large the remaining difference is, from the script).
  For CO<sub>2</sub>'s modes use the registry's fundamentals and say so.
- **Part III–IV conventions.** Vectors with `\vect{}`. Constants in the text at four figures; more digits
  only inside a chain that needs them, said where it happens. Measured ionization energies at
  0.001 eV. Four-digit numbers ungrouped (2500, not 2,500; thousands commas in prose from 10,000 up).
  Never a `\val` key whose value has a thousands comma inside `\SI` or `\num`: write
  `\val{key}~\si{unit}`, and run `python -I tools/si_comma_check.py SB` before your final builds.
- **Measured, computed by our script, or computed elsewhere:** text and captions say which. Tabulated
  gas-phase heat capacities (JANAF, NIST) are themselves computed from spectroscopic constants, not
  measured: say "tabulated" for them, "measured" only for calorimetric data (hydrogen's points).
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms
  of §4 below.
- **History** (names, dates, "first") only with a checked source in the registry's `history` section.
- **Proportion.** The editor-in-chief removed an overgrown In practice box and a figure from Part III:
  keep boxes short, and let every figure do one job.

## 3. Prerequisites the reader brings

Part V (parallel): the Boltzmann distribution and *β* (25.1); *q*, *q*<sub>V</sub>, *Θ*<sub>V</sub>, *q*<sub>E</sub> of a
two-level atom (25.2); *q*<sub>T</sub>, *q*<sub>R</sub>, *Θ*<sub>R</sub>, *σ*, ortho- and para-hydrogen (25.3). Part I:
⟨½*mv*²⟩ = 3/2 *k*<sub>B</sub>*T* (1.2, Eq. 1.11); *C*<sub>*V*</sub> = (∂*U*/∂*T*)<sub>*V*</sub>, *C*<sub>*p*</sub> − *C*<sub>*V*</sub> =
*nR*, heat capacities of gases rising with temperature, Figure 2.7 (2.3); the heat-capacity ratio *γ* and
Table 2.2 with CO<sub>2</sub> below its model value (2.4); a partial derivative (2.5). Part III: the
oscillator's mean energy (13.2, Eq. 13.9) and equipartition of energy, ½*k*<sub>B</sub>*T* per square term
(13.2, term); the Einstein model, *Θ*<sub>E</sub> and Eq. 13.19 (13.3), Figure 13.9 and Example 13.3
(graphite); the oscillator ladder and zero-point energy (15.3). Part IV: normal modes and CO<sub>2</sub>'s
bend (22.5). Chapter 0: derivative rules, the chain rule (0.2, Eq. 0.4); e<sup>*x*</sup> ≈ 1 + *x* (0.3,
Eq. 0.9).

## 4. Notation (`spec/notation.md`)

**Listed:** *q* (§7), *β* = 1/*k*<sub>B</sub>*T* (§7), *g*<sub>*i*</sub> (§7), *Θ*<sub>R</sub>, *Θ*<sub>V</sub> (§7);
*C*<sub>*V*,m</sub>, *C*<sub>*p*,m</sub>, *U*, *γ* heat-capacity ratio (§3; Chapter 2 only by the table, but your Your
turn needs it: say in a clause that it is Section 2.4's ratio); *k*<sub>B</sub>, *R*, *N*<sub>A</sub>, *h*, *c*
(§2); *v* vibrational quantum number, *J* rotational (§6).

**Approved for Part V (outline decision 8; not yet in notation.md, list them in your note as used):**
***ε*<sub>*i*</sub>** molecular levels and **⟨*ε*⟩** the mean energy of one molecule (`eq-ch25-ene-mean`);
*N*<sub>*i*</sub>/*N* fractions; *β*. 13.2's Eq. 13.9 writes ⟨*E*⟩ for one oscillator: say in a clause that
it is the ⟨*ε*⟩ of this section, measured from the ground level.

**Not in notation.md; use these forms and list them in your note:**

- **Contributions by motion:** ⟨*ε*⟩<sub>T</sub>, ⟨*ε*⟩<sub>R</sub>, ⟨*ε*⟩<sub>V</sub>, ⟨*ε*⟩<sub>E</sub> and
  *C*<sub>*V*,m</sub><sup>T</sup>, … or *C*<sub>*V*,m</sub>(T), … (choose one form, upright labels matching *q*<sub>T</sub>,
  *q*<sub>R</sub>, *q*<sub>V</sub>, *q*<sub>E</sub>; a superscript T must not be read as a transpose or a temperature,
  so a parenthesized word, *C*<sub>*V*,m</sub>(rot), may read better; propose your choice).
- ***x* = *Θ*/*T*** (or *Θ*<sub>V</sub>/*T*) as the reduced variable of the vibrational and two-level heat
  capacities, defined at each use, as 13.3 did.
- **Hydrogen:** *C*<sub>*V*,m</sub> of para, ortho, the fixed mixture and the equilibrium mixture, labeled in
  words (no new symbols for the two forms).
- **The derivative:** write −d ln *q*/d*β* as the outline does, and say once in words that the volume
  is held fixed (*q*<sub>T</sub> depends on *V*); 26.1 writes the same relation with ∂ for *Q*. If you prefer
  (∂ln *q*/∂*β*)<sub>*V*</sub>, cite 2.5's partial derivative and use it throughout the section; say which in
  your note.

**Collisions:** *β* is 1/*k*<sub>B</sub>*T*, so **the nuclear spin states of hydrogen are named in words**
(para: the antisymmetric spin state; ortho: the three symmetric ones), never α and β; *γ* is the
heat-capacity ratio here (the magnetogyric ratio does not appear); *q* versus heat (above); *ε*
molecular energy (no Lennard-Jones *ε*); *Θ*<sub>E</sub> (13.3) and *Θ*<sub>V</sub> are the same quantity for one
oscillator (say so in a clause; no third symbol); *E* stays the energy of a system in Part V (26.1), so
the mean energy of one molecule is ⟨*ε*⟩, not ⟨*E*⟩; *v* vibrational quantum number (speed does not
appear: the translational check uses 1.2's result, not a speed); *A* not used (Helmholtz energy is
26.3's); the electronic two-level atom's *J* (18.4) appears only in its degeneracies, not beside the
rotational *J* of hydrogen in the same paragraph.

**Terms** (`\term` once each): mean energy (if not marked earlier in the book: check with
`grep -rn "term{mean energy" book/src`), equipartition theorem (13.2 owns "equipartition of energy";
introduce the theorem as the high-temperature limit and cite 13.2 in the same sentence), Schottky
heat capacity (or two-level heat capacity; one name `\term`, the other mentioned once; "Schottky" is a
standard name, not a history claim, but no date or biography). Do not `\term` heat capacity, molar heat
capacity (2.3), heat-capacity ratio (2.4), Einstein model, Einstein temperature, Dulong–Petit law
(13.3), equipartition of energy (13.2), ortho-hydrogen, para-hydrogen, symmetry number (25.3),
partition function (25.2).

## 5. Registry values (`SB/registry/data.json`)

The Part V values are being added now by a registry agent: read **in full**
`work/ch25/registry_values.md` (it covers all of Part V) and its numbers check
`work/ch25/flags_registry.json` as soon as it exists and **before you finalize any number**; every
finding concerns every section, so decide in your script how to handle any that touch you and say so in
your note. Earlier notes, for keys you share: `work/ch21/registry_values.md` (Part IV: CO<sub>2</sub> modes),
`work/ch13/registry_values.md` (Einstein fits), `work/ch15/registry_values.md`. No values are copied into
this packet; the data you need:

- **N<sub>2</sub>** (Worked example, Figure 1, Quick example): `diatomic_constants_X_huber_herzberg` (E);
  tabulated heat capacities `janaf_table` (E; to about a thousand kelvin; an extension to several
  thousand kelvin is N, being added) and `cv_298K_1bar` (E). 2.3 printed N<sub>2</sub>'s heat capacities from
  `cp_shomate`: if you print a value 2.3 printed, recompute and match.
- **CO<sub>2</sub>** (Your turn, a Practice item): `vibrational_frequencies_cccbdb` (E, the bend doubly
  degenerate), `cp_298K_1bar`, `cv_298K_1bar` (E); Table 2.2's ratio (`s24-tab-co2-g`): recompute and
  match.
- **Argon, H<sub>2</sub>O** (Practice items): `cv_298K_1bar` for Ar (E); H<sub>2</sub>O vapor's modes and
  `janaf_table_gas` (E; check that the modes are registered, else propose them).
- **The chlorine atom** (the two-level peak): the same fine-structure entry as 25.2 (N, being added);
  compute its *q*<sub>E</sub> yourself.
- **Hydrogen** (Figure 2, the entry): H<sub>2</sub> constants (E); **measured heat capacities of normal
  (and, if available, para) hydrogen gas at low temperatures** (N, being added); **history: Dennison's
  1927 explanation** (N, being added).
- **The In practice:** a source stating that gas-phase thermodynamic tables (JANAF, NIST) compute heat
  capacities from spectroscopic constants (N, or the JANAF entry's own introduction if the registry
  cites it).
- **A solid** for the Einstein Practice item: one not used in 13.3 (graphite, copper and lead are
  taken; Example 13.3 is graphite); a registry heat capacity or a *Θ*<sub>E</sub> stated as chosen.
- **Constants:** `constants.k_B`, `h`, `c`, `N_A`, `R` (or *N*<sub>A</sub>*k*<sub>B</sub>, as earlier sections do).

**Missing, probably.** If the measured hydrogen data are missing, Figure 2 shows the computed curves
only and the caption says so; if the Dennison entry is missing, the entry becomes a puzzle without
names (the measured fall of hydrogen's heat capacity on cooling, below the equilibrium curve) and you
say so in your note. A value you need that is not there is proposed in your note with its source and
added to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s254-…}` from `compute/ch25/ch25_04.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write °, *,
Greek letters and subscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

- **The derivative of the logarithm of a function** (Math note, outline): d ln *f*/d*x* =
  (1/*f*)(d*f*/d*x*), from the chain rule (0.2, Eq. 0.4, cite) and d ln *u*/d*u* = 1/*u*; then the sum
  Σ*ε*<sub>*i*</sub>*g*<sub>*i*</sub>e<sup>−*βε*<sub>*i*</sub></sup> is −d*q*/d*β*, because each term's derivative brings down
  −*ε*<sub>*i*</sub>. One to four sentences at the first subsection; the steps of ⟨*ε*⟩ itself are in the
  text, not in the note.
- **Changing the variable from *β* to *T*** (Math note, outline): d/d*T* = (d*β*/d*T*)(d/d*β*) with
  d*β*/d*T* = −1/*k*<sub>B</sub>*T*² (the derivative of 1/*T*, 0.2's power rule, cite). At the heat-capacity
  subsection, once.
- **Logarithm of a power** for the checks: ln *q*<sub>T</sub> = ln *V* − (3/2) ln *β* + constant, because
  *Λ*³ ∝ *β*<sup>3/2</sup>; one clause citing 0.2's logarithm rules (not a Math note).
- **The quotient rule or the product rule** for the vibrational and two-level heat capacities: show the
  steps; name the rule in a clause (0.2).

## 7. References to imitate for form, not content

`book/src/ch13_02.tex` (Eq. 13.9 and the equipartition paragraph), `book/src/ch13_03.tex` (the Einstein
heat capacity, its two limits with *Θ*<sub>E</sub>/*T*, Figure 13.9, the misconception about 3*R*),
`book/src/ch02_03.tex` (heat capacities of gases, Figure 2.7, the sentence on vibrations you deliver),
`book/src/ch02_04.tex` (Table 2.2 and CO<sub>2</sub>'s bend), their practice and solution files, and
`book/compute/ch13/ch13_03.py` and `book/compute/ch02/ch02_03.py` (a computed curve against tabulated
data). The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from
earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch25_04.tex` | replace the placeholder; starts `\section{Mean energy and heat capacity}\label{sec-ch25-energy}` (numbers as 25.4) |
| `SB/src/ch25_04_practice.tex` | `\practicegroup{sec-ch25-energy}`, then `\practiceitem{prc-ch25-ene-…}{…}` and `\challengeitem{chl-ch25-ene-…}{…}` |
| `SB/src/ch25_04_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch25/ch25_04.py` | every number; writes `SB/compute/out/ch25_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch25_04_*` |
| `work/ch25/25-04/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P25.n and C25.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). In your prose call them
Practice items and Challenges. Write **4–8 Practice items and 1–3 Challenges**, each with a full worked
solution whose last line is a one-line answer, `\answer{…}` (`spec/formatting.md` §10, 2026-11-15). The
macro is not defined in SB yet: end each solution with a line "Answer: …" and the orchestrator
converts it.

Labels, hyphens only, free part starting with `ene-`: `eq-ch25-ene-…`, `fig-ch25-ene-…`,
`tab-ch25-ene-…`, `ex-ch25-ene-…`, `der-ch25-ene-…`, `prc-ch25-ene-…`, `chl-ch25-ene-…`. `\val` keys
start with `s254-`. Number the mean energy (`eq-ch25-ene-mean`, ⟨*ε*⟩ = −d ln *q*/d*β*), the molar heat
capacity (`eq-ch25-ene-cv`, *C*<sub>*V*,m</sub> = *N*<sub>A</sub> d⟨*ε*⟩/d*T*), the vibrational heat capacity
(`eq-ch25-ene-vib`) and the two-level heat capacity (`eq-ch25-ene-two`); later sections and the chapter
reader may cite them. Do not edit the chapter file `SB/src/ch25.tex`, the opener stub, the
placeholders, Chapters 0–24, the style files or the build scripts; if you need a new command, ask in
your note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In
practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`, no
`\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`;
copy `tools/axe/audit_all.js` to `SB/audit_s254.js` and set its `FILTER` line there to
`/^(Ch25\.S4|Ch25|Ch25\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s254/html/index.html SB\audit_s254.js SB\axe_s254.json`;
read the result file; remove `axe.min.js` afterward. The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s254/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s254/src/ch25_04.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read
⟨*ε*⟩ (`\langle\varepsilon\rangle`), −d ln *q*/d*β*, the exponentials with *Θ*<sub>V</sub>/*T* and the squared
denominators sensibly; set the vibrational and two-level heat capacities as `align` lines if they
exceed about 300 px. Figure 1's stacked areas need patterns or labels next to the bands (never color
alone) and a long description that gives each step in words. Wait for every build to finish before
reporting. Render every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: ⟨*ε*⟩, *C*<sub>*V*,m</sub>). In this order:

- **Lead, as text, with the entry** (§11): the hydrogen puzzle of the 1920s in three or four sentences
  (what was measured, that it fell below every model on cooling, and that Dennison's treatment of two
  gases that do not interconvert resolved it, only as far as the registry entry confirms); then what the
  section establishes: the derivative of ln *q* gives the mean energy, and its temperature derivative
  the heat capacity, motion by motion, with hydrogen as the last case. By the end of the first printed
  page the reader knows the section ends by solving the puzzle.
- **The mean energy from ln *q*, as text with the Math note** ("Weighting each energy by its population
  and adding gives a sum that equals minus the derivative of ln *q* with respect to *β*."). The fraction
  in each level (25.2, cite), the weighted sum, the step with the Math note, and ⟨*ε*⟩ = −d ln *q*/d*β*
  (`eq-ch25-ene-mean`) at fixed volume (§4). **Mean energy** (`\term` if unmarked). Because ln of a
  product is a sum (25.3's factorization, cite), the mean energy is a sum of one term per motion.
- **Two checks, as text.** Translation: *q*<sub>T</sub> ∝ *β*<sup>−3/2</sup> (25.3's *Λ*, cite) gives
  ⟨*ε*⟩<sub>T</sub> = 3/(2*β*) = 3/2 *k*<sub>B</sub>*T*, which is Eq. 1.11 (cite): the *β* of 25.1 is 1/*k*<sub>B</sub>*T*,
  confirmed against the kinetic theory of Part I (this delivers 25.1's pointer). The ladder: *q*<sub>V</sub> of
  25.2 gives ⟨*ε*⟩<sub>V</sub> = *hν*/(e<sup>*βhν*</sup> − 1), which is Eq. 13.9 (cite) in one line; that equation
  measured the energy from the lowest level, as *q*<sub>V</sub> does (one clause).
- **Equipartition and where it fails, as text with the Quick example and the misconception.** Aim: when
  the spacing is far below *k*<sub>B</sub>*T*, every square term in the energy carries ½*k*<sub>B</sub>*T*: the
  **equipartition theorem** (`\term`), which 13.2 stated as a rule of classical physics (cite) and which
  here is the high-temperature limit of ⟨*ε*⟩. Rotation of a linear molecule: *q*<sub>R</sub> = *T*/*σΘ*<sub>R</sub>
  (25.3, cite) gives *k*<sub>B</sub>*T*, two square terms, and *σ* drops out (one clause: a constant factor
  in *q* never changes the energy). Vibration: *k*<sub>B</sub>*T* only for *T* ≫ *Θ*<sub>V</sub> (the small-*x*
  limit, Eq. 0.9, cite); for stiff bonds at room temperature it falls far short (number from the
  script). The quantum oscillator also keeps its zero-point energy, which *q*<sub>V</sub> leaves out and which
  adds nothing to the heat capacity (one clause).
- a **Quick example** (no title): the rotational contribution to *C*<sub>*V*,m</sub> of N<sub>2</sub> at room
  temperature is *R*, because *T* is far above *Θ*<sub>R</sub> (the ratio from the script), 2–5 lines.
- a **Common misconception**: "Some students picture each kind of motion switching on at one
  temperature, as if the heat capacity rose in sharp steps." Reply: the contribution rises smoothly over
  a range of temperature around *Θ* (from about a fifth to about twice *Θ*, or whatever range the
  script's curve gives), because the populations of the upper levels grow gradually (Figure 1). Place it
  after Figure 1 is introduced, or at the end of this subsection with a pointer to Figure 1; never beside
  the Quick example. The chapter's openers: 25.1 "It is tempting to think …", 25.2 "Some students expect
  …", 25.3 "A common reading of …", 25.4 "Some students picture …".
- **Heat capacity, motion by motion, as text with the Math note, Figure 1, the Worked example and the
  Einstein paragraph.** *C*<sub>*V*,m</sub> = *N*<sub>A</sub> d⟨*ε*⟩/d*T* (`eq-ch25-ene-cv`; 2.3's Eq. 2.7 with
  *U*<sub>m</sub> = *N*<sub>A</sub>⟨*ε*⟩ for independent molecules, cite) and the chain rule from *β* to *T* (Math
  note). The vibrational term (`eq-ch25-ene-vib`) with *x* = *Θ*<sub>V</sub>/*T*, its two limits. Adding
  translation, rotation and vibration (electronic: nothing for N<sub>2</sub>, whose first excited state is
  far up; one clause citing 25.2) gives *C*<sub>*V*,m</sub> of a diatomic gas at every temperature (Figure 1).
  For N<sub>2</sub> the vibrational share at room temperature is small, which closes 2.3's account (quote or
  paraphrase 2.3's sentence and cite Figure 2.7); CO<sub>2</sub>'s low bend already contributes, which
  explains its ratio in Table 2.2 (cite; the number is the Your turn). One paragraph on solids (decision
  5): the vibrational term per oscillator, times three oscillators per atom, is Einstein's Eq. 13.19
  (cite), so the solid of 13.3 and the gas of this section obey one formula; Debye's model stays out.
- **Figure 1** (`fig-ch25-ene-n2`, matplotlib, computed from the constants): *C*<sub>*V*,m</sub>/*R* of
  N<sub>2</sub> against *T* on a logarithmic axis, from about 1 K to several thousand kelvin, with the
  translational, rotational and vibrational contributions stacked as bands labeled on the plot, and the
  tabulated values (JANAF, *C*<sub>*p*,m</sub> − *R*) as points where they exist. **Mark N<sub>2</sub>'s boiling
  point and shade or label the region below it "ideal gas, hypothetical"**: nitrogen is a liquid or
  solid there, so the rotational rise near *Θ*<sub>R</sub> is a property of the model, not an observation
  (hydrogen's Figure 2 shows a real rotational rise). Message: each motion adds its share once *T*
  passes its characteristic temperature. CSV. Say in the caption that the curve is computed for a rigid
  rotor and harmonic oscillator and how far it departs from the tabulated points at the highest
  temperatures (anharmonicity, script).
- a **Worked example** (`ex-ch25-ene-nitrogen`): "What is the molar heat capacity of nitrogen at room
  temperature and at a stated high temperature, motion by motion, and how does it compare with the
  tables?" Method in a sentence; each contribution as a multiple of *R* (translation, rotation, vibration
  from *x*); the sum against the tabulated *C*<sub>*p*,m</sub> − *R* (Eq. 2.11, cite); the room-temperature
  result is the heat capacity of air's main component (the opener's clause). What the student would ask:
  why does the high-temperature value still fall short of 7/2 *R*? (Vibration has not reached its
  classical share; the script's *x*.) Your turn: the vibrational contribution of CO<sub>2</sub>'s doubly
  degenerate bend at room temperature, and the heat-capacity ratio it implies, compared with Table 2.2
  (answer in brackets from the script; the stretches add little, say whether you include them).
- an **In practice** (`\begin{practice}{Heat capacities from spectra}` or a title of your own, about
  120 words): the gas-phase heat capacities in the JANAF and NIST tables are computed this way from
  spectroscopic constants, with corrections for anharmonicity and rotation–vibration coupling, rather
  than measured by calorimetry, because the spectroscopic route is more accurate for gases (registry
  source, hedged as the source states); the agreement for N<sub>2</sub> in one number from the script
  (the Worked example's room-temperature value against the table). Place it after the Worked example
  with a paragraph between them, or at the end of the subsection. Section 26.3 checks tabulated
  Gibbs-energy functions in its text (its In practice box is isotope paleothermometry): keep yours to
  heat capacities and do not mention Gibbs energies or entropies.
- **A peak instead of a step, as text.** Aim: the two-level atom of 25.2 (its *q*<sub>E</sub> restated with
  its source): ⟨*ε*⟩ rises from 0 toward the high-temperature value set by the degeneracies, so its heat
  capacity rises and falls again, a peak (`eq-ch25-ene-two`), the **Schottky heat capacity** (`\term`),
  because a system with a top level can absorb only so much energy. A number: the peak temperature and
  height for the chlorine atom (script); one sentence that such peaks are seen in solids with magnetic
  ions or low-lying levels (hedged; no data unless registered). No figure is needed; a Practice item asks
  for the peak temperature of another gap.
- **The heat capacity of hydrogen, as text with Figure 2.** Aim: hydrogen's *Θ*<sub>R</sub> is large (25.3,
  cite), so its rotational heat capacity changes in the range where it is still a gas. Para-hydrogen
  has only even *J*, ortho only odd *J*, with spin weights 1 and 3 (25.3, cite; spin states in words,
  §4): each has its own rotational heat capacity. An equilibrium mixture, whose ratio shifts with *T*, has
  a third curve; a mixture frozen at the room-temperature ratio (normal hydrogen, which does not convert
  without a catalyst, 25.3) has a fourth, the weighted sum of the ortho and para curves. The measured
  points follow the frozen mixture, not equilibrium hydrogen, which is Dennison's resolution (the entry
  closed, as far as the history entry supports). Last sentence of the section: a concrete line that ties
  the chapter together (the levels of Part III, through *q*, give the heat capacity of Part I), without
  summarizing the section.
- **Figure 2** (`fig-ch25-ene-hydrogen`, matplotlib, computed from the H<sub>2</sub> constants, rigid rotor):
  the rotational *C*<sub>*V*,m</sub>/*R* of hydrogen against *T* (from about 20 K to a few hundred kelvin)
  for para-hydrogen, the equilibrium mixture and the mixture frozen at the high-temperature ratio, with
  measured points for normal hydrogen if registered (§5; a different marker for para-hydrogen data if
  available). Ortho alone may be omitted if the panel is crowded (say so). Labels next to the curves.
  Message: hydrogen behaves as a mixture frozen at its room-temperature ratio. CSV.

Box count: Quick example, Common misconception, Worked example, In practice (four). Never two of a type
adjacent; keep text between the Quick example and the misconception. No forward pointer is needed; at
most one (to 26.2 for entropy or 26.1 for *Q*), delivered by its target.

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example:
⟨*ε*⟩ of 25.2's chlorine atom at two temperatures (a flame context; recomputed); *C*<sub>*V*,m</sub> of argon,
N<sub>2</sub> and CO<sub>2</sub> by equipartition and with vibration included (the atmosphere's heat capacity;
compare with tabulated values); the temperature at which the vibrational share of N<sub>2</sub> reaches a
stated fraction of *R* (combustion); (Math skill) −d ln *q*/d*β* for *q* = *a*/*β*<sup>*n*</sup>, and what
*n* is for translation, for linear rotation and for nonlinear rotation; the heat-capacity ratio of H<sub>2</sub>O
vapor from its modes, compared with a tabulated value; the Schottky peak temperature of a two-level system
with a stated gap (for example a paramagnetic ion in a crystal, gap stated as chosen); Einstein's
function of Section 13.3 recovered from the vibrational term, for a solid not in 13.3 (not graphite,
copper or lead). **Challenges** (1–3), for example: *C*<sub>*V*,m</sub> of I<sub>2</sub> against temperature and
why it reaches the classical value early (25.2's low *Θ*<sub>V</sub>, recomputed); **the heat released when
normal hydrogen relaxes to equilibrium at the boiling point of liquid nitrogen**, from the mean
rotational energies of the ortho and para sets at that temperature, compared with the same quantity at
hydrogen's own boiling point (a liquefaction plant's precooling stage). (Changed from the section
structure's C2, which repeated 25.3's In practice: the conversion heat at hydrogen's boiling point is a
difference of two levels and is 25.3's; at 77 K several levels are populated and the mean energies of
this section are needed. Compute both temperatures in your own script.) Vary contexts (the atmosphere,
combustion, cryogenics, materials). Avoid entropies (26.2) and ensembles (26.1). Each with a full worked
solution whose numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: *C*<sub>*V*,m</sub>(*T*) of a
diatomic gas with *Θ*<sub>R</sub> and *Θ*<sub>V</sub> sliders, and the hydrogen curves with a slider for the
frozen ortho fraction (Figures 1 and 2 are their static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** How much energy does a molecule hold at a given temperature, how much does it take up
  per kelvin, and why did hydrogen's heat capacity defy every model until its two forms were treated as
  separate gases?
- **Answer:** The mean energy is −d ln *q*/d*β*, a sum of one term per motion; each term reaches its
  equipartition value only once *k*<sub>B</sub>*T* exceeds its level spacing, so the heat capacity climbs
  in smooth steps (translation at once, rotation above *Θ*<sub>R</sub>, vibration above *Θ*<sub>V</sub>), a
  two-level system gives a peak instead, and hydrogen, whose ortho and para forms do not interconvert,
  follows the curve of a frozen mixture.
- **Steps** (one per subsection):
  1. The mean energy from ln *q* (Math note).
  2. Two checks (3/2 *k*<sub>B</sub>*T*; Eq. 13.9).
  3. Equipartition and where it fails (Quick example; misconception).
  4. Heat capacity, motion by motion (Math note; Figure 1; Worked example; In practice; solids).
  5. A peak instead of a step (the chlorine atom).
  6. The heat capacity of hydrogen (Figure 2; the entry's puzzle solved).
- **Entry: a historical episode** (the section structure's). Hydrogen's heat capacity in the 1920s,
  as far as the registry history entry confirms (fallback in §5). By the end of the first page the reader
  knows that the section will compute heat capacities motion by motion and end with hydrogen. The other
  Chapter 25 entries differ: 25.1 opens with a puzzle (why exponential?), 25.2 with a striking number
  (iodine against nitrogen), 25.3 with its result (the states a nitrogen molecule can reach).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20; Part IV in `book/src/ch21_*`–`ch24_*`)

Cite by label; never teach again; never reuse an earlier worked example.

- **1.2** (`sec-ch01-speeds`): `eq-ch01-spd-ke` (Eq. 1.11, ½*m*⟨*v*²⟩ = 3/2 *k*<sub>B</sub>*T*); Example 1.2 is
  collisions in nitrogen (not yours).
- **2.3** (`sec-ch02-heatcap`): heat capacity, heat capacity at constant volume, molar heat capacity
  (terms), `eq-ch02-cap-cv` (Eq. 2.7), `eq-ch02-cap-cpcv` (Eq. 2.11), Figure 2.7 (`fig-ch02-cap-gases`:
  "A gas whose molecules vibrate easily has a heat capacity that grows steeply with temperature") and
  the sentence that vibrations "take up energy only once the temperature is high enough"; Derivation 2.2
  (heat capacities of an ideal gas); Example 2.3 is heating CO<sub>2</sub> at constant pressure (not yours).
- **2.4** (`sec-ch02-adiabatic`): `eq-ch02-adi-gamma` (Eq. 2.17), Table 2.2 (`tab-ch02-adi-gamma`,
  CO<sub>2</sub> below its model value because its bend already takes up energy).
- **2.5** (`sec-ch02-dependence`): partial derivatives (Math notes).
- **13.2** (`sec-ch13-photons`): `eq-ch13-pho-mean` (Eq. 13.9), equipartition of energy (term, ½*k*<sub>B</sub>*T*
  per square term, *C*<sub>*V*,m</sub> = 3/2 *R* for a monatomic gas), the Math note on *x*/(e<sup>*x*</sup> − 1).
- **13.3** (`sec-ch13-discrete`): `eq-ch13-dis-dulong` (Eq. 13.18), `eq-ch13-dis-einstein` (Eq. 13.19),
  Einstein model and Einstein temperature (terms), Figure 13.9 (lead, copper, graphite), the misconception
  about 3*R* at room temperature, Example 13.3 (graphite; not yours).
- **15.3** (`sec-ch15-oscillator`): zero-point energy and Table 15.3 (N<sub>2</sub>'s stiff bond hardly takes
  up energy at room temperature: you give the number that completes it).
- **22.5** (`sec-ch22-normalmodes`): CO<sub>2</sub>'s modes, the bend doubly degenerate.
- **0.2, 0.3** (`sec-ch00-calculus`, `sec-ch00-estimates`): the chain rule (Eq. 0.4), power rule,
  logarithm rules, `eq-ch00-est-exp` (Eq. 0.9).
- **4.4** (`sec-ch04-thirdlaw`): the Debye *T*³ law (term, Eq. 4.20) for solids at low temperature: cite
  in one clause in the solids paragraph if useful; Debye's model itself stays out.

Molecules and data already used elsewhere: N<sub>2</sub> and CO<sub>2</sub> heat capacities from Shomate fits
(2.3), CO<sub>2</sub>'s ratio (2.4), graphite, copper and lead (13.3), heating CO<sub>2</sub> (Example 2.3). No
mean energy from a partition function, no rotational or two-level heat capacity and nothing on
hydrogen's heat capacity exist in the book.
