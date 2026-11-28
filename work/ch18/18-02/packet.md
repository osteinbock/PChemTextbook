# Section packet: 18.2 Two electrons: estimating the energy of helium

Chapters 17–18 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You work only
in your sandbox `sandboxes/s182/` (called SB below), a short book prepared by the orchestrator with
`tools/make_sandbox.py 18.2 --short III` (`work/short_sandbox_2026-11-14.md`): it builds the front matter and
Part III only, in under a minute (print) and about two minutes (HTML). References into Chapters 0–12 print the
right numbers as plain text without links; read those chapters in `book/src`. All other Part III sections,
including 18.1, 18.3 and 18.4, are heading-only placeholders while they are written in parallel: cite them only by
their section labels, never their equations, figures or `\val` keys. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win. Part III
belongs to semester 2.

## 1. Assignment

- **Section:** 18.2 *Two electrons: estimating the energy of helium*, Chapter 18 *Electron configurations and the
  periodic table*, the second of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840), including
  boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for the target itself.
  A fair split: about 450 words on helium's Hamiltonian, why the repulsion prevents an exact solution, and the
  measured total energy; 350 on the orbital approximation and the no-repulsion estimate; 500 on first-order
  perturbation with Math note 1; 700 on the variation with an effective nuclear charge, with the Worked example and
  Figure 1; 300 on what *Z*<sub>eff</sub> means; 250 on the misconception; 650 on shielding and penetration in lithium with
  Figure 2.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 18.2 | Two electrons: estimating the energy of helium | 4 | Why electron repulsion prevents an exact solution; the orbital approximation; the helium ground-state energy by both methods of Section 18.1: first-order perturbation theory, and the variation principle with an effective nuclear charge, each compared with experiment; what the effective nuclear charge means physically; shielding and penetration | Integrals over the coordinates of two electrons, in words; percent deviation from experiment |

  The title was renamed by the title check (it was "Helium: approximating what cannot be solved exactly", close to
  McQuarrie & Simon 6-7 and Engel & Reid 10.1 "Helium: The Smallest Many-Electron Atom"). Avoid these subsection
  headings (Atkins 8B, Engel & Reid 10, McQuarrie & Simon 7–8, from memory, not from a checked contents page; the style
  checker checks): "The helium atom", "The orbital approximation" alone, "Shielding and penetration" alone, "Penetration
  and shielding", "Effective nuclear charge" alone, "Many-electron atoms", "Both Perturbation Theory and the Variational
  Method Can Yield Excellent Results for Helium". Standard names are acceptable under the title principle
  (`spec/CHANGELOG.md`, 2026-11-12) when joined with our own words; headings that state the physics are better ("One
  term that will not separate", "Each electron in its own orbital", "Repulsion as a perturbation", "Letting each electron
  see less than two protons", "Inner electrons and outer ones").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch18_opener.tex` is the orchestrator's, do
  not edit it): "the periodic table, written down from chemical behavior decades before the electron was known, follows
  from two quantum rules: electrons repel each other, and no two can share a state." Your section is the first rule at
  work: what the repulsion costs, how to estimate it, and how it orders the subshells. Do not repeat the opener's history
  (no `history` entry supports its dates).

## 2. Neighbors

