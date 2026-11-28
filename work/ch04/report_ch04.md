# Chapter 4 Entropy and the arrow of change: chapter report

For the editor-in-chief, 2026-11-12, about 15:00 ET. Chapter reports do not wait for you.

## Status

Sections 4.1–4.4 went through the full chain: registry and its numbers check, packets, writers,
five checkers each, section editors, merge, chapter reader, chapter editor (who also rewrote the
stub opener). Merged book: **PDF/UA-2 PASS** (95 pages with Chapters 1–4 real); **axe zero violations** in 256 runs
over all 64 pages (320 px and desktop, details open and closed), no horizontal scrolling at 320 px.

| Section | Words | Reading copy `work/ch04/review_ch04.pdf` | Web |
| --- | --- | --- | --- |
| 4.1 Spontaneous change and molecular arrangements | 3,874 | PDF pages 1–4 | http://localhost:8770/book/html/Ch4.S1.html |
| 4.2 Entropy changes in physical processes | 3,816 | PDF pages 5–9 | http://localhost:8770/book/html/Ch4.S2.html |
| 4.3 Heat engines and the Carnot cycle | 4,391 | PDF pages 10–14 | http://localhost:8770/book/html/Ch4.S3.html |
| 4.4 Entropy at absolute zero and above | 4,032 | PDF pages 15–19 | http://localhost:8770/book/html/Ch4.S4.html |

Exercises: PDF pages 20–23; solutions: PDF pages 24–27. Word targets: 4,000 (4.1–4.3) and 4,800 (4.4).

## Titles changed (you can veto any)

Chapter "Entropy and the arrow of change" and 4.4 "Entropy at absolute zero and above" (your
decisions); 4.1 "Spontaneous change and molecular arrangements" (launching session, pending you:
the old title joined two Atkins 8th/9th headings).

## Cost and time (API list prices)

| Item | USD | Agent minutes |
| --- | --- | --- |
| 4.1 (writer, 5 checkers, editor) | 28.94 | 142 |
| 4.2 | 31.48 | 136 |
| 4.3 | 35.95 | 142 |
| 4.4 | 43.34 | 175 |
| Shared: registry and check, packets, chapter reader and editor | 32.36 | 96 |
| **Chapter 4 total (orchestrator not included; its afternoon line comes later)** | **about 172** | |

Writers took 51–86 minutes; 4.4 cost most (third-law integration of n-heptane from 64 tabulated points).

## Plan usage

Ultra weekly (all models): 10 percent at 12:13, 23 percent at 14:55, with Chapter 4's chain, all of
Chapter 5 and Chapter 6's writers running. Projection for the rest of Part I: well under 85 percent
before the Friday reset.

## Deferred questions (also in `work/os_queue.md`)

1. Notation batch `work/ch04/notation_proposals_ch04.md` (21 symbols): ΔS_sur, ΔS_tot, T_sur,
   T_hot/T_cold, q_hot/q_cold, η (collides with viscosity), COP (two definitions), T_trs, W in Part I,
   T_low, Θ_D.
2. CO's measured residual entropy (Clayton and Giauque 1932) and ice's (Giauque and Stout 1936) sit
   behind paywalls; 4.4 now presents R ln 2 as the fully random prediction and says the measured value
   is somewhat smaller. Someone with library access could add both to the registry.
3. Diamond's S° under two registry keys (WebBook for 4.4, USGS for Chapter 5's matching ΔfH°); one
   source per substance would be cleaner.

## What the chapter level caught

Two sections worked the same one-step doubling expansion and printed different numbers (298 K versus
300 K); the coffee example appeared with 353/293 K and 353.2/293.2 K; "a system's entropy can fall"
was explained four times; methane's combustion enthalpy and benzene's and methanol's vaporization
data printed differently from Chapter 3. The chapter editor fixed all of these (one owner per example,
Chapter 3's registry keys, the measured −890.7 kJ/mol).

## Interactive candidates

4.1 slider on N for the narrowing of the microstate peak; 4.3 Carnot p–V cycle with T_hot and T_cold
sliders, and heat-pump COP against outdoor temperature; 4.4 trapezoid spacing on the heptane C_p/T
curve, and a Python cell for Δ_rS° from the table.

## Process notes

A style-file change of mine (no hyphenation in print headings) broke every print build for about 70
minutes (LOSS in the diary); the Chapter 4 chapter editor found it. Three tool bugs found and fixed
by checkers this chapter: the local rounding helper, the prose word counter, and the image credits
not regenerating.
