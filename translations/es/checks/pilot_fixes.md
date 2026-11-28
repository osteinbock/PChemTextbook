# Spanish pilot: fixes after the independent check (`pilot_check.md`)

Fixer: Opus 5.5, 2026-11-23. Rules: `spec/estilo_es.md` 0.3 (new R43d), term base regenerated with three new rows.
No number, `\val`, label or macro was changed; every `\val` key keeps its English count (gate check 4).
"Applied" means the checker's proposal or a close variant (noted). Rebuilt and gated as `es_fix10_04`, `es_fix14_01`,
`es_fix25_01`.

## Section 10.4 and the Chapter 10 opener

| id | decision | reason or note |
| --- | --- | --- |
| S10-1 | applied | *La regla es una guía aceptable solo para … y para …*: *solo* now restricts the conditions (R43a). |
| S10-2 | applied | Clitic replaced by the noun phrase *una energía de activación negativa*. |
| S10-3 | applied | *calcule el factor por el que … supera a la de …*. |
| S10-4 | applied | *va desde #11, a #12 kelvin, hasta #13, a #14 kelvin*; also *hasta alcanzar #17, a #18 kelvin* (comma separates value and temperature when read aloud). |
| S10-5 | applied | *devuelve* → *reproduce*. |
| S10-6 | applied | *con la derivada despejada*. |
| S10-7 | applied | *en cada una con metano de los dos recipientes*. |
| S10-8 | applied | *las mediciones a la temperatura más baja y a la más alta dieron*. |
| S10-9 | applied | *la cantidad de energía en que los productos superan a los reactivos*. |
| S10-10 | applied | *que, aproximadamente, es como mínimo igual a*; both qualifiers kept. |
| S10-11 | applied | *incluso la gráfica de Arrhenius de una sola etapa se curva*. |
| S10-12 | applied (variant) | *demasiado deprisa, en un factor de aproximadamente X*, the form of R43d. |
| S10-13 | applied | *en algún par baja hasta apenas*. |
| S10-14 | applied | *se curva hacia arriba*, as text and caption. |
| S10-15 | applied | *decide* → *determina*. |
| S10-16 | applied | *explican el origen de su ley de velocidad*. |
| review point | applied | "*n* veces más despacio / más lenta / más rápida / más pronunciada" (10.4 practice box, the solutions on N2O5 and N2O4, the opener) → *más lenta en un factor de X*, *se acelere en un factor de X*, *con una pendiente unas X veces la de* (English "times as steeply"). Written *en un factor de*, not *por un factor de*: the checker flags *por* as a calque (S25-6) and 10.4 already used *en un factor de*. |

## Section 14.1

| id | decision | reason or note |
| --- | --- | --- |
| S14-1 | applied | *momento lineal* at the first use in 14.1 (line 33), *momento* after; new term-base row "linear momentum (p)". Chapter 13's first use follows when it is translated. |
| S14-2 | applied | *muy parecido al de una cuerda pulsada*. |
| S14-3 | applied | *halle cuántas veces … supera al del segundo*. |
| S14-4 | kept | Term-base decision, not a translator slip: *joule* is open as OS 9 (SI form against *julio*), *electronvoltios* is open (native). Referred to OS 9; the Spanish follows whichever pair OS chooses. |
| S14-5 | applied | *devuelve* → *da* (twice); *devolver el seno* → *reproducir el seno*. The solutions' *devuelve el punto a 1* (rotation brings the point back) is the literal sense and stays. |
| S14-6 | kept | Needs the figure tool to split "1.2i" into a placeholder (tool note); the alt text gives b = #2 in the same sentence, so nothing is lost. Outside `src/` and `strings/`. |
| S14-7 | applied | *hasta su valor máximo*. |
| S14-8 | applied | *que podemos elegir libremente*. |

## Section 25.1

| id | decision | reason or note |
| --- | --- | --- |
| S25-1 | applied | *disminuye(n), multiplicándose por el (mismo) factor* in the text (lines 17, 133, 296, 426), practice (two items) and solutions; the mathnote's "*se multiplica por* exp(ΔS/kB)" is not a fall and stays. Source note (R43c) left to OS: the English "falls by the factor exp(−x)" is loose. |
| S25-2 | applied | *está, por tanto, en cada instante cerca de esta probabilidad*. |
| S25-3 | applied | *una distribución ancha de puntos para #0 moléculas, un pico estrecho para #1*. |
| S25-4 | kept | No number is wrong; supplying the number words from the script needs a placeholder for words in the strings tool, as the checker's tool note says. For the next tool change. |
| S25-5 | applied | *¿En qué factor cambia …?* |
| S25-6 | applied | *en un factor de*. |
| S25-7 | applied | *puebla cada vez menos los niveles superiores, escalón por escalón*. |
| S25-8 | applied | *suben mucho*. |
| S25-9 | applied | *vibra respecto de la superficie*. |
| S25-10 | applied | *sea más de … veces la de J = 0*. |
| S25-11 | applied | *ve disminuir su fracción del mismo modo*. |
| S25-12 | applied | *poco precisa*. |
| S25-13 | applied | *cociente* throughout: the key idea and line 352 rephrased as "*el cociente de las poblaciones es …*"; line 55 *por la misma razón* means "reason" and stays. New term-base row "ratio". |

## Rule file and term base

- `estilo_es.md` 0.3: R43d, a table of quantitative phrasings (by a factor of, by what factor, *n* times larger or
  faster, *n* times too fast, falls by a factor, ratio, increase/decrease by, percent, only if, returns, solved for).
- Term base: rows "linear momentum (p)", "evaluated (data, expression)" → *recomendado*, "ratio (a/b, a quantity)" →
  *cociente*, all open (native). Added as `ADD_CORE` in `termwork/tools/overrides.py` (the research tables have no row
  to override); `make_tb.py` now appends them to part A (one-line change); term base and `os_review_es.md` counts
  regenerated (1018 rows).

Count: 34 applied (7 of 8 should-fix; 27 of 29 minor), 3 kept (S14-4, S14-6, S25-4), plus the 10.4 review point.
