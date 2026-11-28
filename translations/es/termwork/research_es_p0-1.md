# Spanish names for the defined terms of Chapters 0-9: evidence from free sources (2026-11-22)

Task: for each term in `translations/de/termwork/terms_p0-1.md` (289 entries) find the Spanish form(s) that free, current university sources actually use, with regional variation (Spain vs Latin America). Nothing outside this file was touched. The decider applies a principle; this file supplies evidence only.

## Method and limits (read first)

- **es.wikipedia (WP).** About 390 candidate titles were checked with the MediaWiki API (`action=query&titles=...&redirects`) on 2026-11-22. "WP: X" = article exists under exactly that title (verified). "WP: A -> B" = A is a redirect to B, so B is the main title (verified). "no WP" = no article and no redirect under that title (verified for the candidate titles I tried only; a differently worded article could exist). I read the lead sentences of 20 articles (quoted at most briefly below).
- **Lecture notes.** I downloaded and counted 36 documents (PDFs) with a script (text extracted with pdftotext, accents stripped, lower-cased). Counts are written "N occ in M docs". Seventeen documents were downloaded from Spain, but one of them (UJI Tema 5) turned out to be in Catalan and is excluded from the Spanish word counts below (it inflates only "pila"; its counts were removed by hand), so sixteen Spanish-language documents are used, five from Argentina, nine from Mexico, four from Chile, one from Colombia (list in "Sources actually opened"). Counts are of strings, so a count inside a table of contents or an exercise counts too.
- **Caveats on the counts.** (1) The corpus is small and uneven. The Argentine set is dominated by one 308,000-word book (Capparelli, UNLP), so "AR" mostly means one author. The Spanish notes are mostly short topic files (slides, 2,000-12,000 words); they cover thermochemistry, solutions and equilibrium well, but kinetic theory, real gases, surfaces and electrochemistry hardly at all, so for Chapters 1, 6 and 9 there is almost no Spanish-from-Spain evidence here. (2) Two of the Spanish sets are engineering (UPM aerospace) or geology (UGR) courses, not chemistry; UGR alone gives 114 of the 117 Spanish occurrences of "energía de Gibbs". I therefore also give the number of documents. (3) A count of 0-1 is weak evidence of absence.
- **The one place I could not open:** the IUPAC Spanish "Green Book" summary (iupac.org PDF, 2022) returned HTTP 403 for WebFetch and a non-PDF for curl. Statements about what IUPAC's Spanish text says are therefore "from memory, not verified" unless taken from Wikipedia's wording. The official Spanish SI summary of the Centro Español de Metrología (CEM, 9th ed. 2019) did open and is cited as "CEM".
- **"mem"** in the evidence column = "from memory, not verified": no source opened for the usage claim. A WP check, if given, is still verified.
- Region codes: ES = Spain, LA = Latin America (AR Argentina, MX Mexico, CL Chile, CO Colombia). "all" = no regional difference visible in what I opened.
- Confidence: high = one form dominant in WP and in the notes I opened, or a standard name that needs no checking; medium = two or more forms in use, or thin evidence; low = no form found, suggestion from analogy only.

## Headline findings

1. **disolución vs solución (the biggest regional split).** Spain and the Bogotá notes say "disolución": ES 454 occ in 12 docs, CO 102 occ in 1 doc. Argentina and Mexico say "solución": AR 505 occ in 4 docs (469 of them Capparelli), MX 10 occ in 3 docs, CL 5 in 3 docs; "solución" occurs only 2 times in all 17 Spanish documents. es.wikipedia's main title is "Disolución" ("Solución (química)" redirects to it; lead: "Una disolución o solución es..."). So "ideal solution", "buffer solution", "ideal-dilute solution" will differ by region.
2. **Gibbs energy.** Three forms coexist and the split is not cleanly regional. "energía libre de Gibbs" appears in 19 of the 36 documents, in every region (ES 6 docs, AR 4, MX 5, CL 3, CO 1). "energía de Gibbs" (the IUPAC and WP main-title form) appears in 11 docs (ES 3, AR 4, MX 3, CL 1). "entalpía libre" appears only in Spain (3 docs: UNICAN, UPM, UV; 7 occ) and nowhere in LA. "función de Gibbs" 7 docs. WP: "Energía de Gibbs" is the title; its lead says "función de Gibbs (nombre recomendado por IUPAC frente a energía libre de Gibbs; también conocida como entalpía libre ...)". The UNAM Faculty of Chemistry's official Termodinámica programme names the topic "Energía de Helmholtz y de Gibbs".
3. **amount of substance.** "número de moles" (the form IUPAC and the SI texts reject) is the classroom form: 13 docs (ES 7, AR 3, MX 1, CL 1, CO 1), 92 occ. "cantidad de sustancia" (SI, CEM, WP) appears in only 5 docs (ES 3 incl. the UPM text, AR 1, MX 1; 20 occ, 16 of them in the two UPM chapters). "cantidad de materia" is a Mexican/Spanish variant of the SI term in a few documents (ES 3 docs), but the one Mexican hit I read was about flow of matter, not amount of substance, so I do not count it.
4. **first law / second law.** "primer/segundo principio" is the Spanish form (ES: 6 docs for "primer principio", 28 occ vs "primera ley" 3 docs, 4 occ). "primera/segunda ley" is Mexican and Chilean (MX 6 docs, 38 occ; CL 3 docs, 19 occ). Argentina uses both (Capparelli "principio" 45 occ, others "ley"). WP title is "Primer principio de la termodinámica" ("Primera ley..." redirects).
5. **surroundings.** "entorno" and "alrededores" are both used, even inside one university (EHU, UV). ES: entorno 6 docs (UV 12 occ), alrededores 6 docs (UV 25 occ); AR: entorno (Capparelli 145 occ); MX and CL: "alrededores" (MX 3 docs, 14 occ; CL 1 doc). WP "Sistema termodinámico" lead uses "entorno"; "Alrededores" has no article.
6. **heat reservoir.** Spain: "foco (térmico/caliente)" (WP: Foco térmico -> Foco calórico; mem for Spanish teaching use); Argentina and Chile: "reservorio"/"depósito"/"fuente de calor" (AR famaf, CL uchile 6 occ, CL udec "fuente" 48 occ). Counts are thin.
7. **efficiency.** "rendimiento" (AR 55 occ; WP "Rendimiento térmico", "Eficiencia térmica" redirects there) vs "eficiencia" (CL 115 occ in the UdeC notes, MX 23 occ).
8. **ideal gas.** "gas ideal" everywhere (ES 9 docs, AR 5, MX 5, CL 4: 432 occ). "gas perfecto" occurs only in Spain (3 docs, 10 occ: UGR, UPM x2). Matches the project rule (never "perfect gas").
9. **cell terms.** "pila" is the Argentine word (AR 262 occ in 2 docs, 258 of them Capparelli) and appears in Spanish notes only rarely (ES 2 docs, 5 occ: UPM, UV guide; the 19 further hits in the UJI file are Catalan and not counted); "celda" is used in Mexico and Argentina (MX 14 occ, AR 107 occ); WP title "Celda galvánica" ("Pila galvánica" redirects there), "Pila de combustible", "Celda de concentración", "Pila primaria" -> "Celda primaria".
10. **IUPAC/WP form vs classroom form, other places:** "avance de reacción" is the WP title (lead: "avance de la reacción o extensión de la reacción") but "grado de avance" is the classroom form in the notes I opened (ES 3 docs, 20 occ; AR 26; MX 3) against "avance de reacción" (ES 3 docs, 6 occ; AR 8; MX 14, all in a UNAM study guide); "grado de avance" has no WP article. "estado estándar" (ES 10 docs; AR 87 occ) is not used in my Mexican notes, which say "condiciones estándar" (MX 3 docs, 7 occ).

