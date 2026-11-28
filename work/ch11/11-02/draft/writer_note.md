# Writer note: Section 11.2 How catalysts and enzymes lower the barrier

Writer, 2026-11-13 (prompt `work/prompts/writer_common_v4.md`, packet `work/ch11/11-02/packet.md`).
Sandbox `sandboxes/s112`. Files: `src/ch11_02.tex`, `src/ch11_02_practice.tex`,
`src/ch11_02_solutions.tex`, `compute/ch11/ch11_02.py` (writes `compute/out/ch11_02.tex` and the
three figures with CSV), `figures/ch11_02_{profile,langmuir,fit}.{pdf,svg,csv}`.

## Length

3,734 words by `tools/prose_stats.py` (which drops displays and inline math), against the target of
4,000 (3,200-4,800): 7% below. The packet's scope is covered in full; I added the temperature
dependence of b, competitive adsorption, the specificity constant as the arbiter between competing
substrates, and the transition-state reading of the proficiency, and stopped there rather than pad.
Prose stats: median sentence 20 words (displays counted into sentences inflate it), 0 short
paragraph openers, 1 colon (0.3 per 1,000), no short pairs, no paragraph over six sentences, "hence"
once, "notice", "very", "really" none.

## Structure

Lead (440 years against hours at pH 1 against invertase), then six subsections: "A faster path to
the same end point" (catalyst, homogeneous and heterogeneous catalysis, acid catalysis of sucrose with
the temperature correction, the lowering of the pass, Figure 1, Common misconception); "Molecules on a
surface" (Langmuir isotherm derived in the text, Math note 1, CO2 and N2 on H-Y, Figure 2, the
temperature dependence of b, zero order at saturation, competitive adsorption in a mixture);
"Breaking the nitrogen triple bond on iron" (in words, hedged, no numbers); "An enzyme that saturates"
(Michaelis-Menten, Derivation, specificity constant, invertase rate enhancement and proficiency, Worked
example on carbonic anhydrase II); "Reading the constants from initial rates" (Math note 2, the
double-reciprocal plot, Figure 3, a 2,000-run simulation); "When the drug and the substrate compete"
(competitive inhibition, DHPS and sulfamethoxazole, competing substrates and the specificity
constant, In practice box). Boxes: misconception, derivation, worked example, In practice, plus two
Math notes; no two of a type adjacent. Equations numbered as the packet suggests
(`eq-ch11-cat-langmuir`, `-mm`, `-km`, `-inhib`) plus `eq-ch11-cat-lb` (cited by P11.x).
`eq-ch11-cat-inhib` is a two-line align (v with K_M,app; K_M,app = K_M(1 + [I]/K_i)) for 320 px reflow;
the number sits on the second line. The Derivation divides the steady-state condition by k_1 first
([E][S] = K_M[ES]) and then solves the linear equation [E]0[S] = (K_M + [S])[ES]; this replaces the
packet's order (solve with k_1, then divide numerator and denominator by k_1) because the longer
displays overflowed at 320 px and an align break inside parentheses broke LaTeXML's MathML parse.

## Cross-references to parallel sections (none undefined in the sandbox)

Chapter 10 and Section 11.1 are cited only by section label: `sec-ch10-rates`, `sec-ch10-time`,
`sec-ch10-sequence`, `sec-ch10-arrhenius`, `sec-ch10-mechanisms`, `sec-ch11-collisions`. All six
labels exist in the sandbox placeholders, so the sandbox build has no undefined references. No
equation, figure or box label of Chapter 10 or 11.1 is cited. What I rely on them to teach (checked in
their sources): 10.1 pseudo-first order and initial rates; 10.2 the half-life and the zero order of a
saturated catalyst (its subsection "When the rate does not depend on concentration"); 10.3
K_c = k_f/k_r and the relaxation constant k_f + k_r; 10.4 the two-temperature Arrhenius form; 10.5 the
steady-state approximation (and its Math note on a denominator that is a sum, which my Math note 1
does not repeat; mine is about the saturating function and the half-coverage point); 11.1 the Eyring
equation, Delta-double-dagger G = 131.4 kJ/mol for sucrose, the 440-year half-life, the encounter
ceiling printed to one figure (7e9 L mol-1 s-1 at 298.15 K). Also cited: `sec-ch00-calculus` (once,
in Math note 1), `sec-ch01-speeds`, `sec-ch01-vdw`, `sec-ch08-constant`, `-shifting`, `-solution`,
`-compositions`. No forward pointer outside the section.

