# Research for Chapters 13–20: Spanish names (terms_p3.md)

Status: evidence draft for a native Spanish-speaking chemist. Date 2026-11-22. English by design; Spanish only for terms and short quotations.

## Method and how to read the evidence

**Evidence tags used in the table**

- **WP✓ Title** = a page with exactly this title exists on es.wikipedia.org. **WP→Title** = the candidate is a redirect to Title (so Wikipedia's own preferred name is Title). **WP✗** = no page and no redirect with that title. Every WP tag comes from the MediaWiki API (`action=query&titles=…&redirects`, 50 titles per request, run 2026-11-22, about 500 candidate titles in two rounds). None is from memory.
- **Counts** = occurrences in the extracted full text (pdftotext, accents stripped, lower-cased) of free university lecture material I downloaded in full. Codes:
  - **UAM** = A. Cedillo, *Curso de Química Cuántica*, UAM-Iztapalapa, **Mexico**, open book, about 93,000 words.
  - **UNLP** = A. L. Capparelli, *Tópicos de fisicoquímica*, Univ. Nacional de La Plata, **Argentina**, open book, about 137,000 words (first-year-level quantum chemistry and spectroscopy; some formulas lost in extraction).
  - **UNAM-g / UNAM-s** = UNAM Facultad de Química, **Mexico**: study guide for Química Cuántica I (2020, about 7,200 words) / J. Hernández Trujillo's review slides (about 5,700 words).
  - **UNCA** = V. Ferraresi Curotto, *Apunte de Química Computacional*, Univ. Nac. de Catamarca, **Argentina**, about 16,000 words.
  - **UA** = E. San Fabián, *Química Cuántica y Espectroscopía*, Univ. de Alicante, **Spain**: the table of contents (node1) plus 14 lecture pages, about 9,900 words in all. This is the only Spanish *chemistry* set I could download in full (see "Gaps").
  - **UCh** = *qm.pdf* (macul.ciencias.uchile.cl/~vmunoz/cursos/cuantica, about 104,000 words, author not checked), **Chile**, physics department course. **COR** = P. Cordero, *Mecánica Cuántica 2*, Univ. de Chile, about 46,000 words (physics).
  - **UV** = J. Marqués, *Física Cuántica*, Univ. de València, **Spain**, physics, only 6,700 words (weak).
  - **UAQ** = a Mexican engineering thesis on density-functional methods (43,000 words); not lecture notes, used only for computational terms and marked as such.
- "Counts" are rough: they count strings, not senses (for example "término" is also the ordinary word "term"). A count of 0–1 in one set is weak evidence of absence. Numbers are written in the order they matter, e.g. "UAM 52 / UNLP 15".
- **(memory)** = from memory, not verified by any source this session. Treat as plausible only. Confidence on a (memory) row never exceeds "medium".
- Wikipedia search totals (es.wikipedia full-text hit counts, API `list=search`, 2026-11-22) are given where they show a real split; they are rough (page counts, not occurrences).
- The brief says to supply evidence and not to decide. "Candidate" below means the form I would list first on the evidence; the decider may differ.

**Sources opened (what I counted)**

| Source | Region / type | Opened | What it showed |
| --- | --- | --- | --- |
| es.wikipedia API titles | all | 500 titles, 2 rounds | Which names exist; many compound terms have no page (see WP✗) |
| UAM Cedillo book (libroscbi.izt.uam.mx, catalog/download/37/80/509) | MX, chemistry | full text | "valor propio" 162, "función propia" 141, "operador hamiltoniano" 97, "partícula encerrada" 34; "autovalor" 0 |
| UNLP Capparelli (libros.unlp.edu.ar, download/840/830/2764-1) | AR, chemistry | full text | "autovalor" 18 / "autofunción" 24, "valor propio" 0; "rotor rígido" 26, "singlete" 26, "triplete" 30, "multiplicidad" 29, "estructura fina" 5 |
| UNAM guía QCI 2020 (amyd.quimica.unam.mx) | MX, chemistry | full text | "partícula en una caja" 6, "caja de potencial" 5, "valor esperado" 12, "principio variacional" 9, "función de prueba" 8 |
| UNAM Hernández Trujillo slides te_cuantica.pdf | MX, chemistry | full text | "caja de potencial" 2, "rotor" 59 |
| UNAM H.T. slides qci_potenciales_etunel, qci_variacional | MX | **page returned 404 (HTML)**; only the search summary seen | not counted; summary says "efecto túnel" and "método variacional" |
| UNCA Ferraresi (editorial.unca.edu.ar) | AR, computational chem. | full text | "conjunto de base" 68, "espín" 81, "Hartree-Fock" 25, "principio variacional" 10, "autovalor" 11 / "valor propio" 8 |
| Alicante, web.ua.es/es/cuantica/docencia/qce/teoria (node1 + 14 pages) | ES, chemistry | HTML pages | "valor propio" 12 / "función propia" 15 vs "autovalor" 5 / "autofunción" 2; "conjunto de base" 19; "principio de incertidumbre, de indeterminación, de Heisenberg" in the contents |
| UChile qm.pdf; Cordero MQ2 | CL, physics | full text | "autovalor" 133, "autoestado" 84, "conmutador" 44, "paquete de ondas" 37 (physics usage) |
| UV FisicaCuantica.pdf | ES, physics | full text | "cuerpo negro" 10, "efecto fotoeléctrico" 10, "frecuencia umbral" 6, "fotón" 22 |
| UAQ thesis (ri-ng.uaq.mx) | MX, engineering thesis | full text | "conjunto de base" 46, "funcional de la densidad" 10, "clúster" 31, "optimización de geometría" 4 |
| Universidad de Barcelona (EQCpani2007), UNLP chem. program pages, UAch program | ES / AR / MX | **failed or empty** (HTML error page, 1,100-word program) | not used |
| 6 web searches | | summaries only | located the sets above; no Colombian or Peruvian chemistry set turned up |

**Gaps (be honest about them).** Spain is thin: one chemistry set (Alicante, structured notes, only about 9,900 words of body text) plus one small physics set. Colombia, Peru and the rest of Latin America: nothing opened (the search tool returned no Colombian/Peruvian chemistry notes). Chile is represented only by physics notes (physics usage is not chemistry usage, for example "autovalor/autoestado"). OpenStax Física universitaria vol. 3 (Spanish, CC BY, used across Latin America) turned up in searches but I did not open it. All commercial Spanish textbooks are untouched by rule.

## Table

Column order: English | section | Spanish candidate(s) | region | evidence | confidence.
Terms of the first block (classical wave physics, math) are given compactly. Where the book needs a form that is not the candidate, the alternative is listed after "also".

### 13.01 Waves

| English | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| wavelength | 13.01 | longitud de onda | all | WP✓ Longitud de onda | high |
| amplitude | 13.01 | amplitud | all | WP→Amplitud (física) | high |
| period | 13.01 | período / periodo (also: período de oscilación) | all; RAE accepts both spellings | WP✓ Período (física); WP→Período de oscilación (from "Periodo (física)") | high |
| frequency | 13.01 | frecuencia | all | WP✓ Frecuencia | high |
| angular wavenumber | 13.01 | número de onda angular; also: vector de onda (magnitude k) | all | WP✓ Vector de onda; "número de onda angular" (memory, not verified; WP✓ Número de onda is the 1/λ quantity) | medium |
| angular frequency | 13.01 | frecuencia angular | all | WP→Velocidad angular (no own page, so no norm); UNLP 1, UCh 8 | high |
| traveling wave | 13.01 | onda viajera; also: onda progresiva | MX/AR: viajera; ES: progresiva (memory) | WP✗ both titles; not counted in the lecture sets | low |
| wavenumber | 13.01 | número de onda | all | WP✓ Número de onda; UNLP 6, UAQ 1, UV 1 | high |
| superposition | 13.01 | superposición; principio de superposición | all | WP✓ both; UNLP 18 | high |
| interference | 13.01 | interferencia (constructiva, destructiva) | all | WP✓ Interferencia; UNLP 9, UCh 11 | high |
| path difference | 13.01 | diferencia de camino; also: diferencia de trayecto | all | WP✗ both; (memory, not verified) | low |
| nodes | 13.01 | nodos | all | WP✓ Nodo (física); UCh 22, UNLP 16 | high |
| standing wave | 13.01 | onda estacionaria | all | WP✓ Onda estacionaria; UCh 3, COR 2 | high |
| electromagnetic spectrum | 13.01 | espectro electromagnético | all | WP✓ Espectro electromagnético; UNLP 7 | high |

### 13.02 Blackbody radiation and photons

| English | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| blackbody | 13.02 | cuerpo negro | all | WP✓ Cuerpo negro; UNLP 25, UCh 10, UV 10 | high |
| blackbody radiation | 13.02 | radiación del cuerpo negro; also: radiación de cuerpo negro | all | WP✓ Radiación de cuerpo negro (no article "del"); UNLP/UV use "del" (memory on exact wording) | high |
| equipartition of energy | 13.02 | equipartición de la energía; teorema de equipartición | all | WP✓ Teorema de equipartición; WP✗ Equipartición de la energía; UNLP "equipartición" 6 | high |
| Rayleigh–Jeans law | 13.02 | ley de Rayleigh-Jeans | all | WP✓ Ley de Rayleigh-Jeans; UCh 7, UNLP 4 | high |
| quantum | 13.02 | cuanto (pl. cuantos; also quantum, rare) | all | WP✓ Cuanto; UNLP 17, UV 16, UNCA 4 | high |
| quantization | 13.02 | cuantización | all; "cuantificación" is a different sense in RAE usage (memory) | WP✓ Cuantización; counts: cuantización UNLP 6 / UV 3 / UA 6 / UAM 2, cuantificación 0 | high |
| Planck distribution | 13.02 | ley de Planck; also: distribución de Planck, fórmula de Planck | all | WP✓ Ley de Planck; UV 2, UNLP 1 (search summaries; counts too small to split) | medium |
| Wien's displacement law | 13.02 | ley de desplazamiento de Wien | all | WP✓ Ley de desplazamiento de Wien; "Wien" UNLP 17 | high |
| effective temperature | 13.02 | temperatura efectiva | all | WP✓ Temperatura efectiva | high |
| cosmic microwave background | 13.02 | fondo cósmico de microondas; radiación de fondo de microondas | all; WP's title is "radiación de fondo de microondas" | WP✓ Radiación de fondo de microondas; WP→ from "Fondo cósmico de microondas" | high |
| photoelectric effect | 13.02 | efecto fotoeléctrico | all | WP✓ Efecto fotoeléctrico; UV 10, UAM 5, UNLP 4 | high |
| threshold frequency | 13.02 | frecuencia umbral | all | WP✗; UV 6, UAM 2, UNAM-g 1, UNLP 1 | high |
| photon | 13.02 | fotón | all | WP✓ Fotón; UV 22, UCh 21, UNLP 10 | high |
| reduced Planck constant | 13.02 | constante de Planck reducida; also: constante de Dirac | all | WP✗ Constante de Planck reducida; WP→Constante de Planck from "Constante de Dirac" (so WP covers both inside Constante de Planck) | medium |
| work function | 13.02 | función de trabajo; also: trabajo de extracción | MX/LatAm: función de trabajo; ES: trabajo de extracción (memory) | WP→Función de trabajo (from "Función trabajo" and from "Trabajo de extracción"); counts: función de trabajo UV 3 / UAM 1 / UNAM-g 1 / UNLP 1, trabajo de extracción UV 1; WP full text: "función de trabajo" 25 pages, "trabajo de extracción" 16 | medium |

### 13.03 Atomic spectra and the heat capacity of solids

| English | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| line spectrum | 13.03 | espectro de líneas; also: espectro de rayas, espectro atómico | all (memory for regional split) | WP✗ Espectro de líneas; WP✓ Espectro atómico; UNLP "espectro de líneas" 14, UAM 2 | medium |
| emission spectrum | 13.03 | espectro de emisión | all | WP✓ Espectro de emisión; UNLP 7, UV 4, UNAM-g 2 | high |
| absorption spectrum | 13.03 | espectro de absorción | all | WP✓ Espectro de absorción; same counts | high |
| series limit | 13.03 | límite de la serie | all | WP✗ Límite de serie (title); (memory, not verified) | low |
| energy levels | 13.03 | niveles de energía; also: niveles energéticos | all | WP→Nivel energético ("Nivel de energía"); WP→Configuración electrónica ("Niveles de energía", a bad redirect); UNLP "niveles de energía" frequent (not counted) | high |
| Dulong–Petit law | 13.03 | ley de Dulong y Petit | all | WP✓ Ley de Dulong-Petit; UNLP 2 | high |
| Einstein model | 13.03 | modelo de Einstein | all | WP✓ Modelo de Einstein | high |
| Einstein temperature | 13.03 | temperatura de Einstein | all | WP✗; (memory, not verified) | medium |

### 13.04 Matter waves

| English | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| de Broglie relation | 13.04 | relación de De Broglie; also: hipótesis de De Broglie | all; "De Broglie" capital D in Spanish usage | WP✗ Relación de De Broglie; WP→Dualidad onda corpúsculo (from "Hipótesis de De Broglie"); "de Broglie" counts UNLP 11, UCh 17, UV 9 | medium |
| de Broglie wavelength | 13.04 | longitud de onda de De Broglie | all | WP→Ondas de materia; "longitud de onda de De Broglie" in UNLP, UV (matches counted with the relation) | high |
| diffraction | 13.04 | difracción | all | WP✓ Difracción; UNLP 14 | high |
| electron diffraction | 13.04 | difracción de electrones | all | WP✓ Difracción de electrones | high |
| wave–particle duality | 13.04 | dualidad onda-partícula; also: dualidad onda-corpúsculo | ES/AR/MX: both; WP's title is "Dualidad onda corpúsculo" | WP→Dualidad onda corpúsculo (from both "onda-partícula" and "onda-corpúsculo"); "dualidad" UA 3, UV 3, UCh 4 (variant not separated) | high |
| complementarity | 13.04 | complementariedad; principio de complementariedad | all | WP✗ both; UCh 7 | medium |

### 14 Schrödinger equation, wavefunction, operators

| English | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| potential energy | 14.01 | energía potencial | all | WP✓ Energía potencial | high |
| wavefunction | 14.01 | función de onda | all | WP✓ Función de onda; UAM 122, UNLP 117, UAQ 59, UNCA 54, UNAM-g 21, UA 13 | high |
| time-independent Schrödinger equation | 14.01 | ecuación de Schrödinger independiente del tiempo | all | WP✗ (full title); WP✓ Ecuación de Schrödinger; phrase (memory, not verified) | high |
| time-dependent Schrödinger equation | 14.01 | ecuación de Schrödinger dependiente del tiempo | all | same | high |
| Hamiltonian | 14.01 | hamiltoniano; operador hamiltoniano | all | WP✓ Hamiltoniano; WP→Hamiltoniano (mecánica cuántica) (from "Operador hamiltoniano"); "operador hamiltoniano" UAM 97, UNCA 11, UAQ 5, UCh 4; "hamiltoniano" alone UAM 136, UCh 88, UNCA 40 | high |
| imaginary unit | 14.01 | unidad imaginaria | all | WP✓ Unidad imaginaria | high |
| complex number | 14.01 | número complejo | all | WP✓ Número complejo | high |
| real part | 14.01 | parte real | all | WP→Número real (from "Parte real") — no own page | high (math) |
| imaginary part | 14.01 | parte imaginaria | all | WP→Número complejo | high (math) |
| complex plane | 14.01 | plano complejo | all | WP✓ Plano complejo | high |
| complex conjugate | 14.01 | complejo conjugado; also: conjugado complejo | all | WP→Conjugado (matemática) (from "Complejo conjugado"); WP→Conjugación (desambiguación) (from "Conjugado complejo") | medium |
| modulus | 14.01 | módulo; also: valor absoluto | all | WP✓ Módulo; WP✓ Valor absoluto | high |
| Euler's formula | 14.01 | fórmula de Euler | all | WP✓ Fórmula de Euler (also WP✓ Identidad de Euler for e^{iπ}+1=0) | high |
| free particle | 14.01 | partícula libre | all | WP✓ Partícula libre | high |
| stationary state | 14.01 | estado estacionario | all | WP✓ Estado estacionario; UNLP 36, UCh 22 | high |
| Born interpretation | 14.02 | interpretación de Born | all | WP✗ Interpretación de Born; WP✓ Regla de Born (the probability rule); (memory for "interpretación probabilística de Born") | medium |
| probability density | 14.02 | densidad de probabilidad | all | WP→Función de densidad de probabilidad; UAM 35, UCh 18, UA 2 | high |
| normalized | 14.02 | normalizada (adj.) | all | WP✓ Normalización; UAM 70, UCh 60, UNLP 30 | high |
| normalization constant | 14.02 | constante de normalización | all | WP✓ Constante de normalización | high |
| square-integrable | 14.02 | de cuadrado integrable | all | WP✓ Función de cuadrado integrable | high |
| wave packet | 14.02 | paquete de ondas | all; also "paquete ondulatorio" (memory) | WP✓ Paquete de ondas; UCh 37 | high |
| Copenhagen interpretation | 14.02 | interpretación de Copenhague | all | WP✓ Interpretación de Copenhague | high |
| observable | 14.03 | observable (m.) | all | WP✓ Observable | high |
| operator | 14.03 | operador | all | WP✓ Operador (mecánica cuántica) | high |
| position operator | 14.03 | operador de posición | all | WP✗ Operador posición (title form); (memory for "de posición") | medium |
| linear operator | 14.03 | operador lineal | all | WP→Aplicación lineal ("Operador lineal") | high |
| eigenvalue equation | 14.03 | ecuación de valores propios; also: ecuación de autovalores | **MX/ES: valores propios; AR/CL: autovalores** | UAM 13, UNAM-g 2, UNCA 3 ("ecuación de valores propios") | medium |
| eigenfunction | 14.03 | **función propia** (MX, ES) / **autofunción** (AR, CL) | split by region | UAM función propia 141, UA 15, UAQ 2, UNCA 5, UNAM-g 2; autofunción UCh 50, UNLP 24, COR 9, UA 2, UNCA 5; WP✓ Función propia and ✓ Autofunción; WP full-text hits "función propia"/"autofunción" lookup not completed | medium |
| eigenvalue | 14.03 | **valor propio** (MX, ES) / **autovalor** (AR, CL) | split by region | valor propio: UAM 162, UA 12, UAQ 16, UNCA 8, UNAM-g 3; autovalor: UCh 133, COR 32, UNLP 18, UNCA 11, UA 5; WP→"Vector, valor y espacio propios" (WP title says "propios"); WP full text: "valor propio" 193 pages, "autovalor" 82, "eigenvalor" 9 | medium |
| eigenstate | 14.03 | estado propio (MX, ES) / autoestado (CL physics) | split | estado propio: WP 190 pages, UAM 6, COR 6; autoestado: UCh 84, COR 12, WP 24; WP→Vector, valor y espacio propios | medium |
| momentum operator | 14.03 | operador de momento; also: operador de momentum | all; "momentum" is used in AR/CL (memory) | WP✗ Operador momento (title form); (memory) | medium |
| Hermitian | 14.03 | hermítico; also: hermitiano | MX: hermítico; hermitiano also seen | WP✓ Operador hermítico; WP→Operador hermítico (from "Operador autoadjunto"); UAM "hermític-/hermitian-" 35, UNAM-g 9 | high |
| orthogonal | 14.03 | ortogonal | all | WP✓ Ortogonalidad; UAM 32 | high |
| orthonormal | 14.03 | ortonormal | all | WP✓ Ortonormal; WP✓ Base ortonormal; UCh 28, UNCA 12 | high |
| expectation value | 14.03 | valor esperado | all (valor medio / valor promedio also) | WP✓ Valor esperado (mecánica cuántica); WP→Esperanza (matemática) (from "Valor esperado"); valor esperado UCh 34, UAM 31, UNAM-g 12, UAQ 9, UA 2; valor promedio UAM 5, UCh 5, UNLP 5; valor medio UNLP 3, COR 4; "valor de expectación" none opened | high |
| commutator | 14.04 | conmutador | all | WP✓ Conmutador; WP→Conmutador de dos operadores; UCh 44, UAM 17, COR 4 | high |
| commute | 14.04 | conmutan (verb conmutar) | all | same stem; (memory for verb) | high |
| spread | 14.04 | dispersión; also: desviación estándar / desviación típica | all | WP✓ Desviación típica (WP→ from "Desviación estándar"); "dispersión" (memory, not verified) | medium |
| Heisenberg uncertainty principle | 14.04 | principio de incertidumbre de Heisenberg; also: relación de indeterminación | **norm vs classroom** | WP→**Relación de indeterminación de Heisenberg** (WP's own title; both "Principio de incertidumbre" titles redirect to it); classroom: "principio de incertidumbre" UAM 12, UNLP 5, UV 3, UCh 2, UA 2; "indeterminación" UV 3, UA 2, UNLP 1; the Alicante contents say "Principio de incertidumbre, de indeterminación, de Heisenberg" | high (both forms) |
| postulates | 14.04 | postulados | all | WP✓ Postulados de la mecánica cuántica | high |
| Dirac notation | 14.04 | notación de Dirac; notación bra-ket | all | WP✓ Notación bra-ket (WP→ from "Notación de Dirac"); "ket/bra" UAM 61, UCh 6 | high |
| Hilbert space | 14.04 | espacio de Hilbert | all | WP✓ Espacio de Hilbert; UCh 17, UAM 2 | high |
| ket | 14.04 | ket (m.) | all | WP✓ Notación bra-ket | high |
| bra | 14.04 | bra (m.) | all | WP✓ Notación bra-ket | high |
| bracket | 14.04 | bracket (m.) / "braket"; also: producto escalar | all | (memory, not verified); the Spanish word is the English one | low |

### 15 Particle in a box, tunneling, harmonic oscillator

| English | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| particle in a box | 15.01 | partícula en una caja; also: partícula en un pozo de potencial; partícula encerrada (MX) | **MX/ES/AR: caja; MX also "partícula encerrada"; pozo = finite/infinite well** | WP✓ Partícula en una caja; WP✗ Partícula en un pozo de potencial; WP✗ Pozo de potencial infinito; counts: partícula en una caja UNAM-g 6, UNLP 4, UCh 3, UA 3; partícula en un pozo UNAM-g 2, UAM 1; "partícula encerrada" UAM 34 (one author, same as the UAM book's chapter name); "caja de potencial" UNAM-g 5, UNAM-s 2, UA 2; "pozo de potencial" UAM 3, UCh 3, UNAM-g 2; WP full text "partícula en una caja" 22 pages, "pozo de potencial" 35, "pozo cuadrado" 10 | high |
| boundary condition | 15.01 | condición de contorno (ES); condición de frontera (LatAm) | **ES / LatAm** | WP→Problema de condición de frontera (WP title uses "frontera"); counts: condiciones de frontera UCh 17, COR 2, UAM 3; condiciones de contorno UNLP 4, UAQ 2, UA 1 | medium |
| quantum number | 15.01 | número cuántico | all | WP✓ Número cuántico; UNLP 36, UAM 22 | high |
| zero-point energy | 15.01 | energía del punto cero; energía de punto cero | all | WP✓ Energía del punto cero; WP✗ "Energía de punto cero"; UNAM-g 2, UNLP 3; WP full text "energía del punto cero" 48 pages | high |
| correspondence principle | 15.01 | principio de correspondencia | all | WP→Principio de correspondencia (física); UA contents list it | high |
| free-electron model | 15.01 | modelo del electrón libre; also: modelo de electrones libres | all | WP✗ "Modelo del electrón libre", WP✗ "Modelo de electrones libres" (checked); UAM 2, COR 2 "electrones libres" | medium |
| HOMO | 15.01 | HOMO (orbital molecular ocupado de mayor energía) | all | WP→HOMO/LUMO/SOMO (from "HOMO"); acronym is the English one | high |
| LUMO | 15.01 | LUMO (orbital molecular desocupado de menor energía) | all | same | high |
| separation of variables | 15.02 | separación de variables | all | WP→Método de separación de variables | high |
| degenerate | 15.02 | degenerado | all | WP✓ Degeneración (física) (adj. same stem); degenera- UCh 85, UAM 67, UNLP 31, COR 37, UA 4 | high |
| degeneracy | 15.02 | degeneración | all | WP→Degeneración (física) (from "Degeneración"); same counts | high |
| quantum dot | 15.02 | punto cuántico | all | WP✓ Punto cuántico | high |
| effective mass | 15.02 | masa efectiva | all | WP✓ Masa efectiva | high |
| classically forbidden region | 15.02 | región clásicamente prohibida | all | WP✗; the UNAM slides' search summary says "región clásicamente prohibida"; not counted (404 page) | medium |
| tunneling | 15.02 | efecto túnel (also: tuneleo, tunelamiento, tunelización) | **norm vs spoken: "tunelamiento"/"tunelización" are rarer in print** | WP✓ Efecto túnel (title); WP full text: "efecto túnel" 178 pages, "tunelización" 63, "tunelamiento" 11; classroom: efecto túnel UNLP 13, COR 2, UAM 1, UNAM-g 2, UACh program 2; UAM mostly writes "penetración de la barrera" (barrera UAM 50, UCh 67) | high |
| scanning tunneling microscope | 15.02 | microscopio de efecto túnel (STM); also microscopio de barrido por efecto túnel | all | WP✓ Microscopio de efecto túnel; WP✗ the long form | high |
| kinetic isotope effect | 15.02 | efecto isotópico cinético | all | WP✓ Efecto isotópico cinético; WP full text 18 pages | high |
| quantum corral | 15.02 | corral cuántico | all | WP✗ Corral cuántico, WP✗ Corrales cuánticos; (memory, not verified) | low |
| Hooke's law | 15.03 | ley de Hooke | all | WP→Ley de elasticidad de Hooke; UNLP 2, UAM 1 | high |
| force constant | 15.03 | constante de fuerza; also: constante elástica (WP) | norm: WP has "Constante elástica" | WP✗ Constante de fuerza; WP✓ Constante elástica; constante de fuerza UAM 4, UNAM-g 2, UNAM-s 1; constante elástica UNAM-g 1 | medium |
| turning points | 15.03 | puntos de retorno; also: puntos de inflexión (wrong sense) | all (memory) | WP✗ Puntos de retorno; (memory, not verified) | low |
| harmonic oscillator | 15.03 | oscilador armónico | all | WP✓ Oscilador armónico; WP✓ Oscilador armónico cuántico; UAM 52, UNLP 15, UNAM-g 12, UA 8, UCh 3 | high |
| reduced mass | 15.03 | masa reducida | all | WP✓ Masa reducida; UNLP 10, UAM 3 | high |
| Hermite polynomials | 15.03 | polinomios de Hermite | all | WP✓ Polinomios de Hermite | high |

### 16 Rotation

| English | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| angular velocity | 16.01 | velocidad angular | all | WP✓ Velocidad angular | high |
| angular momentum | 16.01 | momento angular | all | WP✓ Momento angular; UAM 98, UNLP 91, UCh 77 | high |
| moment of inertia | 16.01 | momento de inercia | all | WP✓ Momento de inercia; UNLP 11 | high |
| torque | 16.01 | torque (LatAm, MX/AR/CL); momento de fuerza / par (ES) | **ES / LatAm** | WP✓ Torque and WP✓ Momento de fuerza (two pages); WP full text: "torque" 1163 pages, "momento de fuerza" 62 | medium |
| particle on a ring | 16.01 | partícula en un anillo; also: rotor rígido plano / rotor bidimensional | all | WP✓ Partícula en un anillo; (memory for rotor forms) | medium |
| cyclic boundary condition | 16.01 | condición de contorno cíclica (ES) / condición de frontera cíclica (LatAm); also periódica | ES / LatAm | WP✗ "Condiciones de contorno periódicas"; (memory, not verified) | low |
| ring current | 16.01 | corriente de anillo | all | WP✗ both candidate titles; (memory, not verified) | low |
| vector | 16.02 | vector | all | WP✓ Vector | high |
| cross product | 16.02 | producto vectorial; also producto cruz (MX/LatAm) | all | WP✓ Producto vectorial; UAM 2, UNLP 1 | high |
| right-hand rule | 16.02 | regla de la mano derecha | all | WP✓ Regla de la mano derecha | high |
| vector model | 16.02 | modelo vectorial | all | WP✗; (memory, not verified) | low |
| space quantization | 16.02 | cuantización espacial | all | WP✗ both titles; (memory, not verified) | low |
| spherical polar coordinates | 16.03 | coordenadas esféricas; also coordenadas polares esféricas | all | WP✓ Coordenadas esféricas; UAM 12 | high |
| volume element | 16.03 | elemento de volumen | all | WP✓ Elemento de volumen | high |
| particle on a sphere | 16.03 | partícula en una esfera | all | not looked up; (memory, not verified) | low |
| spherical harmonics | 16.03 | armónicos esféricos | all | WP✓ Armónicos esféricos; UAM 4, UAQ 3, UNAM-g 2, UCh 1 | high |
| angular node | 16.03 | nodo angular | all | WP✗; (memory, not verified) | low |
| rigid rotor | 16.03 | rotor rígido | all; "rotador rígido" rare | WP✓ Rotor rígido; WP full text "rotor rígido" 18 pages, "rotador rígido" 1; UNLP 26, UA 8, UAM 8, UNAM-g 3, UNAM-s "rotor" 59; "rotador" not found in sets | high |
| rotational quantum number | 16.03 | número cuántico rotacional | all; ES: "número cuántico de rotación" (memory) | WP✗; (memory, not verified) | low |

### 17 Hydrogen atom and spin

| English | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| hydrogenic | 17.01 | hidrogenoide (átomos hidrogenoides) | all; "hidrogenoide" is the usual word, "hidrogenoides" in UA contents | WP✓ Átomo hidrogenoide; UA contents "Átomos hidrogenoides" | high |
| Coulomb potential | 17.01 | potencial de Coulomb; potencial culombiano (ES, RAE spelling "culombio") | all | WP→Ley de Coulomb; (memory for the two spellings) | medium |
| radial equation | 17.01 | ecuación radial | all | WP✗ Ecuación radial (WP full text 6 pages); (memory) | medium |
| effective potential | 17.01 | potencial efectivo | all | WP✓ Potencial efectivo | high |
| Bohr radius | 17.01 | radio de Bohr | all | WP✓ Radio de Bohr; UCh 3, COR 1 | high |
| Rydberg constant | 17.01 | constante de Rydberg | all | WP✓ Constante de Rydberg | high |
| hartree | 17.01 | hartree | all | WP✓ Hartree; WP✓ Unidades atómicas | high |
| ionization energy | 17.01 | energía de ionización | all (also potencial de ionización, older) | WP✓ Energía de ionización; UNLP 15, UAM 8 | high |
| Lyman series | 17.01 | serie de Lyman | all | WP✓ Serie de Lyman | high |
| Balmer series | 17.01 | serie de Balmer | all | WP→Líneas de Balmer (WP title) | high |
| radial distribution function | 17.02 | función de distribución radial | all | WP✓ Función de distribución radial | high |
| most probable radius | 17.02 | radio más probable | all | WP✗; (memory, not verified) | medium |
| atomic orbital | 17.02 | orbital atómico | all | WP✓ Orbital atómico; WP✓ Orbital; UNLP 15, UAM 7, UV 2 | high |
| principal quantum number | 17.02 | número cuántico principal | all | WP✓ Número cuántico principal; UV 3, UNLP 4 (as a set) | high |
| orbital angular momentum quantum number | 17.02 | número cuántico de momento angular orbital; also: número cuántico azimutal | all; "azimutal"/"acimutal" both | WP✓ Número cuántico azimutal; WP✗ Número cuántico acimutal; WP✗ the long form | medium |
| magnetic quantum number | 17.02 | número cuántico magnético | all | WP✓ Número cuántico magnético | high |
| shell | 17.02 | capa (electrónica) | all | WP✓ Capa electrónica | high |
| subshell | 17.02 | subcapa | all; also: subnivel (common in AR/MX schools, memory) | WP→Electrón ("Subcapa electrónica", bad redirect); UNAM-s "subcapa" 2 | medium |
| radial node | 17.02 | nodo radial | all | WP✗; (memory, not verified) | medium |
| Rydberg atoms | 17.02 | átomos de Rydberg | all | WP✓ Átomo de Rydberg | high |
| real orbitals | 17.02 | orbitales reales | all | WP✗ Orbital real; (memory, not verified) | medium |
| boundary surface | 17.02 | superficie límite; also: superficie de contorno, superficie de frontera | all | WP✗ Superficie límite; (memory, not verified) | low |
| Stern–Gerlach experiment | 17.03 | experimento de Stern-Gerlach | all | WP✓ Experimento de Stern y Gerlach (WP uses "y"; WP→ from "Experimento de Stern-Gerlach"); UNLP 5, COR 2, UNAM-g 2 | high |
| electron spin | 17.03 | espín del electrón; espín (RAE); spin (also in use) | **RAE spelling "espín" vs "spin"** | WP✓ Espín; WP full text "espín" and "spin" lookup not completed; counts: espín UAM 87, UNCA 81, UNLP 48, UAQ 35, UNAM-g 12, UA 8; spin UCh 7, UNLP 1, UAM 1, UNCA 1, COR 28 (physics) | high |
| spin quantum number | 17.03 | número cuántico de espín | all | WP→Número cuántico; (memory for exact phrase) | high |
| spin magnetic quantum number | 17.03 | número cuántico magnético de espín | all | WP✗; (memory, not verified) | medium |
| Bohr magneton | 17.03 | magnetón de Bohr | all | WP✓ Magnetón de Bohr; UAM 2, UNLP 2 | high |
| electron g-factor | 17.03 | factor g del electrón | all | WP✗ both; (memory, not verified) | medium |
| spin–orbit coupling | 17.03 | acoplamiento espín-órbita; also interacción espín-órbita | all; "acoplamiento" more common | WP→Acoplamiento de momento angular (both candidates redirect there); UAM 11, UNLP 5, UNCA 1 | high |
| total angular momentum quantum number | 17.03 / 18.04 | número cuántico de momento angular total | all | WP✓ Número cuántico de momento angular total | high |
| term symbol | 17.03 | **símbolo de término** vs **término espectroscópico** | **norm vs classroom** | WP✗ "Símbolo de término", "Símbolos de término(s)", "Símbolo de Russell-Saunders"; WP→Notación espectroscópica (from "Término espectroscópico"); WP full text "término espectroscópico" 2 pages, "símbolo de término" 2; classroom: "término espectroscópico" UAM 13, UNLP 1 (UNLP also "símbolos espectroscópicos" 2); "símbolo de término" 0 in all sets; UAM text: "se presenta en un símbolo denominado el término espectroscópico" | medium |
| fine structure | 17.03 | estructura fina | all | WP✓ Estructura fina; UNLP 5 | high |
| fine-structure constant | 17.03 | constante de estructura fina | all | WP✓ Constante de estructura fina | high |
| parity | 17.03 | paridad | all | WP✓ Paridad (page exists; may be disambiguating) | high |
| selection rule | 17.03 | regla de selección | all | WP✗ "Regla de selección", ✗ "Reglas de selección"; UAM 17, UNLP 16, UNAM-g 1; UA contents "Reglas de selección" | high |

### 18 Approximations, many-electron atoms, terms

| English | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| trial function | 18.01 | función de prueba | all; also: función de ensayo (ES, memory) | WP→Función bulto ("Función de prueba", bad redirect, not usable); UNAM-g 8, UA 3, UNCA 1 | high |
| variation principle | 18.01 | principio variacional | all | WP✗ Principio variacional; WP→Cálculo de variaciones from "Método variacional" (not the same thing); counts: principio variacional UNAM-g 9, UNCA 10, UA 6, UAQ 3, UNLP 3; método variacional UAM 20, UA 10, UNLP 4, UNAM-g 3 | high |
| upper bound | 18.01 | cota superior | all | WP✓ Cota superior; (memory for the sense in variational context) | high |
| variational parameter | 18.01 | parámetro variacional | all | WP✗; (memory, not verified) | medium |
| linear trial function | 18.01 | función de prueba lineal; función variacional lineal | all | UA contents: "Funciones variacionales lineales" | medium |
| secular equations | 18.01 | ecuaciones seculares | all | WP✗ both titles; UNLP 8, UNCA 3, UAM 1, UA 1 | high |
| perturbation | 18.01 | perturbación | all | WP✓ Perturbación; UAM 59, UCh 0, COR 10 | high |
| perturbation theory | 18.01 | teoría de perturbaciones | all; WP title is "teoría perturbacional" | WP→Teoría perturbacional (from "Teoría de perturbaciones", "Teoría de perturbaciones (mecánica cuántica)" is ✗); counts: "teoría de perturbaciones" UAM 33, UNAM-g 4, UNLP 4, UNCA 1; UA contents the same | high |
| first-order correction | 18.01 | corrección de primer orden | all | WP✗; UAM 42, UNLP 36 ("primer orden") | high |
| second-order correction | 18.01 | corrección de segundo orden | all | by analogy; (memory) | high |
| orbital approximation | 18.02 | aproximación orbital | all | WP✗; (memory, not verified) | medium |
| effective nuclear charge | 18.02 | carga nuclear efectiva | all | WP✓ Carga nuclear efectiva; UAM 8, UNLP 3 | high |
| shielding | 18.02 | apantallamiento; also: efecto pantalla (ES), blindaje | **ES: efecto pantalla? / MX-AR: apantallamiento** | WP✓ Efecto pantalla; WP✗ Apantallamiento (title); counts: apantallamiento UNLP 22, UAM 7, UA 2, COR 2; "efecto pantalla"/"blindaje" 0 in all sets; WP full text: "apantallamiento" 75 pages, "efecto pantalla" 18 | medium |
| penetration | 18.02 | penetración | all | WP✓ Penetración (page exists; sense not checked); UNLP 4 | medium |
| indistinguishable particles | 18.03 | partículas indistinguibles; also: partículas idénticas | all | WP→Partículas idénticas (from "Partículas indistinguibles") | medium |
| antisymmetric wavefunction | 18.03 | función de onda antisimétrica | all | WP✗; (memory) | high |
| spin functions | 18.03 | funciones de espín | all | WP✗ "Función de espín"; (memory) | medium |
| spin–orbital | 18.03 | espín-orbital; also: spinorbital, espínorbital | MX/AR: espín-orbital | WP✓ Espín-orbital (title) | high |
| Slater determinant | 18.03 | determinante de Slater | all | WP✓ Determinante de Slater; UAM 15, UNCA 11, UNLP 1, UNAM-g 1 | high |
| Pauli exclusion principle | 18.03 | principio de exclusión de Pauli | all | WP✓ Principio de exclusión de Pauli; "principio de exclusión" UNLP 17, UNCA 6, UAM 4, UAQ 3, UNAM-g 2, UA 1; "principio de Pauli" COR 2, UNAM-s 1, UNLP 1; "principio de antisimetría" UNCA 4, UNAM-g 3 | high |
| exchange | 18.03 | intercambio | all | WP✓ Intercambio (generic page); WP→Interacción de canje (from "Interacción de intercambio"); "canje" is an ES word (memory) | medium |
| building-up principle | 18.03 | principio de construcción progresiva; principio de Aufbau | all (UNLP uses "Aufbau" 1, memory for "construcción") | WP✓ Principio de Aufbau; WP✗ Principio de construcción progresiva | high |
| electron configuration | 18.03 | configuración electrónica | all | WP✓ Configuración electrónica; UAM 9, UNLP 9 | high |
| valence electrons | 18.03 | electrones de valencia | all | WP→Electrón de valencia | high |
| relativistic effects | 18.03 | efectos relativistas | all | WP✗ (WP✓ Química cuántica relativista exists) | high |
| Russell–Saunders coupling | 18.04 | acoplamiento de Russell-Saunders; acoplamiento LS | all | WP✗ both (WP→Acoplamiento de momento angular is the general page); UNLP 2, UNAM-s 1 "Russell"; COR 3 "acoplamiento LS"; UA contents "acoplamientos LS y jj" | medium |
| total orbital angular momentum quantum number | 18.04 | número cuántico de momento angular orbital total | all | by analogy; (memory) | medium |
| total spin quantum number | 18.04 | número cuántico de espín total | all | (memory) | medium |
| multiplicity | 18.04 | multiplicidad | all | WP✓ Multiplicidad; WP✓ Multiplicidad de espín; UNLP 29, UAM 3 | high |
| singlet | 18.04 | singlete (also singulete, older) | all | WP→Estado singlete; UNLP 26, UAM 7, UNAM-s 2 | high |
| triplet | 18.04 | triplete | all | WP✓ Triplete; WP✓ Estado triplete; UNLP 30, UAM 6, UNAM-s 2 | high |
| term | 18.04 | término | all | WP✓ Término (generic); WP→Notación espectroscópica; UAM 79, UNLP 131 (as ordinary word) | high |
| level | 18.04 | nivel | all | (memory); UA contents "Configuraciones - términos - niveles - estados" | high |
| Hund's rules | 18.04 | reglas de Hund; regla de máxima multiplicidad de Hund | all | WP✓ Regla de Hund (singular title); WP✗ Reglas de Hund; UAM 6, UNLP 6, UA 2, UNAM-s 2 | high |
| interval rule | 18.04 | regla del intervalo de Landé; regla de intervalos | all | WP✗ both; (memory, not verified) | low |
| intercombination line | 18.04 | línea de intercombinación | all | WP✗ both; (memory, not verified) | low |
| atomic emission spectrometry | 18.04 | espectrometría de emisión atómica; also espectroscopia / espectroscopía | **-metría vs -scopía; ES: espectroscopia/-scopía both under RAE** | WP✓ Espectroscopía de emisión atómica (title with accent: checked); WP✗ Espectrometría de emisión atómica; WP✓ Espectroscopia de absorción atómica; (memory for AAS in MX labs "espectrometría de absorción atómica") | medium |
| atomic absorption spectrometry | 18.04 | espectrometría de absorción atómica; espectroscopia de absorción atómica | same | WP✓ Espectroscopia de absorción atómica; WP✗ Espectrometría de absorción atómica; WP✗ Espectroscopía (accent) de absorción atómica | medium |

### 19 Molecules: Born–Oppenheimer, VB, MO

| English | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| potential-energy curve | 19.01 | curva de energía potencial | all | WP✗ Curva de energía potencial; WP✓ Superficie de energía potencial; UNLP 30, UAQ 22, UAM 5, UNCA 5 | high |
| Born–Oppenheimer approximation | 19.01 | aproximación de Born-Oppenheimer | all | WP✓ Aproximación de Born-Oppenheimer; UNLP 15, UAM 5, UNCA 5, UA 3, UAQ 2 | high |
| equilibrium bond length | 19.01 | longitud de enlace en el equilibrio; also: distancia de equilibrio | all | WP✓ Longitud de enlace; (memory for "en el equilibrio") | high |
| well depth | 19.01 | profundidad del pozo | all | (memory, not verified) | low |
| dissociation energy | 19.01 | energía de disociación | all | WP✓ Energía de disociación de enlace (WP→ from "Energía de disociación"); UNLP 22 | high |
| valence-bond theory | 19.01 | teoría del enlace de valencia | all | WP✓ Teoría del enlace de valencia (my first-round query was exactly this title); WP✗ "Teoría de enlace de valencia", ✗ "Teoría del enlace-valencia"; UA 2 "enlace de valencia" | high |
| spin pairing | 19.01 | apareamiento de espines | all; also: emparejamiento de espines (ES, memory) | WP✗; (memory, not verified) | low |
| ionic structures | 19.01 | estructuras iónicas | all | WP✗ both titles; (memory) | medium |
| resonance | 19.01 | resonancia | all | WP✓ Resonancia (química); WP→Resonancia (química) from "Estructura de resonancia" | high |
| hybridization | 19.01 | hibridación (also hibridización, rare in MX) | all | WP✓ Hibridación (química); the UNLP book writes "orbitales híbridas" (1) | high |
| hybrid orbitals | 19.01 | orbitales híbridos | all | WP→Hibridación (química) | high |
| linear combination of atomic orbitals | 19.02 | combinación lineal de orbitales atómicos (CLOA); LCAO | **CLOA (Spanish) vs LCAO (English acronym)** | WP→"Método de orbitales moleculares como una combinación lineal de orbitales atómicos"; WP✗ LCAO; UA "CLOA" 2, "LCAO" 2 (UA contents write "OM-CLOA (MO-LCAO)"); UAM "LCAO" 3; UNLP "CLOA" 1 | high |
| LCAO | 19.02 | CLOA; LCAO | see above | same | high |
| molecular orbital | 19.02 | orbital molecular | all | WP✓ Orbital molecular; UAM 51, UNLP 18, UNCA 14, UA 4 | high |
| overlap integral | 19.02 | integral de solapamiento (ES, AR); integral de traslape (MX); integral de recubrimiento | **ES/AR / MX** | WP✗ Integral de solapamiento; counts: solapamiento UNLP 6, UAM 2, UNAM-g 2, UNCA 1; "traslape", "recubrimiento" 0 in my sets (MX "traslape": memory only) | medium |
| Coulomb integral | 19.02 | integral de Coulomb (also integral coulómbica) | all | WP✗ Integral de Coulomb; (memory) | medium |
| resonance integral | 19.02 | integral de resonancia | all | WP✗; (memory, not verified) | medium |
| secular determinant | 19.02 | determinante secular | all | WP✗ Determinante secular, ✗ Ecuación secular; UNLP 8, UNCA 3, UAM 1, UA 1 ("ecuación/determinante secular") | high |
| bonding orbital | 19.02 | orbital enlazante (ES, AR) / orbital de enlace (MX) | **region split: enlazante vs de enlace** | WP→Orbital de enlace (from "Orbital enlazante"); counts: orbital enlazante UNLP 8, UA 2, UAM 1; orbital de enlace UAM 5; WP full text: "orbital enlazante" 13 pages, "orbital de enlace" 14, "orbital de antienlace" 7 | medium |
| antibonding orbital | 19.02 | orbital antienlazante (ES, AR) / orbital de antienlace (MX) | same | WP→Orbital de antienlace; antienlazante UNLP 4, UA 1; antienlace UAM 7 | medium |
| nodal plane | 19.02 | plano nodal | all | WP✗; (memory) | high |
| s–p mixing | 19.03 | mezcla s-p; also: mezcla sp | all | (memory, not verified) | low |
| bond order | 19.03 | orden de enlace | all | WP✓ Orden de enlace; UNLP 11, UAM 3, UA 3 | high |
| heteronuclear diatomic molecule | 19.04 | molécula diatómica heteronuclear | all | WP✗ (title as a page); UA contents "Moléculas diatómicas heteronucleares" (plural) | high |
| electron affinity | 19.04 | afinidad electrónica | all | WP✓ Afinidad electrónica; UAM 2 | high |
| electronegativity | 19.04 | electronegatividad | all | WP✓ Electronegatividad; UAM 2, UNLP 1 | high |
| Mulliken electronegativity | 19.04 | electronegatividad de Mulliken | all | WP✗ both title forms; (memory) | medium |
| dipole moment | 19.04 | momento dipolar | all | WP✓ Momento dipolar; WP→Dipolo eléctrico ("Momento dipolar eléctrico"); UNLP 13, UAM 6, UA 4, UNAM-s 2 | high |
| partial charges | 19.04 | cargas parciales | all | WP✗ Cargas parciales, ✗ Carga parcial; WP✓ Carga formal (different notion); (memory) | medium |
| ionic limit | 19.04 | límite iónico | all | (memory, not verified) | low |
| debye | 19.04 | debye | all | WP✓ Debye (page about the person/unit, not checked which) | high |
| percent ionic character | 19.04 | porcentaje de carácter iónico | all | WP✗ Carácter iónico; (memory) | medium |

### 20 Polyatomics, Hückel, Hartree–Fock and beyond

| English | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| delocalized orbitals | 20.01 | orbitales deslocalizados; also: orbitales moleculares deslocalizados | all | WP✗ both titles; UA "deslocaliza-" 5; COR 2, UCh 3 | medium |
| localized orbitals | 20.01 | orbitales localizados | all | WP✗; UCh 14 (physics), UAM 2 | medium |
| s character | 20.01 | carácter s | all | WP✗; (memory, not verified) | medium |
| Walsh diagram | 20.01 | diagrama de Walsh | all | WP✗ Diagrama de Walsh, ✗ Reglas de Walsh; (memory) | medium |
| Hückel method | 20.02 | método de Hückel; teoría de Hückel | all (method is the norm for MX/ES) | WP→**Método Hückel** (WP title lacks "de"; "Método de Hückel" redirects to it); WP✗ Teoría de Hückel; WP✓ Regla de Hückel; counts: método de Hückel UAM 7, UNLP 9, UA 5; "teoría de Hückel" 0 | high |
| matrix | 20.02 | matriz (pl. matrices) | all | WP✓ Matriz | high |
| eigenvector | 20.02 | vector propio / autovector | **same split as eigenvalue** | WP→Vector, valor y espacio propios (both); counts: vector propio UAM 25; autovector UCh 93 (physics) | medium |
| characteristic equation | 20.02 | ecuación característica | all | WP✓ Ecuación característica; WP✓ Polinomio característico; UAM 1 | high |
| delocalization energy | 20.02 | energía de deslocalización | all | WP✗ Energía de deslocalización; UA contents "Energía de deslocalización" | high |
| 4n+2 rule | 20.02 | regla de Hückel (regla 4n+2) | all | WP✓ Regla de Hückel | high |
| aromatic | 20.02 | aromático | all | WP✓ Compuesto aromático; WP✓ Aromaticidad; UNLP 8, UAM 4 | high |
| antiaromatic | 20.02 | antiaromático | all | WP✓ Antiaromaticidad; WP→Antiaromaticidad ("Compuesto antiaromático") | high |
| HOMO–LUMO gap | 20.02 | brecha HOMO-LUMO; also: diferencia de energía HOMO-LUMO, salto/gap | **brecha (ES, LatAm); gap (English, spoken)** | WP✗ Brecha HOMO-LUMO; WP✓ Brecha de energía; WP✓ Banda prohibida; (memory for "brecha HOMO-LUMO") | medium |
| Hartree–Fock method | 20.03 | método de Hartree-Fock | all | WP✓ Método de Hartree-Fock (WP✗ "Método Hartree-Fock"); UNCA 25, UA 15, UNAM-g 9 | high |
| mean field | 20.03 | campo medio | all | WP→Teoría de campo medio; UA 1, UNCA 1 | high |
| orbital energy | 20.03 | energía orbital; also energía de orbital | all | (memory) | medium |
| self-consistent field | 20.03 | campo autoconsistente (CAC); SCF | all; "autoconsistente" vs ES "autocoherente" (memory) | WP→Método de Hartree-Fock (from "Campo autoconsistente" and "Método del campo autoconsistente"); UAQ 5, UNCA 4, UNLP 2, UAM 1 | high |
| basis functions | 20.03 | funciones de base; also: funciones base | all | WP✗ both; UNCA "conjunto de base" 68 includes both senses; (memory for exact "funciones de base") | high |
| basis set | 20.03 | conjunto de base; also: base (química) | all; "conjunto de bases" also seen | WP✗ Conjunto de base (all variants); WP✓ Base (química) (a different sense, the base of acid–base); counts: conjunto de base UNCA 68, UAQ 46, UA 19, UAM 13, UNAM-g 9, COR 3 | high |
| Slater-type orbitals | 20.03 | orbitales de tipo Slater; also: orbitales tipo Slater (STO) | all | WP✗ all four title variants; UNCA 1, UNLP 1 | medium |
| Gaussian-type orbital | 20.03 | orbital de tipo gaussiano (GTO) | all | WP✗ both; "gaussian-" UAM 23, UNCA 21, UCh 29 (mostly the function) | medium |
| minimal basis set | 20.03 | conjunto de base mínima; base mínima | all | WP✗ both titles; UNCA ("base mínima" 0 in unrelated counts; not separately counted) (memory) | medium |
| split-valence basis set | 20.03 | conjunto de base de valencia dividida; base de valencia desdoblada | **dividida vs desdoblada (memory)** | not looked up; (memory, not verified) | low |
| polarization functions | 20.03 | funciones de polarización | all | (memory, not verified) | medium |
| diffuse functions | 20.03 | funciones difusas | all | (memory, not verified) | medium |
| Hartree–Fock limit | 20.03 | límite de Hartree-Fock | all | WP✗; (memory) | medium |
| Koopmans' theorem | 20.03 | teorema de Koopmans | all | WP✓ Teorema de Koopmans; UAM 5 | high |
| correlation energy | 20.04 | energía de correlación | all | WP✗ Energía de correlación; WP✓ Correlación electrónica; UNCA 9, UAQ 8, UNAM-g 5 | high |
| atomization energy | 20.04 | energía de atomización | all | WP✗; (memory) | medium |
| Møller–Plesset perturbation theory | 20.04 | teoría de perturbaciones de Møller-Plesset (MP2) | all | WP✗ all five variants tried; "Møller" 0 in the downloaded sets | low |
| coupled cluster | 20.04 | cúmulos acoplados; clúster acoplado; coupled cluster | **ES: cúmulos acoplados / LatAm: clúster acoplado, "coupled cluster" kept** | WP✗ (Cúmulos acoplados, Cúmulo acoplado, Clúster acoplado, Teoría de clúster acoplado, Coupled cluster); UAQ "clúster" 31, UNLP 5, UA 2, UNCA 2 (not necessarily this sense); (memory) | low |
| level of theory | 20.04 | nivel de teoría | all | WP✗; (memory) | medium |
| electron density | 20.04 | densidad electrónica | all | WP→Electronegatividad (a **bad** redirect, do not cite); WP✗ Densidad electrónica (química); UNCA 18, UAM 10, UNLP 9 | high |
| density functional theory | 20.04 | teoría del funcional de la densidad (TFD, DFT) | **ES: TFD? / MX-LatAm: DFT** | WP✓ Teoría del funcional de la densidad (WP✗ "Teoría de la densidad funcional"); UAQ "funcional de la densidad" 10, UNCA 9, UNAM-g 2 | high |
| exchange–correlation functional | 20.04 | funcional de intercambio y correlación; funcional de intercambio-correlación | all | WP✗ both | medium |
| geometry optimization | 20.04 | optimización de geometría; optimización geométrica | all | WP✗ four title variants; UAQ 4, UNCA 1 | medium |
| harmonic frequency | 20.04 | frecuencia armónica | all | WP✗; (memory) | medium |
| scale factor | 20.04 | factor de escala | all | WP✓ Factor de escala (generic) | high |

## Differences between regions and between norm and classroom (with counts)

1. **eigen- terms (biggest split).** Mexico, chemistry: **valor propio / función propia** (UAM 162 / 141; UAQ 16 / 2; UNAM-g 3 / 2); the word "autovalor" has **0** hits in the UAM book. Argentina: **autovalor / autofunción** in UNLP (18 / 24; "valor propio" 0), mixed in UNCA (autovalor 11, valor propio 8). Chile, physics notes: **autovalor / autoestado** (UCh 133 / 84; COR 32). Spain, Alicante chemistry: **valor propio / función propia** (12 / 15) with some autovalor (5). es.wikipedia: titles use **"propios"** ("Vector, valor y espacio propios"); full text "valor propio" 193 pages, "autovalor" 82, "estado propio" 190, "autoestado" 24, "eigenvalor" 9. This is one choice for the whole of Chapters 14, 15, 20 (eigenstate, eigenfunction, eigenvalue, eigenvector).
2. **Uncertainty principle.** es.wikipedia title: "Relación de indeterminación de Heisenberg" (the two "principio de incertidumbre" titles redirect there). In the classroom "principio de incertidumbre" dominates (UAM 12, UNLP 5, UV 3, UCh 2, UA 2) with "indeterminación" a minority (UV 3, UA 2, UNLP 1).
3. **Bonding / antibonding orbital.** "orbital de enlace / de antienlace" (UAM 5 / 7; WP's page titles) vs "orbital enlazante / antienlazante" (UNLP 8 / 4, UA 2 / 1). WP full text is even (13 vs 14 pages). Spanish and Argentine notes use "-ante".
4. **Boundary conditions.** "condiciones de frontera" (UCh 17, UAM 3, COR 2; WP title) vs "condiciones de contorno" (UNLP 4, UAQ 2, UA 1). Region-linked (memory: contorno is peninsular), small numbers.
5. **Particle in a box.** "partícula en una caja" is common across MX, AR, ES (UNAM-g 6, UNLP 4, UCh 3, UA 3, WP title). "Partícula en un pozo (de potencial)" has no WP page and few hits (UNAM-g 2, UAM 1). UAM (one author) says "partícula encerrada" 34 times; no other set uses it.
6. **Tunneling.** "Efecto túnel" (WP title, WP full text 178 pages, UNLP 13) vs "tunelización" (WP 63 pages) / "tunelamiento" (11). UAM mostly avoids the name and writes "barrera" (50) once ("se denomina el efecto túnel").
7. **Term symbols.** No set uses "símbolo de término"; UAM uses "término espectroscópico" 13 times and UNLP "símbolos espectroscópicos". WP's own title is "Notación espectroscópica". See question 3.
8. **Torque.** "Torque" and "momento de fuerza" are two WP pages; WP full text "torque" 1163 pages vs "momento de fuerza" 62. Region split (memory: torque in LatAm, "momento de fuerza"/"par" in Spain).
9. **Shielding.** "apantallamiento" (UNLP 22, UAM 7, UA 2; WP full text 75 pages) vs WP's page title "Efecto pantalla" (WP full text 18 pages); "efecto pantalla" 0 in the notes.
10. **Spin.** RAE/Fundéu form "espín" (UAM 87, UNCA 81, UNLP 48, UAQ 35) vs "spin" in physics notes (COR 28, UCh 7). Chemistry sets almost never write "spin".
11. **Overlap integral.** "integral de solapamiento" in ES/AR sets (UNLP 6, UAM 2); the MX alternative "traslape" is memory only.
12. **Spectrometry vs spectroscopy (AAS/AES).** WP has "Espectroscopia de absorción atómica" and "Espectroscopía de emisión atómica" (both with -scop-); "espectrometría" titles are missing.
13. **Cuantización vs cuantificación.** In the lecture sets only "cuantización" occurs (UNLP 6, UA 6, UV 3, UAM 2, UNCA 1); "cuantificación" 0. (WP full text "cuantificación" 1,061 pages is the general sense "to quantify", not the physics term.)
14. **Basis set.** "conjunto de base" is overwhelmingly the form (UNCA 68, UAQ 46, UA 19, UAM 13); the WP page "Base (química)" is a different concept.
15. **Wikipedia traps found.** es.wikipedia redirects that are wrong or unusable: "Densidad electrónica → Electronegatividad", "Función de prueba → Función bulto", "Subcapa electrónica → Electrón", "Niveles de energía → Configuración electrónica", "Cambio de fase → Cambio de estado". Do not cite these.

## Questions for a native Spanish-speaking chemist (at most 15)

1. **eigen- terms.** Which do your own students hear: "valor propio / función propia / estado propio / vector propio" or "autovalor / autofunción / autoestado / autovector"? (My counts: Mexico and Spain "propio"; Argentina and Chile "auto-".) Should the book follow one choice and put the other in the glossary?
2. **Uncertainty principle.** Is "principio de incertidumbre de Heisenberg" the form to use, with "relación de indeterminación" mentioned once as the Wikipedia/Spanish-physics name?
3. **Term symbol.** Do you say "símbolo de término", "símbolo espectroscópico", "término espectroscópico" or "símbolo de Russell-Saunders"? None is in my sets except "término espectroscópico". What does your course call ³P₂?
4. **Bonding/antibonding orbital:** "orbital enlazante / antienlazante" or "orbital de enlace / de antienlace"? (ES/AR "-ante", MX "de enlace".)
5. **Particle in a box:** is "partícula en una caja" right for a chemistry course, or "partícula en un pozo de potencial infinito"? Is "partícula encerrada" understood?
6. **Tunneling:** "efecto túnel" (Wikipedia title) versus "tunelización"/"tunelamiento": is there a region where the second is the normal word?
7. **Torque / momento de fuerza / par:** which word for torque in your country? (Chapter 16.01.)
8. **Boundary conditions:** "condiciones de contorno" or "de frontera"? Is one region-marked?
9. **Overlap integral:** "integral de solapamiento", "de traslape" or "de recubrimiento"? Which is normal in Mexico, Colombia, Chile?
10. **Shielding:** "apantallamiento", "efecto pantalla" or "blindaje"? Which would a student know?
11. **Coupled cluster:** "cúmulos acoplados", "clúster acoplado" or just "coupled cluster"? Same question for "split-valence basis" (valencia dividida/desdoblada), "diffuse functions" (difusas), and "brecha HOMO-LUMO" versus "gap HOMO-LUMO".
12. **Density functional theory:** "teoría del funcional de la densidad (TFD)" or "DFT" in lectures? Which acronym should be printed?
13. **Work function:** "función de trabajo" versus "trabajo de extracción" (Spain?), and "constante de Planck reducida" versus "constante de Dirac".
14. **Wave–particle duality:** "dualidad onda-partícula" or "onda-corpúsculo"? (WP's title uses "corpúsculo".)
15. **Spelling of español forms:** "espín" (RAE) versus "spin", and "período/periodo": any rule for the book? Also "culombiano/culombio" versus "de Coulomb" for the potential.
