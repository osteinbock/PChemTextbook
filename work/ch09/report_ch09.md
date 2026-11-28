# Chapter 9 Electrochemistry: chapter report

For the editor-in-chief, 2026-11-13, about 06:45 ET. Chapter reports do not wait for you.
Chapter 9 closes Part I; the Part I end report is `work/part1_end_report.md`.

## Status

Sections 9.1–9.3 went through the full chain: registry and its numbers check (one sign error in
the registry, fixed: Bratsch's dE°/dT for Sn²⁺/Sn), packets, writers, five checkers each (common
block v3), section editors, merge, chapter reader, chapter editor (who also rewrote the stub
opener). Built after the Practice/Challenges conversion, with Chapter 0 and Part II scaffolding:
**PDF/UA-2 PASS** (208 pages); **axe zero violations** in 76 runs over the 19 pages of Chapter 9 plus the shared pages (320 px and desktop, details open and closed), no horizontal scrolling at 320 px. Column gaps: none in Chapter 9.

| Section | Words | Reading copy `work/ch09/review_ch09.pdf` | Web |
| --- | --- | --- | --- |
| 9.1 Electrochemical cells | 3,098 | PDF pages 1–4 | http://localhost:8770/book/html/Ch9.S1.html |
| 9.2 Standard potentials and the Nernst equation | 3,232 | PDF pages 4–8 | http://localhost:8770/book/html/Ch9.S2.html |
| 9.3 Electrochemistry at work | 3,238 | PDF pages 8–12 | http://localhost:8770/book/html/Ch9.S3.html |

Practice and challenges: PDF pages 12–14; solutions: PDF pages 15–17. Word targets: 3,200 each.
Each section has a `review_os.md`.

## Titles changed (you can veto any)

Under your standing approval: 9.1 Derivation "Electrical work of a cell at balance" (was
near-identical to Engel & Reid §11.6). Kept as standard or generic names: "The electrochemical
series" (9.2), "Batteries", "Fuel cells", "Corrosion" (9.3).

## Cost and time (API list prices)

| Item | USD | Agent minutes |
| --- | --- | --- |
| 9.1 (writer, 5 checkers, editor) | 43.37 | 227 |
| 9.2 | 48.40 | 340 |
| 9.3 | 44.66 | 235 |
| Shared: registry and check, packets, chapter reader and editor | 33.45 | 111 |
| **Chapter 9 total (orchestrator not included)** | **about 170** | |

## Deferred questions (also in `work/os_queue.md`)

1. Notation batch `work/ch09/notation_proposals_ch09.md` (15 forms, 5 new collision rows),
   including symbols for charge and current (Q and I are taken; the text uses words).
2. Water's ΔfH° at one precision across Part I (item 11): −285.83 in 9.1, −285.8 in 3.2 and 5.1.
3. Book-wide (item 9): 96,485 is two MathML numbers in the HTML; the double bar of cell diagrams
   reads as "parallel to" (U+2225) in some screen readers.

## What the chapter level caught

The Nernst slope at 298 K printed as 59.16, 59.2 and 29.6 mV, RT/F in three forms, and ATP's
ΔrG′° as −32.5 against Chapter 8's −32.49; 9.2 cited 8.3 for something 8.3 does not say; the
opener stub said corrosion turns Gibbs energy into electrical work, which 9.3 denies. The chapter
editor fixed these (one printed form per quantity; ATP compared at the same temperature as 8.3's
value; a new opener with the 70 mV resting potential). Section editors had already corrected the
heat statements (with no work done the heat is −ΔrH, not −ΔrG; in 9.1's aluminum box and 9.3's
corrosion), the Daniell history to what its source supports, and the cell-diagram bars that screen
readers read as absolute values.

## Interactive candidates

9.2 a Nernst slider (E against log Q, with z and T) and a pH-meter two-point calibration; 9.3
nerve potentials with [K⁺] and [Na⁺] sliders (hyperkalemia) and the corrosion driving potential
against pH and p(O₂); 9.1 the Daniell cell against an opposing voltage, switching galvanic and
electrolytic.
