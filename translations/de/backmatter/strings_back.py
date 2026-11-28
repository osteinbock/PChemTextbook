"""German strings of the generated front and back matter (backmatter/make_back_de.py).

Owner: the build (infrastructure agent A), 2026-11-22. Terms from spec/termbase_de_book.md; names
of the constants as in the term base where it has them (Bohrscher Radius, Bohrsches Magneton,
g-Faktor des Elektrons, physikalische Atmosphäre, reduzierte Planck-Konstante), otherwise the
names of the German SI brochure and the CODATA list in German use. Numbers are never here.
The card names and quantity labels of the data collections, and the full image-credit texts, are
in strings_data.py.
"""

# ---- constants page (book/compute/make_constants.py) --------------------------------------------
# applied in order to every line (exact substrings)
CONSTANTS_PHRASES = [
    ("Physical constants", "Physikalische Konstanten"),
    ("{\\raggedright Each row reads as an equation: ", "{\\raggedright Jede Zeile ist als Gleichung zu lesen: "),
    ("$ means $", "$ bedeutet $"),
    ("The relative uncertainty is the estimated uncertainty divided by the value of the constant, "
     "using values recommended by CODATA.",
     "Die relative Unsicherheit ist die geschätzte Unsicherheit geteilt durch den Wert der Konstanten; "
     "die Werte sind die von CODATA empfohlenen."),
    ("\\subsection*{Constants}", "\\subsection*{Konstanten}"),
    ("\\subsection*{Combinations at ", "\\subsection*{Kombinationen bei "),
    ("\\subsection*{Conversions}", "\\subsection*{Umrechnungen}"),
    ("Constant & Quantity/unit & {CODATA 2022 value} & Relative uncertainty & {In this book}\\\\",
     "Konstante & Größe/Einheit & {Wert nach CODATA 2022} & Relative Unsicherheit & {In diesem Buch}\\\\"),
    ("Combination & Quantity/unit & {Full value} & Relative uncertainty & {In this book}\\\\",
     "Kombination & Größe/Einheit & {Voller Wert} & Relative Unsicherheit & {In diesem Buch}\\\\"),
    ("Conversion & Quantity/unit & {Full value} & Relative uncertainty & {In this book}\\\\",
     "Umrechnung & Größe/Einheit & {Voller Wert} & Relative Unsicherheit & {In diesem Buch}\\\\"),
    ("{\\tablenote{The text uses the values in the last column and carries more digits only inside a",
     "{\\tablenote{Der Text verwendet die Werte der letzten Spalte und rechnet nur dort mit mehr Stellen,"),
    ("calculation that needs them. An exact value has no uncertainty; an ellipsis means that its",
     "wo eine Rechnung sie braucht. Ein exakter Wert hat keine Unsicherheit; Auslassungspunkte bedeuten,"),
    ("digits continue.}\\par}", "dass seine Ziffern weitergehen.}\\par}"),
]
CONSTANTS_HEADS = ("Konstante", "Kombination", "Umrechnung")
CONSTANTS_EXACT = "exakt"
CONSTANT_NAMES = {
    "Cesium-133 hyperfine frequency": "Hyperfeinstrukturfrequenz von Caesium-133",
    "Speed of light in vacuum": "Lichtgeschwindigkeit im Vakuum",
    "Planck constant": "Planck-Konstante",
    "Elementary charge": "Elementarladung",
    "Boltzmann constant": "Boltzmann-Konstante",
    "Avogadro constant": "Avogadro-Konstante",
    "Luminous efficacy": "Photometrisches Strahlungsäquivalent",
    "Reduced Planck constant": "Reduzierte Planck-Konstante",
    "Gas constant": "Gaskonstante",
    "Faraday constant": "Faraday-Konstante",
    "Electron mass": "Elektronenmasse",
    "Proton mass": "Protonenmasse",
    "Atomic mass constant": "Atomare Massenkonstante",
    "Vacuum permittivity": "Elektrische Feldkonstante",
    "Bohr radius": "Bohrscher Radius",
    "Hartree energy": "Hartree-Energie",
    "Rydberg constant": "Rydberg-Konstante",
    "Fine-structure constant": "Feinstrukturkonstante",
    "Bohr magneton": "Bohrsches Magneton",
    "Electron $g$-factor": "$g$-Faktor des Elektrons",
    "Molar thermal energy": "Molare thermische Energie",
    "Thermal energy per molecule": "Thermische Energie pro Molekül",
    "The same in electron volts": "Dieselbe in Elektronenvolt",
    "Thermal voltage": "Thermische Spannung",
    "Energy per tenfold change in $K$": "Energie pro Verzehnfachung von $K$",
    "Thermal energy as a wavenumber": "Thermische Energie als Wellenzahl",
    "Ideal-gas molar volume, $p^\\circ=\\SI{1}{\\bar}$": "Molares Volumen des idealen Gases, $p^\\circ=\\SI{1}{\\bar}$",
    "Electron volt as a molar energy": "Elektronenvolt als molare Energie",
    "Molar energy per wavenumber": "Molare Energie pro Wellenzahl",
    "Photon energy times wavelength": "Photonenenergie mal Wellenlänge",
    "Second radiation constant": "Zweite Strahlungskonstante",
    "Hartree energy in electron volts": "Hartree-Energie in Elektronenvolt",
    "Hartree energy as a molar energy": "Hartree-Energie als molare Energie",
    "Standard atmosphere": "Physikalische Atmosphäre",
}

