# DE-F2 fix log: DE-K2 flags, German 2.1.1, Chapters 14-27

Agent DE-F2 (claude-opus-5-5), 2026-11-25. Flags from `work/v211/flags/DE-K2.json` (0 errors, 5 should-fix,
7 suggestions). Each "now" string replaced exactly with the proposal using the Edit tool; no `\val`, `\SI`, `\ref`,
label or math span touched; no LaTeX structure changed; no build run (the whole-book build follows).

| Flag | Severity | File | Result | Reason |
| --- | --- | --- | --- | --- |
| K1 | should-fix | ch14_04.tex | applied | "Sie" pointed to the states; the English calls the momentum densities Gaussians. |
| K2 | should-fix | ch15_02.tex | applied | "Sie" attached to "Barriere"; the English computes the wavefunction exactly. |
| K3 | should-fix (medium) | ch19_03.tex | applied | Checked against book/src/ch19_03.tex: "the energy needed to reach one state of the ion from the molecule, taken between their lowest vibrational levels". The proposal gives that sense; "gemessen" wrongly said the levels are measured, while the next sentence says they are calculated. |
| K4 | should-fix | ch24_01.tex | applied | Apposition without a noun to agree with; English "(a chosen range)"; short sentence per stil_de §7. |
| K5 | should-fix | ch26_03.tex | applied | "ihre" read as the dotted curve's; English "their sum with ln 4" means the three plotted terms (mass, vibration, zero point). |
| K6 | suggestion | ch26_02.tex | applied | English has one error bar ("error bar, the uncertainty stated for ice"). |
| K7 | suggestion | ch20_02.tex | applied | "steht gegen" is a calque; "ist gegen ... aufgetragen" is the German form. |
| K8 | suggestion | ch19_01.tex | applied | "Dazu stehen" is odd; "Die Tabelle nennt" is the stil_de §7 form. |
| K9 | suggestion | ch16_01.tex | applied | Trailing apposition after the verb; split into a short sentence. |
| K10 | suggestion | ch22_01.tex | applied | "Es ist" had no clear subject; "Die Probe ist" names it. |
| K11 | suggestion | ch19_03.tex | applied | Fixed tag "Schema, nicht maßstabsgetreu." (stil_de §7). |
| K12 | suggestion | ch17_03.tex | applied | Same as K11. |

Applied 12, rejected 0. Files changed (translations/de/src/): ch14_04, ch15_02, ch16_01, ch17_03, ch19_01, ch19_03,
ch20_02, ch22_01, ch24_01, ch26_02, ch26_03 (.tex).
