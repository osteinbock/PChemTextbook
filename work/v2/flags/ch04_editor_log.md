# Chapter 4: fix editor log (version 2)

Chapter lead as fix editor (Opus 5.5, high effort), 2026-11-21/22, sandbox `sandboxes/v2c04`. Flags from
`work/v2/flags/ch04_{science,numbers,style,build}.json`.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| S1 (should-fix) | accept | Real: the next subsection's argument starts from the substance's entropy returning over a cycle, which is the result being extended | Last sentence of the OS [048] paragraph → "The Clausius statement, near the end of this section, extends the result to any working substance." |
| S2 (suggestion) | accept | The conclusion "three forms of one law" needs the link on the page | "…each implies the Carnot limit, which is ΔS_tot ≥ 0 for the two reservoirs." |
| S3 (suggestion) | no change here | Known and intended: the images agent replaces Fig. 4.6 after the merge (D10); listed in the changelog and the report | — |
| Y1 (should-fix) | accept | The new OS [046] sentence repeated the sentence before it | "The two adiabatic steps make this possible, because they change the temperature of the gas without any heat flow." |
| Y2 (should-fix) | accept | Same rule, missed sites in practice and solution files | 14 commas added (13 listed plus ch04_04_practice.tex:59) |
| Y3 (should-fix) | accept | Inserted clause separated "cycle" from "with a refrigerant" | "…runs not a Carnot cycle but a vapor-compression cycle, in which a refrigerant circulates in a closed loop; the reversed Carnot cycle sets the limit on its performance." |
| Y4 (should-fix) | accept | Counts wrong | Letter and changelog: 8 → 6 sentences; OS [042] Key idea 35 words |
| Y5 (suggestion) | accept | Plain message first | Letter: "these cuts partly pay for …; Section 4.3 is 60 words longer than in version 1 (4364 against 4304)" |
| Y6 (suggestion) | accept | Four "… gives" sentences in a row | PC-464 step reworded with varied shapes; rules still named |
| Y7 (suggestion) | accept | "its" had no clear antecedent | "In the later form of this scale, …" |
| Y8 (suggestion) | accept | Equation first, loose "its" | "Heat that passed by itself from the cold inside of a freezer to the warmer kitchen would lower the entropy of the freezer more than it would raise that of the kitchen (Eq. 4.7 with the direction of the heat reversed), and the total entropy would fall." |
| Y9 (suggestion) | accept for 4.4, keep 4.3 | 4.4 Key idea shortened to 32 words; the §4/§13 conflict goes to OS (question 5) | 4.4 Key idea: "…so heat capacities from a few kelvin upward, with the entropies of phase transitions, give absolute entropies and every reaction's standard entropy change." |
| Y10 (suggestion) | accept | 45-word sentence | Split: "…to its melting point. Comparing …, they found a residual entropy of …" |
| Y11 (suggestion) | accept | Two "We take … to be" sentences in three | "The system is closed, exchanging energy but no matter with its surroundings, and whatever it does, the surroundings receive the heat q_sur = −q." |
| Y12 (suggestion) | accept the record, no text change | The checker's recommended option: the 4.2 promise is delivered in 4.2; a pointer would add a second forward reference | Changelog "screened and left" entry |
| Y13 (suggestion) | no change here | Same as S3 | — |
| Y14 (suggestion, low confidence) | reject | "Entropy gained within each phase" is the reviewer's own wording (PC-633, V64 follow-up), and the caption's next sentence and panel (b) give the step at melting separately | — |
| B1 (suggestion) | accept | Long description over 150 words | Trimmed from 166 to 150 words; content kept (Debye extrapolation rising as T squared, shaded area = entropy within each phase) |
| Numbers | — | No flags | — |

Accepted 15 (science 2, style 12 counting Y9 and Y12, build 1); rejected 1 (Y14); no change, deferred to the images
agent 2 (S3, Y13); deferred to OS: none beyond the questions file (question 5 from Y9).
