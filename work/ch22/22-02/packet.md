# Section packet: 22.2 Rotational spectra

Chapters 21–22 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited. Part IV (Chapters 21–24) is being packeted and written in parallel, so no Part IV
section exists in `book/` yet. You work only in your sandbox `sandboxes/s222/` (called SB below), a
**short book** (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part IV only, and its
references into Chapters 0–20 print the right numbers as plain text, without links. Read Chapters 0–20
in `ROOT/book/src`. Every other Part IV section is a heading-only placeholder while it is written; cite
it only as `Section~\ref{sec-…}`. Your prompt carries the common block `work/prompts/writer_common_v4.md`;
where this packet and the rule files differ, the rule files win. Part IV belongs to semester 2.

Several Part III titles changed on 2026-11-15 under the revised rule 4 (15.3 is now "The harmonic
oscillator", 20.1 "Hybrid and delocalized orbitals", 20.4 "Correlation and density functionals";
`work/book_map.md` still prints some older titles). Cite sections by label, never by title.

## 1. Assignment

- **Section:** 22.2 *Rotational spectra*, Chapter 22 *Rotational and vibrational spectra*, the second of five
  sections. **It delivers the first example of the chapter's "Why it matters"** (the bond length of a molecule
  in an interstellar cloud).
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840) including
  boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for the target
  itself; a writer who ends below it says why in the writer note. A fair split: 250 words on the lead and the entry;
  400 on levels in wavenumbers and *B̃*; 450 on the three kinds of rotor with the Math note; 450 on the selection
  rules and the line pattern; 650 on the bond length with the Worked example and Table 1; 650 on distortion and
  intensities with Figure 1; 200 on the misconception; 150 on the In practice box.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 22.2 | Rotational spectra | 4 | Rigid-rotor levels in wavenumbers and the rotational constant *B̃* (levels from Section 16.3); linear, symmetric and spherical rotors in brief; the gross selection rule (a permanent dipole) and Δ*J* = ±1; line spacing 2*B̃* and bond lengths from spectra; centrifugal distortion; line intensities from degeneracy and the Boltzmann factor; the CO line of Section 16.3 extended to the molecules found in space since | Moments of inertia of polyatomic molecules (the diatomic case cited from Section 16.3) |

- **Section structure** (`outline/part4_sections.md`, draft 0.1), kept: Key idea "A polar molecule absorbs microwaves
  in lines spaced by twice its rotational constant, and the spacing gives its bond length to better than a thousandth
  of a nanometer." Entry: a historical episode (16.3's CO line from the Orion Nebula). Subsections in order:
  rotational levels in wavenumbers; linear, symmetric and spherical rotors; only polar molecules, one step at a time;
  from line spacing to bond length; lines that close up and lines that grow and fade. **Sharpened here:** (1) 16.3
  already computed CO's *J* = 1 ← 0 line from its *r*<sub>e</sub> and found it slightly too high, with the reason
  (the molecule in its lowest vibrational level samples a longer bond). Your Worked example runs the other way, from
  the measured lines to the bond length *r*<sub>0</sub>, and closes that small gap: it must not repeat 16.3's forward
  calculation. (2) The entry recalls 16.3's episode in a sentence or two, without retelling it, and turns to the new
  question; the In practice box then gives the count of molecules found in space since (registry), so that entry and
  box do not tell the same story. (3) "Better than a thousandth of a nanometer" in the Key idea is a claim about
  precision: keep it only if the script's uncertainty from the registry's line positions supports it, otherwise
  reword the Key idea and say so in your note.
- **Title** (rule 4, revised 2026-11-15): standard name, kept. Avoid borrowed subsection headings such as "Pure
  rotation spectra", "Rotational energy levels", "Microwave spectroscopy", "Rotational Raman spectra", "Nuclear
  statistics and rotational states", "Centrifugal distortion" alone (Atkins 11B, from memory, not a checked contents
  page) and Engel & Reid's "The Rotational Spectrum of a Diatomic Molecule". Headings that state the physics are
  better ("Rotational levels in wavenumbers", "Three kinds of rotor", "Only polar molecules, one step at a time",
  "From line spacing to bond length", "Lines that close up and lines that fade").
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "the bond length of a molecule in an
  interstellar cloud, the greenhouse effect of CO<sub>2</sub> and the identity of an unknown organic compound are all
  read from where and how strongly molecules absorb infrared and microwave light." **You deliver the first**: a bond
  length read from rotational lines, for a molecule nobody can touch. Do not repeat the opener's sentence.

## 2. Neighbors

**Before and after this section (Chapter 22):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 22.1 | Absorbing and scattering light | 5 | Absorption, spontaneous and stimulated emission; Raman scattering in outline; the Beer–Lambert law as a spectroscopist uses it (building on Section 10.1) and the molar absorption coefficient; the transition dipole moment as the origin of selection rules (atomic rules of Section 17.3 recalled); populations of the lower and upper levels from the Boltzmann factor; line widths from Doppler and lifetime broadening. The electromagnetic spectrum and unit conversions are cited from Section 13.1, not repeated | log<sub>10</sub> of a ratio (absorbance); why the integral of an odd function vanishes |
| 22.3 | Vibrations of diatomic molecules | 4 | Harmonic levels in wavenumbers and force constants (Section 15.3); the gross selection rule (a changing dipole) and Δ*v* = ±1; anharmonicity and *x*<sub>e</sub> on the Morse curve of Section 19.1; overtones; *D*<sub>0</sub> and *D*<sub>e</sub> from the vibrational levels (Birge–Sponer), checked against Section 19.1's values | A quadratic in the quantum number; extrapolating a line to its zero |

