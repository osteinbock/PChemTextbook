# Chapter 18 check (Spanish full run): flags

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort; a fresh agent, not the translator.
- **Date and time:** 2026-11-24, 23:08 ET.
- **Rules read:** CLAUDE.md, `agents/checker_es.md`, `agents/translator_es.md` 2.1 (lessons), `spec/estilo_es.md` 0.4
  (whole file), `spec/termbase_es_book.md` 0.3 (header, section A, every row of §§ 18.01-18.04, and a script over all
  253 "[once: yes]" equivalents), `checks/review_pilot_gpt.md`, `translations/de/checks/os_comments_2026-11-23.md`
  P3-P5, a model flag file (`checks/ch16/check_flags.md`). `strings_glossary_es.md` consulted only for figure words.
- **Files read, sentence by sentence against English 2.1 (commit 0130b9a0):** `src/ch18_opener.tex`,
  `src/ch18_01.tex` … `ch18_04.tex` with their `_practice` and `_solutions` files; `strings/ch18_01.py` …
  `ch18_04.py` (with the English texts in their comments); the generated texts `build/compute/out/ch18_0{1,2,3,4}_es.tex`;
  the translator's notes `checks/ch18/{notes,terms_new,titles,english_issues}.md`.
- **Build checked:** `es_tr18.pdf` (22:51) and `build/html_es_tr18/` (22:55), both newer than every source (newest
  source `ch18_03.tex`, 22:46), so no rebuild. PDF read with `pdftotext` (layout and raw); HTML: `<summary>`, `<th>`,
  `alt` attributes, long descriptions; chapter summary and opener blocks in the PDF.

## Mechanical results

| Check | Result |
| --- | --- |
| `english_left.py es_tr18.pdf build/html_es_tr18 --allow checks/english_allow.txt` | 0 hits, 0 allowed. |
| `collisions_es.py es_tr18.pdf` | 3 candidates, all false: "16.42 cm−1 0" (figure 18.4 labels ³P₁/³P₀), "1s 2s S0" (figure 18.5 level labels), "2.104 eV 0.2154 eV" (numerator and denominator of the In practice fraction). |
| `numbers_es.py` (gate `numbers.txt`) | 13 files, 0 with problems. |
| `labels_es.py` (gate `labels.txt`) | 76 labels, 0 differ. |
| Gate evidence `build/gate/es_tr18/` | veraPDF UA-2 PASS; fallbacks 0; reflow 0 FAIL (1 overhang, 5 OK-scroll tables). |
| Structure (script, EN vs ES, every file) | Same `\label` (same order), `\ref`/`\eqref` sets, `\val` multiset and order, `\term`, `\begin`, `\item`, `\step`, `\SI`, `\figimage`. Only difference: `\index` 1/0 in each section file, the English "see" entries (variational principle, screening, Aufbau, LS coupling), replaced as the notes say by generated "véase" entries (`es_tr18.ind` has *efecto pantalla → apantallamiento*, *acoplamiento LS*, *principio de Aufbau*). Practice/challenge items 10/9/10/10 as in English. |
| "(también X)" names | Five, each at its `\term` and each a "[once: yes]" pair of §§ 18.01-18.04: *función variacional lineal* 18.1:245, *efecto pantalla* 18.2:305, *principio de Aufbau* 18.3:216 ("también llamado"), *acoplamiento LS* 18.4:34 ("también llamado"), *regla de intervalos* 18.4:268. None occurs in `src/ch0*_*.tex`, `ch1[0-7]_*.tex` (nor in Ch. 19-27 so far): no second naming. |
| "[once: yes]" equivalents as plain words | *energía promedio* (row "mean energy", 25.04, preferred *energía media*) three times in the row's sense: flags E10-E12. *celda* (table cell, 18.4) is outside its row's scope (cuvette). No other hit. |
| *rapidez*, Δ gender, gas names, "eje y" | *rapidez* absent (rates are *velocidad*, 18.4:350); no Δ with an article; no gas or element named by formula in any alt text or long description; no bare *y* beside the conjunction. |
| Register | *nosotros* in running text; *usted* in every exercise, Ahora usted and solution prompts; no *tú*, *vos*, *vosotros*. |
| R38, R43d words | none of *actualmente, eventualmente, asumir, rango, evidencia, tasa, remover, reportar, devuelve, por un factor, n veces más/menos*; factors written as R43d asks ("se divide entre", "menor en un factor de", "n veces el valor anterior"). |

