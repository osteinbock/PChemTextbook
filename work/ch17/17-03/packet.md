# Section packet: 17.3 Electron spin and the fine structure of spectra

Chapters 17–18 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You work only
in your sandbox `sandboxes/s173/` (called SB below), a short book prepared by the orchestrator with
`tools/make_sandbox.py 17.3 --short III` (`work/short_sandbox_2026-11-14.md`): it builds the front matter and
Part III only, in under a minute (print) and about two minutes (HTML). References into Chapters 0–12 print the
right numbers as plain text without links; read those chapters in `book/src`. All other Part III sections,
including 17.1 and 17.2, are heading-only placeholders while they are written in parallel: cite them only by
their section labels, never their equations, figures or `\val` keys. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win. Part III
belongs to semester 2. This section closes Chapter 17.

## 1. Assignment

- **Section:** 17.3 *Electron spin and the fine structure of spectra*, Chapter 17 *The one-electron atom*, the
  third of three sections.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800), including
  boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). The outline asks
  writers in Chapters 13–17 to write to the target rather than stop early. A fair split: about 450 words on the
  Stern–Gerlach result in the text (what was expected, what was seen, why two spots rule out orbital angular
  momentum) and 450 on the A look back box with its story; 550 on spin, *s* and *m*<sub>*s*</sub>, and the spin magnetic
  moment with the Bohr magneton; 350 on the misconception; 600 on spin–orbit coupling and *j*, with the Math note;
  800 on the fine structure of hydrogen and the sodium D lines, with the Worked example and Figure 2; 550 on the
  selection rules and one-electron term symbols; 250 to spare.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 17.3 | Electron spin and the fine structure of spectra | 5 | The Stern–Gerlach experiment of 1922 and its story in an A look back box: the silver trace on the plate made visible only by sulfur from a cheap cigar, and the postcard Gerlach sent to Bohr with the photograph of the split trace (the photograph of the split trace is a firm candidate image, requested by the editor-in-chief, in its 1922 published form; license in decision 2; the story's details from a checked source in the registry); spin quantum numbers *s* and *m*<sub>*s*</sub>; spin magnetic moment; spin–orbit coupling and the quantum number *j*; the fine structure of hydrogen and the sodium D lines; selection rules Δ*l* = ±1 in words (parity); one-electron term symbols | Adding two angular momenta in the vector model |

  **The outline's wording of the cigar story conflates two episodes; the registry does not support it as
  written.** The checked sources (`history.stern-gerlach-cigar`, flag N10) place the cigar in the early, undated
  runs (about 1920–1921) before the beam was split, when a faint, unsplit silver deposit became visible as Stern
  breathed on the plate; the split trace of February 1922 was developed photographically (`history.stern-gerlach-1922`).
  So: tell the cigar story as what taught the two physicists to develop their plates, not as what revealed the
  split. Do not write that the split trace was made visible by cigar smoke.

  The section title passed the title check (draft 0.1; unchanged under its new number). Avoid these subsection
  headings (Atkins 8B–8C, Engel & Reid 10–11, McQuarrie & Simon 8, from memory, not from a checked contents page;
  the style checker checks): "Electron spin", "Spin–orbit coupling" alone, "Fine structure", "The Stern–Gerlach
  Experiment", "Selection rules", "Term symbols". Standard names ("The Stern–Gerlach experiment", "The sodium D
  lines") are acceptable under the title principle (`spec/CHANGELOG.md`, 2026-11-12) when joined with our own
  words; headings that state the physics are better ("Two spots where theory allowed an odd number", "An angular
  momentum of its own", "When spin meets orbit", "Doublets in hydrogen and sodium", "Which lines appear").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch17_opener.tex` is the
  orchestrator's, do not edit it): "the hydrogen atom is the only atom whose Schrödinger equation is solved
  exactly, and its orbitals are the alphabet in which all of chemistry's electronic structure is written." Your
  section adds the fourth letter of each orbital's label, spin, and shows where the exact solution of 17.1 stops:
  fine structure is beyond the Schrödinger equation of that section. Say so plainly (the Schrödinger equation of
  17.1 has no spin and no relativity), without undermining the chapter idea.

## 2. Neighbors

**Who owns what in Chapter 17 and the chapters it builds on.** Chapters 13–16 and the other two sections of
Chapter 17 are written at the same time. In SB they are placeholders, so cite them only as
`Section~\ref{sec-ch17-...}` and so on (labels below), never their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Wavelength, frequency, the wavenumber *ν̃* (`sec-ch13-waves`); **the sodium D doublet as a visible example (13.1) and as Fraunhofer's double D line (13.3)**, with photon energies of D2 and D1 (`sec-ch13-discrete`); photons, *E* = *hν* (`sec-ch13-photons`) | 13.1–13.3 |
| Operators, eigenvalues, expectation values, superpositions (`sec-ch14-operators`); the postulates (`sec-ch14-uncertainty`) | 14.3–14.4 |
| *m*<sub>*l*</sub> on a ring (`sec-ch16-ring`); **the cross product, **L** = **r** × **p**, components that do not commute, only *L*<sup>2</sup> and *L*<sub>*z*</sub> sharp together, the vector model and space quantization** (`sec-ch16-angmom`); *l*, *m*<sub>*l*</sub>, *l*(*l* + 1)*ħ*<sup>2</sup> (`sec-ch16-rotor`) | 16.1–16.3 |
| The hydrogen energies *E*<sub>*n*</sub> (depending on *n* alone), *R*<sub>∞</sub>, *a*<sub>0</sub>, *E*<sub>h</sub>, the Lyman and Balmer lines and **their small departures from the formula, left to "the electron's spin and relativity"** (`sec-ch17-hydrogen`) | 17.1 |
| *n*, *l*, *m*<sub>*l*</sub> and the allowed values, *n*<sup>2</sup> orbitals per shell "without spin", subshell letters, radial distributions, real orbitals (`sec-ch17-orbitals`) | 17.2 |
| **The Stern–Gerlach experiment and its story (A look back); spin, *s* = 1/2 and *m*<sub>*s*</sub> = ±1/2, the spin angular momentum in the vector model; the Bohr magneton and the spin magnetic moment (*g*<sub>e</sub> ≈ 2); the energy of a magnetic moment in a field, one sentence; spin–orbit coupling and *j* = *l* ± 1/2 (Math note on adding two angular momenta); the spin–orbit energy and its constant; the fine structure of hydrogen (*n* = 2) and the sodium D lines (Worked example); the fine-structure constant *α* named; selection rules Δ*l* = ±1 (parity, in words) and Δ*j* = 0, ±1; one-electron term symbols such as <sup>2</sup>P<sub>3/2</sub>** | **17.3** |
| The variation principle and perturbation theory (`sec-ch18-approx`); helium, shielding and penetration (`sec-ch18-helium`); **the Pauli principle, the spin functions *α* and *β*, the Slater determinant**, filling, relativistic effects in heavy atoms (`sec-ch18-pauli`); **many-electron term symbols, *L*, *S*, *J*, Hund's rules, singlet and triplet helium, Δ*S* = 0** (`sec-ch18-terms`) | 18.1–18.4 |
| Electron paramagnetic resonance, *g*-values, NMR (Chapter 24, Part IV) | Part IV |

So in this section: cite 16.2 for the vector model, space quantization and the reason only one component is sharp
(you add spin to that picture, you do not re-teach it); cite 16.3 for *l*(*l* + 1)*ħ*<sup>2</sup>; cite 17.1 for *E*<sub>*n*</sub>
and deliver 17.1's clause ("the electron's spin and relativity": you show what they do); cite 17.2 for the labels and
deliver 17.2's pointer (a fourth label, for spin). Cite 13.1 or 13.3 once for the sodium doublet as seen ("the
yellow sodium doublet of Section 13.3") and explain it; do not recompute 13.1's photon energies. Many-electron
coupling is 18.4's: you write one-electron term symbols only, with the letter for the single electron's *l* in
capitals as the convention requires (say that in a clause), and do not introduce *L*, *S*, *J*. Sodium enters as
an atom with one electron outside a closed inner core (one clause, in plain words; Chapter 18 explains the core). The
energy of a magnetic moment in a field gets one sentence (it explains the deflection); magnetic resonance and the
Zeeman effect are Part IV's, so give no splitting in a laboratory field and no resonance frequency. Spin functions
*α* and *β* belong to 18.3: write spin states as *m*<sub>*s*</sub> = +1/2 and −1/2 ("spin up" and "spin down" once, in
quotation marks or as plain words).

Number these equations (suggested labels; later sections may cite them): the spin angular momentum magnitude and
*z* component (`eq-ch17-spi-spin`), the spin magnetic moment *μ*<sub>*z*</sub> = *g*<sub>e</sub>*μ*<sub>B</sub>*m*<sub>*s*</sub>
(`eq-ch17-spi-moment`), the Bohr magneton *μ*<sub>B</sub> = *eħ*/2*m*<sub>e</sub> (`eq-ch17-spi-bohr`), the allowed *j*
(`eq-ch17-spi-j`), the spin–orbit energy in terms of *j*(*j* + 1) − *l*(*l* + 1) − *s*(*s* + 1) (`eq-ch17-spi-so`). Section
18.4 will cite `eq-ch17-spi-j` and `eq-ch17-spi-so` when it couples many electrons.

**One set of rules for Chapter 17** (all three packets carry them):

- **Energies** in eV for atomic levels and ionization energies (0.1 defines the electronvolt, `sec-ch00-units`),
  with cm⁻¹ beside them where spectroscopists' wavenumbers are the data (the registry stores levels in cm⁻¹; convert
  with *hc*/*e* in the script); small splittings in meV, µeV or GHz as the scale calls for. Wavelengths in nm (the
  registry stores Å: convert); no Å in the text.
- **Vacuum and air.** Level differences give vacuum wavenumbers and vacuum wavelengths. ASD prints the sodium D
  lines in standard air (588.995 and 589.592 nm); 13.1 and 13.3 used the Handbook's air values. Compute vacuum
  wavelengths from the stored levels; quote an air wavelength only as "in air" and never compare it with a vacuum
  value. The difference D1 − D2 differs between air and vacuum only in the fourth figure (0.5973 nm in air, 0.5975 nm
  in vacuum, script): print it once with its medium.
- **Measured against computed.** Levels and lines are measured; the Dirac estimate of the hydrogen splitting and any
  spin–orbit constant you extract are computed. Captions and text say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs. A
  splitting is the difference of two seven-figure levels: compute it in the script and print the difference, not the
  two levels, unless the levels are the point.
- **Atomic units:** *a*<sub>0</sub> and *E*<sub>h</sub> come from 17.1 (you need neither).

**Overlap with Chapters 0–12 to avoid.** Cite Chapters 0–12 with `\ref`; their labels are final.

- **0.1** (`sec-ch00-units`): the electronvolt and the comparison of energies with *RT*; the SI defining constants
  (Table 0.2, `tab-ch00-uni-constants`) if you relate *μ*<sub>B</sub> to *e*, *ħ*, *m*<sub>e</sub>.
- **4.1** (`sec-ch04-spontaneous`): counting arrangements (*a* ways times *b* ways, its Math note): cite if you count
  the (2*l* + 1) × 2 states and check them against the two *j* levels.
- **1.2** (`sec-ch01-speeds`): the Maxwell–Boltzmann distribution: the silver beam comes from an oven, so its atoms
  have a spread of speeds (one clause, cite), which is why the classical expectation is a smear rather than a
  line; no oven temperature is stored, so no speed number.

**Key ideas you build on, verbatim:**

- 1.2 (`sec-ch01-speeds`): "Temperature fixes the mean translational kinetic energy of gas molecules at
  $\frac{3}{2}k_\mathrm{B}T$ and with it a broad distribution of speeds; molecular size and number density set how
  far the molecules travel between collisions." (Only for the beam.)
- Chapters 13–17.2 have no Key ideas yet. What they will establish, from the outline: 13.3, line spectra and
  Fraunhofer's double D line; 16.2, the vector model and space quantization (2*l* + 1 orientations); 16.3, *l* and
  *m*<sub>*l*</sub>; 17.1, *E*<sub>*n*</sub> depending on *n* alone, lines computed to about 1 part in 10<sup>5</sup>; 17.2, *n*, *l*,
  *m*<sub>*l*</sub> and *n*<sup>2</sup> orbitals per shell.

**After this section (forward links).** Chapter 18 builds on spin: the Pauli principle (18.3) and many-electron
term symbols (18.4). At most one forward pointer (for example, that the label *s* = 1/2 sets how many electrons an
orbital can hold, which Section 18.3 explains; or none). You **deliver** 17.1's clause and 17.2's pointer, and the
"why" of 13.1's and 13.3's sodium doublet.

## 3. Prerequisites the reader brings

General chemistry: electron spin as a fourth quantum number with two values; two electrons per orbital; perhaps the
picture of a spinning ball (the misconception). Physics: a current loop as a magnet, a magnet in a field, the force
on a magnet in a nonuniform field (recall in a sentence). Chapters 13–17.2 (parallel): the sodium doublet as data,
photons, operators and eigenvalues, the vector model and space quantization, *l* and *m*<sub>*l*</sub>, hydrogen's levels and
lines, the orbital labels. Chapter 1: the speed distribution in a beam from an oven.

## 4. Notation (`spec/notation.md`)

**Listed:** ***h*, *ħ*, *c*, *e*, *m*<sub>e</sub>, *ε*<sub>0</sub>** (§2); ***ψ*, *E*, *n*, *l*, *m*<sub>*l*</sub>, *s*, *m*<sub>*s*</sub>, *j***
(§5); ***ν̃*** (§6); vectors bold italic (**l**, **s**, **j**, §1, and 16.2's **L**); upright d, e, i.

**Not in notation.md; use these forms and list them in your note** (the three Chapter 17 writers use the same
forms; the chapter reader collects one batch for `spec/notation.md` §9):

- ***m*<sub>*j*</sub>** (`m_j`, italic *j*), the *z* component quantum number of **j** (propose; same pattern as *m*<sub>*l*</sub>,
  *m*<sub>*s*</sub>).
- ***μ*<sub>B</sub>** (`\mu_\mathrm{B}`), the Bohr magneton (CODATA symbol; propose). **Collision:** *μ*<sub>B</sub> is the
  chemical potential of species B in Part I (notation §3, "always with a species label"). Different parts; never
  write a species called B in this section. Say in your note that the batch should record the collision.
- ***g*<sub>e</sub>** (`g_\mathrm{e}`), the electron *g*-factor (CODATA, negative: −2.00231930436092). **Conflict with
  notation §6 and §8**, which say "*g*-factor only in Part IV". 17.3 needs it in Part III; propose widening the rule to
  "the electron *g*-factor *g*<sub>e</sub> also in Section 17.3" in your note (degeneracy *g* is Part V only and does not
  appear here: write "four states" or "2*j* + 1 states" in words). If you prefer, avoid the symbol and write the
  moment as "−2.0023 *μ*<sub>B</sub>*m*<sub>*s*</sub>", the number from the script; choose one and keep it.
- ***μ*<sub>*z*</sub>** (`\mu_z`), the *z* component of a magnetic moment (propose). Do not write a bold **μ** for the
  magnetic moment: bold **μ** is the electric dipole moment of Part IV (notation §6). Plain *μ* is the reduced mass (17.1),
  which you do not use.
- ***B*** (italic, the magnitude) and **B** (bold, the vector), the magnetic flux density, "magnetic field" in the
  prose (propose; the second virial coefficient *B* is Part I and the rotational constant *B̃* Part IV; different
  parts). You need it only for the energy −*μ*<sub>*z*</sub>*B* and the force in a nonuniform field (written as
  *μ*<sub>*z*</sub>(d*B*/d*z*) in words or symbols; no gradient symbol needed).
