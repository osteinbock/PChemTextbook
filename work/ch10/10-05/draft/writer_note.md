# Writer note: Section 10.5 From elementary steps to rate laws

Writer, 2026-11-13. Sandbox `sandboxes/s105`. Files: `src/ch10_05.tex`, `src/ch10_05_practice.tex`,
`src/ch10_05_solutions.tex`, `compute/ch10/ch10_05.py` (writes `compute/out/ch10_05.tex` and
`figures/ch10_05_falloff.{pdf,svg,csv}`). End-of-chapter sets use the new forms of
`work/practice_challenges_conversion.md` (`_practice.tex`, `\practicegroup`, `\practiceitem{prc-…}`,
`\challengeitem{chl-…}`); the chapter file and `solutions.tex` already input them.

## Length

`tools/prose_stats.py`: 2,946 words (target 3,200; 92 percent, inside the 20 percent band), median
sentence 19 words, 9 short sentences (3.1 per 1,000), 0 short paragraph openers, 1 colon
(0.3 per 1,000). Below the target because the outline's scope is covered: the packet's split
budgeted 800 words for the Lindemann part and 800 for the H2 + Br2 example, and both came out
shorter once each step was said once. I added, rather than padding, one paragraph that derives the
pre-equilibrium as a limit of the steady state (the condition k−1 ≫ k2[O2] for 2 NO + O2) and the
optional In practice box (N2O5 aloft). Prose stats count display math as one word, so the printed
section is longer than the count suggests.

## Structure and boxes

Subsections: "Reactions that happen in one encounter", "A fast equilibrium ahead of a slow step",
"Intermediates that never accumulate", "How a chain of atoms makes hydrogen bromide", "Why a
unimolecular rate constant depends on pressure" (none of the headings on the packet's avoid list).
Boxes, in order: Common misconception (after the pre-equilibrium), Worked example (H2 + Br2),
Derivation (Lindemann–Hinshelwood), In practice (N2O5 in the cold upper air): four, no two of a type
adjacent. Two Math notes: eliminating an intermediate (placed after the steady-state conditions,
before its first use, which is now the steady state of the NO dimer) and limits of a fraction (after
the Worked example; the Derivation refers back to it). One figure (falloff); no schematic of the
chain (the five numbered steps and two paragraphs carry it). No forward pointer. No history, no
historical image.

Numbered equations, as the packet asks: `eq-ch10-mec-pre`, `eq-ch10-mec-ss`, `eq-ch10-mec-hbr`,
`eq-ch10-mec-lind` (k = k1k2[M]/(k−1[M] + k2)), plus `eq-ch10-mec-falloff` (k = k0k∞/(k0 + k∞)),
which the text, the figure caption and three items cite. Derivation `der-ch10-mec-lind`, Example
`ex-ch10-mec-hbr`, figure `fig-ch10-mec-falloff`.

Pointers delivered: the half order of H2 + Br2 (10.1's pointer: Eq. hbr and the paragraph after
the Example); the pressure dependence of the N2O5 constant (10.2: last subsection and figure); the
negative activation energy of 2 NO + O2 (10.4: pre-equilibrium subsection). Cross-references to
10.1–10.4 are by section label only; Section 0.3 is cited once (`sec-ch00-estimates`).

## Registry values and flags

No registry values added. Keys used: `kinetics.NO_O2_termolecular.k_298_iupac`, `arrhenius_iupac`;
`kinetics.Br_H2`, `H_Br2`, `H_HBr` `.rate_constant_nist`; `species.Br.janaf_gibbs_table` (500 K and
600 K rows, dGf and dHf); `kinetics.N2O5_dissociation.k0_iupac`, `kinf_iupac`, `Fc_iupac`;
`kinetics.N2O4_dissociation.k0_iupac.k0_298`, `kinf_iupac.kinf_298` (P10.n on N2O4);
`kinetics.NO2_NO3_association.k0_iupac`, `kinf_iupac` (challenge on the association);
`materials.us_standard_atmosphere.pressure_at_altitude` (rows 0 m and 8850 m; In practice box);
constants k_B, N_A; p_standard.