## Flags

### E1
- **Where:** src/ch18_03.tex:379
- **Class:** A fidelity
- **Severity:** error
- **Now:** `hace que estos electrones sean, en efecto, más pesados`
- **Proposed:** `hace que estos electrones se comporten como si fueran más pesados`
- **Reason:** *en efecto* means "indeed", so the Spanish says the electrons really are heavier; the English "heavier in effect" means they behave as if heavier (as the 18.3 practice item on 1s speeds, part (b), and its solution say).

### E2
- **Where:** strings/ch18_02.py:69 (s182-f1-long)
- **Class:** A fidelity
- **Severity:** should-fix
- **Now:** `Un círculo vacío en la carga del orbital `
- **Proposed:** `Un círculo vacío en una carga del orbital igual a `
- **Reason:** Read aloud, "en la carga del orbital 2" is "at the charge of orbital 2"; the value 2 is the charge, not an orbital number.

### E3
- **Where:** strings/ch18_02.py:18 (figure 18.2 label)
- **Class:** A fidelity
- **Severity:** should-fix
- **Now:** `"primer orden\n(carga del orbital #0)"`
- **Proposed:** `"primer orden\n(carga del orbital = #0)"`
- **Reason:** Same reading as E2 in the figure: "carga del orbital 2" names orbital 2.

### E4
- **Where:** src/ch18_04.tex:10
- **Class:** A fidelity
- **Severity:** should-fix
- **Now:** `entre sí por menos de`
- **Proposed:** `entre sí, como máximo, por`
- **Reason:** "within 43.41 cm⁻¹ of one another" includes the 43.41; *por menos de* excludes it, and the section later puts ³P₂ at exactly that value.

### E5
- **Where:** src/ch18_04.tex:325 (caption, figure 18.5)
- **Class:** A fidelity
- **Severity:** should-fix
- **Now:** `{}^{3}\mathrm{P}$ están a menos de`
- **Proposed:** `{}^{3}\mathrm{P}$ están, como máximo, a`
- **Reason:** As E4: s184-he-3p-spread is the full spread of the three levels, which "within" includes.

### E6
- **Where:** src/ch18_03.tex:181
- **Class:** A fidelity (R43f)
- **Severity:** should-fix
- **Now:** `el tercero debe entrar en la capa $n=2$, más alejada y apantallada por el par 1s`
- **Proposed:** `el tercero debe entrar en la capa $n=2$, donde está más alejado del núcleo y apantallado por el par 1s`
- **Reason:** The feminine participles attach to *capa*; in the English the third electron is farther out and shielded.

### E7
- **Where:** src/ch18_03.tex:293
- **Class:** A fidelity (R43f)
- **Severity:** should-fix
- **Now:** `$n=3$, más alejada y apantallada por los diez electrones que hay dentro de ella.`
- **Proposed:** `$n=3$; allí está más alejado y apantallado por los diez electrones que hay dentro de esa capa.`
- **Reason:** Same as E6: the valence electron, not the shell, is farther out and shielded.

### E8
- **Where:** src/ch18_02_solutions.tex:66
- **Class:** A fidelity
- **Severity:** should-fix
- **Now:** `no demuestra nada sobre el enlace`
- **Proposed:** `no demuestra nada sobre si el ion está ligado`
- **Reason:** *el enlace* is the chemical bond; the English "binding" means whether H⁻ holds its second electron.

### E9
- **Where:** src/ch18_02.tex:156
- **Class:** A fidelity
- **Severity:** should-fix
- **Now:** `los dos electrones se repelen en promedio con la misma fuerza que dos`
- **Proposed:** `los dos electrones tienen en promedio la misma energía de repulsión que dos`
- **Reason:** The equality (Eq. 18.8) is of the repulsion energy; *fuerza* in a physics text names the force, which is not equal.