## Table of terms

Abbreviations in the evidence column: WP as defined above; counts "ES 6d/15" = 15 occurrences in 6 of the 16 Spanish-language documents (the 17th Spanish file, UJI, is Catalan and ignored) (AR 5 docs, MX 9, CL 4, CO 1 in total). Only counts that matter are given.

### Chapter 0

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| scientific notation | 0.01 | notación científica | all | WP: Notación científica. Alt "notación exponencial": mem | high |
| SI prefixes | 0.01 | prefijos del SI / prefijos del Sistema Internacional | all | WP: Prefijos del Sistema Internacional. CEM: "prefijos del SI" 1 occ | high |
| defining constants | 0.01 | constantes definitorias | ES (official); LA not checked | CEM (official Spanish SI text): "constantes definitorias" 3 occ. no WP for the term | medium |
| mole | 0.01 | mol (m.) | all | WP: Mol; CEM | high |
| Avogadro constant | 0.01 | constante de Avogadro (norm); número de Avogadro (classroom) | all; classroom form AR, MX, CL | WP: Constante de Avogadro (Número de Avogadro -> it). CEM: constante 3 occ, número 1. Notes: "número de Avogadro" 23 AR (Capparelli), 3 MX, 4 CL; "constante de Avogadro" 1 AR | high |
| conversion factor | 0.01 | factor de conversión | all | WP: Factor de conversión. CEM 0 occ | high |
| exponential function | 0.02 | función exponencial | all | WP: Función exponencial | high |
| natural logarithm | 0.02 | logaritmo natural; logaritmo neperiano (ES usage, mem) | all / ES | WP: Logaritmo natural | high |
| derivative | 0.02 | derivada | all | WP: Derivada | high |
| power rule | 0.02 | regla de la potencia | all | WP: Regla de la potencia | high |
| product rule | 0.02 | regla del producto | all | WP: Regla del producto | high |
| chain rule | 0.02 | regla de la cadena | all | WP: Regla de la cadena | high |
| integral; definite integral | 0.02 | integral; integral definida | all | WP: Integral -> Integración, Integral definida -> Integración | high |
| partial derivative | 0.02 | derivada parcial | all | WP: Derivada parcial | high |
| semi-log plot | 0.02 | gráfica semilogarítmica; escala semilogarítmica | all | mem. WP: Escala logarítmica exists (not read for this term) | medium |
| order-of-magnitude estimate | 0.03 | estimación del orden de magnitud | all | mem; no WP | medium |
| geometric mean | 0.03 | media geométrica | all | WP: Media geométrica | high |
| Fermi problem | 0.03 | problema de Fermi | all | WP: Problema de Fermi (Estimación de Fermi -> it) | high |
| linear approximation | 0.03 | aproximación lineal; linealización | all | WP: Aproximación lineal and Linealización both exist (content not read; "Aplicación lineal" is the linear map, avoid) | medium |
| Taylor series | 0.03 | serie de Taylor | all | WP: Serie de Taylor | high |

### Chapter 1

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| equation of state | 1.01 | ecuación de estado | all | WP: Ecuación de estado. Notes: ES 4d/9, AR 3d/39, CL 28 | high |
| ideal gas law | 1.01 | ley de los gases ideales; ecuación de los gases ideales; ecuación de estado del gas ideal | all | WP: Ley de los gases ideales (Ecuación de los gases ideales -> it). Notes: "ley de los gases ideales" ES 4 occ, AR 1, CL 1; "ecuación de los gases ideales" ES 3, AR 3, MX 2, CL 1, CO 1 | medium |
| gas constant | 1.01 | constante de los gases ideales; constante molar de los gases | all | WP: Constante de los gases ideales (Constante universal... and Constante de los gases -> it). CEM: "constante molar de los gases" 1. Notes: "constante de los gases" ES 3, AR 4, CL 4 | high |
| molar volume | 1.01 | volumen molar | all | WP: Volumen molar. Notes: ES 3d/14, AR 52, CO 5 | high |
| ideal gas | 1.01 | gas ideal; (gas perfecto, Spain only) | all; "perfecto" ES | WP: Gas ideal (lead: "o gas perfecto"). Notes: gas ideal ES 9d/27, AR 204, MX 38, CL 150; gas perfecto ES 3d/10 only | high |
| pressure | 1.01 | presión | all | WP: Presión | high |
| hydrostatic pressure | 1.01 | presión hidrostática | all | mem. WP: Presión hidrostática -> Presión en un fluido | medium |
| thermal equilibrium | 1.01 | equilibrio térmico | all | WP: Equilibrio térmico | high |
| absolute zero | 1.01 | cero absoluto | all | WP: Cero absoluto | high |
| thermodynamic temperature | 1.01 | temperatura termodinámica; temperatura absoluta | all | CEM: "temperatura termodinámica" 4 occ. WP: Temperatura termodinámica -> Temperatura absoluta. Notes: "temperatura absoluta" ES 3, MX 7, CL 1; "termodinámica" ES 1, AR 2 | high |
| Celsius temperature | 1.01 | temperatura Celsius | all | CEM 3 occ. WP: Escala Celsius -> Grado Celsius | high |
| mole fraction | 1.01 | fracción molar; fracción mol (MX variant) | all; "fracción mol" MX | WP: Fracción molar. Notes: fracción molar ES 7d/48, AR 61, MX 4 (2 docs), CO 11; "fracción mol" MX 2d/5. CEM 1 occ. IUPAC-style "fracción de cantidad de sustancia": no WP (Fracción en cantidad de sustancia, Fracción de cantidad missing); mem otherwise | high |
| partial pressure | 1.01 | presión parcial | all | WP: Presión parcial. Notes ES 12, AR 16, CO 7 | high |
| Dalton's law | 1.01 | ley de Dalton; ley de las presiones parciales (mem) | all | WP: Ley de Dalton | high |
| kinetic model | 1.02 | teoría cinética de los gases; modelo cinético | all | WP: Teoría cinética de los gases. "modelo cinético": mem | medium |
| number density | 1.02 | densidad numérica | all | WP: Densidad numérica. Notes 0 occ | medium |
| root-mean-square speed | 1.02 | velocidad cuadrática media; raíz de la velocidad cuadrática media | all | WP: Velocidad cuadrática media -> Media cuadrática de la velocidad de un gas. Notes: AR 8, MX 3 (2 docs); "velocidad media cuadrática" 0 | medium |
| Maxwell-Boltzmann distribution | 1.02 | distribución de Maxwell-Boltzmann | all | WP: Distribución de Maxwell-Boltzmann | high |
| most probable speed | 1.02 | velocidad más probable | all | no WP; notes AR 4, MX 2 | medium |
| mean speed | 1.02 | velocidad media | all | mem | medium |
| collision cross-section | 1.02 | sección eficaz de colisión; sección transversal de colisión | unclear | WP: Sección eficaz (general scattering article). Notes: "sección eficaz" AR 5; "sección transversal" AR 13; both Capparelli/Unicen only | medium |
| collision frequency | 1.02 | frecuencia de colisión (de choques) | all | WP: Frecuencia de colisión. Notes: "frecuencia de colisión/choque" AR 16 (Capparelli) | high |
| mean free path | 1.02 | camino libre medio; recorrido libre medio | maybe ES vs LA (mem) | WP: Camino libre medio (Recorrido libre medio -> it). Notes: "camino libre medio" AR 25 (Capparelli), 0 elsewhere; "recorrido libre medio" 0, "trayectoria libre media" 0. Spain-vs-LA split not verifiable | medium |
| compression factor | 1.03 | factor de compresibilidad | all | WP: Factor de compresibilidad. Notes: AR 31, CL 42 (2 docs), MX 2; "factor de compresión" 0 | high |
| intermolecular forces | 1.03 | fuerzas intermoleculares | all | WP: Fuerza intermolecular (singular; plural redirects) | high |
| virial expansion | 1.03 | desarrollo del virial; ecuación del virial; ecuación virial; expansión virial | unclear | no WP (Ecuación del virial, Desarrollo del virial, Ecuación virial all missing). Notes: "virial" AR 120, CL 72, MX 15; exact forms ("ecuación virial", "desarrollo/expansión virial") AR 13, CL 24, MX 2. 0 in the Spanish documents | medium |
| virial coefficients | 1.03 | coeficientes del virial; coeficientes viriales | unclear | no WP (Coeficientes viriales missing); counts as above | medium |
| Boyle temperature | 1.03 | temperatura de Boyle | all | WP: Temperatura de Boyle. Notes AR 37 | high |
| van der Waals equation | 1.04 | ecuación de van der Waals | all | WP: Ecuación de Van der Waals | high |
| isotherms | 1.04 | isotermas | all | WP: Isoterma | high |
| critical point | 1.04 | punto crítico | all | WP: Punto crítico. Notes AR 27, CL 23, MX 2 | high |
| critical temperature | 1.04 | temperatura crítica | all | WP: Temperatura crítica | high |
| critical constants | 1.04 | constantes críticas | all | mem | medium |
| critical opalescence | 1.04 | opalescencia crítica | all | no WP (Opalescencia crítica missing; Opalescencia exists); notes: "opalescencia" 3 occ (UPM, Capparelli, Famaf) | medium |
| critical compression factor | 1.04 | factor de compresibilidad crítico | all | mem | medium |
| reduced variables | 1.04 | variables reducidas | all | notes: AR 7, CL 2; no WP | medium |
| principle of corresponding states | 1.04 | principio de los estados correspondientes; ley de los estados correspondientes | all | WP: Teorema de los estados correspondientes (exists; Principio/Ley de los estados correspondientes missing). Notes: "estados correspondientes" AR 27, CL 6 | medium |