22.1 (`sec-ch22-light`) and 22.3 (`sec-ch22-vibration`) are written at the same time and are placeholders in SB. Cite
22.1 for the transition dipole moment, the gross and specific selection rules (terms), the population ratio from the
Boltzmann factor and the line widths; cite 21.1 (`sec-ch21-pointgroups`) for the rule that a molecule with a center of
inversion or several high-order axes has no dipole. Planned Key ideas (not final): 22.1, a molecule absorbs or emits
light only between two levels whose energy gap matches the photon and whose transition dipole is not zero, and how many
molecules can absorb is set by the Boltzmann population of the lower level; 22.3, a molecule absorbs infrared light when
its vibration changes its dipole, the main band gives the force constant, and the anharmonic overtones give the depth of
the well. **22.1 points to you once** ("for a rotating molecule the two rules become a permanent dipole and Δ*J* = ±1"):
deliver that.

**Who owns what in Chapter 22.** All five sections are written at the same time, each in its own sandbox. Cite the others
only by section label, never their equations, figures, tables, boxes or `\val` keys. The owners are the same in all five
packets; the detail in each row varies with what your section needs.

| Topic | Owner |
| --- | --- |
| Absorption, spontaneous emission, stimulated emission (terms; rates in words); Rayleigh and Raman scattering (terms, one paragraph); Table 1 of spectral regions and the motions they probe; the Beer–Lambert law (term), absorbance, molar absorption coefficient, path length; Math note on log<sub>10</sub> of a ratio; transition dipole moment (term), gross and specific selection rules (terms), Math note on odd functions; the atomic Δ*l* = ±1 recalled; population ratio from the Boltzmann factor; line width, Doppler broadening, lifetime broadening (terms); CO's three ladders | 22.1 |
| **Rotational terms in wavenumbers, rotational constant *B̃* (term); linear, symmetric and spherical rotors (terms); moments of inertia of polyatomic molecules (Math note); permanent dipole, Δ*J* = ±1, lines at 2*B̃*(*J* + 1); *r*<sub>0</sub> from *B̃*<sub>0</sub> against 16.3's *r*<sub>e</sub>; centrifugal distortion *D̃* (term); intensities from (2*J* + 1) and the Boltzmann factor, the most intense line; CO's spectrum; molecules in space** | **22.2** |
| Vibrational terms in wavenumbers; harmonic wavenumber (15.3's); a changing dipole and Δ*v* = ±1 from the oscillator's parity; fundamental, anharmonicity, Morse potential, overtone, hot band (terms); *x*<sub>e</sub>; Birge–Sponer extrapolation (term); *D*<sub>0</sub>, *D*<sub>e</sub> checked against 19.1; N<sub>2</sub> and O<sub>2</sub> silent in the infrared; HCl's anharmonicity | 22.3 |
| P, R and Q branches (terms), band origin; the HCl band with its chlorine isotopes; *B̃*<sub>0</sub>, *B̃*<sub>1</sub> by combination differences (Math note); polarizability (term), Stokes and anti-Stokes lines (terms), Raman shift; rotational Raman (Δ*J* = ±2) and vibrational Raman; N<sub>2</sub> and O<sub>2</sub> in Raman spectra; nuclear spin statistics (intensity alternation) | 22.4 |
| Normal modes in full (21.3 terms them), 3*N* − 6 and 3*N* − 5 (Math note: counting degrees of freedom); the modes of CO<sub>2</sub> and H<sub>2</sub>O drawn; infrared and Raman activity applied from 21.3; exclusion rule (term); group frequencies (term) and Table; an organic infrared spectrum assigned; the CO<sub>2</sub> bend and Earth's outgoing infrared | 22.5 |

So in this section:

- **The rotational constant *B̃*** (`\term`), with `eq-ch22-rot-B`, *B̃* = *ħ*/(4π*cI*) (equal to *h*/(8π<sup>2</sup>*cI*)),
  and the terms *F̃*(*J*) = *B̃J*(*J* + 1) (`eq-ch22-rot-terms`) from 16.3's `eq-ch16-rot-rotor` divided by *hc*. 22.4 uses
  your *F̃*(*J*) and *B̃*<sub>*v*</sub> by citation of the section; define *B̃*<sub>0</sub> (the constant measured in the lowest
  vibrational level) and *B̃*<sub>e</sub> (at the bottom of the well) in one or two sentences, because your bond length is
  *r*<sub>0</sub> and 16.3's was *r*<sub>e</sub>. Leave the interaction of rotation with vibration (*B̃*<sub>1</sub> <
  *B̃*<sub>0</sub>) to 22.4.
