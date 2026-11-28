# Editor log: Section 0.1 Units, constants and the size of things

Editor, sandbox `sandboxes/s01`, 2026-11-13. Prompt: `work/prompts/editor_common_v4.md` plus the
orchestrator's root-cause points. Files edited: `src/ch00_01.tex`, `src/ch00_01_practice.tex`,
`src/ch00_01_solutions.tex`, `compute/ch00/ch00_01.py`. No registry entries added.

## Root causes fixed once

- **Rule on powers (S2, P1).** The packet's wording ("a power with a non-integer exponent is a pure
  number") was wrong, not the writer's. Now: an exponent, like the argument of ln, log10 or exp, is a
  pure number; the units under a root or power follow the power (square root of m² s⁻² is m s⁻¹).
- **Prefix table caption (S1, N1, St1).** "From kilo upward and from milli downward the exponents step
  by three"; the script asserts it for all 24 prefixes; the fragment became a sentence; "three" is a word key.
- **N_A is not a factor equal to one (S3, P2, St12).** It changes the quantity (per photon to per mole);
  the kJ/J step is named as the factor equal to one.
- **Electronvolt (S4, N2, St13, P11).** "Exactly" now covers only 1.602176634 × 10⁻¹⁹ J; "multiplied by
  N_A, it becomes 96.485 kJ mol⁻¹ (rounded to five figures) for a mole of particles".
- **Significant figures (P7, St7, N3, B4).** The paragraph now says the doubt about 200,000 Pa is general
  and the book settles it by convention (every trailing zero counts); C0.2 prints 6.91 × 10³ kJ.
- **Weak-student steps (P3, P5, P6, P9, P13, P14, P15, P8).** Quick example divides mantissas to 0.005552
  and moves the decimal point; Example 0.1 shows 119.6 × 10⁻³; RT = (8.314)(298.15 K) = 2479 J mol⁻¹ with
  the kelvins cancelling; the cheeseburger as a two-factor chain; the long form 0.0000000001536 m and the
  direction of the point; base units moved before the kilogram paragraph.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | caption false (kilo to milli steps by 6 in the table, by 1 in the full list) | caption rewritten; script asserts the step for all prefixes |
