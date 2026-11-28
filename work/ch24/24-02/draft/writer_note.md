# Writer note, Section 24.2 Chemical shifts and spin–spin coupling

Writer agent (claude-opus-5-5), 2026-11-15. Prompts: `work/prompts/writer_common_v4.md`,
`work/prompts/writer_part4_2026-11-15.md`; packet `work/ch24/24-02/packet.md`. Sandbox `sandboxes/s242`.
Files: `src/ch24_02.tex`, `src/ch24_02_practice.tex`, `src/ch24_02_solutions.tex`,
`compute/ch24/ch24_02.py` (writes `compute/out/ch24_02.tex`), `figures/ch24_02_ethanol.{pdf,svg,csv}`,
`figures/ch24_02_coal.{pdf,svg,csv}`.

## Storyline (written before drafting)

- **Question.** How does the NMR spectrum of ethanol show three kinds of protons in a 3:2:1 ratio and tell
  which group sits next to which?
- **Answer.** The electrons around each nucleus shield it from the field by a few parts per million, an
  amount set by its surroundings, which places each kind of proton at its own δ; the spins of neighboring
  protons, felt through the bonding electrons, split each signal into n + 1 lines with binomial
  intensities, while equivalent protons do not split one another; and protons that trade places faster
  than their frequencies differ merge into one line, which turns the spectrum into a clock for fast
  reactions.
- **Entry (result first).** Ethanol's spectrum in CDCl3: a triplet, a quartet and a single line with areas
  3:2:1, and the claim that these three facts say which group is bonded to which. (24.1 opens with a
  number, 24.3 with MRI.)
- **Steps, one per subsection.**
  1. Electrons that shield the nucleus: σ, B_loc, δ and TMS, why δ does not depend on the magnet (Quick
     example).
  2. What sets a shift: electronegative neighbors and ring currents (Table 1, measured, one source).
  3. Neighbors that split a signal: J, n + 1, Pascal's triangle (Math note), ethanol computed (Figure 1),
     the misconception about a methyl group's own protons.
  4. Equivalent nuclei and second-order spectra; Worked example "Which ester is it?" (one stored
     spectrum, two candidate structures).
  5. Signals that merge: exchange and coalescence, k_c from DMF's two methyl lines, Figure 2 (computed,
     chosen rates), ethanol's OH closes the entry; In practice: the hindered amide rotation of m-DEET
     (measured Eyring parameters).

## Builds (final, 2026-11-15)

- `tools/si_comma_check.py`: 0 hits. `build_figures.ps1`: compute script runs, all asserts pass.
- `build_print.ps1`: veraPDF `PASS … book_print.pdf ua2`; no undefined references; the section prints on
  PDF pages 12–15, practice items on 15–16, solutions on 17–18. `tools/column_gaps.py --pages 12-16`: 0
  columns with a gap over 10 percent.
- `build_html.ps1` + headless axe (`audit_s242.js`, FILTER as in the packet): 19 pages, 76 runs,
  0 violations, 0 pages wider than 320 px. (The first run found the solutions page 9 px too wide, from an
  unsplit inline chain in the C24.2 solution; split at the relation sign and rebuilt.) `axe.min.js`
  removed afterward; result in `sandboxes/s242/axe_s242.json`.
- MathML checked: Pascal's rows are an `mtable` of `mn` with spaces; ³J_HH, δ with "ppm", formulas with
  upright subscripts.

## Length

3083 words by `tools/prose_stats.py` (section file, boxes included) against the target 3200 (range
2560–3840), 4 percent below. Every scope item of the outline row is covered; I stopped rather than pad.
Median sentence 21 words, 0 short paragraph openers, 0.6 colons per 1,000 words, "hence" once,
"accordingly" once, no "notice", "very" or "really", no sentence over 40 words in the running text.
Seven Practice items and two Challenges, each solution ending with an "Answer: …" line (no `\answer`
macro in the sandbox yet).

## First sentences of the paragraphs, in order

- The proton NMR spectrum of ethanol … has three signals whose areas stand in the ratio 3:2:1 …
- Two effects produce this pattern, and a third explains its odd member.
- *Electrons that shield the nucleus.* A magnetic field applied to a molecule sets its electrons
  circulating, and the circulation produces a small field … that opposes the applied field at the nucleus.
- By the resonance condition of Section 24.1, a proton absorbs at the frequency ν = γB/2π of the field it
  feels, here B_loc.
- A chemical shift, unlike a frequency, does not depend on the magnet that measures it.
- [Quick example] Ethanol's CH2 protons have δ = 3.72 ppm, and one part per million of 400 MHz is 400 Hz.
- *What sets a shift.* The shielding of a proton depends mostly on how much electron density surrounds
  it, and an electronegative neighbor draws that density away.
