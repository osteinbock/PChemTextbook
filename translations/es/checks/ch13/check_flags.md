# Check flags, Chapter 13 (Spanish full run)

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort, a fresh agent, not the translator. Flags only; nothing else was edited.
- **Date and time:** 2026-11-24T22:17 ET (`pilot/now_et.sh`).
- **Rules read:** `spec/estilo_es.md` 0.4 (in full); `spec/termbase_es_book.md` 0.3 (header, section A and section D
  13.01-13.04 in full; other sections searched for the terms the chapter uses; every "[once: yes]" equivalent scanned by
  script); `spec/strings_glossary_es.md`; `strings/README.md`; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md` P3-P5; CLAUDE.md hard rules 1-4; orchestrator rules of tonight
  (balanceada, densidad molar, concentración molar, ecuación diferencial de velocidad; Δ symbols masculine; volt and
  ampere as SI names; gas names in words in alt texts); `agents/translator_es.md` (its pattern list).
- **Files read:** English `book/src/ch13_opener.tex`, `ch13_0{1,2,3,4}{,_practice,_solutions}.tex` (English 2.1,
  commit 0130b9a0) and the figure texts of `book/compute/ch13/ch13_0{1,2,3,4}.py` (as quoted in the strings modules);
  Spanish `translations/es/src/ch13_*.tex` (13 files), `strings/ch13_0{1,2,3,4}.py`, the generated
  `build/compute/out/ch13_0{1,2,3,4}_es.tex`; the translator's `checks/ch13/notes.md`, `terms_new.md`, `titles.md`,
  `english_issues.md`.
- **Build checked:** `es_tr13.pdf` (21:58 ET) and `build/html_es_tr13/` (22:04 ET), both newer than every source and
  strings file (latest 21:52 ET), so no rebuild. PDF read with `pdftotext -layout`; HTML alt attributes, `<summary>`
  labels, data-table headers and captions read from the four section pages.

## Mechanical results

- `english_left.py es_tr13.pdf build/html_es_tr13 --allow checks/english_allow.txt`: **0 hits, 0 allowed.**
- `collisions_es.py es_tr13.pdf`: 6 candidates, all false (the seven wavelength labels of the level diagram, two
  displayed fractions in 13.2 and 13.4, and the chain $E_\mathrm{k,max}=2.10$ eV − 1.82 eV = 0.28 eV in a solution).
- `numbers_es.py ch13`: 13 files, 0 problems (`\val` 133, 22, 142, 141, 24, 114, 180, 34, 119, 158, 22, 137, 2).
- Structure (own count, English against Spanish, every file): same `\label`, `\ref`, `\eqref`, `\figimage`, `\input`
  and `\begin` sequences, same items, same `\term` count (14, 17, 8, 8). The `\val` order differs only in 13.3 (a
  sentence moved, R43); the set and counts are equal.
- Equivalents named once in this chapter (onda progresiva, diferencia de trayecto, radiación de cuerpo negro, teorema
  de equipartición, radiación de fondo de microondas, trabajo de extracción, espectro de rayas, niveles energéticos,
  dualidad onda-corpúsculo, principio de complementariedad): each once, in parentheses at its `\term`; none occurs in
  `ch0*_*.tex` or `ch1[0-2]_*.tex` (grep over the joined text, line breaks removed); none used again in Ch. 13
  (sources, strings, generated texts). No other "[once: yes]" equivalent of the term base occurs as a plain word
  (*rapidez*, *julio*, *vatio*, *intercepto*, *razón* as ratio, *neperiano*, *alrededores*, *reactante*,
  *disolución*, *disolvente*: 0; *a razón de* in 13.4 is the idiom "at a rate of", not the ratio). *Momento lineal* at
  the first use (13.2 opening) and in titles and key ideas, *momento* elsewhere: acceptable under the row.
- Orchestrator rules: *balanceada*, *densidad molar*, *concentración molar*, *ecuación diferencial de velocidad* do not
  occur; *volt*, *coulomb*, *joule* as SI names (no *voltio*, *culombio*, *julio*); gas names in alt texts in words
  (*hidrógeno*, *helio-neón*); Δ masculine: one slip (E13). Register: *nosotros* in text, *usted* in every exercise and
  Ahora usted; no *tú*, *vos*, *vosotros*. Percent with `\,\%` throughout; “…” quotation marks; R32 cross-references
  ("ec." only in parentheses); *sen* in the two TikZ figures. *Período* is used throughout Ch. 13, as in Ch. 10-11 and
  14; Ch. 0 writes *periodo* twice (not a Ch. 13 flag).
- Doubtful wording, searched (E of the role): OpenStax Física universitaria vol. 3 (es) §6.2 writes *potencial de
  frenado* and *energía cinética máxima* (supports E34); §4.1-4.3 write *máximo central*, *pico central*, *envolvente*
  for the one-slit pattern, never *joroba* (supports E27-E29; absence is weak evidence).

## Flags

Line numbers are those of the Spanish file. "\n" in Now marks a line break of the source only where it is not part of
a TeX macro: `\nu` (E13) and `\nano` (E40) are macros, and those two Now strings are single source lines. Every Now
string was checked by script to occur exactly once in its file.

**E1.** Where: `src/ch13_02.tex:45-46`. Class: B. Severity: error.
Now: `lo que el\nsegunda ley prohíbe`
Proposed: `lo que la\nsegunda ley prohíbe`
Reason: wrong article; *ley* is feminine.

**E2.** Where: `src/ch13_02.tex:82`. Class: A. Severity: should-fix.
Now: `longitudes de onda grandes, en el infrarrojo lejano, más allá del intervalo de la`
Proposed: `longitudes de onda grandes, muy dentro del infrarrojo, más allá del intervalo de la`
Reason: English "far in the infrared"; *infrarrojo lejano* names a region (far IR, beyond about 15-25 µm), while the challenge solution puts the 10 % agreement at 13.3 µm, mid-infrared.

**E3.** Where: `src/ch13_02_solutions.tex:119-120`. Class: A. Severity: should-fix.
Now: `la ley clásica se cumple solo en el infrarrojo\nlejano, mucho más allá`
Proposed: `la ley clásica se cumple solo muy dentro del\ninfrarrojo, mucho más allá`
Reason: as E2; the value just computed (13.3 µm) is not in the far infrared.

**E4.** Where: `src/ch13_01.tex:308-309`. Class: A. Severity: should-fix.
Now: `Solo difiere en una\nlongitud de onda unas`
Proposed: `Solo difiere en su\nlongitud de onda, unas`
Reason: *difiere en una longitud de onda* reads "differs by one wavelength"; the English says it differs only in its wavelength, about 5.5 × 10⁴ times the lamp's.

**E5.** Where: `src/ch13_03.tex:152-153`. Class: A. Severity: should-fix.
Now: `y ninguna línea de la serie\nqueda del lado de las longitudes de onda más cortas.`
Proposed: `y ninguna línea de la serie\ntiene una longitud de onda menor que la del límite.`
Reason: English "on its short-wavelength side" (of the limit); without the referent the Spanish can be read as the short side of the visible range.

**E6.** Where: `src/ch13_03.tex:413-414`. Class: A. Severity: should-fix.
Now: `se desplaza hasta unas pocas decenas de kelvins.`
Proposed: `se desplaza hasta en unas pocas decenas de kelvins.`
Reason: English "moves by up to a few tens of kelvin"; *se desplaza hasta unas pocas decenas* reads as moving to a value of a few tens of kelvins.

**E7.** Where: `src/ch13_03.tex:401`. Class: A. Severity: should-fix.
Now: `cada $k_\mathrm{B}T$ adicional en el escalón lo divide entre $\mathrm{e}$`
Proposed: `cada $k_\mathrm{B}T$ adicional en el escalón divide el factor entre $\mathrm{e}$`
Reason: R43f / pronoun rule: the clitic *lo* points first to *el escalón* (divide the step by e); the English divides the Boltzmann factor.

**E8.** Where: `src/ch13_04.tex:61-62`. Class: C. Severity: should-fix.
Now: `modo que cuadruplicar la diferencia de potencial la reduce a la mitad.`
Proposed: `modo que, al cuadruplicar la diferencia de potencial, la longitud de onda se reduce a la mitad.`
Reason: pronoun rule: *la* can point to *la diferencia de potencial* (nearest) or *la longitud de onda*.

**E9.** Where: `src/ch13_02.tex:468-469`. Class: C. Severity: should-fix.
Now: `tabulada del sodio, que depende de cómo se prepara la\nsuperficie.`
Proposed: `tabulada del sodio, pues la función de trabajo depende de cómo se\nprepara la superficie.`
Reason: pronoun rule: *que* follows *sodio*; the English says the work function depends on the surface preparation.

**E10.** Where: `src/ch13_02.tex:473-474`. Class: C. Severity: should-fix.
Now: `La intensidad de una luz de una sola frecuencia fija\ncuántos fotones`
Proposed: `En una luz de una sola frecuencia, la intensidad fija\ncuántos fotones`
Reason: garden path: *una sola frecuencia fija* is first read as "a single fixed frequency", and the verb is lost.

**E11.** Where: `src/ch13_02.tex:474-475`. Class: C. Severity: should-fix.
Now: `La frecuencia fija la\nenergía de cada fotón`
Proposed: `La frecuencia determina la\nenergía de cada fotón`
Reason: same garden path (*la frecuencia fija* = "the fixed frequency") in the next sentence.

**E12.** Where: `src/ch13_02.tex:447`. Class: B. Severity: should-fix.
Now: `\val{s132-mil-epct}\,\% demasiado baja.`
Proposed: `\val{s132-mil-epct}\,\% más baja de lo debido.`
Reason: translator_es.md pattern ("un 40 % demasiado alta" → "un 40 % más alta de lo debido"); English "was itself 0.6% low".

**E13.** Where: `src/ch13_01.tex:288`. Class: B. Severity: should-fix.
Now: `Tanto $c$ como $\Delta\nu_\mathrm{Cs}$ son exactas,`
Proposed: `Tanto $c$ como $\Delta\nu_\mathrm{Cs}$ son exactos,`
Reason: orchestrator rule: Δ symbols are masculine; with a masculine member the plural is masculine.

**E14.** Where: `src/ch13_04.tex:88`. Class: B. Severity: should-fix.
Now: `Una estimación de orden de magnitud conserva`
Proposed: `Una estimación del orden de magnitud conserva`
Reason: term base B (Ch. 0) *estimación del orden de magnitud*, as `ch00_03.tex:57` and its solutions.

**E15.** Where: `src/ch13_04.tex:211-212`. Class: B. Severity: should-fix.
Now: `Una red mucho\nmás gruesa que la longitud de onda`
Proposed: `Una red de espaciado mucho\nmayor que la longitud de onda`
Reason: English "coarser" means a larger spacing; *más gruesa* says thicker.

**E16.** Where: `src/ch13_04.tex:213`. Class: B. Severity: should-fix.
Now: `y una más fina que la longitud de onda no emite`
Proposed: `y una de espaciado menor que la longitud de onda no emite`
Reason: as E15; *más fina* reads as thinner, not as a smaller spacing.

**E17.** Where: `src/ch13_03.tex:340-341`. Class: B. Severity: should-fix.
Now: `vibran deprisa y dan escalones grandes, mientras que los átomos pesados de\nlos sólidos blandos vibran despacio y dan escalones pequeños`
Proposed: `vibran deprisa y tienen escalones grandes, mientras que los átomos pesados de\nlos sólidos blandos vibran despacio y tienen escalones pequeños`
Reason: R43e: *dar escalones* calques "take steps" (*dar pasos*); the steps are energy steps the vibration has.

**E18.** Where: `src/ch13_03.tex:518`. Class: B. Severity: should-fix.
Now: `Estas vibraciones lentas dan escalones pequeños`
Proposed: `Estas vibraciones lentas tienen escalones pequeños`
Reason: as E17.

**E19.** Where: `src/ch13_03.tex:67` (long description of the Fraunhofer plate). Class: B. Severity: should-fix.
Now: `enmarcada por gruesas reglas negras arriba y abajo`
Proposed: `enmarcada por gruesas líneas negras arriba y abajo`
Reason: English "rules" (typographic lines); *reglas* are rulers, heard by a screen-reader user.

**E20.** Where: `src/ch13_03.tex:457`. Class: C. Severity: should-fix.
Now: `frecuencia de vibración que representa $\Theta_\mathrm{E}$`
Proposed: `frecuencia de vibración a la que corresponde $\Theta_\mathrm{E}$`
Reason: *la frecuencia que representa Θ_E* is first read as "the frequency that represents Θ_E" (subject and object swapped).

**E21.** Where: `src/ch13_03_practice.tex:8`. Class: C. Severity: should-fix.
Now: `Compárela con la distancia que separa del límite`
Proposed: `Compare esa distancia con la que separa del límite`
Reason: pronoun rule: *-la* can point to *la longitud de onda*, *la línea* or the implied distance.

**E22.** Where: `src/ch13_02_practice.tex:50-51`. Class: B. Severity: should-fix.
Now: `Despeje\n$x=hc/(\lambda k_\mathrm{B}T)$ por bisección.`
Proposed: `Halle\n$x=hc/(\lambda k_\mathrm{B}T)$ por bisección.`
Reason: *despejar* is algebraic isolation; bisection is numerical (R43d "solved for").

**E23.** Where: `src/ch13_02.tex:200`. Class: C. Severity: should-fix.
Now: `El factor que precede es constante a $T$ fija`
Proposed: `El primer factor es constante a $T$ fija`
Reason: "the prefactor"; *que precede* has no object and reads as unfinished.

**E24.** Where: `src/ch13_01.tex:31-32`. Class: B. Severity: should-fix.
Now: `y el registro de su altura en función del\ntiempo es la historia de la onda`
Proposed: `y la curva de su altura en función del\ntiempo es el registro de la onda`
Reason: the section's term for "history" is *registro* (title, captions, labels, notes.md item 2); *historia* here is a leftover second name, next to *la otra mitad de la historia* (story).

**E25.** Where: `src/ch13_04.tex:126`. Class: C. Severity: should-fix.
Now: `una distancia mayor, en lo que mide el cateto corto`
Proposed: `una distancia mayor en la longitud del cateto corto`
Reason: *en lo que mide* is not idiomatic and hides the comparison.

**E26.** Where: `src/ch13_04_solutions.tex:95`. Class: C. Severity: should-fix.
Now: `tan bajas que nunca podría verse moverse.`
Proposed: `tan bajas que ninguna pelota podría verse en movimiento.`
Reason: *verse moverse* (two reflexives, no subject) reads badly; English "no ball could ever be seen to move".

**E27.** Where: `src/ch13_04.tex:377-378`. Class: B. Severity: should-fix.
Now: `se reparten en\nuna sola joroba ancha`
Proposed: `se reparten en\nun solo máximo ancho`
Reason: *joroba* is colloquial; Spanish texts write *máximo central* or *pico* for the one-slit pattern (OpenStax es §4.1).

**E28.** Where: `strings/ch13_04.py`, `s134-f2-alt`. Class: B. Severity: should-fix.
Now: `con una cerrada queda una sola joroba ancha.`
Proposed: `con una cerrada queda un solo máximo ancho.`
Reason: as E27, in the alt text.

**E29.** Where: `strings/ch13_04.py`, `s134-f2-long`. Class: B. Severity: should-fix.
Now: `una sola joroba suave `
Proposed: `una sola campana suave `
Reason: as E27; *máximo* would repeat the following *con un máximo de #8*.

**E30.** Where: `strings/ch13_03.py`, `s133-fig-sol-alt`. Class: B. Severity: should-fix.
Now: `"Capacidad calorífica entre 3R: el plomo`
Proposed: `"Capacidad calorífica dividida entre 3R: el plomo`
Reason: read aloud, *capacidad calorífica entre 3R* sounds like "between 3R"; the running text says *divididas entre 3R*.

