# Spanish chapter check, Chapter 23 (checker_es.md v1)

- **Checker:** fresh Spanish chapter checker, not the translator; Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- **Date and time:** 2026-11-24, 23:49 ET (`pilot/now_et.sh`).
- **Rules read in full:** CLAUDE.md; `agents/checker_es.md`; `agents/translator_es.md` v2.1 (lessons); `spec/estilo_es.md`
  0.4; `spec/termbase_es_book.md` 0.3 (sections A, C, E and F in full; every "[once: yes]" row of B and D extracted by
  script); `strings/README.md`; `checks/pilot_check.md`, `pilot_fixes.md`, `review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md` P3-P5.
- **Files read:** English `book/src/ch23_*` (10 files, English 2.1, `book/src` last changed at 0130b9a0); Spanish
  `translations/es/src/ch23_*` (10 files) and `strings/ch23_01.py`, `ch23_02.py`, `ch23_03.py`; the generated texts
  `build/compute/out/ch23_0N_es.tex`; the translator's `checks/ch23/notes.md`, `terms_new.md`, `titles.md`,
  `english_issues.md`.
- **Build checked:** `es_tr23.pdf` (23:30) and `build/html_es_tr23/` (23:35), orchestrator's build; gate log
  `build/es_tr23_gate.txt` (passed). Not rebuilt.

## Mechanical results

- **Structure** (own script, comments stripped, English against Spanish, all 10 files): `\label`, `\ref`, `\eqref`,
  `\val` keys identical and in the English order; `\begin{...}`, `\item`, `\term`, figure counts equal. 0 differences.
- **`numbers_es.py`:** 10 Spanish files of Chapter 23, 0 with problems (331 files in all, 0 with problems).
- **`english_left.py es_tr23.pdf build/html_es_tr23 --allow checks/english_allow.txt`:** 0 hits, 0 allowed. HTML
  data-table headers (Tiempo/µs, Superior, Inferior, Panel, Azobenceno) and `<summary>` labels are Spanish.
- **`collisions_es.py es_tr23.pdf`:** 2 candidates in this run, both false: "λmax = 451.0 nm 476 nm" (two separate
  labels of the carotene figure, extracted on one text line) and "Resolución En 10.0 s" (step label, then the
  sentence). The candidate named by the orchestrator, P23.5 (a) "Igualando el factor 0–0 de la ecuación 23.2 a la
  fracción", is also false: the words "de la ecuación" stand between 0–0 and 23.2. No R41 flag.
- **Named-once equivalents (R11):** Chapter 23 names five, each at its `\term`: *cruce entre sistemas* (23.2:64),
  *corrimiento de Stokes* (23.2:116), *extinción* and the English *quenching* (23.2:251-252), *radio de Förster*
  (23.2:342-343). None of them appears in chapters 0-22 (grep of `src/ch0*`-`ch22*`), none recurs in Chapter 23, so no
  second naming. Scan of every "[once: yes]" equivalent of the term base as a plain word in Chapter 23: hits only
  *rapidez* in "con rapidez" (adverb, allowed), *valor absoluto* for the size of a real signed total (23.1:51, allowed
  by the scope note), *por regla general* (23.2:108, "as a rule", not the rule-of-thumb sense), and *paso* in the sense
  of a step of the photophysical mechanism (E5). *desactivación* also names collisional deactivation in 10.5; that is
  the same physical idea, not a collision.
- **Other rules:** no *rapidez* for a rate; no "la Δ"; gas names in words in every alt text and long description;
  the one box name in running text is quoted (el recuadro “En la práctica”, 23.3:360); *usted* in every exercise,
  "Ahora usted" and challenge, *nosotros* in the text; no *tú*, *vos*, *vosotros*; no R38 (a) words; "ecuación
  diferencial de velocidad" for the rate equations; *semivida* not needed; percent with `\,\%`; `\kcm`, `\kcmseis`
  used as expected. Inline alt text of `ch23_03_schemes`: 167 characters (E19).

## Flags

E1
- **Where:** translations/es/src/ch23_01.tex:118
- **Class:** B (term)
- **Severity:** should-fix
- **Now:** `Una banda prohibida suele ser débil más que ausente`
- **Proposed:** `Una banda de una transición prohibida suele ser débil, no ausente`
- **Reason:** *banda prohibida* is the book's term for the band gap (15.2, 6 uses); a reader of "una banda prohibida" sees a band gap, not a band of a forbidden transition.

