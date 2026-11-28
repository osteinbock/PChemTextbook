# Column, split, merge, verification and status decisions for term base 0.2 (2026-11-23), after the external review
# (checks/review_rules_gpt.md, points 1-2). Read by make_tb.py.
#
# COLS: English (as in the research tables or a split row) -> the three columns that replace 0.1's "name once" cell.
#   eq    = approved equivalents: (form with its regional or source note, name once at first use: True/False).
#           Only true synonyms of the preferred form for the same concept. These, with True, make the back-matter
#           table of regional variants.
#   ctx   = context or scientific distinction: a related but different concept, substance, law or sense, and where
#           a form is used.
#   avoid = forms not to use, and editorial notes (spelling).
#   Rows not listed here hold only plain alternative forms and are split by make_tb.auto_columns().
# SPLIT: row id -> new rows (one per concept or substance). Row id = part letter + ":" + lowercased English.
# MERGE: duplicate row id -> the one authoritative row it is folded into.
# VERIFY: row id -> (verified, reason), where the mechanical test in make_tb.verify() is wrong.
# STATUS: row id -> 0.1 status to use instead (reconciled duplicates).
# PREFERRED: row id -> preferred form to use instead.
# OS_DECIDED: items of checks/os_review_es.md that OS decided on 2026-11-23 (1 edition, 3 decimal point,
#   4 register, 5 Fisicoquímica). Rows waiting on these become "approved (OS)".

#   2026-11-24: OS decided 7 (energía libre de Gibbs), 9 (joule, watt; julio, vatio named once at first use) and 13
#   (semivida; tiempo de vida media named once at first use).
# OS_TRUST: the remaining open items; OS (2026-11-24): "I trust you", so each item's recommendation (a) is the rule.
#   Rows waiting on these become "approved (recommendation adopted, OS: 'I trust you', 2026-11-24)". The questions
#   for the native reviewer (os_review_es.md Part B) stay open; until then the preferred form is used.

OS_DECIDED = {1, 3, 4, 5, 7, 9, 13}
OS_TRUST = {2, 6, 8, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29}
ADOPTED = "approved (recommendation adopted, OS: 'I trust you', 2026-11-24)"

HEAT = "only where the English speaks of heat; the book's quantity is the enthalpy"

