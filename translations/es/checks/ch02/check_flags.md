# Chapter 2 check: fidelity, Spanish, fluency, completeness (check_flags.md)

- **Checker:** Spanish chapter checker (role `translations/es/agents/checker_es.md` v1), a fresh agent, not the
  translator. Model Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- **Date and time:** 2026-11-24, 20:51 ET (`pilot/now_et.sh`).
- **Rules read in full:** `spec/estilo_es.md` 0.4; `spec/termbase_es_book.md` 0.3 (header, sections A, B Ch. 0–2,
  F, G; other sections searched by term); `spec/strings_glossary_es.md` 0.3; `strings/README.md`;
  `checks/pilot_check.md`; `checks/review_pilot_gpt.md`; `translations/de/checks/os_comments_2026-11-23.md` P3–P5;
  CLAUDE.md hard rules 1–4.
- **Files read:** `translations/es/src/ch02_opener.tex`, `ch02_0{1..5}.tex`, `ch02_0{1..5}_practice.tex`,
  `ch02_0{1..5}_solutions.tex` against `book/src/ch02_*` (English 2.1, commit 0130b9a0; no English change since);
  `translations/es/strings/ch02_0{1..5}.py` against the English texts in `build/compute/out/ch02_0?.tex`;
  `build/compute/out/ch02_0?_es.tex`; the translator's `checks/ch02/notes.md`, `english_issues.md`, `terms_new.md`,
  `titles.md`.
- **Build checked:** `translations/es/es_tr02.pdf` (20:38 ET, 26 pages, newer than every source and strings file)
  read with `pdftotext -layout`; `build/html_es_tr02/` (all pages: navigation, `<details>` labels, data-table and
  table headers, CSV headings); the PNG previews in `build/look/es_ch02_*.png`. No rebuild was needed, so no build
  slot was taken.

## Mechanical results

| Check | Result |
| --- | --- |
| `numbers_es.py` (16 files) | 0 problems; `\val` counts equal the English (opener 0, 2.1 32/19/60, 2.2 70/29/60, 2.3 115/26/63, 2.4 109/24/88, 2.5 77/28/55) |
| Structure script (`\label`, `\ref`/`\eqref`, `\val` keys, environments, items, `\term`, `\SI`) | identical to the English in all 16 files; only 2.3 has the `\val` keys in a different order (sentence order of the lead paragraph and one Spanish clause; same multiset) |
| `english_left.py es_tr02.pdf build/html_es_tr02` | 0 hits, 0 allowed |
| `collisions_es.py es_tr02.pdf` | 1 candidate, false: "(ec. 2.12 y tabla 2.1; …)" broken across a line |
| Gate `es_tr02` (build output) | PASSED: PDF/UA-2, axe 0 of 52 runs, reflow FAIL 0, labels 0 differ, fallbacks 0 |
| Register | *nosotros* in running text, *usted* in every exercise, Método/Ahora usted and practice item; no *tú/vos/vosotros* |
| R17, R26, R32, R38(a)(b), R41 | percent with `\,\%` everywhere; “…” quotation marks; lowercase cross-references, "ec." only in parentheses; none of *actualmente, eventualmente, asumir, rango, evidencia, tasa, remover, reportar*; every *devuelve* is a physical return, not the programming calque |
| Term base | preferred forms used throughout; equivalents named once at the `\term` (alrededores, primer principio, presión exterior, cambio reversible, coeficiente adiabático, coeficiente de expansión, relación cíclica); exceptions in E8 and E9 |
| Figures | Spanish labels in all five PNGs and both TikZ figures; no overlap seen |

## Flags

