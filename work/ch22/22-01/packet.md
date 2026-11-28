# Section packet: 22.1 Absorbing and scattering light

Chapters 21–22 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited. Part IV (Chapters 21–24) is being packeted and written in parallel, so no Part IV
section exists in `book/` yet. You work only in your sandbox `sandboxes/s221/` (called SB below), a
**short book** (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part IV only, and its
references into Chapters 0–20 print the right numbers as plain text, without links. Read Chapters 0–20
in `ROOT/book/src`. Every other Part IV section is a heading-only placeholder while it is written; cite
it only as `Section~\ref{sec-…}`. Your prompt carries the common block `work/prompts/writer_common_v4.md`;
where this packet and the rule files differ, the rule files win. Part IV belongs to semester 2.

Several Part III titles changed on 2026-11-15 under the revised rule 4 (15.3 is now "The harmonic
oscillator", 20.1 "Hybrid and delocalized orbitals", 20.4 "Correlation and density functionals";
`work/book_map.md` still prints some older titles). Cite sections by label, never by title.

## 1. Assignment

- **Section:** 22.1 *Absorbing and scattering light*, Chapter 22 *Rotational and vibrational spectra*, the
  first of five sections. It lays the ground for all of spectroscopy; Chapters 23 and 24 refer back to it
  (outline decision 2).
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for
  the target itself; a writer who ends below it says why in the writer note. A fair split: 300 words on the
  lead and the CO entry with Table 1; 650 on the three processes and scattering with Figure 1; 800 on the
  Beer–Lambert law with Figure 2, the Math note and the Worked example; 750 on the transition dipole and the
  odd-function Math note; 550 on populations; 600 on line widths with the Quick example; 200 on the
  misconception; 150 on the In practice box. Outline decision 2 made this section lighter than draft 0.1
  because 13.1 and 10.1 already teach the spectrum, the units and the use of absorbance: keep it so.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 22.1 | Absorbing and scattering light | 5 | Absorption, spontaneous and stimulated emission; Raman scattering in outline; the Beer–Lambert law as a spectroscopist uses it (building on Section 10.1) and the molar absorption coefficient; the transition dipole moment as the origin of selection rules (atomic rules of Section 17.3 recalled); populations of the lower and upper levels from the Boltzmann factor; line widths from Doppler and lifetime broadening. The electromagnetic spectrum and unit conversions are cited from Section 13.1, not repeated | log<sub>10</sub> of a ratio (absorbance); why the integral of an odd function vanishes |

- **Section structure** (`outline/part4_sections.md`, draft 0.1), kept: Key idea "A molecule absorbs or emits light
  only between two levels whose energy gap matches the photon and whose transition dipole is not zero; how many
  molecules can absorb is set by the Boltzmann population of the lower level." Entry: the result first (CO absorbs
  in the microwave, the infrared and the ultraviolet). Subsections in order: three ways light and a molecule meet;
  how much light is absorbed; why some transitions are forbidden; how many molecules are ready to absorb; why lines
  have widths. **Changed here:** the structure cites "the uncertainty argument of Section 14.4" for lifetime
  broadening, but 14.4 treats only position and momentum (no time–energy relation is in the book). State the
  lifetime relation as a result of this section, with its condition, cite 14.4 only for the idea that a sharp value
  of one quantity costs a spread in another, and say in your note how you handled it.
