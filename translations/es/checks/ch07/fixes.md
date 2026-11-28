# Chapter 7 fixes (Spanish)

- **Fixer:** Spanish fixer for Chapter 7, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/fixer_es.md` version 1. Date 2026-11-24.
- **Input:** `checks/ch07/check_flags.md` (48 flags: 40 should-fix, 8 suggestions), plus the orchestrator's decisions
  on the checker's "for OS" items (term base rows added tonight: *concentración molar*, *tendencia a escapar*).
- **Method:** one Python script with exact Now → Proposed replacements (each found exactly once); every replaced
  sentence read again afterward. `python -I compute/run_es.py ch07_01 … ch07_05 --check`: all checks passed.

## Applied (as proposed)

E1–E5, E7–E39 (E14 both parts, E26 both parts, E39 both parts), E41–E48.

- E36 with one change: the checker's shortened ending ("y luego se curvan.") drops the English "bend above". I
  wrote "siguen su ley límite cerca de cero y luego la superan." instead (155 characters, under the 160-character
  limit; the English is 150), which keeps "above".
- E47 (suggestion, *Un químico*): applied because "Una química … un segundo químico" pairs mismatched forms.

## Applied from the orchestrator's decisions

- **(1) amount concentration = *concentración molar*:** E7–E12. After them there is no *cantidad de sustancia* left in
  `src/ch07_*` or `strings/ch07_*`.
- **(3) boiling point = *punto de ebullición*:** E1–E4 and E45. I also changed `strings/ch07_04.py`, "(b) Boiling
  temperature at #0 atm/K" and "Boiling temperature/K" (the axis label and the CSV heading), from *Temperatura de
  ebullición* to *Punto de ebullición*. The checker had kept these two because the English says "temperature",
  but the decision is to replace the equivalent everywhere in Chapter 7 (R11), and the meaning is the same. No
  *temperatura de ebullición* is left in Chapter 7.
- **(5) K_b, K_f (R45, §6a):** neither subscript reads as Spanish, and neither is explained earlier (T_b and T_m do
  not occur in Chapters 0–6). Both are now explained once at their definition in 7.3 (`ch07_03.tex`), in the R45
  form: "$K_\mathrm{b}$ (b, del inglés \en{\textit{boiling}}: ebullición)" and "$K_\mathrm{f}$ (f, del inglés
  \en{\textit{freezing}}: congelación)". **For the lead:** the generated front-matter table "Subíndices del inglés"
  (`backmatter/make_back_es.py`, from estilo_es R45) already lists b but not f. f needs adding to R45's list and to
  the table. I did not edit either (outside the fixer's files).

## Not applied

- **E6** (*tendencia a escapar* → *tendencia de escape*): reversed by decision (2). The term base now has *tendencia a
  escapar* ("not 'tendencia de escape'"), so 7.2 stays. **For the lead:** 5.4 (`src/ch05_*`) still writes
  *“tendencia de escape”* and needs a Chapter 5 fix to match.
- **E40** (*cuatro peldaños*, s74-f1-long): the English takes the word from the script
  (`NUM_WORD[len(steps)]`), so decision (6) asks for the same mechanism. The strings tool has none: the `#n`
  placeholders carry only the numbers of the English string, and `\val{…}` or braces in a VALUES template are rejected
  as TeX special characters. The word stays typed (correct today; the script asserts four steps). This is the same
  state as the pilot's S25-4. A word placeholder in `compute/run_es.py`/`common.py` is a tool change for the lead.
- **Decision (4)** (second namings): none to remove. No Chapter 7 equivalent is named in Chapters 0–6. The only
  *disolución* in those chapters means the process of dissolving (3.1, 3.3, 4.1), not a naming of "solution". The
  compound rows (*disolución ideal*, *disolución diluida ideal*, *temperatura crítica de disolución*) are still
  "[once: yes]" in the term base, so their namings in 7.2 and 7.4 stay.

## Build and gate

- `.uild_es.ps1 -Chapters 07 -Job es_fix07` (slot 3): done in 10.0 min; 0 English fallbacks; Spanish HTML pass 0
  problems; overfull boxes 0 (`es_fix07.log`).
- `.\gate_es.ps1 -Chapters 07 -Job es_fix07`: **GATE PASSED**. veraPDF PDF/UA-2 PASS, /Lang es; axe 52 runs, 0
  violations; reflow 13 pages, FAIL 0, OVERHANG 0, OK-SCROLL 7; numbers_es 16 files, 0 problems; labels_es 103, 0
  differ; English fallbacks 0; English left 0.
- `collisions_es.py es_fix07.pdf`: 4 candidates, the same false hits the checker found (a displayed fraction,
  "273.15 K − 2.16 K", "65.0/342.30").
