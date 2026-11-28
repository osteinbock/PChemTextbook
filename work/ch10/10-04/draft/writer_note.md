# Writer note: Section 10.4 Activation energy and the Arrhenius plot

Writer (Claude Opus 5.5, `claude-opus-5-5`), prompt `writer_common_v4.md`, 2026-11-13. Sandbox
`sandboxes/s104`.

## Files

- `src/ch10_04.tex` (section), `src/ch10_04_practice.tex` (6 practice items, 2 challenges, new
  forms: `\practicegroup`, `\practiceitem{prc-ch10-arr-…}`, `\challengeitem{chl-ch10-arr-…}`, per
  `work/practice_challenges_conversion.md`), `src/ch10_04_solutions.tex`.
- `compute/ch10/ch10_04.py` → `compute/out/ch10_04.tex` (all `\val{s104-…}`), figures
  `figures/ch10_04_plot.{pdf,svg,csv}`, `figures/ch10_04_curved.{pdf,svg,csv}`.
- `figures/src/ch10_04_profile.tex` (TikZ schematic, qualitative, no numbers) → PDF + SVG.

## Length

2,625 words by `prose_stats.py` (boxes included) against the target 3,200 (range 2,560–3,840), so
about 18% below the target, just inside the range. The outline's scope is covered in full; I added
only material that teaches something (reading a slope off the graph, why 1/T and not T, the reverse
barrier of NO + O3, how parallel paths bend a plot) and stopped there rather than pad. Three figures
and four boxes take more page area than prose, so the four pages are probably filled.

## Decisions the editor should check

