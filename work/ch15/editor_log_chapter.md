# Chapter 15 editor log: chapter reader's flags

Chapter editor, 2026-11-15. Working copy `sandboxes/c15` (Chapters 0–16 merged). Flags:
`work/ch15/flags_chapter.json` (29). Decisions given by the orchestrator are applied as stated;
the rest are mine. Files changed (all in `sandboxes/c15`): `src/ch15_opener.tex`,
`src/ch15_01.tex`, `src/ch15_01_solutions.tex`, `src/ch15_02.tex`, `src/ch15_02_practice.tex`,
`src/ch15_02_solutions.tex`, `src/ch15_03.tex`, `src/ch15_03_practice.tex`,
`src/ch15_03_solutions.tex`, `compute/ch15/ch15_01.py`, `compute/ch15/ch15_02.py`,
`compute/ch15/ch15_03.py` (and their regenerated outputs and figures).

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | 15.1 and 14.4 gave two bounds and two verdicts for the same electron in 1 nm | 15.1 now uses 14.4's Δx ≤ L/2: Δp ≥ ħ/L, ⟨p²⟩/2m ≥ ħ²/2mL² = E₁/π² (`s151-fp` "about 10"); the Quick example's electron gets 1.5 k_BT (`s151-ub-ratio`, computed in 15.1's script), cited to `prc-ch14-unc-electron`, "so even the bound exceeds the thermal energy", and the box's own E₁, π² higher, is 15 k_BT. "The inequality alone cannot tell…" removed |
| C2 | accept | 16.1's ring has a zero-energy state | "whatever the shape of the walls or the well that hold the particle"; "any particle held within a region of space by walls or by a restoring force must keep some kinetic energy" |
| C3 | accept | stub printed | Why it matters written (about 68 words): CdSe 1.8 to about 3 eV, the STM current about 10-fold per 0.1 nm, a mole of H₂ keeps a harmonic zero-point energy of 26.33 kJ; all through `\val` (s152-qd-bulk, s152-qd-small, s152-f5, s152-step, s153-lad-e0m) |
| C4 | accept | stub printed | Before you start written (about 61 words), every prerequisite by `\ref` (13.1, 13.2, 13.4, 14.1–14.4, 0.2, 0.3, 10.4, 11.1); no typed section numbers |
| C5 | accept | 14.2 already states the Gaussian area and normalizes this function | 15.3 Math note now says ψ₀ is Eq. 14.x (`eq-ch14-bor-gauss`) with σ² = ħ/2μω, already normalized in Section 14.2; the area statement, the √π key and the normalization display are gone; one sentence keeps the density π^(−1/2)e^(−y²) per unit of y, which the text uses later |
| C6 | accept | the challenge repeated 14.3's ⟨x²⟩ integral | chl-ch15-osc-virial (a) now gives ⟨x²⟩ = σ² from `prc-ch14-ope-gauss` with σ² = ħ/2μω; the solution keeps only ⟨V⟩ = ¼ħω; (b) unchanged |
| C7 | accept | the curvature reading of kinetic energy is 14.1's key idea | 15.1: one sentence citing Section 14.1 replaces the restatement; 15.2 left as is (it already cites 14.1 there) |
| C8 | accept | the STM barrier is 13.2's work function | 15.2 names "the work function of Section 13.2"; the duplicate phrase "the typical energy needed to remove an electron" removed |
| C9 | accept (15.3 part) | 15.3's value is harmonic; 19.1's measured value is another chapter's matter | "harmonic" added where Table 15.3's H₂ value prints in the text ("the largest harmonic zero-point energy"); the ladder paragraph and the lead already said "harmonic"; the opener says "harmonic zero-point energy". 19.1 not touched |
| C10 | accept (Chapter 15 part) | one printing per quantity in the chapter; 16.1 and 16.3 are outside it | hc prints only as 1239.8 eV nm (as 13.2 and 15.2): 15.1's Example and two solutions now divide 1239.8 eV nm by ΔE in eV (new keys s151-hc, s151-p4-dEeV); 15.3's nitrogen and iodine solutions no longer print hc (see C19, C21). ħ already prints 1.055 throughout Chapter 15 |
| C11 | defer (part editor) | r_e against 19.1's R_e is a Part III notation decision | nothing; in the notation batch |
| C12 | defer (part editor), words added | the symbol for the bond length is the part editor's | 15.2 says in words where d is introduced: "a symbol that from here on means the width of a barrier, not the bond length of Section 15.1" |
| C13 | defer (orchestrator) | images.json is the orchestrator's | nothing; the built figure number is reported below |
| C14 | not applied | 20.2 is outside Chapter 15 | nothing |
| C15 | accept | the figure holds two corrals | "The left image of Figure 15.5 shows a ring…"; "the circular corral on the left of Figure 15.5" |
| C16 | accept in part | 15.2's "This section changes the box…" was an announcement (style guide §3) | 15.2's second paragraph now opens with a claim ("Two changes to the box of Section 15.1 bring in new physics…") and states what each change explains; 15.1 and 15.3 kept. Cutting Figure 15.7(b) rejected: no interactive is added in this pass, and the figure has its own message (the oscillator's turning-point peaks) |
| C17 | accept (15.3) | the big-object argument is 15.1's | 15.3's laboratory-spring paragraph cut to one sentence citing 15.1's flask, with one number (the step hν); its quantum-number count and the keys behind it removed. prc-ch15-box-balloon kept: it practices 15.1's own calculation and adds the hump width against visible light |
| C18 | accept | 4.4's remark was delivered twice, with a forward pointer | 15.1 keeps the box reason and loses its pointer to Section 15.3 (one forward pointer fewer); 15.3's sentence stays |
| C19 | accept | two practice answers were printed in Table 15.3 | prc-ch15-osc-nitrogen now compares the classical amplitude of an N₂ bond with energy k_BT at 298 K (1.89 pm) with the ground-state turning point (4.52 pm, 2.4 times larger) from Table 15.3's k_f, μ and ν; prc-ch15-osc-hf asks only for the turning point (the force constant is in the table). prc-ch15-osc-iodine kept: it asks for a temperature, which no table or text prints |
| C20 | accept | e^{2κΔd} was computed three times | prc-ch15-tun-gap is now the inverse question: the retreat that halves the current, Δd = ln 2/2κ = 0.030 nm (30 pm), solved with the natural logarithm (keys s152-p4-ln2, s152-p4-dd, s152-p4-dd-pm; the old p4 keys removed) |
| C21 | accept | hc printed with four and five figures | resolved with C10: hc prints only as 1239.8 eV nm |
| C22 | accept | k_BT at 298 K printed three ways | the 15.1 Quick example now prints 25.7 meV (as 14.4 and 16.1); the J value prints as 4.114e-21 J in both 15.1's solution (prc-ch15-box-thermal) and 15.3 |
| C23 | accept | Example, text and Table 15.3 printed the same values at two precisions | all at Table 15.3's four figures: H₂ 26.33 kJ/mol in the text, HCl k_f 516.3 N/m and E₀ 17.89 kJ/mol in the Example (μ in kg carries one guard digit, 1.6266e-27 kg, so the printed chain gives 516.3), CO's Your turn 1902 N/m, the virial challenge 8.945 kJ/mol |
| C24 | reject | not reader-visible; no printed value depends on those keys | nothing |
| C25 | accept (no change needed) | OS decision: four-digit numbers ungrouped, as Chapters 0–14 | Chapter 15 already prints 1397, 1480, 1836; the new 1902 is ungrouped too. No grouped number in the chapter |
| C26 | accept | a blank line split a sentence of the solution | deleted |
| C27 | defer (orchestrator) | the tracked unused image and images.json are the orchestrator's | nothing |
| C28 | not applied | 16.3 is outside Chapter 15 | nothing |
| C29 | defer (part editor) | where HOMO and LUMO are termed is a Part III decision across 15.1, 19.3 and 20.2 | nothing |

Counts: 21 accepted (C1–C10, C15–C23, C25, C26; C9, C10 and C16 in part), 1 rejected (C24),
5 deferred (C11, C12, C29 to the part editor; C13, C27 to the orchestrator), 2 outside the
chapter (C14, C28).

Deferred questions:
- Part editor (C11): one symbol for the equilibrium bond length in Part III, r_e (15.3, 16.3) or
  R_e (19.1)?
- Part editor (C12): write 15.1's bond length as d_CC and keep d for the barrier width in 15.2?
- Part editor (C29): term "highest occupied molecular orbital" and "lowest unoccupied molecular
  orbital" in 15.1 and make 19.3 and 20.2 plain text?
- Orchestrator (C13): set the Ag(111) photograph's images.json `used_in` to the built number
  (below). (C27): remove or record the unused single-panel image.

## Build results (2026-11-15)

- Compute scripts ch15_01–03 rerun (all asserts pass); `build_figures.ps1` exit 0;
  `tools/si_comma_check.py`: 0 hits; prose_stats: 0 short openers and 0.3–0.4 colons per 1,000
  words in all three sections.
- Print (`build_print.ps1`, 78 min): veraPDF `PASS … book_print.pdf ua2`. Chapter 15 is on pages
  277–293. `tools/column_gaps.py --pages 277-293`: 0 columns with a gap over 10%.
- **Photograph's built label (for C13): `fig-ch15-tun-agcorral` is Figure 15.5** (page 287); the
  computed corral is Figure 15.4.
- HTML (LaTeXML, `--timeout=2400`, 49 min): "Conversion complete: No obvious problems". axe-core
  on the 31 pages matching `/^(Ch15(\.S\d+|\.Sx\d+)?|Chx\d+(\.Sx\d+)?|idx)\.html$/`, 124 runs at
  320 and 1000 px, details closed and open: 0 violations; only Chx1.html (front matter, known) is
  wider than 320 px. axe.min.js removed afterward.
- Not verified by a build: the sandbox's generated `src/ch15.tex` and `src/solutions.tex` (like those
  of Chapters 13, 14 and 16 here) include no practice sets or solutions, so every `prc-`/`chl-`
  reference in Part III prints as undefined in this sandbox, and the edited practice and solution
  files were not typeset. They were checked for balanced braces and math, and every `\val` key they
  use exists; they use only commands already used in the same files.
