# Section packet: 22.5 Normal modes of polyatomic molecules

Chapters 21–22 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited. Part IV (Chapters 21–24) is being packeted and written in parallel, so no Part IV
section exists in `book/` yet. You work only in your sandbox `sandboxes/s225/` (called SB below), a
**short book** (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part IV only, and its
references into Chapters 0–20 print the right numbers as plain text, without links. Read Chapters 0–20
in `ROOT/book/src`. Every other Part IV section is a heading-only placeholder while it is written; cite
it only as `Section~\ref{sec-…}`. Your prompt carries the common block `work/prompts/writer_common_v4.md`;
where this packet and the rule files differ, the rule files win. Part IV belongs to semester 2.

Several Part III titles changed on 2026-11-15 under the revised rule 4 (15.3 is now "The harmonic
oscillator", 20.1 "Hybrid and delocalized orbitals", 20.4 "Correlation and density functionals";
`work/book_map.md` still prints some older titles). Cite sections by label, never by title.

## 1. Assignment

- **Section:** 22.5 *Normal modes of polyatomic molecules*, Chapter 22 *Rotational and vibrational spectra*, the last of
  five sections. **It delivers the second and third examples of the chapter's "Why it matters"** (the greenhouse effect of
  CO<sub>2</sub>; the identity of an unknown organic compound) and closes 22.3's puzzle.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840) including boxes, not
  counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends
  below it says why in the writer note. A fair split: 250 words on the lead and the CO<sub>2</sub> entry; 350 on counting with the
  Math note; 650 on the modes of water and CO<sub>2</sub> with Figure 1; 450 on infrared and Raman activity and the exclusion rule;
  600 on group frequencies with Table 1; 400 on the Worked example; 350 on greenhouse gases with Figure 2; 150 on the
  misconception; 150 on the In practice box. Keep the greenhouse part to the spectroscopy (the editor-in-chief removed an
  overgrown In practice box from Part III): the climate system is not this section's subject.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 22.5 | Normal modes of polyatomic molecules | 4 | Normal modes, 3*N* − 6 and 3*N* − 5; the modes of CO<sub>2</sub> and H<sub>2</sub>O (water's three bands, which Section 20.4 computed with Psi4, now assigned and drawn); infrared and Raman activity from symmetry (Section 21.3); the exclusion rule for centrosymmetric molecules; group frequencies in organic infrared spectra; greenhouse gases and the bending mode of CO<sub>2</sub> | Counting degrees of freedom |

- **Section structure** (`outline/part4_sections.md`, draft 0.1), kept: Key idea "A molecule of N atoms vibrates in 3N − 6 normal modes
  (3N − 5 if linear); their symmetry decides which absorb infrared light, which scatter Raman light, and why CO<sub>2</sub> warms the
  planet." Entry: 22.3's puzzle closed (CO<sub>2</sub> is nonpolar yet absorbs infrared light). Subsections in order: counting the ways
  to move; the modes of water and carbon dioxide; what symmetry lets the spectrum show; groups that keep their frequency; greenhouse
  gases. **Changed here** (say so in your note if you keep the change): the structure's misconception, "a molecule without a dipole
  cannot absorb infrared light", is the entry's own puzzle, so the box would restate the opening; it is replaced by a misconception on
  group frequencies (§10). Also, 21.3 already `\term`s "normal mode" and states 3*N* − 6 (it needs them to count water's vibrations by
  symmetry): you give the full treatment (the Math note, 3*N* − 5, the drawings) and cite 21.3 for the term.
- **Title** (rule 4, revised 2026-11-15): standard names, kept. Avoid borrowed subsection headings such as "Normal modes" alone,
  "Infrared absorption spectra", "Raman spectra", "The exclusion rule" alone, "Vibrational Raman spectra of polyatomic molecules" (Atkins
  11D, from memory, not a checked contents page) and Engel & Reid's "Vibrational Spectroscopy of Polyatomic Molecules". Headings that state
  the physics are better ("Counting the ways to move", "The modes of water and carbon dioxide", "What symmetry lets the spectrum show",
  "Groups that keep their frequency", "Greenhouse gases").
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "the bond length of a molecule in an interstellar cloud, the
  greenhouse effect of CO<sub>2</sub> and the identity of an unknown organic compound are all read from where and how strongly molecules
  absorb infrared and microwave light." **You deliver the second and third**: CO<sub>2</sub>'s bend absorbs where Earth emits, and group
  frequencies identify an organic compound. Do not repeat the opener's sentence.

## 2. Neighbors

**Before this section (Chapter 22):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 22.4 | Vibration–rotation bands and Raman spectra | 4 | P and R branches and the missing Q branch of a diatomic; the HCl spectrum and its isotope splitting; rotational constants of two vibrational states; Raman spectroscopy: polarizability, Stokes and anti-Stokes lines, rotational (Δ*J* = ±2) and vibrational Raman spectra; nuclear spin statistics and intensity alternation, briefly | Combination differences: subtracting two lines to isolate one constant |