- ***α***, the fine-structure constant, *α* = *e*<sup>2</sup>/(4π*ε*<sub>0</sub>*ħc*) ≈ 1/137 (propose; CODATA symbol).
  **Collisions:** the expansion coefficient *α* (Part I), the Coulomb integral *α* (19.2, Decision 9), the spin
  function *α* (18.3). Different sections; in this section *α* is the fine-structure constant only.
- **The spin–orbit coupling constant** (propose ***ζ***, a wavenumber in cm⁻¹, so that the energy is *hcζ* times the
  bracket; or write the energies without a symbol, "a constant times [*j*(*j* + 1) − *l*(*l* + 1) − *s*(*s* + 1)]").
  Not *A* (Helmholtz energy, pre-exponential factor, absorbance) and not *Ã*. Section 18.4 will use the same form for its
  interval rule: list your choice in the note.
- **One-electron term symbols** <sup>2</sup>S<sub>1/2</sub>, <sup>2</sup>P<sub>1/2</sub>, <sup>2</sup>P<sub>3/2</sub>, <sup>2</sup>D<sub>5/2</sub>:
  the letter upright (`{}^{2}\mathrm{P}_{3/2}`), the superscript 2*s* + 1 = 2, the subscript *j*; and level labels such as
  3p <sup>2</sup>P<sub>3/2</sub> (subshell upright). Check how MathML reads a prescript superscript; if a screen reader reads
  it oddly, use `{}^{2}` with an empty base as above and check again.
