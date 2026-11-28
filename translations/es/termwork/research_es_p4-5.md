# Spanish term research, Chapters 21-27 (Parts IV and V)

Status 2026-11-22. Input: `translations/de/termwork/terms_p4-5.md` (184 entries). Rules: `translations/es/termwork/BRIEF.md`.
Nothing here is decided; the decider applies a principle.

## Method and limits (read first)

- **Wikipedia (es):** every es.wikipedia title I mark ok/missing/redirect was checked with the MediaWiki API (`action=query&redirects`), in 5 batches
  (about 230 titles; a few I could not read from the summary are marked "unchecked"). "WP ok" = page exists; "WP missing" = no page under that title; "WP redir X" = redirect to X.
  The API was fetched through the web-fetch tool, which summarizes JSON; the first batch I received verbatim, the others as
  summaries. Pages I wrote as ok/missing from those summaries are checked, not from memory.
  Direct scripted calls to the API returned HTTP 429, so no titles were checked by script.
- **Lecture notes:** I downloaded 50 PDFs (about 480,000 words in all, 137,000 of them in one Argentine textbook) and counted terms with
  `pdftotext` and accent-insensitive regular expressions. Counts are occurrences in the whole document. Where a count is
  marked "snippet" it comes from the search tool's summary of a hit that I did not download; where it says "mem" it is from
  memory and **not verified**.
- **Sample bias:** the files are roughly 30 from Spain (Valencia, Granada, UNED, Alcalá, Murcia, Pablo de Olavide, EHU, Jaume I), 16 from Mexico
  (UNAM Faculty of Chemistry and graduate school, BUAP, Veracruzana, Chapingo), 6 from Argentina (UNLP, UBA, UNSL, UNCuyo), 1 from Colombia (Uniandes); the tallies are
  approximate, and a few files are duplicates or empty (the Alicante pages and some moodle links did not download as PDFs). **I found nothing from Chile or
  Peru**; the search tool did not return them, so a count of zero there means "not found", not "absent". Many hits are
  from one author (Tuñón, Valencia: about 13 files) and one UNAM teacher (Hernández Trujillo: 3 files), so
  they are not independent. The document count is "about 50 files, about 480,000 words", not an exact figure.
- Source code GERMN = https://germn.rseq.org/wp-content/uploads/2023/04/7.El_acoplamiento_escalar.pdf (RSEQ NMR group, Spain): desplazamiento químico 8, constante de acoplamiento 6, multiplete 2, "spin" 12 and espín 14 (both spellings in one document).
- **Not found / not counted:** no Spanish edition of a commercial book was quoted. Commercial books are named only where a source says
  it follows them (Valencia notes list Levine, Atkins, McQuarrie).
- The search tool returns summaries; a count of 0 or 1 is weak evidence of absence.
- Terms with no entry in the evidence column are "mem" (candidate from my memory of Spanish usage, not verified).

## Sources opened (code, URL, what I counted)

Spain
- V1 https://www.uv.es/tunon/pdf_doc/termo_est_parte_I.pdf (Valencia, 8,617 words): colectivo 37 (heading "Colectivo Canónico"), colectividad 0, ensamble 0, función de partición 15, distribución de Boltzmann 2, multiplicadores de Lagrange 2.
- V2 https://www.uv.es/tunon/pdf_doc/diapo_1.pdf (same course, slides): colectivo 13, función de partición 56, temperatura característica de rotación 1, número de simetría 2, equipartición 1.
- V3 https://www.uv.es/tunon/QFIII/Nuevo_Prob_Tema_1.pdf (problems): función de partición 46, "temperatura característica rotacional" 2, constante rotacional 17, peonza/trompo simétrico 3.
- V4 https://www.uv.es/tunon/pdf_doc/te.pdf: función de partición 14, número de simetría 2, equipartición 1.
- V5 https://www.uv.es/tunon/QFIII/Nuevo_Tema_2.pdf (26,000 words): teoría del estado de transición 12, teoría del complejo activado 1, estado de transición 51, complejo activado 22, coeficiente de transmisión 1, función de partición 24.
- V6 https://www.uv.es/tunon/pdf_doc/Cin_Mol05.pdf: teoría del estado de transición 5, teoría del complejo activado 1, complejo activado 21, coeficiente de transmisión 1.
- V7 https://www.uv.es/qflab/2024_25/es/lqfii/guions/p3.pdf (fluorescence lab): fluorescencia 41, cruce intersistema 2, conversión interna 2, momento dipolar de transición 2.
- V8 https://www.uv.es/qflab/2023_24/descargas/cuadernillos/qf1/castellano/Teoria/Absorbancia.pdf: absorbancia 2, "ε = coeficiente de absorción molar" 2.
- V9 https://www.uv.es/tunon/pdf_doc/QAIBtema6 and V10 https://www.uv.es/tunon/Master_Ing_Bio/tema_7.pdf: absorbancia 1/4, Lambert-Beer 2/2, coeficiente de extinción molar 1/1, coeficiente de absorción molar 1/1, constante de apantallamiento 1/1, cromóforo 1/1.
- G1/G2/G3 https://ic1.ugr.es/members/statphys/wp-content/uploads/sites/20/2018/03/CAPITULO-2.pdf, .../2018/04/CAPITULO-3.pdf, https://ergodic.ugr.es/statphys/lecciones/leccion1.pdf (Granada, physics): colectividad 34/29/36, colectividad canónica 10-11 in each, función de partición 13/4/15; ensamble 0, colectivo 0.
- AH https://edejesus.web.uah.es/resumenes/DECI/tema_2.pdf (Alcalá, vibrational spectroscopy): modo normal 29, regla de selección 5, representación irreducible 5, tabla de caracteres 1, sobretono 8, banda caliente 2, dispersión Raman 4, polarizabilidad 4.
- LU https://webs.um.es/jmz/IntroFisiCompu/Alumnos/Vibracion_Molecular/molecspoliatom.pdf (Murcia): modo normal 18, regla de selección 3, tabla de caracteres 1, anarmonicidad 4, sobretono 3, rama R/P/Q 2.
- UPO https://www.upo.es/depa/webdex/quimfis/docencia/CA/Pract/PracticaCA_IR.pdf: absorbancia 2, Lambert-Beer 1, absortividad molar 1, coeficiente de extinción molar 2, modo normal 6.
- UN1/UN2/UN3 https://contenido.uned.es/ciencias/Departamentos/quimica_organica_bio_organica/1rmn_parte1.pdf, 2rmn_parte2.pdf, 3rmn_parte3.pdf (NMR): desplazamiento químico 16/21/10, constante de acoplamiento 4/1/44, acoplamiento espín-espín 2/1/5, relajación espín-red 8 (part 1), relajación espín-espín 9 (part 1), apantallamiento 2/26/1, desapantallado 5 (part 2), multiplete 1/0/6, relación giromagnética 2 (part 1).
- EHU https://ehu.eus/documents/1468013/5943652/RMN: "spin" 13 (no accent), apantallamiento 4, desplazamiento químico 7.
- UGRm https://masteres.ugr.es/sites/master/default/public/guias-firmadas/2024/M43-56-4-9.pdf (course guide): grupo puntual 4, tabla de caracteres 1, representación irreducible 1, regla de selección 3.
- MUR https://um.es/documents/4874468/11833054/ej.tema9.pdf/8e4eb263-5a0b-475e-94e1-0281fa889870 (exercise sheet): cruce entre sistemas 1, conversión interna 1, rendimiento cuántico 2.
- UA (Alicante) https://web.ua.es/es/cuantica/docencia/qce/teoria/node133.htm, .../node95.htm, .../node96.htm: **snippet only, not downloaded.** "Ley de Lambert-Beer y coeficiente de absorción", "coeficiente de absorción molar ... también coeficiente de extinción", "Tabla de caracteres".

