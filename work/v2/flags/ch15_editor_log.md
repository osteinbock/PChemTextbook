# Chapter 15: lead's resolution of the checker flags (2026-11-22)

Checkers: science (a2590f4278b49f148), numbers (a769f02ee792f9b13), style (a026336f00de3706b), build
(a55a18f7bc5b5340d); all Opus 5.5, high effort. Flags: `work/v2/flags/ch15_{science,numbers,style,build}.json`.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | "of the time" is a time fraction along a trajectory, the picture PC-045 removes; the text gives the same 16% as a probability elsewhere | Example 15.3: "and a measurement finds the bond beyond the turning points with a probability of 16%" |
| numbers N1 | accept | P15.14 printed ω = 4.21 × 10¹² s⁻¹ gives 6.70, not the printed 6.69 | ω shown with one guard digit, 4.206 × 10¹² s⁻¹, and an assert that ω/2π reproduces ν (`ch15_03.py`) |
| numbers N2 | reject | D24 (a) asks for full precision rounded once; PC-031 named these three solutions for exactly these intermediate products (its reviewer's corrected values are the unrounded ones). The answers are unchanged, and a last-digit difference in a four-figure intermediate of a solution is what round-once accepts; the letter says so | — |
| numbers N3 | accept | The changelog quoted 6.9%, 7.42 pm and 6.24 pm, which the book never printed | Changelog rows corrected to 17%, 12.3 pm, 10.4 pm and 14% |
| style S1 | accept | Real misses of passes 1 and 2, one in the new C15.4(b) answer | Commas added in C15.4(b), C15.6(b), P15.14, P15.19, C15.7(b), the Fig. 15.2 and 15.4 alt texts and long descriptions (alt texts 149 and 150 characters, within the assert) |
| style S2 | accept | The split of PC-490 left two "only"s back to back | "one step is only hν" → "one step is hν" |
| style S3 | accept | "lies … from its equilibrium length" is an odd construction | "lies 12.3 pm from the minimum, 17% of its equilibrium bond length" |
| style S4 | accept | "amplitude of a classical bond" is loose and "how far the bond … stretches" brings back the stretching picture | "amplitude of a classical oscillator"; "sets the range of bond lengths of nitrogen in air" |
| style S5 | accept | The 15.1 written answer had 71 words, above about 60 | Shortened to 60 words; changelog count corrected |
| style S6 | accept | The PC-036 insertion interrupted the endless-wall paragraph and chained four clauses | Split into two sentences and moved to the end of the paragraph, after "and only then decays." |
| style S7 | accept | Same as science S1 | (see science S1) |
| style S8 | accept | Reusing A and B two sentences after B = 0 invites a misreading | Math note: "whose solution, with two new constants, is a straight line, ψ = C + Dx, which vanishes at both walls only if C = D = 0" |
| style S9 | accept | Letter quotes did not match the diff | Letter entries PC-490, PC-782, PC-036, PC-045, PC-693 and D24 updated to the final text |
| style S10 | accept | Two coordinated objects of "Explain" take no comma | "about the particle and why the assumption fails" |
| style S11 | reject | Untouched v1 text; "seven atoms, five carbons and two nitrogens" reads as an apposition in context, and no item asks for it | — |
| build B1 | defer (book level) | Pre-existing in v1: Eq. 15.6, unchanged, runs into its equation number at 320 px because `opchem.css` gives the number column 4em; tested with `--css "@media (max-width: 400px) { .ltx_eqn_eqno { width: 3em; } }"`, the FAIL becomes an OVERHANG. A style-file fix, which a chapter lead may not make; listed under "Needed elsewhere" and in `work/v2/questions/ch15.md` | — |
