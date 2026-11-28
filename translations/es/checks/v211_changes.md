# Spanish edition: English 2.1.1 changes carried over (v211_changes.md)

## Chapters 0–8 (ES-C1)

Translator ES-C1 (Opus 5.5, claude-opus-5-5), 2026-11-25. Brief `work/v211/carry_over.md`. Source: `git diff e070eff5
HEAD -- book/src book/compute`, reasons in `work/v211/changelog/T1.md` and the Chapter 4 and 7 rows of `F.md`; figure
strings from the translators' list in `work/v211/reports/F.md`. Only the changed passages were touched, in the wording
left by ES-A's 2.1.1 pass (committed in e62add3d; the Fig. 7.12 caption in its new sentence form). Line numbers are those
of the Spanish files before this set.

Counts (script, comments stripped) for every changed `.tex` file: `\val`, `\SI`, `\ref`/`\eqref`, `\label` and `\term`
equal the English, each changed by the same amount in both editions (here by 0), and the `\val` keys match as multisets.
`compute/run_es.py ch04_03 ch07_04` passes (every number of each English text used once by its template).

| file | English change (item) | Spanish old → new |
| --- | --- | --- |
| src/ch00_01.tex:209 | "leaves kcal² kJ⁻¹, which no energy carries" → "still a unit of energy but not the one we want" (N06) | “deja kcal² kJ⁻¹, una unidad que no tiene ninguna energía” → “deja kcal² kJ⁻¹, que sigue siendo una unidad de energía, pero no la que buscamos” |
| src/ch00_02.tex:181 | "any positive base a" → "a ≠ 1" (N15) | “en cualquier base positiva $a$” → “… $a\neq1$” |
| src/ch01_02.tex:232 | "shrinks the exponent" → "shrinks the magnitude of the exponent" (S01) | “reduce el exponente a cada velocidad” → “reduce el valor absoluto del exponente a cada velocidad” |
| src/ch01_02.tex:293 | "the exponent at the peak equals 1" → "−1" (S01) | “es igual a 1” → “es igual a $-1$” |
| src/ch01_02_solutions.tex:22 | P spd-area (a): the exponent is −Mv²/(2RT) = −… (S01) | `$Mv^2/(2RT)=\val{s12-e3-expo}$` → `$-Mv^2/(2RT)=-\val{s12-e3-expo}$` |
| src/ch01_02_solutions.tex:39–46 | P spd-exp: −Mv²/(2RT) equals −v²/v_mp²; exponents −4, −1, −1/4 (S01) | “el exponente $Mv^2/(2RT)$ es igual a $v^2/v_\mathrm{mp}^2$” → the same with the minus signs; “vale 4 … vale 1” → “vale $-4$ … vale $-1$”; “vale $\frac{1}{4}$” → “vale $-\frac{1}{4}$” |
| src/ch02_04.tex:61 | "depends on how fast the pressure falls" → "on how the pressure falls as the volume grows" (S02) | “depende de la rapidez con que baja la presión” → “depende de cómo baja la presión al aumentar el volumen” |
| src/ch03_03.tex:301–304 | two routes equated, 4 → 2 lines (p. 62 eq) | the English layout, with the Spanish labels productos, reactivos |
| src/ch05_03.tex:337–341 | the splitting sentence becomes two; "this enthalpy"; "Divided by T², the second part leaves …, whose integral is …" (p. 99 dense) | “Separamos esto … y la parte $…T$, que, dividida entre $T^2$, deja $…/T$ y, integrada, da $…$, por la regla …” → “Separamos esta entalpía … y la parte $…T$. Dividida entre $T^2$, esta segunda parte deja $…/T$, cuya integral es $…$ por la regla …” |
| src/ch05_03.tex:345–346 | integrated Gibbs–Helmholtz, 4 → 3 lines (p. 99 eq) | the English layout |
| src/ch06_02.tex:327–330 | tangent lines μB(l), μB(s), 4 → 2 lines (p. 114 eq) | the English layout |
| src/ch07_02.tex:304–305 | ln W: −N_B ln N_B moved up, 4 → 3 lines (p. 132 eq) | the English layout; the text's “primera … segunda … tercera” line now holds, as in English |
| src/ch07_05.tex:324–325 | Fig. 7.12 caption: "whose slope grows in magnitude with \|z₊z₋\|" (S03) | “cuya pendiente crece con $\|z_+z_-\|$” → “cuya pendiente crece en valor absoluto con $\|z_+z_-\|$” (ES-A's new caption form; alt text and long description unchanged, as in English) |
| strings/ch07_04.py:93–94 | s74-f2-long (Fig. 7.8): "Below the azeotropic ethanol mole fraction, the vapor squares lie to the right of the liquid circles; above it, to the left" (N13) | “Los cuadrados del vapor quedan a la derecha de los círculos del líquido por debajo del azeótropo y a la izquierda por encima de él” → “Por debajo de la fracción molar de etanol del azeótropo, los cuadrados del vapor quedan a la derecha de los círculos del líquido; por encima de ella, a la izquierda” |
| strings/ch04_03.py:16 (FIG) | Fig. 4.7: the one key "adiabat" → "adiabat, gas cools" (2 → 3) and "adiabat,\ngas warms" (4 → 1) | “adiabática” → “adiabática,\nel gas se enfría” (two lines, so that it stays inside the frame) and “adiabática,\nel gas\nse calienta” (three lines, moved dx 0.6, dy −0.75, 7 pt; clear of its curve, the arrow, the tick at 2 bar and the label 4; checked in `build/look/es_ch04_03_cycle.png`) |
| strings/ch04_03.py:43–45 | s43-flow-alt (Fig. 4.5): "…into work; a heat pump delivers as heat the work it receives plus outdoor heat" (N08) | “una central convierte en trabajo el #0 por ciento del calor que absorbe; una bomba de calor entrega su trabajo más calor exterior” → “una central convierte el #0 por ciento de su calor en trabajo; una bomba de calor entrega como calor el trabajo recibido más calor exterior” (159 characters; English 160) |
| strings/ch04_03.py:74–76 | s43-fig-cycle-long (Fig. 4.7): "… to state 3 (…) as the gas cools"; "… to state 1 as the gas warms" | “… hasta el estado #12 (#13 L, #14 bar).” → “… (#13 L, #14 bar) a medida que el gas se enfría.”; “… hasta el estado #19.” → “… hasta el estado #19 a medida que el gas se calienta.” |

Nothing to do: Figs. 7.6 and 7.9 (photos, shared files from `book/figures/thirdparty/`); the CSV of Fig. 4.7 (unchanged);
Chapter 8 (no English change). The two English displays left at their v2.1 layout (p. 53, p. 82) are unchanged in Spanish.

### Gates (2026-11-25, job names es_v211c1_*; evidence in `build/gate/es_v211c1_*/`, logs `build/es_v211c1_*_build.txt`, `_gate.txt`)

Three chapter-group jobs, one after the other (`build_es.ps1 -Chapters 0,1,2 -Job es_v211c1_0_1_2`, then `3,4,5`, then
`6,7`; Chapter 8 has no change), each followed by `gate_es.ps1` with the same arguments. English aux snapshot of
2026-11-24 11:25 (2010 labels; an English build was writing `book_print.aux`). Pages "before" are ES-A's 2.1.1 builds
of the same chapters (`es_v211a_0_1_2.pdf`, `es_v211a_3_4_5.pdf`, `es_v211a_6_7_8.pdf`), chapter bodies from the outline.

| Job | PDF/UA-2 | /Lang | axe (runs, violations) | reflow 320 px | numbers | labels | fallbacks | English left | gate | pages |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| es_v211c1_0_1_2 | PASS | es | 112, 0 | FAIL 0, OVERHANG 0 | 0 problems | 230, 0 differ | 0 | 0 | GATE PASSED | 0: 15 → 15, 1: 19 → 19, 2: 20 → 20 |
| es_v211c1_3_4_5 | PASS | es | 108, 0 | FAIL 0, OVERHANG 1 | 0 problems | 236, 0 differ | 0 | 0 | GATE PASSED | 3: 15 → 15, 4: 24 → 24, 5: 20 → 20 |
| es_v211c1_6_7 | PASS | es | 84, 0 | FAIL 0, OVERHANG 0 | 0 problems | 174, 0 differ | 0 | 0 | GATE PASSED | 6: 21 → 21, 7: 27 → 27 |

Spanish pass of the HTML: 0 problems in every job; 0 overfull boxes in every print log. The one overhang (Chx1.Sx3.EGx39,
an aligned equation 2 px wider than its paragraph, inside the viewport) is the same as in ES-A's
`es_v211a_3_4_5` gate, in a passage this set did not touch. `collisions_es.py`: no hit in a changed passage (the hits are
in tables, displayed equations, solutions and unchanged text).

## Chapters 9–13 (ES-C2)

Translator ES-C2 (Opus 5.5, claude-opus-5-5), 2026-11-25. Brief `work/v211/carry_over.md`. Source: `git diff e070eff5
HEAD -- book/src book/compute`, reasons in the Chapter 9–13 rows of `work/v211/changelog/T2.md`; the one figure string
(`s101-fig1-long`) from T2's "Translator strings" in `work/v211/reports/T2.md`. Only the changed passages were touched,
in the wording left by ES-A's 2.1.1 pass (the Fig. 9.4 caption in its new sentence form). Line numbers are those of the
Spanish files before this set. Counts (script) for every changed `.tex` file: `\val`, `\SI`, `\label`, `\ref`,
`\eqref`, `\term`, `\begin`, `\nonumber` and `\\` equal the English.

| file | English change (item) | Spanish old → new |
| --- | --- | --- |
| src/ch09_01_practice.tex:28–29 | P9.4: "if every electron reduces a copper ion" → "if all of the current reduces copper ions" (S04) | “si cada electrón reduce un ion cobre” → “si toda la corriente se emplea en reducir iones cobre” |
| src/ch09_02.tex:519–520 | ΔrH° display: “× 0.4149 V” joined to its line, 6 → 5 lines (Eq. p. 178) | the English layout |
| src/ch09_03.tex:288–289 | Fig. 9.4 alt text: "a chain of short grooves along grain boundaries after brief heating" | “picaduras separadas en los límites de grano tras un calentamiento breve” → “una cadena de ranuras cortas en los límites de grano tras un calentamiento breve” (*surcos* stays for the trenches) |
| src/ch09_03.tex:294 | Fig. 9.4 long description: "a chain of separate grooves" | “una cadena de pequeñas picaduras separadas” → “una cadena de ranuras separadas” |
| src/ch09_03.tex:304 | Fig. 9.4 caption: "separate short grooves along the boundaries in (a)" | “Las picaduras separadas a lo largo de los límites en (a)” → “Las ranuras cortas y separadas a lo largo de los límites en (a)” (ES-A's sentence form) |
| src/ch09_03_practice.tex:64–66 | R9 pump: "concentration gradient and the electrical force of the membrane potential … helped by that electrical force" (S05) | “en contra tanto de su cociente de concentraciones como del potencial de membrana … en contra de su cociente de concentraciones pero con la ayuda del potencial de membrana” → “en contra tanto de su gradiente de concentración como de la fuerza eléctrica del potencial de membrana … en contra de su gradiente de concentración pero con la ayuda de esa fuerza eléctrica” |
| src/ch10_01.tex:81–83 | "the slope is −X, smaller in absolute value by a factor of about" (S06) | “la pendiente ha bajado hasta …, menor en un factor de aproximadamente” → “la pendiente es …, cuyo valor absoluto es menor en un factor de aproximadamente” |
| strings/ch10_01.py:73, 75 | s101-fig1-long (Fig. 10.1): "smaller in absolute value by a factor of about" (S06) | English comment line updated; “menor en un factor de aproximadamente #17” → “cuyo valor absoluto es menor en un factor de aproximadamente #17” |
| src/ch10_05_solutions.tex:31–32 | P10.33(a): "The overall rate is the rate of step 2, which forms the product," (N01) | “La velocidad es la de la etapa lenta,” → “La velocidad global es la de la etapa 2, que forma el producto,” |
| src/ch11_01.tex:174 | Derivation 11.1: the exponent is $-E/(RT)$ (S07) | `$E/(RT)$` → `$-E/(RT)$` |
| src/ch11_01.tex:488–490 | "Its exponential has the shape of K …"; new sentence: an equilibrium constant with one degree of freedom, the motion along the reaction path, removed and turned into $k_\mathrm{B}T/h$ (Section 27.1) (Eyring 11.1) | “Tiene la forma de $K=…$” → “Su exponencial tiene la forma de $K=…$”; new: “Esta exponencial es una constante de equilibrio a la que se le ha quitado un grado de libertad del complejo activado, su movimiento a lo largo del camino de reacción, que se ha convertido en el factor $k_\mathrm{B}T/h$ (sección~\ref{sec-ch27-rates}).” |
| src/ch11_02.tex:122 | misconception box: "Their ratio k_f/k_r, proportional to K at a fixed standard state (Section 10.3)" (N02) | “Su cociente, $K=\kdir/\kinv$ (sección …), no cambia” → “Su cociente $\kdir/\kinv$, proporcional a $K$ para un estado estándar fijo (sección …), no cambia” |
| src/ch11_02.tex:130 | "…, proportional to K," (N02) | “que es $K$” → “que es proporcional a $K$” |
| src/ch11_02_solutions.tex:20–21 | P11.10(c): "The ratio k_f/k_r changes by a factor of 1, …, and neither does the equilibrium constant K, to which it is proportional at a fixed standard state." (N02) | “La constante de equilibrio $K=\kdir/\kinv$ cambia en un factor de 1, es decir, no cambia en absoluto.” → “El cociente $\kdir/\kinv$ cambia en un factor de 1, es decir, no cambia en absoluto, y tampoco cambia la constante de equilibrio $K$, a la que es proporcional para un estado estándar fijo.” |
| src/ch11_03.tex:293–294 | Eq. 11.14: Y update on one line, 6 → 5 lines | the English layout |
| src/ch12_02.tex:371–373 | "gives this total flow …, an amount of A per unit time, not per unit area like a flux." (S08) | “da este flujo hacia la esfera de contacto como …, una cantidad de A por unidad de tiempo.” → “da este flujo total hacia la esfera de contacto como …, una cantidad de A por unidad de tiempo, no por unidad de área como una densidad de flujo.” (12.1 calls the flux *flujo*, the term base's other name is *densidad de flujo*; “como un flujo” beside “flujo total” would not separate them) |
| src/ch12_02.tex:395 | "Multiplying the total flow into one B" (S08) | “el flujo hacia una molécula B” → “el flujo total hacia una molécula B” |
| src/ch13_01.tex:23–24 | "separates two consecutive points at the same stage" (S22) | “dos puntos cualesquiera que estén en la misma fase” → “dos puntos consecutivos que estén en la misma fase” |
| src/ch13_02.tex:85 | "because −λ⁻³/3 tends to −∞ at the lower limit λ=0, and the integral subtracts it" (S09) | “porque $-\lambda^{-3}/3$ crece sin límite cuando $\lambda$ tiende a cero” → “porque $-\lambda^{-3}/3$ tiende a $-\infty$ en el límite inferior $\lambda=0$, y la integral resta ese valor” |

Nothing to do: `registry/images.json` (no "pits" text, T2); Chapters 14–16 rows of T2 are ES-B's.

## Chapters 14–27 (ES-C3)

Translator ES-C3 (Opus 5.5, claude-opus-5-5), 2026-11-25. Brief `work/v211/carry_over.md`. Source: `git diff e070eff5
HEAD -- book/src book/compute`, reasons in the Chapter 14–16 rows of `work/v211/changelog/T2.md`, all of `T3.md` and
the Chapter 15 and 17 rows of `F.md`; figure strings from T3's "Strings for the translators" (`work/v211/reports/T3.md`)
and F's translators' list (`work/v211/reports/F.md`). Only the changed passages were touched, in the wording left by
ES-B's 2.1.1 pass (16.1 split sentence, Fig. 17.6 and 18.2 captions in ES-B's sentence form, 25.2 “la población del
estado a es despreciable”, 27.1 next to T09). Line numbers are those of the Spanish files before this set (HEAD
06f7acd8). Counts (script, comments stripped) for every changed `.tex` file: `\val`, `\SI`, `\ref`, `\eqref`,
`\label`, `\term`, `\begin`, `\notag`/`\nonumber`, `\\`, `\eqbreak` and `\caption` change by the same amount as in
English (`\val` +2 in 17.2, the new axis reaches), and the `\val` keys match as multisets (two older differences,
untouched: 14.4 has one `\term` fewer, 27.1 one `\eqbreak` more). `compute/run_es.py ch17_02 ch18_02 ch20_03
ch26_01 --look` passes.

| file | English change (item) | Spanish old → new |
| --- | --- | --- |
| src/ch14_01.tex:101 | "acts on a function instead of multiplying it" → "acts on a function and returns another function" (S10) | “que actúa sobre una función en lugar de multiplicarla” → “que actúa sobre una función y da otra función” (R43d: *da*, not *devuelve*) |
| src/ch14_04.tex:11–12 | baseball "has a smallest possible velocity spread of only" (S11) | “Una pelota de béisbol cuya posición se conoce … tiene una dispersión de velocidad de solo” → “Para una pelota de béisbol cuya posición se conoce …, la menor dispersión de velocidad posible es de solo” |
| src/ch14_04_practice.tex:15–16 | P14.26: "held in a pore 1.0 nm wide in a porous solid" (N09) | “en un poro de un sólido poroso de X nm de ancho” → “en un poro de un sólido poroso. El poro mide X nm de ancho, …” (the width now belongs to the pore without a *de … de* chain) |
| src/ch15_03.tex:289–290 | ψ₁ on one line, 4 → 3 lines (Eq. p. 298) | the English layout |
| src/ch15_03_solutions.tex:4–5 | P15.15: "the Gaussian wavefunction of Eq. 15.11, whose probability density \|ψ₀\|² does not change in time" (N04) | “la gaussiana de la ecuación …, una densidad de probabilidad que no cambia” → “la función de onda gaussiana de la ecuación …, cuya densidad de probabilidad $\lvert\psi_0\rvert^2$ no cambia” |
| src/ch16_01.tex:311 | misconception: "…pays no kinetic energy for it. Its sharp L_z=0 comes with…" (16.1 split) | ES-B's “ni tiene energía cinética, y su $L_z=0$ bien definido” → “ni tiene energía cinética. Su $L_z=0$ bien definido” |
| src/ch17_01.tex:105–106 | Eq. 17.2: the two terms of V_eff on one line, 4 → 3 lines (EQ) | the English layout |
| src/ch17_01.tex:331–332 | "Dividing the energy difference by hc gives the wavenumber ν̃=ν/c=1/λ" (S12) | “Al dividir entre $hc$, la frecuencia se convierte en el número de onda $\tilde{\nu}=1/\lambda$” → “Al dividir esa diferencia de energía entre $hc$, se obtiene el número de onda $\tilde{\nu}=\nu/c=1/\lambda$” |
| src/ch17_02.tex:486–488 | text at Fig. 17.6: six orbitals; "Of these, only 3p_z has a radial node, and its surface is cut open to show the inner lobes inside its nodal sphere. The l angular nodes … run through the gaps between the lobes; in 4f_xyz (l = 3), they are the planes xy, yz, and xz, which divide it into eight lobes of alternating sign." (17.6 item 2) | “… $3\mathrm{d}_{z^2}$ y $3\mathrm{d}_{xy}$; ninguno de ellos tiene nodos radiales, y los $l$ nodos angulares … pasan por los huecos entre sus lóbulos.” → “… 1s, $2\mathrm{p}_z$, $3\mathrm{p}_z$, $3\mathrm{d}_{z^2}$, $3\mathrm{d}_{xy}$ y $4\mathrm{f}_{xyz}$. De ellos, solo el $3\mathrm{p}_z$ tiene un nodo radial, y su superficie aparece abierta para mostrar los lóbulos internos dentro de su esfera nodal. Los $l$ nodos angulares … pasan por los huecos entre los lóbulos; en el $4\mathrm{f}_{xyz}$ ($l=3$) son los planos $xy$, $yz$ y $xz$, que lo dividen en ocho lóbulos de signo alterno.” |
| src/ch17_02.tex:508–514 | Fig. 17.6 caption: "…between them, and in 3p_z also by a radial node, the sphere between its inner and outer lobes"; six orbitals; "The quarter of the 3p_z surface that faces the viewer is cut away to show its inner lobes."; axes 1s, 2p, 3p, 3d, 4f (17.6 item 1) | in ES-B's sentence form: finding sentence + “, y en el $3\mathrm{p}_z$ también por un nodo radial, la esfera que separa sus lóbulos internos de los externos”; “Se muestran las superficies límite de los orbitales 1s, $2\mathrm{p}_z$, $3\mathrm{p}_z$, $3\mathrm{d}_{z^2}$, $3\mathrm{d}_{xy}$ y $4\mathrm{f}_{xyz}$ del hidrógeno.”; new “Se ha recortado la cuarta parte de la superficie del $3\mathrm{p}_z$ que mira hacia el observador, para mostrar sus lóbulos internos.”; “Los ejes llegan, desde el núcleo, a \val{…-1s}~$a_0$ para el 1s, \val{…-2p}~$a_0$ para el 2p, \val{…-3p}~$a_0$ para el 3p, \val{…-3d}~$a_0$ para el 3d y \val{…-4f}~$a_0$ para el 4f.” (each reach with its unit, so that the comma build prints no bare list “4,5, 15, 32”; orchestrator, 2026-11-25) |
| strings/ch17_02.py (FIG, CSV) | Fig. 17.6 panel title "3p$_z$, cut open"; CSV "3p z, inner lobe", "3p z, outer lobe" (17.6 item 1) | “3p$_z$, en corte”; “3p z, lóbulo interno”, “3p z, lóbulo externo” (“4f$_{xyz}$” and “4f xyz” have no English word; preview `build/look/es_ch17_02_orb3d.png`: the title fits) |
| strings/ch17_02.py (s172-f4-alt) | "Three-dimensional boundary surfaces of 1s, 2p z, 3p z (cut open), 3d z squared, 3d xy, and 4f xyz; gaps between lobes mark nodes." | “Superficies límite en el espacio de 1s, 2p z, 3p z (en corte), 3d z al cuadrado, 3d xy y 4f xyz; los huecos entre lóbulos marcan nodos.” |
| strings/ch17_02.py (s172-f4-long) | rewritten for six panels (17.6 item 1) | rewritten: “Seis paneles muestran …; Las distancias están en radios de Bohr. 1s: una esfera de radio #1. … 3p z, sin la cuarta parte delantera: en cada mitad, un pequeño lóbulo interno, que llega a #3, dentro de un lóbulo externo en forma de cuenco y de signo opuesto, que llega a #4, fuera de la esfera nodal de radio #5. … 4f xyz: ocho lóbulos dirigidos hacia los vértices de un cubo, que llegan a #10; su signo cambia al cruzar cada uno de los planos nodales xy, yz y xz.” (#0–#10, each once) |
| src/ch18_01_practice.tex:16 | P18.3: "The energy computed with the trial function x(L−x) lies … above" (N10) | “La función de prueba $x(L-x)$ queda” → “La energía calculada con la función de prueba $x(L-x)$ queda” |
| src/ch18_02.tex:28–30 | Eq. 18.6, 3 → 2 lines, \left( \right) → plain parentheses (EQ) | the English layout |
| src/ch18_02.tex:282, 285–286 | Fig. 18.2 caption: "Reducing the effective-charge parameter from 2"; "at $Z_\mathrm{eff}=2$" (N16) | ES-B's “Reducir la carga del orbital de …” → “Reducir el parámetro de carga efectiva de …”; “para una carga del orbital de \val{s182-Z}” → “para $Z_\mathrm{eff}=\val{s182-Z}$” |
| strings/ch18_02.py | Fig. 18.2 annotation "first order ($Z_\mathrm{eff}$ = 2)", x-axis "Effective-charge parameter, Z_eff", CSV header, s182-f1-alt, s182-f1-long (N16) | “primer orden\n($Z_\mathrm{eff}=#0$)”; “Parámetro de carga efectiva, $Z_\mathrm{eff}$” (preview `build/look/es_ch18_02_zeff.png`: fits); “Parámetro de carga efectiva Zeff”; alt “Energía variacional del helio en función del parámetro de carga efectiva: una curva con su mínimo cerca de #0, por encima de la energía medida.” (145 characters; “Gráfica de la” dropped, 159 → 145); long “el parámetro de carga efectiva, de #0 a #1”, “Un círculo vacío en el valor #12 del parámetro de carga efectiva marca …” (*carga nuclear efectiva*, term base 18.02, is the physical quantity; the variational parameter keeps *parámetro*) |
| src/ch18_02_practice.tex:21 | P18.13: "which fixes the effective charge of the model at 1" (S13) | “que mantiene la carga nuclear en 1” → “que fija en 1 la carga efectiva del modelo” |
| src/ch18_04.tex:370 | "so the lines used connect it with an excited level" (S14) | “las líneas que se usan terminan en él” → “las líneas que se usan lo conectan con un nivel excitado” |
| src/ch19_04.tex:83–84 | Math note: "The electron's contribution to the charge assigned to each atom is then its charge times the fraction found there" (N03) | “La carga de cada átomo es entonces un promedio ponderado, la carga del electrón por …” → “La contribución del electrón a la carga asignada a cada átomo es entonces la carga del electrón por …” (the noun repeated: *su carga* could point to the atom) |
| src/ch19_04.tex:213–215 | Table 19.4 note: "N⁻ is not a bound anion; the table lists only atoms that form stable anions" (N07) | “porque su ion negativo, $\mathrm{N^-}$, no es estable, de modo que el átomo no tiene afinidad electrónica que dar” → “porque $\mathrm{N^-}$ no es un anión ligado; la tabla incluye solo los átomos que forman aniones estables” |
| src/ch19_04.tex:249–250 | Δ for HF, 4 → 3 lines (EQ p. 370) | the English layout |
| strings/ch20_03.py:72–73, 82–84 | s203-fig1-long: "Round 1 lowers the total energy of helium below the value computed with the starting orbital, that of a lone electron with no repulsion, by 104 millihartrees" (N17) | “El ciclo #2 baja en #3 milihartrees la energía del orbital de partida, el de un electrón solo sin repulsión.” → “Tras el ciclo #2, la energía total del helio queda #3 milihartrees por debajo del valor calculado con el orbital de partida, el de un electrón solo sin repulsión.” (English comment updated) |
| src/ch22_02.tex:84–85 | Math note: "(the principal axes of inertia)" (S16) | “(los ejes principales, que fija un eje de simetría)” → “(los ejes principales de inercia)” |
| src/ch22_02.tex:298–301 | p. 420: one sentence → three (DP) | “Sacando el factor común … y desarrollando el cuadrado, …, donde …, de modo que la diferencia es $4(J+1)^3$ y las líneas …” → “Los dos términos tienen el factor común $(J+1)^2$, así que su diferencia es …. Al desarrollar el cuadrado se obtiene …. La diferencia es, por lo tanto, $4(J+1)^3$, y las líneas …” |
| src/ch23_03.tex:180 | "In the usual linear cavity, two mirrors" (S17) | “En todo láser” → “En la cavidad lineal habitual” |
| src/ch24_02.tex:228 | misconception: "Equivalent nuclei to which each nucleus outside the group couples equally" (S18) | “Los núcleos equivalentes que además se acoplan por igual con todos los demás núcleos” → “Los núcleos equivalentes con los que cada núcleo ajeno al grupo se acopla por igual” |
| src/ch24_02.tex:246–247 | definition: "each nucleus outside the group couples equally to all members of the group" (S18) | “cada uno se acopla por igual con todos los demás núcleos de la molécula” → “cada núcleo ajeno al grupo se acopla por igual con todos los miembros del grupo” |
| src/ch24_02.tex:280–281 | Example 24.2: "a methyl group without resolved coupling to other protons. Both candidates contain such a group and an ethyl group" (S19) | “cuyo carbono vecino no lleva protones. Los dos candidatos contienen estos dos grupos, así que” → “sin acoplamiento resuelto con otros protones. Los dos candidatos contienen un grupo así y un grupo etilo, de modo que” (*de modo que*: the sentence before already has *así que*) |
| src/ch24_02.tex:289 | "no coupling to the CH₂ protons, because" ("either" dropped; S19, flag C2) | “El singlete tampoco muestra” → “El singlete no muestra” |
| src/ch24_02_solutions.tex:59–60 | P24.10: "For magnetic equivalence, each nucleus outside the pair would have to couple equally to both of them." (S18) | “Los núcleos magnéticamente equivalentes tendrían que acoplarse por igual con todos los demás núcleos.” → “Para que hubiera equivalencia magnética, cada núcleo ajeno al par tendría que acoplarse por igual con los dos.” |
| src/ch24_03.tex:186 | (no English change; OS's decision on the Spanish title, relayed by the orchestrator, ChatGPT suggestion) | “Cómo se olvida un pulso” → “Olvidar un pulso” (also in `checks/ch24/titles.md`, `checks/titles_all.md`) |
| src/ch24_03.tex:255 | (as above) | example title “¿Con qué velocidad olvida un pulso la sustancia gris?” → “¿Con qué rapidez olvida la sustancia gris un pulso?” (OS chose *rapidez* in this everyday title) |
| src/ch25_01.tex:178–179 | ln W chain 5 → 4 lines, \left( \right) → plain parentheses (EQ p. 468) | the English layout |
| src/ch25_01.tex:184–187 | "of the first line … the second line … the third, … the fourth" (EQ p. 468) | “de las dos primeras líneas … la tercera … la cuarta … la quinta” → “de la primera línea … la segunda … la tercera … la cuarta” |
| src/ch25_01.tex:236 | "can have a maximum only where its partial derivative … is zero" (S20) | “es máxima donde” → “puede tener un máximo solo donde” (*solo* beside what it restricts) |
| src/ch25_02.tex:215–217 | Your turn: "the ground level X …, while the a level has … these two electronic levels" (LV, flag C1) | “estado fundamental X”, “el estado a tiene”, “estos dos estados electrónicos” → “nivel fundamental X”, “el nivel a tiene”, “estos dos niveles electrónicos” (“la curva … del estado a” and “está en el estado a” stay *estado*, as in English) |
| src/ch25_02.tex:235–236 | "because its ground level is not a single state. The level X ³Σg⁻" (LV) | “su estado fundamental no es un único estado. Su estado fundamental X” → “su nivel fundamental no es un único estado. El nivel X” |
| src/ch25_02.tex:241 | "The next level, a ¹Δg" (LV) | “El estado siguiente” → “El nivel siguiente” |
| src/ch25_02.tex:249 | "the a level has no share worth counting" (LV, flag C1) | ES-B's “la población del estado a es despreciable” → “la población del nivel a es despreciable” |
| src/ch25_03.tex:412–415 | x_para, q_para, q_ortho 5 → 3 lines, the × at the breaks dropped (EQ p. 478) | the English layout (subscripts *par*, *impar*, *orto* kept) |
| strings/ch26_01.py:46, 49 | s261-fig1-alt: "the peak near the mean" (N11) | “el máximo, en la media,” → “el máximo, cerca de la media,” (English comment updated) |
| src/ch26_02.tex:248–252 | Eq. 26.11 align → eqchain, \biggl[ \biggr] (EQ) | the English layout |
| src/ch27_01.tex:266–270 | Eq. 27.4, 7 → 5 lines (EQ) | the English layout |
| src/ch27_01.tex:334–337 | S21: "divides the ratio of partition functions in K‡ …. That ratio times k_BT/h is the pre-exponential factor A, while the Boltzmann factor stays apart. Because the two-atom formula gives the collision-theory A_coll term for term, the ratio A/A_coll counts this loss, and it is the steric factor P" | “divide $K^\ddagger$, …. Como la fórmula de dos átomos es, término a término, el $A_\mathrm{col}$ …, el cociente entre $K^\ddagger$ y esa fórmula es $A/A_\mathrm{col}$, el factor estérico $P$” → “divide el cociente de funciones de partición que contiene $K^\ddagger$, …. Ese cociente, multiplicado por $k_\mathrm{B}T/h$, es el factor preexponencial $A$, mientras que el factor de Boltzmann queda aparte. Como la fórmula de dos átomos da, término a término, el $A_\mathrm{col}$ …, el cociente $A/A_\mathrm{col}$ cuantifica esta pérdida y es el factor estérico $P$” (ES-B's T09 *frecuencia de salida* earlier in 27.1 untouched) |
| src/ch27_02.tex:74–77 | Δ‡S° align* → eqchain* (EQ p. 507) | the English layout |

Nothing to do: Fig. 15.5 (arrow positions only; the Spanish figure follows from the English script); F's two code rows of
Fig. 17.6 (surfaces, docstring); N16's code comment (`ch18_02.py`:247, no output); `s172-f4-ax-3p`, `-4f` are numbers
(the caption's `\val`). English changes carried: 56 of 56 rows (T2 Chapters 14–16: 6; T3: 40; F: 10). ES-C2's note
above ("Chapters 14–16 rows of T2 are ES-B's") is superseded: they are carried here.

The Fig. 17.6 caption gives each axis reach with its own unit (“a 4.5 $a_0$ para el 1s, 15 $a_0$ para el 2p, …”), so
that the comma build prints no bare list such as “4,5, 15, 32” (orchestrator, 2026-11-25). The two 24.3 titles are
OS's decision relayed by the orchestrator (ChatGPT suggestion), not an English change.

### Gates (2026-11-25, job names es_v211c3_*; evidence in `build/gate/es_v211c3_*/`, logs `build/es_v211c3_*_build.txt`, `_gate.txt`)

Five chapter-group jobs, one after the other (`build_es.ps1 -Chapters 14,15,16 -Job es_v211c3_14_15_16`, then
`17,18,19,20`, `22,23`, `24,25`, `26,27`; Chapter 21 has no change), each followed by `gate_es.ps1` with the same
arguments. Pages "before" are ES-B's 2.1.1 builds of the same chapters (`es_v211b_*.pdf`), chapter bodies from the
outline.

| Job | PDF/UA-2 | /Lang | axe (runs, violations) | reflow 320 px | numbers | labels | fallbacks | English left | gate | pages |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| es_v211c3_14_15_16 | PASS | es | 104, 0 | FAIL 0, OVERHANG 1 | 0 problems | 204, 0 differ | 0 | 0 | GATE PASSED | 14: 22 → 22, 15: 19 → 19, 16: 17 → 17 |
| es_v211c3_17_18_19_20 | PASS | es | 140, 0 | FAIL 0, OVERHANG 2 | 0 problems | 304, 0 differ | 0 | 0 | GATE PASSED | 17: 19 → 19, 18: 20 → 20, 19: 22 → 22, 20: 23 → 23 |
| es_v211c3_22_23 | PASS | es | 80, 0 | FAIL 0, OVERHANG 0 | 0 problems | 149, 0 differ | 0 | 0 | GATE PASSED | 22: 27 → 27, 23: 16 → 16 |
| es_v211c3_24_25 | PASS | es | 76, 0 | FAIL 0, OVERHANG 0 | 0 problems | 135, 0 differ | 0 | 0 | GATE PASSED | 24: 15 → 15, 25: 22 → 22 |
| es_v211c3_26_27 | PASS | es | 68, 0 | FAIL 0, OVERHANG 0 | 0 problems | 91, 0 differ | 0 | 0 | GATE PASSED | 26: 17 → 17, 27: 12 → 12 |

Spanish pass of the HTML: 0 problems in every job; 0 overfull boxes in every print log. The three overhangs (Ch14.Ex13,
Ch18.Ex11, Eq. 19.14) are the same as in ES-B's gates, in passages this set did not touch. `collisions_es.py`: no hit
in a changed passage. Chapter 22 (26 → 27 pages in ES-B's pass): the 27th page holds only the last two lines of
R22.14. The chapter was full to its last line in 2.1; ES-B's caption pass (full sentences in place of semicolon lists)
lengthened several captions. The first line shift is on p. 13, where the caption of Fig. 22.5 grew from four to five
lines; Table 22.4, Figs. 22.7–22.9 and Table 22.5 add to it, and the text runs about two lines later to the end.
Not a defect; the page parity of ES-B's group build is not the cause (this set's build starts Chapter 22 on page 1,
as the 2.1 build did, and shows the same page). The three-sentence version of the p. 420 passage (DP) did not add a page.