- ***λ*<sub>D1</sub>, *λ*<sub>D2</sub>** for the two sodium lines if you need symbols (descriptive upright subscripts).

**Collisions:**

- ***μ*:** see above (*μ*<sub>B</sub>, *μ*<sub>*z*</sub> only; no plain *μ*, no bold **μ**).
- ***g*:** only *g*<sub>e</sub> (see above); no degeneracy symbol.
- ***α*:** fine-structure constant only; no spin functions *α*, *β* (18.3).
- ***s*:** the spin quantum number *s* (italic) against the s subshell (upright) and the unit s (upright): typeset
  carefully; "*s* = 1/2" against "an s orbital".
- ***j*** (one electron, lowercase) here; *J* (many electrons) is 18.4's and also the rotational quantum number of
  Part IV.
- ***B*** magnetic field against the virial coefficient (Part I): different parts.
- **° only for standard states;** none here.

**Terms** (`\term` once each): Stern–Gerlach experiment (not space quantization, which 16.2 terms in
its scope: cite it), electron spin (or spin), spin quantum number, spin magnetic quantum number (optional), Bohr magneton,
*g*-factor (optional; Part IV may term it again for nuclei and EPR: say "electron *g*-factor"), spin–orbit coupling,
total angular momentum quantum number (for *j*), fine structure, fine-structure constant, selection rule, parity
(if you use the word), term symbol (one-electron form; 18.4 extends it, and should cite yours: note that in your
writer note). Do not `\term` angular momentum, vector model (16.2), orbital or the quantum numbers of 17.2.

