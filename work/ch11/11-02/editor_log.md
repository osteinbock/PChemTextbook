# Editor log: Section 11.2 How catalysts and enzymes lower the barrier

Editor, 2026-11-13 (prompt `work/prompts/editor_common_v4.md` plus the orchestrator's root points).
Sandbox `sandboxes/s112`. Files changed: `src/ch11_02.tex`, `src/ch11_02_practice.tex`,
`src/ch11_02_solutions.tex`, `compute/ch11/ch11_02.py` (and its outputs: `compute/out/ch11_02.tex`,
`figures/ch11_02_{profile,langmuir,fit}.{pdf,svg,csv}`). No registry entry added or changed.
Values quoted from 11.1 were checked against `work/ch11/11-01/final` (compute/out/ch11_01.tex):
half-life "about 400 years" (s111-q-thalf-yr = 400; 11.2 now prints 400, one figure, as 11.1),
Delta-double-dagger G = 131.4 kJ/mol (s111-q-dG, matches), k = 5e-11 s-1 (matches), ceiling 7e9
L mol-1 s-1 at 298.15 K (s111-kd, matches), RT = 2.478 kJ/mol at 298 K (matches s112-RT25). 11.1
states that k_non was measured at higher temperatures and extrapolated, which the P11.1 solution
now cites.

## Root points (orchestrator)

| Point | What changed |
| --- | --- |
| "Many students" (style S1, science S12, pedagogy G1) | Opener now "It is tempting to think that a good catalyst pushes a reaction further toward its products." (11.1's box opens differently) |
| Fit comparison (science S3, pedagogy G3, G4) | Script adds a weighted straight-line fit to the 2,000-run simulation (sd of K_M 2.7 mmol/L, misses 6%, against 2.9 and 7% for the weighted nonlinear fit and 6.1 and 33% for the unweighted line). Text: "weighted nonlinear fit", "unweighted straight line", the weighted line "does as well", "The fault lies not in the straight line but rather in the equal weights", closing sentence recommends a fit that weights each point by its uncertainty. One line of propagation (derivative of 1/v is −1/v², so the relative error survives the reciprocal) and a clause on leverage. Caption first sentence names the unweighted line and "points least certain in 1/v" |
| Overreach (S1, S2, S4) | "same model is the usual starting point for the first step of a reaction on a surface"; "A reaction of an adsorbed molecule, one that decomposes or rearranges on its site"; competitive inhibition "whether or not it is converted itself" |
| 440 against 400 years (S5) | s112-thalf-non to one figure: 400 |
| Ratios from rounded rates; C11.3's 47; P11.3/P11.6 | Slowdown (K_M,app + [S])/(K_M + [S]) = 5.3 (shown as the ratio in the box); Sul1 keeps 97% (the two rounded rates dropped); C11.3 uses "about 50" and 2%; P11.3 2.3 × 10² mmol/L; P11.6 1.7 × 10² µmol/L; K_i ratios 143 and 72.5 |
| "were measured" (style S18) and plasmids (S17) | P11.5 rewritten (see G5): "computed, not measured"; "carry genes for the enzymes" |
| Weak-student steps (G2, G7, G5) | Reciprocal displayed before the split, with [S] canceled; transition-state binding explained by a cycle in five sentences; P11.5 now reads K_M and k_cat from five rate pairs |
| Langmuir length (G8) | Temperature paragraph cut to two sentences (no b_0 or Δ_ads U); competitive-adsorption display and numbers cut, poisoning kept in one sentence; subsection about 450 words |
| Key idea, "spontaneous path" (style S2, S3) | Key idea 30 words; "uncatalyzed path" in text, P11.1 and solution |
| Build (B1–B9) | Scheme now `\mathrel{\mathop{\rightleftharpoons}\limits^{k_1}_{k_{-1}}}` and `\mathrel{\overset{k_\mathrm{cat}}{\longrightarrow}}`; tested in a tagged LuaLaTeX file (no tagpdf warning, clean munderover/mover) and in LaTeXML (no mathsize on k−1, no invisible times); figure labels, CSV headers, long descriptions and alt text as below |

## Flags

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | overclaim contradicted by dissociative adsorption | "the usual starting point for the first step of a reaction on a surface" |
| science S2 | accept | θ-proportional rate holds for one adsorbed molecule | "A reaction of an adsorbed molecule, one that decomposes or rearranges on its site" |
| science S3 | accept | simulation shows the weighting carries the advantage | weighted straight line added to the script and the text (root point) |
| science S4 | accept | definition excluded the section's own drug | "whether or not it is converted itself" |
| science S5 | accept | 11.1 final prints 400 | s112-thalf-non one figure |
| science S6 | accept | k_non is at pH 8.1, not neutral | "neutral" dropped |
| science S7 | accept | [S] not ≫ [E]0; computed line presented as measured | P11.5 rewritten with Sul2, [E]0 = 10 nmol/L, rates "computed, not measured" |
| science S8 | accept in part; defer the rest | axis label is an error; the drawn product level is a schematic choice | y label "Gibbs energy above reactants"; the product level on the numbered axis is left for the editor-in-chief's schematic review |
| science S9 | accept | low-[S] rates are not least certain as rates | caption: "points least certain in 1/v" |
| science S10 | defer | the dead-end product of the drug is not in the registry; needs a sourced statement | none |
| science S11 | accept | ribozymes | "a biological catalyst, nearly always a protein" |
| science S12 | accept | style rule | root point |
| numbers N1 | accept | 47 from a one-figure ceiling | "about 50", 2%; key s112-ca-ratio2 removed |
| numbers N2 | accept | double rounding | 5.3 from (K_M,app + [S])/(K_M + [S]) |
| numbers N3 | accept | double rounding | 97% from the concentrations; the two rounded rates dropped |
| numbers N4 | accept | trailing zeros read as significant | 2.3 × 10² mmol/L; 1.7 × 10² µmol/L |
| numbers N5 | accept | trailing zero | 143 and 72.5 (three figures, as K_i) |
| numbers N6 | accept | Monte Carlo precision | miss rates in whole percent (7, 33, 6) |
| numbers N7 | accept | hand-typed values in strings | f-strings with pH1, T25, T_L, G_TOP; cal_th read without fallback |
| numbers N8 | accept | apparent barrier known to ~1 kJ/mol | about 99 kJ/mol in long description and CSV |
| numbers N9 | accept | computed line presented as measured | P11.5 rewritten |
| numbers N10 | accept | the proficiency needs the printed specificity constant | 4.0 × 10⁵ L mol⁻¹ s⁻¹ printed before the ratio |
| style S1 | accept | spec §9 | root point |
| style S2 | accept | 35 words | Key idea 30 words |
| style S3 | accept | "spontaneous" has a Part I meaning | "uncatalyzed path" (text, P11.1, solution) |
| style S4 | accept | idiom | "multiplies it many times over" |
| style S5 | accept | agreement | "the acid's lowering of 32 kJ/mol raises it by 5.6 powers of ten" |
| style S6 | accept | vague | "Thermodynamics rules this out (8.2), and kinetics gives the same answer" |
| style S7 | accept | same as science S1 | as science S1 |
| style S8 | accept | sentence removed by the G8 trim | temperature paragraph cut |
| style S9 | accept | vague attributions | "most likely", "probably" |
| style S10 | accept | chain of clauses | told in order, two sentences |
| style S11 | accept | repeats 8.4 | "whatever they are, they leave the overall equation and its K unchanged" |
| style S12 | accept | unclear antecedent | "The rate of an enzyme-catalyzed reaction" |
| style S13 | accept | saturation said three times | sentence deleted |
| style S14 | accept | "last subsection" ambiguous | "dihydropteroate synthase, which appears at the end of this section" |
| style S15 | accept | bare reference reads as an equation number | "a rate that C11.3 at the end of the chapter derives" (book form) |
| style S16 | accept | hidden "respectively" | "in Sul1 and ... in Sul3" |
| style S17 | accept | plasmids carry genes | "carry genes for the enzymes" |
| style S18 | accept | computed presented as measured; pABA unexpanded | P11.5 rewritten; pABA spelled out in P11.5 and P11.6 |
| style S19 | accept | 45-word sentence | three sentences |
| style S20 | accept | units missing in long description | units added, "diverge" |
| style S21 | accept | lead repeated the Key idea | last sentence of the lead replaced |
| style S22 | accept | x = 1 is not halfway | "Between the two limits" |
| style S23 | accept | loose | "too little product has formed for the reverse of the product step to matter" |
| style S24 | accept | said twice | "Its units ... let it be compared" |
| style S25 | accept | hard to parse | sentence rewritten within the G7 cycle |
| style S26 | accept | one term per definition | Lineweaver–Burk plain, with \index |
| style S27 | accept | informal | "values used in the simulation", "then" |
| style S28 | accept | owner of the intercept | "leaves its intercept unchanged" |
| style S29 | accept | anthropomorphic | "Sulfa drugs and the enzymes that resist them" |
| style S30 | accept | guards a real misreading | "Note that it is often read as the dissociation constant" |
| style S31 | accept | word order; established fact hedged | "do nitrogen and hydrogen each cover"; "What is the smallest fraction"; "Hydrogen molecules split" |
| pedagogy G1 | accept | spec §9 | root point |
| pedagogy G2 | accept | skipped algebra | reciprocal displayed, [S] canceled |
| pedagogy G3 | accept | asserted propagation | one line of propagation plus leverage |
| pedagogy G4 | accept | weighting not named | root point |
| pedagogy G5 | accept | no item reads constants from rate data | P11.5 rewritten: five computed Sul2 rates, reciprocals, line, K_M, k_cat; (b) error bar 4.9 times longer |
| pedagogy G6 | accept | falls away with G5 | P11.5 says "computed, not measured" |
| pedagogy G7 | accept | no step to follow | cycle argument, five sentences, still marked as an interpretation |
| pedagogy G8 | accept | 700 words against 400 | Langmuir subsection trimmed to about 450 words; inhibition names the parallel in one clause |
| pedagogy G9 | accept | apparent lowering depends on pH | one sentence after the powers of ten |
| pedagogy G10 | accept | folded steps | "Multiplying out ..., moving ... and factoring out [ES]" |
| pedagogy G11 | accept | first saturating function | intermediate θ = k_ads p/(k_des + k_ads p) shown |
| pedagogy G12 | accept | no item uses the lead idea | P11.1(c): reverse constant, K and relaxation time under the acid factor (no new numbers) |
| pedagogy G13 | accept | same as style S2 | Key idea 30 words |
| pedagogy G14 | accept | caption needs the spread | caption adds the 2.1-fold wider scatter over 2,000 runs |
| pedagogy G15 | reject | 11.1 final states the extrapolation from higher temperatures | solution cites Section 11.1; "at one pH" dropped |
| build B1 | accept | nested math in an arrow | \mathrel{\overset{k_\mathrm{cat}}{\longrightarrow}}; checked in the book build log (see below) |
| build B2 | accept | k−1 oversized, S ⇌ ES read as a product | \mathrel{\mathop{\rightleftharpoons}\limits^{k_1}_{k_{-1}}}; checked in LaTeXML |
| build B3 | accept | label on the axis | "reactants" anchored inside the plot |
| build B4 | accept | label past the frame | label centered inside panel (b) |
| build B5 | accept | stand-ins in CSV headers | Unicode headers with units, "Coverage θ, carbon dioxide" |
| build B6 | accept | panel (b) ranges missing | ranges added through the script |
| build B7 | accept | axis is relative to reactants | "Gibbs energy above reactants/(kJ mol⁻¹)" |
| build B8 | accept | two solidi | "(1/[S])/(L mmol⁻¹)", "(1/v)/(L s µmol⁻¹)" |
| build B9 | accept | 161 characters; unit styles differ | Figure 11.2 alt 143 characters; Figure 11.1 alt and long description spell out kilojoules per mole |
| build B10 | accept | underfull line | sentence rewritten (the inline ratio is gone) |

Counts: science 12 (accept 10, accept in part 1 with a deferred remainder, defer 1); numbers 10
(accept 10); style 31 (accept 31); pedagogy 15 (accept 14, reject 1); build 10 (accept 10).

## Deferred to the editor-in-chief

1. **Figure 11.1** (schematic, drawn to scale): the human review the rules require. In particular
   the product level sits below 0 on a numbered axis without a tick (science S8); the caption calls
   it not to scale.
2. **Science S10**: should the In practice box say why the drug harms the bacterium (the product made
   from sulfamethoxazole cannot become folate)? It needs a sourced statement in the registry first.

## Builds and checks

All on 2026-11-14, after one batch of edits (no fix-up round needed).

- `compute/ch11/ch11_02.py` reruns clean (231 values); every `\val{s112-...}` key used in the three
  source files is defined. The three figures were rendered and inspected (Figure 11.1 label inside
  the axes and two-line y label; Figure 11.3(b) label inside the frame).
- `build_figures.ps1`: done.
- `build_print.ps1`: veraPDF `PASS ...\sandboxes\s112\book_print.pdf ua2`, with no P-key warning in
  its output; book_print.log has 0 tagpdf warnings (the two from `\xrightarrow` are gone) and no
  undefined references. Section on PDF pages 175–180; pages 177–180 read by eye.
- `column_gaps.py --pages 175-180`: 0 columns with a gap over 10 percent.
- HTML (scratch copy of `build_html.ps1` with `--timeout=2400`): "Conversion complete: No obvious
  problems"; no LaTeXML warning from the section's files. The scheme is one munderover with
  k₋₁ at script size and no invisible times.
- axe (`audit_all.js` with the section FILTER, own tab): 17 pages, 68 runs, 0 violations, no page
  wider than 320 px. `axe.min.js` removed; tab closed.
- prose_stats: 3,820 words, median sentence 20, 0 short openers, 0.3 colons per 1,000 words.
