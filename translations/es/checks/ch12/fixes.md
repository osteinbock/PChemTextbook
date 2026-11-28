# Chapter 12 fixes (Spanish)

- **Fixer:** Spanish fixer for Chapter 12, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/fixer_es.md` version 1. Date 2026-11-24.
- **Input:** `checks/ch12/check_flags.md` (47 flags: 37 should-fix, 10 suggestions), plus the orchestrator's ruling
  on the checker's "for OS" items 1-2: *rapidez* never names the rate of a reaction or process (use *velocidad*, the
  term base's preferred form; an adverbial *con rapidez* is fine); plain *temperatura absoluta* becomes
  *temperatura termodinámica*. For OS 3-4 (native-reviewer rows) and the two source-wording items: nothing applied.
- **Method:** one Python script with exact Now → Proposed replacements, each found exactly once (CRLF kept in the
  strings files); every replaced sentence read again afterward. `python -I compute/run_es.py ch12_01 ch12_02
  --check`: all checks passed (alt texts 152-155 characters, under 160). No *rapidez* and no *temperatura absoluta*
  left in `src/ch12_*` or `strings/ch12_*`.

## Applied as proposed

E1, E3, E5-E8 (E7, E8: *velocidad* as proposed), E13-E39, E41-E47.

- E45 (suggestion): applied; the English says "runs … times faster than $k_\mathrm{d}$", and $k_\mathrm{d}$ is the
  ceiling named just before, so "es más rápida que el techo: su constante es … veces" keeps the meaning.
- E36: "unos tres" renders the English "about threefold" in words, as the English alt text does.
- E37: the panel (b) axis title of figure 12.1 now breaks after "viscosidades," like panel (a)'s; see the build
  section for the preview.

## Applied in the ruling's form (not the checker's *deprisa*)

- E2: "indica con qué velocidad se mezclan" (parallel to "con qué fuerza" in the same sentence).
- E4: example title "¿Con qué velocidad se difunden las moléculas de nitrógeno entre sí?". **For the lead:**
  `checks/ch12/titles.md` still lists the old title (outside the fixer's files; not edited).
- E9, E10, E11, E12: "la velocidad con que", "con qué velocidad".
- E5, E6: the checker's "mide lo deprisa que se iguala" kept: the sentence of E5 already has *velocidad de flujo*
  ("una diferencia de velocidad de flujo"), so *velocidad* for "how fast" would give the word two senses in one
  clause; E6 is its parallel. Neither uses *rapidez*, so the ruling holds.

## Applied with a change

- E40 (suggestion, *monótonamente*): "aumentan progresivamente con la altura" instead of the proposed "de manera
  uniforme", which suggests a constant rate of increase; the English says only "rise steadily".

## Not applied

None.

## Build and gate

- Build `.\build_es.ps1 -Chapters 12 -Job es_fix12` (slot 1, 22:16-22:23 ET): print and HTML done, 0 overfull boxes
  in `es_fix12.log`, 0 English fallbacks, Spanish HTML pass 0 problems.
- Gate `.\gate_es.ps1 -Chapters 12 -Job es_fix12`: **GATE PASSED**. veraPDF PASS ua2, `/Lang` es; axe 40 runs,
  0 violations, 0 pages wider than 320 px (4 OK-SCROLL tables); numbers_es 7 files, 0 problems; labels_es 47
  labels, 0 differ; English fallbacks 0; English left 0 hits, 0 allowed.
- `collisions_es.py es_fix12.pdf`: 5 candidates, all false (the same kinds as the checker's: a displayed
  number pair, axis tick labels of figure 12.4, and a number ending one sentence before "De …").
- Figure preview `build/look/es_ch12_01_pressure.png` (rewritten 22:24 with `run_es.py ch12_01 --check --look`):
  panel (b)'s title now sits on two lines, "Cociente de viscosidades," / "$\eta/\eta$(1 bar)", and no longer touches
  panel (a)'s title. Unchanged and minor: the superscript of "L$^{-1}$" in panel (a)'s title sits close to the top
  edge in the PNG preview.
