# Editor log: Section 5.1 Helmholtz and Gibbs energies

Editor, 2026-11-12. Sandbox `sandboxes/s51/`. Files changed: `src/ch05_01.tex`,
`src/ch05_01_exercises.tex`, `src/ch05_01_solutions.tex`, `compute/ch05/ch05_01.py` (and its
output `compute/out/ch05_01.tex`). Nothing else edited.

Points raised by two or more checkers, fixed at the root: the methane fuel-cell reason in E6
(science S1, pedagogy P1), the condition on ΔG = −TΔS_tot (science S3, style S7), the methanol
"half" reasoning (science S4, pedagogy P6, style S18), the entropy of formation weighted by
coefficients (science S5, pedagogy P5), the P2(c) constant-volume wording (science S6, pedagogy
P11), the long-description minus sign (science S7, numbers N3, style S19, build B2), the alt-text
length (style S20, build B3), the third pointer to Section 5.3 (style S17, pedagogy P9).

## Science (`flags/science.json`)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | The stated reason was wrong: methane loses more entropy than hydrogen (−242.9 vs −163.3 J K⁻¹ mol⁻¹); the higher limit comes from the larger heat of combustion | E6 solution: says the reason is not a smaller entropy loss, prints both entropies, −TΔcS° = 72.4 kJ mol⁻¹, and the ratio of the heats of combustion (3.1); new keys `s51-e6-S`, `s51-e6-TS`, `s51-e6-ratio`, with an assert that methane's ΔcS° is more negative |
| S2 | accept | Key idea read without context omits the condition | "a change can run by itself only if" |
| S3 | accept | ΔG = −TΔS_tot needs expansion work only | Sentence before the equation: "At constant temperature and pressure, with expansion work as the only work, the heat is ΔH" |
| S4 | accept | The gas count does not give "half"; the larger heat of combustion is most of the reason | Methanol paragraph: the gas count now explains only that less entropy is lost; new key `s51-mo-TS` (24.2 kJ mol⁻¹) shows that the heat that must leave is a small part of a much larger heat of combustion; "accordingly" replaced |
| S5 | accept | Element entropies must be weighted by their coefficients | "each multiplied by its amount in the formation reaction"; symbol Δ_fS° attached to the words |
| S6 | accept | Δ_cA° refers to standard states, not a real rigid-vessel run | P2(c) asks which standard value is larger, −Δ_cA° or −Δ_cG°, each between standard states; solution (c) reworded to match |
| S7 | accept | Hyphen-minus in literal text | Long description writes negative values as "minus …" (helper `words()`), matching "minus 80" |

## Numbers (`flags/numbers.json`)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | 179000 and 44000 read as six and five significant figures | `s51-ex-Hk` = 1.790e5 and `s51-e3-Hk` = 4.40e4 (helper `sci()` built on the shared `sig()`); siunitx prints them in scientific notation |
| N2 | accept | 5.1 cited Section 4.3 beside a Carnot limit 4.3 never prints | The comparison now uses 4.3's steam plant, 866 K and 311.5 K, 64.0%, computed from the same registry entries and rounding as `ch04_03.py` (assert 64.0); text names the plant |
| N3 | accept | Same as science S7 | As S7 |
| N4 | accept (modified) | The orchestrator asks 5.1 to print the same ΔvapS° of water as Chapter 4; Section 4.4 prints 118.8 | E3 now gives the entropies as Section 4.4's table does, 70.0 and 188.8 J K⁻¹ mol⁻¹ (new keys `s51-e3-Sl`, `s51-e3-Sg`), so ΔvapS° = 118.8 follows from the printed inputs; crossover still 370 K. The checker's root point (4.4 double-rounds) is for the chapter reader |
| N5 | reject | No error in 5.1; a book-wide choice of S° precision belongs to the chapter reader; 5.1's one-precision table rule keeps ΔrH° of the lime reaction at 179.0 | None; passed on in this log for the chapter reader (4.4's lime problem prints 178.97 and 1207.40) |
| N6 | accept | JSON dropped the source's trailing zeros | Entropies printed with the decimals of their stated uncertainty (helper `sdec()`; Fe₂O₃ to 0.001 as JANAF prints): 28.30, 197.660, 130.680, 87.400; multiples 56.60 and 592.980 in the P1 solution |
| N7 | accept | The check was circular for five species | Asserts now use JANAF's tabulated 86.600, 163.184, −105.445, 51.258, 97.787; nothing printed changes |
| N8 | reject | The registry convention stores no ΔfG°, and the registry agent listed calcite, CaO, benzene and methanol as "derived only"; adding a tabulated value needs a source read, which is the registry agent's job | Script comment states that the four are derived only; suggestion passed to the registry agent |
| N9 | accept | The columns agree to the table's rounding, not exactly (CO) | "agree exactly" → "agree" in the table note |
| N10 | accept | Two values of RT at 298.15 K in one section | P2 solution uses `s51-RT3` (2.48); `s51-p2-RT` removed; 2 × 2.48 = 4.96 asserted |
| N11 | accept | A tenth of a kelvin on a rough estimate | P1 crossovers printed to whole kelvins (910 K, 2312 K) |

