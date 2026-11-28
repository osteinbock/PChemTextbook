# ES-F1: fixes for the ES-K1 flags (Spanish 2.1.1, Chapters 0–13 and estilo_es.md)

Agent ES-F1 (Claude Opus 5.5, `claude-opus-5-5`, high effort), 2026-11-25. Role `translations/es/agents/fixer_es.md`,
brief `work/v211/translation_check.md`, caption rule `work/v211/translation_passes.md` item 5. Flags
`work/v211/flags/ES-K1.json` (13: 0 errors, 6 should-fix, 7 suggestions). Applied by script (exact Now → Proposed,
each found once); every replaced sentence read afterward against the English in `book/src/`. No `\val`, `\SI`, `\ref`,
label or `\term` changed.

| Flag | Severity | File | Result |
| --- | --- | --- | --- |
| K1 | should-fix | src/ch04_01.tex:186 (Fig. 4.2 caption) | Applied. The vertical axis is now W divided by W_even, as in the English; the horizontal axis gets its own sentence. |
| K2 | should-fix | src/ch06_02.tex:305 (low-pressure caption) | Applied: "un cruce que queda" restores the antecedent of the relative clause. |
| K3 | should-fix | src/ch11_01.tex:491 (Eyring) | Applied: "y ese grado de libertad se ha convertido en el factor" names the subject, as the English's two verbs on one subject do. |
| K4 | should-fix | src/ch05_02.tex:456 (Joule-Thomson caption) | Applied: legend colons and the semicolon replaced by three short full sentences (caption rule). |
| K5 | should-fix | src/ch07_02.tex:219 (Raoult caption) | Applied: the colon legend list becomes a full sentence (caption rule). |
| K6 | should-fix | spec/estilo_es.md R38 and the change line | Applied, checked against the review's policy table (lines 219–223): it cites the DPD for *asumir*, *aplicar* and *en base a*, Fundéu and Latin American usage for *rango*, no source for *tasa*; *en base a* was already in class (c) in 0.4 (`git diff e070eff5`). R38's lead-in now says four came from (b) and one from (c); the change line says exactly that, what the note on *en base a* changed from and to, the evidence for each word, and that it was corrected after K6. Rule substance unchanged. |
| K7 | suggestion | src/ch07_05.tex:100 (box "Actividad del agua") | Applied: the box opened with "esta magnitud", whose antecedent lay outside the box; it now names the quantity, as the English does, and "simplemente" keeps it from reading as the tautology T06 removed. |
| K8 | suggestion | src/ch03_03.tex:234 (DSC caption) | Applied: "El modelo usa además los valores representativos" keeps that the values are inputs of the model (English: "computed from a two-state model ... and the representative values"). |
| K9 | suggestion | src/ch12_02.tex:373 | Rejected. *Densidad de flujo* is the term base's own named form for "flux" (row "flux", 12.01: "flujo (densidad de flujo / flujo por unidad de área)"), so it is not an unannounced second name; the Proposed text also adds a cross-reference (`\ref{sec-ch12-gases}`) that the English sentence does not have. |
| K10 | suggestion | src/ch06_02.tex:115 (three-phase caption) | Applied: the zero is the chemical potential of liquid water, not the water. |
| K11 | suggestion | src/ch06_02.tex:127 (melting and boiling caption) | Applied, as K10. |
| K12 | suggestion | src/ch10_04.tex:285 (energy profile caption) | Applied: "La figura muestra" avoids "esquema" twice in two sentences. |
| K13 | suggestion | src/ch07_03.tex:296 (freezing-point caption) | Applied: "y se supone que esos valores no cambian en el punto de congelación" (English: "taken as unchanged"); no ambiguous relative, no "iguales" without a comparison. |

Applied 12 (6 should-fix, 6 suggestions), rejected 1 (K9).

## Outside the flags: one build failure found and fixed

The first build attempt printed `ch07_02: error: VALUES 's72-fig3-alt': alt text of 167 characters (at most about
150; the English has 132)` and `build/ unchanged`. ES-A's N12 rewording (`strings/ch07_02.py`:79–80) had made the alt
text too long for `compute/run_es.py` (limit 160). The build does not stop on this error. It reuses the old figure
texts, so the earlier gates passed while the N12 fix never reached the PDF or the HTML. Fixed minimally: "rectas de la
ley de Raoult" → "rectas de Raoult" (157 characters; "por encima de" from N12 kept). No other Spanish alt text in
Chapters 0–13 is over 160 characters (scan of `strings/ch00_*`–`ch13_*`).

## Build and gate

Two jobs, run one after the other: `es_f1_3_7` (Chapters 3–7) and `es_f1_10_12` (Chapters 10–12). Chapter 12 is in
the second job only because it was planned before K9 was rejected; no Chapter 12 file changed. Pages before (aux of
the latest gated builds `es_v211c1_*`, `es_v211c_*`): 3: 15, 4: 24, 5: 20, 6: 21, 7: 27, 10: 29, 11: 21, 12: 13.

**es_f1_3_7: GATE PASSED** (17:29 ET). veraPDF PASS ua2, /Lang es. axe: 176 runs, 0 violations. Reflow at 320 px:
FAIL 0, OVERHANG 1 (the one ES-A's gate already had). Numbers: 0 problems. Labels: 410 compared, 0 differ. English
fallbacks 0, English left 0. Build: Spanish pass 0 problems. Pages 3: 15, 4: 24, 5: 20, 6: 21, 7: 27, unchanged.

**es_f1_10_12: GATE PASSED.** veraPDF PASS ua2, /Lang es. axe: 104 runs, 0 violations. Reflow at 320 px: FAIL 0,
OVERHANG 1 (the one ES-C2's gate already had). Numbers: 0 problems. Labels: 216 compared, 0 differ. English fallbacks 0,
English left 0. Build: Spanish pass 0 problems. Pages 10: 29, 11: 21, 12: 13, unchanged.

Both jobs passed, and every chapter keeps its page count.

Earlier status (first handback, 16:45 ET): `es_f1_3_7` is in the print build. The figure and strings stage was clean, with 0
English fallbacks, and lualatex pass 1 finished. `es_f1_10_12` has not started. **The gates and page counts are still
open.** The runner is `run_f1.ps1` in the session scratchpad, and its build and gate output goes to
`build_es_f1_*.txt` and `gate_es_f1_*.txt` there. Read the pages with `f1_chpages.py <job>.aux`, which takes each
chapter's toc page from the next chapter's.