**E31.** Where: `strings/ch13_03.py`, FIG axis label. Class: B. Severity: suggestion.
Now: `"Capacidad calorífica entre #0$R$, $C_{p,\\mathrm{m}}/3R$"),`
Proposed: `"Capacidad calorífica dividida entre #0$R$, $C_{p,\\mathrm{m}}/3R$"),`
Reason: as E30; the axis label is also read by sighted readers, so only a suggestion (check the preview for length).

**E32.** Where: `src/ch13_01.tex:383-384`. Class: C. Severity: suggestion.
Now: `solo su tamaño oscila en el\ntiempo a través de $\cos\omega t$`
Proposed: `solo su tamaño oscila en el\ntiempo, según $\cos\omega t$`
Reason: *a través de* calques "through".

**E33.** Where: `src/ch13_02.tex:421`. Class: C. Severity: suggestion.
Now: `quedaron sobre una recta, y su pendiente dio la constante`
Proposed: `quedaron sobre una recta, y la pendiente de esa recta dio la constante`
Reason: *su* can be Millikan's.

**E34.** Where: `src/ch13_02.tex:373`. Class: B. Severity: suggestion.
Now: `Su mayor energía cinética,`
Proposed: `Su energía cinética máxima,`
Reason: the symbol is E_k,max; OpenStax es §6.2 writes *energía cinética máxima*.

