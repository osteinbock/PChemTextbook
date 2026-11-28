# Writer note: Section 24.1 Nuclear spins in a magnetic field

Writer agent (model claude-opus-5-5), 2026-11-15. Sandbox `sandboxes/s241`. Files: `src/ch24_01.tex`,
`src/ch24_01_practice.tex`, `src/ch24_01_solutions.tex`, `compute/ch24/ch24_01.py`,
`figures/ch24_01_levels.{pdf,svg,csv}`.

## Storyline (written before drafting)

- **Question:** How can radio waves, whose photons carry less than a millionth of a bond energy, detect the
  hydrogen atoms of a molecule at all, and why do chemists buy ever stronger magnets?
- **Answer:** A nucleus with spin is a small magnet. In a field its orientations are split by an energy
  proportional to the field; radio waves at the Larmor frequency, the rate at which the moment precesses about
  the field, flip it; and at room temperature the lower level holds only a tiny excess of nuclei, an excess,
  and with it the signal, that grows in proportion to the field.
- **Entry:** a striking number (the packet's). In the 9.40 T magnet of a 400 MHz spectrometer the proton's gap
  is 0.160 J/mol, 3.7 x 10^-7 of the H-H bond energy of Section 19.1 and about 15,500 times smaller than RT;
  the excess in the lower level is 32 protons per million at 298 K. The lead then states the four steps.
- **Steps (one subsection each):**
  1. *Nuclei that carry spin*: I and m_I by analogy with 17.3; spin-zero 12C and 16O; nuclear magneton
     (m_p/m_e smaller than mu_B), g_N, gamma, mu_z = gamma hbar m_I; sign of gamma; Table 24.1.
  2. *Two levels and the frequency that joins them*: E = -gamma hbar m_I B0; alpha below beta for positive
     gamma (and the reverse for the electron of 17.3; EPR quotes g as positive); Delta m_I = +-1, so one line
     for every I; resonance condition; B0 = 0 limit; the entry's gap derived; NMR named; Figure 24.1.
  3. *A moment that turns about the field*: torque mu x B0, dL/dt = torque, precession like a top; the rate
     omega_L = gamma B0 in three lines; the same frequency in quantum mechanics (relative phase of alpha and
     beta, 14.1; cones of 16.2); resonance as pushes in step with a swing. A look back (1946) closes it.
  4. *Why a stronger magnet sees more*: Boltzmann ratio, Math note (small x), Eq. excess, x checked at
     9.40 T, contrast with a visible photon, when the approximation fails; absorption against stimulated
     emission; limiting cases; Worked example (a 1.41 T benchtop magnet, chosen); misconception (spins all
     lined up).

## First sentences of the paragraphs, in order

Entry: "A spectrometer of the kind that organic chemists use every day holds its sample in a magnet of 9.40 T,
the field we keep throughout this section."
Lead: "A nucleus with spin is a small magnet, and a magnetic field sets its orientations a tiny energy apart,
in proportion to the strength of the field."
*Nuclei that carry spin*
1. Many nuclei carry an angular momentum of their own, the nuclear spin, the angular momentum behind the
   nuclear spin statistics of Section 22.4.
2. The two nuclei of organic NMR, 1H and 13C, have I = 1/2 like the electron.
3. The size of a nuclear moment follows from the ring of charge of Section 17.3.
4. A nucleus does not follow the ring rule, any more than the electron did, whose spin moment Section 17.3
   found to be about twice the ring's value.
5. The moment per unit of angular momentum is the magnetogyric ratio gamma, also called the gyromagnetic ratio,
   and with it mu_z = gamma hbar m_I.
6. Table 24.1 lists I and gamma for the nuclei that chemists observe most often.
*Two levels and the frequency that joins them*
7. A magnet's energy in a field along z is E = -mu_z B (Section 17.3), and with Eq. 24.1 the energy of a
   nucleus in the state m_I becomes E = -gamma hbar m_I B0.
8. The sign of gamma decides which of the two levels lies lower, and it differs between the proton and the
   electron.
9. Radio waves can lift a nucleus from alpha to beta when the energy h nu of a photon matches the gap, and they
   bring others down from beta to alpha by stimulated emission (Section 22.1).
10. For protons in the 9.40 T magnet of the opening, Eq. 24.3 gives nu = 400.2 MHz (Table 24.1).
*A moment that turns about the field*
11. The resonance condition ties a frequency to the field, and a classical picture shows that the same
    frequency describes a motion of the nucleus itself.
12. A nucleus is not a compass needle, however, because its moment is tied to its angular momentum.
13. The rate of the precession follows from the size of the change.
14. Quantum mechanics gives the same frequency without a classical top.
15. Resonance, read this way, is a matter of timing between the radio waves and the precessing moment.
16. (A look back) Before 1946, nuclear moments were measured in Rabi's molecular beams, ...
*Why a stronger magnet sees more*
17. A sample holds a vast number of nuclei, and its signal depends on how they share the two levels.
18. With this approximation the difference of the populations becomes N_alpha - N_beta ~ N_alpha x.
19. The excess decides the signal because absorption and stimulated emission compete.
20. The limits of Eq. 24.5 tell the same story from other sides.
21. (Example 24.1) Small benchtop spectrometers use permanent magnets with much weaker fields than the 9.40 T
    of the text; we take 1.41 T as an example.
22. (Misconception) Some students picture the nuclear spins of a sample in a magnet all lined up along the
    field, like compass needles.

**Share of words before the main result.** The section has two main results, the resonance condition
(Eq. 24.3) and the excess (Eq. 24.5). The resonance condition first appears after about 37% of the section's
words (including Table 24.1's caption); its central number (the gap, 0.160 J/mol, and the 32 per million)
is in the first paragraph.

## Length

prose_stats: 2914 words in the source (it counts boxes and captions; median sentence 20 words, 1.7 short
sentences per 1,000 words, 2 flagged "short openers" that are false positives, a table row and the "For 1H,
..." step in the Worked example; 0.3 colons per 1,000 words). Target 3,200 (range 2,560-3,840). The section
ends about 290 words below the target itself, for three reasons: the packet's "about 150 words" A look back and
300-word entry came out at those sizes; the precession argument needed three sentences, not a derivation box;
and the editor-in-chief's proportion note of this morning asked for short boxes and no padding. Everything in
the outline row is covered; I added a contrast with a visible photon (x = 96.6 at 500 nm) and the populations
of a million protons (500,016 and 499,984), which are content, not filler. The print layout runs 3.3 pages.

## Decisions and deviations from the packet

1. **Two magnets, not one.** The packet asks for one magnet throughout (Table 1 and Figure 1 in "the magnet of
   the Worked example"). Stated by its 1H frequency, a "400 MHz" magnet makes the Worked example's 1H question
   trivial; stated by its field (9.40 T, the field of the registry check), the text already gives its 1H
   frequency and gap in subsection 2. So the text, Table 24.1 and the 32 per million use 9.40 T (said once as
   "the field we keep throughout this section"; the "400 MHz spectrometer" name follows from it), and the
   Worked example uses a 1.41 T benchtop permanent magnet (said to be chosen), which gives 60.04 MHz,
   15.10 MHz, an excess of 4.84 per million and 3.23 x 10^17 excess protons in 1.00 mL of water, and shows the
   proportionality to the field (ratio 6.67). Figure 24.1 marks both fields. If the editor prefers one magnet,
   the Worked example can move to 9.40 T, but then its first question repeats the text.
2. **Proton from CODATA, other nuclei from IAEA** (registry note "things a writer will trip on"): gamma_p and
   g_p from `constants.gamma_p` / `constants.g_p`; every other nucleus gamma = mu mu_N/(I hbar) from
   `nuclides.*.nmr_ground_state_iaea`. The script asserts that the IAEA proton moment agrees with CODATA to 8
   digits and that gamma_p = g_p mu_N/hbar to 10 digits. Frequencies at 9.40 T match the registry check
   (400.23, 61.44, 100.65, 28.92, 40.56, 376.65, 162.07 MHz) to the printed four figures.
3. **Registry numbers check (work/ch23/flags_registry.json):** N1 (gamma_p uncertainty) is fixed in the
   registry and the uncertainty is not used here; N7 (IAEA "bare nucleus" wording): the caption says only
   "computed from the measured moment of each nucleus" and the one forward pointer says that the electrons of
   a molecule shift each frequency by a few ppm (Section 24.2, as its packet's key idea delivers). N2-N6 and
   N8 concern entries this section does not use.
4. **Population excess:** 3.22 x 10^-5, "about 32 per million", at 9.40 T and 298 K (the check reproduced
   32 at 9.4 T, 298.15 K). The exact tanh(x/2) differs by 0.1 per mille (asserted). The entry says "about 32
   protons in every million", not "a few".
5. **Precession derived in the text**, in three sentences (geometric: |dL| = gamma L B0 sin(theta) dt along a
   circle of radius L sin(theta)), not left to a Challenge; C24.2 does the same with components and finds the
   sense of rotation (clockwise seen from the tip of B0 for positive gamma). The torque is written in words as
   "the cross product mu x B0", with no symbol (tau is not in notation.md); a two-sentence Math note recalls
   16.2's cross product at its first use in Chapter 24.
6. **16.2's cones** say that the cone "describes what can be known, not a path". The quantum paragraph keeps
   that: a spin in alpha or beta alone does not turn; only a superposition's average transverse moment rotates,
   at (E_beta - E_alpha)/hbar, the beat frequency of 14.1. The misconception reply says "pictured classically,
   each moment precesses" for the ensemble picture.
7. **EPR sign sentence** (in subsection 2): "Electron paramagnetic resonance quotes the electron's g-value as
   the positive number 2.0023, and the sign then lives only in the statement that the electron's moment points
   against its spin." 17.3's g_e = -2.0023 is quoted in subsection 1.
8. **Table 24.1** is a full-width table (`table*`) with six columns (nucleus, I, abundance/%, g_N,
   gamma/(10^7 rad s^-1 T^-1), nu_L/MHz at 9.40 T). Each heading carries a word ("Spin, I", "Magnetogyric
   ratio, gamma/...") and the nuclei are written \textsuperscript{1}H, because the first axe run flagged
   nine math-only header cells (LaTeXML makes the first two columns row headers) as empty-table-header; the
   worded heading did not fit one print column (67 pt overfull), hence the full width. Abundances are
   printed as stored (99.9855, 0.0145, 1.06, ...), so the column's decimals differ; rounding them would
   print values the source does not give. A table note says the frequencies come from unrounded gamma.
   12C and 16O (I = 0) are in the table note, not rows, to keep seven rows.
9. **gamma/2 pi in worked steps** comes from the printed gamma of Table 24.1 (13C 10.71, 19F 40.08, 31P 17.24
   MHz T^-1), so every worked step follows from printed inputs; the proton's 42.58 MHz T^-1 is printed in the
   text from CODATA directly. The Worked example's 60.04 MHz (from 42.58 x 1.41) is 60.03 from unrounded
   values; Figure 24.1 labels it 60.0 MHz, consistent with both.
10. **Bond energy:** D_0(H2) = 432.1 kJ/mol recomputed exactly as 19.1 does (2 x dHf_0(H), one decimal,
    `s191-D0-kJ`), cited to Section 19.1.
11. **Water:** the amount density of liquid water at 298.15 K (`species.H2O.liquid_states_1bar`, 55.34 mol/L)
    replaces "density and molar mass"; it gives the number of molecules in one step. P24.3 treats a 1.00 mm^3
    voxel of tissue as water at that density (said in the item).
12. **A look back** uses only `history.first-nmr-signals-1946`: the title of the Purcell-Torrey-Pound paper,
    its received date, Bloch-Hansen-Packard in February 1946, Purcell's later words "the precession of the
    magnetic nuclei in a drop of water" (from the registry note, his Nobel lecture), the 1952 prize and "unlike
    Rabi's molecular beams". No first names (the registry gives initials). The comparison with 17.3's silver beam
    is mine. The script asserts each phrase against the registry statement. No image.
13. **Even-even nuclei** in one hedged sentence ("are found to have I = 0 ..., which suggests that protons and
    neutrons pair their spins"). The fluorine sentence rests only on 19F's 100% abundance and large gamma.
14. **Answers:** the sandbox has no `\answer` macro, so every solution ends with `\par Answer: ...` for the
    orchestrator to convert.

## Symbols to propose for notation.md §9 (forms of packet §4)

| Proposed | Meaning | Collision note |
| --- | --- | --- |
| *I*, *m*<sub>*I*</sub> | nuclear spin quantum number and its component quantum number | *I* is the moment of inertia (Ch. 16, 22.2) and the ionization energy (19.3-19.4); neither in Ch. 24 |
| *μ*<sub>N</sub> | nuclear magneton e hbar/2 m_p | |
| *g*<sub>N</sub> | nuclear g-factor | |
| *γ* | magnetogyric ratio (rad s^-1 T^-1) | heat-capacity ratio (Ch. 2), activity coefficient *γ*<sub>B</sub>; neither in Ch. 24 |
| **μ** | magnetic moment (as in 17.3) | electric dipole **μ** of 22.1 and reduced mass *μ*; said in a clause |
| *B*<sub>0</sub> | static field of the magnet | |
| *ν*<sub>L</sub>, *ω*<sub>L</sub> | Larmor frequency and angular frequency | |
| α, β | spin states m_I = +1/2, -1/2 (18.3's spin functions) | 19.2/20.2 integrals, polarizability *α* of 22.4; not in this section |
| *N*<sub>α</sub>, *N*<sub>β</sub>, *N* | populations and their total | |
| *x* | ΔE/k_B T in the population argument (a local variable, as in 13.2's Math note) | |

## Registry

No values added. Used: `constants.{h, c, k_B, N_A, e, m_e, m_p, mu_B, g_e, mu_N, g_p, gamma_p}`;
`nuclides.{H-1, H-2, C-12, C-13, N-14, N-15, O-16, F-19, P-31}.nmr_ground_state_iaea`;
`species.H.dHf_0_g_cccbdb`; `species.H2O.liquid_states_1bar`; `history.first-nmr-signals-1946`.
Chosen values (each said to be chosen where it appears): 9.40 T, 1.41 T, 298 K, 1.00 mL, the 0-24 T axis,
500 nm; in items 600 MHz, 3.00 T, 37 °C (310 K), 1.00 mm, 1 percent, 99% 13C.

## Interactive (not built; none allowed)

A field-strength slider that moves the two levels of Figure 24.1 apart, with the resonance frequency and the
population excess (per million, and of a million protons) updating, and a precessing arrow beside it whose speed
follows the slider. Figure 24.1 and Table 24.1 are its static equivalent. A TikZ precession schematic (cone,
torque, field) would help step 3; I did not draw one, since the packet made it optional and each schematic
needs human review.

## Builds and checks (2026-11-15, final runs)

- `build_figures.ps1`: all compute scripts of Chapters 21-24 ran; `ch24_01.py` asserts the CODATA/IAEA
  agreement, gamma_p = g_p mu_N/hbar, the sign of each gamma, the 32 per million against tanh, and every
  history phrase. Figure 24.1 rendered and inspected (two rounds: labels moved off the lines, a leader for
  the 60.0 MHz label).
- `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`; no undefined references, no overfull boxes;
  `tools/column_gaps.py --pages 12-15`: 0 columns with a gap over 10%. The section prints on 3.3 pages.
- `build_html.ps1`, then the headless axe audit (`audit_s241.js` with the packet's FILTER, 19 pages,
  76 runs at 320 and 1000 px, details closed and open): **0 violations, no overflow**. The first run had
  two problems, both fixed: empty-table-header (9 nodes, math-only header cells of Table 24.1) and a
  320 px overflow on the solutions page (long inline chains in my solutions, now split at relation and
  operation signs). `axe.min.js` removed afterward.
- `python -I tools/si_comma_check.py sandboxes/s241`: 0 hits. Thousands commas appear only in
  `\val` strings printed outside `\SI`/`\num` (15,500; 500,016; 499,984).
- `prose_stats`: 2914 words, median sentence 20 words, 1 flagged short opener (a false positive, the
  "For 1H, ..." step of the Worked example), 0.3 colons per 1,000 words; no "hence", "notice", "very" or
  "really" in the section; no paragraph over six sentences; no sentence over about 40 words that I could
  find on reading.
- Style self-checks: US spelling; misconception opener "Some students picture ..." (the packet's); one
  forward pointer (Table 24.1's caption to Section 24.2, which its packet delivers); the EPR sentence names
  no section, so it is not a pointer.

## Unresolved / for the editor

- One magnet or two (decision 1 above).
- Word count ~290 below the target itself (Length above).
- The look back quotes Purcell's Nobel lecture from the registry entry's *note* field, not its statement;
  the note gives the URL and page. If the editor wants only `statement` content, drop that sentence.
- Proposed symbols listed above for the notation batch.
