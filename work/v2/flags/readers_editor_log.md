# Cross-chapter readers: editor log of the reader flags (version 2)

Fix editor (Opus 5.5), 2026-11-22, worktree `OpenPChem_v2fix`, branch `v2-reader-fixes`. Flags:
`reader_00-09.json` (C1–C6), `reader_10-20.json` (C1–C8), `reader_21-27.json` (R1–R16); 30 in all. Flags that
would change `spec/` are deferred with exact proposed rows in `work/v2/questions/readers.md`; `spec/` is not
edited. Changes: `work/v2/changelog/readers.md`; letter entries: `work/v2/letter/readers.md`.

## Reader 0–9

| flag | decision | reason | change |
| --- | --- | --- | --- |
| C1 | accept | the integral first appears as an area in 0.2 (ch00_02.tex:372–376), as PC-152 already says in 2.2 | ch05_04.tex:169 `sec-ch01-speeds` → `sec-ch00-calculus` |
| C2 | accept | Figure 7.9 shows the liquid mixture, not a liquid–vapor critical point | ch07_04.tex:277–280: figure reference moved to "turns milky throughout (Figure 7.9)"; Section 1.4 stays with the liquid–vapor case |
| C3 | defer to OS | rule-file change; the cross-section part was already corrected (facdb1c); the size-parameter part ("Part I") is still wrong: the LJ σ is used in the practice of 0.2, 15.3 and 26.1 | none; exact σ row in the questions |
| C4 | defer to OS | rule-file change (z, z_B, γ, θ not listed); no two meanings meet in one section, so no text change | none; rows in the questions |
| C5 | defer to OS | formatting.md §10 allows "(Concept)" "only where it helps"; whether to make it uniform is a choice the rule leaves open | none; question in the questions file |
| C6 | accept | 0.3 treats ln(1+x) ≈ x and its relative error x/2 (ch00_03.tex:280–284); 1.3 treats only the geometric series | ch07_03.tex:147 `sec-ch01-real` → `sec-ch00-estimates` |

## Reader 10–20

| flag | decision | reason | change |
| --- | --- | --- | --- |
| C1 | accept, widened | D25 (formatting.md §7): four-digit numbers ungrouped. A scan of `compute/out` found four more grouped four-digit values outside 10–20 (s02-qe-2n, s11-e5-nmol, s62-vratio, s84-q-2n); same fix, no value changes | format strings in ch00_02.py, ch01_01.py, ch06_02.py, ch08_04.py, ch11_02.py, ch12_02.py, ch18_02.py: 4{,}096 → 4096, 2,073 → 2073, 1,600 → 1600, 1,024 → 1024, 2,000 → 2000, 9,500 → 9500, 7,623 → 7623 |
| C2 | accept in part | D24: 298.15 K only where the standard temperature is meant. Three sites only quote water "at 298.15 K"; the P12.x item on 37 °C and its solution compare two kelvin temperatures in a ratio (310.15/298.15), like line 345, and keep kelvin | ch12_02.tex:404, ch12_02_practice.tex:76, ch12_02_solutions.tex:151: `\SI{\val{s122-T25}}{\kelvin}` → `\SI{\val{s122-c25}}{\degreeCelsius}`; RT stays 2479 J/mol |
| C3 | accept | D24: k_BT "at 298.15 K" is room temperature, not a standard quantity | `s201-T` 298.15 → 298 (ch20_01.py); `s201-kT` stays 0.0257 eV |
| C4 | accept | D27 (formatting.md §6): plain step numbers in the second column | ch11_03.tex:114–116, 201–204: (k_1)…(k_4) → \text{(1)}…\text{(4)} |
| C5 | accept, widened | D23 comma after an introductory phrase ending in a symbol; the same pattern was also missed in ch13_01_solutions.tex:44 | "At $t=0$, the exponential …" (ch10_03.tex:72), "At $t=0$, the gas …" (ch10_05_practice.tex:98), "(a) At $t=0$, the wave …" (ch13_01_solutions.tex:44) |
| C6 | reject | historical years are typed throughout the book (36 sites, e.g. 1.2, 4.3, 7.3, 13.2), with their source in the registry's `history` section, which this entry has (statement names 1900); hard rule 1 covers data values | none |
| C7 | accept (as R12) | duplicate \term for one concept, two index headwords | see R12 |
| C8 | defer to OS | rule-file change (notation.md §4–§8); text consistent | none; rows in the questions |

## Reader 21–27

