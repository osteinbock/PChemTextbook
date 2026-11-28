# Chapter 17 check (Spanish full run): flags

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort; a fresh agent, not the translator.
- **Date and time:** 2026-11-24, 22:58 ET.
- **Rules read:** `spec/estilo_es.md` 0.4 (whole file), `agents/translator_es.md` 2.1 (lessons), `spec/termbase_es_book.md`
  0.3 (header, sections A, D (13-20), F, G, and every "[once: yes]" row by script), `spec/strings_glossary_es.md`
  (header, axis titles, line styles), `strings/README.md`, `checks/pilot_check.md`, `checks/review_pilot_gpt.md`,
  `translations/de/checks/os_comments_2026-11-23.md` P3-P5, CLAUDE.md hard rules 1-4.
- **Files read, sentence by sentence against the English 2.1 (`book/src` at 0130b9a0; `git diff 0130b9a0 --
  book/src/ch17*` is empty):** `src/ch17_opener.tex`, `src/ch17_01.tex`, `ch17_01_practice.tex`, `ch17_01_solutions.tex`,
  `ch17_02*.tex`, `ch17_03*.tex`; `strings/ch17_01.py`, `ch17_02.py`, `ch17_03.py` (against the English templates in
  their comments and `book/compute/ch17/`); the translator's notes `checks/ch17/{notes,terms_new,titles,english_issues}.md`.
- **Build checked:** `es_tr17.pdf` (22:42) and `build/html_es_tr17/`, both newer than every source (newest source
  22:20), so no rebuild. PDF read with `pdftotext -layout` (opener, chapter summary, generated dates and values); HTML:
  every `alt` attribute and every `<details>` long description with its data table, numbers filled in; figure previews
  `build/look/es_ch17_01_levels.png`, `es_ch17_02_rdf1s.png`, `es_ch17_03_sg.png` looked at (no label collisions).

## Mechanical results

| Check | Result |
| --- | --- |
| `english_left.py es_tr17.pdf build/html_es_tr17 --allow checks/english_allow.txt` | 0 hits, 0 allowed. |
| `collisions_es.py es_tr17.pdf` | 5 candidates, all false hits: figure labels of 17.1 (arrow wavelengths, PDF lines 488-489), the orbital labels of figure 17.5 (line 843), and the stacked fraction 109 737.32 cm⁻¹ / (137.0362² × 16) of 17.3 (line 1711). |
| `numbers_es.py ch17` | ok for all ten files (`\val` 110/23/83, 92/8/79, 97/23/86, opener 1); 0 problems. |
| Gate log `build/gen/es_tr17_gatelog.txt` | labels 70, 0 differ; fallbacks 0; English left 0; GATE PASSED. |
| Structure (script count EN vs ES, every file) | Same `\label`, `\ref`, `\eqref`, `\val`, `\begin`, `\item`, `\term`, `\index`, box and `\step` counts, and the same order of labels, refs, vals and environments in every file. |
| "(también X)" names | Three: *superficie límite* (también superficie de contorno) 17.2:477, *acoplamiento espín-órbita* (también interacción espín-órbita) 17.3:238-239, and "también llamado número cuántico azimutal" 17.2:130 (where the English itself says "also called the azimuthal quantum number"). All are "[once: yes]" pairs of § 17.02/17.03, each at its `\term`; none of the three occurs in `src/ch0*_*.tex` or `ch1[0-6]_*.tex`, so no second naming. "de tipo hidrógeno" (17.1:26) is the English "also called hydrogen-like", not a term-base equivalent. |
| "[once: yes]" equivalents used as plain words | Script over all term-base equivalents against the chapter sources and strings: only *valor absoluto*, for real energies (17.1:258, 286, 292, 324, 510) and for |ψ| of the real orbitals (`strings/ch17_02.py` s172-f4-long); allowed by the scope note (off limits only for the modulus of a complex number; the text itself writes *módulo* for |ψ|² in 17.2:522). No other hit. |
| *rapidez*, Δ gender, gas names, register | *rapidez* does not occur (rates of emission are *velocidad*, 17.3:398-407); no Δ with an article; no chemical formula in any alt text or long description; *nosotros* in running text, *usted* in every practice item, challenge and Ahora usted; no *tú*, *vos*, *vosotros*; no R38 class (a) or (b) word. |
| Read-aloud "y" next to a variable | Two hits in `strings/ch17_02.py` ("x e y tienen el mismo signo", flag E20). |
| Quotation marks, percent, cross-references | “…” in text (17.3:153); `\,\%` everywhere; "ec." only in parentheses; lowercase *la figura*, *la sección*. One inconsistency: "recuadro En la práctica" without quotes (E13). |

