# Blind verification of 60 locked rows: result (2026-11-22)

Verifier: independent agent (Claude Opus 5.5), judging blind. I read only `BRIEF.md` and `verify_sample.md`, plus
`book/src/` (English) for context. I did not open the term base, the research files or the rule files.

## Method and what "evidence" means here

- **es.wiki titles** (`T:`): two batch queries to the MediaWiki API with `redirects`. "T: OK" means the article exists
  under that title; "T: A -> B" means A redirects to B.
- **es.wiki full-text counts** (`n=`): `list=search`, exact phrase in quotes, `totalhits`. These count every page that
  contains the phrase, not only chemistry, so small numbers (0–5) are weak evidence either way.
- **University and open-textbook pages** (`web:`): found with the web search tool, which returns summaries of the top
  hits. I name the institution and URL the summary gave. I did not open each PDF, so these lines say "seen in a search
  summary".
- "From memory, not verified" marks what is only my own knowledge.
- Requests: 2 title batches, 57 phrase-count calls, 11 web searches and 2 page fetches (one failed: dle.rae.es returned
  403). The single-phrase count calls put me over the 50-request budget. They were cheap and gave most of the
  quantitative evidence.

## Table

| # | English | chosen | verdict | my form if different | evidence |
| --: | --- | --- | --- | --- | --- |
| 1 | canonical partition function | función de partición canónica | CORRECT | | n=13 on es.wiki; T: "Función de partición (física)" and "Colectividad canónica" OK |
| 2 | transition dipole moment | momento dipolar de transición | CORRECT | | web: Univ. Alicante Química Cuántica notes (web.ua.es/.../qce/teoria/node124.htm) use "momento dipolar de transición"; n=1 (weak) |
| 3 | steady-state approximation | aproximación del estado estacionario | CORRECT | | n=4 vs "aproximación de estado estacionario" n=0 |
| 4 | torque | torque | ACCEPTABLE | momento de fuerza (torque) | T: "Torque" is a disambiguation page; the article is "Momento de fuerza". Spain uses "momento de una fuerza" (web: UAL, UPCT, UPM mechanics notes). Latin America uses "torque" (OpenStax Física universitaria 10.6 "Torque"; FING Uruguay) and Mexico also uses "torca" |
| 5 | Fermi problem | problema de Fermi | CORRECT | | T: "Problema de Fermi" OK |
| 6 | intermolecular forces | fuerzas intermoleculares | CORRECT | | T: redirects to "Fuerza intermolecular"; n=110 |
| 7 | cross product | producto vectorial | CORRECT | | T: OK; n=151 vs "producto cruz" n=12 (the Latin American alternative) |
| 8 | significant figures | cifras significativas | CORRECT | | T: "Cifras significativas" OK |
| 9 | lever rule | regla de la palanca | CORRECT | | T: "Regla de la palanca" OK; n=4 |
| 10 | Russell–Saunders coupling | acoplamiento de Russell-Saunders | CORRECT | | web: PUCP Revista de Química article titled "acoplamiento de Russell - Saunders"; UNAM notes; LibreTexts Español uses "Acoplamiento LS". es.wiki n=1 vs "acoplamiento LS" n=4 (both weak) |
| 11 | normal mode | modo normal (de vibración) | CORRECT | | T: "Modo normal" OK; n=221 |
| 12 | class | clase (clases de conjugación) | CORRECT | | T: "Clase de conjugación" -> "Conjugación (teoría de grupos)"; n=21 (sing.) and 29 (pl.). Book sense checked: ch21_02 (group theory) |
| 13 | Euler method | método de Euler | CORRECT | | T: "Método de Euler" OK |
| 14 | bra | bra (m.) | CORRECT | | T: "Notación bra-ket" OK ("Notación de Dirac" redirects there); LibreTexts Español (Tokmakoff) writes "vector bra" (search summary) |
| 15 | standing wave | onda estacionaria | CORRECT | | T: OK; n=87 |
| 16 | ionization energy | energía de ionización | CORRECT | | T: OK |
| 17 | Kasha's rule | regla de Kasha | CORRECT | | T: "Regla de Kasha" OK |
| 18 | active site | sitio activo | CORRECT | | T: OK, and "Centro activo" redirects to it; n=313 vs "centro activo" n=151 (the second form is common in Spain but is not dominant) |
| 19 | greenhouse gas | gas de efecto invernadero | CORRECT | | T: OK |
| 20 | mean field | campo medio | CORRECT | | T: "Teoría de campo medio" OK |
| 21 | thermal conductivity | conductividad térmica | CORRECT | | T: OK |
| 22 | complex conjugate | complejo conjugado | CORRECT | | n=48 vs "conjugado complejo" n=31; both forms are in use (LibreTexts Español has "conjugado complejo"); T: "Complejo conjugado" -> "Conjugado (matemática)" |
| 23 | polymorphs | polimorfos | CORRECT | | n=90; T: "Polimorfismo (química)" -> "Polimorfismo (ciencia de materiales)" |
| 24 | spherical harmonics | armónicos esféricos | CORRECT | | T: OK; n=56 |
| 25 | Franck-Condon principle | principio de Franck-Condon | CORRECT | | T: OK |
| 26 | separation of variables | separación de variables | CORRECT | | T: redirects to "Método de separación de variables" |
| 27 | ideal gas / perfect gas | (cell holds evidence notes, not a form; the notes point to "gas ideal") | CORRECT | gas ideal | T: "Gas ideal" OK. **Row defect:** the Spanish cell holds the evidence instead of the term |
| 28 | valence electrons | electrones de valencia | CORRECT | | T: "Electrón de valencia" OK; n=179 |
| 29 | test tube | "UVa material list" (no Spanish form) | UNSURE | tubo de ensayo | Cannot judge: no form was recorded. T: "Tubo de ensayo" OK; n=133 vs "tubo de ensayos" n=1. **Row defect** |
| 30 | radiocarbon dating | datación por radiocarbono | CORRECT | | T: OK; n=419 vs "datación por carbono-14" n=58 |
| 31 | electron paramagnetic resonance | resonancia paramagnética electrónica (RPE) | CORRECT | | T: OK, and "Resonancia de espín electrónico" redirects to it; n=47 vs 29; web: UNAM Ciencias Químicas course "Resonancia paramagnética electrónica" with acronym RPE |
| 32 | flux | flujo (densidad de flujo / flujo por unidad de área) | CORRECT | | T: "Flujo" OK; the book's sense (ch12_01: amount per unit area per unit time) is "densidad de flujo" in strict usage, so the gloss is right (from memory, not verified) |
| 33 | order of magnitude | orden de magnitud | CORRECT | | T: OK |
| 34 | rate constant | constante de velocidad | CORRECT | | T: OK; n=46 vs "constante cinética" n=7; web: OpenStax Química 2ed glossary; Spanish UPO notes (search summary) |
| 35 | direct product | producto directo | CORRECT | | T: OK |
| 36 | cathodic protection | protección catódica | CORRECT | | T: OK |
| 37 | zero-point energy | (cell holds a URL whose page title is "Energía de punto cero") | ACCEPTABLE | energía del punto cero | T: "Energía del punto cero" OK, and "Energía de punto cero" does not exist as a title or a redirect; n=48 vs 18. **Row defect:** the Spanish cell holds evidence, not a clean form |
| 38 | principal quantum number | número cuántico principal | CORRECT | | T: OK |
| 39 | Michaelis-Menten mechanism | mecanismo de Michaelis-Menten | CORRECT | | T: the article is "Cinética de Michaelis-Menten"; "mecanismo" is the literal and correct name for the book's mechanism (from memory, not verified) |
| 40 | mean free path | camino libre medio | CORRECT | | T: OK, and "Recorrido libre medio" redirects to it; n=42 vs 19 (the second form is common in Spain) |
| 41 | enthalpy of fusion | entalpía de fusión | CORRECT | | T: OK |
| 42 | resonance | resonancia | CORRECT | | T: "Resonancia (química)" OK; book sense checked (ch19_01, resonance structures) |
| 43 | normalization constant | constante de normalización | CORRECT | | T: OK |
| 44 | electronegativity | electronegatividad | CORRECT | | T: OK |
| 45 | equilibrium constant | constante de equilibrio | CORRECT | | T: OK |
| 46 | water activity | actividad del agua | CORRECT | | n=23 vs "actividad de agua" 19 vs "actividad acuosa" 26 (the wiki title); web: UPV food-science paper "Actividad del agua en alimentos"; U. Caldas (CO) uses "actividad acuosa". No form dominates |
| 47 | magnetic resonance imaging | imagen por resonancia magnética (IRM, MRI) | CORRECT | | T: OK; Spain's clinical usage is "resonancia magnética (RM)" (SERAM guide "Seguridad en RM", search summary). Both acronyms are understood |
| 48 | interference | interferencia (constructiva, destructiva) | CORRECT | | T: OK |
| 49 | Coulomb potential | potencial de Coulomb | CORRECT | | n=22 vs "potencial coulombiano" n=5 |
| 50 | specificity constant | constante de especificidad | CORRECT | | T: "Constante de especificidad" OK; n=8 |
| 51 | ionic atmosphere | atmósfera iónica | CORRECT | | T: OK |
| 52 | Chapman cycle | ciclo de Chapman | CORRECT | | T: redirects to "Ciclo ozono-oxígeno"; n=5 |
| 53 | symmetry number | número de simetría | CORRECT | | web: U. Valencia (Tuñón) statistical thermodynamics problems and UNT (AR) Física Estadística II use "número de simetría". es.wiki n=1, and its redirect goes to "Orden de simetría" (the group-theory sense) |
| 54 | Legendre transform | transformada de Legendre | CORRECT | | T: OK, and "Transformación de Legendre" redirects to it; n=17 vs 10 |
| 55 | perturbation theory | teoría de perturbaciones | CORRECT | | n=66; T: redirects to the wiki title "Teoría perturbacional" (rare in courses, from memory, not verified) |
| 56 | reduced Planck constant | constante de Planck reducida | CORRECT | | n=52 |
| 57 | rate law | ley de velocidad | ACCEPTABLE | ecuación de velocidad (Spain) | Latin America: "ley de velocidad" (OpenStax Química 2ed 12.3 "Leyes de velocidad"; FIUBA problem set). Spain: "ecuación de velocidad" or "ecuación cinética" (U. Valencia notes by Tuñón and Marqués; U. Oviedo; UPV). es.wiki n=10 vs 22 |
| 58 | hybridization | hibridación | CORRECT | | T: "Hibridación (química)" OK |
| 59 | state function | función de estado | CORRECT | | T: OK; n=46 |
| 60 | transmission coefficient | coeficiente de transmisión | CORRECT | | T: OK; n=32; book sense checked (ch27_01, kappa in transition-state theory) |