**E35.** Where: `src/ch13_02.tex:375`. Class: C. Severity: suggestion.
Now: `Un electrón que sube una diferencia de potencial`
Proposed: `Un electrón que remonta una diferencia de potencial`
Reason: *subir una diferencia de potencial* calques "climbs"; *remontar* keeps the uphill sense.

**E36.** Where: `src/ch13_01.tex:406-407`. Class: B. Severity: suggestion.
Now: `vibra a la vez con estas frecuencias y con ninguna intermedia`
Proposed: `vibra a la vez con estas frecuencias y con ninguna otra intermedia`
Reason: postverbal *ninguna* after an affirmative verb reads oddly; *otra* makes the contrast explicit.

**E37.** Where: `src/ch13_01_solutions.tex:135-136`. Class: B. Severity: suggestion.
Now: `el factor en el que el\nmaterial frena la luz`
Proposed: `el factor por el que el\nmaterial frena la luz`
Reason: R43d *el factor por el que*; *en el que* invites "in which".

**E38.** Where: `src/ch13_01.tex:370` (caption). Class: A. Severity: suggestion.
Now: `sin pérdidas.}`
Proposed: `despreciando las pérdidas.}`
Reason: English "with losses neglected" is a modeling choice; *sin pérdidas* states that there are none.