Mexico
- N1 https://sitios.quimica.unam.mx/profesor/jesushernandez/wp-content/uploads/2024/10/te_colectivos.pdf (UNAM Chemistry, 47 slides). The slide navigation bar, repeated on every slide, reads "Ensamble microcanónico / Conjunto canónico / Otros ensambles estadísticos / Conjunto gran canónico", so raw counts are inflated by 48. Estimated body text: ensamble about 14, conjunto about 3. **The same teacher says "conjunto canónico" but "ensamble microcanónico" in one line.** colectivo 5.
- N2 .../2024/10/te_isoterm_isobar.pdf: ensamble 4 (one "ensamble canónico"), conjunto 3, función de partición 6, multiplicadores de Lagrange 2.
- N3 .../2024/11/te_gidi.pdf: función de partición 89, temperatura rotacional 1, temperatura vibracional 1, número de simetría 2, rotor rígido 2, constante rotacional 1.
- N4/N5 https://amyd.quimica.unam.mx/mod/resource/view.php?id=4819 and id=18215 (lab guide, same text): absorbancia 20/23, Lambert-Beer 4, "ε = coeficiente de absorción molar" 1, absortividad molar 2, "coeficiente de extinción molar" 1 (as the former name).
- N6 https://epaginapersonal.unam.mx/app/webroot/files/5404/Asignaturas/1843/Archivo1.4379.pdf (analytical chemistry): absorbancia 7, Lambert-Bouguer-Beer 4, Lambert-Beer 1, absortividad molar 3.
- N7/N8 https://amyd.quimica.unam.mx/mod/resource/view.php?id=5588 and id=6245 (symmetry): grupo puntual 6/1, tabla de caracteres 18/4, representación irreducible 8/3.
- N9 https://ru.dgb.unam.mx/bitstream/20.500.14330/TES01000002368/3/0002368.pdf (group theory text, 23,000 words): representación irreducible 29, tabla de caracteres 5, especie de simetría 2 ("llamadas 'especies de simetría' algunas veces").
- N10 https://amyd.quimica.unam.mx/mod/resource/view.php?id=16578 (kinetics): "TEORIA DEL ESTADO DE TRANSICION", "complejo activado" (seen on page 1 only, not counted).
- UVX https://www.uv.mx/loa/files/2017/01/Interaccion-molecular-HHCN.pdf (Veracruzana): fluorescencia 4, fosforescencia 4, cruce intersistemas 2, conversión interna 2.
- CH https://prepa.chapingo.mx/wp-content/uploads/2025/11/RESONANCIA-MAGNETICA-NUCLEAR.pdf (high-school level): desplazamiento químico 34, constante de acoplamiento 11, acoplamiento espín-espín 11, espín 71, desprotegido 11.
- BU https://www.fcfm.buap.mx/assets/docs/docencia/licFisica/2016/asignaturas/MecanicaEstadistica.pdf (course program): ensamble 9, colectivo 1, función de partición 2.
- NP https://cienciasquimicas.posgrado.unam.mx/wp-content/uploads/2023/12/Termodinamica-estadistica.pdf (course program): "conjuntos estadísticos" (snippet), ensamble 1, función de partición 2.

Argentina
- L1/L2/L3 https://www.fisica.unlp.edu.ar/academica/materias/mecestadistica/teorias/08_canonico.pdf, 09_canonico2.pdf, 12_ensamble_canonico.pdf (UNLP physics): ensamble canónico 11/3/4, función de partición 21/18/14, teorema de equipartición 2/2/3, colectividad 0, conjunto 0.
- UBA https://materias.df.uba.ar/ft3a2024c2/files/2024/09/Cuantico_1___2024.pdf: ensamble 15, función de partición 3.
- LIB https://libros.unlp.edu.ar/index.php/unlp/catalog/download/840/830/2764-1 (UNLP physical chemistry textbook, 137,000 words): complejo activado 58, función de partición 75, rotor 32 (rotor rígido 26), espín 48, rama R/P/Q 21, regla de selección 16, apantallamiento 14, sobretono 13, constante rotacional 13, fluorescencia 11, distorsión centrífuga 9, absorbancia 8, teoría del complejo activado 8, teoría del estado de transición 5, temperatura vibracional 5, Lambert-Beer 5, cruce entre sistemas 5, fosforescencia 5, conversión interna 7, "coeficiente de absortividad molar o coeficiente de extinción molar" (absortividad molar 3, coeficiente de extinción 4), constante de apantallamiento 3, principio de Franck-Condon 3, Sackur-Tetrode 3, desplazamiento de Stokes 2, temperatura rotacional 2, número de simetría 2, eco de espín 2, teorema de equipartición 6. No "conjunto canónico", "colectividad" or "ensamble".
- CUY https://fcen.uncuyo.edu.ar/catedras/unidad-23.pdf: teoría del estado de transición 11, estado de transición 13, complejo activado 5, coeficiente de transmisión 2.
- UNSL https://moodle4vz.unsl.edu.ar/moodle/mod/resource/view.php?id=101327 (slides, Ferrari): especies de simetría 14, tabla de caracteres 11, representación irreducible 11, regla de selección 6, grupo puntual 1.

