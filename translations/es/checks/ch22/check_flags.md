# Chapter 22 check flags (Spanish full run)

- **Checker:** Spanish chapter checker (`agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- **Date and time:** 2026-11-24T23:44 ET (`pilot/now_et.sh`).
- **Source:** English 2.1, `book/src/ch22_*.tex` (commit 0130b9a0) and the English figure texts in
  `build/compute/out/ch22_0?.tex`.
- **Files read in full:** `src/ch22_opener.tex`, `src/ch22_0[1-5].tex`, `src/ch22_0[1-5]_practice.tex`,
  `src/ch22_0[1-5]_solutions.tex`, `strings/ch22_0[1-5].py` (all FIG, CSV, VALUES, TIKZ entries), the generated
  `build/compute/out/ch22_0?_es.tex`, the translator's `checks/ch22/` notes (notes, titles, terms_new,
  english_issues); rule files `spec/estilo_es.md` 0.4 in full, `spec/termbase_es_book.md` 0.3 (sections A, D 13–20,
  E 21–22, F, G and the header), `strings/README.md`, `checks/pilot_fixes.md`, `checks/review_pilot_gpt.md`,
  `translations/de/checks/os_comments_2026-11-23.md` P3–P6, `agents/translator_es.md` v2.1 (lessons and scope notes).
- **Build checked:** `es_tr22.pdf` (2026-11-24 23:27) and `build/html_es_tr22/` (23:32), both newer than every
  source (latest `src/ch22_01.tex`, 23:22), so no rebuild. PDF read with `pdftotext -layout`; HTML pages
  Ch22.S1–S5, Sx1, Sx2 read for alt texts, `<details>` long descriptions and data-table headers.

## Mechanical results

- **Structure (script, English against Spanish, comments stripped):** `\label`, `\ref`, `\eqref`, `\val`
  (multiset), `\begin`, practice/challenge items, `\term`, `\opchemterm`, `\step`, `\figimage`, `\solution`, `\SI`,
  `\en`: identical in all 16 files; label/ref order identical.
- **Gate es_tr22:** labels_es 93 labels, 0 differ; numbers_es 16 files, 0 problems; veraPDF UA-2 pass; reflow 0
  FAIL (6 OK-SCROLL tables); fallbacks empty.
- **`english_left.py es_tr22.pdf build/html_es_tr22 --allow checks/english_allow.txt`:** 0 hits, 0 allowed.
- **`collisions_es.py es_tr22.pdf`:** 3 candidates, all false: "A = 0.800 a 451.0 nm 0.8" and "superficie, 288 K
  0.3" are figure labels set beside a text column; the third is a math fragment of 22.5.
- **"(también X)" equivalents:** 17 named, each at a `\term`, each its row's "[once: yes]" form (emisión inducida,
  esparcimiento de Rayleigh, ley de Beer-Lambert, absortividad molar, regla de selección global, ancho de línea,
  ancho natural, espectro de rotación, rotador lineal, trompo simétrico, peonza simétrica, peonza esférica, peonza
  asimétrica, transición fundamental, tensión simétrica, tensión antisimétrica, frecuencia característica). Grep of
  `src/ch0*_*.tex ch1*_*.tex ch2[01]_*.tex`: none of the 17 is named in an earlier chapter (ch10_01 writes "ley de
  Lambert-Beer" without an equivalent; ch20–21 write "estiramiento simétrico" without one), so no second naming.
  Scan of every "[once: yes]" equivalent of the term base against the chapter: two plain uses, "regla general"
  (E6, E7, the row "rule of thumb") and "monóxido de dinitrógeno" outside a `\term` (E47).
- **Other greps:** no *rapidez*, no "la Δ", no "en equilibrio" for poised, no "temperatura absoluta", no "dentro de
  un", no "ecuación de velocidad", no *tú/vos/vosotros*; gas names are in words in every alt text and long
  description; "En la práctica" and "Ahora usted" are quoted in running text; "banda(s) más alta(s)" twice and
  "líneas más altas" once (E22, E48, E49). Alt texts 125–158 characters (22.5 figure 2 is 158).

## Flags

### E1
- **Where:** src/ch22_01.tex:49
- **Class:** C fluency · **Severity:** should-fix
- **Now:** `nivel inferior, que fija el factor de Boltzmann.`
- **Proposed:** `nivel inferior, fijado por el factor de Boltzmann.`
- **Reason:** "que fija el factor de Boltzmann" reads subject-first ("the number fixes the Boltzmann factor"); the passive keeps the English direction.

### E2
- **Where:** src/ch22_01.tex:89
- **Class:** C fluency · **Severity:** should-fix
- **Now:** `más en las transiciones electrónicas que en ninguna otra, y menos que en ninguna otra en las`
- **Proposed:** `sobre todo en las transiciones electrónicas y menos que en ningún otro caso en las`
- **Reason:** "importa más … que en ninguna otra, y menos que en ninguna otra en las rotacionales" is a contorted double superlative; "ninguna otra" has no clear noun.

### E3
- **Where:** src/ch22_01.tex:222
- **Class:** B language · **Severity:** suggestion
- **Now:** `La solución se diluye diez veces con hexano`
- **Proposed:** `La solución se diluye en un factor de diez con hexano`
- **Reason:** "se diluye diez veces" can be read as ten successive dilutions; R43d uses "en un factor de".

### E4
- **Where:** src/ch22_01.tex:232
- **Class:** A fidelity · **Severity:** should-fix
- **Now:** `nada más puede quitar luz del haz`
- **Proposed:** `ningún otro proceso debe quitar luz del haz`
- **Reason:** English "nothing else may remove light" is the third condition (must not); "puede" states a false fact ("nothing else can").

### E5
- **Where:** src/ch22_01.tex:245
- **Class:** B language · **Severity:** should-fix
- **Now:** `En la imagen sencilla de Lambert-Beer, el cociente`
- **Proposed:** `En el modelo sencillo de Lambert-Beer, el cociente`
- **Reason:** "imagen" for "picture" (a model) is a calque; Spanish lectures say "modelo" or "descripción". Same pattern E13, E45, E54.

### E6
- **Where:** src/ch22_01.tex:317
- **Class:** A fidelity · **Severity:** should-fix
- **Now:** `la regla general es tener un`
- **Proposed:** `la regla de selección general es tener un`
- **Reason:** "la regla general" reads as "the general rule, as a rule of thumb" (it is the named-once equivalent of "rule of thumb"); the gross selection rule is strict.

### E7
- **Where:** src/ch22_01.tex:321
- **Class:** A fidelity · **Severity:** should-fix
- **Now:** `la regla general es que el momento dipolar`
- **Proposed:** `la regla de selección general es que el momento dipolar`
- **Reason:** As E6.

### E8
- **Where:** src/ch22_01.tex:340 (N_u, N_l also on :345; ν_in, ν̃_in on 7 lines of src/ch22_04.tex)
- **Class:** B term (§6a) · **Severity:** suggestion (for OS)
- **Now:** `\frac{N_\mathrm{u}}{N_\mathrm{l}}`
- **Proposed:** `\frac{N_\mathrm{sup}}{N_\mathrm{inf}}`
- **Reason:** u/l abbreviate English "upper/lower"; §6a turns book-specific English subscripts Spanish (E_upper → E_sup, E_lower → E_inf), but the lesson "no new subscripts" made the translator keep them (notes item 1). Same question for ν_in (22.4). OS decides; change every occurrence or none.

### E9
- **Where:** src/ch22_01.tex:372
- **Class:** C fluency · **Severity:** should-fix
- **Now:** `el valor de la exponencial en $u=0$, 1,`
- **Proposed:** `el valor de la exponencial en $u=0$, que es 1,`
- **Reason:** "en $u=0$, 1," reads as "at u = 0 and 1" (R41, two numbers side by side). Source wording too.

### E10
- **Where:** src/ch22_01.tex:463
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `menos nítida es su energía`
- **Proposed:** `menos definida está su energía`
- **Reason:** An energy is "definida", not "nítida" (English "less sharply defined").

### E11
- **Where:** src/ch22_01.tex:54
- **Class:** C title · **Severity:** suggestion
- **Now:** `\subsection{Tres procesos entre la luz y una molécula}`
- **Proposed:** `\subsection{Tres formas de interacción entre la luz y una molécula}`
- **Reason:** "procesos entre" is an odd collocation; titles go to OS anyway.

### E12
- **Where:** src/ch22_01_practice.tex:42
- **Class:** B box name · **Severity:** should-fix
- **Now:** `(el ejemplo breve de la sección~\ref{sec-ch22-light})`
- **Proposed:** `(el recuadro “Ejemplo breve” de la sección~\ref{sec-ch22-light})`
- **Reason:** Box names in running text take quotation marks (orchestrator rule, 2026-11-24); English "the Quick example of Section 22.1".

### E13
- **Where:** src/ch22_01_practice.tex:65
- **Class:** B language · **Severity:** should-fix
- **Now:** `En la imagen sencilla de Lambert-Beer del recuadro`
- **Proposed:** `En el modelo sencillo de Lambert-Beer del recuadro`
- **Reason:** As E5.

### E14
- **Where:** src/ch22_01_solutions.tex:66 (also src/ch22_03.tex:126 and :463)
- **Class:** B box name · **Severity:** suggestion (for OS)
- **Now:** `(la nota de matemáticas que precede al ejemplo del hidrógeno en la`
- **Proposed:** `(el recuadro “Nota de matemáticas” que precede al ejemplo del hidrógeno en la`
- **Reason:** "Nota de matemáticas" is a box name; earlier chapters write it unquoted, so this is a book-wide convention to settle, not a Chapter 22 slip.

### E15
- **Where:** strings/ch22_01.py:86 (TikZ, ch22_01_processes)
- **Class:** B language · **Severity:** should-fix
- **Now:** `("{first\\\\excited}", "{primer\\\\excitado}")`
- **Proposed:** `("{first\\\\excited}", "{primer nivel\\\\excitado}")`
- **Reason:** The apocope "primer" needs a following noun; "primer excitado" alone is ungrammatical. Check the label width in the PDF.

### E16
- **Where:** src/ch22_02.tex:18
- **Class:** C fluency (pronoun rule) · **Severity:** should-fix
- **Now:** `igual al doble de la constante rotacional de la molécula, que`
- **Proposed:** `igual al doble de la constante rotacional de la molécula; esa constante`
- **Reason:** "que fija su momento de inercia" can attach to "la molécula" or "la separación"; the English "which" is the constant.

### E17
- **Where:** src/ch22_02.tex:87
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `cada uno a la longitud de enlace,`
- **Proposed:** `cada uno a una distancia igual a la longitud de enlace,`
- **Reason:** "a la longitud de enlace" reads loosely; the atoms sit at that distance from the axis.

### E18
- **Where:** src/ch22_02.tex:151
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `por tanto, solo el nivel $J+1$,`
- **Proposed:** `en consecuencia, solo el nivel $J+1$,`
- **Reason:** "por tanto" twice in two consecutive sentences (lines 149 and 151).

### E19
- **Where:** src/ch22_02.tex:247
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `según el cociente de las masas reducidas, \val{s222-yt-ratio}`
- **Proposed:** `en proporción al cociente de las masas reducidas, \val{s222-yt-ratio}`
- **Reason:** "la frecuencia cambia según el cociente" is vague; English "scales as the ratio".

### E20
- **Where:** src/ch22_02_practice.tex:68
- **Class:** B language (R43d) · **Severity:** should-fix
- **Now:** `están en el cociente $N_2/N_1=`
- **Proposed:** `dan el cociente $N_2/N_1=`
- **Reason:** "están en el cociente" calques "are in the ratio"; R43d: "el cociente de las poblaciones es …".

### E21
- **Where:** src/ch22_02_solutions.tex:28
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `(c) Este valor es \SI{\val{s222-pl-diff}}{\pico\metre} más largo que los`
- **Proposed:** `(c) Esta longitud es \SI{\val{s222-pl-diff}}{\pico\metre} mayor que los`
- **Reason:** A value is not "largo"; name the quantity after numbers (translator lesson).

### E22
- **Where:** src/ch22_02_solutions.tex:29
- **Class:** A fidelity · **Severity:** should-fix
- **Now:** `porque las líneas más altas se`
- **Proposed:** `porque las líneas de $J$ más alto se`
- **Reason:** "las líneas más altas" reads as the tallest lines, in a section that discusses line heights; English "the higher lines" means higher J and frequency.

### E23
- **Where:** src/ch22_02_solutions.tex:134
- **Class:** B language · **Severity:** suggestion
- **Now:** `juntos dan \val{s222-c2-pred}`
- **Proposed:** `en conjunto dan \val{s222-c2-pred}`
- **Reason:** "juntos" (masculine) after "las masas … las longitudes" has no masculine antecedent.

### E24
- **Where:** src/ch22_02_solutions.tex:145–146
- **Class:** C fluency · **Severity:** suggestion
- **Now:**
  ```
  Hay que eliminarlos
  dividiendo antes de que
  ```
- **Proposed:**
  ```
  Hay que dividir entre ellos
  antes de que
  ```
- **Reason:** "eliminarlos dividiendo" is clumsy for "divided out".

### E25
- **Where:** src/ch22_03.tex:143
- **Class:** B language · **Severity:** suggestion
- **Now:** `Un modelo cómodo de ella`
- **Proposed:** `Un modelo práctico de ella`
- **Reason:** "cómodo" for "convenient" is colloquial in a definition.

### E26
- **Where:** src/ch22_03.tex:174
- **Class:** C fluency · **Severity:** should-fix
- **Now:** `baja todos los niveles, más los más altos.`
- **Proposed:** `baja todos los niveles, y tanto más cuanto más altos son.`
- **Reason:** "más los más altos" is broken Spanish for "the higher ones most".

### E27
- **Where:** src/ch22_03.tex:398
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `con pendiente negativa $m$ corta el cero en`
- **Proposed:** `con pendiente negativa $m$ se anula en`
- **Reason:** "corta el cero" calques "crosses zero".

### E28
- **Where:** src/ch22_03.tex:402
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `la curva real se curve donde no hay`
- **Proposed:** `la curva real cambie de forma donde no hay`
- **Reason:** "la curva … se curve" repeats the stem.

### E29
- **Where:** src/ch22_03.tex:411 (caption)
- **Class:** A fidelity · **Severity:** suggestion
- **Now:** `difiere en menos de un \val{s223-cl-miss}\,\% de la energía de disociación`
- **Proposed:** `queda a solo un \val{s223-cl-miss}\,\% de la energía de disociación`
- **Reason:** The text (line 430) says the extrapolation falls short by that rounded percentage; "menos de" claims a strict bound the number does not give.

### E30
- **Where:** src/ch22_03.tex:443
- **Class:** C fluency · **Severity:** should-fix
- **Now:** `se perciben mutuamente solo`
- **Proposed:** `interactúan solo`
- **Reason:** "se perciben" calques "feel each other"; atoms interact.

### E31
- **Where:** strings/ch22_03.py:75 (s223-fig1-long)
- **Class:** A fidelity (R43f) · **Severity:** error
- **Now:** `hasta el límite, que vale #11 eV.`
- **Proposed:** `hasta el límite: #11 eV.`
- **Reason:** "el límite, que vale 5.066 eV" gives the value to the limit, which lies at 5.250 eV (#5); the 5.066 eV is D0. Read aloud, the listener hears the wrong level.

### E32
- **Where:** strings/ch22_03.py:91 (s223-fig2-long)
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `una curva que se curva ligeramente hacia abajo`
- **Proposed:** `una curva que se dobla ligeramente hacia abajo`
- **Reason:** "curva que se curva" repeats the stem in a text read aloud.

### E33
- **Where:** src/ch22_03_practice.tex:5–6
- **Class:** C fluency (attachment) · **Severity:** should-fix
- **Now:**
  ```
  carbono en el aire de un estacionamiento cubierto por su fundamental, cerca de
  \SI{\val{s223-tab-co-F}}{\per\centi\metre}.
  ```
- **Proposed:**
  ```
  carbono, por su fundamental cerca de
  \SI{\val{s223-tab-co-F}}{\per\centi\metre}, en el aire de un estacionamiento cubierto.
  ```
- **Reason:** "un estacionamiento cubierto por su fundamental" reads as "a garage covered by its fundamental".

### E34
- **Where:** src/ch22_03_practice.tex:36
- **Class:** C fluency · **Severity:** should-fix
- **Now:** `con los elementos en sus estados de referencia a cero,`
- **Proposed:** `tomando como cero las de los elementos en sus estados de referencia,`
- **Reason:** "estados de referencia a cero" can be read as states at zero (kelvin) in a sentence about 0 K; the English means their enthalpies of formation are zero.

### E35
- **Where:** src/ch22_03_solutions.tex:125 (and "escala" on line 126)
- **Class:** B language · **Severity:** suggestion
- **Now:** `=\val{s223-c2-rho}$ escala el número de onda`
- **Proposed:** `=\val{s223-c2-rho}$ lleva el número de onda`
- **Reason:** "escalar X a Y" calques "scale to"; line 126 likewise ("lleva … a").

### E36
- **Where:** src/ch22_04.tex:10
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `hueco vacío entre ellos`
- **Proposed:** `hueco sin líneas entre ellos`
- **Reason:** "hueco vacío" is redundant; English "empty gap" means no lines.

### E37
- **Where:** src/ch22_04.tex:111
- **Class:** A fidelity (R43c) · **Severity:** should-fix
- **Now:** `que es negativo y crece`
- **Proposed:** `que es negativo y cuyo valor absoluto crece`
- **Reason:** A negative term that "crece" contradicts itself; R43c says the Spanish states the meaning the section supports (it grows in magnitude). The translator listed it as source wording but kept the literal form.

### E38
- **Where:** src/ch22_04.tex:117
- **Class:** C fluency · **Severity:** should-fix
- **Now:** `Restar pares de líneas adecuados lo elimina. Donde la`
- **Proposed:** `Restar pares de líneas adecuados lo elimina. Mientras que la`
- **Reason:** "Donde la sección 13.3 halló …, aquí restamos" calques contrastive English "Where"; Spanish "donde" is locative.

### E39
- **Where:** src/ch22_04.tex:144
- **Class:** C fluency · **Severity:** should-fix
- **Now:** `cloro natural es un \val{s224-ab35}`
- **Proposed:** `cloro natural contiene un \val{s224-ab35}`
- **Reason:** "El cloro natural es un 75.8 % de ³⁵Cl" calques "is 75.8% ³⁵Cl".

### E40
- **Where:** src/ch22_04.tex:292
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `ese factor favorece`
- **Proposed:** `esta dependencia favorece`
- **Reason:** "ese factor favorece … en un factor de" repeats "factor" in one clause.

### E41
- **Where:** src/ch22_04.tex:303
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `desplazada en ambos casos en la fundamental del $\mathrm{O_2}$,`
- **Proposed:** `desplazada en ambos casos en un valor igual a la fundamental del $\mathrm{O_2}$,`
- **Reason:** "desplazada en la fundamental" can be read as "shifted within the fundamental".

### E42
- **Where:** src/ch22_04.tex:307
- **Class:** C fluency (OVS) · **Severity:** should-fix
- **Now:** `número de onda desplaza la molécula en uno de sus propios escalones.`
- **Proposed:** `número de onda queda desplazado por la molécula en uno de sus propios escalones.`
- **Reason:** "luz cuyo número de onda desplaza la molécula" reads subject-first: the wavenumber displaces the molecule (translator lesson on "cuya X fija Y").

### E43
- **Where:** src/ch22_04.tex:424
- **Class:** C fluency · **Severity:** should-fix
- **Now:** `colmena pintada de \val{s224-ip-year},`
- **Proposed:** `colmena pintada, fechada en \val{s224-ip-year},`
- **Reason:** "pintada de 18xx" reads as "painted with/in"; the year is the panel's date.

### E44
- **Where:** src/ch22_04_practice.tex:28–29
- **Class:** C fluency (OVS) · **Severity:** should-fix
- **Now:**
  ```
  ¿Qué parte trata incorrectamente la
  estimación de (b), y por qué es, en consecuencia, demasiado grande su desplazamiento?}
  ```
- **Proposed:**
  ```
  ¿Qué parte es la que la estimación de (b) trata de forma incorrecta, y por qué es,
  en consecuencia, demasiado grande el desplazamiento que da?}
  ```
- **Reason:** "¿Qué parte trata incorrectamente la estimación?" reads as "which part treats the estimate incorrectly"; "su desplazamiento" can point to the part.

### E45
- **Where:** src/ch22_05.tex:51
- **Class:** B language · **Severity:** should-fix
- **Now:** `En la imagen armónica de la`
- **Proposed:** `En el modelo armónico de la`
- **Reason:** As E5 ("harmonic picture").

### E46
- **Where:** src/ch22_05.tex:74
- **Class:** A fidelity (R43f) · **Severity:** error
- **Now:** `; son los modos cuyos números de onda armónicos calculó la`
- **Proposed:** `; estos tres modos son aquellos cuyos números de onda armónicos calculó la`
- **Reason:** The implicit subject is "las fundamentales medidas", so the sentence says the fundamentals are the modes; the English apposition names the modes.

### E47
- **Where:** src/ch22_05.tex:158
- **Class:** B term (named once) · **Severity:** suggestion (for OS)
- **Now:** `El óxido nitroso (monóxido de dinitrógeno),`
- **Proposed:** `El óxido nitroso (también monóxido de dinitrógeno),`
- **Reason:** "monóxido de dinitrógeno" is the row's "[once: yes]" equivalent, named here outside a `\term` because the English gives both names; with "también" the back-matter table finds it at 22.5, its only naming in the book (grep of Chapters 0–21: none).

### E48
- **Where:** src/ch22_05.tex:269
- **Class:** B language · **Severity:** should-fix
- **Now:** `asociamos las bandas más altas con las`
- **Proposed:** `asociamos las bandas de número de onda más alto con las`
- **Reason:** House rule: "número de onda más alto", never "banda más alta" (reads as the tallest band).

### E49
- **Where:** src/ch22_05.tex:289
- **Class:** B language · **Severity:** should-fix
- **Now:** `por qué las bandas bajas no pueden leerse`
- **Proposed:** `por qué las bandas de número de onda bajo no pueden leerse`
- **Reason:** As E48.

### E50
- **Where:** src/ch22_05.tex:324
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `absorbe, entre otros lugares, en la banda`
- **Proposed:** `absorbe, entre otras regiones, en la banda`
- **Reason:** A spectrum has regions, not "lugares".

### E51
- **Where:** src/ch22_05.tex:379
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `el año de referencia para el aire anterior a la industria.`
- **Proposed:** `el año de referencia del aire preindustrial.`
- **Reason:** "preindustrial" is the standard word (IPCC Spanish).

### E52
- **Where:** src/ch22_05_practice.tex:54
- **Class:** C fluency · **Severity:** suggestion
- **Now:** `la que lleva el efecto del dióxido de carbono`
- **Proposed:** `la responsable del efecto del dióxido de carbono`
- **Reason:** "lleva el efecto" calques "carries the effect".

### E53
- **Where:** strings/ch22_05.py:72 (s225-fig2-alt)
- **Class:** B language · **Severity:** should-fix
- **Now:** `emite #2 veces lo de la superficie a #3 K.`
- **Proposed:** `emite #2 veces lo que la superficie a #3 K.`
- **Reason:** "lo de la superficie" is colloquial ("the surface's stuff"). The result is 159 characters (runner limit 160); to come under about 150, also change "según el número de onda" to "por número de onda" (154).

### E54
- **Where:** src/ch22_04.tex:67
- **Class:** B language · **Severity:** suggestion
- **Now:** `La banda real se acerca a esta imagen.`
- **Proposed:** `La banda real se acerca a esta descripción.`
- **Reason:** As E5.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 2 | 5 | 1 | 8 |
| B language or term | 0 | 9 | 8 | 17 |
| C fluency | 0 | 13 | 16 | 29 |
| D completeness | 0 | 0 | 0 | 0 |
| **total** | **2** | **27** | **25** | **54** |

Paragraphs (and practice items or solutions) with at least one error or should-fix: 29 of about 220, about 13 %.

## Verdict

Chapter 22 reads as a careful Spanish physical-chemistry text. The terms follow the term base, the quantitative
phrasings follow R43d almost everywhere, the register holds, and nothing is incomplete or left in English. The two
errors are referents: in the 22.3 Morse long description, D0's value is attached to the dissociation limit, and in
22.5 the fundamentals are identified with the modes. Apart from these, the meaning is the English one. What remains
is a layer of English-shaped detail: "imagen" for "picture" (four times), relative clauses that read subject-first
(E1, E16, E42, E44), heights confused with positions (E22, E48, E49), and "regla general" for the gross selection
rule.

## For OS

1. Subscripts N_u, N_l (22.1) and ν_in (22.4): §6a's principle (E_upper → E_sup) against the lesson "no new
   subscripts" (E8). One decision for the whole book.
2. "regla de selección general" (row open, no source): in Spanish, "general" invites the reading "usual", and
   "regla general" is also the named-once equivalent of "rule of thumb". Consider making "regla de selección
   global" the preferred form; it is named once here already (E6, E7).
3. Box names quoted in running text: "En la práctica" and "Ahora usted" are quoted, but "ejemplo breve" and "nota de
   matemáticas" are not, here and in earlier chapters (E12, E14). The rule needs one reading for the whole book.
4. N₂O: the English gives two names; the Spanish names the term base's once-only equivalent outside a `\term` (E47).

## Source wording? (for the English 2.2 candidate list)

- book/src/ch22_01.tex:346: "only the value of the exponential at u = 0, 1, and its slope there, −1" reads as "at
  u = 0 and 1"; "at u = 0, which is 1," is unambiguous (E9).
- book/src/ch22_01.tex:100–102: the closing "while the dashed line … marks no level of the molecule" does not fit the
  anti-Stokes sentence it ends (translator's note; confirmed).
- book/src/ch22_04.tex:104–105: "(B̃₁ − B̃₀)J², which is negative and grows with J": it grows in magnitude
  (translator's note; confirmed, E37).
- book/compute/ch22/ch22_03.py, s223-fig2-long template: "Forty points" and "all forty" are typed number words. They
  would not follow a change in the fit range (R1). The Spanish copies them as "Cuarenta".
