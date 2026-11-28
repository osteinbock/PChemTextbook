# Spanish pilot: independent check of 10.4 (with the Chapter 10 opener), 14.1 and 25.1

Checker: fresh agent (Opus 5.5), 2026-11-23. Reading only: no build, no web. Rules: `spec/estilo_es.md` v0.2
(R34 register, R38 classes, R43a-R43c fidelity), term base 0.2. Compared sentence by sentence: `book/src/ch10_opener.tex`,
`ch10_04*.tex`, `ch14_01*.tex`, `ch25_01*.tex` against `translations/es/src/`, and the figure strings in
`translations/es/strings/ch10_04.py`, `ch14_01.py`, `ch25_01.py` against the English texts in `book/compute/`.

**Classes.** A = scientific fidelity (R43a). B = Spanish language, with its R38-style subclass: *B error* (wrong
grammar or word), *B should-fix* (correct but unnatural, a calque, or ambiguous; a Spanish-speaking chemistry
professor would change it), *B house* (correct; a house preference only, editor may leave it). **Severity** is the
impact on a reader: error / should-fix / minor. Line numbers are those of the Spanish file.

Not flagged (checked and found correct): every equation, `\val` call and cross-reference; *usted* in every exercise,
Your turn and practice item, *nosotros* in running text, no *tú*, *vos* or *vosotros*; none of the R38 class (a) or (b)
words (*actualmente, eventualmente, asumir, rango, evidencia, tasa, remover, reportar*); term-base forms (constante de
velocidad, factor preexponencial, gráfica de Arrhenius, perfil de energía, ordenada en el origen, hamiltoniano, complejo
conjugado, estado estacionario, configuración, peso, entorno, degeneración) used consistently, with the approved
equivalents named once; "ec." only in parentheses; percent with a thin space; nothing added or dropped at paragraph level.

## Section 10.4 and the Chapter 10 opener