Colombia
- UAN https://opticacuantica.uniandes.edu.co/images/documents/teaching/intermediate-lab/informe_Proyecto_Final.pdf: absorbancia 44, "ley de Beer" 9, Beer-Lambert 8, Lambert-Bouguer-Beer 3, absortividad molar 1.

Other fetched
- WP-lead https://es.wikipedia.org/w/api.php?action=query&prop=extracts&exintro&explaintext&titles=... (two batches): lead sentences of 17 pages (see rows).
- RAE: https://dle.rae.es/espín appeared in a search; snippet says the physics sense "espín" is listed. Fundéu page not fetchable (tool blocked); no Fundéu evidence.

## Regional findings in brief (counts from the sources above)

1. **Ensemble.** Four forms, by region and by discipline.
   - "colectivo (canónico)": Valencia chemistry notes, 50 occurrences in 2 files (V1, V2); granted "colectivo canónico" as an alias on es.wikipedia.
   - "colectividad (canónica)": Granada physics, about 99 occurrences in 3 files (G1-G3); es.wikipedia title ("Colectividad canónica", lead: "también llamada colectivo canónico o ensamble canónico").
   - "ensamble (canónico)": Argentina physics (UNLP 18 + UBA 15 in 4 files), Mexico (BUAP 9, UNAM body about 14); redirect on es.wikipedia ("Ensamble canónico" redirects to "Colectividad canónica").
   - "conjunto (canónico)": UNAM Chemistry about 3 in body plus the slide navigation bar; es.wikipedia "Conjunto canónico" redirects to the colectividad page; EHU file name "3-Conjunto_canónico.pdf" (snippet only).
   - So the Spain/Latin America split is real but not clean: Spain uses two forms (colectivo in chemistry notes, colectividad in physics), Argentina and Mexico "ensamble", and UNAM Chemistry mixes "conjunto" and "ensamble" within one set of slides. No Spanish chemistry notes from Spain used "ensamble" and no Latin American notes used "colectivo" or "colectividad" in my sample.
2. **Molar absorption coefficient.** "coeficiente de absorción molar" (Valencia 4 files, UNAM lab guides, es.wikipedia Beer-Lambert page uses ε), "absortividad molar" (UNAM analytical 3+2, UNLP 3, UPO 1, Uniandes 1), "coeficiente de extinción molar" (UNLP 4, UPO 2, Valencia 1+1, UNAM 1). Used as synonyms in the same document in UNLP ("coeficiente de absortividad molar o coeficiente de extinción molar") and UNAM lab guides. "absortividad" appears mostly in analytical-chemistry sources, the other two in physical chemistry sources.
3. **Beer-Lambert vs Lambert-Beer.** "Lambert-Beer": about 15 occurrences in 6 distinct documents (UNAM, UNLP, UPO, Valencia 2); "Beer-Lambert": 8 in 1 document (Uniandes, Colombia); es.wikipedia title is "Ley de Beer-Lambert" (redirects from Lambert-Beer, Beer); "Lambert-Bouguer-Beer": 4 in UNAM, 3 in Uniandes. The weak pattern is that Spain and Mexico say Lambert-Beer, with Wikipedia the opposite order.
4. **absorbancia vs densidad óptica:** "absorbancia" in every document (over 190 occurrences); "densidad óptica" 0 in the PDFs counted; es.wikipedia "Absorbancia" lead says "a veces, absorbencia" and mentions densidad óptica as interchangeable.
5. **Intersystem crossing.** "cruce intersistemas/intersistema": Valencia 2, Veracruzana 2; "cruce entre sistemas": UNLP textbook 5, Murcia 1. es.wikipedia: "Cruce intersistema" exists; "Cruce entre sistemas" is missing. The brief's candidate "cruce entre sistemas" is therefore the weaker form in Wikipedia but the form in Argentina (5 occurrences, one source).
6. **Shielding.** "apantallamiento" everywhere (UNED 29, UNLP 14, EHU 4, Valencia 2); "blindaje" 0 found; Mexican school-level notes use "desprotegido" (Chapingo 11) where Spain uses "desapantallado" (UNED 5). es.wikipedia "Apantallamiento" and "Constante de apantallamiento" are missing as pages.
7. **Spin.** "espín" (accented) in UNED (90+72), Chapingo 71, UNLP 48; "spin" (unaccented) in EHU 13, UNED 2, germn.rseq 12 (the RSEQ NMR group). es.wikipedia has "Espín" (ok), "Espín nuclear" (missing). RAE lists "espín" (snippet only).
8. **Rotational temperature.** "temperatura rotacional" (UNLP 2, UNAM 1), "temperatura característica rotacional / de rotación" (Valencia 3). es.wikipedia "Temperatura rotacional" missing. Same pattern for vibrational: "temperatura vibracional" (UNLP 5, UNAM 1); "Temperatura vibracional" es.wikipedia missing.
9. **Symmetry species.** "especies de simetría" 14 in the UNSL slides (Argentina), 2 in the UNAM group-theory text; Alcalá, Murcia, UGR, Alicante, UNAM symmetry notes: "representación irreducible" only. es.wikipedia: "Especie de simetría" missing; "Representación irreducible" ok.
10. **Symmetric top.** "peonza simétrica" / "trompo simétrico" in Valencia (V3: 3, V4: 2) and Murcia (1); "rotor simétrico" in UNLP (not counted by name); es.wikipedia: "Peonza simétrica", "Trompo simétrico", "Rotor simétrico" all missing. "Rotor rígido" ok on es.wikipedia (UNLP 26, UNAM 2).
11. **Partition function.** "función de partición" universal: Valencia 5 files 150+, UNLP 75+53, UNAM 89 in one file, UGR 32, UBA 3. es.wikipedia "Función de partición" is a disambiguation page. "Función de reparto" 0 found; "suma de estados" 0 found.
12. **Planck constant.** "constante de Planck reducida" 0 occurrences in the 50 documents; "h barra" 3 (UNLP) occurrences. es.wikipedia: "Constante de Planck reducida" missing, redirects exist for "Constante reducida de Planck" and "Constante de Dirac" (to "Constante de Planck"). So the form exists in Wikipedia (redirect only), is rare in notes, and every note writes ħ without naming it.

