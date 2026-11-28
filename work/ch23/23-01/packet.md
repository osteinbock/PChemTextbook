# Section packet: 23.1 Electronic transitions in molecules

Chapters 23–24 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited (Parts I–III are complete in draft). Part IV (Chapters 21–24) is being packeted and
written in parallel, so no Part IV section exists in `book/` yet. You work only in your sandbox
`sandboxes/s231/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part IV only, and its references into Chapters 0–20 print the right numbers as
plain text, without links. Read Chapters 0–20 in `ROOT/book/src`. Every other Part IV section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Your prompt
carries the common block `work/prompts/writer_common_v4.md`; where this packet and the rule files
differ, the rule files win. Part IV belongs to semester 2.

## 1. Assignment

- **Section:** 23.1 *Electronic transitions in molecules*, Chapter 23 *Electronic spectroscopy*, the
  first of three sections. It delivers the first part of the chapter's "Why it matters" (the colors of
  dyes and gemstones).
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 words on the lead and the entry; 550 on labels for molecular states;
  450 on the selection rules; 950 on the Franck–Condon principle with its Math note, Figure 1 and the
  Worked example; 800 on chromophores and color with Table 1 and the misconception; 150 on an optional
  A look back.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved by the
  editor-in-chief on 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 23.1 | Electronic transitions in molecules | 4 | Term symbols of diatomic molecules in brief (Σ, Π; multiplicity; the g and u of Section 19.3; O<sub>2</sub>'s triplet ground state named); selection rules; the Franck–Condon principle and vibrational structure; chromophores: π → π\*, n → π\*, d–d and charge-transfer transitions (β-carotene's color from Section 20.2 revisited); colors of transition-metal complexes, qualitatively | The square of an overlap integral as a relative intensity |

- **Section structure** (`outline/part4_sections.md`, approved): Key idea "An electronic transition
  happens at a fixed nuclear geometry, so the band's vibrational structure measures how much the bond
  changes in the excited state." Entry: β-carotene is orange and benzene is colorless; 20.2 gave the
  reason from Hückel levels, and this section adds why the color is a broad band, not a line. Four
  subsections, kept in this order (§10). The Key idea may be reworded (at most about 30 words), not
  changed in substance.
- **Titles.** Under the revised rule 4 (2026-11-15) standard names of the field stay ("term symbols",
  "Franck–Condon principle", "selection rules", "chromophores"); rename only borrowed wording (a whole
  commercial heading copied or lightly reworded). From memory, not from a checked contents page (the
  style checker checks): Atkins 17A "Electronic spectra" has subsections such as "Diatomic molecules",
  "The vibrational structure", "Polyatomic molecules", "d-Metal complexes", "π\*←π and π\*←n transitions";
  do not use those as headings. The working titles below state the physics and are better.
- **Chapter idea** (the outline's "Why it matters"; the opener stub is the orchestrator's, do not edit
  it): "the colors of dyes and gemstones, the glow of a fluorescent protein in a living cell, and the
  laser in a barcode scanner all begin with an electron moving to a higher orbital and differ in what
  happens next." **You deliver the first part**: the color of a dye (β-carotene, a chromophore table)
  and of a gemstone or transition-metal ion (d–d, qualitatively). Do not repeat the opener's sentence;
  refer back to it in a clause at most.

## 2. Neighbors

**After this section (Chapter 23):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 23.2 | Fluorescence and phosphorescence | 4 | The Jablonski diagram; internal conversion, fluorescence, intersystem crossing and phosphorescence; Kasha's rule and the Stokes shift; lifetimes and quantum yields; quenching and the Stern–Volmer plot; Förster resonance energy transfer as a molecular ruler | Competing first-order processes: rate constants add; the steepness of a 1/*r*<sup>6</sup> dependence |
| 23.3 | Lasers and photochemistry | 4 | Stimulated emission and population inversion; three- and four-level lasers; coherence and monochromaticity; pulsed lasers for fast kinetics (Section 10.1); photochemical reactions: quantum yield of a reaction, ozone formation and destruction in the stratosphere, retinal isomerization in vision | Steady-state rate equations for level populations |

**Before this section** the book has Chapter 22 (written in parallel, placeholders in SB). The one
you lean on is 22.1 (`sec-ch22-light`), *Absorbing and scattering light*: absorption and emission,
the Beer–Lambert law with absorbance *A* and molar absorption coefficient *ε*, the transition dipole
moment as the origin of selection rules, and level populations. Its planned Key idea (not final): "A
molecule absorbs or emits light only between two levels whose energy gap matches the photon and whose
transition dipole is not zero; how many molecules can absorb is set by the Boltzmann population of the
lower level." Also 21.3 (`sec-ch21-selection`), *Symmetry and selection rules*: an integral vanishes
unless its integrand contains the totally symmetric species; it states the electronic selection rules
"for Chapter 23" and, in its misconception box, why symmetry-forbidden bands still appear weakly
(vibronic coupling, qualitatively). 22.3 (`sec-ch22-vibration`) owns anharmonicity and the Morse
levels.

23.2 and 23.3 are written at the same time and are placeholders in SB. Their planned Key ideas (not
final): 23.2, an excited molecule loses its energy through competing first-order paths, emission,
internal conversion and intersystem crossing, so lifetimes and quantum yields are rate constants in
disguise; 23.3, a laser needs more molecules in an upper level than in a lower one, which stimulated
emission then amplifies, and light can also drive reactions, with a quantum yield counting product
per photon.

**Who owns what in Part IV.** All fourteen sections are written in parallel, each in its own sandbox.
Cite the others only by section label, never their equations, figures, tables, boxes or `\val` keys.
The owners in this table are the same in all six Chapter 23–24 packets.

| Topic | Owner |
| --- | --- |
| Symmetry operations, point groups, polarity and chirality | 21.1 (`sec-ch21-pointgroups`) |
| Representations, characters, the C<sub>2v</sub> and C<sub>3v</sub> tables, the labels a<sub>1</sub>, b<sub>1</sub>, b<sub>2</sub> | 21.2 (`sec-ch21-characters`) |
| Integrals that vanish by symmetry; direct products; normal-mode species, infrared and Raman activity; the symmetry argument behind electronic selection rules; weak "forbidden" bands through vibronic coupling (qualitatively) | 21.3 (`sec-ch21-selection`) |
| Absorption, spontaneous and stimulated emission; Raman in outline; the Beer–Lambert law as spectroscopists use it, absorbance *A*, molar absorption coefficient *ε*; the transition dipole moment **μ**<sub>fi</sub>; level populations from the Boltzmann factor; Doppler and lifetime broadening | 22.1 (`sec-ch22-light`) |
| Rotational spectra, *B̃* | 22.2 (`sec-ch22-rotation`) |
| Δ*v* = ±1, anharmonicity *x*<sub>e</sub>, Morse levels, overtones, Birge–Sponer | 22.3 (`sec-ch22-vibration`) |
| P and R branches; Raman scattering, polarizability; nuclear spin statistics, briefly | 22.4 (`sec-ch22-bands`) |
| Normal modes, 3*N* − 6; exclusion rule; group frequencies; greenhouse gases | 22.5 (`sec-ch22-normalmodes`) |
| **Molecular term symbols (Σ, Π, Δ; 2*S* + 1; g and u; + and −) and the state letters X, A, a; O<sub>2</sub>'s three lowest states named; electronic selection rules of diatomic molecules and the Laporte rule; the Franck–Condon principle, vertical transitions, vibrational progressions, Franck–Condon factors; chromophores; π → π\*, n → π\*, d–d and charge-transfer transitions; complementary colors; colors of transition-metal ions and of a gemstone (ruby) qualitatively; β-carotene's band shape** | **23.1** (`sec-ch23-transitions`) |
| Jablonski diagram; S<sub>0</sub>, S<sub>1</sub>, T<sub>1</sub>; vibrational relaxation, internal conversion, intersystem crossing, fluorescence, phosphorescence; Kasha's rule, Stokes shift, mirror image; fluorescence lifetime, quantum yield (the general term), radiative and nonradiative rate constants; quenching, Stern–Volmer; FRET, Förster distance; GFP's absorption and emission | 23.2 (`sec-ch23-fluorescence`) |
| Population inversion, pumping, gain; three- and four-level lasers; the ruby laser of 1960 (its emitting level and red line); He–Ne and neodymium lasers; coherence, monochromaticity; pulsed lasers for kinetics; photochemical reactions, the quantum yield of a reaction, counting photons; chain reactions with yields above one; the Chapman cycle and stratospheric ozone; retinal isomerization | 23.3 (`sec-ch23-lasers`) |
| Nuclear spin, *I*, *m*<sub>*I*</sub>; nuclear magneton, nuclear *g*-factor, magnetogyric ratio *γ*; levels in a field, the resonance condition; Larmor frequency and precession (first in the book); population difference and sensitivity | 24.1 (`sec-ch24-nuclear`) |
| Shielding constant *σ*, chemical shift *δ*; typical shifts; spin–spin coupling, *J*; first-order multiplets; equivalence; second-order spectra briefly; exchange and coalescence | 24.2 (`sec-ch24-shifts`) |
| Net magnetization, rotating frame, 90° and 180° pulses; free-induction decay and the Fourier transform; *T*<sub>1</sub>, *T*<sub>2</sub>; MRI and its contrast; EPR: *g*-values, hyperfine coupling, radicals and spin labels | 24.3 (`sec-ch24-pulsed`) |

So in this section: absorbance and *ε* are 22.1's terms (use them, cite 22.1, no `\term`); the
symmetry reason behind a selection rule is 21.3's (cite in a clause, state the rules here); vibronic
coupling is 21.3's (one clause, cite, no teaching). The Laporte rule is yours to name (`\term`); if your
reading of 21.3's placeholder or the orchestrator says 21.3 terms it, list the clash in your note and
the chapter reader decides. Ruby: **you own its color** (two broad d–d absorption bands of Cr<sup>3+</sup> in
corundum, which leave red light), in two or three sentences, only if the Chapter 23–24 registry stores
the bands (§5); 23.3 cites you for them and owns the laser (its emitting level, its red line, three
levels). If the bands are not stored, use another d–d example and tell the orchestrator in your note,
so that 23.3 describes the pump bands itself. What happens to the energy after absorption (emission,
internal conversion, lifetimes) is 23.2's: stop at the absorption band.

**Chapter 23's shared examples, so that no calculation is done twice.** 23.1: β-carotene's band,
O<sub>2</sub>'s states, the Franck–Condon molecules (I<sub>2</sub> and N<sub>2</sub><sup>+</sup>, §10), the chromophore table,
a d–d and a charge-transfer example (ruby, a copper(II) or titanium(III) ion, permanganate). 23.2:
GFP, one fluorophore for the Worked example, one quenching system, one FRET pair. 23.3: ruby, He–Ne
and neodymium lasers, one actinometer or photon-counting case, one photochemical chain, the Chapman
cycle, retinal.

**Chapter-wide rules for Chapters 23 and 24** (all six packets carry them):

- **Units.** Wavelengths in nm; wavenumbers in cm⁻¹; photon and transition energies in eV, with
  kJ mol⁻¹ beside them where a Part I or Part III quantity is compared (1 eV per molecule corresponds to
  *eN*<sub>A</sub>, computed from `constants.e` and `constants.N_A`); lifetimes in ns, ps or ms as fits; rate
  constants of first-order steps in s⁻¹, of quenching in L mol⁻¹ s⁻¹; magnetic fields in T (mT in
  EPR); NMR frequencies in MHz, couplings in Hz, shifts in ppm; relaxation times in ms or s.
- **Part III conventions.** Vectors with `\vect{}` (**μ**, **B**, **M**). Constants in the text at four
  figures; more digits only inside a chain that needs them, said where it happens. Measured ionization
  energies at 0.001 eV. Four-digit numbers ungrouped (2500, not 2,500; thousands commas in prose from 10,000 up; see
  `writer_common_v4.md`). Never a `\val` key whose value has a thousands comma inside `\SI` or `\num`:
  write `\val{key}~\si{unit}`, and run `python -I tools/si_comma_check.py SB` before your final builds.
- **Measured, computed by our script, or computed elsewhere:** text and captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the
  forms of §4 below.
- **History** (names, dates, "first") only with a checked source in the registry's `history` section.
- **Proportion.** The editor-in-chief removed an overgrown In practice box and a figure from Part III:
  keep boxes short, and let every figure do one job.

## 3. Prerequisites the reader brings

General chemistry: color as absorbed light; conjugated molecules and lone pairs; transition-metal ions
in water have colors. Part III: line spectra as jumps between levels (13.3), photon energies (13.2,
0.1), the harmonic oscillator and its Gaussian ground state (15.3), the Born interpretation (14.2),
orthogonality and overlap of functions (14.3, 19.2), parity and the atomic selection rule (17.3), term
symbols, multiplicity, singlet, triplet and Δ*S* = 0 (18.4), potential-energy curves (19.1), σ and π
orbitals with g and u, O<sub>2</sub>'s triplet (19.3), "vertical" ionization (20.1), Hückel levels and the
β-carotene gap (20.2). Part IV (parallel): absorbance and *ε*, the transition dipole (22.1); the
symmetry of integrals (21.3).

## 4. Notation (`spec/notation.md`)

**Listed:** *ψ*, *E* (§5); *n*, *l*, *m*<sub>*l*</sub>, *s* (§5); *μ* reduced mass (§5, plain); *λ*,
*ν* (§5); *ν̃* in cm⁻¹, *v* vibrational quantum number, *A* absorbance, *ε* molar absorption
coefficient, **μ** and **μ**<sub>fi</sub> dipole and transition dipole (bold, §6); *h*, *ħ*, *c*, *e*,
*N*<sub>A</sub> (§2). Use 18.4's *S* (total spin quantum number) and 2*S* + 1 (multiplicity), 19.1's
*R*<sub>e</sub>, and 15.3's *ω* and *k*<sub>f</sub> where needed.

**Not in notation.md; use these forms and list them in your note:**

- **Molecular term symbols:** upright capital Greek letters for the component of the electrons' orbital
  angular momentum along the axis, Σ, Π, Δ, with the multiplicity as a left superscript and g or u as a
  right subscript, + or − as a right superscript for Σ states: `${}^{3}\Sigma_\mathrm{g}^{-}$`,
  `${}^{1}\Delta_\mathrm{g}$`, `${}^{1}\Sigma_\mathrm{g}^{+}$`. The quantum number of that component
  is ***Λ*** (italic; Λ = 0, 1, 2 for Σ, Π, Δ), named once and used only if an equation needs it;
  otherwise say "the component of the orbital angular momentum along the axis" in words. Say in a
  clause that this mirrors 18.4's atomic S, P, D with *L* replaced by Λ, and that the molecular
  orbitals' σ, π, δ give it, as s, p, d give the atomic letters.
- **State letters:** X for the ground state, A, B, … for excited states of the same multiplicity,
  a, b, … for states of the other multiplicity, all upright and before the term symbol
  (X <sup>3</sup>Σ<sub>g</sub><sup>−</sup>, a <sup>1</sup>Δ<sub>g</sub>). The upright label A is not the italic absorbance *A*: say so in
  one clause if both appear near each other, or avoid the letter in running text.
- **Upper and lower states:** one prime for the upper, two for the lower (*v*′, *v*″, *R*<sub>e</sub>′,
  *R*<sub>e</sub>″), the spectroscopic convention, said once. Transitions are written upper ← lower for
  absorption ("B ← X").
- **Vibrational overlap integral:** written out as an integral, ∫*ψ*<sub>*v*′</sub>*ψ*<sub>*v*″</sub> d*x*, never as
  *S* (19.2's overlap integral and 18.4's total spin). The **Franck–Condon factor** is its square, in
  words or as |∫*ψ*<sub>*v*′</sub>*ψ*<sub>*v*″</sub> d*x*|²; no new letter. The displacement of the two wells is
  Δ*R*<sub>e</sub> = *R*<sub>e</sub>′ − *R*<sub>e</sub>″.
- ***λ*<sub>max</sub>** and ***ε*<sub>max</sub>** (upright "max") for the wavelength and coefficient at a band
  maximum, as 15.1 and 20.2 print *λ*<sub>max</sub>.
- **Orbitals and transitions:** π\*, n (upright, the nonbonding lone-pair orbital), π → π\*, n → π\*,
  d–d, charge transfer; the asterisk only on antibonding π\* (19.3 numbered its orbitals, σ<sub>g</sub>,
  π<sub>u</sub>; here the general-chemistry names are clearer for polyatomic chromophores; say so in a
  clause).

**Collisions:** *S* (total spin here; never the overlap integral); *A* (absorbance italic against the
state label A upright); *ε* (molar absorption coefficient; *ε*<sub>0</sub> and 20.3's orbital energy
*ε*<sub>*i*</sub> do not appear); *μ* (reduced mass plain, dipole bold); *n* (the upright orbital label n
against the italic principal quantum number; say so if both appear); Δ (the term letter upright against
the change Δ*R*<sub>e</sub>; keep them apart on the page).

**Terms** (`\term` once each): vertical transition, Franck–Condon principle, vibrational progression,
Franck–Condon factor, Laporte rule (see §2), chromophore, π → π\* transition, n → π\* transition, d–d
transition, charge-transfer transition, complementary color (or in the misconception, unbolded, if it
reads better). Do not `\term` term symbol, parity, selection rule (17.3), multiplicity, singlet,
triplet (18.4), gerade (19.3), HOMO, LUMO (15.1), HOMO–LUMO gap (20.2), absorbance, molar absorption
coefficient, transition dipole moment (22.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 23–24 values are being added now by a registry agent: read **in full**
`work/ch23/registry_values.md` (it covers Chapters 23 and 24) and its numbers check
`work/ch23/flags_registry.json` as soon as it exists and **before you finalize any number**; every
finding concerns every section, so decide in your script how to handle any that touch you and say so in
your note. The Chapter 21–22 notes (`work/ch21/registry_values.md`, check `work/ch21/flags_registry.json`)
hold the values of 22.1 and the vibrational constants of Chapter 22; read them for any key you share.
Earlier registry notes you may need: `work/ch15/registry_values.md` (diatomic constants, nuclide masses),
`work/ch19/registry_values.md` and its check (O<sub>2</sub> states, N<sub>2</sub><sup>+</sup> states; flags N1 and N2 there
concern *T*<sub>e</sub>, not the *r*<sub>e</sub> and *ω*<sub>e</sub> you need), `work/ch13/registry_values.md`.
No values are copied into this packet; the keys and data you need:

- **β-carotene:** `species.C40H56.uv_vis_absorption_hexane_photochemcad` (*λ*<sub>max</sub> and
  *ε*<sub>max</sub> in hexane). 15.1 and 20.2 already print its *λ*<sub>max</sub>: recompute from the same key and
  print with the same rounding, citing them in a clause. **A measured band shape** (the absorbance
  against wavelength, PhotochemCAD entry 041) is needed for Figure 2; if the Chapter 23 registry stores
  it, plot it as measured; if not, leave Figure 2 out and say so in your note (never draw a computed
  envelope as if it were β-carotene's spectrum).
- **Benzene's bands:** `species.C6H6.uv_bands_gas_james` and `species.C6H6.uv_absorption_cyclohexane_photochemcad`
  (16.1 and 20.2 use them); one clause at most, cited.
- **O<sub>2</sub>'s states:** `species.O2.electronic_states_huber_herzberg` (19.3's key: the triplet ground
  state and two singlet states). The B state of the Schumann–Runge band, if you use it for an allowed
  transition, comes from the Chapter 23 registry; check its note.
- **Franck–Condon molecules:** `species.I2.diatomic_constants_X_huber_herzberg` (15.3's key) and the
  constants of iodine's B state (Chapter 23 registry); `species.N2+.diatomic_constants_states_huber_herzberg`
  (19.3's key; its X and B states have *r*<sub>e</sub> and *ω*<sub>e</sub>); nuclide masses `nuclides.I-127`,
  `nuclides.N-14` for the reduced masses (15.3's keys). If the Chapter 23 agent chose other molecules,
  follow its note.
- **Chromophores** (Table 1): measured *λ*<sub>max</sub> and *ε*<sub>max</sub> of named compounds, with their
  solvents (for example ethene or a diene for π → π\*, acetone or another carbonyl for n → π\*, a
  hydrated copper(II) or titanium(III) ion for d–d, permanganate for charge transfer), and ruby's two
  absorption bands if stored. Chapter 23 registry.
- **History** (A look back, optional): the first synthetic dye (Perkin's mauveine), only if the Chapter
  23 registry has a `history` entry; otherwise leave the box out.
- **Constants:** `constants.h`, `c`, `e`, `N_A`, `m_u` (or the nuclide masses), and *ħ* from *h*.

**Missing, probably.** A full measured absorption spectrum of any dye but perhaps β-carotene; the
upper-state constants of most molecules. Never fabricate a spectrum: a computed stick or envelope
figure says "computed" and names its model. A value you need that is not there is proposed in your note
with its source and added to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s231-…}` from `compute/ch23/ch23_01.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write °, *
and primes as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

**The square of an overlap integral as a relative intensity** (Math note, outline): the transition
dipole of 22.1 factors, in the Born–Oppenheimer picture of 19.1 (cite), into an electronic part that
hardly depends on the bond length and the overlap of the two vibrational wavefunctions; the integral of
a product of two functions measures how much they resemble each other (orthogonal functions give zero,
14.3; 19.2's overlap integral is the same idea for orbitals), and the square of an amplitude is a
probability (14.2), so the squared overlap sets the share of the band in each vibrational line. One to
four sentences, at the place it is used; do not restate it in the Worked example.

If the Worked example evaluates the overlap of two displaced Gaussians by hand, it needs one more short
Math note (completing the square in an exponent, so that the product of two Gaussians is a Gaussian
times a constant), or it states the result, says the script checks it numerically, and puts the
derivation into a Challenge. Choose one and say which in your note.

## 7. References to imitate for form, not content

`book/src/ch15_03.tex` (oscillator wavefunctions and a computed figure of levels in a well, Figure 15.6),
`book/src/ch19_01.tex` (Figure 19.1, a potential-energy curve with levels), `book/src/ch19_03.tex` and
`book/figures/src/ch19_03_mo.tex` (level diagrams, a finding-first table), `book/src/ch20_02.tex` (a
table of computed against measured absorption), their practice and solution files, and
`book/compute/ch15/ch15_03.py`, `book/compute/ch19/ch19_03.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch23_01.tex` | replace the placeholder; starts `\section{Electronic transitions in molecules}\label{sec-ch23-transitions}` (numbers as 23.1) |
| `SB/src/ch23_01_practice.tex` | `\practicegroup{sec-ch23-transitions}`, then `\practiceitem{prc-ch23-ele-…}{…}` and `\challengeitem{chl-ch23-ele-…}{…}` |
| `SB/src/ch23_01_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch23/ch23_01.py` | every number; writes `SB/compute/out/ch23_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch23_01_*`; TikZ sources in `SB/figures/src/` |
| `work/ch23/23-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P23.n and C23.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). In your prose call them
Practice items and Challenges. Write **4–8 Practice items and 1–3 Challenges**, each with a full worked
solution whose last line is a one-line answer, `\answer{…}` (`spec/formatting.md` §10, 2026-11-15: the
final value with units, or a one-line result). The macro may not be defined in SB yet: then end each
solution with a line "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `ele-`: `eq-ch23-ele-…`, `fig-ch23-ele-…`,
`tab-ch23-ele-…`, `ex-ch23-ele-…`, `der-ch23-ele-…`, `prc-ch23-ele-…`, `chl-ch23-ele-…`. `\val` keys
start with `s231-`. Number the Franck–Condon factor as a squared overlap (`eq-ch23-ele-fc`) and, if you
use it, the 0–0 factor of two displaced harmonic wells (`eq-ch23-ele-fc00`); later sections may cite
them. Do not edit the chapter file `SB/src/ch23.tex`, the opener stub, the placeholders, Chapters
0–22, the style files or the build scripts; if you need a new command, ask in your note. The box
environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`, no
`\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`;
copy `tools/axe/audit_all.js` to `SB/audit_s231.js` and set its `FILTER` line there to
`/^(Ch23\.S1|Ch23|Ch23\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s231/html/index.html SB\audit_s231.js SB\axe_s231.json`;
read the result file; remove `axe.min.js` afterward. The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s231/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s231/src/ch23_01.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read the
term symbols (left superscript, right subscript and superscript) and *v*′, *v*″ sensibly, and that
Table 1 has a marked header row, quantity-calculus headings (*λ*<sub>max</sub>/nm,
*ε*<sub>max</sub>/(L mol⁻¹ cm⁻¹)) and right-aligned numeric cells in HTML. Any TikZ schematic is built
with the pipeline in `spec/figures_and_accessibility.md` §1 and gets a human editor's review (flag it in
your note). Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces a quantitative relation, the Franck–Condon factor). In this order:

- **Lead, as text.** After the entry (§11): an electron jumps to a higher orbital in a time too short
  for the nuclei to move, so one electronic transition is a band of many vibrational lines whose
  pattern measures how much the bond changes; which states can be reached is fixed by their labels, and
  where the band lies is set by the kind of orbital the electron leaves and enters.
- **Labels for molecular states, as text.** Build the labels from what the reader has: 18.4's term
  symbols (cite) carry over to a linear molecule with the orbital angular momentum about the axis in
  place of *L*, so σ, π, δ orbitals give Σ, Π, Δ states; the multiplicity 2*S* + 1 as in 18.4; g or u
  from inversion, as 19.3 introduced for orbitals (cite; the state is g when an even number of its
  electrons are in u orbitals); + or − on Σ states from reflection in a plane containing the axis (one
  sentence, no derivation). Then the two cases a reader needs: N<sub>2</sub>'s filled shells give
  <sup>1</sup>Σ<sub>g</sub><sup>+</sup> (every closed-shell diatomic is <sup>1</sup>Σ<sup>+</sup>); O<sub>2</sub>'s two 1π<sub>g</sub> electrons give three
  terms, X <sup>3</sup>Σ<sub>g</sub><sup>−</sup>, a <sup>1</sup>Δ<sub>g</sub> and b <sup>1</sup>Σ<sub>g</sub><sup>+</sup>, the triplet and the two singlets of 19.3,
  whose energies 19.3 printed (cite; recompute in eV from the stored term energies with the same keys and
  rounding if you print them). State the result for O<sub>2</sub>; the counting of states goes to a Challenge.
  The state letters X, a, b once.
- **Rules for electronic jumps, as text.** The rules for a diatomic: ΔΛ = 0, ±1; Δ*S* = 0 (18.4's rule
  and its reason, cite); g ↔ u only (17.3's parity rule, cite); Σ<sup>+</sup> ↔ Σ<sup>+</sup> and Σ<sup>−</sup> ↔ Σ<sup>−</sup>. Each
  follows from a transition-dipole integral that vanishes by symmetry (22.1's integral, 21.3's
  argument; cite both in a clause, derive nothing). For a molecule with a center of inversion the parity
  rule is the **Laporte rule** (`\term`): transitions between two g states are forbidden, which matters
  for d–d bands below. O<sub>2</sub> shows both kinds: its absorption to a <sup>1</sup>Δ<sub>g</sub> breaks two rules (spin and
  parity) and is extremely weak, while its strong ultraviolet absorption reaches a <sup>3</sup>Σ<sub>u</sub><sup>−</sup> state (the
  B state, only if stored; otherwise in words without a number). Forbidden bands that appear weakly:
  one clause on spin–orbit mixing (18.4's mercury line, cite) and one on vibronic coupling (21.3, cite).
- **Faster than the nuclei, as text with the Math note, Figure 1 and the Worked example.** The electron
  rearranges in about the time light takes to pass a molecule, far shorter than a vibrational period
  (15.3 printed one; cite, no new number unless the script computes it), so the transition is
  **vertical** (`\term` vertical transition; 20.1 used "vertical" for ionization, cite in a clause): it
  starts at the ground state's geometry and lands on the upper curve at the same *R*. The
  **Franck–Condon principle** (`\term`): the intensity of the line to each upper vibrational level *v*′
  is set by the square of the overlap of the two vibrational wavefunctions (Math note, §6;
  `eq-ch23-ele-fc`), the **Franck–Condon factor** (`\term`). The factors over all *v*′ add to one
  (the completeness of the upper set, said in words; the script checks it). Limiting cases: wells with
  the same *R*<sub>e</sub> give almost all the intensity in the 0–0 line (the orthogonality of 14.3, cite);
  a large displacement spreads it over a long **vibrational progression** (`\term`) whose strongest
  line lies well above the 0–0 line. What a measured progression gives: how far the bond length changes
  in the excited state, which is the Key idea. In solution the lines blur into a broad band (one clause
  on collisions with the solvent, hedged; 22.1's broadening cited). Harmonic wells are an approximation
  for high *v*′ (Morse levels close up, 22.3, cite); say so where you use them.
- a **Worked example** (`ex-ch23-ele-fc`): "Why is one band a single strong line and another a long
  comb?" Two displaced harmonic wells with the same frequency give a 0–0 factor
  exp(−*μω*(Δ*R*<sub>e</sub>)²/2*ħ) (from 15.3's Gaussian ground state, `eq-ch15-osc-psi0`, cite; §6 on how
  to get it); a recommended pair, from stored constants and with the frequency approximation stated:
  N<sub>2</sub><sup>+</sup>, whose B and X states (19.3's key) differ little in bond length (the violet band of the aurora,
  only if the registry sources the aurora), and iodine, whose B state is much longer than its X state
  (the violet of iodine vapor, if sourced). Method in a sentence; the exponent for each from the script;
  the 0–0 factor large for one and vanishingly small for the other. What the student would ask: which
  frequency? (Say which, and that the script's full numerical overlaps with two frequencies change the
  numbers, not the conclusion; give both if they differ noticeably.) Your turn: the factor for the other
  molecule, or the *v*′ of the strongest line, answer in brackets from the script.
- **Figure 1** (`fig-ch23-ele-fc`, matplotlib, computed): the two potential curves (harmonic or Morse
  form, say which) of one molecule (recommended iodine), the ground-state wavefunction, a vertical
  arrow from it, and the computed Franck–Condon factors as sticks against *v*′ (a second panel, or a
  stick column beside the upper curve). Message: the vertical transition lands where the upper curve
  lies above the ground state's geometry, and the factors peak at the level found there. Captions say
  "computed in the harmonic approximation from stored constants" (or Morse). CSV of the curves and
  the factors.
- **Where color comes from, as text with Table 1 and the misconception.** A **chromophore**
  (`\term`), the group of a molecule in which the transition happens, sets the band. π → π\*
  (`\term`): strong and moving to longer wavelength as conjugation grows (20.2's Hückel trend and
  15.1's box, cite; recompute β-carotene's *λ*<sub>max</sub> from the same key, print as they did, and do not
  repeat their gap calculations). n → π\* (`\term`): weak, because the lone-pair orbital lies in the
  nodal plane of the π\* orbital and overlaps it little (hedged as the usual explanation; 21.3's
  symmetry argument cited). d–d (`\term`): weak in a complex with a center of inversion (the Laporte
  rule), which is why the colors of hydrated transition-metal ions are pale; qualitatively, the ligands
  split the d orbitals and the gap lies in the visible (no ligand-field symbol, no crystal-field
  theory). Charge transfer (`\term`): an electron moves from ligand to metal or back, an allowed and
  intense band (permanganate). Ruby (§2): the same Cr<sup>3+</sup> d–d bands in corundum, two broad absorptions
  that leave the red; this is the place for the section's one forward pointer, "the same ions make the
  first laser (Section 23.3)", which 23.3 delivers. β-carotene's band (Figure 2): broad, with vibronic
  shoulders, the Franck–Condon pattern blurred by the solvent, which is the answer to the entry.
- **Table 1** (`tab-ch23-ele-chromo`): compound, solvent or state, transition type,
  *λ*<sub>max</sub>/nm, *ε*<sub>max</sub>/(L mol⁻¹ cm⁻¹), measured, from the registry. Finding-first caption: allowed
  transitions absorb tens to thousands of times more strongly than forbidden ones (the factor from the
  script), whatever their wavelength. At most six or seven rows.
- **Figure 2** (`fig-ch23-ele-carotene`, matplotlib, measured; only if the spectrum is stored, §5):
  β-carotene's absorbance against wavelength in hexane, with the visible range marked and *λ*<sub>max</sub>
  labeled. Message: the color comes from one broad band with vibrational shoulders, which absorbs the
  blue and leaves the orange. CSV of the plotted data. If it is not stored, leave it out; Figure 1 and
  Table 1 carry the section.
- a **Common misconception** worded as the wrong idea: "It is tempting to think that the color of a
  substance is the color of the light it absorbs." Reply: β-carotene absorbs blue light and looks
  orange; a solution transmits or reflects the rest, and the eye sees the **complementary color** of the
  band (one sentence on the color wheel at most, hedged as perception). The chapter varies its openers:
  23.1 "It is tempting to think …", 23.2 "Some students picture …", 23.3 "A common reading of …".
- an optional **A look back** (one per chapter at most; Chapter 23 has its only one here): the first
  synthetic dye, as text only, about 150 words, if the registry history entry exists; a photograph only
  if a PD, CC0 or CC BY image is already in `registry/images.json` (none is planned; propose one in your
  note rather than adding it). Place it so it does not sit beside the misconception.

Box count: Worked example, Common misconception, optional A look back; a Quick example only if a
step needs it (for example a band maximum turned into an energy with Eq.~\ref{eq-ch00-uni-photon}).
Never two of a type adjacent.

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example: the
term symbol of a molecule from its configuration (N<sub>2</sub>, O<sub>2</sub><sup>+</sup>, the C<sub>2</sub> triplet of 19.3, whose
configuration 19.3 gives); which of several O<sub>2</sub> or N<sub>2</sub> transitions the rules allow, and which rule
each forbidden one breaks; the 0–0 Franck–Condon factor of another stored molecule from its constants
(harmonic, equal frequencies, said so); the energy in eV and kJ mol⁻¹ of a band maximum from Table 1;
the color that a solution absorbing at a given wavelength shows (complementary, qualitative); why a
pale-blue copper(II) solution and a deep-purple permanganate solution differ in *ε* by orders of
magnitude. **Challenges** (1–3), for example: the three terms of O<sub>2</sub>'s (1π<sub>g</sub>)² configuration from its
six microstates, sorted by the component of orbital and spin angular momentum along the axis (as
18.4's carbon table sorted *M*<sub>*L*</sub> and *M*<sub>*S*</sub>; cite its counting, `eq-ch18-ter-count`); the overlap of two
displaced Gaussians derived by completing the square (if the Worked example only states it); the
whole progression of factors for two displaced wells, checked to add to one. Vary contexts (pigments
and food, the atmosphere, gemstones, the laboratory). Avoid what happens after absorption (23.2) and
lasers (23.3). Each with a full worked solution whose numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: two potential wells whose
displacement and frequencies the student drags, with the Franck–Condon sticks updating (Figure 1 is
its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Why does a molecule absorb visible or ultraviolet light in a broad band, often with a
  comb of shoulders, where an atom absorbs in sharp lines (13.3), and what decides where the band lies
  and how strong it is?
- **Answer:** The electron jumps between molecular states, labeled like atomic terms, only where the
  selection rules allow; it jumps faster than the nuclei move, so the band is a progression of
  vibrational lines whose Franck–Condon factors measure how much the bond changes; and the kind of
  orbitals involved, the chromophore, sets the wavelength and the strength.
- **Steps** (one per subsection):
  1. Labels for molecular states (Σ, Π, Δ; multiplicity; g and u; O<sub>2</sub>'s three states).
  2. Rules for electronic jumps (spin, parity, the Laporte rule; O<sub>2</sub>'s forbidden and allowed bands).
  3. Faster than the nuclei (vertical transitions, Franck–Condon factors, Figure 1, the Worked
     example).
  4. Where color comes from (chromophores, Table 1, β-carotene's band, d–d and charge transfer, ruby,
     the misconception).
- **Entry: a striking observation** (the section structure's). β-carotene is orange and benzene
  colorless; 20.2 traced the difference to the Hückel gap (cite in a clause; the reader has seen it),
  but a gap is one number and should give one sharp line, while β-carotene absorbs over a wide band
  of the blue with shoulders (Figure 2 if stored; otherwise in words with the stored *λ*<sub>max</sub> alone).
  By the end of the first page the reader knows that the band's width and shape will be explained by
  nuclei that cannot keep up with the electron. The other Chapter 23 entries differ: 23.2 opens with its
  result (GFP's color shift and delay), 23.3 with a historical episode (the ruby laser of 1960).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **13.3** (`sec-ch13-discrete`): line spectra, energy levels, `eq-ch13-dis-levels` (*hν* = Δ*E*);
  atoms absorb in sharp lines, your contrast.
- **13.1, 13.2, 0.1:** the spectrum and wavenumber (`eq-ch13-wav-wavenumber`), *E* = *hν*
  (`eq-ch13-pho-photon`), the molar photon energy `eq-ch00-uni-photon`.
- **14.2, 14.3** (`sec-ch14-born`, `sec-ch14-operators`): the Born interpretation; orthogonal
  functions and Figure 14.5 (`fig-ch14-ope-orth`), the reason equal wells give one line.
- **15.3** (`sec-ch15-oscillator`): the oscillator, reduced mass `eq-ch15-osc-mu`, `eq-ch15-osc-omega`,
  the Gaussian ground state `eq-ch15-osc-psi0`, even and odd functions (Math note), Table 15.3 with I<sub>2</sub>
  and N<sub>2</sub>; Example 15.3 is HCl's stiffness (do not reuse HCl as your example).
- **15.1** (`sec-ch15-box`): cyanine dyes (Table 15.1, Example 15.1) and β-carotene's failure of the box
  model, bond alternation; HOMO and LUMO (terms). Do not reuse the cyanines as your example.
- **16.1** (`sec-ch16-ring`): benzene's ring model and its three ultraviolet bands (Table 16.1).
- **17.3** (`sec-ch17-spin`): parity (term), the selection rule Δ*l* = ±1 (term), term symbol (term).
- **18.4** (`sec-ch18-terms`): `eq-ch18-ter-symbol`, multiplicity, singlet, triplet, Δ*S* = 0 with its
  reason, the intercombination line of mercury; Table 18.3 sorts carbon's microstates (the model for a
  Challenge).
- **19.1** (`sec-ch19-pairbond`): potential-energy curves, the Born–Oppenheimer approximation, *R*<sub>e</sub>,
  *D*<sub>e</sub>, *D*<sub>0</sub>, Figure 19.1 with a curve of the Morse form.
- **19.2** (`sec-ch19-lcao`): the overlap integral *S* (a different letter's use from yours).
- **19.3** (`sec-ch19-diatomics`): σ and π orbitals, g and u (gerade, term), O<sub>2</sub>'s triplet and its two
  singlet states with their energies (`s193-o2-a-ev`, `s193-o2-b-ev`; recompute, do not reuse the keys),
  N<sub>2</sub>'s singlet, B<sub>2</sub>'s triplet, the C<sub>2</sub> triplet; Practice item `prc-ch19-dia-singlet` already uses
  the lowest singlet of O<sub>2</sub> as "singlet oxygen" (do not repeat it). 19.3 was told that molecular term
  symbols are Chapter 23's: you print the first ones.
- **20.1** (`sec-ch20-hybrids`): "vertical" ionization energy defined in words.
- **20.2** (`sec-ch20-huckel`): β-carotene's *λ*<sub>max</sub>, its Hückel gap and the factor between them;
  benzene colorless and its weakest band; HOMO–LUMO gap (term); polyene colors. You add the band shape,
  not the gap.

Molecules and data already used elsewhere: β-carotene's *λ*<sub>max</sub> (15.1, 20.2), the cyanines (15.1),
benzene's bands (16.1, 20.2), O<sub>2</sub>'s singlet states (19.3, text and a Practice item), N<sub>2</sub><sup>+</sup> (19.3's
cycle and bond lengths), I<sub>2</sub> (15.3's force constant, 18.3's atomic size). Nothing on molecular term
symbols, Franck–Condon factors, chromophores or transition-metal colors exists before Part IV.