## Style (`flags/style.json`)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | "Maximum non-expansion work" is verbatim an Atkins subsection heading (title rule, OS standing approval) | Heading renamed **"Work other than expansion"** |
| S2 | reject | "Standard Gibbs energies of formation" is the standard name of the quantity; kept under the title principle of 2026-11-12, as the orchestrator instructed | None |
| S3 | accept (partial) | Two of the long multi-clause sentences split as suggested | Derivation assumptions and the fuel-cell/Carnot sentence split; the Math note split under S5; glucose sentence left |
| S4 | accept | "is the step" read as a contradiction | Math note rewritten (with S5 and pedagogy P2): "Adding pV … traded volume for pressure …; subtracting TS trades entropy for temperature in the same way" |
| S5 | accept | Four-clause chain | Split into "… but entropy is hard to hold fixed in a laboratory." and a separate sentence for A and G |
| S6 | accept | H = U + pV stated twice | "where H is the enthalpy" |
| S7 | accept | The slogans equated G with total entropy | "A change in Gibbs energy is the change in total entropy in another form"; "A fall in Gibbs energy is that rise in total entropy, counted from the side of the system" |
| S8 | accept | "it exceeds it" | "the work exceeds the heat" |
| S9 | accept | Causal link left to the reader | "Because one and a half moles of gas become a liquid, … by at least that amount" |
| S10 | accept | "perfect cell" is vague | "a cell that runs reversibly" |
| S11 | accept | Comma doing a colon's job | Lead sentence split |
| S12 | accept | Elliptical "ends as one" | "and the product is one mole of gas" |
| S13 | accept | A mixture has no direction | "the direction in which it reacts" |
| S14 | accept | T and S redefined after Eq. 5.1 | "where U is the internal energy of the system" |
| S15 | accept (resolved with pedagogy P3) | Term used before its bold definition | `\term{standard reaction Gibbs energy}` moved to its first use (ozone), with a one-clause definition; the later sentence leads into Eq. eq-ch05-gib-rg without the term |
| S16 | accept | Signs stated before the Math note and again in it | "negative for reactants and positive for products" dropped before the Math note |
| S17 | accept | Third pointer to Chapter 5 sections | ", which Section 5.3 refines" dropped in the Worked example |
| S18 | accept | Methanol is not in the table | "follow from Gibbs energies of formation" |
| S19 | accept | Same as science S7 | As S7 |
| S20 | accept | Alt text 177 characters | "Graph against temperature for calcium carbonate decomposition: the reaction Gibbs energy, enthalpy minus T times entropy, crosses zero at 1117 K." (146 characters; asserted ≤ 150 in the script) |
| S21 | accept | Odd preposition | "through many steps" |

