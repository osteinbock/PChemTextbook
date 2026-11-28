# ES-A changelog: Spanish Chapters 0–13, version 2.1.1 (2026-11-25)

Brief: `work/v211/translation_passes.md`. Line numbers are those of the 2.1 files (`git diff` against HEAD
e5383e67). Paths under `translations/es/`. Item IDs: T, L, N from ChatGPT's review; PX = Perplexity items (OS,
10:30); REG = regional neutralizations; CQ = calque pass (item 4); CAP = caption pass (item 5).

## Items (T, L, N, PX, REG)

| File:line | Old → new | Item |
| --- | --- | --- |
| src/ch00_02.tex:566 | gráfica semilogarítmica decimal → gráfica semilogarítmica de base 10 | PX |
| src/ch00_02.tex:567-568 | tomarla por −k confunde un logaritmo decimal con uno natural → confundirla con −k es tomar un logaritmo decimal por uno natural | PX |
| src/ch00_03.tex:6 | números redondos defendibles → números redondos bien justificados (Idea clave; the chapter summary repeats it) | PX |
| src/ch00_03.tex:10-11 | y se desvía en una cantidad que puede estimarse → , y el error que introduce puede estimarse | PX |
| src/ch00_03.tex:64 | cucharada de aceite → cucharadita de aceite | T01 |
| src/ch00_03.tex:92 | una cucharada de aceite → una cucharadita de aceite | T01 |
| src/ch00_03_solutions.tex:99 | para el nitrógeno, la mayor parte de la respiración, se cumple mejor → para el nitrógeno, que constituye la mayor parte del aire que respiramos, esta suposición se cumple mejor | N05 |
| src/ch00_03_solutions.tex:91-92 | Cada respiración que usted toma contiene → El aire que usted inhala en cada inspiración contiene (the review's optional smoothing; a calque of "take a breath") | N05, CQ |
| src/ch01_02.tex:13-14 | que ni siquiera merece de leerse → que ni siquiera merece ser leído | T02 |
| src/ch02_04.tex:10 | El gasóleo pulverizado → El combustible diésel pulverizado | REG |
| src/ch02_04.tex:320 | autoignición del gasóleo → autoignición del combustible diésel | REG |
| src/ch03_03.tex:207, 229, 230, 233, 251, 252, 255, 259, 260, 265, 272, 275, 281, 283, 389, 393 | despliegue → desplegamiento (16 tokens, incl. caption of Fig. 3.x DSC and the Δ_unf gloss "unf, del inglés unfolding: desplegamiento") | L01 |
| src/ch03_03_practice.tex:23, 28, 32 | pico/entalpía de despliegue → pico/entalpía de desplegamiento | L01 |
| src/ch03_03_solutions.tex:56 | aplicada al despliegue → aplicada al desplegamiento | L01 |
| src/ch04_02_practice.tex:45, 47 | entalpía/entropía de despliegue → de desplegamiento | L01 |
| src/ch04_02_solutions.tex:85, 88, 93 | despliegue → desplegamiento | L01 |
| strings/ch03_03.py:59 | (long description) la entalpía de despliegue → la entalpía de desplegamiento | L01 |
| src/ch04_01.tex:25 | sobre la encimera de la cocina → sobre la superficie de la cocina | REG |
| src/ch04_03.tex:226 | Los dos logaritmos de los calores → Los dos logaritmos que aparecen en las expresiones de los calores | T03 |
| src/ch05_03.tex:6 | con una pendiente igual a la entropía → con una pendiente igual a menos la entropía (Idea clave; the chapter summary is built from it) | T04 |
| src/ch06_03.tex:141-142 | la línea de fusión tiene una pendiente unas N veces la de las otras dos → el valor absoluto de la pendiente de la línea de fusión es unas N veces el de las otras dos | T05 |
| strings/ch06_02.py:63 | (long description, Fig. 6.4) la de menor pendiente → la menos inclinada | N14 |
| src/ch07_05.tex:100-101 | Los especialistas en ciencia de los alimentos llaman a la actividad del agua de un alimento su actividad del agua …, que se mide → En ciencia de los alimentos, esta magnitud, medida en un alimento, se denomina actividad del agua …, y se mide | T06 |
| src/ch07_05_practice.tex:26 | confirmar los dos valores de cada ion → confirmar por separado cada uno de los dos coeficientes de actividad individuales | T07 |
| src/ch07_05_solutions.tex:47 | Muchos pares de valores de cada ion dan el mismo producto → Distintos pares $(\gamma_+,\gamma_-)$ dan el mismo producto | T07 |
| strings/ch07_02.py:79-80 | (alt text, Fig. 7.4) ambas quedan sobre la ley de Raoult salvo → ambas quedan por encima de las rectas de la ley de Raoult, salvo | N12 |
| src/ch08_03.tex:321-322 | la molalidad del Ag⁺ libre sobre cloruro de plata sólido → … libre en una solución en equilibrio con cloruro de plata sólido | L02 |
| src/ch08_03.tex:371-373 | (caption, Fig. 8.4) libre sobre el cloruro de plata → libre en equilibrio con el cloruro de plata sólido; Molalidad del Ag⁺ libre sobre AgCl sólido → La gráfica da la molalidad del Ag⁺ libre en una solución en equilibrio con AgCl sólido (the rest of this caption: CAP) | L02, CAP |
| strings/ch08_03.py:86 | (long description, Fig. 8.4) libre sobre cloruro de plata sólido → libre en equilibrio con cloruro de plata sólido (same phrase as L02; the alt text, line 72, kept: at its length limit) | L02 |
| src/ch09_03.tex:7 | una barandilla que se oxida → una baranda que se oxida | REG |
| src/ch10_02.tex:267 | es proporcional dos veces a la concentración de A, una vez por cada una de las dos moléculas que se encuentran → es proporcional al cuadrado de la concentración de A, porque intervienen dos moléculas de A | L03 |
| src/ch10_04.tex:129-130 | que pertenece a la velocidad de una reacción y no a los estados de sus dos extremos → asociada a la cinética de la reacción y no a la diferencia entre los estados inicial y final | L04 |
| src/ch11_01.tex:255 | Ejemplo: Frecuencia de colisión entre átomos de flúor y metano → Factor preexponencial de colisión para el flúor y el metano | L18 |
| src/ch12_01.tex:469 | las tres se propagan con la misma velocidad, ⅓λ⟨v⟩ → los tres procesos tienen el mismo coeficiente efectivo de difusión, ⅓λ⟨v⟩ | T10 |
| src/ch12_02.tex:321 | se difunde a la mitad de velocidad → tiene un coeficiente de difusión igual a la mitad | T10 |
| src/ch12_02_solutions.tex:4 | (P12.10) se difunde a la mitad de velocidad → tiene un coeficiente de difusión igual a la mitad | T10 |

Not in Chapters 0–13: T08 (21.1 solutions), T09 (27.1), L06–L16 (Ch. 15–25), L17 (back matter), the Hund line (18.4).
L05 is not in the review. No S item and no other N item touched.

## Calque pass (CQ, item 4)

Grep-led over `src/ch00_*`–`ch13_*` and `strings/ch00_*`–`ch13_*` for pagar, costar/cuesta, merecer, ganar, perder,
comprar, quedarse con, más arriba, consigo mismo, debe empezar, precio, sobrevivir and about 80 further idiom markers
(about 600 hits read in context). Kept as natural Spanish: *costar energía* for breaking bonds or making surface,
*cuesta abajo/arriba*, *gana/ganan* for which effect prevails, *ganar/perder entropía o calor*, *poner precio*, *el
precio de esa diferencia*, *gana terreno*, *más arriba* in graph descriptions, *la otra mitad de la historia*.

| File:line | Old → new |
| --- | --- |
| src/ch01_01.tex:219 | muestran dónde debe empezar la temperatura → muestran dónde está el cero de la temperatura |
| src/ch01_02.tex:316 | la velocidad cuadrática media queda aún más arriba → … es aún mayor |
| src/ch02_02.tex:254 | muestran por qué gana el camino reversible → … por qué el camino reversible da más trabajo |
| src/ch02_02.tex:276 | cuánto más cuesta una compresión de un solo paso → cuánto trabajo más requiere una compresión … |
| src/ch02_03.tex:138 | el calor aportado … paga tanto el aumento de U como el espacio adicional → … cubre tanto el aumento de U como el trabajo de hacer sitio al volumen adicional |
| src/ch02_04.tex:254-255 | el gas paga su trabajo con su energía interna → el gas realiza su trabajo a costa de su energía interna |
| src/ch04_03.tex:44 | esa compresión cuesta trabajo → esa compresión requiere trabajo ("cuesta trabajo" also means "is hard") |
| src/ch04_03.tex:455 | cuesta poco trabajo → requiere poco trabajo (same idiom) |
| src/ch04_03.tex:461 | cuesta cada vez más trabajo → requiere cada vez más trabajo (same idiom) |
| src/ch05_03.tex:239 | El resultado merece solo dos cifras significativas → … admite solo … |
| src/ch05_03_practice.tex:53 | cuántas cifras significativas merece la presión → … admite la presión |
| src/ch06_02.tex:106 | repite el patrón una transición más arriba → … en la transición siguiente, a mayor temperatura |
| src/ch06_03_solutions.tex:100 | parecía mejor de lo que merecía → parecía mejor de lo que era en realidad |
| src/ch07_03.tex:267 | El punto de congelación medido … queda algo más arriba → … es algo más alto |
| src/ch07_04_solutions.tex:103 | El eutéctico medido está N K más arriba → … está N K por encima |
| src/ch08_02.tex:355 | muestra lo que le cuesta la temperatura a una reacción exotérmica → muestra lo que pierde una reacción exotérmica al subir la temperatura |
| src/ch08_02.tex:407-408 | la temperatura compra velocidad a costa de K, y la presión recupera … parte de ese costo → la temperatura aporta velocidad a costa de K, y la presión recupera … parte de lo perdido |
| src/ch08_04.tex:390 | parte del rendimiento que cuesta la temperatura → parte del rendimiento que se pierde a esa temperatura |
| src/ch10_01.tex:431 | el tiempo que sobrevive el metano en el aire → el tiempo que permanece el metano en el aire |
| src/ch10_03.tex:520 | el precio de la precisión es el número de pasos, que una computadora paga con facilidad → la precisión se obtiene a cambio de más pasos, algo que una computadora realiza con facilidad |
| src/ch11_01.tex:494 | un punto de silla que no cuesta energía libre → un punto de silla con energía libre de activación nula |
| src/ch11_01.tex:556 | un punto de silla que no cuesta entropía → un punto de silla con entropía de activación nula |
| src/ch11_02.tex:478 | muestra lo que esto cuesta en las propias constantes → muestra qué efecto tiene esto en las propias constantes |

## Caption pass (CAP, item 5)

Rules: finding sentence unchanged; details as short full sentences; semicolons only between full clauses; no
legend colons; sentences of about 25 words at most; every `\val`, `\SI`, `\ref`, symbol, number and label unchanged
(checked by script: identical multisets of `\val`, `\ref`, `\SI`, `\num`, math spans and digits per caption, and
identical first sentence). 141 captions in Chapters 0–13; 109 rewritten (lines in this table: the caption's
line in the edited file, within a line or two of 2.1). Short table descriptors that act as a
table title ("Valores a 298 K.", "Constantes críticas de ocho gases …") kept as they are. No caption strings in
`strings/ch00_*`–`ch13_*` (captions live in the .tex files). The S03 wording in the Fig. 7.12 finding sentence is left
for the English carry-over.

| File:line (caption start) | Change |
| --- | --- |
| src/ch00_01.tex:147 | semicolon → two sentences |
| src/ch00_01.tex:355 | 42-word sentence split |
| src/ch00_02.tex:231 | fragment → "La curva es …"; "(a) Eje lineal; …", "(b) Eje logarítmico decimal; …" → sentences |
| src/ch00_02.tex:402 | fragment → "La curva es la presión …" |
| src/ch00_03.tex:245 | fragment → sentences; legend in parentheses → "La línea continua … y la discontinua …"; semicolon → period |
| src/ch01_01.tex:168 | fragment "Demostración de … en un grabado …; los hemisferios …" → sentences |
| src/ch01_01.tex:235 | 49-word sentence split; semicolon → period |
| src/ch01_02.tex:243 | fragment → sentences; colon legend "sombreada para …, rayada para …" → sentence |
| src/ch01_02.tex:376 | semicolon → period |
| src/ch01_03.tex:47 | 54-word fragment → four sentences |
| src/ch01_03.tex:84 | fragment and "; esquema" → sentences |
| src/ch01_03.tex:294 | 43-word fragment → two sentences |
| src/ch01_04.tex:110 | colon/semicolon legend list → sentences |
| src/ch01_04.tex:199 | photo fragment → "La fotografía muestra a …" |
| src/ch01_04.tex:415 | 45-word fragment → sentences |
| src/ch02_01.tex:161 | semicolon → period; "Aparato de paletas …, en un grabado" → sentence |
| src/ch02_01.tex:202 | two long sentences with semicolons split |
| src/ch02_02.tex:119 | fragment → sentences; long last sentence split |
| src/ch02_03.tex:86 | fragment → sentences |
| src/ch02_03.tex:225 | fragment → sentences; parenthetical semicolon → separate sentence |
| src/ch02_04.tex:262 | fragment and "Curva continua, adiabática …; curva discontinua, isoterma …" → sentences |
| src/ch02_05.tex:280 | semicolon → period |
| src/ch03_01.tex:160 | 36-word fragment → sentences |
| src/ch03_02.tex:179 | semicolon → period |
| src/ch03_02.tex:262 | 48-word fragment → sentences |
| src/ch03_03.tex:229 | 43-word fragment → sentences; semicolon → period (plus L01) |
| src/ch03_03.tex:330 | table fragment → "La tabla da …" |
| src/ch04_01.tex:93 | semicolon → period |
| src/ch04_01.tex:185 | 49-word fragment → four sentences |
| src/ch04_02.tex:313 | fragment → sentences; long sentence split |
| src/ch04_02.tex:394 | "Círculos: …; cuadrados: …; triángulos: …; rombos: …" → sentences |
| src/ch04_03.tex:74 | two long sentences split |
| src/ch04_03.tex:128 | fragment → sentence; 51-word sentence split |
| src/ch04_03.tex:159 | "Curva continua: …; curva discontinua: …; curvas de trazo y punto: …" → sentence |
| src/ch04_04.tex:164 | (a), (b) fragments with semicolons → sentences |
| src/ch05_01.tex:317 | table fragment; semicolon → sentences |
| src/ch05_01.tex:362 | semicolon → period; "Calculado con …" → sentence |
| src/ch05_03.tex:147 | 35-word fragment → three sentences |
| src/ch05_04.tex:252 | 37-word fragment → two sentences |
| src/ch06_01.tex:65 | fragment and three-semicolon sentence → sentences |
| src/ch06_01.tex:210 | fragment and 30-word sentence → sentences |
| src/ch06_01.tex:404 | four long sentences split |
| src/ch06_02.tex:112 | 50-word fragment → sentences |
| src/ch06_02.tex:125 | fragments → sentences; semicolon → period |
| src/ch06_02.tex:298 | fragment → sentences; semicolon → period |
| src/ch06_03.tex:303 | (a) 56-word legend list with semicolons → sentences; (b) fragment → sentence |
| src/ch06_04.tex:192 | semicolons → periods |
| src/ch06_04.tex:352 | 45-word fragment and "Línea discontinua, …; línea de trazo y punto, …; …" → sentences |
| src/ch07_01.tex:132 | fragment with ": (a) etanol, línea continua; (b) agua, …" → sentences |
| src/ch07_02.tex:129 | fragment → sentences |
| src/ch07_02.tex:477 | fragment → sentences; long last sentence split |
| src/ch07_03.tex:293 | 51-word fragment with semicolon → sentences |
| src/ch07_03.tex:421 | fragment with semicolon → sentences |
| src/ch07_04.tex:63 | "Calculado …: línea continua, curva del líquido; línea discontinua, …" and (a), (b) fragments → sentences |
| src/ch07_04.tex:232 | "Puntos de ebullición medidos …: círculos …, el líquido; cuadrados …" → sentences |
| src/ch07_04.tex:318 | 54-word fragment with colon → sentences |
| src/ch07_04.tex:376 | colon/semicolon legend → sentences |
| src/ch07_05.tex:77 | 36-word fragment → sentences |
| src/ch07_05.tex:324 | 42-word fragment → sentences (finding sentence unchanged) |
| src/ch08_01.tex:92 | (a), (b) fragments with semicolons, "Calculado …; …" → sentences |
| src/ch08_02.tex:377 | 76-word fragment with semicolons → six sentences |
| src/ch08_03.tex:234 | fragment → sentences; semicolon → period |
| src/ch08_03.tex:371 | fragment → sentences, legend in parentheses → sentence (with L02) |
| src/ch08_04.tex:255 | 50-word fragment with colon/semicolon legend → sentences |
| src/ch08_04.tex:298 | table fragment with semicolon → sentences |
| src/ch09_02.tex:495 | fragment → sentences; semicolon → period |
| src/ch09_03.tex:164 | 73-word fragment with colon → sentences |
| src/ch09_03.tex:299 | 61-word fragment with colon → sentences ("picaduras" left for the 9.4 English carry-over) |
| src/ch09_03.tex:437 | semicolon → period |
| src/ch10_01.tex:95 | 45-word fragment → sentences |
| src/ch10_01.tex:272 | table fragment; semicolon → sentences |
| src/ch10_01.tex:379 | "Círculos y línea continua, …; cuadrados y línea discontinua, …" → sentences |
| src/ch10_02.tex:162 | 44-word fragment; "(a) Ejes lineales; …" → sentences |
| src/ch10_02.tex:483 | fragment with semicolon; long sentence split |
| src/ch10_03.tex:119 | 40-word fragment → sentences |
| src/ch10_03.tex:441 | 50-word table fragment → sentences |
| src/ch10_03.tex:482 | (a) fragment "…; eje vertical logarítmico", (b) colon → sentences |
| src/ch10_04.tex:116 | 53-word legend list with semicolons → sentences |
| src/ch10_04.tex:284 | fragment → "El esquema es el perfil …" |
| src/ch10_04.tex:434 | 58-word legend list with semicolons → sentences |
| src/ch10_05.tex:420 | 34-word fragment → sentences |
| src/ch11_01.tex:142 | fragment → sentences |
| src/ch11_01.tex:421 | (a), (b) fragments and semicolons → sentences |
| src/ch11_02.tex:74 | fragment; long sentence; "Alturas … a escala; …" → sentences |
| src/ch11_02.tex:187 | fragment with legend after semicolon → sentences |
| src/ch11_02.tex:453 | semicolons inside parameter parentheses → sentences, parentheses keep only K_M |
| src/ch11_03.tex:201 | fragments and colon in (b) → sentences |
| src/ch11_03.tex:310 | table fragment; semicolon → sentences |
| src/ch11_03.tex:354 | fragment; "(a) [B]=…; …", "(b) [B]=…: …" → sentences |
| src/ch11_03.tex:418 | colon fragment → sentences |
| src/ch11_03.tex:561 | "Receta: …" → "La receta lleva …" |
| src/ch12_01.tex:345 | 51-word fragment → sentences |
| src/ch12_01.tex:403 | 52-word fragment with semicolon → sentences |
| src/ch12_02.tex:164 | 38-word fragment → sentences |
| src/ch12_02.tex:493 | 69-word fragment with semicolons inside parentheses → sentences |
| src/ch13_01.tex:93 | "(a) Instantánea: …; …", "(b) Registro: …", "Calculado …" → sentences |
| src/ch13_01.tex:361 | 49-word fragment with semicolon → sentences |
| src/ch13_01.tex:413 | 37-word fragment with semicolon; "Calculado …" → sentences |
| src/ch13_01.tex:435 | 45-word fragment; 38-word list → sentences |
| src/ch13_02.tex:156 | 41-word fragment → sentences |
| src/ch13_02.tex:297 | 46-word fragment → sentences |
| src/ch13_02.tex:332 | 43-word fragment with semicolon; semicolon → period |
| src/ch13_03.tex:76 | fragment with semicolon; semicolon → period (finding sentence unchanged) |
| src/ch13_03.tex:230 | fragment with semicolon → sentences |
| src/ch13_03.tex:419 | fragment; colon list → sentences |
| src/ch13_04.tex:135 | 61-word sentence with semicolon split |
| src/ch13_04.tex:169 | two 37-word sentences split |
| src/ch13_04.tex:336 | 56-word fragment with semicolon; semicolon → period |
| src/ch13_04.tex:388 | fragment; "Línea continua, …: …", "Línea discontinua, …: …" → sentences |
