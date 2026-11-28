# Fixes applied: German Chapter 24 (Magnetische Resonanz)

Fix applier, role `translations/de/agents/fixer_de.md` (v2), Claude Opus 5.5 (`claude-opus-5-5`), high effort,
2026-11-22. Flags: `checks/ch24/lang_flags.md` (15 flags, 33 replacements counting sub-items). No earlier fixer run.

## Applied (all 15)

By script, each Now text found exactly once and replaced with the Proposed text:

- L1, L2 (a–c), L3 (a–d): "Feld/Felder" for figure panels changed to "Teilbild/Teilbilder" (caption of Abbildung 24.2,
  long descriptions s242-f1-long and s243-fig2-long, the CSV heading "panel").
- L4 (a–g): semicolons in the four decimal-number lists (Beispiel 24.3, Lösung zu 24.1, Übung 24.2, two figure
  long descriptions). No `\val` key changed.
- L5 Blut-Hirn-Schranke; L6 case after "um"; L7 "entgegengesetzt dazu".
- L8 (a–e): `\opchemterm{…}\index{…}`, as in Chapter 21. The index now lists "gyromagnetisches Verhältnis",
  "chemischer Austausch", "rotierendes Koordinatensystem", "Spinecho", "Feldgradient" (checked in `de_ch24_fix.ind`).
- L9 (a–c) Ortsprofil; L10; L11; L12 (a, b); L13; L14; L15 ("auf" 95 %; the value is the percent recovered).

## Not applied

None.

## For OS

- "Relaxationsrate" for 1/T₁: kept, as the orchestrator's brief directs (provisional choice).

## Build

- `python -I compute/run_de.py ch24_02` and `ch24_03` rerun after the string edits (one existing warning:
  alt text s242-f2-alt has 152 characters; not touched by these fixes).
- `.\build_de.ps1 -Chapters 24 -Job de_ch24_fix`: print and HTML done, exit 0.
- veraPDF: `PASS …\de_ch24_fix.pdf ua2`.
- English fallbacks: 0. Overfull boxes in `de_ch24_fix.log`: 0. HTML German pass: 0 problems.
- `tools/numbers_de.py ch24`: 10 files, 0 with problems.
- `tools/collisions_de.py de_ch24_fix.pdf`: 1 candidate, the known false hit in the figure label
  "Fett (CH2) 1,3 ppm, 166 Hz" (Abbildung 24.5).
