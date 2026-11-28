# Chapter 16 check (Spanish full run): flags

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort; a fresh agent, not the translator.
- **Date and time:** 2026-11-24, 22:47 ET.
- **Rules read:** `spec/estilo_es.md` 0.4 (whole file), `spec/termbase_es_book.md` 0.3 (header, section 16, and every row
  the chapter touches), `strings/README.md`, `checks/pilot_check.md`, `checks/review_pilot_gpt.md`,
  `translations/de/checks/os_comments_2026-11-23.md` P3-P5, CLAUDE.md hard rules 1-4. `spec/strings_glossary_es.md` was
  consulted for the few figure words only.
- **Files read, sentence by sentence against the English 2.1 (commit 0130b9a0):** `src/ch16_opener.tex`,
  `src/ch16_01.tex`, `ch16_01_practice.tex`, `ch16_01_solutions.tex`, `ch16_02*.tex`, `ch16_03*.tex`;
  `strings/ch16_01.py`, `ch16_02.py`, `ch16_03.py` (with the English texts in their comments); the generated texts
  `build/compute/out/ch16_0{1,2,3}_es.tex`; the translator's notes `checks/ch16/{notes,terms_new,titles,english_issues}.md`.
- **Build checked:** `es_tr16.pdf` (22:30) and `build/html_es_tr16/` (22:35), both newer than every source (newest
  source 22:24), so no rebuild. PDF read with `pdftotext -layout`; HTML: summaries, table headers, captions, `title` and
  `aria-label` attributes; figure previews `build/look/es_ch16_01_waves.png`, `es_ch16_02_cross.png` looked at.

## Mechanical results

| Check | Result |
| --- | --- |
| `english_left.py es_tr16.pdf build/html_es_tr16 --allow checks/english_allow.txt` | 0 hits, 0 allowed. It does not see the HTML `title="In …"` tooltips (E26). |
| `collisions_es.py es_tr16.pdf` | 1 candidate, "5.86 eV 212 nm" (PDF line 341): the two-line arrow label of figure 16.2, a false hit. |
| `numbers_es.py` | ok for all ten Chapter 16 files (`\val` counts 58/19/88, 82/15/91, 77/17/125, opener 2). |
| `labels_es.py es_tr16` | 64 labels, 0 differ. |
| Structure (script count, EN vs ES) | Same `\ref`, `\label`, `\term`, `\begin`, `\step`, `\SI`, `\figimage` counts in every file; 10 practice/challenge items per section as in English. One order change inside a sentence (16.2, "La figura 16.4 muestra … los cinco conos del ejemplo 16.2"): acceptable (R43). |
| Gate evidence `build/gate/es_tr16/` | fallbacks 0; axe 0 violations; reflow 0 overflow; veraPDF and numbers as in the gate. |
| "(también X)" names | Four in the chapter: *torque* (también momento de fuerza) 16.1:66, *condición de contorno cíclica* (también condición de contorno periódica) 16.1:163, *producto vectorial* (también producto cruz) 16.2:62, *coordenadas esféricas* (también coordenadas polares esféricas) 16.3:27-28. All four are term-base "[once: yes]" pairs with § 16.01-16.03, each at its `\term`; none of the four equivalents occurs in `src/ch0*_*.tex` or `ch1[0-5]_*.tex`, so none is a second naming. |
| "[once: yes]" equivalents used as plain words | Script over all term-base equivalents against the chapter sources, strings and generated texts: *valor absoluto* 16.1:248 (an integer, allowed by the scope note); *cambio de fase* 16.1:142 (flag E6). No other hit. |
| *rapidez*, Δ gender, gas names in alt texts | *rapidez* does not occur; no Δ with an article; no gas named by formula in any alt text or long description (only *benceno* in words). |
| Register | *nosotros* in running text, *usted* in every exercise, Ahora usted and the practice items; no *tú*, *vos*, *vosotros*. |
| R38 words | none of *actualmente, eventualmente, asumir, rango, evidencia, tasa, remover, reportar, devolver, por un factor, n veces más*. |

## Flags

### E1
- **Where:** src/ch16_02.tex:343
- **Class:** A fidelity
- **Severity:** error
- **Now:** `una función de onda real la multiplica`
- **Proposed:** `una función de onda verdadera la multiplica`
- **Reason:** In a passage on complex functions, *función de onda real* reads as "real-valued wavefunction"; the English "a real one" means an actual (acceptable) wavefunction, which here is complex.

