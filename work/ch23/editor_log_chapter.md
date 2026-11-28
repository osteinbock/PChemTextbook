# Chapter 23 editor log (chapter reader's flags)

Chapter editor, 2026-11-15. Working copy `sandboxes/k23` (short book of Part IV). Flags from
`work/ch23/flags_chapter.json`; decisions follow the orchestrator's brief
(`work/prompts/part4_checks/ch23_editor.md`).

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The opener still printed the stub fields | `src/ch23_opener.tex`: "Why it matters" (66 words: beta-carotene at `s231-car-lam`, GFP at `s232-gfp-labs` glowing `s232-gfp-tau` later, ruby at `s233-ruby-nm` in `s233-ruby-year`; the outline's idea in one sentence); "Before you start" (67 words) as nine `\ref`s to 18.4, 19.3, 19.1, 15.3, 20.2, 21.3, 22.1, 10.2, 10.5 |
| C2 | accept | Benzene printed 255 nm in Table 23.1, 254.8 nm in 16.1, 20.2, 22.1 | `ch23_01.py`: `s231-tab-bz-lam` to four figures (254.8); the column is now an `S[table-format=3.1]` column, so print aligns the decimals |
| C3 | accept | beta-carotene printed 451 nm in the table, 451.0 nm in the text and in 15.1, 20.2, 22.1 | `s231-tab-car-lam` to four figures (451.0); same column change |
| C4 | accept | The entry presented the broad band as new, though 22.1 plots it and makes the allowed-against-forbidden point | Entry: one clause citing the band that Section 22.1 used to measure a concentration (`fig-ch22-lig-absorbance`); Figure 23.1 kept. Chromophore paragraph: one clause that band strengths follow the transition dipoles rather than the wavelengths, as 22.1 found for beta-carotene and benzene |
| C5 | accept | 23.2 repeated 23.1's reason for the spin rule and the mercury explanation | 23.2's intersystem-crossing passage shortened to a clause citing 23.1 (`sec-ch23-transitions`); 23.2's own point (radiationless coupling also acts on the charges) kept |
| C6 | accept | Ruby's red line changes multiplicity, so "fluorescence" contradicts 23.2's definition | 23.3 entry: "ordinary fluorescence" to "ordinary red glow" (optional clause on the metastable level not added) |
| C7 | accept | The text reads the spectra to +/-1 nm, yet one peak printed 396.5 nm | `ch23_02.py`: `s232-an-e1` to the nearest nm (397); the emission spacing, computed from the printed peaks, is now 1480 cm-1 (was 1450; the reader's "unaffected" was not right), still alike with 1490 within the reading; the old equality assert replaced by a check that the two spacings agree within 100 cm-1 |
| C8 | accept | 23.3 wrote the path length l and used L for the mirror spacing; 22.1's law uses L | Example: `A=\varepsilon[\mathrm{O_3}]L`, path length introduced as `L`; bleaching solution: `A_0=\varepsilon[\text{rhodopsin}]L`. The mirror spacing is now in words ("the distance between the mirrors in place of the length of the string"), which also removes the integer `n` that met `n_ph` and `n(...)` in the section |
| C9 | accept | `q` (photon flux), `K` (rate parameter) and `k'` collide with book symbols | Bleaching solution: the flux written `P\lambda/N_\mathrm{A}hc`, the rate parameter as the first-order rate constant `k`; O-atom solution: `k'` to `k_\mathrm{obs}` with `Eq.~\ref{eq-ch10-rat-pseudo}`. The column item's local `x` (it met the bleaching `x`) replaced by words. The 23.1 Challenge symbols s, a, d stay local (batch, below) |
| C10 | accept | One wavelength printed as 253.65 and 253.7 nm in one section | In practice box and `prc-ch23-las-column` print `s233-hg-air` (253.65 nm); the box says once that it is the mercury line of the Example; `s233-hg-kJ` now from 253.65 nm (472 kJ/mol, was 471) |
| C11 | accept | m_u at five figures and reduced masses at seven carried nothing | `ch23_01.py`: `s231-ex-mu-unit` 1.661, `s231-ex-{n,i,na}-mu-u` 7.002, 63.45, 7.002 u, `s231-p-o-mu-u` 7.997 u; nuclide masses kept as stored (the example gives them as data); downstream values unchanged |
| C12 | accept | 1.240e-4 eV cm against 1239.8 eV nm in the same section | `s232-hc-evcm` to five figures (1.2398), as 19.3; `s232-p1-ev` unchanged (0.18) |
| C13 | accept, superseded | The item it concerned is replaced under C15 | The new item prints its energies to three figures, the figures of its whole-nm wavelengths; no 2.74 or 2.743 remains |
| C14 | accept | Units half in text mode | `\val{...}~$\mathrm{cm^{-1}}$` in 23.2's Stokes paragraph and the fluorescein solution (the val stays outside `\SI`: thousands comma) |
| C15 | accept | `prc-ch23-ele-energy` and `prc-ch23-las-pulse` practiced photon arithmetic only | `prc-ch23-ele-energy` replaced by an azobenzene item: the photon energies of its two bands in Table 23.1 and their difference, read as the height of n above pi (rough, said so). `prc-ch23-las-pulse` gains part (b), the pump's energy bookkeeping: through ruby's band near 560 nm (23.1's registry entry, recomputed in `ch23_03.py`) a laser photon carries at most 0.81 of a pump photon's energy, so a 1.00 J pulse needs at least 1.2 J of absorbed pump light |
| C16 | accept | Part (b) ran the NATA Practice item backward | `chl-ch23-flu-steady` (b) uses native spectrin's slope (`s232-p4-ksv`); `s232-c1-q` 0.68 mol/L (two figures, as the slope) |
| C17 | accept | The warning named the entropy, which Part IV does not use; the italic S beside the labels is the total spin | "not the total spin S of Sections 18.4 and 23.1 or the temperature T" |
| C18 | reject (no change) | Both `\newline Answer:` and `\par Answer:` build; the converter will accept both | none |
| C19 | checked, no change | In the short-book print build the 23.3 misconception box sits whole in one column (printed page 40), with no break | none |

**Notation.** The batch `work/ch23/notation_proposals_ch23.md` goes to the editor-in-chief unchanged in
substance; its three "not recommended" rows (*l*/*L*, *q*/*K*, *k*′) are resolved in the text as above,
and the cavity integer *n* no longer prints. Inside each section every symbol now has one meaning; the
local symbols of single Challenges (23.1: *s*, *a*, *d*, and the exponent *q* in the solution of
`chl-ch23-ele-gauss`; 23.3: *x* in `chl-ch23-las-bleach`) remain for the editor-in-chief to accept or
rename.

**Deferred to the editor-in-chief.** The notation batch, including whether capital Greek quantum
numbers (Λ) print upright and whether the local Challenge symbols above may stay.

**Build (one round, no fix-up needed).** Chapter 23 scripts rerun without errors;
`build_figures.ps1`, `build_print.ps1` and `build_html.ps1` from `sandboxes/k23`. veraPDF: PASS
`book_print.pdf` ua2. `tools/column_gaps.py` on Chapter 23 (PDF pages 43–53): 0 columns with a gap over
10%. Headless axe: 53 pages, 212 runs, 0 violations; one page wider than 320 px, `Ch22.S4.html`
(Section 22.4, not Chapter 23). `tools/si_comma_check.py sandboxes/k23`: 0 hits in siunitx, 1 in plain
math, in `src/ch01_01_solutions.tex` line 38 (`s11-e5-nmol`, Chapter 1, outside this sandbox's built
chapters and outside my files); none in Chapter 23. Table 23.1's wavelength column renders aligned
on the decimal (451.0, 254.8 among whole numbers).
