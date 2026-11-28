# Editor log: Section 10.5 From elementary steps to rate laws

Editor, 2026-11-13. Sandbox `sandboxes/s105`; files edited: `src/ch10_05.tex`,
`src/ch10_05_practice.tex`, `src/ch10_05_solutions.tex`, `compute/ch10/ch10_05.py` (and its outputs
`compute/out/ch10_05.tex`, `figures/ch10_05_falloff.{pdf,svg,csv}`). Before building, the book's
current `opchem-print.sty`, `opchemhtml.sty.ltxml` and `opchem.css` were copied over the sandbox's
(captions 9 pt; `\figphoto` optional width). HTML built with a scratch copy of `build_html.ps1` with
LaTeXML `--timeout=2400`.

## Root fixes (several checkers, one cause)

- **In practice box used the pure Lindemann form** (S1, N2, P9): the box now prints the evaluated
  rate constant (Lindemann times the broadening factor), which the script already computed: k at
  sea level and at 8850 m, lifetimes, and k as a fraction of k∞ (66 and 65 percent, two figures),
  "about the same fraction of k∞" at both heights; the 1.5 × 10⁴ ratio and the conclusion (the drop
  comes from the cold) are unchanged.
- **Step to Eq. falloff** (S2, P1): the text now multiplies numerator and denominator by
  k1/k−1 and shows the resulting numerator and denominator before naming k0 and k∞.
- **Everest** (Y1, P10): the 8850 m row is named "in the upper troposphere"; no mountain.
- **Math note on the limits of a fraction** (Y6, P3, P14, Y10): moved to its first use, after the
  steady-state rate of the NO-dimer mechanism, written with that rate law's symbols (both limits,
  crossover). The old note after the Example became two sentences of text that apply it to
  Eq. hbr (with the reciprocal and the 3/2-power rule named, P14); the Derivation refers to the
  dimer case and no longer re-explains the step.
- **Elimination steps** (P2, P4, P5, P15, P16, S3): the dimer elimination shows the factored line
  and the division; [H] and [A*] say "as for the dimer"; the equilibrium balance
  k1[NO]² = k−1[(NO)2] is written before K1; Kc = K p°/(kBT) is written with its reason (p/p° in K,
  p/(kBT) per volume, one molecule becomes two); the [Br] step names the square-root rule and the
  substituted rate law is displayed before Eq. hbr.
- **Symbols** (S6, P8, N10, Y5, P13, P19): the C1 solution writes the two-point form with k(T1),
  k(T2) and the item writes Kc(T1), Kc(T2); "intermediate I" in prose became "the intermediate",
  with [I] only in math; the H2 + Br2 steps say they are numbered afresh. v1 … v5: notation.md has
  only v (rate of reaction) and no form for the rate of an elementary step; nothing in it fits, so
  the text keeps v_i as written and the symbol is proposed below for notation.md §9 (deferred).
- **Numbers** (N1, N3, N4, N5): evaluated k at 1 bar printed from the unrounded chain, 4.45 × 10⁻²
  s⁻¹ and 64 percent (also in the long description); N2O4 item prints k to two figures, k0 keeps
  one guard figure and the solution says so; ΔfG°(Br) and ΔrG° printed as 70.100 and 140.200
  kJ mol⁻¹ with the clause "kept to the table's last digit because K depends exponentially on it"
  (formatting §7 exception); pressure ratio computed from the registry rows the loop reads.
- **P7, P6**: the half-k∞ item now asks for 90 percent of k∞ (k0 = 9k∞, 0.206 bar), not printed in
  the text; a new Practice item (prc-ch10-mec-oonoss) applies the steady state to OONO, eliminates
  it, reads both limits, and asks which one the measured rate law allows. Practice items: 7.
- **Build** (B1, B2, B4): the figure was relaid: the limit lines are drawn only where they stand
  clear of the Lindemann curve (no dash-dot interleaving), y axis to 1 s⁻¹, "Lindemann" above and
  "evaluated" below their curves at the right, both limit labels at upper left clear of every line;
  rendered and inspected (PDF). B3: see the table.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | box contradicted the text's evaluated value | box uses the evaluated k (root fix) |