### E2
- **Where:** src/ch16_02.tex:305
- **Class:** A fidelity
- **Severity:** error
- **Now:** `Solo sobreviven las dos primeras derivadas:`
- **Proposed:** `Solo sobreviven los dos términos con derivadas primeras:`
- **Reason:** *las dos primeras derivadas* means "the first two derivatives" (ordinal); the English means the two first-order derivatives, as the following equation shows.

### E3
- **Where:** src/ch16_03.tex:244
- **Class:** A fidelity
- **Severity:** should-fix
- **Now:** `por encima de los polos, donde`
- **Proposed:** `a pasar por los polos, donde`
- **Reason:** "carries the particle over the poles" means across them; *por encima de los polos* says above them, outside the sphere. Result: "El movimiento lleva entonces la partícula a pasar por los polos, donde …".

### E4
- **Where:** src/ch16_03.tex:368
- **Class:** B language
- **Severity:** should-fix
- **Now:** `hace que su escalera de rotación sea ancha`
- **Proposed:** `hace que los escalones de su escalera de rotación sean grandes`
- **Reason:** *una escalera ancha* is a broad staircase (its width), not one with widely spaced steps; the contrast with *niveles más próximos* needs the spacing.

### E5
- **Where:** src/ch16_01.tex:457
- **Class:** B language
- **Severity:** should-fix
- **Now:** `Un anillo un \val{s161-p5-pct}\,\% más ancho`
- **Proposed:** `Un anillo con un radio un \val{s161-p5-pct}\,\% mayor`
- **Reason:** *un anillo más ancho* reads as a thicker band; the English and the following clause ("sensible al radio") mean a larger radius.

### E6
- **Where:** src/ch16_01.tex:142
- **Class:** B term
- **Severity:** should-fix
- **Now:** `el cambio de fase`
- **Proposed:** `la variación de la fase`
- **Reason:** *cambio de fase* is the term base's named-once equivalent of *transición de fase* ("[once: yes]"); here it means the phase of the wave, so the plain use collides with the named term.

### E7
- **Where:** src/ch16_02.tex:93 (long description of figure 16.3, typed in the source)
- **Class:** B language (read aloud)
- **Severity:** should-fix
- **Now:** `perpendicular a a y a b.`
- **Proposed:** `perpendicular tanto a la flecha a como a la flecha b.`
- **Reason:** Read by a screen reader, "a a y a b" is a string of single letters and prepositions that cannot be parsed.

### E8
- **Where:** src/ch16_02.tex:94 (same long description)
- **Class:** B language (read aloud)
- **Severity:** should-fix
- **Now:** `muestra x hacia la derecha, y hacia arriba y z saliendo de la`
- **Proposed:** `muestra el eje x hacia la derecha, el eje y hacia arriba y el eje z saliendo de la`
- **Reason:** The variable *y* is heard as the conjunction *y*: "x hacia la derecha, y hacia arriba y z …" sounds like "x to the right, and up, and z".

### E9
- **Where:** strings/ch16_03.py:76 (s163-fig1-long)
- **Class:** B language (read aloud)
- **Severity:** should-fix
- **Now:** `Tres ejes perpendiculares, x, y y z, se cortan`
- **Proposed:** `Tres ejes perpendiculares, el eje x, el eje y y el eje z, se cortan`
- **Reason:** Same as E8: "x, y y z" is heard as "x, and and z".

### E10
- **Where:** src/ch16_01.tex:474
- **Class:** C fluency (R43f)
- **Severity:** should-fix
- **Now:** `entonces alrededor del anillo, una \term{corriente de anillo}, que es`
- **Proposed:** `entonces alrededor del anillo y forman una \term{corriente de anillo}, que es`
- **Reason:** The bare apposition stands right after *anillo* and reads as if the ring were the ring current; a verb names the current as what the circulating electrons make.

### E11
- **Where:** src/ch16_03.tex:121
- **Class:** B language (R43e)
- **Severity:** should-fix
- **Now:** `y son las funciones que llevan los`
- **Proposed:** `y son las funciones propias a las que corresponden los`
- **Reason:** *funciones que llevan valores propios* calques "carry the eigenvalues"; Spanish says the eigenvalues *corresponden a* the eigenfunctions. Same pattern in E12 and E13.

