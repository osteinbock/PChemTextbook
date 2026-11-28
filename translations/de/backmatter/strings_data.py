"""German card names, quantity labels and image credits of the generated back matter
(backmatter/make_back_de.py: data(), credits()).

Written by Claude Opus 5.5 for the build agent A, 2026-11-22, from the English strings that
make_back_de.py --extract wrote to backmatter/strings_data_missing.py. Terms from the locked term
base translations/de/spec/termbase_de_book.md, version 0.3 (2026-11-22), and the rule file
translations/de/spec/stil_de.md, version 0.1 (2026-11-22).

NAMES:   card names of the data collections and element names of the ionization-energy table
         (keys: the English, lowercase as make_data.py prints them).
LABELS:  quantity labels of the data cards; {0}, {1}, ... stand for the masked math, \\SI, \\num,
         \\isotope and \\ref groups of the English label, each used exactly once.
CREDITS: the full text of each image credit, keyed by its English text. Titles of works and
         articles, names, journal references, license names, dates, file names and every \\url
         stay as published; the book's own words are German.
Numbers are never changed here; a decimal typed in a label or credit gets the decimal comma.
"""

NAMES = {
    'silver': "Silber",
    'silver(I) ion, aqueous': "Silber(I)-Ion, wässrig",
    'silver chloride': "Silberchlorid",
    'aluminum': "Aluminium",
    'aluminum oxide, corundum': "Aluminiumoxid, Korund",
    'argon': "Argon",
    'boron atom': "Boratom",
    'diboron': "Dibor",
    'bromine atom': "Bromatom",
    'hydrogen bromide': "Bromwasserstoff",
    'carbon': "Kohlenstoff",
    'calcium carbonate, calcite': "Calciumcarbonat, Calcit",
    'tetrachloromethane, carbon tetrachloride': "Tetrachlormethan, Tetrachlorkohlenstoff",
    'methane-d4 (tetradeuteromethane)': "Methan-d4 (Tetradeuteromethan)",
    'hydrogen cyanide': "Cyanwasserstoff",
    'formaldehyde, methanal': "Formaldehyd, Methanal",
    'formic acid, methanoic acid': "Ameisensäure, Methansäure",
    'methane': "Methan",
    'methanol': "Methanol",
    'carbon monoxide': "Kohlenstoffmonoxid",
    'carbonyl sulfide': "Carbonylsulfid",
    'carbon dioxide': "Kohlenstoffdioxid",
    'dicarbon': "Dikohlenstoff",
    'ethyne, acetylene': "Ethin, Acetylen",
    'ethene, ethylene': "Ethen, Ethylen",
    'acetic acid, ethanoic acid': "Essigsäure, Ethansäure",
    'ethane': "Ethan",
    'ethanol': "Ethanol",
    'acetone, propan-2-one': "Aceton, Propan-2-on",
    'N,N-dimethylformamide (DMF)': "N,N-Dimethylformamid (DMF)",
    'propane': "Propan",
    'ethyl acetate': "Ethylacetat",
    'n-butane': "n-Butan",
    'diethyl ether, ethoxyethane': "Diethylether, Ethoxyethan",
    'benzene': "Benzol",
    'cyclohexene': "Cyclohexen",
    'cyclohexane': "Cyclohexan",
    'alpha-D-glucose': "α-D-Glucose",   # B22 (book build): Greek letter as in the text
    'n-hexane': "n-Hexan",
    'benzoic acid': "Benzoesäure",
    'toluene, methylbenzene': "Toluol, Methylbenzol",
    'n-heptane': "n-Heptan",
    'n-octane': "n-Octan",
    'L-tryptophan': "L-Tryptophan",
    'azobenzene': "Azobenzol",
    'N,N-diethyl-toluamide (DEET)': "N,N-Diethyltoluamid (DEET)",
    'sucrose': "Saccharose",
    'anthracene': "Anthracen",
    'fluorescein': "Fluorescein",
    'beta-carotene': "β-Carotin",   # B22 (book build): Greek letter as in the text
    'tristearin, glyceryl tristearate, a fat': "Tristearin, Glycerintristearat, ein Fett",
    'calcium': "Calcium",
    'calcium chloride': "Calciumchlorid",
    'calcium oxide': "Calciumoxid",
    'chlorine atom': "Chloratom",
    'chloride ion, aqueous': "Chlorid-Ion, wässrig",
    'hydrogen chloride': "Chlorwasserstoff",
    'potassium chloride': "Kaliumchlorid",
    'sodium chloride': "Natriumchlorid",
    'chlorine': "Chlor",
    'copper': "Kupfer",
    'copper(II) ion, aqueous': "Kupfer(II)-Ion, wässrig",
    'deuterium atom': "Deuteriumatom",
    'hydrogen deuteride': "Deuteriumhydrid",
    'dideuterium': "Dideuterium",
    'heavy water (deuterium oxide)': "Schweres Wasser (Deuteriumoxid)",
    'fluorine atom': "Fluoratom",
    'hydrogen fluoride': "Fluorwasserstoff",
    'lithium fluoride, gaseous diatomic molecule': "Lithiumfluorid, gasförmiges zweiatomiges Molekül",
    'fluorine': "Fluor",
    'iron, alpha': "α-Eisen",
    'iron(III) oxide, hematite': "Eisen(III)-oxid, Hämatit",
    'hydrogen atom': "Wasserstoffatom",
    'hydrogen ion, aqueous': "Wasserstoff-Ion, wässrig",
    'hydrogen iodide': "Iodwasserstoff",
    'hydroxyl radical': "Hydroxylradikal",
    'hydroxide ion, aqueous': "Hydroxid-Ion, wässrig",
    'hydrogen phosphate ion, aqueous': "Hydrogenphosphat-Ion, wässrig",
    'hydrogen sulfate ion, aqueous': "Hydrogensulfat-Ion, wässrig",
    'normal hydrogen': "Normalwasserstoff",
    'hydrogen molecule-ion, dihydrogen cation': "Wasserstoff-Molekülion, Diwasserstoff-Kation",
    'water': "Wasser",
    'hydrogen peroxide': "Wasserstoffperoxid",
    'dihydrogen phosphate ion, aqueous': "Dihydrogenphosphat-Ion, wässrig",
    'hydrogen sulfide': "Schwefelwasserstoff",
    'ammonia': "Ammoniak",
    'phosphoric acid': "Phosphorsäure",
    'helium': "Helium",
    'mercury': "Quecksilber",
    'iodine atom': "Iodatom",
    'iodine': "Iod",
    'potassium': "Kalium",
    'potassium ion, aqueous': "Kalium-Ion, wässrig",
    'krypton': "Krypton",
    'lithium': "Lithium",
    'magnesium': "Magnesium",
    'magnesium sulfate': "Magnesiumsulfat",
    'permanganate ion': "Permanganat-Ion",
    'nitrogen atom': "Stickstoffatom",
    'nitrogen monoxide': "Stickstoffmonoxid",
    'nitrogen dioxide': "Stickstoffdioxid",
    'nitrogen': "Stickstoff",
    'dinitrogen cation': "Distickstoff-Kation",
    'dinitrogen tetroxide': "Distickstofftetroxid",
    'sodium': "Natrium",
    'neon': "Neon",
    'oxygen atom': "Sauerstoffatom",
    'oxygen': "Sauerstoff",
    'dioxygen cation': "Disauerstoff-Kation",
    'lead(IV) oxide, plattnerite': "Blei(IV)-oxid, Plattnerit",
    'sulfur dioxide': "Schwefeldioxid",
    'ozone': "Ozon",
    'lead(II) sulfate, anglesite': "Blei(II)-sulfat, Anglesit",
    'phosphorus, element': "Phosphor, Element",
    'lead': "Blei",
    'sulfur, rhombic': "Schwefel, rhombisch",
    'xenon': "Xenon",
    'zinc': "Zink",
    'zinc(II) ion, aqueous': "Zink(II)-Ion, wässrig",
    "adenosine 5'-diphosphate (ADP)": "Adenosin-5'-diphosphat (ADP)",
    "adenosine 5'-triphosphate (ATP)": "Adenosin-5'-triphosphat (ATP)",
    'D-glucose (Glc)': "D-Glucose (Glc)",
    'D-glucose 6-phosphate (Glc6P)': "D-Glucose-6-phosphat (Glc6P)",
    'green fluorescent protein, mutant S65T': "Grün fluoreszierendes Protein, Mutante S65T",
    'hemoglobin (human, in water)': "Hämoglobin (Mensch, in Wasser)",
    'hen egg-white lysozyme': "Hühnereiweiß-Lysozym",
    'hexaaquanickel(II) ion': "Hexaaquanickel(II)-Ion",
    'inorganic orthophosphate, P$_\\mathrm{i}$ (Pi)': "Anorganisches Orthophosphat, P$_\\mathrm{i}$ (Pi)",
    'N-acetyl-L-tryptophanamide (NATA), the model compound for tryptophan fluorescence':
        "N-Acetyl-L-tryptophanamid (NATA), die Modellverbindung für die Tryptophanfluoreszenz",
    'quinine sulfate (fluorescence quantum-yield standard)': "Chininsulfat (Standard für die Fluoreszenzquantenausbeute)",
    'rhodopsin (visual pigment with the 11-cis-retinal chromophore)':
        "Rhodopsin (Sehpigment mit dem Chromophor 11-cis-Retinal)",
    "tris(2,2'-bipyridyl)ruthenium(II) ion": "Tris(2,2'-bipyridyl)ruthenium(II)-Ion",
    # element names of the ionization-energy table (some are also card names above)
    'hydrogen': "Wasserstoff",
    'beryllium': "Beryllium",
    'boron': "Bor",
    'silicon': "Silicium",
    'phosphorus': "Phosphor",
    'sulfur': "Schwefel",
    'scandium': "Scandium",
    'titanium': "Titan",
    'vanadium': "Vanadium",
    'chromium': "Chrom",
    'manganese': "Mangan",
    'iron': "Eisen",
    'cobalt': "Cobalt",
    'nickel': "Nickel",
    'gallium': "Gallium",
    'germanium': "Germanium",
    'arsenic': "Arsen",
    'selenium': "Selen",
    'bromine': "Brom",
    'rubidium': "Rubidium",
    'cadmium': "Cadmium",
    'cesium': "Caesium",
    'gold': "Gold",
}