| S2 | accept | dimensioned bases under roots are routine (Section 1.2) | rule restated: exponent and arguments of ln/log10/exp pure; units follow the power |
| S3 | accept | N_A carries mol⁻¹ and changes the quantity | sentence rewritten; kJ/J step named as the factor equal to one |
| S4 | accept | 96.485 is rounded; "kJ mol⁻¹ per mole" | eV sentence split |
| S5 | accept | single bond and single photon are per molecule | k_BT in both places |
| S6 | accept | mean O–H is not the threshold for the first bond | Your turn asks for the wavelength matching the mean; clause that the first bond takes more |
| S7 | accept | kJ J⁻¹ is a number; the slip is dropping it | "the units cancel to a bare number only when…"; P0.4(c) solution reworded |
| S8 | accept | K_cd, N_A, k_B are not all constants of nature | "seven constants", "fixed constants", "seven such constants" |
| S9 | accept | long description lost the sign | "the energy released by the combustion of methane" |
| S10 | accept | RT sets the scale, it is not the content | "sets the scale of" |
| N1 | accept | as S1 | as S1 |
| N2 | accept | as S4 | as S4 |
| N3 | accept | 6910 kJ reads as four figures | $6.91\times10^{3}$ kJ from mantissa/exponent keys, in math |
| N4 | accept | inputs justify three figures | 72.2% |
| N5 | accept | the quantity has a name | "relative standard uncertainty of" |
| N6 | accept | script hygiene | h and c exponents derived; 200,000 from commas(); 1000, 3 and 6 from the prefix table; ten unused keys dropped |
| B1 | accept | Factor column aligned two ways in HTML | column spec lrl |
| B2 | accept | text numerator in a math formula (LaTeXML warning) | C0.2 (b), (c) expressions wholly in math, split only at "=" |
| B3 | accept | stretched first line | the kcal ratio is now a short display |
| B4 | accept | as N3 | as N3 |
| P1 | accept | as S2 | as S2 |
| P2 | accept | as S3 | as S3 |
| P3 | accept | exponent rules never shown on a number | Quick example divides mantissas and exponents and renormalizes; rule paragraph covers a mantissa below 1; Example 0.1 shows 119.6 × 10⁻³ |
| P4 | accept | length, time and energy are not "far apart" | "how far each lies from the scale of everyday life" |
| P5 | accept | RT never computed | R to four figures and RT = 2479 J mol⁻¹ with kelvins cancelling |
| P6 | accept | direction of the decimal point not shown | long form 0.0000000001536 m and "ten places to the left" |
| P7 | accept | as St7 | as St7 |
| P8 | accept | J s in base units before base units | base-unit paragraph moved before the kilogram paragraph |
| P9 | accept | no chained conversion shown | cheeseburger kcal → kJ → MJ as a two-factor chain |
| P10 | accept | no prefixed unit raised to a power | P0.1(d): a cubic nanocrystal, 5.00 nm edge, in nm³, m³ and cm³ (set already has six items, so a part, not a new item) |
| P11 | accept | as S4 | as S4, with the multiplication by N_A stated |
| P12 | accept | as S5 | as S5 |
| P13 | accept | reading back loses a digit | 1000 K/298.15 K = 3.354; any entry stands for 1000 K divided by it |
| P14 | accept | name what cancels | seconds and meters named |
| P15 | accept | liter not given in m³ | "because a liter is 10⁻³ m³" |
| P16 | accept (part) | P0.4 kept as one units-check item; P0.6 wording is loose | P0.6 "of frequency ν and wavelength λ" |
| P17 | accept | rule stated three times | paragraph sentence shortened; box's last sentence cut |
| St1 | accept | as S1, plus fragment and "3" | caption sentence and word key |
| St2 | accept | parentheses in a heading read as a unit | "Constant (unit it defines)" |
| St3 | accept | serial comma | all listed places, plus alt text and long description |
| St4 | accept | US punctuation | commas inside the closing quotes |
| St5 | accept | spell out one to nine | "two" from a word key, text and solution |
| St6 | accept | as P4 | as P4 |
| St7 | accept | ambiguity vs. rule read as a contradiction | "In general… This book settles the question by convention" |
| St8 | accept | "fix" eleven times | "defined", "determines", "set", "sets", "defines" |
| St9 | accept | as N5 | as N5 |
| St10 | accept | awkward interrupter | reordered |
| St11 | accept | example proved nothing | "a watt second and a joule" |
| St12 | accept | as S3 (its suggested wording, a "factor equal to one", not used) | as S3 |
| St13 | accept | as S4 | as S4 |
| St14 | accept | as P17 | as P17 |
| St15 | accept | h and c redefined | definitions after Eq. 0.1 cut |
| St16 | accept | garden path | "For the red photons of the previous subsection," |
| St17 | accept | RT and k_BT values restated | opening states the scales without values; k_BT keys dropped |
| St18 | accept | dense run, hidden "respectively", repeated range | paragraph rebuilt: hydrogen bond and H–H only; the rest stays in the figure |
| St19 | accept | 50-word caption sentence, fragment | caption split |
| St20 | accept | "weighs"; closing contradicts 1000 K | "counts for less"; "298.15 K in this section unless another is given"; "Accordingly" |
| St21 | accept | first use of "amount of substance" is now here | "(often called the number of moles)"; Section 1.1's mention becomes a second one, for the chapter reader |

Counts: science 10 accepted; numbers 6 accepted; build 4 accepted; pedagogy 17 accepted (P16 in
part); style 21 accepted. Rejected 0; deferred 0.

## Not changed

- No historical image (the writer's K20 proposal needs a license read on the file page).
- Notation for the Chapter 0 batch, as in the writer note: Δν_Cs, K_cd, E_m, D(H–H), p*, M.
- Prose stats after editing: 3057 words, median 22, short openers 0, colons 0.7 per 1,000 words.

## Builds

- `compute/ch00/ch00_01.py` reruns cleanly; every `\val{s01-…}` in the three files is defined and
  every written key is used. `build_figures.ps1` finished; the figure is unchanged (long description
  and alt text only).
- Round 1 (print 44 min, HTML with `--timeout=2400` from a scratch copy of `build_html.ps1`): veraPDF
  PASS; no Overfull box (the prefix table fits after its heading became "Prefix"); the stretched kcal
  line is gone; HTML had one new math-parse warning, the cheeseburger display (result on the same
  line as a `\times` continuation). Fixed by giving the result its own aligned line.
- Fix-up round: LaTeXML "Conversion complete: No obvious problems" (the C0.2 warning of the draft
  is gone too); no unparsed math on Ch0.S1 or the solutions page; the Factor column is right-aligned
  in every row. Print: veraPDF `PASS … sandboxes\s01\book_print.pdf ua2`, no undefined references,
  no Overfull box; `column_gaps.py --pages 2-6`: 0 columns with a gap over 10%.
- axe (FILTER `/^(Ch0\.S1|Ch0|Ch0\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 17 pages, 68 runs,
  0 violations, no page wider than 320 px. `html/axe.min.js` removed.
- prose_stats: 3057 words (target 3,200), median 22, short openers 0, colons 0.7 per 1,000.