## 5. Registry values (`SB/registry/data.json`)

The Chapter 17 and 18 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch17/registry_values.md` (it covers Chapters 17 and 18) and its numbers check
`work/ch17/flags_registry.json` (complete: 0 errors, 3 should-fix, 9 suggestions; every finding concerns every
section; read it again before you finalize any number, decide in your script how to handle each finding that touches
you, and say so in your note). **Yours:**

- **N1 (should-fix): the sign of the spin moment.** `constants.mu_B`'s `derive` string says "*z* component −*g*<sub>e</sub>
  *μ*<sub>B</sub>*m*<sub>*s*</sub>", which with CODATA's negative *g*<sub>e</sub> gives a moment parallel to the spin, the wrong
  sign. Use ***μ*<sub>*z*</sub> = *g*<sub>e</sub>*μ*<sub>B</sub>*m*<sub>*s*</sub> with *g*<sub>e</sub> negative**, equivalently −|*g*<sub>e</sub>|*μ*<sub>B</sub>*m*<sub>*s*</sub>:
  the electron's magnetic moment points opposite to its spin, because its charge is negative. Never copy the derive
  string.
- **N7 (suggestion): the size of the split.** The 1922 paper gives two widths of the split deposit (width a 0.11 mm,
  width b 0.20 mm, length 1.1 mm); write "a fraction of a millimeter" or "about 0.1 to 0.2 mm", not one width as
  "the splitting".
- **N8 (suggestion): the magneton within 10 percent** came from a short follow-up paper the same spring, not from
  the March paper; write "within weeks they found …" or "a second paper that spring …", not "from the plate they
  found …".
- **N9 (suggestion):** a page locator in the postcard entry is wrong; irrelevant to the text.
- **N10 (suggestion): the cigar episode is undated** (about 1920–1921, before Stern left for Rostock in October 1921);
  do not tie it to the February 1922 result or to any month (see §1). It is Stern's later recollection, cast in an "as
  told to" form by Herschbach: tell it in your own words as Stern's recollection, not as a quotation.
- **N4 (suggestion):** A values of shell rows are averages; the sodium D-line A values (`species.Na.d_lines_asd`) are
  per line and fine to use.

Your keys:

- **History:** `history.stern-gerlach-1922` (the night of February 7 to 8, 1922, in Frankfurt; Gerlach alone, Stern
  having moved to Rostock; a beam of silver atoms in an inhomogeneous magnetic field split into two discrete beams with
  no undeflected atoms; an eight-hour exposure; a deposit so thin that it had to be developed; the paper received by
  *Zeitschrift für Physik* on March 1, 1922, read as direct evidence for space quantization; the doublet then read as
  confirming Bohr's orbital space quantization, today as the spin of silver's 5s electron), `history.stern-gerlach-cigar`
  (Stern smoked cheap, sulfurous cigars; his breath on the plate turned a faint silver deposit into black silver sulfide;
  after that they developed plates photographically; undated, early runs), `history.stern-gerlach-postcard` (Gerlach
  sent Bohr a postcard with a photograph of the split trace, calling it the experimental proof of directional
  quantization and congratulating him on the confirmation of his theory; dated February 8, 1922 by one source and "early
  1922" by the other: write "in 1922" or "soon after"). Names allowed with these entries: Otto Stern, Walther Gerlach,
  Niels Bohr. No entry supports who proposed spin or when (1925 is not stored): do not name or date the proposal of spin.
- **Silver:** `atomic_data.ionization_energies_asd`, the Ag I row (ground configuration [Kr]4d<sup>10</sup>5s, level
  <sup>2</sup>S<sub>1/2</sub>): silver has one outer electron in an s orbital (*l* = 0), so its orbital angular momentum is zero
  and the moment is the electron's spin (say "one unpaired electron in an s orbital" in plain words; configurations are
  18.3's).
- **Constants:** `constants.mu_B` (9.2740100657 × 10<sup>−24</sup> J T⁻¹; check: *eħ*/2*m*<sub>e</sub>), `constants.g_e`
  (−2.00231930436092; *g*<sub>e</sub>/2 = −1.00115965 is the moment in units of *μ*<sub>B</sub>), `constants.alpha`
  (7.2973525643 × 10<sup>−3</sup>; 1/*α* = 137.036), `constants.R_inf`, and the existing `h`, `c`, `e`, `epsilon_0`, `m_e`.
- **Hydrogen fine structure:** `species.H.energy_levels_asd` (2s <sup>2</sup>S<sub>1/2</sub>, 2p <sup>2</sup>P<sub>1/2</sub>, 2p <sup>2</sup>P<sub>3/2</sub>;
  3s, 3p, 3d with their *j*). Registry check: 2p <sup>2</sup>P<sub>3/2</sub> − <sup>2</sup>P<sub>1/2</sub> = 0.36589 cm⁻¹ (10.969 GHz),
  against the Dirac value *α*<sup>2</sup>*R*<sub>∞</sub>/16 = 0.36523 cm⁻¹ (state the formula as a result of relativistic theory,
  hedged, no derivation; the 0.2 percent difference is beyond this book); the Lamb shift 2s <sup>2</sup>S<sub>1/2</sub> − 2p
  <sup>2</sup>P<sub>1/2</sub> = 0.035286 cm⁻¹ (1.0578 GHz), one clause at most. **Physics trap:** the splitting of 2p into two
  levels is spin–orbit coupling, but the near-coincidence of 2s<sub>1/2</sub> with 2p<sub>1/2</sub> comes from further
  relativistic terms that also shift whole levels; do not say that spin–orbit coupling alone gives hydrogen's fine
  structure, and do not claim that the spin–orbit formula predicts the 2s position.
- **Sodium:** `species.Na.energy_levels_asd` (3s <sup>2</sup>S<sub>1/2</sub>; 3p <sup>2</sup>P<sub>1/2</sub> 16,956.17025 cm⁻¹, <sup>2</sup>P<sub>3/2</sub>
  16,973.36619 cm⁻¹; 4s, 3d, 4p; limit) and `species.Na.d_lines_asd` (D2 588.995095 nm and D1 589.592424 nm in standard
  air, with A values). Registry check: the 3p splitting 17.19594 cm⁻¹ (2.1320 meV); vacuum D2 589.158 nm, D1 589.756 nm;
  D1 − D2 = 0.5973 nm in air; A(D2)/A(D1) = 1.003. The sodium splitting is about 47 times hydrogen's *n* = 2 splitting
  (script). 13.1 and 13.3 used `species.Na.D_lines_nist_handbook` (air): do not reuse it; use the ASD keys.

**Missing.** No oven temperature, field gradient, beam speed or magnet dimensions of the 1922 experiment (the paper
gives none): no numerical deflection; no image of the postcard (protected until 2050); **the 1922 published figure is
not on Wikimedia Commons** (outline decision 2: public domain in the US; in Germany probably public domain as a simple
photograph, not certain; "we would scan it from the journal ourselves"); no history of the proposal of spin or of
Dirac's theory; no hyperfine data (the 21-cm line is not stored; nuclear spin is Part IV's); no Zeeman data. A value
you need that is not there is proposed in your note with its source and added to SB's registry with full source,
never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s173-…}` from
`compute/ch17/ch17_03.py`. Values other sections print (13.1's D-line photon energies, 17.1's energies) are recomputed
from the registry in your own script, never read from their `\val` keys. In matplotlib labels write ° and * as plain
Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **Adding two angular momenta in the vector model**, at *j*: the vectors **l** and **s** add to **j** (16.2's
   vector picture, cite); its quantum number takes the values *j* = *l* + *s*, *l* + *s* − 1, …, |*l* − *s*|, and its *z*
   component quantum number is *m*<sub>*j*</sub> = *m*<sub>*l*</sub> + *m*<sub>*s*</sub>; for one electron (*s* = 1/2) that gives *j* =
   *l* ± 1/2 when *l* > 0 and *j* = 1/2 for *l* = 0. Check by counting: (2*l* + 1) × 2 states before coupling equal the
   (2*j* + 1) states of the two levels after (for *l* = 1: 6 = 4 + 2). One to four sentences; no Clebsch–Gordan
   coefficients.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text
