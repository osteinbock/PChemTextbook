# Section packet: 25.1 The Boltzmann distribution

Chapter 25 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–24 are
merged and edited (Parts I–IV are complete in draft). Part V (Chapters 25–27) is being packeted and
written in parallel, so no Part V section exists in `book/` yet. You work only in your sandbox
`sandboxes/s251/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part V only, and its references into Chapters 0–24 print the right numbers as
plain text, without links. Read Chapters 0–24 in `ROOT/book/src`. Every other Part V section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Values of
earlier chapters do not load in a short book: if you print a value an earlier chapter printed,
compute it in your own script from the registry with the same keys and rounding, and assert in the
script that it matches what that chapter prints. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part V belongs to semester 2 and closes the book.

## 1. Assignment

- **Section:** 25.1 *The Boltzmann distribution*, Chapter 25 *Partition functions*, the first of four
  sections. **It delivers the core of the chapter's "Why it matters"**: one formula, the Boltzmann
  distribution, predicts the populations of levels. (The N<sub>2</sub> numbers of the chapter idea are
  delivered by 25.2 and 25.3, the heat capacity of air by 25.4; do not compute them here.)
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 250 on the lead and the entry; 400 on the two dice and the bridge to
  levels; 350 on configurations and their weights; 450 on one configuration outweighing the rest with
  the Stirling Math note; 650 on the ratio of two populations with its Derivation; 300 on where the
  1/*T* comes from; 300 on ratios of many populations; 350 on the Worked example; 150 on the
  misconception; 150 on the A look back.
- **Outline row, verbatim** (`outline/part5_statmech.md`, draft 0.2, approved by the
  editor-in-chief on 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 25.1 | The Boltzmann distribution | 4 | Configurations of molecules over levels at fixed number and energy; the weight *W* = *N*!/∏*N*<sub>*i*</sub>! (the count of Section 4.1 generalized from two boxes to many levels); why one configuration dominates when *N* is large (the reason populations are sharp); the Boltzmann distribution from the ratio of two populations (Derivation, skippable): a molecule moves from level *j* to level *i* while a large surroundings at temperature *T* gives up the energy difference, the surroundings' count of microstates changes by the factor exp(−Δ*ε*/*k*<sub>B</sub>*T*) (from *S* = *k*<sub>B</sub> ln *W*, Section 4.1, and d*S* = heat/*T*, Eq. 4.8), so *N*<sub>*i*</sub>/*N*<sub>*j*</sub> = (*g*<sub>*i*</sub>/*g*<sub>*j*</sub>) exp(−(*ε*<sub>*i*</sub> − *ε*<sub>*j*</sub>)/*k*<sub>B</sub>*T*), which keeps the promise of Section 4.1 that the dependence is exactly 1/*T* (*β* = 1/*k*<sub>B</sub>*T* needs no separate identification); the Boltzmann factor of Section 11.1 recovered | Factorials and Stirling's approximation (Section 7.2 recalled); the exponential and the logarithm as inverse functions (a ratio of counts from an entropy difference) |

- **Section structure** (`outline/part5_sections.md`, approved): Key idea "Of all the ways that many
  molecules can share a fixed energy, the configuration with populations falling exponentially with
  energy has by far the most microstates, and the ratio of two populations is
  exp(−Δ*ε*/*k*<sub>B</sub>*T*), the factor of Section 11.1." Entry (puzzle): Sections 11.1 and 22.1
  used the Boltzmann factor as a rule; why should populations fall exponentially with energy rather
  than in any other way, and why does the same factor hold for molecules, atoms and nuclear spins
  alike? The Key idea may be reworded (at most about 30 words), not changed in substance.
- **Editor-in-chief's addition (2026-11-15), binding:** introduce microstates and macrostates through
  **two distinguishable dice** before the molecular case. The ordered pair of faces is the microstate,
  the sum is the macrostate, and the multiplicity (the number of ordered pairs that give a sum) decides
  its probability, so the middle sum is the most likely one. Then bridge to statistical mechanics:
  faces become energy levels, a fixed sum becomes a fixed total energy, and the count of arrangements
  becomes *W*. Cite Section 4.1's four-molecule count (Figure 4.1, Eq. 4.1) without repeating it, and go
  on to the population-ratio derivation. All counts and probabilities come from your script. A small
  computed figure (multiplicity against the sum, over all sums) fits if the page budget allows (§10).
  This adds one step to the storyline (§11) and one subsection at the start; the rest of the
  section structure keeps its order.
- **Titles.** Under the revised rule 4 (2026-11-15) the standard name stays: "The Boltzmann
  distribution" is word for word Atkins 13A and Engel & Reid 13, and is approved as a standard name.
  Do not use Atkins 13A's subheadings "Configurations and weights" or "The most probable distribution"
  as headings (the outline's draft 0.1 renaming records them). The working subsection titles below
  avoid them.
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "at room temperature almost
  every N<sub>2</sub> molecule in the air is in its lowest vibrational level but spread over many
  rotational levels; one formula, the Boltzmann distribution, predicts these populations and with
  them the heat capacity of air." You deliver "one formula": where it comes from. You may refer back
  to the opening in a clause; do not compute N<sub>2</sub>'s populations.

## 2. Neighbors

**After this section (Chapter 25):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 25.2 | The molecular partition function | 4 | Definition of *q* as the normalizing sum; *q* as the effective number of accessible states; degeneracies *g*<sub>*i*</sub>; the limits *T* → 0 and *T* → ∞; the zero of energy; a two-level system with degeneracies (a halogen atom's fine-structure doublet; levels and *J* from Section 18.4); electronic partition functions and degenerate ground states (O<sub>2</sub>'s triplet, Section 19.3); the uniform ladder as the vibrational partition function, *Θ*<sub>V</sub>, and why N<sub>2</sub> sits in *v* = 0 while I<sub>2</sub> does not (the sum is that of Section 13.2, now given a name); polyatomic molecules as a product over normal modes (Section 22.5) | The sum of a geometric series; e<sup>−*x*</sup> for large and small *x* (Eq. 0.9) |
| 25.3 | Translation and rotation | 4 | Factorizing *q* into translational, rotational, vibrational and electronic parts; the translational partition function from the levels of Section 15.1 and the thermal wavelength *Λ*; *q*<sub>T</sub>/*N* as the number of states per molecule, and why it is small for a cold light vapor (He and H<sub>2</sub> at their boiling points, keeping the promise of Section 4.2); the rotational partition function, its high-temperature form and *Θ*<sub>R</sub>; normalized rotational populations (the unnormalized ratio and *J*<sub>max</sub> are cited from Section 22.2); the symmetry number as the count of rotations of the point group (Section 21.1); ortho- and para-hydrogen from the spin counts of Section 18.3 and the spin statistics of Section 22.4, their equilibrium ratio against temperature and their slow conversion | Replacing a sum by an integral; the Gaussian integral |
| 25.4 | Mean energy and heat capacity | 5 | The mean energy ⟨*ε*⟩ = −d ln *q*/d*β*; 3/2 *k*<sub>B</sub>*T* of Section 1.2 and the oscillator energy of Eq. 13.9 recovered in one line each; equipartition as the high-temperature limit; *C*<sub>*V*,m</sub> from d⟨*ε*⟩/d*T*; why vibrations add little to the heat capacity of N<sub>2</sub> at room temperature and much to that of CO<sub>2</sub> (Sections 2.3 and 2.4); the heat capacity of a diatomic gas from a few kelvin to thousands, compared with tabulated data; the vibrational term as Einstein's function of Section 13.3 for one oscillator; the two-level (Schottky) peak; the heat capacity of hydrogen and the ortho–para puzzle | Derivative of the logarithm of a function; changing the variable from *β* to *T* (chain rule) |

25.2–25.4 are written at the same time and are placeholders in SB. Their planned Key ideas (not
final): 25.2, the partition function *q*, the sum of the Boltzmann factors of a molecule's states, is
the number of states the molecule can effectively reach, and for widely spaced levels it is a short
sum; 25.3, translational and rotational levels lie so close that their sums become integrals, a
molecule in an ordinary gas reaches an enormous number of translational states, and symmetry and
nuclear spin decide which rotational states exist; 25.4, the mean energy is −d ln *q*/d*β*, so each
motion adds its share to the heat capacity once *k*<sub>B</sub>*T* reaches its spacing. **All three
build on your ratio and your *β***: 25.2 names your normalizing sum *q*, 25.3 applies your
distribution to translational states, and 25.4 checks your *β* = 1/*k*<sub>B</sub>*T* against
3/2 *k*<sub>B</sub>*T* of Section 1.2. They cannot cite your equations (parallel writing); they restate
the ratio in words and cite this section.

**Who owns what in Part V.** All nine sections are written in parallel, each in its own sandbox. Cite
the others only by section label, never their equations, figures, tables, boxes or `\val` keys. The
owners in this table are the same in all four Chapter 25 packets.

| Topic | Owner |
| --- | --- |
| **Microstates and macrostates of two dice (a bridge, not new terms); configurations and weights over energy levels, *W* = *N*!/∏*N*<sub>*i*</sub>!; the dominance of the most probable configuration; the ratio argument for the Boltzmann distribution; *β* as the name of 1/*k*<sub>B</sub>*T*; terms *Boltzmann distribution*, *configuration*, *weight*, *most probable configuration*; the chapter's A look back (Boltzmann's counting and the grave)** | **25.1** (`sec-ch25-boltzmann`) |
| Definition of *q* and its reading as the effective number of states; the zero of energy; electronic and vibrational partition functions; *Θ*<sub>V</sub>; the two-level system (its *q* and populations); a polyatomic *q*<sub>V</sub> as a product over modes; term *partition function* (*molecular partition function*) | 25.2 (`sec-ch25-partition`) |
| Factorization of *q*; *q*<sub>T</sub>, *Λ*; *q*<sub>T</sub>/*N*; *q*<sub>R</sub>, *Θ*<sub>R</sub>, symmetry number *σ*; normalized rotational populations; ortho- and para-hydrogen and their equilibrium; the Maxwell–Boltzmann distribution derived (a Challenge) | 25.3 (`sec-ch25-transrot`) |
| ⟨*ε*⟩ = −d ln *q*/d*β*; equipartition as a limit (term *equipartition theorem*); molecular heat capacities of gases; the two-level (Schottky) peak; hydrogen's heat capacity | 25.4 (`sec-ch25-energy`) |
| Ensembles, *Q*, energy fluctuations, *Q* = *q*<sup>*N*</sup>/*N*!, *B*(*T*) from the potential | 26.1 (`sec-ch26-canonical`) |
| *S* from *Q*, the Sackur–Tetrode equation, statistical against calorimetric entropy, mixing as a count | 26.2 (`sec-ch26-entropy`) |
| *A*, *p*, *H*, *G* from *Q*; *G*<sub>m</sub>° from *q*; *K* from partition functions; Δ*E*<sub>0</sub>; I<sub>2</sub> dissociation, H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD | 26.3 (`sec-ch26-equilibrium`) |
| *K*<sup>‡</sup>, *k*<sub>B</sub>*T*/*h*, the Eyring equation derived, *κ*, steric factor counted | 27.1 (`sec-ch27-rates`) |
| Δ<sup>‡</sup>*S* as a count, *c*°, *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT*, isotope effects, limits of TST | 27.2 (`sec-ch27-activation`) |

So in this section: the counting and the distribution. No partition function by name beyond one
clause ("the normalizing sum, which Section 25.2 names the partition function"), no mean energy, no
heat capacity, no translational or rotational sums, no ensemble. The misconception about the
"temperature of a molecule" is yours; 26.1 will speak of ensembles, so do not introduce the word.

**Chapter 25's shared examples, so that no calculation is done twice.** **25.1: two dice (the
bridge), a small system of a few molecules sharing a few quanta on an evenly spaced ladder (the Worked
example and Figure 2), the same ladder for growing *N* (Figure 3 or a Challenge), population ratios of
two levels at two temperatures (a Practice item), the inverted populations of a laser (a Practice
item, in words).** 25.2: a chlorine atom's fine-structure doublet (Figure 1, the Worked example), O<sub>2</sub>'s
triplet and its a state, the vibrational ladders of N<sub>2</sub> and I<sub>2</sub>, Table 1 of *Θ*<sub>V</sub>.
25.3: N<sub>2</sub> in room air (*q*<sub>T</sub>, *q*<sub>R</sub>), helium at its boiling point, HCl (Your turn),
ortho- and para-hydrogen. 25.4: N<sub>2</sub>'s heat capacity term by term, CO<sub>2</sub>'s bend, the two-level
peak of 25.2's atom, hydrogen's heat capacity. Your small ladder system is abstract (a model, said so);
do not attach it to N<sub>2</sub> or CO.

**Chapter-wide rules for Chapter 25** (all four packets carry them):

- **Heat in words.** *q* is the partition function in every Part V section, so heat is written in
  words ("the energy transferred as heat", "the heat supplied"); quote Eq. 4.8 and Eq. 4.4 in that form
  (d*S* = (heat taken up reversibly)/*T*), never as *q*<sub>rev</sub>/*T*. The reaction quotient, where
  needed, is *Q*<sub>r</sub>.
- **Units.** Level energies of molecules as wavenumbers in cm⁻¹ or as characteristic temperatures in K
  where a spectroscopic constant is the input, in J per molecule where *k*<sub>B</sub>*T* is the
  comparison, and in kJ mol⁻¹ beside them where a Part I quantity is compared; temperatures in K.
- **Part III–IV conventions.** Vectors with `\vect{}`. Constants in the text at four figures; more digits
  only inside a chain that needs them, said where it happens. Measured ionization energies at
  0.001 eV. Four-digit numbers ungrouped (2500, not 2,500; thousands commas in prose from 10,000 up).
  Never a `\val` key whose value has a thousands comma inside `\SI` or `\num`: write
  `\val{key}~\si{unit}`, and run `python -I tools/si_comma_check.py SB` before your final builds.
- **Characteristic temperatures, one convention for the chapter:** *Θ*<sub>V</sub> = *hc*ν̃<sub>e</sub>/*k*<sub>B</sub>
  from the harmonic wavenumber ν̃<sub>e</sub> (22.3's Eq. 22.12, the ν̃ of Table 15.3) and
  *Θ*<sub>R</sub> = *hcB̃*<sub>e</sub>/*k*<sub>B</sub> from the equilibrium rotational constant, both from
  `diatomic_constants_X_huber_herzberg`, said once in each section that uses them (harmonic oscillator
  and rigid rotor as models; the anharmonic and distortion corrections named in a clause where a
  comparison with tabulated data needs them). Not used in 25.1.
- **Measured, computed by our script, or computed elsewhere:** text and captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms
  of §4 below.
- **History** (names, dates, "first") only with a checked source in the registry's `history` section.
- **Proportion.** The editor-in-chief removed an overgrown In practice box and a figure from Part III:
  keep boxes short, and let every figure do one job.

## 3. Prerequisites the reader brings

General chemistry: probability as a fraction of equally likely outcomes; the idea that molecules have
energy levels. Part I: microstates and macrostates, *W* for molecules in two halves of a box (Eq. 4.1,
Figure 4.1, Table 4.1, Figure 4.2), *S* = *k*<sub>B</sub> ln *W* (Eq. 4.2) and the equal probability of
every microstate of an isolated system (4.1); the entropy change of the surroundings,
Δ*S*<sub>sur</sub> = −(heat taken up by the system)/*T* (Eq. 4.4) and d*S* = (reversible heat)/*T*
(Eq. 4.8, 4.2); Stirling's approximation (Math note, 7.2); 3/2 *k*<sub>B</sub>*T* (1.2). Part II: the
Boltzmann factor as the fraction of molecules with enough energy (11.1, Eq. 11.2, its Math note).
Chapter 0: logarithm and exponential rules (0.2); e<sup>*x*</sup> ≈ 1 + *x* (0.3). Part III: energy
levels and degeneracy (13.3, 15.2), the 2*J* + 1 states of a rotor level (16.3), the oscillator's
evenly spaced ladder (15.3). Part IV: level populations with the number of states of each level
(22.1, Eq. 22.3), rotational populations (22.2, Eq. 22.10), the population excess of nuclear spins
(24.1, Eq. 24.5), population inversion (23.3); exp(−*E*/*k*<sub>B</sub>*T*) as the population of a
state used without derivation in 11.1, 13.2, 13.3, 22.1, 22.2 and 24.1.

## 4. Notation (`spec/notation.md`)

**Listed:** *k*<sub>B</sub> (always with the subscript), *N*<sub>A</sub>, *h* (§2); *T*, *S*, *U* (§3);
*W* number of microstates and *g*<sub>*i*</sub> degeneracy of level *i*, *β* = 1/*k*<sub>B</sub>*T* (§7);
*q* and *Q* are the partition functions (§7), so heat is written in words here (§8).

**Approved for Part V (outline decision 8, 2026-11-15; not yet in notation.md, list them in your note
as used):**

- ***N*<sub>*i*</sub>** for the population of level *i* (the number of molecules in it), ***N*** for the
  total, ***N*<sub>*i*</sub>/*N*** for fractions; **never *p*<sub>*i*</sub>** (pressure and momentum). The
  two-box count of 4.1 wrote *N*<sub>L</sub>; say in a clause that the levels now carry the index *i*.
- ***ε*<sub>*i*</sub>** for the energy of molecular level *i* (lowercase, one molecule) and Δ*ε* for a
  difference between two levels; ***E*** stays the energy of the whole system (a fixed total energy
  *E*). The Lennard-Jones well depth *ε* and the molar absorption coefficient *ε* do not appear in
  Chapter 25. If you number levels from *i* = 0, write the ground level's energy as *ε*<sub>0</sub> only
  where needed; the vacuum permittivity *ε*<sub>0</sub> does not appear in Part V.
- ***β* = 1/*k*<sub>B</sub>*T***, introduced here as a name (`eq-ch25-bol-beta` or inside the ratio
  equation). The spin label β of 18.3 and 24.1 and β-carotene do not appear in this section; if you
  mention nuclear spins (the entry's puzzle), say "spins in the lower level", not α and β.
- **Weights:** *W* for the weight of a configuration (number of microstates that realize it), as 4.1's
  *W*; *W*<sub>sur</sub> for the surroundings' count in the Derivation; ∏ for a product over levels,
  explained in a clause at first use (∏ is to multiplication what Σ is to addition).
- **Dice:** no new symbols; write "the sum" in words (do not write *s* or *S*, which is entropy and
  spin). If you need a symbol for the number of faces, write it in words.
- **Energy quanta of the ladder (Worked example):** the ladder's step written in words or as Δ*ε*; the
  number of quanta in words or, if needed, as a symbol defined inside the Worked example only (not *Q*,
  not *q*, not *n*, which is the amount of substance; propose one in your note if it must appear outside
  the box).

**Collisions:** *q* (above); *β* (above); *ε* (above); *W* the count, not work (work is *w* and does
not appear); *g*<sub>*i*</sub> degeneracy, not the *g*-factor of 24.1 (which does not appear); *N* the
number of molecules, not the number of atoms of 22.5's 3*N* − 6 (which does not appear). Capital Greek
letters used as quantum numbers or labels print upright (OS, 2026-11-15), and a symbol defined inside
one Challenge is fine.

**Terms** (`\term` once each): configuration, weight (of a configuration), most probable configuration,
Boltzmann distribution. Do not `\term` microstate, macrostate, entropy (4.1), Boltzmann factor (11.1
uses the phrase; check with `grep -n "term{" book/src/ch11_01.tex` and do not mark it if it is not
marked; use it as a phrase), Stirling's approximation (7.2's Math note), degeneracy, degenerate (15.2),
population inversion (23.3).

## 5. Registry values (`SB/registry/data.json`)

The Part V values are being added now by a registry agent: read **in full**
`work/ch25/registry_values.md` (it covers all of Part V) and its numbers check
`work/ch25/flags_registry.json` as soon as it exists and **before you finalize any number**; every
finding concerns every section, so decide in your script how to handle any that touch you and say so in
your note. Earlier notes, for keys you share: `work/ch21/registry_values.md` (Part IV),
`work/ch23/registry_values.md`, `work/ch19/registry_values.md`. No values are copied into this packet;
the data you need:

- **Constants:** `constants.k_B`, `N_A`, `h` (and `c` if a Practice item uses a wavenumber). Your
  section is mostly counting; the counts and probabilities are computed, not data.
- **History** (A look back): Boltzmann's 1877 counting paper and the formula *S* = *k* log *W* on his
  grave in Vienna (registry `history`, N, being added). Use only what the entry confirms (the year,
  what the paper did, the inscription and its form). If no entry exists by your final build, leave the
  box out and say so in your note.
- **Photograph (planned, recorded):** Boltzmann's grave in Vienna,
  `book/figures/thirdparty/boltzmann_grave_vienna_2021.jpg` (copy it into `SB/figures/thirdparty/` if
  the sandbox lacks it), CC0, photographed by Bautsch in 2021, Wikimedia Commons; its
  `registry/images.json` entry says `"used_in": "Section 25.1 (planned)"`. It shows the bust and the
  legible inscription *S* = *k* log *W*. Use it as a numbered figure (`fig-ch25-bol-grave`) inside the A
  look back box or directly beside it, with `\figphoto{file}{short alt}{long description}`: a
  finding-first caption, alt text and a long description (literal Unicode) that names the bust and
  quotes the inscription. **Editor-in-chief's request:** the caption or the box says that "log" on the
  stone is the natural logarithm, ln, as was usual in Boltzmann's time (students ask about it). The
  credit is generated from images.json; no credit line in the caption beyond what
  `spec/figures_and_accessibility.md` asks. Update the images.json entry's `used_in` in SB to the final
  figure number and say so in your note (the orchestrator merges it). Look at the image before using
  it (§1a: watermarks, damage). A grave with an equation teaches something (the formula of 4.1 carved
  as Boltzmann's own result), so it is not a bare portrait. Never download another image.
- **A Practice item's two levels:** any gap you need is stated as chosen (a round wavenumber or an
  energy in units of *k*<sub>B</sub>*T* at a stated temperature), or a registry value already used by an
  earlier section, recomputed and cited.

**Missing, probably.** Nothing else. A value you need that is not there is proposed in your note with
its source and added to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s251-…}` from `compute/ch25/ch25_01.py`, including the dice
counts (36 ordered pairs, the multiplicity of each sum, the probability of the most likely sum), the
factorials and weights of the Worked example, the Stirling comparisons, and every exponent. Values
earlier chapters printed are recomputed from the registry in your own script. In matplotlib labels
write °, *, Greek letters and subscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