COLS = {
    # ---------------- A. core
    "amount (n, of a substance)": dict(
        eq=[("número de moles (classroom; es.wikipedia and IUPAC advise against it)", True)],
        ctx=["'la cantidad de N₂' where the English says the amount of a named substance"]),
    "rate (general, of a process)": dict(
        eq=[("rapidez (Mexico)", True)],
        ctx=["the rule covers the rate of a reaction or physical process; other uses follow the sense: a rate of "
             "change in mathematics is 'velocidad de cambio' or 'tasa de variación' (own row), a heating rate "
             "'velocidad de calentamiento', a ratio 'razón' or 'cociente'"],
        avoid=["'tasa' or 'razón' for the rate of a reaction or process (OpenStax es 'tasa' is a calque)"]),
    "step (of a mechanism) / step (of a calculation)": dict(
        eq=[("paso (Mexico; OpenStax) for a step of a mechanism", True)],
        ctx=["etapa = a step of a mechanism; paso = a step of a calculation or numerical method (paso de Euler)"]),
    "plot (noun) / to plot": dict(
        eq=[("gráfico (Spain; OpenStax)", False), ("graficar (Latin America, verb)", False)],
        avoid=["'plot', 'plotear'"]),
    "intercept": dict(
        eq=[("intercepto (Latin America)", True), ("punto de corte", False)],
        avoid=["'intercepto' is an anglicism to Spanish readers (native reviewer decides whether to name it)"]),
    "straight line": dict(eq=[("línea recta", False)], ctx=["línea recta outside mathematics"]),
    "uncertainty (of a measurement)": dict(avoid=["'error' unless a real error is meant"]),
    "pure number": dict(eq=[("magnitud adimensional", False), ("adimensional (adjective)", False)]),
    "significant figures": dict(eq=[("dígitos significativos", False)]),
    "lifetime (τ)": dict(
        ctx=["the mean lifetime τ = 1/k of a first-order decay; the half-life t½ = τ ln 2 is 'semivida' (own row)"],
        avoid=["'vida media' alone (es.wikipedia uses it for τ, kinetics notes for t½)"]),
    "half-life": dict(
        eq=[("tiempo de vida media (what most kinetics notes say)", True)],
        ctx=["the mean lifetime τ is 'tiempo de vida' (own row)"],
        avoid=["'vida media' alone (es.wikipedia uses it for τ, kinetics notes for t½)"]),
    "sine, tangent (function names in math)": dict(avoid=["tg (Spain's form; not used)"]),
    "joule, watt, hertz (unit names in words)": dict(
        eq=[("julio, vatio (Spain; RAE; OpenStax glossary)", True), ("hercio (Spain)", False)],
        ctx=["'julio' named once at the first use of joule, 'vatio' at the first use of watt (OS 9, 2026-11-24); "
             "'julio' is also the month"]),
    "standard enthalpy of formation": dict(ctx=["calor de formación: " + HEAT]),
    "remove": dict(avoid=["house preference: 'remover' for removal is accepted (RAE) and usual in the Americas, but "
                          "reads as 'to stir' in Spain; write quitar, eliminar, retirar"]),
    "vessel; rigid vessel": dict(
        ctx=["a gas cylinder is 'cilindro (de gas)'"],
        avoid=["'botella', 'bombona', 'tanque' for the book's vessels"]),
    # ---------------- B. Chapters 0-9
    "avogadro constant": dict(
        ctx=["número de Avogadro (classroom, AR/MX/CL) is the pure number N_A × 1 mol; use it only for that number"]),
    "semi-log plot": dict(ctx=["escala semilogarítmica = the scale of the axis, not the plot"]),
    "linear approximation": dict(ctx=["linealización = the procedure (linearization)"]),
    "ideal gas": dict(avoid=["'gas perfecto' (older Spanish textbooks, Spain only; project rule)"]),
    "mole fraction": dict(avoid=["'fracción mol'", "IUPAC 'fracción de cantidad' is not used"]),
    "root-mean-square speed": dict(
        avoid=["'raíz de la velocidad cuadrática media' (the root is already in the term)"]),
    "boundary": dict(ctx=["pared = a physical wall", "Regional use: MX, CL: frontera"]),
    "heat-capacity ratio": dict(
        eq=[("coeficiente adiabático", True)],
        ctx=["es.wikipedia redirects 'coeficiente adiabático' to 'Coeficiente de dilatación adiabática'"]),
    "adiabat": dict(eq=[("adiabata", False)]),
    "throttling": dict(
        eq=[("laminación (engineering)", False)],
        ctx=["expansión Joule-Thomson = the throttled expansion of a gas (one instance), not a synonym",
             "Regional use: unclear"]),
    "standard state": dict(
        ctx=["'condiciones estándar' only for the conditions (temperature, pressure), not for the state"],
        avoid=["'estado normal'"]),
    "enthalpy of vaporization": dict(ctx=["calor de vaporización (older; AR, CL both): " + HEAT]),
    "enthalpy of fusion": dict(ctx=["calor de fusión: " + HEAT]),
    "standard enthalpy of combustion": dict(ctx=["calor de combustión: " + HEAT + " (own row 'heat of combustion')"]),
    "reaction enthalpy": dict(ctx=["calor de reacción: " + HEAT, "Regional use: ES both; AR entalpía"]),
    "mean bond enthalpy": dict(
        eq=[("entalpía de enlace promedio (Latin America)", True)],
        ctx=["energía media de enlace = the mean bond energy, a different quantity (internal energy)"]),
    "gibbs energy": dict(
        eq=[("energía de Gibbs (IUPAC; WP title)", True)],
        avoid=["'entalpía libre' (older, Spain): not used"]),
    "non-expansion work": dict(
        ctx=["trabajo útil has an engineering sense (work delivered to the outside); not used as the term"]),
    "laplace equation": dict(
        eq=[("ecuación de Laplace", True)],
        ctx=["'ecuación de Laplace' alone also names ∇²φ = 0; the full name avoids that"]),
    "supersaturated": dict(ctx=["noun: sobresaturación"]),
    "degrees of freedom": dict(
        ctx=["two senses, one Spanish name: F of the phase rule (Spain also says 'varianza', which is also the "
             "statistical variance) and the motional degrees of freedom of a molecule (Chapters 13, 22, 25)"]),
    "ion product of water": dict(
        ctx=["autoprotólisis = the reaction 2 H₂O ⇌ H₃O⁺ + OH⁻, not the quantity; 'constante de autoprotólisis' "
             "is K_w"]),
    "buffer": dict(
        eq=[("tampón (Spain; WP title Tampón químico)", True), ("solución reguladora", True)],
        avoid=["'buffer' in the text"]),
    "electrochemical series": dict(ctx=["serie de actividad = the activity series of metals, a related ordering"]),
    "standard hydrogen electrode": dict(
        ctx=["electrodo normal de hidrógeno (ENH) is the older 1 N electrode (own row); older texts use the name "
             "for the SHE"]),
    "standard electrode potential": dict(
        eq=[("potencial estándar de reducción", True), ("potencial normal (older)", False)]),
    "battery": dict(ctx=["'pila' also names a set of cells in some regions", "Regional use: split"]),
    # ---------------- C. Chapters 10-12
    "order (of a reaction)": dict(ctx=["overall order: orden global (orden total)"]),
    "stopped-flow": dict(eq=[("stopped-flow (English, italic, lang=en)", True)]),
    "falloff": dict(eq=[("falloff (English, italic, lang=en)", True)]),
    "catalytic proficiency": dict(eq=[("catalytic proficiency (English, italic, lang=en)", True)]),
    "elementary reaction": dict(
        ctx=["etapa elemental (paso elemental) = an elementary reaction as a step inside a mechanism"]),
    "arrhenius plot": dict(
        eq=[("diagrama de Arrhenius", False), ("representación de Arrhenius", False)],
        ctx=["Regional use: not resolved"]),
    "activated complex": dict(
        ctx=["estado de transición = the configuration at the saddle point (own row)", "Regional use: both"]),
    "solvent cage": dict(
        eq=[("jaula del disolvente (Spain)", True)],
        ctx=["efecto jaula = the cage effect, the consequence of the cage"]),
    "encounter": dict(ctx=["par de encuentro = encounter pair", "Regional use: Argentina"]),
    "diffusion control": dict(
        ctx=["adjectives: controlada por difusión, limitada por difusión", "Regional use: Spain 5, Argentina 2, "
             "Mexico 1"]),
    "michaelis-menten mechanism": dict(
        ctx=["cinética de Michaelis-Menten = the kinetics that follow from the mechanism"]),
    "turnover number": dict(
        eq=[("número de renovación", True)],
        ctx=["constante catalítica k_cat: the same number for an enzyme at saturation",
             "Regional use: Mexico, Argentina, Spain"]),
    "oscillating reaction": dict(ctx=["oscilador químico = the oscillating system"]),
    "phase plane": dict(ctx=["retrato de fases = the picture of trajectories drawn in the phase plane"]),
    "brusselator": dict(eq=[("brusselador", False)], ctx=["Regional use: pan-Spanish"]),
    "transport properties": dict(
        ctx=["fenómenos de transporte = transport phenomena (the processes)", "Regional use: Spain"]),
    # ---------------- D. Chapters 13-20
    "period": dict(
        ctx=["período de oscilación for an oscillation"],
        avoid=["spelling: RAE accepts período and periodo; one form throughout (native reviewer picks)"]),
    "angular wavenumber": dict(ctx=["vector de onda = the wave vector; k is its magnitude"]),
    "superposition": dict(ctx=["principio de superposición = the principle"]),
    "quantization": dict(avoid=["'cuantificación' (a different sense in RAE usage)"]),
    "planck distribution": dict(eq=[("distribución de Planck", False), ("fórmula de Planck", False)]),
    "reduced planck constant": dict(
        eq=[("constante de Dirac", False)], ctx=["'h barra' is how the symbol ħ is read aloud"]),
    "line spectrum": dict(
        eq=[("espectro de rayas", True)], ctx=["espectro atómico = the spectrum of an atom (broader)"]),
    "de broglie relation": dict(
        ctx=["hipótesis de De Broglie = the hypothesis that led to the relation"],
        avoid=["spelling: 'De Broglie' with capital D"]),
    "spread": dict(ctx=["the spread Δx is a standard deviation: desviación estándar (desviación típica in Spain)"]),
    "bracket": dict(ctx=["producto escalar = the inner product that the bracket denotes"]),
    "particle in a box": dict(
        eq=[("partícula encerrada (Mexico)", False)],
        ctx=["partícula en un pozo de potencial = a particle in a (finite or infinite) well"]),
    "zero-point energy": dict(eq=[("energía de punto cero", False)]),
    "tunneling": dict(eq=[("tunelamiento", False), ("tunelización", False), ("tuneleo", False)],
                      ctx=["the -miento/-ción forms are rarer in print"]),
    "turning points": dict(avoid=["'puntos de inflexión' (a different concept: a change of curvature)"]),
    "particle on a ring": dict(
        ctx=["rotor rígido plano (rotor bidimensional) = the same model seen as a rotating body"]),
    "electron spin": dict(avoid=["spelling: espín (RAE; pl. espines), not 'spin'"]),
    "term symbol": dict(ctx=["término espectroscópico = the term itself; the book separates term and term symbol"]),
    "indistinguishable particles": dict(
        ctx=["partículas idénticas = identical particles (in quantum mechanics identical particles are "
             "indistinguishable)"]),
    "spin-orbital": dict(avoid=["spelling: espín-orbital, not 'spinorbital', 'espínorbital'"],
                         ctx=["Regional use: MX/AR espín-orbital"]),
    "building-up principle": dict(eq=[("principio de Aufbau", True)]),
    "hund's rules": dict(ctx=["regla de máxima multiplicidad = the first of Hund's rules only"]),
    "atomic emission spectrometry": dict(
        ctx=["espectroscopia (the study) vs espectrometría (the measurement): keep the English -metry; RAE "
             "accepts espectroscopia and espectroscopía"]),
    "atomic absorption spectrometry": dict(
        ctx=["espectroscopia de absorción atómica: as for emission; keep the English -metry"]),
    "linear combination of atomic orbitals": dict(eq=[("LCAO (English acronym)", True)]),
    "homo-lumo gap": dict(eq=[("diferencia de energía HOMO-LUMO", False)], avoid=["'gap' or 'salto' in the text"]),
    "self-consistent field": dict(
        eq=[("SCF (English acronym)", True)], ctx=["'autocoherente' (Spain, memory) for autoconsistente"]),
    "basis set": dict(
        ctx=["'conjunto de bases' also seen"],
        avoid=["'base (química)' (es.wikipedia: the acid–base sense)"]),
    "density functional theory": dict(eq=[("TFD (Spanish acronym)", False)]),
    # ---------------- E. Chapters 21-27
    "rotation axis": dict(ctx=["eje de simetría de orden n = the C_n axis as a symmetry element"]),
    "improper rotation": dict(ctx=["eje de rotación-reflexión (S_n) = the axis, not the operation"]),
    "symmetry species": dict(
        ctx=["representación irreducible = the irreducible representation that the species labels",
             "Regional use: Argentina (UNSL), Mexico (UNAM text, 'algunas veces')"]),
    "totally symmetric species": dict(eq=[("representación totalmente simétrica", False)]),
    "symmetry-adapted linear combination": dict(eq=[("SALC (English acronym)", True)]),
    "raman scattering": dict(ctx=["efecto Raman = the effect (the phenomenon)"]),
    "molar absorption coefficient": dict(
        eq=[("absortividad molar (analytical chemistry)", True), ("coeficiente de extinción molar (older)", False)]),
    "lifetime broadening": dict(
        ctx=["ensanchamiento natural = the lifetime broadening of an isolated, unperturbed molecule"]),
    "overtones": dict(avoid=["'armónicos' (non-technical)"]),
    "anharmonicity": dict(avoid=["spelling: 'anharmonicidad' (rare)"]),
    "stokes lines": dict(ctx=["bandas Stokes = Stokes bands"]),
    "quantum yield": dict(ctx=["eficiencia cuántica (rare) also names a detector's efficiency"]),
    "quenching": dict(eq=[("extinción", True), ("apagamiento", False), ("quenching (English, italic, lang=en)", True)]),
    "weight": dict(
        ctx=["peso estadístico usually means the degeneracy g of a level; not for the weight W of a configuration"]),
    "translational partition function": dict(avoid=["spelling: traslacional, not 'translacional'"]),
    "characteristic rotational temperature": dict(
        eq=[("temperatura rotacional", False)],
        ctx=["parallel to 'temperatura característica vibracional'", "Regional use: rotacional UNLP 2, UNAM 1; "
             "característica Valencia V2 1, V3 2"]),
    "schottky heat capacity": dict(ctx=["anomalía de Schottky = the peak in the heat capacity"]),
    "stationary state": dict(
        ctx=["the same Spanish names the kinetic steady state (own row, Chapter 10); context separates them"]),
    "cell potential": dict(eq=[("fuerza electromotriz (fem), older", True)]),
    "singlet": dict(eq=[("singulete (older)", False)]),
    "hybridization": dict(eq=[("hibridización (rare in Mexico)", False)]),
    "beaker": dict(eq=[("vaso de precipitado", False)]),
    "isolation method": dict(eq=[("aislamiento de Ostwald", True), ("método del exceso (memory)", False)],
                             ctx=["Regional use: Mexico, Spain"]),
    "steady-state approximation": dict(
        eq=[("hipótesis del estado estacionario", True), ("método del estado estacionario", False),
            ("principio de Bodenstein", False)],
        ctx=["estado cuasi-estacionario names the quasi-steady state (0 hits in the notes)",
             "Regional use: Mexico 35 (7 of 7 files incl. UNAM guides), Argentina 23 (3 files), Spain 2"]),
    # ---------------- F. phrases, substances, laboratory
    "dashed line / curve": dict(
        eq=[("línea de trazos", False)],
        ctx=["Regional use: ES discontinua, de trazos; LA discontinua, 'segmentada' (memory)"]),
    "solid line": dict(avoid=["'línea sólida' (a calque, common in Latin America)"]),
    "plotted against": dict(eq=[("representado frente a", False)], avoid=["'graficado contra', 'ploteado'"]),
    "decimal point": dict(ctx=["comma build: coma decimal (a build switch; OS, 2026-11-23)"]),
    "to a good approximation": dict(
        eq=[("con una buena aproximación", False)],
        ctx=["en primera aproximación = to first order", "Regional use: ES, MX, AR"]),
    "falls short": dict(ctx=["subestima = underestimates (only where the English means that)"]),
    "times larger / smaller / faster": dict(avoid=["'n veces más grande que' (read as n or n + 1)"]),
    "units check / dimensions check out": dict(eq=[("verificar las unidades", False)]),
    "dinitrogen oxide / nitrous oxide": dict(
        eq=[("monóxido de dinitrógeno (systematic)", True)], ctx=["gas hilarante = the colloquial name"]),
    "hydrogen chloride": dict(ctx=["ácido clorhídrico = the aqueous solution"]),
    "hydrogen fluoride": dict(ctx=["ácido fluorhídrico = the aqueous solution"]),
    "hydrogen bromide": dict(ctx=["ácido bromhídrico = the aqueous solution"]),
    "hydrogen sulfide": dict(ctx=["ácido sulfhídrico = the aqueous solution"]),
    "hydrogen ion": dict(
        ctx=["protón where the English says proton; ion hidronio = H₃O⁺, a different species notation"]),
    "mole of reaction / per mole of reaction": dict(
        ctx=["explained once: 'por cada mol de reacción tal como está escrita'"]),
    "standard atmosphere": dict(eq=[("atmósfera normal", False)]),
    "parts per million": dict(ctx=["distinguish ppm by volume and by mass where the English does"]),
    "sample cell / cuvette": dict(eq=[("celda (Mexico)", True)]),
    "water bath": dict(ctx=["baño María (also 'baño maría') = a water bath for gentle heating"]),
    "dewar flask / vacuum flask": dict(eq=[("frasco Dewar", True)], ctx=["termo = the household vacuum flask"]),
    "steady state": dict(
        ctx=["cuasi-estacionario for the approximation", "the same Spanish names the stationary state of quantum "
             "mechanics (own row, Chapter 14); context separates them"]),
    "induction period": dict(eq=[("tiempo de inducción", False)]),
    "heat of combustion": dict(ctx=["entalpía de combustión when the quantity is Δ_cH"]),
    "mri scanner": dict(eq=[("resonador (MX/AR, colloquial)", False)], ctx=["Regional use: split"]),
    "boyle's law": dict(eq=[("ley de Boyle-Mariotte (Spain, Argentina)", True)]),
    "charles's law": dict(
        eq=[("ley de Charles y Gay-Lussac", True)],
        ctx=["ley de Gay-Lussac alone relates p and T at constant volume (a different law)"]),
    "lone pair(s)": dict(eq=[("pares no enlazantes", False), ("pares libres", False)]),
    "full width at half maximum": dict(eq=[("anchura a mitad de altura (Spain, Alicante)", False)]),
    "spin": dict(avoid=["'spin' (RAE spelling: espín)"]),
    "band gap": dict(eq=[("brecha de energía (Latin America)", True)], avoid=["'gap' in the text"]),
    "doppler width": dict(ctx=["ensanchamiento Doppler = Doppler broadening (own row)"]),
    "heat reservoir": dict(eq=[("foco térmico, foco caliente / foco frío (Spain; WP Foco calórico)", True)]),
}

