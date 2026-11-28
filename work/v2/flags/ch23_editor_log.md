# Chapter 23, version 2: editor log (fix step)

Chapter lead, 2026-11-22. Flags of `ch23_science.json`, `ch23_numbers.json`, `ch23_style.json` and `ch23_build.json`.

| flag | decision | reason | what changed |
| --- | --- | --- | --- |
| S1 | accept | "the same minimum" can be read as the same energy | concept solution (23.1): "only when the two curves have their minima at nearly the same bond length and nearly the same shape" |
| N1 | accept | 1.1 × the printed 5.58 nm gives 6.14, not the printed 6.13 | C23.6(b) solution shows the unrounded r with one guard digit: "0.9 and 1.1 times the unrounded 5.577 nm give 5.02 and 6.13 nm" (new key `s232-c3-r4`) |
| N2 | accept | alt text of Fig. 23.7 kept the claim PC-322 corrected (same as ST3) | `s233-fig2-alt`: "… while the lower one stays below a hundredth of it." |
| N3 | accept | the printed 25 °C was typed, not derived | `s232-kd-tc` from `T25 − 273.15`, with an assertion |
| N4 | accept | the diagnostic print still showed the 7 Å sum | prints `fcB_bound.sum()` |
| ST1 | accept | 17 introductory phrases of four or more words, or ending in math or a number, still lacked the comma | commas added at all 17 sites (ch23_01.tex:45, 288, 308, 344, 363; ch23_01_practice.tex:49; ch23_01_solutions.tex:98, 145; ch23_02.tex:57, 353; ch23_02_solutions.tex:16, 86; ch23_03.tex:31, 65, 127, 174; ch23_03_solutions.tex:129, v1 lines) |
| ST2 | accept | new text broke D23 | "At the old bond length, the upper curve …" |
| ST3 | accept | as N2 | as N2 |
| ST4 | accept | "threshold" no longer appears in the chapter | letter PC-190 and changelog pass 18 reworded |
| ST5 | accept | recounted: 20 pointers dropped in 23.1 | letter OS [128] and changelog pass 16 |
| ST6 | accept | the Figure 23.1 half of PC-350 and OS [126] (D20) had no letter entry; the Fig. 22.2 alt text is already done in `sandboxes/v2c22` | letter entry added; "Needed elsewhere" line dropped |
| ST7 | accept | the letter dropped the text's hedge | "which probably speed both crossings" |
| ST8 | accept | two insertions between subject and verb; OS asked for no disruption | formula moved to the next sentence: "Its flash lamp lifts the chromium ions of Al₂O₃:Cr³⁺, aluminum oxide doped with chromium(III), from the ground level …" |
| ST9 | accept | caption phrase hard to parse | "The band of Figure 22.x, measured in hexane, now as the molar absorption coefficient ε against wavelength, scaled to the value of ε at the maximum, 451.0 nm;" |
| ST10 | accept | the PC-019 insertion made a 50-word sentence | C23.7: "In a three-level laser (Figure 23.6a), levels 0 and 1 have equal degeneracy. The pump moves …" |
| ST11 | reject | a conceptual item may test the section's central result in the student's own words; it asks for the reason (the lower laser level), which C23.7(d) asks for only after a calculation | none |
| ST12 | accept | "as its end" reads oddly | "the Franck–Condon factors again favor ending on an upper vibrational level of S₀" |
| ST13 | accept | the long description said "starts at 1" twice | "In both, the excess of the ratio over 1 is proportional to the quencher concentration; …" |
| ST14 | accept | the comparison had no reference | caption: "… a population 100 times smaller than the upper level's" |
| B1 | defer (book level) | the 2 px gap before the step labels comes from LaTeXML's rendering of the align column pair; Section 10.5 has the same, so it is a CSS rule for `opchem.css` or `postprocess_html.py`, which a chapter lead may not edit | none; listed under "Needed elsewhere" in the changelog |
| B2 | reject | a loose line (badness 4556) in print; every line break moves when the merged book is built with the new style files, and the final layout check (book-wide pass 21) owns such lines | none |

Build status after the fix step (build checker's rebuild of both editions, 01:41–02:10): print 60 pages, no undefined
references, veraPDF PDF/UA-2 PASS, 0 column gaps; HTML 0 axe violations in 120 runs (30 pages, 320 and 1000 px,
details closed and open), no page wider than 320 px; `tools/v2_reflow_check.py`: 2 FAIL, both at Eq. 23.9
(`eq-ch23-las-yield`, the \text in the quantum-yield fraction), identical in the v1 build and assigned to the book-wide
pass (`work/v2/infra_log.md` item 10); compare.py 52 differences, 0 untraced.