## Registry findings (flags_registry.json) and how the script handles them

- N2: the CA II specificity constant is compared with the ceiling as a computed ratio, "about 50"
  (7e9/1.5e8 = 47, printed to one figure because the ceiling has one), and the text says "between one
  and two orders of magnitude below". The registry derive string is not used.
- N5: no temperature or pH is printed for the CA II values (worked example, C11.x). The packet's
  optional Khalifah 1971 primary measurement was not added.
- N7: the 440-year half-life is ln 2 over the printed k = 5e-11 s-1.
- N1, N3, N4, N6, N8-N11 do not touch the values this section uses.

## Values and choices to check

- Invertase k_cat/K_M is printed as 4.0e5 L mol-1 s-1 (from the printed k_cat and K_M), never the
  source's 4.2e5; the text says nothing about the difference. The proficiency 8e15 L mol-1 is computed
  from 4.0e5 and 5e-11.
- Acid catalysis: k_H+ (30 degC) brought to 25 degC with E_a = 99 kJ/mol and 1/298 K - 1/303 K
  (converted temperatures keep the inputs' places): factor 0.52, k_H+ = 2.1e-4, k_obs(pH 1) = 2.1e-5
  s-1, half-life 9.2 h, enhancement 4e5 (one figure, as k_non), lowering RT ln(4e5) = 32 kJ/mol.
  The acid value is called "evaluated from earlier measurements", not a direct measurement.
- Figure 1 draws the uncatalyzed pass at 11.1's 131.4 kJ/mol (Wolfenden's 31.4 kcal/mol, converted)
  and the acid pass 32 kJ/mol lower (99.4, an apparent value at pH 1, said in the caption). The product
  level is schematic (no Delta_r G of hydrolysis stored). It is a matplotlib schematic with to-scale
  pass heights, not TikZ; it needs the human review the rules ask for schematics.