| id | file:line | English | Spanish now | proposed Spanish | class | severity | reason |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S10-1 | ch10_04.tex:258-260 | The rule is a fair guide only for activation energies near … and temperatures near room temperature. | La regla solo es una guía aceptable para energías de activación cercanas a … y temperaturas cercanas a la ambiente. | La regla es una guía aceptable solo para energías de activación cercanas a … y para temperaturas cercanas a la ambiente. | A | should-fix | "solo" before the verb also allows "is merely an acceptable guide"; the English restricts where the rule holds. |
| S10-2 | ch10_04.tex:480-481 | … shows how a fast equilibrium ahead of the slow step produces it. | … muestra cómo la produce un equilibrio rápido que precede a la etapa lenta. | … muestra cómo un equilibrio rápido que precede a la etapa lenta produce una energía de activación negativa. | A | minor | The clitic "la" can point to "la constante de velocidad medida" (nearer) instead of the negative activation energy. |
| S10-3 | ch10_04_practice.tex:26 | find the factor by which its rate constant at 298 K exceeds that at 273 K | calcule por qué factor su constante de velocidad a … es mayor que a … | calcule el factor por el que su constante de velocidad a … supera a la de … | B should-fix | should-fix | "por qué" is spelled like "why", so the reader first parses "calculate why"; "mayor que a" lacks "la de". Recurs in 14.1 and 25.1. |
| S10-4 | strings/ch10_04.py:90, 93 (s104-fig2-long) | Its straight line (dashed) runs from −30.1 at 250 kelvin to −24.0 at 1234 kelvin. | Su recta (discontinua) vale #11 a #12 kelvin y #13 a #14 kelvin. | Su recta (discontinua) va desde #11, a #12 kelvin, hasta #13, a #14 kelvin. | B should-fix | should-fix | Read aloud, "vale −30.1 a 250 kelvin" sounds like a range "from −30.1 to 250"; same pattern in "hasta alcanzar #17 a #18 kelvin". |
| S10-5 | ch10_04.tex:139 | this definition returns the constant Ea of that equation | esta definición devuelve la energía de activación constante | esta definición reproduce la energía de activación constante | B house | minor | "devolver" for a mathematical "return" is a programming calque; also in 14.1 (S14-3). |
| S10-6 | ch10_04.tex:148 | which is Eq. … solved for the derivative | que es la ecuación … despejada para la derivada | que es la ecuación … con la derivada despejada | B should-fix | minor | "despejar para" calques "solve for"; Spanish despeja the unknown itself (as line 182 does correctly). |
| S10-7 | ch10_04.tex:80-81 | made at seven nominal temperatures with methane from each of two gas canisters | se hicieron a siete temperaturas nominales, a cada una con metano de cada uno de los dos recipientes | se hicieron a siete temperaturas nominales, en cada una con metano de los dos recipientes | B should-fix | minor | Double "cada" is clumsy; meaning is right. |
| S10-8 | ch10_04.tex:216 | the coldest and warmest measurements were | las mediciones más fría y más caliente fueron | las mediciones a la temperatura más baja y a la más alta dieron | B should-fix | minor | A measurement is not cold or warm, and the two singular adjectives on a plural noun read oddly. |
| S10-9 | ch10_04.tex:274-275 | the energy by which the products lie above the reactants | la energía en la que los productos quedan por encima de los reactivos | la cantidad de energía en que los productos superan a los reactivos | B should-fix | minor | "en la que" invites the reading "the energy at which". |
| S10-10 | ch10_04.tex:383-384 | a forward activation energy at least about as large as its energy of reaction | una energía de activación directa al menos aproximadamente igual a su energía de reacción | una energía de activación directa que, aproximadamente, es como mínimo igual a su energía de reacción | B should-fix | minor | "al menos aproximadamente igual" stacks two qualifiers awkwardly; both are kept in the proposal. |
| S10-11 | ch10_04.tex:433-434 (caption) | the Arrhenius plot of even a single step bends | la gráfica de Arrhenius incluso de una sola etapa se curva | incluso la gráfica de Arrhenius de una sola etapa se curva | B should-fix | minor | "incluso" belongs before the phrase it stresses. |
| S10-12 | ch10_04.tex:496-498 | would remove methane … about 7 times too fast | eliminaría el metano … aproximadamente X veces demasiado rápido | eliminaría el metano … unas X veces más deprisa de lo debido | B should-fix | minor | "X veces demasiado rápido" is a calque. |
| S10-13 | ch10_04_solutions.tex:144 | so ln(k2/k1) is small, as little as 0.06 | así que ln(k2/k1) es pequeño: en el caso menor, apenas … | así que ln(k2/k1) es pequeño: en algún par baja hasta apenas … | B should-fix | minor | "en el caso menor" is not idiomatic. |
| S10-14 | strings/ch10_04.py:82-83 (s104-fig2-alt) | the evaluated curve bends upward | la curva recomendada se dobla hacia arriba | la curva recomendada se curva hacia arriba | B should-fix | minor | "doblarse" suggests a fold or kink; the text and caption say "se curva". |
| S10-15 | ch10_04.tex:29 | decides how steep that growth is | decide cuán pronunciado es ese crecimiento | determina cuán pronunciado es ese crecimiento | B house | minor | "decidir" with an inanimate subject reads as a calque; "determinar" is usual. |
| S10-16 | ch10_opener.tex:9 | explain where its rate law comes from | explican de dónde sale su ley de velocidad | explican el origen de su ley de velocidad | B house | minor | "de dónde sale" is colloquial for a chapter opener. |

## Section 14.1

