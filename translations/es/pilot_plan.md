# Spanish translation pilot: plan (pilot_plan.md)

2026-11-23, draft for the editor-in-chief (OS). Rules: `spec/estilo_es.md` 0.2, `spec/termbase_es_book.md` 0.2,
`spec/strings_glossary_es.md` 0.2. Source: tag `v2.0`, commit `5d6c71d52641e967a96b41e862e3a0c2f6715bdc` (estilo R0).
Open OS items are used as recommended, provisionally (`checks/os_review_es.md`); the pilot shows how they read.

## 1. Sections, and what each tests

Each section is translated whole: text, boxes, figures (labels, alt texts, long descriptions, CSV headers), the
chapter opener's lines for that section, the practice items and challenges of the section, and their full solutions.

| Section | English size | What it tests |
| --- | --- | --- |
| **10.4** Activation energy and the Arrhenius plot | about 3,200 words; 3 figures; derivation, worked example, misconception, In practice, 2 Math notes; 8 practice items, 2 challenges | **Comparison with the German pilot** (same section, same infrastructure, `translations/de/pilot_report.md`): time, cost, flags per 1,000 words, build defects. Kinetics terms (velocidad, constante de velocidad, factor preexponencial, gráfica de Arrhenius), the decimal-point build and the comma build on a figure with log axes and molécula⁻¹ units, percent spacing, cross-references |
| **14.1** The Schrödinger equation | about 4,200 words; 27 `\sin`, 17 `\cos` in the text and 47 `\sin` in practice and solutions; derivation, worked example, quick example, misconception, 3 Math notes; 7 practice items, 2 challenges | **Trigonometry and the sine macro**: *sen* in print (PDF/UA-2 MathML must say "sen") and HTML (OS 8). **A conceptual argument in quantum mechanics**: curvature and kinetic energy, what the equation does and does not claim, conditions (in the limit, only if) that must survive (R43a). *valor propio* / *función propia* (OS 11), *condición de contorno*, "eigen is German for own" (R59a) where it falls |
| **25.1** The Boltzmann distribution | about 4,100 words; 3 figures; 2 derivations, worked example, misconception, A look back, 3 Math notes; 8 practice items, 2 challenges | **States versus levels and populations** (R43a item 5): configuration, microstate, weight *W* (not *peso estadístico*), degeneracy, population of a level against probability of a state; the surroundings and their microstates (*entorno*, OS 12). The Part V vocabulary (*Mecánica estadística*, OS 29), the "A look back" box name (Part C) and a historical figure caption |

Not covered by these three: the hot/cold subscripts of Chapter 4 (OS 15) and forward/reverse subscripts (OS 16). The
build checker therefore also builds one Chapter 4 figure (the Carnot cycle of `book/compute/ch04/ch04_03.py`, string layer only) to see *q*<sub>caliente</sub>
and *T*<sub>frío</sub> on a real axis.

## 2. Roles and checks

As in the German pilot: one translator agent per section (Opus 5.5, high effort), then three independent checkers
that flag and never edit (CLAUDE.md rule 3), then one fixer who applies accepted flags minimally.

1. **Spanish language checker** (fresh agent, reads only the Spanish and the rule files): R8–R43 and R50–R62;
   term-base conformity (every preferred form; no "Avoid" form; equivalents only where "[once: yes]" and only once;
   context forms never as synonyms); register; anything that reads translated, regional or old-fashioned.
2. **Scientific-fidelity checker** (fresh agent, reads English and Spanish side by side, sentence by sentence):
   R43a–R43c: conditions and qualifiers, sign and direction, quantitative relations, conditions held fixed,
   distinctions (state/level, heat/enthalpy, probability/probability density); symbols and words agree (R43b); suspected
   errors in the English are reported as "source error?" flags, never fixed in Spanish (R43c).
3. **Build and accessibility checker**: both decimal builds; PDF/UA-2 with veraPDF; LaTeXML HTML with axe-core and the
   320 px reflow test; `sen` in MathML; English spans tagged (R59d); CSV headers in Spanish and values with points
   (R60); placeholder counts in every template (R61); zero typed digits in the Spanish source (R1); every number equals
   the English `compute/out` value; figure previews checked for label overlap.

Everything is logged to `ledger/translations.jsonl` (run `es-pilot`) and `translations/process_diary_translations.md`.

## 3. Acceptance criteria for the pilot

The pilot passes, and translation at scale may start, when:

1. All three sections and their practice items and solutions are complete (a structure comparison with the English
   files finds nothing missing).
2. Zero typed digits; every number matches the English value; both decimal builds compile.
3. The fidelity checker's flags are all resolved (fixed, or rejected with a one-line reason); no open "source error?"
   flag remains without the editor's answer.
4. PDF/UA-2 passes; axe-core 0 violations; no horizontal scroll at 320 px; "sen" appears as the operator in MathML.
5. The language checker reports no term-base violations; its style flags are resolved by the fixer or left with a
   reason.
6. A native Spanish-speaking chemist reads at least 14.1 or 25.1 whole and finds no sentence that misstates the
   science and none that must be rewritten to sound natural; this read is the first datum for estilo R63 item 4, not
   final acceptance.
7. A one-page report compares 10.4 with the German pilot (time, cost, flags per 1,000 words by class, build defects)
   and lists the rule or term-base changes the pilot calls for, for OS to approve.
