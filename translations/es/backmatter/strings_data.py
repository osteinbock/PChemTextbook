"""Spanish card names, quantity labels and image credits of the generated back matter
(backmatter/make_back_es.py: data(), credits()).

Written by Claude Opus 5.5, helper of the infrastructure agent of the full Spanish run, 2026-11-24, from
the English strings that make_back_es.py --extract wrote to backmatter/strings_data_missing.py. Terms
from the term base translations/es/spec/termbase_es_book.md, version 0.3 (2026-11-24; Preferred
column, section F for chemical names), the figure-string glossary spec/strings_glossary_es.md 0.3
(máximo de absorción/emisión/excitación, nivel fundamental, yodo),
and the rule file translations/es/spec/estilo_es.md, version 0.4 (2026-11-24). The German file
translations/de/backmatter/strings_data.py served as the model of structure, not of wording.

NAMES:   card names of the data collections and element names of the ionization-energy table
         (keys: the English, lowercase as make_data.py prints them; values lowercase too, IUPAC/RAE
         names, R47, R49; "ion" without accent; the English comma structure kept).
LABELS:  quantity labels of the data cards; {0}, {1}, ... stand for the masked math, \\SI, \\si, \\num,
         \\isotope and \\ref groups of the English label, each used exactly once. "--" is kept for ranges,
         bonds (C--H) and pairs of phases or components (líquido--vapor); names joined in Spanish take
         a hyphen (Hartree-Fock, Joule-Thomson, Debye-Hückel, espín-órbita, orto-para; R29).
CREDITS: the full text of each image credit, keyed by its English text. Titles of works and articles,
         names, journal references, license names, dates, file names and every \\url stay as
         published; English titles, quotations, file names, institution names and journal
         abbreviations are in \\en{...} (R59d); Latin, French and German titles stay untagged. The
         book's own words are Spanish; quotation marks are Unicode (R26); city names in publication
         data take the Spanish form (Ámsterdam, Nueva York, París).
Numbers are never changed here: every value carries exactly the digit groups of its key, and decimal
points stay as in the English (the build sets the marker).

Amount density is "densidad molar", as in the chapters (book-wide pass, 2026-11-25; the glossary's
provisional "densidad de cantidad de sustancia" is not used). Uncertain, for the native reviewer: "función de energía libre" for the
Gibbs-energy function; "probabilidad de transición" for transition rate (Einstein A coefficient);
"energías en un solo punto" for single-point energies; "desplegamiento" for protein unfolding (estilo
§6a, OPEN) and "temperatura del punto medio del desplegamiento" for the midpoint temperature;
"media interlaboratorio"; "estructura de sal gema" for the rock-salt structure; "isobara" (also
"isóbara") and "isocora"; "kriptón" (RAE also "criptón"); "hidrogenofosfato", "dihidrogenofosfato",
"hidrogenosulfato" (IUPAC; classroom also "fosfato ácido", "bisulfato"); "hexaacuaníquel(II)";
"triestearina, triestearato de glicerilo"; "plattnerita", "anglesita", "hematita" (Spain
"hematites"); "ion molecular de hidrógeno" for the hydrogen molecule-ion; "aclarado" for brightened;
"medio acuoso" for "(aqueous)" in the absorption labels and "solución acuosa" in the activity labels;
"ensamblaje membrana-electrodo" for MEA; "licuefactor de helio".
"""

NAMES = {
    'silver': "plata",
    'silver(I) ion, aqueous': "ion plata(I), acuoso",
    'silver chloride': "cloruro de plata",
    'aluminum': "aluminio",
    'aluminum oxide, corundum': "óxido de aluminio, corindón",
    'argon': "argón",
    'boron atom': "átomo de boro",
    'diboron': "diboro",
    'bromine atom': "átomo de bromo",
    'hydrogen bromide': "bromuro de hidrógeno",
    'carbon': "carbono",
    'calcium carbonate, calcite': "carbonato de calcio, calcita",
    'tetrachloromethane, carbon tetrachloride': "tetraclorometano, tetracloruro de carbono",
    'methane-d4 (tetradeuteromethane)': "metano-d4 (tetradeuterometano)",
    'hydrogen cyanide': "cianuro de hidrógeno",
    'formaldehyde, methanal': "formaldehído, metanal",
    'formic acid, methanoic acid': "ácido fórmico, ácido metanoico",
    'methane': "metano",
    'methanol': "metanol",
    'carbon monoxide': "monóxido de carbono",
    'carbonyl sulfide': "sulfuro de carbonilo",
    'carbon dioxide': "dióxido de carbono",
    'dicarbon': "dicarbono",
    'ethyne, acetylene': "etino, acetileno",
    'ethene, ethylene': "eteno, etileno",
    'acetic acid, ethanoic acid': "ácido acético, ácido etanoico",
    'ethane': "etano",
    'ethanol': "etanol",
    'acetone, propan-2-one': "acetona, propan-2-ona",
    'N,N-dimethylformamide (DMF)': "N,N-dimetilformamida (DMF)",
    'propane': "propano",
    'ethyl acetate': "acetato de etilo",
    'n-butane': "n-butano",
    'diethyl ether, ethoxyethane': "éter dietílico, etoxietano",
    'benzene': "benceno",
    'cyclohexene': "ciclohexeno",
    'cyclohexane': "ciclohexano",
    'alpha-D-glucose': "α-D-glucosa",   # Greek letter as in the text (German B22)
    'n-hexane': "n-hexano",
    'benzoic acid': "ácido benzoico",
    'toluene, methylbenzene': "tolueno, metilbenceno",
    'n-heptane': "n-heptano",
    'n-octane': "n-octano",
    'L-tryptophan': "L-triptófano",
    'azobenzene': "azobenceno",
    'N,N-diethyl-toluamide (DEET)': "N,N-dietiltoluamida (DEET)",
    'sucrose': "sacarosa",
    'anthracene': "antraceno",
    'fluorescein': "fluoresceína",
    'beta-carotene': "β-caroteno",   # Greek letter as in the text (German B22)
    'tristearin, glyceryl tristearate, a fat': "triestearina, triestearato de glicerilo, una grasa",
    'calcium': "calcio",
    'calcium chloride': "cloruro de calcio",
    'calcium oxide': "óxido de calcio",
    'chlorine atom': "átomo de cloro",
    'chloride ion, aqueous': "ion cloruro, acuoso",
    'hydrogen chloride': "cloruro de hidrógeno",
    'potassium chloride': "cloruro de potasio",
    'sodium chloride': "cloruro de sodio",
    'chlorine': "cloro",
    'copper': "cobre",
    'copper(II) ion, aqueous': "ion cobre(II), acuoso",
    'deuterium atom': "átomo de deuterio",
    'hydrogen deuteride': "deuteruro de hidrógeno",
    'dideuterium': "dideuterio",
    'heavy water (deuterium oxide)': "agua pesada (óxido de deuterio)",
    'fluorine atom': "átomo de flúor",
    'hydrogen fluoride': "fluoruro de hidrógeno",
    'lithium fluoride, gaseous diatomic molecule': "fluoruro de litio, molécula diatómica gaseosa",
    'fluorine': "flúor",
    'iron, alpha': "hierro α",
    'iron(III) oxide, hematite': "óxido de hierro(III), hematita",
    'hydrogen atom': "átomo de hidrógeno",
    'hydrogen ion, aqueous': "ion hidrógeno, acuoso",
    'hydrogen iodide': "yoduro de hidrógeno",
    'hydroxyl radical': "radical hidroxilo",
    'hydroxide ion, aqueous': "ion hidróxido, acuoso",
    'hydrogen phosphate ion, aqueous': "ion hidrogenofosfato, acuoso",
    'hydrogen sulfate ion, aqueous': "ion hidrogenosulfato, acuoso",
    'normal hydrogen': "hidrógeno normal",
    'hydrogen molecule-ion, dihydrogen cation': "ion molecular de hidrógeno, catión dihidrógeno",
    'water': "agua",
    'hydrogen peroxide': "peróxido de hidrógeno",
    'dihydrogen phosphate ion, aqueous': "ion dihidrogenofosfato, acuoso",
    'hydrogen sulfide': "sulfuro de hidrógeno",
    'ammonia': "amoníaco",
    'phosphoric acid': "ácido fosfórico",
    'helium': "helio",
    'mercury': "mercurio",
    'iodine atom': "átomo de yodo",
    'iodine': "yodo",
    'potassium': "potasio",
    'potassium ion, aqueous': "ion potasio, acuoso",
    'krypton': "kriptón",
    'lithium': "litio",
    'magnesium': "magnesio",
    'magnesium sulfate': "sulfato de magnesio",
    'permanganate ion': "ion permanganato",
    'nitrogen atom': "átomo de nitrógeno",
    'nitrogen monoxide': "monóxido de nitrógeno",
    'nitrogen dioxide': "dióxido de nitrógeno",
    'nitrogen': "nitrógeno",
    'dinitrogen cation': "catión dinitrógeno",
    'dinitrogen tetroxide': "tetraóxido de dinitrógeno",
    'sodium': "sodio",
    'neon': "neón",
    'oxygen atom': "átomo de oxígeno",
    'oxygen': "oxígeno",
    'dioxygen cation': "catión dioxígeno",
    'lead(IV) oxide, plattnerite': "óxido de plomo(IV), plattnerita",
    'sulfur dioxide': "dióxido de azufre",
    'ozone': "ozono",
    'lead(II) sulfate, anglesite': "sulfato de plomo(II), anglesita",
    'phosphorus, element': "fósforo, elemento",
    'lead': "plomo",
    'sulfur, rhombic': "azufre, rómbico",
    'xenon': "xenón",
    'zinc': "zinc",
    'zinc(II) ion, aqueous': "ion zinc(II), acuoso",
    "adenosine 5'-diphosphate (ADP)": "adenosina 5'-difosfato (ADP)",
    "adenosine 5'-triphosphate (ATP)": "adenosina 5'-trifosfato (ATP)",
    'D-glucose (Glc)': "D-glucosa (Glc)",
    'D-glucose 6-phosphate (Glc6P)': "D-glucosa 6-fosfato (Glc6P)",
    'green fluorescent protein, mutant S65T': "proteína verde fluorescente, mutante S65T",
    'hemoglobin (human, in water)': "hemoglobina (humana, en agua)",
    'hen egg-white lysozyme': "lisozima de clara de huevo de gallina",
    'hexaaquanickel(II) ion': "ion hexaacuaníquel(II)",
    'inorganic orthophosphate, P$_\\mathrm{i}$ (Pi)': "ortofosfato inorgánico, P$_\\mathrm{i}$ (Pi)",
    'N-acetyl-L-tryptophanamide (NATA), the model compound for tryptophan fluorescence':
        "N-acetil-L-triptofanamida (NATA), el compuesto modelo de la fluorescencia del triptófano",
    'quinine sulfate (fluorescence quantum-yield standard)':
        "sulfato de quinina (patrón de rendimiento cuántico de fluorescencia)",
    'rhodopsin (visual pigment with the 11-cis-retinal chromophore)':
        "rodopsina (pigmento visual con el cromóforo 11-cis-retinal)",
    "tris(2,2'-bipyridyl)ruthenium(II) ion": "ion tris(2,2'-bipiridilo)rutenio(II)",
    # element names of the ionization-energy table (some are also card names above)
    'hydrogen': "hidrógeno",
    'beryllium': "berilio",
    'boron': "boro",
    'silicon': "silicio",
    'phosphorus': "fósforo",
    'sulfur': "azufre",
    'scandium': "escandio",
    'titanium': "titanio",
    'vanadium': "vanadio",
    'chromium': "cromo",
    'manganese': "manganeso",
    'iron': "hierro",
    'cobalt': "cobalto",
    'nickel': "níquel",
    'gallium': "galio",
    'germanium': "germanio",
    'arsenic': "arsénico",
    'selenium': "selenio",
    'bromine': "bromo",
    'rubidium': "rubidio",
    'cadmium': "cadmio",
    'cesium': "cesio",
    'gold': "oro",
}

