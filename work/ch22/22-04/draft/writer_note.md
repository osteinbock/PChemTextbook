# Writer note, Section 22.4 Vibration–rotation bands and Raman spectra

Writer agent (claude-opus-5-5), 2026-11-15, sandbox `sandboxes/s224`. Prompts: `work/prompts/writer_common_v4.md`,
`work/prompts/writer_part4_2026-11-15.md`; packet `work/ch22/22-04/packet.md`.

## Storyline (written before drafting)

- **Question.** Why does the infrared band of HCl, seen at high resolution, split into two combs with a gap in the middle
  and every tooth doubled, and how do N2 and O2, silent in the infrared, show their rotations and vibrations at all?
- **Answer.** Each vibrational step also changes the rotation by one unit up or down, so the lines fall on either side of
  an empty band origin, spaced by the rotational constants of two vibrational levels that combination differences pull
  apart; chlorine's two isotopes give two slightly shifted copies of the band. Raman scattering, through a polarizability
  that changes as the molecule turns and stretches, shows rotation in steps of two and the vibration of every diatomic,
  with line strengths that the nuclear spins make alternate.
- **Steps** (one subsection each):
  1. Rotation on top of vibration: the P and R branches, the missing Q branch, the gap (Figure 1).
  2. Reading the HCl band: two rotational constants, the Math note on combination differences, the isotope doubling,
     the Worked example (B0, B1, r0, r1 of H35Cl).
  3. Light that comes back with a different color: polarizability, the induced dipole, Stokes and anti-Stokes lines,
     the Raman shift; the misconception.
  4. Rules for scattering: ΔJ = 0, ±2, lines at B(4J + 6), N2's rotational Raman spectrum (Figure 2), the vibrational
     Raman lines of N2 and O2.
  5. Lines that alternate in strength: nuclear spin statistics, 2 : 1 for 14N2, missing levels in 16O2; In practice
     (ultramarine on a painted beehive panel).
- **Entry.** The result itself, as a picture: the HCl band described in two sentences, Figure 1 placed at once; the lead
  then says that the section reads both features and turns to scattering.

The storyline was kept as the packet proposed it.

## Files

- `sandboxes/s224/src/ch22_04.tex` (section), `src/ch22_04_practice.tex` (6 Practice items, 3 Challenges),
  `src/ch22_04_solutions.tex` (full solutions, each ending in one line `Answer: …`).
- `sandboxes/s224/compute/ch22/ch22_04.py` writes `compute/out/ch22_04.tex` (161 `\val` keys) and
  `figures/ch22_04_hcl.{pdf,svg,csv}`, `figures/ch22_04_raman.{pdf,svg,csv}`.
- Registry: one entry added to `sandboxes/s224/registry/data.json` (below).

## Length

prose_stats: 2957 words against the target of 3200 (range 2560–3840), 92% of the target. I stopped there because
the outline's scope is covered and the packet says the section is full (spin statistics kept brief); padding the
Raman part would repeat 22.1. Median sentence 20 words, 0 short paragraph openers, 0.3 colons per 1,000 words,
no sentence over about 40 words, no sentence opening with a cross-reference, "hence" once, "accordingly" twice,
no "notice", "very" or "really".

## First sentences of the paragraphs, in order

Lead: "Recorded at high resolution, the infrared band of hydrogen chloride … is not one line but two combs of sharp
lines with an empty gap between them." / "Nitrogen and oxygen, the main gases of the air, show no such band, because
their vibrations do not change a dipole."

1. Rotation on top of vibration: "A molecule of HCl in a gas rotates while it vibrates, and the photon that raises
   its vibration … must change its rotation as well." / "Lines with ΔJ = +1 form the R branch …" / "If both
   vibrational levels had the same rotational constant B̃, the band would be simple to read." / "The heights in
   Figure 22.1 follow the populations of the lower levels at 298 K …"