## Term table

Columns: English term | section | Spanish candidate(s) | region | evidence | confidence.
"mem" means from memory, not verified. Sources are the codes above. Where WP is not mentioned I did not check a title.

### Chapter 21

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| symmetry operation | 21.01 | operación de simetría | all | WP missing (title); mem; "operaciones de simetría" in UNSL, UGRm, UAH (seen in snippets/text, not counted) | high |
| symmetry element | 21.01 | elemento de simetría | all | WP missing; mem; used in UNAM N7 (seen, not counted) | high |
| identity | 21.01 | identidad (operación identidad) | all | mem; WP "Elemento identidad" redirects to "Elemento neutro" (math) | medium |
| rotation axis | 21.01 | eje de rotación; eje de simetría de orden n | all | WP "Eje de rotación" redirects to "Movimiento de rotación"; mem otherwise | high |
| principal axis | 21.01 | eje principal | all | WP "Eje principal" redirects to "Dirección principal" (different topic); mem | medium |
| mirror plane | 21.01 | plano de simetría; plano especular | all | WP "Plano de simetría" redirects to "Eje de simetría"; "Plano especular" missing; mem | medium |
| inversion | 21.01 | inversión | all | mem; WP "Inversión (química)" missing | medium |
| center of inversion | 21.01 | centro de inversión | all | mem; WP "Centro de inversión" missing | high |
| improper rotation | 21.01 | rotación impropia; eje de rotación-reflexión (S_n) | all | WP "Rotación impropia" ok; mem for the alternative | high |
| group | 21.01 | grupo | all | WP "Grupo (matemática)" ok | high |
| point group | 21.01 | grupo puntual | all | WP "Grupo puntual" ok (lead: "un grupo de simetrías geométricas"); N7 6, N8 1, UGRm 4, UNSL 1; WP "Grupo de simetría" also ok | high |
| chiral | 21.01 | quiral | all | WP "Quiralidad (química)" ok | high |
| enantiomers | 21.01 | enantiómeros | all | WP "Enantiómero" ok | high |
| matrix representative | 21.02 | matriz representativa; matriz de la representación | all | mem, not verified; UNSL/UNAM N9 use "matrices de representación" (seen, not counted) | low |
| basis | 21.02 | base | all | mem | high |
| representation | 21.02 | representación | all | WP "Representación de grupo" ok | high |
| character | 21.02 | carácter (pl. caracteres) | all | "tabla de caracteres" counts below; mem for singular | high |
| class | 21.02 | clase (clases de conjugación) | all | WP "Clase de conjugación" redirects to "Conjugación (teoría de grupos)"; UNAM text N9 mentions clases (seen, not counted) | medium |
| irreducible representation | 21.02 | representación irreducible | all | WP ok; N9 29, AH 5, N7 8, N8 3, UNSL 11, UGRm 1 | high |
| reducible representation | 21.02 | representación reducible | all | mem; seen with "irreducible" in UGRm snippet | high |
| symmetry species | 21.02 | especie de simetría; (representación irreducible) | Argentina (UNSL), Mexico (UNAM text, "algunas veces") | UNSL 14, N9 2; WP "Especie de simetría" missing; absent in AH, LU, UGRm, N7, N8 | medium |
| character table | 21.02 | tabla de caracteres | all | WP "Tabla de caracteres" **missing**; N7 18, N8 4, UNSL 11, N9 5, AH 1, LU 1, UGRm 1 | high |
| totally symmetric species | 21.02 | especie totalmente simétrica; representación totalmente simétrica | all | mem, not verified | medium |
| reduction formula | 21.02 | fórmula de reducción | all | mem; "teorema/fórmula de reducción" not counted | medium |
| direct product | 21.03 | producto directo | all | WP "Producto directo" ok; UNSL slide asks "qué especies de simetría abarca el producto" | high |
| symmetry-adapted linear combination | 21.03 | combinación lineal adaptada por simetría (CLAS); (SALC in English) | all | mem; not verified in sources | low |
| normal mode | 21.03 | modo normal (de vibración) | all | WP "Modo normal" ok; AH 29, LU 18, UPO 6, N9 34, UGR 1 | high |
| infrared active | 21.03 | activo en el infrarrojo; activo en IR | all | mem; UAH/UPO use "activo" (seen in snippets) | high |
| Raman active | 21.03 | activo en Raman | all | mem; AH "Raman" 4 | high |
| forbidden transition | 21.03 | transición prohibida; transición no permitida | Spain/Latin America | WP "Transición prohibida" missing; mem | medium |