- **Factorials and Stirling's approximation** (Math note, outline). Recall *N*! = 1 × 2 × ⋯ × *N* in a
  clause (0! = 1, which the weight needs for an empty level, said once); ln *N*! ≈ *N* ln *N* − *N* for
  large *N* (7.2's Math note, cite `sec-ch07-ideal`; do not derive it again). Show with the script how
  good it is at the *N* of your figure (the relative error at two sizes) and say in one clause that the
  error matters only for small *N*. Place it where you turn ln *W* of a large system into a smooth
  function.
- **The exponential and the logarithm as inverse functions** (Math note, outline): from
  *S* = *k*<sub>B</sub> ln *W*, *W* = exp(*S*/*k*<sub>B</sub>), so a change Δ*S* multiplies *W* by
  exp(Δ*S*/*k*<sub>B</sub>); a sum of logarithms is the logarithm of a product (0.2, cite). 8.1 has a
  similar Math note (cite it in a clause or not; the note is needed again because this is its first use
  in Chapter 25). One to four sentences, at the step of the Derivation where the ratio of counts appears.
- **The product symbol ∏**, one clause at first use (not a Math note).

## 7. References to imitate for form, not content

`book/src/ch04_01.tex` (counting microstates, *W* = *N*!/(*N*<sub>L</sub>!(*N* − *N*<sub>L</sub>)!),
Figure 4.1 and Table 4.1, the narrowing of Figure 4.2, and the sentence "Chapter 25 develops the
formula in full" you deliver), `book/src/ch04_02.tex` (Eq. 4.8 and its reading),
`book/src/ch07_02.tex` (the Stirling Math note), `book/src/ch11_01.tex` (the Boltzmann factor Math
note and Derivation 11.1), `book/src/ch22_01.tex` (Eq. 22.3, a population ratio with the number of
states of each level), their practice and solution files, and `book/compute/ch04/ch04_01.py` (an
enumeration done in a script). The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch25_01.tex` | replace the placeholder; starts `\section{The Boltzmann distribution}\label{sec-ch25-boltzmann}` (numbers as 25.1) |
| `SB/src/ch25_01_practice.tex` | `\practicegroup{sec-ch25-boltzmann}`, then `\practiceitem{prc-ch25-bol-…}{…}` and `\challengeitem{chl-ch25-bol-…}{…}` |
| `SB/src/ch25_01_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch25/ch25_01.py` | every number; writes `SB/compute/out/ch25_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch25_01_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch25/25-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P25.n and C25.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). In your prose call them
Practice items and Challenges. Write **4–8 Practice items and 1–3 Challenges**, each with a full worked
solution whose last line is a one-line answer, `\answer{…}` (`spec/formatting.md` §10, 2026-11-15). The
macro is not defined in SB yet: end each solution with a line "Answer: …" and the orchestrator
converts it.

Labels, hyphens only, free part starting with `bol-`: `eq-ch25-bol-…`, `fig-ch25-bol-…`,
`tab-ch25-bol-…`, `ex-ch25-bol-…`, `der-ch25-bol-…`, `prc-ch25-bol-…`, `chl-ch25-bol-…`. `\val` keys
start with `s251-`. Number the weight (`eq-ch25-bol-weight`, *W* = *N*!/∏*N*<sub>*i*</sub>!), the ratio
of two populations (`eq-ch25-bol-ratio`), *β* (`eq-ch25-bol-beta`, or inside the ratio display), and the
fraction in level *i* with the sum written out (`eq-ch25-bol-dist`); later chapters and the chapter
reader may cite them. Do not edit the chapter file `SB/src/ch25.tex`, the opener stub, the
placeholders, Chapters 0–24, the style files or the build scripts; if you need a new command, ask in
your note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In
practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`,
no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`;
copy `tools/axe/audit_all.js` to `SB/audit_s251.js` and set its `FILTER` line there to
`/^(Ch25\.S1|Ch25|Ch25\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s251/html/index.html SB\audit_s251.js SB\axe_s251.json`;
read the result file; remove `axe.min.js` afterward. The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s251/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s251/src/ch25_01.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read the
factorials, the product ∏ with its index, *N*<sub>*i*</sub>/*N*<sub>*j*</sub> and the exponent
−(*ε*<sub>*i*</sub> − *ε*<sub>*j*</sub>)/*k*<sub>B</sub>*T* sensibly; set the ratio with degeneracies as
`align` lines if it exceeds about 300 px (`spec/formatting.md`, reflow). A bar chart of weights needs a
CSV and a long description that gives the heaviest configuration and its share in words. If the
photograph is used, check its alt text, long description and credit line in both editions. Wait for
every build to finish before reporting. Render every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: the weight and the ratio). In this order:

- **Lead, as text, with the entry** (§11). The puzzle in two or three sentences: Sections 11.1, 13.2,
  22.1 and 24.1 all used exp(−Δ*ε*/*k*<sub>B</sub>*T*) as the population of a state without saying why;
  this section derives it by counting. By the end of the first printed page the reader knows that the
  answer is "count the arrangements, and the surroundings supply the exponential".
