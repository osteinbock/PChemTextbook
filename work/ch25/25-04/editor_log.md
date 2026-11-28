# Editor log: Section 25.4 Mean energy and heat capacity

Editor agent (claude-opus-5-5), 2026-11-15, sandbox `sandboxes/s254`. Brief: `work/prompts/part5_checks/25.4_editor.md`
(with `editor_common_v4.md` and `writer_part5_2026-11-15.md`). Files changed: `src/ch25_04.tex`, `src/ch25_04_practice.tex`,
`src/ch25_04_solutions.tex`, `compute/ch25/ch25_04.py` (and its outputs). No registry entries added.

Orchestrator decisions applied: hydrogen keeps Θ_R = 85.35 K from B̃0 (25.3 follows); boiling points print as 77.35 K and
20.37 K, as Sections 3.1, 4.2 and 25.3 print them (asserted); N2 C_p,m prints as 29.12 J K⁻¹ mol⁻¹, as 2.3 prints it.

Note on the Worked example numbers. The brief asks for the tabulated ratio and agreement "with the full R (2.5028, 0.05%)" and
for C_p,m printed as 29.12. From the printed 29.12, 2.5028 does not follow (29.12 with either R gives 2.502 or 2.503 to four
figures), so the ratio prints to four figures, 2.503R (the full-precision 2.5028 also rounds to it), and the agreement is
taken from the two printed molar values, 20.80 against 20.81 J K⁻¹ mol⁻¹: 0.05%, the same as with the table's five figures
and the full R (both asserted in the script). The text now compares the two molar values.

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Hund's 2 : 1 weighted the even-J (symmetric) states, the spins favor odd J 3 : 1; the old sentence implied a near miss | Lead: "Hund's early calculation matched them only by giving the even-J rotational states twice the weight of the odd-J ones, whereas the nuclear spins ... give the odd-J states three times the weight" (registry exact wording, Dennison's abstract) |
| S2 | accept | caption claimed a finding computed points cannot show | Figure 2 caption opens on what is plotted: normal hydrogen has a far smaller rotational heat capacity at low T than the equilibrium mixture, which peaks sharply |
| S3 | accept | "the reason is practical" sentence had no source | cut |
| S4 | accept | "reaches more levels than the harmonic ladder allows" was wrong; coupling was missing | text: more molecules reach the lowered upper levels; coupling of rotation and vibration adds a little more (registry note) |
| S5 | accept | the 5% is a share of C_p,m | "a C_p,m computed for chlorine atoms ... would fall 5% short" |
| S6 | accept | "as separate forms" exceeded the history entry | "Dennison's treatment of the ortho and para forms has agreed with them ever since" |
| S7 | accept | the 0.5% is an ideal-versus-real-gas gap | Your turn bracket: "below the measured ratio of the real gas" |
| S8 | accept, no change here | orchestrator decision: hydrogen Θ_R = 85.35 K from B̃0 in all of Chapter 25; 25.3 follows | boiling points now 20.37 K and 77.35 K (see N3, N7) |
| N1 | accept | kelvin counted twice | Quick example: "Its slope against temperature, R = 8.314 J K⁻¹ mol⁻¹, is the rotational share ..." |
| N2 | accept | 882.4 × 1.43878 gave 1269.6, not 1269.5 | s254-cl-nu prints 882.35, as 25.2; assert that 1269.5 K follows |
| N3 | accept | y and q_ortho came from different temperatures | boiling point prints 20.37 K (assert against s42-tr-h2-Tb); y, q sums and energies computed from the printed Θ_R and T; 3q_ortho = 2.06 × 10⁻³ now follows from y = 4.190 |
| N4 | accept | five-figure ratio from a four-figure R | ratios print to four figures (2.503R, 3.326R); agreement 0.05% from the printed molar values (see note above); In practice uses the same value |
| N5 | accept | 2.3 prints 29.12 | s254-ex-a-cp = 29.12 (and 35.97 at 2000 K, for consistency) |
| N6 | accept, no change here | orchestrator decision: 85.35 K for the chapter; 25.3 follows | none |
| N7 | accept | 77.35 K in 3.1, 4.2, 25.3 | s254-n2-Tb = 77.35 (asserted); figure label and long description follow |
| N8 | accept | bounds rounded down | bounds rounded up in the script (ceil1): "within 0.7%" (Figure 1 caption) and "within 0.02R" (hydrogen) |
| N9 | accept | a third form of hc/k_B, typed as a string | s254-c25 = sig(C2, 5) = 1.4388, "five figures here"; the P25.2, P25.5, P25.6 and C25.1 chains compute from it |
| N10 | accept | −0.000 in the CSV | values clipped at zero |
| N11 | accept | typed results | 6.5 and 3.5 computed; alt-text and long-description readings (3 K, 6 K, 49 K, para at 50 K, normal at 60 K) from the curves |
| N12 | accept | molecular energy equated with a molar one | "3.52 kJ mol⁻¹ for a mole of atoms" |
| T1 | accept | term bolded 25 lines after its definition | \term{mean energy} at "adding gives the mean energy" |
| T2 | accept | two ideas in one paragraph | polyatomic sentences moved into the carbon dioxide paragraph |
| T3 | accept | high-T reason stated four times | Worked example sentence cut; it now points to Figure 25.1; the text states the reason once, the caption keeps it (stand-alone), the In practice keeps its list of corrections |
| T4 | accept | eleven-sentence paragraph | split into three (equation and term; chlorine peak; tables and solids) |
| T5 | accept | two ideas in one paragraph | new paragraph "Ordinary hydrogen, however, is not this mixture, because ..." |
| T6 | accept | same as S2 | see S2 |
| T7 | accept | vague attribution | "a 1948 compilation of the National Bureau of Standards" (history.thermochemical-tables-from-spectra) |
| T8 | accept | awkward "give three times" | resolved by the S1 rewrite |
| T9 | accept | stilted relative clause | "gave the correct treatment of the two forms of hydrogen, ortho and para, and computed and measured heat capacities have agreed ever since" (registry wording) |
| T10 | accept | "holds ... holds", kelvin twice | Quick example rewritten in two sentences (see N1) |
| T11 | accept | tautology | "rotation freezes out well above the boiling point" |
| T12 | accept | detour between claim and number | convention sentence first, then "For the stiff bond of nitrogen the condition fails badly" and its number |
| T13 | accept | vague names | "one for the kinetic and one for the potential energy of the vibration" |
| T14 | accept | "fails ... fails" | "does not apply here, not because it is wrong but rather because its condition is not met" |
| T15 | accept | insertion between verb and display; unclear "Its ⟨E⟩" | resolved by the P2 rewrite; "That equation's ⟨E⟩" |
| T16 | accept | odd name | "a finite set of levels" (lead and peak subsection) |
| T17 | accept | "next ... next" | "the higher levels lie too far up to matter" |
| T18 | accept | stacked of-phrases | "a factor of 5 in temperature" |
| T19 | accept | paragraph said its point twice | closing restatement cut; "single-frequency model" |
| T20 | accept, partly | connectives | two "therefore" became "hence"/"accordingly"; "thus" in the 3N−5 sentence became "accordingly"; "we" left as is |
| T21 | accept | list of short clauses; 2.875 K for an approximate statement | one sentence; "near Θ_R" |
| T22 | accept | term consistency | resolved by the S6 wording ("the ortho and para forms") |
| T23 | accept | 42-word sentence | split |
| T24 | accept | 47-word caption sentence | "Ortho-hydrogen alone is omitted." as its own sentence |
| T25 | accept | 298.15 K called room temperature | Quick example: "the standard temperature, 298.15 K" |
| T26 | accept | bare Θ | Θ_V in the Your turn and P25.5 solution; ε₁/k_B in the P25.6 solution |
| P1 | accept | the puzzle was never stated | lead: the free-conversion calculation predicts a sharp peak (2.07R near 49 K) that measurements did not show, then Hund, then Dennison; the close ("differ most where the puzzle lay") now pays it off, with one clause on Hund's reweighting |
| P2 | accept | inner derivative and sign cancellations skipped | text names both cancellations; display d ln(1 − e^(−βhν))/dβ, set as align lines |
| P3 | accept | dε/dβ never shown | display of d⟨ε⟩_V/dβ; "(hν)²/k_BT² = k_B x²" and "N_A k_B = R" spelled out |
| P4 | accept | prefactor dropped silently | display of d⟨ε⟩_E/dβ with g₀g₁ε₁² |
| P5 | accept | P25.2(c) repeated the Worked example | nitrogen replaced by oxygen (ω̃e = 1580.19 cm⁻¹ as Table 22.x prints, asserted; C_p,m = 29.38 J K⁻¹ mol⁻¹ as 3.3 prints, asserted): Θ_V = 2274 K, x = 7.627, 0.0284, 2.528 against 2.534 |
| P6 | accept | 13.2 leaves the sum to a Challenge | "which Section 13.2 stated" |
| P7 | accept, partly | Eq. 25.3 not tied to 13.3 at once | clause after Eq. 25.3: "Einstein's function of Section 13.3 for a single oscillator"; the two limits stay (packet asks for them; two sentences) |
| P8 | accept | N for atoms and for molecules | "(here N counts atoms, as in Section 22.5)" |
| P9 | accept | overshoot unmentioned | caption: "the sum overshoots R slightly before it settles" |
| P10 | accept | middle factor missing | Math note writes (d ln u/du)(du/dx), cites 0.2 |
| P11 | reject | the derivation is the useful part, but the n values link the item to P25.5 (water's nonlinear rotor), which cites it | none |
| B1 | accept | 32 px spill in Example 25.1 | subtraction split at the minus sign |
| B2 | accept | P25.6 chain under the scrollbar | split at the equals sign |
| B3 | accept | 6 px spill in P25.1 | split at the second equals sign |
| B4 | accept | ASCII hyphen as minus in CSV headers; −0.000 | U+2212 in the three headers; clipped at zero |
| B5 | accept | tables shorter than the plots; long description 171 words | nitrogen CSV rows at 0.3, 0.5 and 2.3 K, one temperature format; hydrogen rows at 325 and 350 K; long description 147 words (asserted 50–150) |
| B6 | accept | alt text said "most of R" at 1000 K | "vibration only 0.41 R at 1000 K" (from the script) |
| B7 | accept | 6000 K circle cut by the spine; label at the spine | circles drawn unclipped; "vibration" label moved left (rendered and checked) |
| B8 | reject | cosmetic line stretching in print; the B1 split relieves the Example line | none |

## Per-element check at 320 px (orchestrator note)

Every math run and display of Ch25.S4.html, Ch25.Sx2.html (practice) and Chx6.Sx1.html (solutions) measured in headless
Chrome at 320 px against its block container (scratch script `ed254_measure.mjs`). After B1–B3 two more spills showed: the
⟨ε⟩_E display (20 px past its paragraph, page 314 px wide) and the q_para display (8 px). Both now `align*` lines. Rerun: 0
spills on all three pages, page width 305 px (viewport less scrollbar).

## Final checks

Compute script rerun (all asserts pass); build_figures, build_print (veraPDF PDF/UA-2 PASS, no undefined references;
column_gaps pages 13–18: 0 columns short by more than 10%), build_html; headless axe (FILTER of the packet): 24 pages, 96 runs,
0 violations, no overflow at 320 px. si_comma_check: 0 siunitx hits (the one plain-math hit is in ch01_01). prose_stats:
3329 words, median sentence 21, 1 short opener, 0.6 colons per 1,000 words.

## Questions for the editor-in-chief

None deferred.