### E10
- **Where:** src/ch18_02.tex:404
- **Class:** B term
- **Severity:** should-fix
- **Now:** `bajan su energía promedio`
- **Proposed:** `bajan su energía media`
- **Reason:** *energía promedio* is the "[once: yes]" equivalent of *energía media* (row "mean energy", 25.04), used here as a plain word in that sense.

### E11
- **Where:** src/ch18_04.tex:231 (caption, figure 18.4)
- **Class:** B term
- **Severity:** should-fix
- **Now:** `dibuja en la energía promedio de sus`
- **Proposed:** `dibuja en la energía media de sus`
- **Reason:** As E10.

### E12
- **Where:** strings/ch18_04.py:61 (s184-fig1-long)
- **Class:** B term
- **Severity:** should-fix
- **Now:** `dibujada en la energía promedio de sus `
- **Proposed:** `dibujada en la energía media de sus `
- **Reason:** As E10, in the long description.

### E13
- **Where:** src/ch18_02.tex:4 (key idea; also printed in the chapter summary)
- **Class:** C fluency
- **Severity:** should-fix
- **Now:** `cada electrón apantalla al otro de parte de la carga nuclear`
- **Proposed:** `cada electrón oculta al otro parte de la carga nuclear`
- **Reason:** *de parte de* is the fixed phrase "on behalf of / from (someone)"; the Spanish reads "screens the other on behalf of the nuclear charge". The proposal matches 18.2:18 ("oculta al otro parte del núcleo").

### E14
- **Where:** src/ch18_01.tex:312
- **Class:** C fluency (R43e)
- **Severity:** should-fix
- **Now:** `pone el método a trabajar`
- **Proposed:** `permite aplicar el método`
- **Reason:** Calque of "puts the method to work"; a method is applied (*aplicar*, *poner en práctica*), not set to work.

### E15
- **Where:** src/ch18_01.tex:324
- **Class:** C fluency
- **Severity:** should-fix
- **Now:** `una integral de $x$ multiplicada por dos senos`
- **Proposed:** `una integral del producto de $x$ por dos senos`
- **Reason:** *multiplicada* agrees with *integral*, so the Spanish says the integral is multiplied by two sines.

### E16
- **Where:** src/ch18_02.tex:375
- **Class:** C fluency
- **Severity:** should-fix
- **Now:** `Esta carga es una magnitud de un modelo de un tipo distinto de la de la`
- **Proposed:** `Esta carga es una magnitud del modelo, pero de otro tipo que la de la`
- **Reason:** A chain of four *de* phrases; the reader cannot tell what "de un tipo" qualifies.

### E17
- **Where:** src/ch18_02.tex:98
- **Class:** C fluency
- **Severity:** should-fix
- **Now:** `una medida del desacierto`
- **Proposed:** `una medida de la discrepancia`
- **Reason:** *desacierto* (a blunder, a poor choice) is not a word for the gap between estimate and experiment; the Math note that follows defines a deviation.

### E18
- **Where:** src/ch18_02.tex:133
- **Class:** C fluency (ambiguity)
- **Severity:** should-fix
- **Now:** `dos electrones que ocupan ambos orbitales 1s de carga $Z$`
- **Proposed:** `dos electrones que ocupan, cada uno, un orbital 1s de carga $Z$`
- **Reason:** *ambos* reads as the determiner of *orbitales* ("both 1s orbitals"), as if there were two 1s orbitals.

### E19
- **Where:** src/ch18_04.tex:354
- **Class:** C fluency
- **Severity:** should-fix
- **Now:** `esta única línea de bajada y ninguna otra`
- **Proposed:** `esta única línea hacia un nivel inferior y ninguna otra`
- **Reason:** *línea de bajada* is a word-for-word "line down"; no Spanish spectroscopy text says it.

