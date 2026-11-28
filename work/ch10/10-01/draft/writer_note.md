# Writer note: Section 10.1 Measuring how fast a reaction runs

Writer, 2026-11-13. Sandbox `sandboxes/s101`. Prompt `work/prompts/writer_common_v4.md`.

## Files

- `src/ch10_01.tex` (section), `src/ch10_01_practice.tex` (6 practice items, 3 challenges, new
  names: `\practicegroup`, `\practiceitem{prc-ch10-rat-…}`, `\challengeitem{chl-ch10-rat-…}`, as in
  `work/practice_challenges_conversion.md`), `src/ch10_01_solutions.tex`.
- `compute/ch10/ch10_01.py` writes `compute/out/ch10_01.tex` (all `s101-` keys) and
  `figures/ch10_01_tangent.{pdf,svg,csv}`, `figures/ch10_01_loglog.{pdf,svg,csv}`.
- `registry/data.json`: two values added (below). Nothing else outside the sandbox.

## Length

`tools/prose_stats.py`: 2,880 words of running prose (displays, figure captions and the table
removed; boxes included) against the target 3,200 (outline 4 pages × 800; range 2,560–3,840),
median sentence 21 words, 0 short paragraph openers, 0.3 colons per 1,000 words. I end about 10
percent below the target because every item of the outline's scope and of the packet's split is
covered, and the further material I could see (zero order, integrated forms, temperature,
mechanisms) belongs to 10.2–10.5. With the displays, captions and table the section fills about
3.7 printed pages in the first build (pp. 173–176). The median of 21 is above the voice file's 18;
the long sentences are mostly definitions with a "where" clause.

## Registry values added

Under `kinetics.OH_CH4` (sandbox registry, written with `tools/registry_json.py dump`; a diff
against a copy taken before shows only these two additions):

- `berg_2024_pressure`: 1000 hPa, flow-tube pressure, bath gas synthetic air. Source: Berg et al.,
  Atmos. Chem. Phys. 24, 13715–13731 (2024), Table 1, p. 13721 ("this work" row: air, 1000 hPa),
  and Sect. 2, p. 13720.
- `berg_2024_reference_temperature`: 294 K, the temperature of the measured k(294 K) in Table 1,
  p. 13721.

Both were taken from the conditions of the existing entries `berg_2024_arrhenius` and
`berg_2024_methane_mixing_ratio`, which the Chapter 10 numbers checker verified against the paper
(`work/ch10/flags_registry.json`, summary). I did not reopen the PDF; each entry says so in a
`note` field. The registry checker may want to confirm both against the page.

## Registry check findings (work/ch10/flags_registry.json)

N1–N6 and N8 concern keys this section does not use (N2O5, NO2 dimerization, carbon-14, Eigen
locators, the IUPAC OH + CH4 Arrhenius form, 99Mo). N5 concerns the Eigen source locator of
`flow_mixing_time_eigen`, which I use; the value is right, only the locator needs the fix, and the
text prints no locator. N7 (14 measurements at seven nominal temperatures) does not arise: the In
practice box describes one run at 294 K and no temperature series.

## Decisions and things I was unsure about

1. **Generated data, said so.** The tangent figure, Table 10.1 and the log–log figure are computed
   from v = k[NO]²[O2] with the IUPAC k (2.0 × 10⁻³⁸ cm⁶ molecule⁻² s⁻¹ = 7.3 × 10³ L² mol⁻² s⁻¹),
   no noise; the text says so twice (before the figure and before the table), each caption says
   "computed from the measured rate law", and the log–log paragraph says candidly why the points lie
   exactly on the lines. The curve uses the closed form for [NO]0 = 2[O2]0; the text does not show
   it (10.2 owns integration).
2. **Five runs, not "three or four".** The log–log figure needs three points per series; runs 1–3
   vary NO, runs 2, 4, 5 vary O2 (run 2 is shared). Run 3 is the mixture of Figure 10.1, so the
   table, the tangent figure and the pressure example use one mixture. Runs 3 and 5 have the same
   rate (doubling NO = quadrupling O2), which the text uses as a quick qualitative check.