**Who owns what in Chapter 18 and the chapters it builds on.** Chapters 13–17 and the other three sections of
Chapter 18 are written at the same time. In SB they are placeholders, so cite them only as
`Section~\ref{sec-ch18-...}` and so on (labels below), never their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Operators, expectation values (`sec-ch14-operators`); normalization (`sec-ch14-born`) | 14.2–14.3 |
| Separation of variables (a product of functions) (`sec-ch15-tunneling`) | 15.2 |
| **The hydrogen-like atom: *E*<sub>*n*</sub> = −*Z*<sup>2</sup>(*μ*/*m*<sub>e</sub>)*hcR*<sub>∞</sub>/*n*<sup>2</sup>, *a*<sub>0</sub>, the hartree *E*<sub>h</sub>, the ground state e<sup>−*Zr*/*a*<sub>0</sub></sup>, the ionization energy, *Z*<sup>2</sup> scaling with He<sup>+</sup>, Li<sup>2+</sup>, Be<sup>3+</sup>, the reduced mass** (`sec-ch17-hydrogen`) | 17.1 |
| **Orbital labels, the radial distribution function *P*(*r*), the most probable radius *a*<sub>0</sub>/*Z*, radial nodes (the 2s inner maximum), ⟨*r*⟩, the 1/*Z* scaling of sizes** (`sec-ch17-orbitals`) | 17.2 |
| Spin *s* = 1/2, *m*<sub>*s*</sub> = ±1/2 (`sec-ch17-spin`) | 17.3 |
| **The variation principle *E*<sub>trial</sub> ≥ *E*<sub>0</sub>, the quotient of integrals, minimizing over a parameter (Math note), the upper bound (Math note), first-order perturbation theory *E*<sup>(1)</sup> = average of *Ĥ*<sup>(1)</sup>, second order named, which method when** (`sec-ch18-approx`) | 18.1 |
| **Helium's Hamiltonian; why the repulsion term prevents separation; the measured total energy from the two ionization energies; the orbital approximation; the no-repulsion estimate; the repulsion as a first-order perturbation (the integral (5/8)*ZE*<sub>h</sub> stated, Math note on two-electron integrals in words); the variation with *Z*<sub>eff</sub> (Worked example); percent deviations (Math note); the meaning of *Z*<sub>eff</sub>; shielding and penetration (lithium 2s against 2p; *Z*<sub>eff</sub> from an ionization energy)** | **18.2** |
| Antisymmetry, the Pauli principle, spin functions *α* and *β*, the Slater determinant of helium's 1s<sup>2</sup>, exchange qualitatively, the building-up order (which uses your penetration argument), trends in ionization energy and size (`sec-ch18-pauli`) | 18.3 |
| Term symbols, Hund's rules, **singlet and triplet helium (1s2s, 1s2p)**, selection rules (`sec-ch18-terms`) | 18.4 |
| Hartree–Fock and correlation energy (Sections 20.3–20.4) | Chapter 20 |

So in this section: cite 18.1 for both methods (`eq-ch18-app-trial`, `eq-ch18-app-bound`, `eq-ch18-app-first` as 18.1's
packet labels them; cite only by section label until they exist, and say "the first-order energy of
Section~\ref{sec-ch18-approx}") and deliver 18.1's pointer ("Section 18.2 applies both methods to helium"); cite 17.1 for
the hydrogen-like energies and *E*<sub>h</sub>; cite 17.2 for the radial distribution and the 2s inner maximum. Treat only
the ground state 1s<sup>2</sup>; the two electrons share the 1s orbital with opposite spins (one clause, plain words, the
general-chemistry rule; Section 18.3 explains why: that may be your one forward pointer, delivered by 18.3). Excited
helium (1s2s, singlets and triplets) is 18.4's: none here. Do not use the words "exchange" or "Slater determinant"
(18.3's). The filling order of the periodic table is 18.3's; you supply its reason (penetration) for one atom,
lithium, and stop. Hartree–Fock and correlation energy are Chapter 20's: you may say in a clause that the remaining
1.9 percent comes from the way the two electrons avoid each other, which a single shared orbital cannot describe
(hedged, no term "correlation" needed; if you use it, do not `\term` it).

Number these equations (suggested labels; later sections may cite them): helium's Hamiltonian
(`eq-ch18-hel-hamiltonian`), the orbital approximation (`eq-ch18-hel-orbital`), the repulsion integral
⟨*e*<sup>2</sup>/4π*ε*<sub>0</sub>*r*<sub>12</sub>⟩ = (5/8)*ZE*<sub>h</sub> (`eq-ch18-hel-repulsion`), the variational energy as a function of
*Z*<sub>eff</sub> (`eq-ch18-hel-energy`), and *Z*<sub>eff</sub> = *Z* − 5/16 (`eq-ch18-hel-zeff`). The effective-charge estimate
from an ionization energy (`eq-ch18-hel-zeffie`, *Z*<sub>eff</sub> = *n*(IE/*hcR*<sub>∞</sub>)<sup>1/2</sup>, a model) may be numbered if
18.3 is to cite it.

**One set of rules for Chapter 18** (all four packets carry them):

- **Energies.** Model calculations in units of the model's natural energy (*E*<sub>1</sub> of a box, *ħω* of an oscillator,
  *E*<sub>h</sub> for atoms), with eV beside them where an atom is compared with experiment; ionization energies in eV as
  stored; atomic levels in cm⁻¹ and eV (18.4). Conversions with *hc*/*e* and *E*<sub>h</sub> in the script, never by a typed
  factor.
- **Model against experiment.** 18.1 compares approximate results with the exact solutions of the same model. **18.2
  compares with measured energies as a percent deviation (your Math note 2) and ignores the finite nuclear mass**: say
  once that the measured energy includes the nucleus's motion, which changes it by about 0.01 percent (script: the
  reduced-mass factor 0.999863 for helium-4), far below the deviations discussed. 18.3 and 18.4 use measured ionization
  energies and levels.
- **Configurations** typeset as 1s<sup>2</sup>2s<sup>1</sup> or [Ne]3s<sup>1</sup> with upright letters (the registry prints "1s2.2s";
  convert, consistently, and decide once whether to write the superscript 1).
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs; 27/16 and
  5/16 are exact fractions, printed as fractions and as decimals from the script.
- **Wavelengths** in nm (the registry stores Å); compare vacuum with vacuum (ASD prints air above 200 nm).

**Overlap with Chapters 0–12 to avoid.** Cite Chapters 0–12 with `\ref`; their labels are final.

- **0.1** (`sec-ch00-units`): the electronvolt; checking units of a result (cite once for the units of the repulsion
  integral).