### E20
- **Where:** src/ch18_04.tex:396-397 (the Now spans the line break after "factor")
- **Class:** C fluency (R43d)
- **Severity:** should-fix
- **Now:** `cambia en un factor` + line break + `de varias unidades`
- **Proposed:** `se hace varias veces mayor o menor`
- **Reason:** "un factor de varias unidades" reads as "a factor of several units"; "severalfold" (here s184-ip-ratio = 5.1) in either direction is *varias veces mayor o menor*. The sentence then reads "…la emisión de los pocos átomos excitados se hace varias veces mayor o menor cuando la temperatura varía en unos cientos de kelvins."

### E21
- **Where:** strings/ch18_02.py:96 (s182-f2-long)
- **Class:** C fluency
- **Severity:** should-fix
- **Now:** `dos electrones dentro de #7 radios de Bohr`
- **Proposed:** `dos electrones a menos de #7 radios de Bohr del núcleo`
- **Reason:** Read aloud, "dentro de 1.0 radios de Bohr" ("inside 1.0 Bohr radii") is not Spanish; a distance from the nucleus is meant.

### E22
- **Where:** src/ch18_03.tex:358 (table 18.2 header, also the HTML `<th>`)
- **Class:** B term
- **Severity:** suggestion
- **Now:** `Semilongitud/pm`
- **Proposed:** `Mitad de la longitud/pm`
- **Reason:** *semilongitud* is a coinage; the text and the table note say *la mitad de la longitud de enlace*.

### E23
- **Where:** src/ch18_03.tex:369
- **Class:** C fluency
- **Severity:** suggestion
- **Now:** `es la longitud de enlace en el equilibrio medida de la molécula`
- **Proposed:** `es la longitud de enlace de equilibrio medida en la molécula`
- **Reason:** The participle *medida* sits after "en el equilibrio" and reads as "the equilibrium measured".

### E24
- **Where:** src/ch18_01.tex:191
- **Class:** C fluency
- **Severity:** suggestion
- **Now:** `Ningún valor único de $\alpha$ corrige`
- **Proposed:** `Ningún valor de $\alpha$ corrige`
- **Reason:** *valor único* reads as "unique value"; *ningún* already says "no single".

### E25
- **Where:** src/ch18_01.tex:127
- **Class:** C fluency
- **Severity:** suggestion
- **Now:** `El compromiso de la`
- **Proposed:** `La solución de compromiso de la`
- **Reason:** *el compromiso* alone reads first as "the commitment"; a trade-off is *solución de compromiso*.

### E26
- **Where:** src/ch18_01.tex:277
- **Class:** C fluency
- **Severity:** suggestion
- **Now:** `queda una condición sobre $E$ sola`
- **Proposed:** `queda una condición que solo contiene $E$`
- **Reason:** "sobre E sola" is stiff and makes *sola* agree with a symbol.

### E27
- **Where:** src/ch18_01_solutions.tex:78
- **Class:** C fluency
- **Severity:** suggestion
- **Now:** `Los dos empujes son iguales`
- **Proposed:** `Los dos desplazamientos son iguales`
- **Reason:** "the two pushes" carried over word for word; the quantities are the two shifts in energy.

### E28
- **Where:** src/ch18_04.tex:361
- **Class:** C fluency (ambiguity)
- **Severity:** suggestion
- **Now:** `unen sus líneas, así que las longitudes`
- **Proposed:** `quedan unidos por sus líneas, así que las longitudes`
- **Reason:** "qué pares de ellos unen sus líneas" can be read with *pares* as the subject (pairs that join its lines).

### E29
- **Where:** src/ch18_04.tex:102
- **Class:** C fluency
- **Severity:** suggestion
- **Now:** `elegir cuáles dos se ocupan`
- **Proposed:** `elegir qué dos se ocupan`
- **Reason:** "cuáles dos" follows English "which two".

### E30
- **Where:** src/ch18_01_practice.tex:86
- **Class:** C fluency
- **Severity:** suggestion
- **Now:** `el primer más el`
- **Proposed:** `la suma del primer y el`
- **Reason:** "el primer más el segundo orden" reads as a stray *primer*; the result reads "la suma del primer y el segundo orden con ψ₂ como único otro nivel".

