# Check flags, Chapter 12 (Spanish full run)

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort, a fresh agent, not the translator. Flags only; nothing else was edited.
- **Date and time:** 2026-11-24T22:02 ET (`pilot/now_et.sh`).
- **Rules read:** `spec/estilo_es.md` 0.4 (in full); `spec/termbase_es_book.md` 0.3 (header, sections A, B Ch. 0-5,
  C, F, G in full; other sections searched for the terms the chapter uses); `spec/strings_glossary_es.md`;
  `strings/README.md`; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md` P3-P5; CLAUDE.md hard rules 1-4; orchestrator rules of tonight
  (balanceada, densidad molar, concentración molar, tendencia a escapar; Δ masculine; volt, ampere).
- **Files read:** English `book/src/ch12_opener.tex`, `ch12_0{1,2}{,_practice,_solutions}.tex` (English 2.1, commit
  0130b9a0) and the figure texts of `book/compute/ch12/ch12_0{1,2}.py`; Spanish `translations/es/src/ch12_*.tex`
  (7 files), `strings/ch12_0{1,2}.py`, the generated `build/compute/out/ch12_0{1,2}_es.tex`; the translator's
  `checks/ch12/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`.
- **Build checked:** `es_tr12.pdf` (21:49 ET) and `build/html_es_tr12/` (21:52 ET), both newer than every source and
  strings file (latest 21:41 ET), so no rebuild. PDF read with `pdftotext -layout`; HTML alt texts, `<summary>`
  labels, data-table headers and captions read from the pages; the four figure previews `build/look/es_ch12_*.png`
  looked at.

## Mechanical results

- `english_left.py es_tr12.pdf build/html_es_tr12 --allow checks/english_allow.txt`: **0 hits, 0 allowed.**
- `collisions_es.py es_tr12.pdf`: 5 candidates, all false (PDF lines 363 and 1087: a displayed fraction and the axis
  tick labels of figure 12.4; lines 452 and 464: a number ending one sentence and the next sentence starting with
  "De …").
- `numbers_es.py ch12`: 7 files, 0 problems (`\val` 142, 55, 124, 133, 40, 132, 2).
- Structure (own count, English against Spanish, every file): same `\label`, `\ref` and `\figimage` sequences in the
  same order, same `\begin` environments, practice and challenge items, solutions, `\isotope`, `\term` (16),
  `\step`, subsections, displayed equations and `$` count. No difference.
- Equivalents named once in this chapter: *difusividad* (12.1, at `\term{coeficiente de difusión}`), *caminata
  aleatoria o paseo aleatorio* (12.2, at `\term{camino aleatorio}`), *ecuación de Stokes-Einstein* (12.2, at its
  `\term`), *ecuación de difusión* (12.2, "también llamada", as the English). Each once, at its `\term`, none named in
  Ch. 0-11 (grep of `ch0*_*.tex`, `ch1[01]_*.tex`), none used again. Equivalents used as plain words: *rapidez* 11
  times (E2-E12), *temperatura absoluta* twice (E13, E14). *momento lineal* at the first use (12.1 Math note), then
  *momento*: correct. GFP expanded once with `\en{}` (R59c): correct.
- Orchestrator rules: *concentración molar* missing once (E1); *densidad molar*: the English says "amount of
  substance per volume", not "amount density", so the literal Spanish is right; *balanceada*, *tendencia a escapar*,
  Δ, volt, ampere: not used in Ch. 12. Register: *nosotros* in text, *usted* in every exercise and Ahora usted; no
  *tú*, *vos*, *vosotros*. Percent with thin space, R26 quotation marks, R32 cross-references, ⟨v⟩ for v_mean, *esferas
  rígidas* as in Ch. 1 and 11: correct throughout. Index (PDF): the four equivalents lead by "véase" to their headwords.

## Flags

Line numbers are those of the Spanish file. "\n" in Now marks a line break of the source.

**E1.** Where: `src/ch12_01.tex:39`. Class: B. Severity: should-fix.
Now: `donde $c_\mathrm{B}$ es la concentración de B.`
Proposed: `donde $c_\mathrm{B}$ es la concentración molar de B.`
Reason: English "amount concentration"; term base A (orchestrator, 2026-11-24) *concentración molar*, as `ch10_01.tex:43`.

**E2.** Where: `src/ch12_01.tex:15`. Class: B. Severity: should-fix.
Now: `El mismo modelo indica con qué rapidez se`
Proposed: `El mismo modelo indica cuán deprisa se`
Reason: *rapidez* is the "[once: yes]" equivalent of *velocidad* (rate), named in 10.1; used here as a plain word (as Ch. 11 E8; see for OS 1).

**E3.** Where: `src/ch12_01.tex:203`. Class: B. Severity: should-fix.
Now: `multiplicada por la rapidez con que se mueve`
Proposed: `multiplicada por la velocidad con que se mueve`
Reason: this is the molecule's speed ⟨v⟩, which the same paragraph calls *velocidad media*; *rapidez* (Latin American physics word for speed) gives it a second name.

**E4.** Where: `src/ch12_01.tex:261` (example title; also `checks/ch12/titles.md`). Class: B. Severity: should-fix.
Now: `\begin{example}{¿Con qué rapidez se difunden las moléculas de nitrógeno entre sí?}`
Proposed: `\begin{example}{¿Cuán deprisa se difunden las moléculas de nitrógeno entre sí?}`
Reason: as E2.

**E5.** Where: `src/ch12_01.tex:465`. Class: B. Severity: should-fix.
Now: `mide la rapidez con que se iguala en el gas`
Proposed: `mide lo deprisa que se iguala en el gas`
Reason: as E2.

**E6.** Where: `src/ch12_01.tex:466-467`. Class: B. Severity: should-fix.
Now: `mide la rapidez con\nque se iguala la energía`
Proposed: `mide lo deprisa\nque se iguala la energía`
Reason: as E2.

**E7.** Where: `src/ch12_01.tex:469`. Class: B. Severity: should-fix.
Now: `las tres se propagan con la misma rapidez`
Proposed: `las tres se propagan con la misma velocidad`
Reason: as E2; the English says "at the same rate", the term-base word for a rate is *velocidad*.

**E8.** Where: `src/ch12_01_solutions.tex:118`. Class: B. Severity: should-fix.
Now: `no depende de la rapidez con que se mueve una molécula`
Proposed: `no depende de la velocidad con que se mueve una molécula`
Reason: as E3 (the speed of a molecule).

**E9.** Where: `src/ch12_02.tex:7-8` (Idea clave; also printed in the Resumen del capítulo). Class: B. Severity: should-fix.
Now: `pone un techo a la rapidez con\nque pueden encontrarse dos solutos`
Proposed: `pone un techo a la velocidad con\nque pueden encontrarse dos solutos`
Reason: as E2; the chapter opener already says "pone un techo a la velocidad con que dos moléculas … pueden encontrarse".

**E10.** Where: `src/ch12_02.tex:365`. Class: B. Severity: should-fix.
Now: `está limitada por la rapidez con que sus`
Proposed: `está limitada por lo deprisa que sus`
Reason: as E2.

**E11.** Where: `src/ch12_02.tex:435-436`. Class: B. Severity: should-fix.
Now: `sino por la rapidez\ncon que sus reactivos se encuentran`
Proposed: `sino por lo deprisa\nque sus reactivos se encuentran`
Reason: as E2.

**E12.** Where: `src/ch12_02.tex:477`. Class: B. Severity: should-fix.
Now: `midiendo con qué rapidez volvían a entrar por difusión`
Proposed: `midiendo cuán deprisa volvían a entrar por difusión`
Reason: as E2.

**E13.** Where: `src/ch12_02.tex:357-358`. Class: B. Severity: should-fix.
Now: `El cociente de las\ntemperaturas absolutas aporta`
Proposed: `El cociente de las\ntemperaturas termodinámicas aporta`
Reason: *temperatura absoluta* is the "[once: yes]" equivalent of *temperatura termodinámica*, named in 1.1; here a plain word (the English says "absolute temperatures"; see for OS 2).

**E14.** Where: `src/ch12_02_solutions.tex:64`. Class: B. Severity: should-fix.
Now: `cambia la temperatura absoluta solo en un pequeño`
Proposed: `cambia la temperatura termodinámica solo en un pequeño`
Reason: as E13.

**E15.** Where: `src/ch12_01_practice.tex:8`. Class: B. Severity: should-fix.
Now: `difiere de la dependencia en $T^{3/2}$ del`
Proposed: `difiere del crecimiento como $T^{3/2}$ del`
Reason: *dependencia en* calques "dependence on" (Spanish *dependencia de*); the text it points to says "$D$ crece como $T^{3/2}/p$".

**E16.** Where: `src/ch12_01_solutions.tex:5`. Class: B. Severity: should-fix.
Now: `La dependencia en $T^{3/2}$ del texto`
Proposed: `El crecimiento como $T^{3/2}$ del texto`
Reason: as E15.

**E17.** Where: `src/ch12_01.tex:185-186`. Class: C. Severity: should-fix.
Now: `coincide con la\necuación~\ref{eq-ch12-flx-visc} con la ecuación~\ref{eq-ch12-flx-eta}.`
Proposed: `coincide con la\necuación~\ref{eq-ch12-flx-visc} si se toma $\eta$ de la ecuación~\ref{eq-ch12-flx-eta}.`
Reason: "coincide con la ecuación X con la ecuación Y": two *con* in a row, the second reads as part of the first.

**E18.** Where: `src/ch12_01.tex:257-258`. Class: C. Severity: should-fix.
Now: `por convección en la cámara, que la estimación no\nincluye.`
Proposed: `por convección en la cámara, dos procesos que la estimación no\nincluye.`
Reason: pronoun rule: *que* points first to *la cámara* (the estimate leaves out the gap); the English means radiation and convection.

**E19.** Where: `src/ch12_01.tex:332`. Class: B. Severity: should-fix.
Now: `confirman de cerca la predicción para la presión`
Proposed: `confirman con precisión la predicción para la presión`
Reason: R43e: *de cerca* goes with *seguir* or *observar*, not with *confirmar* ("bear out closely").

**E20.** Where: `src/ch12_01.tex:360`. Class: C. Severity: should-fix.
Now: `transporta su momento solo la mitad de lejos`
Proposed: `transporta su momento solo a la mitad de distancia`
Reason: *la mitad de lejos* is a literal "half as far".

**E21.** Where: `src/ch12_01_solutions.tex:96-97`. Class: A. Severity: should-fix.
Now: `la energía que transporta el argón, el cociente de las dos conductividades.`
Proposed: `la energía que transporta el argón; ese factor es el cociente de las dos conductividades.`
Reason: R43f: the trailing apposition attaches to *el argón* (or to the energy); the English means the factor.

**E22.** Where: `src/ch12_01_solutions.tex:132`. Class: C. Severity: should-fix.
Now: `que se difunde en $\isotope{4}{He}$, lo que lo aumenta.`
Proposed: `que se difunde en $\isotope{4}{He}$; su menor masa aumenta el cociente.`
Reason: pronoun rule: *lo* can point to ³He or to the value; the English says the lighter ³He raises the ratio.

**E23.** Where: `src/ch12_02.tex:58-59`. Class: C. Severity: should-fix.
Now: `cómo se curva la gráfica, su\ncurvatura.`
Proposed: `cómo se curva la gráfica, es decir, su\ncurvatura.`
Reason: R43f: the bare apposition identifies *la gráfica* with its curvature.

**E24.** Where: `src/ch12_02.tex:89`. Class: C. Severity: should-fix.
Now: `la cantidad en la lámina cambia con la diferencia de ambas velocidades,`
Proposed: `la cantidad en la lámina cambia a una velocidad igual a la diferencia de ambas,`
Reason: *cambia con* reads as "changes along with"; the English says it changes at the difference of the two rates.

**E25.** Where: `src/ch12_02.tex:123`. Class: A. Severity: should-fix.
Now: `oxígeno disuelto liberado a través de un tubo de agua`
Proposed: `oxígeno disuelto liberado en toda la sección de un tubo de agua`
Reason: *a través de* reads as "released through a tube"; the English means a layer spanning the tube's cross-section at x = 0.

**E26.** Where: `src/ch12_02.tex:135-136`. Class: A. Severity: should-fix.
Now: `cuya anchura fija\n$w$.`
Proposed: `cuya anchura está fijada por\n$w$.`
Reason: object-verb-subject order: read first as "whose width fixes w", the reverse of the English.

**E27.** Where: `src/ch12_02.tex:303`. Class: A. Severity: should-fix.
Now: `cuya intensidad fija $k_\mathrm{B}T$, con este`
Proposed: `cuya intensidad está fijada por $k_\mathrm{B}T$, con este`
Reason: as E26: read first as "whose strength fixes k_BT".

**E28.** Where: `src/ch12_02.tex:148`. Class: B. Severity: should-fix.
Now: `Con diez veces más tiempo, la anchura del perfil se multiplica solo por`
Proposed: `Si el tiempo se multiplica por diez, la anchura del perfil aumenta solo en un factor de`
Reason: R43d and term base "times larger": avoid *n veces más*; the next line ("$10^{1/2}$, aproximadamente …") stays.

**E29.** Where: `src/ch12_02.tex:164` (caption of figure 12.3). Class: B. Severity: should-fix.
Now: `\caption{Con diez veces más tiempo, la anchura de una capa que se difunde se multiplica solo por`
Proposed: `\caption{Si el tiempo se multiplica por diez, la anchura de una capa que se difunde aumenta solo en un factor de`
Reason: as E28; the next line ("unos \val{s122-f1-wratio}, …") stays.

**E30.** Where: `src/ch12_02.tex:175`. Class: C. Severity: should-fix.
Now: `A veces se imagina una capa que se difunde como un frente que avanza como una onda`
Proposed: `A veces se imagina que una capa que se difunde es un frente que avanza como una onda`
Reason: "se difunde como un frente" reads as "diffuses like a front"; two *como* in one clause.

**E31.** Where: `src/ch12_02.tex:228`. Class: A. Severity: should-fix.
Now: `es aproximadamente \val{s122-gas-liq} veces este valor`
Proposed: `es aproximadamente \val{s122-gas-liq} veces el del agua`
Reason: R43f: *este valor* points to the nearest number, x_rms in micrometers; the English compares the two self-diffusion coefficients.

**E32.** Where: `src/ch12_02.tex:342`. Class: C. Severity: should-fix.
Now: `Al calentarlo, la viscosidad de un líquido cambia en el sentido opuesto a la de un gas.`
Proposed: `Al calentar un líquido, su viscosidad cambia en el sentido opuesto a la de un gas.`
Reason: the clitic *lo* comes before any noun it could refer to.

**E33.** Where: `src/ch12_02.tex:359`. Class: C. Severity: should-fix.
Now: `interpolado entre los valores tabulados linealmente en $\ln\eta$`
Proposed: `interpolado linealmente en $\ln\eta$ entre los valores tabulados`
Reason: "valores tabulados linealmente" reads as values tabulated linearly; the adverb belongs to the interpolation.

**E34.** Where: `src/ch12_02.tex:412`. Class: C. Severity: should-fix.
Now: `Al introducirlo en la`
Proposed: `Al introducir ambas expresiones en la`
Reason: *lo* has no antecedent; two expressions ($D_\mathrm{AB}$ and $d_\mathrm{AB}$) are inserted.

**E35.** Where: `src/ch12_02_practice.tex:67`. Class: B. Severity: should-fix.
Now: `Una molécula realiza caminos aleatorios independientes`
Proposed: `Una molécula describe caminos aleatorios independientes`
Reason: R43e calque (*realizar*).

**E36.** Where: `strings/ch12_02.py:42-43` (s122-fig1-alt). Class: A. Severity: should-fix.
Now: `la anchura se triplica cada "\n        "vez que el tiempo`
Proposed: `la anchura se multiplica por unos tres "\n        "si el tiempo`
Reason: the English says "about threefold" (10^½ = 3.16); *se triplica* drops "about". Result 154 characters with the numbers, under the runner's 160.

**E37.** Where: `strings/ch12_01.py:14` (figure 12.1, panel (b) axis title). Class: D. Severity: should-fix.
Now: `"Cociente de viscosidades, $\\eta/\\eta$(#0 bar)"`
Proposed: `"Cociente de viscosidades,\n$\\eta/\\eta$(#0 bar)"`
Reason: in `build/look/es_ch12_01_pressure.png` the long panel (b) title runs into the second line of panel (a)'s title ("bar)" touches "por volumen"); look at the preview again after the change.

**E38.** Where: `strings/ch12_01.py:62` (s121-fig2-alt). Class: B. Severity: suggestion.
Now: `que la raíz de la temperatura.`
Proposed: `que la raíz cuadrada de la temperatura.`
Reason: the English says "square root"; 152 characters with the numbers.

**E39.** Where: `strings/ch12_01.py:44` (s121-fig1-alt). Class: B. Severity: suggestion.
Now: `"Dos gráficas según la presión: `
Proposed: `"Dos gráficas en función de la presión: `
Reason: glossary §5 pattern "Gráfica de X en función de Y"; 155 characters.

**E40.** Where: `src/ch12_01.tex:72`. Class: C. Severity: suggestion.
Now: `aumentan monótonamente con la altura`
Proposed: `aumentan de manera uniforme con la altura`
Reason: *monótonamente* is a mathematical term and reads stiffly for "rise steadily".

**E41.** Where: `src/ch12_01.tex:114`. Class: C. Severity: suggestion.
Now: `con el signo que envía el flujo cuesta abajo`
Proposed: `con el signo que hace que el flujo vaya de los valores altos a los bajos`
Reason: *cuesta abajo* is a literal "downhill"; the plain statement reads better.

**E42.** Where: `src/ch12_01.tex:413-414`. Class: C. Severity: suggestion.
Now: `A baja temperatura, atraen a\nmoléculas lentas hacia colisiones`
Proposed: `A baja temperatura, desvían\nmoléculas lentas hacia colisiones`
Reason: "Las atracciones … atraen": same stem twice (P5).

**E43.** Where: `src/ch12_02.tex:176-177`. Class: C. Severity: suggestion.
Now: `sin llegar nunca a\nalcanzarlo.`
Proposed: `sin alcanzarlo\nnunca.`
Reason: *llegar a alcanzar* is redundant.

**E44.** Where: `src/ch12_02.tex:267`. Class: B. Severity: suggestion.
Now: `o las devuelven.`
Proposed: `o las reflejan.`
Reason: *devolver* means to give back; "turn them back" at a membrane is *reflejar*.

**E45.** Where: `src/ch12_02.tex:451-452`. Class: C. Severity: suggestion.
Now: `tiene una constante de\nvelocidad que es \val{s122-hoh-ratio} veces $k_\mathrm{d}$.`
Proposed: `es más rápida que el techo: su\nconstante es \val{s122-hoh-ratio} veces $k_\mathrm{d}$.`
Reason: the sentence already gave $k$ with *con*; "tiene una constante de velocidad que es" repeats it.

**E46.** Where: `src/ch12_02.tex:487-488`. Class: B. Severity: suggestion.
Now: `como mostró el\nrecuadro de la idea errónea,`
Proposed: `como mostró el\nrecuadro “Idea errónea frecuente”,`
Reason: the feature's name, as `ch06_03_practice.tex` and `ch08_02_practice.tex` write it.

**E47.** Where: `src/ch12_02_practice.tex:76`. Class: B. Severity: suggestion.
Now: `del recuadro de la idea errónea?`
Proposed: `del recuadro “Idea errónea frecuente”?`
Reason: as E46.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 6 | 0 | 6 |
| B language or term | 0 | 20 | 5 | 25 |
| C fluency | 0 | 10 | 5 | 15 |
| D completeness | 0 | 1 | 0 | 1 |
| **all** | **0** | **37** | **10** | **47** |

A: E21, E25-E27, E31, E36. B should-fix: E1-E16, E19, E28, E29, E35; B suggestion: E38, E39, E44, E46, E47.
C should-fix: E17, E18, E20, E22-E24, E30, E32-E34; C suggestion: E40-E43, E45. D: E37.
Paragraphs: about 150 units (running-text paragraphs, captions, opener blocks, 24 practice items, 24 solutions, 8 alt
texts and long descriptions); about 31 carry at least one should-fix, about 21 %. Without the 13 *rapidez* and
*temperatura absoluta* flags (one book-wide question, for OS 1-2), about 20 units, 13 %.

## Verdict

The chapter reads as fluent, correct university Spanish, and its meaning is the English one: every number, sign,
condition, held-fixed quantity and distinction (flux and gradient, mean square and root mean square, stick and slip,
self-diffusion and diffusion) survives, the structure matches the English exactly, and nothing English is left. What
remains is small: one missing *molar* (E1), a few relative clauses whose word order or referent can be read the wrong
way (E25-E27, E31, E21), some literal phrasings (*la mitad de lejos*, *confirman de cerca*, *dependencia en*), and the
book-wide question of plain *rapidez*.

## For OS

1. **Plain *rapidez*** (E2-E12; Ch. 11 E8, E9 and for OS 5 there): 11 uses in Ch. 12, about 20 in Ch. 2-11 ("con qué
   rapidez", "la rapidez con que"). The term base names *rapidez* once as the Mexican equivalent of *velocidad*. Is the
   ban meant to cover the everyday "how fast"? Where it names a molecule's speed (E3, E8) it is a second name for
   *velocidad* in any case.
2. **Plain *temperatura absoluta*** (E13, E14; also `ch02_04`, `ch10_04`): the English itself says "absolute
   temperature" there. Flag as the rule says, or exempt where the English uses the word?
3. **Root mean square against mean square** (translator's note 1, `terms_new.md`): *raíz del desplazamiento cuadrático
   medio* for x_rms keeps *desplazamiento cuadrático medio* for ⟨x²⟩, but Ch. 1's *velocidad cuadrática media* already
   includes the root. Spanish sources use the long form for x_rms (LibreTexts es, Tokmakoff, "Movimiento browniano";
   UGR TFG), so the choice is supported; the adjective now means two things across the book. A native reviewer row.
4. ***forma con adherencia / con deslizamiento*** (stick and slip, no term-base row): Spanish fluid mechanics says
   *condición de no deslizamiento* (UNAM Facultad de Química, UNICEN notes) for stick; *adherencia* is clear and avoids
   a double negative. A native reviewer row.

## Source wording? (R43c; English 2.2 candidates)

1. `book/src/ch12_01.tex:215`: "while the smaller heat capacity costs a factor of \val{s121-he-fc}" (0.599): neither
   multiply nor divide is said (the pilot's "costs a factor"). Agree with the translator's `english_issues.md`.
2. `book/src/ch12_02_solutions.tex:155-156`: "their encounters are about three times more frequent than $8RT/(3\eta)$
   suggests": "three times more" can be read as 3 or 4 times, and "three" is typed for the computed
   \val{s122-c3-fac} (R1). Candidate: "about \val{s122-c3-fac} times as frequent as".