E2
- **Where:** translations/es/src/ch23_01_practice.tex:21
- **Class:** B (term)
- **Severity:** should-fix
- **Now:** `nombre todas las reglas que incumple una banda prohibida`
- **Proposed:** `nombre todas las reglas que incumple la transición cuando la banda está prohibida`
- **Reason:** Same collision as E1 with the band-gap term of 15.2.

E3
- **Where:** translations/es/src/ch23_01.tex:201
- **Class:** C
- **Severity:** should-fix
- **Now:** `desplazada en más que la anchura`
- **Proposed:** `desplazada una distancia mayor que la anchura`
- **Reason:** "desplazada en más que la anchura" is a word-for-word "displaced by more than"; Spanish names the distance.

E4
- **Where:** translations/es/src/ch23_02.tex:182
- **Class:** A (referent)
- **Severity:** should-fix
- **Now:** `de cualquier suceso que inicia la luz`
- **Proposed:** `de cualquier suceso iniciado por la luz`
- **Reason:** Read subject-first, "suceso que inicia la luz" is an event that starts the light; the English is an event that light starts (lesson "cuya X fija Y").

E5
- **Where:** translations/es/src/ch23_02.tex:54, 67, 85; translations/es/strings/ch23_02.py:70-71 (s232-fig1-long)
- **Class:** B (term)
- **Severity:** should-fix
- **Now / Proposed (five replacements):**
  - `flechas rectas marcan los pasos radiativos` → `flechas rectas marcan los procesos radiativos`
  - `Este paso cambia el espín total` → `Este proceso cambia el espín total`
  - `acelera los dos pasos de cruce` → `acelera los dos procesos de cruce`
  - (strings) `Las flechas rectas marcan pasos ` → `Las flechas rectas marcan procesos `
  - (strings) `radiativos, y las onduladas, pasos no radiativos.` → `radiativos, y las onduladas, procesos no radiativos.`
- **Reason:** *paso* for a step of a mechanism is the Mexican equivalent named once in Chapter 10 ([once: yes]) and off limits as a plain word; the mathnote of 23.2 itself calls these steps *etapas*, and Spanish photophysics says *procesos radiativos / no radiativos*. "Pasos no radiativos entre estados" (23.2:39, 44, radiationless passages) is another sense and stays.

E6
- **Where:** translations/es/src/ch23_02.tex:80
- **Class:** C (pronoun rule)
- **Severity:** should-fix
- **Now:** `sino una emisión contraria a la regla del espín, que el acoplamiento`
- **Proposed:** `sino una emisión contraria a la regla del espín, una regla que el acoplamiento`
- **Reason:** "que" can attach to *emisión* or to *regla*, both feminine; the English means the rule.

E7
- **Where:** translations/es/src/ch23_02.tex:356
- **Class:** C
- **Severity:** should-fix
- **Now:** `En la bibliografía se suele escribir`
- **Proposed:** `En la bibliografía, la eficiencia suele designarse con`
- **Reason:** "se suele escribir $E$" has no object; the preceding sentence is about the third line of the equation, so the reader cannot tell what is written E.