LABELS = {
    '{0}(s)': "{0}(s)",
    'First ionization energy': "Primera energía de ionización",
    '{0}(aq)': "{0}(aq)",
    '{0} of formation of {1} from {2} and {3} ({4})': "{0} de formación de {1} a partir de {2} y {3} ({4})",
    '{0} of formation of {1} from {2} and two {3} ({4})':
        "{0} de formación de {1} a partir de {2} y dos {3} ({4})",
    'Molar mass, {0}': "Masa molar, {0}",
    'Standard values of {0}, {1}, and {2} of formation by temperature (crystal, up to {3})':
        "Valores estándar de {0}, {1} y {2} de formación en función de la temperatura (cristal, hasta {3})",
    'Shomate coefficients of {0}': "Coeficientes de Shomate de {0}",
    'Critical temperature, {0}': "Temperatura crítica, {0}",
    'Critical pressure, {0}': "Presión crítica, {0}",
    'Critical amount density': "Densidad molar crítica",
    '{0} ({1}, {2})': "{0} ({1}, {2})",
    'Viscosity, {0} ({1}, {2})': "Viscosidad, {0} ({1}, {2})",
    'Low-pressure isotherms (gas, {0}--{1})': "Isotermas a baja presión (gas, {0}--{1})",
    'Isotherms near the Boyle temperature (gas, {0}--{1})':
        "Isotermas cerca de la temperatura de Boyle (gas, {0}--{1})",
    'Isotherms at {0} and {1}': "Isotermas a {0} y {1}",
    'Gas constant of the equation of state': "Constante de los gases ideales de la ecuación de estado",
    '{0}(g)': "{0}(g)",
    'Liquid--vapor equilibrium at the normal boiling point: molar enthalpies and entropies of both phases':
        "Equilibrio líquido--vapor en el punto de ebullición normal: entalpías y entropías molares de ambas fases",
    'Thermal conductivity, {0} ({1}, {2})': "Conductividad térmica, {0} ({1}, {2})",
    'Viscosity and thermal conductivity along the {0} isobar (gas, {1}--{2})':
        "Viscosidad y conductividad térmica a lo largo de la isobara de {0} (gas, {1}--{2})",
    'Viscosity and thermal conductivity along the {0} isotherm (gas, {1}--{2})':
        "Viscosidad y conductividad térmica a lo largo de la isoterma de {0} (gas, {1}--{2})",
    'Self-diffusion coefficient, {0} ({1}, 1~atm)': "Coeficiente de autodifusión, {0} ({1}, 1~atm)",
    'Viscosity, {0} ({1})': "Viscosidad, {0} ({1})",
    'Thermal conductivity, {0} ({1})': "Conductividad térmica, {0} ({1})",
    '{0}(g, {1})': "{0}(g, {1})",
    'Electron affinity': "Afinidad electrónica",
    'Harmonic wavenumber, {0}': "Número de onda armónico, {0}",
    'Anharmonicity, {0}': "Anarmonicidad, {0}",
    'Rotational constant, {0}': "Constante rotacional, {0}",
    'Vibration--rotation constant': "Constante de vibración-rotación",
    'Equilibrium bond length, {0}': "Longitud de enlace en el equilibrio, {0}",
    'Standard values of {0}, {1}, and {2} of formation by temperature (ideal gas, up to {3})':
        "Valores estándar de {0}, {1} y {2} de formación en función de la temperatura (gas ideal, hasta {3})",
    'Relative atomic mass, {0}': "Masa atómica relativa, {0}",
    'Bond length': "Longitud de enlace",
    'Dipole moment': "Momento dipolar",
    'Second anharmonic term': "Segundo término anarmónico",
    'Centrifugal distortion, {0}': "Distorsión centrífuga, {0}",
    '{0}(s, graphite)': "{0}(s, grafito)",
    '{0}(s, diamond)': "{0}(s, diamante)",
    'Key points of the pressure--temperature phase diagram':
        "Puntos clave del diagrama de fases presión--temperatura",
    'Graphite--diamond equilibrium pressure': "Presión de equilibrio grafito--diamante",
    'Standard values of {0} and {1} by temperature (graphite, up to {2})':
        "Valores estándar de {0} y {1} en función de la temperatura (grafito, hasta {2})",
    'Energy levels, as wavenumbers above the ground level':
        "Niveles de energía, como números de onda sobre el nivel fundamental",
    'Half-life, {0}, {1}': "Semivida, {0}, {1}",
    'Nuclear spin, natural abundance, and magnetic moment, {0}':
        "Espín nuclear, abundancia natural y momento magnético, {0}",
    '{0} ({1})': "{0} ({1})",
    'Measured fundamental wavenumbers (gas)': "Números de onda fundamentales medidos (gas)",
    'Measured fundamental and harmonic wavenumbers (gas)':
        "Números de onda fundamentales medidos y números de onda armónicos (gas)",
    'Rotational constant, {0} (gas, ground vibrational state)':
        "Constante rotacional, {0} (gas, estado vibracional fundamental)",
    'Bond length, C--H': "Longitud de enlace, C--H",
    'Bond length, C--N': "Longitud de enlace, C--N",
    'Rotational constants (gas, ground vibrational state)':
        "Constantes rotacionales (gas, estado vibracional fundamental)",
    'Bond length, C--O': "Longitud de enlace, C--O",
    'Isotherm at {0}: pressure, amount density, and phase':
        "Isoterma a {0}: presión, densidad molar y fase",
    'Equilibrium bond length, {0}, C--H': "Longitud de enlace en el equilibrio, {0}, C--H",
    'Bond angle, H--C--H': "Ángulo de enlace, H--C--H",
    '{0}(l)': "{0}(l)",
    'Liquid--vapor equilibrium: {0}, {1}, and the molar enthalpies of both phases':
        "Equilibrio líquido--vapor: {0}, {1} y las entalpías molares de ambas fases",
    'Computing times of single-point energies, by method and basis set (late-1990s hardware)':
        "Tiempos de cálculo de energías en un solo punto, por método y conjunto de base "
        "(equipos de finales de la década de 1990)",
    'Pure rotational transition frequencies ({0})': "Frecuencias de las transiciones rotacionales puras ({0})",
    'Ionization energy': "Energía de ionización",
    'Spectroscopic constants and lifetimes of the excited state A\\,{0}':
        "Constantes espectroscópicas y tiempos de vida del estado excitado A\\,{0}",
    'Rotational line catalog: frequencies, intensities, and lower-state energies ({0})':
        "Catálogo de líneas rotacionales: frecuencias, intensidades y energías del estado inferior ({0})",
    'Residual entropy of the crystal': "Entropía residual del cristal",
    'Standard values of {0}, {1}, {2}, Gibbs-energy function, {3}, {4}, and {5} of formation by temperature (ideal gas, up to {6})':
        "Valores estándar de {0}, {1}, {2}, función de energía libre, {3}, {4} y {5} de formación "
        "en función de la temperatura (gas ideal, hasta {6})",
    'Bond length, C--S': "Longitud de enlace, C--S",
    '{0}({1}, {2})': "{0}({1}, {2})",
    'Isotherm at {0} (supercritical): pressure and amount density':
        "Isoterma a {0} (supercrítica): presión y densidad molar",
    'Liquid--vapor equilibrium: vapor pressure and amount densities ({0}--{1})':
        "Equilibrio líquido--vapor: presión de vapor y densidades molares ({0}--{1})",
    '{0}({1})': "{0}({1})",
    'Isochores near {0}: pressure at fixed amount density':
        "Isocoras cerca de {0}: presión a densidad molar fija",
    'Isotherm at {0}: amount density, molar enthalpy, and molar entropy':
        "Isoterma a {0}: densidad molar, entalpía molar y entropía molar",
    'Triple-point temperature': "Temperatura del punto triple",
    'Triple-point pressure': "Presión del punto triple",
    'Melting-pressure correlation (solid--liquid)': "Correlación de la presión de fusión (sólido--líquido)",
    'Sublimation-pressure correlation (solid--vapor)': "Correlación de la presión de sublimación (sólido--vapor)",
    'Sublimation temperature (1~atm)': "Temperatura de sublimación (1~atm)",
    'Liquid--vapor equilibrium at the triple-point temperature':
        "Equilibrio líquido--vapor a la temperatura del punto triple",
    "Henry's law solubility, {0} (water, {1}, dissolved CO{2} molecules)":
        "Solubilidad según la ley de Henry, {0} (agua, {1}, moléculas de CO{2} disueltas)",
    'Polarizability volume (gas, static isotropic mean)':
        "Volumen de polarizabilidad (gas, media isótropa estática)",
    'Bond length, C{0}C': "Longitud de enlace, C{0}C",
    'Bond length, C=C': "Longitud de enlace, C=C",
    'Bond angle, H--C--C': "Ángulo de enlace, H--C--C",
    'p{0} of ionization': "p{0} de ionización",
    '{0} of ionization': "{0} de ionización",
    'Bond length, C--C': "Longitud de enlace, C--C",
    'Antoine vapor-pressure parameters (liquid, {0}--{1})':
        "Parámetros de Antoine de la presión de vapor (líquido, {0}--{1})",
    'Surface tension of the liquid by Celsius temperature, with a linear fit':
        "Tensión superficial del líquido en función de la temperatura Celsius, con un ajuste lineal",
    'Density of the liquid ({0})': "Densidad del líquido ({0})",
    '{0} NMR chemical shifts by solvent ({1})': "Desplazamientos químicos de RMN de {0} según el solvente ({1})",
    '{0} NMR shift of the OH signal (in CDCl{1})':
        "Desplazamiento químico de la señal OH en RMN de {0} (en CDCl{1})",
    'Amount density of the liquid along the {0} isobar':
        "Densidad molar del líquido a lo largo de la isobara de {0}",
    'Amount density of the liquid along the {0} isotherm':
        "Densidad molar del líquido a lo largo de la isoterma de {0}",
    'Liquid--vapor equilibrium at the normal boiling point: amount density and molar entropy':
        "Equilibrio líquido--vapor en el punto de ebullición normal: densidad molar "
        "y entropía molar",
    'Liquid states: amount density and molar entropy':
        "Estados líquidos: densidad molar y entropía molar",
    'Vapor pressure of the liquid by temperature': "Presión de vapor del líquido en función de la temperatura",
    'Ultraviolet absorption bands (gas)': "Bandas de absorción ultravioleta (gas)",
    'Absorption maximum, {0} (in cyclohexane)': "Máximo de absorción, {0} (en ciclohexano)",
    'Molar absorption coefficient, {0} (in cyclohexane)': "Coeficiente de absorción molar, {0} (en ciclohexano)",
    'Osmotic virial coefficient {0} (molality basis, fit up to {1})':
        "Coeficiente del virial osmótico {0} (en términos de molalidad, ajuste hasta {1})",
    'Massic energy of combustion': "Energía específica de combustión",
    'Heat capacity, entropy, and enthalpy of the crystal by temperature (saturation pressure)':
        "Capacidad calorífica, entropía y entalpía del cristal en función de la temperatura "
        "(presión de saturación)",
    'Heat capacity, entropy, and enthalpy of the liquid by temperature (saturation pressure)':
        "Capacidad calorífica, entropía y entalpía del líquido en función de la temperatura "
        "(presión de saturación)",
    'Near-ultraviolet absorption band, {0} (phosphate buffer, pH 7)':
        "Banda de absorción en el ultravioleta cercano, {0} (solución amortiguadora de fosfato, pH 7)",
    'Molar absorption coefficient, {0} (phosphate buffer, pH 7)':
        "Coeficiente de absorción molar, {0} (solución amortiguadora de fosfato, pH 7)",
    'Fluorescence quantum yield (phosphate buffer, pH 7)':
        "Rendimiento cuántico de fluorescencia (solución amortiguadora de fosfato, pH 7)",
    'Emission maximum, {0} (phosphate buffer, pH 7)':
        "Máximo de emisión, {0} (solución amortiguadora de fosfato, pH 7)",
    'Absorption maxima and molar absorption coefficients of the {0} and {1} bands (in benzene)':
        "Máximos de absorción y coeficientes de absorción molar de las bandas {0} y {1} (en benceno)",
    'Absorption spectrum of the {0} band (in benzene)': "Espectro de absorción de la banda {0} (en benceno)",
    '{0} and {1} of rotation about the amide C--N bond (in CDCl{2})':
        "{0} y {1} de la rotación en torno al enlace amida C--N (en CDCl{2})",
    'Absorption maximum, molar absorption coefficient, and vibronic peaks (in cyclohexane)':
        "Máximo de absorción, coeficiente de absorción molar y picos vibrónicos (en ciclohexano)",
    'Fluorescence quantum yield, emission maximum, and vibronic peaks (in cyclohexane)':
        "Rendimiento cuántico de fluorescencia, máximo de emisión y picos vibrónicos (en ciclohexano)",
    'Fluorescence lifetime, interlaboratory mean (deoxygenated solutions, {0})':
        "Tiempo de vida de fluorescencia, media interlaboratorio (soluciones desoxigenadas, {0})",
    'Absorption maximum, {0} (basic ethanol)': "Máximo de absorción, {0} (etanol básico)",
    'Molar absorption coefficient, {0} (basic ethanol)': "Coeficiente de absorción molar, {0} (etanol básico)",
    'Fluorescence quantum yield (basic ethanol)': "Rendimiento cuántico de fluorescencia (etanol básico)",
    'Emission maximum, {0} (basic ethanol)': "Máximo de emisión, {0} (etanol básico)",
    'Absorption maximum, {0} (in hexane)': "Máximo de absorción, {0} (en hexano)",
    'Molar absorption coefficient, {0} (in hexane)': "Coeficiente de absorción molar, {0} (en hexano)",
    'Absorption spectrum: molar absorption coefficient by wavelength (in hexane)':
        "Espectro de absorción: coeficiente de absorción molar en función de la longitud de onda (en hexano)",
    'Mean activity coefficient, osmotic coefficient, and water activity by molality (aqueous, {0})':
        "Coeficiente de actividad medio, coeficiente osmótico y actividad del agua en función de la "
        "molalidad (solución acuosa, {0})",
    'Isotopic abundance, {0}': "Abundancia isotópica, {0}",
    'Nuclear spin and parity, {0}': "Espín nuclear y paridad, {0}",
    'Higher-order vibration--rotation terms and dipole moment by vibrational level':
        "Términos de vibración-rotación de orden superior y momento dipolar por nivel vibracional",
    'Osmotic coefficient and mean activity coefficient by molality (aqueous, {0})':
        "Coeficiente osmótico y coeficiente de actividad medio en función de la molalidad (solución acuosa, {0})",
    'Invariant points of the NaCl--water system (calculated)':
        "Puntos invariantes del sistema NaCl--agua (calculados)",
    'Partial molar volume at infinite dilution ({0})': "Volumen molar parcial a dilución infinita ({0})",
    'Lattice constant, edge of the cubic cell (s, rock-salt structure, {0})':
        "Constante de red, arista de la celda cúbica (s, estructura de sal gema, {0})",
    'X-ray 200 reflection: plane spacing, relative intensity, and Cu K{0} wavelength (s, {1})':
        "Reflexión 200 de rayos X: espaciado entre planos, intensidad relativa y longitud de onda "
        "Cu K{0} (s, {1})",
    'Second vibration--rotation constant': "Segunda constante de vibración-rotación",
    'Dunham coefficients of the ground state': "Coeficientes de Dunham del estado fundamental",
    '{0} (s)': "{0} (s)",
    'Standard values of {0} and {1} by temperature (crystal, up to {2})':
        "Valores estándar de {0} y {1} en función de la temperatura (cristal, hasta {2})",
    'K{0} X-ray wavelength': "Longitud de onda de la línea K{0} de rayos X",
    'Balmer {0} line: Ritz wavelength in air and transition rate':
        "Línea {0} de Balmer: longitud de onda de Ritz en aire y probabilidad de transición",
    'Vibrational change of {0}': "Variación de {0} con el nivel vibracional",
    'Zero-point energy, as wavenumber (ground state, from the potential minimum)':
        "Energía del punto cero, como número de onda (estado fundamental, desde el mínimo del potencial)",
    'Measured {0} for H{1} + D{2} {3} 2\\,HD (magnetic-sector and quadrupole series, {4})':
        "Valor medido de {0} para H{1} + D{2} {3} 2\\,HD (series con sector magnético y con cuadrupolo, {4})",
    'Zero-point energy, as wavenumber': "Energía del punto cero, como número de onda",
    'Balmer lines: wavelengths in air and relative intensities':
        "Líneas de Balmer: longitudes de onda en aire e intensidades relativas",
    'Balmer lines: observed and Ritz wavelengths in air, transition rates, and level energies':
        "Líneas de Balmer: longitudes de onda observadas y de Ritz en aire, probabilidades de transición "
        "y energías de los niveles",
    'Nuclear spin, natural abundance, magnetic moment, and quadrupole moment, {0}':
        "Espín nuclear, abundancia natural, momento magnético y momento cuadrupolar, {0}",
    'Rotational constant, {0} (lowest vibrational level)':
        "Constante rotacional, {0} (nivel vibracional más bajo)",
    'Centrifugal distortion, {0} (lowest vibrational level)':
        "Distorsión centrífuga, {0} (nivel vibracional más bajo)",
    'Spin--orbit coupling constant (ground state, {0})':
        "Constante de acoplamiento espín-órbita (estado fundamental, {0})",
    'Joule--Thomson coefficient {0} along the {1} isobar (gas)':
        "Coeficiente de Joule-Thomson {0} a lo largo de la isobara de {1} (gas)",
    'Percentage of parahydrogen at equilibrium by temperature':
        "Porcentaje de parahidrógeno en el equilibrio en función de la temperatura",
    'Ortho--para conversion rate constant, liquid (uncatalyzed)':
        "Constante de velocidad de la conversión orto-para, líquido (sin catalizar)",
    'Ortho--para conversion rate constant, solid (uncatalyzed, initial)':
        "Constante de velocidad de la conversión orto-para, sólido (sin catalizar, inicial)",
    'Vapor-pressure rise from ortho--para conversion (liquid normal hydrogen at its normal boiling point)':
        "Aumento de la presión de vapor por la conversión orto-para (hidrógeno normal líquido en su punto "
        "de ebullición normal)",
    '{0} of normal hydrogen by temperature (gas, {1})':
        "{0} del hidrógeno normal en función de la temperatura (gas, {1})",
    '{0} of parahydrogen by temperature (gas, {1})':
        "{0} del parahidrógeno en función de la temperatura (gas, {1})",
    'Hartree--Fock energy and bond length, by basis set':
        "Energía de Hartree-Fock y longitud de enlace, por conjunto de base",
    'Specific enthalpy of ice at the triple point': "Entalpía específica del hielo en el punto triple",
    '{0} (l, {1}, {2})': "{0} (l, {1}, {2})",
    'Standard values of {0}, {1}, and {2} by temperature (ideal gas, up to {3})':
        "Valores estándar de {0}, {1} y {2} en función de la temperatura (gas ideal, hasta {3})",
    'Specific entropy of ice at absolute zero': "Entropía específica del hielo en el cero absoluto",
    'Ice Ih at the triple point and the normal melting point: specific enthalpy, entropy, and heat capacity':
        "Hielo Ih en el punto triple y en el punto de fusión normal: entalpía, entropía y capacidad "
        "calorífica específicas",
    '{0} (l, triple point)': "{0} (l, punto triple)",
    'Liquid water along the {0} isobar: molar enthalpy, entropy, and {1}':
        "Agua líquida a lo largo de la isobara de {0}: entalpía molar, entropía y {1}",
    'Standard values of {0} by temperature (ideal gas, up to {1})':
        "Valores estándar de {0} en función de la temperatura (gas ideal, hasta {1})",
    'Liquid--vapor equilibrium: vapor pressure and molar enthalpies ({0}--{1})':
        "Equilibrio líquido--vapor: presión de vapor y entalpías molares ({0}--{1})",
    'Liquid--vapor equilibrium at the triple point and the normal boiling point: amount density and molar entropy':
        "Equilibrio líquido--vapor en el punto triple y en el punto de ebullición normal: densidad "
        "molar y entropía molar",
    'Ice Ih at the triple point and the normal melting point: specific Gibbs energy and density':
        "Hielo Ih en el punto triple y en el punto de fusión normal: energía libre específica y densidad",
    'Melting-pressure correlations of the ice phases':
        "Correlaciones de la presión de fusión de las fases del hielo",
    'Triple points of two ice phases with the liquid': "Puntos triples de dos fases del hielo con el líquido",
    'Sublimation-pressure correlation of ice Ih ({0}--{1})':
        "Correlación de la presión de sublimación del hielo Ih ({0}--{1})",
    'Check values of the melting- and sublimation-pressure equations':
        "Valores de comprobación de las ecuaciones de la presión de fusión y de la presión de sublimación",
    'Surface-tension correlation (liquid--vapor, triple point to {0})':
        "Correlación de la tensión superficial (líquido--vapor, del punto triple a {0})",
    'Contact angle on clean glass': "Ángulo de contacto sobre vidrio limpio",
    'Residual entropy of ice': "Entropía residual del hielo",
    'Debye--Hückel slope for {0} (molality scale, water, {1})':
        "Pendiente de Debye-Hückel para {0} (escala de molalidad, agua, {1})",
    'Relative permittivity by temperature (liquid water, {0})':
        "Permitividad relativa en función de la temperatura (agua líquida, {0})",
    'Osmotic Debye--Hückel slope {0} by temperature (liquid water, {1})':
        "Pendiente osmótica de Debye-Hückel {0} en función de la temperatura (agua líquida, {1})",
    'p{0} of liquid water (IAPWS correlation)': "p{0} del agua líquida (correlación de la IAPWS)",
    'p{0} correlation parameters': "Parámetros de la correlación de p{0}",
    'Freezing point--osmolality conversion parameters':
        "Parámetros de conversión entre punto de congelación y osmolalidad",
    'Liquid-water amount density ({0}, {1})': "Densidad molar del agua líquida ({0}, {1})",
    'Equilibrium bond length, {0}, O--H': "Longitud de enlace en el equilibrio, {0}, O--H",
    'Bond angle, H--O--H': "Ángulo de enlace, H--O--H",
    'Viscosity and thermal conductivity of the liquid along the {0} isobar':
        "Viscosidad y conductividad térmica del líquido a lo largo de la isobara de {0}",
    'Self-diffusion coefficient of the liquid by Celsius temperature':
        "Coeficiente de autodifusión del líquido en función de la temperatura Celsius",
    'Vertical ionization energies of the valence orbitals (gas, photoelectron spectrum)':
        "Energías de ionización verticales de los orbitales de valencia (gas, espectro fotoelectrónico)",
    'Hartree--Fock orbital energies (two basis sets)':
        "Energías orbitales de Hartree-Fock (dos conjuntos de base)",
    'Koopmans ionization energies from Hartree--Fock, by basis set':
        "Energías de ionización de Koopmans a partir de Hartree-Fock, por conjunto de base",
    'Computed total energies, by method and basis set':
        "Energías totales calculadas, por método y conjunto de base",
    'Computed O--H bond length and H--O--H angle, by method and basis set':
        "Longitud de enlace O--H y ángulo H--O--H calculados, por método y conjunto de base",
    'Computed harmonic wavenumbers (unscaled, by method)':
        "Números de onda armónicos calculados (sin escalar, por método)",
    'Longitudinal relaxation rate {0} of {1} (pure water, oxygen-free)':
        "Velocidad de relajación longitudinal {0} de {1} (agua pura, sin oxígeno)",
    'Bond angle, H--S--H': "Ángulo de enlace, H--S--H",
    'Bond length, N--H': "Longitud de enlace, N--H",
    'Bond angle, H--N--H': "Ángulo de enlace, H--N--H",
    'Rotational constants in frequency units (ground vibrational state)':
        "Constantes rotacionales en unidades de frecuencia (estado vibracional fundamental)",
    'Stepwise ionization: p{0}, {1}, {2}, and {3} ({4}, zero ionic strength)':
        "Ionización por etapas: p{0}, {1}, {2} y {3} ({4}, fuerza iónica nula)",
    'Diffusion coefficient, helium isotopes ({0}, 1~atm)':
        "Coeficiente de difusión, isótopos del helio ({0}, 1~atm)",
    'Lambda-point temperature (liquid helium-4, on the vapor-pressure curve)':
        "Temperatura del punto lambda (helio-4 líquido, sobre la curva de presión de vapor)",
    'Contact angle on glass': "Ángulo de contacto sobre vidrio",
    'Strong lines: wavelengths in air and relative intensities':
        "Líneas intensas: longitudes de onda en aire e intensidades relativas",
    'Resonance and intercombination lines: wavelengths, transition rates, and level energies':
        "Líneas de resonancia y de intercombinación: longitudes de onda, probabilidades de transición "
        "y energías de los niveles",
    'Spectroscopic constants of the excited state B\\,{0}':
        "Constantes espectroscópicas del estado excitado B\\,{0}",
    'Absorption maximum, {0} (aqueous)': "Máximo de absorción, {0} (medio acuoso)",
    'Molar absorption coefficient, {0} (aqueous)': "Coeficiente de absorción molar, {0} (medio acuoso)",
    'Amount density, {0} and {1} along the {2} isobar (gas, {3}--{4})':
        "Densidad molar, {0} y {1} a lo largo de la isobara de {2} (gas, {3}--{4})",
    "Henry's law solubility, {0} (water, {1})": "Solubilidad según la ley de Henry, {0} (agua, {1})",
    'Standard values of {0}, {1}, {2}, and Gibbs-energy function by temperature (ideal gas, up to {3})':
        "Valores estándar de {0}, {1}, {2} y de la función de energía libre en función de la temperatura "
        "(gas ideal, hasta {3})",
    'Spectroscopic constants of the lowest electronic states of the ion':
        "Constantes espectroscópicas de los estados electrónicos más bajos del ion",
    'D lines: wavelengths in air and relative intensities':
        "Líneas D: longitudes de onda en aire e intensidades relativas",
    'D lines: observed and Ritz wavelengths in air, transition rates, and level energies':
        "Líneas D: longitudes de onda observadas y de Ritz en aire, probabilidades de transición "
        "y energías de los niveles",
    'Red laser line, wavelength in air': "Línea roja del láser, longitud de onda en aire",
    'Energy levels of the helium--neon laser, as wavenumbers above the ground level':
        "Niveles de energía del láser de helio-neón, como números de onda sobre el nivel fundamental",
    'Dissolved-oxygen saturation correlation (fresh water under air, {0}~atm, {1}--{2})':
        "Correlación de saturación de oxígeno disuelto (agua dulce en contacto con aire, {0}~atm, {1}--{2})",
    'Diffusion coefficient in water ({0})': "Coeficiente de difusión en agua ({0})",
    'Term energies of the lowest electronic states': "Energías de término de los estados electrónicos más bajos",
    'Bond length, S--O': "Longitud de enlace, S--O",
    'Bond angle, O--S--O': "Ángulo de enlace, O--S--O",
    'Absorption cross section at the {0} mercury line ({1} and {2})':
        "Sección eficaz de absorción en la línea del mercurio de {0} ({1} y {2})",
    'Primary quantum yield of O({0}D) by wavelength range ({1})':
        "Rendimiento cuántico primario de O({0}D) por intervalo de longitud de onda ({1})",
    'Standard values of {0} and {1} by temperature (crystal and liquid, up to {2})':
        "Valores estándar de {0} y {1} en función de la temperatura (cristal y líquido, hasta {2})",
    'Diffusion coefficient in saline': "Coeficiente de difusión en solución salina",
    'Excitation maximum, {0} (aqueous solution)': "Máximo de excitación, {0} (solución acuosa)",
    'Emission maximum, {0} (aqueous solution)': "Máximo de emisión, {0} (solución acuosa)",
    'Fluorescence lifetime (aqueous solution)': "Tiempo de vida de fluorescencia (solución acuosa)",
    'Rotational correlation time (aqueous solution)': "Tiempo de correlación rotacional (solución acuosa)",
    'Fluorescence quantum yield': "Rendimiento cuántico de fluorescencia",
    'Molar absorption coefficients of oxy- and deoxyhemoglobin by wavelength (per mole of hemoglobin)':
        "Coeficientes de absorción molar de la oxihemoglobina y la desoxihemoglobina en función de la "
        "longitud de onda (por mol de hemoglobina)",
    'Unfolding midpoint temperature (glycine buffer, pH 2.5)':
        "Temperatura del punto medio del desplegamiento (solución amortiguadora de glicina, pH 2.5)",
    'Enthalpy of unfolding at the midpoint (glycine buffer, pH 2.5)':
        "Entalpía de desplegamiento en el punto medio (solución amortiguadora de glicina, pH 2.5)",
    'Heat capacity of unfolding (glycine buffer, pH 2.5)':
        "Capacidad calorífica de desplegamiento (solución amortiguadora de glicina, pH 2.5)",
    'Unfolding midpoint temperature, interlaboratory mean (HCl--glycine buffer, pH 2.4)':
        "Temperatura del punto medio del desplegamiento, media interlaboratorio (solución amortiguadora "
        "de HCl--glicina, pH 2.4)",
    'Enthalpy of unfolding, interlaboratory mean (HCl--glycine buffer, pH 2.4)':
        "Entalpía de desplegamiento, media interlaboratorio (solución amortiguadora de HCl--glicina, pH 2.4)",
    'd--d absorption maxima and molar absorption coefficients (aqueous)':
        "Máximos de absorción d-d y coeficientes de absorción molar (medio acuoso)",
    'Stern--Volmer constants and quenching rate constants (acrylamide quenching)':
        "Constantes de Stern-Volmer y constantes de velocidad de desactivación (desactivación por acrilamida)",
    'Absorption maximum, {0} ({1} H{2}SO{3})': "Máximo de absorción, {0} (en H{2}SO{3} {1})",
    'Molar absorption coefficient, {0} ({1} H{2}SO{3})': "Coeficiente de absorción molar, {0} (en H{2}SO{3} {1})",
    'Fluorescence quantum yield ({0} H{1}SO{2})': "Rendimiento cuántico de fluorescencia (en H{1}SO{2} {0})",
    'Emission maximum, {0} ({1} H{2}SO{3})': "Máximo de emisión, {0} (en H{2}SO{3} {1})",
    'Isomerization quantum yield at {0} (bovine, {1})':
        "Rendimiento cuántico de isomerización a {0} (rodopsina bovina, {1})",
    'Uncertainty of the isomerization quantum yield at {0}':
        "Incertidumbre del rendimiento cuántico de isomerización a {0}",
    'Fractional decrease of the quantum yield at {0}': "Disminución relativa del rendimiento cuántico a {0}",
    'Molar absorption coefficient used in the analysis': "Coeficiente de absorción molar usado en el análisis",
    'Absorption maximum, {0} (water)': "Máximo de absorción, {0} (agua)",
    'Molar absorption coefficient, {0} (water)': "Coeficiente de absorción molar, {0} (agua)",
    'Emission quantum yield (water)': "Rendimiento cuántico de emisión (agua)",
    'Emission maximum, {0} (water)': "Máximo de emisión, {0} (agua)",
}