22.1–22.4 (`sec-ch22-light`, `sec-ch22-rotation`, `sec-ch22-vibration`, `sec-ch22-bands`) and Chapter 21 (`sec-ch21-pointgroups`,
`sec-ch21-characters`, `sec-ch21-selection`) are written at the same time and are placeholders in SB. Cite 22.1 for the transition dipole and
populations; 22.3 for the gross rule (a changing dipole), Δ*v* = ±1, the fundamental, anharmonicity and the N<sub>2</sub>/O<sub>2</sub> puzzle;
22.4 for polarizability, Stokes lines and the vibrational Raman rule; 21.1 for D<sub>∞h</sub> and C<sub>2v</sub> and the center of inversion;
21.3 for "normal mode" (term), 3*N* − 6, water's 2A<sub>1</sub> + B<sub>2</sub>, and the infrared and Raman activity rules. Planned Key ideas
(not final): 21.3, an integral over all space vanishes unless the product in it contains the totally symmetric species, so symmetry alone decides
which orbitals mix and which transitions a spectrum can show; 22.3, a molecule absorbs infrared light when its vibration changes its dipole, the
main band gives the force constant, and the anharmonic overtones give the depth of the well; 22.4, the rotation that rides on a vibration splits a
band into P and R branches, and Raman scattering, governed by the polarizability, shows rotations and vibrations that absorption cannot.
**Two sections point to you**: 22.3's entry ("why CO<sub>2</sub>, which has no dipole either, absorbs is answered in Section 22.5") and 22.4
("in a molecule with a center of inversion the two kinds of spectrum see different vibrations"). Deliver both: your entry closes the first, the
exclusion rule the second.

**Who owns what in Chapter 22.** All five sections are written at the same time, each in its own sandbox. Cite the others only by section label,
never their equations, figures, tables, boxes or `\val` keys. The owners are the same in all five packets; the detail in each row varies with what
your section needs.

| Topic | Owner |
| --- | --- |
| Absorption, spontaneous emission, stimulated emission (terms; rates in words); Rayleigh and Raman scattering (terms, one paragraph); Table 1 of spectral regions and the motions they probe; the Beer–Lambert law (term), absorbance, molar absorption coefficient, path length; Math note on log<sub>10</sub> of a ratio; transition dipole moment (term), gross and specific selection rules (terms), Math note on odd functions; the atomic Δ*l* = ±1 recalled; population ratio from the Boltzmann factor; line width, Doppler broadening, lifetime broadening (terms); CO's three ladders | 22.1 |
| Rotational terms in wavenumbers, rotational constant *B̃* (term); linear, symmetric and spherical rotors (terms); moments of inertia of polyatomic molecules (Math note); permanent dipole, Δ*J* = ±1, lines at 2*B̃*(*J* + 1); *r*<sub>0</sub> from *B̃*<sub>0</sub> against 16.3's *r*<sub>e</sub>; centrifugal distortion *D̃* (term); intensities from (2*J* + 1) and the Boltzmann factor, the most intense line; CO's spectrum; molecules in space | 22.2 |
| Vibrational terms in wavenumbers; harmonic wavenumber (15.3's); a changing dipole and Δ*v* = ±1 from the oscillator's parity; fundamental, anharmonicity, Morse potential, overtone, hot band (terms); *x*<sub>e</sub>; Birge–Sponer extrapolation (term); *D*<sub>0</sub>, *D*<sub>e</sub> checked against 19.1; N<sub>2</sub> and O<sub>2</sub> silent in the infrared; HCl's anharmonicity | 22.3 |
| P, R and Q branches (terms), band origin; the HCl band with its chlorine isotopes; *B̃*<sub>0</sub>, *B̃*<sub>1</sub> by combination differences (Math note); polarizability (term), Stokes and anti-Stokes lines (terms), Raman shift; rotational Raman (Δ*J* = ±2) and vibrational Raman; N<sub>2</sub> and O<sub>2</sub> in Raman spectra; nuclear spin statistics (intensity alternation) | 22.4 |
| **Normal modes in full (21.3 terms them), 3*N* − 6 and 3*N* − 5 (Math note: counting degrees of freedom); the modes of CO<sub>2</sub> and H<sub>2</sub>O drawn; infrared and Raman activity applied from 21.3; exclusion rule (term); group frequencies (term) and Table; an organic infrared spectrum assigned; the CO<sub>2</sub> bend and Earth's outgoing infrared** | **22.5** |

So in this section:

- **Counting.** The Math note on degrees of freedom (§6); 3*N* − 6 and 3*N* − 5 with the reason for the difference (rotation about the axis of a
  linear molecule moves no nucleus); the count for water, CO<sub>2</sub>, methane and benzene (script). 21.3 stated 3*N* − 6 to count by symmetry:
  cite it in a clause and give the physical count here.
- **Water and CO<sub>2</sub>.** Water's three modes named as 20.4 numbered them (*ν̃*<sub>1</sub> symmetric stretch, *ν̃*<sub>2</sub> bend,
  *ν̃*<sub>3</sub> antisymmetric stretch), drawn, with their measured fundamentals (registry) and their species from 21.3 (A<sub>1</sub>,
  A<sub>1</sub>, B<sub>2</sub>, cite); 20.4's harmonic values and scale factor are cited, not reprinted. CO<sub>2</sub>'s four modes: the symmetric
  stretch, the bend (a degenerate pair, two perpendicular planes), the antisymmetric stretch; label them g or u by the inversion (19.3's and 21.3's
  labels) and by words. **Do not print D<sub>∞h</sub> species such as Σ<sub>g</sub><sup>+</sup> or Π<sub>u</sub>**: they look like the term symbols
  of Chapter 23 and no character table for D<sub>∞h</sub> is in the book; "the bend is u, so it can absorb" is enough.