SPLIT = {
    "A:half-life (t½); lifetime (τ)": [
        dict(en="half-life (t½)", es="semivida"),
        dict(en="lifetime (τ)", es="tiempo de vida")],
    "B:integral; definite integral": [
        dict(en="integral", es="integral", once=""),
        dict(en="definite integral", es="integral definida", once="")],
    "C:order (of a reaction), partial order": [
        dict(en="order (of a reaction)", es="orden de reacción"),
        dict(en="partial order", es="orden parcial", once="")],
    "F:hydrogen chloride / fluoride / bromide": [
        dict(en="hydrogen chloride", sec="14", es="cloruro de hidrógeno (gas, IUPAC)"),
        dict(en="hydrogen fluoride", sec="11", es="fluoruro de hidrógeno"),
        dict(en="hydrogen bromide", sec="6", es="bromuro de hidrógeno")],
    "F:ammonium / hydroxide / hydrogen ions": [
        dict(en="ammonium ion", sec="5", es="ion amonio", once=""),
        dict(en="hydroxide ion", sec="3-4", es="ion hidróxido (pl. iones hidróxido)", once=""),
        dict(en="hydrogen ion", sec="16", es="ion hidrógeno (pl. iones hidrógeno)")],
    "F:gas laws; boyle's law": [
        dict(en="gas laws", es="leyes de los gases", once=""),
        dict(en="Boyle's law", es="ley de Boyle")],
    "F:wien's law; planck's law": [
        dict(en="Wien's law", es="ley de desplazamiento de Wien", once=""),
        dict(en="Planck's law", es="ley de Planck", once="")],
    "F:natural width / doppler width": [
        dict(en="natural width", sec="10", es="anchura natural de línea", once=""),
        dict(en="Doppler width", sec="5", es="anchura Doppler")],
    "F:carnot limit; heat reservoir; working substance": [
        dict(en="Carnot limit", sec="11", es="límite de Carnot", once=""),
        dict(en="heat reservoir", sec="10", es="reservorio térmico"),
        dict(en="working substance", sec="8", es="sustancia de trabajo", once="")],
    "F:spin / spin-orbit": [
        dict(en="spin", es="espín (pl. espines)"),
        dict(en="spin-orbit", es="espín-órbita", once="")],
    "F:dewar flask / vacuum flask / insulated flask": [
        dict(en="Dewar flask / vacuum flask", es="vaso Dewar"),
        dict(en="insulated flask", es="recipiente aislado térmicamente", once="")],
}

