# Fix log, Chapter 1 (version 2)

The four checkers could not be started: the Agent tool refused every start (limit of 20 concurrent agents, reached
by the other overnight leads; tried at about 23:08 and again at 23:31 ET, and the tool's message says not to retry).
The lead ran the four checks itself (flag files `ch01_{science,numbers,style,build}.json`, each marked as such) and
resolved the flags below. A fresh check by independent agents is still owed before or after the merge; see
`work/v2/questions/ch01.md`.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| B1 | accept | the one-line cubic of Example 1.4 is 364 px wide at a 320 px viewport | v1 line break restored; pass-15 changelog row amended (only the `pV_m^3` display stays joined) |
| S1 | accept | one 45-word Method sentence with the step at its end | split into two sentences: steps, then the constants and their values |
| S2 | accept | placeholder in the PC-136 letter entry | value 0.0377 L mol⁻¹ given |

The rows above resolve the lead's own self-check flags (now `ch01_*_self.json`).

## Independent checkers (2026-11-22)

Flags of `ch01_science.json`, `ch01_numbers.json`, `ch01_style.json` and `ch01_build.json`, resolved by the lead as
fix editor. Accepted 12, rejected 0, deferred 1 (to book level).

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | "were obtained in this way" (straight line) sat oddly beside the new table note naming two fits | "The values in Table 1.3 are the intercepts of such plots." |
| numbers N1 | accept | Example 1.1 printed R = 0.0831446 while Section 1.1 states 0.083145 twice; two values of one constant in one section | Example 1.1 uses the stated R; RT = 24.9435 (exact for that R, not a rounded value fed back); n 0.080182 → 0.080181 mol; key `s11-R-lbar6` removed; M and the 0.1% unchanged |
| style S1 | accept | b defined as the excluded volume per mole twice in five lines | "The constant b comes out close to the molar volume of the liquid, in which the molecules almost touch." |
| style S2 | accept | the critical-opalescence paragraph ran on from the paragraph before Eq. 1.27 | blank line before it |
| style S3 | accept | "The constants come from the critical constants"; "guard digits" applied to a, which prints as in the table | "The van der Waals constants follow from the critical data of Table 1.4 by Eq. 1.28; we use a = …, as in the table, and b = …, with two guard digits." |
| style S4 | accept | D23 missed | "On the summit of Mount Everest, the air pressure" |
| style S5 | accept | D23 missed | "At a peak of a smooth curve, the tangent" |
| style S6 | accept | D23 missed | "In the virial expansion, the small quantity" |
| style S7 | accept | D23 missed | C1.2 solution "By Eq. 1.6, each partial pressure" |
| style S8 | accept | D23 missed in the rewritten long description | Fig. 1.10 long description: "(the lower band), Z falls", "(the upper band), Z stays" |
| style S9 | accept | two changes not mentioned in the letter | letter line for pass 15 and the C1.8(c) serial comma |
| build B1 | accept | Example 1.1 display for n 2 px wider than its container at 320 px (longer guard-digit RT) | the numerical fraction on its own line (three-line align*) |
| build B2 | defer (book level) | three displays overhang at 320 px exactly as in the v1 build; not caused by this edit | none; for the book-level OVERHANG decision |
