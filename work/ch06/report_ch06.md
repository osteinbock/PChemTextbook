# Chapter 6 Phase equilibria of pure substances: chapter report

For the editor-in-chief, 2026-11-12, about 20:00 ET. Chapter reports do not wait for you.

## Status

Sections 6.1–6.4 went through the full chain: registry and its numbers check, packets, writers,
five checkers each, section editors, merge, chapter reader, chapter editor (who also rewrote the
stub opener and added one figure). Merged book with Chapters 1–6 real: **PDF/UA-2 PASS** (139
pages); **axe zero violations** in 96 runs over the 24 pages of Chapters 5 and 6 plus the shared pages (index, solutions, index of terms; 320 px and desktop, details open and closed), no horizontal scrolling at 320 px. Chapters 1–4 passed their own full audits.

| Section | Words | Reading copy `work/ch06/review_ch06.pdf` | Web |
| --- | --- | --- | --- |
| 6.1 Phases and phase diagrams | 3,416 | PDF pages 1–5 | http://localhost:8770/book/html/Ch6.S1.html |
| 6.2 When two phases coexist | 2,796 | PDF pages 5–9 | http://localhost:8770/book/html/Ch6.S2.html |
| 6.3 Phase boundaries | 3,214 | PDF pages 9–13 | http://localhost:8770/book/html/Ch6.S3.html |
| 6.4 Drops, bubbles, and capillary rise | 3,339 | PDF pages 13–17 | http://localhost:8770/book/html/Ch6.S4.html |

Exercises: PDF pages 17–19; solutions: PDF pages 20–23. Word targets: 4,000 (6.1) and 3,200
(6.2–6.4); 6.1 is 15 percent under and 6.2 13 percent under, inside the ± 20 percent band (6.2
lost its Derivation to a citation of 5.4 at the chapter level). Each section has a
`review_os.md` for your comments.

**Print layout:** this is the chapter where you found blank column bottoms. The reading copy was
rebuilt at 22:40 with the breakable boxes: `tools/column_gaps.py` now finds no column in
Chapter 6 that ends more than 10 percent of the text height early (three before the fix).

## Titles changed (you can veto any)

Your decisions: 6.2 "When two phases coexist" and 6.4 "Drops, bubbles, and capillary rise". Under
your standing approval: the 6.3 subsection "The slope of a coexistence line" became "The
Clapeyron equation" (close to Atkins 11th 4B.2(a); the new heading is a standard name).

## Cost and time (API list prices)

| Item | USD | Agent minutes |
| --- | --- | --- |
| 6.1 (writer, 5 checkers, editor) | 50.63 | 244 |
| 6.2 | 44.94 | 198 |
| 6.3 | 42.17 | 208 |
| 6.4 | 38.38 | 193 |
| Shared: registry and check, packets, chapter reader and editor | 35.29 | 138 |
| **Chapter 6 total (orchestrator not included)** | **about 211** | |

Writers took 85–121 minutes; the chapter editor 80 minutes (23 reader flags).

## Plan usage

Ultra weekly (all models): 39 percent at 20:00 (see the Chapter 5 report).

## Deferred questions (also in `work/os_queue.md`)

1. Notation batch `work/ch06/notation_proposals_ch06.md`, plus two reader flags for the part
   editor: μ_B(1) and μ_B(2) for two phases beside μ_B(l) for the liquid (C15), and p*(l), p*(s)
   in 6.2's cloud problem (C16).
2. Section 3.1 prints water's enthalpy of fusion as 6.01 kJ/mol; Chapters 4 and 6 print 6.007.
   On the maintenance list for the Chapter 3 files.

## What the chapter level caught

Water's triple point printed at four precisions, its critical temperature as 647, 647.1 and
647.10 K, 6.4 used 373.1 K and 1.013 bar against 373.12 K and 1.01325 bar elsewhere, and the fusion
values differed from 4.2; freeze-drying appeared in three sections, an ice column was computed
three times, diamond at room conditions was told five times, and 6.2's Derivation repeated 5.4
step for step. The chapter editor fixed all of these (one value per quantity, one owner per
example: 6.3 owns freeze-drying, the glacier and the 7 mK shift; 6.2 owns diamond) and added a
three-phase μ–T figure in 6.2 that Section 7.3 can cite.

## Interactive candidates

6.1 a phase diagram with a log and linear pressure toggle, and the sealed CO₂ tube near the
critical point; 6.2 μ–T lines with a pressure slider; 6.3 boiling point against pressure; 6.4
the nucleation barrier against supersaturation, and capillary rise.