| S2 | accept | stated operation did not give Eq. falloff | multiply by k1/k−1, intermediate result shown |
| S3 | accept | [A*] is the common factor, not the sum | factored line shown, then division |
| S4 | accept | sentence implied a termolecular step cannot have negative Ea | "a mechanism of two bimolecular steps explains both facts naturally" |
| S5 | accept | candor sentence inaccurate (Kc from tables; no measured agreement shown) | sentence rewritten as suggested; "Evaluated rate constants give" |
| S6 | accept | k1, k2 meant two things | two-point form with k(T1), k(T2) |
| S7 | accept | not true of termination | "in most steps an atom that reacts produces another" |
| S8 | accept | "the radicals that destroy ozone" overclaims | "one chain of this kind"; sentence moved (Y13) |
| S9 | accept | apparent clash with "unimolecular step has constant k" | one sentence: the observed dissociation is three steps, only step 2 unimolecular |
| N1 | accept | 4.46 came from a rounding tie; CSV says 4.449 | printed from unrounded chain: 4.45 × 10⁻², 64% |
| N2 | accept | same as S1 | root fix; percentages to two figures |
| N3 | accept (partly) | k more precise than its two-figure inputs | k to two figures; k0 keeps one guard figure, said in the solution (two-figure k0 would make k = 1.5 × 10⁵ from printed inputs against 1.4 × 10⁵ unrounded) |
| N4 | accept | chain precision unexplained | 70.100 and 140.200 kJ/mol with the §7 clause |
| N5 | accept | hand-typed pressures | ratio from the printed registry rows; stale comments fixed |
| N6 | accept | 1/T1 − 1/T2 is exactly 1/3000 K⁻¹ | exact value used, printed 3.333 × 10⁻⁴; Ea,2 76.5, coefficient 189, sum 171 |
| N7 | accept | trailing-zero ambiguity | 2.06 × 10⁴ Pa (new item) and 1.99 × 10³ in scientific notation |
| N8 | accept | text 1.24e−19 vs data table 1.2e−19 | one clause: limits "computed from their temperature expressions" |
| N9 | accept | strings typed apart from the plot range | ranges, test pressures and the bend region formatted from the script's values |
| N10 | accept | same as S6 | as S6 |
| N11 | accept | 1 bar line through the label | label moved (with B2) |
| Y1 | accept | packet forbids the voice sample's setting | "in the upper troposphere" |
| Y2 | accept | "combine to" | "react to form"; box "combine to form ..., which dissociates again by the step treated in this section" |
| Y3 | accept | unclear antecedent | "between the predicted and the measured rate law" |
| Y4 | accept | dangling "written lowercase" | K1 sentence rewritten (with P15) |
| Y5 | accept | bare I reads as the pronoun | prose says "the intermediate"; [I] only in math |
| Y6 | accept | Math note after first use, said three times | root fix |
| Y7 | accept | two ideas in one paragraph | new paragraph at "Termination does not stop..." |
| Y8 | accept (partly) | vague second sentence | fraction 1.5 × 10⁻⁷ at 0.100 bar printed; "many times" kept, because the chain length needs k1 (initiation), which the registry does not hold |
| Y9 | accept | first sentence contradicted the second | "two different bottlenecks"; "the dissociation of A* itself" |
| Y10 | accept | mechanical phrasing | rewritten with Y6; "expresses k through the two limits alone" |
| Y11 | accept | serial comma missing | added in all listed places |
| Y12 | accept | eight sentences, two ideas | split before "The dimer (NO)2 is loosely bound" (the suggested split point no longer exists after S4) |
| Y13 | accept | appended sentence, awkward | Cl/ClO sentence rewritten and moved to the chain-carrier definition |
| Y14 | accept | real misconception, natural "not ... but rather" | merged into one sentence |
| Y15 | accept | 298 K far from k; "obvious" | temperature next to k; "We might read it as a single termolecular step" |
| Y16 | accept (partly) | repetition | "dissociates" in the Lindemann subsection and box; first plain uses kept |
| Y17 | accept | colloquial | "the activation energy of step 2" |
| P1 | accept | as S2 | as S2 |
| P2 | accept | elimination step skipped | factored line for the dimer; later uses refer back |
| P3 | accept | Math note placement | root fix |
| P4 | accept | K to Kc not written | relation and reason written |
| P5 | accept | half power unexplained | substituted line displayed; square-root rule named |
| P6 | accept | no item trains steady-state elimination | new item prc-ch10-mec-oonoss with solution |
| P7 | accept | answer printed in the text | item asks for 90% of k∞ |
| P8 | accept | as S6 | as S6 |
| P9 | accept | as S1 | root fix |
| P10 | accept | as Y1 | as Y1 |
| P11 | accept | "rule out" never shown | "the measured first order in oxygen rules this limit out" |
| P12 | accept | as S5 | as S5 |
| P13 | accept | step numbers restart | "numbered afresh, as each mechanism in this section is" |
| P14 | accept | 3/2 power unexplained | reciprocal and power rule named (root fix) |
| P15 | accept | balance line missing | k1[NO]² = k−1[(NO)2] written |
| P16 | accept | as S3 | as S3 |
| P17 | accept | "under the square root" cryptic | conversion stated: N_A and cm³ per liter, then the square root of the factor |
| P18 | accept | local symbol a collides with van der Waals a | a removed; the term is written out (s, defined in the item, stays) |
| P19 | defer | v_i for the rate of elementary step i is not in notation.md and nothing there fits | kept in the text; proposal for the editor-in-chief below |
| B1 | accept | curve through "Lindemann" | label moved above its curve at the right |
| B2 | accept | 1 bar line through the k∞ label | k∞ label moved to the upper left |
| B3 | accept | Example title alone at the foot of printed p. 174 | no local layout code needed: after the edits the Example starts mid-column on printed p. 174 and breaks inside its body (checked in the rebuilt PDF); recheck after the merge, when 10.1–10.4 are real |
| B4 | accept | dash-dot interleaving | limit lines drawn only where clear of the Lindemann curve |
| B5 | defer | box paragraph spacing is the style file's, outside the section | for the editor-in-chief or the style owner |

