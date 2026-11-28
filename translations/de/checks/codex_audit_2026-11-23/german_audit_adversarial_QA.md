# Adversarial QA of the three German audit reports

Reviewed:

- `german_audit_ch00_09.md`
- `german_audit_ch10_18.md`
- `german_audit_ch19_27_frontback.md`

This was a targeted QA of the reported findings and replacements, not a new source audit.

## Must correct before using the reports

### 1. Remove the three `vier Mal` findings in the Chapters 10–18 report

Affected findings: Chapter 10 item 2 (`ch10_02.tex:301`), Chapter 15 item 13 (`ch15_01.tex:111`), and Chapter 16 item 14 (`ch16_01.tex:68`).

The proposed `viermal` contradicts the project’s locked convention. `spec/stil_de.md:137–139` explicitly requires a computed number word to remain separate: `vier Mal so steil`; `spec/termbase_de_book.md:839` repeats `Zahlwort: „vier Mal so“`. The current source is intentional and correct for this book. These are three instances of the same false positive, so all three should be deleted and the report totals recomputed.

### 2. Replace the scientifically unsafe wording for `ch00_01.tex:203–204`

The Chapters 00–09 report proposes changing `die Einheit ... , die keine Energie hat` to `die keine Energieeinheit ist`. That replacement is dimensionally false: `kcal² kJ⁻¹` still has the dimension of energy, because the ratio kcal/kJ is dimensionless. The problem is the failed cancellation and the resulting nonstandard hybrid unit, not a loss of the energy dimension.

Keep the language finding, but use a scientifically accurate replacement such as:

> `Wenden wir den Faktor falsch herum auf eine Energie in Kilokalorien an, bleibt die unübliche Mischform $\mathrm{kcal^2\,kJ^{-1}}$ stehen; die Einheit Kilokalorie kürzt sich also nicht weg.`

### 3. Reword the proposed replacement for `ch08_01.tex:19–20`

The Chapters 00–09 report correctly rejects `genügt dieser einen reinen Zahl`, but its replacement—`wird durch dieselbe dimensionslose Zahl bestimmt`—overstates the science. The surrounding text explicitly says that the standard value does **not by itself determine** how far the reaction proceeds (`ch08_01.tex:13–16`); a value of $K$ supplies an equilibrium condition, not generally a unique composition without the material balances and other constraints.

Keep the finding as should-fix, but use a relation-preserving replacement such as:

> `Die Gleichgewichtszusammensetzung jedes Gemischs derselben Stoffe bei derselben Temperatur erfüllt dieselbe, durch die dimensionslose Zahl $K$ ausgedrückte Gleichgewichtsbedingung.`

### 4. Say `Konzentration`, not absolute `Zahl`, at `ch08_03.tex:309–310`

The report rightly rejects `die gelösten Ionen sind so wenige`, but `die Zahl der gelösten Ionen ist so gering` is volume-dependent and can be false for a macroscopic amount of water. Activity coefficients depend on ionic concentration, not the absolute count in an unspecified sample. Use:

> `In reinem Wasser ist die Konzentration der gelösten Ionen so gering, dass $\gamma_\pm\approx1$ ist ...`

### 5. Remove or downgrade C26-1 (`ch26_01.tex:74–80`)

`Diese Summe, [displayed definition], ist die kanonische Zustandssumme` is standard appositional mathematical German. The other two reports correctly accept the analogous constructions at `ch05_04.tex:108–113` and `ch17_01.tex:235–240`. Treating the Chapter 26 instance as a definite fluency defect is inconsistent with those judgments. The proposed recast is harmless, but the finding should be omitted from a high-confidence defect list or, at most, retained as optional polishing.

This does **not** affect C19-1: `sodass [four-line calculation] ist, mit ... und ...` has a substantially heavier sentence bracket and remains a warranted finding.

### 6. Make the C19-1 conversion sentence dimensionally precise

The finding is valid, but the proposed `Ein Elektronenvolt entspricht ... kJ mol$^{-1}$` equates an energy with a molar energy. That shorthand is common, yet it is less precise than the current explicit conversion factor and is avoidable in a physical-chemistry text.

After the display, use:

> `Mit dem Umrechnungsfaktor \SI{\val{s194-eNA}}{\kilo\joule\per\mole} je Elektronenvolt gilt $|\chi_\mathrm{F}-\chi_\mathrm{H}|=...$.`

The full stop placed after the final `\SI` inside `align*` is valid LaTeX.

### 7. Preserve Python escaping in BM-5 and BM-6

The report shows TeX-level text, but these replacements live inside ordinary Python string literals in `backmatter/strings_back.py`. If copied literally with single backslashes, `\bar` contains Python’s `\b` escape and will corrupt the generated TeX. The implemented source must use doubled backslashes, for example:

- BM-5: `$p^\\circ=\\SI{1}{\\bar}$`
- BM-6: `von \\SI{1}{\\bar}`

The German findings themselves are valid; this is an implementation-safety correction to the proposed replacements.

## Severity or wording adjustments

### 8. Downgrade or omit FM-8 (`frontmatter_preface.tex:89–93`)

In an open-source context, `die Dateien sind offen` is understandable German, and `ein eigenes [Buch]` is a valid ellipsis. More importantly, replacing `open` with only `frei zugänglich` can narrow the intended sense from open/reusable source to mere access. This does not meet the same high-confidence threshold as the surrounding frontmatter findings.

If retained as a suggestion, prefer wording that preserves openness, for example `stehen sämtlich offen zur Verfügung`, while spelling out `ein eigenes Buch` for clarity.

### 9. Downgrade the two `mol/L Moleküle` items to should-fix

Chapters 10–18 items 3 and 4 propose a clearer and terminologically cleaner recast as `Stoffmengenkonzentration`; keep those replacements. However, constructions such as `0,1 mol/L NaCl` or `... mol/L Moleküle` are common technical shorthand in German and are understandable, so calling both outright grammatical **errors** is too strong. `Should-fix` is the better severity.

### 10. Downgrade Chapters 00–09 error 1 to should-fix

At `ch04_01_solutions.tex:4–5`, plural `sie` after distributive singular `Jede Art ... ist ein Mikrozustand` can refer semantically to the collection of microstates; it is not strictly antecedentless. It is nevertheless misleading because `Tintenmoleküle` is the nearest explicit plural. Keep the excellent explicit replacement (`diese Mikrozustände`), but classify it as should-fix rather than an objective grammar error.

## Duplicates

- There is no exact cross-report duplicate; the three reports cover disjoint chapter ranges, with front/back matter only in the third.
- Chapters 10–18 items 1, 7, and 10–12 are five locations of the same typo, `Änderungsrateen` → `Änderungsraten`. They may be batch-fixed, but each location is real and listing each is not erroneous duplication.
- Chapters 10–18 items 3 and 4 are the same `mol/L Moleküle` construction in main text and practice; both rendered occurrences need any chosen edit.
- Frontmatter FM-2 and FM-3 repeat the same `lasen ... auf` calque in two separate pages; both are current and should remain listed.
- The three `vier Mal` entries are both duplicate in kind **and invalid findings** under the locked style, as noted above.

## Everything else

I found no other replacement that clearly changes scientific meaning or breaks LaTeX. The remaining source-level findings are warranted or conservatively classified, including the five `Änderungsrateen` typos, the agreement/duplicate-word errors in Chapters 00–09, the C19 display recast itself, the locked `evaluated` and Spin-Bahn terminology, and the residual `Eisen, alpha`.

