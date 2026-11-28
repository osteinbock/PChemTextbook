# Chapter 13, version 2: fix editor log

Chapter 13 lead as fix editor (Opus 5.5, high effort), 2026-11-21. Flags from `ch13_science.json`, `ch13_numbers.json`,
`ch13_style.json`, `ch13_build.json`. Counts: accepted 25, rejected 1, deferred 0.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | "50° to the incoming beam" can be read as a 50° deflection; the rest of 13.4 measures θ from the normal | ch13_04.tex opening: "a strong beam that left the face at 50° from its normal, the line along which the beam had come in, just as X-rays …" |
| science S2 | accept | the 10% at 11 GHz is the Rayleigh–Jeans excess, not the deficit of the 4% just before it | P13.9(b) key: "The Rayleigh–Jeans value exceeds Planck's by an amount that grows with hν/k_BT and reaches 10% near 11 GHz" (no value change) |
| science S3 | accept | same as numbers N3 | see N3 |
| numbers N1 | accept | same point as science S2; naming the measure keeps the computed 11 GHz correct | see science S2 |
| numbers N2 | accept | the rate is "about 1 Hz" (one figure) | `s134-ds-sp` to one figure: "about 1 × 10⁷ m" |
| numbers N3 | accept | PC-154 applied incompletely | `s134-f2-long`: "sharp fringes close to 184 microradians apart" |
| numbers N4 | reject | the 13.2 history years (1901, 1905, 1916, 1918, 1965) are typed in v1 and are not data values; the 1900 report is recorded with its source in `history.planck-radiation-law-1901`; a `\val` for one year alone would be inconsistent with the section | none |
| numbers N5 | accept | stale end-of-line comments mislead the next editor | 19 comments in ch13_04.py updated to the v2 values |
| numbers N6 | accept | the changelog quoted 0.344; the value is 0.341 | changelog row corrected |
| style S1 | accept | "and so" followed the electronvolt sentence, a non sequitur | ch13_02.tex: "…, where e is the elementary charge, so eV_s = E_k,max; this is the idea behind the electronvolt of Section 0.1." |
| style S2 | accept | the rewritten equipartition sentence put two insertions between subject and verb | wording as suggested; still three sentences |
| style S3 | accept | 49-word sentence that said the gap twice | ch13_03.tex: "Take two lines that end on the same level, such as those from levels 4 and 3 to level 2. If every line wavenumber is a difference of two terms, the difference between their wavenumbers is again one, and it should be the wavenumber of a jump between their upper levels, from level 4 to level 3." |
| style S4 | accept | "guard digit" is rule-file jargon | P13.18 key: "one figure more than the data justify, kept for the ratio below" |
| style S5 | accept | four missed D23 commas | ch13_02.tex "At 298 K, the steps"; ch13_01.tex "From the FM band to the copper line, the wavelength"; ch13_03_solutions.tex "After six more halvings, the root"; ch13_04_solutions.tex "At this potential difference, the beam" |
| style S6 | accept | "as you found" misattributed the check | letter PC-406 reworded |
| style S7 | accept | OS [077] and OS [013] had no letter entries | entries added |
| style S8 | accept | sentence counts were wrong (six, four) | letter and changelog corrected |
| style S9 | accept | "every electron" three times in two sentences | "Both descriptions therefore apply to each electron." |
| style S10 | accept | awkward "where then does the wave show" | item: "where does the wave appear instead?"; answer: "The wave appears only in the pattern that many dots build up." |
| style S11 | accept | consistency with PC-154 | answer: "fringes spaced by about λ/d" |
| style S12 | accept | "The same … the same" | "This wavelength also appears …" |
| style S13 | accept | "which he obtained" could attach to the surface | "is the threshold that Millikan obtained for his own sodium surface in 1916, after correcting …" |
| style S14 | accept | ID order | PC-031 entry moved before PC-044 |
| build B1 | accept | the changelog row said 750 nm; the book prints 700 nm | changelog row corrected |

After the fixes: compute scripts rerun (only `s134-ds-sp-m` 1.5 → 1 and `s134-f2-long` changed), print and HTML
rebuilt, veraPDF, axe and the 320 px check rerun on the changed pages (results in the changelog, Build).
