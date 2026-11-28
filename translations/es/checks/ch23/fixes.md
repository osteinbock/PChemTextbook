# Chapter 23 fixes (Spanish edition)

- **Fixer:** Spanish fixer (role `translations/es/agents/fixer_es.md` v1), fresh agent.
- **Model:** Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- **Date:** 2026-11-24/25.
- **Input:** `checks/ch23/check_flags.md` (E1-E31: 0 errors, 19 should-fix, 12 suggestions) and the orchestrator's
  rulings on the check's "for OS" items 1-3 (subscripts; *paso*; *banda prohibida*).
- **Method:** scratch Python script (exact replacement, whitespace-tolerant across line breaks, one match required
  per replacement); every replaced sentence read afterward with `git diff --no-index --word-diff` against a backup.
  No earlier fixer run on this chapter (files untracked; no `fixes.md` existed).

## Applied as proposed (29 flags)

E1, E3, E4, E6-E31 exactly as in `check_flags.md`:
E1 `ch23_01.tex:118` (*banda de una transición prohibida … débil, no ausente*; matches ruling 3),
E3 `ch23_01.tex:201`, E4 `ch23_02.tex:182`, E6 `ch23_02.tex:80`, E7 `ch23_02.tex:356`, E8 `ch23_02.tex:382`,
E9 `ch23_02_solutions.tex:9`, E10 `ch23_02_practice.tex:63`, E11 (four: `ch23_03.tex:146`,
`ch23_03_solutions.tex:84`, `ch23_02_solutions.tex:53, 59`), E12 `ch23_03.tex:31`, E13 (two, `ch23_03.tex:112-113`),
E14 (two, `ch23_03.tex:89, 117`), E15 `ch23_03.tex:333`, E16 `ch23_03.tex:399`, E17 (seven, *dividir* → *disociar*),
E18 (two, `strings/ch23_02.py` `s232-fig2-alt`), E19 (inline alt text of `ch23_03_schemes`, now about 147
characters), E20-E31 (suggestions; each improves the Spanish without changing the English meaning).
No `\val`, `\SI`, `\label`, `\ref`, `\eqref`, `\term`, `\en` or placeholder was changed; no number typed.

## Applied with a change (2 flags)

| Flag | Where | Change and reason |
| --- | --- | --- |
| E2 | `src/ch23_01_practice.tex:21` | *que incumple una banda prohibida* → *que incumple cada transición prohibida* (not the checker's *la transición cuando la banda está prohibida*). Ruling 3: a forbidden band is said without *banda prohibida*, the band gap of 15.2; the shorter form keeps the English sense ("every rule that a forbidden band breaks") |
| E5 | `src/ch23_02.tex:54-55, 67, 85`; `strings/ch23_02.py:70-71` (`s232-fig1-long`) | Ruling 2: *etapa* (term base, step of a mechanism), not the checker's *procesos*. *los pasos radiativos … los no radiativos* → *las etapas radiativas … las no radiativas* (caption, gender carried to the elided noun); *Este paso cambia* → *Esta etapa cambia*; *los dos pasos de cruce* → *las dos etapas de cruce*; long description *marcan pasos radiativos, y las onduladas, pasos no radiativos* → *marcan etapas radiativas, y las onduladas, etapas no radiativas* |

*paso* kept, as the checker says, at `ch23_02.tex:39, 44` (English "radiationless passages", not steps), for the
passes of photons through the cavity (`ch23_03.tex:181`), Euler and calculation steps, and the path length of a cell
(*cubeta de paso*).

## Added under ruling 1 (R45 subscripts)

Each explained once at its first use in the book (all first appear in Chapter 23), in the chapter's IC/ISC form:

| Subscript | Where | Text added |
| --- | --- | --- |
| q in $k_\mathrm{q}$ (quenching) | `src/ch23_02.tex:254` | *$k_\mathrm{q}$ (q, del inglés \en{\textit{quenching}})* |
| p in $k_\mathrm{p}$ (pump) | `src/ch23_03.tex:54` | *$k_\mathrm{p}$ (p, del inglés \en{\textit{pump}})* |
| ph in $n_\mathrm{ph}$ (photon) | `src/ch23_03.tex:251` | *$n_\mathrm{ph}$ (ph, del inglés \en{\textit{photon}})* |

Not explained, because the letter reads as Spanish: T in $k_\mathrm{T}$, $\Phi_\mathrm{T}$ (*transferencia*),
D and DA in $\tau_\mathrm{D}$, $\tau_\mathrm{DA}$ (*donador*, *aceptor*), F in $k_\mathrm{F}$ (*fluorescencia*),
d in $k_\mathrm{d}$ (*difusión*).

**For the "Subíndices del inglés" table** (`strings_back.SUBSCRIPTS`, R45; not edited here): add
q (*quenching*: desactivación, $k_\mathrm{q}$, 23.2), p (*pump*: bombeo, $k_\mathrm{p}$, 23.3), ph (*photon*: fotón,
$n_\mathrm{ph}$, 23.3). IC and ISC (23.2) are already in the R45 list.

E24 (drop the third IC/ISC gloss at `ch23_02.tex:161`) applied: R45 explains a kept subscript once, and IC and ISC
are explained at their `\term`s and in the Jablonski caption.

## Not applied

None.

## Source wording

The check's two "source wording?" items and its agreement with the translator's note are recorded in
`checks/ch23/english_issues.md`.

## Build and gate

- Slot `build/locks/slot4` taken and removed.
- `.\build_es.ps1 -Chapters 23 -Job es_fix23`: done in 6.1 min; Spanish pass 0 problems, 0 English spans;
  0 English fallbacks.
- `.\gate_es.ps1 -Chapters 23 -Job es_fix23`: **GATE PASSED**, all 7 checks. veraPDF: PASS `es_fix23.pdf` ua2,
  /Lang es; axe: 44 runs, 0 violations, 0 pages wider than 320 px (2 OK-SCROLL, table 23.1); numbers_es: 10 files,
  0 problems; labels_es: 56 labels, 0 differ; English fallbacks 0; English left 0 hits, 0 allowed.
- `es_fix23.log`: 0 overfull hboxes.
- `collisions_es.py es_fix23.pdf`: 1 candidate, the known false hit at P23.5 (a) ("factor 0–0 de la ecuación 23.2",
  words between the numbers; see the check). The two other false hits of the check are gone.
