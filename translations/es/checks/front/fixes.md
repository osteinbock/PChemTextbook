# Front matter, Spanish: fixes

Fixer: Spanish fixer for the front matter (role `agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
effort. Date: 2026-11-24, from 22:56 ET (`pilot/now_et.sh`). Flags: `checks/front/check_flags.md` (E1–E19). Files
edited: `src/frontmatter_preface.tex`, `src/frontmatter_authors.tex`, `src/frontmatter_instructors.tex`. Method: one
Python script (exact string replacement, each Now text found exactly once), then every replaced sentence read once.

## Applied

| Flag | File | Change |
| --- | --- | --- |
| E1 (error) | preface | "Por defecto, el libro se compila con punto decimal; con los mismos archivos fuente puede compilarse también con coma decimal." (both replacements; the flag says three but lists two, which give the stated result) |
| E2 | preface | *datos de referencia evaluados* → *recomendados* (term base row "evaluated (data, expression)") |
| E3 | preface | *se encuentran por primera vez con el cálculo* |
| E4 | preface | *describen ideas que muchos de nosotros tuvimos hasta que aprendimos que no eran correctas* |
| E5 | authors | *con hasta aproximadamente un millón de \en{tokens} (el texto de varios libros)*; `\en` unchanged |
| E6 | instructors | *de modo que más adelante usted puede incorporar* |
| E7 | instructors | *verifica con veraPDF que cumple PDF/UA-2* |
| E8 | preface | sentence split after *en voz alta.*; *La misma fuente …* |
| E9 | preface | *cuenta un fragmento de la historia de la disciplina* (English "its" = the subject) |
| E10 | preface | *Las soluciones completas de todos ellos, desarrolladas paso a paso,* |
| E11 | preface | *\emph{química física}* (+1 `\emph`) |
| E12 | preface | *…, por la corrección de lo que esa revisión señaló y por las comprobaciones de la compilación* |
| E13 | preface | *Cuando el nombre de un concepto cambia* |
| E14 | preface | *carreras afines que hayan cursado* |
| E15 | authors | *patrones y estructuras intrincados* |
| E16 | instructors | *Deje las decisiones en manos de una persona que haga de editor. Compruebe en sus fuentes …* |
| E17 | instructors | *cada número que depende de ese valor* |
| E19 | instructors | *para escribirlo, de modo que usted pueda* |

## Applied with a change

- **E18** (instructors:36). Proposed *los números que calculan los scripts de la edición en inglés* leaves *que* readable
  as subject (both nouns plural: "numbers that compute the scripts"; pronoun rule, `checker_es.md` C). Applied as
  *con los números calculados por los scripts de la edición en inglés*, which keeps the flag's point (not "scripts
  written in English").

## Not applied

None.

## For OS items (orchestrator rulings, nothing changed)

1. *Cada capítulo pasó por …* stays: the book is built only after every chapter has passed its chain and the book-wide
   build checker has read the typesetting.
2. DOI, *Esta versión (Zenodo)* and the online address stay: one Zenodo version record (the printed DOI) holds the
   English, German and Spanish editions, so the Spanish prints the same DOI as the German.
3. and 4.: no action (the checker raised no flag).

## Checks

- No build: the front matter builds only inside `build_es.ps1 -Book`; gate, `english_left.py` and `collisions_es.py`
  not run (no PDF or HTML of the front matter).
- `python -I tools/numbers_es.py frontmatter`: 6 files, 0 problems; no `\val` in any file.
- Macro and brace counts (comments stripped) against the pre-fix files: preface +1 `\emph` (E11), authors and
  instructors unchanged. Against the English: the checker's planned additions plus that one `\emph` (preface
  `\emph` +2, `\section` +1, `\opchemversion` +1, `\en` +1; authors `\en` +5; instructors `\path` +6, `\en` +4).
  Braces balanced in all three files. Copyright, title and version files not touched.