## Flags

### E1
- **Where:** `src/ch17_01_solutions.tex:69`
- **Class:** A fidelity. **Severity:** should-fix.
- **Now:** `La línea queda en el ultravioleta lejano, con`
- **Proposed:** `La línea queda muy dentro del ultravioleta, con`
- **Reason:** English "far in the ultraviolet" is a position; *ultravioleta lejano* names the far-UV band (about 120-200 nm), and a 30 nm line is not in it.

### E2
- **Where:** `src/ch17_02.tex:370`
- **Class:** B. **Severity:** should-fix.
- **Now:** `\val{s172-kT-ratio} veces ese valor.`
- **Proposed:** `\val{s172-kT-ratio} veces la energía de enlace.`
- **Reason:** After two energies, *ese valor* can point to the thermal energy just given (translator lesson: name the quantity after a string of numbers).

### E3
- **Where:** `src/ch17_02_solutions.tex:64`
- **Class:** B. **Severity:** should-fix.
- **Now:** `\val{s172-p6-ratio} veces esa frecuencia.`
- **Proposed:** `\val{s172-p6-ratio} veces la frecuencia de la línea con $\Delta n=1$.`
- **Reason:** *esa frecuencia* reads as the frequency just named (the Δn = 4 line itself); the English compares with the Δn = 1 line.

### E4
- **Where:** `src/ch17_02_solutions.tex:102`
- **Class:** B. **Severity:** suggestion.
- **Now:** `\val{s172-c3-Eratio} veces ese valor.`
- **Proposed:** `\val{s172-c3-Eratio} veces la energía de enlace.`
- **Reason:** Same lesson as E2; the referent is right here but should be named.

### E5
- **Where:** `src/ch17_03.tex:438`
- **Class:** B. **Severity:** should-fix.
- **Now:** `veces este valor. Un electrón 4p`
- **Proposed:** `veces la del 4p. Un electrón 4p`
- **Reason:** After four numbers, *este valor* has no clear referent; the English says "the constant of 3p is 3.08 times as large" as that of 4p.

### E6
- **Where:** `src/ch17_03.tex:341`
- **Class:** B. **Severity:** should-fix.
- **Now:** `acaba siendo menor que la energía de enlace en un factor del orden de`
- **Proposed:** `acaba siendo, respecto de la energía de enlace, una fracción del orden de`
- **Reason:** "Menor en un factor de α²" with α² ≈ 5 × 10⁻⁵ reads as a division by α² (lesson: *en un factor de x* only for x > 1). See also "source wording?" 1.

### E7
- **Where:** `src/ch17_03.tex:126`
- **Class:** C fluency (pronoun rule). **Severity:** should-fix.
- **Now:** `lo felicitaba por la confirmación de su teoría`
- **Proposed:** `felicitaba a Bohr por la confirmación de su teoría`
- **Reason:** Two clitics *lo* in one clause point to two different nouns (the result, then Bohr).