MERGE = {
    "A:gibbs energy (g)": "B:gibbs energy",
    "A:heat capacity": "B:heat capacity",
    "A:standard enthalpy of formation": "B:standard enthalpy of formation",
    "A:mole (unit)": "B:mole",
    "A:isolated system": "B:isolated system",
    "A:ideal gas": "B:ideal gas",
    "F:ideal gas (book term) / perfect gas": "B:ideal gas",
    "A:half-life (t½)": "C:half-life",
    "F:half-life / lifetime": "C:half-life",
    "F:rate (reaction rate)": "C:rate of reaction",
    "F:piston": "A:piston",
    "F:straight line": "A:straight line",
    "F:pure number": "A:pure number",
    "F:significant figures": "A:significant figures",
    "F:worked example": "A:example / worked example",
    "F:amount of substance / amount of gas": "A:amount (n, of a substance)",
    "F:number of moles": "A:amount (n, of a substance)",
    "F:rigid / sealed vessel; steel vessel": "A:vessel; rigid vessel",
    "F:mean bond enthalpy": "B:mean bond enthalpy",
    "F:degrees of freedom": "B:degrees of freedom",
    "F:debye-hückel limiting law": "B:debye-hückel limiting law",
    "F:heat reservoir": "B:heat reservoir",
    "F:node(s)": "D:nodes",
    "E:reduced planck constant": "D:reduced planck constant",
    "D:lcao": "D:linear combination of atomic orbitals",
    "F:zero-point energy": "D:zero-point energy",
    "F:wien's law": "D:wien's displacement law",
    "F:planck's law": "D:planck distribution",
    "F:spin-orbit": "D:spin-orbit coupling",
    "F:copenhagen view": "D:copenhagen interpretation",
    "F:separating the variables": "D:separation of variables",
    "E:rotational temperature": "E:characteristic rotational temperature",
    "F:natural width": "E:natural line width",
    "F:dobson units": "G:dobson units",
    "F:per unit volume / area / time": "G:per unit volume / area / time",
    "F:parts per million": "G:parts per million",
    "F:metric ton": "G:metric ton",
    "F:arbitrary units": "G:arbitrary units",
}