### Chapter 2

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| system | 2.01 | sistema (termodinámico) | all | WP: Sistema termodinámico | high |
| surroundings | 2.01 | entorno; alrededores | split | WP: Sistema termodinámico uses "entorno"; Alrededores has no article; Calor lead uses "alrededores". Notes: entorno ES 6d/33, AR 3d/151, CL 2d/3, MX 1; alrededores ES 6d/40, AR 5, MX 3d/14, CL 4. See finding 5 | medium |
| boundary | 2.01 | frontera; pared (for a physical wall) | MX, CL: frontera | WP: no article for Frontera termodinámica. Notes: frontera ES 2d/3, MX 2d/13, CL 2d/24, AR 0; pared AR 48 | medium |
| open system | 2.01 | sistema abierto | all | WP: Sistema abierto | high |
| closed system | 2.01 | sistema cerrado | all | WP: Sistema cerrado | high |
| isolated system | 2.01 | sistema aislado | all | WP: Sistema aislado. Notes ES 11, AR 20, CL 5 (note ES/LA "cerrado/aislado" not confused) | high |
| diathermic | 2.01 | diatérmico (pared diatérmica) | all | WP: Pared diatérmica. Notes ES 4, AR 7 | high |
| adiabatic | 2.01 | adiabático (pared adiabática) | all | WP: Proceso adiabático (Pared adiabática missing); notes ES 8, AR 171, CL 59 | high |
| work | 2.01 | trabajo | all | WP: Trabajo (termodinámica), Trabajo (física); "Trabajo" alone leads to sociology (avoid as link) | high |
| heat | 2.01 | calor | all | WP: Calor | high |
| exothermic | 2.01 | exotérmico/a | all | WP: Reacción exotérmica. Notes ES 27 | high |
| endothermic | 2.01 | endotérmico/a | all | WP: Reacción endotérmica. Notes ES 26 | high |
| internal energy | 2.01 | energía interna | all | WP: Energía interna. Notes ES 51, AR 159, MX 39 | high |
| state function | 2.01 | función de estado | all | WP: Función de estado. Notes ES 9d/36, AR 40, CL 15 | high |
| first law of thermodynamics | 2.01 | primer principio de la termodinámica; primera ley de la termodinámica | ES: principio; MX, CL: ley; AR: both | WP: Primer principio de la termodinámica (Primera ley -> it). See finding 4 | high |
| external pressure | 2.02 | presión externa; presión exterior | all | mem | medium |
| reversible change | 2.02 | proceso reversible; cambio reversible | all | WP: Proceso reversible. Notes: "reversible" ES 44, AR 237, CL 127 | high |
| irreversible change | 2.02 | proceso irreversible | all | no WP (Proceso irreversible missing); notes: "irreversible" ES 47, AR 140 | high |
| heat capacity | 2.03 | capacidad calorífica | all | WP: Capacidad calorífica. Notes ES 5d/26, AR 66, MX 7, CL 9 | high |
| heat capacity at constant volume | 2.03 | capacidad calorífica a volumen constante | all | mem | high |
| molar heat capacity | 2.03 | capacidad calorífica molar | all | mem | high |
| enthalpy | 2.03 | entalpía | all | WP: Entalpía | high |
| heat capacity at constant pressure | 2.03 | capacidad calorífica a presión constante | all | mem | high |
| adiabatic process | 2.04 | proceso adiabático | all | WP: Proceso adiabático | high |
| heat-capacity ratio | 2.04 | cociente de capacidades caloríficas; coeficiente adiabático; índice adiabático | unclear | WP: Coeficiente adiabático -> Coeficiente de dilatación adiabática. Notes: "coeficiente adiabático" 1 (MX); other forms 0. "cociente/razón/relación de capacidades caloríficas" 0 as exact strings | low |
| adiabat | 2.04 | (curva) adiabática; adiabata | all | WP: Adiabática -> Proceso adiabático. "adiabata": mem | medium |
| internal pressure | 2.05 | presión interna | all | no WP. Notes: AR 68 (Capparelli), ES 2, CL 3 | medium |
| total differential | 2.05 | diferencial total | all | WP: Diferencial total. Notes: CL 7, MX 4 | high |
| exact differential | 2.05 | diferencial exacta | all | WP: Diferencial exacta -> Ecuación diferencial exacta. Notes CL 3, AR 1 | high |
| inexact differentials | 2.05 | diferencial inexacta | all | no WP. Notes CL 1 | medium |
| expansion coefficient | 2.05 | coeficiente de dilatación (térmica); coeficiente de expansión | unclear | WP: Coeficiente de dilatación. Notes: dilatación AR 5 (Capparelli 10), MX 6 (1 doc), CL 1; expansión AR 5 | medium |
| isothermal compressibility | 2.05 | compresibilidad isotérmica | all | no WP (Compresibilidad isotérmica, isoterma missing). Notes: isotérmica AR 4, MX 5, CL 1 | medium |
| cyclic rule | 2.05 | regla cíclica; relación cíclica; regla del triple producto | unclear | mem; not searched | low |
| throttling | 2.05 | estrangulamiento; expansión Joule-Thomson; laminación | unclear | WP: Estrangulamiento exists (not read). mem for "laminación" | medium |
| Joule-Thomson coefficient | 2.05 | coeficiente de Joule-Thomson | all | notes: "Joule-Thomson" AR 30, MX 6, CL 13 | high |
| Joule-Thomson effect | 2.05 | efecto Joule-Thomson | all | WP: Efecto Joule-Thomson | high |
| inversion temperature | 2.05 | temperatura de inversión | all | no WP; mem | medium |