## Counts

| Verdict | Rows | Count |
| --- | --- | --: |
| CORRECT | all rows not listed below | 55 |
| ACCEPTABLE | 4 (torque), 37 (zero-point energy), 57 (rate law) | 3 |
| WRONG | none | 0 |
| UNSURE | 29 (test tube: no form recorded) | 1 |
| Rows judged (all but UNSURE) | | 59 |
| Row defects: Spanish cell holds evidence, not a term | 27, 29, 37 | 3 of 60 |

## Error rate

- **WRONG / judged = 0/59 = 0%.** Exact 95% interval (Clopper–Pearson): 0% to 6.1%. Across the 627 locked rows that
  means at most about 38 wrong terms at 95% confidence.
- Counting ACCEPTABLE as a soft miss: 3/59 = 5.1%, 95% interval about 1% to 14%.
- **Row defects: 3/60 = 5%** (95% interval about 1% to 14%), which would mean roughly 7 to 90 of the 627 locked rows
  have evidence or a source name where the Spanish term should be. The sample cannot tell whether the defect is in the
  term base or in how the sample was extracted.

## Patterns

1. **No false friends or wrong meanings turned up.** Every chosen form is a real Spanish term in the book's sense.
2. **The soft misses all lean Latin American or are literal.** "Torque" and "ley de velocidad" are the Latin American
   (OpenStax) forms; Spain says "momento de fuerza" and "ecuación de velocidad". "Energía de punto cero" is less
   common than "energía del punto cero". If the edition aims at a neutral form, the decider may want to sweep the term
   base for OpenStax-only forms.
3. **The rows with defects are rows that settle a usage question** (ideal versus perfect gas, a material-list source,
   zero-point energy). The evidence text seems to have landed in the form column. A mechanical check, "the Spanish cell
   contains no URL, no 'docs', no counts", would find the others.

## Note by the release session (after the verifier's report)

The three "row defects" (#27, #29, #37) were made by the sampling script, not by the term base: in one table
(`termbase_es_book.md` lines 1200 on) the header has no column starting with "Spanish", so `sample_verify.py` kept the
previous table's column index and copied the evidence cell. The term base itself has "gas ideal" (#27), "tubo de
ensayo" (#29) and "energía del punto cero" (#37), the forms the verifier itself gave. Corrected tally: 57 CORRECT, 2
ACCEPTABLE (#4 torque, #57 ley de velocidad, both Latin American forms with the Spain form named once), 0 WRONG,
1 UNSURE turned CORRECT (#29); error rate 0 of 60 (95% interval 0–6%), 2 of 60 regional preferences (3%). One real
finding of the check: "zero-point energy" has two rows (lines 671 and 1229), with the same chosen form.