### Chapter 22

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| absorption | 22.01 | absorción | all | WP "Absorción (óptica)" ok | high |
| stimulated emission | 22.01 | emisión estimulada; emisión inducida | all | WP "Emisión estimulada" redirects to "Emisión inducida" | medium |
| spontaneous emission | 22.01 | emisión espontánea | all | WP ok | high |
| Rayleigh scattering | 22.01 | dispersión de Rayleigh; esparcimiento de Rayleigh | Spain: dispersión; Argentina/Mexico: esparcimiento (UNLP 4) | WP "Dispersión de Rayleigh" ok | high |
| Raman scattering | 22.01 | dispersión Raman; efecto Raman | all | WP "Efecto Raman" ok, "Dispersión Raman" redirects to it; AH 4 | high |
| Beer-Lambert law | 22.01 | ley de Beer-Lambert; ley de Lambert-Beer | WP: Beer-Lambert; Spain, Mexico, Argentina notes: Lambert-Beer | WP "Ley de Beer-Lambert" ok, "Lambert-Beer" and "Beer" redirect; Lambert-Beer 15 occurrences in 6 distinct documents, Beer-Lambert 8 in 1 (Uniandes), "ley de Beer" 9 (Uniandes), 1 UNLP | medium |
| absorbance | 22.01 | absorbancia | all | WP "Absorbancia" ok; counted 190+ in 15 documents; "densidad óptica" 0 | high |
| molar absorption coefficient | 22.01 | coeficiente de absorción molar; absortividad molar; coeficiente de extinción molar | see finding 2 | WP "Coeficiente de absorción molar", "Absortividad molar", "Coeficiente de extinción molar" all **missing**; WP "Coeficiente de extinción" ok; counts in finding 2 | medium |
| transition dipole moment | 22.01 | momento dipolar de transición | all | WP "Momento dipolar de transición" missing; V7 2; UNSL 1 | high |
| gross selection rule | 22.01 | regla de selección general; regla de selección global | all | UAH snippet "regla global"; WP "Regla de selección" **missing** (and "Reglas de selección" missing); "regla de selección" total about 40 in 8 documents | medium |
| specific selection rule | 22.01 | regla de selección específica | all | mem, not verified | medium |
| line width | 22.01 | anchura de línea; ancho de línea | Spain: anchura; Latin America: ancho (mem) | WP "Anchura de línea" missing; counts not obtained ("ancho/anchura de línea" 0 in my sample by the regex) | low |
| Doppler broadening | 22.01 | ensanchamiento Doppler | all | WP "Ensanchamiento Doppler" ok; "ensanchamiento" 4 in UNED | high |
| lifetime broadening | 22.01 | ensanchamiento por tiempo de vida; ensanchamiento natural | all | WP "Ensanchamiento natural" missing; mem | low |
| natural line width | 22.01 | anchura natural de línea; ancho natural | all | mem | low |
| rotational spectrum | 22.02 | espectro rotacional; espectro de rotación | all | WP "Espectroscopía rotacional" ok (unaccented form missing); mem | high |
| rotational constant | 22.02 | constante rotacional | all | WP "Constante rotacional" missing; counted LIB 13, V3 17, N3 1, V4 1 | high |
| linear rotor | 22.02 | rotor lineal; rotador lineal | rotor: Spain, Argentina; rotador: UNLP physics (3) | rotor 32 in LIB; WP "Rotor rígido" ok | medium |
| symmetric rotor | 22.02 | rotor simétrico; peonza simétrica; trompo simétrico | peonza/trompo: Spain (V3 3, V4 2, LU 1) | WP all three missing; rotor simétrico not counted separately | medium |
| spherical rotor | 22.02 | rotor esférico; peonza esférica | mem | not verified | low |
| asymmetric rotor | 22.02 | rotor asimétrico; peonza asimétrica | mem | not verified | low |
| centrifugal distortion | 22.02 | distorsión centrífuga | all | WP missing; LIB 9; UVA TFG title (snippet) | high |
| centrifugal distortion constant | 22.02 | constante de distorsión centrífuga | all | LIB (UNLP: "constante de distorsión") and Lisbon snippet; mem otherwise | medium |
| fundamental | 22.03 | fundamental (banda fundamental); transición fundamental | all | mem, not verified | medium |
| anharmonicity | 22.03 | anarmonicidad; anharmonicidad (rare) | all | WP "Anarmonicidad" missing; LIB 1, LU 4, UNLP physics 1 | high |
| Morse potential | 22.03 | potencial de Morse | all | WP "Potencial de Morse" ok | high |
| anharmonicity constant | 22.03 | constante de anarmonicidad | all | mem | medium |
| overtones | 22.03 | sobretonos; armónicos (non-technical, avoid) | all | WP "Sobretono" ok; AH 8, LIB 13, LU 3 | high |
| hot band | 22.03 | banda caliente | all | AH 2; mem for others | medium |
| Birge-Sponer extrapolation | 22.03 | extrapolación de Birge-Sponer | all | WP missing; mem, not counted | medium |
| band origin | 22.04 | origen de banda | all | mem, not verified | medium |
| R branch | 22.04 | rama R | all | LIB 21 (R/P/Q), LU 2, UPO 1 | high |
| P branch | 22.04 | rama P | all | same | high |
| Q branch | 22.04 | rama Q | all | same | high |
| combination differences | 22.04 | diferencias de combinación | all | mem, not verified | medium |
| polarizability | 22.04 | polarizabilidad | all | WP "Polarizabilidad" ok; AH 4, UNED 2 | high |
| Stokes lines | 22.04 | líneas Stokes; bandas Stokes | all | mem, not verified | medium |
| anti-Stokes lines | 22.04 | líneas anti-Stokes | all | mem | medium |
| Raman shift | 22.04 | desplazamiento Raman | all | mem; WP missing | medium |
| rotational Raman spectrum | 22.04 | espectro Raman rotacional | all | mem | medium |
| vibrational Raman spectrum | 22.04 | espectro Raman vibracional | all | mem | medium |
| nuclear spin statistics | 22.04 | estadística del espín nuclear | all | mem; WP "Isómeros de espín del hidrógeno" missing | low |
| symmetric stretch | 22.05 | tensión simétrica (Spain); estiramiento simétrico (Latin America, mem) | Spain/Latin America | mem, not verified; no count | low |
| antisymmetric stretch | 22.05 | tensión antisimétrica; estiramiento antisimétrico | same | mem | low |
| exclusion rule | 22.05 | regla de exclusión mutua | all | WP "Principio de exclusión mutua" missing; mem | medium |
| group frequency | 22.05 | frecuencia de grupo; frecuencia característica | all | WP "Frecuencia de grupo" missing; mem | low |
| greenhouse gas | 22.05 | gas de efecto invernadero | all | WP "Gas de efecto invernadero" ok | high |

