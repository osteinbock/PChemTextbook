# Chapter 4 editor log: chapter reader's flags

Chapter editor, 2026-11-12. Flags from `work/ch04/flags_chapter.json` (checker "chapter"), resolved
in `sandboxes/c04`. Decisions given by the orchestrator were applied: methane's combustion enthalpy
only as the measured −890.7 kJ/mol; benzene and methanol transition data from the key Chapter 3
reads; a repeated example kept in the section that owns it per the packets; the point that a
system's entropy can fall made once (4.2's Common misconception) and referred to elsewhere; no
unsourced claim about CO's measured residual entropy.

Counts: 22 accepted, 1 rejected, 0 deferred. The notation batch
(`work/ch04/notation_proposals_ch04.md`) is not decided here; it goes to the part editor as a whole.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | One cup of coffee must have one set of conditions in 4.1 and 4.2 | `ch04_01.py`: coffee and room at 80.0 °C (353.2 K) and 20.0 °C (293.2 K), as 4.2 states them; C<sub>p,m</sub> of water printed as 75.33 (4.2's value); Your turn's ice water at 0.0 °C (273.2 K). Printed results unchanged (−2.83, +3.41, 0.58 J/K; 0.96 K; 0.25 J/K). 4.2's misconception now names "the cup of Example 4.1" (4.2 owns the whole cooling, 4.1 the first kilojoule between fixed temperatures) |
| C2 | accept | The point belongs to 4.2's Common misconception; 4.1 and 4.2 made it four times | 4.1: closing paragraph cut to one sentence that points to Section 4.2. 4.2: dropped "The entropy of the system alone may well fall…" before the box and the coffee sentence that ended the section |
| C3 | accept | 4.2 owns the one-step doubling (irreversible physical processes); 4.3 recomputed it at 300 K | 4.3's Clausius-inequality paragraph now cites 4.2's numbers through the `s42-ex-*` and `s42-iso-Rln2` values (298 K, 1.24 kJ, −4.157, 5.763, 1.606 J/K) and Eq. 4.2's `eq-ch04-ent-iso`; `s43-ir-*` removed from `ch04_03.py` |
| C4 | accept | Near-duplicate argon free-expansion exercises in 4.1 and 4.2; 4.2's text restated 4.1's conclusion | 4.2 exercise replaced by `exr-ch04-ent-adiab` (insulated argon expanding irreversibly from 4.00 bar, 300 K against 1.00 bar: T<sub>f</sub> = 210 K, ΔS = +4.11 J/K, reversible adiabat to 172 K for contrast), with solution and `ch04_02.py` values; 4.2 text now says the free expansion's total is the gas's own gain "as Section 4.1 found" instead of repeating the number and conclusion |
| C5 | accept | Orchestrator decision: −890.7 kJ/mol (registry `CH4.dHc_298_g_measured`, as 3.1 and 4.1) | 4.3 problem `exr-ch04-car-methane` gives Δ<sub>c</sub>H° = −890.7 kJ/mol citing Section 3.1; part (a) asks only the furnace's heat; solution rewritten; `ch04_03.py` reads the measured value, formation-enthalpy keys removed (electricity 391 kJ, heat pump 1.2 MJ, ratio 1.4, break-even COP 2.3 unchanged) |
| C6 | accept | Benzene and methanol sat under two keys; Chapter 3 reads `saturation_enthalpies` | `ch04_02.py` reads benzene and methanol from `saturation_enthalpies` (353.22 K, 30.75 kJ/mol; 337.63 K, 35.28 kJ/mol, as 3.1), and boiling points from the saturation tables (N<sub>2</sub> 77.35, NH<sub>3</sub> 239.83, water 373.12 K, Ar, CH<sub>4</sub>, H<sub>2</sub>, He) are printed with Chapter 3's two decimals; Trouton mean stays 85.7; figure and CSV regenerated |
| C7 | accept | The registry (`giauque-co-residual`) supports only "of the size R ln 2" | 4.4: dropped "the measured value is somewhat smaller, because the orientations are not quite random when they freeze" |
| C8 | accept | Italic n in the IUPAC form, as 4.2 prints it | 4.4 text, table, caption, Example title and exercises: `$n$-heptane`, `$n$-octane`; plain-text alt text and long descriptions unchanged |
| C9 | accept | The stub had no number and named chapters, not sections | `ch04_opener.tex` rewritten: Why it matters (69 words, the 2025 US coal fleet's 32.0% through `\val`, and the true zero and reaction entropies of 4.4); Before you start (sections 1.1, 1.2, 2.1–2.5, 3.1, 3.2 by `\ref`) |
| C10 | accept | R ln 2 is printed 5.763 everywhere else | `s44-co-Rln2` to three decimals (5.763); CO percentage unchanged (2.9%) |
| C11 | accept | Within 4.4 the vaporization jump was 118.8 from the table and 118.9 from the reaction entropies; 108.9 in 4.2 was not explained | `ch04_04.py` computes the two water-forming reaction entropies from the one-decimal entropies the table and text print (−163.3, −44.5), so their difference equals the table's 118.8; one sentence in 4.4 says 4.2's 108.9 J/(K mol) holds at the normal boiling point and for vapor at 1 atm |
| C12 | reject | 6.007 kJ/mol rounds to Chapter 3's 6.01; 4.2 needs the fourth figure for its 21.99 J/(K mol) and its problem sums, and the 0.01 K between triple point and normal melting point changes the enthalpy far below the last printed digit, so a qualifier would be a defensive hedge | none |
| C13 | accept | The quotient rule was taught in 4.1's Math note | 4.2 Math note points to 4.1's quotient rule instead of Section 2.2; 4.3 Math note reduces ln(a/b) = −ln(b/a) to a clause citing 4.1 and keeps the rule on equal powers |
| C14 | accept | 4.1 already computed two of four with the binomial coefficient | 4.4 Derivation: "4!/(2! 2!) = 6 ways by Eq. (binom), the count of the even split of four molecules in Section 4.1" |
| C15 | accept | The plain-words 1/T reason is 4.1's | 4.2's opening subsection: two sentences replaced by a clause citing 4.1; the 300 K/600 K numbers kept |
| C16 | accept | 4.3 recomputed Eq. (hotcold) term by term for the freezer of 4.1's exercise | 4.3 Clausius statement now cites Eq. `eq-ch04-spo-hotcold` with the heat reversed and keeps the one number (−0.53 J/K) |
| C17 | accept | Equations exist now that the sections are merged | Section pointers turned into `Eq.~\ref`: 4.2 (spo-double, spo-sur twice), 4.3 (spo-sur and spo-tot in the engine argument; spo-sur at T<sub>sur</sub>; ent-iso in the C3 paragraph), 4.4 (ent-trs, ent-heat, spo-sur-h; the restated definition of Δ<sub>r</sub>C<sub>p</sub>° replaced by Eq. `eq-ch03-cal-drcp`) |
| C18 | accept | The free expansion with q = w = 0 is in Section 2.5, not 2.2 | 4.1 cites `sec-ch02-dependence` |
| C19 | accept | The reader is not told that T<sub>sur</sub> is the T of Eq. (spo-sur) | 4.3: "(the T of Eq. `eq-ch04-spo-sur`)" at the first T<sub>sur</sub> |
| C20 | accept | The same S<sub>m</sub>° printed at one decimal in table and text and at two or three in exercises | `exr-ch04-thl-methane` (CH<sub>4</sub> 186.3, O<sub>2</sub> 205.2, CO<sub>2</sub> 213.8, H<sub>2</sub>O(l) 70.0; answer −242.9) and `exr-ch04-thl-diamond` (2.4, 5.7; ratio 2.4) at the table's one decimal; NO<sub>2</sub>/N<sub>2</sub>O<sub>4</sub> (not in the table) unchanged |
| C21 | accept | The caption's 40% follows the figure's whole-percent arrow labels; the text prints 40.2% | Figure caption 4.3: "turns about 40%" |
| C22 | accept | Chapter 3 prints the reaction enthalpy as −91.8 (2 × −45.9) | `ch04_04.py`: Δ<sub>r</sub>H° = 2 × (−45.9) = −91.8 kJ/mol, printed as 91.8 × 10<sup>3</sup> J/mol; ΔS<sub>sur</sub> = 308 and total 110 J/(K mol) at the three figures the enthalpy carries |
| C23 | accept | Two exercises asked for what the text had just worked | 4.3: the ship sentence removed from the Kelvin-statement paragraph (the exercise stays). 4.4: `exr-ch04-thl-co` now gives R ln 2 and asks only the share of CO's S<sub>m</sub>° (N<sub>2</sub>O, the flag's alternative, has no registry entropy, and the registry is not edited here) |

## Builds and checks

- Compute scripts `ch04_01.py`–`ch04_04.py` rerun; all asserts pass; `build_figures.ps1` rebuilt
  every figure (Trouton figure inspected).
- Print build: blocked in the sandbox by a pre-existing bug outside Chapter 4. `opchem-print.sty`
  (commit c3a090a, "print headings no longer hyphenate") puts `\hyphenpenalty=10000` inside the
  `\@startsection` style argument, which the tagging kernel parses as key-value input ("Misplaced
  '=' in key-value input", first `\section` of Chapter 1). The style file is not a Chapter 4 file
  and was not edited; writing `\hyphenpenalty 10000 ` (no `=`) fixes it. Chapter 4 was validated in
  a scratch copy with that one line changed: three passes, no undefined references, veraPDF
  `PASS book_print.pdf ua2`.
- HTML build (sandbox, unpatched): completed. axe-core audit of the 14 Chapter 4, solutions and
  index pages (FILTER `^(Ch4(\.S\d+|\.Sx\d+)?|Chx\d+(\.Sx\d+)?|idx)\.html$`), 56 runs at 320 px and
  1000 px, details closed and open: 0 violations, no horizontal overflow at 320 px.
