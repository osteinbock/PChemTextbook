# Writer note: Section 0.1 Units, constants and the size of things

Writer, sandbox `sandboxes/s01`, 2026-11-13. Prompt: `work/prompts/writer_common_v4.md`; packet
`work/ch00/00-01/packet.md`. Registry notes `work/ch00/registry_values.md` and the final numbers check
`work/ch00/flags_registry.json` read in full before any number was fixed.

## Files

- `sandboxes/s01/src/ch00_01.tex` (section), `src/ch00_01_practice.tex` (six Practice items, two
  Challenges), `src/ch00_01_solutions.tex` (eight full solutions).
- `sandboxes/s01/compute/ch00/ch00_01.py` writes `compute/out/ch00_01.tex` (all `\val{s01-...}`) and
  `figures/ch00_01_energies.{pdf,svg,csv}`.
- Not edited: `src/ch00.tex`, the opener stub, the 0.2 and 0.3 placeholders, style files, build scripts.
  `src/ch00.tex` and `src/solutions.tex` already input the 0.1 practice and solutions files.

## Length

Body text 2,864 words by `tools/prose_stats.py`, boxes included, practice items and solutions
excluded (median sentence 20 words; one short paragraph opener, the "Your turn" line of the Worked
example; 0.3 colons per 1,000 words), against the target 3,200 (band 2,560–3,840). It ends about 11 percent below the target because the
outline's scope is covered: the four refresher techniques the packet lists (powers of ten, converting by
multiplying by one, units in headings and axis labels with the logarithm rule, checking units), the 2019
SI with its history, and the RT comparison. Padding the history or repeating the conversions would have
said the same thing twice. Four boxes (Quick example, In practice, Common misconception, Worked example),
no two alike in a row; one figure, two tables.

## Choices and things to check

- **Bond lengths.** Only ethane (C–C 153.6 pm in the text and Table 0.1, C–H 109.1 pm in P0.1), the two
  values confirmed on the archived CCCBDB page. H2, H2O and benzene lengths are not used.
- **Enthalpy precision (editor-in-chief, 2026-11-13).** Formation and reaction enthalpies print to
  0.1 kJ mol⁻¹: ΔfH°(H, g) as 218.0 in the Worked example (was 217.998), methane 890.7, glucose 2805.0.
  D(H–H) = 2 × 218.0 = 436.0 is unchanged.
