# Fixes after the language check, Chapter 11

Translator (Claude Opus 5.5, `claude-opus-5-5`), 2026-11-22. Source of the flags: `checks/ch11/lang_flags.md` (62 flags:
7 errors, 20 should-fix, 35 suggestions).

## Applied

- **All 7 errors and all 20 should-fix flags** (L1–L27), as proposed. L1 ("seven") is fixed by the word value
  `"s112-sim-nw": "sieben"` in `strings/ch11_02.py`; the text is unchanged.
- **Suggestions L28–L61**: all applied as proposed.
- **L62**: three of the four title proposals applied („Katalysator und Gleichgewicht", „Adsorption und
  Langmuir-Isotherme", „Ammoniaksynthese am Eisen"); `titles.md` updated.
- **Term-review proposal** „Beschleunigungsfaktor" for the ratio k_cat/k_unkat (trehalase item and its solution): applied.
- **OS items (provisional choices from the orchestrator, `checks/os_items_full.md` 20–21):** „app" stays explained
  once; t_c kept; „katalytische Proficiency" replaced by „\term{katalytische Leistungsfähigkeit} (engl.
  *catalytic proficiency*)", and „Kehrwert der Proficiency" by „Kehrwert der katalytischen Leistungsfähigkeit";
  the column heads d[X]/dt, d[Y]/dt of Table 11.2 (item 4) and „Boltzmann-Faktor" (item 5) stay.
- **Book-wide rules v1.1** (`agents/translator_de.md`) checked: decimal lists now all use semicolons (L26 was the last
  one); no "rate" per kelvin or per bar written as „Geschwindigkeit"; no gas cylinder, flask or system boundary in the
  chapter („überquert denselben Pass" is a mountain pass, not energy crossing a boundary; „in eine Flasche abfüllen"
  is a figure of speech for a bottle).

## Rejected (one line each)

- **L62, fourth title** (Herleitung 11.2 → „Die Michaelis-Menten-Gleichung"): neither the English nor the German text
  ever names Eq. 11.x the Michaelis–Menten equation, so the title would introduce a name the section does not define;
  „Geschwindigkeit einer Enzymreaktion mit Sättigung" stays.

## Not changed (English source)

- The checker's note on Derivation 11.1 („the exponent is E/(RT)" where it is −E/(RT)) is loose but not wrong in
  context; the German follows the English, as the checker says.