2. Reading the HCl band: "Each vibrational level has its own rotational constant …" / "Multiplying out the products
   shows what the difference between the two constants does." / "To read B̃0 and B̃1 from single lines we would also
   need ν̃0, the position of a line that does not exist." / Math note: "The lines R(J − 1) and P(J + 1) both end on
   the level with v = 1 and J …" / "The doubling of every line in Figure 22.1b has a simpler cause." / "The
   rotational constant scales as 1/μ, so the lines of H37Cl are also spaced a little more closely." / Worked
   example.
3. Light that comes back with a different color: "When light passes through a gas, its oscillating electric field
   pushes the electrons of each molecule one way and the nuclei the other." / "Like the current in a radio antenna,
   a dipole that oscillates radiates at its own frequency." / "In the language of photons, a scattered photon has
   lost or gained exactly one step of the molecule." / "Anti-Stokes lines need molecules in the excited level, so
   they are weaker by the population ratio of Section 22.1." / Misconception.
4. Rules for scattering: "A motion shows up in Raman scattering when it changes the polarizability, just as a
   motion shows up in absorption when it changes the dipole." / "A linear molecule turned through half a turn looks
   the same to the field …" / "The spectrum of N2 computed in this way is shown in Figure 22.2." / "Each anti-Stokes
   line … is slightly weaker than its Stokes partner …" / "The polarizability also changes as a bond stretches …"
5. Lines that alternate in strength: "The lines of Figure 22.2 alternate …" / "Exchanging the two nuclei of N2
   reverses the direction of the bond …" / "The counting leaves no choice at all for 16O2 …" / In practice.

**Share before the main result.** The P and R branches and the band origin are named at about 20% of the words; the
branch formulas (Eq. 22.1 in the sandbox) appear at about 40%, after the first subsection has shown the band in
Figure 1. Raman scattering starts at about 60%.

## Numbers, registry, and the checker's findings

- **HCl band lines are computed, not measured** (registry note "Missing items"): the script computes every line
  of H35Cl from the Huber–Herzberg constants plus the higher-order α_v and D_v terms, and H37Cl by isotope scaling
  (ρ = (μ35/μ37)^1/2, Dunham powers). The text says "computed from the measured constants" in the Worked example's
  statement, the table note and the Figure 1 caption ("not a measured spectrum"). The script asserts the registry
  note's checks (B0 10.4403, B1 10.1362, R(0) 2906.25, P(1) 2865.10, ν0 2885.98, H37Cl 2883.87, ρ 0.999243).
  A measured line list (HITRAN, or an open laboratory paper) would make the Worked example stronger; I ask the
  registry agent for one if the editor-in-chief wants it.