### E12
- **Where:** src/ch16_02.tex:356
- **Class:** B language (R43e)
- **Severity:** suggestion
- **Now:** `llevan los tres valores`
- **Proposed:** `tienen los tres valores`
- **Reason:** As E11.

### E13
- **Where:** src/ch16_02.tex:373
- **Class:** B language (R43e)
- **Severity:** suggestion
- **Now:** `Las funciones de onda que llevan estos valores`
- **Proposed:** `Las funciones de onda con estos valores`
- **Reason:** As E11.

### E14
- **Where:** src/ch16_01_solutions.tex:86
- **Class:** B language
- **Severity:** should-fix
- **Now:** `tienen la misma forma, girada`
- **Proposed:** `tienen la misma forma y están girados`
- **Reason:** *girada* agrees with *forma*, but *uno respecto del otro* refers to the two patterns; the sentence makes one shape turned relative to itself.

### E15
- **Where:** src/ch16_01.tex:175 and 177 (Math note)
- **Class:** C fluency (and a digit the English does not type, R1)
- **Severity:** should-fix
- **Now (1):** `El cuadrado del módulo,`
- **Proposed (1):** `El cuadrado del módulo es`
- **Now (2):** `${}=\mathrm{e}^0=1$, por la misma regla, vale 1 en todo ángulo, así que`
- **Proposed (2):** `${}=\mathrm{e}^0=1$ en todo ángulo, por la misma regla, así que`
- **Reason:** The equation already ends in 1; *vale 1* repeats it and adds a typed "1" the English does not have.

### E16
- **Where:** src/ch16_03.tex:216
- **Class:** C fluency (pronoun rule)
- **Severity:** should-fix
- **Now:** `sección~\ref{sec-ch15-box} que depende de la dirección`
- **Proposed:** `sección~\ref{sec-ch15-box}, pero que depende de la dirección`
- **Reason:** *que* follows *la sección 15.1* directly and can attach to it; the comma and *pero* tie it to *un nodo*.

### E17
- **Where:** src/ch16_02.tex:389
- **Class:** C fluency (pronoun rule)
- **Severity:** suggestion
- **Now:** `nunca atrapa el vector a lo largo de él`
- **Proposed:** `nunca consigue que el vector quede a lo largo del eje`
- **Reason:** *él* can point to *eje* or *vector*; *atrapar* is a literal "catch".

### E18
- **Where:** src/ch16_02.tex:253
- **Class:** C fluency
- **Severity:** suggestion
- **Now:** `Es el mismo choque entre una coordenada`
- **Proposed:** `Es el mismo conflicto entre una coordenada`
- **Reason:** *choque* means a molecular collision elsewhere in this chapter (16.2:227, 16.3:347, 393); "clash" is *conflicto*.

### E19
- **Where:** src/ch16_02.tex:28
- **Class:** B language
- **Severity:** suggestion
- **Now:** `Una molécula que da tumbos en un gas`
- **Proposed:** `Una molécula que da vueltas en un gas`
- **Reason:** *dar tumbos* is colloquial (staggering, lurching); "tumbling" here means rotating freely.

### E20
- **Where:** src/ch16_03.tex:394
- **Class:** C fluency
- **Severity:** suggestion
- **Now:** `más frío que la temperatura ambiente`
- **Proposed:** `más frío que un gas a temperatura ambiente`
- **Reason:** A gas is compared with a temperature; the English idiom does not carry over.

### E21
- **Where:** src/ch16_01.tex:202 (caption, figure 16.1)
- **Class:** B language
- **Severity:** suggestion
- **Now:** `se eligió por claridad`
- **Proposed:** `se eligió para mayor claridad`
- **Reason:** *por claridad* calques "for clarity"; the usual Spanish is *para mayor claridad*.

### E22
- **Where:** src/ch16_01.tex:46
- **Class:** B language
- **Severity:** suggestion
- **Now:** `La rotación tiene también un momento propio`
- **Proposed:** `La rotación tiene también un momento que le es propio`
- **Reason:** In a chapter full of *valor propio* and *función propia*, *momento propio* reads as a technical "eigen-momentum".

