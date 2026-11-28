# Chapter 14 editor log: the chapter reader's flags

Chapter editor, 2026-11-15. Flags: `work/ch14/flags_chapter.json` (C1–C21) and the notation batch
`work/ch14/notation_proposals_ch14.md`. Working copy `sandboxes/c14` (Chapters 0–16 merged); only
Chapter 14's files were edited. Decisions follow the orchestrator's instructions for this run.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The opener printed the stub text | `ch14_opener.tex`: Why it matters (69 words) with the two sodium photon energies through `\val{s143-na-d2}`, `\val{s143-na-d1}` and the five-row table; Before you start (66 words) as prerequisites by `\ref` (0.2, 0.3, 1.2, 2.5, 12.2, 13.1–13.4) and where complex numbers are taught (14.1) |
| C2 | reject here (15.1's) | The Chapter 15 editor aligns 15.1 with 14.4's Δx ≤ L/2; 14.4 is right | none |
| C3 | accept | The long description of Figure 14.4 named "Figure 14.1" from a stale sandbox aux | `ch14_02.py`: `fig_number()` now counts the figure labels in the order of `src/ch14.tex`, so the number is right without a prior print build (aux only cross-checks); it now reads "Figure 14.3" |
| C4 | accept | 14.2's opening retold 13.4's numbers, closed slit and misconception reply | `ch14_02.tex` first paragraph cut to the puzzle with the 13.4 citation (three sentences); the unused keys `s142-ds-rate`, `s142-ds-hours` removed from `ch14_02.py` |
| C5 | accept | 13.3 never names 3s and 3p | `ch14_03.tex` opening introduces the labels in a clause ("the two upper levels of the D lines, labeled 3p, to its lowest level, labeled 3s"); the 13.3 citation stays only for the photon energies |
| C6 | accept | One constant, two roundings in one chapter | `ch14_02.py`: `s142-p2-b` (b = a₀, used in N = b^−1/2) now 52.92 pm, as 13.4 and 14.4; N unchanged (0.137 pm^−1/2). 14.4 keeps 52.92 pm throughout |
| C7 | accept | Ĥ = p̂²/2m is first written in 14.3 | `ch14_04_practice.tex` P item `prc-ch14-unc-free` cites `sec-ch14-operators` |
| C8 | accept | The two-state density formula exists only in a 14.1 Challenge | `ch14_02_practice.tex` `chl-ch14-bor-mix` cites `\ref{chl-ch14-sch-beat}` |
| C9 | accept | Three items repeated "probabilities from squared weights" | `prc-ch14-unc-twowave` now takes the state of Example 14.3 (3 and 4) with its probabilities and ⟨p⟩ given and asks for ⟨p²⟩, Δp (0.96 ħk) and why p is not sharp although the energy is; solution rewritten; `ch14_04.py` weights 3, 4 with a check against `ch14_03` output. 14.3's own `prc-ch14-ope-beam` stays as the practice of its Example |
| C10 | accept | 14.4 (b) repeated the normalization of a sum shown in 14.2 and 14.3 | `chl-ch14-unc-vectors` (b) now asks for the same step in Dirac notation (bra written out, four brackets), citing 14.3 for the integral form; solution rewritten in brackets. 14.2's `chl-ch14-bor-sum` kept |
| C11 | accept | cos kx, sin kx from traveling waves and the negative-energy real exponential were asked in both 14.1 and 14.3 | `chl-ch14-ope-shared` (b) cites 14.1 for sin kx as a combination and asks only for its energy by (a); `prc-ch14-ope-eigen` ends with a new question (which function is an eigenfunction of p̂, and why its eigenvalue −3iħ cannot be measured); solutions rewritten. 14.1's items kept |
| C12 | accept | The Example's "confined to this size" did not say which length Δx is | `ex-ch14-unc-atom`: the electron is held within a₀ of the nucleus, a region 2a₀ across, so Δx = a₀ is the largest spread it allows (Δx ≤ L/2); no comparison with 13.4 added |
| C13 | accept | The opening's "confined to it" read with Δx ≤ L/2 gives Δx ≤ a₀/2 | `ch14_04.tex` opening: "held within that distance of the nucleus, with a position spread of at most one Bohr radius" |
| C14 | accept | 14.1 calls the time-independent equation a postulate; the table omits it | `ch14_04.tex`, after the table: one clause that it follows from rule 5 for every stationary state (Derivation 14.1) |
| C15 | accept | Two markups of the modulus across the chapter | every `\|…\|` in 14.1, 14.3, 14.4 (text, practice, solutions) written `\lvert…\rvert`, as 14.2 does; Dirac brackets keep `\vert` |
| C16 | defer (part editor) | "Spread" against "uncertainty" is a terminology decision for Part III | none |
| C17 | accept | 14.1 applies but never states "the conjugate of a product …" | `ch14_03.tex` Derivation gives the one-clause reason (conjugation changes the sign of every i), with the citation of 14.1 for that statement |
| C18 | accept (ħ-derived values) | Values were chained from the rounded ħ = 1.055 × 10⁻³⁴ J s | `ch14_01.py`, `ch14_04.py`: results computed from the unrounded constants, then rounded: ħ²/2mₑ 6.10 × 10⁻³⁹ J m² (was 6.11), Δp 9.964 × 10⁻²⁵ kg m s⁻¹ (9.968), kinetic energy 5.450 × 10⁻¹⁹ J (5.454), the nucleus challenge's 6.10 × 10⁻¹¹ J (6.11); every other printed value unchanged. The angle 3.86 rad of `prc-ch14-sch-circle` is the printed sum 2.68 + 1.18 shown in the solution and is not ħ-derived: kept |
| C19 | accept | 13.2 presents the photon, not Einstein's probabilistic reading | `ch14_02.tex`: "Born carried the idea over from Einstein, whose photons Section 13.2 introduced. In Einstein's reading of light waves, …" |
| C20 | accept | 14.4 did not close the loop on 14.3's numbers | `ch14_04.tex`, after Eq. 14.x ([x̂, p̂] = iħ): one sentence that acting on x² it returns iħx², the difference of 14.3's −2iħx² and −3iħx² |
| C21 | reject here (Chapter 17's) | A citation in the 17.1 draft | none |
| Notation batch | defer (part editor) | The part editor decides symbols in one batch (`spec/notation.md` §9) | none |

Counts: 18 accepted (C1, C3–C15, C17–C20), 2 rejected here because they belong to other chapters
(C2, C21), 1 deferred plus the notation batch (C16; batch).

## Checks and builds (2026-11-15)

- Compute scripts `ch14_01.py`–`ch14_04.py` rerun (all asserts pass); `build_figures.ps1` clean.
- `tools/si_comma_check.py sandboxes/c14`: 0 hits. `prose_stats.py`: 14.2 now 0 short openers,
  0.3 colons per 1,000 words; 14.1, 14.3, 14.4 unchanged.
- Print (`build_print.ps1`, 78 min): veraPDF `PASS … book_print.pdf ua2`. Chapter 14 runs from
  p. 261 to p. 277; `column_gaps.py --pages 260-277`: 0 columns with a gap over 10 percent.
- HTML (LaTeXML, `--timeout=2400`, 44 min): "Conversion complete: No obvious problems". axe over
  32 pages (Ch14, Ch14.S1–S4, Chx pages, idx) at 320 px and 1000 px, details closed and open:
  0 violations; overflow only on Chx1.html (front matter, known). The long description of the
  wave-packet figure reads "Figure 14.3".
- **Not built:** the sandbox's generated `src/ch14.tex` (and `src/solutions.tex`) do not input
  Chapter 14's practice and solution files, whereas `book/src/ch14.tex` does, so the practice and
  solution edits (C7–C11, C15) were checked by script only (every `\val` key defined, every `\ref`
  label present, braces and `\lvert`/`\rvert` balanced). The 44 undefined-reference warnings of the
  print log are the practice labels of Chapters 13–15, absent for the same reason. The first
  build of the merged book will typeset them.