LABELS = {
    '{0}(s)': "{0}(s)",
    'First ionization energy': "Erste Ionisierungsenergie",
    '{0}(aq)': "{0}(aq)",
    '{0} of formation of {1} from {2} and {3} ({4})': "{0} der Bildung von {1} aus {2} und {3} ({4})",
    '{0} of formation of {1} from {2} and two {3} ({4})': "{0} der Bildung von {1} aus {2} und zwei {3} ({4})",
    'Molar mass, {0}': "Molare Masse, {0}",
    'Standard values of {0}, {1}, and {2} of formation by temperature (crystal, up to {3})':
        "Standardwerte von {0}, {1} und {2} der Bildung in Abhängigkeit von der Temperatur (Kristall, bis {3})",
    'Shomate coefficients of {0}': "Shomate-Koeffizienten von {0}",
    'Critical temperature, {0}': "Kritische Temperatur, {0}",
    'Critical pressure, {0}': "Kritischer Druck, {0}",
    'Critical amount density': "Kritische Stoffmengendichte",
    '{0} ({1}, {2})': "{0} ({1}, {2})",
    'Viscosity, {0} ({1}, {2})': "Viskosität, {0} ({1}, {2})",
    'Low-pressure isotherms (gas, {0}--{1})': "Isothermen bei niedrigem Druck (Gas, {0}--{1})",
    'Isotherms near the Boyle temperature (gas, {0}--{1})': "Isothermen nahe der Boyle-Temperatur (Gas, {0}--{1})",
    'Isotherms at {0} and {1}': "Isothermen bei {0} und {1}",
    'Gas constant of the equation of state': "Gaskonstante der Zustandsgleichung",
    '{0}(g)': "{0}(g)",
    'Liquid--vapor equilibrium at the normal boiling point: molar enthalpies and entropies of both phases':
        "Flüssigkeit-Dampf-Gleichgewicht am Normalsiedepunkt: molare Enthalpien und Entropien beider Phasen",
    'Thermal conductivity, {0} ({1}, {2})': "Wärmeleitfähigkeit, {0} ({1}, {2})",
    'Viscosity and thermal conductivity along the {0} isobar (gas, {1}--{2})':
        "Viskosität und Wärmeleitfähigkeit entlang der Isobare bei {0} (Gas, {1}--{2})",
    'Viscosity and thermal conductivity along the {0} isotherm (gas, {1}--{2})':
        "Viskosität und Wärmeleitfähigkeit entlang der Isotherme bei {0} (Gas, {1}--{2})",
    'Self-diffusion coefficient, {0} ({1}, 1~atm)': "Selbstdiffusionskoeffizient, {0} ({1}, 1~atm)",
    'Viscosity, {0} ({1})': "Viskosität, {0} ({1})",
    'Thermal conductivity, {0} ({1})': "Wärmeleitfähigkeit, {0} ({1})",
    '{0}(g, {1})': "{0}(g, {1})",
    'Electron affinity': "Elektronenaffinität",
    'Harmonic wavenumber, {0}': "Harmonische Wellenzahl, {0}",
    'Anharmonicity, {0}': "Anharmonizität, {0}",
    'Rotational constant, {0}': "Rotationskonstante, {0}",
    'Vibration--rotation constant': "Schwingungs-Rotations-Konstante",
    'Equilibrium bond length, {0}': "Gleichgewichtsbindungslänge, {0}",
    'Standard values of {0}, {1}, and {2} of formation by temperature (ideal gas, up to {3})':
        "Standardwerte von {0}, {1} und {2} der Bildung in Abhängigkeit von der Temperatur (ideales Gas, bis {3})",
    'Relative atomic mass, {0}': "Relative Atommasse, {0}",
    'Bond length': "Bindungslänge",
    'Dipole moment': "Dipolmoment",
    'Second anharmonic term': "Zweiter Anharmonizitätsterm",
    'Centrifugal distortion, {0}': "Zentrifugaldehnung, {0}",
    '{0}(s, graphite)': "{0}(s, Graphit)",
    '{0}(s, diamond)': "{0}(s, Diamant)",
    'Key points of the pressure--temperature phase diagram': "Wichtige Punkte des Druck-Temperatur-Phasendiagramms",
    'Graphite--diamond equilibrium pressure': "Gleichgewichtsdruck Graphit--Diamant",
    'Standard values of {0} and {1} by temperature (graphite, up to {2})':
        "Standardwerte von {0} und {1} in Abhängigkeit von der Temperatur (Graphit, bis {2})",
    'Energy levels, as wavenumbers above the ground level': "Energieniveaus als Wellenzahlen über dem Grundniveau",
    'Half-life, {0}, {1}': "Halbwertszeit, {0}, {1}",
    'Nuclear spin, natural abundance, and magnetic moment, {0}':
        "Kernspin, natürliche Häufigkeit und magnetisches Moment, {0}",
    '{0} ({1})': "{0} ({1})",
    'Measured fundamental wavenumbers (gas)': "Gemessene Wellenzahlen der Grundschwingungen (Gas)",
    'Measured fundamental and harmonic wavenumbers (gas)':
        "Gemessene Wellenzahlen der Grundschwingungen und harmonische Wellenzahlen (Gas)",
    'Rotational constant, {0} (gas, ground vibrational state)': "Rotationskonstante, {0} (Gas, Schwingungsgrundzustand)",
    'Bond length, C--H': "Bindungslänge, C--H",
    'Bond length, C--N': "Bindungslänge, C--N",
    'Rotational constants (gas, ground vibrational state)': "Rotationskonstanten (Gas, Schwingungsgrundzustand)",
    'Bond length, C--O': "Bindungslänge, C--O",
    'Isotherm at {0}: pressure, amount density, and phase': "Isotherme bei {0}: Druck, Stoffmengendichte und Phase",
    'Equilibrium bond length, {0}, C--H': "Gleichgewichtsbindungslänge, {0}, C--H",
    'Bond angle, H--C--H': "Bindungswinkel, H--C--H",
    '{0}(l)': "{0}(l)",
    'Liquid--vapor equilibrium: {0}, {1}, and the molar enthalpies of both phases':
        "Flüssigkeit-Dampf-Gleichgewicht: {0}, {1} und die molaren Enthalpien beider Phasen",
    'Computing times of single-point energies, by method and basis set (late-1990s hardware)':
        "Rechenzeiten für Single-Point-Energien, je Methode und Basissatz (Hardware der späten 1990er Jahre)",
    'Pure rotational transition frequencies ({0})': "Frequenzen der reinen Rotationsübergänge ({0})",
    'Ionization energy': "Ionisierungsenergie",
    'Spectroscopic constants and lifetimes of the excited state A\\,{0}':
        "Spektroskopische Konstanten und Lebensdauern des angeregten Zustands A\\,{0}",
    'Rotational line catalog: frequencies, intensities, and lower-state energies ({0})':
        "Katalog der Rotationslinien: Frequenzen, Intensitäten und Energien des unteren Zustands ({0})",
    'Residual entropy of the crystal': "Nullpunktsentropie des Kristalls",
    'Standard values of {0}, {1}, {2}, Gibbs-energy function, {3}, {4}, and {5} of formation by temperature (ideal gas, up to {6})':
        "Standardwerte von {0}, {1}, {2}, freier Enthalpiefunktion, {3}, {4} und {5} der Bildung "
        "in Abhängigkeit von der Temperatur (ideales Gas, bis {6})",
    'Bond length, C--S': "Bindungslänge, C--S",
    '{0}({1}, {2})': "{0}({1}, {2})",
    'Isotherm at {0} (supercritical): pressure and amount density':
        "Isotherme bei {0} (überkritisch): Druck und Stoffmengendichte",
    'Liquid--vapor equilibrium: vapor pressure and amount densities ({0}--{1})':
        "Flüssigkeit-Dampf-Gleichgewicht: Dampfdruck und Stoffmengendichten ({0}--{1})",
    '{0}({1})': "{0}({1})",
    'Isochores near {0}: pressure at fixed amount density': "Isochoren nahe {0}: Druck bei fester Stoffmengendichte",
    'Isotherm at {0}: amount density, molar enthalpy, and molar entropy':
        "Isotherme bei {0}: Stoffmengendichte, molare Enthalpie und molare Entropie",
    'Triple-point temperature': "Tripelpunkttemperatur",
    'Triple-point pressure': "Tripelpunktdruck",
    'Melting-pressure correlation (solid--liquid)': "Schmelzdruckkorrelation (fest--flüssig)",
    'Sublimation-pressure correlation (solid--vapor)': "Sublimationsdruckkorrelation (fest--gasförmig)",
    'Sublimation temperature (1~atm)': "Sublimationstemperatur (1~atm)",
    'Liquid--vapor equilibrium at the triple-point temperature':
        "Flüssigkeit-Dampf-Gleichgewicht bei der Tripelpunkttemperatur",
    "Henry's law solubility, {0} (water, {1}, dissolved CO{2} molecules)":
        "Löslichkeit nach dem Henry-Gesetz, {0} (Wasser, {1}, gelöste CO{2}-Moleküle)",
    'Polarizability volume (gas, static isotropic mean)':
        "Polarisierbarkeitsvolumen (Gas, statischer isotroper Mittelwert)",
    'Bond length, C{0}C': "Bindungslänge, C{0}C",
    'Bond length, C=C': "Bindungslänge, C=C",
    'Bond angle, H--C--C': "Bindungswinkel, H--C--C",
    'p{0} of ionization': "p{0} der Dissoziation",
    '{0} of ionization': "{0} der Dissoziation",
    'Bond length, C--C': "Bindungslänge, C--C",
    'Antoine vapor-pressure parameters (liquid, {0}--{1})': "Antoine-Parameter des Dampfdrucks (Flüssigkeit, {0}--{1})",
    'Surface tension of the liquid by Celsius temperature, with a linear fit':
        "Oberflächenspannung der Flüssigkeit in Abhängigkeit von der Celsius-Temperatur, mit linearer Anpassung",
    'Density of the liquid ({0})': "Dichte der Flüssigkeit ({0})",
    '{0} NMR chemical shifts by solvent ({1})': "Chemische {0}-NMR-Verschiebungen in verschiedenen Lösungsmitteln ({1})",
    '{0} NMR shift of the OH signal (in CDCl{1})': "{0}-NMR-Verschiebung des OH-Signals (in CDCl{1})",
    'Amount density of the liquid along the {0} isobar': "Stoffmengendichte der Flüssigkeit entlang der Isobare bei {0}",
    'Amount density of the liquid along the {0} isotherm': "Stoffmengendichte der Flüssigkeit entlang der Isotherme bei {0}",
    'Liquid--vapor equilibrium at the normal boiling point: amount density and molar entropy':
        "Flüssigkeit-Dampf-Gleichgewicht am Normalsiedepunkt: Stoffmengendichte und molare Entropie",
    'Liquid states: amount density and molar entropy': "Flüssige Zustände: Stoffmengendichte und molare Entropie",
    'Vapor pressure of the liquid by temperature': "Dampfdruck der Flüssigkeit in Abhängigkeit von der Temperatur",
    'Ultraviolet absorption bands (gas)': "Ultraviolett-Absorptionsbanden (Gas)",
    'Absorption maximum, {0} (in cyclohexane)': "Absorptionsmaximum, {0} (in Cyclohexan)",
    'Molar absorption coefficient, {0} (in cyclohexane)': "Molarer Extinktionskoeffizient, {0} (in Cyclohexan)",
    'Osmotic virial coefficient {0} (molality basis, fit up to {1})':
        "Osmotischer Virialkoeffizient {0} (auf Molalitätsbasis, angepasst bis {1})",
    'Massic energy of combustion': "Spezifische Verbrennungsenergie",
    'Heat capacity, entropy, and enthalpy of the crystal by temperature (saturation pressure)':
        "Wärmekapazität, Entropie und Enthalpie des Kristalls in Abhängigkeit von der Temperatur (Sättigungsdruck)",
    'Heat capacity, entropy, and enthalpy of the liquid by temperature (saturation pressure)':
        "Wärmekapazität, Entropie und Enthalpie der Flüssigkeit in Abhängigkeit von der Temperatur (Sättigungsdruck)",
    'Near-ultraviolet absorption band, {0} (phosphate buffer, pH 7)':
        "Absorptionsbande im nahen Ultraviolett, {0} (Phosphatpuffer, pH 7)",
    'Molar absorption coefficient, {0} (phosphate buffer, pH 7)':
        "Molarer Extinktionskoeffizient, {0} (Phosphatpuffer, pH 7)",
    'Fluorescence quantum yield (phosphate buffer, pH 7)': "Fluoreszenzquantenausbeute (Phosphatpuffer, pH 7)",
    'Emission maximum, {0} (phosphate buffer, pH 7)': "Emissionsmaximum, {0} (Phosphatpuffer, pH 7)",
    'Absorption maxima and molar absorption coefficients of the {0} and {1} bands (in benzene)':
        "Absorptionsmaxima und molare Extinktionskoeffizienten der {0}- und der {1}-Bande (in Benzol)",
    'Absorption spectrum of the {0} band (in benzene)': "Absorptionsspektrum der {0}-Bande (in Benzol)",
    '{0} and {1} of rotation about the amide C--N bond (in CDCl{2})':
        "{0} und {1} der Rotation um die Amidbindung C--N (in CDCl{2})",
    'Absorption maximum, molar absorption coefficient, and vibronic peaks (in cyclohexane)':
        "Absorptionsmaximum, molarer Extinktionskoeffizient und vibronische Banden (in Cyclohexan)",
    'Fluorescence quantum yield, emission maximum, and vibronic peaks (in cyclohexane)':
        "Fluoreszenzquantenausbeute, Emissionsmaximum und vibronische Banden (in Cyclohexan)",
    'Fluorescence lifetime, interlaboratory mean (deoxygenated solutions, {0})':
        "Fluoreszenzlebensdauer, Mittelwert eines Ringversuchs (sauerstofffreie Lösungen, {0})",
    'Absorption maximum, {0} (basic ethanol)': "Absorptionsmaximum, {0} (basisches Ethanol)",
    'Molar absorption coefficient, {0} (basic ethanol)': "Molarer Extinktionskoeffizient, {0} (basisches Ethanol)",
    'Fluorescence quantum yield (basic ethanol)': "Fluoreszenzquantenausbeute (basisches Ethanol)",
    'Emission maximum, {0} (basic ethanol)': "Emissionsmaximum, {0} (basisches Ethanol)",
    'Absorption maximum, {0} (in hexane)': "Absorptionsmaximum, {0} (in Hexan)",
    'Molar absorption coefficient, {0} (in hexane)': "Molarer Extinktionskoeffizient, {0} (in Hexan)",
    'Absorption spectrum: molar absorption coefficient by wavelength (in hexane)':
        "Absorptionsspektrum: molarer Extinktionskoeffizient in Abhängigkeit von der Wellenlänge (in Hexan)",
    'Mean activity coefficient, osmotic coefficient, and water activity by molality (aqueous, {0})':
        "Mittlerer Aktivitätskoeffizient, osmotischer Koeffizient und Wasseraktivität in Abhängigkeit von der "
        "Molalität (wässrig, {0})",
    'Isotopic abundance, {0}': "Isotopenhäufigkeit, {0}",
    'Nuclear spin and parity, {0}': "Kernspin und Parität, {0}",
    'Higher-order vibration--rotation terms and dipole moment by vibrational level':
        "Schwingungs-Rotations-Terme höherer Ordnung und Dipolmoment je Schwingungsniveau",
    'Osmotic coefficient and mean activity coefficient by molality (aqueous, {0})':
        "Osmotischer Koeffizient und mittlerer Aktivitätskoeffizient in Abhängigkeit von der Molalität (wässrig, {0})",
    'Invariant points of the NaCl--water system (calculated)': "Invariante Punkte des Systems NaCl--Wasser (berechnet)",
    'Partial molar volume at infinite dilution ({0})': "Partielles molares Volumen bei unendlicher Verdünnung ({0})",
    # two raw registry keys that reach the English output (an English-side bug): proper German labels
    'lattice\\_constant\\_nbs1953': "Gitterkonstante",
    'xrd\\_200\\_reflection\\_nbs1953': "Röntgenreflex (200)",
    # the English labels of these two rows (book/compute/make_data.py, 37e64875, 2026-11-22)
    'Lattice constant, edge of the cubic cell (s, rock-salt structure, {0})':
        "Gitterkonstante, Kante der kubischen Zelle (s, Steinsalzstruktur, {0})",
    'X-ray 200 reflection: plane spacing, relative intensity, and Cu K{0} wavelength (s, {1})':
        "Röntgenreflex (200): Netzebenenabstand, relative Intensität und Wellenlänge der Cu-K{0}-Linie (s, {1})",
    'Second vibration--rotation constant': "Zweite Schwingungs-Rotations-Konstante",
    'Dunham coefficients of the ground state': "Dunham-Koeffizienten des Grundzustands",
    '{0} (s)': "{0} (s)",
    'Standard values of {0} and {1} by temperature (crystal, up to {2})':
        "Standardwerte von {0} und {1} in Abhängigkeit von der Temperatur (Kristall, bis {2})",
    'K{0} X-ray wavelength': "Wellenlänge der Röntgenlinie K{0}",
    'Balmer {0} line: Ritz wavelength in air and transition rate':
        "Balmer-{0}-Linie: Ritz-Wellenlänge in Luft und Übergangsrate",
    'Vibrational change of {0}': "Schwingungsabhängigkeit von {0}",
    'Zero-point energy, as wavenumber (ground state, from the potential minimum)':
        "Nullpunktsenergie als Wellenzahl (Grundzustand, vom Potentialminimum aus)",
    'Measured {0} for H{1} + D{2} {3} 2\\,HD (magnetic-sector and quadrupole series, {4})':
        "Gemessener Wert von {0} für H{1} + D{2} {3} 2\\,HD (Messreihen mit Magnetsektor und Quadrupol, {4})",
    'Zero-point energy, as wavenumber': "Nullpunktsenergie als Wellenzahl",
    'Balmer lines: wavelengths in air and relative intensities':
        "Balmer-Linien: Wellenlängen in Luft und relative Intensitäten",
    'Balmer lines: observed and Ritz wavelengths in air, transition rates, and level energies':
        "Balmer-Linien: beobachtete und Ritz-Wellenlängen in Luft, Übergangsraten und Niveauenergien",
    'Nuclear spin, natural abundance, magnetic moment, and quadrupole moment, {0}':
        "Kernspin, natürliche Häufigkeit, magnetisches Moment und Quadrupolmoment, {0}",
    'Rotational constant, {0} (lowest vibrational level)': "Rotationskonstante, {0} (tiefstes Schwingungsniveau)",
    'Centrifugal distortion, {0} (lowest vibrational level)': "Zentrifugaldehnung, {0} (tiefstes Schwingungsniveau)",
    'Spin--orbit coupling constant (ground state, {0})': "Spin-Bahn-Konstante (Grundzustand, {0})",
    'Joule--Thomson coefficient {0} along the {1} isobar (gas)':
        "Joule-Thomson-Koeffizient {0} entlang der Isobare bei {1} (Gas)",
    'Percentage of parahydrogen at equilibrium by temperature':
        "Prozentualer Anteil an Parawasserstoff im Gleichgewicht in Abhängigkeit von der Temperatur",
    'Ortho--para conversion rate constant, liquid (uncatalyzed)':
        "Geschwindigkeitskonstante der Ortho-Para-Umwandlung, flüssig (unkatalysiert)",
    'Ortho--para conversion rate constant, solid (uncatalyzed, initial)':
        "Geschwindigkeitskonstante der Ortho-Para-Umwandlung, fest (unkatalysiert, anfänglich)",
    'Vapor-pressure rise from ortho--para conversion (liquid normal hydrogen at its normal boiling point)':
        "Dampfdruckanstieg durch die Ortho-Para-Umwandlung (flüssiger Normalwasserstoff an seinem Normalsiedepunkt)",
    '{0} of normal hydrogen by temperature (gas, {1})':
        "{0} von Normalwasserstoff in Abhängigkeit von der Temperatur (Gas, {1})",
    '{0} of parahydrogen by temperature (gas, {1})':
        "{0} von Parawasserstoff in Abhängigkeit von der Temperatur (Gas, {1})",
    'Hartree--Fock energy and bond length, by basis set': "Hartree-Fock-Energie und Bindungslänge, je Basissatz",
    'Specific enthalpy of ice at the triple point': "Spezifische Enthalpie von Eis am Tripelpunkt",
    '{0} (l, {1}, {2})': "{0} (l, {1}, {2})",
    'Standard values of {0}, {1}, and {2} by temperature (ideal gas, up to {3})':
        "Standardwerte von {0}, {1} und {2} in Abhängigkeit von der Temperatur (ideales Gas, bis {3})",
    'Specific entropy of ice at absolute zero': "Spezifische Entropie von Eis am absoluten Nullpunkt",
    'Ice Ih at the triple point and the normal melting point: specific enthalpy, entropy, and heat capacity':
        "Eis Ih am Tripelpunkt und am Normalschmelzpunkt: spezifische Enthalpie, Entropie und Wärmekapazität",
    '{0} (l, triple point)': "{0} (l, Tripelpunkt)",
    'Liquid water along the {0} isobar: molar enthalpy, entropy, and {1}':
        "Flüssiges Wasser entlang der Isobare bei {0}: molare Enthalpie, Entropie und {1}",
    'Standard values of {0} by temperature (ideal gas, up to {1})':
        "Standardwerte von {0} in Abhängigkeit von der Temperatur (ideales Gas, bis {1})",
    'Liquid--vapor equilibrium: vapor pressure and molar enthalpies ({0}--{1})':
        "Flüssigkeit-Dampf-Gleichgewicht: Dampfdruck und molare Enthalpien ({0}--{1})",
    'Liquid--vapor equilibrium at the triple point and the normal boiling point: amount density and molar entropy':
        "Flüssigkeit-Dampf-Gleichgewicht am Tripelpunkt und am Normalsiedepunkt: Stoffmengendichte und molare Entropie",
    'Ice Ih at the triple point and the normal melting point: specific Gibbs energy and density':
        "Eis Ih am Tripelpunkt und am Normalschmelzpunkt: spezifische freie Enthalpie und Dichte",
    'Melting-pressure correlations of the ice phases': "Schmelzdruckkorrelationen der Eisphasen",
    'Triple points of two ice phases with the liquid': "Tripelpunkte zweier Eisphasen mit der Flüssigkeit",
    'Sublimation-pressure correlation of ice Ih ({0}--{1})': "Sublimationsdruckkorrelation von Eis Ih ({0}--{1})",
    'Check values of the melting- and sublimation-pressure equations':
        "Kontrollwerte der Schmelzdruck- und der Sublimationsdruckgleichung",
    'Surface-tension correlation (liquid--vapor, triple point to {0})':
        "Korrelation für die Oberflächenspannung (flüssig--gasförmig, Tripelpunkt bis {0})",
    'Contact angle on clean glass': "Kontaktwinkel auf sauberem Glas",
    'Residual entropy of ice': "Nullpunktsentropie von Eis",
    'Debye--Hückel slope for {0} (molality scale, water, {1})':
        "Debye-Hückel-Steigung für {0} (Molalitätsskala, Wasser, {1})",
    'Relative permittivity by temperature (liquid water, {0})':
        "Relative Permittivität in Abhängigkeit von der Temperatur (flüssiges Wasser, {0})",
    'Osmotic Debye--Hückel slope {0} by temperature (liquid water, {1})':
        "Osmotische Debye-Hückel-Steigung {0} in Abhängigkeit von der Temperatur (flüssiges Wasser, {1})",
    'p{0} of liquid water (IAPWS correlation)': "p{0} von flüssigem Wasser (IAPWS-Korrelation)",
    'p{0} correlation parameters': "Parameter der p{0}-Korrelation",
    'Freezing point--osmolality conversion parameters':
        "Parameter der Umrechnung zwischen Gefrierpunkt und Osmolalität",
    'Liquid-water amount density ({0}, {1})': "Stoffmengendichte von flüssigem Wasser ({0}, {1})",
    'Equilibrium bond length, {0}, O--H': "Gleichgewichtsbindungslänge, {0}, O--H",
    'Bond angle, H--O--H': "Bindungswinkel, H--O--H",
    'Viscosity and thermal conductivity of the liquid along the {0} isobar':
        "Viskosität und Wärmeleitfähigkeit der Flüssigkeit entlang der Isobare bei {0}",
    'Self-diffusion coefficient of the liquid by Celsius temperature':
        "Selbstdiffusionskoeffizient der Flüssigkeit in Abhängigkeit von der Celsius-Temperatur",
    'Vertical ionization energies of the valence orbitals (gas, photoelectron spectrum)':
        "Vertikale Ionisierungsenergien der Valenzorbitale (Gas, Photoelektronenspektrum)",
    'Hartree--Fock orbital energies (two basis sets)': "Hartree-Fock-Orbitalenergien (zwei Basissätze)",
    'Koopmans ionization energies from Hartree--Fock, by basis set':
        "Ionisierungsenergien nach Koopmans aus Hartree-Fock-Rechnungen, je Basissatz",
    'Computed total energies, by method and basis set': "Berechnete Gesamtenergien, je Methode und Basissatz",
    'Computed O--H bond length and H--O--H angle, by method and basis set':
        "Berechnete Bindungslänge O--H und Bindungswinkel H--O--H, je Methode und Basissatz",
    'Computed harmonic wavenumbers (unscaled, by method)': "Berechnete harmonische Wellenzahlen (unskaliert, je Methode)",
    'Longitudinal relaxation rate {0} of {1} (pure water, oxygen-free)':
        "Longitudinale Relaxationsrate {0} von {1} (reines Wasser, sauerstofffrei)",
    'Bond angle, H--S--H': "Bindungswinkel, H--S--H",
    'Bond length, N--H': "Bindungslänge, N--H",
    'Bond angle, H--N--H': "Bindungswinkel, H--N--H",
    'Rotational constants in frequency units (ground vibrational state)':
        "Rotationskonstanten in Frequenzeinheiten (Schwingungsgrundzustand)",
    'Stepwise ionization: p{0}, {1}, {2}, and {3} ({4}, zero ionic strength)':
        "Stufenweise Dissoziation: p{0}, {1}, {2} und {3} ({4}, Ionenstärke null)",
    'Diffusion coefficient, helium isotopes ({0}, 1~atm)': "Diffusionskoeffizient, Heliumisotope ({0}, 1~atm)",
    'Lambda-point temperature (liquid helium-4, on the vapor-pressure curve)':
        "Temperatur des Lambda-Punkts (flüssiges Helium-4, auf der Dampfdruckkurve)",
    'Contact angle on glass': "Kontaktwinkel auf Glas",
    'Strong lines: wavelengths in air and relative intensities':
        "Starke Linien: Wellenlängen in Luft und relative Intensitäten",
    'Resonance and intercombination lines: wavelengths, transition rates, and level energies':
        "Resonanz- und Interkombinationslinien: Wellenlängen, Übergangsraten und Niveauenergien",
    'Spectroscopic constants of the excited state B\\,{0}': "Spektroskopische Konstanten des angeregten Zustands B\\,{0}",
    'Absorption maximum, {0} (aqueous)': "Absorptionsmaximum, {0} (wässrig)",
    'Molar absorption coefficient, {0} (aqueous)': "Molarer Extinktionskoeffizient, {0} (wässrig)",
    'Amount density, {0} and {1} along the {2} isobar (gas, {3}--{4})':
        "Stoffmengendichte, {0} und {1} entlang der Isobare bei {2} (Gas, {3}--{4})",
    "Henry's law solubility, {0} (water, {1})": "Löslichkeit nach dem Henry-Gesetz, {0} (Wasser, {1})",
    'Standard values of {0}, {1}, {2}, and Gibbs-energy function by temperature (ideal gas, up to {3})':
        "Standardwerte von {0}, {1}, {2} und freier Enthalpiefunktion in Abhängigkeit von der Temperatur "
        "(ideales Gas, bis {3})",
    'Spectroscopic constants of the lowest electronic states of the ion':
        "Spektroskopische Konstanten der tiefsten elektronischen Zustände des Ions",
    'D lines: wavelengths in air and relative intensities': "D-Linien: Wellenlängen in Luft und relative Intensitäten",
    'D lines: observed and Ritz wavelengths in air, transition rates, and level energies':
        "D-Linien: beobachtete und Ritz-Wellenlängen in Luft, Übergangsraten und Niveauenergien",
    'Red laser line, wavelength in air': "Rote Laserlinie, Wellenlänge in Luft",
    'Energy levels of the helium--neon laser, as wavenumbers above the ground level':
        "Energieniveaus des Helium-Neon-Lasers als Wellenzahlen über dem Grundniveau",
    'Dissolved-oxygen saturation correlation (fresh water under air, {0}~atm, {1}--{2})':
        "Sättigungskorrelation für gelösten Sauerstoff (Süßwasser im Gleichgewicht mit Luft bei {0}~atm, {1}--{2})",
    'Diffusion coefficient in water ({0})': "Diffusionskoeffizient in Wasser ({0})",
    'Term energies of the lowest electronic states': "Termenergien der tiefsten elektronischen Zustände",
    'Bond length, S--O': "Bindungslänge, S--O",
    'Bond angle, O--S--O': "Bindungswinkel, O--S--O",
    'Absorption cross section at the {0} mercury line ({1} and {2})':
        "Absorptionsquerschnitt an der Quecksilberlinie bei {0} ({1} und {2})",
    'Primary quantum yield of O({0}D) by wavelength range ({1})':
        "Primäre Quantenausbeute von O({0}D) je Wellenlängenbereich ({1})",
    'Standard values of {0} and {1} by temperature (crystal and liquid, up to {2})':
        "Standardwerte von {0} und {1} in Abhängigkeit von der Temperatur (Kristall und Flüssigkeit, bis {2})",
    'Diffusion coefficient in saline': "Diffusionskoeffizient in Kochsalzlösung",
    'Excitation maximum, {0} (aqueous solution)': "Anregungsmaximum, {0} (wässrige Lösung)",
    'Emission maximum, {0} (aqueous solution)': "Emissionsmaximum, {0} (wässrige Lösung)",
    'Fluorescence lifetime (aqueous solution)': "Fluoreszenzlebensdauer (wässrige Lösung)",
    'Rotational correlation time (aqueous solution)': "Rotationskorrelationszeit (wässrige Lösung)",
    'Fluorescence quantum yield': "Fluoreszenzquantenausbeute",
    'Molar absorption coefficients of oxy- and deoxyhemoglobin by wavelength (per mole of hemoglobin)':
        "Molare Extinktionskoeffizienten von Oxy- und Desoxyhämoglobin in Abhängigkeit von der Wellenlänge "
        "(pro Mol Hämoglobin)",
    'Unfolding midpoint temperature (glycine buffer, pH 2.5)':
        "Mittelpunktstemperatur der Entfaltung (Glycinpuffer, pH 2,5)",
    'Enthalpy of unfolding at the midpoint (glycine buffer, pH 2.5)':
        "Entfaltungsenthalpie am Mittelpunkt (Glycinpuffer, pH 2,5)",
    'Heat capacity of unfolding (glycine buffer, pH 2.5)': "Wärmekapazität der Entfaltung (Glycinpuffer, pH 2,5)",
    'Unfolding midpoint temperature, interlaboratory mean (HCl--glycine buffer, pH 2.4)':
        "Mittelpunktstemperatur der Entfaltung, Mittelwert eines Ringversuchs (HCl-Glycin-Puffer, pH 2,4)",
    'Enthalpy of unfolding, interlaboratory mean (HCl--glycine buffer, pH 2.4)':
        "Entfaltungsenthalpie, Mittelwert eines Ringversuchs (HCl-Glycin-Puffer, pH 2,4)",
    'd--d absorption maxima and molar absorption coefficients (aqueous)':
        "d-d-Absorptionsmaxima und molare Extinktionskoeffizienten (wässrig)",
    'Stern--Volmer constants and quenching rate constants (acrylamide quenching)':
        "Stern-Volmer-Konstanten und Geschwindigkeitskonstanten der Löschung (Löschung durch Acrylamid)",
    'Absorption maximum, {0} ({1} H{2}SO{3})': "Absorptionsmaximum, {0} ({1} H{2}SO{3})",
    'Molar absorption coefficient, {0} ({1} H{2}SO{3})': "Molarer Extinktionskoeffizient, {0} ({1} H{2}SO{3})",
    'Fluorescence quantum yield ({0} H{1}SO{2})': "Fluoreszenzquantenausbeute ({0} H{1}SO{2})",
    'Emission maximum, {0} ({1} H{2}SO{3})': "Emissionsmaximum, {0} ({1} H{2}SO{3})",
    'Isomerization quantum yield at {0} (bovine, {1})': "Quantenausbeute der Isomerisierung bei {0} (Rind, {1})",
    'Uncertainty of the isomerization quantum yield at {0}': "Unsicherheit der Quantenausbeute der Isomerisierung bei {0}",
    'Fractional decrease of the quantum yield at {0}': "Relative Abnahme der Quantenausbeute bei {0}",
    'Molar absorption coefficient used in the analysis':
        "In der Auswertung verwendeter molarer Extinktionskoeffizient",
    'Absorption maximum, {0} (water)': "Absorptionsmaximum, {0} (Wasser)",
    'Molar absorption coefficient, {0} (water)': "Molarer Extinktionskoeffizient, {0} (Wasser)",
    'Emission quantum yield (water)': "Emissionsquantenausbeute (Wasser)",
    'Emission maximum, {0} (water)': "Emissionsmaximum, {0} (Wasser)",
}