- **Two dice, as text with Figure 1 (if the budget allows)** (new first subsection, editor-in-chief,
  2026-11-15; working title "Two dice"). Two distinguishable dice (say one red, one blue, so that
  (red 2, blue 5) and (red 5, blue 2) differ): the ordered pair is the microstate, the sum the
  macrostate; every ordered pair is equally likely (the dice's version of 4.1's basic assumption,
  cite); the multiplicity of a sum is the number of pairs that give it, and the probability of a sum is
  its multiplicity over the total number of pairs (script); the middle sum wins because it can be made
  in the most ways, not because any face is favored. Bridge in one paragraph: faces become energy
  levels, the dice become molecules, a fixed sum becomes a fixed total energy, the count of pairs
  becomes *W*; Section 4.1 counted the same way for molecules in two halves of a box (Figure 4.1, cite;
  do not repeat its four-molecule numbers). Keep the dice to about 400 words; the molecular case is the
  section's subject. Do not `\term` microstate or macrostate again (4.1).
- **Figure 1** (`fig-ch25-bol-dice`, matplotlib, computed, optional): the multiplicity of each sum of
  two dice as bars over the sums, the most likely sum marked. Message: the sum that can be made in the
  most ways is the most probable. CSV. If the page budget is tight, put the counts in one sentence and
  drop the figure (say so in your note); Figures 2 and 3 matter more.