### E1
- **Where:** `src/ch02_05.tex:407`; `src/ch02_05_practice.tex:21`; `src/ch02_04_practice.tex:25`
- **Class:** B language. **Severity:** error
- **Now:** `Nitrógeno a \SI{\val{s25-T0r}}{\kelvin} pasa por una válvula` / `Dióxido de carbono a \SI{\val{s25-T0r}}{\kelvin} escapa por` / `Nitrógeno a \SI{\val{s24-e5-T}}{\kelvin} y`
- **Proposed:** `El nitrógeno a \SI{\val{s25-T0r}}{\kelvin} pasa por una válvula` / `El dióxido de carbono a \SI{\val{s25-T0r}}{\kelvin} escapa por` / `Una muestra de nitrógeno a \SI{\val{s24-e5-T}}{\kelvin} y`
- **Reason:** A mass noun with no determiner as the subject before the verb is not standard Spanish; it copies the English headline style.

### E2
- **Where:** `src/ch02_01.tex:197`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `no dónde termina el sistema.`
- **Proposed:** `no el estado en que acaba el sistema.`
- **Reason:** "dónde termina el sistema" first reads as "where the system ends", meaning its boundary. That reading is easy to fall into in a section about boundaries. The English means the final state.

### E3
- **Where:** `src/ch02_02.tex:207`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `crece de forma continua con`
- **Proposed:** `crece de forma monótona con`
- **Reason:** "rises steadily" means monotonically (its derivative is positive). "de forma continua" states continuity, which is a different property and not the one the argument uses.

### E4
- **Where:** `src/ch02_04.tex:289`; `src/ch02_04_solutions.tex:58`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `adiabática es mayor en un factor $\gamma$` / `una pendiente mayor en`
- **Proposed:** `adiabática es más pronunciada en un factor $\gamma$` / `una pendiente más pronunciada en`
- **Reason:** English "steeper". Both slopes are negative, so −γp/V is the *smaller* slope; "mayor" states the opposite of the equations printed just above.

### E5
- **Where:** `src/ch02_01.tex:131`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `sistema cerrado, en reposo en su conjunto, cambia`
- **Proposed:** `sistema cerrado en reposo en su conjunto cambia`
- **Reason:** In the English, "at rest as a whole" restricts which systems the law applies to. The commas turn it into an incidental remark and weaken the condition.

### E6
- **Where:** `src/ch02_03_practice.tex:40`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `(c) Explique la diferencia con la primera ley.`
- **Proposed:** `(c) Explique la diferencia mediante la primera ley.`
- **Reason:** "la diferencia con la primera ley" reads as "the difference from the first law". The English asks the student to use the first law to explain the difference.

### E7
- **Where:** `src/ch02_05.tex:178`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `\step{Resolución} A partir de los datos de la tabla`
- **Proposed:** `\step{Resolución} A partir de los datos en que se basa la tabla`
- **Reason:** The English says "the data behind Table", meaning the unrounded data. A student who divides the printed table entries gets a slightly different ratio, and the Spanish drops the explanation.

### E8
- **Where:** `src/ch02_01.tex:222`
- **Class:** B term. **Severity:** should-fix
- **Now:** `es un watt (también vatio), es decir, un joule (también julio) por`
- **Proposed:** `es un watt, es decir, un joule por`
- **Reason:** R11/R18 say "never again". Chapter 0 already names both at their first use (`src/ch00_01.tex:170–171`), which is the case the translator anticipated in notes item 2.

### E9
- **Where:** `src/ch02_02.tex:11, 13, 14`
- **Class:** B term. **Severity:** should-fix
- **Now:** `contra una presión exterior constante igual a` / `exterior se reduce en una serie de pasos` / `cuando la presión exterior iguala en cada etapa`
- **Proposed:** `contra una presión externa constante igual a` / `externa se reduce en una serie de pasos` / `cuando la presión externa iguala en cada etapa`
- **Reason:** *presión exterior* is the approved equivalent, and R11 lets it appear only once, at the `\term` (line 22). Here it appears three times before that point as running text.

