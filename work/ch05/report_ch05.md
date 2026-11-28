# Chapter 5 Gibbs energy and the fundamental relations: chapter report

For the editor-in-chief, 2026-11-12, about 20:00 ET. Chapter reports do not wait for you.

## Status

Sections 5.1–5.4 went through the full chain: registry and its numbers check, packets, writers,
five checkers each, section editors, merge, chapter reader, chapter editor (who also rewrote the
stub opener). Merged book with Chapters 1–6 real: **PDF/UA-2 PASS** (139 pages); **axe zero violations** in 96 runs over the 24 pages of Chapters 5 and 6 plus the shared pages (index, solutions, index of terms; 320 px and desktop, details open and closed), no horizontal scrolling at 320 px. Chapters 1–4 passed their own full audits.

| Section | Words | Reading copy `work/ch05/review_ch05.pdf` | Web |
| --- | --- | --- | --- |
| 5.1 Helmholtz and Gibbs energies | 3,940 | PDF pages 1–5 | http://localhost:8770/book/html/Ch5.S1.html |
| 5.2 The fundamental equations and Maxwell relations | 3,026 | PDF pages 5–10 | http://localhost:8770/book/html/Ch5.S2.html |
| 5.3 How Gibbs energy depends on temperature and pressure | 2,710 | PDF pages 10–13 | http://localhost:8770/book/html/Ch5.S3.html |
| 5.4 Chemical potential and fugacity | 2,937 | PDF pages 13–17 | http://localhost:8770/book/html/Ch5.S4.html |

Exercises: PDF pages 17–19; solutions: PDF pages 20–24. Word targets: 4,000 (5.1) and 3,200
(5.2–5.4); 5.3 is 15 percent under, inside the ± 20 percent band. Each section has a
`review_os.md` for your comments.

## Titles changed (you can veto any)

Subsection headings, under your standing title approval: 5.1 "Maximum non-expansion work" became
"Work other than expansion" (identical to Atkins 3D.1(e)); 5.2 "Combining the first and second
laws" became "The fundamental equation for the internal energy" (identical to Atkins Topic 3E).
Section 5.2's title was kept ("Maxwell relations" is a standard name; queue item 2, answered).

## Cost and time (API list prices)

| Item | USD | Agent minutes |
| --- | --- | --- |
| 5.1 (writer, 5 checkers, editor) | 45.72 | 226 |
| 5.2 | 33.58 | 167 |
| 5.3 | 47.21 | 215 |
| 5.4 | 28.34 | 138 |
| Shared: registry and check, packets, chapter reader and editor | 32.13 | 171 |
| **Chapter 5 total (orchestrator not included)** | **about 187** | |

Writers took 56–130 minutes; the chapter editor 118 minutes (17 reader flags, most of them
cross-section repetition).

## Plan usage

Ultra weekly (all models): 39 percent at 20:00, with Chapter 7 in its editors and Chapter 8's
writers started. Projection for the rest of Part I: under 85 percent before the Saturday reset (Nov 14, 8 pm ET).

## Deferred questions (also in `work/os_queue.md`)

1. Notation batch `work/ch05/notation_proposals_ch05.md`.
2. The chapter cites Chapter 4 by section label, not by equation number (reader flag C12, rejected
   by the chapter editor on the orchestrator's instruction, because Chapter 4's equation labels may
   still change).

## What the chapter level caught

The one-mole isothermal doubling at 298 K was worked again in 5.1 and 5.2 after 4.2; 5.3 and 5.4
said opposite things about what thermodynamic tables list; 5.3 recomputed diamond's ΔfG° and
repeated 5.1's point about rates; the lime example repeated Problem 4.x step for step; the
ammonia example continued Example 3.x without saying so; water and CO₂ values printed at another
precision than Chapter 4. The chapter editor fixed all of these (one owner per example, citations
by `\ref`, Chapter 4's precision).

## Interactive candidates

5.1 the lime ΔH, TΔS and ΔG plot with a sign-case selector, and fuel cell against Carnot limit
with a T_hot slider; 5.2 the Joule–Thomson curve with *a* and *b* sliders; 5.3 G_m against *p*,
and the Gibbs–Helmholtz extrapolation for ammonia with and without ΔCp; 5.4 φ against *p* with a
temperature slider, and a trapezoid-rule cell.

## Process notes

A Chapter 6 merge came from a copy made before Chapter 5's chapter-editor merge; only Chapter 6's
files were copied in, so Chapter 5 kept its edited text (checked file by file). Print layout: you
found blank column bottoms in Chapter 6; boxes are being made breakable for the whole book
(`work/layout_gaps.md`, in progress), and the build checker will measure gaps from now on.