E8
- **Where:** translations/es/src/ch23_02.tex:382
- **Class:** C (R43d range)
- **Severity:** should-fix
- **Now:** `La eficiencia cambia entre aproximadamente la mitad y el doble de $R_0$`
- **Proposed:** `La eficiencia cambia en el intervalo de distancias que va de aproximadamente la mitad al doble de $R_0$`
- **Reason:** As written the efficiency takes values between half and twice R0; the range is one of distances (the next sentence's "ese intervalo" then has its noun). See also "source wording?".

E9
- **Where:** translations/es/src/ch23_02_solutions.tex:9
- **Class:** A (qualifier)
- **Severity:** should-fix
- **Now:** `lee en el espectro con un margen de apenas unos`
- **Proposed:** `lee en el espectro con una incertidumbre de unos`
- **Reason:** "con un margen de apenas ±1 nm" praises the reading as precise; the English says the maximum can be read only that well, which is why the shift is rounded.

E10
- **Where:** translations/es/src/ch23_02_practice.tex:63
- **Class:** B
- **Severity:** should-fix
- **Now:** `\SI{\val{s232-c3-td}}{\nano\second} solo y`
- **Proposed:** `\SI{\val{s232-c3-td}}{\nano\second} sin aceptor y`
- **Reason:** "tiene el tiempo de vida X ns solo" reads as "only X ns"; the English "alone" means without acceptor.

E11
- **Where:** translations/es/src/ch23_03.tex:146; ch23_03_solutions.tex:84; ch23_02_solutions.tex:53, 59
- **Class:** B (R43d)
- **Severity:** should-fix
- **Now / Proposed (four replacements):**
  - (ch23_03.tex) `más de $k_{21}/k_{10}=\val{s233-f2-ratio}$ de la` → `más de $k_{21}/k_{10}=\val{s233-f2-ratio}$ veces la`
  - (ch23_03_solutions.tex) `$k_{21}/k_{10}=\val{s233-f2-ratio}$ de la población` → `$k_{21}/k_{10}=\val{s233-f2-ratio}$ veces la población`
  - (ch23_02_solutions.tex) `es solo \val{s232-p4-rd} de la constante` → `es solo \val{s232-p4-rd} veces la constante`
  - (ch23_02_solutions.tex) `\val{s232-p4-rd} del límite de encuentro` → `\val{s232-p4-rd} veces el límite de encuentro`
- **Reason:** "0.010 de la población", "0.12 de la constante" calque "0.01 of"; Spanish says *n veces el valor de* (R43d) or *una fracción n de*, as the chapter does elsewhere ("una fracción … de su banda").

E12
- **Where:** translations/es/src/ch23_03.tex:31
- **Class:** B (R43g)
- **Severity:** should-fix
- **Now:** `con la misma frecuencia con que`
- **Proposed:** `tan a menudo como`
- **Reason:** In a sentence about photons of a given energy, "con la misma frecuencia" first reads as the optical frequency; the English means "as often as".

E13
- **Where:** translations/es/src/ch23_03.tex:112-113
- **Class:** C (pronoun rule)
- **Severity:** should-fix
- **Now / Proposed (two replacements):**
  - `termina en un nivel situado` → `termina en un nivel que está`
  - `fundamental, que se vacía con rapidez` → `fundamental y que se vacía con rapidez`
- **Reason:** "que se vacía con rapidez" attaches to the nearer *nivel fundamental*; the English means the lower laser level (result: "termina en un nivel que está por encima del nivel fundamental y que se vacía con rapidez").

E14
- **Where:** translations/es/src/ch23_03.tex:89, 117
- **Class:** C (lesson "into/to/back")
- **Severity:** should-fix
- **Now / Proposed (two replacements):**
  - `nivel de vuelta al nivel fundamental.` → `nivel al nivel fundamental.`
  - `el nivel 1 se vacía de vuelta en el` → `el nivel 1 se vacía hacia el`
- **Reason:** "va de este nivel de vuelta al", "se vacía de vuelta en" carry the English "back" word by word.

E15
- **Where:** translations/es/src/ch23_03.tex:333
- **Class:** A
- **Severity:** should-fix
- **Now:** `y corrige la geometría de la cubeta`
- **Proposed:** `y compensa el efecto de la geometría de la cubeta`
- **Reason:** "corrige la geometría" says the method changes the cell's geometry; the English "corrects for the geometry" means it cancels its effect.

E16
- **Where:** translations/es/src/ch23_03.tex:399
- **Class:** B
- **Severity:** should-fix
- **Now:** `\,\% menor a`
- **Proposed:** `\,\% menor con luz de`
- **Reason:** "un 5 % menor a 580 nm" reads in Latin American Spanish as "5 % less than 580 nm" (*menor a* = less than); the English is "lower at 580 nm" (result: "solo un 5 % menor con luz de 580 nm").

E17
- **Where:** translations/es/src/ch23_03.tex:265, 271, 318; ch23_03_practice.tex:26, 28, 29; ch23_03_solutions.tex:66
- **Class:** B (R43e)
- **Severity:** should-fix
- **Now / Proposed (seven replacements):**
  - `se divide en $\mathrm{O_2}$ y un átomo` → `se disocia en $\mathrm{O_2}$ y un átomo`
  - `un fotón divide una` → `un fotón disocia una`
  - `se dividen $\val{s233-ex-nabs-m}` → `se disocian $\val{s233-ex-nabs-m}`
  - (practice) `necesaria para dividir el ozono` → `necesaria para disociar el ozono`
  - (practice) `necesarios para dividir el $\mathrm{O_2}$` → `necesarios para disociar el $\mathrm{O_2}$`
  - (practice) `podría dividir el ozono` → `podría disociar el ozono`
  - (solutions) `podrían dividir el ozono` → `podrían disociar el ozono`
- **Reason:** "dividir una molécula" calques "split"; a Spanish chemist *disocia* (or *rompe*) a molecule; the text already says *energía de disociación* for the same step.

E18
- **Where:** translations/es/strings/ch23_02.py:88-89 (s232-fig2-alt)
- **Class:** B (agreement)
- **Severity:** should-fix
- **Now / Proposed (two replacements):**
  - `Cociente de fluorescencia en función de la acrilamida: dos rectas desde ` → `Cociente de fluorescencia en función de la concentración de acrilamida: dos rectas desde `
  - `#0, empinada para la NATA en agua y suave para la espectrina nativa.` → `#0, una empinada (NATA en agua) y otra suave (espectrina nativa).`
- **Reason:** The singular *empinada* has no noun after the plural *rectas*, and "en función de la acrilamida" drops the concentration the English names; the new alt text is 153 characters (runner limit 160).

E19
- **Where:** translations/es/src/ch23_03.tex:101 (alt text of ch23_03_schemes)
- **Class:** D (R53)
- **Severity:** should-fix
- **Now:** `{Dos esquemas de niveles de energía: un láser de tres niveles termina en el nivel fundamental, muy poblado, y uno de cuatro niveles, en un nivel que se vacía enseguida.}`
- **Proposed:** `{Dos esquemas de niveles: un láser de tres niveles termina en el nivel fundamental, muy poblado; uno de cuatro, en un nivel que se vacía enseguida.}`
- **Reason:** 167 characters against the limit of about 150 (R53; this inline alt text bypasses the runner's check); the proposal has 147 and keeps the content.

E20
- **Where:** translations/es/src/ch23_02.tex:39
- **Class:** A (qualifier)
- **Severity:** suggestion
- **Now:** `Casi todo lo que sigue a la absorción`
- **Proposed:** `La mayor parte de lo que sigue a la absorción`
- **Reason:** English "most", not "almost all".

E21
- **Where:** translations/es/src/ch23_01.tex:26
- **Class:** B
- **Severity:** suggestion
- **Now:** `Los rótulos de los dos estados fijan si la luz puede`
- **Proposed:** `Los símbolos de los dos estados determinan si la luz puede`
- **Reason:** The labels are the term symbols of the next subsection; *rótulo* is a figure label, and "fijan … fijan" repeats in one sentence.

E22
- **Where:** translations/es/src/ch23_01.tex:111
- **Class:** C
- **Severity:** suggestion
- **Now:** `El oxígeno muestra, una junto a otra, transiciones prohibidas y permitidas`
- **Proposed:** `El oxígeno muestra a la vez transiciones prohibidas y permitidas`
- **Reason:** The singular "una junto a otra" before a plural pair of nouns reads stiffly.

E23
- **Where:** translations/es/src/ch23_01_solutions.tex:52
- **Class:** C
- **Severity:** suggestion
- **Now:** `la frecuencia más baja del estado B, de un pozo más blando,`
- **Proposed:** `la frecuencia más baja del estado B, cuyo pozo es más blando,`
- **Reason:** The apposition "de un pozo más blando" hangs without a link to the B state.

E24
- **Where:** translations/es/src/ch23_02.tex:161
- **Class:** D (R45)
- **Severity:** suggestion
- **Now:** `intersistemas (con los subíndices de sus siglas inglesas), todas de primer orden.`
- **Proposed:** `intersistemas, todas de primer orden.`
- **Reason:** IC and ISC are already explained at both `\term`s and in the caption; R45 explains a kept subscript once, and this third gloss is content the English lacks.

E25
- **Where:** translations/es/src/ch23_02.tex:289
- **Class:** C
- **Severity:** suggestion
- **Now:** `puntos medidos en que se basan se publicaron solo como gráfica.`
- **Proposed:** `puntos medidos de los que proceden esas constantes se publicaron solo como gráfica.`
- **Reason:** "en que se basan" lacks a visible subject (the constants, two clauses back).

E26
- **Where:** translations/es/src/ch23_02_practice.tex:19
- **Class:** C
- **Severity:** suggestion
- **Now:** `La fluorescencia de la NATA en agua se desactiva con acrilamida con`
- **Proposed:** `La acrilamida desactiva la fluorescencia de la NATA en agua con`
- **Reason:** "con acrilamida con la pendiente" stacks two *con*; the active verb reads directly.

E27
- **Where:** translations/es/src/ch23_02_solutions.tex:111
- **Class:** C
- **Severity:** suggestion
- **Now:** `Por tanto, la intensidad, respecto de la que hay sin`
- **Proposed:** `Por tanto, la intensidad relativa a la que se obtiene sin`
- **Reason:** "respecto de la que hay sin desactivador" is clumsy for "relative to no quencher".

E28
- **Where:** translations/es/src/ch23_03_practice.tex:66
- **Class:** C (pronoun rule)
- **Severity:** suggestion
- **Now:** `de la pérdida de átomos de O y su tiempo de vida.`
- **Proposed:** `de la pérdida de átomos de O y el tiempo de vida de esos átomos.`
- **Reason:** "su" can refer to the rate constant, the loss or the atoms.

E29
- **Where:** translations/es/src/ch23_03.tex:18, 35
- **Class:** C
- **Severity:** suggestion
- **Now / Proposed (two replacements):**
  - `La luz crece al atravesar un medio solo cuando` → `La luz se amplifica al atravesar un medio solo cuando`
  - `y la luz crece en un` → `y la intensidad de la luz aumenta en un`
- **Reason:** "la luz crece" calques "light grows"; Spanish amplifies light or increases its intensity.

E30
- **Where:** translations/es/src/ch23_03.tex:352
- **Class:** C (pronoun rule)
- **Severity:** suggestion
- **Now:** `que determina cuánta luz usa realmente la etapa.`
- **Proposed:** `intensidad que determina cuánta luz usa realmente la etapa.`
- **Reason:** After "absorbe allí el O₂," the relative "que" first attaches to O₂; repeating the noun names the absorption strength.

E31
- **Where:** translations/es/src/ch23_01.tex:226; ch23_01_practice.tex:76
- **Class:** C
- **Severity:** suggestion
- **Now / Proposed (two replacements):**
  - `da entonces el factor 0--0 de la ecuación~\ref{eq-ch23-ele-fc} como` → `da entonces para el factor 0--0 de la ecuación~\ref{eq-ch23-ele-fc} la expresión`
  - (practice) `hasta cada nivel superior como $\mathrm{e}^{-s}s^{v'}/v'!$` → `hasta cada nivel superior en la forma $\mathrm{e}^{-s}s^{v'}/v'!$`
- **Reason:** "da X como fórmula" calques "gives X as".

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 3 | 1 | 4 |
| B language or term | 0 | 9 | 1 | 10 |
| C fluency | 0 | 6 | 9 | 15 |
| D completeness | 0 | 1 | 1 | 2 |
| **All** | **0** | **19** | **12** | **31** |

Paragraphs with at least one should-fix: about 28 of about 180 (104 text blocks with captions, 33 practice items,
33 solutions, about 10 figure-string blocks), roughly 15 %.

## Verdict

The chapter reads as competent, mostly natural university Spanish; register, numbers, signs, conditions and the
book's distinctions (state/level, rate/rate constant, lifetime/half-life, quantum yield) are the English ones in every
paragraph checked, and nothing is added or dropped beyond one extra gloss of IC/ISC. What a Spanish-speaking professor
would still mark is a layer of word-level calques (*dividir* a molecule, *de vuelta*, "0.01 de la población", *la luz
crece*), four phrases that collide with another meaning (*banda prohibida* = band gap, *frecuencia* = how often, *menor
a* = less than, *solo* = alone), and a few relative clauses whose subject or antecedent can be read two ways.

## For OS

1. **English subscripts not in estilo_es §6a:** k_q (quenching), k_p (pump), n_ph (photon), k_T, τ_D, τ_DA (transfer,
   donor, donor-acceptor) stay unexplained, as in the English and German books (translator note 10). Add them to the
   "Subíndices del inglés" page, or leave them?
2. **Scope of the term-base row "step" (paso, [once: yes]):** E5 reads radiative and nonradiative steps of the
   Jablonski scheme as steps of a mechanism, so *paso* is off limits there. If OS prefers to limit the row to chemical
   mechanisms, E5 can be dropped.
3. **"banda prohibida" (E1, E2):** a book-wide rule would help: *banda prohibida* only for the band gap; a band of a
   forbidden transition said in other words. Chapters 21, 22 and 24 may have the same collision (not checked here).
4. **Flash lamp:** *lámpara de destello* follows the term-base row *fotólisis de destello* (open, native); *lámpara de
   flash* is also heard. For the native reviewer with that row.

## Source wording? (English 2.2 candidates)

- `book/src/ch23_02.tex:352`: "The efficiency changes between about half and twice $R_0$" names the efficiency where
  the range is one of distances ("changes over distances between about half and twice $R_0$").
- `book/src/ch23_02.tex:61-63`: "the forces that couple two states without light act on the charges of the electrons
  as well" leaves implicit the point (these forces, like light, act only on the charges and so cannot flip a spin).
- The translator's note on `ch23_02.tex:162-163` ("falls by the factor e"): agreed, no change needed.
