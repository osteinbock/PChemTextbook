# Chapter 3 Thermochemistry: chapter report

For the editor-in-chief, 2026-11-12, 12:25 ET. Chapter reports do not wait for you; the sprint goes on.

## Status

Sections 3.1–3.3 went through the full chain: registry and its numbers check, packets, writers, five
checkers each, section editors, merge, chapter reader, chapter editor (who also rewrote the
orchestrator's stub opener). Merged book: **PDF/UA-2 PASS** (70 pages), **axe zero violations** in 244
runs over all 61 pages (320 px and desktop, details open and closed), no horizontal scrolling at 320 px.

| Section | Words | Reading copy `work/ch03/review_ch03.pdf` | Web |
| --- | --- | --- | --- |
| 3.1 Transition and reaction enthalpies | 3,172 | PDF pages 1–3 | http://localhost:8770/book/html/Ch3.S1.html |
| 3.2 Standard enthalpies of formation | 2,994 | PDF pages 4–7 | http://localhost:8770/book/html/Ch3.S2.html |
| 3.3 Calorimetry and Kirchhoff's law | 3,180 | PDF pages 8–12 | http://localhost:8770/book/html/Ch3.S3.html |

Exercises: PDF pages 13–14; solutions: PDF pages 15–17. A `review_os.md` waits in each section folder.
Word target 3,200 per section (4 pages × 800); all three are within 7 percent of it.

## Titles changed (you can veto any)

| Was | Now | Why | Approval |
| --- | --- | --- | --- |
| 3.1 Enthalpies of physical and chemical change | Transition and reaction enthalpies | joined two Atkins subsection headings | you, 11-12 |
| 3.3 Calorimetry and the temperature dependence of reaction enthalpies | Calorimetry and Kirchhoff's law | second half repeats Engel & Reid 4.4 and Atkins 2C.3 | you, 11-12 |
| Ch. 4, 4.4, 6.2, 6.4, 8.2 | see `spec/CHANGELOG.md` | title check of Chapters 3–9 | you, 11-12 |
| 4.1 Spontaneous change and the dispersal of energy | Spontaneous change and molecular arrangements | joins two Atkins 8th/9th headings (recalled, not opened) | launching session; pending you |

## Cost and time (API list prices, `ledger/sprint.jsonl`)

| Item | USD | Agent minutes |
| --- | --- | --- |
| 3.1 (writer, 5 checkers, editor) | 28.45 | 159 |
| 3.2 | 30.18 | 141 |
| 3.3 | 40.66 | 150 |
| Shared: registry, its follow-up and check, packets, title checks, chapter reader and editor | 29.89 | 96 |
| Orchestrator, 08:27–12:20 (also covers the Chapter 1–2 images and the start of Chapters 4–5) | 27.00 | — |
| **Chapter 3 total** | **about 156** | |

About $33 per section through the editor, $52 per section with the chapter level and the orchestrator.
Writers took 65–80 minutes (3.3 cost most, $22.77: two figures, a schematic, DSC data). Wall time for the
chapter: 08:29 (registry) to 12:20 (audited merge), with Chapters 4 and 5 started in overlap.
Separately: the historical images for Chapters 1 and 2 cost $16.39.

## Plan usage

Ultra plan since about 09:50 (no 5-hour limit). Weekly (all models): 0 percent at 09:59, 10 percent at
12:13, with Chapter 3's chain, Chapter 4's writers and checkers and Chapter 5's preparation running.

## Deferred questions (also in `work/os_queue.md`)

1. Notation batch `work/ch03/notation_proposals_ch03.md` (15 rows): Δc, Δtrs, Δνg (versus n_gas), Δat,
   C_cal, Δunf H and Δunf Cp, Δr Cp°, and how to write the heat-capacity coefficient changes (Δc_k or
   Δr c_k); ΔcU° in 3.1 versus ΔcU in 3.3 (one name).
2. Registry: methanol vapor's ΔfH° is the liquid plus a saturation vaporization enthalpy (labeled so in
   the table note), not an evaluated ideal-gas value; OH radical from JANAF 1977 versus ATcT (ATcT blocks
   automated access); Parker's measured KCl dissolution enthalpy for a future cold-pack exercise.
3. Duplicate registry keys for the boiling-point ΔvapH of benzene and methanol (30.72/30.75 and
   35.21/35.28 kJ/mol): Chapter 4's Trouton plot uses one key, Chapter 3 the other; one value per substance
   should be chosen.
4. Four-digit numbers: commas from 10,000 up are now set book-wide (spec §7); should 3,500 get one too?

## What the chapter level caught

The chapter reader found what no section checker could: methane's combustion enthalpy printed four ways
across the three sections (−890.7 measured, −890.3, −890.2, and −885.3/−885.7 for ΔcU); formation
enthalpies at two precisions; the ethanol bomb example and methane's Δνg taught twice; and a promise in 3.1
that 3.3 would show how a transition enthalpy changes with temperature, which 3.3 did not keep (Chapter 4
relies on it). The chapter editor fixed all of these: −890.7 is the only value quoted as data, every
formation enthalpy prints at the table's 0.1 kJ/mol, the repeats are gone, and 3.3 now applies Kirchhoff's
law to water's enthalpy of vaporization.

## Interactive candidates (for the pass after Part I)

3.3: ΔrH°(T) for the ammonia synthesis with a temperature slider, full Cp fit against constant ΔrCp°;
DSC curve with sliders for ΔunfH, ΔunfCp and the midpoint; bomb temperature–time curve with the drift
extrapolation. 3.2: bond-enthalpy estimate against the table value for a chosen molecule.

## Pipeline fixes made during the chapter (in `book/`, not `spec/` unless noted)

HTML: the standard-state mark ° (LaTeXML wrote a ring operator, read aloud as "ring operator"); numeric
table cells right-aligned; thousands commas; a figure regex that swallowed the next figure. Builds now
regenerate the image credits. A shared rounding helper `sig()` in `compute/registry.py` (the local copies
since the pilot never rounded values of 1,000 or more; Chapters 1–4 scripts get one maintenance pass after
Chapter 4 merges). `tools/prose_stats.py` no longer drops text after `\%` (it undercounted words).
