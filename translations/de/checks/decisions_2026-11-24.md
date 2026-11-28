# OS's decisions on the German edition, applied (editor, 2026-11-24)

Brief: `agents/decisions_brief_2026-11-24.md`; list: `checks/open_decisions_2026-11-23.md`. Editor role, Opus 5.5 high.
Only what a decision names was changed; no `\val`, `\SI`, label, `\ref` or `\term` was touched.

## Changes

| # | Decision | File | Old → new |
| --- | --- | --- | --- |
| 1 | Quellen: one German sentence, notes stay English | `backmatter/strings_back.py` (DATA_PROSE, intro of "Quellen") | sentence added after "… die Seite oder Tabelle.": "Die Quellen sind englischsprachige Dokumente; ihre Titel und die Anmerkungen zu den Fundstellen bleiben deshalb englisch." No note translated |
| 2 | Scope the "never" rules for Effizienz and Flasche | `spec/termbase_de_book.md` | row "flask": "nicht: Flasche" scoped to lab glass, gas cylinder excepted; row "canister": scoped to the Chapter 10 methane canisters; new row "(gas) cylinder → Gasflasche, kurz Flasche"; row "efficiency" scoped to heat engines and energy conversion; new row "transfer efficiency (FRET) → Transfereffizienz, kurz Effizienz". No occurrence changed |
| 3 | Preface: drop the title-check sentence | `src/frontmatter_preface.tex` | "Die Titel der Kapitel und Abschnitte wurden mit den Inhaltsverzeichnissen der gängigen kommerziellen Lehrbücher verglichen, … Abbildungsentwürfe übernehmen." deleted; the paragraph now runs "… und Barrierefreiheit. Danach erledigten …". English preface unchanged |
| 3a | Preface (coordinator, OS-approved 2026-11-24) | `src/frontmatter_preface.tex`, "Zur deutschen Übersetzung" | "aus der englischen Version~2.0." → "Version~\opchemversion." (number from `book/src/frontmatter_version.tex`) |
| 3b | Preface (coordinator, OS-approved 2026-11-24) | same | "eine unabhängige Sprachprüfung sowie Build-Prüfungen" → "eine unabhängige Sprachprüfung, eine Prüfung auf flüssiges Deutsch sowie Build-Prüfungen" |
| 4 | Instructors' note: German source paths; copyright DOI unchanged | `src/frontmatter_instructors.tex` | one sentence added at the end of "Woraus das Buch besteht", second paragraph: German edition under `translations/de/` (text `src/`, figure texts `strings/`, term base and style rules `spec/`, `build_de.ps1`, `BUILD.md`); source comment updated. `frontmatter_copyright.tex` unchanged (2.1 version DOI, same Zenodo record) |
| 5 | "frontal" (Ch. 19): keep | none | no change |
| 6 | "freies Paar" in labels, full form in alt texts | `strings/ch20_01.py` checked; `spec/termbase_de_book.md` row "lone pair" | alt text, long description and CSV already say "freies Elektronenpaar"; labels keep "freies Paar". Term-base row records the rule. No text change |
| 7 | "Linear, Rotationen" → "Lineare Funktionen, Rotationen" if it fits | `src/ch21_02.tex` (Tables 21.x, C2v and C3v) | both table heads changed; see build note |
| 8 | Fingerprint-Bereich, bemaltes Bienenstockbrett: keep | none | no change |
| 9 | radiative → strahlend / Strahlungs-; Ratengleichungen in photophysics | `src/ch23_02.tex` | "die radiative Geschwindigkeitskonstante" → "die strahlende Geschwindigkeitskonstante" (5 places: lines 157, 193, 204, 208, 214); "der radiative Anteil" → "der Strahlungsanteil" (182) |
| 9 | | `src/ch23_03.tex` | "Geschwindigkeitsgleichungen (in der Laserphysik Ratengleichungen genannt) zeigen" → "Ratengleichungen zeigen" |
| 9 | | `src/ch23_03_practice.tex` | "Geschwindigkeitsgleichung" → "Ratengleichung" (P23 three-level laser, C23 bleaching; 2 places) |
| 9 | | `src/ch23_02_solutions.tex` | "lautet die Geschwindigkeitsgleichung" → "lautet die Ratengleichung" (steady-state quenching) |
| 9 | | `spec/termbase_de_book.md` | new rows "radiative; nonradiative" and "rate equation (photophysics) → Ratengleichung" (scoped exception to "nie Rate") |
| 10 | Relaxationsrate: scoped term-base exception | `spec/termbase_de_book.md` | new row "relaxation rate (NMR) → Relaxationsrate", exception to "nie Rate" (stil_de.md §3) and "nicht: Reaktionsrate", Chapter 24 and data collections only. No text change |
| 11 | Abzählregel book-wide | `src/ch25_01.tex` (2), `src/ch25_02.tex` (1), `src/ch25_03.tex` (1), `src/ch18_04_practice.tex` (1) | "Multiplikationsregel" → "Abzählregel" (5 places; same gender, no other change); 0 left in src/ and strings/. Term base: new row "counting rule → Abzählregel; nicht: Multiplikationsregel". Tuples keep their commas |
| 12 | Keep the Übergangszustand bridge; "statistische Thermodynamik" as the field's name | `src/ch25_01.tex`, `src/ch26_01.tex` | "in der ganzen statistischen Mechanik" → "… statistischen Thermodynamik"; "Die statistische Mechanik nimmt an" → "Die statistische Thermodynamik nimmt an"; 0 "statistische Mechanik" left. Term base: new row "statistical mechanics → statistische Thermodynamik". Bridge row unchanged |
| Extra | Fig. 1.6 "Anziehung" label and stick | `strings/ch01_03.py` | already applied on 2026-11-23 (commit f551a0a8: stick and label 0.3 units left, `\draw[lead] (1.6,-0.8) -- (1.85,-1.35)`). Reran `run_de.py ch01_03 --look` and looked: the label sits beside the right flank of the well, no overlap. No further change, so Chapter 1 was not rebuilt |
| Extra | "Isofläche": keep | `spec/termbase_de_book.md` | status "bleibt (OS, 2026-11-24)" added; no text change |
| Extra | P4 rule in stil_de.md | `spec/stil_de.md` §3c | already written on 2026-11-23 (commit 0e44bde0, "Formeln und Werte stehen bei ihrem Bezugsnomen", with OS's example "dem Umfang $2\pi r$ eines Rings", date and reason in the section). The German specs have no changelog; changes are dated in the files themselves. No change |

## Builds and gates

Each touched chapter built and gated under its own job name (`build_de.ps1 -Chapters NN -Job de_dec_chNN`, then
`gate_de.ps1` with the same job).

- **Chapter 21** (`de_dec_ch21`): first build with the long head gave an overfull box of 2.6 pt in the C2v table
  (Table 21.2, six columns; the C3v table fit). Fix: `\setlength{\tabcolsep}{5.5pt}` inside that table only (as
  ch17_01, ch17_02 and ch20_03 do), with a source comment. Rebuilt: 0 overfull boxes; looked at the page: the head
  "Lineare Funktionen, Rotationen" fits the column in both tables. GATE PASSED (veraPDF PDF/UA-2 PASS, /Lang de-DE,
  axe 0 violations, reflow FAIL 0, numbers 0 problems, 0 English fallbacks; one OVERHANG on an equation, Ch21.Ex8,
  inside the viewport, not from this change).
- **Chapter 23** (`de_dec_ch23`): GATE PASSED (PDF/UA-2 PASS, axe 0 violations, reflow FAIL 0, numbers 0 problems,
  0 fallbacks).
- **Chapter 25** (`de_dec_ch25`): GATE PASSED (PDF/UA-2 PASS, axe 0 violations, reflow FAIL 0, numbers 0 problems,
  0 fallbacks).
- **Chapter 18** (`de_dec_ch18`, one word in P18 practice): GATE PASSED (PDF/UA-2 PASS, axe 0 violations, reflow
  FAIL 0, numbers 0 problems, 0 fallbacks; one OVERHANG inside the viewport, as before).
- **Chapter 26** (`de_dec_ch26`): GATE PASSED (PDF/UA-2 PASS, axe 0 violations, reflow FAIL 0, numbers 0 problems,
  0 fallbacks).
- Chapters 1, 19, 20, 22, 24: no source change, not rebuilt.

- Orchestrator, 13:10 ET: every chapter this editor touched passed its gate (above); Chapters 1, 19, 20, 22, 24 unchanged; the front matter (preface, instructors' note) is built and gated in the whole-book build tonight. The editor had written no DONE line by 13:10 and no build was running, so the orchestrator closes the file to release the waiting fluency fixers.

DONE