- **Activity and the exclusion rule.** Infrared activity from a changing dipole (22.3's gross rule, now for a polyatomic molecule, and 21.3's species
  rule, cite both), Raman activity from a changing polarizability (22.4, 21.3); the exclusion rule (`\term`): in a molecule with a center of inversion,
  *x*, *y*, *z* are u and the quadratic functions g, so no mode is both infrared and Raman active (CO<sub>2</sub>: the symmetric stretch Raman only,
  the bend and the antisymmetric stretch infrared only). Say that the converse does not hold (water, without *i*, shows all three in both). CO<sub>2</sub>'s
  Raman spectrum near the symmetric stretch shows two bands rather than one, because the stretch shares its energy with the bend's overtone (Fermi
  resonance): if you print CO<sub>2</sub>'s measured Raman wavenumbers, say so in one hedged sentence, without the term, or print only the infrared ones.
- **Group frequencies** (`\term`). Why some bonds keep their wavenumber from molecule to molecule: an H atom on a heavy frame moves nearly alone (its
  reduced mass close to the H mass, 15.3's argument, cite), and a stiff double bond oscillates far above the skeleton's frequencies, so it couples little;
  Table 1 shows this with measured fundamentals (§10). An isotope check in one sentence (O–H against O–D by about 1/√2, from 15.3's reduced mass).
- **Greenhouse gases.** The spectroscopy only: N<sub>2</sub>, O<sub>2</sub> and Ar do not absorb (22.3), CO<sub>2</sub>, H<sub>2</sub>O and CH<sub>4</sub>
  do; CO<sub>2</sub>'s bend lies near the peak of the infrared that Earth's surface emits (Planck's law, 13.2's `eq-ch13-pho-planck`, cite, and its peak in
  wavenumber, see §6); the radiation that escapes at those wavenumbers comes from higher, colder air (one sentence, hedged as the standard explanation),
  so less leaves (Figure 2). Numbers on forcing or warming go in the In practice box, sourced, at most two.

**Chapter 22's shared examples, so that no calculation is done twice.** 22.1: CO's three ladders (entry and Table 1), CO's rotational and vibrational
populations at 298 K, one chromophore in solution (Worked example), one Doppler-broadened line, a lifetime-broadened line. 22.2: CO's rotational spectrum
and its bond length *r*<sub>0</sub> (Worked example, Figure 1), a table of diatomic rotational constants, CO's most intense line. 22.3: HCl's harmonic
wavenumber and *x*<sub>e</sub> (Worked example), CO's (Your turn), N<sub>2</sub> and O<sub>2</sub> silent in the infrared (entry), a Birge–Sponer molecule,
a table of vibrational constants. 22.4: the HCl band with both isotopes, *B̃*<sub>0</sub> and *B̃*<sub>1</sub>, N<sub>2</sub>'s rotational Raman spectrum,
N<sub>2</sub>'s and O<sub>2</sub>'s vibrational Raman shifts. **22.5: water's and CO<sub>2</sub>'s modes (Figure 1), CO<sub>2</sub>'s infrared bands (entry),
group frequencies of a few organic molecules (Table 1), one organic molecule's spectrum assigned (Worked example; not water, not ethanol's breathalyzer band if
22.1's In practice uses it), Earth's outgoing infrared against CO<sub>2</sub>'s bend (Figure 2), the greenhouse numbers (In practice).** Chapter 21: water's
species and activity (21.3's Table 1), formaldehyde's 3A<sub>1</sub> + B<sub>1</sub> + 2B<sub>2</sub> (21.3's Worked example), methane's A<sub>1</sub> + E +
2T<sub>2</sub> (21.3's entry): do not reduce any of them again, and choose your Worked example's molecule so it is not formaldehyde (or, if formaldehyde is the
best registry case, assign its bands by group frequencies and cite 21.3 for its species, without repeating the count). Section 20.4 owns water's harmonic
frequencies at three levels of theory, the scale factor and the misconception on harmonic against measured; 15.3 owns reduced masses.

**Chapter-wide rules for Chapter 22** (all five packets carry them):

- **Units.** Wavenumbers in cm⁻¹; microwave line frequencies in GHz (with *ν* = *cν̃*, 13.1's relations, cite); bond lengths in pm (the registry stores Å:
  multiply by 100 in the script); level energies against *k*<sub>B</sub>*T* as a ratio or with *k*<sub>B</sub>*T*/*hc* in cm⁻¹ (script); dissociation
  energies in kJ mol⁻¹ to 0.1 and in eV to three decimals, as Chapter 19 prints them; dipole moments in D (19.4); molar absorption coefficients in
  L mol⁻¹ cm⁻¹; concentrations in mol L⁻¹. Wavelengths of infrared light in μm where the climate literature uses them, with the wavenumber beside it.
  Mole fractions in the atmosphere in parts per million (ppm, defined once as μmol mol⁻¹).
- **Room temperature is 298 K** (as 15.3 and 16.3 print it; `s153-T`, `s163-T`), 298.15 K only where the standard temperature is meant
  (`spec/formatting.md` §7). Earth's mean surface temperature and a high-altitude temperature come from the registry (`materials.earth`,
  `materials.us_standard_atmosphere`, Chapter 0's keys).
- **Constants** in the text at four figures; more digits only inside a chain that needs them, and the text says so where it happens. Nuclide masses from the
  registry's `nuclides` entries (H-1, H-2, C-12, O-16).
- **Four-digit numbers ungrouped** (3657, 2349); five-digit numbers in prose with a comma (12,400); **never a `\val` key whose value carries a thousands comma
  inside `\SI` or `\num`** (siunitx reads it as a decimal point): for such keys write `\val{key}~\si{unit}`, and run `tools/si_comma_check.py`.
- **Measured, computed by our script, or computed in a benchmark database:** text and captions say which. A computed stick spectrum is "computed from the
  measured constants", never shown as a measured spectrum; no band shapes are invented. Psi4 results are "computed with Psi4 at the B3LYP/cc-pVTZ level"
  (20.4's wording).
- **Equilibrium bond length *r*<sub>e</sub>** (lowercase, as 15.3, 16.3 and the registry write it); Chapter 19's *R*<sub>e</sub> is the same quantity. *R*
  never means the gas constant in Chapter 22.
- **Degeneracy is never *g*** (notation.md §6: *g* is the *g*-factor in Part IV; degeneracy *g* is Part V's): say "a degenerate pair" or "doubly
  degenerate" in words. The g and u labels (upright, from inversion) are not the *g*-factor: they are 19.3's labels.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms of §4 below.
- **Measured ionization energies**, if any appear, at 0.001 eV; *a*<sub>0</sub> = 52.92 pm in arithmetic (Part III conventions; unlikely here).

**Overlap with Part III and Chapters 23–24 (cite by label only).**

- **20.4** (`sec-ch20-correlation`): harmonic frequency and scale factor (terms); water's modes numbered *ν̃*<sub>1</sub>, *ν̃*<sub>2</sub>, *ν̃*<sub>3</sub>
  and named; Table 20.6 (`tab-ch20-cor-freq`: measured fundamentals, experimental harmonic values, HF, B3LYP and CCSD(T)); Table 20.7 and the Psi4 run
  (`book/compute/ch20/ch20_04_psi4.json`, frequencies and `irreps_as_printed`); the misconception on harmonic against measured. **Assign, do not
  recompute**: you add the drawings and the activity; cite the table.
- **15.3** (`sec-ch15-oscillator`): reduced mass, `eq-ch15-osc-mu`, `eq-ch15-osc-omega`, the H<sub>2</sub>/D<sub>2</sub> comparison: the basis of group
  frequencies and of the O–D shift.
- **13.2** (`sec-ch13-photons`): blackbody radiation, Planck distribution, Wien's displacement law (terms), `eq-ch13-pho-planck`, `eq-ch13-pho-wien`, the In
  practice "Warm bodies glow in the infrared" (the human body's peak), Table 13.1 and Figures 13.5–13.6. Earth's glow is the same physics: cite, and do not
  repeat 13.2's In practice.
- **0.3** (`sec-ch00-estimates`): the barometric formula and Figure 0.4 (`fig-ch00-est-pressure`, the U.S. Standard Atmosphere): the colder high air of your
  greenhouse sentence; cite for where the temperature numbers come from.
- **1.1** (`sec-ch01-ideal`): Table 1.1 (`tab-ch01-ide-air`, dry air); **10.1** (`sec-ch10-rates`) and **10.4** (`sec-ch10-arrhenius`): the In practice boxes on
  methane and the hydroxyl radical, methane in cold air (methane's lifetime in the atmosphere): one clause at most if you mention methane as a greenhouse gas.
- **20.1** (`sec-ch20-hybrids`): water's shape and orbitals; **19.1**: bond angles (Table 19.1).
- **23.1** (`sec-ch23-transitions`): electronic spectra and chromophores; an organic compound's ultraviolet color is not yours.

**After this section (forward links).** None needed: this is the chapter's last section. If one fits, it may go only to 23.1, the next section, and only if
23.1 delivers it; prefer none.

## 3. Prerequisites the reader brings

From 21.1–21.3 and 22.1–22.4 (parallel): point groups and inversion; species, activity rules, normal mode and 3*N* − 6; the transition dipole; the gross
rule and the fundamental; polarizability and Raman lines. Part III: reduced mass (15.3), Planck's law and Wien's law (13.2), water's harmonic frequencies
(20.4). General chemistry and organic chemistry: infrared spectra with C=O, O–H and C–H bands read from a chart; the greenhouse effect as a phrase.

## 4. Notation (`spec/notation.md`)

**Listed:** *ν̃* (§6), with mode numbers *ν̃*<sub>1</sub>, *ν̃*<sub>2</sub>, *ν̃*<sub>3</sub> as 20.4 writes them; **μ** bold dipole (§6); *μ* reduced mass
plain (§5); *k*<sub>B</sub>, *h*, *c* (§2); *T* temperature.

**Not in notation.md; use these forms and list them in your note:**

- ***N*** for the number of atoms in 3*N* − 6 (`eq-ch22-nor-count`; 21.3 uses the same); *N*<sub>A</sub> keeps its subscript.
- CO<sub>2</sub>'s modes: *ν̃*<sub>1</sub> symmetric stretch, *ν̃*<sub>2</sub> bend, *ν̃*<sub>3</sub> antisymmetric stretch (the spectroscopists' numbering,
  as 20.4 used for water; say once that the numbers are labels, not quantum numbers).
- ***α*** for the polarizability only if you need the symbol (22.4's); in words otherwise.
- **The spectral radiance** of Figure 2, if plotted per wavenumber: name it in words in the axis label ("emitted power per unit area and wavenumber") or
  propose a symbol; 13.2's *ρ*(*λ*, *T*) is an energy density per wavelength, and the per-wavenumber form peaks at a different place: see §6.
- No symbol for the radiative forcing (the In practice gives it in W m⁻² in words).

**Collisions:** *N* atoms against populations *N*<sub>u</sub> (22.1, another section); *ν̃*<sub>1</sub> (mode label) against 22.4's band origin
*ν̃*<sub>0</sub> (another section); g and u labels (upright) against the *g*-factor (italic, not used here); **μ** bold against *μ* plain; *T* temperature
only.

**Terms** (`\term` once each): degrees of freedom (in the sense of independent coordinates; say once, in a clause, that 7.4's phase rule uses "degrees of
freedom" for something else, the variables that can be changed independently: check how 7.4 words it and do not contradict it), exclusion rule, group
frequency, greenhouse gas (optional), symmetric stretch, antisymmetric stretch, bend (optional, if not already plain words). Do not `\term` normal mode (21.3),
harmonic frequency, scale factor (20.4), polarizability (22.4), fundamental (22.3), blackbody radiation, Planck distribution (13.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 21–22 values are being added now by a registry agent: read **in full** `work/ch21/registry_values.md` (it covers Chapters 21 and 22) and its
numbers check `work/ch21/flags_registry.json` before you finalize any number; decide in your script how to handle any finding that touches you and say so in
your note. Earlier registries: `work/ch13`, `work/ch15`, `work/ch17`, `work/ch19` (each with `registry_values.md` and `flags_registry.json`; water's data for
20.4 are described in `work/ch19`).

**What this section needs** (the note gives the keys and values; do not copy values from anywhere else):

- **Water's measured fundamentals** (`species.H2O.vibrational_frequencies_cccbdb`, 20.4's key) and **CO<sub>2</sub>'s** (CCCBDB or NIST, to be added), with
  which are infrared and which Raman active as the source lists them.
- **Mode displacements for Figure 1.** Psi4 is installed on the build machine (20.4 ran it; `book/compute/ch20/ch20_04_psi4.py` and its JSON show how a run is
  recorded). Either run Psi4 frequency calculations for H<sub>2</sub>O and CO<sub>2</sub> at 20.4's level (B3LYP/cc-pVTZ) and store the normal-mode vectors
  in a JSON beside your script, with date, version and level, as 20.4 did (say in the caption "computed with Psi4"); or compute the modes from a simple
  harmonic force field fitted to the measured fundamentals (say so). Arrows drawn to scale from the vectors, not by hand. If neither works in your session,
  fall back to a TikZ schematic of the arrows (flag it for human review) and say so in your note.
- **Group frequencies for Table 1**: measured fundamentals of the C=O stretch, the O–H stretch and the C–H stretch in a few molecules each (for example
  formaldehyde, acetaldehyde, acetone and acetic acid for C=O; water, methanol and ethanol for O–H; methane, ethane and benzene for C–H), from an open
  source the registry agent records (NIST's Shimanouchi tables via the WebBook or the CCCBDB; not a copyrighted correlation chart). The table is built from
  these measured values, not from a textbook's ranges.
- **The Worked example's spectrum**: the measured fundamentals (and relative intensities, if the source gives them) of one small organic molecule, from the
  same source (methanol, acetone or acetic acid; the note decides). No spectrum image is downloaded.
- **Earth and the atmosphere**: Earth's mean surface temperature and a stratospheric or upper-troposphere temperature (`materials.earth`,
  `materials.us_standard_atmosphere`), today's CO<sub>2</sub> mole fraction with its date and a pre-industrial value, and, for the In practice, the radiative
  forcing of CO<sub>2</sub> since pre-industrial times (an assessment report, with source and year). An open measured spectrum of Earth's outgoing infrared
  (from a satellite) is the ideal Figure 2; if the registry agent finds none under an open license, Figure 2 is the computed model of §10.
- Constants `constants.h`, `c`, `k_B`; nuclide masses for the O–H/O–D estimate.

**Missing.** A value you need that is not there is proposed in your note with its source and added to SB's registry with full source, never typed into the
text. Every number reaches the text through `\val{s225-…}` from `compute/ch22/ch22_05.py`. Values earlier chapters printed are recomputed from the registry in
your own script (water's fundamentals with 20.4's rounding). In matplotlib labels write ν̃, μm and the like as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

From the outline: **counting degrees of freedom** (`mathnote`, one to four sentences, at `eq-ch22-nor-count`): each atom needs three coordinates, so *N* atoms
need 3*N*; three of these combinations move the center of mass (translation) and three turn the molecule as a rigid body (rotation), and what is left changes
the shape; a linear molecule has only two rotations that move its atoms, because turning it about its own axis moves no nucleus, which leaves 3*N* − 5. One
clause on 7.4's different use of the phrase (§4).

No other Math note is required. If Figure 2 is plotted per wavenumber, one sentence in the text or the caption must say that the peak of a distribution depends
on the variable it is plotted against (13.2's Wien's law gives the peak per wavelength; per wavenumber the peak lies at a longer wavelength), so that a careful
reader does not find a contradiction with 13.2; compute both peaks in the script.

## 7. References to imitate for form, not content

`book/src/ch20_04.tex` (read its frequency subsection and Table 20.6 in full: you build on them), `book/src/ch13_02.tex` (Planck's law, Wien's law, the In practice on
warm bodies, figures of blackbody curves), `book/src/ch15_03.tex` (Table 15.3 and the reduced-mass argument), `book/src/ch11_02.tex` (a figure of measured data
with a finding-first caption), their practice and solution files, and `book/compute/ch20/ch20_04.py` with `ch20_04_psi4.py` (how a Psi4 run is scripted and stored).
The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch22_05.tex` | replace the placeholder; starts `\section{Normal modes of polyatomic molecules}\label{sec-ch22-normalmodes}` (numbers as 22.5) |
| `SB/src/ch22_05_practice.tex` | `\practicegroup{sec-ch22-normalmodes}`, then `\practiceitem{prc-ch22-nor-…}{…}` and `\challengeitem{chl-ch22-nor-…}{…}` |
| `SB/src/ch22_05_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch22/ch22_05.py` | every number; writes `SB/compute/out/ch22_05.tex`, figures, CSV (and a Psi4 helper script and its JSON if you run Psi4) |
| `SB/figures/` | figures named `ch22_05_*`; TikZ sources in `SB/figures/src/` |
| `work/ch22/22-05/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P22.n and C22.n); the record of the macros, file names and label prefixes is
`work/practice_challenges_conversion.md` (authoritative). Each solution ends with a one-line `\answer{…}` (`spec/formatting.md` §10, 2026-11-15); the macro is not
yet defined in the style files, so write that line as "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `nor-`: `eq-ch22-nor-…`, `fig-ch22-nor-…`, `tab-ch22-nor-…`, `ex-ch22-nor-…`, `der-ch22-nor-…`, `prc-ch22-nor-…`,
`chl-ch22-nor-…`. `\val` keys start with `s225-`. Number the count (`eq-ch22-nor-count`). Label the figures `fig-ch22-nor-modes` and `fig-ch22-nor-earth`, the
table `tab-ch22-nor-groups`, the Worked example `ex-ch22-nor-assign`. Do not edit the chapter file `SB/src/ch22.tex`, the opener stub, the placeholders,
Chapters 0–20, the style files or the build scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code
listings (a Psi4 input, if you run one, stays in the script, not the text; 20.4 owns the book's one listing).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe audit, headless: copy `tools/axe/axe.min.js` into
`SB/html/`, copy `tools/axe/audit_all.js` to `SB/axe_audit.js` and set its `FILTER` line there (never edit the shared file; other writers audit at the same time)
to `/^(Ch22\.S5|Ch22|Ch22\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, then run from ROOT
`node tools/axe/headless_axe.mjs http://localhost:8770/sandboxes/s225/html/index.html sandboxes/s225/axe_audit.js sandboxes/s225/axe_result.json` and read the
result; remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing
answers, start it, and never stop a server you did not start. Run `python -I tools/column_gaps.py sandboxes/s225/book_print.pdf --pages a-b` from ROOT with your
section's printed pages and fix any column that ends more than 10 percent of the text height short because of your content. Run
`python -I tools/si_comma_check.py sandboxes/s225` and `python -X utf8 -I tools/prose_stats.py sandboxes/s225/src/ch22_05.tex` and meet `spec/voice_textbook.md` §6.
Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with "perhaps a missing \item", your
section lacks its `\keyidea`. Check that MathML and the HTML read 3*N* − 6, *ν̃*<sub>1</sub>, and the g and u labels sensibly. Table 1 needs a marked header row, at
most six columns, quantity-calculus headings (*ν̃*/cm⁻¹) and right-aligned numeric cells in HTML; it must fit at 320 px (if it does not, split it into one table
per group, or put the molecules in rows and the three groups in columns). Figure 1 draws arrows: give each mode's arrows a long description (which atom moves which
way, relative lengths) and keep the arrows distinguishable without color. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this order:

- **Lead, as text.** After the entry (§11): a molecule of *N* atoms vibrates in 3*N* − 6 independent patterns (3*N* − 5 if it is linear), each with its own
  frequency; a pattern absorbs infrared light if it changes the dipole and scatters Raman light if it changes the polarizability, which symmetry decides, and
  some bonds keep nearly the same frequency in every molecule, which is how an infrared spectrum identifies a compound and how CO<sub>2</sub> holds heat.
- **Counting the ways to move, as text with the Math note.** `eq-ch22-nor-count`; the counts (script); 21.3 cited for the term and its count by symmetry.
- **The modes of water and carbon dioxide, as text with Figure 1.** Water's three modes drawn, assigned to 20.4's numbers and measured fundamentals (cite Table
  20.6, do not reprint it); CO<sub>2</sub>'s four, with the bend's degenerate pair; the entry closed: the bend and the antisymmetric stretch make a dipole that
  oscillates although the molecule at rest has none (22.3's gross rule applied to a polyatomic molecule, cite), while the symmetric stretch keeps the molecule
  centrosymmetric and absorbs nothing. Measured infrared wavenumbers of CO<sub>2</sub> (registry).
- **What symmetry lets the spectrum show, as text.** Infrared and Raman activity from 21.3 and 22.4 (cite); the exclusion rule (term) with CO<sub>2</sub>; water
  as the counterexample without *i*; the Fermi-resonance caveat in one hedged sentence if you print CO<sub>2</sub>'s Raman bands.
- **Groups that keep their frequency, as text with Table 1.** Group frequency (term); why (masses and stiffness, 15.3 cited); Table 1; the isotope check.
- a **Worked example** (`ex-ch22-nor-assign`): "Which bands of [methanol, acetone or acetic acid] belong to which groups?" Data: its measured fundamentals (registry),
  presented as a short list or a stick plot within the box if it fits. Method: count the modes (3*N* − 6, script), then match the high-wavenumber bands to O–H,
  C–H and C=O stretches by Table 1, and leave the many bands below about 1500 cm⁻¹ as the molecule's own pattern (the region chemists call the fingerprint, in a
  clause without a `\term` unless you want one). Answer: three or four assignments with their wavenumbers (script). What the student would ask: why the bands
  below 1500 cm⁻¹ cannot be assigned bond by bond (they mix many atoms' motions). Your turn: a second molecule's C=O band against Table 1, or which of two isomers
  a given band list belongs to (answer in brackets).
- a **Common misconception** worded as the wrong idea: "A common reading of a group frequency is that the C=O band is the vibration of the C=O bond alone, with
  the rest of the molecule standing still." Reply: every normal mode moves every atom, more or less; a group frequency stays put because the group's motion
  dominates that mode and its partners in the molecule move little (masses and stiffness), and when two groups of similar frequency sit side by side they mix
  and the bands shift (one example from the registry if it supplies one, for example the two C=O bands of an anhydride or of acetic acid's dimer; otherwise in
  words). "Not X but rather Y" if it reads naturally. The chapter varies its openers: 22.1 "It is tempting to think …", 22.2 "Some students expect …", 22.3 "A
  common reading of a weak overtone is …", 22.4 "Some students picture …". (22.3 and you both use "A common reading of …": change yours to "It is easy to suppose
  …" or another opener if the chapter reader asks.)
- **Greenhouse gases, as text with Figure 2.** §2; the emission peak per wavenumber at Earth's surface temperature from the script, against CO<sub>2</sub>'s bend
  wavenumber; N<sub>2</sub>, O<sub>2</sub> and Ar silent (22.3); H<sub>2</sub>O and CH<sub>4</sub> as other absorbers in a clause.
- an **In practice** (`\begin{practice}{The greenhouse effect in numbers}` or a better title): today's and the pre-industrial CO<sub>2</sub> mole fractions and the
  radiative forcing they imply (registry, assessment report with year), in two or three sentences; no projections of temperature. Under 150 words.

Box count: Worked example, Common misconception, In practice (three; never two of a type adjacent).

Figures and table:

1. **The normal modes of water and carbon dioxide** (`fig-ch22-nor-modes`): each molecule's atoms as circles with arrows for each mode (water's three, CO<sub>2</sub>'s
   symmetric stretch, one of the two bends with a note that a second bends in the perpendicular plane, the antisymmetric stretch), drawn from computed displacements
   (§5) in matplotlib, or in TikZ from the script's values file; each mode labeled with its name, its number and its measured wavenumber, and "infrared", "Raman"
   or both. Message: in each mode every atom moves, the arrows keep the center of mass fixed, and only the modes that change the dipole absorb. Long description:
   every mode, every atom's arrow direction and relative length. CSV of the displacement vectors.
2. **Earth's outgoing infrared and CO<sub>2</sub>'s bend** (`fig-ch22-nor-earth`): if an open measured spectrum exists, the measured spectrum with the Planck curves
   for the surface and for the colder high air (computed from 13.2's law) and the bend marked; otherwise a **computed model**: the two Planck curves per wavenumber
   (surface temperature and a high-altitude temperature, registry), the region around CO<sub>2</sub>'s bend shaded where emission to space follows the lower curve,
   said in the caption to be a schematic model, not a measured spectrum. Message: at the wavenumbers where CO<sub>2</sub> absorbs, Earth sends less infrared to space,
   because what escapes there comes from colder air. CSV. If the computed model reads as a claim about the real spectrum's shape, cut the shading to a marked band
   and say "where CO<sub>2</sub> absorbs strongly"; do not invent a band shape.
3. **Table 1** (`tab-ch22-nor-groups`): group, molecule, measured fundamental *ν̃*/cm⁻¹ (registry), with three groups (C=O, O–H, C–H) and two to four molecules each.
   Caption finding first: "The C=O, O–H and C–H stretches stay within about … cm⁻¹ of their own values from one molecule to the next (measured fundamentals of the gas
   phase)." Gas-phase values; say in a clause that hydrogen bonding in liquids lowers the O–H band (no number unless sourced).

Practice items 4–8, practicing the section's ideas inside chemical questions, for example: the number of vibrations of NH<sub>3</sub>, CH<sub>4</sub>, C<sub>2</sub>H<sub>2</sub>,
HCN and benzene (a (Math skill) item on the count, with the linear cases); which of CO<sub>2</sub>'s and of SO<sub>2</sub>'s vibrations appear in the infrared and which
in the Raman spectrum, and why SO<sub>2</sub> has no exclusion rule; the O–D stretch of D<sub>2</sub>O or CH<sub>3</sub>OD estimated from the O–H stretch by the reduced-mass
ratio and compared with the measured value (registry, if stored); which of N<sub>2</sub>, O<sub>2</sub>, Ar, H<sub>2</sub>O, CO<sub>2</sub>, CH<sub>4</sub> and N<sub>2</sub>O are
greenhouse gases and by what rule; the wavelength in μm of CO<sub>2</sub>'s bend and of the peak of Earth's emission per wavelength (Wien, 13.2) and per wavenumber;
assigning the C=O, O–H and C–H bands of a second organic molecule from its measured list. Challenges 1–3, for example: the ratio of Earth's Planck emission at CO<sub>2</sub>'s
bend wavenumber at the surface temperature and at a high-altitude temperature (registry temperatures), and what that ratio means for the energy leaving at that
wavenumber; why acetylene, which is linear and centrosymmetric, shows its C≡C stretch in the Raman spectrum only, and its C–H stretches split between the two spectra
(the exclusion rule, with registry values if stored); the zero-point energy of CO<sub>2</sub> from its four fundamentals (the bend counted twice, harmonic estimate said so;
cite 15.3). Each with a full worked solution whose numbers come from the compute script. Vary contexts (the atmosphere, organic analysis, forensic or pharmaceutical
identification, the laboratory). Avoid recomputing 20.4's harmonic frequencies or scale factors and 21.3's reductions.

**Interactives.** None in the text. In your note, name where one would go: an animation of each normal mode of water and CO<sub>2</sub>, with the oscillating dipole drawn
beside the molecule (Figure 1 is its static equivalent), and an infrared spectrum of an organic molecule whose bands the student clicks to see the mode.

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put long qualifications after it rather than between subject and
verb or verb and object; short fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** CO<sub>2</sub> has no dipole, yet it absorbs infrared light strongly enough to warm the planet; how do the vibrations of a polyatomic molecule decide what
  its infrared and Raman spectra show, and how do chemists read a compound from them?
- **Answer:** A molecule of *N* atoms has 3*N* − 6 normal modes (3*N* − 5 if linear); a mode absorbs if it makes the dipole oscillate, as CO<sub>2</sub>'s bend and
  antisymmetric stretch do, and scatters if it changes the polarizability, and a center of inversion keeps the two lists apart; light H atoms and stiff double bonds
  give group frequencies that identify a compound; CO<sub>2</sub>'s bend absorbs near the peak of Earth's infrared glow.
- **Steps** (one per subsection):
  1. Counting the ways to move (the Math note; 3*N* − 6, 3*N* − 5).
  2. The modes of water and carbon dioxide (Figure 1; the entry closed).
  3. What symmetry lets the spectrum show (the exclusion rule).
  4. Groups that keep their frequency (Table 1; the Worked example; the misconception).
  5. Greenhouse gases (Figure 2; In practice).
- **Entry: 22.3's puzzle closed.** Section 22.3 left open why CO<sub>2</sub>, with no dipole, absorbs; the answer, in the first paragraph, is that two of its four vibrations
  make a dipole as they move (measured band wavenumbers from the script). By the end of the first page the reader knows that the section generalizes this to any molecule
  and ends with the greenhouse effect. The other Chapter 22 entries differ: 22.1 opens with a result in a table (CO's three ladders), 22.2 with a historical episode read
  backward (16.3's CO line), 22.3 with the puzzle you close, 22.4 with a picture (the HCl band at high resolution).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **20.4** (`sec-ch20-correlation`): harmonic frequency, scale factor, geometry optimization, level of theory (terms); Table 20.6 (`tab-ch20-cor-freq`), Table 20.7
  (`tab-ch20-cor-run`), the Psi4 listing and its checks (water's bend first in Psi4's list), the misconception on harmonic frequencies; Example 20.4 (`ex-ch20-cor-cost`,
  the cost of a larger molecule); In practice "When the calculation will not run".
- **13.2** (`sec-ch13-photons`): blackbody, Planck distribution, Wien's displacement law (terms), `eq-ch13-pho-planck`, `eq-ch13-pho-wien`, Table 13.1 (stars), Figure 13.6
  (the cosmic microwave background), In practice "Warm bodies glow in the infrared".
- **15.3** (`sec-ch15-oscillator`): reduced mass, `eq-ch15-osc-mu`, Table 15.3, the H<sub>2</sub>/D<sub>2</sub> comparison; **19.1** (`sec-ch19-pairbond`): bond angles of
  CH<sub>4</sub>, C<sub>2</sub>H<sub>4</sub>, C<sub>2</sub>H<sub>2</sub>, NH<sub>3</sub>, H<sub>2</sub>O (Table 19.1).
- **0.3** (`sec-ch00-estimates`): `eq-ch00-est-baro`, Figure 0.4 (`fig-ch00-est-pressure`, the U.S. Standard Atmosphere); **1.1** (`sec-ch01-ideal`): Table 1.1 (dry air).
- **10.1** (`sec-ch10-rates`) and **10.4** (`sec-ch10-arrhenius`): In practice "Methane and the hydroxyl radical" and "Methane in cold air" (methane's chemistry in the
  atmosphere; context only).
- **2.3** (`sec-ch02-heatcap`): Figure 2.7 (`fig-ch02-cap-gases`, a gas whose molecules vibrate easily has a heat capacity that grows with temperature; CO<sub>2</sub> among them)
  and **2.4** (`sec-ch02-adiabatic`): Table 2.2 (CO<sub>2</sub>'s heat-capacity ratio below its simple model value): your low-wavenumber bend is the reason; one clause, cited.
- **7.4** (`sec-ch07-binary`): the phase rule's degrees of freedom (Practice item `prc-ch07-bin-dof`): a different meaning of the phrase.

Molecules and data already used elsewhere: water's three fundamentals and harmonic values (20.4), CO<sub>2</sub>'s thermodynamics (Part I), methane's atmospheric chemistry
(10.1, 10.4). Nothing on polyatomic normal modes drawn, the exclusion rule, group frequencies or the spectroscopy of the greenhouse effect exists before Chapter 22.