### Chapter 3

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| standard state | 3.01 | estado estándar; (condiciones estándar; estado normal) | ES, AR: estado estándar; MX: condiciones | WP: Estado estándar (química); lead names IUPAC. Notes: estado estándar ES 10d/44, AR 87 (Capparelli); MX 0; "condiciones estándar" ES 7d/35, MX 3d/7; "estado normal" 3 occ (EHU, Capparelli) | high |
| standard pressure | 3.01 | presión estándar | all | WP: Presión estándar -> Estado estándar (química) | high |
| enthalpy of transition | 3.01 | entalpía de transición | all | no WP; mem | medium |
| enthalpy of vaporization | 3.01 | entalpía de vaporización; calor de vaporización | AR, CL: both | WP: Entalpía de vaporización; Calor de vaporización -> Calor latente. Notes: entalpía AR 33, CL 6; calor MX 1, CL 11, AR 1 | high |
| enthalpy of fusion | 3.01 | entalpía de fusión; calor de fusión | all | WP: Entalpía de fusión. Notes entalpía AR 5; calor AR 1, MX 1, CL 3 | high |
| enthalpy of sublimation | 3.01 | entalpía de sublimación | all | no WP; mem | medium |
| thermochemical equation | 3.01 | ecuación termoquímica | all | no WP; notes 0 | medium |
| standard enthalpy of combustion | 3.01 | entalpía estándar de combustión; calor de combustión | all | no WP (Entalpía de combustión missing); mem | medium |
| stoichiometric number | 3.01 | número estequiométrico; coeficiente estequiométrico | ES, LA: "coeficiente" | no WP for "número"; WP: Coeficiente estequiométrico -> Estequiometría. Notes: "coeficiente estequiométrico" ES 4d/17, AR 20, MX 2; "número estequiométrico" AR 1 (Capparelli) | medium |
| extent of reaction | 3.01 | avance de reacción; grado de avance; extensión de reacción | split | WP: Avance de la reacción ("avance ... o extensión de la reacción"; ξ; Théophile de Donder); Grado de avance no WP. Notes: grado de avance ES 3d/20, AR 26, MX 3; avance de reacción ES 3d/6, AR 8, MX 14; extensión AR 1; coordenada de reacción ES 1, AR 9. Finding 10 | medium |
| reaction enthalpy | 3.01 | entalpía de reacción; calor de reacción | ES: both; AR: entalpía | WP: Entalpía de reacción missing; WP: Entalpía estándar de reacción. Notes: entalpía de reacción ES 8d/48, AR 26, MX 6; calor de reacción ES 6d/24, AR 2 | high |
| standard reaction enthalpy | 3.01 | entalpía estándar de reacción | all | WP: Entalpía estándar de reacción | high |
| Hess's law | 3.01 | ley de Hess | all | WP: Ley de Hess. ES 23 occ | high |
| standard enthalpy of formation | 3.02 | entalpía estándar de formación; calor de formación | all | WP: Entalpía de formación (Calor de formación -> it). Notes: entalpía ES 8d/36, AR 18, MX 3; calor ES 2, AR 1, MX 1 | high |
| reference state | 3.02 | estado de referencia | all | no WP. Notes AR 65 (Capparelli 62), ES 3, MX 1, CL 1 | medium |
| bond dissociation enthalpy | 3.02 | entalpía de disociación de enlace | all | WP: Energía de disociación de enlace. mem | medium |
| enthalpy of atomization | 3.02 | entalpía de atomización | all | no WP; mem | medium |
| mean bond enthalpy | 3.02 | entalpía media de enlace; energía media de enlace | all | WP: Entalpía de enlace missing. Notes: "energía de enlace" ES 1, AR 3 | medium |
| calorimeter | 3.03 | calorímetro | all | WP: Calorímetro. Notes ES 28, AR 66 | high |
| calorimeter heat capacity | 3.03 | capacidad calorífica del calorímetro | all | mem | medium |
| bomb calorimeter | 3.03 | calorímetro de bomba; bomba calorimétrica | all | WP: Bomba calorimétrica -> Calorímetro. Notes AR 6, ES 1 | high |
| differential scanning calorimetry | 3.03 | calorimetría diferencial de barrido (DSC; CDB) | all | WP: Calorimetría diferencial de barrido | high |
| Kirchhoff's law | 3.03 | ley de Kirchhoff | all | WP: "Ley de Kirchhoff" redirects to the radiation law (wrong topic; do not link). Notes (thermochemistry sense): ES 4, AR 15 | high |
| reaction heat capacity | 3.03 | capacidad calorífica de reacción | all | mem | medium |

