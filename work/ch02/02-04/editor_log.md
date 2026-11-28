# Editor log: Section 2.4 Adiabatic changes

Editor run, 2026-11-11, sandbox `sandboxes/s24`. Flag IDs are prefixed with the checker, because
the science and style files both use S1, S2, ... Several flags report the same problem; each is
logged, and the shared fix is described once and referenced.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| science/S1 | accept | Long description said the adiabat is "steeper everywhere"; false beyond about 11.6 L | `ch02_04.py` s24-fig-long: "steeper than the isotherm where the two cross at state i" (fix A) |
| science/S2 | accept | 7/5 stated for every linear molecule, then CO2 contradicts it | Sentence now names the condition (vibrations take up no energy, such as nitrogen) (fix B) |
| science/S3 | accept | Misconception box sentence had no main clause | "When ..." to "Suppose that ..." (fix C) |
| science/S4 | reject | "Roughly" already marks the lead's number as an estimate, and the section quantifies both corrections later; adding a hedge would be defensive | none |
| science/S5 | accept | A lower bound cannot be "in good agreement"; the claim after unquantified wall losses rested on the bound | Sentence now states the bound flatly: the air exceeds 799 K at the end of the stroke, well above the autoignition range (fix D) |
| science/S6 | accept | Reason for equal integrals was vague | Math note: equal at every small step, so equal totals (merged with style/S6) |
| numbers/N1 | accept | Same as science/S1 | fix A |
| numbers/N2 | accept | Printed factors gave -5.19 kJ, printed answer -5.18 kJ | s24-e3-dT printed with one guard digit (-207.7 K) |
| numbers/N3 | accept | Printed factors gave 2.97 kJ/mol, answer 2.98 | s24-p2-dT printed with one guard digit (143.4 K) |
| numbers/N4 | accept | 288.15 - 278.4 printed as 9.7 | s24-qe-dT computed from the printed temperatures (9.8 K), Decimal, half up |
| numbers/N5 | accept | bar L to kJ conversion not shown in the P1 check | Solution shows -13.4 bar L = -1.34 kJ, "one bar liter is 100 J" (new keys s24-p1-pdV, s24-barL-J) |
| numbers/N6 | accept | Linear-molecule exponents printed with air's keys | New keys s24-gm1-lin, s24-rcp-lin; used in the text (fix B) and solutions of E1 and E5 |
| numbers/N7 | defer | Table and section locators of the U.S. Standard Atmosphere 1976 are unverified; nobody could open the report | none; registry `_note` left in place |
| numbers/N8 | accept | Same as science/S3 | fix C |
| style/S1 | accept | Same as science/S3 | fix C |
| style/S2 | accept | Same as science/S1 | fix A |
| style/S3 | defer | Section title is the outline's, approved by the editor-in-chief | none |
| style/S4 | accept | 61-word sentence | Split into two sentences as suggested |
| style/S5 | accept | 43-word stacked sentence, "In general" filler | Split as suggested |
| style/S6 | accept | 43-word Math note sentence | "First, ... Then ..." as suggested |
| style/S7 | accept | Lead defined "adiabatic" again and repeated the Key idea | Sentence deleted; next sentence now reads "changes reversibly and adiabatically" |
| style/S8 | accept | "Accordingly" introduced a definition | "accordingly" deleted |
| style/S9 | accept | Sentence opened with a cross-reference | "Once the work is known, Eq. ... gives ..." |
| style/S10 | accept | Sentence opened with a cross-reference | "Substituted into Eq. ..., this ratio gives" |
| style/S11 | accept | Sentence opened with a cross-reference | "In Figure ... an adiabat and an isotherm pass through ..." |
| style/S12 | accept | Sentence opened with a cross-reference | "Because the pressures are what we know, Eq. ... is then the natural tool." |
| style/S13 | accept | Vague attribution and misused verdict phrase | fix D |
| style/S14 | accept | "This rate" pointed to no rate | "cools by about 9.8 K for every additional kilometer" (s24-qe-dT) |
| style/S15 | accept | Generic exponent k collides with the rate constant | Power rule stated with V^-1 and V^-gamma (merged with pedagogy/P3) |
| style/S16 | accept | Bridge sentence announced the Math note | Sentence deleted |
| style/S17 | accept | "Reasons act" is an odd word choice | "both effects reverse" |
| style/S18 | accept | "Well below" without the number the table holds | CO2 ratio printed (s24-tab-co2-g) |
| style/S19 | accept | Reversibility claim had no number | Names the speed of sound, 347 m/s in air at 300 K (new key s24-sound, sqrt(gamma R T/M) from registry values) (merged with pedagogy/P8) |
| style/S20 | accept | Referent of "did" unclear | "the one-step isothermal expansion of Section 2.2 does less work than the reversible one" |
| style/S21 | accept | Derivation title repeated the subsection heading | Retitled "Temperature and volume in a reversible adiabatic change" |
| style/S22 | accept | Work does not come out of a heat capacity | E1(c) solution reworded as suggested |
| pedagogy/P1 | accept | Key idea implied every expansion cools | "cools when it does work as it expands" |
| pedagogy/P2 | accept | Three power rules used without being named | Three-sentence Math note before the pressure forms; each use names its rule; (gamma-1)/gamma step shown |
| pedagogy/P3 | accept | Slope algebra skipped | Two align* displays show each slope step by step |
| pedagogy/P4 | accept | "Standard atmosphere" reads as the pressure unit | "the U.S. Standard Atmosphere, a reference model of average conditions in the air" |
| pedagogy/P5 | accept | Linear case skipped the heat capacities | C_V,m = 5/2 R, C_p,m = 7/2 R stated, exponent 2/5 (fix B) |
| pedagogy/P6 | accept | The "because" clause restated the rule | Clause deleted; rule stated plainly |
| pedagogy/P7 | accept | Delta U = w taught again as new | Recalled in a clause with "as Section 2.1 showed"; display removed |
| pedagogy/P8 | accept | Fast (adiabatic) and slow (reversible) looked contradictory | Two sentences make the two rates explicit (with style/S19) |
| pedagogy/P9 | accept | Same as style/S14 | see style/S14 |
| pedagogy/P10 | accept | Table invites C_p - C_V = R, which CO2 misses | Table note: real gases not quite ideal at 1 bar, difference exceeds R most for CO2 (by 2%, s24-tab-co2-dpct) |
| pedagogy/P11 | accept | Area quoted as negative w | Quoted as -w with the magnitude keys, as Section 2.2 does |
| pedagogy/P12 | accept | Equation for the one-step final temperature not shown | Clause added that a chapter-end problem derives it (showing it would give away P1(a)) |
| pedagogy/P13 | accept | "Which gas" ambiguous | E4(c) reworded as suggested |
| pedagogy/P14 | reject | The text treats the atmosphere (Quick example and cloud paragraph) and exercise contexts already vary; replacing an exercise is a rewrite beyond a minimal fix | none |
| pedagogy/P15 | accept | Same as science/S3 | fix C |
| pedagogy/P16 | accept | Same as style/S9, S10, S12 | see those |
| build/B1 | accept | Inline math 327 px wide in the E2.19 solution | Product split into two inline pieces |
| build/B2 | accept | Same as science/S1 | fix A |
| build/B3 | accept | Same as science/S3 | fix C |
| build/B4 | accept | CSV heading typed 300 K | Heading formatted from fg_T |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| science | 5 | 1 | 0 |
| numbers | 7 | 0 | 1 |
| style | 21 | 0 | 1 |
| pedagogy | 15 | 1 | 0 |
| build | 4 | 0 | 0 |
| total | 52 | 2 | 2 |

