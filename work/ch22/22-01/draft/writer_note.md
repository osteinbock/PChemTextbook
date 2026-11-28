# Writer note: Section 22.1 Absorbing and scattering light

Writer agent (claude-opus-5-5), 2026-11-15. Sandbox `sandboxes/s221`. Prompts: `work/prompts/writer_common_v4.md`,
`work/prompts/writer_part4_2026-11-15.md`; packet `work/ch22/22-01/packet.md`.

## Storyline (written before drafting)

- **Question:** One molecule, carbon monoxide, absorbs in three regions of the spectrum whose photon energies differ by a
  factor of about 1.7 × 10⁴ (script; the packet's "hundred thousand" is too high, registry note). What decides where it
  absorbs, how strongly, and how sharply?
- **Answer:** Each kind of motion has its own ladder of levels, and light is taken up where a photon matches a gap
  (13.3's resonance condition). How strongly is set by the transition dipole, which symmetry can make zero, and by how
  many molecules the Boltzmann factor leaves in the lower level (net of stimulated emission); how sharply, by the
  molecules' motion (Doppler) and by how long the levels last (lifetime).
- **Entry:** the result itself, as a table of three numbers (CO's three steps in cm⁻¹ and against k_BT), not a picture
  (22.4 opens with the HCl band as a picture).
- **Steps (one subsection each):**
  1. Three ways light and a molecule meet: absorption, stimulated and spontaneous emission; Rayleigh and Raman
     scattering (Figure 1).
  2. How much light is absorbed: the Beer–Lambert law from a thin slice, absorbance and ε (Math note on log10), Figure 2,
     Worked example (β-carotene), the limits, In practice (pulse oximeter).
  3. Why some transitions are forbidden: the oscillating charge picture, the transition dipole, the odd-function Math
     note, 1s → 2s against 1s → 2p; gross and specific selection rules; CO passes all three tests.
  4. How many molecules are ready to absorb: the population ratio, CO's rotational, vibrational and electronic levels at
     298 K, stimulated emission nearly cancelling absorption in the microwave; the misconception (strength against gap).
  5. Why lines have widths: Doppler (Quick example, CO's infrared line), resolution of rotational structure, lifetime
     (CO's ultraviolet state), collisions in a clause.

## Length

3,750 words by `tools/prose_stats.py` (text, boxes, table and its note; captions excluded), against the target of
4,000 (5 pages × 800). In print the section fills exactly five pages (pp. 4–8 of the short book). It ends 7 percent
below the target because the scope is covered and the five pages are full: the packet's outline decision 2 made the
section lighter (13.1 and 10.1 teach the spectrum, the units and absorbance), and I did not want to pad. Proportions:
lead and table about 330 words; processes and scattering about 560; Beer–Lambert with Math note, Worked example, limits
and In practice about 1,100 (over the packet's 800 + 150 because the derivation from a slice is spelled out); transition
dipole with Math note and selection rules about 760; populations with misconception about 640; widths about 560.

## First sentences of the paragraphs, in order

1. Carbon monoxide takes up light in three regions of the spectrum, listed in Table 22.1.
2. Every absorption spectrum records three things about a molecule, where it takes up light, how strongly and how
   sharply.
3. When the photon energy matches the gap between two levels, light and a molecule can exchange energy in three ways
   (Figure 22.1).
4. The three processes run at rates that depend on different quantities.
5. Accordingly, a sample takes energy out of a beam only because its lower states hold more molecules than its upper
   states, so that absorption outpaces stimulated emission.
6. Light whose photons match no gap still acts on a molecule.
7. General chemistry treats the absorbance of a solution as proportional to its concentration, and Section 10.1 used
   that proportionality to follow a reaction.
8. We follow a beam of light of one wavelength through a solution of an absorbing species J and look at a thin slice.
9. The relation between absorbance and concentration in Eq. 22.1 is the Beer–Lambert law.
10. (Math note) The absorbance log10(I0/I) counts how many factors of ten the light loses on its way through the sample.
11. Chemists quote ε in L mol⁻¹ cm⁻¹, with the path length in centimeters and the concentration in moles per liter.
12. Once ε is known at one wavelength, one reading there gives the concentration.
13. (Example 22.1) A solution of β-carotene in hexane has an absorbance of 0.800 at 451.0 nm …
14. The law holds under three conditions, and a careful measurement is set up to meet each of them.
15. (In practice) A pulse oximeter clipped to a finger sends red light at 660 nm and infrared light at 940 nm through
    the tissue and reads the absorbance at each wavelength.
16. Matching a gap is necessary for absorption but not sufficient, and the second condition comes from the way light
    pushes on charges.
17. The amplitude of the oscillating dipole is the transition dipole moment, [Eq. 22.2].
18. The transition dipole has the unit of a dipole moment and is quoted in debye, like the dipole moments of Section 19.4.
19. Many transition dipoles vanish exactly, and symmetry alone shows which ones.
20. (Math note) A function is odd if f(−x) = −f(x), like x itself, and even if f(−x) = f(x), like x².
21. The 1s and 2s orbitals depend only on the distance r from the nucleus, so both are even, while z is odd.
22. Selection rules for molecules come in two kinds, one about the molecule and one about its quantum numbers.
23. All three steps of Table 22.1 pass these tests, which is why carbon monoxide absorbs in all three regions.
24. A molecule can absorb only out of the level it occupies, so the strength of a line also depends on how many molecules
    sit in its lower level.
25. We now compare how the three ladders of Table 22.1 are filled in carbon monoxide at 298 K.
26. These populations leave a clear mark on the spectra of carbon monoxide.
27. The small fraction that survives follows from the linear approximation e^(−x) ≈ 1 − x for x ≪ 1 (Eq. 0.9).
28. We can now see the strength of a line as the product of two factors.
29. (Misconception) It is tempting to think that a stronger absorption means a larger energy gap …
30. No absorption line is infinitely sharp, since each covers a narrow range of wavenumbers around the resonance.
31. A molecule that moves toward the light source meets the wave crests more often than a molecule at rest.
32. (Quick example) For a line in the infrared band of CO near 2143 cm⁻¹ at 298 K, …
33. A width this narrow leaves room for fine detail in the spectrum of a gas.
34. Even a molecule at rest absorbs over a range of wavenumbers if its upper level does not last forever.
35. We take the first strongly absorbing excited state of CO as an example of a short-lived level.

**Share of words before the main result.** The main result, that where a molecule absorbs is set by the gap, and how
strongly by the transition dipole and the lower level's population, is stated in paragraph 2, after about 330 words
(9 percent, mostly the entry and Table 22.1). Its quantitative forms follow at about 30 percent (Eq. 22.1), 50 percent
(Eq. 22.2) and 65 percent (Eq. 22.3).

## Prose statistics (`tools/prose_stats.py`, final)

Median sentence 18 words; 0 short paragraph openers; 1 colon (the "[Answer: …]" of Your turn) = 0.3 per 1,000 words;
no short pairs; no sentence over 40 words in the running text; "hence" 2 times, "accordingly" 3, "notice", "very" and
"really" 0; no paragraph over six sentences; no sentence opens with a cross-reference; the section ends on the
collisions sentence, not a summary.

## Decisions and things I was unsure about

- **Entry ratio.** The script prints CO's UV/microwave photon-energy ratio, 1.7 × 10⁴ (asserted against the registry
  note); "a hundred thousand" is not used. Ratios 557 (IR/microwave) and 30.2 (UV/IR) also printed.
- **Table 22.1** has four columns (region, motion, ν̃/cm⁻¹, ΔE/k_BT); no radio row (CO has no NMR signal of its own, and
  the row would only name NMR); the electronic row uses ν_00 (64,748 cm⁻¹), not T_e (registry note). The vibrational
  step is G(1) − G(0) = ω_e − 2ω_ex_e = 2143 cm⁻¹, "computed from the measured vibrational constants" in the table note;
  anharmonicity itself is not named (22.3's).
- **Lifetime broadening (packet §1 change).** 14.4 has no time–energy relation. The text states Eq. 22.5 as a result,
  with its condition (upper level decays exponentially; lower level much longer lived, as a ground state), and argues it
  in two sentences: a level that lasts τ gives a wave train of duration τ, and a wave of finite duration needs a spread
  of frequencies, "in the same way" as a wave packet confined in space needs a spread of wavelengths (cited to 14.4 and
  Figure 14.7 only for that idea). It adds that the width in energy is ħ/τ. I used ≈ as the packet does, although for
  an exponential decay the full width 1/(2πτ) of the Lorentzian is exact.
- **Rates without Einstein symbols.** Absorption and stimulated emission are stated in words as proportional to the
  intensity and to the number of molecules in the starting state, "with equal proportionality constants when one state is
  compared with one state" (the degeneracy-correct form, so that J = 1 holding 2.94 times as many molecules as J = 0 does
  not contradict "the lower level holds more"). The ν³ dependence of spontaneous emission is stated in words as a result
  of the theory. No A or B coefficients, no lasers, no population inversion.
- **Net absorption.** The excess per state, 1 − exp(−ΔE/k_BT), is computed for CO's J = 0 → 1 line (1.8 percent) and
  linked to the linear approximation of Eq. 0.9 (≈ ΔE/k_BT); the weak-signal sentence is hedged ("probably one reason");
  no pointer to Chapter 24.
- **Vibrational quantum number.** Following the packet's cleaner choice, the symbol v for the vibrational quantum number
  does not appear anywhere in the section; vibrational levels are named in words. v_x appears only in the widths
  subsection.
- **dτ and τ.** The volume element dτ (Part III's convention, 17.2, 18.1, 19.2) appears once, in Eq. 22.2; the lifetime
  τ appears only in the widths subsection. A small collision that the packet's own notation implies; the alternative
  would be dV in Eq. 22.2. Editor's call.
- **Figure 2 is illustrative.** The registry stores only β-carotene's peak (451.0 nm, ε = 139,500 L mol⁻¹ cm⁻¹,
  PhotochemCAD 041), not the spectrum. Downloading the data file is a separate step I did not take. Following the
  packet's fallback, Figure 2 is a Gaussian band of stated width (70 nm at half height, chosen) through the measured peak,
  and the caption says "the band shape is illustrative ... not a measured spectrum". **Proposal:** a registry agent adds
  the PhotochemCAD file `041-abs.txt` (open data, already the cited source) so that Figure 2 shows the measured band
  (it has vibronic structure that the Gaussian lacks).
- **Worked example chromophore.** β-carotene (already a "Beer–Lambert case" in the registry note). 15.1 and 20.2 used
  only its wavelength and color, never its ε, so no earlier example is reused. "The orange pigment of carrots" is stated
  without a registry source (common knowledge; the registry's derive line gives "looks orange").
- **Misconception pair.** β-carotene (139,500 at 451.0 nm) against benzene (210 at 254.8 nm, 16.1's band): benzene's
  photons carry 1.77 times the energy, β-carotene absorbs about 660 times more strongly. No overtone example (22.3's). The
  benzene band is not called "forbidden" (23.1 owns that discussion); the box says the difference lies in the transition
  dipoles.
- **Doppler line.** A line of CO's infrared band near 2143 cm⁻¹ at 298 K (not 22.2's J = 1–0 line, not 22.4's HCl lines).
  The band has no line exactly at 2143 cm⁻¹; the text says "near", and the width scales with ν̃ so three figures are not
  affected. Result 5.01 × 10⁻³ cm⁻¹ (150 MHz), 2.34 × 10⁻⁶ of ν̃. Added a short paragraph that the rotational step,
  3.845 cm⁻¹, is about 770 Doppler widths, so rotational structure is resolved in a gas.
- **Lifetime example.** CO A ¹Π (v = 0) radiative lifetime 10.7 ns (Huber–Herzberg note 50; note 50 also mentions values
  about 50% larger from one other study, which I did not discuss): width 4.96 × 10⁻⁴ cm⁻¹ (14.9 MHz), against a Doppler
  width of 0.15 cm⁻¹ for the UV lines at 298 K (about 300 times larger). Not called a fluorescence lifetime; the Na 3p
  lifetime (from A_ki) was not used because it would need the Einstein A.
- **Gross and specific selection rules** are termed (the outline's words); if the style checker finds the pair too close
  to a commercial text, the fallback is the plain wording the packet gives.
- **Forward pointer.** One: "For a rotating molecule the two rules become a permanent dipole and ΔJ = ±1 (Section 22.2)",
  which 22.2 delivers. 21.3 is cited backward, in a parenthesis, for the symmetry rule.
- **In practice (pulse oximeter).** Uses `species.hemoglobin.molar_extinction_prahl` and
  `materials.pulse_oximetry.wavelengths_jubran`: ratios 10.1 (660 nm) and 0.571 (940 nm), and the red/IR absorbance ratio
  from 4.65 (no oxygen) to 0.263 (fully oxygenated) in the simple Beer–Lambert picture. The sentence that the device uses
  the part of the absorbance that rises and falls with the pulse is the principle of pulse oximetry as Jubran (2015)
  describes it; the registry entry quotes only the wavelengths from that paper, so a numbers checker may want the
  sentence added to the entry's quote.
- **P22.2 uses tryptophan's absorption** (ε = 5579 at 278.0 nm, `species.C11H12N2O2...`, added by the Chapters 23–24
  registry agent). Only the absorption coefficient is used; the fluorescence quantities are 23.2's.
- **P22.3 and C22.2** use 1500 K as "a temperature chosen for illustration" (no flame temperature in the registry); C22.2
  uses Earth's average surface temperature, 288 K (`materials.earth.average_surface_temperature_nasa`).
- **"Answer: …" lines** end every solution, as the Part IV prompt asks.
- **Rounding.** Every printed chain follows from its printed inputs (asserted in the script). Two places needed fewer
  figures to make that true: HCl's vibrational ratio at 298 K is printed to one figure (9 × 10⁻⁷), and the UV Doppler
  width to two (0.15 cm⁻¹).

## Notation (proposals for `spec/notation.md` §9, all used only in this section unless noted)

| Proposed | Meaning | Note |
| --- | --- | --- |
| *I*, *I*₀ | transmitted and incident intensity | *I* is the moment of inertia in Ch. 16 and 22.2 (other sections); the transmitted fraction is written *I*/*I*₀, never *T* |
| *L* | path length in the Beer–Lambert law | not *l* (orbital quantum number in the same section) |
| *N*_u, *N*_l | numbers of molecules in the upper and lower level | upright subscripts; 22.2 uses *N*_J |
| *δν̃*, *δν̃*_D, *δν̃*_L | line width (full width at half maximum), Doppler and lifetime widths | *δ* is the chemical shift (Ch. 24) and partial charge (19.4) |
| *τ* | lifetime of a level | 10.3's relaxation time is another chapter; see dτ above |
| *v*_x | velocity component along the beam (Doppler argument) | the vibrational quantum number *v* does not appear in 22.1 |
| *m* | mass of one molecule (Doppler) | not *μ* |
| μ̂ (`\hat{\vect{\mu}}`) | dipole moment operator in Eq. 22.2 | vector operator with a hat, notation.md §1 |
| [J] | amount concentration of the absorbing species J | already in §3 as [B]; J as the generic species label, as 10.1 uses it |

No new macros were needed.

## Registry

No values were added. All inputs were already in the sandbox registry (the Chapters 21–22 registry agent's entries and
the book registry): `species.CO.{rotational_lines_cdms, diatomic_constants_X_huber_herzberg, electronic_state_A_huber_herzberg,
dipole_moment_cccbdb}`, `species.C40H56.uv_vis_absorption_hexane_photochemcad`, `species.C6H6.uv_absorption_cyclohexane_photochemcad`,
`species.C11H12N2O2.absorption_fluorescence_water_photochemcad` (ε only), `species.HCl.{diatomic_constants_X_huber_herzberg,
rovib_higher_order_huber_herzberg}`, `species.hemoglobin.molar_extinction_prahl`, `materials.pulse_oximetry.wavelengths_jubran`,
`materials.earth.average_surface_temperature_nasa`, nuclides H-1, C-12, O-16, F-19, I-127, constants h, c, k_B, N_A, m_u.

**Registry numbers check (`work/ch21/flags_registry.json`).** N1–N7 concern 22.2–22.5 entries; none touches a value used
here. The registry note's own correction (1.7 × 10⁴, not 10⁵) is applied and asserted in the script. The note's Doppler
width of the J = 1–0 line at 300 K is not used (other line, 298 K).

## Interactives (none in the text; where they would go)

1. A cell whose concentration and path length the student changes while the transmitted light and the absorbance update
   (Figure 22.2 and Example 22.1 are its static equivalent).
2. A line whose temperature and lifetime the student changes while its Doppler and lifetime widths update (the Quick
   example and the last paragraph are its static equivalent).

## Builds and checks (final, 2026-11-15)

- `build_figures.ps1`: both figures built (`ch22_01_processes` PDF + SVG with 24 text elements; `ch22_01_absorbance`
  PDF, SVG, CSV); both rendered and inspected at full size (labels clear, no overlaps).
- `build_print.ps1`: no undefined references; veraPDF `PASS ... book_print.pdf ua2`. The section prints on pages 4–8
  of the short book (PDF pages 10–14), exactly its five-page budget; Table 22.1 set at the bottom of the first column
  (`[!b]`) so it does not float above the section heading on the opener page.
- `tools/column_gaps.py --pages 10-14`: 0 columns with a gap over 10 percent.
- `build_html.ps1`: "Conversion complete: No obvious problems".
- Headless axe audit (`sandboxes/s221/axe_audit.js`, FILTER as in the packet; result `sandboxes/s221/axe_result.json`):
  19 pages, 76 runs, **0 violations, 0 pages overflowing at 320 px**. Earlier runs found an empty-table-header
  violation (Table 22.1's math-only headers; fixed with "Step," and "Ratio," words) and 320 px overflow from three wide
  displays (the Example's fraction, the Quick example's chain, two solution displays); all split into shorter lines.
  `axe.min.js` removed again.
- `tools/si_comma_check.py`: 0 hits. Values with a thousands comma (64,748; 139,500; 31,000; 11,158) appear only in
  text mode, never inside `\SI`, `\num` or math.
- MathML checked: Eq. 22.2 reads as bold italic μ with subscript fi, an integral, ψ_f*, μ-hat, ψ_i, dτ; log₁₀, δν̃ and
  the Doppler formula are real MathML.