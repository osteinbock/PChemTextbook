# Chapter 24 editor log: chapter reader's flags

Chapter editor, 2026-11-15, working copy `sandboxes/k24` (short book of Part IV). Brief:
`work/prompts/part4_checks/ch24_editor.md`. Flags: `work/ch24/flags_chapter.json` (17, checker
"chapter"). Files are named relative to `sandboxes/k24`.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The opener was the orchestrator's stub, and 24.1's first paragraph refers back to "the gap of the chapter opening" | `src/ch24_opener.tex`: Why it matters (66 words) states the gap in words (less than a millionth of a bond energy), with the 400 MHz spectrometer through `\val{s241-spec}`, then the molecule, the MRI scan and radicals; Before you start (62 words) lists the prerequisites by `\ref` (17.3, 16.1, 16.2, 14.1, 11.1, 10.1, 10.3, 19.4, 22.1). 24.1's back-reference now has its target; 24.1 unchanged there |
| C2 | accept | 24.1 owns *γ*; 24.3 printed it without rad, as 42.58, and restated 24.1's precision argument | `src/ch24_03.tex`: *γ* and *γ*/2π through 24.1's keys (`s241-gammap-m/-e`, `s241-gammap-2pi`, 42.577 MHz T⁻¹), unit rad s⁻¹ T⁻¹, one clause citing 24.1 for the five figures; *γB*₁ in rad s⁻¹. Practice items pul-pulse, pul-head, pul-wband, chl-pul-resolve and their solutions use the same keys and unit. `compute/ch24/ch24_03.py`: keys `s243-gamma`, `s243-gam2pi` dropped; the script works with 42.577 and asserts that it is 24.1's value. Every other printed 24.3 result is unchanged (checked after the rerun) |
| C3 | accept | The ¹H frequency at 9.40 T was 400.2 MHz in 24.1 and 400 MHz in C24's solution | `s243-c1-nu0` to four figures, 400.2 MHz; the separation stays 8.00 Hz |
| C4 | defer | Editor-in-chief's decision (brief): 17.3's Eq. 17.15 prints *μ*_B as 9.27, Part IV as 9.274 | None; Chapter 24 keeps 9.274 |
| C5 | accept | 24.1 owns the sign argument; 24.3 repeated it in four sentences | `src/ch24_03.tex`: one sentence ("EPR quotes *g* as a positive number, *g* = \|*g*_e\| = 2.0023 for the free electron, whose lower level is *m*_s = −½, the state with its moment along the field (Section 24.1)"); the gap derivation that yields Eq. eq-ch24-pul-epr is kept. `s243-ge` no longer printed and dropped from the script |
| C6 | accept | One RT for the chapter, Section 0.1's | 24.1 entry: *RT* = `\val{s01-RT}` kJ mol⁻¹ at `\val{s01-T0}` K (2.479 at 298.15 K, 0.1's keys); the excess paragraph says in a clause that room temperature is taken as 298 K from there on. 24.2 In practice (DEET at 298 K): *RT* is no longer printed as a number; the text says it is needed at 298 K, not at 0.1's 298.15 K, and forms Δ‡*G*/*RT* from *R* = 8.314 J K⁻¹ mol⁻¹ (new key `s242-deet-R`) and *T*; the result 22.82 and *k* are unchanged. `s241-RT` and `s242-deet-RT` dropped. The RT at body temperature in 24.1's practice item mri (310 K) is a different quantity and stays |
| C7 | accept | 17.3 prints \|*g*_e\|/2 as 1.00116 | 24.1 solution of prc-ch24-nuc-magneton uses `\val{s173-ge-half}`; the script asserts the same value and drops `s241-p6-ge2`; the product 9.285 × 10⁻²⁴ J T⁻¹, the ratio 658 and 0.3585 are unchanged |
| C8 | accept | Two printed forms of one scanner field without a reason given | `src/ch24_03.tex` (first frequency calculation): "Our calculations take the scanner's field, quoted as 3 T with the tissue data, as 3.00 T"; 3 T stays only where measured tissue and relaxivity data are quoted |
| C9 | defer | To the orchestrator (brief): an index sort key for `\term` is being added book-wide | None |
| C10 | accept | Shielding is 24.2's number | Table 24.1 caption: the number "(25.7 ppm in water)" removed; the words and the pointer to Section 24.2 stay. `s241-shield-ppm` dropped |
| C11 | accept | 22.1 owns the optical Boltzmann comparison and the cancellation of absorption and stimulated emission | 24.1: the 500 nm calculation replaced by a clause citing 22.1 ("a split far more even than for the electronic levels of Section 22.1, where nearly every molecule sits in the lower level"); the cancellation paragraph's opening shortened to one sentence citing 22.1's microwave case. `s241-vis-*` keys dropped |
| C12 | accept | 24.3's ratio 658 is the answer of 24.1's P24.6 | 24.3: a clause after the ratio, "the factor by which the electron's moment exceeds the proton's (P24.6)" (`\ref{prc-ch24-nuc-magneton}`) |
| C13 | accept | The source is in vivo human liver and a fat–water phantom, not tissue in general | 24.3 text "In the human liver at body temperature"; Figure 24.5 caption "Computed from the shifts of water and fat measured in the human liver and in a fat–water phantom". The check against Hamilton et al. Table 1 (behind a reCAPTCHA) remains open from the 24.3 editor's log |
| C14 | accept | 22.1's "natural line width" is a lifetime width; the chosen 1 Hz is a line width without exchange | Figure 24.3 caption: "The line width of 1 Hz without exchange and the rate constants are chosen"; the long description in `ch24_02.py` likewise ("a chosen width of 1 Hz without exchange") |
| C15 | accept | chl-ch24-pul-ethyl repeated 24.2's splitting challenge (chl-ch24-shi-oh), and prc-ch24-pul-lines (b) already transfers the rule to EPR | Challenge chl-ch24-pul-ethyl and its solution cut (24.3 keeps two challenges); its keys `s243-c3-*` dropped. prc-ch24-shi-d2o's solution: the deuterium-frequency sentence replaced by a citation of P24.2 (`\ref{prc-ch24-nuc-deuterium}`) |
| C16 | accept | **L** is the orbital angular momentum of Chapters 16–18 | 24.1 precession text and chl-ch24-nuc-components with its solution: the nuclear spin vector is `\vect{I}` (components *I*_x, *I*_y, *I*_z, *I*_⊥; length \|**I**\|, so that italic *I* stays the quantum number). `work/ch24/notation_proposals_ch24.md`: the **L** row marked withdrawn, an **I** row added, the collision row resolved |
| C17 | accept | The chapter is merged, so 24.1's equations can be cited | 24.2: "By the resonance condition, Eq.~\ref{eq-ch24-nuc-resonance}, ..."; 24.3: "at the Larmor frequency of Eq.~\ref{eq-ch24-nuc-larmor}" and "the angular frequency *γB*₁ that Eq.~\ref{eq-ch24-nuc-larmor} gives for this field" |