## Deferred questions for the editor-in-chief

1. **Notation (P19):** add to `spec/notation.md` §9 the symbol *v*<sub>*i*</sub>, the rate of
   elementary step *i* by the convention of Section 10.1 applied to that step's equation (for
   2 Br + M → Br₂ + M, *v*₅ = −½ d[Br]/d*t* = *k*₅[Br]²[M]); used in Example 10.1 and the solution to
   P10.1. Without it the Example would write each step's rate law in full inside the two
   steady-state equations.
2. **Box paragraphs (B5):** inside boxes a new paragraph has neither indent nor space in print;
   a small parskip or indent in `opchem-print.sty` would make the breaks visible.

## Build

- `compute/ch10/ch10_05.py` reruns cleanly (python -I), all assertions pass; `build_figures.ps1`
  rebuilt every figure; the falloff figure was rendered and inspected (no label on a line or curve).
- `build_print.ps1`: veraPDF "PASS ...\sandboxes\s105\book_print.pdf ua2"; no undefined or
  multiply defined references. Section on printed pp. 172-176 (PDF 174-178); column_gaps on PDF
  pp. 174-180: 0 columns over 10 percent. The pages were looked at: Example 10.1 breaks inside its
  body, In practice box whole on p. 176.
- HTML (LaTeXML `--timeout=2400`): "Conversion complete: No obvious problems". Axe with the brief's
  FILTER: 17 pages, 68 runs, 0 violations. The first audit found Chx1.Sx10 (solutions) 338 px wide
  at 320 px, from an inline chain in the new OONO solution; it was split at the relation sign,
  both editions were rebuilt (veraPDF PASS again, column_gaps 0), and the second audit found no page
  wider than 320 px. html/axe.min.js removed afterward.
- prose_stats: 3,256 words (target 3,200), median sentence 21 words, 8 short sentences (2.5 per
  1,000), 1 short paragraph opener ("The two limits correspond to two different bottlenecks."),
  2 colons (0.6 per 1,000).

## Counts

Science 9 accepted, 0 rejected, 0 deferred. Numbers 11 accepted (N3 partly), 0 rejected, 0
deferred. Style 17 accepted (Y8, Y16 partly), 0 rejected, 0 deferred. Pedagogy 18 accepted, 0
rejected, 1 deferred (P19). Build 4 accepted, 0 rejected, 1 deferred (B5). No heading renamed
(the style checker found none near-identical to a commercial heading).