1. **"Rates double every 10 K" uses 288 → 298 K, not the packet's 298 → 308 K.** The N2O5 kinf
   expression is evaluated for 200–300 K (and N2O4's for 250–300 K); 308 K would extrapolate. With
   288–298 K every expression is used inside its range. Doubling then needs 49.5 kJ/mol (not 53).
   Practice P10.x (`prc-ch10-arr-double`) compares 310–320 K with it.
2. **Energy-profile schematic** (`fig-ch10-arr-profile`) is generic and qualitative ("Schematic, not
   to scale"), not N2O4 to scale as the packet suggested: drawn to scale, N2O4 has E_a,r = 0 and no
   hump on the product side (and E_a,f is 1.1 kJ/mol below Δ_rU), which would contradict the hump
   students expect and confuse more than help. Needs the human schematic review; cut if unclear.
3. **E_a,f − E_a,r = Δ_rH° − Δν_g RT** (Δ_rU°) stated with its condition; = Δ_rH° for Δν_g = 0 or
   dilute solution. N2O4: 53.7 vs Δ_rH° − RT = 54.8 kJ/mol (gap 1.1, within ±4.2 from E/R ±500 K);
   the RT term explains 2.5 of the 3.6 kJ/mol gap to Δ_rH°. N2O5 is in P (balance): 91.9 vs 93.1.
   Δ_rH° from the IUPAC data-sheet headers (`dH_r_iupac`), same evaluation as the rate constants;
   the 8.2 comparison item (`prc-ch10-arr-percent`) uses JANAF Δ_rH° as 8.2 does, printed as
   57.1 kJ/mol under the editor-in-chief's 0.1 kJ/mol rule of 2026-11-13 (formatting.md §7). Every
   Δ_rH° the section prints (57.3, 95.6, −199.8, 57.1) and Δ_rH° − RT (54.8, 93.1) is at 0.1 kJ/mol;
   no calculation needed more digits.
4. **Curvature.** OH + CH4 is presented as a single step whose plot bends because A grows with T
   (T^2.82), not as evidence of a composite mechanism; no tunneling. A curved plot "only tells us
   that E_a changes with temperature"; parallel paths and step sequences are named as other causes
   without attributing NO + O3's bend to any. Negative E_a (2 NO + O2) is "usually a sign" of
   several steps; I avoided "a single step cannot have a negative E_a", because barrierless radical
   recombinations can have weakly negative temperature dependence. One forward pointer, to 10.5
   (fast equilibrium ahead of the slow step).
5. **NO + O3 reverse barrier** (new, not in the packet): E_a,r = 10.9 + 199.8 = 210.7 kJ/mol from
   Eq. arr-diff (Δν_g = 0; single bimolecular step), exponential factors 0.012 vs about 10^-37 at
   298 K. Cut if the editor finds it beyond scope.
6. **In practice box kept** (OH + CH4 at 230 K, chosen as "a typical temperature in the upper
   troposphere"; factor 5.3 from the Arrhenius line, 5.5 from the three-parameter form). It is about
   temperature, not about measuring k, so I judged it distinct from 10.1's box. 230 K is a chosen
   condition, not registry data; no lifetimes.
7. Standard concentration c° = 1 mol L⁻¹ appears in the Derivation (`c^\circ`).

## Registry findings (flags_registry.json) and how the script handles them

- N1: `Kc_298_iupac` not used. N2: no N2O5 half-life computed; only kinf as the elementary
  dissociation. N6: the conversion between the IUPAC three-parameter and Arrhenius forms is not
  shown; each curve is computed from its own stored parameters; the In practice box compares their
  ratios (3% apart, inside the stated reliability). N7: "14 measurements at seven nominal
  temperatures for each of two canisters; paired points differ by at most 1.6 K". N3, N4, N5, N8:
  keys not used here.
- Unweighted least-squares fit (my script): E_a/R = 1721 K, E_a = 14.3 kJ/mol,
  A = 2.08 × 10⁻¹² cm³ molecule⁻¹ s⁻¹ (registry derive reproduced); authors 1706 ± 35 K.

## Registry values added

None. Chosen conditions (stated as such in the script header): 288/298 K and 373/383 K
(misconception), 230 K (In practice), the practice-item temperatures.

## Notation (for the chapter batch, notation.md §9)

- E_a,f, E_a,r (`E_{\mathrm{a,f}}`, `E_{\mathrm{a,r}}`); k_f, k_r; K_c (packet forms).
- **c°**, standard concentration, 1 mol L⁻¹ (proposed; not in notation.md; uses ° for a standard
  state, consistent with §1).
- C, n, D for the three-parameter form k = C T^n exp(−D/T) (IUPAC's letters; appear in the text
  display, C10 challenge and P items only; D collides with the diffusion coefficient of §4, which
  does not appear in this section). Propose for the batch or rename if the editor prefers.

## Builds and checks

- Print (build of 07:45–08:27, source before the last small fixes): veraPDF
  `PASS …\sandboxes\s104\book_print.pdf ua2`; no undefined references; no Overfull lines;
  `column_gaps.py --pages 175-179`: 0 columns over 10% (an earlier build). Section on printed pages
  173–177 of the sandbox PDF.
- Axe (FILTER as given, 17 pages, 68 runs, HTML of about 08:00): **0 violations**, but three pages
  wider than 320 px: Ch10.S4 (inline A = … × e^6.455 in the Example, Eq. arr-diff display, the
  E_a,f = 57.3 − 2.48 align), Ch10.Sx2 (inline Arrhenius expression in C10.1), Chx1.Sx10 (inline
  R ln 2/… in the P10.3 solution). All four were split afterward (align lines, `$…$ ${}\times…$`);
  the rebuilt HTML has not yet been audited.
- One HTML rebuild failed with LaTeXML's 600 s timeout under machine load (not a content error).
- prose_stats: 2,639 words, median 19, 0 short openers, 0.4 colons per 1k; "hence" once.

## Progress at shutdown (2026-11-13, 08:40 ET)

Done: section, practice items (6), challenges (2), solutions, compute script, three figures (two
matplotlib with CSV, one TikZ schematic), all rendered and looked at; print PDF passes PDF/UA-2;
axe 0 violations; 0.1 kJ/mol rule applied (P10.4 now prints 57.1). All files saved in
`sandboxes/s104` (`src/ch10_04*.tex`, `compute/ch10/ch10_04.py`, `figures/src/ch10_04_profile.tex`,
figures in `figures/`).

Running at shutdown: the final HTML build (started 08:30) failed again with LaTeXML's 600 s
"Conversion timed out" under the load of the parallel builds, so `sandboxes/s104/html/` is now
empty. I stopped the chained print build at 08:57 before it started, so that it could not leave a
half-written PDF at shutdown; `book_print.pdf` is the PASS build of 08:26 (without the four reflow
splits and the 57.1 change, which do not affect tagging). A restart should: (1) `python -I compute\ch10\ch10_04.py`; (2) `.\build_html.ps1`, copy
`tools\axe\axe.min.js` into `html\`, rerun the axe audit with the FILTER of the packet and confirm
no page wider than 320 px, then delete `html\axe.min.js`; (3) `.\build_print.ps1` (expect PASS) and
`python -I tools\column_gaps.py sandboxes\s104\book_print.pdf --pages 173-178`.

Left (optional): the compute script defines about 20 unused `\val` keys (harmless; prune if wanted).

## Finishing run (2026-11-13)

A finishing agent completed the builds in `sandboxes/s104` without rewriting the section. It deleted
the stale `book_print.aux`, `.toc` and `.idx` (no `.out` was present), ran
`python -I compute\ch10\ch10_04.py` (runs cleanly), `build_figures.ps1` (all figures, including
`ch10_04_profile`, built) and `build_print.ps1`: veraPDF PDF/UA-2 PASS, no undefined references
or overfull boxes in the log. The HTML build ran from a copy of `build_html.ps1` with
`latexml --timeout=2400` and completed ("No obvious problems"). The first axe audit (FILTER of the
packet, 17 pages, 68 runs) found 0 violations but one page wider than 320 px: Ch10.S4, from
Eq. 10.5. It was already split before the equals sign, but its `&` after the left side indented the
right side by the width of $E_\mathrm{a,f}-E_\mathrm{a,r}$, so the right side and the number "(10.5)"
did not fit (334 px). Fix in `src/ch10_04.tex`: the book's `&lhs\notag\\ &\quad= rhs` pattern.
After the HTML and print rebuild: axe 17 pages, 68 runs, 0 violations, no overflow at 320 px;
veraPDF PASS; `column_gaps.py --pages 173-178`: 0 columns with a gap over 10%. Section 10.4 still
runs pp. 173–176 (10.5 starts on p. 177). `html\axe.min.js` removed. Nothing open from the builds.