### Chapter 23

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| Laporte rule | 23.01 | regla de Laporte | all | WP "Regla de Laporte" missing; mem | medium |
| vibronic coupling | 23.01 | acoplamiento vibrónico | all | WP "Acoplamiento vibrónico" ok | high |
| vertical transition | 23.01 | transición vertical | all | mem | medium |
| Franck-Condon principle | 23.01 | principio de Franck-Condon | all | WP ok; LIB 3 | high |
| Franck-Condon factor | 23.01 | factor de Franck-Condon | all | WP redirects to "Principio de Franck-Condon" | high |
| vibrational progression | 23.01 | progresión vibracional | all | mem | medium |
| chromophore | 23.01 | cromóforo | all | WP "Cromóforo" ok; V9/V10 1 each | high |
| d-d transition | 23.01 | transición d-d | all | WP missing; mem | medium |
| charge-transfer transition | 23.01 | transición de transferencia de carga | all | WP "Transferencia de carga" missing; mem | medium |
| complementary color | 23.01 | color complementario | all | WP redirects to "Colores complementarios" | high |
| Jablonski diagram | 23.02 | diagrama de Jablonski | all | WP ok | high |
| vibrational relaxation | 23.02 | relajación vibracional | all | WP missing; mem | medium |
| internal conversion | 23.02 | conversión interna | all | WP ok; V7 2, UVX 2, LIB 7, MUR 1 | high |
| fluorescence | 23.02 | fluorescencia | all | WP ok; V7 41, LIB 11, UVX 4, MUR 7 | high |
| intersystem crossing | 23.02 | cruce intersistemas; cruce intersistema; cruce entre sistemas | intersistema(s): Valencia (2), Veracruzana (2); entre sistemas: UNLP (5), Murcia (1) | WP "Cruce intersistema" ok, "Cruce entre sistemas" missing, "Cruce intersistemas" missing | medium |
| phosphorescence | 23.02 | fosforescencia | all | WP ok; LIB 5, UVX 4 | high |
| Kasha's rule | 23.02 | regla de Kasha | all | WP "Regla de Kasha" ok | high |
| Stokes shift | 23.02 | desplazamiento de Stokes; corrimiento de Stokes | desplazamiento: LIB 2 | WP both "Desplazamiento de Stokes" and "Corrimiento de Stokes" missing | medium |
| mirror-image rule | 23.02 | regla de la imagen especular | all | mem, not verified | low |
| fluorescence lifetime | 23.02 | tiempo de vida de fluorescencia | all | mem; "tiempo de vida" vs "vida media" not counted | medium |
| quantum yield | 23.02 | rendimiento cuántico; eficiencia cuántica (rare) | all | WP "Rendimiento cuántico" ok; MUR 2 | high |
| quenching | 23.02 | extinción (quenching); apagamiento | all | WP "Quenching" redirects to "Quenching (fluorescencia)"; V7 uses the English "quenching" (8 with regex incl. desactivación); "Extinción de fluorescencia" missing | medium |
| Stern-Volmer equation | 23.02 | ecuación de Stern-Volmer | all | WP missing; mem | medium |
| Förster resonance energy transfer | 23.02 | transferencia de energía por resonancia de Förster (FRET) | all | WP "Transferencia de energía por resonancia de Förster" ok | high |
| Förster distance | 23.02 | distancia de Förster; radio de Förster | all | mem | medium |
| population inversion | 23.03 | inversión de población | all | WP ok | high |
| pumping | 23.03 | bombeo | all | WP "Bombeo óptico" ok; LIB: bombeo (regex count not reported) | high |
| three-level laser | 23.03 | láser de tres niveles | all | WP "Láser" ok; "Láser de cuatro niveles" missing; mem | high |
| metastable level | 23.03 | nivel metaestable | all | WP "Estado metaestable" redirects to "Metaestabilidad"; LIB 3 | high |
| four-level laser | 23.03 | láser de cuatro niveles | all | mem | high |
| coherent light | 23.03 | luz coherente | all | WP "Coherencia (física)" redirects to "Luz coherente"; LIB 2 | high |
| monochromatic light | 23.03 | luz monocromática | all | WP "Luz monocromática" ok; LIB 10 | high |
| photochemical reaction | 23.03 | reacción fotoquímica | all | WP "Fotoquímica" ok | high |
| primary quantum yield | 23.03 | rendimiento cuántico primario | all | mem | medium |
| chemical actinometer | 23.03 | actinómetro químico | all | WP "Actinometría" missing; mem | medium |
| Chapman cycle | 23.03 | ciclo de Chapman | all | WP "Ciclo ozono-oxígeno" (lead: "ciclo Chapman"); "Ciclo de Chapman" redirects there | high |
| photoisomerization | 23.03 | fotoisomerización | all | WP missing; mem | medium |

