"""Indonesian strings of the generated constants page (frontmatter/make_front_id.py). ID-P, 2026-11-26,
on the model of translations/es/backmatter/strings_back.py (the constants part).

Filled by ID-T2 (front-matter translator, Claude Opus 5.5), 2026-11-26, from spec/strings_glossary_id.md §4
and spec/termbase_id_pilot.md §D (version 0.2), translated from English 2.1.1 (tag v2.1.1, commit 8ae61457;
book/compute/make_constants.py). Every name is provisional for the native reader where the term base says so.
Numbers are never here: siunitx and the English generator print them, and make_front_id.py checks that every
string keeps the English digits (CLAUDE.md rule 1). Keys are the exact English substrings of
book/compute/make_constants.py's output.
"""

# applied in order to every line (exact substrings)
CONSTANTS_PHRASES = [
    ("Physical constants", "Tetapan Fisika"),
    ("{\\raggedright Each row reads as an equation: ", "{\\raggedright Setiap baris dibaca sebagai persamaan: "),
    ("$ means $", "$ berarti $"),
    ("The relative uncertainty is the estimated uncertainty divided by the value of the constant, "
     "using values recommended by CODATA.",
     "Ketidakpastian relatif adalah ketidakpastian yang ditaksir dibagi dengan nilai tetapan itu; "
     "nilai-nilainya adalah nilai yang direkomendasikan CODATA."),
    ("\\subsection*{Constants}", "\\subsection*{Tetapan}"),
    ("\\subsection*{Combinations at ", "\\subsection*{Kombinasi pada "),
    ("\\subsection*{Conversions}", "\\subsection*{Konversi}"),
    ("Constant & Quantity/unit & {CODATA 2022 value} & Relative uncertainty & {In this book}\\\\",
     "Tetapan & Besaran/satuan & {Nilai CODATA 2022} & Ketidakpastian relatif & {Dalam buku ini}\\\\"),
    ("Combination & Quantity/unit & {Full value} & Relative uncertainty & {In this book}\\\\",
     "Kombinasi & Besaran/satuan & {Nilai lengkap} & Ketidakpastian relatif & {Dalam buku ini}\\\\"),
    ("Conversion & Quantity/unit & {Full value} & Relative uncertainty & {In this book}\\\\",
     "Konversi & Besaran/satuan & {Nilai lengkap} & Ketidakpastian relatif & {Dalam buku ini}\\\\"),
    ("{\\tablenote{The text uses the values in the last column and carries more digits only inside a",
     "{\\tablenote{Teks memakai nilai pada kolom terakhir dan menyertakan lebih banyak digit hanya di dalam"),
    ("calculation that needs them. An exact value has no uncertainty; an ellipsis means that its",
     "perhitungan yang memerlukannya. Nilai eksak tidak memiliki ketidakpastian; elipsis menandakan bahwa"),
    ("digits continue.}\\par}", "digitnya berlanjut.}\\par}"),
]
# the first cells of the three header rows, in Indonesian (they are not constant names)
CONSTANTS_HEADS = ("Tetapan", "Kombinasi", "Konversi")
CONSTANTS_EXACT = "eksak"            # "exact" in the uncertainty column (PASTI [Matematika])
CONSTANT_NAMES = {
    "Cesium-133 hyperfine frequency": "Frekuensi transisi hiperhalus sesium-133",
    "Speed of light in vacuum": "Laju cahaya dalam vakum",
    "Planck constant": "Tetapan Planck",
    "Elementary charge": "Muatan elementer",
    "Boltzmann constant": "Tetapan Boltzmann",
    "Avogadro constant": "Tetapan Avogadro",
    "Luminous efficacy": "Efikasi cahaya",
    "Reduced Planck constant": "Tetapan Planck tereduksi",
    "Gas constant": "Tetapan gas",
    "Faraday constant": "Tetapan Faraday",
    "Electron mass": "Massa elektron",
    "Proton mass": "Massa proton",
    "Atomic mass constant": "Tetapan massa atom",
    "Vacuum permittivity": "Permitivitas vakum",
    "Bohr radius": "Jari-jari Bohr",
    "Hartree energy": "Energi Hartree",
    "Rydberg constant": "Tetapan Rydberg",
    "Fine-structure constant": "Tetapan struktur halus",
    "Bohr magneton": "Magneton Bohr",
    "Electron $g$-factor": "Faktor-$g$ elektron",
    "Molar thermal energy": "Energi termal molar",
    "Thermal energy per molecule": "Energi termal per molekul",
    "The same in electron volts": "Sama, dalam elektronvolt",
    "Thermal voltage": "Tegangan termal",
    "Energy per tenfold change in $K$": "Energi per perubahan $K$ dengan faktor sepuluh",
    "Thermal energy as a wavenumber": "Energi termal sebagai bilangan gelombang",
    "Ideal-gas molar volume, $p^\\circ=\\SI{1}{\\bar}$": "Volume molar gas ideal, $p^\\circ=\\SI{1}{\\bar}$",
    "Electron volt as a molar energy": "Elektronvolt sebagai energi molar",
    "Molar energy per wavenumber": "Energi molar per bilangan gelombang",
    "Photon energy times wavelength": "Energi foton kali panjang gelombang",
    "Second radiation constant": "Tetapan radiasi kedua",
    "Hartree energy in electron volts": "Energi Hartree dalam elektronvolt",
    "Hartree energy as a molar energy": "Energi Hartree sebagai energi molar",
    "Standard atmosphere": "Atmosfer standar",
}