### Chapter 4

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| spontaneous change | 4.01 | proceso espontáneo; cambio espontáneo | all | WP: Proceso espontáneo? (not checked); WP: Espontaneidad exists. Notes: proceso espontáneo ES 5d/15, AR 7, CO 2; cambio espontáneo 3 occ | high |
| microstate | 4.01 | microestado | all | WP: Microestado -> Macroestado y microestado. Notes AR 14 | high |
| macrostate | 4.01 | macroestado | all | WP: Macroestado -> same. AR 38 | high |
| entropy | 4.01 | entropía | all | WP: Entropía | high |
| second law of thermodynamics | 4.01 | segundo principio; segunda ley | ES: principio; MX, CL: ley | WP: Segundo principio de la termodinámica (Segunda ley -> it). Notes: principio ES 16 (1 more AR 34), ley ES 8, AR 19, MX 33, CL 22 | high |
| entropy of transition | 4.02 | entropía de transición | all | mem | medium |
| entropy of fusion | 4.02 | entropía de fusión | all | WP: Entropía de fusión | high |
| entropy of vaporization | 4.02 | entropía de vaporización | all | no WP; mem | medium |
| Trouton's rule | 4.02 | regla de Trouton | all | WP: Regla de Trouton. AR 10 | high |
| heat engine | 4.03 | máquina térmica | all | WP: Máquina térmica. Notes AR 13, MX 5, CL 4 | high |
| heat reservoir | 4.03 | foco térmico; reservorio térmico; depósito térmico; fuente de calor | split (see finding 6) | WP: Foco térmico -> Foco calórico; Reservorio térmico, Depósito térmico, Fuente de calor missing. Notes: reservorio AR 2d/12, CL 6; "fuente (de calor)" AR 36, CL 48; foco ES 1, AR 2, CL 1 | low |
| efficiency | 4.03 | rendimiento; eficiencia | split (finding 7) | WP: Rendimiento térmico (Eficiencia térmica -> it). Notes: rendimiento AR 55, ES 8, MX 4; eficiencia CL 115, MX 23, AR 7 | medium |
| Carnot cycle | 4.03 | ciclo de Carnot | all | WP: Ciclo de Carnot | high |
| refrigerator | 4.03 | refrigerador; máquina frigorífica | all | WP: Refrigerador. Notes MX 14, CL 18; frigorífica AR 8 | high |
| heat pump | 4.03 | bomba de calor | all | WP: Bomba de calor | high |
| coefficient of performance | 4.03 | coeficiente de rendimiento; coeficiente de desempeño; coeficiente de operación; COP | unclear | WP: COP exists; the long forms missing. Notes: "COP" CL 50, MX 3; long forms MX 2, CL 3 | medium |
| Kelvin statement | 4.03 | enunciado de Kelvin(-Planck) | all | notes: "enunciado de Kelvin/Clausius" AR 18 (Capparelli) | high |
| Clausius statement | 4.03 | enunciado de Clausius | all | as above | high |
| Clausius inequality | 4.03 | desigualdad de Clausius | all | WP: Desigualdad de Clausius missing (Teorema de Clausius exists). Notes: ES 2, AR 9, MX 1 | medium |
| third law of thermodynamics | 4.04 | tercer principio; tercera ley | ES, AR: principio; MX: ley | WP: Tercer principio de la termodinámica (Tercera ley -> it). Notes: principio ES 2d/2, AR 22; ley AR 6, MX 5, CL 1 | high |
| perfect crystal | 4.04 | cristal perfecto | all | no WP; notes 0 | medium |
| absolute entropy | 4.04 | entropía absoluta | all | no WP; notes ES 2, AR 3, CL 1 | medium |
| Debye T^3 law | 4.04 | ley T^3 de Debye; ley cúbica de Debye | all | WP: Modelo de Debye (exists; the law has no title). mem | medium |
| standard molar entropies | 4.04 | entropías molares estándar | all | mem | medium |
| residual entropy | 4.04 | entropía residual | all | no WP; notes AR 3, MX 1 | medium |
| standard reaction entropy | 4.04 | entropía estándar de reacción | all | mem | medium |

### Chapter 5

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| Helmholtz energy | 5.01 | energía de Helmholtz; energía libre de Helmholtz; función de Helmholtz | all | WP: Energía de Helmholtz (Energía libre de Helmholtz -> it; lead lists "función de Helmholtz, energía libre de Helmholtz o función trabajo"). Notes (docs): "energía (libre) de Helmholtz" ES 1, AR 5, MX 5, CL 2; "función de Helmholtz" AR 2 | high |
| Legendre transform | 5.01 | transformada de Legendre | all | WP: Transformada de Legendre. Notes CL 95 | high |
| maximum work | 5.01 | trabajo máximo | all | no WP; notes AR 7, MX 4 | high |
| Gibbs energy | 5.01 | energía de Gibbs; energía libre de Gibbs; entalpía libre (ES only); función de Gibbs | see finding 2 | WP: Energía de Gibbs (Energía libre de Gibbs -> it; Entalpía libre -> it). Counts by documents: libre de Gibbs 19, de Gibbs 11, función 7, entalpía libre 3 (ES only) | medium |
| non-expansion work | 5.01 | trabajo de no expansión; trabajo útil; trabajo adicional | unclear | notes: "no expansión" or "útil/adicional/extra" AR 13, MX 3, CL 12 (not separated by form); no WP | medium |
| standard reaction Gibbs energy | 5.01 | energía de Gibbs estándar de reacción (entalpía libre estándar de reacción in ES) | follows Gibbs | mem; "entalpía libre de reacción" UPM 2 occ, UNICAN 3 | medium |
| standard Gibbs energy of formation | 5.01 | energía de Gibbs estándar de formación | follows Gibbs | mem | medium |
| fundamental equation | 5.02 | ecuación fundamental de la termodinámica | all | no WP; mem | medium |
| natural variables | 5.02 | variables naturales | all | no WP; notes AR 4, CL 1 | medium |
| Maxwell relations | 5.02 | relaciones de Maxwell | all | WP: Relaciones de Maxwell. AR 12 | high |
| thermodynamic equation of state | 5.02 | ecuación de estado termodinámica | all | mem | medium |
| standard molar Gibbs energy | 5.03 | energía de Gibbs molar estándar | follows Gibbs | mem | medium |
| Gibbs-Helmholtz equation | 5.03 | ecuación de Gibbs-Helmholtz | all | WP: Ecuación de Gibbs-Helmholtz | high |
| chemical potential | 5.04 | potencial químico | all | WP: Potencial químico. Notes ES 5d/37, AR 170, CL 15, CO 24 | high |
| fugacity | 5.04 | fugacidad | all | WP: Fugacidad. Notes ES 5d/38, AR 86, MX 57, CL 10 | high |
| fugacity coefficient | 5.04 | coeficiente de fugacidad | all | WP: Coeficiente de fugacidad -> Fugacidad. Notes MX 10, ES 3, AR 4 | high |

### Chapter 6

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| phase | 6.01 | fase | all | WP: Fase (materia) | high |
| polymorphs | 6.01 | polimorfos; formas polimórficas | all | WP: Polimorfismo (ciencia de materiales). mem for "polimorfos" | medium |
| phase transition | 6.01 | transición de fase; cambio de fase | all | WP: Transición de fase. Notes: transición ES 2d/3, AR 9; cambio de fase ES 1, AR 36, MX 4, CL 3, CO 4 | high |
| sublimation | 6.01 | sublimación | all | WP: Sublimación | high |
| phase diagram | 6.01 | diagrama de fases | all | WP: Diagrama de fase (singular; plural -> it). Notes plural AR 33, CO 18 | high |
| phase boundary | 6.01 | curva de equilibrio de fases; línea de equilibrio | all | mem; no WP | low |
| vapor pressure | 6.01 | presión de vapor | all | WP: Presión de vapor. Notes ES 13, AR 134, CL 19, CO 13 | high |
| boiling point | 6.01 | punto de ebullición; temperatura de ebullición | ES: punto; AR, CO: both | WP: Punto de ebullición. Notes: punto ES 13, AR 3, MX 1, CL 5, CO 7; temperatura AR 48 (Capparelli), CO 8, CL 3 | high |
| normal boiling point | 6.01 | punto de ebullición normal | all | no WP; mem | medium |
| standard boiling point | 6.01 | punto de ebullición estándar | all | mem | medium |
| melting point | 6.01 | punto de fusión | all | WP: Punto de fusión | high |
| triple point | 6.01 | punto triple | all | WP: Punto triple. Notes AR 50 | high |
| supercritical fluid | 6.01 | fluido supercrítico | all | WP: Fluido supercrítico | high |
| metastable | 6.02 | metaestable | all | WP: Metaestabilidad. Notes AR 38, CL 4, ES 2 | high |
| Clapeyron equation | 6.03 | ecuación de Clapeyron | all | WP: Ecuación de Clapeyron -> Ecuación de Clausius-Clapeyron (WP does not separate the two). Notes: "Clapeyron" AR 34, CL 12, MX 10 | medium |
| first-order transition | 6.03 | transición de primer orden; transición de fase de primer orden | all | no WP | medium |
| second-order transition | 6.03 | transición de segundo orden | all | no WP | medium |
| continuous transitions | 6.03 | transiciones continuas | all | mem; no WP | low |
| Clausius-Clapeyron equation | 6.03 | ecuación de Clausius-Clapeyron | all | WP: Ecuación de Clausius-Clapeyron | high |
| sublimation pressure | 6.03 | presión de sublimación | all | mem | medium |
| surface tension | 6.04 | tensión superficial | all | WP: Tensión superficial. Notes AR 9, MX 2 | high |
| Laplace equation | 6.04 | ecuación de Young-Laplace; ecuación de Laplace | all | WP: Ecuación de Laplace exists (not checked whether it is the capillary one or the PDE); Ecuación/Ley de Young-Laplace missing | low |
| Laplace pressure | 6.04 | presión de Laplace | all | no WP; mem | medium |
| capillary rise | 6.04 | ascenso capilar; ascensión capilar | all | WP: Capilaridad. Exact strings 0 in notes | medium |
| capillary depression | 6.04 | depresión capilar | all | mem | medium |
| contact angle | 6.04 | ángulo de contacto | all | WP: Ángulo de contacto | high |
| Kelvin equation | 6.04 | ecuación de Kelvin | all | WP: Ecuación de Kelvin | high |
| supersaturated | 6.04 | sobresaturado; sobresaturación | all | WP: Sobresaturación. Notes AR 17, MX 9, CL 21, ES 1 | high |
| nucleation | 6.04 | nucleación | all | WP: Nucleación. Notes CL 10, AR 2 | high |
| critical radius | 6.04 | radio crítico | all | WP: Radio crítico (exists; content not read) | medium |
| heterogeneous nucleation | 6.04 | nucleación heterogénea | all | mem | medium |
| homogeneous nucleation | 6.04 | nucleación homogénea | all | mem | medium |