### E8
- **Where:** `src/ch17_03.tex:120`
- **Class:** C. **Severity:** should-fix.
- **Now:** `Para la prueba decisiva, Stern se había trasladado a Rostock,`
- **Proposed:** `Cuando se hizo la prueba decisiva, Stern ya se había trasladado a Rostock,`
- **Reason:** *Para la prueba decisiva* reads as purpose ("he had moved for the run"); the English "by the time of" is temporal.

### E9
- **Where:** `src/ch17_03.tex:221`
- **Class:** C (R43f referent). **Severity:** should-fix.
- **Now:** `como una órbita, que es la mitad`
- **Proposed:** `como una órbita, es decir, la mitad`
- **Reason:** *que* right after *una órbita* makes the orbit "half the measured moment"; the English means the moment.

### E10
- **Where:** `src/ch17_03_practice.tex:58-59`
- **Class:** C (pronoun rule). **Severity:** should-fix.
- **Now (1):** `como una esfera uniforme de masa`
- **Proposed (1):** `como una esfera uniforme que gira alrededor de un eje, de masa`
- **Now (2):** `la energía en reposo, que gira alrededor de un eje. Su`
- **Proposed (2):** `la energía en reposo. Su`
- **Reason:** In the stacked relative clauses *que gira* attaches to *la energía en reposo*; the English "turning about an axis" belongs to the sphere.

### E11
- **Where:** `src/ch17_03.tex:466-467`
- **Class:** B. **Severity:** should-fix.
- **Now:** `con el momento angular del fotón añadido en lugar de` + line break + `llevado.`
- **Proposed:** `pero el fotón aporta su momento angular en lugar de` + line break + `llevárselo.`
- **Reason:** *llevado* alone does not say "carried away"; the participle pair reads as a fragment.

### E12
- **Where:** `src/ch17_03.tex:100` and `:101` (long description of figure 17.7)
- **Class:** B. **Severity:** should-fix.
- **Now (1):** `rotulado como esperado, muestra`
- **Proposed (1):** `con el rótulo “esperado”, muestra`
- **Now (2):** `rotulado como observado, muestra`
- **Proposed (2):** `con el rótulo “observado”, muestra`
- **Reason:** Read aloud, *rotulado como esperado* means "labeled, as one would expect"; the label is a word on the panel.

### E13
- **Where:** `src/ch17_02_practice.tex:29-30` and `:49`
- **Class:** B (R26, §9). **Severity:** suggestion.
- **Now (1):** `del recuadro En la` + line break + `práctica de la sección`
- **Proposed (1):** `del recuadro “En la` + line break + `práctica” de la sección`
- **Now (2):** `del recuadro En la práctica tiene`
- **Proposed (2):** `del recuadro “En la práctica” tiene`
- **Reason:** Without quotes the box name parses as the adverb "in practice"; Chapters 10, 16 and 18 quote it, Chapters 7 and 20 do not (book-wide decision for OS).

### E14
- **Where:** `src/ch17_02.tex:137`
- **Class:** C. **Severity:** should-fix.
- **Now:** `En una esfera sola se permite cualquier $l\ge0$,`
- **Proposed:** `Para la partícula en una esfera se permite cualquier $l\ge0$,`
- **Reason:** *una esfera sola* reads as "a lone sphere"; the English "on a sphere alone" means the particle-on-a-sphere model of 16.3.

### E15
- **Where:** `src/ch17_02.tex:6`
- **Class:** C. **Severity:** should-fix.
- **Now:** `La densidad de probabilidad del electrón de un átomo de hidrógeno en su estado fundamental es máxima`
- **Proposed:** `En un átomo de hidrógeno en su estado fundamental, la densidad de probabilidad del electrón es máxima`
- **Reason:** A *de* chain of five nouns before the verb; OS rewrote this very sentence the same way in German (os_comments P3, p. 367).