### E10
- **Where:** `src/ch02_02.tex:208`
- **Class:** B term. **Severity:** should-fix
- **Now:** `La regla del cociente con $b=1$ y $a=x$ da`
- **Proposed:** `La regla del logaritmo de un cociente, con $b=1$ y $a=x$, da`
- **Reason:** In the term base (F, quotient rule), *regla del cociente* is the differentiation rule. This passage means the rule ln b − ln a = ln(b/a).

### E11
- **Where:** `src/ch02_02.tex:245`
- **Class:** B language (R43e). **Severity:** should-fix
- **Now:** `Ahora podemos rendir cuentas de la energía que el gas cede`
- **Proposed:** `Ahora podemos explicar de dónde procede la energía que el gas cede`
- **Reason:** *rendir cuentas* means "to be accountable". It is a calque of "account for".

### E12
- **Where:** `src/ch02_02.tex:114`, `:124` (caption); `strings/ch02_02.py:34` (w22-fig-long)
- **Class:** B language. **Severity:** should-fix
- **Now:** `el área lisa bajo la línea discontinua` / `El área lisa bajo` / `El área lisa `
- **Proposed:** `el área sin rayar bajo la línea discontinua` / `El área sin rayar bajo` / `El área sin rayar `
- **Reason:** *lisa* means "smooth". The English "plain" means unhatched, and the region is filled beige in the figure, so *lisa* does not identify it.

### E13
- **Where:** `src/ch02_02_practice.tex:35`
- **Class:** B term (R40). **Severity:** should-fix
- **Now:** `Un almacén idealizado de energía en aire comprimido`
- **Proposed:** `Un sistema idealizado de almacenamiento de energía por aire comprimido`
- **Reason:** *almacén* means a warehouse. Spanish sources write *almacenamiento de energía por aire comprimido* (Endesa, CORDIS es, Comillas and Unizar theses; search 2026-11-24).

### E14
- **Where:** `src/ch02_05.tex:394`
- **Class:** B term (R43a.5). **Severity:** should-fix
- **Now:** `depende del equilibrio entre las atracciones y las`
- **Proposed:** `depende del balance entre las atracciones y las`
- **Reason:** In a thermodynamics chapter, *equilibrio* first reads as thermodynamic equilibrium. The English "balance" means which effect wins.

### E15
- **Where:** `src/ch02_01_practice.tex:32`; `src/ch02_03_practice.tex:13`; `src/ch02_01_solutions.tex:54`
- **Class:** B language (R9). **Severity:** should-fix
- **Now:** `en una olla abierta sobre una estufa` / `en una cacerola abierta sobre una estufa` / `deja pasar calor desde la estufa`
- **Proposed:** `en una olla abierta puesta al fuego` / `en una cacerola abierta puesta al fuego` / `deja pasar calor desde el fuego`
- **Reason:** *estufa* is a cooking stove in Mexico but a space heater in Spain and parts of South America. *al fuego* is understood everywhere.

### E16
- **Where:** `src/ch02_02.tex:153`, `:161`
- **Class:** B language. **Severity:** should-fix
- **Now:** `gas se asiente` / `hasta que se asienta de nuevo`
- **Proposed:** `gas alcance el equilibrio` / `hasta que vuelve al equilibrio`
- **Reason:** *asentarse* suggests sediment settling. For a gas, the English "settle" means "return to equilibrium".

### E17
- **Where:** `src/ch02_02.tex:55`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `obtuvimos el trabajo de un gas que se expande como el área`
- **Proposed:** `vimos que el trabajo de un gas que se expande es el área`
- **Reason:** *como el área* attaches to *se expande* ("a gas that expands like the area").

### E18
- **Where:** `src/ch02_02.tex:142`
- **Class:** C fluency (pronoun rule, R43f). **Severity:** should-fix
- **Now:** `variable externa invierte su sentido.`
- **Proposed:** `variable externa invierte el sentido del proceso.`
- **Reason:** *su* can point to the variable, the nearer noun. The English means the direction of the process.

