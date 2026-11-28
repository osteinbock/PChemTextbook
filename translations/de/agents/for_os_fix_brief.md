# Brief: apply OS's verdicts on the fluency flags left "for OS", and the legend colon (2026-11-24)

Editor role (`agents/editor.md`), Opus 5.5 high. OS read `translations/de/checks/fluency_for_os.md` on 2026-11-24 and
answered: "everything looks good (I accept proposed changes)". For OS2 (ch02_04 legend) he asked for a check of
"gestrichelte"; DWDS confirms it ("stricheln": "etw. durch (kleine) Striche darstellen, zeichnen", example "eine
gestrichelte Linie"), so OS2 stands as proposed.

## What to apply

1. Every flag or item in `fluency_for_os.md` that carries a proposal and was **not** applied by its chapter's fixer
   (see `checks/chNN/fluency_fixes.md`, "not applied … for OS"): apply the proposal as written. Where an item offers
   a proposal and an alternative, take the proposal. Known ones: ch02 OS1 ("die Temperatur des Gases") and OS2;
   ch04 F79 ("Beide Obergrenzen werden beliebig groß"); ch12 F31, F83; ch13 F85, F106, F132; ch15 F61, F96; ch17 F55,
   F128; ch26 F3 ("ein wirkliches Gas"), F67; ch27 F19, F79, F92 (F79 and F92 together); plus any for-OS items with
   proposals in Chapters 19–25 (read their `fluency_fixes.md`). Items without a proposal (ch06 6.4; ch26 F39 keeps the
   present reading) and items already applied stay as they are. Ch14 F38 and Ch26 F66 were already fixed by the
   orchestrator ("Idealisierung eines \term[Wellenpaket]{Wellenpakets}", "Hätten"): leave them.
2. **Legend convention, book-wide (OS accepted OS2, Ch 5 item 1, Ch 26 F67):** in figure captions, a legend entry
   "Durchgezogene Kurve, Adiabate" becomes "Durchgezogene Kurve: Adiabate", and so for every style or marker name
   followed by what it shows (gestrichelte/gepunktete/strichpunktierte Kurve or Linie, offene/gefüllte Kreise,
   Quadrate, Dreiecke, Rauten, Pfeile …). Captions in `translations/de/src/*.tex` (about 27 places; find them all).
   Change only legend entries of this form, not ordinary prose that happens to have a comma after "Linie". Alt texts
   and long descriptions in `translations/de/strings/*.py` are prose sentences: change them only where they copy the
   same legend form; run `python -I translations/de/compute/run_de.py <section>` for every strings file you touch and
   keep each alt text within its limit (the runner reports it).
3. Term base (`translations/de/spec/termbase_de_book.md`): the row for *catalytic proficiency* becomes "katalytische
   Leistungsfähigkeit" (the text's form), with "(OS, 2026-11-24)"; and add one line to `spec/stil_de.md` (§ on
   captions, or where legends are described) stating the colon convention, with "(OS, 2026-11-24)".

## Rules

CLAUDE.md in full; never type a number; every `\val`, `\SI`, label, `\ref`, `\term` unchanged. Edit LaTeX with the
Edit tool after reading the file, or with a script written by the Write tool (Bash heredocs and `python -c` lose
backslashes). Then build and gate every chapter you touched, one at a time, with job names `de_os_chNN`
(`translations/de/BUILD.md`); if a build fails, fix only what your edit broke. Commit nothing.

Record every change in `translations/de/checks/for_os_applied_2026-11-24.md` (item, file, old → new, build result).
Report in at most 12 lines.
