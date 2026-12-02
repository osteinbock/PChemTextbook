"""Indonesian strings for Section 10.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/id/tools/figure_skeleton.py on 2026-11-26 from
book/compute/ch10/ch10_04.py; filled by ID-T1, the translator of 10.4 (pilot, 2026-11-26), from
spec/strings_glossary_id.md 0.2 section 3 and the term base 0.2.
Rerun 2 (ID-W2, 2026-12-01): words revised to glossary 0.3 section 3 and style_id.md 0.3 (R39a, R58):
the 1/T axis by its symbol, persamaan for "expression", yang direkomendasikan for "evaluated",
the plot frame in the alt texts, kemudian for lalu. Notes in checks/rerun2/rewrite_notes_W2.md.
Check: python -I translations/id/compute/run_id.py ch10_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Indonesian, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch10_04_plot.pdf, ch10_04_plot.svg
    "least-squares line": "garis kuadrat terkecil",
    "circles: canister A\nsquares: canister B": "lingkaran: tabung gas A\npersegi: tabung gas B",
    # ch10_04_plot.pdf, ch10_04_plot.svg, ch10_04_curved.pdf, ch10_04_curved.svg
    #   as received: "Inverse temperature, 1000 K/$T$"
    "Inverse temperature, #0 K/$T$": "#0 K/$T$",   # the symbol alone (style_id R58a, 0.3)
    "Rate constant,\nln[$k$/(cm$^3$ molecule$^{-1}$ s$^{-1}$)]":
        "Tetapan laju,\nln[$k$/(cm$^3$ molekul$^{-1}$ s$^{-1}$)]",
    "Temperature, $T$/K": "Temperatur, $T$/K",
    # ch10_04_curved.pdf, ch10_04_curved.svg
    #   as received: "measured, 1234 K"
    "measured, #0 K": "terukur, #0 K",
    "three-parameter\nexpression": "persamaan\ntiga parameter",
    "Arrhenius line,\nextended": "garis Arrhenius,\ndiperpanjang",
    "range of\nthe line": "rentang\ngaris",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are). Unicode, no mathtext. ----
CSV = {
    # ch10_04_curved.csv, ch10_04_plot.csv
    "Temperature/K": "Temperatur/K",
    # ch10_04_curved.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], three-parameter expression (#0–#1 K), extended":
        "ln[k/(cm³ molekul⁻¹ s⁻¹)], persamaan tiga parameter (#0–#1 K), diperpanjang",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], Arrhenius line (#0–#1 K), extended":
        "ln[k/(cm³ molekul⁻¹ s⁻¹)], garis Arrhenius (#0–#1 K), diperpanjang",
    # ch10_04_curved.csv, ch10_04_plot.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured": "ln[k/(cm³ molekul⁻¹ s⁻¹)], terukur",
    # ch10_04_curved.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, lower end of error bar":
        "ln[k/(cm³ molekul⁻¹ s⁻¹)], terukur, ujung bawah batang galat",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, upper end of error bar":
        "ln[k/(cm³ molekul⁻¹ s⁻¹)], terukur, ujung atas batang galat",
    "Local activation energy/(kJ mol⁻¹), three-parameter":
        "Energi aktivasi lokal/(kJ mol⁻¹), persamaan tiga parameter",
    # ch10_04_plot.csv
    "Canister": "Tabung gas",
    "k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹), measured": "k/(10⁻¹⁴ cm³ molekul⁻¹ s⁻¹), terukur",
    "Uncertainty of k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹)": "Ketidakpastian k/(10⁻¹⁴ cm³ molekul⁻¹ s⁻¹)",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], least-squares line":
        "ln[k/(cm³ molekul⁻¹ s⁻¹)], garis kuadrat terkecil",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Indonesian sentences)
# and word values: key -> Indonesian template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s104-b-nT: "tujuh temperatur nominal" (no plural after a numeral, style_id R24)
    "s104-b-nT": "tujuh",
    # s104-e4-ratio: "sekitar empat kali kenaikan relatif ..." (R46: n kali B)
    "s104-e4-ratio": "empat",
    # Graph of ln k against 1/T for OH + CH4: fourteen measured points fall close to a straight
    # line whose slope gives the activation energy.
    "s104-fig1-alt": (
        "Plot ln k terhadap 1/T untuk OH + CH4: empat belas titik pengukuran terletak dekat garis "
        "lurus; dari kemiringannya diperoleh energi aktivasi."),
    # numbers: #0=1000, #1=2.90, #2=3.55, #3=290, #4=340, #5=−33.2, #6=−31.7, #7=284.4,
    # #8=340.7, #9=−32.95, #10=−31.95, #11=−1.721, #12=−1721, #13=2
    "s104-fig1-long": (
        "Sumbu horizontal adalah #0 kelvin dibagi T, dari #1 sampai #2; skala di bagian atas "
        "menunjukkan temperaturnya, dari #3 sampai #4 kelvin. Sumbu vertikal adalah logaritma alami "
        "tetapan laju k reaksi OH + CH4 dalam sentimeter kubik per molekul per detik, dari #5 "
        "sampai #6. Empat belas titik hasil pengukuran, tujuh dengan metana dari tabung gas A "
        "(lingkaran kosong besar) dan tujuh dari tabung gas B (persegi kosong kecil), terletak pada "
        "tujuh temperatur nominal antara #7 dan #8 kelvin, masing-masing dengan batang galat vertikal "
        "yang pendek. Titik-titik itu mengikuti garis lurus kuadrat terkecil yang naik dari #9 pada "
        "titik terdingin (kanan) ke #10 pada titik terpanas (kiri), dengan kemiringan #11 per "
        "satuan sumbu, yaitu #12 kelvin. Titik-titik tersebar di sekitar garis dengan simpangan "
        "kira-kira #13 persen dalam k."),
    # numbers: #0=200, #1=1234
    # Graph of ln k against 1/T for OH + CH4 from #0 to #1 K: the evaluated curve bends upward,
    # far above the extended straight line.
    "s104-fig2-alt": (
        "Plot ln k terhadap 1/T untuk OH + CH4 dari #0 sampai #1 K: kurva yang direkomendasikan "
        "melengkung ke atas, jauh di atas perpanjangan garis lurus."),
    # numbers: #0=1000, #1=0.7, #2=5.15, #3=200, #4=300, #5=500, #6=1000, #7=−36.2, #8=−25.2,
    # #9=200, #10=300, #11=−35.5, #12=200, #13=−28.4, #14=1234, #15=195, #16=420, #17=−26.2,
    # #18=1234, #19=1234, #20=−26.2, #21=9.1
    # The English ends "about #21 times above the line": on a logarithmic axis that is a ratio of
    # k values, which the Indonesian states (checks/questions_id.md Part C).
    "s104-fig2-long": (
        "Sumbu horizontal adalah #0 kelvin dibagi T, dari #1 sampai #2; skala di bagian atas "
        "menandai #3, #4, #5, dan #6 kelvin. Sumbu vertikal adalah logaritma alami tetapan laju k "
        "reaksi OH + CH4 dalam sentimeter kubik per molekul per detik, dari #7 sampai #8. Pita "
        "berarsir menandai #9 sampai #10 kelvin, yaitu rentang berlakunya persamaan Arrhenius yang "
        "direkomendasikan. Garis lurus persamaan itu (putus-putus) berjalan dari #11 pada #12 "
        "kelvin ke #13 pada #14 kelvin. Persamaan tiga parameter (kurva utuh) dicocokkan dengan "
        "data pengukuran antara #15 dan #16 kelvin dan digambar melampaui rentang itu. Kurva ini "
        "mengikuti garis di dalam pita, melengkung di atas garis pada temperatur yang lebih tinggi, dan "
        "mencapai #17 pada #18 kelvin. Satu titik hasil pengukuran pada #19 kelvin (persegi "
        "kosong, dengan batang galat) terletak pada #20, pada kurva itu, dengan nilai k sekitar "
        "#21 kali nilai k menurut garis."),
    # Schematic energy profile: the energy rises from the reactants over a barrier and falls to
    # products that lie higher than the reactants.
    "s104-fig3-alt": (
        "Profil energi skematis: energi meningkat dari reaktan melewati penghalang, kemudian turun "
        "ke produk yang letaknya lebih tinggi daripada reaktan."),
    "s104-fig3-long": (
        "Sumbu vertikal adalah energi dan sumbu horizontal adalah jalannya reaksi, tanpa skala. "
        "Garis datar di kiri menandai reaktan. Kurva naik tajam ke satu maksimum yang mulus, "
        "berlabel puncak penghalang, kemudian turun ke garis datar di kanan, yaitu produk, yang "
        "letaknya sedikit lebih tinggi daripada setengah tinggi gambar. Panah berkepala dua di kiri "
        "membentang dari garis reaktan ke puncak, yaitu energi aktivasi reaksi maju. Panah kedua di "
        "kanan membentang dari garis produk ke puncak, yaitu energi aktivasi reaksi balik. Panah "
        "ketiga di paling kanan membentang dari garis reaktan, yang diperpanjang sebagai garis "
        "titik-titik, ke garis produk dan berlabel selisih kedua energi aktivasi."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Indonesian) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Indonesian PDF. ----
TIKZ = {
    "ch10_04_profile": [
        ("{Energy}", "{Energi}"),
        ("{Progress of the reaction}", "{Jalannya reaksi}"),
        ("{reactants}", "{reaktan}"),
        ("{products}", "{produk}"),
        ("{top of the barrier}", "{puncak penghalang}"),
        # f and r stay (style_id R50; explained once in the text of 10.4)
        ("{$E_\\mathrm{a,f}$}", "{$E_\\mathrm{a,f}$}"),
        ("{$E_\\mathrm{a,r}$}", "{$E_\\mathrm{a,r}$}"),
        ("{$E_\\mathrm{a,f}-E_\\mathrm{a,r}$}", "{$E_\\mathrm{a,f}-E_\\mathrm{a,r}$}"),
    ],
}
# English words that are also correct Indonesian in a TikZ label: the book's subscripts f and r of
# E_a,f and E_a,r, kept by style_id.md R50 (provisional, native reader) and explained once in 10.4
TIKZ_KEEP = ["_a,f", "_a,r"]