3. **Rounding.** Rates in the table to three figures (computed data), so that the orders come out
   2.00 and 1.00 and k from run 2 is 7.25 × 10³, "in agreement with" the converted evaluated
   7.3 × 10³. RT is printed to four figures (2.478 kJ mol⁻¹) so that the pressures (14.9 kPa,
   575 Pa s⁻¹, 9.91 kPa) follow from the printed inputs and agree with the unrounded chain. Where a
   challenge multiplies by the two-figure k (C10.1, C10.3), the printed chain gives 62 and
   37 L mol⁻¹ s⁻¹ while the unrounded k (7253) gives 61 and 36; I followed the rule that printed
   results follow from printed inputs, and the script checks the printed chain against the
   unrounded one within 1–5 percent instead of to the last digit. P10.4 uses run 1 rather than
   run 4 because run 4 sits on a rounding boundary (287.45 vs 287.54 Pa s⁻¹).
4. **Temperature.** 298 K is read from the conditions of `k_298_iupac` ("298 K"), not typed; the
   IUPAC values are for 298 K, so the text writes 298 K, not 298.15 K.
5. **No names or dates of people.** Eigen and Porter are not named (no `history` entry). The one date,
   "by 1967" for nanosecond flash photolysis, comes from the key of the registry value
   (`flash_photolysis_time_resolution_porter.value["1967"]`); the script asserts the key exists.
   The Berg study is described as "a recent laboratory study", without names (no citations in the
   chapters).
