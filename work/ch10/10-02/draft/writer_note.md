# Writer note: Section 10.2 Concentration as a function of time

Writer agent (claude-opus-5-5), 2026-11-13, prompt `work/prompts/writer_common_v4.md`, packet
`work/ch10/10-02/packet.md`. Sandbox `sandboxes/s102`.

## Files

- `src/ch10_02.tex` (section), `src/ch10_02_practice.tex` (7 practice items, 3 challenges),
  `src/ch10_02_solutions.tex` (10 full solutions).
- `compute/ch10/ch10_02.py` writes `compute/out/ch10_02.tex` (all `\val{s102-...}` keys) and
  `figures/ch10_02_first.{pdf,svg,csv}`, `figures/ch10_02_orders.{pdf,svg,csv}`.
- Practice and challenges use the new forms (record `work/practice_challenges_conversion.md`):
  `\practicegroup{sec-ch10-time}`, `\practiceitem{prc-ch10-tim-...}`, `\challengeitem{chl-ch10-tim-...}`,
  file `_practice.tex`. The chapter file `src/ch10.tex` already inputs `ch10_02_practice`; not edited.

## Length

`tools/prose_stats.py`: 3,368 words of running prose (it drops math, displays and figure environments),
median sentence 20 words, 0 short paragraph openers, 0.6 colons per 1,000 words. With the two figure
captions the count is about 3,500, against the target of 4,000 (5 pages x 800). The section fills
about 4.7 printed pages (pp. 173-177 of the sandbox PDF, opener excluded), so it uses its page budget;
the shortfall in words is taken up by the 9 display equations, two column-wide figures (the second is
4.9 in tall) and the table. Every item of the outline row is covered; I did not pad.

## Registry findings and how the script handles them

