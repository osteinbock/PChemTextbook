# Brief: apply OS's decisions on the German edition (2026-11-24)

Editor role (`agents/editor.md`), Opus 5.5 high. The list is `translations/de/checks/open_decisions_2026-11-23.md`; the
background is in the Codex audit folder it names and in `translations/de/checks/os_comments_2026-11-23.md`. OS decided
on 2026-11-24:

1. Source pages (Quellen): as recommended: one German sentence saying the sources are English documents and their
   notes stay in English; no translation of the notes. (Find where the German source pages are generated.)
2. Term-base "never" rules for "Effizienz" (FRET transfer efficiency) and "Flasche" (gas cylinder): as recommended:
   scope the two rules in `translations/de/spec/termbase_de_book.md`; change no occurrence.
3. Preface: **drop** the German sentence about the titles having been checked against commercial textbooks (OS: "no
   need to talk about that check in the book"); keep the paragraph readable around the cut. German only; the English
   preface is unchanged.
4. Front matter: German source paths in the instructors' note. The copyright page keeps the 2.1 version DOI as it is:
   the German PDF will sit in the same Zenodo record as the English (OS, 2026-11-24); no DOI change.
5. "frontal" (Ch. 19): keep. 6. "freies Paar" (Ch. 20): keep in compact figure labels; full form "freies
   Elektronenpaar" in alt texts and long descriptions. 7. Table head "Linear, Rotationen" (Ch. 21): "Lineare
   Funktionen, Rotationen" if it fits the column (build and look). 8. "Fingerprint-Bereich" and "bemaltes
   Bienenstockbrett" (Ch. 22): keep both (OS: "sounds a bit weird but might be ok"). 9. Ch. 23: "strahlend" /
   "Strahlungs-" for radiative (instead of "radiativ"), "Ratengleichungen" in photophysics. 10. "Relaxationsrate"
   (Ch. 24, back matter): a scoped exception in the term base. 11. "Abzählregel" book-wide (Ch. 25's
   "Multiplikationsregel" → "Abzählregel"); tuples keep their commas (later). 12. Keep the bridge "aktivierter
   Komplex" → "Übergangszustand"; "statistische Thermodynamik" as the German name where the book names the field.

Extras from OS's comments: Fig. 1.6: move the legend and stick for "Anziehung: …" closer to the curve, farther left
(`translations/de/strings/ch01_03.py`; run `python -I translations/de/compute/run_de.py ch01_03` and look at the
figure). "Isofläche": keep (OS, 2026-11-24). P4 (formula placement right after its noun, OS's "dem Umfang 2πr eines
Rings"): write it into `translations/de/spec/stil_de.md` as a short rule with OS's example; record that change with
date and reason in the German spec changelog if one exists (else in `translations/de/spec/` next to stil_de.md as the
other German spec changes were recorded; look how they were).

Rules: CLAUDE.md in full; never type a number; every `\val`, `\SI`, label, `\ref`, `\term` unchanged; change only what
a decision names; US English in your records. Edit LaTeX with the Edit tool (Read first); write scripts with the Write
tool (Bash heredocs lose backslashes). Rebuild and gate every chapter you touched with its own job name
(`.\build_de.ps1 -Chapters NN -Job de_dec_chNN`, `.\gate_de.ps1 -Chapters NN -Job de_dec_chNN`; read
`translations/de/BUILD.md`), and build the front matter as BUILD.md describes if it allows. Four fluency leads work in
other chapters at the same time; their fixers wait for you in Chapters 1 and 19–25, so finish those first.

Record each change in `translations/de/checks/decisions_2026-11-24.md` (decision, file, old → new, build result), and
end that file with a line containing only "DONE" when every chapter you touched has passed its gate. Commit nothing.
Report in at most 12 lines.
