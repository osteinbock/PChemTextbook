# Editor log, Chapter 16 (chapter reader's flags)

Chapter editor, 2026-11-15. Flags: `work/ch16/flags_chapter.json` (27). Working copy:
`sandboxes/c16` (Chapters 0–16 merged; 17–20 stubs). Decisions follow the orchestrator's brief of
2026-11-15. Files changed: `src/ch16_opener.tex`, `src/ch16_01.tex`, `src/ch16_01_practice.tex`,
`src/ch16_01_solutions.tex`, `src/ch16_02.tex`, `src/ch16_02_practice.tex`,
`src/ch16_02_solutions.tex`, `src/ch16_03.tex`, `src/ch16_03_practice.tex`,
`src/ch16_03_solutions.tex`, `compute/ch16/ch16_01.py`, `compute/ch16/ch16_02.py`,
`compute/ch16/ch16_03.py` (and their outputs `compute/out/ch16_0N.tex`, `figures/ch16_0N_*.csv`).
No figure drawing changed, and no interactive element was added.

Counts: 17 accepted, 0 rejected, 4 deferred to the editor-in-chief (C5, C6, C9, C13; plus the
notation half of C11), 6 belong to other chapters and need no change here (C2, C3, C4, C8, C19,
C20).

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | 16.1's box labeled as a student's error what 15.1 stated, and did not say why the uncertainty argument fails on a ring | 16.1 misconception: the italic statement is now the extension of the box's zero-point energy to every confined particle, the ring included (not 15.1's statement); the reply says in two sentences that 15.1's uncertainty argument needs a position held between two ends, a ring has none, and the m_l = 0 state spreads evenly with no localization cost. The closing line (walls or a restoring force) matches the Chapter 15 editor's limit of 15.1 |
| C2 | other chapter (17.2) | the count belongs to 17.2 | none; checked that 17.2 final (`work/ch17/17-02/final`) cites 16.3's l − \|m_l\| for complex functions and l for real orbitals, which 16.3 states (line "In general $Y_l^{m_l}$ has $l-\|m_l\|$ angular nodes") |
| C3 | other chapter (17.2) | 17.2 final dropped its \term and cites 16.3 | none; 16.3 keeps `\term{angular node}` |
| C4 | other chapter (17.2) | 17.2 final keeps 16.3's ∓ convention ("We keep the signs of Section 16.3") | none; 16.3's Eq. eq-ch16-rot-ylm keeps ∓ |
| C5 | defer (EIC) | azimuth glyph for Part III is the editor-in-chief's call (notation batch) | none; Chapter 16 keeps `\varphi` (interim choice for Part III). 17.2 final still writes `\phi` |
| C6 | defer (EIC) | degree sign for angles is queue item 16 | none; 16.3 keeps \SI{54.7}{\degree} as printed |
| C7 | accept | undefined v (the vibrational quantum number of 15.3) used as a speed | 16.3: "because the momentum is always perpendicular to the radius, so that L = rp at every instant" |
| C8 | other chapter (17.3) | 17.3's vectors are being fixed by its editor | none |
| C9 | defer (EIC) | r_e against R_e is a Part III notation decision (notation batch, item 4) | none; Chapter 16 keeps r_e (15.3's form) |
| C10 | accept | Section 2.5 teaches first partial derivatives only | 16.3: second partial derivatives "of the kind taken in the Math note of Section 15.2 and in Derivation 16.1" |
| C11 | accept (words); defer (symbol) | the cone angle of 16.2 and the polar angle of 16.3 meet in one paragraph | 16.3, vector-model paragraph: "Notice that the angle of the vector model gives the direction of L, while θ here gives the position of the particle, so a small cone angle goes with a density near θ = π/2." A subscript for the cone angle stays in the notation batch |
| C12 | accept | opener fields were stubs | `ch16_opener.tex`: Why it matters (63 words; the CO line at \val{s163-ip-nu} GHz, the ring model's \val{s161-lam} nm, the s, p, d shapes); Before you start (59 words, eleven prerequisites by \ref, in Chapter 12's form) |
| C13 | defer (EIC) | schematics need a human review (figures §4) | none; Figures 16.3 (cross product, `figures/src/ch16_02_cross.tex`) and 16.5 (spherical polar coordinates, `figures/src/ch16_03_coords.tex`) await the editor-in-chief's review; nothing found wrong in their alt text or captions |
| C14 | accept | the quantum number was mₗ (U+2097) in Figure 16.4's long description, "m sub l" in 16.6's, m_l (read "m underscore l") in the CSV headers | "m sub l" in words in every long description and data table: `ch16_02.py` (long description, CSV header, also "L sub z"), `ch16_01.py` and `ch16_03.py` (CSV headers) |
| C15 | accept | the two ħ chains carried different extra precision | both chains now use ħ = 1.0546 × 10⁻³⁴ J s (five figures). The reason is said once, in 16.1's Quick example; 16.3's Worked example cites it in a clause and prints I to five figures (2.6425 × 10⁻⁴⁷ kg m², justified by its six-figure μ and seven-figure r_e²), so that the printed chain gives the four-figure step 4.209 × 10⁻²² J (unchanged). prc-ch16-rot-electron prints m_e = 9.109 × 10⁻³¹ kg as 16.1 and 16.2 do (answers unchanged). The N2 solution's six-figure values already say why |
| C16 | accept | 16.3 repeated 16.1's no-zero-point argument in new words | 16.3: one clause, "so that, as on the ring of Section 16.1, there is no zero-point energy"; the box contrast is cut |
| C17 | accept | 16.3's classical-limit paragraph repeated 16.1's argument | paragraph cut; one sentence after the rotor steps cites 16.1 and gives the repeat a new job, pointing to the challenge that finds how far up the ladder room temperature carries CO and HCl (chl-ch16-rot-classical) |
| C18 | accept | the point of the lead was made again with a narrower scope | 16.3: "They are also the angular shapes of any electron whose potential energy depends only on its distance from a center." |
| C19 | other chapter (17.2) | 17.2's re-teaching is its editor's | none |
| C20 | other chapters (17.1, 17.3, 20.2) | citations into Chapter 16 from later chapters | none; 16.1's lines on the splitting (repulsion and the hexagon) unchanged |
| C21 | accept | prc-ch16-rin-thirty and chl-ch16-rin-fourn (c) repeated 15.1's setups | prc-ch16-rin-thirty gives the integral (citing 15.1) and asks only for the ring's new comparison, standing against running wave, with the reason from the densities; the "(Math skill)" label dropped. chl-ch16-rin-fourn (c) now finds λ = λ₀N/2 with 15.1's λ₀ (chl-ch15-box-series) and compares the ring with a long chain (about half the wavelength); solutions rewritten from the same \val keys |
| C22 | accept | the N2 item reused 15.3's framing, the DCl Your turn recomputed 15.3's reduced mass | prc-ch16-rot-nitrogen opens from 15.3's vibrational result (prc-ch15-osc-nitrogen) and asks for the contrast; the solution adds one sentence. The DCl Your turn gives μ = 1.9044 u (15.3's value, prc-ch15-osc-isotope) and asks only for the step; `s163-yt-muu` to five figures |
| C23 | accept | 16.1 cited 14.2's single-valuedness as if it were the reason | 16.1: one sentence, the continuity of ψ and its slope (14.2) is on the ring a condition on ψ itself, not only on its density |
| C24 | accept | L̂_z on e^{im_lφ} appeared three times | chl-ch16-ang-phi (b) now asks why the ring could use an ordinary derivative; prc-ch16-rot-lz (a) asks why the θ factor plays no part; solutions adjusted |
| C25 | accept | 16.2 introduced vectors as if new | 16.2: "a vector, which the Math note of Section 14.4 used as a list of components. As there, we write vectors in bold italic type" |
| C26 | accept | the item gave a π electron a classical orbit | prc-ch16-ang-circle now says first that it uses a classical model, not the quantum picture of a π electron |
| C27 | accept | torque used in 16.1 and 16.2 but never \term'd | `\term{torque}` in 16.1 where it is defined |

