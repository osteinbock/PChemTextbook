# Writer note: Section 2.5 How internal energy and enthalpy depend on conditions

Writer draft, sprint wave 1, November 11, 2026. Sandbox `sandboxes/s25`.

## Files

- `src/ch02_05.tex`, `src/ch02_05_exercises.tex` (6 exercises, 2 problems), `src/ch02_05_solutions.tex`
- `compute/ch02/ch02_05.py` writes `compute/out/ch02_05.tex` (all `s25-` keys)
- `figures/src/ch02_05_throttle.tex` (TikZ schematic) and `figures/ch02_05_throttle.{pdf,svg}`

## What the section contains

Lead (sealed water bottle, nitrogen and helium through a valve); U(T, V) with partial derivatives,
the total differential and the internal pressure; exact and inexact differentials (đq, đw);
α and κ_T with the ideal-gas limits and a table for the ideal gas, water and benzene;
(∂p/∂T)_V = α/κ_T from dV = 0 (cyclic rule); Worked example (water in a sealed rigid vessel);
(∂U/∂T)_p = C_V + π_T αV (chain rule) and C_p − C_V = αV(p + π_T), reducing to nR, with the
measured excess for N2 and CO2; dH, the throttling experiment (schematic + Derivation of
H_f = H_i), μ_JT, (∂H/∂p)_T = −C_p μ_JT (cyclic + inverse rule, product form with −1); table of
μ_JT and inversion temperatures; Common misconception (every gas cools in a valve; throttling is
not free expansion); inversion temperature, Quick example (N2 and He through a 20 bar drop),
liquefaction with counterflow cooling.

Math notes (5, each 3–4 sentences): partial derivative; total differential (mountain of 2.1);
exact differential; cyclic rule (ratio form, the minus sign); chain rule; inverse rule with the
symmetric product form. No Maxwell relations, no thermodynamic equation of state, no van der
Waals internal pressure, no cross-derivative test (packet §2).

Boxes (4): Worked example, Derivation, Common misconception, Quick example. Figures: 1 (schematic).
Tables: 2.

## Things I could not follow or was unsure about

1. **No In practice box.** The packet suggests one for liquefaction, but neither
   `opchem-print.sty` nor `book_html.tex` defines a `practice` environment (only derivation,
   example, quick, misconception, lookback, mathnote). Liquefaction is therefore the last
   subsection in running text. Request: add `practice` to both wrappers if the box is wanted;
   the last paragraph of the section would convert directly.
2. **No names for the liquefier.** The registry has no history entry for Linde or Hampson, so the
   process is described without inventors' names or dates. "Joule–Thomson" appears only as the
   name of the coefficient and effect.
3. **đ is typed as `\text{đ}`** (U+0111 in the text font) inside math, because there is no book
   macro for it. Request: a `\dbar` command in both wrappers so the glyph can be changed in one
   place. Please check that the print build shows the glyph (TeX Gyre Termes has it).
4. **No number for the internal pressure itself.** π_T of a liquid (water about 1700 bar from the
   registry note) needs π_T = T(∂p/∂T)_V − p, which belongs to Section 5.2, so I left it out
   and let the measured C_p,m − C_V,m of N2 and CO2 (0.47% and 2.3% above R) carry the real-gas
   claim. The sentence attributing the larger excess of CO2 to stronger attractions refers to
   its larger van der Waals a (Section 1.4) without quoting a; please check that 1.4 tabulates a.
5. **Molecular picture of inversion** is hedged ("In a molecular picture"): attractions cool,
   repulsions dominate at high T. It is qualitative and does not use B(T).
6. **Coordinator's registry findings applied:** inversion temperatures rounded to whole kelvins
   (607, 201, 45 K) and stated as values at 1 bar; κ_T-derived quantities for benzene to 3 s.f.
   (α/κ_T = 12.5 bar K⁻¹; the Your turn and problem P (benzene) answers are computed from that printed ratio), water
   to at most 4 s.f. (α/κ_T = 5.686 bar K⁻¹ in the Worked example). The 621 K value is not
   mentioned.
7. **Word count** is about 2,560 (prose_stats), at the lower end of the 2,560–3,840 target. The scope of
   the outline row is covered; I stopped rather than pad.
8. **Chapter 1 references** are plain text (Sections 1.3, 1.4), as the packet asks.
9. **HTML: references to Derivations and Examples show the section number** (pre-existing wrapper
   issue, not specific to 2.5). LaTeXML attaches the `\label` inside a box to the enclosing
   subsection, so "Derivation~\ref{der-ch02-cap-cpcv}" reads "Derivation 2.3" (print: 2.2) and
   my "Derivation~\ref{der-ch02-dep-throttle}" reads "Derivation 2.5" (print: 2.3); Section 2.1's
   Example reference has the same fault. The boxes need explicit anchors, as exercises have.
10. **Table 2.3 alignment**: μ_JT values have different numbers of decimals (0.215, −0.0299), so
    the centered column does not align on the decimal point; an siunitx S column would, if
    LaTeXML handles it. Left as centered columns, like the other Chapter 2 tables.
11. Equations α, κ_T, μ_JT and dH are numbered although not referenced later in the section,
    because they are central definitions (formatting.md §6); Section 5.2 will likely cite them.

## Notation proposals (notation.md §9)

| Proposed | Meaning | Note |
| --- | --- | --- |
| *π*<sub>*T*</sub> | internal pressure (∂*U*/∂*V*)<sub>*T*</sub> | IUPAC usage; always with the subscript *T*, distinct from osmotic pressure *Π* and the constant π |
| (none) | inversion temperature | written in words throughout |

Also used, already in notation.md: α, κ_T, μ_JT, đq, đw, C_p, C_V, subscripts i and f. Generic
x, y, z, f appear only inside Math notes (no generic A, B, a, b, which collide with Part I
symbols).

## Registry values

No values added. Used: liquid densities of H2O and C6H6 (isobar and isotherm), μ_JT of N2, CO2,
He, H2 at 298.15 K and 1 bar, μ_JT isobars of N2, H2, He at 1 bar, C_p,m and C_V,m of N2, CO2,
He at 298.15 K and 1 bar, T_c of N2, R from k_B N_A. The script asserts that α, κ_T and the
inversion temperatures reproduce the registry agent's derived values.

## Builds (final, November 11, 2026)

- `build_figures.ps1`: ch02_05_throttle PDF + SVG (16 text elements); rendered and inspected
  (labels below the pipe, insulation above; no leader crosses a piston or arrow).
- `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`; no missing characters (đ renders),
  undefined references or overfull boxes in the log.
- `build_html.ps1`: conversion complete, no problems.
- axe-core 4.14 via `tools/axe/audit_all.js`, FILTER `/^Ch2\./`: 8 pages, 32 runs (320 and
  1000 px, details closed and open), 0 violations, no 320 px overflow. The first run found 2.5
  wider than 320 px (the dU display and the four-column Table 2.2); fixed by setting dU, dV and dH
  on three lines and shortening the last column heading to α/κ_T.
- `prose_stats`: 2,563 words, median sentence 19 words, 0 short paragraph openers, 0.4 colons
  per 1,000 words, 1 "short pair" that is an artifact of math replaced by X.