### E16
- **Where:** `src/ch17_02.tex:344`
- **Class:** B (R43d). **Severity:** should-fix.
- **Now:** `aumenta en el cuadrado del factor que multiplica a $n$:`
- **Proposed:** `queda multiplicada por el cuadrado del factor que multiplica a $n$:`
- **Reason:** *aumenta en X* reads as an additive increase (R43d: "increase by an amount"); the note is about multiplying.

### E17
- **Where:** `src/ch17_02_solutions.tex:106`
- **Class:** B. **Severity:** should-fix.
- **Now:** `en su estado alto.`
- **Proposed:** `en un estado de $n$ tan alto.`
- **Reason:** *estado alto* is a calque of "high state"; the state is one of high n.

### E18
- **Where:** `strings/ch17_02.py` (s172-f1-long)
- **Class:** B (R43d, read aloud). **Severity:** should-fix.
- **Now:** `hasta #3 a un radio de Bohr y #4 a cinco.`
- **Proposed:** `hasta #3, a un radio de Bohr, y #4, a cinco.`
- **Reason:** Read aloud, "hasta 0.135 a un radio de Bohr" sounds like a range "from 0.135 to one"; R43d puts a comma between a value and its position, as the same description already does for panel b.

### E19
- **Where:** `strings/ch17_02.py` (s172-f1-long)
- **Class:** B. **Severity:** should-fix.
- **Now:** `en unidades de uno dividido por pi por el cubo del radio de Bohr`
- **Proposed:** `en unidades de uno dividido entre el producto de pi por el cubo del radio de Bohr`
- **Reason:** Read left to right, "uno dividido por pi por el cubo" is (1/π)·a₀³; the unit is 1/(π a₀³). See "source wording?" 3.

### E20
- **Where:** `strings/ch17_02.py` (s172-f3-long and s172-f4-long)
- **Class:** B (read-aloud rule). **Severity:** should-fix.
- **Now (1):** `cuatro lóbulos entre los ejes, positivos donde x e y tienen el mismo signo,`
- **Proposed (1):** `cuatro lóbulos entre los ejes, positivos donde la coordenada x tiene el mismo signo que la coordenada y,`
- **Now (2):** `radios de Bohr, positivos donde x e y tienen el mismo signo,`
- **Proposed (2):** `radios de Bohr, positivos donde la coordenada x tiene el mismo signo que la coordenada y,`
- **Reason:** A screen reader says the bare variable y after *e* as the conjunction ("equis e i tienen"); the rule asks for a noun before the variable.

### E21
- **Where:** `strings/ch17_02.py` (s172-f3-long)
- **Class:** B. **Severity:** should-fix.
- **Now:** `cortados de un anillo negativo;`
- **Proposed:** `que son el corte de un anillo negativo;`
- **Reason:** *cortados de* is a calque of "cut from"; the two small lobes are the section of the ring in the plane shown.

### E22
- **Where:** `strings/ch17_02.py` (s172-f4-long)
- **Class:** C. **Severity:** should-fix.
- **Now:** `muestran las superficies de valor absoluto de psi constante que encierran`
- **Proposed:** `muestran las superficies en las que el valor absoluto de psi es constante y que encierran`
- **Reason:** Read aloud, "de valor absoluto de psi constante" leaves the listener unsure what is constant.

### E23
- **Where:** `strings/ch17_01.py` (s171-f1-long)
- **Class:** B. **Severity:** should-fix.
- **Now:** `entra en la gráfica por abajo hacia #5 radios de Bohr`
- **Proposed:** `entra en la gráfica por abajo a unos #5 radios de Bohr`
- **Reason:** In a sentence about a rising curve, *hacia* reads as direction ("toward 2.7 Bohr radii"), not "at about".

### E24
- **Where:** `strings/ch17_01.py` (s171-f1-long)
- **Class:** B. **Severity:** should-fix.
- **Now:** `positivo y muy empinado a valores pequeños de r. Su suma,`
- **Proposed:** `positivo y muy empinado para valores pequeños de r. La suma de las dos,`
- **Reason:** *a valores pequeños* calques "at small r" (*para*); *Su suma* can mean the sum of the dotted curve alone, the English says "their sum".