**E39.** Where: `strings/ch13_01.py`, CSV heading. Class: C. Severity: suggestion.
Now: `"Dirección lejos de las fuentes, grados respecto de la línea central"`
Proposed: `"Dirección a gran distancia de las fuentes, grados respecto de la línea central"`
Reason: *dirección lejos de* is a word-for-word rendering; the heading is an HTML table header.

**E40.** Where: `src/ch13_01_practice.tex:41`. Class: B. Severity: suggestion.
Now: `banda visible, de \val{s131-vis-lo}--\SI{\val{s131-vis-hi}}{\nano\metre}?}`
Proposed: `banda visible, de \val{s131-vis-lo} a \SI{\val{s131-vis-hi}}{\nano\metre}?}`
Reason: R20: in prose *de … a …*, not *de* with an en dash.

**E41.** Where: `src/ch13_03.tex:111-112`. Class: C. Severity: suggestion.
Now: `Aquí ajustamos su única constante\najustable a los datos actuales`
Proposed: `Aquí ajustamos su única constante\nlibre a los datos actuales`
Reason: *ajustamos … ajustable* repeats the stem (OS P5); the first paragraph already says *constante ajustable*.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 6 | 1 | 7 |
| B language or term | 1 | 15 | 4 | 20 |
| C fluency | 0 | 8 | 6 | 14 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **1** | **29** | **11** | **41** |