### E19
- **Where:** `src/ch02_02.tex:145`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `el gas se comprime de vuelta por el mismo camino`
- **Proposed:** `el gas se comprime recorriendo el mismo camino en sentido inverso`
- **Reason:** *se comprime de vuelta* is a calque of "compressed back".

### E20
- **Where:** `src/ch02_02.tex:81`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `debe apartar la atmósfera en $\Delta V=nRT/p_\mathrm{ex}$`
- **Proposed:** `debe desplazar la atmósfera un volumen $\Delta V=nRT/p_\mathrm{ex}$`
- **Reason:** *apartar … en ΔV* copies "push aside by". In Spanish a body displaces a volume.

### E21
- **Where:** `src/ch02_01.tex:190`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `primero la pone en remolino`
- **Proposed:** `primero la hace girar en remolinos`
- **Reason:** *poner en remolino* is not idiomatic. It translates "sets it swirling".

### E22
- **Where:** `src/ch02_04.tex:226`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `(p_\mathrm{f}/p_\mathrm{i})$, de la ley de`
- **Proposed:** `(p_\mathrm{f}/p_\mathrm{i})$, que da la ley de`
- **Reason:** As written, the sentence reads "eliminate the volume … from the ideal gas law". The English says the ratio comes from that law.

### E23
- **Where:** `src/ch02_05.tex:42`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `Un pequeño paso hacia el este cambia la altitud en la`
- **Proposed:** `Un pequeño paso hacia el este cambia la altitud en una cantidad igual a la`
- **Reason:** *cambia la altitud en la pendiente* first parses as "changes the altitude in the slope". The product that follows is the amount. 2.3:173–174 has the same pattern, where a fix is optional.

### E24
- **Where:** `src/ch02_05.tex:261`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `y el aislamiento hace $q=0$`
- **Proposed:** `y el aislamiento garantiza que $q=0$`
- **Reason:** *hace q=0* copies "makes q = 0". Spanish needs *hace que* plus a verb.

### E25
- **Where:** `src/ch02_05.tex:310`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `Al pasar a un mismo miembro los términos que pertenecen a cada estado`
- **Proposed:** `Al agrupar en cada miembro los términos de un mismo estado`
- **Reason:** *a un mismo miembro* suggests that all terms go to one side. The English puts each state's terms on its own side, as the next equation shows.

### E26
- **Where:** `src/ch02_04.tex:27`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `demasiado deprisa para que el calor lo acompañe`
- **Proposed:** `demasiado deprisa para que el calor tenga tiempo de fluir`
- **Reason:** "for heat to keep up" does not translate as *acompañar el cambio*. The meaning is that no time is left for heat to flow.

### E27
- **Where:** whole chapter (137 times *de modo que*: 2.1 text 12, solutions 23; 2.5 text 26), e.g. `src/ch02_01_solutions.tex:4`, `src/ch02_05.tex:50`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `por la batería, de modo que $w>0$` / `Para $U$, los pasos son $\mathrm{d}T$ y $\mathrm{d}V$, de modo que`
- **Proposed:** `por la batería, así que $w>0$` / `Para $U$, los pasos son $\mathrm{d}T$ y $\mathrm{d}V$, por lo que`
- **Reason:** Every English "so" became *de modo que*. A solution paragraph with six in a row reads mechanical; vary with *así que*, *por lo que*, *luego* or a full stop.

### E28
- **Where:** `src/ch02_02.tex:151`; `src/ch02_04.tex:40` (six uses of *Conviene notar que* in the chapter)
- **Class:** C fluency (R37). **Severity:** suggestion
- **Now:** `Conviene notar que un proceso reversible no es rápido` / `Conviene notar que la ecuación~\ref{eq-ch02-adi-w} se cumple en`
- **Proposed:** `Un proceso reversible no es rápido` / `La ecuación~\ref{eq-ch02-adi-w} se cumple, además, en`
- **Reason:** R37 says to rephrase "Note that" or to use *conviene notar que* sparingly. It opens six paragraphs here.