**Counts:** 15 accepted, 0 rejected, 2 deferred (C4 to the editor-in-chief, C9 to the orchestrator).

**Deferred question for the editor-in-chief (C4):** Section 17.3 prints the Bohr magneton in its
defining equation, Eq. 17.15, as 9.27 × 10⁻²⁴ J T⁻¹ (key `s173-mub-m`), while Part IV, the
constants page and 17.3's own solution print 9.274. Should Eq. 17.15 be reprinted at four
figures? Chapter 24 keeps 9.274.

**Forward pointers:** none added. **Interactive elements:** none.

**Keys of earlier chapters.** In the short book, `\val{s01-RT}`, `\val{s01-T0}` and
`\val{s173-ge-half}` stopped the print build (Chapters 0 and 17 load no values there). So the
values come from the registry through Chapter 24's own keys, rounded the same way: `s241-RT`
2.479, `s241-T0` 298.15 and `s241-p6-ge2` 1.00116. The 24.1 script asserts that they equal 0.1's
and 17.3's printed values.

**Build and checks (2026-11-15).** The three Chapter 24 scripts ran again without errors. Every other
printed value is unchanged, including 127.7 MHz, 426 kHz m⁻¹, 14.4 MHz, 76.6 kHz, 143 MHz,
8.00 Hz, 22.82 and 7.6 × 10² s⁻¹; only 400.2 MHz (C3) is new. `build_figures.ps1`, `build_print.ps1`
and `build_html.ps1` all exit 0, and veraPDF reports
`PASS ...\sandboxes\k24\book_print.pdf ua2`. `column_gaps.py` finds 0 columns with a gap over 10% on
printed pages 44–54 (Chapter 24). The headless axe audit covered 53 pages in 212 runs with 0
violations. Its one overflow is `Ch22.S4.html` (Chapter 22, not this chapter); no Chapter 24 page
overflows. `si_comma_check.py` finds 0 hits in siunitx and 1 in plain math, at
`src/ch01_01_solutions.tex:38` (Chapter 1, outside this chapter's files). `prose_stats.py`: 24.1
median 21 words, 0 short openers, 0.3 colons per 1k; 24.2 median 22, 0, 0.9; 24.3 median 19, 0, 1.6.