- **Molecules on a ladder of levels, as text** ("A configuration says how many molecules occupy each
  level, and many microstates belong to each configuration."). **Configuration** (`\term`), **weight**
  (`\term`) *W* = *N*!/∏*N*<sub>*i*</sub>! (`eq-ch25-bol-weight`), the count of Eq. 4.1 generalized from
  two boxes to many levels (show that it reduces to Eq. 4.1 for two levels in one line). The constraints:
  fixed *N* and fixed total energy *E* = Σ*N*<sub>*i*</sub>*ε*<sub>*i*</sub>, said in words and as two sums.
  Molecules that are alike but can be told apart by their place (the dice's colors) is the counting
  assumption; one clause that 26.1 returns to identical molecules is a forward pointer, so leave it out
  unless you need it (at most one per section).
- **One configuration outweighs the rest, as text with the Worked example, Figure 2 and the Stirling
  Math note.** The enumerated small system (Worked example) shows that the configurations sharing one
  energy are far from equally weighted and that the heaviest has populations close to an exponential
  (script: a ratio of successive populations that is nearly constant). Then the growth of the dominance
  with *N*, in words and with Figure 3 or the script's numbers: ln *W* grows in proportion to *N*, so the
  ratio of the heaviest weight to a neighbor's grows exponentially with *N* (Math note: Stirling). This
  is why populations are sharp: for a mole the most probable configuration is, for every measurement,
  the equilibrium state. Use the term **most probable configuration** (`\term`).
- a **Worked example** (`ex-ch25-bol-ladder`): "A few molecules share a few quanta on an evenly spaced
  ladder. Which configuration has the most microstates, and how close are its populations to an
  exponential?" (State the system as a model: for example four to six molecules and four to six quanta,
  chosen so that the enumeration has five to ten configurations; the script lists them.) Method in a
  sentence; list the configurations, their weights and probabilities (a small table inside the box, or
  Figure 2); compare the heaviest with populations falling by a constant factor per step. What the
  student would ask: why is the heaviest only roughly exponential? (Few molecules; the shape sharpens as
  *N* grows, the next paragraph.) Your turn: the same molecules with one more quantum, answer in brackets
  from the script.
- **Figure 2** (`fig-ch25-bol-weights`, matplotlib, computed): the weights of all configurations of the
  Worked example as bars, the heaviest marked, each bar labeled by its populations (or a short key in
  the caption). Message: one configuration outweighs the rest. CSV. Not a copy of Figure 4.1 (positions
  in two halves); energies on a ladder.
- **Figure 3** (`fig-ch25-bol-narrow`, matplotlib, computed, optional): for the same ladder at a fixed
  energy per molecule, the share of the total weight carried by configurations within a stated distance
  of the most probable one, or the weight against the population of the ground level, for three values
  of *N*. Message: as *N* grows, only configurations next to the most probable one matter. **Figure 4.2
  already shows the narrowing for two halves of a box**: your figure must show what 4.2 cannot (a
  population of an energy level becoming sharp at fixed total energy), and its caption cites Figure 4.2.
  If it would repeat 4.2's message or the page budget is tight, drop it and keep the numbers in C2 (say
  which in your note). With the photograph of the grave the section has up to four figures; three
  (the weights, the photograph and one of the dice or the narrowing) is better for 4 pages.