- **Combination differences and centrifugal distortion** (registry note, "trip on"): with J = 1 the differences
  give B̃0 = 10.44 (agrees with the registry B0 at four figures, asserted, and so with 22.2's table) and B̃1 =
  10.13 cm⁻¹, one unit low in the fourth figure (registry B1 = 10.1362) because the computed lines include D̃
  (6D̃ ≈ 0.003 cm⁻¹). I kept the honest result and said so in the example in one sentence; r1 is 130.3 pm either
  way (asserted). The J = 2 pairs (10.43, 10.13) are printed as the check that shows the drift.
- **N7 (In practice source)**: I read Retko et al., Heritage Science 8, 120 (2020), in full (publisher PDF; CC BY
  4.0 statement on page 1) and added its facts to the sandbox registry with page and figure locators:
  `materials.beehive_panel_pk2.raman_identification_retko` (panel 1882, ca. 13 × 35 × 1.5 cm, Slovene Ethnographic
  Museum ref. PK2; LabRAM HR800; lasers 785 and 514 nm; ultramarine band 547 cm⁻¹ at 785 nm, non-invasive point R11,
  Fig. 4a; Prussian blue bands 281, 539, 2155 cm⁻¹; Fig. 5 parameters 10 s, 2 accumulations, about 2 mW, which belong
  to the cross-section spectra and are not printed). Addition checked as purely additive (32 lines, written with
  `tools/registry_json.py` `dump`). Needs merging into the book registry.
- N1–N6 concern other sections; no effect here.
- **Chosen values, said so in the text:** the 532 nm green laser ("a common choice"), the flame temperature 2000 K
  in P22.4 ("chosen for illustration") and the population ratio 0.100 in C22.2 ("a value chosen for
  illustration"). The 785 nm laser comes from the In practice source.
- **Nuclear spins** from `nuclides.*.spin_parity_nubase2020` (N-14: 1, O-16: 0, H-1: 1/2); the checker could not
  open NUBASE2020 (HTTP 402), the stored spins are the standard values. The spin-statistics rules are not from that
  source (registry note); the text derives the 2 : 1 from 18.3's exchange rule and counting.
- Five-digit wavenumbers (18,797; 12,739; 17,241; …) are written as `\val{key}~$\mathrm{cm^{-1}}$`, never inside
  `\SI` or `\num`; `tools/si_comma_check.py` reports 0 hits.
- Small counts in running prose (three spin states, nine, six, three, "twice", ten spacings) come from the script
  as words (`-w` keys).

## Decisions where I departed from the packet, or was unsure

- **Misconception lasers:** the packet suggests a blue and a green laser; I used the green 532 nm laser of the
  preceding paragraph and the near-infrared 785 nm laser of the In practice source, so that no new chosen value
  was needed, and O2's vibrational line (N2's wavelengths are P22.3). Opener kept as "Some students picture …";
  22.2's box also opens with "Some students", so the chapter reader may want one of them changed.
- **Figure 2 heights** include the standard line-strength factor for ΔJ = 2, (J + 1)(J + 2)/(2J + 3), with the
  population per state of the starting level and the spin weight. With the level population (2J + 1) alone, as the
  packet sketched, the anti-Stokes lines at low J came out stronger than their Stokes partners, the opposite of
  the message; with the symmetric strength factor every anti-Stokes line is weaker by exactly the Boltzmann factor of
  its step. The caption says what the heights combine and that the frequency factor is left out.
- **Isotope splitting:** the packet says the splitting "grows away from the band center"; the script shows it grows
  along the R branch (2.14 → 2.32 cm⁻¹ at R(8)) and shrinks along the P branch (1.82 cm⁻¹ at P(8)), because the
  smaller B̃ of H37Cl works against the origin shift in the P branch. The text says so.
- **Q branch:** NO is not named (the registry note names NO only as left out of 22.2's table, not for its Q
  branch); the text says only "for HCl in its ground state the rule ΔJ = ±1 excludes them".
- **DCl practice item:** no DCl constants are stored, so the isotope item uses H37Cl (from the table), as the
  packet allows.
- **Forward pointer:** one, to Section 22.5 ("In a molecule with a center of inversion the two kinds of spectrum see
  different vibrations"), as the packet suggests; 22.5 delivers it with the exclusion rule.
- **The induced-dipole display** uses a field amplitude **E**0 (bold, `\vect{E}_0`) and a polarizability α = α0 +
  α1 cos 2πν_vib t; the product-to-sum identity is stated in a clause, not a Math note (one sentence of algebra).
- **Ultramarine:** the box says only what the paper shows (the 547 cm⁻¹ band identifies ultramarine in the blue
  areas, measured with the whole panel under the objective); no chemistry of the band's origin, which the paper
  does not give for the Raman band.
- **Polarizability of N2** is printed in SI (1.903 × 10⁻⁴⁰ C m² V⁻¹, from the CCCBDB polarizability volume times
  4πε0) and compared with CO2 (ratio 1.5); the anisotropy that drives rotational Raman is not stored, so it is
  described in words only.

## Notation to add to `spec/notation.md` §9 (proposals)

| Proposed | Meaning | Note |
| --- | --- | --- |
| R(J), P(J) (upright R, P), Q | lines and branches of a vibration–rotation band | upright, so never the gas constant R or a steric factor P |
| ν̃0 | band origin | 22.5 uses ν̃1, ν̃2, ν̃3 as mode numbers |
| B̃0, B̃1, r0, r1 | rotational constants and bond lengths of v = 0 and v = 1 | B̃0, r0 from 22.2 |
| F̃v(J) | rotational term of vibrational level v | subscript v added to 22.2's F̃(J) |
| α, α0, α1 | polarizability, its mean and the amplitude of its change | α is the expansion coefficient (2.5), Coulomb integral (19–20) and spin function (18.3) in other chapters |
| **μ**ind, **E**, **E**0 | induced dipole, electric field of the light and its amplitude (bold, `\vect`) | energy is not written E in this section |
| Δν̃ = ν̃in − ν̃ | Raman shift (positive for Stokes lines), ν̃in the wavenumber of the incident light | |
| ν_in, ν_vib | frequencies of the light and of the vibration | in the induced-dipole display only |

## Figures

1. `fig-ch22-ban-hcl` (one column, two panels): (a) the whole band, P and R branches labeled, band origin dotted,
   gap marked; (b) P(2), P(1), R(0), R(1) enlarged with the H37Cl partners (dashed, open circles) and direct labels.
   Garnet solid for H35Cl, steel blue dashed with open circles for H37Cl (never color alone). Wavenumber increases
   to the right. CSV: molecule, line, ν̃, relative height. Rendered and checked (labels clear of sticks).
2. `fig-ch22-ban-raman` (one column): N2 Stokes and anti-Stokes lines to ±125 cm⁻¹, laser line cut off and labeled,
   6B̃ and 4B̃ marked, 2 : 1 alternation. CSV: side, lower J, ν̃ − ν̃in, relative height. Rendered and checked.

**Interactive (not added):** the HCl band with a resolution slider, the isotope doublets merging into single lines
at low resolution and the branches into two humps at lower resolution still; Figure 22.1 is its static equivalent.

## Builds and checks (final sources, 2026-11-15)

- `build_figures.ps1`: compute scripts ran without error; both figures rendered to PNG and inspected (two rounds of
  label fixes: panel letters moved off the P(2) label, outward ticks so they are not mistaken for sticks, the 4B̃
  arrow moved above the lines).
- `build_print.ps1`: **PASS** (veraPDF, PDF/UA-2), no overfull boxes; `tools/column_gaps.py` on pages 10–14 (the
  section's printed pages 4–7 and the practice page): 0 columns with a gap over 10%.
- `build_html.ps1`: "Conversion complete: No obvious problems"; `Ch22.S4.html` h1 1, box titles 3, leftovers 0.
- Headless axe (`sandboxes/s224/axe_audit.js`, FILTER as in the packet): 19 pages, 76 runs, **0 violations, no
  overflow at 320 px**. Two earlier rounds fixed real faults: the combination-difference display was 367 px wide at
  320 px (now four aligned lines); the table's row headers were math only ("empty-table-header", now plain text
  "P(3)" … "R(3)"); three inline chains in the Chapter 22 solutions page overflowed (split at the relation signs).
  `axe.min.js` removed afterward.
- `tools/si_comma_check.py sandboxes/s224`: 0 hits. `prose_stats`: see Length above.
- MathML: line labels are written `\operatorname{R}(J)`, `\operatorname{P}(J)`, so MathML has R, the
  function-application operator and (J), read as "R of J" rather than "R times J"; **μ**ind = α**E** is bold mu
  with subscript ind, alpha, bold E. B̃1(J + 1)(J + 2) reads as a product, as it is.
- The figure CSV names the isotopes in words ("HCl with chlorine-35"), because the HTML post-processor turns digits
  after a letter into subscripts (H35Cl became H<sub>35</sub>Cl). The same will hit any isotope label in any CSV;
  worth a rule in the post-processor (orchestrator).

## Unresolved, for the editor or orchestrator

- Merge `materials.beehive_panel_pk2` into the book registry.
- A measured HCl line list (HITRAN account or an open paper) would let the Worked example use measured lines.
- 22.2 and this section both open their misconception with "Some students"; the chapter reader may change one.
- The Worked example cites "the table of Section 22.2" for B̃0 of HCl; 22.2 is still a placeholder in this sandbox.