About 26 of about 250 paragraphs, items and figure texts (163 prose paragraphs, 84 practice items and solutions, the
alt texts and long descriptions) carry at least one should-fix or error: about 10 %.

## Verdict

The chapter reads as fluent, well-built university Spanish; the register, the term base, the named-once equivalents,
the numbers and the figure texts are in order, and no English is left anywhere. The meaning is the English one except
for six local slips: a region named too precisely (*infrarrojo lejano*, E2-E3), three phrases whose scope or referent
shifts (E4-E6) and one clitic that divides the wrong quantity (E7); the rest are clitics and garden paths a Spanish
reader would trip on, and a few calqued nouns (*joroba*, *reglas*, *red gruesa*).

## For OS

1. The pattern "X de 3R" for a fraction (13.3: *su C_p,m es 0.97 de 3R*, *alcanza solo 0.35 de 3R*; 13.4 solutions:
   *0.53 del enlace C–C*) follows the English "0.97 of 3R". Not flagged; a native reader may prefer *0.97 veces 3R*.
2. Ch. 0 writes *periodo* (twice), Ch. 10-14 *período*; the term base asks for one form (native reviewer picks).
3. Translator's note 6: *volt*, *coulomb*, *ángstrom* as SI names; worth one line in R18 (no flag).
4. Translator's note 7: *wolframio* (R49) where Latin American classrooms often say *tungsteno* (native reviewer).

## Source wording? (R43c; English 2.2 candidates)

- `book/src/ch13_02.tex:73` and `ch13_02_solutions.tex` (challenge rjlimit, last sentence): "far in the infrared" for
  wavelengths from 13.3 µm, which is mid-infrared by the usual ranges; "at long infrared wavelengths" would not be
  read as the named far-infrared region. Wording only; the numbers are right.