6. **The OH decay.** The In practice box separates k_obs = k[CH4] = 9.5 s⁻¹ from the measured decay
   constant 12.0 s⁻¹ (with Berg's 2.5 s⁻¹ loss without methane, described in words, not as k0). It
   says the measured quantity is −(1/[OH]) d[OH]/dt, which needs no calibration of the fluorescence;
   it does not state the shape of the decay curve (10.2's).
7. **H2 + Br2 full rate law** is stated in words ("divided by a factor that grows with
   [HBr]/[Br2]") rather than displayed, to avoid introducing a second constant k′ that has no
   symbol in `spec/notation.md`; 10.5 displays and computes it.
8. **The one forward pointer** is the misconception's Section 10.5 (half order of H2 + Br2). There is
   also a pointer to challenge C10.1 (`\ref{chl-ch10-rat-air}`) in the text, which is the section's
   own material, not a later section.
9. **Chapter 0.** One "(Section 0.2 reviews derivatives)" in the first Math note, as the packet
   allows.
10. **Constant volume.** I added two sentences that the d[J]/dt form of the rate needs constant
    volume. 10.2–10.5 can rely on it.

## Notation used that is not yet in spec/notation.md (for the chapter batch)

As the packet prescribes for all five writers: [J] with upright species label; ν_J (J generic);
[J]0 and v0 for initial values; partial orders α, β; k_obs. Also, in the run-by-run formula for an
order, a second subscript numbering the run, v_{0,2}/v_{0,1} and [A]_{0,2}/[A]_{0,1} (defined where
it appears). The mole fractions of methane in the flow tube and of oxygen in air are written
y_CH4 and y_O2, the gas-phase mole fraction of notation.md §3 (atmospheric chemists write x for a
mixing ratio; the text calls it a mixing ratio in words).

## Requests

- A siunitx unit for "molecule" would let the molecule units go through `\si`; meanwhile they are
  in math mode (`\mathrm{cm^3\,molecule^{-1}\,s^{-1}}`), as the packet says.

## Builds and checks

- Figures rendered and looked at (labels moved off the curves in both; run 2 is drawn as circle
  and square because it belongs to both series, said in the caption).
- Print, first full build (`build_figures.ps1` + `build_print.ps1`, 2026-11-13 ~06:30–07:30):
  `PASS ...\sandboxes\s101\book_print.pdf ua2`; no undefined references. Section on pp. 173–176,
  P/C on p. 177, solutions pp. 206–207. Pages looked at; two loose lines (In practice, Example)
  rewritten after it.
- Second print build (07:55): PASS ua2, with "labels may have changed" (sources were edited
  during it). A third print build started about 08:00 was still running at 08:40.
- HTML (LaTeXML): "Status:conversion:1", only image-size warnings; the six `not_parsed` math
  warnings for `\ln[A]_0` were fixed by writing `\ln([\mathrm{A}]_0)`. Table cells right-align
  (checked in the browser); MathML reads `[`, `NO` (upright mi), `]`; the molecule unit reads
  "molecule cm−3".
- axe (`tools/axe/audit_all.js`, FILTER `/^(Ch10\.S1|Ch10|Ch10\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`,
  own tab): 17 pages, 68 runs, **0 violations**; but 3 pages were wider than 320 px (Ch10.S1 346 px,
  Ch10.Sx2 336 px, Chx1.Sx10 368 px), all from long inline math (the pressure products in the
  text and in the P10.4 solution, the acetyl chloride equation in P10.6) and the In practice
  display. Fixed in the source at 08:38 (products told in words, the equation split at the
  arrow, the display shortened); an HTML rebuild to confirm was started at 08:40.
- `tools/column_gaps.py`: not yet run on the final PDF.

## Progress at shutdown (2026-11-13, ~08:45)

Done: section, practice items and challenges, solutions, compute script, both figures (PDF,
SVG, CSV), registry additions, this note. All files saved in `sandboxes/s101` (src/ch10_01*.tex,
compute/ch10/ch10_01.py, compute/out/ch10_01.tex, figures/ch10_01_*). Print PDF/UA-2 passed
twice; axe 0 violations.

Left, if a restart continues: (1) confirm the last print build (started ~08:00) ends with PASS,
and if it did not finish, run `build_print.ps1` once more; (2) after the HTML rebuild of 08:40,
rerun the axe audit with the FILTER above and check that no page is wider than 320 px
(`html/axe.min.js` was copied in and must be removed afterward); (3) run
`python -I tools/column_gaps.py sandboxes/s101/book_print.pdf --pages 173-177` from ROOT.
Running at the time of writing: the third print build and the HTML rebuild, both in the sandbox.

Update 08:53: the 08:40 HTML rebuild failed with "Fatal:timeout:timedout Conversion timed out" in
`src/ch04_04.tex` line 325 (not this section's file; the machine was loaded with several
agents' builds), which left `sandboxes/s101/html` incomplete (index.html without a heading). A new
HTML build was started at 08:52; if it was killed at shutdown, the html folder is incomplete and
`build_html.ps1` must be rerun before any audit.

Update 09:10: the 08:52 HTML build also hit the LaTeXML timeout ("Fatal:timeout:timedout
Conversion timed out" in `src/ch07_04.tex` line 16, again not this section's file), so
`sandboxes/s101/html` is incomplete. Rerun `build_html.ps1` on an unloaded machine before the
audit; the 320 px fixes of 08:38 have not yet been confirmed in HTML.

Update 09:08: the third print build finished with `PASS ...\sandboxes\s101\book_print.pdf ua2`,
no undefined references, and it contains the final text (In practice display checked on p. 176).
Its log still says "Label(s) may have changed", because the sources were edited while it ran, so
one more `build_print.ps1` is needed for settled cross-references (not started: too close to
shutdown). `column_gaps.py --pages 173-177`: 0 columns with a gap over 10%. Still open: the HTML
build started 08:52 (check it finished with Status:conversion:1 and h1: 1 on every page), then the
axe audit with the 320 px check (copy `tools/axe/axe.min.js` into `html/` again; I removed it at
09:09 so that no copy is left behind), then remove it.

## Finishing run (2026-11-13, 10:15–11:50)

Finishing agent, no rewriting. Deleted the stale `book_print.aux`, `.toc` and `.idx` of the killed
build (there was no `.out`); `python -I compute\ch10\ch10_01.py` runs without error;
`build_figures.ps1` and `build_print.ps1`: `PASS ...\sandboxes\s101\book_print.pdf ua2`, no
undefined references, no "Label(s) may have changed". HTML with a copy of `build_html.ps1` whose
latexml has `--timeout=2400`: `Status:conversion:1`, "Conversion complete: No obvious problems",
h1: 1 on every page (23 min). axe (FILTER as above, own tab): 17 pages, 68 runs, 0 violations, but
Ch10.S1 was 336 px wide at 320 px, from the In practice display for [CH4]: its left column
(`[\mathrm{CH_4}]`) widened every continuation line. Fixed in `src/ch10_01.tex` (lines 381–384)
by moving `[\mathrm{CH_4}]=` into the single aligned column and indenting the continuation lines
that start with `=` by `\quad`; no text or number changed. Table 10.1 is also wider than the screen
at 320 px, but it scrolls inside its own focusable container and does not widen the page. After
rebuilding both: HTML `Status:conversion:1`; axe 17 pages, 68 runs, 0 violations, no page wider
than 320 px; print `PASS ... ua2`, section still on pp. 173–177, solutions on p. 206;
`column_gaps.py --pages 173-177` and `--pages 206-207`: 0 columns with a gap over 10%.
`html/axe.min.js` removed. Left open: one `Overfull \hbox (1.30704pt too wide)` from Table 10.1
(`src/ch10_01.tex` lines 241–252) in print, not changed because 1.3 pt is not visible.