### E25
- **Where:** `src/ch17_01.tex:517`
- **Class:** C. **Severity:** suggestion.
- **Now:** `la propia $R_\infty$, y por eso la constante de`
- **Proposed:** `la propia $R_\infty$; por eso la constante de`
- **Reason:** Three clauses chained by ", y … , y por eso".

### E26
- **Where:** `src/ch17_01.tex:514-515`
- **Class:** C (pronoun rule). **Severity:** should-fix.
- **Now (1):** `a una distancia del protón de solo`
- **Proposed (1):** `y su distancia al protón es solo la fracción`
- **Now (2):** `de su separación, que es de nuevo el`
- **Proposed (2):** `de la separación entre ellas, de nuevo el`
- **Reason:** "una distancia … de solo [fracción] de su separación" is hard to parse, and *que es de nuevo el 0.054 %* attaches to *su separación*.

### E27
- **Where:** `src/ch17_01_practice.tex:26`
- **Class:** C (R35). **Severity:** suggestion.
- **Now:** `Un átomo de hidrógeno ha sido excitado al nivel $n=2$.`
- **Proposed:** `Un átomo de hidrógeno se ha excitado al nivel $n=2$.`
- **Reason:** Passive with *ser* where Spanish uses *se*.

### E28
- **Where:** `src/ch17_03.tex:202`; `src/ch17_03_solutions.tex:57-58`
- **Class:** B. **Severity:** suggestion.
- **Now (1):** `el espín es, en consecuencia, el doble de magnético que el movimiento orbital.`
- **Proposed (1):** `el espín produce, en consecuencia, el doble de momento magnético que el movimiento orbital.`
- **Now (2):** `el espín es aproximadamente el doble de` + line break + `magnético.}`
- **Proposed (2):** `el espín produce aproximadamente el doble de` + line break + `momento magnético.}`
- **Reason:** *el doble de magnético* is colloquial for "twice as magnetic".

### E29
- **Where:** `src/ch17_01_solutions.tex:61`
- **Class:** B (R43d). **Severity:** suggestion.
- **Now:** `aunque es varias veces más pesado que el protón,`
- **Proposed:** `aunque su masa es varias veces la del protón,`
- **Reason:** *n veces más pesado* is the phrasing R43d and the term base ("times larger") avoid.

### E30
- **Where:** `src/ch17_03.tex:182` (pattern: *así que* 15 times in 17.2 and 15 times in 17.3, 12 in 17.1)
- **Class:** C. **Severity:** suggestion.
- **Now:** `$E=-\mu_zB=\mu_\mathrm{B}Bm_l$, así que un nivel con`
- **Proposed:** `$E=-\mu_zB=\mu_\mathrm{B}Bm_l$, por lo que un nivel con`
- **Reason:** Every English "so" became *así que*; the translator lesson asks to vary connectives. One instance given; the fixer may vary a few more.

### E31
- **Where:** `src/ch17_02.tex:411`
- **Class:** B (scope of *solo*). **Severity:** suggestion.
- **Now:** `átomos tan frágiles solo se observan porque`
- **Proposed:** `átomos tan frágiles se observan solo porque`
- **Reason:** *solo* goes next to what it restricts ("seen only because").

### E32
- **Where:** `src/ch17_01.tex:70`
- **Class:** C. **Severity:** suggestion.
- **Now:** `del movimiento hacia el núcleo y en sentido contrario, y el`
- **Proposed:** `del movimiento de acercamiento y alejamiento respecto del núcleo, y el`
- **Reason:** "toward and away from" rendered word by word (translator lesson on "back/away" phrases).