CREDITS = {
    "The Magdeburg hemispheres demonstration, plate Iconismus XI of Otto von Guericke's Experimenta nova (ut vocantur) Magdeburgica de vacuo spatio (Amsterdam, 1672), Unidentified engraver, 1672. Public domain (published 1672; tagged PD-old-100 on the file page). Source: \\url{https://commons.wikimedia.org/wiki/File:Magdeburg.jpg}":
        "El experimento de los hemisferios de Magdeburgo, lámina Iconismus XI de Experimenta nova (ut "
        "vocantur) Magdeburgica de vacuo spatio de Otto von Guericke (Ámsterdam, 1672), grabador no "
        "identificado, 1672. Dominio público (publicado en 1672; con la etiqueta PD-old-100 en la página "
        "del archivo). "
        "Fuente: \\url{https://commons.wikimedia.org/wiki/File:Magdeburg.jpg}",
    'Heike Kamerlingh Onnes (left) and Johannes Diderik van der Waals at the helium liquefier in Leiden, Unknown photographer, 1908 or 1911 (sources differ). Public domain (tagged PD-old-70-expired, published before 1931, on the file page). Source: \\url{https://commons.wikimedia.org/wiki/File:Heike_Kamerlingh_Onnes_and_Johannes_Diderik_van_der_Waals.jpg}':
        "Heike Kamerlingh Onnes (a la izquierda) y Johannes Diderik van der Waals junto al licuefactor de "
        "helio de Leiden, fotógrafo desconocido, 1908 o 1911 (las fuentes difieren). Dominio público (con "
        "la etiqueta PD-old-70-expired en la página del archivo; publicado antes de 1931). "
        "Fuente: \\url{https://commons.wikimedia.org/wiki/File:Heike_Kamerlingh_Onnes_and_Johannes_Diderik_van_der_Waals.jpg}",
    "Joule's apparatus (paddle wheel turned by a falling weight), engraving from Harper's New Monthly Magazine, August 1869, Unidentified engraver, 1869. Public domain (published 1869 in the US; tagged PD-1923 on the file page). Source: \\url{https://commons.wikimedia.org/wiki/File:Joule's_Apparatus_(Harper's_Scan).png}":
        "Aparato de Joule (una rueda de paletas movida por un peso que cae), grabado de "
        "\\en{Harper's New Monthly Magazine}, agosto de 1869, grabador no identificado, 1869. Dominio "
        "público (publicado en 1869 en los Estados Unidos; con la etiqueta PD-1923 en la página del "
        "archivo). "
        "Fuente: \\url{https://commons.wikimedia.org/wiki/File:Joule's_Apparatus_(Harper's_Scan).png}",
    "First page of Carnot's text, “Reflections on the Motive-Power of Heat, and on Machines Fitted to Develop That Power,” in Reflections on the Motive Power of Heat, from the original French of N.-L.-S. Carnot, ed. and transl. R. H. Thurston, 2nd rev. ed. (John Wiley \\& Sons, New York, 1897), p. 37, Sadi Carnot (1796–1832), author; Robert Henry Thurston (1839–1903), translator and editor, 1897. Public domain (published in the US in 1897; tagged PD-US on the file page; all creators died by 1907). Source: \\url{https://commons.wikimedia.org/w/index.php?title=File:Reflections_on_the_Motive_Power_of_Heat.djvu&page=59}":
        "Primera página del texto de Carnot \\en{“Reflections on the Motive-Power of Heat, and on Machines "
        "Fitted to Develop That Power”}, en \\en{Reflections on the Motive Power of Heat, from the original "
        "French of N.-L.-S. Carnot}, ed. y trad. de R. H. Thurston, 2.ª ed. rev. (John Wiley \\& Sons, "
        "Nueva York, 1897), pág. 37, Sadi Carnot (1796–1832), autor; Robert Henry Thurston (1839–1903), "
        "traductor y editor, 1897. Dominio público (publicado en los Estados Unidos en 1897; con la "
        "etiqueta PD-US en la página del archivo; todos los autores habían muerto en 1907). "
        "Fuente: \\url{https://commons.wikimedia.org/w/index.php?title=File:Reflections_on_the_Motive_Power_of_Heat.djvu&page=59}",
    'Human erythrocytes (red blood cells) in hypertonic, isotonic and hypotonic solution, phase-contrast light micrographs (Commons file “Human Erythrocytes OsmoticPressure PhaseContrast Plain.svg”), Zephyris (Wikimedia Commons user), own work, 2012-02-16. CC BY-SA 3.0 (self|cc-by-sa-3.0 on the file page). Modified: Converted from SVG to PNG and brightened. License: \\url{https://creativecommons.org/licenses/by-sa/3.0/}. Source: \\url{https://commons.wikimedia.org/wiki/File:Human_Erythrocytes_OsmoticPressure_PhaseContrast_Plain.svg}':
        "Eritrocitos humanos (glóbulos rojos) en solución hipertónica, isotónica e hipotónica, micrografías "
        "ópticas de contraste de fases (archivo de Commons \\en{“Human Erythrocytes OsmoticPressure "
        "PhaseContrast Plain.svg”}), Zephyris (usuario de Wikimedia Commons), obra propia, 2012-02-16. "
        "CC BY-SA 3.0 (self|cc-by-sa-3.0 en la página del archivo). Modificado: convertido de SVG a PNG y "
        "aclarado. "
        "Licencia: \\url{https://creativecommons.org/licenses/by-sa/3.0/}. "
        "Fuente: \\url{https://commons.wikimedia.org/wiki/File:Human_Erythrocytes_OsmoticPressure_PhaseContrast_Plain.svg}",
    'Single-ampoule photographs of a 3-picoline–deuterium oxide mixture near its critical concentration, lower row of Figure 2 of J. Kalabiński, A. Drozd-Rzoska and S. J. Rzoska, “New insight into 3-picoline-deuterium oxide (D2O) mixtures of limited miscibility with the lower critical consolute temperature,” Eur. Phys. J. E 45, 73 (2022), doi:10.1140/epje/s10189-022-00224-z, J. Kalabiński, A. Drozd-Rzoska and S. J. Rzoska, 2022. CC BY 4.0 (article page: “© The Author(s) 2022. This article is licensed under a Creative Commons Attribution 4.0 International License”). Modified: Cropped to the bottom row and brightened. License: \\url{https://creativecommons.org/licenses/by/4.0/}. Source: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC9458598/}':
        "Fotografías de ampollas individuales con una mezcla de 3-picolina y óxido de deuterio cerca de su "
        "concentración crítica, fila inferior de la figura 2 de J. Kalabiński, A. Drozd-Rzoska y "
        "S. J. Rzoska, \\en{“New insight into 3-picoline-deuterium oxide (D2O) mixtures of limited "
        "miscibility with the lower critical consolute temperature”}, \\en{Eur. Phys. J. E} 45, 73 (2022), "
        "doi:10.1140/epje/s10189-022-00224-z, J. Kalabiński, A. Drozd-Rzoska y S. J. Rzoska, 2022. "
        "CC BY 4.0 (página del artículo: \\en{“© The Author(s) 2022. This article is licensed under a "
        "Creative Commons Attribution 4.0 International License”}). Modificado: recortado a la fila "
        "inferior y aclarado. "
        "Licencia: \\url{https://creativecommons.org/licenses/by/4.0/}. "
        "Fuente: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC9458598/}",
    'SEM micrograph of a PEMFC membrane-electrode assembly (MEA) cross section with a non-precious-metal catalyst cathode and a Pt/C anode, false colors applied for clarity (Commons file “SEM micrograph of an MEA cross section.jpg”), Xi Yin (Wikimedia Commons user Yx007yx007), own work, 2017-05-26. CC BY-SA 4.0 (self|cc-by-sa-4.0 on the file page). License: \\url{https://creativecommons.org/licenses/by-sa/4.0/}. Source: \\url{https://commons.wikimedia.org/wiki/File:SEM_micrograph_of_an_MEA_cross_section.jpg}':
        "Micrografía electrónica de barrido de la sección transversal de un ensamblaje membrana-electrodo "
        "(MEA) de una celda de combustible de membrana de intercambio de protones (PEMFC), con un cátodo "
        "de catalizador sin metales preciosos y un ánodo de Pt/C, en colores falsos para mayor claridad "
        "(archivo de Commons \\en{“SEM micrograph of an MEA cross section.jpg”}), Xi Yin (usuario de "
        "Wikimedia Commons Yx007yx007), obra propia, 2017-05-26. CC BY-SA 4.0 (self|cc-by-sa-4.0 en la "
        "página del archivo). "
        "Licencia: \\url{https://creativecommons.org/licenses/by-sa/4.0/}. "
        "Fuente: \\url{https://commons.wikimedia.org/wiki/File:SEM_micrograph_of_an_MEA_cross_section.jpg}",
    'SEM images of Cr–Mn–Ni–N–Cu austenitic stainless steel aged at 750 °C for 10 min and 120 min after the double-loop electrochemical potentiokinetic reactivation (DL-EPR) test, Figure 5a and 5d of G. Liu, Y. Liu, Y. Cheng, J. Li and Y. Jiang, “The Intergranular Corrosion Susceptibility of Metastable Austenitic Cr–Mn–Ni–N–Cu High-Strength Stainless Steel under Various Heat Treatments,” Materials 12, 1385 (2019), doi:10.3390/ma12091385, G. Liu, Y. Liu, Y. Cheng, J. Li and Y. Jiang, 2019. CC BY 4.0 (article page: “© 2019 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license”). Modified: Cropped to panels (a) and (d) and brightened uniformly (gamma 0.70). License: \\url{https://creativecommons.org/licenses/by/4.0/}. Source: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC6539159/}':
        "Imágenes de microscopía electrónica de barrido de un acero inoxidable austenítico Cr–Mn–Ni–N–Cu "
        "envejecido a 750 °C durante 10 min y 120 min, tras el ensayo de reactivación electroquímica "
        "potenciocinética de doble lazo (DL-EPR), figuras 5a y 5d de G. Liu, Y. Liu, Y. Cheng, J. Li y "
        "Y. Jiang, \\en{“The Intergranular Corrosion Susceptibility of Metastable Austenitic "
        "Cr–Mn–Ni–N–Cu High-Strength Stainless Steel under Various Heat Treatments”}, \\en{Materials} 12, "
        "1385 (2019), doi:10.3390/ma12091385, G. Liu, Y. Liu, Y. Cheng, J. Li y Y. Jiang, 2019. CC BY 4.0 "
        "(página del artículo: \\en{“© 2019 by the authors. Licensee MDPI, Basel, Switzerland. This "
        "article is an open access article distributed under the terms and conditions of the Creative "
        "Commons Attribution (CC BY) license”}). Modificado: recortado a los paneles (a) y (d) y aclarado "
        "de manera uniforme (gamma 0.70). "
        "Licencia: \\url{https://creativecommons.org/licenses/by/4.0/}. "
        "Fuente: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC6539159/}",
    'Belousov–Zhabotinsky reaction pattern in a Petri dish, Steinbock laboratory, Florida State University (Commons file “Belousov-Zhabotinsky reaction pattern - Steinbock laboratory.jpg”), Amrutha SV and Oliver Steinbock, Department of Chemistry and Biochemistry, Florida State University (uploaded by Wikimedia Commons user OStChem, own work), 2026-11-21. CC BY 4.0 (self|cc-by-4.0 on the file page). Modified: Downscaled; no other change. License: \\url{https://creativecommons.org/licenses/by/4.0/}. Source: \\url{https://commons.wikimedia.org/wiki/File:Belousov-Zhabotinsky_reaction_pattern_-_Steinbock_laboratory.jpg}':
        "Patrón de la reacción de Belousov-Zhabotinsky en una placa de Petri, laboratorio Steinbock, "
        "\\en{Florida State University} (archivo de Commons \\en{“Belousov-Zhabotinsky reaction pattern - "
        "Steinbock laboratory.jpg”}), Amrutha SV y Oliver Steinbock, \\en{Department of Chemistry and "
        "Biochemistry, Florida State University} (subido por el usuario de Wikimedia Commons OStChem, obra "
        "propia), 2026-11-21. CC BY 4.0 (self|cc-by-4.0 en la página del archivo). Modificado: reducido de "
        "tamaño; sin otros cambios. "
        "Licencia: \\url{https://creativecommons.org/licenses/by/4.0/}. "
        "Fuente: \\url{https://commons.wikimedia.org/wiki/File:Belousov-Zhabotinsky_reaction_pattern_-_Steinbock_laboratory.jpg}",
    "Section of the solar spectrum with the yellow sodium D line, from the plate of Joseph von Fraunhofer's “Bestimmung des Brechungs- und Farbenzerstreuungs-Vermögens verschiedener Glasarten, in Bezug auf die Vervollkommnung achromatischer Fernröhre” (Denkschriften der Königlichen Akademie der Wissenschaften zu München 5, 1817), Joseph von Fraunhofer (1787–1826), 1817. Public domain (published 1817; author died 1826; the file page carries the public-domain notice for countries with a copyright term of the author's life plus 100 years or fewer, the PD-old-100-expired category and the Creative Commons Public Domain Mark 1.0). Source: \\url{https://commons.wikimedia.org/wiki/File:Fraunhofer_solar_spectrum_with_sodium_D_line,_1817.jpg}":
        "Fragmento del espectro solar con la línea D amarilla del sodio, de la lámina de “Bestimmung des "
        "Brechungs- und Farbenzerstreuungs-Vermögens verschiedener Glasarten, in Bezug auf die "
        "Vervollkommnung achromatischer Fernröhre” de Joseph von Fraunhofer (Denkschriften der Königlichen "
        "Akademie der Wissenschaften zu München 5, 1817), Joseph von Fraunhofer (1787–1826), 1817. Dominio "
        "público (publicado en 1817; el autor murió en 1826; la página del archivo lleva el aviso de "
        "dominio público para los países cuyo plazo de protección es la vida del autor más 100 años o "
        "menos, la categoría PD-old-100-expired y la \\en{Creative Commons Public Domain Mark 1.0}). "
        "Fuente: \\url{https://commons.wikimedia.org/wiki/File:Fraunhofer_solar_spectrum_with_sodium_D_line,_1817.jpg}",
    'CdSe quantum dots of five sizes (2.0 to 4.2 nm) under ultraviolet light (Commons file “CdSe Quantum Dots.jpg”, source Rice University), Michael S. Wong, Rice University, 2013-05-31. CC BY-SA 3.0 (cc-by-sa-3.0 on the file page, with Wikimedia VRT permission ticket 2013070710006837). Modified: Cropped to remove the logo and the label. License: \\url{https://creativecommons.org/licenses/by-sa/3.0/}. Source: \\url{https://commons.wikimedia.org/wiki/File:CdSe_Quantum_Dots.jpg}':
        "Puntos cuánticos de CdSe de cinco tamaños (de 2.0 a 4.2 nm) bajo luz ultravioleta (archivo de "
        "Commons \\en{“CdSe Quantum Dots.jpg”}, procedente de \\en{Rice University}), Michael S. Wong, "
        "\\en{Rice University}, 2013-05-31. CC BY-SA 3.0 (cc-by-sa-3.0 en la página del archivo, con "
        "autorización registrada en el sistema VRT de Wikimedia, número 2013070710006837). Modificado: "
        "recortado para quitar el "
        "logotipo y el rótulo. "
        "Licencia: \\url{https://creativecommons.org/licenses/by-sa/3.0/}. "
        "Fuente: \\url{https://commons.wikimedia.org/wiki/File:CdSe_Quantum_Dots.jpg}",
    "Topographs of a circular quantum corral of 12 Fe adatoms (radius 4.5 nm) and of an elliptical quantum corral (semi-major axis 6.8 nm, eccentricity 0.5) on Ag(111), Fig. 1a and 1e of Q. Li, X. Li, B. Miao, L. Sun, G. Chen, P. Han and H. Ding, ``Kondo-free mirages in elliptical quantum corrals'', Nat. Commun. 11, 1400 (2020), doi:10.1038/s41467-020-15137-8, Q. Li, X. Li, B. Miao, L. Sun, G. Chen, P. Han and H. Ding, 2020. CC BY 4.0 (article page: ``This article is licensed under a Creative Commons Attribution 4.0 International License'', © The Author(s) 2020). Modified: Panels a and e of Fig. 1 cropped and placed side by side; the panel letters and the size labels removed. License: \\url{https://creativecommons.org/licenses/by/4.0/}. Source: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC7075878/}":
        "Imágenes topográficas de un corral cuántico circular de 12 adátomos de Fe (radio 4.5 nm) y de un "
        "corral cuántico elíptico (semieje mayor 6.8 nm, excentricidad 0.5) sobre Ag(111), fig. 1a y 1e de "
        "Q. Li, X. Li, B. Miao, L. Sun, G. Chen, P. Han y H. Ding, \\en{“Kondo-free mirages in elliptical "
        "quantum corrals”}, \\en{Nat. Commun.} 11, 1400 (2020), doi:10.1038/s41467-020-15137-8, Q. Li, "
        "X. Li, B. Miao, L. Sun, G. Chen, P. Han y H. Ding, 2020. CC BY 4.0 (página del artículo: \\en{“This "
        "article is licensed under a Creative Commons Attribution 4.0 International License”, © The "
        "Author(s) 2020}). Modificado: paneles a y e de la fig. 1 recortados y colocados uno junto a otro; "
        "se quitaron las letras de los paneles y los rótulos de tamaño. "
        "Licencia: \\url{https://creativecommons.org/licenses/by/4.0/}. "
        "Fuente: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC7075878/}",
    '“Fig. 15. Spectroscope de MM. Bunsen et Kirchoff” [sic], engraving from Ch. Vibert, Précis de toxicologie clinique \\& médico-légale, 2nd ed. (J.-B. Baillière et fils, Paris, 1907) (Commons file “Spectroscope Bunsen \\& Kirchhoff.jpg”), Unidentified engraver; book by Charles-Albert Vibert (died 1918), 1907. Public domain (published in France in 1907, or 1900 for the first edition; tagged PD-old on the file page; author died 1918, engraver anonymous). Source: \\url{https://commons.wikimedia.org/w/index.php?curid=17377911}':
        "“Fig. 15. Spectroscope de MM. Bunsen et Kirchoff” [sic], grabado de Ch. Vibert, Précis de "
        "toxicologie clinique \\& médico-légale, 2.ª ed. (J.-B. Baillière et fils, París, 1907) (archivo "
        "de Commons “Spectroscope Bunsen \\& Kirchhoff.jpg”), grabador no identificado; libro de "
        "Charles-Albert Vibert (murió en 1918), 1907. Dominio público (publicado en Francia en 1907, y la "
        "primera edición en 1900; con la etiqueta PD-old en la página del archivo; el autor murió en 1918, "
        "el grabador es anónimo). "
        "Fuente: \\url{https://commons.wikimedia.org/w/index.php?curid=17377911}",
    'Grave of Ludwig Boltzmann in the Vienna Central Cemetery (Wiener Zentralfriedhof), with his bust and the inscription S = k log W, Bautsch (Wikimedia Commons user), photograph, 2021-08-04. CC0 1.0 Universal Public Domain Dedication (as stated on the file page; own work of the uploader). Source: \\url{https://commons.wikimedia.org/wiki/File:Ludwig.Boltzmann.Grabstein.P1093929.jpg}':
        "Tumba de Ludwig Boltzmann en el Cementerio Central de Viena (Wiener Zentralfriedhof), con su busto "
        "y la inscripción S = k log W, Bautsch (usuario de Wikimedia Commons), fotografía, 2021-08-04. "
        "\\en{CC0 1.0 Universal Public Domain Dedication} (según la página del archivo; obra propia de "
        "quien la subió). "
        "Fuente: \\url{https://commons.wikimedia.org/wiki/File:Ludwig.Boltzmann.Grabstein.P1093929.jpg}",
    'Liquid-hydrogen storage sphere (1.4 million gallons, 83 feet wide) at Launch Complex 39B, Kennedy Space Center, with the Artemis II rocket on the pad behind it, NASA/Ben Smegelsky (NASA Kennedy Space Center), photograph, 2026-02-10. Public domain (work of NASA, a US government agency; tagged PD-USGov on the file page; NASA photo ID KSC-20260210-PH-JBS01-0041). Source: \\url{https://commons.wikimedia.org/wiki/File:Artemis_II_on_Launch_Pad_(KSC-20260210-PH-JBS01-0041).jpg}':
        "Esfera de almacenamiento de hidrógeno líquido (1.4 millones de galones, 83 pies de ancho) en el "
        "\\en{Launch Complex 39B}, \\en{Kennedy Space Center}, con el cohete Artemis II en la plataforma de "
        "lanzamiento detrás, NASA/Ben Smegelsky (\\en{NASA Kennedy Space Center}), fotografía, 2026-02-10. "
        "Dominio público (obra de la NASA, una agencia del Gobierno de los Estados Unidos; con la etiqueta "
        "PD-USGov en la página del archivo; identificador de la foto de la NASA "
        "KSC-20260210-PH-JBS01-0041). "
        "Fuente: \\url{https://commons.wikimedia.org/wiki/File:Artemis_II_on_Launch_Pad_(KSC-20260210-PH-JBS01-0041).jpg}",
}

# the data sources (\datasource lines): backmatter/strings_sources.py (2.1.1, 2026-11-25)
from strings_sources import SOURCES, SOURCES_NOT_ENGLISH  # noqa: E402,F401