### E23
- **Where:** src/ch16_01.tex:398
- **Class:** B language
- **Severity:** suggestion
- **Now:** `muy por debajo del intervalo visible`
- **Proposed:** `a longitudes de onda muy por debajo de las del visible`
- **Reason:** In energy, 212 nm lies above the visible; "well short of" refers to wavelength, so name it.

### E24
- **Where:** src/ch16_03_practice.tex:66 (R16.9 b)
- **Class:** B language
- **Severity:** suggestion
- **Now:** `$J$ cuyo módulo cuántico del momento angular`
- **Proposed:** `$J$ para el que el módulo del momento angular según la mecánica cuántica`
- **Reason:** *módulo cuántico* reads as a kind of modulus; the English means the quantum value of the magnitude. The sentence goes on "…, es el más cercano al valor clásico" unchanged.

### E25
- **Where:** strings/ch16_03.py:77 (s163-fig1-long)
- **Class:** B language
- **Severity:** suggestion
- **Now:** `con un punto relleno`
- **Proposed:** `con un círculo relleno`
- **Reason:** "hasta un punto … marcado con un punto relleno" repeats *punto* for two things (P5).

### E26
- **Where:** build/html_es_tr16/*.html (all chapter pages): `title="In Fisicoquímica, capítulo 16"`, `title="In 16.1 Movimiento en un anillo ‣ …"`
- **Class:** D completeness
- **Severity:** should-fix
- **Now:** `title="In ` (LaTeXML navigation tooltip)
- **Proposed:** `title="En ` (in the HTML post-processor, book-wide)
- **Reason:** An English word in a tooltip that pointer users see; `english_left.py` does not read `title` attributes. Not a translator matter: the pilot build (`html_es_10_04_14_01_25_01`) and the German HTML have it too.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 2 | 1 | 0 | 3 |
| B language or term | 0 | 8 | 8 | 16 |
| C fluency | 0 | 3 | 3 | 6 |
| D completeness | 0 | 1 | 0 | 1 |
| **All** | **2** | **13** | **11** | **26** |

About 200 paragraphs (running text, boxes, captions, practice items, solutions, alt texts and long descriptions); 14
of them carry at least one error or should-fix flag, about 7 %.

## Verdict

To a Spanish-speaking professor the chapter reads as careful, mostly natural university Spanish. The register,
the term base, the four named-once equivalents and every number, sign, condition and cross-reference follow the
English. Two sentences change the meaning in the Spanish reading: *función de onda real* (real-valued) and *las dos
primeras derivadas* (the first two). The rest are local: a few literal images (*escalera ancha*, *anillo más ancho*,
*por encima de los polos*), the calque *funciones que llevan valores propios*, and alt texts where the variable *y*
merges with the conjunction *y* when read aloud.

## For OS

1. **Vector "length" as *longitud*** (16.2 throughout, as the English "length"; 16.3 uses *módulo* where the English
   says "magnitude"). Spanish physics teaching calls the size of a vector *módulo* (OpenStax es: *magnitud*), so
   *la longitud del momento angular* is understandable but unusual. Left unflagged because it follows the English
   arrow picture; the native reviewer could decide whether *módulo (longitud)* would be better.
2. **Term-base rows *cuantización espacial*, *modelo vectorial*, *corriente de anillo*** (all "open (no source)").
   A quick search found *corriente de anillo* in Spanish chemistry writing (Anales de Química, on aromaticity and a
   diamagnetic ring current) and *sistema dextrógiro* / *a derechas* for right-handed axes (UPV physics notes; a
   physics and chemistry style sheet on the *triedro trirrectángulo dextrógiro*), which supports the translator's
   *dextrógiro*. No source found for *cuantización espacial* under that name (weak evidence: absence only).
3. **E26** is a build matter (post-processor), for the orchestrator, not the Chapter 16 fixer.

## Source wording? (English 2.2 candidate list)

- `book/src/ch16_02.tex:332` "a real one multiplies it by a function of the distance": in a passage about the complex
  function x + iy, "real" invites the reading "real-valued". "an acceptable one" or "an actual wavefunction" would say
  what is meant. (Spanish E1.)
- `book/src/ch16_02.tex:295` "Only the two first derivatives survive": "the two first-order derivatives" or "the two
  terms with first derivatives" is unambiguous. (Spanish E2.)
- The translator's `english_issues.md` item 2 (the three bands "strong, weaker, weakest") is noted; the Spanish
  *intensa, débil, más débil* reads correctly and needs no change.
