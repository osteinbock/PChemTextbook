# Chapter 0, lead's log of checks and fixes (2026-11-22)

**Checkers not run.** Step 2 of `work/v2/prompts/lead.md` asks for four fresh checker agents (science, numbers,
style, build). All four Agent calls were refused: "Concurrent subagent limit reached. You can run 20 subagents at
once. Do not retry." So no `ch00_<role>.json` flag files exist, and Chapter 0 has not had an independent check. The
lead ran the checks below itself instead; they are not a substitute for the fresh-agent check and should be repeated
by checker agents before or after the merge.

## Lead's own checks

| check | result | action |
| --- | --- | --- |
| science: every changed statement re-derived (PC-126, PC-127, PC-128, PC-129, PC-569, PC-034, PC-125, PC-226, OS [156], D32 paragraphs, the two conceptual answers) | one imprecision found: the 0.3 conceptual answer said the arithmetic mean of 1 s and 86,400 s lies "within a factor of two" of the upper bound, but it lies exactly a factor of two below it | fixed: "lies only a factor of two below the upper bound" (`ch00_03_solutions.tex`) |
| numbers: all seven PC-031 chains recomputed by hand from their printed steps (Quick example 0.1, P0.3, C0.2(c), P0.7, P0.11, C0.4, P0.17 in v1 numbering), OS [097] ripple (P0.13), the breath estimate, the dry-air sums, the geometric means, the water amount | each printed step reproduces the printed result; scripts assert the same | none |
| numbers: `\val` keys used against keys defined | 0 undefined | none |
| style: prose statistics, colons, short openers, serial and introductory commas in the changed passages | as in v1 (0/0/1 short openers, 2/1/1 colons) | none |
| letter: entries against the diff | OS [155] entry said "about 430 words"; measured +354 words for 0.3 | fixed to "about 350 words" (letter and changelog) |
| regression: `compare.py` with the changelog | 0 UNTRACED after the changelog rows spelled out every key | changelog rows rewritten with full key names |
| build | see `work/v2/changelog/ch00.md`, Build section | none |

## Flags of the four checkers (run later by the coordinator), 2026-11-22

Build: no flags (print 55 pages, PDF/UA-2 PASS, axe 0 violations in 116 runs, reflow FAIL 0).

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1, numbers N1, style S3 | accept | deca and hecto also lie between milli and kilo, and the chapter uses hPa | Table 0.1 note now lists centi, deci, deca, and hecto, "as in cm, dL, and hPa"; new keys s01-pfx-deca, s01-pfx-hecto |
| numbers N2 | reject | the three figures of the two thicknesses are what shows their 1.4% difference, which is the point of P0.15 (v2); "about 2000 m²" names the area as rounded | none |
| numbers N3, style S4 | accept (S4's fix) | the argument ends at "about 55 mol L⁻¹" and needs no fourth figure (formatting §7); the match with Section 7.2 is kept by an assertion on the unrounded value | water paragraph prints 0.997 g mL⁻¹, 997 g, 18.02 g mol⁻¹, 55.3 mol; "so that" → "so" |
| style S1 | accept | the untouched sentence said unit conversions and powers of ten are "the only tools such an estimate needs", which the new subsection contradicts | "…are all the tools the next example needs" |
| style S2 | accept | the bounds are not uncertain; the quantity is | text: "When the bounds lie this far apart, the answer is uncertain by a factor rather than by an amount, and the geometric mean is the midpoint of the bounds on a logarithmic scale"; concept solution: "With bounds this far apart, the time is uncertain by a factor, not by an amount" |
| style S5 | accept | a sentence must not start with a cross-reference | "In Section 0.2, we bounded the work of an expanding gas between two rectangles before evaluating the integral, …" |
| style S6, S7, S8, S9, S19 | accept | D23 commas missed | "As a fraction of the starting number, this is"; "With k = ln2/t½, the area is"; "For t½ = 1.8 h, it is"; "for 2.0 h, it is"; "For hc/(N_Aλ), the units are"; "For N_Ahν, they are"; "To multiply two numbers in scientific notation, we"; "At a distance r, they attract"; "in each small step dV, it does" |
| style S10 | accept | two "by" phrases in a row | "…, and, by the rule aˣ/aʸ = aˣ⁻ʸ, a change of ΔpH multiplies the hydrogen-ion concentration by 10^(−ΔpH), whatever the starting pH" |
| style S11 | accept | two appositives between subject and verb | "The second derivative, d²y/dx², is the slope of the slope. A negative one marks such a maximum, because the slope is falling, and a positive one marks a minimum." |
| style S12 | accept | the answer was about 64 words, the limit about 60 | the clause ", so it all but ignores the lower bound" dropped (now about 52 words with S2) |
| style S13 | accept | awkward range and a trailing "where the minutes cancel" | "the middle of the resting range of 12–18 per minute"; "= 450 L, where the minutes cancel, or 0.45 m³" |
| style S14 | accept | ranges take an en dash, as in Section 0.1 | "10–100 fs" |
| style S15 | accept | the method came after the comparison | "…from the explosion and, from how far the blast wave shifted falling scraps of paper, estimated its yield as 10,000 tons of TNT, 48% of the official 21 kilotons" |
| style S16 | accept | Before you start had grown to 76 words (target 40–70) | "a first look at partial derivatives" → "partial derivatives" |
| style S17 | reject | the new clause says the unit of volume cancels; the next sentence says that only the physical ratio matters, so a gas starting ten times smaller does the same work; two different points | none |
| style S18 | accept | the guard-digit note attached to the units | "= 2.464 mol, kept to a fourth figure for the next step, where kJ/(kJ mol⁻¹) = mol" |

Counts: science 1 accepted; numbers 2 accepted, 1 rejected; style 18 accepted, 1 rejected; build 0. Deferred: none.