(`spec/voice_textbook.md` §6.5). The spin–orbit energy uses **l**·**s** = [*j*(*j* + 1) − *l*(*l* + 1) − *s*(*s* +
1)]*ħ*<sup>2</sup>/2, from squaring **j** = **l** + **s**: show the two-line algebra in the text (a dot product of a sum with
itself, with 16.2's vectors; one sentence on why **l**·**s** = **s**·**l** for these commuting operators is enough, or
leave operators out and argue with the vector model).

## 7. References to imitate for form, not content

`book/src/ch00_03.tex` (an A look back box, "From the pond to the trough", told from sourced history),
`book/src/ch01_04.tex` (a historical figure, the Leiden helium liquefier, `fig-ch01-vdw-leiden`, with a caption that
teaches), `book/src/ch04_03.tex` (Carnot's plate, `fig-ch04-car-plate`, a historical image beside our own schematic),
`book/src/ch01_02.tex` (a model from a physical picture), their practice and solution files, and
`book/compute/ch01/ch01_02.py` (compute script). Check how those sections handle `\figphoto` and `registry/images.json`.
The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–12. Do not borrow
the voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch17_03.tex` | replace the placeholder; starts `\section{Electron spin and the fine structure of spectra}\label{sec-ch17-spin}` (numbers as 17.3) |
| `SB/src/ch17_03_practice.tex` | `\practicegroup{sec-ch17-spin}`, then `\practiceitem{prc-ch17-spi-…}{…}` and `\challengeitem{chl-ch17-spi-…}{…}` |
| `SB/src/ch17_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch17/ch17_03.py` | every number; writes `SB/compute/out/ch17_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch17_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch17/17-03/draft/writer_note.md` | your note (storyline at the top; the image proposal) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P17.n and C17.n); the record of the
macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is authoritative). In
your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `spi-`: `eq-ch17-spi-…`, `fig-ch17-spi-…`, `tab-ch17-spi-…`,
`ex-ch17-spi-…`, `der-ch17-spi-…`, `prc-ch17-spi-…`, `chl-ch17-spi-…`. `\val` keys start with `s173-`.
Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file
`SB/src/ch17.tex`, the placeholders of other sections, the opener, Chapters 0–16, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`), the build scripts
or `src/short_refs.tex`; if you need a new command, ask in your note. The box environments are `derivation`,
`example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`.
No interactive elements: no `tryit`, no `\tryit`, no code listings. Name in your note where an interactive would go
(a candidate: the vector model with **l** and **s** precessing about **j**, a slider for *l*, and the two *j* levels
beside it; static equivalent: a vector diagram, which you may draw only if the text needs it).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. The short book builds
in under a minute (print) and about two minutes (HTML). Then the axe audit: copy `tools/axe/axe.min.js` into
`SB/html/`, open `http://localhost:8770/sandboxes/s173/html/index.html` in the browser pane (your own tab,
`tabs_create`, and pass its tabId to every call; other agents use the pane at the same time), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch17\.S3|Ch17|Ch17\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary and practice
pages, the solutions and the index); read `window.__axeResult` when it is done, and remove `axe.min.js` afterward
(`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT; if
nothing answers, start it, and never stop a server you did not start. Two front-matter pages (index.html, Chx1.html)
are known to be wider than 320 px; that is not yours. Run
`python -I tools/column_gaps.py sandboxes/s173/book_print.pdf --pages a-b` from ROOT with your section's printed pages
and fix any column that ends more than 10 percent of the text height short because of your content. Run
`python -X utf8 -I tools/prose_stats.py sandboxes/s173/src/ch17_03.tex` and meet `spec/voice_textbook.md` §6 (at most
one short paragraph opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with
the Write and Edit tools. Wide displays: the squaring of **j** = **l** + **s**, the spin–orbit energy with its bracket,
*α* in terms of the constants, and any line with numbers and units; set them as `align` lines and check the 320 px
reflow. Any table (for example the levels of one electron: configuration, *l*, *j*, term symbol, energy/cm⁻¹) needs a
marked header row, at most five or six columns and quantity-calculus headings; check that its numeric cells
right-align in HTML. Check that MathML reads *μ*<sub>B</sub>, *g*<sub>e</sub>, *m*<sub>*s*</sub> = ±1/2, the term symbols and the
fraction *eħ*/2*m*<sub>e</sub> sensibly. Wait for every build to finish before reporting. Render every figure and look at
it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this
order:

- **Two spots where theory allowed an odd number: the Stern–Gerlach result, as text with Figure 1.** After the
  entry (sodium's doublet), the experiment as physics: atoms from an oven, a narrow beam, a magnet shaped so that the
  field changes strongly across the beam, and a plate. A magnetic moment in a field has energy −*μ*<sub>*z*</sub>*B* (one
  sentence), and in a field that changes along *z* it feels a force proportional to *μ*<sub>*z*</sub>, so atoms are sorted by
  their moment's *z* component. Classical expectation: moments in every orientation, a continuous smear (the speeds
  spread the deflections too, 1.2, cite). Space quantization of an orbital angular momentum (16.2, cite) predicts 2*l* + 1
  spots, an odd number. Silver gave two, and silver's outer electron sits in an s orbital, *l* = 0, so the moment
  cannot be orbital at all. Two spots require an angular momentum with 2*s* + 1 = 2, *s* = 1/2.
- an **A look back** box (`\begin{lookback}{…}`, for example "A plate developed by cigar smoke, and a postcard to
  Bohr" or plainer, "Frankfurt, February 1922"): the human story from the three history entries, in your own words, in
  this order: the early runs in which nothing was visible until Stern's cheap, sulfurous cigars turned the faint silver
  into black silver sulfide (Stern's later recollection; undated), which taught them to develop their plates; the night
  of February 7 to 8, 1922, when Gerlach, working alone because Stern had moved to Rostock, exposed a plate for eight
  hours and found the beam split in two, with no atoms in the middle; the split a fraction of a millimeter across (N7);
  the postcard with the photograph to Bohr, calling it the experimental proof of space quantization and congratulating
  him on his theory (paraphrase; no quotation needed); the paper received on March 1, 1922; and the irony, said once,
  that the experiment confirmed the right number for the wrong reason: two spots fit Bohr's model only by accident, and
  today they are read as the electron's spin. No quotation of Stern (N10). Place the box after the physics, so the
  section's question is set before the story.
- **An angular momentum of its own: spin, as text.** *s* = 1/2 for every electron, *m*<sub>*s*</sub> = ±1/2, a magnitude
  (*s*(*s* + 1))<sup>1/2</sup>*ħ* and a *z* component *m*<sub>*s*</sub>*ħ* (`eq-ch17-spi-spin`), in 16.2's vector model (cite). The
  magnetic moment: an orbit with *m*<sub>*l*</sub> has a moment −*μ*<sub>B</sub>*m*<sub>*l*</sub> (the Bohr magneton
  `eq-ch17-spi-bohr`, *eħ*/2*m*<sub>e</sub>, 9.27 × 10<sup>−24</sup> J T⁻¹, script), while spin's moment is *g*<sub>e</sub>*μ*<sub>B</sub>*m*<sub>*s*</sub>
  (`eq-ch17-spi-moment`, flag N1's sign), almost exactly one Bohr magneton in size for *m*<sub>*s*</sub> = ±1/2 (|*g*<sub>e</sub>|/2 =
  1.00116, script): twice what an orbit with the same angular momentum would give. The silver result in these terms: two
  orientations, two spots, a moment close to *μ*<sub>B</sub> (N8's wording for the 10 percent). No EPR, no splitting in a
  laboratory field.
- a **Common misconception** worded as the wrong idea, with the opener assigned to this section ("A common reading of
  … is …"; 17.1 uses "Some students …", 17.2 "It is tempting to picture …"): "A common reading of spin is that the
  electron is a tiny charged ball turning about its own axis." Reply: no experiment has found a size or an inner
  structure for the electron; a sphere as small as the length *e*<sup>2</sup>/(4π*ε*<sub>0</sub>*m*<sub>e</sub>*c*<sup>2</sup>) (about 3 fm,
  computed from the stored constants) would need a surface speed far above the speed of light to carry *ħ*/2 (script,
  hedged as an order of magnitude, with the assumption of a uniform sphere stated); and a spinning charge would give a
  moment of about half the measured one (*g* = 1, not 2). Spin is an intrinsic angular momentum, with the same
  mathematics as orbital angular momentum but half-integer. Keep the reply to physics a student can check.
- **When spin meets orbit: spin–orbit coupling and *j*, as text with the Math note.** In the electron's own frame the
  nucleus circles it and makes a magnetic field along **l**; the spin's moment has a different energy parallel and
  antiparallel to it, so the energy depends on **l**·**s**. With **j** = **l** + **s** (Math note), **l**·**s** follows from
  *j*, *l*, *s* (the two-line algebra, §6), and the energy is a constant times [*j*(*j* + 1) − *l*(*l* + 1) − *s*(*s* + 1)]/2
  (`eq-ch17-spi-so`). Meaning: a p level splits into *j* = 3/2 above and *j* = 1/2 below (for a positive constant),
  separated by 3/2 of the constant; an s level has no orbital angular momentum and does not split. Limiting case: the
  constant grows steeply with the nuclear charge the electron feels (a clause; hedged; for hydrogen-like ions as
  *Z*<sup>4</sup>/*n*<sup>3</sup> if you state it, as a result).
- **Doublets in hydrogen and sodium, as text with Figure 2.** Hydrogen *n* = 2: 2p splits by 0.366 cm⁻¹ (11.0 GHz,
  script), set by *α*<sup>2</sup>: the fine-structure constant (term), 1/137, named, with the Dirac estimate
  *α*<sup>2</sup>*R*<sub>∞</sub>/16 as a computed number beside the measured one (hedged as relativistic theory; see the physics
  trap in §5). Sodium: the 3p level, 17.2 cm⁻¹ (2.13 meV, script), about 47 times larger, which is why the D lines are
  resolved by a classroom spectroscope and hydrogen's fine structure is not (the first clause is a claim: keep it to
  "a good spectroscope resolves them", which the 0.6 nm separation supports, or leave it out). The two lines: D2
  (<sup>2</sup>P<sub>3/2</sub> → <sup>2</sup>S<sub>1/2</sub>) and D1 (<sup>2</sup>P<sub>1/2</sub> → <sup>2</sup>S<sub>1/2</sub>), with their equal A values (ratio
  1.003, script) and the reason D2 is about twice as bright in a hot source: four states feed it against two (in a source
  where both upper levels are populated in proportion to their number of states, since 2 meV is far below the thermal
  energy of a flame; hedged, no flame temperature). The fine structure of 13.3's double D line is explained here (deliver).
- a **Worked example** (`ex-ch17-spi-sodium`): "How far apart are sodium's two yellow lines, and what spin–orbit
  constant does that imply?" From the stored 3p levels: the splitting in cm⁻¹ and meV, the two vacuum wavelengths
  and their difference in nm, and the constant from "splitting = 3/2 × constant" (`eq-ch17-spi-so` with *l* = 1, *j* = 3/2
  and 1/2). Then a check that uses the formula: the levels' average weighted by their numbers of states (4 and 2)
  falls where the unsplit level would be, *ζ*/2 below <sup>2</sup>P<sub>3/2</sub> and *ζ* above <sup>2</sup>P<sub>1/2</sub> (script). What the
  student would ask: why are both lines yellow if one level split? (The splitting, 2 meV, is a thousandth of the photon
  energy, about 2.1 eV, script; cite 13.1 for the photon energy as a fact, recomputed.) Your turn: the same for hydrogen's
  2p (answer in brackets: 0.366 cm⁻¹, the constant 0.244 cm⁻¹, about 47 times smaller than sodium's). Not 13.1's or
  13.3's photon-energy calculation.
- **Which lines appear: selection rules and one-electron term symbols, as text.** The label of a one-electron level:
  <sup>2</sup>S<sub>1/2</sub>, <sup>2</sup>P<sub>1/2</sub>, <sup>2</sup>P<sub>3/2</sub>, <sup>2</sup>D<sub>3/2</sub>, <sup>2</sup>D<sub>5/2</sub> (term symbol; the superscript 2 for
  the two spin orientations, the letter for *l*, the subscript *j*; capitals by convention even for one electron). Which
  pairs of levels give lines: Δ*l* = ±1 and Δ*j* = 0, ±1, in words: the photon carries one unit of angular momentum, and a
  transition must change the parity of the orbital (s and d are even, p is odd: one sentence, with 15.3's even and odd
  functions cited; no transition dipole integrals, which are Part IV's). Evidence from the stored sodium levels: 3p → 3s
  (the D lines), 3d → 3p and 4s → 3p are allowed; 4s → 3s and 3d → 3s are not (no line is listed for them in the registry;
  say "are not observed as ordinary emission lines" only if you add a source; otherwise say "the rule forbids them").
  Hydrogen's 2s cannot reach 1s by this rule (one clause; no lifetime: N4).

Box count: A look back, Common misconception, Worked example, plus one Math note; no two of a type adjacent. No In
practice box (the obvious applications, EPR and atomic clocks, belong to Part IV or have no stored data); if you find a
real application with stored data, it may replace nothing else (four boxes at most).

**History and the historical image.** The history is told only in the A look back box and the one paragraph of
physics before it; names only with the entries above. **The image:** the published 1922 photograph of the split trace
(Gerlach and Stern, *Z. Phys.* 9, 349 (1922), the figure of the split deposit) is the editor-in-chief's requested
candidate. It is not on Wikimedia Commons, so there is no file page whose license you can read
(`spec/figures_and_accessibility.md` §1a). **Do not add it.** Propose it in your writer note with: the source
(journal, volume, page, figure number from the translation, arXiv:2301.11343), the license analysis of the outline's
decision 2 (public domain in the US; in Germany protected for 50 years from publication as a simple photograph, so
free, unless a court treats it as a photographic work, life plus 70 years, 2050), the caption you would give it, and its
alt text and long description. Leave a place for it in the text that reads well without it (the box tells the story in
words). Never use the postcard image.

Figures (two; three if the image is added later):

1. **Two spots where a smear was expected** (`fig-ch17-spi-sg`): a schematic (TikZ) of the experiment: oven, slits,
   the magnet's pole pieces (one sharp, one grooved, so the field changes across the gap), the beam, and the plate with
   two panels of what is seen there: (a) the classical expectation, a continuous band; (b) the observed two separate
   traces with a gap between them. Labels on the parts; no numbers (none are stored for the apparatus). Message: the
   beam splits in two. Schematics get a human editor's review (`spec/figures_and_accessibility.md` §1): keep it simple,
   show a test version first if unsure, and describe it fully in the long description.
2. **Spin–orbit coupling splits each p level in two** (`fig-ch17-spi-levels`): level diagrams for sodium (3s, and 3p
   split into <sup>2</sup>P<sub>1/2</sub> and <sup>2</sup>P<sub>3/2</sub>, with D1 and D2 as arrows labeled with their vacuum wavelengths) and
   for hydrogen *n* = 2 (2p split; 2s<sub>1/2</sub> beside 2p<sub>1/2</sub>), with the splittings drawn on a magnified scale and the
   scale stated in the caption (two panels with their own magnifications, one message each: the splitting and its
   size). Message: an s level stays single and a p level becomes two, by 17.2 cm⁻¹ in sodium and 0.366 cm⁻¹ in hydrogen.
   TikZ or matplotlib from the stored levels (the script writes the positions).

Each figure with caption (finding first; "measured levels" or "schematic"), alt text and long description through
`\val` where numbers appear, and CSV for a data plot.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it
really helps), for example: the number of spots a beam of atoms with *l* = 1 and no spin would give, and of hydrogen
atoms in their ground state (2), with one sentence of reason; the allowed *j* values and term symbols of a 3d electron
and the number of states in each (Math skill: the vector-model count); the sodium 3p splitting as a fraction of *k*<sub>B</sub>*T* at room temperature
(*k*<sub>B</sub> from the registry; cite 0.1's comparison with thermal energy), and what it implies for how the two 3p levels
would share atoms in proportion to their numbers of states; the D1 and D2 photon energies in eV and their difference in meV
from the stored levels; the spin–orbit constant of hydrogen's 3p from the stored 3p levels and its ratio to 2p's
(the *n*<sup>3</sup> trend, computed); which of four listed sodium transitions are allowed. Challenges 1–3, for example: show
by squaring **j** = **l** + **s** that the weighted average of the two levels of a split term lies at the unsplit energy
for any *l* (Math skill: sums of *j*(*j* + 1)(2*j* + 1)); estimate the surface speed of a uniformly spinning sphere of the
size *e*<sup>2</sup>/(4π*ε*<sub>0</sub>*m*<sub>e</sub>*c*<sup>2</sup>) that carries *ħ*/2 (a classical estimate with its assumptions); count the
states of the *n* = 2 shell of hydrogen with spin (8), sort them by *j*, and check the count against the fine-structure
levels in the registry. Each with a full worked solution whose numbers come from the compute script. Vary contexts (the
laboratory, the sodium flame, history). Avoid EPR, NMR and Zeeman spectra (Part IV), many-electron coupling and Hund's
rules (18.4), the Pauli principle (18.3).

**Orchestrator notes (2026-11-14).** Common misconception boxes open with "Some students …", never "Many students …",
or another opener ("It is tempting to think that …", "A common reading of … is …"), varied within the chapter
(`spec/style_guide.md` §9); the three Chapter 17 boxes are assigned different openers. Keep the main clause of a
sentence together: long insertions between subject and verb or verb and object go after the main clause
(`spec/style_guide.md` §3, 2026-11-14), without overcorrecting into monotonous short sentences. Forward pointers: at
most one per section, delivered by its target.

## 11. Storyline (proposal; the writer may improve it)

- **Question:** Why is sodium's yellow light two lines, and what is missing from the hydrogen atom of Sections 17.1 and
  17.2?
- **Answer:** The electron carries an intrinsic angular momentum, spin *s* = 1/2, with a magnetic moment of almost one
  Bohr magneton, which Stern and Gerlach saw as two spots; in an atom the spin couples to the orbital motion, so each
  level with *l* > 0 splits into *j* = *l* ± 1/2, by 17.2 cm⁻¹ in sodium's 3p and 0.37 cm⁻¹ in hydrogen's 2p; a level is
  then labeled by a term symbol, and only transitions with Δ*l* = ±1 give lines.
- **Steps** (one per subsection):
  1. Two spots where theory allowed an odd number: the Stern–Gerlach result (with the A look back box).
  2. An angular momentum of its own: *s*, *m*<sub>*s*</sub>, the spin magnetic moment and the Bohr magneton (with the
     misconception).
  3. When spin meets orbit: spin–orbit coupling and *j* (Math note).
  4. Doublets in hydrogen and sodium: the fine structure measured, and the sodium Worked example (the main result).
  5. Which lines appear: selection rules and one-electron term symbols.
- **Entry (an everyday observation):** the yellow light of sodium in a flame, which Section 13.3 met as Fraunhofer's
  double D line, is two lines 0.6 nm apart (script), and nothing in the hydrogen-like atom of Sections 17.1 and 17.2
  splits a level that way; by the end of the first page the reader knows that the section finds the missing piece, spin,
  and measures its effect. The other Chapter 17 entries are a striking number (17.1) and a puzzle (17.2); the historical
  episode is in the box, not at the start.

## 12. What the book already has (from `work/book_map.md`, Chapters 0–12)

Cite; do not re-teach; do not reuse an example.

- **The electronvolt and energies on the scale of *RT*** (`sec-ch00-units`, Figure 0.1 `fig-ch00-uni-energies`):
  cite if you compare a spin orientation energy with thermal energy.
- **The speed distribution** (`sec-ch01-speeds`, `eq-ch01-spd-mb`): the spread of speeds in an atomic beam.
- **Counting combined choices** (`sec-ch04-spontaneous`, its Math note "When one choice can be made in *a* ways and a
  second, independent choice in *b* ways, the two together can be made in *a* × *b* ways"): the (2*l* + 1) × 2 count.
- **Historical boxes and images in the book so far:** A look back "From the pond to the trough" (`sec-ch00-estimates`);
  the Magdeburg hemispheres (`fig-ch01-ide-hemispheres`), the Leiden liquefier (`fig-ch01-vdw-leiden`), Carnot's plate
  (`fig-ch04-car-plate`), Joule's paddle wheel (`fig-ch02-sys-joule`): one historical image per chapter at most, and
  Chapter 17 has none yet. Your proposal would be Chapter 17's one.
- **Molecules and data sets already used:** no earlier section uses spin, magnetic moments or atomic fine structure.
  Mercury appears in Chapters 1 and 6 (barometer, capillary depression), not spectroscopically. Chapter 13 (parallel)
  uses the sodium D lines from the NIST Handbook as a visible example and as Fraunhofer's D line, with photon energies
  D2 2.1050 eV and D1 2.1029 eV (13.1's numbers: recompute from ASD levels if you need them; do not repeat 13.1's
  calculation as yours).
- Nothing in Chapters 0–12 teaches quantum ideas beyond the plain words of `spec/style_guide.md` §1.