# ---- "Indizes aus dem Englischen" (front matter, after the constants page; stil_de.md §4a) -------
SUBSCRIPTS_TITLE = "Indizes aus dem Englischen"
SUBSCRIPTS_INTRO = (
    "Einige Indizes kürzen englische Wörter ab. Sie bleiben in der deutschen Ausgabe, weil sie in der "
    "Fachliteratur international so geschrieben werden (IUPAC). Die Tabelle nennt zu jedem das "
    "englische Wort und seine Bedeutung; im Text wird jeder bei seiner ersten Verwendung einmal erklärt.")
SUBSCRIPTS_HEAD = ("Index", "Englisches Wort", "Bedeutung")
# (subscript, English word, German meaning), in the order of stil_de.md §4a; set upright on the page
SUBSCRIPTS = [
    ("trs", "transition", "Phasenumwandlung"),
    ("vap", "vaporization", "Verdampfung"),
    ("fus", "fusion", "Schmelzen"),
    ("sub", "sublimation", "Sublimation"),
    ("at", "atomization", "Atomisierung"),
    ("ads", "adsorption", "Adsorption"),
    ("des", "desorption", "Desorption"),
    ("cat", "catalyzed", "katalysiert"),
    ("vib", "vibration", "Schwingung"),
    ("abs", "absorption", "Absorption"),
    ("em", "emission", "Emission"),
    ("IC", "internal conversion", "innere Umwandlung"),
    ("ISC", "intersystem crossing", "Interkombination"),
    ("ref", "reference", "Referenz"),
    ("mem", "membrane", "Membran"),
    ("ind", "induced", "induziert"),
    ("JT", "Joule–Thomson", "Joule-Thomson-Effekt (Eigennamen)"),
    ("r", "reaction", "Reaktion"),
    ("f", "formation", "Bildung"),
    ("c", "combustion", "Verbrennung"),
]
# listed in stil_de.md §4a ("Betroffen ...") but translated by its own table there (A_coll -> A_Stoß,
# E_corr -> E_korr, λ_calc, λ_meas -> λ_ber, λ_gem), so not on the page (a question for OS)
SUBSCRIPTS_TRANSLATED = {"coll", "corr", "calc", "meas"}