### Chapter 7

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| partial molar volume | 7.01 | volumen molar parcial | all | no WP. Notes AR 16, CO 2 | high |
| partial molar quantity | 7.01 | magnitud molar parcial; propiedad molar parcial; cantidad molar parcial | split | no WP. Notes: magnitud AR 1 (the IUPAC-Spanish style: mem); propiedad AR 12, CL 1; cantidad CO 4 | medium |
| Gibbs-Duhem equation | 7.01 | ecuación de Gibbs-Duhem | all | WP: Ecuación de Gibbs-Duhem. AR 34, CL 35, CO 7 | high |
| Gibbs energy of mixing | 7.02 | energía de Gibbs de mezcla; energía libre de mezcla | follows Gibbs | no WP; mem | medium |
| entropy of mixing | 7.02 | entropía de mezcla | all | no WP; mem | medium |
| Raoult's law | 7.02 | ley de Raoult | all | WP: Ley de Raoult. ES 17, AR 91, CO 23 | high |
| ideal solution | 7.02 | disolución ideal; solución ideal | ES, CO: disolución; AR: solución | WP: Disolución ideal -> Mezcla ideal. Notes: disolución ideal ES 2d/8, CO 19; solución ideal AR 3d/60 | high |
| Henry's law | 7.02 | ley de Henry | all | WP: Ley de Henry | high |
| ideal-dilute solution | 7.02 | disolución ideal diluida; solución ideal diluida | as above | no WP; mem | medium |
| positive deviation | 7.02 | desviación positiva | all | mem | medium |
| negative deviation | 7.02 | desviación negativa | all | mem | medium |
| colligative properties | 7.03 | propiedades coligativas | all | WP: Propiedad coligativa (Propiedades coligativas -> it). Notes: ES 5d/38, AR 41, MX 7, CO 5 | high |
| boiling-point elevation | 7.03 | ascenso ebulloscópico; aumento ebulloscópico; elevación del punto de ebullición | split | WP: Aumento ebulloscópico (lead: "aumento o ascenso"; Ascenso ebulloscópico -> it). Notes: "ascenso ebulloscópico" 0 occ; "aumento" AR 10; "elevación del punto de ebullición" ES 3 (EHU) | medium |
| freezing-point depression | 7.03 | descenso crioscópico; descenso del punto de congelación; depresión del punto de fusión | all | WP: Descenso crioscópico (lead names "depresión del punto de fusión"). Notes: AR 25 (Capparelli); ES 3 docs 1 each (descenso o depresión de congelación) | high |
| molality | 7.03 | molalidad | all | WP: Molalidad. Notes ES 5d/7, AR 64 | high |
| ebullioscopic constant | 7.03 | constante ebulloscópica | all | no WP; notes CO 2 | medium |
| cryoscopic constant | 7.03 | constante crioscópica | all | no WP; notes AR 7, CO 2 | medium |
| semipermeable membrane | 7.03 | membrana semipermeable | all | WP: Membrana semipermeable | high |
| osmotic pressure | 7.03 | presión osmótica | all | WP: Presión osmótica. Notes ES 8, AR 43, CO 8 | high |
| isotonic | 7.03 | isotónico/a | all | WP: Tonicidad (biología) (Solución isotónica -> it). Notes ES 3 docs | high |
| reverse osmosis | 7.03 | ósmosis inversa | all | WP: Ósmosis inversa. Notes ES 3, AR 7 | high |
| dialysis | 7.03 | diálisis | all | WP: Diálisis | high |
| pressure-composition diagram | 7.04 | diagrama presión-composición | all | mem | medium |
| tie line | 7.04 | línea de reparto; línea de unión; recta de reparto | AR | notes: línea/recta de reparto/unión AR 9 (Famaf, Unicen); no WP; Spain not found | low |
| lever rule | 7.04 | regla de la palanca | all | WP: Regla de la palanca. Notes AR 21, MX 11, CO 6 | high |
| temperature-composition diagram | 7.04 | diagrama temperatura-composición | all | mem | medium |
| fractional distillation | 7.04 | destilación fraccionada | all | WP: Destilación fraccionada. ES 5, AR 8, CO 3 | high |
| theoretical plate | 7.04 | plato teórico; etapa teórica; placa teórica | unclear | WP: Placa teórica (Plato teórico -> it). Notes: 1 occ (CO) | medium |
| azeotrope | 7.04 | azeótropo | all | WP: Azeótropo. Notes ES 7, AR 11, MX 7 | high |
| partially miscible | 7.04 | parcialmente miscibles | all | WP: Miscibilidad. Notes: "miscib-" ES 4d/19, AR 36, MX 2, CO 4 | high |
| critical solution temperature | 7.04 | temperatura crítica de disolución (ES, CO) / de solución (AR) | follows disolución | no WP; mem | medium |
| liquidus | 7.04 | líquidus; curva liquidus | all | WP: Liquidus. Notes AR 43 (Unicen) | medium |
| eutectic | 7.04 | eutéctico/a | all | WP: Eutéctico. AR 71 | high |
| phase rule | 7.04 | regla de las fases (de Gibbs) | all | WP: Regla de las fases -> Regla de las fases de Gibbs. Notes: "regla de las fases" ES 0 exact, "regla de fases" ES 3 docs/6, AR 33, MX 8, CL 3 | high |
| component | 7.04 | componente | all | mem | high |
| degrees of freedom | 7.04 | grados de libertad; varianza | all | notes: grados de libertad AR 46, MX 2, CL 2; varianza AR 1, CL 1 | high |
| activity | 7.05 | actividad | all | WP: Actividad (química). Notes ES 19, AR 292, MX 22 | high |
| activity coefficient | 7.05 | coeficiente de actividad | all | WP: Coeficiente de actividad | high |
| water activity | 7.05 | actividad del agua; actividad acuosa | all | WP: Actividad del agua -> Actividad acuosa. AR 2 | high |
| hypothetical ideal-dilute solution | 7.05 | disolución ideal diluida hipotética | follows disolución | mem | low |
| mean activity coefficient | 7.05 | coeficiente de actividad medio; coeficiente de actividad iónico medio | all | mem | medium |
| ionic strength | 7.05 | fuerza iónica | all | WP: Fuerza iónica. AR 31 | high |
| ionic atmosphere | 7.05 | atmósfera iónica | all | WP: Atmósfera iónica. AR 24 | high |
| Debye-Hückel limiting law | 7.05 | ley límite de Debye-Hückel | all | WP: Teoría de Debye-Hückel (Ley límite... missing) | medium |

