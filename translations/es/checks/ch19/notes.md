# Notes for OS, Chapter 19 (Spanish full run)

Translator of Chapter 19 (Claude Opus 5.5, `claude-opus-5-5`, high effort), job es_tr19, 2026-11-24. Source: English
2.1 (commit 0130b9a0). Each item: my choice, one line of reason.

1. **Regional equivalents named once in this chapter** (R11, term-base rows of section 19, none named in an earlier
   chapter by grep): *distancia de equilibrio* (19.1), *integral de traslape*, *integral coulómbica*, *orbital de
   enlace*, *orbital de antienlace* (19.2), *mezcla sp* (19.3). *Hibridización* is "[once: no]" and is not named.
2. **LCAO**: the term base prefers the Spanish acronym CLOA with LCAO named once (R59c). Written "(CLOA; también LCAO,
   por sus siglas en inglés)" at the `\term`, CLOA afterward ("las dos filas CLOA" in 19.2).
3. **HOMO** keeps the English acronym (term base 15.01), expanded at its `\opchemterm` in 19.3.
4. **Born–Oppenheimer** written with a hyphen (R29), also in "curva de Born-Oppenheimer".
5. **Quantitative phrasings**: "X times deeper than" → "X veces el valor de"; "rises further than the
   bonding one falls, by the factor (1+S)/(1−S)" → "sube más de lo que baja …, en un factor de …" (R43d).
6. **"B2 holds its atoms X times as strongly"** is translated by its meaning, the ratio of dissociation energies
   (english_issues.md item 3).
7. **Figure fig-ch19-dia-mo (orbital diagrams)**: its alt text and long description are typed in the English .tex, so they are
   translated inline in `ch19_03.tex`; gas names in words (el nitrógeno, el oxígeno), as the brief asks. The alt text
   is shorter than the English ("Diagramas de orbitales: …") to stay near 150 characters.
8. **Percent labels in Figure fig-ch19-pol-ionic** (bars): "83.7%" labels changed to "83.7 %" by a strings entry `"#0%": "#0 %"`
   (R17); the CSV keeps its numbers.
9. **One alt text abbreviated**: s194-fig-alt says "ocho diatómicas" (eight diatomic [molecules]) to stay under the
   runner's limit with "por ciento" spelled out (a % sign is refused as a TeX special character).
10. **Worked-example "Method" steps** use *nosotros* ("Descomponemos…", "Usamos…"), as the pilot 10.4 does; the
    English imperatives there are part of the worked text, not an exercise.
