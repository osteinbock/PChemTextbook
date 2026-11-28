# Section packet: 18.3 The Pauli principle and the order of filling

Chapters 17–18 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You work only
in your sandbox `sandboxes/s183/` (called SB below), a short book prepared by the orchestrator with
`tools/make_sandbox.py 18.3 --short III` (`work/short_sandbox_2026-11-14.md`): it builds the front matter and
Part III only, in under a minute (print) and about two minutes (HTML). References into Chapters 0–12 print the
right numbers as plain text without links; read those chapters in `book/src`. All other Part III sections,
including 18.1, 18.2 and 18.4, are heading-only placeholders while they are written in parallel: cite them only by
their section labels, never their equations, figures or `\val` keys. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win. Part III
belongs to semester 2.

## 1. Assignment

- **Section:** 18.3 *The Pauli principle and the order of filling*, Chapter 18 *Electron configurations and the
  periodic table*, the third of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840), including
  boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for the target itself.
  A fair split: about 450 words on indistinguishable electrons and antisymmetry; 750 on the Slater determinant, with the
  Math note and the Worked example; 400 on the Pauli principle as a consequence and on exchange, qualitatively; 600 on
  the building-up principle, the order of the subshells and the exceptions Cr and Cu; 250 on the misconception; 650 on
  the trends in ionization energy and size, with Figure 1 and a short table; 100 on relativistic effects in heavy atoms
  (one or two sentences, outline).
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 18.3 | The Pauli principle and the order of filling | 4 | Indistinguishable electrons and antisymmetric wavefunctions; the Pauli exclusion principle; the two-electron Slater determinant; the building-up principle and its exceptions (Cr, Cu); periodic trends in ionization energy and atomic radius, with numbers; for heavy atoms, one or two sentences on relativistic effects: inner electrons move at a sizable fraction of the speed of light, the s orbitals contract, and this explains the color of gold and the low melting point of mercury (relativistic effects appear nowhere else in the book); exchange as a consequence of antisymmetry, qualitatively | The 2 × 2 determinant; swapping two rows changes the sign |

  The title was renamed by the title check (it was "The Pauli principle and the building-up of atoms", close to Atkins
  8B "The building-up principle"). Avoid these subsection headings (Atkins 8B, Engel & Reid 10, McQuarrie & Simon 8,
  from memory, not from a checked contents page; the style checker checks): "The building-up principle" alone, "The
  Pauli exclusion principle" alone, "The Pauli principle", "Periodicity of atomic properties", "Slater Determinants",
  "The Aufbau principle", "Atomic radii", "Ionization energies and electron affinities". Standard names ("the Pauli
  principle", "the Slater determinant", "the building-up principle") are acceptable in prose and, joined with our own
  words, in headings (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better ("Swapping two
  electrons", "No two electrons in one state", "Filling the subshells", "Where the pattern bends", "Ionization energies
  and sizes across the table").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch18_opener.tex` is the orchestrator's, do
  not edit it): "the periodic table, written down from chemical behavior decades before the electron was known, follows
  from two quantum rules: electrons repel each other, and no two can share a state." Your section is the second rule and
  the payoff: the table's shape. **No `history` entry supports the opener's dates** (the periodic table of 1869, the
  electron of 1897) or any statement about Mendeleev or Pauli: name no one and give no date, unless you add a checked
  `history` entry first.

## 2. Neighbors

**Who owns what in Chapter 18 and the chapters it builds on.** Chapters 13–17 and the other three sections of
Chapter 18 are written at the same time. In SB they are placeholders, so cite them only as
`Section~\ref{sec-ch18-...}` and so on (labels below), never their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| The Born interpretation, |*ψ*|<sup>2</sup> as a probability density (`sec-ch14-born`); operators, superpositions (`sec-ch14-operators`) | 14.2–14.3 |
| The hydrogen-like energies, *a*<sub>0</sub>, *E*<sub>h</sub>, ionization energy (`sec-ch17-hydrogen`) | 17.1 |
| *n*, *l*, *m*<sub>*l*</sub>, allowed values, *n*<sup>2</sup> orbitals per shell, subshell letters, radial distributions, sizes ∝ *n*<sup>2</sup>/*Z* (`sec-ch17-orbitals`) | 17.2 |
| **Spin *s* = 1/2, *m*<sub>*s*</sub> = ±1/2**, the Bohr magneton, spin–orbit coupling, the fine-structure constant *α* (`sec-ch17-spin`) | 17.3 |
| The variation principle, perturbation theory (`sec-ch18-approx`) | 18.1 |
| **Helium in the orbital approximation, *ψ*(1, 2) = *ψ*<sub>1s</sub>(1)*ψ*<sub>1s</sub>(2), "two electrons with opposite spins" in plain words (pointer to 18.3, which you deliver); *Z*<sub>eff</sub> = 27/16; shielding and penetration in lithium (2s below 2p by 1.85 eV; *Z*<sub>eff</sub> 1.26 and 1.02; 3d hydrogen-like)** (`sec-ch18-helium`) | 18.2 |
| **Indistinguishable electrons; antisymmetry; spin functions *α* and *β*; spin–orbitals; the 2 × 2 determinant (Math note); the Slater determinant of helium 1s<sup>2</sup> (Worked example); the Pauli principle as its consequence; exchange, qualitatively (parallel spins avoid each other); the building-up principle and the order of the subshells (from 18.2's penetration); Cr and Cu; general chemistry's "Hund's rule" for filling, in a clause; trends in ionization energy (H–Kr) and size (half bond lengths); relativistic effects in heavy atoms, one or two sentences** | **18.3** |
| Russell–Saunders coupling, term symbols, **Hund's rules stated with terms**, singlet and triplet helium with numbers, selection rules, atomic spectrometry (`sec-ch18-terms`) | 18.4 |
| Electronegativity and electron affinities in bonds (Section 19.4); Slater determinants in Hartree–Fock (Section 20.3) | Chapters 19–20 |

So in this section: cite 17.3 for spin and its two values (do not re-teach spin); cite 18.2 for the orbital approximation
of helium and deliver its pointer (here is why two electrons, and only two, fit in 1s); cite 18.2 for penetration when you
explain why 2s fills before 2p and 4s before 3d (one sentence each; do not re-derive *Z*<sub>eff</sub> or re-plot
penetration); cite 17.2 for the labels. Exchange stays qualitative (outline): no exchange integral, no symbol *K*, no
singlet–triplet numbers (those are 18.4's). Hund's rules are 18.4's: when you fill nitrogen's 2p orbitals, say in a clause
that electrons spread over separate orbitals with parallel spins first, "as general chemistry's Hund's rule says and
Section 18.4 explains with term symbols" (this may be your one forward pointer; then use no other). Relativistic effects
appear nowhere else in the book: keep them to one or two sentences (§10), placed where the trends reach the sixth period.

Number these equations (suggested labels; later sections may cite them): the antisymmetry condition *ψ*(2, 1) = −*ψ*(1, 2)
(`eq-ch18-pau-anti`), the Slater determinant of two electrons (`eq-ch18-pau-slater`), and helium's ground state written
as a space part times a spin part (`eq-ch18-pau-helium`). Section 18.4 will cite `eq-ch18-pau-anti` for the singlet and
triplet spin functions; Chapter 20 may cite `eq-ch18-pau-slater`.

**One set of rules for Chapter 18** (all four packets carry them):

- **Energies.** Model calculations in units of the model's natural energy (*E*<sub>1</sub> of a box, *ħω* of an oscillator,
  *E*<sub>h</sub> for atoms), with eV beside them where an atom is compared with experiment; **ionization energies in eV as
  stored** (to two or three decimals in the text; ASD stores up to twelve figures: print what the comparison needs);
  atomic levels in cm⁻¹ and eV (18.4). Conversions in the script, never by a typed factor.
- **Model against experiment.** 18.1 compares approximate results with exact model solutions; 18.2 with measured energies
  as percent deviations; 18.3 and 18.4 use measured ionization energies and levels, and say "measured".
- **Configurations** typeset as 1s<sup>2</sup>2s<sup>1</sup> or [Ar]3d<sup>5</sup>4s<sup>1</sup> with upright letters (the registry prints "1s2.2s"
  and "[Ar].3d5.4s"; convert, consistently, and decide once whether to write the superscript 1; 18.2 and 18.4 use the same
  choice: say yours in the note).
- **Sizes** in pm (the registry stores Å: convert), never Å in the text.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs.

**Overlap with Chapters 0–12 to avoid.** Cite Chapters 0–12 with `\ref`; their labels are final.

- **4.1** (`sec-ch04-spontaneous`): **indistinguishable molecules and the counting of arrangements** (the binomial
  coefficient `eq-ch04-spo-binom` divides out "the order of the molecules within the left group"); you may cite it in a
  clause when you say that swapping two identical particles cannot produce a new observable state. Do not re-teach
  counting (18.4 counts microstates with 4.1's formula).
- **3.2** (`sec-ch03-formation`): free atoms in Table 3.2 (`tab-ch03-frm-table`) with formation enthalpies; not needed.
- **6.4** (`sec-ch06-surfaces`) lists mercury's surface tension with "metallic bonding" (Table 6.x): unrelated to the
  relativistic sentence; do not tie them together.
- **1.1** (`sec-ch01-ideal`) and **6.4** use mercury as a liquid (barometer, capillary depression): you may say "mercury,
  the liquid of Section 1.1's barometer" in a clause if it helps, but nothing more.

**Key ideas you build on, verbatim:**

- 4.1 (`sec-ch04-spontaneous`): "A change runs by itself when it raises the total entropy of system and surroundings;
  entropy, $S=k_\mathrm{B}\ln W$, counts the microstates over which matter and energy can spread." (Only for counting
  indistinguishable particles, if you cite it.)
- Chapters 13–18.2 have no Key ideas yet. What they will establish, from the outline: 17.2, the labels and *n*<sup>2</sup>; 17.3,
  spin with *m*<sub>*s*</sub> = ±1/2; 18.2, the orbital approximation, *Z*<sub>eff</sub>, shielding and penetration (lithium's 2s below
  2p).

**After this section (forward links).** 18.4 uses antisymmetry for the singlet and triplet spin functions and turns the
filling of 2p into term symbols. At most one forward pointer (above). You **deliver** 18.2's pointer.

## 3. Prerequisites the reader brings

General chemistry: electron configurations and the filling order (often as a diagonal mnemonic), "Hund's rule", the
periodic table's blocks, the trends in ionization energy and atomic radius as rules (often with exceptions memorized);
the exceptions Cr and Cu as facts. Algebra: none beyond a product of two terms. Chapters 17–18.2 (parallel): orbital labels,
spin, the orbital approximation of helium, *Z*<sub>eff</sub>, penetration.

## 4. Notation (`spec/notation.md`)

**Listed:** ***ψ*, *E*, *n*, *l*, *m*<sub>*l*</sub>, *s*, *m*<sub>*s*</sub>, *Z*** (§5); ***c*, *e*** (§2); upright e.

**Not in notation.md; use these forms and list them in your note** (the Chapter 18 writers use the same forms where they
overlap; the chapter reader collects one batch for `spec/notation.md` §9):

- **Two-electron functions and orbitals as 18.2 writes them:** *ψ*(1, 2), *ψ*<sub>1s</sub>(1) (never *Ψ*, the time-dependent
  wavefunction; never *φ*, the azimuthal angle).
- ***α*(1), *β*(1)**, the spin functions of electron 1 with *m*<sub>*s*</sub> = +1/2 and −1/2 (propose). **Collisions:** *α* is the
  fine-structure constant (17.3), the Gaussian exponent (18.1), the Coulomb integral (19.2) and the expansion coefficient
  (Part I); *β* is the resonance integral (19.2) and 1/*k*<sub>B</sub>*T* (Part V). In this section *α* and *β* are spin functions
  only: **write the fine-structure constant in words in the relativistic sentence** ("the speed of a 1s electron, as a
  fraction of the speed of light, is about *Z*/137", with 137 printed from the script as 1/*α* through `\val`), never as *α*.
- **Spin–orbitals** *ψ*<sub>1s</sub>(1)*α*(1), written in full or as 1s*α*(1) if you define the short form once (propose one form).
- **The Slater determinant** with its factor 1/√2 and a determinant bar (the `vmatrix` environment; check that LaTeXML and
  the MathML tagging read it; fall back to the expanded form if not, and say so in the note). Rows label electrons and
  columns label spin–orbitals (or the reverse): choose one convention and keep it; the Math note's "swapping two rows"
  then means swapping two electrons.
- **Ionization energy:** in words ("the first ionization energy"); no symbol, as 18.2 does.
- **Sizes:** "half the bond length of X<sub>2</sub>" in words; if a symbol is needed, propose *r*<sub>cov</sub> (covalent radius) and
  say once that it is defined as half the X–X single-bond length. No *R* (gas constant) for a radius.
- ***v*/*c*** for an electron's speed as a fraction of the speed of light (*v* is a molecular speed in Part I and the
  vibrational quantum number in Part IV: different parts; here a speed).

**Collisions:**

- ***α*, *β*:** spin functions only (above).
- ***S*:** not used (18.4's total spin, 19.2's overlap).
- ***K*, *J*:** not used (no exchange or Coulomb integral symbols).
- ***μ*:** not used.
- **Upright letters:** the subshell s and the spin quantum number *s* differ in type; "*s* = 1/2" against "an s orbital".
- **° only for standard states;** none here (temperatures in K; °C beside them only as `spec/formatting.md` §7 allows, for
  mercury's liquid range, with the decimal places of the stored value).

**Terms** (`\term` once each): indistinguishable particles (or identical particles), antisymmetric wavefunction (or
antisymmetry), Pauli exclusion principle (or Pauli principle, named once as the alternative), spin function (optional),
spin–orbital, Slater determinant, exchange (qualitative; term it as a word for the effect, not an integral), building-up
principle (with "Aufbau principle" named once as the alternative), electron configuration, valence electrons (if used),
relativistic effects (optional). Do not `\term` spin (17.3), effective nuclear charge, shielding, penetration (18.2),
ionization energy (17.1), Hund's rule (18.4 terms "Hund's rules").

## 5. Registry values (`SB/registry/data.json`)

The Chapter 17 and 18 values are in the registry (merged 2026-11-14). Read **in full** `work/ch17/registry_values.md` (it
covers Chapters 17 and 18) and its numbers check `work/ch17/flags_registry.json` (complete: 0 errors, 3 should-fix, 9
suggestions; every finding concerns every section; read it again before you finalize any number, decide in your script how
to handle each finding that touches you, and say so in your note). **Yours:**

- **N12 (suggestion): a radius definition.** Half the X<sub>2</sub> single-bond length is a standard definition of the covalent
  radius; the stored values for groups 1 and 17 agree with the usual covalent radii within about 1 pm (fluorine is the known
  exception). No open set of measured atomic radii across a period was found; the checker suggests storing CCCBDB's
  diatomic X–H bond lengths for periods 2 and 3, which are **not stored**. The registry does store the X–H bond lengths of
  four period-2 hydrides from the Chapter 19 registry (below); see the choice in §10.
- **N11 (suggestion):** the H<sub>2</sub> row of `homonuclear_bond_lengths_cccbdb` duplicates `species.H2.bond_length_HH_cccbdb`
  (both 0.741 Å); use either and say nothing about it.
- **N6 (suggestion):** the ionization-energy table's "most abundant isotope" clause is unsupported; irrelevant at the
  digits you print.

Your keys:

- **Ionization energies and ground configurations:** `atomic_data.ionization_energies_asd`, first ionization energies of
  H–Kr (*Z* = 1–36) and Rb, Ag, Cd, Cs, Au, Hg, each with its ground configuration and level; also He II, Li II, Li III, Be IV.
  Registry check: maxima at the noble gases (He 24.59, Ne 21.56, Ar 15.76, Kr 14.00 eV); the drop to the next alkali metal
  (Li 5.39, Na 5.14, K 4.34 eV); dips at B (8.30 eV, after Be 9.32), O (13.62, after N 14.53), Al (after Mg), S (after P), Ga
  (after Zn); small dips among the 3d metals (V, Co, Ni). Ground configurations as stored: Cr [Ar]3d<sup>5</sup>4s (<sup>7</sup>S<sub>3</sub>), Cu
  [Ar]3d<sup>10</sup>4s (<sup>2</sup>S<sub>1/2</sub>). For the puzzle of the entry: Li 5.39 eV, He 24.59 eV, and Li<sup>+</sup>'s first ionization
  (the Li II row) 75.64 eV.
- **Sizes down a group:** `atomic_data.homonuclear_bond_lengths_cccbdb` (*r*<sub>e</sub> of H<sub>2</sub>, Li<sub>2</sub>, Na<sub>2</sub>, K<sub>2</sub>, F<sub>2</sub>,
  Cl<sub>2</sub>, Br<sub>2</sub>, I<sub>2</sub>, in Å). Registry check: half bond lengths Li 133.65, Na 153.95, K 195.25 pm; F 70.6, Cl 99.4, Br
  114.05, I 133.25 pm; H 37.05 pm.
- **Sizes across period 2 (optional proxy):** the X–H bond lengths of CH<sub>4</sub>, NH<sub>3</sub>, H<sub>2</sub>O and HF
  (`species.CH4.bond_length_CH_cccbdb` 1.087 Å, `species.NH3.bond_length_NH_cccbdb` 1.012, `species.H2O.bond_length_OH_cccbdb`
  0.958, `species.HF.bond_length_HF_cccbdb` 0.917; stored for Chapter 19), which shorten steadily from carbon to fluorine.
  Using them is a choice (§10); they are molecular data from Chapter 19's registry, so cite nothing from Chapter 19 and say
  only "the bond to a hydrogen atom shortens from carbon to fluorine".
- **Relativistic sentences:** `constants.alpha` (1/*α* = 137.036), `standards.its90_fixed_points` (the triple point of mercury
  234.3156 K, −38.8344 °C; the freezing point of zinc, mercury's lighter neighbor in group 12, 692.677 K, 419.527 °C; gold
  1337.33 K, silver 1234.93 K, copper 1357.77 K). Registry check: *Z* × (1/137) = 0.584 for Hg (*Z* = 80) and 0.576 for Au
  (*Z* = 79); the Lorentz factor at that speed, 1.23. Orchestrator check: the ionization energies of the group 11 and 12
  metals run against the usual downward trend in the sixth period (Cu 7.73, Ag 7.58, **Au 9.23** eV; Zn 9.39, Cd 8.99, **Hg
  10.44** eV), which fits contracted 6s orbitals (hedged). Cadmium's melting point is not stored (not an ITS-90 point), so
  compare mercury with zinc only, and say "its lighter neighbor in the same group".

**Missing.** **No measured atomic radii across a period** (see N12; IEs carry the across-the-period trend, or use the
hydride proxy, hedged). **No sourced number for gold's color** (for example an absorption onset in the blue): say in words
that gold absorbs blue light and so looks yellow, and attribute it to the relativistic contraction as the accepted
explanation, hedged, with no number. **No number for the relativistic share** of mercury's low melting point (a computed
estimate exists in the literature but is not stored): give the stored melting points only and no "would melt at …". No
ionic configurations (Fe<sup>2+</sup> and the like): no claims about which electrons ions lose first. No electron affinities in
this section (Chapter 19's registry stores some for 19.4; trends in electron affinity are not in your scope). No history
entries (Pauli, Mendeleev, Bohr's building-up, Madelung): no names, no dates. A value you need that is not there is proposed
in your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s183-…}` from `compute/ch18/ch18_03.py`.
Values other sections print (18.2's *Z*<sub>eff</sub>, 17.1's hydrogen ionization energy) are recomputed from the registry in your
own script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **The 2 × 2 determinant; swapping two rows changes the sign**, at the Slater determinant: a 2 × 2 determinant with rows
   (*a*, *b*) and (*c*, *d*) is *ad* − *bc*; swapping the two rows gives *cb* − *da*, the same number with the opposite sign,
   and if the two rows (or the two columns) are equal the determinant is zero. Decision 3 makes this the book's first
   determinant (19.2 uses it again): keep it to the 2 × 2 case and give one numerical example only if it helps. One to four
   sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text
(`spec/voice_textbook.md` §6.5). Larger determinants: one sentence that an atom with *N* electrons needs an *N* × *N*
determinant with the same two properties (no Math note, no expansion).

## 7. References to imitate for form, not content

`book/src/ch04_01.tex` (counting arrangements of indistinguishable molecules; a table and a figure with one message each),
`book/src/ch03_02.tex` (a table of measured values that carries a trend, `tab-ch03-frm-table`), `book/src/ch02_05.tex` (a
table of measured values with an explanation of its exceptions, `tab-ch02-dep-jt`), their practice and solution files, and
`book/compute/ch04/ch04_01.py` (compute script). The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds
wrong), not from Chapters 1–12. Do not borrow the voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch18_03.tex` | replace the placeholder; starts `\section{The Pauli principle and the order of filling}\label{sec-ch18-pauli}` (numbers as 18.3) |
| `SB/src/ch18_03_practice.tex` | `\practicegroup{sec-ch18-pauli}`, then `\practiceitem{prc-ch18-pau-…}{…}` and `\challengeitem{chl-ch18-pau-…}{…}` |
| `SB/src/ch18_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch18/ch18_03.py` | every number; writes `SB/compute/out/ch18_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch18_03_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch18/18-03/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P18.n and C18.n); the record of the macros,
file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is authoritative). In your prose call
them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `pau-`: `eq-ch18-pau-…`, `fig-ch18-pau-…`, `tab-ch18-pau-…`, `ex-ch18-pau-…`,
`der-ch18-pau-…`, `prc-ch18-pau-…`, `chl-ch18-pau-…`. `\val` keys start with `s183-`. Cross-reference a Practice item or
Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch18.tex`, the placeholders of
other sections, the opener, Chapters 0–17, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`), the build scripts or `src/short_refs.tex`; if you need a new command, ask in your note.
The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`, no code listings.
Name in your note where an interactive would go (a candidate: a periodic table in which hovering over an element shows its
stored configuration and ionization energy and fills the orbital boxes; static equivalent: Figure 1 and the text).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. The short book builds in
under a minute (print) and about two minutes (HTML). Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s183/html/index.html` in the browser pane (your own tab, `tabs_create`, and pass its tabId
to every call; other agents use the pane at the same time), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch18\.S3|Ch18|Ch18\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary and practice pages,
the solutions and the index); read `window.__axeResult` when it is done, and remove `axe.min.js` afterward
(`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing
answers, start it, and never stop a server you did not start. Two front-matter pages (index.html, Chx1.html) are known to be
wider than 320 px; that is not yours. Run `python -I tools/column_gaps.py sandboxes/s183/book_print.pdf --pages a-b` from ROOT
with your section's printed pages and fix any column that ends more than 10 percent of the text height short because of
your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s183/src/ch18_03.tex` and meet `spec/voice_textbook.md`
§6 (at most one short paragraph opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts
with the Write and Edit tools. Wide displays: the Slater determinant and its expansion (two `align` lines: the determinant,
then the expanded form; check that the 320 px reflow keeps the determinant bars intact or that the expanded form carries
the meaning alone), helium's ground state as space times spin, and any line with numbers and units. Any table (for example
sizes: element, X<sub>2</sub> bond length/pm, half bond length/pm; or configurations of K–Zn with the two exceptions) needs a
marked header row, at most five or six columns and quantity-calculus headings; check that its numeric cells right-align in
HTML. Check that MathML reads the determinant, *ψ*(1, 2), *α*(1)*β*(2) and the configurations (superscripts on upright
letters) sensibly. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this order:

- **Swapping two electrons: indistinguishable particles and antisymmetry, as text.** After the entry's puzzle: two
  electrons cannot be told apart, so |*ψ*(2, 1)|<sup>2</sup> = |*ψ*(1, 2)|<sup>2</sup> (14.2's probability, cite), which allows *ψ*(2, 1) =
  ±*ψ*(1, 2); for electrons (and all particles with half-integer spin) nature chooses the minus sign
  (`eq-ch18-pau-anti`), stated as a postulate-level fact, hedged ("all experience shows"), with one clause that particles
  with integer spin, such as photons, take the plus sign. Spin–orbitals: an orbital times a spin function *α* or *β* (17.3's
  *m*<sub>*s*</sub> = ±1/2, cite).
- **The Slater determinant, as text with the Math note and the Worked example.** The antisymmetric combination of two
  spin–orbitals as a 2 × 2 determinant (`eq-ch18-pau-slater`), with 1/√2 for normalization (14.2, cite; one clause on why
  1/√2: the two products are orthonormal).
- a **Worked example** (`ex-ch18-pau-helium`): "How do two electrons share helium's 1s orbital?" Write the Slater
  determinant for 1s*α* and 1s*β*, expand it, and factor it into a space part *ψ*<sub>1s</sub>(1)*ψ*<sub>1s</sub>(2), symmetric, times a
  spin part [*α*(1)*β*(2) − *β*(1)*α*(2)]/√2, antisymmetric (`eq-ch18-pau-helium`); the space part is 18.2's orbital product
  (cite: the energy estimates of 18.2 stand unchanged). Then try 1s*α* in both columns: the determinant is zero (Math note:
  two equal columns), so no such state exists. What the student would ask: does that mean the two electrons' spins point in
  opposite directions? (Their *z* components are opposite in each term, and the spin part is the combination with total spin
  zero; 18.4 names it a singlet: say "a combination with no net spin" here, no pointer needed if you used yours.) Your turn:
  show that swapping the labels 1 and 2 in the expanded result changes its sign (answer in brackets: each term changes into
  minus the other).
- **No two electrons in one state: the Pauli principle and exchange, as text.** The Pauli exclusion principle as a
  consequence: two electrons in the same spin–orbital give a zero wavefunction; equivalently, no two electrons in an atom
  share all four quantum numbers *n*, *l*, *m*<sub>*l*</sub>, *m*<sub>*s*</sub>, so an orbital holds at most two, with opposite *m*<sub>*s*</sub>,
  and a shell holds 2*n*<sup>2</sup> (17.2's *n*<sup>2</sup> times two, cite). The entry's puzzle answered: lithium's third electron must
  go into the *n* = 2 shell, farther out and screened (18.2), and its ionization energy is 5.39 eV against 75.64 eV for the
  next electron (script). Exchange, qualitatively: when two electrons have parallel spins, the space part of their
  wavefunction must be antisymmetric, so it vanishes where the two would meet; such electrons keep apart more, and
  parallel-spin arrangements end up lower in energy (no integral, no symbol; "exchange" is the name for this effect of
  antisymmetry, not a new force). Hedge the mechanism: the usual picture says the electrons repel each other less; careful
  calculations on atoms show that the lowering also involves a tighter attraction to the nucleus, so write "keep apart, and
  the energy is lower" rather than a one-cause explanation (18.4 uses the same wording for Hund's first rule).
- **Filling the subshells: the building-up principle and its exceptions, as text with a short table.** Fill the
  spin–orbitals in order of energy, two electrons per orbital; the order 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p (through krypton,
  the end of the stored range) follows from penetration (18.2, cite): for a given *n*, s lies below p below d, and 4s, which
  penetrates the argon core, falls below 3d in potassium and calcium (stored configurations). Within a p subshell,
  electrons first take separate orbitals with parallel spins (general chemistry's Hund's rule, a clause; the reason is the
  exchange effect just described; 18.4 states the rules with terms). The exceptions Cr [Ar]3d<sup>5</sup>4s<sup>1</sup> and Cu
  [Ar]3d<sup>10</sup>4s<sup>1</sup> (stored): 3d and 4s are so close in energy there that the total energy, including the repulsion
  between the electrons, decides which configuration is lowest (hedged; do not explain by "the special stability of half-filled
  and filled subshells" as if it were a law: if you mention that phrase, call it a rule of thumb that describes the result).
- a **Common misconception** worded as the wrong idea, with the opener assigned to this section ("A common reading of …
  is …"; 18.1 uses "It is tempting to think that …", 18.2 "Some students …", 18.4 a fourth form): "A common reading of the
  building-up order is that each orbital has a fixed energy, the same in every atom, and that atoms fill these rungs of one
  ladder in turn." Reply: orbital energies change with the nuclear charge and with the other electrons (18.2's shielding),
  so the order is a statement about which configuration has the lowest total energy, atom by atom; chromium and copper show
  that the simple order can fail, and in hydrogen itself 2s and 2p have the same energy (17.1). "Not X but rather Y" if it
  reads naturally.
- **Ionization energies and sizes across the table, as text with Figure 1 and a table.** The first ionization energies of
  H–Kr (Figure 1): a rise across each period as the effective nuclear charge grows (18.2, cite), a peak at each noble gas, a
  fall of a factor of about four from each noble gas to the next alkali metal (Ne 21.56 eV to Na 5.14 eV, script), and the
  dips at boron (its 2p electron penetrates less than beryllium's 2s: 18.2) and oxygen (its fourth 2p electron must pair, and
  without the exchange advantage of nitrogen's three parallel spins it is held less tightly; hedged). Sizes: half the X<sub>2</sub>
  bond length grows down group 1 (Li 134 to K 195 pm) and group 17 (F 71 to I 133 pm), as *n*<sup>2</sup> grows faster than the
  effective charge (17.2, cite; hedged). **Across a period, choose one** and say in your note which: (a) let the ionization
  energies carry the across-the-period trend and say that the book uses no measured set of atomic radii across a period
  (true; one clause, no apology); or (b) add the hydride proxy, the X–H bond lengths of CH<sub>4</sub>, NH<sub>3</sub>, H<sub>2</sub>O and HF (109 to
  92 pm), hedged as a proxy ("the bond to a hydrogen atom shortens from carbon to fluorine, as the atoms shrink"). The
  editor-in-chief may choose later; (a) is the safer draft.
- **Heavy atoms, one or two sentences (outline), at the end of the trends.** In mercury and gold the 1s electrons move at
  more than half the speed of light (*v*/*c* ≈ *Z*/137, 0.58 for mercury, script), which makes them heavier in effect and
  contracts the s orbitals, outer 6s included; this relativistic contraction is the accepted explanation of why gold absorbs
  blue light and looks yellow, and why mercury is a liquid down to 234.3 K while zinc, its lighter neighbor in group 12,
  stays solid up to 692.7 K (script; stored ITS-90 points). That is two sentences; a third is acceptable only if it carries
  the ionization-energy observation (gold 9.23 eV against silver 7.58 eV; mercury 10.44 eV against cadmium 8.99 eV, script),
  which fits the same contraction. No number for gold's color or for the relativistic share of the melting point (§5).
  Hedge the explanation ("is the accepted explanation", "largely"), not the measured data.

Box count: Worked example, Common misconception, plus one Math note; no two of a type adjacent. No In practice and no A look
back (no sourced history; no historical image).

Figures (one; a second is optional):

1. **Ionization energy rises across each period and falls sharply after each noble gas** (`fig-ch18-pau-ie`): the measured
   first ionization energy (eV) against atomic number for *Z* = 1–36, points joined by thin lines, with the noble gases and
   alkali metals labeled by symbol and the dips at B, O, Al and S marked (labels on the plot, no legend needed; markers, not
   color, carry the groups). Message: the shells show in the ionization energies. "Measured" in the caption; the long
   description lists the maxima and minima with their values.
2. Optional: **Atoms grow down a group** (`fig-ch18-pau-size`) as a small table instead (`tab-ch18-pau-size`: element, X<sub>2</sub>
   bond length/pm, half bond length/pm, for groups 1 and 17): prefer the table (eight rows, one message).

Each figure with caption (finding first; "measured"), alt text and long description through `\val`, and CSV of the plotted
data (for Figure 1, *Z*, symbol, ionization energy, configuration).

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it really
helps), for example: write the ground configurations of N, Fe and Cu from the order of filling and compare with the stored
ones (Cu is an exception); the number of electrons the *n* = 3 and *n* = 4 shells can hold, and why the fourth period has 18
elements rather than 32 (the 4f and 4d orbitals lie higher); expand the Slater determinant of lithium's 1s and 2s spin–orbitals
for two electrons with parallel spins (1s*α*, 2s*α*) and show that it vanishes when the two electrons are at the same place
(Math skill: a 2 × 2 determinant; exchange in one line); the ratio of the first ionization energies of Ne and Na and of Ar and
K, and what they say about a new shell; which of B and Be, and of N and O, has the larger first ionization energy and why (from
the stored values); the fraction of the speed of light of a 1s electron in Cs, Au and Hg from *Z*/137 (script), and the
Lorentz factor for mercury (Math skill: 1/(1 − *x*<sup>2</sup>)<sup>1/2</sup>; hedged as an estimate). Challenges 1–3, for example: show that
the Slater determinant is unchanged, apart from its sign, by any relabeling, and that it vanishes for two identical
spin–orbitals, for a 2 × 2 case with general functions; from the stored ionization energies of K, Ca and the 3d metals, discuss
whether the dips among V, Co and Ni follow from the filling order alone (open-ended, with a model answer that points to
pairing and exchange, hedged); the ionization energies of the alkali metals Li, Na, K, Rb, Cs against *n*, and an estimate of
*Z*<sub>eff</sub> for each with the hydrogen-like formula (18.2's model, cite), with one hedged sentence on why *Z*<sub>eff</sub> grows
down the group. Each with a full worked solution whose numbers come from the compute script. Vary contexts (the laboratory,
materials such as gold and mercury, the periodic table). Avoid term symbols and Hund's rules as rules (18.4), helium's energy
(18.2), bonding and electronegativity (Chapter 19), and ionic configurations (no data).

**Orchestrator notes (2026-11-14).** Common misconception boxes open with "Some students …", never "Many students …", or
another opener ("It is tempting to think that …", "A common reading of … is …"), varied within the chapter
(`spec/style_guide.md` §9); the four Chapter 18 boxes are assigned different openers. Keep the main clause of a sentence
together: long insertions between subject and verb or verb and object go after the main clause (`spec/style_guide.md` §3,
2026-11-14), without overcorrecting into monotonous short sentences. Forward pointers: at most one per section, delivered by
its target.

## 11. Storyline (proposal; the writer may improve it)

- **Question:** Why do electrons fill atoms shell by shell instead of all crowding into 1s, and how does that give the
  periodic table its shape?
- **Answer:** Electrons are indistinguishable, and their wavefunction must change sign when two are swapped; a Slater
  determinant does that and vanishes if two electrons share a spin–orbital, so each orbital holds at most two. Filling the
  subshells in the order set by penetration gives the configurations (with exceptions where 3d and 4s nearly meet), the
  periodic rise and fall of ionization energies and the growth of atoms down a group; in the heaviest atoms, relativity
  contracts the s orbitals.
- **Steps** (one per subsection):
  1. Swapping two electrons: indistinguishability and antisymmetry.
  2. The Slater determinant (Math note, Worked example on helium).
  3. No two electrons in one state: the Pauli principle (the main result; the entry's puzzle answered) and exchange.
  4. Filling the subshells: the building-up principle, Cr and Cu, the misconception.
  5. Ionization energies and sizes across the table, ending with the heavy atoms in one or two sentences.
- **Entry (a puzzle):** helium holds each of its electrons with more than 24 eV, and the lithium ion Li<sup>+</sup> holds its
  next electron with 75.6 eV, yet the third electron of lithium needs only 5.39 eV to leave (script); if it could join the
  other two in 1s it would be held far more tightly. Something forbids it, and the first page should say that the section
  finds that rule and then uses it to build the periodic table. The other Chapter 18 entries are the result itself (18.1), a
  striking number (18.2: 38 percent) and a laboratory observation (18.4: carbon's five levels); do not open with any of them.

## 12. What the book already has (from `work/book_map.md`, Chapters 0–12)

Cite; do not re-teach; do not reuse an example.

- **Indistinguishable molecules in counting** (`sec-ch04-spontaneous`, `eq-ch04-spo-binom`, Figure 4.1 `fig-ch04-spo-four`):
  the division by the orderings within each group; cite in one clause when you say that swapping identical particles makes no
  new state.
- **Mercury as a liquid** (`sec-ch01-ideal`, the barometer; `sec-ch06-surfaces`, capillary depression and surface tension):
  the book's students already know mercury as the liquid metal; nothing there explains why it is liquid.
- **Tables that carry a trend with exceptions explained** (`tab-ch03-frm-table`; `tab-ch02-dep-jt`; `tab-ch01-vdw-critical`):
  imitate the habit of explaining the exceptions in the text.
- **Free atoms** in Table 3.2 (`sec-ch03-formation`): formation enthalpies of H, C, N, O, Cl atoms; not needed.
- **Molecules and data sets already used:** no earlier section uses ionization energies, configurations or atomic sizes. The
  X<sub>2</sub> and hydride bond lengths are stored for Chapters 18–19; Chapter 19 (Part III, later) will use the hydride bond
  lengths and angles for hybridization and the HF bond for dipoles: if you use them, keep to the lengths as a size proxy.
- Nothing in Chapters 0–12 teaches quantum ideas beyond the plain words of `spec/style_guide.md` §1.