- **Rotors.** Linear, symmetric and spherical rotors (terms) in brief, with their moments of inertia (Math note): a linear
  molecule has one moment of inertia and one *B̃*; a symmetric rotor (NH<sub>3</sub>, CH<sub>3</sub>Cl) has two distinct
  moments, and its levels need a second quantum number for the rotation about the symmetry axis (name it in words; no symbol
  unless you need it, then propose *K*); a spherical rotor (CH<sub>4</sub>, SF<sub>6</sub>) has no dipole by symmetry (21.1) and
  no rotational spectrum. The general asymmetric case (water) in a clause. No symmetric-rotor energy formula is required; if you
  print one, keep it to one display.
- **Selection rules.** The gross rule (a permanent dipole, 22.1's term, cite) and Δ*J* = ±1 (the photon's unit of angular
  momentum, as 17.3 argued for atoms, cite), giving lines at 2*B̃*(*J* + 1) (`eq-ch22-rot-lines`) spaced by 2*B̃*. Show the
  ladder and the lines together (Figure 1 or a small panel).
- **Intensities.** The population of each level from 22.1's ratio (cite), with the factor (2*J* + 1) for the states of level *J*
  (16.3's degeneracy, cite) and the Boltzmann factor: *N*<sub>*J*</sub>/*N*<sub>0</sub> = (2*J* + 1) exp(−*hcF̃*(*J*)/*k*<sub>B</sub>*T*)
  (`eq-ch22-rot-pop`), its maximum at *J*<sub>max</sub> ≈ (*k*<sub>B</sub>*T*/2*hcB̃*)<sup>1/2</sup> − ½ (`eq-ch22-rot-jmax`, set the
  derivative to zero: one line, the derivative rule cited from 0.2). Say once that a measured line's strength also depends on the
  line's frequency and on stimulated emission (22.1), so the stick heights of Figure 1 show the populations of the lower levels, and
  the most intense measured line lies near, not exactly at, *J*<sub>max</sub> (hedged; check with the registry's catalog intensities
  if the note stores them).
- **Centrifugal distortion** (`\term`, `eq-ch22-rot-distortion`): *F̃*(*J*) = *B̃J*(*J* + 1) − *D̃J*<sup>2</sup>(*J* + 1)<sup>2</sup> and
  the lines 2*B̃*(*J* + 1) − 4*D̃*(*J* + 1)<sup>3</sup>; the picture (a faster-turning molecule stretches its bond, raising *I*); one
  number (how far a high-*J* line of CO or HCl falls below the rigid-rotor position, script).

**Chapter 22's shared examples, so that no calculation is done twice.** 22.1: CO's three ladders (entry and Table 1), CO's rotational
and vibrational populations at 298 K, one chromophore in solution (Worked example), one Doppler-broadened line, a lifetime-broadened
line. **22.2: CO's rotational spectrum and its bond length *r*<sub>0</sub> (Worked example, Figure 1), a table of diatomic rotational
constants and bond lengths (Table 1), CO's most intense line at 298 K, one distortion number, the count of molecules found in space.**
22.3: HCl's anharmonicity (Worked example), CO (Your turn), N<sub>2</sub> and O<sub>2</sub> (entry), a Birge–Sponer molecule, a table of
vibrational constants. 22.4: the HCl band with both isotopes and its *B̃*<sub>0</sub>, *B̃*<sub>1</sub>, N<sub>2</sub>'s rotational Raman
spectrum. 22.5: H<sub>2</sub>O, CO<sub>2</sub>, an organic molecule, group frequencies, Earth's outgoing infrared. **HCl's first rotational
step and DCl's are 16.3's Example and Your turn; CO's rigid-rotor *J* = 1 ← 0 line from *r*<sub>e</sub> is 16.3's In practice**: do not
recompute them as examples (you may print HCl's *B̃* in Table 1).

**Chapter-wide rules for Chapter 22** (all five packets carry them):

- **Units.** Wavenumbers in cm⁻¹; microwave line frequencies in GHz (with *ν* = *cν̃*, 13.1's relations, cite); bond lengths in pm (the
  registry stores Å: multiply by 100 in the script); level energies against *k*<sub>B</sub>*T* as a ratio or with *k*<sub>B</sub>*T*/*hc* in
  cm⁻¹ (script); dissociation energies in kJ mol⁻¹ to 0.1 and in eV to three decimals, as Chapter 19 prints them; dipole moments in D
  (19.4); molar absorption coefficients in L mol⁻¹ cm⁻¹; concentrations in mol L⁻¹.
- **Room temperature is 298 K** (as 15.3 and 16.3 print it; `s153-T`, `s163-T`), 298.15 K only where the standard temperature is meant
  (`spec/formatting.md` §7).
- **Constants** in the text at four figures; more digits only inside a chain that needs them (a bond length from *B̃*, an isotope
  splitting), and the text says so where it happens, as 16.3's Example did. Nuclide masses from the registry's `nuclides` entries (H-1,
  H-2, C-12, C-13, N-14, O-16, Cl-35, Cl-37), as 15.3 and 16.3 used them.
- **Four-digit numbers ungrouped** (2143, 4260); five-digit numbers in prose with a comma (12,400); **never a `\val` key whose value carries
  a thousands comma inside `\SI` or `\num`** (siunitx reads it as a decimal point): for such keys write `\val{key}~\si{unit}`, and run
  `tools/si_comma_check.py`. Microwave frequencies above 100 GHz are five-digit in MHz: print them in GHz.
- **Measured, computed by our script, or computed in a benchmark database:** text and captions say which. A computed stick spectrum is
  "computed from the measured constants", never shown as a measured spectrum; no band shapes are invented.
- **Equilibrium bond length *r*<sub>e</sub>** (lowercase, as 15.3, 16.3 and the registry write it); Chapter 19's *R*<sub>e</sub> is the same
  quantity (say so once where 19.1 is cited). *R* never means the gas constant in Chapter 22.
- **Degeneracy is never *g*** (notation.md §6: *g* is the *g*-factor in Part IV; degeneracy *g* is Part V's): write (2*J* + 1) or "the
  number of states in the level".
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms of §4 below.
- **Measured ionization energies**, if any appear, at 0.001 eV; *a*<sub>0</sub> = 52.92 pm in arithmetic (Part III conventions; unlikely
  here).

**Overlap with Part III and Chapters 23–24 (cite by label only).**

- **16.3** (`sec-ch16-rotor`): rigid rotor, rotational quantum number (terms), `eq-ch16-rot-inertia` (*I* = *μr*<sub>e</sub><sup>2</sup>),
  `eq-ch16-rot-rotor` (*E*<sub>*J*</sub> = *J*(*J* + 1)*ħ*<sup>2</sup>/2*I*), the (2*J* + 1)-fold degeneracy, Example 16.3 (HCl's first step
  and DCl's), the misconception (the steps of the rotor grow as *J* + 1), and the In practice (CO's line from *r*<sub>e</sub>, the laboratory
  line, the Orion Nebula in 1970, the explanation of the small difference). **Cite all of it; teach none of it again.** Your new material
  begins with *B̃*.
- **16.1** (`sec-ch16-ring`): moment of inertia (term), `eq-ch16-rin-classical`; your Math note extends it to several atoms about one axis.
- **15.3** (`sec-ch15-oscillator`): reduced mass (term), `eq-ch15-osc-mu`; the harmonic picture of a bond, the stretched-side softness of a
  real well (cited by 16.3).
- **17.3** (`sec-ch17-spin`): the photon's unit of angular momentum and the rule Δ*l* = ±1; your Δ*J* = ±1 has the same origin.
- **19.4** (`sec-ch19-polar`): dipole moment (term), the debye, measured dipoles of HF, HCl, HBr, HI and CO (CO's small dipole): the
  permanent dipole of your gross rule; cite for the values' meaning.
- **13.1** (`sec-ch13-waves`): wavenumber and the conversions; Example 13.1 (the cesium microwave); **0.2** (`sec-ch00-calculus`): the
  derivative set to zero (Math notes there; for *J*<sub>max</sub>, cite).
- **11.1** (`sec-ch11-collisions`): the Boltzmann factor (Math note); Chapter 25 derives the distribution (no pointer).
- **2.3** (`sec-ch02-heatcap`) and 16.3: rotation counts in full in the heat capacity of a gas at room temperature; one clause if it helps.
- **Chapter 24** (`sec-ch24-nuclear` …): nuclear spin is Chapter 24's; it plays no part in this section (22.4 owns spin statistics).

**After this section (forward links).** At most one pointer, only to the next few sections, delivered by its target; the natural one is to
22.4 ("the rotation also rides on every vibrational band, Section 22.4"), which 22.4 delivers. Do not point to 22.3 or 22.5.

## 3. Prerequisites the reader brings

Part III: the rigid rotor's levels, degeneracy and HCl and CO examples (16.3), moment of inertia (16.1), reduced mass (15.3), the photon's
angular momentum and Δ*l* = ±1 (17.3), dipole moments (19.4), wavenumbers and frequency (13.1), setting a derivative to zero (0.2), the
Boltzmann factor (11.1). From 22.1 (parallel): the transition dipole, the gross and specific selection rules, the population ratio. From 21.1
(parallel): the polarity rule.

## 4. Notation (`spec/notation.md`)

**Listed:** *B̃* and *D̃* (rotational and centrifugal distortion constants, in cm⁻¹, always with the tilde), *J* (rotational quantum
number), *ν̃*, **μ** (bold dipole moment, `\vect{\mu}`) (§6); *I* moment of inertia as Chapter 16 uses it; *μ* reduced mass (plain, §5);
*k*<sub>B</sub>, *h*, *ħ*, *c* (§2).

**Not in notation.md; use these forms and list them in your note:**

- ***F̃*(*J*)**, the rotational term in cm⁻¹ (*E*<sub>*J*</sub>/*hc*), with the tilde as notation.md §6 asks of rotational quantities
  (22.4 uses it); `eq-ch22-rot-terms`.
- ***B̃*<sub>0</sub>, *B̃*<sub>e</sub>**, upright subscripts (0 the lowest vibrational level, e the bottom of the well), and the bond length
  ***r*<sub>0</sub>** from *B̃*<sub>0</sub>, beside 16.3's *r*<sub>e</sub>.
- ***N*<sub>*J*</sub>**, the population of level *J*, as 22.1 writes *N*<sub>u</sub> and *N*<sub>l</sub>; `eq-ch22-rot-pop`.
- ***J*<sub>max</sub>**, the most populated level; `eq-ch22-rot-jmax`.
- **Line labels** in words ("the line *J* = 3 ← 2", or "the line from *J* to *J* + 1"); the branch labels R(*J*) and P(*J*) are 22.4's.
- ***K*** for the quantum number of rotation about a symmetric rotor's axis only if you need it (propose it).
- The **moments of inertia** of a polyatomic molecule about three perpendicular axes: *I*<sub>*a*</sub>, *I*<sub>*b*</sub>, *I*<sub>*c*</sub>
  only if you need them (propose), else in words ("about the symmetry axis", "about an axis perpendicular to it").

**Collisions:** *I* moment of inertia here (it is the intensity in 22.1 and the nuclear spin quantum number in Chapter 24: other sections and
chapters; do not write intensities as *I* here, say "strength" or "relative intensity" in words); *J* rotational quantum number (18.4's total
angular momentum *J* and Chapter 24's coupling constant are other chapters); *μ* reduced mass plain against **μ** dipole bold (both appear
here: keep the bold strictly); *D̃* (tilde) against the dissociation energies *D*<sub>0</sub>, *D*<sub>e</sub> of 22.3 and the diffusion
coefficient *D* (Part II); *B̃* (tilde) against the virial coefficient *B*; *N*<sub>*J*</sub> population against *N*<sub>A</sub>; degeneracy as
(2*J* + 1), never *g*.

**Terms** (`\term` once each): rotational constant, linear rotor, symmetric rotor, spherical rotor, asymmetric rotor (optional), microwave
spectroscopy or rotational spectrum (one of them), centrifugal distortion, centrifugal distortion constant (optional), moment of inertia of a
polyatomic molecule is not a new term. Do not `\term` rigid rotor, rotational quantum number (16.3), moment of inertia (16.1), reduced mass
(15.3), transition dipole moment, gross selection rule, specific selection rule (22.1), dipole moment (19.4).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 21–22 values are being added now by a registry agent: read **in full** `work/ch21/registry_values.md` (it covers Chapters 21 and
22) and its numbers check `work/ch21/flags_registry.json` before you finalize any number; decide in your script how to handle any finding that
touches you and say so in your note. Earlier registries: `work/ch13`, `work/ch15`, `work/ch17`, `work/ch19` (each with `registry_values.md` and
`flags_registry.json`; 16.3's CO and HCl entries are in `work/ch15` or `work/ch17`, see the notes).

**What this section needs** (the note gives the keys and values; do not copy values from anywhere else):

- **CO's rotational lines** (`species.CO.rotational_lines_cdms`, already in the registry, used by 16.3's In practice): line frequencies for
  several *J*, enough for the spacing, *B̃*<sub>0</sub>, *D̃* and Figure 1; catalog intensities if stored (they are computed by the catalog
  from measured constants: say so).
- **Diatomic constants** (`species.{HCl,CO,HF,…}.diatomic_constants_X_huber_herzberg`, already in the registry for HCl, CO, HF, H<sub>2</sub>,
  N<sub>2</sub>, O<sub>2</sub>, I<sub>2</sub>): *B*<sub>e</sub>, *α*<sub>e</sub>, *D*<sub>e</sub> (the distortion constant, which the
  Huber–Herzberg tables call *D*<sub>e</sub>: **in your text it is *D̃***, never *D*<sub>e</sub>, the well depth of 19.1; say so in a
  script comment), *r*<sub>e</sub>. Table 1 uses *B̃*<sub>0</sub> = *B̃*<sub>e</sub> − *α̃*<sub>e</sub>/2 or measured *B̃*<sub>0</sub> where
  stored; compute *r*<sub>0</sub> from *B̃*<sub>0</sub> and print it beside *r*<sub>e</sub>. Do not print *α*<sub>e</sub> (22.4 explains the
  vibrational dependence; *α* is the polarizability in 22.4).
- **Dipole moments** (`species.{CO,HCl,HF,…}.dipole_moment_cccbdb`, 19.4's) for the gross rule: polar against nonpolar.
- **Molecules in space** for the In practice: a count of molecules identified in interstellar or circumstellar gas, with its date and source
  (to be added: for example the CDMS "Molecules in Space" list), and at most one more number. The history entry
  `history.co-interstellar-1970` (16.3's) for the entry, cited, not retold.
- **Geometries** for the Math note's moment of inertia of a polyatomic molecule (a linear triatomic such as OCS or HCN, or NH<sub>3</sub> about
  its axis; bond lengths from the note).
- **Nuclide masses** (`nuclides.C-12`, `O-16`, `C-13` for an isotope item, `H-1`, `Cl-35`) and constants `constants.h`, `c`, `k_B`, `u`.

**Missing.** A value you need that is not there is proposed in your note with its source and added to SB's registry with full source, never
typed into the text. Every number reaches the text through `\val{s222-…}` from `compute/ch22/ch22_02.py`. Values earlier chapters printed are
recomputed from the registry in your own script (16.3's CO numbers, if you quote one in a clause, with the same rounding). In matplotlib labels
write *J*, B̃ and the like as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

From the outline: **moments of inertia of polyatomic molecules** (`mathnote`, one to four sentences, at the three kinds of rotor): the moment
of inertia about an axis through the center of mass is Σ *m*<sub>*i*</sub>*r*<sub>*i*</sub><sup>2</sup>, where *r*<sub>*i*</sub> is each atom's
distance from that axis (16.1's single particle, cite; the diatomic case is 16.3's `eq-ch16-rot-inertia`); a rigid body has three such moments
about three perpendicular axes, and symmetry makes two or all three equal (symmetric and spherical rotors). One worked line on a linear
triatomic if it fits (the center of mass found first).

The maximum of *N*<sub>*J*</sub> uses a derivative set to zero: 0.2's technique, cited in a clause; in Chapter 22 it needs no Math note of its
own unless your derivation uses the chain rule on the exponential, then one sentence (cite 0.2's `eq-ch00-clc-chain`).

## 7. References to imitate for form, not content

`book/src/ch16_03.tex` (the rotor, its Example, its In practice; read it in full before drafting), `book/src/ch15_03.tex` (Table 15.3 of
diatomic constants with a finding-first caption and a table note on how values were computed), `book/src/ch13_03.tex` (Table 13.2, lines
reproduced by one constant), their practice and solution files, and `book/compute/ch16/ch16_03.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch22_02.tex` | replace the placeholder; starts `\section{Rotational spectra}\label{sec-ch22-rotation}` (numbers as 22.2) |
| `SB/src/ch22_02_practice.tex` | `\practicegroup{sec-ch22-rotation}`, then `\practiceitem{prc-ch22-rot-…}{…}` and `\challengeitem{chl-ch22-rot-…}{…}` |
| `SB/src/ch22_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch22/ch22_02.py` | every number; writes `SB/compute/out/ch22_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch22_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch22/22-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P22.n and C22.n); the record of the macros, file names and label
prefixes is `work/practice_challenges_conversion.md` (authoritative). Each solution ends with a one-line `\answer{…}` (`spec/formatting.md`
§10, 2026-11-15); the macro is not yet defined in the style files, so write that line as "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `rot-`: `eq-ch22-rot-…`, `fig-ch22-rot-…`, `tab-ch22-rot-…`, `ex-ch22-rot-…`, `der-ch22-rot-…`,
`prc-ch22-rot-…`, `chl-ch22-rot-…`. `\val` keys start with `s222-`. Number *B̃* (`eq-ch22-rot-B`), the terms (`eq-ch22-rot-terms`), the lines
(`eq-ch22-rot-lines`), the distortion (`eq-ch22-rot-distortion`), the populations (`eq-ch22-rot-pop`) and *J*<sub>max</sub>
(`eq-ch22-rot-jmax`); 22.4 cites the section. Label the figure `fig-ch22-rot-co`, the table `tab-ch22-rot-constants`, the Worked example
`ex-ch22-rot-co`. Do not edit the chapter file `SB/src/ch22.tex`, the opener stub, the placeholders, Chapters 0–20, the style files or the build
scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice`
(In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe audit, headless: copy
`tools/axe/axe.min.js` into `SB/html/`, copy `tools/axe/audit_all.js` to `SB/axe_audit.js` and set its `FILTER` line there (never edit the
shared file; other writers audit at the same time) to `/^(Ch22\.S2|Ch22|Ch22\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, then run from ROOT
`node tools/axe/headless_axe.mjs http://localhost:8770/sandboxes/s222/html/index.html sandboxes/s222/axe_audit.js sandboxes/s222/axe_result.json`
and read the result; remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port
8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s222/book_print.pdf --pages a-b` from ROOT with your section's printed pages and fix any column that
ends more than 10 percent of the text height short because of your content. Run `python -I tools/si_comma_check.py sandboxes/s222` and
`python -X utf8 -I tools/prose_stats.py sandboxes/s222/src/ch22_02.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX
and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with "perhaps a missing \item", your section lacks its
`\keyidea`. Check that MathML and the HTML read *B̃*, *F̃*(*J*), *D̃J*<sup>2</sup>(*J* + 1)<sup>2</sup> and the fraction in *B̃* sensibly (the
tilde must be announced, not dropped); long displays as `align*`. Table 1 needs a marked header row, at most six or seven columns,
quantity-calculus headings (*B̃*<sub>0</sub>/cm⁻¹, *r*<sub>0</sub>/pm, *r*<sub>e</sub>/pm) and right-aligned numeric cells in HTML. Figure 1 is a
data plot from the script (sticks, no invented line shapes), with CSV. Wait for every build to finish before reporting. Render every figure and
look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this order:

- **Lead, as text.** After the entry (§11): a polar molecule absorbs microwaves in a comb of evenly spaced lines; the spacing is twice its
  rotational constant, which gives its moment of inertia and hence its bond length, and the heights of the lines rise and fall with the
  populations of the levels.
- **Rotational levels in wavenumbers, as text.** From 16.3's levels (cite) to *F̃*(*J*) and *B̃* (`eq-ch22-rot-terms`, `eq-ch22-rot-B`, term);
  *B̃* for CO and HCl as numbers (script, Table 1 holds the rest); *B̃*<sub>0</sub> against *B̃*<sub>e</sub> in two sentences (16.3's In
  practice already gave the reason; cite).
- **Three kinds of rotor, as text with the Math note.** Linear, symmetric, spherical (terms), the Math note, examples (OCS or HCN; NH<sub>3</sub>,
  CH<sub>3</sub>Cl; CH<sub>4</sub>, SF<sub>6</sub>); the spherical rotor's lack of a dipole (21.1) and of a rotational spectrum.
- **Only polar molecules, one step at a time, as text.** Gross rule and Δ*J* = ±1 (cite 22.1 and 17.3), `eq-ch22-rot-lines`, lines spaced by
  2*B̃*. 22.1's pointer delivered here.
- **From line spacing to bond length, as text with the Worked example and Table 1.**
- a **Worked example** (`ex-ch22-rot-co`): "What bond length do CO's rotational lines give?" Data: two or more measured line frequencies of
  <sup>12</sup>C<sup>16</sup>O (registry); Method: spacing → 2*B̃* (in GHz, then cm⁻¹ with *c*), `eq-ch22-rot-B` → *I*, *I* = *μr*<sup>2</sup>
  (16.3's `eq-ch16-rot-inertia`) → *r*<sub>0</sub>; constants and masses with the extra digits the chain needs, said so. Answer: *r*<sub>0</sub>
  in pm against 16.3's *r*<sub>e</sub>, longer by a small amount (script), which is the difference 16.3's In practice explained. What the
  student would ask: why two lines rather than one (the spacing removes any constant offset and checks the pattern; with one line, *J* must be
  known). Your turn: <sup>13</sup>C<sup>16</sup>O (the same bond, a larger reduced mass, so *B̃* is smaller by the mass ratio; answer in
  brackets), or HCl's spacing from its lines if the registry stores them (not 16.3's step).
- **Table 1** (`tab-ch22-rot-constants`): molecule, *B̃*<sub>0</sub>/cm⁻¹, *r*<sub>0</sub>/pm, *r*<sub>e</sub>/pm, dipole/D (optional); four to
  six polar diatomics (HCl, HF, CO, HBr, and others the note stores); N<sub>2</sub> or H<sub>2</sub> as a row with "no rotational spectrum" only
  if it helps the gross rule, with *B̃* from Raman data (22.4's) said so. Caption finding first: "Bond lengths from rotational constants agree
  with the equilibrium lengths to within …, and the lightest molecules have the largest constants."
- **Lines that close up and lines that fade, as text with Figure 1.** Centrifugal distortion (term, `eq-ch22-rot-distortion`, one number);
  populations (`eq-ch22-rot-pop`), *J*<sub>max</sub> (`eq-ch22-rot-jmax`) for CO at 298 K (script), and what the stick heights show and do not
  show (§2).
- a **Common misconception** worded as the wrong idea: "Some students expect the most populated rotational level to be *J* = 0, since it has
  the lowest energy." Reply: each single state of *J* = 0 is indeed the most probable, but level *J* holds 2*J* + 1 states, and at 298 K the
  growing count wins until the Boltzmann factor turns it over near *J*<sub>max</sub> (CO's value, script; Figure 1). "Not X but rather Y" if it
  reads naturally. The chapter varies its openers: 22.1 "It is tempting to think …", 22.3 "A common reading of a weak overtone is …", 22.4 "Some
  students picture …", 22.5 "A common reading of a group frequency is …".
- an **In practice** (`\begin{practice}{Molecules found between the stars}` or a better title): since 16.3's CO line, rotational lines have
  identified the count of molecules the registry gives, many of them ions and radicals that are hard to keep in a laboratory; their bond lengths
  come from the same spacing. Under 150 words, one or two numbers; do not retell the 1970 detection (16.3's).

Box count: Worked example, Common misconception, In practice (three; never two of a type adjacent). No Quick example needed; if one fits (the
*B̃* of HCl from its lines in three lines), keep the box count at four or fewer.

Figure:

1. **CO's rotational lines at room temperature** (`fig-ch22-rot-co`, matplotlib from the registry): sticks at 2*B̃*<sub>0</sub>(*J* + 1)
   − 4*D̃*(*J* + 1)<sup>3</sup> (or at the catalog's measured frequencies, where stored), heights proportional to *N*<sub>*J*</sub> at 298 K,
   frequency axis in GHz with a cm⁻¹ axis on top (computed), the line *J* = 1 ← 0 of 16.3 marked, *J*<sub>max</sub> marked. A second panel
   (optional, if it does one job) at a cold-cloud temperature from the registry, where only the first few lines carry weight. Caption finding
   first: "CO's lines are evenly spaced by twice its rotational constant, and at room temperature the strongest starts from a level near
   *J* = …". Say "computed from the measured constants". CSV of the plotted sticks.

Practice items 4–8, practicing the section's ideas inside chemical questions, for example: *B̃* and *r*<sub>0</sub> of a second polar diatomic
from two of its lines (registry; not HCl's 16.3 step); which of N<sub>2</sub>, CO, CH<sub>4</sub>, NH<sub>3</sub>, CO<sub>2</sub>, OCS,
H<sub>2</sub>O and SF<sub>6</sub> show a rotational spectrum, and what kind of rotor each is; *J*<sub>max</sub> of CO in a cold interstellar cloud
and in a flame (registry temperatures; space and combustion contexts); the moment of inertia and *B̃* of a linear triatomic from its bond lengths
(a (Math skill) item on the center of mass); how far CO's line *J* = 30 ← 29 lies below its rigid-rotor position (distortion); the line
frequencies of <sup>13</sup>CO from those of <sup>12</sup>CO (an isotope tracer used in astronomy). Challenges 1–3, for example: *B̃* and
*D̃* together from three measured lines by a straight-line fit of (line)/(*J* + 1) against (*J* + 1)<sup>2</sup>, and the size of the
distortion against the spacing; why HF's *B̃* is about … times HCl's though its bond is shorter by only … (masses and lengths, script); the
rotational temperature of a cloud from the ratio of two line strengths (populations only, said so). Each with a full worked solution whose numbers
come from the compute script. Vary contexts (space, combustion, the atmosphere: no CO<sub>2</sub> greenhouse material, which is 22.5's; the
laboratory). Avoid branches and Raman lines (22.4), vibrational levels (22.3) and the 1970 history (16.3).

**Interactives.** None in the text. In your note, name where one would go: a rotational spectrum of CO or HCl with a temperature slider, the
stick heights and *J*<sub>max</sub> moving as the student changes *T* (Figure 1 is its static equivalent; the outline's interactive candidate).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put long qualifications after it rather
than between subject and verb or verb and object; short fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** How can the lines that a radio telescope or a microwave spectrometer records give the length of a bond, even for a molecule that
  exists only between the stars?
- **Answer:** A polar molecule takes up one unit of rotation per photon, so its lines lie at 2*B̃*(*J* + 1), evenly spaced by 2*B̃*; *B̃* gives
  the moment of inertia and hence the bond length; the lines close up slightly at high *J* because the turning molecule stretches, and their
  strengths follow the populations of the levels, which peak well above *J* = 0.
- **Steps** (one per subsection):
  1. Rotational levels in wavenumbers (*B̃*, *F̃*(*J*)).
  2. Three kinds of rotor (moments of inertia; the Math note).
  3. Only polar molecules, one step at a time (gross rule; Δ*J* = ±1).
  4. From line spacing to bond length (the Worked example; Table 1).
  5. Lines that close up and lines that fade (distortion; populations; Figure 1; the misconception; In practice).
- **Entry: a historical episode, read backward.** Section 16.3 predicted CO's first line from a known bond length and found that radio
  astronomers had seen it in the Orion Nebula; here the reasoning runs the other way, from the lines to the bond. One or two sentences recall the
  episode (cite 16.3, no retelling, no new date), and by the end of the first page the reader knows that the section turns a line spacing into a
  bond length. The other Chapter 22 entries differ: 22.1 opens with a result (CO's three ladders in a table), 22.3 with a puzzle (N<sub>2</sub>
  and O<sub>2</sub> silent in the infrared), 22.4 with a picture (the HCl band at high resolution), 22.5 with 22.3's puzzle closed
  (CO<sub>2</sub>).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **16.3** (`sec-ch16-rotor`): rigid rotor, rotational quantum number, spherical harmonics (terms); `eq-ch16-rot-inertia`, `eq-ch16-rot-rotor`;
  Example 16.3 (`ex-ch16-rot-hcl`: HCl's first rotational step in GHz, meV and J mol⁻¹ against *k*<sub>B</sub>*T*; Your turn DCl); the
  misconception on unequal steps; In practice "A molecule's rotation seen across the Galaxy" (CO's *J* = 1 ← 0 from *r*<sub>e</sub>, the
  laboratory line, the percent difference and its reason, the 1970 Orion detection; `history.co-interstellar-1970`); Challenge
  `chl-ch16-rot-classical` (how high room temperature carries CO and HCl: **related to your *J*<sub>max</sub>**; read it and its solution
  first and do not repeat it).
- **16.1** (`sec-ch16-ring`): moment of inertia, angular momentum (terms), `eq-ch16-rin-classical`; **16.2** (`sec-ch16-angmom`):
  `eq-ch16-ang-eig`, the vector model.
- **15.3** (`sec-ch15-oscillator`): reduced mass (term), `eq-ch15-osc-mu`, Table 15.3 (`tab-ch15-osc-molecules`, reduced masses of eight
  diatomics).
- **19.4** (`sec-ch19-polar`): dipole moment, debye (terms), measured dipoles, Figure 19.8 (CO's small dipole).
- **13.1** (`sec-ch13-waves`): Example 13.1 (`ex-ch13-wav-cesium`, the cesium microwave), the spectrum figure; **2.3** (`sec-ch02-heatcap`):
  rotation in the heat capacity.

Molecules and data already used elsewhere: HCl's and DCl's first rotational steps (16.3), CO's first line from *r*<sub>e</sub> and in the
laboratory (16.3), reduced masses of eight diatomics (15.3). Nothing on *B̃*, rotational spectra as a series of lines, rotor types, distortion or
rotational populations exists before Chapter 22.
