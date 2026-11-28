# Chapter 7 Mixtures and solutions: chapter report

For the editor-in-chief, 2026-11-13, about 01:30 ET. Chapter reports do not wait for you.

## Status

Sections 7.1–7.5 went through the full chain: registry and its numbers check, packets, writers,
five checkers each, section editors, merge, chapter reader, chapter editor (who also rewrote the
stub opener and applied your forward-pointer rule). Merged book with Chapters 1–7 real: **PDF/UA-2
PASS** (165 pages, with the breakable boxes and the display-break line); **axe zero violations** in 76 runs over the 19 pages of Chapter 7 plus the shared pages (320 px and desktop, details open and closed), no horizontal scrolling at 320 px. Column gaps:
none in Chapter 7 (one left in the whole book, p. 47, 12.8 percent).

| Section | Words | Reading copy `work/ch07/review_ch07.pdf` | Web |
| --- | --- | --- | --- |
| 7.1 Partial molar quantities | 2,815 | PDF pages 1–4 | http://localhost:8770/book/html/Ch7.S1.html |
| 7.2 Ideal mixtures and ideal solutions | 3,637 | PDF pages 4–9 | http://localhost:8770/book/html/Ch7.S2.html |
| 7.3 Colligative properties | 3,316 | PDF pages 9–13 | http://localhost:8770/book/html/Ch7.S3.html |
| 7.4 Phase diagrams of binary mixtures | 3,248 | PDF pages 13–17 | http://localhost:8770/book/html/Ch7.S4.html |
| 7.5 Real solutions and activities | 2,965 | PDF pages 17–21 | http://localhost:8770/book/html/Ch7.S5.html |

Exercises: PDF pages 21–24; solutions: PDF pages 25–30. Word targets: 4,000 (7.2) and 3,200
(the others); 7.1 is 12 percent under, inside the band. Each section has a `review_os.md`.

## Titles changed (you can veto any)

Under your standing approval: 7.5 subsections "Activity from the vapor pressure", "Solutes on the
molality scale" and "Electrical neutrality and ionic strength" (were Atkins 5F.1, 5F.2 and 5F.4
in other word orders; from the style checker's memory, not a contents page); 7.2 Derivation box
"Two ideal gases mixed at constant temperature and pressure" (was near-identical to Atkins
5A.2(a)). Kept as standard names: "The Debye–Hückel limiting law", "The phase rule", the 7.3
headings "Boiling-point elevation and freezing-point depression" and "Osmotic pressure".

## Cost and time (API list prices)

| Item | USD | Agent minutes |
| --- | --- | --- |
| 7.1 (writer, 5 checkers, editor) | 25.87 | 173 |
| 7.2 | 41.10 | 262 |
| 7.3 | 46.40 | 328 |
| 7.4 | 40.31 | 291 |
| 7.5 | 36.24 | 255 |
| Shared: registry and check, packets, chapter reader and editor | 45.90 | 259 |
| **Chapter 7 total (orchestrator not included)** | **about 236** | |

Writer 7.3 took 201 minutes (long builds while other agents built); the chapter editor 180 minutes.

## Deferred questions (also in `work/os_queue.md`)

1. Notation batch `work/ch07/notation_proposals_ch07.md` (about 30 rows), with one decision the
   chapter needs: the 7.5 packet both defines ν = ν₊ + ν₋ and forbids a bare ν; 7.5 and the 8.3
   packet use the bare ν. Current symbols kept.
2. The NaCl curve of 7.3's freezing-point figure is an estimate from Hamer–Wu osmotic coefficients
   at 25 °C (the registry has no 0 °C coefficients); the text and caption now say so.
3. The Pfeffer osmometer image stays a proposal: its file page has no US public-domain tag.

## What the chapter level caught

7.3 promised four times that 7.5 would explain why salts fall short of the ideal count, and 7.5
never did; 7.5 re-derived 7.2's μ_A = μ_A* + RT ln(p_A/p_A*) and 7.3's x_B ≈ b_B M_A and changed
the meaning of μ_B° without saying so; benzene's vaporization enthalpy printed 30.72 in 7.2 against
30.75 elsewhere. The chapter editor fixed these (7.5 now has a short Gibbs–Duhem paragraph that
delivers 7.3's one remaining pointer), cut surplus forward pointers to at most one per section,
and labeled 7.5's illustrative γ_B as made up for the exercise. Section editors had already fixed
the ethanol–water azeotrope at the root (the script computes x = 0.895; the registry's old note
said 0.901–0.914) and the 1976 CO₂ framing.

## Interactive candidates

7.4 a T–x–y diagram with a temperature slider showing the tie line and the lever-rule fractions,
and plate stepping; 7.1 the tangent-intercept construction; 7.5 a Debye–Hückel slider for
molality; 7.3 reverse-osmosis least work against recovery.