- **N2 (N2O5):** the text uses only `kinetics.N2O5_dissociation.kinf_iupac` (6.9e-2 s-1, 298 K, "in
  nitrogen at high pressure"), says the exponential decay holds only when NO3 is removed (by excess NO),
  and says the overall 2 N2O5 -> 4 NO2 + O2 in a closed flask is far slower, with no number. P10.3 and
  P10.6 state the NO3 removal in the question. No forward pointer to 10.5 (none in the section at all).
- **N3 (NO2 dimerization):** not used. 2A -> products is treated with symbols only; all second-order
  numbers come from NO + O3 (`kinetics.NO_O3.k_298_iupac`, converted with N_A in the script).
- **N4 (carbon-14):** `nuclides.C-14.half_life` (5700 a, uncertainty 30 a); `kinetics.C14_decay` is not
  read. The Libby half-life is not mentioned; calibration gets one clause, without numbers.
- N1, N5-N8 do not touch this section.

## Chosen (illustrative) values, all stated as such in the text

Charcoal fraction 0.350 (Worked example), linen 0.780 and 2000 years (P10.1), bone collagen 0.300
(C10.2); 40 ppb each of NO and O3 at 298 K and 1 bar (text, figure 2, C10.1), 30 ppb O3 (P10.4), 4.0 ppb
NO (C10.1); blood ethanol 120 mg/dL (In practice), 80 (P10.5), 150 and 1.0 (C10.3); trough 20 percent
(P10.2); 2.00e-4 mol/L N2O5 and the times 0-20 s (P10.6). The air concentration p/(RT) uses 1 bar and
298 K. All concentration-time "data" (both figures, P10.6) are computed from the rate law and the
registry k without noise, and the captions and items say so.

## Notation

Used as the packet asks: [J], [J]0, nu_J, k_obs, N and N0 (single nuclide), t_{1/2}. Proposals for the
chapter batch (`spec/notation.md` section 9):
- Drug amount: I avoided a symbol (no c_p); the text speaks of "the fraction of the dose remaining" and
  the plasma concentration in words.
- Years: "years" in words in prose; in the Worked example and the P10.1, C10.2 solutions the unit
  symbol a (named once in each place, "a as the symbol for the year") so that k prints as a^-1.
- Delta t for a time interval (text and P10.2); no tau (10.3's). No n for a number of half-lives
  (n is amount of substance); written in words.

## Things I was unsure about

- **Figure 2 width.** `\figimage` sets every image to `\columnwidth`, so a `figure*` printed the 6.9 in
  three-panel figure at column width (tiny). I redrew it as three stacked panels at 3.25 in. If a
  full-width figure command is wanted later, it needs a change to `opchem-print.sty` (not mine to make).
- **Successive NO + O3 half-lives** print as 57, 114 and 228 s (twice and four times the printed 57 s);
  the extra figure follows from the exact factor 2, not from the precision of k (2 figures).
- **Ethanol:** "alcohol dehydrogenase ... saturated" comes from the registry entry's `_name`; the
  enzyme is named in words only (no mechanism; 11.2 owns enzymes).
- **Carbon-14 production** by cosmic rays from nitrogen, and the "ten half-lives" limit of the method
  (57,000 years, from the registry half-life), are stated without a registry source; they are standard
  physics, not history. Flag if the editor wants a source.
- "Two methyl radicals forming ethane" is named as a 2A -> products example in words, with no number.
- LaTeXML's math parser warns on [A]_0 (bracket groups) in several places; the MathML is still correct
  (msub of the bracketed group, invisible times before e^{-kt}; carbon-14 as mmultiscripts with a
  prescript 14).
- No historical image (the packet says none; the section tells no history).

## Registry values added

None.

## Progress at shutdown (2026-11-13, written 08:40 ET)

Done (all files saved in `sandboxes/s102`): section text, 7 practice items, 3 challenges, 10 solutions,
compute script with both figures and CSVs, this note. Print build of 07:31 (before the last edits):
veraPDF `PASS ... book_print.pdf ua2`, `tools/column_gaps.py --pages 175-181`: 0 columns over 10 percent.
Axe on the HTML of 07:33-08:01 (17 pages, 68 runs, FILTER from the brief): 4 violations, all
`empty-table-header` on Ch10.S2 (Table 10.1 header held only math), and a 320 px overflow on Ch10.Sx2
(the old Delta form of C10.1(a)). Both are fixed in the source since then (header now
"Half-life, t_{1/2}"; C10.1 rewritten without Delta, its math split at the relation sign), and
Figure 10.2 was redrawn as three stacked column-wide panels (a figure* printed at column width).

Running at the time of writing: the final print build (`build_print.ps1`, started 08:08, after deleting
a truncated `book_print.aux` left by a stopped build). Left to do if it is cut off: rerun
`build_print.ps1` (about 30 min while other sandboxes build), check veraPDF and `column_gaps.py` on the
section pages; rerun `build_html.ps1` and the axe audit (FILTER `/^(Ch10\.S2|Ch10|Ch10\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`)
to confirm 0 violations and no overflow; remove `html/axe.min.js` afterward.

Update 08:58 ET: the final HTML build (`build_html.ps1`, started 08:45 while five sandboxes were
building) ended with "Fatal:timeout:timedout Conversion timed out" (LaTeXML's conversion timeout under
load; the 07:33 build took 25 min and succeeded). `sandboxes/s102/html/` is therefore incomplete now
and `html/axe.min.js` from the earlier audit was removed with it. A restart must rerun
`build_html.ps1` (on a less loaded machine) and the axe audit. The final print build (third pass) is
still running; its veraPDF line will be added below if it finishes before shutdown.

Update 09:11 ET: the final print build finished: veraPDF
`PASS sandboxes\s102\book_print.pdf ua2`, no
undefined references in the build output. Not yet run on this final PDF: `tools/column_gaps.py` on the
section pages (about 175-181; 0 gaps on the 07:31 build) and a look at the redrawn Figure 10.2 in print.
Still open: HTML rebuild and axe audit (above).
Column gaps on the final PDF, pages 175-181 (09:13): 0 columns over 10 percent.

## Finishing run (2026-11-13, 10:48 ET)

After the 09:25 shutdown, a finishing agent deleted the stale `book_print.aux`, `.toc` and `.idx`
(no `.out` was present), reran `compute/ch10/ch10_02.py` (runs cleanly), `build_figures.ps1`,
`build_print.ps1` and the HTML build (a scratch copy of `build_html.ps1` with `latexmlc --timeout=2400`;
the print and HTML builds ran at the same time). Print: veraPDF
`PASS sandboxes\s102\book_print.pdf ua2`, no
undefined references in the log; Section 10.2 now starts on page 173, and `tools/column_gaps.py
--pages 173-181` reports 0 columns over 10 percent. HTML: "Conversion complete: 4 warnings" (the
math-parser warnings on bracket groups noted above), no unresolved references. Axe with
`tools/axe/audit_all.js` and the FILTER from the brief: 17 pages, 68 runs, 0 violations, no page wider
than 320 px; `html/axe.min.js` removed afterward. No source changes were needed. Not done: a visual
look at the redrawn Figure 10.2 in print.
