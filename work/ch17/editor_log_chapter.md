# Chapter 17 editor log: the chapter reader's flags

Chapter editor, 2026-11-15. Flags: `work/ch17/flags_chapter.json` (28, checker "chapter").
Working copy: `sandboxes/c17` (Chapters 0–18 merged). Files changed, all Chapter 17's own:
`src/ch17_opener.tex`, `src/ch17_01.tex`, `src/ch17_01_practice.tex`, `src/ch17_01_solutions.tex`,
`src/ch17_02.tex`, `src/ch17_02_practice.tex`, `src/ch17_02_solutions.tex`, `src/ch17_03.tex`,
`src/ch17_03_practice.tex`, `src/ch17_03_solutions.tex`, `compute/ch17/ch17_02.py`,
`compute/ch17/ch17_03.py` (and their outputs in `compute/out/` and `figures/`). No figure source,
registry value or other chapter was edited.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The opener still printed the orchestrator's stub | `ch17_opener.tex`: "Why it matters" (64 words; exact solution only for one-electron atoms and ions, the red line from constants within about `\val{s171-ha-ppm5}` part in 10⁵, orbitals as the alphabet) and "Before you start" (62 words; prerequisites by `\ref`: 0.2, 1.2, 13.2, 13.3, 14.1, 14.2, 14.3, 15.3, 16.2, 16.3) |
| C2 | accept | Interim Part III azimuth is `\varphi` (16.1–16.3, 17.1) | `\phi` → `\varphi` in 35 places: `ch17_02.tex` (17), `ch17_02_practice.tex` (2), `ch17_02_solutions.tex` (16). No figure, CSV or long description of 17.2 carries the azimuth. The glyph itself goes to the editor-in-chief with the notation batch |
| C3 | accept (form pending) | Same angle, same value and form as 16.3 and 17.3 | 17.2's cone now `\SI{\val{s172-cone-deg}}{\degree}` with 54.7 from the script (three figures; was "about 55 degrees"); long description "at 54.7 degrees", as 16.3's. The degree sign for angles stays the editor-in-chief's open question (queue item 16); 16.3, 17.2 and 17.3 change together if needed |
| C4 | accept | 14.4 argues from the momentum spread; the curvature–kinetic-energy link is 14.1's key idea | `ch17_01.tex`: the curvature sentence now cites `sec-ch14-schrodinger` |
| C5 | leave (Chapter 19) | The wrong citation is in 19.1, handled there | 17.2 now says plainly that on average a 2s electron lies farther out than a 2p electron, 6 against 5 in units of *a*₀/*Z* (`\val{s172-rm-2s}`, `\val{s172-rm-2p}`), although 2s has a small inner peak close in |
| C6 | accept | Chapter convention: 52.92 pm in arithmetic, 52.9 pm only as a mention | Worked example `ex-ch17-orb-rmp` (2p) and the solution of `prc-ch17-orb-nodes` multiply `\val{s172-a0-pm4}`; `ch17_02.py` computes every printed step from 52.92 pm (and 2*a*₀ = 1.058 × 10⁻⁴ µm in the *E. coli* item). Printed results unchanged (212, 101, 376 pm; *n* = 135, 160) |
| C7 | defer | *g*ₑ in Part III needs the notation rule widened | None; *g*ₑ kept as written (in the notation batch) |
| C8 | accept (no new symbol) | *r*ₑ is 16.3's equilibrium bond length | Challenge `chl-ch17-spi-sphere` and its solution write the classical radius as plain *r*, as the misconception box does, with its meaning in words ("at which the Coulomb energy equals the rest energy"); part (b)'s second radius is said in words ("171 times the radius of part (a)"). Withdrawing *r*ₑ from the batch is the editor-in-chief's call |
| C9 | defer | *F*(*ρ*) and *ρ* are notation proposals | None (batch) |
| C10 | accept (no new symbol) | Line names are labels, not the fine-structure constant | 17.1 table, text, `prc-ch17-hyd-heplus-lya` and its solution: "Lyman α", "Balmer β" etc. as upright Unicode Greek in text (as 15.1 writes "β-carotene"); no new macro |
| C11 | accept | 16.3 defines the element but not the symbol | `ch17_02.tex`: "With the volume element of Section 16.3, which we write here as d*τ* = …" |
| C12 | accept | One written form for the magnitude, 16.2's | 17.2: [*l*(*l* + 1)]^1/2 *ħ*; 17.3: \|**s**\| = [*s*(*s* + 1)]^1/2 *ħ* (Eq. `eq-ch17-spi-spin`) and [*j*(*j* + 1)]^1/2 *ħ* |
| C13 | accept | One quantity, one printed value | Misconception box of 17.3 now prints `\val{s173-c2-vc}` (171), the Challenge's value |
| C14 | reject (leave) | Both values correct; a sentence explaining 13.3's four figures would be an aside | None |
| C15 | reject (leave) | Five-figure *ħ* is needed for four-figure *μ*_B in one item, four figures suffice in the other; a clause would be a defensive hedge | None |
| C16 | accept | Precession is not taught in Chapters 13–16 | `ch17_03.tex`: "keeps its component *μ*_z in the field"; the word "precesses" is gone |
| C17 | accept | Closed-subshell coupling is Chapter 18's | "It has one unpaired outer electron, in an s orbital with *l* = 0 (Section 17.2); its other 46 electrons are paired in filled subshells and contribute no net angular momentum or magnetic moment." No Chapter 18 pointer needed |
| C18 | accept in part | Keep the *k*_B*T* comparison where it carries the argument (17.2 Rydberg atoms, 17.3 D-line intensities, `chl-ch17-orb-thermal`) | 17.1: the ratio sentence replaced by a clause citing 13.3, which made the comparison first. `prc-ch17-spi-thermal` (c) now asks for the population ratio from the Boltzmann factor (13.2) and its shortfall from 2 (new keys `s173-p3-boltz` 0.920, `s173-p3-pop` 1.84, `s173-p3-short` 8.0%, from the printed ratio). `prc-ch17-orb-alpha` kept: it asks about Δ*n*, which the text does not answer |
| C19 | accept | Cite the first place, give the repeat a new job | `chl-ch17-hyd-series` (b) and its solution say that the first *n*₁ = 3 line is the infrared line of `chl-ch13-dis-infrared`, there predicted in air, here a vacuum wavelength |
| C20 | accept | 17.3's second paragraph read as a plan | Rewritten to state the result: spin split the silver beam; inside the atom it splits each p level by 17.2 and 0.366 cm⁻¹; the quantum numbers of the split levels decide which lines appear |
| C21 | leave (outside Chapter 17) | The wording is in 16.3's files | None here; for the part editor (16.3's "circulates … carries the particle over the poles" against 17.2's misconception box) |
| C22 | accept | 16.2 already uses the s, p, d, f code | 17.2: "the letter for *l* that Section 16.2 used, s, p, d, and f for *l* = 0 to 3; beyond f …" |
| C23 | reject (leave) | The outline places the Math note in 17.2 | None |
| C24 | accept | Math in a heading needs `\texorpdfstring` | `\subsection{Size grows as \texorpdfstring{$n$}{n} squared}` |
| C25 | accept | *r* and *Z* are defined in 17.1 | 17.2's first display: "with *Z* = 1 for hydrogen and *Z* = 2 for the helium ion He⁺" |
| C26 | defer (editor-in-chief) | Every schematic needs a human review; nothing found wrong | None. Figure 17.6 (Stern–Gerlach schematic, `figures/src/ch17_03_sg.tex`) awaits the editor-in-chief's review against the 1922 figure, with queue item 18 (the published photograph) |
| C27 | defer | *ζ* (17.3) against the Slater exponent (20.3) is a batch decision | None |
| C28 | leave (Chapter 19) | 19.2's `\varphi` for orbitals is handled there; after C2 the clash is between Chapters 16–17 and 19 | None |

Counts: accepted 18 (C1, C2, C3, C4, C6, C8, C10, C11, C12, C13, C16, C17, C18 in part, C19,
C20, C22, C24, C25); rejected, left as printed 3 (C14, C15, C23); deferred to the editor-in-chief
4 (C7, C9, C26, C27; plus the degree-sign question behind C3); left to other chapters 3 (C5, with
the 17.2 sentence added; C21; C28).

Forward pointers: none added. Interactive elements: none added.

## Checks

- Compute scripts `ch17_01.py`–`ch17_03.py` rerun; every printed value unchanged except the
  intended ones (`s172-cone-deg` 54.7, `s172-p5-2a0-m` 1.058, the three new `s173-p3-*` keys).
- `tools/si_comma_check.py sandboxes/c17`: 0 hits. `prose_stats`: 17.1 1 short opener, 0.3
  colons per 1k; 17.2 0 and 0.5; 17.3 1 and 0.3.
- `build_figures.ps1`, then `build_print.ps1` (one build, 71 min with figures): veraPDF
  `PASS ... book_print.pdf ua2`. `column_gaps.py` on Chapter 17's pages (PDF pages 315–329): 0
  columns with a gap over 10%.
- HTML (copy of `build_html.ps1`, `--timeout=2400`, 45 min): "Conversion complete: 2 warnings";
  the only Chapter 17 warning is a MathParser "not_parsed" on the angular double integral of
  17.2 (line 210, unchanged by this edit). axe-core (`audit_all.js`, FILTER
  `/^(Ch17(\.S\d+|\.Sx\d+)?|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 31 pages, 124 runs, 0 violations;
  320 px overflow only on Chx1.html (front matter, known).
- **The c17 sandbox does not build Chapter 17's summary, Practice items or solutions:** its
  generated `src/ch17.tex` stops after the three sections and its `src/solutions.tex` ends before
  Part III (book/src/ch17.tex already has them). Undefined `prc-`/`chl-` references for Chapters
  13–18 in the sandbox build come from that, not from this edit. To test the edited practice and
  solution files, a separate tagged LuaLaTeX build of Chapter 17 with its summary, practice and
  solutions (scratch file `ed17_ch17test.tex`, run from the sandbox) compiled without errors,
  missing characters or overfull boxes; every Chapter 17-internal reference resolved (references
  to other chapters, such as the new `\ref{chl-ch13-dis-infrared}`, resolve only in the full book,
  where `ch13_03_practice.tex` defines it).

## For the editor-in-chief

- Notation (batch `work/ch17/notation_proposals_ch17.md`): the azimuth glyph (`\varphi` now
  throughout 16.1–17.3), *g*ₑ in Part III (C7), *F*(*ρ*) and *ρ* (C9), *ζ* in 17.3 against 20.3
  (C27), *r*ₑ withdrawn in practice (C8), the magnitude form [*l*(*l* + 1)]^1/2 *ħ* (C12, now one
  form in 16.2–17.3), d*τ* (C11, now said to be introduced here).
- The degree sign for plane angles (queue item 16): 16.3, 17.2 and 17.3 now all print 54.7°.
- Figure 17.6, the Stern–Gerlach schematic (C26), needs your review; queue item 18 (the 1922
  photograph) is open.
- C21 (16.3's "circulates … over the poles" against 17.2's misconception box) is outside Chapter 17.