### Chapter 24

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| nuclear spin | 24.01 | espín nuclear | all | WP "Espín nuclear" missing, "Espín" ok; accented "espín" 48 (LIB), 90 (UNED), 71 (CH); "spin" 13 (EHU) | high |
| nuclear spin quantum number | 24.01 | número cuántico de espín nuclear | all | WP missing; mem | medium |
| nuclear magneton | 24.01 | magnetón nuclear | all | WP "Magnetón nuclear" ok | high |
| nuclear g-factor | 24.01 | factor g nuclear | all | WP "Factor g" missing; mem | medium |
| magnetogyric ratio | 24.01 | razón giromagnética; relación giromagnética; cociente giromagnético | relación: UNED 2, WP page "Relación giromagnética" ok | WP "Razón giromagnética" missing | medium |
| resonance condition | 24.01 | condición de resonancia | all | mem | high |
| nuclear magnetic resonance | 24.01 | resonancia magnética nuclear (RMN) | all | WP ok | high |
| precession | 24.01 | precesión | all | WP "Precesión" ok | high |
| Larmor frequency | 24.01 | frecuencia de Larmor | all | WP "Frecuencia de Larmor" missing; "Precesión de Larmor" ok | high |
| shielding constant | 24.02 | constante de apantallamiento | all | WP missing; V9/V10 1 each, LIB 3, UNED 4 | high |
| chemical shift | 24.02 | desplazamiento químico | all | WP "Desplazamiento químico" ok; UNED 47, CH 34, EHU 7, GERMN 8, UNED/CH | high |
| deshielded | 24.02 | desapantallado (Spain); desprotegido (Mexico, school level) | Spain vs Mexico | desapantallado UNED 5, EHU 2; desprotegido CH 11; "blindaje" 0 | medium |
| spin-spin coupling | 24.02 | acoplamiento espín-espín | all | WP missing; UNED 8, CH 11 | high |
| coupling constant | 24.02 | constante de acoplamiento | all | WP "Constante de acoplamiento" ok but means the general physics coupling constant g; UNED 49, CH 11, GERMN 6, EHU 2, LIB 2 | high |
| multiplet | 24.02 | multiplete | all | WP "Multiplete" missing; UNED 7, GERMN 2 | high |
| chemically equivalent | 24.02 | químicamente equivalente | all | WP "Equivalencia química" missing; mem | medium |
| magnetically equivalent | 24.02 | magnéticamente equivalente | all | mem | medium |
| second-order spectrum | 24.02 | espectro de segundo orden | all | mem | high |
| first-order spectrum | 24.02 | espectro de primer orden | all | mem | high |
| chemical exchange | 24.02 | intercambio químico | all | mem | medium |
| coalescence | 24.02 | coalescencia | all | mem | high |
| net magnetization | 24.03 | magnetización neta | all | WP "Magnetización" ok | high |
| radio-frequency pulse | 24.03 | pulso de radiofrecuencia | all | mem | high |
| rotating frame | 24.03 | sistema de referencia rotante; sistema rotatorio | all | WP "Sistema de referencia rotante" (checked in first batch; the summary did not list it, treat as unchecked); mem | low |
| 90° pulse | 24.03 | pulso de 90° | all | mem | high |
| 180° pulse | 24.03 | pulso de 180° | all | mem | high |
| free-induction decay | 24.03 | decaimiento libre de inducción (FID) | all | WP "Decaimiento libre de inducción" missing; mem | medium |
| Fourier transform | 24.03 | transformada de Fourier | all | WP ok | high |
| longitudinal relaxation | 24.03 | relajación longitudinal; relajación espín-red | all | WP "Relajación espín-red" missing; "Relajación (RMN)" redirects to "Relajación (resonancia magnética nuclear)"; UNED 8 | high |
| transverse relaxation | 24.03 | relajación transversal; relajación espín-espín | all | WP missing; UNED 9 | high |
| spin echo | 24.03 | eco de espín | all | WP "Eco de espín" ok; LIB 2 | high |
| inversion recovery | 24.03 | inversión-recuperación | all | mem | medium |
| magnetic resonance imaging | 24.03 | imagen por resonancia magnética (IRM, MRI) | Spain: RM, resonancia magnética; Latin America: IRM, MRI | WP "Imagen por resonancia magnética" ok | high |
| field gradient | 24.03 | gradiente de campo | all | WP missing; mem | medium |
| contrast agent | 24.03 | medio de contraste; agente de contraste | Spain: medio de contraste; Latin America: agente de contraste (mem) | not verified | low |
| g-value | 24.03 | valor g; factor g | all | mem | medium |
| electron paramagnetic resonance | 24.03 | resonancia paramagnética electrónica (RPE); resonancia de espín electrónico (REE, ESR) | Spain: RPE; Latin America: EPR, RPE | WP "Resonancia paramagnética electrónica" ok; "Resonancia de espín electrónico" redirects to it | high |
| hyperfine coupling | 24.03 | acoplamiento hiperfino; interacción hiperfina | all | WP "Interacción hiperfina" redirects to "Transición hiperfina"; "Estructura hiperfina" also | medium |
| hyperfine coupling constant | 24.03 | constante de acoplamiento hiperfino | all | LIB 1 for "hiperfin"; mem | medium |
| spin label | 24.03 | marcador de espín; marca de espín | all | WP "Marcaje de espín" missing; mem | low |

### Chapter 25

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| configuration | 25.01 | configuración | all | WP "Configuración (física)" missing; mem | medium |
| weight | 25.01 | peso (de una configuración); peso estadístico | all | mem; not verified in sources | medium |
| most probable configuration | 25.01 | configuración más probable | all | mem | high |
| Lagrange multipliers | 25.01 | multiplicadores de Lagrange | all | WP "Multiplicadores de Lagrange" ok; V1 2, N2 2, 3 more in L-/UNAM files | high |
| Boltzmann distribution | 25.01 | distribución de Boltzmann; ley de distribución de Boltzmann | all | WP "Distribución de Boltzmann" ok (lead: "también llamado distribución de Gibbs"); V1 2, UNLP libro 8+12, UNED 5+3, AH 1+1 | high |
| partition function | 25.02 | función de partición | all | WP "Función de partición" is a disambiguation page; "función de reparto" 0, "suma de estados" 0; V1-V5 150+, UNLP 53+75, N3 89, G 32, UBA 3 | high |
| molecular partition function | 25.02 | función de partición molecular | all | UV (V2) heading "Función de Partición Molecular"; mem | high |
| electronic partition function | 25.02 | función de partición electrónica | all | N3 slide section; mem | high |
| characteristic vibrational temperature | 25.02 | temperatura característica vibracional; temperatura vibracional | temperatura vibracional: UNLP 5, UNAM 1; WP missing | counts from LIB, N3 | medium |
| vibrational partition function | 25.02 | función de partición vibracional | all | N3 | high |
| thermal wavelength | 25.03 | longitud de onda térmica; longitud de onda térmica de De Broglie | all | WP "Longitud de onda térmica de De Broglie" ok, "Longitud de onda térmica" redirects to it; L1-L3 1 each | high |
| translational partition function | 25.03 | función de partición traslacional; (traslacional, not translacional) | all | N3 | high |
| rotational partition function | 25.03 | función de partición rotacional | all | N3, V3 | high |
| characteristic rotational temperature | 25.03 | temperatura rotacional; temperatura característica rotacional (de rotación) | rotacional: UNLP 2, UNAM 1; característica: Valencia V2 1, V3 2 | WP "Temperatura rotacional" missing | medium |
| symmetry number | 25.03 | número de simetría | all | WP "Número de simetría" redirects to "Orden de simetría"; V2 2, V4 2, N3 2, LIB 2 | high |
| para-hydrogen | 25.03 | parahidrógeno | all | WP "Parahidrógeno" and "Ortohidrógeno" missing in the title list; mem | medium |
| ortho-hydrogen | 25.03 | ortohidrógeno | all | same | medium |
| mean energy | 25.04 | energía media; energía promedio | Spain: media; Latin America: promedio (mem) | V1 uses "promedio" ("energía promedio", seen); not counted | medium |
| equipartition theorem | 25.04 | teorema de equipartición | all | WP "Teorema de equipartición" ok; L1-L3 7, LIB 6, V2 1 | high |
| Schottky heat capacity | 25.04 | capacidad calorífica de Schottky; anomalía de Schottky | all | WP "Anomalía de Schottky" ok | medium |