## Pedagogy (`flags/pedagogy.json`)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Same as science S1 | As science S1 |
| P2 | accept (partial) | The note gave outcomes, not the move | Math note (four sentences) now names the pairs (T with S, p with V, each product an energy), says that adding pV traded V for p and subtracting TS trades S for T. Why U suits fixed S and V is left to Section 5.2, which the note points to; the extra argument would push the note past four sentences |
| P3 | accept | Δ_rG° used two pages before its definition | Defined at first use (ozone generator) with the `\term`, and a pointer to Eq. eq-ch05-gib-rg below |
| P4 | accept | Ozone values not reproducible from the section | Ozone, O₃(g), added to the formation table (keys existed); `s51-tab-npos` now counts five positive entries (not printed) |
| P5 | accept | Same as science S5 | As science S5 |
| P6 | accept | Same as science S4 | As science S4 |
| P7 | accept | The sign change that reverses the inequality was not named | "we replace q in Eq. … and multiply both sides by −1, which reverses the inequality" |
| P8 | accept | Summing the inequality was not named | Derivation: "Adding the inequality over all the small steps keeps its direction, and the dS add up to ΔS." |
| P9 | accept | Same as style S17 | As style S17 |
| P10 | accept | No exercise practices ΔG = −TΔS_tot | E2(c) added: ΔS_sur = −191.5, ΔS_tot = −15.8 J K⁻¹ mol⁻¹, −TΔS_tot = +4.7 kJ mol⁻¹ = Δ_rG°; new keys `s51-e2-Ssur`, `s51-e2-Stot` (and magnitudes), asserted equal to Δ_rG° |
| P11 | accept | Same as science S6 | As science S6 |

## Build (`flags/build.json`)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | `\ref` to an exercise does not resolve in HTML | P2(b) now reads "from the exercise on the methane fuel cell" (named in words, as instructed; no `\ref` to an exercise remains) |
| B2 | accept | Same as science S7 | As science S7 |
| B3 | accept | Same as style S20 | As style S20 |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 7 | 0 | 0 |
| Numbers | 9 | 2 | 0 |
| Style | 20 | 1 | 0 |
| Pedagogy | 11 | 0 | 0 |
| Build | 3 | 0 | 0 |

## Deferred to the editor-in-chief (not flags; notation questions from the writer note)

1. *w*<sub>nonexp</sub> (non-expansion work done **on** the system) and *w*<sub>exp</sub> (expansion
   work, used in the Derivation so that *w* = *w*<sub>exp</sub> + *w*<sub>nonexp</sub>): proposals
   for `notation.md` §9. Used as the packet prescribed; awaiting the batch decision.
2. Δ<sub>f</sub>*S*° (entropy of formation), used in the text and E1 under the §1 process-subscript
   convention; confirm it needs no separate entry.
3. Heading rename "Maximum non-expansion work" → "Work other than expansion" applied under the
   standing title approval; for the record (OS approval of the wording).

## Builds and checks (after editing)

- `compute/ch05/ch05_01.py` rerun (all asserts pass); `build_figures.ps1` ran (lime figure data
  unchanged; only alt text and long description changed).
- `build_print.ps1`: no undefined references, no overfull boxes; veraPDF
  `PASS …\sandboxes\s51\book_print.pdf ua2`.
- `build_html.ps1`: complete; no `ltx_missing_label` in any page.
- axe (`audit_all.js`, FILTER `/^(Ch5\.S1|Ch5|Ch5\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  11 pages, 44 runs, 0 violations, no 320 px overflow; `axe.min.js` removed afterward.
- `prose_stats.py`: 3,941 words, median sentence 22, 0 short openers, 0.3 colons per 1,000 words,
  0 short pairs.

## For the chapter reader

- Section 4.4 prints the water vaporization entropy as 118.8 from rounded table entries; 5.1 now
  matches it (E3). If 4.4 is changed to 118.9 (numbers N4's root fix), E3's inputs `s51-e3-Sl/Sg`
  should go back to full precision.
- S° precision differs between 5.1 (registry precision) and 4.4's table (0.1); 4.4's lime problem
  prints ΔrH° = 178.97 and ΔfH°(CaCO₃) = 1207.40 against 5.1's 179.0 and −1207.4 (numbers N5).