- **Populations from a ratio, as text with the Derivation** ("A molecule that moves up from level *j* to
  level *i* takes the energy difference from the surroundings, and the surroundings' count of
  microstates falls by the factor exp(−Δ*ε*/*k*<sub>B</sub>*T*)."). The physical argument in the text in a
  paragraph; the steps in the box.
- a **Derivation** (`der-ch25-bol-ratio`, skippable, title of your own, for example "Two populations
  from the surroundings' count"): assumptions before the first line: (1) the molecule (or a small
  system) and its surroundings together are isolated, and every microstate of the whole is equally
  probable (4.1); (2) the surroundings are so large that taking up or giving up Δ*ε* leaves their
  temperature *T* unchanged, so the exchange is reversible for them; (3) the molecule's states and the
  surroundings' microstates combine freely (4.1's multiplication rule, cite its Math note). Steps: the
  probability of finding the molecule in one given state is proportional to the number of microstates
  the surroundings have left, *W*<sub>sur</sub>; when the molecule moves up by Δ*ε* the surroundings lose
  that energy as heat, so Δ*S*<sub>sur</sub> = −Δ*ε*/*T* (Eq. 4.8 or 4.4, heat in words); with
  *S* = *k*<sub>B</sub> ln *W* the count is multiplied by exp(−Δ*ε*/*k*<sub>B</sub>*T*) (Math note:
  exponential and logarithm as inverses); so the ratio of the probabilities of two states is that
  factor, and with *g*<sub>*i*</sub> states in level *i* the ratio of populations is
  *N*<sub>*i*</sub>/*N*<sub>*j*</sub> = (*g*<sub>*i*</sub>/*g*<sub>*j*</sub>) exp(−(*ε*<sub>*i*</sub> − *ε*<sub>*j*</sub>)/*k*<sub>B</sub>*T*)
  (`eq-ch25-bol-ratio`). Check dimensions (the exponent is energy over energy) and the limits
  (*ε*<sub>*i*</sub> = *ε*<sub>*j*</sub> gives the ratio of state counts; *T* → ∞ the same; *T* → 0 empties the
  upper level). For a gas the "surroundings" of one molecule can be all the other molecules; say so in
  one sentence, because that is what makes the result a statement about populations. Keep it to what
  the steps need: no Lagrange multipliers (decided), no ensembles (26.1).
- **Where the 1/*T* comes from, as text with the misconception.** Aim: what the Derivation means, not its
  steps again (`spec/voice_textbook.md` §6 item 5). The 1/*T* in the exponent is the 1/*T* of Eq. 4.8;
  this keeps Section 4.1's promise that the dependence is exactly 1/*T* (quote or paraphrase 4.1's
  sentence and cite), and *β* = 1/*k*<sub>B</sub>*T* (`eq-ch25-bol-beta`) is a name for it, with no
  separate identification step. Temperature belongs to the surroundings (the distribution), not to the
  molecule: the misconception sits here. The check of *β* against 3/2 *k*<sub>B</sub>*T* (1.2) is
  Section 25.4's; one clause pointing there is your one forward pointer, if you use one.
- a **Common misconception**: "It is tempting to think of temperature as a property of each molecule,
  so that a fast molecule in a gas is a hot one." Reply: a single molecule has an energy, not a
  temperature; *T*, and with it *β*, describes how a large number of molecules are spread over their
  levels (the distribution) or the surroundings that exchange energy with one molecule; the same molecule
  is in a high level now and a low one after the next collision, in proportions that *T* fixes. Tie to
  1.2's misconception about temperature and speed in one clause (cite; do not repeat it). The chapter's
  openers: 25.1 "It is tempting to think …", 25.2 "Some students expect …", 25.3 "A common reading of …",
  25.4 "Some students picture …". Not adjacent to the Derivation box (put a paragraph between them).
- **Ratios of many populations, as text.** Aim: the ratio holds for every pair of levels and so for all
  levels at once; the populations are proportional to *g*<sub>*i*</sub>e<sup>−*βε*<sub>*i*</sub></sup>,
  and dividing by their sum gives the fraction in each level, the **Boltzmann distribution** (`\term`),
  with the sum written out (`eq-ch25-bol-dist`); the normalizing sum is named in one clause and defined
  in Section 25.2 (cite; do not call it *q* here and do not discuss it). The Boltzmann factor of 11.1
  (Eq. 11.2, cite) and the populations of 22.1 (Eq. 22.3, cite) are this ratio, and the same argument
  holds for molecules, atoms and nuclear spins alike (24.1, cite), which answers the entry's second
  question. A number: the fraction in the first excited level of the Worked example's ladder at a stated
  step and temperature, from the distribution, compared with the heaviest configuration of the small
  system (script).
- an **A look back** (Chapter 25's only one, about 150 words, at the end of the section or after the
  first subsection, never beside the misconception): Boltzmann's 1877 counting of configurations and the
  formula on his grave in Vienna, written there in his notation with "log" (the inscription is
  *S* = *k* log *W*; note in a clause that log there is the natural logarithm and that the constant *k*
  was named for him after his death, only if the registry entry confirms it). Tell what the counting
  teaches (the same count as this section, in 1877, before quantum levels were known; he divided
  energy into small equal parts, as the Worked example's ladder does, only if the source confirms it),
  not a biography. The photograph of the grave (§5, `fig-ch25-bol-grave`) goes inside the box or
  beside it, with the sentence that "log" on the stone is the natural logarithm, ln, as was usual in
  Boltzmann's time (in the caption or the box, once). The photograph is licensed and recorded; the
  historical sentences still need the registry history entry. If that entry is missing by your final
  build, keep the photograph as a figure beside the Derivation or the ratio paragraph with a caption
  that states only what the image shows (the inscription and its meaning), drop the box, and say so in
  your note.

Box count: Derivation, Worked example, Common misconception, A look back (four). No Quick example or In
practice; never two of a type adjacent. At most one forward pointer (to 25.2 for the normalizing sum
or to 25.4 for the 3/2 *k*<sub>B</sub>*T* check), delivered by its target.

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example:
(Math skill) Stirling's approximation against the exact ln *N*! for growing *N*, and the *N* at which the
relative error falls below a stated level; the weights of two named configurations of a small system
(for example molecules adsorbed on a few surface sites sharing a few quanta, a materials context); the
population ratio of two levels at two temperatures from *β* (an atmospheric or interstellar context, not
CO's rotational lines, which 22.2 used); which configuration of a small system is most probable at a
given energy; the probability of a sum of three dice against two (a bridge item; at most one dice item);
the meaning of a negative *β* for the inverted populations of a laser (23.3, cite), in words.
**Avoid the thermometer context** (the temperature from a measured ratio): 22.2
(`chl-ch22-rot-temp`) and 22.4 (`chl-ch22-ban-thermometer`) already have it and 25.2 has a flame
version; use instead a limiting-case item, for example the temperature at which a stated ratio of two
states would be reached and why no temperature gives a ratio above *g*<sub>*i*</sub>/*g*<sub>*j*</sub> for
the upper level. **Challenges** (1–3), for example: apply the ratio argument to a level of degeneracy
3 and to a shift of the zero of energy, and show that the normalized populations do not change; show
for the enumerated system that the relative width of the weight distribution falls as *N* grows (script
data; if Figure 3 is dropped, this Challenge carries its numbers); find the most probable configuration
of a larger system by maximizing ln *W* with Stirling under the two constraints for three levels by
direct substitution (no Lagrange multipliers). Vary contexts (materials, the atmosphere, lasers, the
laboratory). Each with a full worked solution whose numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: populations on an evenly
spaced ladder with a temperature slider, and the dice multiplicities for two to four dice (Figures 1–3
are their static equivalents).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Why do the populations of molecular levels fall exponentially with energy, with the
  factor exp(−Δ*ε*/*k*<sub>B</sub>*T*) that earlier chapters used as a rule, and why does the same
  factor hold for any kind of level?
- **Answer:** Among all the ways that many molecules can share a fixed energy, one configuration has
  overwhelmingly the most microstates; its shape follows from counting the surroundings: lifting a
  molecule by Δ*ε* costs the surroundings an entropy Δ*ε*/*T*, which divides their count of microstates
  by exp(Δ*ε*/*k*<sub>B</sub>*T*), so every pair of populations stands in that ratio.
- **Steps** (one per subsection):
  1. Two dice (microstates, macrostates and multiplicity; the bridge to levels).
  2. Molecules on a ladder of levels (configurations and the weight *W*).
  3. One configuration outweighs the rest (the Worked example, Figure 2, Stirling, sharpness).
  4. Populations from a ratio (the Derivation).
  5. Where the 1/*T* comes from (*β*; the promise of 4.1; the misconception).
  6. Ratios of many populations (the Boltzmann distribution; 11.1 and 22.1 recovered).
- **Entry: a puzzle** (the section structure's). The rule exp(−Δ*ε*/*k*<sub>B</sub>*T*) that four
  earlier sections used without derivation, and the question why it holds for every kind of level. The
  other Chapter 25 entries differ: 25.2 opens with a striking number (iodine against nitrogen), 25.3 with
  its result (the states a nitrogen molecule can reach), 25.4 with a historical episode (hydrogen's heat
  capacity). The dice come right after the entry, as the first step, not as the entry itself.