### E29
- **Where:** `src/ch02_01.tex:191`; `src/ch02_04.tex:21`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `Ningún calor atraviesa el` / `proceso en el que ningún calor atraviesa la frontera`
- **Proposed:** `No pasa calor a través del` / `proceso en el que no pasa calor a través de la frontera`
- **Reason:** *ningún calor* with a mass noun copies "no heat crosses". *No pasa calor* is the usual form.

### E30
- **Where:** `src/ch02_01.tex:46`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `cuando una fuerza desplaza algo a lo largo de una`
- **Proposed:** `cuando una fuerza desplaza algo una cierta`
- **Reason:** *a lo largo de una distancia* copies "through a distance". With the change, the sentence reads "desplaza algo una cierta distancia".

### E31
- **Where:** `src/ch02_01.tex:118`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `depende solo de los dos estados extremos`
- **Proposed:** `depende solo de los estados inicial y final`
- **Reason:** *estados extremos* can read as "extreme states".

### E32
- **Where:** `src/ch02_01.tex:181`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `una máquina que funcione para siempre sin nada`
- **Proposed:** `una máquina que funcione indefinidamente sin consumir nada`
- **Reason:** *sin nada* copies "on nothing".

### E33
- **Where:** `src/ch02_01.tex:178`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `condensador, y vuelve de nuevo.`
- **Proposed:** `condensador, y vuelve a la caldera.`
- **Reason:** *vuelve de nuevo* is redundant, and it leaves out where the water returns to.

### E34
- **Where:** `src/ch02_03.tex:295` (same pattern in `src/ch02_03_solutions.tex:23`)
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `cada resultado se evalúa en $b$ menos en $a$`
- **Proposed:** `cada resultado se evalúa en $b$ y se le resta su valor en $a$`
- **Reason:** "evaluated at b minus at a" is a calque.

### E35
- **Where:** `src/ch02_03.tex:370`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `importa a lo largo de cientos de kelvins`
- **Proposed:** `importa en intervalos de cientos de kelvins`
- **Reason:** *a lo largo de* copies "over" for a range.

### E36
- **Where:** `src/ch02_03.tex:217–218`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `que la tensión del rígido` / `enlace del nitrógeno, de modo que contribuye`
- **Proposed:** `que la tensión del` / `enlace rígido del nitrógeno, de modo que contribuye`
- **Reason:** In this register Spanish puts *rígido* after the noun. Placed before it, the adjective reads literary.

### E37
- **Where:** `src/ch02_05.tex:118`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `que se dilata al calentarse se calienta`
- **Proposed:** `que se dilata con la temperatura se calienta`
- **Reason:** *calentarse se calienta* repeats the same verb.

### E38
- **Where:** `src/ch02_05.tex:119` (also 163, 174: *velocidad de aumento de la presión*, *aumenta a la velocidad*)
- **Class:** B term. **Severity:** suggestion (for OS)
- **Now:** `La velocidad de ese aumento se obtiene de`
- **Proposed:** `El aumento de presión por kelvin se obtiene de`
- **Reason:** Here "rate" is ∂p/∂T, a rate per kelvin, but a Spanish reader of *velocidad* thinks of time. The term base row "rate" allows *velocidad de cambio*, so this flag questions the row, not the translator.

### E39
- **Where:** `src/ch02_02.tex:78`
- **Class:** A fidelity. **Severity:** suggestion
- **Now:** `olvidada en una habitación`
- **Proposed:** `que se deja en una habitación`
- **Reason:** "left in a room" carries no sense of "forgotten", which *olvidada* adds.

### E40
- **Where:** `src/ch02_04.tex:89`
- **Class:** C fluency (R42). **Severity:** suggestion
- **Now:** `elevar $\mathrm{e}$ a cada`
- **Proposed:** `aplicar la exponencial a cada`
- **Reason:** This names the operation as R42 asks and as the solution of P2.4 (line 37) already does. *elevar e a cada miembro* is a calque.

