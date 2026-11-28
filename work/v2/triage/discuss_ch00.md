# Discuss items, Chapter 0

### OS [010] — new figure candidates: NIST strontium clock, NIST UHV STM

Shall version 2 add either photograph, and where?

1. **Recommended: the strontium clock only, as a one-column figure in Section 0.1** ("Seven constants define the
   SI"), next to the cesium definition of the second, if its NIST page states that it is in the public domain. Its
   caption could say that optical clocks of this kind are the candidates for the next definition of the second (a
   statement that needs a checked source in the registry). Caveat: NIST credits it to the Ye group and Baxley/JILA
   and calls it a photographic composite; JILA staff photographs are often not US-government works, so the license
   may fail spec §1a (PD, CC0 or CC BY only). About +0.3 page.
2. Both images: the STM adds little, because Section 15.2 already shows an STM image (the quantum corral, OS 11-14),
   and an instrument photo of a vacuum chamber teaches less than its output.
3. Neither: keeps Chapter 0 at its approved 15 pages.

Either way an agent checks the license on each image page, looks at the file for watermarks, and records it in
`registry/images.json` before any download (downloads need your permission).

### OS [155] (with OS [027]) — Section 0.3 "Estimates and approximations"

You found 0.3 underwhelming and suggested arithmetic versus geometric means, the dominant-term approximation, scaling
laws, bounding an answer, and moving the Fermi story to a side comment. Do you approve this rework (about +0.7 page,
Chapter 0 to about 15.7 pages)?

1. **Recommended: rework the middle of 0.3, keep its two ends.** Keep "Approximations made on purpose", the pond
   example (with OS [097]) and its A look back box, and "Straight lines near a point" unchanged. Replace the Fermi
   paragraph (ch00_03.tex:122–131) with a short subsection, "Tools for estimates", of three paragraphs, each with one
   physical case from the book: (a) bounding an answer between a low and a high guess and taking their geometric
   mean when they differ by a large factor (with the Fermi test reduced to one sentence in your OS [026] wording, as
   the example of inputs whose errors partly cancel); (b) the dominant term, as the book uses it later (keep the
   largest term when the others are small, as in 1 + x for x ≪ 1 or the steady state); (c) scaling laws (area as L²,
   volume as L³, so surface-to-volume as 1/L, for example why fine droplets evaporate fast). All numbers from
   `ch00_03.py`. The Key idea stays.
2. Smaller: only move the Fermi paragraph into the A look back box as its last two sentences and add one paragraph on
   the dominant term; about +0.2 page.
3. Leave the section as is, with only OS [026] and OS [097].

Ripple of option 1: P0.15 (the Fermi yield conversion; see PC-217), the 0.3 practice set (one new item each for
bounding and scaling would replace P0.15), the solutions, and the chapter summary only if the Key idea changes (it
need not).

### PC-212 — MathML grouping of delimited bases in the tagged PDF

In the print PDF, (a^x)^y, [NO]₀² and |Ψ|² are tagged with the superscript attached to the closing delimiter alone
(about 1,750 cases on 316 pages, 640 in the solutions); the HTML edition groups them correctly. Speech and navigation
that rely on the PDF's math tree can misread the base. What should version 2 do?

1. **Recommended: a one-chapter trial first.** Rewrite the delimited bases of Chapter 0 with explicit grouping
   (`{(a^x)}^y` or `\left(…\right)^y`), rebuild, and inspect the luamml output. If the grouping comes out right and
   veraPDF still passes, script the change book-wide (text and solutions) and check a sample; if not, leave the
   source and say in the accessibility statement that the HTML edition carries the exact math structure.
2. Leave it: the visual PDF is right and the HTML edition is the fully accessible one; no work, but the tagged PDF
   keeps a known defect.
3. Script the change book-wide at once: fastest, but 1,750 edits without a trial risk breaking the print layout.

### PC-217 — P0.15, Fermi yield conversion

Replace P0.15 (convert Fermi's 10,000 tons of TNT and the official 21 kilotons to joules) with a short estimate that
prepares C0.6: students choose and defend a breath volume and a breathing rate, estimate the air moved in an hour,
and say what doubling either input does?

1. **Recommended: yes, if OS [155] option 1 or 2 shrinks the Fermi paragraph**, because P0.15 then practices a story
   the text no longer tells, while C0.6 is the only item in which students choose their own inputs. The solution shows
   one defensible choice; the script supplies its numbers.
2. Keep P0.15 if the Fermi paragraph stays as it is.