### Chapter 8

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| reaction Gibbs energy | 8.01 | energía de Gibbs de reacción; entalpía libre de reacción (ES) | follows Gibbs | no WP (Energía de Gibbs de reacción missing). Notes: "entalpía libre de reacción" 2 docs (UPM, UNICAN); mem | medium |
| reaction quotient | 8.01 | cociente de reacción | all (only ES counted) | WP: Cociente de reacción. Notes: ES 3d/8 (UNICAN, UPO, UV), 0 outside Spain; "coeficiente de reacción" 0 | high |
| equilibrium constant | 8.01 | constante de equilibrio | all | WP: Constante de equilibrio. ES 59, AR 68, MX 6 | high |
| heterogeneous equilibrium | 8.01 | equilibrio heterogéneo | all | no WP; mem | medium |
| Le Chatelier's principle | 8.02 | principio de Le Châtelier | all | WP: Principio de Le Châtelier. ES 9, AR 9 | high |
| acid ionization constant | 8.03 | constante de acidez; constante de disociación ácida; constante de ionización ácida | all | WP: Constante de acidez -> Constante de disociación ácida | high |
| pH | 8.03 | pH | all | WP: PH | high |
| ion product of water | 8.03 | producto iónico del agua; autoprotólisis | all | WP: Producto iónico del agua -> Autoionización del agua; Autoprotólisis exists | high |
| buffer | 8.03 | disolución reguladora; disolución amortiguadora; disolución tampón; solución buffer/amortiguadora | ES: disolución reguladora/tampón; LA: buffer, amortiguadora (mem) | WP: Tampón químico (Disolución/Solución tampón -> it; reguladora and amortiguadora missing). Notes: "buffer" AR 11 (Capparelli), "amortiguador" MX 1; others 0 | medium |
| Henderson-Hasselbalch equation | 8.03 | ecuación de Henderson-Hasselbalch | all | WP: Ecuación de Henderson-Hasselbalch | high |
| solubility product | 8.03 | producto de solubilidad | all | WP: Producto de solubilidad | high |
| salt effect | 8.03 | efecto salino | all | WP: Efecto salino | high |
| common-ion effect | 8.03 | efecto del ion común | all | WP: Efecto del ion común | high |
| biochemical standard state | 8.03 | estado estándar bioquímico | all | mem | medium |
| exergonic | 8.03 | exergónico/a | all | WP: Reacción exergónica | high |
| endergonic | 8.03 | endergónico/a | all | WP: Reacción endergónica | high |
| coupled reactions | 8.03 | reacciones acopladas | all | no WP; mem | medium |
| extent-of-reaction table | 8.04 | tabla de avance de la reacción; tabla de cantidades | all | no WP; notes 0; mem | low |
| simultaneous equilibria | 8.04 | equilibrios simultáneos | all | mem | medium |
| Haber-Bosch process | 8.04 | proceso Haber-Bosch; proceso de Haber | all | WP: Proceso de Haber (Proceso Haber-Bosch -> it) | high |
| recycle | 8.04 | reciclado; recirculación; recirculado | all | notes: "reciclo/reciclado" MX 4, CL 3; mem otherwise | medium |

### Chapter 9

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| electrochemical cell | 9.01 | celda electroquímica; pila electroquímica | LA: celda; pila also AR (ES: mem) | WP: Celda electroquímica. Finding 9 | high |
| anode | 9.01 | ánodo | all | WP: Ánodo. AR 41 | high |
| cathode | 9.01 | cátodo | all | WP: Cátodo | high |
| salt bridge | 9.01 | puente salino | all | WP: Puente salino. AR 15 | high |
| galvanic cell | 9.01 | celda galvánica; pila galvánica; celda voltaica | LA: celda; ES: pila (mem) | WP: Celda galvánica (Pila galvánica -> it; lead: "o celda voltaica"). Notes: AR 1, MX 3 | high |
| electrolytic cell | 9.01 | celda electrolítica; cuba electrolítica | all | WP: Celda electrolítica -> Célula electrolítica. Notes: celda AR 4, MX 1; cuba MX 1 | medium |
| electrolysis | 9.01 | electrólisis | all | WP: Electrólisis | high |
| cell diagram | 9.01 | diagrama de celda; notación de la pila | unclear | mem; no WP | low |
| cell potential | 9.01 | potencial de celda; fuerza electromotriz (fem) | all | WP: Fuerza electromotriz; "Potencial de celda" missing. Notes: fem AR 11 (Capparelli), potencial de celda AR 1 | medium |
| Faraday constant | 9.01 | constante de Faraday | all | WP: Constante de Faraday | high |
| standard cell potential | 9.01 | potencial estándar de celda; fem estándar | all | mem | medium |
| standard hydrogen electrode | 9.02 | electrodo estándar de hidrógeno; electrodo normal de hidrógeno (ENH) | ES/LA both (mem) | WP: Electrodo estándar de hidrógeno (Electrodo normal de hidrógeno -> it). Notes: "normal" AR 2 (Capparelli 9 "electrodo de hidrógeno"), "estándar" 0 | high |
| standard electrode potential | 9.02 | potencial estándar de electrodo; potencial normal; potencial estándar de reducción | unclear | WP: Potencial estándar de reducción -> Potencial de reducción; Potencial de electrodo exists. Notes: "potencial estándar de reducción" 0 | medium |
| reference electrode | 9.02 | electrodo de referencia | all | WP: Electrodo de referencia | high |
| electrochemical series | 9.02 | serie electroquímica; serie de actividad | all | no WP (Serie electroquímica missing); notes 0 | medium |
| Nernst equation | 9.02 | ecuación de Nernst | all | WP: Ecuación de Nernst. AR 6 | high |
| glass electrode | 9.02 | electrodo de vidrio | all | WP: Electrodo de vidrio | high |
| ion-selective electrode | 9.02 | electrodo selectivo de iones; electrodo selectivo de ion | all | WP: Electrodo selectivo de iones | high |
| temperature coefficient | 9.02 | coeficiente de temperatura | all | mem | medium |
| capacity | 9.03 | capacidad (de la pila/celda) | all | mem | medium |
| primary cell | 9.03 | pila primaria; celda primaria | ES: pila | WP: Pila primaria -> Celda primaria | high |
| rechargeable cell | 9.03 | pila recargable; batería recargable; pila secundaria; acumulador | split (mem) | WP: Batería recargable (Acumulador eléctrico -> it) | medium |
| battery | 9.03 | batería; pila (set of cells) | split | WP: Batería (electricidad); Pila (electricidad) -> Pila eléctrica. Both exist, no single form | medium |
| fuel cell | 9.03 | pila de combustible; celda de combustible | ES: pila | WP: Pila de combustible | high |
| sacrificial anode | 9.03 | ánodo de sacrificio | all | WP: Ánodo de sacrificio | high |
| cathodic protection | 9.03 | protección catódica | all | WP: Protección catódica | high |
| concentration cell | 9.03 | celda de concentración; pila de concentración | LA: celda | WP: Celda de concentración (Pila de concentración -> it) | high |
| membrane potential | 9.03 | potencial de membrana | all | WP: Potencial de membrana | high |
| equilibrium potential | 9.03 | potencial de equilibrio | all | no WP; mem | medium |
| resting potential | 9.03 | potencial de reposo | all | WP: Potencial de reposo | high |
| action potential | 9.03 | potencial de acción | all | WP: Potencial de acción | high |

