# Chapter 24: fix step (lead, 2026-11-22)

Flags of the four checkers (`ch24_science.json`, `ch24_numbers.json`, `ch24_style.json`, `ch24_build.json`).
The build checker ran after the science, numbers and style fixes were in, so its flags refer to that state.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | The trial sine of the transform and the recorded quadrature signal were both written sin 2πνt, back to back | Paragraph reordered: the cosine limitation and the second channel (signal S₀ sin(2πνt) e^{−t/T₂}) first, then "The transform also multiplies the signal by sin 2πνt …" (ch24_03.tex) |
| numbers N1 | accept | Printed results changed under D24/PC-031 without a letter entry | Letter entry PC-031 (Chapter 24 sites) added, old → new values |
| numbers N2 | accept | A caption key typed as a string while the plot window is a variable | `s243-f2-tmax` from TSHOW, `s243-ex-ln2` from math.log(2); output unchanged |
| numbers N3 | accept | Stale RT comments | Comments in ch24_01.py and ch24_02.py updated; output unchanged |
| numbers N4 | reject | Mixing Fulmer's CH shifts with the SDBS OH shift is intended (OS [061] asked only to move the OH line), recorded in the registry note and the caption, and on the morning list | none |
| style S1 | accept | 48-word sentence with an insertion; "out of step" for a 90° phase shift | Same rewrite as science S1 ("against a reference shifted by a quarter period", split in two sentences) |
| style S2 | accept | The PC-290 rewrite left a clause that did not parse | "and the mirror plane of the molecule makes the two OCH₂ protons equivalent: three signals" |
| style S3 | accept | "this" pointed to the wrong statement | "= 0.125 s, the usual estimate of the resolution of a Fourier transform. A shorter record looks like one frequency." |
| style S4 | accept | D23 | "for lines of equal width, the derivative swings" (Fig. 24.6 caption) |
| style S5 | accept | D23 | "when the protein holds it rigid, they broaden" |
| style S6 | accept | D23 | "On the semi-log plot of the Math note, its logarithm" |
| style S7 | accept | D23 | "In an ordinary sample, the OH proton" |
| style S8 | accept | D23 misses in solutions | P24.16 "After a 90° pulse, …"; P24.17(b) "By Eq. 24.14, …"; P24.7 "On the δ scale, …"; C24.2(c) "At t = 0, …" |
| style S9 | accept | Two trailing qualifiers | "When k is much smaller than Δν, the separation in hertz that the two lines have without exchange, …" |
| style S10 | reject | With a pronoun, "it only turns" could be read as the pulse; OS [133] asked for "the magnetization" in words | none |
| style S11 | accept | "differ only in the third" is inaccurate | "first differ in the third" |
| style S12 | accept | Count and quotation in the letter | "8 in Section 24.3"; the PC-513 entry paraphrases instead of quoting |
| build B1 | accept | Eq. 24.13 on one line is 357 px wide in HTML (regression) | v1 two-line form restored exactly; the pass-15 row of the changelog withdrawn |
| build B2 | accept | C24.7(a) D(t) row 313 px, page 324 px at 320 px | D(t) row split before its minus sign, like the dD/dt row |
| build B3 | accept | Two D23 commas from the fix step not in the changelog | Rows added for prc-ch24-pul-recover and prc-ch24-pul-head; compare.py 76 differences, 0 untraced |

Counts: science 1 accepted; numbers 3 accepted, 1 rejected; style 11 accepted, 1 rejected; build 3 accepted.
Deferred: none (N4 and the SDBS source are on the morning list in `work/v2/questions/ch24.md`).