- **Practice set (editor-in-chief, 2026-11-13: 4–6 Practice items, 1–2 Challenges).** Added P0.5 (how
  long a banana's energy lasts a jogger at 700 W), P0.6 (units decide between hc/(N_A λ) and N_A hν) and
  C0.2 (a day of resting heat output at 80.0 W against the reference intake, and the mass of glucose that
  supplies it, ΔcH° from the registry). Contexts: lab and lasers (P0.1, P0.3), biology and nutrition
  (P0.2, P0.5, C0.2), metrology (C0.1), units checks (P0.4, P0.6).
- **Bond enthalpies** from atomization at 298.15 K: D(H–H) = 2ΔfH°(H, g) = 436.0 kJ mol⁻¹; mean O–H of
  water = [2ΔfH°(H) + ΔfH°(O) − ΔfH°(H2O, g)]/2 = 463.5 kJ mol⁻¹. The water-dimer value is D0 (13.2 kJ
  mol⁻¹, from the abstract). The figure puts a D0, two bond enthalpies, two photon energies and a
  combustion enthalpy on one axis; the caption says how each was obtained. Comparisons are at the level
  of "a few RT" against "about two hundred RT", which the difference between D0 and a bond enthalpy does
  not touch.
- **Photon energies** at 380 and 700 nm are given to three figures (171 and 315 kJ mol⁻¹), since 380 and
  700 count as three significant figures (formatting.md §7); the registry's derive line prints 170.9 and
  314.8. The Worked example computes N_A hc from the constants rounded to four figures (0.1196 J m mol⁻¹)
  and every later step from printed values; P0.3 reuses that printed N_A hc.
- **Ratios to RT** use the printed RT = 2.479 kJ mol⁻¹ and are printed to three figures everywhere (text,
  figure labels, CSV, long description), so the figure and the text agree (5.32, 69.0, 127, 176, 187, 359).
- **Years and dates** (1889, 1960, 1971, 1983, 1989–1991, 2018, May 20, 2019, the 26th CGPM) come through
  `\val`; the script asserts each one appears in the registry's history entry. "May 20, 2019" is the
  source's "20 May 2019" in US form.
- **Exact constants** are printed with all their digits (Table 0.2) via strings from the registry, never
  through `sig()`. N_A in math mode uses separate mantissa and exponent keys. Large integers go to `\SI`
  or `\num` as plain digits; 86,400 in prose is a comma-grouped `\val` outside siunitx.
- **kcal** is written in math mode (`$488\ \mathrm{kcal}$`), because siunitx has no calorie unit macro and
  I did not add one to the style files.
- **Chosen inputs** (not registry data, decided in the script): 2.00 bar in the misconception; 1000 K for
  RT at a higher temperature; 4.00 g glucose tablet (P0.2); 532 nm green light (P0.3); 25.0 kJ mol⁻¹ and
  the entry 3.000 under 1000 K/T (P0.4); 700 W for the jogger (P0.5); a balance reading to 0.1 mg with a
  100.0 g load (C0.1); 80.0 W resting heat output (C0.2).
- **The femtosecond flash** is in words ("laser flashes of some tens of femtoseconds"), as the source
  states it; the light path in 100 fs is computed from c (30.0 µm), not the release's rounded 0.03 mm.
- **Forward pointers: none.** No reference to Chapters 1–9 or to 0.2/0.3. The ΔrG = ΔrH − TΔrS example
  in "Checking the units of a result" uses the general-chemistry relation as a units example only.
- **Overlap with 1.1** avoided: no bar/atm/Torr conversions, no liter-bar, no Celsius; R = k_B N_A is
  stated in one clause (twice: once with the mole, once with the per-molecule/per-mole sentence; the
  second is the packet's "k_B against R" sentence). Pa appears only in the misconception and the
  significant-figures and heading examples, which the packet asks for.
- **"Notice that"** once (the kJ/J slip, as the packet suggests); "hence" none in the final text;
  "accordingly" once; "therefore" twice.
- **Large numbers in HTML.** siunitx-grouped integers inside math render in LaTeXML's MathML as
  "9, 192, 631, 770" (a space after each comma). So 9,192,631,770, 299,792,458, 200,000 and 86,400 are
  printed as comma-grouped `\val`s outside math (as Section 1.1 does), including in Table 0.2.
- **Reflow at 320 px.** The first HTML build overflowed on Ch0.S1 (Table 0.2 by 9 px; the align*
  displays) and on the Chapter 0 solutions page (two long inline products). Fixed by setting Table 0.2 in
  two columns (symbol beside the name), one factor per line in every align*, and splitting inline math
  at relation and product signs.
- **Historical image: none added.** The packet's optional candidate is a photograph of a national copy
  of the kilogram (for example NIST's K20). I did not verify a license on a file page, so I propose it
  here instead: if the editor wants one, a NIST photograph of K20 (US government work, likely public
  domain) would fit next to the paragraph on the prototype's drift; the license must be read on the file
  page first (figures_and_accessibility.md §1a).

## Notation to collect for the Chapter 0 batch (not in notation.md)

- Δν_Cs (`\Delta\nu_\mathrm{Cs}`) and K_cd (`K_\mathrm{cd}`), used only in Table 0.2 and the paragraphs
  that list the seven constants. The Boltzmann constant is written k_B in the table too.
- E_m for the energy of a mole of photons (molar subscript m, as notation.md §1 allows), E for an energy
  per photon; D(H–H) for a bond enthalpy (used in the Worked example only; notation.md has no symbol for
  bond enthalpy; please confirm or name one); p* for the vapor pressure in the axis-label example (as
  Sections 6.3 and 8.2 use it); M for molar mass (P0.2 says "molar mass" in words only).

## Registry

No values added. Every value comes from existing keys (list in the script's docstring).

## Builds

- Print (earlier full build, before the reflow fixes and the added practice items): veraPDF
  `PASS ... book_print.pdf ua2`; section 0.1 on printed pages 2–5, no visible column gaps by eye.
- HTML axe audit (FILTER `/^(Ch0\.S1|Ch0|Ch0\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, 17 pages, 68 runs at
  320 and 1000 px, details closed and open), on the build with the reflow fixes but before P0.5, P0.6
  and C0.2 were added: 0 violations, no page wider than 320 px. (The first audit had 0 violations but
  two pages overflowing at 320 px, fixed as described above.)

## Progress at shutdown (2026-11-13, written 08:40 ET)

- **Done and saved in `sandboxes/s01`:** `src/ch00_01.tex`, `src/ch00_01_practice.tex`,
  `src/ch00_01_solutions.tex`, `compute/ch00/ch00_01.py` (run; `compute/out/ch00_01.tex` and
  `figures/ch00_01_energies.{pdf,svg,csv}` current). Both editor-in-chief decisions of 2026-11-13 are in
  (six Practice items and two Challenges; enthalpies to 0.1 kJ/mol).
- **Running at the time of writing:** a final print build (`build_print.ps1`, started about 08:10, slow
  because about ten builds share the machine) and a final HTML build (`build_html.ps1`, started about
  08:33), both from the current sources. The HTML build ended at about 08:47 with LaTeXML's
  "Fatal:timeout:timedout Conversion timed out" (machine overloaded; not a source error as far as I can
  tell, since the previous build of nearly the same source converted cleanly), so `html/` is not current.
  A second HTML build (started 08:42) also hit the LaTeXML timeout at about 09:00 ("1 fatal error"; it
  left a partial `html/`, with P0.5 visible on Ch0.Sx2.html, which is not a valid build). The print
  build started at 08:10 was still running at 09:06 (third LuaLaTeX pass or veraPDF); no result yet.
  `html/axe.min.js` was removed at 09:12; copy it in again for the next audit. The final print build (current
  sources, including P0.5, P0.6 and C0.2) finished at about 09:20: veraPDF
  `PASS ... sandboxes\s01\book_print.pdf ua2`. Still left: column_gaps.py on it, and a full HTML build
  with an axe audit.
- **Left to do on restart:** if either build was killed, delete `book_print.aux` and `book_print.toc`
  (a killed LuaLaTeX run leaves a truncated .aux that stops the next run), rerun both builds, then
  (1) check the veraPDF line, (2) run `python -I tools/column_gaps.py sandboxes/s01/book_print.pdf
  --pages 2-5` (and the practice and solutions pages), (3) rerun the axe audit with the FILTER above and
  remove `html/axe.min.js`, (4) look at the new items P0.5, P0.6, C0.2 and their solutions in both
  editions.

## Finishing run (2026-11-13, 13:20 to 14:15 ET)

The book's current `opchem-print.sty`, `opchemhtml.sty.ltxml` and `opchem.css` were copied into the
sandbox, and the stale `book_print.aux`, `.toc` and `.idx` from the killed build were deleted.
`compute/ch00/ch00_01.py` runs cleanly; `build_figures.ps1` finished. Print build (about 44 min
on the shared machine): veraPDF `PASS ... sandboxes\s01\book_print.pdf ua2`, no undefined
references; one `Overfull \hbox (2.01204pt too wide)` from the SI prefix table
(`ch00_01.tex` lines 60–76), left as is. `column_gaps.py --pages 2-5`: 0 columns with a gap over
10% (the solutions are back matter, which the script does not check). HTML build with LaTeXML
`--timeout=2400` (from a scratch copy of `build_html.ps1`): "Conversion complete: 1 warning",
in 29 min. The warning is a math-parse failure in `ch00_01_solutions.tex` line 84 (C0.2(c)), where
the formula starts with an operator: `\val{s01-c2-kJ}~kJ${}/(\SI{...}{\kilo\joule\per\mole})=\SI{...}{\mole}$`.
It renders as plain unparsed MathML and passes axe; moving "6910 kJ" inside the math as
`\SI{\val{s01-c2-kJ}}{\kilo\joule}` would let it parse. Not changed, to avoid two more long
rebuilds; open for the editor. All six Practice items and both Challenges, with their solutions,
are in the HTML (Ch0.Sx2.html, Chx1.Sx1.html). axe audit with the section's FILTER: 17 pages,
68 runs, 0 violations, no page wider than 320 px. `html/axe.min.js` removed afterward. No source
files were changed.