| id | file:line | English | Spanish now | proposed Spanish | class | severity | reason |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S14-1 | ch14_01.tex:33, 46-48, 258, 269, 528 | momentum | momento | momento lineal at first use in Chapter 13, then momento (a term-base row) | B should-fix | should-fix | No term-base row for linear momentum (the translator noted it in terms_new.md); in Spain "momento" alone also means a moment (of force, dipole), which Part III also uses. |
| S14-2 | ch14_01.tex:495-496 | much like a plucked string | de un modo muy parecido a una cuerda pulsada | de un modo muy parecido al de una cuerda pulsada | B error | should-fix | The comparison sets "modo" against "cuerda"; it needs "al de". |
| S14-3 | ch14_01_practice.tex:13-14 | find by what factor abs(Ψ)² at the first point exceeds that at the second | halle por qué factor … supera al del segundo | halle cuántas veces … en el primer punto supera al del segundo | B should-fix | should-fix | Same "por qué" = "why" misparse as S10-3. |
| S14-4 | ch14_01.tex:292; ch14_01_practice.tex:69-70 | in joules and in electronvolts | en joules y en electronvoltios | one convention: joules … electronvolts, or julios … electronvoltios | B should-fix | should-fix | The term base takes the SI form for joule (R18) but the Hispanized form for the electronvolt; one sentence shows both conventions. Term-base decision, not a translator slip. |
| S14-5 | ch14_01.tex:41, 57, 61 | returns the function itself / returns the kinetic energy times the wave / could not return the sine | devuelve | da, reproduce | B house | minor | As S10-5. |
| S14-6 | strings/ch14_01.py:58-61 (s141-fig1-long) | A filled point marks z = 1.6 + 1.2i | … es decir, z = #0 + ib | keep the wording, but let the tool turn "1.2i" into a placeholder so the Spanish can say z = #0 + #2i | A | minor | The long description reads "z = 1.6 + ib", a number mixed with a symbol; b = #2 is given in the same sentence, so nothing is lost. Cause: the placeholder parser does not split "1.2i" (tool note). |
| S14-7 | ch14_01.tex:497-498 | grows from zero to its full size | crece desde cero hasta su tamaño completo | crece desde cero hasta su valor máximo | B house | minor | "tamaño completo" is literal. |
| S14-8 | ch14_01.tex:467 | which is ours to choose | que podemos elegir a nuestro gusto | que podemos elegir libremente | B house | minor | "a nuestro gusto" is colloquial; the practice item already says "puede elegirse libremente". |

## Section 25.1