- **0.2** (`sec-ch00-calculus`): integrals as sums of small contributions ("an integral is the area that adds up small
  contributions"): your Math note 1 extends this to two electrons in words and cites 0.2 and 14.2.
- **0.3** (`sec-ch00-estimates`): estimates with a stated condition; percent errors of an approximation (Figure 0.4
  `fig-ch00-est-pressure` reports "the straight line falls #% below the exponential"): your Math note 2 defines a percent
  deviation from experiment; cite 0.3 for the idea of judging an approximation by its error, and do not re-teach it.

**Key ideas you build on, verbatim:**

- 0.3 (`sec-ch00-estimates`): "An approximation stated with its condition is a result, and a few defensible round numbers
  often fix the size of an answer before any exact calculation."
- 0.2 (`sec-ch00-calculus`): "An exponential describes an amount that falls by equal fractions in equal times, a
  derivative is the slope that gives a rate, and an integral is the area that adds up small contributions."
- Chapters 13–18.1 have no Key ideas yet. What they will establish, from the outline: 17.1, hydrogen-like energies with
  *Z*<sup>2</sup> and *E*<sub>h</sub>; 17.2, radial distributions and the 2s inner maximum; 18.1, the variation principle and
  first-order perturbation theory.

**After this section (forward links).** 18.3 uses penetration to explain the filling order and the 2s–2p order in
lithium and boron; 18.4 treats helium's excited states. At most one forward pointer. You **deliver** 18.1's pointer.

## 3. Prerequisites the reader brings

General chemistry: helium's two electrons in 1s with opposite spins; "shielding" and "effective nuclear charge" as words,
often with the rule of thumb that each inner electron cancels one proton (the misconception); ionization energies.
Calculus: derivatives and minima (Chapter 0, 18.1's Math note). Chapters 17–18.1 (parallel): hydrogen-like energies and
orbitals, *E*<sub>h</sub>, radial distributions, spin, the variation principle, first-order perturbation theory.

## 4. Notation (`spec/notation.md`)

**Listed:** ***e*, *ε*<sub>0</sub>, *m*<sub>e</sub>, *a*<sub>0</sub>, *ħ*, *h*, *c*** (§2); ***ψ*, *Ĥ*, *E*, *n*, *l*, *Z*** (§5); upright d, e.

**Not in notation.md; use these forms and list them in your note** (the Chapter 18 writers use the same forms where they
overlap; the chapter reader collects one batch for `spec/notation.md` §9; Decision 9 names *Z*<sub>eff</sub>):

- ***Z*<sub>eff</sub>** (`Z_\mathrm{eff}`), the effective nuclear charge (Decision 9).
- ***r*<sub>1</sub>, *r*<sub>2</sub>, *r*<sub>12</sub>** (propose): the distances of electrons 1 and 2 from the nucleus and from each other,
  *r*<sub>12</sub> = |**r**<sub>1</sub> − **r**<sub>2</sub>|; **∇**<sub>1</sub><sup>2</sup>, **∇**<sub>2</sub><sup>2</sup> for the kinetic-energy operators of each electron (as
  17.1 writes ∇<sup>2</sup>), or write the kinetic energy as *T̂*<sub>1</sub> + *T̂*<sub>2</sub> in words if 17.1 avoids ∇<sup>2</sup>.
- **Wavefunctions:** the two-electron function ***ψ*(1, 2)** (lowercase; **never *Ψ***, which notation §5 reserves for the
  time-dependent wavefunction), orbitals ***ψ*<sub>1s</sub>(1)**, ***ψ*<sub>1s</sub>(2)** (the subshell label upright; propose). **Never *φ*
  for an orbital** (the azimuthal angle). 18.3 uses the same forms and adds the spin functions.
- ***ψ*<sub>trial</sub>, *E*<sub>trial</sub>, *E*<sup>(0)</sup>, *E*<sup>(1)</sup>, *Ĥ*<sup>(0)</sup>, *Ĥ*<sup>(1)</sup>** as 18.1 writes them (superscripts in
  parentheses); *E*<sub>exp</sub> for the measured energy (propose, upright "exp"), or "the measured energy" in words.
- ***E*<sub>h</sub>, *a*<sub>0</sub>** as 17.1 defines them; *e*<sup>2</sup>/(4π*ε*<sub>0</sub>*a*<sub>0</sub>) = *E*<sub>h</sub>.
- **Ionization energies:** write "the first ionization energy" and "the second ionization energy" in words; if a symbol
  is unavoidable, propose *I*<sub>1</sub>, *I*<sub>2</sub> in your note (*I* is the moment of inertia in 16.x, another section). Do not write
  "IE" in display math.

**Collisions:**

- **No *J*, no *K*:** the repulsion integral is often called the Coulomb integral *J*; do not use *J* (the total angular
  momentum quantum number of 18.4, the rotational quantum number of Part IV, the flux of 12.1) or *K* (equilibrium constant);
  write ⟨*e*<sup>2</sup>/4π*ε*<sub>0</sub>*r*<sub>12</sub>⟩ or "the average repulsion energy".
- ***Ψ*:** time-dependent only (not here).
- ***S*:** not used (18.4's total spin, 19.2's overlap).
- ***α*, *β*:** not used (18.3's spin functions; 18.1's Gaussian exponent).
- **Z:** atomic number; the compression factor is Part I.
- ***μ*:** not needed (the finite-mass factor is computed in the script and given as a number in one sentence; if you
  write the reduced mass, use 17.1's *μ*).
- **° only for standard states;** none here.

**Terms** (`\term` once each): orbital approximation, effective nuclear charge, shielding (or screening, named once),
penetration. Optional: electron repulsion (no term needed), percent deviation (no term). Do not `\term` variation
principle, perturbation theory, trial function (18.1), ionization energy (17.1), radial distribution function (17.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 17 and 18 values are in the registry (merged 2026-11-14). Read **in full** `work/ch17/registry_values.md` (it
covers Chapters 17 and 18) and its numbers check `work/ch17/flags_registry.json` (complete: 0 errors, 3 should-fix, 9
suggestions; every finding concerns every section; read it again before you finalize any number, decide in your script
how to handle each finding that touches you, and say so in your note). **Yours:**

- **N3 (should-fix): the source of the lithium levels.** ASD's own Li I page names an unpublished level list prepared
  for line classifications (Kelly 1987) and warns that the data are not critically evaluated by NIST; the registry's
  "Moore 1949" attribution is unconfirmed. The values match ASD and are adequate for the penetration argument
  (uncertainty 0.10 cm⁻¹). Print no more than four figures of any lithium level and say nothing about its source in the
  text.
- **N6 (suggestion): helium conditions.** The He I levels refer to helium-4, and ASD's uncertainties are relative to the
  ionization limit; the He I levels are bracketed (semi-empirical, Drake's calculations). You need only the ionization
  energies, not the levels (18.4 uses the levels).
- **N5 (suggestion):** the He II ionization energy is an evaluated theoretical value (NIST's hydrogen-like database),
  not a direct measurement. The first ionization energy of helium is measured (Kandula et al. 2010, as ASD cites). "The
  measured total energy" is fine for their sum; if you discuss precision, say "measured and evaluated".

Your keys:

- **Helium:** `atomic_data.ionization_energies_asd`, rows He I (24.587389011 eV) and He II (54.4177655282 eV). Registry
  check: the total ground-state energy *E* = −(IE<sub>1</sub> + IE<sub>2</sub>) = −79.0052 eV = −2.90339 *E*<sub>h</sub>.
- **Estimates** (registry check, confirmed by the numbers check; your script recomputes them): no repulsion, −*Z*<sup>2</sup>*E*<sub>h</sub>
  = −4 *E*<sub>h</sub> = −108.85 eV, 37.8 percent too low; first-order perturbation, −4 + 5/4 = −2.75 *E*<sub>h</sub> = −74.83 eV,
  5.28 percent above experiment; variation with *Z*<sub>eff</sub> = 27/16 = 1.6875, −(27/16)<sup>2</sup> = −2.84766 *E*<sub>h</sub> = −77.49 eV,
  1.92 percent above. The finite nuclear mass (factor 0.999863) is ignored, as the text says once.
- **Lithium-like and helium-like ions for Your turn and Practice items:** `atomic_data.ionization_energies_asd`, rows Li I
  (5.391714996 eV), Li II (75.640097 eV), Li III (122.45435913 eV). Orchestrator check: the two-electron ion Li<sup>+</sup> has
  *E*<sub>exp</sub> = −(IE(Li II) + IE(Li III)) = −7.27984 *E*<sub>h</sub>; variation with *Z*<sub>eff</sub> = 3 − 5/16 = 2.6875 gives
  −7.22266 *E*<sub>h</sub>, 0.79 percent above; first order gives −7.125 *E*<sub>h</sub>. The deviation shrinks as *Z* grows, because the
  repulsion grows as *Z* and the attraction as *Z*<sup>2</sup>. For H<sup>−</sup> (*Z* = 1) the same trial function gives −(11/16)<sup>2</sup> =
  −0.47266 *E*<sub>h</sub>, above −0.5 *E*<sub>h</sub> (a hydrogen atom and a distant electron), so this trial function fails to bind
  H<sup>−</sup>; yet H<sup>−</sup> is bound: `species.H.electron_affinity_cccbdb` (0.754 eV, from the Chapter 19 registry). Good for a
  Challenge on what an upper bound can and cannot prove.
- **Lithium levels, for shielding and penetration:** `species.Li.energy_levels_asd` (2s ground; 2p<sub>1/2</sub> 14,903.66 cm⁻¹;
  3s, 3p, 3d; limit 43,487.11 cm⁻¹). Registry check: 2p − 2s = 14,903.66 cm⁻¹ = 1.848 eV, while in hydrogen 2s and 2p have
  the same energy (17.1, apart from the fine structure of 17.3); effective quantum numbers *n*\* = (*R*<sub>∞</sub>/*T*)<sup>1/2</sup>,
  with *T* the binding wavenumber: 2s 1.589, 2p 1.959, 3s 2.596, 3p 2.956, 3d 2.999 (quantum defects 0.41, 0.04, 0.40, 0.04,
  0.00). Orchestrator check: from the hydrogen-like formula IE = *Z*<sub>eff</sub><sup>2</sup>*hcR*<sub>∞</sub>/*n*<sup>2</sup>, lithium's 2s electron
  feels *Z*<sub>eff</sub> = 1.26 and its 2p electron 1.02 (binding energy 5.392 − 1.848 = 3.544 eV). Choose one of the two
  descriptions (effective charge, or effective quantum number) for the text; the other may go to a Practice item. The 3d
  electron of lithium is hydrogen-like (*n*\* = 2.999): a striking confirmation that a non-penetrating electron sees a net
  charge of +1.
- **Constants:** `constants.E_h`, `a_0`, `R_inf`, `m_e`, `m_alpha` (for the 0.999863 factor), and the existing `h`, `c`, `e`,
  `epsilon_0`.

**Missing.** No tabulated effective nuclear charges (Clementi and Raimondi 1963 is not open; not stored): use only the
charges computed here; never quote "Slater's rules" values or other tabulated *Z*<sub>eff</sub>. No accurate theoretical helium
energy beyond experiment (Hylleraas-type results are not stored): do not quote "the exact nonrelativistic energy". No
history entries (Hylleraas, Unsöld, Kellner): no names. No sodium or potassium levels beyond those stored for 17.3 and
18.3 (sodium's 3s, 3p, 4s, 3d, 4p are stored under `species.Na.energy_levels_asd`; 17.3 uses them for the D lines; you may
use sodium's 3d as a second hydrogen-like example only if it adds something lithium does not). A value you need that is
not there is proposed in your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s182-…}` from `compute/ch18/ch18_02.py`.
Values other sections print (17.1's *E*<sub>h</sub>, 18.1's minima) are recomputed in your own script, never read from their
`\val` keys. In matplotlib labels write ° and * as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **Integrals over the coordinates of two electrons, in words**, at the repulsion integral: the average of
   *e*<sup>2</sup>/(4π*ε*<sub>0</sub>*r*<sub>12</sub>) weights every pair of positions, one for each electron, by the probability of finding
   electron 1 at the first and electron 2 at the second, |*ψ*<sub>1s</sub>(1)|<sup>2</sup>|*ψ*<sub>1s</sub>(2)|<sup>2</sup>, and adds up all pairs: an
   integral over six coordinates, three per electron (cite 14.2 and 0.2 for the one-particle version). The result for two 1s
   electrons is (5/8)*ZE*<sub>h</sub>, stated; the evaluation is a standard calculation not shown. One to four sentences.
2. **Percent deviation from experiment**, at the first comparison: 100 × (*E*<sub>calc</sub> − *E*<sub>exp</sub>)/|*E*<sub>exp</sub>|, with the
   sign telling whether the estimate lies above (positive, less bound) or below (negative) the measured energy; with
   negative energies say once which way "above" goes. One to three sentences; cite 0.3 for judging an approximation by its
   error.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text
(`spec/voice_textbook.md` §6.5). The minimization in the Worked example uses 18.1's Math note (cite; do not explain
minimizing again).

## 7. References to imitate for form, not content

`book/src/ch01_03.tex` and `book/src/ch01_04.tex` (a model compared with measurement, the size of the error stated and
explained), `book/src/ch00_03.tex` (approximations with conditions), `book/src/ch02_03.tex` (a table of measured and model
values), their practice and solution files, and `book/compute/ch01/ch01_04.py` (compute script). The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–12. Do not borrow the voice sample's
cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch18_02.tex` | replace the placeholder; starts `\section{Two electrons: estimating the energy of helium}\label{sec-ch18-helium}` (numbers as 18.2) |
| `SB/src/ch18_02_practice.tex` | `\practicegroup{sec-ch18-helium}`, then `\practiceitem{prc-ch18-hel-…}{…}` and `\challengeitem{chl-ch18-hel-…}{…}` |
| `SB/src/ch18_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch18/ch18_02.py` | every number; writes `SB/compute/out/ch18_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch18_02_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch18/18-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P18.n and C18.n); the record of the macros,
file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is authoritative). In your prose call
them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `hel-`: `eq-ch18-hel-…`, `fig-ch18-hel-…`, `tab-ch18-hel-…`, `ex-ch18-hel-…`,
`der-ch18-hel-…`, `prc-ch18-hel-…`, `chl-ch18-hel-…`. `\val` keys start with `s182-`. Cross-reference a Practice item or
Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch18.tex`, the placeholders of
other sections, the opener, Chapters 0–17, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`), the build scripts or `src/short_refs.tex`; if you need a new command, ask in your note.
The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`, no code listings.
Name in your note where an interactive would go (a candidate: a slider for *Z*<sub>eff</sub> that moves a point along the
variational energy curve, with the measured energy as a line and the 1s radial distribution redrawn for each value;
static equivalent: Figure 1).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. The short book builds in
under a minute (print) and about two minutes (HTML). Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s182/html/index.html` in the browser pane (your own tab, `tabs_create`, and pass its tabId
to every call; other agents use the pane at the same time), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch18\.S2|Ch18|Ch18\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary and practice
pages, the solutions and the index); read `window.__axeResult` when it is done, and remove `axe.min.js` afterward
(`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing
answers, start it, and never stop a server you did not start. Two front-matter pages (index.html, Chx1.html) are known to
be wider than 320 px; that is not yours. Run `python -I tools/column_gaps.py sandboxes/s182/book_print.pdf --pages a-b` from
ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text height short because
of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s182/src/ch18_02.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words). Run Python as
`python -I`; write LaTeX and scripts with the Write and Edit tools. Wide displays: **helium's Hamiltonian is the widest
display of the section** (five terms; set it as three `align` lines: kinetic energies, attractions, repulsion), the
variational energy with its three terms, and any line with numbers and units; check the 320 px reflow. Any table (for
example the estimates against experiment: method, *E*/*E*<sub>h</sub>, *E*/eV, deviation/%) needs a marked header row, at most
five or six columns and quantity-calculus headings; check that its numeric cells right-align in HTML and that negative
values carry a true minus sign. Check that MathML reads *r*<sub>12</sub>, *Z*<sub>eff</sub>, *E*<sub>h</sub>, ∇<sub>1</sub><sup>2</sup> and the fraction 5/16
sensibly. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this order:

- **One term that will not separate: helium's Hamiltonian, as text.** After the entry, the Hamiltonian
  (`eq-ch18-hel-hamiltonian`): two kinetic energies, two attractions to a nucleus of charge 2*e*, one repulsion
  *e*<sup>2</sup>/(4π*ε*<sub>0</sub>*r*<sub>12</sub>); nucleus fixed (say once that its motion changes the energy by about 0.01 percent,
  script). Without the last term the problem separates into two hydrogen-like problems (15.2's separation of variables,
  cite); with it, no exact solution in closed form exists (hedged: "no solution in closed form is known"). The measured
  total energy, −(IE<sub>1</sub> + IE<sub>2</sub>) (both stored), as the target: −79.01 eV, −2.903 *E*<sub>h</sub> (script), with one sentence on
  why the sum of the two ionization energies is the total energy (remove one electron, then the other).
- **Each electron in its own orbital: the orbital approximation and the first estimate, as text.** *ψ*(1, 2) =
  *ψ*<sub>1s</sub>(1)*ψ*<sub>1s</sub>(2) (`eq-ch18-hel-orbital`), exact without the repulsion; then *E* = 2 × (−*Z*<sup>2</sup>*E*<sub>h</sub>/2) = −4 *E*<sub>h</sub>,
  −108.85 eV, 37.8 percent too low (Math note 2 here). Meaning: the repulsion is worth about 30 eV, far from small, so the
  two methods of 18.1 are tested where it hurts.
- **Repulsion as a perturbation, as text with Math note 1.** First-order energy: the unperturbed −4 *E*<sub>h</sub> plus the
  average repulsion (5/8)*ZE*<sub>h</sub> = 1.25 *E*<sub>h</sub> (`eq-ch18-hel-repulsion`), giving −2.75 *E*<sub>h</sub>, 5.3 percent above
  experiment (script). Meaning: a "small" term of 34 eV gives a fair estimate, because first order is the energy of the
  unperturbed function in the full Hamiltonian, which 18.1's variation principle guarantees to lie above the truth (one
  clause: here the two methods meet).
- a **Worked example** (`ex-ch18-hel-zeff`): "What nuclear charge does each electron in helium seem to feel?" Trial
  function: the orbital product with the charge in each orbital replaced by an adjustable *Z*<sub>eff</sub> (the true *Z* = 2
  stays in the Hamiltonian; say this plainly, it is where students lose the thread). The three averages stated as
  functions of *Z*<sub>eff</sub> (kinetic *Z*<sub>eff</sub><sup>2</sup>*E*<sub>h</sub>, attraction −2*ZZ*<sub>eff</sub>*E*<sub>h</sub>, repulsion
  (5/8)*Z*<sub>eff</sub>*E*<sub>h</sub>), the sum (`eq-ch18-hel-energy`), the minimum (18.1's Math note, cite) at *Z*<sub>eff</sub> = *Z* −
  5/16 = 27/16 (`eq-ch18-hel-zeff`), *E* = −(27/16)<sup>2</sup>*E*<sub>h</sub> = −2.848 *E*<sub>h</sub>, −77.49 eV, 1.9 percent above
  experiment. What the student would ask: why does a smaller charge give a lower energy, when a bigger charge binds more?
  (The smaller charge spreads the orbitals and reduces the repulsion more than it costs in attraction.) Your turn: the same
  for the two-electron ion Li<sup>+</sup> (answer in brackets: *Z*<sub>eff</sub> = 2.6875, *E* = −7.223 *E*<sub>h</sub>, 0.79 percent above the
  measured −7.280 *E*<sub>h</sub>; script).
- **What the effective charge means, as text with Figure 1.** Each electron, on average, screens 5/16 of a proton's charge
  from the other (in this model; hedged); the remaining 1.9 percent reflects that the two electrons avoid each other
  more than one shared orbital allows (§2; hedged). Figure 1 sets the four energies against experiment. Limiting case: as *Z*
  grows (He, Li<sup>+</sup>, and onward) the screening stays 5/16 but matters less, so the percent deviation falls (script
  numbers for He and Li<sup>+</sup>).
- a **Common misconception** worded as the wrong idea, with the opener assigned to this section ("Some students …"; 18.1
  uses "It is tempting to think that …", 18.3 "A common reading of … is …", 18.4 a fourth form): "Some students take the
  effective nuclear charge to be the nuclear charge minus the number of inner electrons, as if each inner electron cancelled
  exactly one proton." Reply with numbers: helium's 1.69 (not 1 or 2), lithium's 2s at 1.26 and 2p at 1.02 (script, from the
  ionization energy and the 2p level), so screening is partial and depends on how much time the outer electron spends
  inside the inner ones. "Not X but rather Y" if it reads naturally.
- **Inner electrons and outer ones: shielding and penetration in lithium, as text with Figure 2.** In hydrogen 2s and 2p have
  the same energy (17.1); in lithium 2p lies 1.85 eV above 2s (script). Picture: the 2s radial distribution has an inner
  maximum inside the 1s<sup>2</sup> core (17.2's inner lobe, cite), where the electron feels nearly the full nuclear charge,
  while 2p has none (its probability near the nucleus grows as *r*<sup>4</sup>, 17.2); so 2s penetrates the core and is bound more
  tightly. Numbers: *Z*<sub>eff</sub> (or *n*\*) for 2s, 2p, 3d (script), with 3d almost exactly hydrogen-like. Meaning: in a
  many-electron atom the energy of an orbital depends on *l* as well as *n*, and for a given *n* it rises s < p < d, which is
  the reason behind the filling order (one clause; 18.3 owns the order itself).

Box count: Worked example, Common misconception, plus two Math notes; no two of a type adjacent. A third box is optional: a
Quick example (the first-order number in three lines) only if the text gets crowded. No In practice and no A look back (no
sourced history).

Figures (two):

1. **Each refinement moves toward experiment, and the variational one stays above it** (`fig-ch18-hel-ladder`): a
   vertical energy axis in *E*<sub>h</sub> (with eV on a second axis if it stays legible) with four short horizontal lines,
   labeled on the plot: no repulsion (−4), first order (−2.75), variation with *Z*<sub>eff</sub> (−2.848), measured (−2.903);
   or, if clearer, the variational energy against *Z*<sub>eff</sub> (1.0 to 2.2) with its minimum marked and the measured energy
   as a horizontal line. One message per panel; not a bar chart, and no bars joining two estimates (house rule for simple
   figures). Computed and measured values said so in the caption.
2. **The 2s electron reaches inside the core, the 2p electron does not** (`fig-ch18-hel-penetration`): radial distributions
   against *r*/*a*<sub>0</sub> (0 to about 12) of a 1s<sup>2</sup> core and of 2s and 2p outer orbitals, computed from hydrogen-like
   functions with stated charges (for example *Z* − 5/16 for the core, as in helium-like lithium, and one common value for
   the outer two, chosen so that the comparison is fair; say "a model with stated charges" in the caption). Message: only
   the 2s curve has a maximum inside the core. Do not plot a "real lithium orbital" (none is computed here). Brand colors
   with distinct dash patterns; labels on the curves; the core shaded lightly.

Each figure with caption (finding first; "computed from hydrogen-like functions" or "measured"), alt text and long
description through `\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it really
helps), for example: helium's measured total energy in eV, *E*<sub>h</sub> and kJ mol⁻¹ from the two stored ionization energies
(cite `eq-ch00-uni-photon` for the molar step, or 0.1's *N*<sub>A</sub> factor); the first-order energy of Li<sup>+</sup> and its
percent deviation (Math skill: percent deviation with negative energies); the effective quantum numbers of lithium's 3s,
3p and 3d from the stored levels, and what they say about penetration; *Z*<sub>eff</sub> of sodium's 3s electron from the
stored ionization energy (5.139 eV, *n* = 3), compared with lithium's 2s (about 1.84 against 1.26, orchestrator check),
with one hedged sentence on why both exceed 1 and sodium's more (its 3s penetrates a larger core); the average repulsion energy in helium in eV and as a fraction of the total; how much of the error of the
first-order estimate the variation removes (a ratio of deviations). Challenges 1–3, for example: the H<sup>−</sup> ion with the
same trial function, showing that it predicts no binding, set against the measured electron affinity of hydrogen (0.754
eV, stored in Chapter 19's registry entries), and what an upper bound can and cannot prove (Math skill: the direction of an
inequality); derive *E*(*Z*<sub>eff</sub>) from the three stated averages and show the minimum at *Z* − 5/16 for any *Z*; the
ionization energy of helium predicted by the variational estimate minus the He<sup>+</sup> energy, against the measured
24.59 eV, and why its percent error is much larger than the 1.9 percent of the total. Each with a full worked solution whose
numbers come from the compute script. Vary contexts (ions in plasmas or stars in words only, the laboratory, the periodic
table). Avoid excited states of helium (18.4), the Pauli principle and determinants (18.3), and Hartree–Fock (Chapter 20).

**Orchestrator notes (2026-11-14).** Common misconception boxes open with "Some students …", never "Many students …", or
another opener ("It is tempting to think that …", "A common reading of … is …"), varied within the chapter
(`spec/style_guide.md` §9); the four Chapter 18 boxes are assigned different openers. Keep the main clause of a sentence
together: long insertions between subject and verb or verb and object go after the main clause (`spec/style_guide.md` §3,
2026-11-14), without overcorrecting into monotonous short sentences. Forward pointers: at most one per section, delivered
by its target.

## 11. Storyline (proposal; the writer may improve it)

- **Question:** How well can we estimate the energy of the simplest atom with two electrons, and what does the result tell
  us about electrons in all larger atoms?
- **Answer:** The repulsion term keeps helium from separating; with each electron in its own orbital, first-order
  perturbation gives −2.75 *E*<sub>h</sub> (5.3 percent above the measured −2.903 *E*<sub>h</sub>) and the variation principle with an
  effective nuclear charge gives −2.848 *E*<sub>h</sub> (1.9 percent above) at *Z*<sub>eff</sub> = 27/16: each electron screens part of
  the nucleus from the other. The same screening, partial and dependent on how far an orbital penetrates the inner
  electrons, puts lithium's 2s below its 2p.
- **Steps** (one per subsection):
  1. One term that will not separate: the Hamiltonian, the repulsion, the measured target.
  2. Each electron in its own orbital: the orbital approximation, and the 38 percent miss without repulsion.
  3. Repulsion as a perturbation: first order, 5.3 percent.
  4. Letting each electron see less than two protons: variation with *Z*<sub>eff</sub> (Worked example, the main result), its
     meaning and the misconception.
  5. Inner electrons and outer ones: shielding and penetration in lithium.
- **Entry (a striking number):** helium's two electrons are bound by 79.0 eV in all (script, from the two ionization
  energies); treat them as if they did not repel each other and the estimate is 108.8 eV, 38 percent too much, so the
  repulsion between two electrons is worth about a third of everything that holds the atom together. The first page should
  say that the section repairs that estimate twice, with the two methods of Section 18.1. The other Chapter 18 entries are
  the result itself (18.1), a puzzle (18.3: lithium's third electron) and a laboratory observation (18.4: carbon's five
  levels); do not open with any of them.

## 12. What the book already has (from `work/book_map.md`, Chapters 0–12)

Cite; do not re-teach; do not reuse an example.

- **The electronvolt and molar conversion** (`sec-ch00-units`, `eq-ch00-uni-photon`).
- **Integrals as sums** (`sec-ch00-calculus`; 1.2's Math notes on ∫*f*(*v*)d*v* and probability densities, `sec-ch01-speeds`):
  the one-particle versions of your Math note 1.
- **Judging an approximation by its error** (`sec-ch00-estimates`, Figure 0.4 `fig-ch00-est-pressure`, the misconception "A
  common reading of an approximation is that it is an error"): cite for Math note 2's attitude.
- **A model against measurement** (`sec-ch01-real`, `sec-ch01-vdw`: the van der Waals model against critical data, Table 1.4
  `tab-ch01-vdw-critical` "Measured critical compression factors lie well below the van der Waals value"): the book's habit of
  stating how far a model misses and why; imitate the habit, not the content.
- **Molecules and data sets already used:** helium appears in Chapters 1, 2 and 4 as a gas (critical point, Joule–Thomson
  inversion, entropy), never as an atom with electrons; no earlier section uses ionization energies. Chapter 17 (parallel)
  uses He<sup>+</sup>, Li<sup>2+</sup>, Be<sup>3+</sup> ionization energies for *Z*<sup>2</sup> scaling (17.1): you use He I, He II, Li I, Li II,
  Li III and the lithium levels; do not repeat 17.1's *Z*<sup>2</sup> comparison.
- Nothing in Chapters 0–12 teaches quantum ideas beyond the plain words of `spec/style_guide.md` §1.