CREDITS = {
    "The Magdeburg hemispheres demonstration, plate Iconismus XI of Otto von Guericke's Experimenta nova (ut vocantur) Magdeburgica de vacuo spatio (Amsterdam, 1672), Unidentified engraver, 1672. Public domain (published 1672; tagged PD-old-100 on the file page). Source: \\url{https://commons.wikimedia.org/wiki/File:Magdeburg.jpg}":
        "Der Versuch mit den Magdeburger Halbkugeln, Tafel Iconismus XI aus Otto von Guerickes Experimenta nova "
        "(ut vocantur) Magdeburgica de vacuo spatio (Amsterdam, 1672), Unbekannter Stecher, 1672. Gemeinfrei "
        "(veröffentlicht 1672; auf der Dateiseite als PD-old-100 gekennzeichnet). "
        "Quelle: \\url{https://commons.wikimedia.org/wiki/File:Magdeburg.jpg}",
    'Heike Kamerlingh Onnes (left) and Johannes Diderik van der Waals at the helium liquefier in Leiden, Unknown photographer, 1908 or 1911 (sources differ). Public domain (tagged PD-old-70-expired, published before 1931, on the file page). Source: \\url{https://commons.wikimedia.org/wiki/File:Heike_Kamerlingh_Onnes_and_Johannes_Diderik_van_der_Waals.jpg}':
        "Heike Kamerlingh Onnes (links) und Johannes Diderik van der Waals am Heliumverflüssiger in Leiden, "
        "Unbekannter Fotograf, 1908 oder 1911 (die Quellen weichen voneinander ab). Gemeinfrei (auf der Dateiseite "
        "als PD-old-70-expired gekennzeichnet, veröffentlicht vor 1931). "
        "Quelle: \\url{https://commons.wikimedia.org/wiki/File:Heike_Kamerlingh_Onnes_and_Johannes_Diderik_van_der_Waals.jpg}",
    "Joule's apparatus (paddle wheel turned by a falling weight), engraving from Harper's New Monthly Magazine, August 1869, Unidentified engraver, 1869. Public domain (published 1869 in the US; tagged PD-1923 on the file page). Source: \\url{https://commons.wikimedia.org/wiki/File:Joule's_Apparatus_(Harper's_Scan).png}":
        "Joules Apparat (ein Schaufelrad, von einem fallenden Gewicht gedreht), Stich aus Harper's New Monthly "
        "Magazine, August 1869, Unbekannter Stecher, 1869. Gemeinfrei (1869 in den USA veröffentlicht; auf der "
        "Dateiseite als PD-1923 gekennzeichnet). "
        "Quelle: \\url{https://commons.wikimedia.org/wiki/File:Joule's_Apparatus_(Harper's_Scan).png}",
    "First page of Carnot's text, “Reflections on the Motive-Power of Heat, and on Machines Fitted to Develop That Power,” in Reflections on the Motive Power of Heat, from the original French of N.-L.-S. Carnot, ed. and transl. R. H. Thurston, 2nd rev. ed. (John Wiley \\& Sons, New York, 1897), p. 37, Sadi Carnot (1796–1832), author; Robert Henry Thurston (1839–1903), translator and editor, 1897. Public domain (published in the US in 1897; tagged PD-US on the file page; all creators died by 1907). Source: \\url{https://commons.wikimedia.org/w/index.php?title=File:Reflections_on_the_Motive_Power_of_Heat.djvu&page=59}":
        "Erste Seite von Carnots Text „Reflections on the Motive-Power of Heat, and on Machines Fitted to Develop "
        "That Power“ in Reflections on the Motive Power of Heat, from the original French of N.-L.-S. Carnot, "
        "hg. und übers. von R. H. Thurston, 2., überarb. Aufl. (John Wiley \\& Sons, New York, 1897), S. 37, "
        "Sadi Carnot (1796–1832), Autor; Robert Henry Thurston (1839–1903), Übersetzer und Herausgeber, 1897. "
        "Gemeinfrei (1897 in den USA veröffentlicht; auf der Dateiseite als PD-US gekennzeichnet; alle Urheber "
        "bis 1907 gestorben). "
        "Quelle: \\url{https://commons.wikimedia.org/w/index.php?title=File:Reflections_on_the_Motive_Power_of_Heat.djvu&page=59}",
    'Human erythrocytes (red blood cells) in hypertonic, isotonic and hypotonic solution, phase-contrast light micrographs (Commons file “Human Erythrocytes OsmoticPressure PhaseContrast Plain.svg”), Zephyris (Wikimedia Commons user), own work, 2012-02-16. CC BY-SA 3.0 (self|cc-by-sa-3.0 on the file page). Modified: Converted from SVG to PNG and brightened. License: \\url{https://creativecommons.org/licenses/by-sa/3.0/}. Source: \\url{https://commons.wikimedia.org/wiki/File:Human_Erythrocytes_OsmoticPressure_PhaseContrast_Plain.svg}':
        "Menschliche Erythrozyten (rote Blutkörperchen) in hypertoner, isotoner und hypotoner Lösung, "
        "lichtmikroskopische Phasenkontrastaufnahmen (Commons-Datei „Human Erythrocytes OsmoticPressure "
        "PhaseContrast Plain.svg“), Zephyris (Wikimedia-Commons-Nutzer), eigenes Werk, 2012-02-16. CC BY-SA 3.0 "
        "(self|cc-by-sa-3.0 auf der Dateiseite). Bearbeitet: von SVG in PNG umgewandelt und aufgehellt. "
        "Lizenz: \\url{https://creativecommons.org/licenses/by-sa/3.0/}. "
        "Quelle: \\url{https://commons.wikimedia.org/wiki/File:Human_Erythrocytes_OsmoticPressure_PhaseContrast_Plain.svg}",
    'Single-ampoule photographs of a 3-picoline–deuterium oxide mixture near its critical concentration, lower row of Figure 2 of J. Kalabiński, A. Drozd-Rzoska and S. J. Rzoska, “New insight into 3-picoline-deuterium oxide (D2O) mixtures of limited miscibility with the lower critical consolute temperature,” Eur. Phys. J. E 45, 73 (2022), doi:10.1140/epje/s10189-022-00224-z, J. Kalabiński, A. Drozd-Rzoska and S. J. Rzoska, 2022. CC BY 4.0 (article page: “© The Author(s) 2022. This article is licensed under a Creative Commons Attribution 4.0 International License”). Modified: Cropped to the bottom row and brightened. License: \\url{https://creativecommons.org/licenses/by/4.0/}. Source: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC9458598/}':
        "Fotos einzelner Ampullen mit einer Mischung aus 3-Picolin und Deuteriumoxid nahe ihrer kritischen "
        "Konzentration, untere Reihe von Abbildung 2 aus J. Kalabiński, A. Drozd-Rzoska und S. J. Rzoska, „New "
        "insight into 3-picoline-deuterium oxide (D2O) mixtures of limited miscibility with the lower critical "
        "consolute temperature“, Eur. Phys. J. E 45, 73 (2022), doi:10.1140/epje/s10189-022-00224-z, "
        "J. Kalabiński, A. Drozd-Rzoska und S. J. Rzoska, 2022. CC BY 4.0 (Artikelseite: „© The Author(s) 2022. "
        "This article is licensed under a Creative Commons Attribution 4.0 International License“). Bearbeitet: "
        "auf die untere Reihe zugeschnitten und aufgehellt. "
        "Lizenz: \\url{https://creativecommons.org/licenses/by/4.0/}. "
        "Quelle: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC9458598/}",
    'SEM micrograph of a PEMFC membrane-electrode assembly (MEA) cross section with a non-precious-metal catalyst cathode and a Pt/C anode, false colors applied for clarity (Commons file “SEM micrograph of an MEA cross section.jpg”), Xi Yin (Wikimedia Commons user Yx007yx007), own work, 2017-05-26. CC BY-SA 4.0 (self|cc-by-sa-4.0 on the file page). License: \\url{https://creativecommons.org/licenses/by-sa/4.0/}. Source: \\url{https://commons.wikimedia.org/wiki/File:SEM_micrograph_of_an_MEA_cross_section.jpg}':
        "REM-Aufnahme des Querschnitts einer Membran-Elektroden-Einheit (MEA) einer PEM-Brennstoffzelle (PEMFC) "
        "mit einer Kathode aus einem edelmetallfreien Katalysator und einer Pt/C-Anode, zur Verdeutlichung in "
        "Falschfarben (Commons-Datei „SEM micrograph of an MEA cross section.jpg“), Xi Yin (Wikimedia-Commons-"
        "Nutzer Yx007yx007), eigenes Werk, 2017-05-26. CC BY-SA 4.0 (self|cc-by-sa-4.0 auf der Dateiseite). "
        "Lizenz: \\url{https://creativecommons.org/licenses/by-sa/4.0/}. "
        "Quelle: \\url{https://commons.wikimedia.org/wiki/File:SEM_micrograph_of_an_MEA_cross_section.jpg}",
    'SEM images of Cr–Mn–Ni–N–Cu austenitic stainless steel aged at 750 °C for 10 min and 120 min after the double-loop electrochemical potentiokinetic reactivation (DL-EPR) test, Figure 5a and 5d of G. Liu, Y. Liu, Y. Cheng, J. Li and Y. Jiang, “The Intergranular Corrosion Susceptibility of Metastable Austenitic Cr–Mn–Ni–N–Cu High-Strength Stainless Steel under Various Heat Treatments,” Materials 12, 1385 (2019), doi:10.3390/ma12091385, G. Liu, Y. Liu, Y. Cheng, J. Li and Y. Jiang, 2019. CC BY 4.0 (article page: “© 2019 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license”). Modified: Cropped to panels (a) and (d) and brightened uniformly (gamma 0.70). License: \\url{https://creativecommons.org/licenses/by/4.0/}. Source: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC6539159/}':
        "REM-Aufnahmen eines austenitischen nichtrostenden Cr–Mn–Ni–N–Cu-Stahls, 10 min und 120 min bei 750 °C "
        "ausgelagert, nach dem elektrochemisch-potentiokinetischen Reaktivierungstest mit Doppelschleife (DL-EPR), "
        "Abbildung 5a und 5d aus G. Liu, Y. Liu, Y. Cheng, J. Li und Y. Jiang, „The Intergranular Corrosion "
        "Susceptibility of Metastable Austenitic Cr–Mn–Ni–N–Cu High-Strength Stainless Steel under Various Heat "
        "Treatments“, Materials 12, 1385 (2019), doi:10.3390/ma12091385, G. Liu, Y. Liu, Y. Cheng, J. Li und "
        "Y. Jiang, 2019. CC BY 4.0 (Artikelseite: „© 2019 by the authors. Licensee MDPI, Basel, Switzerland. This "
        "article is an open access article distributed under the terms and conditions of the Creative Commons "
        "Attribution (CC BY) license“). Bearbeitet: auf die Teilbilder (a) und (d) zugeschnitten und gleichmäßig "
        "aufgehellt (Gamma 0,70). "
        "Lizenz: \\url{https://creativecommons.org/licenses/by/4.0/}. "
        "Quelle: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC6539159/}",
    'Belousov–Zhabotinsky reaction pattern in a Petri dish, Steinbock laboratory, Florida State University (Commons file “Belousov-Zhabotinsky reaction pattern - Steinbock laboratory.jpg”), Amrutha SV and Oliver Steinbock, Department of Chemistry and Biochemistry, Florida State University (uploaded by Wikimedia Commons user OStChem, own work), 2026-11-21. CC BY 4.0 (self|cc-by-4.0 on the file page). Modified: Downscaled; no other change. License: \\url{https://creativecommons.org/licenses/by/4.0/}. Source: \\url{https://commons.wikimedia.org/wiki/File:Belousov-Zhabotinsky_reaction_pattern_-_Steinbock_laboratory.jpg}':
        "Muster der Belousov-Zhabotinsky-Reaktion in einer Petrischale, Labor Steinbock, Florida State University "
        "(Commons-Datei „Belousov-Zhabotinsky reaction pattern - Steinbock laboratory.jpg“), Amrutha SV und Oliver "
        "Steinbock, Department of Chemistry and Biochemistry, Florida State University (hochgeladen von "
        "Wikimedia-Commons-Nutzer OStChem, eigenes Werk), 2026-11-21. CC BY 4.0 (self|cc-by-4.0 auf der "
        "Dateiseite). Bearbeitet: verkleinert; sonst unverändert. "
        "Lizenz: \\url{https://creativecommons.org/licenses/by/4.0/}. "
        "Quelle: \\url{https://commons.wikimedia.org/wiki/File:Belousov-Zhabotinsky_reaction_pattern_-_Steinbock_laboratory.jpg}",
    "Section of the solar spectrum with the yellow sodium D line, from the plate of Joseph von Fraunhofer's “Bestimmung des Brechungs- und Farbenzerstreuungs-Vermögens verschiedener Glasarten, in Bezug auf die Vervollkommnung achromatischer Fernröhre” (Denkschriften der Königlichen Akademie der Wissenschaften zu München 5, 1817), Joseph von Fraunhofer (1787–1826), 1817. Public domain (published 1817; author died 1826; the file page carries the public-domain notice for countries with a copyright term of the author's life plus 100 years or fewer, the PD-old-100-expired category and the Creative Commons Public Domain Mark 1.0). Source: \\url{https://commons.wikimedia.org/wiki/File:Fraunhofer_solar_spectrum_with_sodium_D_line,_1817.jpg}":
        "Ausschnitt des Sonnenspektrums mit der gelben Natrium-D-Linie, aus der Tafel zu Joseph von Fraunhofers "
        "„Bestimmung des Brechungs- und Farbenzerstreuungs-Vermögens verschiedener Glasarten, in Bezug auf die "
        "Vervollkommnung achromatischer Fernröhre“ (Denkschriften der Königlichen Akademie der Wissenschaften zu "
        "München 5, 1817), Joseph von Fraunhofer (1787–1826), 1817. Gemeinfrei (veröffentlicht 1817; der Autor "
        "starb 1826; die Dateiseite trägt den Gemeinfreiheitshinweis für Länder, deren Schutzfrist die Lebenszeit "
        "des Autors plus 100 Jahre oder weniger beträgt, die Kategorie PD-old-100-expired und die Creative Commons "
        "Public Domain Mark 1.0). "
        "Quelle: \\url{https://commons.wikimedia.org/wiki/File:Fraunhofer_solar_spectrum_with_sodium_D_line,_1817.jpg}",
    'CdSe quantum dots of five sizes (2.0 to 4.2 nm) under ultraviolet light (Commons file “CdSe Quantum Dots.jpg”, source Rice University), Michael S. Wong, Rice University, 2013-05-31. CC BY-SA 3.0 (cc-by-sa-3.0 on the file page, with Wikimedia VRT permission ticket 2013070710006837). Modified: Cropped to remove the logo and the label. License: \\url{https://creativecommons.org/licenses/by-sa/3.0/}. Source: \\url{https://commons.wikimedia.org/wiki/File:CdSe_Quantum_Dots.jpg}':
        "CdSe-Quantenpunkte in fünf Größen (2,0 bis 4,2 nm) unter Ultraviolettlicht (Commons-Datei „CdSe Quantum "
        "Dots.jpg“, Quelle Rice University), Michael S. Wong, Rice University, 2013-05-31. CC BY-SA 3.0 "
        "(cc-by-sa-3.0 auf der Dateiseite, mit dem Wikimedia-VRT-Freigabeticket 2013070710006837). Bearbeitet: "
        "zugeschnitten, um das Logo und die Beschriftung zu entfernen. "
        "Lizenz: \\url{https://creativecommons.org/licenses/by-sa/3.0/}. "
        "Quelle: \\url{https://commons.wikimedia.org/wiki/File:CdSe_Quantum_Dots.jpg}",
    "Topographs of a circular quantum corral of 12 Fe adatoms (radius 4.5 nm) and of an elliptical quantum corral (semi-major axis 6.8 nm, eccentricity 0.5) on Ag(111), Fig. 1a and 1e of Q. Li, X. Li, B. Miao, L. Sun, G. Chen, P. Han and H. Ding, ``Kondo-free mirages in elliptical quantum corrals'', Nat. Commun. 11, 1400 (2020), doi:10.1038/s41467-020-15137-8, Q. Li, X. Li, B. Miao, L. Sun, G. Chen, P. Han and H. Ding, 2020. CC BY 4.0 (article page: ``This article is licensed under a Creative Commons Attribution 4.0 International License'', © The Author(s) 2020). Modified: Panels a and e of Fig. 1 cropped and placed side by side; the panel letters and the size labels removed. License: \\url{https://creativecommons.org/licenses/by/4.0/}. Source: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC7075878/}":
        "Topographien eines kreisförmigen Quantum Corrals aus 12 Fe-Adatomen (Radius 4,5 nm) und eines "
        "elliptischen Quantum Corrals (große Halbachse 6,8 nm, Exzentrizität 0,5) auf Ag(111), Abb. 1a und 1e aus "
        "Q. Li, X. Li, B. Miao, L. Sun, G. Chen, P. Han und H. Ding, „Kondo-free mirages in elliptical quantum "
        "corrals“, Nat. Commun. 11, 1400 (2020), doi:10.1038/s41467-020-15137-8, Q. Li, X. Li, B. Miao, L. Sun, "
        "G. Chen, P. Han und H. Ding, 2020. CC BY 4.0 (Artikelseite: „This article is licensed under a Creative "
        "Commons Attribution 4.0 International License“, © The Author(s) 2020). Bearbeitet: Teilbilder a und e "
        "von Abb. 1 zugeschnitten und nebeneinandergestellt; die Teilbildbuchstaben und die Größenangaben "
        "entfernt. "
        "Lizenz: \\url{https://creativecommons.org/licenses/by/4.0/}. "
        "Quelle: \\url{https://pmc.ncbi.nlm.nih.gov/articles/PMC7075878/}",
    '“Fig. 15. Spectroscope de MM. Bunsen et Kirchoff” [sic], engraving from Ch. Vibert, Précis de toxicologie clinique \\& médico-légale, 2nd ed. (J.-B. Baillière et fils, Paris, 1907) (Commons file “Spectroscope Bunsen \\& Kirchhoff.jpg”), Unidentified engraver; book by Charles-Albert Vibert (died 1918), 1907. Public domain (published in France in 1907, or 1900 for the first edition; tagged PD-old on the file page; author died 1918, engraver anonymous). Source: \\url{https://commons.wikimedia.org/w/index.php?curid=17377911}':
        "„Fig. 15. Spectroscope de MM. Bunsen et Kirchoff“ [sic], Stich aus Ch. Vibert, Précis de toxicologie "
        "clinique \\& médico-légale, 2. Aufl. (J.-B. Baillière et fils, Paris, 1907) (Commons-Datei „Spectroscope "
        "Bunsen \\& Kirchhoff.jpg“), Unbekannter Stecher; Buch von Charles-Albert Vibert (gestorben 1918), 1907. "
        "Gemeinfrei (1907 in Frankreich veröffentlicht, die erste Auflage 1900; auf der Dateiseite als PD-old "
        "gekennzeichnet; der Autor starb 1918, der Stecher ist anonym). "
        "Quelle: \\url{https://commons.wikimedia.org/w/index.php?curid=17377911}",
    'Grave of Ludwig Boltzmann in the Vienna Central Cemetery (Wiener Zentralfriedhof), with his bust and the inscription S = k log W, Bautsch (Wikimedia Commons user), photograph, 2021-08-04. CC0 1.0 Universal Public Domain Dedication (as stated on the file page; own work of the uploader). Source: \\url{https://commons.wikimedia.org/wiki/File:Ludwig.Boltzmann.Grabstein.P1093929.jpg}':
        "Grab von Ludwig Boltzmann auf dem Wiener Zentralfriedhof, mit seiner Büste und der Inschrift "
        "S = k log W, Bautsch (Wikimedia-Commons-Nutzer), Fotografie, 2021-08-04. CC0 1.0 Universal Public Domain "
        "Dedication (so auf der Dateiseite angegeben; eigenes Werk des Hochladenden). "
        "Quelle: \\url{https://commons.wikimedia.org/wiki/File:Ludwig.Boltzmann.Grabstein.P1093929.jpg}",
    'Liquid-hydrogen storage sphere (1.4 million gallons, 83 feet wide) at Launch Complex 39B, Kennedy Space Center, with the Artemis II rocket on the pad behind it, NASA/Ben Smegelsky (NASA Kennedy Space Center), photograph, 2026-02-10. Public domain (work of NASA, a US government agency; tagged PD-USGov on the file page; NASA photo ID KSC-20260210-PH-JBS01-0041). Source: \\url{https://commons.wikimedia.org/wiki/File:Artemis_II_on_Launch_Pad_(KSC-20260210-PH-JBS01-0041).jpg}':
        "Kugeltank für flüssigen Wasserstoff (1,4 Millionen Gallonen, 83 Fuß breit) am Launch Complex 39B, "
        "Kennedy Space Center, dahinter die Artemis-II-Rakete auf der Startrampe, NASA/Ben Smegelsky (NASA "
        "Kennedy Space Center), Fotografie, 2026-02-10. Gemeinfrei (Werk der NASA, einer Behörde der US-Regierung; "
        "auf der Dateiseite als PD-USGov gekennzeichnet; NASA-Foto-ID KSC-20260210-PH-JBS01-0041). "
        "Quelle: \\url{https://commons.wikimedia.org/wiki/File:Artemis_II_on_Launch_Pad_(KSC-20260210-PH-JBS01-0041).jpg}",
}