## Checks after editing

- Compute scripts `ch16_01.py`, `ch16_02.py`, `ch16_03.py` rerun: all assertions pass.
- `tools/si_comma_check.py sandboxes/c16`: 0 hits.
- `tools/prose_stats.py`: 16.1 0 short openers, 0.3 colons per 1k; 16.2 0, 1.4; 16.3 1 (unchanged), 1.3.
- `build_figures.ps1`: all figures built (ch16_02_cross 17, ch16_03_coords 19 text elements).
- `build_print.ps1`: three LuaLaTeX passes; veraPDF `PASS sandboxes\c16\book_print.pdf ua2`.
  The references to Practice items and Challenges of Chapters 13–16 (old and new ones, such as
  chl-ch15-box-series and prc-ch15-osc-isotope) are undefined in this sandbox, as for every Part III
  chapter here, because the Part III practice sets are not built in it; they resolve when merged.
- `tools/column_gaps.py`, pages 302–314 (Chapter 16): 0 columns with a gap over 10 percent.
- HTML (LaTeXML, timeout 2400 s): "Conversion complete: No obvious problems". axe-core over
  Ch16, Ch16.S1–S3, the summary and practice pages, solutions and index (31 pages, 124 runs at
  320 px and 1000 px, details closed and open): 0 violations; horizontal overflow at 320 px only
  on Chx1.html (front matter, known).
- C13: Figure 16.3 looked at in the HTML edition; nothing found wrong. Figures 16.3 and 16.5 still
  need the editor-in-chief's review.