### E41
- **Where:** `src/ch02_01_solutions.tex:51`
- **Class:** B language. **Severity:** suggestion
- **Now:** `atraviesan las paredes cerradas y aisladas`
- **Proposed:** `atraviesan las paredes herméticas y aisladas`
- **Reason:** A wall is not *cerrada*. "sealed" walls are *herméticas*.

### E42
- **Where:** `src/ch02_03_practice.tex:35`; `src/ch02_05_solutions.tex:25–26`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `qué esta estimación se acerca tanto.` / `se acerca porque los pasos son pequeños`
- **Proposed:** `qué esta estimación se acerca tanto al valor de (a).` / `se acerca al valor exacto porque los pasos son pequeños`
- **Reason:** *se acerca* without a complement reads as "approaches", so the sentence needs to say what it comes close to.

### E43
- **Where:** `src/ch02_04.tex:54`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `la marca de un proceso isotérmico`
- **Proposed:** `lo característico de un proceso isotérmico`
- **Reason:** *la marca de* copies "the mark of".

### E44
- **Where:** `strings/ch02_02.py:37` (w22-fig-long, read aloud)
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `primero hasta #14 bar, hasta que`
- **Proposed:** `primero a #14 bar hasta que`
- **Reason:** Read aloud, *hasta … hasta que* stumbles.

### E45
- **Where:** `src/ch02_05.tex:4` (title; also opener section list, HTML titles and navigation)
- **Class:** A fidelity. **Severity:** suggestion (for OS)
- **Now:** `\section{Energía interna y entalpía de las sustancias reales}`
- **Proposed:** `\section{Dependencia de la energía interna y la entalpía con las condiciones}`
- **Reason:** The English title is about dependence on T, V and p, and the section also treats the ideal gas (α = 1/T, κ = 1/p, π_T = 0). The fresh title narrows it to real substances. R50 allows fresh titles, so OS and the native reader decide.

## Counts

| Class | error | should-fix | suggestion | Total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 6 | 2 | 8 |
| B language or term | 1 | 9 | 2 | 12 |
| C fluency | 0 | 10 | 15 | 25 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **1** | **25** | **19** | **45** |

Share of paragraphs with at least one error or should-fix: about 31 of about 210 units, roughly 15 %. The units are
blank-line paragraphs of the five sections plus the 40 practice items and solutions.

## Verdict

To a Spanish-speaking professor the chapter reads as correct, clear university Spanish. The register holds, the term base is followed, and every number, equation, label and figure matches the English. Its meaning is the English one, with six local exceptions where a word or a comma shifts a claim: the slope "mayor", "crece de forma continua", "dónde termina el sistema", the closed-system restriction, "la diferencia con la primera ley", and "los datos de la tabla". What still sounds translated is a layer of calqued phrases ("rendir cuentas", "se comprime de vuelta", "apartar … en ΔV", "hace q=0") and the monotony of 137 *de modo que*. No English is left, and no number differs from the English.

## For OS

1. E38: *velocidad* for the rate ∂p/∂T per kelvin. The term base row "rate" allows *velocidad de cambio*, so OS decides whether to word rates against temperature without *velocidad*.
2. E45: the 2.5 title narrows "how U and H depend on conditions" to "real substances".
3. E15: *estufa* against *al fuego* (or *hornilla*/*cocina*) for the cooking stove, a question for the native reviewer.
4. The translator's *gasóleo* for diesel fuel (notes item 9) is fine for Spain; Mexico says *diésel*. This belongs on the native reviewer's list, not a flag.

## Source wording? (English 2.2 candidates)

- No new item. Both of the translator's items in `english_issues.md` are endorsed: "cells" in `book/src/ch02_03.tex:101`, and the two senses of "gives up" in `book/src/ch02_02.tex:116, 123`.
