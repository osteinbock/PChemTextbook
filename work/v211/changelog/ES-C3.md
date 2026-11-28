# ES-C3 changelog: English 2.1.1 carried into Spanish Chapters 14–27 (2026-11-25)

Brief: `work/v211/carry_over.md`. Paths under `translations/es/`; line numbers are those of the Spanish files before
this set (HEAD 06f7acd8, ES-B's 2.1.1 wording). Item IDs as in `work/v211/changelog/T2.md` (Chapter 14–16 rows),
`T3.md` and `F.md` (Chapter 15 and 17 rows). Details (English change, old → new):
`translations/es/checks/v211_changes.md`, section "Chapters 14–27 (ES-C3)".

| File:line | Old → new (short) | Item |
| --- | --- | --- |
| src/ch14_01.tex:101 | que actúa sobre una función en lugar de multiplicarla → que actúa sobre una función y da otra función | S10 |
| src/ch14_04.tex:11–12 | Una pelota … tiene una dispersión de velocidad de solo → Para una pelota …, la menor dispersión de velocidad posible es de solo | S11 |
| src/ch14_04_practice.tex:15–16 | en un poro de un sólido poroso de X nm de ancho → en un poro de un sólido poroso. El poro mide X nm de ancho | N09 |
| src/ch15_03.tex:289–290 | ψ₁ on one line, 4 → 3 lines (English layout) | Eq. p. 298 |
| src/ch15_03_solutions.tex:4–5 | la gaussiana …, una densidad de probabilidad que no cambia → la función de onda gaussiana …, cuya densidad de probabilidad $\lvert\psi_0\rvert^2$ no cambia | N04 |
| src/ch16_01.tex:311 | ni tiene energía cinética, y su L_z=0 → ni tiene energía cinética. Su L_z=0 (ES-B's wording, split) | 16.1 split |
| src/ch17_01.tex:105–106 | Eq. 17.2: the two terms of V_eff on one line, 4 → 3 lines (English layout) | EQ (Eq. 17.2) |
| src/ch17_01.tex:331–332 | Al dividir entre hc, la frecuencia se convierte en el número de onda ν̃=1/λ → Al dividir esa diferencia de energía entre hc, se obtiene el número de onda ν̃=ν/c=1/λ | S12 |
| src/ch17_02.tex:486–488 | 1s, 2p_z, 3d_z², 3d_xy; ninguno … tiene nodos radiales → six orbitals; De ellos, solo el 3p_z tiene un nodo radial, y su superficie aparece abierta …; en el 4f_xyz (l=3) son los planos xy, yz y xz, que lo dividen en ocho lóbulos de signo alterno | 17.6 (item 2) |
| src/ch17_02.tex:508–514 | Fig. 17.6 caption (ES-B's sentence form): radial node of 3p_z in the finding sentence; six orbitals; new sentence on the cut-away quarter; axes 1s, 2p, 3p, 3d, 4f (\val s172-f4-ax-3p, -4f added), each reach with its own $a_0$ (“a 4.5 $a_0$ para el 1s, 15 $a_0$ para el 2p, …”) so that the comma build prints no bare list “4,5, 15, 32” (orchestrator, 2026-11-25) | 17.6 (item 1) |
| strings/ch17_02.py:19 (FIG, after) | new: “3p$_z$, cut open” → “3p$_z$, en corte” (“4f$_{xyz}$” has no English word) | 17.6 (item 1) |
| strings/ch17_02.py:38 (CSV, after) | new: “3p z, inner lobe” → “3p z, lóbulo interno”; “3p z, outer lobe” → “3p z, lóbulo externo” | 17.6 (item 1) |
| strings/ch17_02.py:97–112 | s172-f4-alt and s172-f4-long rewritten for six panels (English comments updated) | 17.6 (item 1) |
| src/ch18_01_practice.tex:16 | La función de prueba x(L−x) queda → La energía calculada con la función de prueba x(L−x) queda | N10 |
| src/ch18_02.tex:28–30 | Eq. 18.6, 3 → 2 lines; \left( \right) → plain parentheses (English layout) | EQ (Eq. 18.6) |
| src/ch18_02.tex:282 | Fig. 18.2 caption: Reducir la carga del orbital → Reducir el parámetro de carga efectiva | N16 |
| src/ch18_02.tex:285–286 | Fig. 18.2 caption: para una carga del orbital de \val{s182-Z} → para $Z_\mathrm{eff}=\val{s182-Z}$ | N16 |
| strings/ch18_02.py:17–19 | FIG: “first order\n(orbital charge #0)” → key “first order\n($Z_\mathrm{eff}=#0$)”, “primer orden\n($Z_\mathrm{eff}=#0$)”; axis “Carga del orbital, $Z_\mathrm{eff}$” → “Parámetro de carga efectiva, $Z_\mathrm{eff}$” | N16 |
| strings/ch18_02.py:38 | CSV header: Carga del orbital Zeff → Parámetro de carga efectiva Zeff | N16 |
| strings/ch18_02.py:51–54 | s182-f1-alt: “Gráfica de … en función de la carga del orbital” → “Energía variacional del helio en función del parámetro de carga efectiva …” (145 characters; “Gráfica de la” dropped to stay under 150) | N16 |
| strings/ch18_02.py:59–70 | s182-f1-long: la carga del orbital → el parámetro de carga efectiva; “en una carga del orbital igual a #12” → “en el valor #12 del parámetro de carga efectiva” | N16 |
| src/ch18_02_practice.tex:21 | que mantiene la carga nuclear en 1 → que fija en 1 la carga efectiva del modelo | S13 |
| src/ch18_04.tex:370 | las líneas que se usan terminan en él → las líneas que se usan lo conectan con un nivel excitado | S14 |
| src/ch19_04.tex:83–84 | La carga de cada átomo es entonces un promedio ponderado, la carga del electrón por … → La contribución del electrón a la carga asignada a cada átomo es entonces la carga del electrón por … | N03 |
| src/ch19_04.tex:213–215 | Table 19.4 note: su ion negativo, N⁻, no es estable, de modo que el átomo no tiene afinidad electrónica que dar → N⁻ no es un anión ligado; la tabla incluye solo los átomos que forman aniones estables | N07 |
| src/ch19_04.tex:249–250 | Δ for HF, 4 → 3 lines (English layout) | EQ (p. 370) |
| strings/ch20_03.py:72–73, 82–84 | s203-fig1-long: El ciclo #2 baja en #3 milihartrees la energía del orbital de partida → Tras el ciclo #2, la energía total del helio queda #3 milihartrees por debajo del valor calculado con el orbital de partida (English comment updated) | N17 |
| src/ch22_02.tex:84–85 | (los ejes principales, que fija un eje de simetría) → (los ejes principales de inercia) | S16 |
| src/ch22_02.tex:298–301 | one sentence → three: Los dos términos tienen el factor común …, así que su diferencia es …. Al desarrollar el cuadrado se obtiene …. La diferencia es, por lo tanto, $4(J+1)^3$, y las líneas … | DP (p. 420) |
| src/ch23_03.tex:180 | En todo láser → En la cavidad lineal habitual | S17 |
| src/ch24_02.tex:228 | misconception: Los núcleos equivalentes que además se acoplan por igual con todos los demás núcleos → Los núcleos equivalentes con los que cada núcleo ajeno al grupo se acopla por igual | S18 |
| src/ch24_02.tex:246–247 | definition: cada uno se acopla por igual con todos los demás núcleos de la molécula → cada núcleo ajeno al grupo se acopla por igual con todos los miembros del grupo | S18 |
| src/ch24_02.tex:280–281 | Example 24.2: cuyo carbono vecino no lleva protones. Los dos candidatos contienen estos dos grupos, así que → sin acoplamiento resuelto con otros protones. Los dos candidatos contienen un grupo así y un grupo etilo, de modo que | S19 |
| src/ch24_02.tex:289 | El singlete tampoco muestra → El singlete no muestra | S19 (flag C2) |
| src/ch24_02_solutions.tex:59–60 | Los núcleos magnéticamente equivalentes tendrían que acoplarse por igual con todos los demás núcleos → Para que hubiera equivalencia magnética, cada núcleo ajeno al par tendría que acoplarse por igual con los dos | S18 |
| src/ch24_03.tex:186 | \subsection{Cómo se olvida un pulso} → \subsection{Olvidar un pulso} (also `checks/ch24/titles.md`:28, `checks/titles_all.md`:785) | OS (relayed), ChatGPT suggestion |
| src/ch24_03.tex:255 | example title ¿Con qué velocidad olvida un pulso la sustancia gris? → ¿Con qué rapidez olvida la sustancia gris un pulso? (OS chose *rapidez* for this everyday title; also `checks/ch24/titles.md`:29, `checks/titles_all.md`:786) | OS (relayed), ChatGPT suggestion |
| src/ch25_01.tex:178–179 | ln W chain, 5 → 4 lines; \left( \right) → plain parentheses (English layout) | EQ (p. 468) |
| src/ch25_01.tex:184–187 | de las dos primeras líneas … la tercera … la cuarta … la quinta → de la primera línea … la segunda … la tercera … la cuarta | EQ (p. 468) |
| src/ch25_01.tex:236 | una función de varias variables es máxima donde → puede tener un máximo solo donde | S20 |
| src/ch25_02.tex:215–217 | Your turn: estado fundamental X, el estado a tiene, estos dos estados electrónicos → nivel fundamental X, el nivel a tiene, estos dos niveles electrónicos (“la curva … del estado a” and “en el estado a” stay, as in English) | LV (flag C1) |
| src/ch25_02.tex:235–236 | su estado fundamental no es un único estado. Su estado fundamental X → su nivel fundamental no es un único estado. El nivel X | LV |
| src/ch25_02.tex:241 | El estado siguiente, a → El nivel siguiente, a | LV |
| src/ch25_02.tex:249 | la población del estado a es despreciable (ES-B's wording) → del nivel a | LV (flag C1) |
| src/ch25_03.tex:412–415 | x_para, q_para, q_orto 5 → 3 lines (English layout) | EQ (p. 478) |
| strings/ch26_01.py:46, 49 | s261-fig1-alt: el máximo, en la media → el máximo, cerca de la media (English comment updated) | N11 |
| src/ch26_02.tex:248–252 | Eq. 26.11 align → eqchain, \biggl[ \biggr] (English layout) | EQ (Eq. 26.11) |
| src/ch27_01.tex:266–270 | Eq. 27.4, 7 → 5 lines (English layout) | EQ (Eq. 27.4) |
| src/ch27_01.tex:334–337 | divide K‡ …; el cociente entre K‡ y esa fórmula es A/A_col, el factor estérico P → divide el cociente de funciones de partición que contiene K‡ …; Ese cociente, multiplicado por k_BT/h, es el factor preexponencial A, mientras que el factor de Boltzmann queda aparte; … el cociente A/A_col cuantifica esta pérdida y es el factor estérico P | S21 |
| src/ch27_02.tex:74–77 | Δ‡S° align* → eqchain* (English layout) | EQ (p. 507) |

English changes carried: 56 of 56 rows (T2 Chapters 14–16: 6; T3: 40; F Chapters 15 and 17: 10). Four rows need no
Spanish edit: F's two code rows of Fig. 17.6 (surfaces, docstring), Fig. 15.5 (arrow positions only, no string) and
N16's code comment in `ch18_02.py`:247 (no output); the new values `s172-f4-ax-3p`, `-4f` reach Spanish through the
caption's `\val`. The Spanish figures follow from the English scripts (`compute/run_es.py`, all four string modules
pass; previews `build/look/es_ch17_02_orb3d.png`, `es_ch18_02_zeff.png` checked: “3p$_z$, en corte” and the longer
axis title fit).

Gates (`translations/es/build/gate/es_v211c3_14_15_16`, `_17_18_19_20`, `_22_23`, `_24_25`, `_26_27`): all GATE PASSED;
pages per chapter unchanged (14: 22, 15: 19, 16: 17, 17: 19, 18: 20, 19: 22, 20: 23, 22: 27, 23: 16, 24: 15, 25: 22,
26: 17, 27: 12).