## Deferred to the editor-in-chief

1. **Title (style/S3).** "Adiabatic changes" matches Atkins's Topic 2E title word for word; the
   outline's Part I title check covered Atkins Focus 1 only. Rename in the outline (for example
   "Expansion and compression without heat")?
2. **Registry locators (numbers/N7).** The table, section and page locators for the U.S. Standard
   Atmosphere 1976 entry need someone to open the printed report (NTRS PDF exceeds the fetch
   limit, DTIC returns 403). The values themselves reproduce the standard's 89,874.6 Pa at 1 km.
3. **Not a flag, from the writer's note:** `formatting.md` §5 lists an In practice box
   (`\begin{practice}`), but neither style file defines it, so the cloud case is a Quick example.
   Add the environment?

## After editing

- Compute script rerun; `build_figures.ps1`, `build_print.ps1`, `build_html.ps1` all completed.
- veraPDF: `PASS ...\sandboxes\s24\book_print.pdf ua2`; no overfull boxes in the log. Section pages
  rendered and inspected (new Math note and slope displays set cleanly).
- axe-core (`audit_all.js`, FILTER `/^(Ch2\.S4|Ch2|Ch2\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  7 pages, 28 runs, 0 violations, no overflow at 320 px (B1's solutions-page overflow is gone).
- prose_stats: 2,362 words (below the 2,560 lower edge; the scope is covered, not a floor), median
  sentence 21 words, 8 short sentences (3.4 per 1k), 1 colon (0.4 per 1k), no short pairs. Two short
  openers counted: the lead's "A diesel engine has no spark plug." and a false positive, the tool
  splitting "In the U.S. Standard Atmosphere, ..." at "U.S.".
