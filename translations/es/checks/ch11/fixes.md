# Chapter 11 fixes (Spanish)

- **Fixer:** Spanish fix applier for Chapter 11, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/fixer_es.md` version 1. Date 2026-11-24.
- **Input:** `checks/ch11/check_flags.md` (44 flags: 1 error, 30 should-fix, 13 suggestions) and the orchestrator's
  decisions on the checker's five "for OS" items and three "source wording?" items (below).
- **Method:** a Python script replaced each Now string with its Proposed string (every Now string found exactly once;
  line endings kept). Every replaced sentence read once afterwards. No earlier fixer run (all Chapter 11 files
  untracked, no `fixes.md`).

## Orchestrator decisions applied

1. **Rate equation (E32).** The English "rate equation" (the differential equation) is now *ecuación diferencial de
   velocidad* (term-base row added by the orchestrator): `src/ch11_03.tex` l. 86, 132, 231, 242, 247, 281;
   `src/ch11_03_practice.tex` l. 53, 56 (singular and plural). No other *ecuación de velocidad* is left in Chapter 11
   (multi-line search).
2. **Saddle point.** The pass of the potential-energy surface (and of the Gibbs-energy profiles in 11.2) is now *punto
   de silla* wherever the English "pass" means that point, about 45 places: `src/ch11_01.tex`, `ch11_01_practice.tex`,
   `ch11_01_solutions.tex`, `ch11_02.tex`, `ch11_02_solutions.tex`, `strings/ch11_01.py` (s111-fig2-alt,
   s111-fig2-long), `strings/ch11_02.py` (CSV header "Altura del punto de silla sobre los reactivos/(kJ mol⁻¹)",
   s112-fig1-alt, s112-fig1-long). Kept: *puerto de montaña* in the one literal comparison ("como en el punto de silla
   de un puerto de montaña", 11.1 l. 442). Wording that depended on *puerto* was adjusted: the two subsection titles
   ("La cima del puerto" → "El punto de silla"; "Energía libre del puerto" → "Energía libre del punto de silla"; not
   yet changed in `checks/ch11/titles.md`, which is outside the fixer's files), "lo alto del puerto" → "el punto de
   silla" / "ese punto" (caption of figure 11.2, l. 440), "el paso por la cima" → "el paso por el punto de silla"
   (l. 479), "un puerto es el punto más bajo" → "un punto de silla es el lugar más bajo" (l. 416).
3. **Proficiencia catalítica:** kept; for the native reviewer.
4. **K_M,app:** already in R45 form at its first use (`src/ch11_02.tex` l. 506–507, "app, del inglés
   \en{apparent}: aparente"); no change.
5. **Plain *rapidez*:** replaced by E8 (*lo deprisa que*) and E9 (*lo pronto que*); no other *rapidez* in Chapter 11.
6. **Gases in words in alt texts:** E25 applied (dióxido de carbono, nitrógeno); in `strings/ch11_01.py` "OH" →
   *radical hidroxilo* in s111-fig1-alt ("en el umbral de radical hidroxilo más metano", 150 characters) and
   s111-fig1-long ("la reacción del radical hidroxilo con metano"). No other formula in a Chapter 11 alt text or
   long description.
7. **Source wording:** the checker's items 1 and 2 added to `checks/ch11/english_issues.md` (items 3, 4); item 3
   was already there (item 1). Nothing changed in the Spanish for them beyond E3.

## Applied (as proposed)

E1, E2, E3, E4, E5, E7, E8, E9, E10, E11, E12, E15, E16, E17, E18, E19, E20, E21, E22, E23, E24, E25, E26, E28
(a–d), E30, E31, E32 (decision 1), E33, E34, E35, E37 (a, b), E38, E39, E40, E41 (a, b), E42, E43, E44 (a, b).

## Applied with a change

- **E6:** with decision 2: "y cerca de un punto de silla estrecho / las moléculas tienen menos maneras de disponerse
  que cerca de uno ancho."
- **E13:** with decision 2 and shortened to 149 characters: "Mapa de curvas de nivel de un modelo de transferencia de
  átomo: un camino discontinuo cruza un punto de silla, con su máximo en el complejo activado."
- **E14:** with decision 2: "En el recodo, un punto marca el complejo activado, situado en un punto de silla de #3
  energías de enlace de altura, …".
- **E29:** "cada portador que se consume da exactamente un portador nuevo, y los portadores solo se multiplican donde la
  cadena se ramifica" (the proposal left "y solo se multiplica" with a subject that could be read as the new carrier).
- **E36:** "Los dos paneles se calcularon a partir de una función modelo …" instead of "Mapa calculado": the sentence
  covers panel (b), the profile, as well as the map.
- **s112-fig1-alt** (decision 2): "punto de silla" made it 158 characters; now "…: el ácido baja el punto de silla
  #0 kilojoules por mol y no cambia los extremos." (145).

## Not applied

- **E27** (suggestion): the computed word for "siete puntos simulados" needs a change in the runner, outside the
  fixer's files; the typed *siete* is correct for this build.

## Build and gate

- **Build** `.\build_es.ps1 -Chapters 11 -Job es_fix11` (slot 1, after a 20-minute wait for a slot; 9.0 min): no
  LaTeX error, 0 overfull boxes in `es_fix11.log`, 0 English fallbacks; Spanish HTML pass 0 problems.
- **Gate** `.\gate_es.ps1 -Chapters 11 -Job es_fix11`: **GATE PASSED**. veraPDF PDF/UA-2 PASS, `/Lang` es; axe 44
  runs, 0 violations, 0 pages wider than 320 px; reflow FAIL 0, OVERHANG 1 (the 1 px overhang of the end-of-chapter
  align `#Chx1.Sx1.EGx4`, the same as in es_tr11), OK-SCROLL 6; numbers 10 files, 0 problems; labels 66, 0 differ;
  English fallbacks 0; English left 0 hits, 0 allowed.
- **Collisions** (`collisions_es.py es_fix11.pdf`): 1 candidate, the known false hit (the displayed fraction of
  example 11.3).