# ---- data collections (book/compute/make_data.py) -----------------------------------------------
DATA_HEADINGS = {
    "Data": "Daten",
    "Substances": "Stoffe",
    "Comparison tables": "Vergleichstabellen",
    "Sources": "Quellen",
}
DATA_WORDS = {
    "(continued)": "(Fortsetzung)",
    "table, 1 row": "Tabelle, 1 Zeile",
    "table, N rows": "Tabelle, N Zeilen",
    "parameter set": "Parametersatz",
}
DATA_PHASES = {"(s, diamond)": "(s, Diamant)", "(s, graphite)": "(s, Graphit)"}
DATA_PROSE = {
    # the opening of the chapter (after \noindent)
    "This part of the book collects, substance by substance, every value that the book's calculations use: "
    "the thermochemical, structural, spectroscopic, and electronic data of the molecules, ions, and atoms of "
    "the chapters. Each card lists a value with its unit, the short name of its source and the sections whose "
    "calculations use it; the full sources follow at the end. Every number here comes from the book's data "
    "registry, the same file the calculations read, and is printed as the registry holds it, with the "
    "uncertainty that the source gives. Values that the text calls measured include evaluated reference data, "
    "such as fluid properties computed from reference equations fitted to many experiments. Entries marked as "
    "tables hold measured or tabulated series (isotherms, energy levels, line lists) that are too long for a "
    "card. Thermochemical values are standard values at \\SI{298.15}{\\kelvin} unless the quantity says "
    "otherwise. After the cards, a few tables set side by side the values that are worth comparing. The HTML "
    "edition offers the whole registry, with sources and uses, as \\opchemdatafile{registry.csv}{a CSV table "
    "(registry.csv)} and as \\opchemdatafile{registry.json}{a JSON file (registry.json)}.":
    "Dieser Teil des Buches sammelt Stoff für Stoff jeden Wert, den die Rechnungen des Buches verwenden: "
    "die thermochemischen, strukturellen, spektroskopischen und elektronischen Daten der Moleküle, Ionen und "
    "Atome der Kapitel. Jede Karte nennt einen Wert mit seiner Einheit, den Kurznamen seiner Quelle und die "
    "Abschnitte, deren Rechnungen ihn verwenden; die vollständigen Quellen folgen am Ende. Jede Zahl stammt aus "
    "dem Datenregister des Buches, derselben Datei, die von den Rechenskripten eingelesen wird, und steht hier so, wie das "
    "Register sie enthält, mit der Unsicherheit, die die Quelle angibt. Zu den Werten, die der Text gemessen "
    "nennt, gehören auch empfohlene Referenzdaten, etwa aus Referenzgleichungen berechnete Stoffeigenschaften von "
    "Fluiden; die Gleichungen sind an zahlreiche Experimente angepasst. Einträge, die als Tabelle bezeichnet sind, "
    "enthalten gemessene oder tabellierte Reihen (Isothermen, Energieniveaus, Linienlisten), die für eine Karte "
    "zu lang sind. Thermochemische Werte sind Standardwerte bei \\SI{298.15}{\\kelvin}, sofern die Größe nichts "
    "anderes angibt. Nach den Karten stellen einige Tabellen Werte nebeneinander, deren Vergleich sich "
    "lohnt. Die HTML-Ausgabe bietet das ganze Register mit Quellen und Verwendungen als "
    "\\opchemdatafile{registry.csv}{CSV-Tabelle (registry.csv)} und als "
    "\\opchemdatafile{registry.json}{JSON-Datei (registry.json)} an.",
    "The cards are sorted by formula in Hill order. A formula with carbon lists carbon first, then hydrogen, "
    "then the other elements alphabetically. A formula without carbon lists all its elements alphabetically. "
    "A neutral species comes before its ions. Proteins and biochemical reactants, which have no simple "
    "formula, come last, alphabetically by name.":
    "Die Karten sind nach der Formel in der Hill-Reihenfolge geordnet. Eine Formel mit Kohlenstoff nennt zuerst "
    "den Kohlenstoff, dann den Wasserstoff, dann die übrigen Elemente alphabetisch. Eine Formel ohne "
    "Kohlenstoff nennt alle Elemente alphabetisch. Ein neutrales Teilchen steht vor seinen Ionen. Proteine "
    "und biochemische Reaktanten, die keine einfache Formel haben, stehen am Ende, alphabetisch nach Namen.",
    "These tables set side by side the values of the cards that are most often compared.":
    "Diese Tabellen stellen die am häufigsten miteinander verglichenen Werte der Karten nebeneinander.",
    "Each short name in the cards stands for the source below. Where one short name covers many pages of a "
    "database, the registry names the page or table of every value.":
    "Jeder Kurzname auf den Karten steht für die unten genannte Quelle. Wo ein Kurzname viele Seiten einer "
    "Datenbank umfasst, nennt das Register für jeden Wert die Seite oder Tabelle. Die Quellen sind "
    "englischsprachige Dokumente; ihre Titel und die Anmerkungen zu den Fundstellen bleiben deshalb englisch.",
    # captions and notes of the comparison tables
    "Standard enthalpies of formation and standard molar entropies at \\SI{298.15}{\\kelvin}, rounded to one "
    "decimal place: most compounds lie below their elements in enthalpy and free atoms lie far above them, "
    "and a substance has its largest entropy as a gas. The cards give the registry values with their "
    "uncertainties and sources.":
    "Standardbildungsenthalpien und molare Standardentropien bei \\SI{298.15}{\\kelvin}, auf eine "
    "Nachkommastelle gerundet: Die meisten Verbindungen haben eine niedrigere Enthalpie als ihre Elemente, "
    "freie Atome eine weit höhere, und ein Stoff hat als Gas seine größte Entropie. Die Karten geben die Werte des "
    "Registers mit ihren Unsicherheiten und Quellen an.",
    "A blank $\\Delta_\\mathrm{f}H^\\circ$ for an element in its reference state means zero by definition. "
    "Standard pressure $p^\\circ=\\SI{1}{\\bar}$; aqueous ions on the convention that H$^{+}$(aq) has zero "
    "enthalpy of formation and entropy.":
    "Ein leeres Feld für $\\Delta_\\mathrm{f}H^\\circ$ bei einem Element in seinem Referenzzustand bedeutet "
    "definitionsgemäß null. Standarddruck $p^\\circ=\\SI{1}{\\bar}$; für Ionen in wässriger Lösung gilt die "
    "Konvention, dass Bildungsenthalpie und Entropie von H$^{+}$(aq) gleich null gesetzt werden.",
    "Molar heat capacities near room temperature, rounded to one decimal place: monatomic gases have the "
    "smallest, and $C_{p,\\mathrm{m}}-C_{V,\\mathrm{m}}$ is close to $R$ for every gas. Gases at "
    "\\SI{298.15}{\\kelvin} and \\SI{1}{\\bar} (the real gas); liquid and solid as on their cards. The cards "
    "give the registry values with their sources.":
    "Molare Wärmekapazitäten nahe Raumtemperatur, auf eine Nachkommastelle gerundet: Einatomige Gase haben die "
    "kleinsten, und $C_{p,\\mathrm{m}}-C_{V,\\mathrm{m}}$ liegt bei jedem Gas nahe bei $R$. Gase bei "
    "\\SI{298.15}{\\kelvin} und \\SI{1}{\\bar} (das reale Gas); Flüssigkeiten und Festkörper wie auf ihren "
    "Karten. Die Karten geben die Werte des Registers mit ihren Quellen an.",
    "Standard reduction potentials at \\SI{298.15}{\\kelvin} against the standard hydrogen electrode, from the "
    "strongest oxidizing agent to the strongest reducing agent, with their temperature coefficients.":
    "Standardreduktionspotentiale bei \\SI{298.15}{\\kelvin} gegen die Standardwasserstoffelektrode, vom "
    "stärksten Oxidationsmittel bis zum stärksten Reduktionsmittel, mit ihren Temperaturkoeffizienten.",
    "Values from Bratsch (1989), Table 1, at \\SI{298.15}{\\kelvin}, with a standard pressure of 1~atm for "
    "gases; on the book's one-bar basis the potentials change only in the fourth decimal place.":
    "Werte aus Bratsch (1989), Tabelle 1, bei \\SI{298.15}{\\kelvin}, mit einem Standarddruck von 1~atm für "
    "Gase; bei dem im Buch verwendeten Standarddruck von \\SI{1}{\\bar} ändern sich die Potentiale erst in der vierten Nachkommastelle.",
    "Spectroscopic constants of diatomic molecules in their electronic ground states: the equilibrium bond "
    "length, the harmonic wavenumber, its anharmonicity correction, and the equilibrium rotational constant.":
    "Spektroskopische Konstanten zweiatomiger Moleküle in ihrem elektronischen Grundzustand: die "
    "Gleichgewichtsbindungslänge, die harmonische Wellenzahl, ihre Anharmonizitätskorrektur und die "
    "Rotationskonstante im Gleichgewichtsabstand.",
    "$^\\mathrm{a}$\\,$\\tilde{B}_0$, the rotational constant of the lowest vibrational level: the source gives "
    "no $\\tilde{B}_\\mathrm{e}$ for this molecule.":
    "$^\\mathrm{a}$\\,$\\tilde{B}_0$, die Rotationskonstante des tiefsten Schwingungsniveaus: Die Quelle gibt "
    "für dieses Molekül kein $\\tilde{B}_\\mathrm{e}$ an.",
    "Ionization energy generally rises across a period and drops at the first atom of the next, but boron "
    "falls below beryllium and oxygen below nitrogen, and aluminum, sulfur, and gallium repeat the pattern in "
    "the next periods (Section~\\ref{sec-ch18-pauli}). The table lists the first ionization energies of the "
    "atoms from hydrogen to rubidium and of five heavier atoms, in order of atomic number.":
    "Die Ionisierungsenergie steigt innerhalb einer Periode im Allgemeinen an und fällt beim ersten Atom der "
    "nächsten ab, doch Bor liegt unter Beryllium und Sauerstoff unter Stickstoff, und Aluminium, Schwefel und "
    "Gallium wiederholen dieses Muster in den folgenden Perioden (Abschnitt~\\ref{sec-ch18-pauli}). Die Tabelle "
    "nennt die ersten Ionisierungsenergien der Atome von Wasserstoff bis Rubidium und von fünf schwereren "
    "Atomen, nach der Ordnungszahl.",
    # head rows of the comparison tables
    "Substance & $\\Delta_\\mathrm{f}H^\\circ$/(\\si{\\kilo\\joule\\per\\mole}) & "
    "$S_\\mathrm{m}^\\circ$/(\\si{\\joule\\per\\kelvin\\per\\mole})":
    "Stoff & $\\Delta_\\mathrm{f}H^\\circ$/(\\si{\\kilo\\joule\\per\\mole}) & "
    "$S_\\mathrm{m}^\\circ$/(\\si{\\joule\\per\\kelvin\\per\\mole})",
    "Substance & $C_{p,\\mathrm{m}}$/(\\si{\\joule\\per\\kelvin\\per\\mole}) & "
    "$C_{V,\\mathrm{m}}$/(\\si{\\joule\\per\\kelvin\\per\\mole})":
    "Stoff & $C_{p,\\mathrm{m}}$/(\\si{\\joule\\per\\kelvin\\per\\mole}) & "
    "$C_{V,\\mathrm{m}}$/(\\si{\\joule\\per\\kelvin\\per\\mole})",
    "Half-reaction & $E^\\circ$/V & $(\\mathrm{d}E^\\circ/\\mathrm{d}T)$/(\\si{\\milli\\volt\\per\\kelvin})":
    "Halbreaktion & $E^\\circ$/V & $(\\mathrm{d}E^\\circ/\\mathrm{d}T)$/(\\si{\\milli\\volt\\per\\kelvin})",
    "Molecule & $r_\\mathrm{e}$/\\si{\\angstrom} & $\\tilde{\\nu}$/(\\si{\\per\\centi\\metre}) & "
    "$x_\\mathrm{e}\\tilde{\\nu}$/(\\si{\\per\\centi\\metre}) & $\\tilde{B}_\\mathrm{e}$/(\\si{\\per\\centi\\metre})":
    "Molekül & $r_\\mathrm{e}$/\\si{\\angstrom} & $\\tilde{\\nu}$/(\\si{\\per\\centi\\metre}) & "
    "$x_\\mathrm{e}\\tilde{\\nu}$/(\\si{\\per\\centi\\metre}) & $\\tilde{B}_\\mathrm{e}$/(\\si{\\per\\centi\\metre})",
    "\\textit{Z} & Atom & Ground configuration & Term symbol of the ground level & "
    "Ionization energy/\\si{\\electronvolt}":
    "\\textit{Z} & Atom & Grundkonfiguration & Termsymbol des Grundniveaus & "
    "Ionisierungsenergie/\\si{\\electronvolt}",
}
# the data sources (\datasource lines; make_back_de.py data(), 2.1.1, 2026-11-25). The last sentence of
# the sources paragraph above covers the entries that cite a document; they stay English as published,
# tagged English (\engl{...}, WCAG 2.1 SC 3.1.2). One entry cites no document but states a convention
# in the book's own words: it is German here. Keyed by the source's short name, with the English text
# it translates (a changed English text stops the build).
SOURCES = {
    "convention": (
        "convention: the standard enthalpy of formation of H+(aq) is zero at every temperature; listed as 0 in "
        "the CODATA Key Values table, \\url{https://www.codata.info/resources/databases/key1.html}, row ``H+ aq''",
        "Konvention: Die Standardbildungsenthalpie von H+(aq) ist bei jeder Temperatur null; in der Tabelle "
        "\\engl{CODATA Key Values} als 0 aufgeführt, \\url{https://www.codata.info/resources/databases/key1.html}, "
        "Zeile „\\engl{H+ aq}“"),
}

# ---- image credits (book/compute/make_credits.py) -----------------------------------------------
CREDITS_HEADINGS = {"Image credits": "Bildnachweise"}
# unit words in the value column (the registry's unit text, set upright by make_data.py)
DATA_UNITS = {r"$\mathrm{mm\,Hg\,per\,hour}$": r"$\mathrm{mm\,Hg}$ pro Stunde"}