## Sources actually opened

Wikipedia: es.wikipedia.org API, title checks (about 390 titles, 2026-11-22; the first batch returned HTTP 429 and was repeated with a delay) and `prop=extracts` of the lead paragraphs of 20 articles.

PDFs and slide files downloaded and counted (code = file name used in the counts). Region and what each is:

- **Spain (16 Spanish-language documents, ~84,000 words, plus one Catalan file).** ehu = EHU OCW, Tema 7 Termoquímica (5.4k words); ehu_termoq = EHU OCW Tema 1 Termoquímica (2.8k); ehu_disol = EHU OCW Tema 6 Disoluciones y propiedades coligativas (3.1k); uc3m = UC3M OCW Tema 12 Termodinámica química (2.2k); uc3m_disol = UC3M OCW Tema 10 Disoluciones (1.7k); ugr = UGR Termodinámica de procesos minerales, Tema 5 (geology course, 11k); uji = Universitat Jaume I, Tema 5 Equilibri químic i electroquímic, in CATALAN, excluded from Spanish counts (5.4k); unican = Universidad de Cantabria OCW, Termo y equilibrio químico (2.9k); upo4 = Universidad Pablo de Olavide Tema 4 (3k); uv_t1, uv_t3, uv_t5 = Universitat de València Química General II, Temas 1, 3, 5 (10k, 7.8k, 8.1k); uv_termoq = UV Termoquímica (2.9k); uv_pou = UV T3 adicional (1.3k); uv_qf = UV Química Física I, teaching guide (2.2k); upm_c7, upm_c9 = UPM (ETSI Aeronáutica) Termodinámica, cap. 7 and 9, mixtures and chemical reactions (12k, 10k; engineering, not chemistry).
- **Argentina (5).** capparelli = Capparelli, Fisicoquímica básica, UNLP (book, 308k words); famaf = UNC FaMAF, Termodinámica y mecánica estadística (27.6k); unicen = UNICEN, Termodinámica de los diagramas de fase (31k); unlp_piro = UNLP Física general, potenciales termodinámicos (2.6k); uncuyo = UNCuyo, Fisicoquímica unit (4.6k).
- **Mexico (9).** unam_termo = UNAM FES Zaragoza, Termodinámica de procesos y operaciones unitarias (book, 69k; chemical engineering); unam_guia = UNAM Facultad de Química, study guide 1426 Termodinámica química (13k); unam_fq_gl = UNAM FQ, Energía libre y equilibrio (1.2k); unam_c19, unam_c20 = UNAM FQ class slides (0.9k, 0.3k); cuaut = UNAM Cuautitlán, Termodinámica (programme, 0.8k); unam_prog = UNAM FQ official programme 1212 Termodinámica (0.6k); tecnm = TecNM Tepic, Fisicoquímica I (programme, 2.5k); uaemex = UAEMex, equilibrio en sistemas termodinámicos (2.2k).
- **Chile (4).** udec_apuntes = Universidad de Concepción, Termodinámica de procesos químicos I (chem. eng., 82k); udec_fis = UdeC Física, open systems and Gibbs energy (23k); uchile_casassus = U. de Chile, Termodinámica (astronomy/physics, 9.8k); usach = USACH Termodinámica (programme, 1.6k).
- **Colombia (1).** uam_co = Universidad de América (Bogotá), Notas de clase de Fisicoquímica (6.3k; the same file also appeared under a second repository URL and was counted once).
- **Official SI text:** cem_si = Centro Español de Metrología, "Resumen conciso del SI" (9th ed., 2019), counts: constantes definitorias 3, constante de Avogadro 3, cantidad de sustancia 2, temperatura termodinámica 4, prefijos del SI 1.
- **Not opened (stated so):** IUPAC Spanish Green Book summary (403/not a PDF); RAE/Fundéu pages (searched, nothing found); the Spanish editions of commercial textbooks (not consulted, as instructed). Several Spanish OCW files were slide decks with little text and counted as short documents.
- Searches run: about 12 web searches (Spain OCW, UNAM/Mexico, Chile, Colombia, IUPAC Spanish edition, Fundéu).

Files and scripts are in the session scratchpad (not in the repository): the downloaded PDFs and text, `p01_count.py`, `p01_docs.py`, `p01_counts.txt`, `p01_docs_out.txt`.

## Questions for a native Spanish-speaking chemist (15)

1. "disolución" or "solución" as the book's default? The corpus splits Spain and Colombia (disolución) from Argentina, Mexico, Chile (solución). Would a Latin American reader accept "disolución" without finding it Iberian?
2. Gibbs energy: is "energía de Gibbs" (IUPAC, Wikipedia) understood as readily by students as "energía libre de Gibbs"? Is "entalpía libre" still taught in Spain?
3. Amount of substance: "cantidad de sustancia" vs "número de moles". Would the book be criticised for avoiding "número de moles" everywhere, as it does in English?
4. Surroundings: "entorno" or "alrededores"? Does either sound regional to you (Spain, Mexico, Argentina)?
5. First/second law: "primer principio" vs "primera ley". Would Mexican or Chilean readers find "principio" odd, and Spanish readers find "ley" odd?
6. Extent of reaction: "avance de reacción" vs "grado de avance" vs "extensión de reacción"; which does a typical physical chemistry course use?
7. Cells: "pila" vs "celda" for galvanic cell, fuel cell, primary cell, concentration cell. Which is natural for your country, and does "pila" also read as "battery"?
8. Heat reservoir: "foco térmico" vs "reservorio" vs "depósito" vs "fuente de calor".
9. Efficiency of a heat engine: "rendimiento" vs "eficiencia", and "coeficiente de rendimiento/desempeño/operación (COP)" for refrigerators and heat pumps.
10. Buffer: "disolución reguladora", "amortiguadora", "tampón", or "buffer"; which is used in physical chemistry teaching in your country?
11. Standard state: "estado estándar" vs "estado normal" vs "condiciones estándar", and "electrodo estándar/normal de hidrógeno".
12. Boiling-point elevation: "ascenso", "aumento", "elevación" ebulloscópico/del punto de ebullición, and "descenso crioscópico" vs "descenso del punto de congelación".
13. Real gases: "desarrollo del virial", "ecuación virial", "expansión virial"; "factor de compresibilidad" vs "factor de compresión"; "camino libre medio" vs "recorrido libre medio".
14. Cyclic rule, tie line, extent-of-reaction table: do these have a fixed Spanish name ("regla cíclica", "línea de reparto", "tabla de avance")? I found no source for them.
15. Is "mol" used as a masculine noun, and is "partícula(s)", "ion(es)" (no accent) the form you expect?