- Invertase rate enhancement 2e14 and lowering 82 kJ/mol, hedged ("takes both constants as valid near
  room temperature"). The reciprocal of the proficiency (1e-16 mol/L) is read as the dissociation
  constant needed for the activated complex, flagged in the text as an interpretation.
- Langmuir: only the H-Y rows (well fitted). Delta_ads U printed to 0.1 kJ/mol (-23.3, -11.4); the
  exponential factor (about 120) and the remaining b0 factor (about 2) are computed from the printed
  values; b at 353.15 K (one of the measured isotherm temperatures) is 0.104 bar-1. The competitive
  adsorption numbers for a CO2/N2 mixture are a model prediction from single-gas fits and are labeled
  so in the text.
- DHPS: [SMX] = 50 umol/L and [pABA] = 10 umol/L are chosen for illustration (said in the text). K_i
  ratios printed as 73 (Sul3) and 140 (Sul1), never "over a hundred" for all three. The mutant
  sentence is hedged ("The data suggest"). Packet precision note: the packet says sulfamethoxazole "is
  itself turned over slowly", but the stored k_cat(SMX) of E. coli DHPS is 0.46 s-1, larger than the
  0.38 s-1 for pABA. I wrote instead that the drug is itself a substrate and added a short paragraph
  on competing substrates (v_A/v_B from the specificity constants): DHPS treats drug and pABA almost
  alike (4.9e4 vs 6.0e4 L mol-1 s-1), Sul1 prefers pABA 170-fold (4.5e4 vs 2.6e2). These specificity
  constants are computed from the printed k_cat and K_M, not from the stored k_cat/K_M column.
- Worked example Your turn uses trehalase (3.9e6 L mol-1 s-1, 2e3 below the ceiling) so that the
  invertase numbers printed in the text do not give the answer away.

## Simulated data set (decision for the editor-in-chief)

No Michaelis-Menten initial-rate data set is stored. I read the open translation of the 1913 paper
(Johnson and Goody, Biochemistry 50, 8264 (2011), PMC3381512): it reproduces only Michaelis and
Menten's progress-curve table (fraction converted against time at five sucrose concentrations), not
initial rates, and PMC states no reuse license (author manuscript). Fitting progress curves is beyond
this section, so Figure 3 uses a simulated set, labeled "simulated, not measured" in the text, the
caption and the long description: invertase constants, [E]0 = 1.0 nmol/L (k_cat[E]0 = 10 umol L-1
s-1), seven concentrations 2.5-160 mmol/L, constant relative scatter of 8% (standard deviation), and
a fixed seed. The claim in the text rests on 2,000 repeated simulations (seed 2026): standard
deviation of K_M 2.9 mmol/L (weighted nonlinear fit) against 6.1 (unweighted double-reciprocal line);
K_M missed by more than 20% in 33% of the straight-line runs against 7.3%. The one data set drawn in
the figure is chosen by a fixed, stated rule (script comment): the first seed from 2027 upward whose
two K_M values differ by at least the median difference over the 2,000 runs (3.0 mmol/L); that is
seed 2027 itself (nonlinear 25, straight line 22 mmol/L; true 25). The nonlinear fit is weighted
(residuals divided by the standard deviation of each point), as Math note 2 says; an unweighted
nonlinear fit spreads K_M about as much as the straight line when the scatter is relative (my test:
sd 4.7 against 5.7 mmol/L), so the weighting is part of the message. Fits use scipy's `curve_fit`
and numpy's `polyfit`.

## Where a runnable fitting example would go (interactives pass)

In "Reading the constants from initial rates", right after Math note 2 and before the paragraph that
reports the two fits. It would show Figure 3 live and let a student (1) edit or paste the data
(concentrations and rates), (2) switch the weighting of the nonlinear fit (none, constant absolute,
constant relative), (3) change the starting guesses and watch the minimization converge or fail, (4)
switch between the nonlinear fit and the double-reciprocal line (and, for comparison, other
linearizations), and (5) redraw new random scatter at a chosen level to see the spread of K_M from
each method build up (the 2,000-run histogram).

## Symbols not in notation.md (for the chapter batch)

Used as the packet lists: [E], [S], [ES], [P], [I], [EI], [E]0 (total enzyme), [S]0, k_1, k_-1,
k_cat, K_M,app, K_i, k_obs, k_H+ (`k_\mathrm{H^+}`), k_non, theta (fractional coverage), b (Langmuir
constant, bar-1). New in this draft, proposed:
- k_ads, k_des: rate constants of adsorption and desorption in the Langmuir derivation (not k_d,
  which 12.2 uses for the diffusion-controlled rate constant).
- b_0 (prefactor of b) and Delta_ads U (`\Delta_\mathrm{ads}U`, molar internal energy of adsorption,
  negative), in b = b_0 exp(-Delta_ads U/RT).
- theta_A, b_A, p_A for competitive adsorption of gas A in a mixture.
- Delta-double-dagger G_non and Delta-double-dagger G_cat (descriptive subscripts) for the two passes.
- v_A, v_B, K_M,A, k_cat,A, [EA], [EB] for two competing substrates.
No vmax symbol is used; the plateau is written k_cat[E]0 throughout.
theta means coverage only in this section; Celsius temperatures are written only as numbers with
degC (notation.md section 1 collision).

## Registry

No value added. Every number comes from existing keys through `\val{s112-...}`.

## Builds and checks

See "Progress at shutdown" below.

## Unsure

- "One of the strongest bonds in chemistry" (N2 triple bond) and "the splitting of adsorbed nitrogen
  is generally regarded as the slowest step" are general knowledge without a registry source, kept in
  words and hedged; no numbers.
- The protonation site in acid hydrolysis ("thought to attach to the oxygen atom that links the two
  rings") is hedged.
- "Invert sugar syrup ... used in candy making" (P11.x context) is general knowledge.

## Progress at shutdown (2026-11-13, 18:33 ET)

**Written, all files saved:** section text (`src/ch11_02.tex`, complete), compute script
(`compute/ch11/ch11_02.py`, runs clean, 217 values), three figures with CSV (rendered and inspected;
labels fixed after the first print), six practice items and three challenges
(`src/ch11_02_practice.tex`), full solutions (`src/ch11_02_solutions.tex`). The writer note is
complete except for the final build results below.

**Builds run:**
- Print, build 1 (17:00) and build 2 (18:06): PDF/UA-2 PASS in veraPDF both times, no undefined
  references. The section prints on pages 173-178 (book pages; PDF pages 175-180). Read by eye after
  build 1; fixes made since: the micro sign lost in `\mathrm{\mu mol}` in P11.5 and its solution (now
  siunitx), Figure 1 labels, "seven" spelled out.
- HTML, build 1 (18:06, LaTeXML with --timeout=2400 from a scratch copy of build_html.ps1):
  "Conversion complete: No obvious problems". axe on the FILTER pages (17 pages, 68 runs):
  **0 violations**, but one 320 px overflow on `Ch11.S2.html` (331 px), caused by the Derivation's
  second display line. Fixed in the source (the line now breaks inside the parentheses); not yet
  re-audited.
- Final print and HTML builds (started 18:15-18:20, after the overflow fix and some sentence
  splits) were **stopped at 18:32** for the shutdown (only my own lualatex and latexml processes;
  three other lualatex processes left running). The sandbox `html/` folder is therefore **empty**
  (the HTML build clears it first), and `book_print.pdf` is the 18:06 build. `axe.min.js` is gone
  with the html folder.
- `column_gaps.py` not run yet.

**Left after the restart:**
1. Rebuild print (`build_print.ps1`, now with the raised LuaTeX string limit; keep it): confirm
   PASS, no undefined references; look at pages 173-178 again; run
   `python -I tools/column_gaps.py sandboxes/s112/book_print.pdf --pages 175-180`.
2. Rebuild HTML (scratch copy with --timeout=2400), copy `axe.min.js`, rerun the axe audit with the
   FILTER; confirm 0 violations and no 320 px overflow; remove `axe.min.js`.
3. Final prose_stats check, then the report.

## Final builds after the restart (2026-11-13, 21:50-23:25 ET)

- The interrupted run at 18:32 had left a truncated `book_print.aux`, which made the first print
  rebuild fail ("File ended while scanning use of \opchemsecentry"); I deleted the sandbox's
  `book_print.aux` and `book_print.toc` (build outputs) and rebuilt.
- The first HTML rebuild showed four LaTeXML MathParser warnings from the Derivation line that I
  had broken inside parentheses for 320 px. The Derivation now divides by k_1 first (see Structure),
  with short displays; the warnings are gone.
- **Print** (`build_print.ps1`, with the raised string limit): veraPDF
  `PASS ...\sandboxes\s112\book_print.pdf ua2`; no undefined references. The section is on PDF pages
  175-180 (book pages 173-178); the derivation and example pages were read by eye.
- **HTML** (scratch copy of `build_html.ps1` with `--timeout=2400`): "Conversion complete: No
  obvious problems". **axe** with the FILTER: 17 pages, 68 runs, **0 violations, no page wider than
  320 px**. `axe.min.js` removed afterward; my browser tab closed.
- **column_gaps.py** on pages 175-180: 0 columns with a gap over 10 percent.
- prose_stats after the last edits: see the Length section (the Derivation edit changed only
  displays).