PREFERRED = {
    "A:vessel; rigid vessel": "recipiente; recipiente rígido / cerrado / de acero",
    "E:characteristic rotational temperature": "temperatura característica rotacional",
}

STATUS = {
    # duplicates with different statuses, reconciled (review point 2)
    "B:mean bond enthalpy": "OPEN (native)",   # regional split unresolved; no source for either form
}

NOT_SAME = "evidence names another notion or an unread page"
VERIFY = {
    "C:initiation": (True, ""),                 # counts MX 9, ES 5, AR 17; the WP page is only a disambiguation
    "D:quantization": (True, ""),               # counts UNLP 6, UV 3, UA 6, UAM 2
    "D:basis set": (True, ""),                  # counts UNCA 68, UAQ 46, UA 19, UAM 13
    "E:partition function": (True, ""),         # counts V1-V5 150+, UNLP 53+75, N3 89
    "B:avogadro constant": (True, ""),         # WP title; CEM 3:1 (the "different quantity" note is about 'número')
    "A:rate (general, of a process)": (True, ""),   # as C 'rate of reaction'
    "A:heat, work": (True, ""),                 # WP titles Calor, Trabajo (termodinámica)
    "A:fit (noun, verb)": (True, ""),           # Jaén, UPM 'ajuste lineal' (search summaries)
    "A:assume, assumption": (True, ""),         # DPD/DLE via a secondary page
    "A:remove": (True, ""),
    "A:data": (True, ""),
    "A:check (verify)": (True, ""),
    "B:standard hydrogen electrode": (True, ""),  # WP title is the preferred form ('Normal' redirects to it)
    "F:least-squares line": (True, ""),         # UNICAN, Jaén, UBA pages (URLs in the phrases file)
    "F:fitted line / fit": (True, ""),
    "F:tangent line / initial slope": (True, ""),
    "C:termination": (False, "counts include other senses of 'terminación'"),
    "D:term symbol": (False, "'símbolo de término' 0 in notes; the WP count is of pages"),
    "D:term": (False, "counts include the ordinary word 'término'"),
    "D:reduced planck constant": (False, "only a redirect from another word order; 0 in 50 documents"),
    "B:mean bond enthalpy": (False, "counts are of 'energía de enlace', a different quantity"),
    "B:debye-hückel limiting law": (False, "the WP page is the theory; the law's name was not found"),
}