| flag | decision | reason | change |
| --- | --- | --- | --- |
| R1 | accept (error) | contradicts 27.1 after D46: each complex leaves at [k_BT/(2πm)]^½/δ; only the product with the count gives k_BT/h | ch27_02.tex:333–334: "In transition-state theory a heavier complex crosses the top more slowly, but proportionally more complexes sit there, so the mass cancels and the crossing contributes the same $k_\mathrm{B}T/h$ to every reaction (Section 27.1)." |
| R2 | accept | the 11.1 preview gave k_BT/h as a crossing rate per complex, and its inverse as the complex's lifetime, the reading 27.1 now corrects | ch11_01.tex:453–455: "it finds that the crossing of the top contributes the same universal factor, $k_\mathrm{B}T/h$, to every rate constant"; line 468: "suggests how briefly the activated complex lasts" → "is then the lifetime $1/k$ of the reactant" (the lifetime of Section 10.2 for $k=k_\mathrm{B}T/h$) |
| R3 | defer to OS (row); no text change | κ meets no other meaning in 15.2 or 27.2, so the rule holds; the notation row is incomplete. A parenthetical in 27.2 would be a defensive addition | none; κ row in the questions |
| R4 | accept | same words, two values (D_0 432.1 here, bond enthalpy 436.0 in 17.1) | ch24_01.tex:9: "Breaking the bond of a hydrogen molecule takes" → "The dissociation energy of a hydrogen molecule is" |
| R5 | accept | the new OS [061] entry printed its raw key and 2.6 instead of the 2.60 of 24.2 | `compute/make_data.py`: label "¹H NMR shift of the OH signal (in CDCl₃)"; registry `species.C2H5OH.h1_nmr_oh_sdbs`: `"printed": "2.60 …"` (the precision its `derive` states; value unchanged); `src/data.tex` regenerated |
| R6 | accept | PC-224 named the two character tables; the pass marked Table 21.4 and called it 21.3 | ch21_02.tex: `\tablerowheaders` in Tables 21.2 and 21.3; table numbers corrected in the readers changelog and letter (PC-224) |
| R7 | accept | no section uses or defines "Fermi pair" | ch22_05_solutions.tex:24: "the Fermi pair of Section 22.5" → "the pair of Raman bands of Section 22.5" |
| R8 | reject | 22.2 defines the term: "A polar molecule absorbs … in a series of lines, its rotational spectrum" (ch22_02.tex:14–15), and the item puts the gases in a microwave spectrometer | none |
| R9 | accept | 20.4 computed harmonic wavenumbers, and its misconception box says they are not the bands | ch22_05.tex:66: "the bands that Section 20.4 computed" → "the modes whose harmonic wavenumbers Section 20.4 computed" |
| R10 | accept, minimal | the two Θ_R of H₂ come from different constants (B̃_e here, B̃_0 in 25.3); naming the constant makes the difference traceable. No value changes | ch27_01.tex:355: $\tilde{B}$ → $\tilde{B}_\mathrm{e}$ |
| R11 | accept, widened | OS [089] (no unnumbered "the Worked example"); the same "the Example" pointer stands at four more sites | ch23_03.tex:357 `Example~\ref{ex-ch23-las-yield}`; ch04_03.tex:365 `Example~\ref{ex-ch04-car-plant}`; ch14_03.tex:451 `Example~\ref{ex-ch14-ope-two}`; ch26_03_solutions.tex:51, 91 `Example~\ref{ex-ch26-equ-iodine}` |
| R12 | accept | style_guide.md §6: a term is defined once; 13.2 has `\term{equipartition of energy}` | ch25_04.tex:129: `\term{equipartition theorem}` → "equipartition theorem\index{equipartition of energy}" |
| R13 | defer to OS | rule-file change (α, σ, Λ rows); text consistent | none; rows in the questions |
| R14 | accept | the Part V chapter stage of v1 never ran (process_diary.md, 2026-11-15 21:17); in v2 three cross-chapter readers read all chapters; "chapter readers read the chapters as a whole" is true of both | frontmatter_preface.tex:70–71 and frontmatter_instructors.tex:50: "a chapter reader and a chapter editor read each chapter as a whole" → "chapter readers read the chapters as a whole" |
| R15 | accept | the v2 briefs are in work/v2/prompts/ | frontmatter_instructors.tex:51: "… in \path{work/prompts/} and, for version 2, \path{work/v2/prompts/}." |
| R16 | accept | the copyright page prints only the reserved version DOI; no concept DOI | new OS [003] entry in `work/v2/letter/readers.md` (replaces the DOI sentences of the fmbm entry) |

## Counts

Reader 0–9: 3 accepted, 0 rejected, 3 deferred. Reader 10–20: 6 accepted (C2 in part; C7 merged into R12),
1 rejected, 1 deferred. Reader 21–27: 13 accepted, 1 rejected, 2 deferred (R3 with no text change). In all 22
accepted, 2 rejected, 6 deferred.

## Overflow pages of the full-book reflow check (coordinator, NEW-bm-8)

Four pages of the main HTML build were wider than 320 px (`work/v2/reflow_v2_full.txt`): Ch16.S1 (Example 16.1,
inline ΔE chain), Chx6.Sx13 (12.2 solution, x/x_rms chain), Chx6.Sx15 (14.2 and 14.3 solutions, ψ and ⟨x²⟩
chains), Chx6.Sx23 (22.2 solution, k_BT/(2hcB̃₀) chain). Fixed by splitting at equals signs; the ⟨x²⟩ integral,
which has no relation sign inside, is now a two-line `align*` (its continuation line "×∫…" gives LaTeXML a
not-parsed math warning, as the same pattern does in Eq. 27.2). Changelog rows NEW-bm-8.

## Checks

- Compute scripts of Chapters 0, 1, 4–8, 10–14, 18, 20–27 rerun, all exit 0; eight value files changed, all
  traced; no figure CSV changed.
- Short books in the worktree, outside references from the full build's `book_print.aux` (main, 09:55):
  `fixA` (Ch. 0, 1, 4–8; 205 pp.), `fixB` (10–14, 16, 18, 20; 229 pp.), `fixC` (21–27; 184 pp.), each with front and
  back matter. Print: veraPDF PDF/UA-2 PASS for all three, no undefined reference. HTML: axe-core 0 violations
  (316, 344 and 300 runs: every page at 320 and 1000 px, details closed and open); `tools/v2_reflow_check.py` on
  every page: 0 page-level overflow, 0 FAIL (Ch16.S1 and the solution pages of Chapters 12, 14 and 22 included).
  The sandboxes' `build_html.ps1` stops at `Copy-Item tryit\*.js` under `$ErrorActionPreference = 'Stop'`,
  because `book/tryit/` is not in git (it exists only in the main working copy, untracked); the remaining steps
  (fonts, registry files, `postprocess_html.py`) were run by hand. A fresh clone would stop the same way.
- `work/v2/regression/compare.py work/v2/regression/v1 book` with all changelogs: 2493 differences, 0 untraced.