- Protons attached to a π system break this pattern, although no electronegative atom need be near them.
- *Neighbors that split a signal.* The second effect comes from the nuclei themselves, because each
  proton is a small magnet whose spin … slightly polarizes the spins of the bonding electrons near it.
- Unlike a shift in hertz, J does not grow with the field, because the coupling is set by the electrons of
  the molecule and not by the magnet.
- The pattern of lines follows from counting the spin arrangements of the neighbors.
- [Math note] The intensities of a multiplet count arrangements, because k of n neighbors can be in the
  state β in n!/[k!(n − k)!] ways.
- We can now read Figure 24.1, the spectrum computed from ethanol's measured shifts and coupling constant,
  as the opening paragraph did.
- [Misconception] It is tempting to think that the three protons of a methyl group split one another's
  signal …
- *Equivalent nuclei and second-order spectra.* Equivalent protons share one shift, so it matters exactly
  when two protons are equivalent.
- The n + 1 rule also assumes that coupled protons differ in shift by much more than they couple.
- [Worked example] Which ester is it?
- *Signals that merge.* A proton that moves between two sites, within a molecule or between molecules,
  undergoes chemical exchange.
- For a real pair of lines we take N,N-dimethylformamide (DMF), the last molecule of Table 24.1.
- The inverse of the coalescence rate constant, 14 ms for DMF at 400 MHz, sets the time scale against
  which the spectrum judges a process.
- Chemical exchange also resolves the puzzle of ethanol's single hydroxyl line.
- [In practice] The two N-ethyl groups of m-DEET … trade places when the molecule turns about its amide
  C–N bond.

**Share of words before the main result.** The entry states the result (the reading of ethanol's
spectrum) in its first paragraph. The two physical results arrive at the shift (Eq. 24.2, about 15
percent of the words in) and at the n + 1 rule with binomial intensities (about 43 percent in, crude
token count); the first printed page carries the entry, the lead and the shielding argument.

## Registry: findings of the numbers check and how the script handles them

- **N4 (DEET is not a sourced coalescence case).** Followed. k_c = πΔν/√2 is applied only to DMF, whose
  two methyl shifts are stored (2.96 and 2.88 ppm, CDCl3): Δν = 32 Hz at a stated 400 MHz, k_c = 71 s⁻¹.
  DMF's barrier and coalescence temperature are not stored, so the text attaches no temperature to DMF
  ("the lines merge at the temperature at which k reaches this value"). DEET appears only through its
  measured ΔH‡ and ΔS‡ (In practice: ΔG‡ and k at 25 °C by Eq. 11.5; Challenge 2: E_a from k at 1 and
  55 °C, the ends of the measured range, compared with ΔH‡ + RT). No coalescence temperature, line
  separation or k_c is claimed for DEET.
- **Consequence for the packet.** The packet's In practice wanted "k_c at the coalescence temperature →
  Δ‡G". No sourced coalescence temperature exists for either stored amide, so that calculation is not in
  the section, and the Practice item the packet names as the fallback would need an invented
  temperature; instead the box computes Δ‡G and k from DEET's measured Eyring parameters, and P24.5
  practices k_c of DMF at two fields. If the registry later stores a sourced T_c (DMF or another amide),
  a Practice item "Δ‡G from k_c and T_c" is a one-function addition.
- **J = 7 Hz stored as an integer.** Printed as 7 Hz; quantities derived from it are printed to two
  figures (J in ppm 0.018 and 0.0088; Δν/J "about 140", "about 21", "about 210").
- **Figure 2 and DMF.** Figure 2 uses DMF's Δν (32 Hz at 400 MHz) as its separation; its rate constants
  and the 1 Hz natural width are chosen, and the caption says so. It is not presented as DMF's measured
  spectrum.
- N1–N3, N5–N8 concern values this section does not read.

## Registry values used and proposed

No registry value added. Used: `species.C2H5OH.h1_nmr_fulmer` (CDCl3, (CD3)2SO, D2O columns; J_HH),
`species.C4H8O2.h1_nmr_fulmer`, `species.C3H7NO.h1_nmr_fulmer`,
`materials.nmr_typical_1H_shifts.cdcl3_fulmer` (Table 1: methane, methanol, nitromethane,
dichloromethane, chloroform, ethylene, benzene, DMF formyl; acetone in the Worked example),
`species.C12H17NO.amide_rotation_eyring_krishnan` (m-DEET row; 400 MHz and 1–55 °C parsed from its
`conditions`), `constants.{h, k_B, N_A, gamma_p, gamma_p_shielded}` (σ of water = 2.57 × 10⁻⁵ from
1 − γ′p/γp; 25 °C parsed from the `conditions` of gamma_p_shielded).