## 12. What the book already has (`work/book_map.md`, Chapters 0–20; Part IV in `book/src/ch21_*`–`ch24_*`)

Cite by label; never teach again; never reuse an earlier worked example.

- **4.1** (`sec-ch04-spontaneous`): microstate, macrostate, entropy, second law (terms);
  `eq-ch04-spo-binom` (Eq. 4.1, *W* for two halves), `eq-ch04-spo-boltzmann` (Eq. 4.2,
  *S* = *k*<sub>B</sub> ln *W*), `eq-ch04-spo-sur` (Eq. 4.4); Figure 4.1 (four molecules, the even split
  wins), Table 4.1, Figure 4.2 (the even split dominates as *N* grows); the Math notes on the
  multiplication rule and ln(*xy*) = ln *x* + ln *y*; "Chapter~25 develops the formula in full" (line
  221) and the statement that nearly all microstates belong to the equilibrium macrostate. Example 4.1
  is coffee cooling (not yours).
- **4.2** (`sec-ch04-entropy`): `eq-ch04-ent-def` (Eq. 4.8, d*S* from reversible heat over *T*).
- **7.2** (`sec-ch07-ideal`): Stirling's approximation, ln *N*! ≈ *N* ln *N* − *N* (Math note).
- **8.1** (`sec-ch08-constant`): the Math note that the exponential and the logarithm undo each other.
- **11.1** (`sec-ch11-collisions`): `eq-ch11-cls-frac` (Eq. 11.2, exp(−*E*<sub>min</sub>/*RT*)), the
  Math note calling it a Boltzmann factor, Derivation 11.1 (counting energetic collisions); Example 11.1
  is F + CH<sub>4</sub> (not yours).
- **1.2** (`sec-ch01-speeds`): `eq-ch01-spd-ke` (Eq. 1.11), the misconception "temperature as the speed
  of its molecules" (cite in your misconception, do not repeat).
- **13.2, 13.3** (`sec-ch13-photons`, `sec-ch13-discrete`): Boltzmann factors per oscillator
  (exp(−*nhν*/*k*<sub>B</sub>*T*)), energy levels (term).
- **15.2** (`sec-ch15-tunneling`): degeneracy, degenerate (terms); **16.3** (`sec-ch16-rotor`): 2*J* + 1
  states per rotor level.
- **22.1** (`sec-ch22-light`): `eq-ch22-lig-pop` (**Eq. 22.3**, the population ratio with the numbers of
  states; the section structure's "Eq. 22.1" is the Beer–Lambert law, a slip), CO's three ladders (not
  yours). **22.2** (`sec-ch22-rotation`): `eq-ch22-rot-pop` (Eq. 22.10), the misconception about
  *J* = 0. **23.3** (`sec-ch23-lasers`): population inversion. **24.1** (`sec-ch24-nuclear`):
  `eq-ch24-nuc-excess` (Eq. 24.5), the two-level population of nuclear spins.
- **0.2, 0.3** (`sec-ch00-calculus`, `sec-ch00-estimates`): logarithm rules; `eq-ch00-est-exp` (Eq. 0.9).

Molecules and data already used elsewhere: four molecules in two halves (4.1), CO's three ladders and
rotational populations (22.1, 22.2), N<sub>2</sub>'s Raman alternation (22.4), protons in a magnet (24.1).
No dice, no configurations over energy levels, no derivation of the Boltzmann factor exist in the book.