### E31
- **Where:** src/ch18_04_solutions.tex:128
- **Class:** B (R41)
- **Severity:** suggestion
- **Now:** `$\exp(\val{s184-c3-x1}-\val{s184-c3-x2})=\val{s184-c3-ratio}$ veces el valor anterior`
- **Proposed:** `que es $\exp(\val{s184-c3-x1}-\val{s184-c3-x2})=\val{s184-c3-ratio}$ veces el valor anterior`
- **Reason:** Two formulas side by side with only a comma ("1.2 × 10⁻⁸, exp(…) = …"); R41 asks for a word between them.

### E32
- **Where:** src/ch18_02.tex:170
- **Class:** C fluency
- **Severity:** suggestion
- **Now:** `el primer orden se pasa en el otro sentido`
- **Proposed:** `el primer orden se equivoca en el sentido contrario`
- **Reason:** *se pasa* is colloquial for "overshoots".

### E33
- **Where:** src/ch18_02.tex:379
- **Class:** C fluency
- **Severity:** suggestion
- **Now:** `ligado con \SI{\val{s182-li-2p-B}}{\electronvolt}`
- **Proposed:** `con una energía de enlace de \SI{\val{s182-li-2p-B}}{\electronvolt}`
- **Reason:** "ligado con 1.85 eV" reads as "bound together with"; the same pattern stands at 18.2:415 and 18.2:418 ("está ligado con"), where *está ligado por* or the same rewrite fits.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 1 | 8 | 0 | 9 |
| B language or term | 0 | 3 | 2 | 5 |
| C fluency | 0 | 9 | 10 | 19 |
| D completeness | 0 | 0 | 0 | 0 |
| **Total** | **1** | **20** | **12** | **33** |

Paragraphs with at least one error or should-fix: 21 of about 250 (178 paragraph blocks in the sources plus the
practice items, solutions, captions and long descriptions), about 8 percent.

## Verdict

The chapter reads to a Spanish-speaking professor as competent Spanish physical chemistry: terms follow the term base,
the register holds, R43d phrasings are used, and the English meaning, signs and numbers come through everywhere except
E1 (*en efecto* turns "in effect heavier" into "indeed heavier") and the smaller identifications in E2-E9. What remains
is a scattering of word-for-word phrases (*pone a trabajar*, *línea de bajada*, *de parte de*, *desacierto*, *un factor
de varias unidades*) and participles that agree with the wrong noun.

## For OS

1. **"core" (1s² core, argon core, noble-gas core)** has no term-base row; the translator wrote *capa interna* /
   *capas internas del argón* (18.2, 18.3, figure 18.3 label, CSV) to avoid *núcleo*. Spanish teaching material
   writes *núcleo (o kernel) de gas noble* and *electrones internos* (web search: UNAM notes, Lifeder, OpenStax es;
   weak evidence, not counted). *Las capas internas del argón* (18.3:231, 18.3:249) can read as argon's own shells.
   Recommend a term-base row before the native review.
2. **Interval rule:** the term base's *regla del intervalo de Landé* adds a name the English does not have (translator
   note 5); the row is "open (no source)". Questioned, as the translator did.
3. **"magnitude" as *magnitud*** (18.1:218, 18.2:104, two 18.2 practice and challenge items): *magnitud* is also "physical quantity" in
   Spanish; for a real number *valor absoluto* is the normal term (translator lesson, scope note). Not flagged; a
   book-wide choice.
4. **"guess" as *conjetura*** (six times in 18.1-18.3; also in Ch. 0, 4, 10, 14, 19): correct but bookish for a trial
   function; Spanish quantum chemistry notes often say *propuesta* or *aproximación inicial*. For the native reviewer.

## Source wording? (English 2.2 candidate list)

- `book/src/ch18_02.tex:155-156`: "the two electrons repel each other on average as strongly as two point charges a
  distance 8a₀/(5Z) apart": what is equal is the average repulsion energy, not the strength (force); "have the same
  average repulsion energy as" would be exact (E9).
- `book/src/ch18_03.tex:178-179` ("the second although …"): as the translator reported in `english_issues.md`.