### E33
- **Where:** `src/ch17_03.tex:261`
- **Class:** C. **Severity:** suggestion.
- **Now:** `Contar los estados comprueba la ecuación~\ref{eq-ch17-spi-j},`
- **Proposed:** `Contando los estados se comprueba la ecuación~\ref{eq-ch17-spi-j},`
- **Reason:** Infinitive as the subject of *comprobar* calques "Counting states checks".

### E34
- **Where:** `src/ch17_01.tex:422`
- **Class:** B (R20). **Severity:** suggestion.
- **Now:** `\val{s171-tab-dmin} a \val{s171-tab-dmax} partes`
- **Proposed:** `una cantidad de entre \val{s171-tab-dmin} y \val{s171-tab-dmax} partes`
- **Reason:** "mayor que la medida, en 1.6 a 2.0 partes" is awkward; R20 prose form *entre … y …*.

## Counts

| Class | error | should-fix | suggestion | Total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 1 | 0 | 1 |
| B language or term | 0 | 14 | 6 | 20 |
| C fluency | 0 | 8 | 5 | 13 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **0** | **23** | **11** | **34** |

By file: section text 19 (17.1: 4, 17.2: 5, 17.3: 10, E28 counted here), practice 3, solutions 5, strings 7 (17.1: 2,
17.2: 5).
Share of paragraphs with at least one should-fix: about 21 of about 210 units (prose paragraphs, captions, practice
items, solutions, alt texts and long descriptions), roughly 10 %.

## Verdict

The chapter reads as fluent, correct university Spanish: a Spanish-speaking professor would find a few sentences built
like English (stacked relative clauses, two clitics with two referents, *ese valor* after a string of numbers) and a
handful of calques in the long descriptions, but no wrong term, register slip or English left. The meaning is the
English one throughout: every equation, `\val`, sign, condition and the state/level and probability/probability-density
distinctions survive; the one changed claim is *ultravioleta lejano* (E1), and the read-aloud texts of 17.2 carry most of
the should-fix items.

## For OS

1. E13: book-wide, should a box name in running text stand in quotation marks (“En la práctica”)? Chapters disagree.
2. Notes 4 (atomic "core"): the paraphrases *un único centro de carga neta +1*, *el resto del átomo de carbono*, *una
   capa interna cerrada de electrones* read correctly; a native reviewer may prefer a single term (Argentina *carozo*;
   many lecture notes simply write *core*). No flag.
3. Notes 5 (*huella* for the Stern-Gerlach trace): es.wikipedia "Experimento de Stern y Gerlach" says "no se veían
   trazas de la plata depositada" (traza as "a trace amount") and describes the deposit as a material "que mostraba el
   paso del haz"; it has no word for the two marks. *Huella* is clear and was kept unflagged.

## Doubtful wording (searched)

| Phrase | Finding |
| --- | --- |
| *huella* (trace on the plate) | es.wikipedia (opened 2026-11-24) uses *trazas* only for small amounts of silver; no competing term for the marks. Weak evidence either way; kept. |
| *pieza polar*, *entrehierro*, *anteojo* (spectroscope), *campos eléctricos parásitos*, *de trazo y punto* | standard words (the last is in `strings_glossary_es.md` and Chapters 10, 12); not searched further. |

## Source wording? (English 2.2 candidates, R43c)

1. `book/src/ch17_03.tex:333-334`: "the spin–orbit energy ends up smaller than the binding energy by a factor of order
   α², about 5 × 10⁻⁵": a factor below 1 cannot make a quantity "smaller by" it; "is a fraction of order α² of the
   binding energy" says what is meant. Spanish proposal E6 states the meaning.
2. `book/src/ch17_02.tex:425, 427` (translator's english_issues 1): `\mathrm{e}^{-Zr/2a_0}` where the rest of the chapter
   writes `-Zr/(2a_0)`.
3. `book/compute/ch17/ch17_02.py:438` (s172-f1-long): "in units of one over pi times the Bohr radius cubed" is
   ambiguous read aloud; "one over the product of pi and the Bohr radius cubed".