### Chapter 26

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| ensemble | 26.01 | colectividad; colectivo; ensamble; conjunto | **split**: see finding 1 | WP "Colectividad estadística" ok (lead names "ensamble estadístico, ensamble"), "Conjunto estadístico" missing, "Ensemble" not found; V1 colectivo 37, V2 13; G1-G3 colectividad 99; L1-L3 ensamble 18, UBA 15, BU 9, N1 body about 14; N1 conjunto about 3 | low |
| canonical ensemble | 26.01 | colectividad canónica; colectivo canónico; ensamble canónico; conjunto canónico | same | WP "Colectividad canónica" ok (lead: "también llamada colectivo canónico o ensamble canónico"); "Ensamble canónico" and "Conjunto canónico" redirect to it; colectividad canónica 31 (UGR), ensamble canónico 18 (UNLP) + 1 (UNAM), colectivo canónico (V1 heading), conjunto canónico (UNAM slides) | low |
| canonical partition function | 26.01 | función de partición canónica | all | V1 heading "Función de Partición Canónica"; L1 "función de partición canónica"; G3 | high |
| statistical entropy | 26.02 | entropía estadística | all | WP both "Entropía estadística" and "Entropía (mecánica estadística)" missing; mem | medium |
| Sackur-Tetrode equation | 26.02 | ecuación de Sackur-Tetrode | all | WP ok; LIB 3 | high |
| standard molar partition function | 26.03 | función de partición molar estándar | all | mem, not verified | low |

### Chapter 27

| English term | § | Spanish candidate(s) | Region | Evidence | Conf. |
| --- | --- | --- | --- | --- | --- |
| Transition-state theory | 27.01 | teoría del estado de transición; teoría del complejo activado | all | WP "Teoría del estado de transición" ok (lead names "teoría del complejo activado" and "teoría de velocidades absolutas"); estado de transición: V5 12, V6 5, CUY 11, LIB 5, N10; complejo activado: V5 1, V6 1, LIB 8 | high |
| transmission coefficient | 27.01 | coeficiente de transmisión | all | WP "Coeficiente de transmisión" ok (not necessarily this meaning); V5 1, V6 1, CUY 2 | high |
| primary isotope effect | 27.02 | efecto isotópico primario | all | WP "Efecto isotópico cinético" ok, "Efecto isotópico" ok | high |
| secondary isotope effect | 27.02 | efecto isotópico secundario | all | same | high |

### Terms asked about in the brief but not in this input

| English term | Spanish candidate(s) | Evidence | Conf. |
| --- | --- | --- | --- |
| reduced Planck constant | constante de Planck reducida; h barra; constante de Dirac | WP "Constante de Planck reducida" missing; redirects exist for "Constante reducida de Planck", "Constante de Dirac" to "Constante de Planck"; 0 in 50 documents; "h barra" 3 (UNLP) | low |
| density of optical (optical density) | densidad óptica | WP "Densidad óptica" ok; 0 occurrences in the 50 PDFs | medium |
| rotational temperature | see Chapter 25 | | |

## Questions for a native Spanish-speaking chemist (at most 15)

1. For "ensemble" in a chemistry course: which would your students hear, "colectividad", "colectivo", "ensamble" or "conjunto"? Would a Spanish reader find "ensamble" odd, and a Mexican or Argentine reader find "colectividad" odd?
2. "cruce intersistemas", "cruce intersistema" or "cruce entre sistemas": which is standard where you teach?
3. For epsilon: "coeficiente de absorción molar", "absortividad molar" or "coeficiente de extinción molar". Is the choice tied to analytical versus physical chemistry?
4. "ley de Lambert-Beer" or "ley de Beer-Lambert"?
5. Should "espín" be written with an accent in a textbook, and is the plural "espines" natural? (RAE lists "espín"; I could not open a Fundéu page.)
6. "apantallamiento" or "blindaje" for NMR shielding, and "desapantallado" or "desprotegido" for deshielded?
7. "temperatura rotacional" or "temperatura característica rotacional (de rotación)" for the rotational temperature?
8. For symmetric top: "rotor simétrico", "peonza simétrica" or "trompo simétrico"? Does "rotor" or "rotador" sound normal to your students?
9. "especie de simetría": does it sound normal, or would students only say "representación irreducible"?
10. Does "función de partición" have any competitor ("función de reparto", "suma de estados") in your country, old or new?
11. "constante de Planck reducida", "h barra" or "constante de Dirac": which do you say aloud when you teach?
12. "tensión simétrica" (Spain, infrared spectroscopy) or "estiramiento simétrico" for the symmetric stretch?
13. "anchura de línea" or "ancho de línea"; "tiempo de vida" or "vida media" for lifetime?
14. "quenching": do students say "extinción", "apagamiento" or the English word?
15. "medio de contraste" or "agente de contraste" for MRI, and "RPE", "EPR" or "RSE" for electron paramagnetic resonance?