Registry check findings: **N1** (N2O5 Kc_298 is a room-temperature value, not the ratio of the rate
constants): not used anywhere; the association challenge computes the ratio itself from the stored
limits (2.75 × 10⁻¹¹ from the high-pressure limits, matching the registry's derive) and never
prints the data-sheet 2.3 × 10⁻¹¹. **N2**: the text says once that the N2O5 constants describe the
dissociation step alone, which a measurement sees when NO3 is removed as fast as it forms; the
section never speaks of 2 N2O5 → 4 NO2 + O2 or of a decay half-life. N3–N8 do not touch this
section. **Candor clause** (H + Br2 fitted to the mechanism): in the Example's Answer. **No
measured Bodenstein constants**: the text says the constants are "computed from evaluated elementary
rate constants".

## Numbers: choices a checker may question

- **Printed results follow from printed inputs**, so a few values differ in the last digit from the
  registry's derive notes, which used unrounded chains: k4/k3 = 0.0767 at 500 K from the printed
  k3 = 1.59 × 10⁻¹⁰ and k4 = 1.22 × 10⁻¹¹ (unrounded 0.0762), 0.0883 at 600 K (0.0884);
  k2Kc^1/2 = 2.93 × 10⁻¹⁶ at 500 K (2.92); k0(N2O5, 1 bar) = 3.01 s⁻¹ from the printed coefficient
  1.24 × 10⁻¹⁹ and [N2] = 2.43 × 10¹⁹; evaluated k = 4.46 × 10⁻² s⁻¹ from the printed Lindemann
  6.75 × 10⁻² times F = 0.660 (unrounded 4.449 × 10⁻²). The script asserts every printed result
  against the unrounded chain within 1 percent.
- **Kp and p°/(kBT) printed to four figures** in the Example (2.258 × 10⁻¹⁵, 1.449 × 10¹⁹), and RT in
  J mol⁻¹ to 0.01 J mol⁻¹, because the exponent −ΔrG°/RT is about 34 and three-figure inputs would
  change Kc in its third figure.
- **Gibbs energies and enthalpies to 0.1 kJ mol⁻¹** (editor-in-chief, 2026-11-13, formatting §7):
  ΔfG°(Br) = 70.1 kJ mol⁻¹ at 500 K (JANAF's 70.100, so nothing is lost) and ΔrG° = 140.2; the
  challenge's ΔrH° values 193.8, 194.2, mean 194.0 and ΔrH° − RT = 189.4 kJ mol⁻¹. No extra digits
  were needed, so the text has no "more digits" remark. The 600 K constants use JANAF's 64.720
  without printing it.
- **2 NO + O2**: the stored preferred k (2.0 × 10⁻³⁸, two figures) is printed, with 7.3 × 10³
  L² mol⁻² s⁻¹ beside it; E_a = −4.4 kJ mol⁻¹ from R × (−530 K).
- **Falloff "proportional to p"**: the evaluated curve approaches k0 slowly (still only 77 percent of
  k0 at 10⁻⁴ bar), so the text quotes the Lindemann statement (within 10 percent of k0 below
  0.0026 bar = p_half/9) and gives the evaluated curve's 77 and 88 percent separately. The figure
  spans 10⁻⁴ to 10² bar; the IUPAC limits are stated for 200–400 K (k0) and 200–300 K (k∞), so 298 K
  and the In practice temperatures (288.15 K, 230.7 K) are inside both ranges. 100 bar N2 is treated
  as ideal.
- **In practice box**: all air molecules are taken as the third body with the constants evaluated
  for N2 (the box says so); the Lindemann form is used, without the broadening factor, which would
  lower both values by about a third and leave the 1.5 × 10⁴ ratio nearly unchanged.
- **Chosen inputs** (not registry data): 500 K and 600 K; 0.100 bar Br2; 90 percent conversion with
  H2 in excess (lead and the paragraph after the Example); 0.200/0.100 bar for P10.n (initial rate);
  0.0100 bar for N2O4; C10.n's illustrative Lindemann constants (stated as illustrative).
- The H-atom and Br-atom waiting times (4.3 ns, 0.43 s at 0.100 bar of each gas) are 1/(k3[Br2]) and
  1/(k2[H2]).

## Science points for the checker

- Rate convention: for step 5, −½ d[Br]/dt = k5[Br]²[M]; the factor 2 enters d[Br]/dt explicitly
  for steps 1 and 5, and Kc = k1/k5 = [Br]²/[Br2] follows with no stray 2. v = ½ d[HBr]/dt = v3.
- The pre-equilibrium's E_a uses 10.4's statement that the temperature coefficient of a Kc is a
  reaction energy, not the enthalpy; the H2 + Br2 activation-energy challenge checks this with JANAF
  (coefficient of Kc 190 kJ mol⁻¹ against ΔrH° − RT = 189.4 kJ mol⁻¹).
- The misconception names three mechanisms for 2 NO + O2 and says both pre-equilibria explain the
  negative E_a; it does not claim that a single termolecular step cannot have one.
- One sentence names the Cl/ClO ozone chain (Cl + O3 → ClO + O2, ClO + O → Cl + O2) to tie the
  opener's "ozone-destroying radicals" to chain carriers. It carries no number and no source in the
  registry; cut it if the editor prefers no unsourced chemistry facts, or if 11.2 claims catalytic
  cycles.
- The explanation of why the Lindemann form overshoots ("collisions transfer energy in portions of
  many sizes; how fast an energized molecule falls apart depends on how much energy it holds") stays
  in plain words, with no energy levels.

## Notation used that is not in notation.md (as the packet lists; for the chapter batch)

[J]; k1, k−1, k2, … for numbered elementary steps (steps renumbered in each mechanism, said in a
source comment, not in the text); K1 = k1/k−1, read aloud once as "a capital K" against "written
lowercase"; Kc for the Br2 dissociation constant and the N2O5 association ratio; M (upright) the
third body; A* the energized molecule; k0 and k∞ the low- and high-pressure limits (subscript 0
explained once; the initial concentration in C10.n is [A]init); v1 … v5 for the rates of the
individual steps (not in the packet's list; natural, but the chapter reader may want to confirm);
s = k−1[M] + k2 inside one challenge only. The broadening factor is named in words ("an empirical
broadening factor"), with no symbol.

## Practice and challenges (6 + 3)

Practice: the five steps' molecularities and rate laws; the OONO pre-equilibrium (Math skill);
units and molar value of k2Kc^1/2 at 600 K; initial rate at 500 K; N2O4 falloff at 1 bar and
0.0100 bar (near its low-pressure limit, against N2O5 near its high-pressure limit); the half-k∞
pressure of N2O5 (Math skill). Challenges: apparent E_a of the H2 + Br2 composite constant against
E_a,2 + ½ × (coefficient of Kc) and JANAF; the NO2 + NO3 association and the pressure independence
of the equilibrium ratio (falloff must cancel; the three ratios agree within 8.4 percent); the
steady-state approximation tested on the Lindemann mechanism (induction time 4.19 ms against a
lifetime of 11.0 s). The Everest comparison first written as a challenge became the In practice
box.

## Builds

- First full builds (2026-11-13, before the last edits): veraPDF "PASS ... book_print.pdf ua2";
  LaTeXML "Conversion complete: No obvious problems"; column_gaps on pp. 175-179: 0 columns over
  10 percent. Axe (FILTER of the brief, 17 pages, 68 runs): 0 violations, but three pages wider
  than 320 px (Ch10.S5, Ch10.Sx2, Chx1.Sx10) from long inline math and displays; all were split.
- Second HTML build and axe: 0 violations, only Ch10.S5 still overflowed (by 6 and 2 px: the HBr
  rate-law display and the dA*/dt line of the Derivation); both reshaped.
- Since then: 0.1 kJ/mol rule applied (70.1, 140.2); figure label moved off the 1 bar line; In
  practice box states the third-body assumption.

## Progress at shutdown

(08:38 ET, 2026-11-13) All files are saved: sandboxes/s105/src/ch10_05.tex,
ch10_05_practice.tex, ch10_05_solutions.tex, compute/ch10/ch10_05.py, compute/out/ch10_05.tex,
figures/ch10_05_falloff.{pdf,svg,csv}, and this note. Done: section text, compute script, figure,
6 practice items, 3 challenges, solutions, prose stats (2,972 words, median 20, 0 short openers,
1 colon). Running at this time: one final sequential build (build_print.ps1 then build_html.ps1)
of the current sources. Left: read its veraPDF line, rerun the axe audit with the brief's FILTER
(confirm no page wider than 320 px), rerun column_gaps on pp. 175-179, look at the printed pages
once more, remove html/axe.min.js, report.

Update 09:00 ET: the final print build (started 08:30) was still in its LaTeX passes; the HTML
build queued behind it will be stopped if it would start after 09:00. On restart: run
build_print.ps1 and build_html.ps1 one at a time (running them together made LaTeXML time out
under load), then the axe audit, column_gaps and a look at pp. 175-179.

Update 09:21 ET: final print build of the current sources done: veraPDF "PASS ... book_print.pdf
ua2", no undefined references, column_gaps pp. 175-179: 0 columns over 10 percent. The HTML build
that followed was stopped (shutdown). Left on restart: build_html.ps1 alone, then the axe audit
with the brief's FILTER (the last audit before the final display fixes had 0 violations and one page
6 px too wide), and removing html/axe.min.js if present.

## Finishing run

(2026-11-13, 11:50 ET to about 13:20 ET, finishing agent; no source edits.) Deleted the stale
book_print.aux, .toc and .idx (no .out existed); compute/ch10/ch10_05.py runs cleanly;
build_figures.ps1 built all figures (MiKTeX update notices only). build_print.ps1: veraPDF "PASS
...\sandboxes\s105\book_print.pdf ua2", no undefined or multiply defined references. column_gaps
on the section's pages (printed pp. 173-177, PDF pp. 175-179): 0 columns over 10 percent; the
whole sandbox PDF has one gap, p. 48 L (12.8 percent), outside this section. HTML build with a
LaTeXML timeout of 2400 s: "Conversion complete: No obvious problems". Axe with the brief's FILTER:
17 pages, 68 runs, 0 violations, no page wider than 320 px. Both reshaped displays now fit at
320 px: the HBr rate law is 199 px wide, and with the three-line dA*/dt display the whole Ch10.S5
page is 305 px wide (scrollWidth). A look at
printed pp. 175-176 showed no layout problems. html/axe.min.js removed. Nothing open from the builds.