| id | file:line | English | Spanish now | proposed Spanish | class | severity | reason |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S25-1 | ch25_01.tex:17-18, 132-134, 295-296, 426-427; ch25_01_practice.tex:64, 71; ch25_01_solutions.tex:135 | (the count) falls by the factor exp(−Δε/(kBT)); (populations) fall by the same factor at each step | se multiplica por el factor exp(…); se multiplican por el mismo factor en cada escalón | disminuye, multiplicándose por el factor exp(…); disminuyen en cada escalón, multiplicándose por el mismo factor | A | minor | The Spanish is mathematically right (the factor is below 1) but drops the word that says the count falls; the reader must infer the direction from the exponent. Source note (R43c): the English "falls by the factor exp(−x)" is itself loose, since falling by a factor f usually means dividing by f. |
| S25-2 | ch25_01.tex:320-321 | is hence at any instant close to this probability | se acerca, por tanto, en cada instante a esta probabilidad | está, por tanto, en cada instante cerca de esta probabilidad | A | minor | "se acerca" can read as approaching over time; the English says it is close at every instant. |
| S25-3 | strings/ch25_01.py:79-80 (s251-fig3-alt) | a broad set of points for 7 molecules, a narrow peak for 700 | puntos dispersos para #0 moléculas, pico estrecho para #1 | una distribución ancha de puntos para #0 moléculas, un pico estrecho para #1 | A | minor | "dispersos" says scattered; the contrast in the English is broad against narrow. |
| S25-4 | strings/ch25_01.py:51-52, 59-60 (s251-fig2-alt, -long) | five ways … seven molecules … four quanta (computed by the script with WORDS[…]) | cinco … siete … cuatro (typed in the template) | word values from the script, as s104-b-nT in 10.4 | A | minor | No number is wrong today, but the English computes these words and the Spanish types them (R1, R61); a change in the script would leave the Spanish alt text stale. |
| S25-5 | ch25_01_practice.tex:24 | By what factor does the water's number of microstates change? | ¿Por qué factor cambia el número de microestados del agua? | ¿En qué factor cambia el número de microestados del agua? | B should-fix | should-fix | Same misparse as S10-3. |
| S25-6 | ch25_01.tex:201-202 | are fewer than those at the peak by a factor of 10^(…) | son menos numerosos que los del máximo por un factor de … | son menos numerosos que los del máximo en un factor de … | B should-fix | minor | 10.4 uses "en un factor de" for "by a factor of"; "por un factor" here is inconsistent and reads as a calque. |
| S25-7 | ch25_01.tex:160 | thins out the higher levels step by step | despuebla los niveles superiores escalón por escalón | puebla cada vez menos los niveles superiores, escalón por escalón | B should-fix | minor | "despoblar" suggests emptying; the English means progressively fewer. |
| S25-8 | ch25_01.tex:159 | if many molecules climb high | si muchas moléculas suben alto | si muchas moléculas suben mucho | B should-fix | minor | "suben alto" is unidiomatic. |
| S25-9 | ch25_01_practice.tex:15 | each vibrates against the surface | cada una vibra contra la superficie | cada una vibra respecto de la superficie | B should-fix | minor | "vibrar contra" suggests striking the surface; calque. |
| S25-10 | ch25_01_practice.tex:38-39 | makes J = 2 hold more than 5 times as many atoms as J = 0 | hace que la población de J=2 supere … veces la de J=0 | hace que la población de J=2 sea más de … veces la de J=0 | B should-fix | minor | "superar n veces" is unidiomatic and can read as "exceed it n times over". |
| S25-11 | ch25_01_solutions.tex:107 | loses share in the same way | pierde fracción del mismo modo | ve disminuir su fracción del mismo modo | B should-fix | minor | "perder fracción" without article is not idiomatic. |
| S25-12 | ch25_01.tex:173 | so it is poor for small numbers | de modo que es mala para números pequeños | de modo que es poco precisa para números pequeños | B house | minor | "mala" is colloquial for an approximation. |
| S25-13 | ch25_01.tex:6, 352 vs 297, 351, 370 | ratio | razón (twice) and cociente (elsewhere) | cociente throughout, or a term-base row | B house | minor | Two words for one quantity in one section; both are correct. |

## Counts

| Section | A should-fix | A minor | B error | B should-fix | B house | Total | Severity error / should-fix / minor |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 10.4 + opener | 1 | 1 | 0 | 11 | 3 | 16 | 0 / 3 / 13 |
| 14.1 | 0 | 1 | 1 | 3 | 3 | 8 | 0 / 4 / 4 |
| 25.1 | 0 | 4 | 0 | 7 | 2 | 13 | 0 / 1 / 12 |
| **All** | **1** | **6** | **1** | **21** | **8** | **37** | **0 / 8 / 29** |

## Verdict

The Spanish reads as fluent, correct university Spanish: the register (*nosotros* in text, *usted* in exercises) holds
everywhere, the term base is followed, and in about 1,900 lines no number, sign, condition, held-fixed quantity or
distinction (state/level, rate/rate constant, equilibrium/steady state) was changed. Recurring problems: calques of
English quantitative idioms ("por qué factor", "X veces demasiado rápido", "por un factor", "devuelve", "despejada
para"), a few scope ambiguities ("solo", a far clitic), and "falls by a factor" rendered as "se multiplica por" without
the direction word. Before a full translation: add to estilo_es a short table of quantitative phrasings (by a factor of
→ *en un factor de*; by what factor → *en qué factor*, *cuántas veces*; n times too fast → *n veces más deprisa de lo
debido*; returns → *da*; solve for → *despejar*); add term-base rows for linear momentum, "evaluated" (data) →
*recomendado*, and ratio; reconcile joule with *electronvoltio*; let the figure tool parse "1.2i" and supply number
words. None of this blocks it; the native whole-section read (R63.4) is still needed, as this checker is not native.