**Proposal for the registry agent.** The ethanol CH2–OH coupling, J = 5 Hz (Fulmer footnote d, "in some
solvents"), is stored only inside the `conditions` string; the script parses it with a regular expression
and asserts the wording. Storing it as a field (e.g. `J_CH2_OH: 5`) would be cleaner. It is used in the
text (one clause) and in Challenge C24.1.

**Not stored, so not used:** methyl propanoate's spectrum (the Worked example uses one stored spectrum and
two candidate structures, as the packet allows; Your turn predicts methyl propanoate from stored analogues
and says so); CH3Cl (Table 1 has CH4, CH2Cl2, CHCl3).

## Chosen parameters (not data; the text says so where they appear)

Spectrometer frequencies 60 (benchtop), 300, 400, 600 and 800 MHz; line width 1 Hz (Figures 1 and 2);
the rate constants of Figure 2 (2, 20, 71 = k_c, 300 and 3000 s⁻¹); 25 °C (298 K) for the DEET example.

## Symbols to propose for `spec/notation.md` §9

| Proposed | Meaning | Collision noted |
| --- | --- | --- |
| *σ* | shielding constant (dimensionless) | Lennard-Jones size, cross-section, mirror plane, symmetry number (none in this section) |
| *B*<sub>loc</sub>, *B*<sub>0</sub> | local field at the nucleus; applied field (24.1) | — |
| *δ* | chemical shift, in ppm | partial charge of 19.4 (other chapter) |
| *ν*<sub>ref</sub> | frequency of the reference (TMS) protons | — |
| *J*, ³*J*<sub>HH</sub> | spin–spin coupling constant, Hz | rotational quantum number (Ch. 22), total angular momentum (18.4) |
| *n* | number of equivalent neighbors in the n + 1 rule | amount of substance (absent here) |
| Δ*ν* | separation of two signals in hertz | — |
| *k*<sub>c</sub> | exchange rate constant at coalescence | — (k_B written with subscript) |

A and B as site labels (upright) appear once; no absorbance or field B in the same sentence. ν₀ and T_c
were not needed (the spectrometer frequency is named in words; no coalescence temperature appears).

## Figures

- **Figure 24.1** `fig-ch24-shi-ethanol` (`ch24_02_ethanol`): ethanol in CDCl3 at 400 MHz, computed from
  stored shifts and J, Lorentzian lines of 1 Hz; full axis 4.2–0.8 ppm (δ increasing to the left) with two
  expanded panels (quartet; triplet plus OH) and 7 Hz brackets. CSV: the line list (position, area), which
  with the stated width fully defines the curve; a 40,000-point curve would have become a 40,000-row HTML
  table.
- **Figure 24.2** `fig-ch24-shi-coal` (`ch24_02_coal`): two-site exchange (Bloch equations with
  exchange, equal populations), Δν = 32 Hz, five chosen rate constants, each trace scaled to the same
  height; k_c trace dashed and blue. CSV sampled every 2 Hz. Script checks: flat top at k_c, two resolved
  lines at the slowest rate.
- Both rendered and inspected; labels do not overlap.

## Interactives (none in the text; where they would go)

1. Figure 24.2 with an exchange-rate slider (log scale, 1–10⁴ s⁻¹), readout "k = … s⁻¹, slow/coalesced/
   fast"; Figure 24.2 is the static equivalent.
2. Ethanol's spectrum with a field slider (60–900 MHz) in a hertz axis, showing J fixed while the shift
   separation grows; Figure 24.1 plus the Quick example are the static equivalent.

## Decisions and doubts

- "Shielding" is already a `\term` in 18.2 (screening of nuclear charge). I set the NMR sense as
  `\opchemterm{shielding}\index{shielding!magnetic}` and say in one sentence that the two share a name;
  `\term` is used for "shielding constant".
- The n + 1 rule is not bolded (the packet allows it), because `\term` with math in the index is fragile.
- The forward pointer (one) is to Section 24.3 for how a spectrometer records all lines at once.
- Table 1 has three columns (molecule with formula, protons, δ/ppm); the solvent is the same for all
  rows and is stated in the caption instead of a column.
- The Worked example's "why is the CH3CO a singlet" answer says five bonds to the nearest protons and
  "usually too small to resolve" (hedged).
- 1,1-difluoroethene is named as the standard example of chemical but not magnetic equivalence, without
  a registry source (a structural fact, no number).
- No historical image: the section tells no history.