- **Title** (rule 4, revised 2026-11-15): kept from draft 0.1. Avoid borrowed subsection headings such as "General
  features of molecular spectroscopy", "The absorption and emission of radiation", "Spectral linewidths", "Doppler
  broadening", "Lifetime broadening" alone, "The Beer–Lambert law" alone (Atkins 11A, from memory, not a checked
  contents page) and Engel & Reid's "Absorption, Spontaneous Emission, and Stimulated Emission". Headings that state the
  physics are better ("Three ways light and a molecule meet", "How much light is absorbed", "Why some transitions are
  forbidden", "How many molecules are ready to absorb", "Why lines have widths").
- **Chapter idea** (the outline's "Why it matters"; the opener stub is the orchestrator's, do not edit it): "the bond
  length of a molecule in an interstellar cloud, the greenhouse effect of CO<sub>2</sub> and the identity of an unknown
  organic compound are all read from where and how strongly molecules absorb infrared and microwave light." 22.2
  delivers the first, 22.5 the second and third. You supply "where" (the level gap) and "how strongly" (the transition
  dipole, the population, the Beer–Lambert law); do not deliver any of the three examples.

## 2. Neighbors

**After this section (Chapter 22):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 22.2 | Rotational spectra | 4 | Rigid-rotor levels in wavenumbers and the rotational constant *B̃* (levels from Section 16.3); linear, symmetric and spherical rotors in brief; the gross selection rule (a permanent dipole) and Δ*J* = ±1; line spacing 2*B̃* and bond lengths from spectra; centrifugal distortion; line intensities from degeneracy and the Boltzmann factor; the CO line of Section 16.3 extended to the molecules found in space since | Moments of inertia of polyatomic molecules (the diatomic case cited from Section 16.3) |

22.2–22.5 follow (rows in their packets). Chapter 21 (21.1–21.3, `sec-ch21-pointgroups`, `sec-ch21-characters`,
`sec-ch21-selection`) comes before you and is written at the same time; all are placeholders in SB. Planned Key ideas (not
final): 21.3, an integral over all space vanishes unless the product in it contains the totally symmetric species, so
symmetry alone decides which orbitals mix and which transitions a spectrum can show; 22.2, a polar molecule absorbs
microwaves in lines spaced by twice its rotational constant, and the spacing gives its bond length to better than a
thousandth of a nanometer. **21.3 points to you once**, for the reason why a transition needs the integral of
*ψ*<sub>f</sub>\* *x* *ψ*<sub>i</sub> (an oscillating dipole): you deliver that, and you may cite 21.3 in a clause for the
general symmetry rule.

**Who owns what in Chapter 22.** All five sections are written at the same time, each in its own sandbox. Cite the others
only by section label, never their equations, figures, tables, boxes or `\val` keys. The owners are the same in all five
packets; the detail in each row varies with what your section needs.

| Topic | Owner |
| --- | --- |
| **Absorption, spontaneous emission, stimulated emission (terms; rates in words); Rayleigh and Raman scattering (terms, one paragraph); Table 1 of spectral regions and the motions they probe; the Beer–Lambert law (term), absorbance (term), molar absorption coefficient (term), path length; Math note on log<sub>10</sub> of a ratio; transition dipole moment (term), gross and specific selection rules (terms), Math note on odd functions; the atomic Δ*l* = ±1 recalled; population ratio from the Boltzmann factor; line width, Doppler broadening, lifetime broadening (terms), collisions in a clause; CO's three ladders** | **22.1** |
| Rotational terms in wavenumbers, rotational constant *B̃* (term); linear, symmetric and spherical rotors (terms); moments of inertia of polyatomic molecules (Math note); permanent dipole, Δ*J* = ±1, lines at 2*B̃*(*J* + 1); *r*<sub>0</sub> from *B̃*<sub>0</sub> against 16.3's *r*<sub>e</sub>; centrifugal distortion *D̃* (term); intensities from (2*J* + 1) and the Boltzmann factor, the most intense line; CO's spectrum; molecules in space | 22.2 |
| Vibrational terms in wavenumbers; harmonic wavenumber (15.3's); a changing dipole and Δ*v* = ±1 from the oscillator's parity; fundamental, anharmonicity, Morse potential, overtone, hot band (terms); *x*<sub>e</sub>; Birge–Sponer extrapolation (term); *D*<sub>0</sub>, *D*<sub>e</sub> checked against 19.1; N<sub>2</sub> and O<sub>2</sub> silent in the infrared; HCl's anharmonicity | 22.3 |
| P, R and Q branches (terms), band origin; the HCl band with its chlorine isotopes; *B̃*<sub>0</sub>, *B̃*<sub>1</sub> by combination differences (Math note); polarizability (term), Stokes and anti-Stokes lines (terms), Raman shift; rotational Raman (Δ*J* = ±2) and vibrational Raman; N<sub>2</sub> and O<sub>2</sub> in Raman spectra; nuclear spin statistics (intensity alternation) | 22.4 |
| Normal modes in full (21.3 terms them), 3*N* − 6 and 3*N* − 5 (Math note: counting degrees of freedom); the modes of CO<sub>2</sub> and H<sub>2</sub>O drawn; infrared and Raman activity applied from 21.3; exclusion rule (term); group frequencies (term) and Table; an organic infrared spectrum assigned; the CO<sub>2</sub> bend and Earth's outgoing infrared | 22.5 |

So in this section:

- **The three processes** in words and one figure: absorption and stimulated emission occur at a rate proportional to the
  light's intensity and to the population of the starting level, with the same proportionality for the two (state it as a
  result, hedged as the standard result of the theory), while spontaneous emission needs no light. Do **not** introduce the
  Einstein coefficients as symbols (*A* is the absorbance here, *B̃* the rotational constant of 22.2 and *B* the magnetic
  field of Chapter 24; 23.3 writes its rates with rate constants, orchestrator note of 2026-11-15) and do not name
  population inversion or lasers (23.3, `sec-ch23-lasers`). If you find you cannot do without them, write them in words
  ("the coefficient of stimulated emission") and say so in your note. One sentence that at thermal equilibrium the lower level always
  holds more molecules, so a sample absorbs on balance, is yours.
- **Scattering.** One paragraph: most scattered light keeps its color (`\term{Rayleigh scattering}`); a small part comes back
  shifted by a molecular energy step (`\term{Raman scattering}`). No polarizability, no Stokes or anti-Stokes (22.4). Figure 1
  shows it as a level diagram with a dashed, unlabeled intermediate level or none (do not call it a "virtual state" unless you
  define it in a clause).
- **The transition dipole.** Term it here, `\vect{\mu}_\mathrm{fi}` (notation.md §6), as the integral of
  *ψ*<sub>f</sub>\* **μ̂** *ψ*<sub>i</sub>; the physical picture (during a transition the charge distribution oscillates at the
  light's frequency, and a nonzero oscillating dipole couples to the field); intensity proportional to its squared magnitude;
  the odd-function Math note; the atomic Δ*l* = ±1 of 17.3 as the worked case (an s → s jump has an odd integrand and
  vanishes, s → p does not). Name the **gross selection rule** (which kind of molecule can show a spectrum of a given type at
  all) and the **specific selection rule** (which changes of quantum number are allowed), each in one sentence, with 22.2's
  permanent dipole and 22.3's changing dipole named as examples without their derivations. Leave Δ*v* = ±1 and Δ*J* = ±1 to
  22.3 and 22.2. Cite 21.3 for the symmetry rule in a clause.
- **Populations.** The ratio of two levels' populations from the Boltzmann factor (11.1, cite; the full distribution is Chapter
  25's), with the number of states in each level as a factor written in words or as (2*J* + 1) for a rotor, never as *g*.
  Two numbers: CO's first rotational level against its lowest, and its first excited vibrational level against its lowest, at
  298 K (script). Leave the full rotational intensity pattern and the most intense line to 22.2.
- **Line widths.** Doppler (from the spread of molecular speeds, 1.2's Maxwell–Boltzmann distribution, cite) and lifetime
  broadening; collisions (pressure broadening) in a clause. The natural width as the lifetime limit of an isolated molecule, in a
  clause. Fluorescence lifetimes are 23.2's (`sec-ch23-fluorescence`): name no fluorescence quantity.

**Chapter 22's shared examples, so that no calculation is done twice.** **22.1: CO's three ladders (entry and Table 1),
CO's rotational and vibrational populations at 298 K (text), one chromophore in solution (Worked example), one gas-phase line
(Quick example, Doppler width), a lifetime-broadened line (text), the In practice instrument.** 22.2: CO's rotational spectrum and
bond length (Worked example, Figure 1), a table of diatomic rotational constants, CO's most intense line. 22.3: HCl's
anharmonicity (Worked example), CO (Your turn), N<sub>2</sub> and O<sub>2</sub> (entry), a Birge–Sponer molecule, a table of
vibrational constants. 22.4: the HCl band with both isotopes, N<sub>2</sub>'s rotational Raman spectrum. 22.5: H<sub>2</sub>O,
CO<sub>2</sub>, an organic molecule, group frequencies, Earth's outgoing infrared. Your Doppler line is not one of 22.2's or 22.4's
calculated lines: choose it so (for example a line of CO's vibrational band at 298 K, or 16.3's CO rotational line in a cold
cloud, citing 16.3 for the line itself).

**Chapter-wide rules for Chapter 22** (all five packets carry them):

- **Units.** Wavenumbers in cm⁻¹; microwave line frequencies in GHz (with *ν* = *cν̃*, 13.1's relations, cite); bond lengths in
  pm (the registry stores Å: multiply by 100 in the script); level energies against *k*<sub>B</sub>*T* as a ratio or with
  *k*<sub>B</sub>*T*/*hc* in cm⁻¹ (script); dissociation energies in kJ mol⁻¹ to 0.1 and in eV to three decimals, as Chapter 19
  prints them; dipole moments in D (19.4); molar absorption coefficients in L mol⁻¹ cm⁻¹ (the unit chemists use; say once that
  it is 0.1 m² mol⁻¹, computed); concentrations in mol L⁻¹.
- **Room temperature is 298 K** (as 15.3 and 16.3 print it; `s153-T`, `s163-T`), 298.15 K only where the standard temperature
  is meant (`spec/formatting.md` §7).
- **Constants** in the text at four figures; more digits only inside a chain that needs them (a bond length from *B̃*, an
  isotope splitting), and the text says so where it happens, as 16.3's Example did. Nuclide masses from the registry's
  `nuclides` entries (H-1, H-2, C-12, N-14, O-16, Cl-35, Cl-37), as 15.3 and 16.3 used them.
- **Four-digit numbers ungrouped** (2143, 4260); five-digit numbers in prose with a comma (12,400); **never a `\val` key whose
  value carries a thousands comma inside `\SI` or `\num`** (siunitx reads it as a decimal point): for such keys write
  `\val{key}~\si{unit}`, and run `tools/si_comma_check.py`.
- **Measured, computed by our script, or computed in a benchmark database:** text and captions say which. A computed stick
  spectrum is "computed from the measured constants", never shown as a measured spectrum; no band shapes are invented.
- **Equilibrium bond length *r*<sub>e</sub>** (lowercase, as 15.3, 16.3 and the registry write it); Chapter 19's
  *R*<sub>e</sub> is the same quantity (say so once where 19.1 is cited). *R* never means the gas constant in Chapter 22.
- **Degeneracy is never *g*** (notation.md §6: *g* is the *g*-factor in Part IV; degeneracy *g* is Part V's): write (2*J* + 1)
  or "the number of states in the level".
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms of §4 below.
- **Measured ionization energies**, if any appear, at 0.001 eV; *a*<sub>0</sub> = 52.92 pm in arithmetic (Part III
  conventions; unlikely here).

**Overlap with Part III and Chapters 23–24 (cite by label only).**

- **13.1** (`sec-ch13-waves`): wavelength, frequency, wavenumber (terms), `eq-ch13-wav-light` (*c* = *λν*),
  `eq-ch13-wav-wavenumber` (*ν̃* = 1/*λ*), the electromagnetic spectrum (term, Figure 13.3, `fig-ch13-wav-spectrum`), and the
  sentence that microwaves probe rotation, infrared light vibration, visible and ultraviolet light electrons. **Do not repeat the
  spectrum or the conversions.** Your Table 1 adds what 13.1 lacks: for each region, the molecular motion, the typical energy per
  photon against *k*<sub>B</sub>*T* at 298 K, and CO's own step there (script).
- **13.2** (`sec-ch13-photons`): photon (term), `eq-ch13-pho-photon` (*E* = *hν*); **13.3** (`sec-ch13-discrete`): line spectrum,
  emission and absorption spectrum, energy levels (terms), `eq-ch13-dis-levels` (*hν* = *E*<sub>upper</sub> − *E*<sub>lower</sub>):
  your resonance condition is that equation; cite, do not restate as new.
- **10.1** (`sec-ch10-rates`): absorbance used to follow a reaction, "the Beer–Lambert law of general chemistry" named without an
  equation, stopped-flow and flash photolysis read by absorbance. You give the law its equation, its symbols and its limits; cite
  10.1 in a clause. Neither the word "absorbance" nor the law is `\term`ed there, so you term both.
- **11.1** (`sec-ch11-collisions`): the Boltzmann factor as a fraction of molecules (Math note, `eq-ch11-cls-frac`); **1.2**
  (`sec-ch01-speeds`): the Maxwell–Boltzmann distribution (`eq-ch01-spd-mb`), *k*<sub>B</sub>, the speeds; **13.3**: the factor
  e<sup>−*hν*/*k*<sub>B</sub>*T*</sup> for solids. Cite; Chapter 25 derives the distribution (outline decision 5), do not point to it.
- **15.3** (`sec-ch15-oscillator`): the Math note on even and odd functions, ⟨*x*⟩ = 0; Table 15.3 (`tab-ch15-osc-molecules`) with
  *hν*/*k*<sub>B</sub>*T* for eight diatomics at 298 K. **16.3** (`sec-ch16-rotor`): CO's rigid-rotor step and its laboratory line
  (In practice), HCl's first rotational step against *k*<sub>B</sub>*T* (Example 16.3, `ex-ch16-rot-hcl`). Your populations build on
  these ratios: cite them and compute the populations, not the steps again; recompute any value you print from the registry in your
  own script.
- **17.3** (`sec-ch17-spin`): parity and selection rule (terms), Δ*l* = ±1, the photon's unit of angular momentum, the sodium lines;
  **18.4** (`sec-ch18-terms`): atomic selection rules, atomic absorption spectrometry (term; its In practice "Counting atoms by their
  lines"). Recall Δ*l* = ±1 as the example of a rule that the transition dipole explains; do not retell the sodium lines.
- **14.4** (`sec-ch14-uncertainty`): Δ*x*Δ*p* ≥ *ħ*/2 only; see §1 on lifetime broadening.
- **19.4** (`sec-ch19-polar`): dipole moment (term), debye. Your transition dipole is a different quantity with the same unit: say so
  in a clause.
- **23.1–23.3** (`sec-ch23-transitions`, `sec-ch23-fluorescence`, `sec-ch23-lasers`): electronic states and term symbols, fluorescence
  and phosphorescence, quantum yields, population inversion and lasers. Name CO's ultraviolet absorption as "its first strongly
  absorbing excited electronic state", without a term symbol.
- **24.1** (`sec-ch24-nuclear`): magnetic resonance; Table 1's radio-wave row may name NMR in a word, nothing more.

**After this section (forward links).** At most one pointer, only to the next few sections, delivered by its target; the natural one
is to 22.2 ("for a rotating molecule the two rules become a permanent dipole and Δ*J* = ±1, Section 22.2"), which 22.2 delivers.

## 3. Prerequisites the reader brings

General chemistry: absorbance and the Beer–Lambert law as *A* = *εbc* with a cuvette; color as absorbed light. Part I–II: the
Boltzmann factor (11.1), molecular speeds (1.2), base-10 and natural logarithms (0.2). Part III: photons and *E* = *hν* (13.2), levels and
lines (13.3), wavenumbers (13.1), the oscillator's ladder and *hν*/*k*<sub>B</sub>*T* (15.3), the rotor's ladder (16.3), parity and
Δ*l* = ±1 (17.3), dipole moments (19.4). From 21.3 (parallel): the symmetry rule for integrals.

## 4. Notation (`spec/notation.md`)

**Listed:** *ν̃* in cm⁻¹, *A* absorbance, *ε* molar absorption coefficient, **μ** and **μ**<sub>fi</sub> dipole and transition
dipole moment (bold, `\vect{\mu}`, `\vect{\mu}_\mathrm{fi}`), *J* and *v* quantum numbers (§6); *k*<sub>B</sub>, *h*, *c*, *N*<sub>A</sub>
(§2); *λ*, *ν*, *ψ* (§5); [J] or *c*<sub>J</sub> for concentration with a species label (§3; never bare *c*, the speed of light).

**Not in notation.md; use these forms and list them in your note:**

- ***I*, *I*<sub>0</sub>** for the transmitted and incident intensity (in this section only: *I* is the moment of inertia in 22.2 and
  Chapter 16); the transmitted fraction *I*/*I*<sub>0</sub> in words, **never *T*** (temperature appears in this section).
- ***L*** for the path length (IUPAC also allows *l*, which is the orbital quantum number of the Δ*l* = ±1 you recall here; *L* is the
  box length of 15.1, another chapter). The Beer–Lambert law as *A* = log<sub>10</sub>(*I*<sub>0</sub>/*I*) = *ε*[J]*L*, numbered
  `eq-ch22-lig-beer`.
- **Populations *N*<sub>u</sub> and *N*<sub>l</sub>** (upper, lower; upright subscripts), the ratio numbered `eq-ch22-lig-pop`; 22.2
  uses *N*<sub>*J*</sub>. *N* is the number of atoms in 22.5, another section.
- **Line width *δν̃*** (full width at half maximum, said once in words), with a descriptive subscript if two widths meet
  (*δν̃*<sub>D</sub> Doppler, *δν̃*<sub>L</sub> lifetime); the Doppler width numbered `eq-ch22-lig-doppler`, the lifetime relation
  `eq-ch22-lig-lifetime` (*δν̃* ≈ 1/(2π*cτ*)). *δ* is the chemical shift in Chapter 24 and the partial charge in 19.4 (other
  chapters).
- ***τ*** for the lifetime of a level (10.3's relaxation time is another chapter).
- **The transition dipole** `eq-ch22-lig-tdm`: **μ**<sub>fi</sub> = ∫ *ψ*<sub>f</sub>\* **μ̂** *ψ*<sub>i</sub> dτ, with the operator
  written `\hat{\vect{\mu}}` (notation.md §1: vector operators as `\hat{\vect{L}}`).
- **Speed in the Doppler argument:** the component of the molecular velocity along the line of sight, *v*<sub>*x*</sub> (1.2's
  *v*); **the vibrational quantum number *v* then must not appear as a symbol in the same passage**: in this section name the
  vibrational levels in words ("the lowest vibrational level", "the first excited one") wherever *v*<sub>*x*</sub> is near, or
  write *v* = 0 and *v* = 1 only in the populations subsection and *v*<sub>*x*</sub> only in the widths subsection, and say so in
  your note (notation.md §8: *v* speed and *v* quantum number never in one section; this is the borderline case, and the cleaner
  choice is words for the vibrational levels).

**Collisions:** *A* absorbance against the pre-exponential factor and the Helmholtz energy (other parts) and the species label A of
Chapter 21 (upright, another chapter); *ε* against *ε*<sub>0</sub> (permittivity, always with the subscript); *I* (above); *L* (above);
*T* temperature only; *v* (above); bold **μ** dipole against the reduced mass *μ*, which may appear in the Doppler formula only as the
molecular mass *m* (write *m*, not *μ*).

**Terms** (`\term` once each): absorption (optional, if not already plain), stimulated emission, spontaneous emission, Rayleigh
scattering, Raman scattering, absorbance, Beer–Lambert law, molar absorption coefficient, transition dipole moment, gross selection rule,
specific selection rule, line width (optional), Doppler broadening, lifetime broadening, natural line width (optional). "Gross selection
rule" and "specific selection rule" are the outline's words and standard physics vocabulary; if the style checker finds the pair too
close to one commercial text, the fallback is plain wording ("the rule that decides whether a molecule can show such a spectrum at all")
and no term; say in your note which you chose. Do not `\term` selection rule, parity (17.3), photon (13.2), Boltzmann factor (11.1),
dipole moment (19.4), wavenumber, electromagnetic spectrum (13.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 21–22 values are being added now by a registry agent: read **in full** `work/ch21/registry_values.md` (it covers Chapters
21 and 22) and its numbers check `work/ch21/flags_registry.json` before you finalize any number; decide in your script how to handle any
finding that touches you and say so in your note. Earlier registries: `work/ch13`, `work/ch15`, `work/ch17`, `work/ch19` (each with
`registry_values.md` and `flags_registry.json`). Chapters 23–24 have their own (`work/ch23/registry_values.md`,
`work/ch23/flags_registry.json`); read them only if you take a value from them.

**What this section needs** (the note gives the keys and values; do not copy values from anywhere else):

- **CO's three ladders** for the entry and Table 1: the rotational constant or the laboratory *J* = 1 ← 0 line
  (`species.CO.rotational_lines_cdms`, 16.3's), the vibrational fundamental and harmonic constants
  (`species.CO.diatomic_constants_X_huber_herzberg`, 15.3's), and the term energy of its first strongly absorbing excited electronic
  state (Huber–Herzberg, to be added). Ratios of photon energies from the script.
- **A molar absorption coefficient and its wavelength** for the Worked example (a chromophore in solution, with its source: for example
  NADH at 340 nm, tryptophan or a protein at 280 nm, or a dye; the note decides). Not hemoglobin if the In practice uses the pulse
  oximeter.
- **An absorption spectrum** for Figure 2, as data the registry stores with its source (an open data set, for example from PhotochemCAD,
  which `species.C6H6.uv_absorption_cyclohexane_photochemcad` already uses for benzene); if no open spectrum fits, Figure 2 becomes a
  computed band of stated shape with a measured *ε* at its peak, labeled "illustrative shape" (and say so in your note).
- **The In practice application** with its numbers and source (pulse oximeter: the two wavelengths and the absorption of oxy- and
  deoxyhemoglobin; or a breathalyzer: the infrared band of ethanol it uses). Short, one number or two.
- **A lifetime** for the lifetime-broadening example, with source (an excited state whose lifetime is measured; not a fluorescence
  quantity that 23.2 owns as its example: the note will say which values are 23.2's).
- **Masses** from `nuclides` for the Doppler width; constants `constants.h`, `c`, `k_B`, `N_A`, `u` (atomic mass constant).

**Missing.** A value you need that is not there is proposed in your note with its source and added to SB's registry with full source, never
typed into the text. Every number reaches the text through `\val{s221-…}` from `compute/ch22/ch22_01.py`. Values earlier chapters printed are
recomputed from the registry in your own script. In matplotlib labels write ε, λ and the like as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

From the outline, two Math notes (`mathnote`, one to four sentences each, at the place of first use):

1. **log<sub>10</sub> of a ratio** (at the Beer–Lambert law): log<sub>10</sub>(*I*<sub>0</sub>/*I*) asks "how many factors of ten does the
   light lose"; an absorbance of 1 means a tenth gets through, 2 a hundredth; log<sub>10</sub> of a product is a sum, so absorbances of
   two cells in a row add, which is why *A* is proportional to *L*. Cite 0.2 (`sec-ch00-calculus`, `eq-ch00-clc-ln10`) for natural and
   base-10 logarithms; do not repeat it.
2. **Why the integral of an odd function vanishes** (at the transition dipole): the Math note of 15.3 is in another chapter, so Chapter 22
   gives its own brief one (formatting.md §5a): an odd function, *f*(−*x*) = −*f*(*x*), has equal and opposite areas on the two sides of
   zero; a product is odd when one factor is odd and the other even. Cite 15.3 in the same note ("as for the oscillator of Section 15.3")
   and keep it to two or three sentences.

No other Math note is needed: the Boltzmann factor is 11.1's (cite), the exponential 0.2's.

## 7. References to imitate for form, not content

`book/src/ch10_01.tex` (absorbance used to follow a reaction; In practice "Methane and the hydroxyl radical"), `book/src/ch13_03.tex`
(levels and lines, the Boltzmann factor for vibrations of solids, Figure 13.8 as a level diagram), `book/src/ch15_03.tex` (the Math note on
odd functions, Table 15.3 with *hν*/*k*<sub>B</sub>*T*), `book/src/ch16_03.tex` (CO's line, the In practice), their practice and solution
files, and `book/compute/ch16/ch16_03.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from
earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch22_01.tex` | replace the placeholder; starts `\section{Absorbing and scattering light}\label{sec-ch22-light}` (numbers as 22.1) |
| `SB/src/ch22_01_practice.tex` | `\practicegroup{sec-ch22-light}`, then `\practiceitem{prc-ch22-lig-…}{…}` and `\challengeitem{chl-ch22-lig-…}{…}` |
| `SB/src/ch22_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch22/ch22_01.py` | every number; writes `SB/compute/out/ch22_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch22_01_*`; TikZ sources in `SB/figures/src/` |
| `work/ch22/22-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P22.n and C22.n); the record of the macros, file names and
label prefixes is `work/practice_challenges_conversion.md` (authoritative). Each solution ends with a one-line `\answer{…}`
(`spec/formatting.md` §10, 2026-11-15); the macro is not yet defined in the style files, so write that line as "Answer: …" and the
orchestrator converts it.

Labels, hyphens only, free part starting with `lig-`: `eq-ch22-lig-…`, `fig-ch22-lig-…`, `tab-ch22-lig-…`, `ex-ch22-lig-…`,
`der-ch22-lig-…`, `prc-ch22-lig-…`, `chl-ch22-lig-…`. `\val` keys start with `s221-`. Number the Beer–Lambert law (`eq-ch22-lig-beer`),
the transition dipole (`eq-ch22-lig-tdm`), the population ratio (`eq-ch22-lig-pop`), the Doppler width (`eq-ch22-lig-doppler`) and the
lifetime relation (`eq-ch22-lig-lifetime`); later sections and Chapters 23–24 cite them by section. Label the figures
`fig-ch22-lig-processes` and `fig-ch22-lig-absorbance`, the table `tab-ch22-lig-regions`, the Worked example `ex-ch22-lig-conc`. Do not edit
the chapter file `SB/src/ch22.tex`, the opener stub, the placeholders, Chapters 0–20, the style files or the build scripts; if you need a new
command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe audit, headless: copy
`tools/axe/axe.min.js` into `SB/html/`, copy `tools/axe/audit_all.js` to `SB/axe_audit.js` and set its `FILTER` line there (never edit the
shared file; other writers audit at the same time) to `/^(Ch22\.S1|Ch22|Ch22\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, then run from ROOT
`node tools/axe/headless_axe.mjs http://localhost:8770/sandboxes/s221/html/index.html sandboxes/s221/axe_audit.js sandboxes/s221/axe_result.json`
and read the result; remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`,
port 8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s221/book_print.pdf --pages a-b` from ROOT with your section's printed pages and fix any column that
ends more than 10 percent of the text height short because of your content. Run `python -I tools/si_comma_check.py sandboxes/s221` and
`python -X utf8 -I tools/prose_stats.py sandboxes/s221/src/ch22_01.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with "perhaps a missing \item", your section lacks
its `\keyidea`. Check that MathML and the HTML read **μ**<sub>fi</sub>, log<sub>10</sub>, *δν̃* and the integral sensibly; the transition
dipole integral and the Doppler formula must reflow at 320 px (set long displays as `align*`). Table 1 needs a marked header row, at most six
columns, quantity-calculus headings (*ν̃*/cm⁻¹, *E*/*k*<sub>B</sub>*T*) and right-aligned numeric cells in HTML. **Figure 1 is a schematic**
(TikZ, built with the pipeline in `spec/figures_and_accessibility.md` §1): every schematic gets a human editor's review; keep it clean, test it
at column width, and give it a long description that names each arrow, its direction and the levels it joins. Wait for every build to finish
before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this order:

- **Lead, as text, with Table 1.** After the entry (§11): a spectrum records where a molecule takes up light, how strongly and how sharply;
  where is set by the gap between two levels, how strongly by the transition dipole and by how many molecules sit in the lower level, and
  how sharply by the molecules' motion and the lifetime of the levels. Table 1 (`tab-ch22-lig-regions`): region (microwave, infrared,
  visible and ultraviolet; radio as a row only if it names magnetic resonance in a word), the molecular motion it probes, CO's step in that
  region as *ν̃* and as a multiple of *k*<sub>B</sub>*T* at 298 K (script). Caption finding first: "Rotation, vibration and electronic
  excitation of one molecule, CO, need photons that differ by factors of …". Cite 13.1's spectrum and do not redraw it.
- **Three ways light and a molecule meet, as text with Figure 1.** Absorption, stimulated emission, spontaneous emission (terms, in words,
  §2); at equilibrium the lower level holds more molecules, so a sample absorbs on balance. Scattering: Rayleigh and Raman (terms, one
  paragraph).
- **How much light is absorbed, as text with Figure 2, the Math note and the Worked example.** The Beer–Lambert law (`eq-ch22-lig-beer`,
  term) as a spectroscopist uses it: the light lost in a thin slice is proportional to the light that reaches it and to the concentration
  (one or two lines from a slice to the logarithm if you wish, citing 0.2's integral of d*x*/*x*, `eq-ch00-clc-lnint`, and converting ln to
  log<sub>10</sub>); absorbance and molar absorption coefficient (terms); the limits (dilute solutions, monochromatic light, no scattering, in
  a clause each). Figure 2: an absorbance spectrum with the peak read at one wavelength and the concentration it gives. 10.1 used absorbance
  to follow a reaction: one clause.
- a **Worked example** (`ex-ch22-lig-conc`): "What concentration of [chromophore] gives an absorbance of … in a 1 cm cell?" From the
  registry's *ε* at its wavelength (§5); Method: solve `eq-ch22-lig-beer` for [J]; Answer with the transmitted fraction too; what the student
  would ask: why the absorbance, not the transmitted fraction, is proportional to concentration. Your turn: the absorbance of a tenfold
  dilution, or the path length needed to bring a given solution to *A* = 1. All numbers from the script.
- **Why some transitions are forbidden, as text with the Math note.** The transition dipole (`eq-ch22-lig-tdm`, term), picture first (§2);
  intensity proportional to |**μ**<sub>fi</sub>|<sup>2</sup>; the Math note on odd functions; s → s against s → p for hydrogen (17.3's
  Δ*l* = ±1, the integrand of 1s × *z* × 1s odd, of 2p<sub>*z*</sub> × *z* × 1s even); gross and specific selection rules (terms), with 22.2's
  and 22.3's gross rules named in one sentence each, no derivation. Cite 21.3 for the general symmetry rule in a clause.
- **How many molecules are ready to absorb, as text.** `eq-ch22-lig-pop`: *N*<sub>u</sub>/*N*<sub>l</sub> = (ratio of the numbers of states)
  × exp(−Δ*E*/*k*<sub>B</sub>*T*), from 11.1 (cite). CO at 298 K: its first rotational level holds about as many molecules as its lowest,
  times three for the three states of *J* = 1 (script), while its first excited vibrational level holds a tiny fraction (script, citing 15.3's
  Table 15.3 for the ratio of the step to *k*<sub>B</sub>*T*). Consequence in one sentence each: rotational lines start from many levels (22.2
  builds the pattern), vibrational bands start almost only from the lowest level, and stimulated emission nearly cancels absorption where the
  gap is far below *k*<sub>B</sub>*T* (radio and microwave), which is why such signals are weak (hedged; Chapter 24 meets it again; no pointer).
- a **Common misconception** worded as the wrong idea: "It is tempting to think that a stronger absorption means a larger energy gap." Reply:
  where a band lies is set by the gap; how strong it is, by the transition dipole and the population of the lower level; a weak overtone of
  22.3 lies above its strong fundamental, and a strong rotational line lies at a tiny gap. Use one pair of numbers from the script (for
  example CO's fundamental against its first overtone if the registry note gives their intensities, or two *ε* values at two wavelengths). Do
  not use 22.3's overtone example in detail (22.3 has its own misconception on overtones). The chapter varies its openers: 22.2 "Some students
  expect …", 22.3 "A common reading of a weak overtone is …", 22.4 "Some students picture …", 22.5 "A common reading of a group frequency
  is …".
- **Why lines have widths, as text with the Quick example.** Doppler broadening (term): a molecule moving toward the source sees the light
  shifted by the factor *v*<sub>*x*</sub>/*c*; the spread of *v*<sub>*x*</sub> from 1.2's distribution gives `eq-ch22-lig-doppler`,
  *δν̃*<sub>D</sub> = (2*ν̃*/*c*)(2*k*<sub>B</sub>*T* ln 2/*m*)<sup>1/2</sup> (state it, define the symbols, one line of reason; derivation not
  needed), wider for light molecules and hot gases. Lifetime broadening (term): a level that lasts a time *τ* has an energy spread of order
  *ħ*/*τ*, `eq-ch22-lig-lifetime` (state it as a result with its condition, §1), with one number from the registry lifetime. Collisions
  shorten the lifetime and broaden lines in a gas at high pressure (clause).
- a **Quick example** (in the subsection above): the Doppler width of one line at 298 K (or of 16.3's CO line in a cold cloud, at a
  temperature the registry note gives), in cm⁻¹ and as a fraction of the line's wavenumber; three to five lines, every number through `\val`.
- an **In practice** (`\begin{practice}{…}`): a pulse oximeter reading the Beer–Lambert law at two wavelengths through a fingertip, or a
  breathalyzer reading ethanol's infrared band (registry source). Under 150 words, one or two numbers.

Box count: Worked example, Common misconception, Quick example, In practice (four; never two of a type adjacent: the order above keeps
them apart). If the section runs long, the In practice is the first to go.

Figures and table:

1. **Three ways light and a molecule meet** (`fig-ch22-lig-processes`, TikZ schematic): two levels with absorption (upward arrow, photon
   in), stimulated emission (downward, one photon in, two out), spontaneous emission (downward, one out); beside them, scattering: Rayleigh
   (photon in and out at the same energy) and Raman (out with one level's step less), drawn so the difference is visible without color.
   Message: absorption and the two emissions join two real levels, while scattering returns a photon of the same or a slightly changed
   energy. Long description: each arrow, its direction, the photons in and out.
2. **An absorbance spectrum read with the Beer–Lambert law** (`fig-ch22-lig-absorbance`, matplotlib from registry data, §5): absorbance
   against wavelength (nm) for the Worked example's chromophore or a related one, the peak marked with its *ε* and the concentration that the
   law gives. Message: one reading at the peak gives the concentration. CSV of the plotted data.
3. **Table 1** (`tab-ch22-lig-regions`), above.

Practice items 4–8, practicing the section's ideas inside chemical questions, for example: the transmitted fraction for absorbances of
0.1, 1 and 3 (a (Math skill) item on log<sub>10</sub>, through the script); a concentration from an absorbance for a second chromophore
(biology: DNA at 260 nm or a protein at 280 nm, registry); the population ratio of HCl's first rotational level and of its first excited
vibrational level at 298 K and at a flame temperature (cite 15.3 and 16.3 for the steps; the atmosphere or combustion as context); whether
an s → d jump in an atom can absorb one photon (parity, Δ*l* = ±1 from 17.3); the Doppler width of a line of a heavy molecule against a light
one at the same temperature (ratio from √*m*); the lifetime that would make a line as wide as its Doppler width. Challenges 1–3, for example:
a dilution series whose absorbances (computed from the registry *ε* with a stated noise-free model) give *ε* from a straight-line fit, and
why the line must pass through zero; the temperature at which CO's first excited vibrational level holds 1% of the molecules, and what that
means for a flame or a planetary atmosphere (registry temperatures); the absorbance of a gas sample in a long cell from the registry *ε* or
cross-section of a gas band (atmosphere). Each with a full worked solution whose numbers come from the compute script. Vary contexts
(biology, the atmosphere, medicine, the laboratory). Avoid Einstein coefficients, lasers and population inversion (23.3), fluorescence
(23.2), and the rotational and vibrational selection rules in detail (22.2, 22.3).

**Interactives.** None in the text. In your note, name where one would go: a cell whose concentration and path length the student
changes while the transmitted light and the absorbance update (Figure 2 and the Worked example are its static equivalent); and a line whose
temperature and lifetime the student changes while its Doppler and lifetime widths update.

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put long qualifications after it
rather than between subject and verb or verb and object; short fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Why does one molecule, CO, absorb at three places in the spectrum a factor of about a hundred thousand apart in photon
  energy, and what decides how strongly and how sharply it absorbs at each?
- **Answer:** Each motion has its own ladder of levels, and light is absorbed where its photons match a gap; the strength is set by the
  transition dipole, which symmetry can make zero, and by how many molecules the Boltzmann factor puts in the lower level, and the
  sharpness by the molecules' motion and the lifetime of the levels.
- **Steps** (one per subsection):
  1. Three ways light and a molecule meet (absorption, two emissions, scattering; Figure 1).
  2. How much light is absorbed (Beer–Lambert; Figure 2; the Worked example).
  3. Why some transitions are forbidden (the transition dipole; Δ*l* = ±1 recalled).
  4. How many molecules are ready to absorb (populations; the misconception).
  5. Why lines have widths (Doppler and lifetime; the Quick example; In practice).
- **Entry: the result itself.** CO absorbs microwaves (rotation), infrared light (vibration) and ultraviolet light (electrons), with photon
  energies in the ratios the script gives (Table 1). By the end of the first page the reader knows that the section explains where, how
  strongly and how sharply. The other Chapter 22 entries differ: 22.2 opens with a historical episode (16.3's CO line, now read backward),
  22.3 with a puzzle (N<sub>2</sub> and O<sub>2</sub> silent in the infrared), 22.4 with the result itself in another form (the HCl band at
  high resolution), 22.5 with the puzzle of 22.3 closed (CO<sub>2</sub>). Two sections open with a result: make yours a table of three numbers
  and 22.4's a picture, so that they do not read alike.

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **13.1** (`sec-ch13-waves`): wavenumber (term), `eq-ch13-wav-light`, `eq-ch13-wav-wavenumber`, Figure 13.3 (`fig-ch13-wav-spectrum`),
  electromagnetic spectrum (term); Example 13.1 (`ex-ch13-wav-cesium`, the cesium microwave); Practice item `prc-ch13-wav-infrared` (an
  infrared band converted to wavelength and frequency: do not repeat as a Practice item).
- **13.2** (`sec-ch13-photons`): photon, *E* = *hν* (`eq-ch13-pho-photon`); **13.3** (`sec-ch13-discrete`): line, emission and absorption
  spectrum, energy levels (terms), `eq-ch13-dis-levels`, Figure 13.8 (`fig-ch13-dis-levels`), the Boltzmann factor for a solid's vibrations
  (Math note), A look back "Dark lines in sunlight".
- **10.1** (`sec-ch10-rates`): absorbance following NO<sub>2</sub>, the Beer–Lambert law named, stopped-flow and flash photolysis (terms),
  Practice item `prc-ch10-rat-method` (absorbance as a method).
- **11.1** (`sec-ch11-collisions`): the Boltzmann factor (Math note), `eq-ch11-cls-frac`; **1.2** (`sec-ch01-speeds`): Maxwell–Boltzmann
  distribution (term), `eq-ch01-spd-mb`, `eq-ch01-spd-vmp`, `eq-ch01-spd-vmean`, Example 1.2 (`ex-ch01-spd-n2`).
- **15.3** (`sec-ch15-oscillator`): the Math note on odd and even functions, Table 15.3 (`tab-ch15-osc-molecules`, *hν*/*k*<sub>B</sub>*T* at
  298 K for H<sub>2</sub>, D<sub>2</sub>, HF, HCl, CO, N<sub>2</sub>, O<sub>2</sub>, I<sub>2</sub>), Example 15.3 (`ex-ch15-osc-hcl`).
- **16.3** (`sec-ch16-rotor`): rigid rotor (term), `eq-ch16-rot-rotor`, Example 16.3 (`ex-ch16-rot-hcl`, HCl's first rotational step and its
  ratio to *k*<sub>B</sub>*T*), In practice "A molecule's rotation seen across the Galaxy" (CO's line from the rigid rotor and in the
  laboratory; the Orion Nebula, `history.co-interstellar-1970`).
- **17.3** (`sec-ch17-spin`): parity, selection rule (terms), Δ*l* = ±1 and the sodium lines; **18.4** (`sec-ch18-terms`): atomic absorption
  spectrometry (term), In practice "Counting atoms by their lines".
- **14.4** (`sec-ch14-uncertainty`): Heisenberg uncertainty principle (term), `eq-ch14-unc-heis`.
- **19.4** (`sec-ch19-polar`): dipole moment (term), the debye; **20.2** (`sec-ch20-huckel`): β-carotene's color and polyene gaps (context only;
  23.1 owns color).

Molecules and data already used elsewhere: CO's rotational line (16.3), CO's force constant (15.3's Your turn), HCl's rotation and vibration
(15.3, 16.3), benzene's ultraviolet bands (16.1, Table 16.1). Nothing on the Beer–Lambert equation, the molar absorption coefficient, the
transition dipole, stimulated emission, populations of molecular levels or line widths exists before Chapter 22.
