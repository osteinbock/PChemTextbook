# Editor log, Section 25.3 Translation and rotation

Editor agent (claude-opus-5-5), 2026-11-15, brief `work/prompts/part5_checks/25.3_editor.md` with
`editor_common_v4.md` and `writer_part5_2026-11-15.md`. Sandbox `sandboxes/s253`. The orchestrator's
root points were fixed once at the cause; flags that name the same cause point to the same change.

## Root points (orchestrator)

| Point | Change |
| --- | --- |
| Integral "6.9% low" | Script now computes 100 (1 − t/sum), the quantity the text names: 6.5% and 3.3%; the 5 and 10 come through `\val` (`s253-f1-t5`, `-t10`); the long description uses the same numbers |
| CSV headers | `T/ΘR`, `qR` without underscores |
| x_para display in one column | `\\*` between its lines |
| images.json `used_in` | not edited; the orchestrator sets it at the merge |
| N2 classical by the section's test | Bond-length comparison kept as scale only; the classical verdict now rests on Λ³ against the volume per molecule (next subsection, "so nitrogen moves through its container as a classical particle") |
| Trouton paragraph | States 4.2's correction as it was (nitrogen vapor expanded to benzene's volume per mole; a like correction would remove the volume part for helium) and shows that the two factors, 18 and about 1500, multiply to the 2.7 × 10⁴ ratio of states per molecule (asserted in the script) |
| Your turn in Table 1 | Your turn moved from HCl to HF (registry Huber–Herzberg constants, ¹H + ¹⁹F masses): Λ 22.6 pm, 3.6 × 10⁶ states per molecule, Θ_R 30.16 K, q_R 9.88 |
| P25.3, P25.6 | P25.3: BF3, ethene, trans-1,2-dichloroethene, benzene (all in 21.1), no mirror-plane question; P25.6: a liquefier stage at 40 K (chosen), not marked in Figure 2 or used by 25.4 |
| 17% not 20% | `s253-ip-ratio-pct` from the printed 1.06 and 0.905 |
| N2 bond 109.8 pm, a₀ 52.92 pm | four figures, asserted against `s193-re-n2` and `s144-a0-pm`; ratios recomputed (5.7; 79 and 0.94) |
| Alt texts and long descriptions | Figure 2 thresholds computed (above 99% below 25 K; within 1 point of 25% above 200 K) and used in both; Figure 1 offset (about 0.3) and percentages computed |
| "remove half the levels" (error) | Lead: identical nuclei "remove every other level, as in ¹⁶O₂, or give the even and odd levels unequal weights, as in N₂" |
| Catalyst sentence | Checker's wording; "without a catalyst" in the box's first sentence |
| Photo caption | "boils off part of the stored liquid"; no boil-off fraction printed |
| Style | "canceling"; "equilibrium rotational constant"; spread-over-levels paragraph moved out of the Worked example; first Math note joined to four sentences |

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | holds only for ¹⁶O₂ | lead sentence rewritten (root) |
| S2 | accept | no source for industrial practice | checker's wording; "without a catalyst" |
| S3 | accept | printed inputs give 17% | script (root) |
| S4 | accept | wrong relation | script computes the "low" quantity (root) |
| S5 | accept | 4.2 did not remove the He–N2 factor | Trouton paragraph (root) |
| S6 | accept | vented tank loses part, not all | caption |
| S7 | accept | physical reason better | B̃0 clause: vibrational ground level, B̃0 2.5% below B̃e (`s253-h2-b0pct`) |
| S8 | accept | mixes temperatures | P25.1 solution: liquid helium at 4.22 K, Λ 425 pm |
| N1 | accept | double rounding | root |
| N2 | accept | as S4 | root |
| N3 | accept | 19.3 prints 109.8 | four figures, asserted |
| N4 | accept | 14.4 prints 52.92 | four figures, asserted |
| N5 | accept | hand-typed readings, alt and long disagreed | computed thresholds in both |
| N6 | accept | mixed precision; table vs Your turn | Θ_R column at four figures (85.35, 15.24); H2 Θ_R 85.35 K in text and P25.6 |
| N7 | accept | 0.105 printed as 0.10 bound | "within about 0.1 percentage point" (caption and long description) |
| N8 | accept | measured vs computed unsaid | "The measured rate … would by our estimate boil off …" |
| N9 | accept | stale comments | docstring and value comments refreshed |
| N10 | accept | typed 5 and 10 | through `\val` |
| B1 | accept | as S4 | root |
| B2 | accept | literal underscores | headers |
| B3 | reject | orchestrator sets `used_in` at the merge (brief) | none |
| B4 | accept | display split by a figure | `\\*` |
| B5 | reject | siunitx S columns with `\val` are fragile in LaTeXML and tagging; N6 fixes the precision | none |
| B6 | accept in part | unparsed MathML | `298\ \mathrm{K}` in the display (the stray `$298…$` alttext is gone); the parenthesis split across lines still gives two MathParser warnings (lines 328, 330); renders, axe passes; left to save a rebuild round |
| B7 | accept | underfull line | inline chain split at `=` |
| B8 | accept | overlapping markers | 298.16 K point dropped from the plot, kept in the CSV |
| P1 | accept | text answers three of four | new molecules (root) |
| P2 | accept in part | Your turn answered by Table 1 | HF Your turn; the N2 example is kept as the place where the full chain is worked (the lead is the packet's result-first entry) |
| P3 | accept | answer printed; repeats 25.4's 77 K | 40 K stage (root) |
| P4 | accept | link of factors missing | root |
| P5 | accept | two tests for quantum behavior | root; P25.1 now asks whether Λ exceeds the size of an atom |
| P6 | accept | (a) repeated 22.4's count | the 9/6/3 count is given in the statement, citing 22.4; parts now (a) pairing and contrast with H2, (b) Θ_R and ortho % |
| P7 | accept | first substitution in the chapter | one clause on du = (2J + 1)dJ and the limits |
| P8 | accept | skipped algebra | "since w² = 1/2a", "because the bell is symmetric about n = 0" |
| P9 | accept | unsupported sum | cites 17.2's sum of odd numbers; J near (T/Θ_R)^{1/2} |
| P10 | accept | factor 3a unexplained | clause on the lowest level |
| P11 | accept | said twice | hydrogen paragraph refers back ("as recalled above") |
| P12 | accept | as S7 | S7 |
| P13 | accept | no stated test | question and answer now compare Λ with the size of an atom |
| T1 | accept | awkward opener | lead rewritten as suggested |
| T2 | accept | as S1 | root |
| T3 | accept | announcement chain, short opener | second lead paragraph in three sentences |
| T4 | accept | "accordingly" without a premise | root (P5) |
| T5 | accept | idiom | hydrogen sentence rewritten and joined to the Trouton paragraph |
| T6 | accept | unclear | "at the same pressure" |
| T7 | accept | as S4 | root |
| T8 | accept | molecules on an axis | "for most molecules room temperature lies far to the right on this axis" |
| T9 | accept | name of K | "equilibrium rotational constant" |
| T10 | accept | said twice | merged (P11); "spin one half" once |
| T11 | accept | said three times | mirror sentence after methane, classical sentence after Eq. qr, quantum sentence deleted |
| T12 | accept | five sentences | joined |
| T13 | accept in part | odd verb | "gives"; the half-area statement kept with its new reason (P8) |
| T14 | accept | serial comma | |
| T15 | accept | serial comma | |
| T16 | accept | hydrogen is not a temperature | table note reworded |
| T17 | accept | "about" before 1.92 | dropped |
| T18 | accept | box did two jobs | spread paragraph moved after the example, reopened as suggested |
| T19 | accept | announcement | deleted |
| T20 | accept | pulled against "many levels" | reworded |
| T21 | accept | lab narrative | "Our zero of energy is …" |
| T22 | accept | said twice | kept in the lead, removed from the subsection |
| T23 | accept | verb at the end | reworded |
| T24 | accept | vague | "the share of q_para in the total, each sum carrying its spin weight" |
| T25 | accept | "because" did not explain | reworded |
| T26 | accept | "because" did not explain "best" | reworded |
| T27 | accept | clumsy | "each mole that converts" |
| T28 | accept | British spelling | "canceling" |
| T29 | accept | label not delimited | Unicode double quotation marks in the long description |
| T30 | accept | as P1 | root |
| T31 | accept | bare k | integral stated with T/Θ_R |
| T32 | accept | coinage | "quantum size" in quotation marks on first use |

Counts: science 8 accepted; numbers 10 accepted; build 6 accepted, 2 rejected; pedagogy 13 accepted
(P2 in part); style 32 accepted (T13 in part). Deferred: none. Heading renames: none.

## Builds (2026-11-15)

Compute script rerun (all asserts pass); `si_comma_check`: 0 siunitx hits. Print: veraPDF
`PASS sandboxes\s253\book_print.pdf ua2`; `column_gaps` pages 13–18 and 43–47: 0 short columns; the
x_para display stays in one column. HTML: headless axe (`audit_s253.js`), 24 pages, 96 runs,
0 violations, no overflow at 320 px; axe.min.js removed. prose_stats: 2972 words, median 20, 0 short
openers, 0.3 colons per 1,000 words.

## Notes for the orchestrator

- `registry/images.json` `used_in` left for the merge (B3).
- The writer note's "20% more" is now 17%; its Your turn on HCl is now HF; Θ_R of H2 prints 85.35 K.
- P25.6 no longer uses the liquid-nitrogen stage, so it does not overlap 25.4's precooling Challenge.
