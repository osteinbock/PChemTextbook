# Chapter 8 Chemical equilibrium: chapter report

For the editor-in-chief, 2026-11-13, about 05:30 ET. Chapter reports do not wait for you.

## Status

Sections 8.1–8.4 went through the full chain: registry and its numbers check, packets, writers,
five checkers each (common block v3, with your forward-pointer rule), section editors, merge,
chapter reader, chapter editor (who also rewrote the stub opener). Merged book with Chapters 1–9
real: **PDF/UA-2 PASS** (205 pages); **axe zero violations** in 80 runs over the 20 pages of Chapter 8 plus the shared pages (320 px and desktop, details open and closed), no horizontal scrolling at 320 px. Column gaps: none in Chapter 8 (one in the whole
book, p. 47).

| Section | Words | Reading copy `work/ch08/review_ch08.pdf` | Web |
| --- | --- | --- | --- |
| 8.1 Reaction Gibbs energy and the equilibrium constant | 3,575 | PDF pages 1–5 | http://localhost:8770/book/html/Ch8.S1.html |
| 8.2 Shifting an equilibrium | 2,924 | PDF pages 5–9 | http://localhost:8770/book/html/Ch8.S2.html |
| 8.3 Equilibria in solution and in biochemistry | 3,228 | PDF pages 9–13 | http://localhost:8770/book/html/Ch8.S3.html |
| 8.4 Calculating equilibrium compositions | 2,622 | PDF pages 13–17 | http://localhost:8770/book/html/Ch8.S4.html |

Exercises: PDF pages 17–20; solutions: PDF pages 21–25. Word targets: 4,000 (8.1) and 3,200 (the
others); 8.4 is 18 percent under, inside the band (its editor says the scope is taught; the
numerical method has no code listing, which waits for the interactives pass). Each section has a
`review_os.md`.

## Titles changed (you can veto any)

Under your standing approval: 8.1 subsection "The Gibbs energy of a reacting mixture" became "A
minimum between reactants and products" (one word from Engel & Reid §6.4, confirmed on the Library
of Congress contents page), and its Derivation box is now "From chemical potentials to the reaction
quotient". Kept as generic or standard names: "Temperature and the van 't Hoff equation" (8.2),
"Simultaneous equilibria" (8.4).

## Cost and time (API list prices)

| Item | USD | Agent minutes |
| --- | --- | --- |
| 8.1 (writer, 5 checkers, editor) | 48.66 | 348 |
| 8.2 | 35.69 | 223 |
| 8.3 | 51.36 | 276 |
| 8.4 | 56.72 | 380 |
| Shared: registry and check, packets, chapter reader and editor | 38.66 | 161 |
| **Chapter 8 total (orchestrator not included)** | **about 231** | |

## Deferred questions (also in `work/os_queue.md`, items 9 and 10)

1. Notation batch `work/ch08/notation_proposals_ch08.md` (24 rows, 4 needing a decision): the
   prime only for transformed quantities (and the clinical pK′ in words?); the local x in 8.3 and
   8.4 against ξ/mol; ΔrG° to 0.01 or 0.1 kJ/mol across Part I; bare ν as decided for Chapter 7.
2. Reference fugacity data for 8.4's real-gas correction (the van der Waals estimate gives
   K_φ 0.59 against about 0.67 from the NIST reference equations; the text now calls it rough).

## What the chapter level caught

The same values printed two ways (acetic acid's pK_a 4.76 and 4.756, RT ln 10 as 5.71 and 5.708,
CO₂ in air as 426 and 425.62 ppm); the sealed N₂O₄ tube opened two sections; "converters run hot
because the reaction is slow" three times; the ammonia recycle and purge in both 8.2 and 8.4; the
product sign and the b°/c° scales explained twice; 8.2 cited 7.5 for gas nonideality instead of
5.4; the opener stub contradicted 8.3. The chapter editor fixed these (one owner per example and
explanation, one printed form per value, a new opener). Section editors had already fixed the
inert-gas case of 8.4 (the writer was right against the packet), the bisection stopping rule, and
an unsupported entropy claim about weak acids in 8.3.

## Interactive candidates

8.1 G(ξ) with a ΔrG° slider; 8.2 a van 't Hoff plot and the pressure factor; 8.3 acetate
fractions against pH, blood p(CO₂), and AgCl solubility against added salt; 8.4 the ammonia
fraction against T, p and feed ratio with a runnable bisection, and the steam reformer.
