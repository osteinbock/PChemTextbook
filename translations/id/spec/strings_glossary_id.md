# Fixed Indonesian words of the build and of the figures (strings_glossary_id.md)

Version 0.3 (2026-12-01, ID-R, rerun 2); 0.1 by ID-D (the decider), 0.2 (2026-11-26) by ID-R (the reviser) after
the external review (`checks/review_rules_gpt_disposition.md`; changes listed at the top of `spec/style_id.md`):
protected value keys (§1a), the constants label for a tenfold change (§4), the alt-text lengths and the "no typed
digit" wording (§3c, §3d).

**0.3.1 (2026-12-02):** *Temperatur* replaces *Suhu* in the axis titles and descriptions (term base 0.3.1).

**0.3 (rerun 2):** the strings follow style_id 0.3 and term base 0.3.
- **Opener label:** *Pendahuluan* (§1b, §1d; style_id §9).
- **Inverse-temperature axis:** the symbol alone (§3a; R58a).
- ***persamaan*** for "expression" (§3a, §3b; R39a item 8).
- **Alt texts and long descriptions:** the plot frame, *yang direkomendasikan* for "evaluated", no *kebalikan suhu*,
  no *yang kemiringannya … memberikan*, *kemudian* for *lalu* (§3c, §3d).
- **Values to copy, not yet copied:** the main session or the rewriter copies these values into
  `translations/id/strings_id.py` and `translations/id/strings/ch10_04.py` (rerun-2 step 4); this file is not read by
  code.
Companion to `spec/style_id.md` (R n) and `spec/termbase_id_pilot.md`.
It fills every TODO entry of the pipeline's string table `translations/id/strings_id.py` (written by ID-P: the 40
fallbacks of kind `string` and the `None` entries that are not counted as fallbacks), the constants-page strings of
`frontmatter/strings_front.py`, and the words for `strings/common.py` and `strings/ch10_04.py`, so that every word the
build or a figure prints matches the term base. Where this file and a term-base row disagree, the term base wins and
this file is corrected (precedence: `spec/style_id.md`, before R0). The pipeline agent copies the values; this file is
not read by code. Same structure as the
Chinese glossary (`translations/zh/spec/strings_glossary_zh.md`).

Status: **approved** = copies an approved term-base row or a decided rule; **provisional** = the decider's wording,
not checked against a source; **[native]** = on the native reader's list. Nothing here is decided by OS.

## 0. Mechanics (as in Spanish)

- Templates use `#0`, `#1`, … for the English numbers in order; each placeholder exactly once; no typed data digit
  (R1). Formula and identifier digits copied from the English (the 4 of CH4, ¹⁴C, unit exponents) are not data (R1a).
  A count that the English writes as a word ("fourteen", "seven") becomes an Indonesian word (*empat belas*, *tujuh*);
  that is a word, not a typed number. Indonesian has no gender: `#w` and `#wf` give the same word.
- Units in figure labels and CSV heads keep the English symbols, with *molekul* for "molecule" (R19); spoken in words
  only in alt texts and long descriptions (R58c, term base §E).
- Labels, legends, CSV heads and interface strings in sentence case (R36); box and feature names in title case.
- Indonesian labels run about 10–20% longer than English ones (memory): check each PNG preview for size and position
  (the German build found 16 label overlaps).

## 1. `strings_id.py`: the build's own words

### 1a. Settings (confirming or changing ID-P's proposals)

| Key | Value | Rule | Status |
| --- | --- | --- | --- |
| `DEFAULT_MARKER` | `"comma"` (confirmed) | R15 | approved |
| `GROUP`, `GROUP_MIN_DIGITS` | `"thin"`, `5` (confirmed); no point groups | R16 | approved; [native] |
| `PERCENT_SPACE` | `False` (confirmed): 5% | R20 | approved |
| `LANG_PDF`, `LANG_HTML` | `id` (confirmed) | R58e | approved; [native] screen-reader test |
| `OPERATORS` | `{}` (confirmed: sin, cos, ln, log as in English) | R52 | approved |
| `SUBWORD` | `"indeks"` (confirmed; "q indeks R") | R50 | provisional [native] (alternative *subskrip*) |
| `PROTECTED_VALUE_KEYS` | the `\val` keys whose value is an identifier, printed exactly as in English in both builds: `s203-psi-version`, `s204-psi4-ver`, `s213-psi-ver`, `s225-psi4-ver` (Psi4 1.11; the German and Spanish 2.1.1 print "1,11"); `tools/id_values.py` writes no Indonesian form for them | R1a | approved (0.2) |
| `WATERMARK`, `WATERMARK_COLOR` | `"PILOT"`, `"E7DCC4"` (confirmed); one look for both pilots recommended | R54.4 | approved; OS item 4 |
| Unit products | the English thin space (no setting needed; the overlay prints what the English prints) | R18 | approved; [native] |
| siunitx ranges | `range-phrase={--}` (en dash; configuration code, not prose: R28), `range-units=single` if the overlay sets them; 10.4 has no siunitx range, the one typed range (`\val{s104-p2-ulo}--\val{s104-p2-uhi}\%`) prints as the English | R22 | approved; [native] |

### 1b. Feature names (`NAMES`)

| Key (English) | Indonesian | Back-translation | Status |
| --- | --- | --- | --- |
| Derivation | Penurunan | Derivation | provisional [native] (trap 4) |
| Example | Contoh Soal | Example problem | approved |
| Quick example | Contoh Singkat | Short example | provisional [native] |
| Common misconception | Miskonsepsi Umum | Common misconception | provisional [native] |
| In practice | Dalam Praktik | In practice | provisional [native] |
| A look back | Sekilas Sejarah | A brief look at history | provisional [native] |
| Math (run-in label) | Matematika (mixed case, as the English prints "Math"; 0.2 had MATEMATIKA on the wrong premise that the English prints capitals; ID-F, 2026-11-26) | Mathematics | provisional [native] |
| Key idea | Gagasan Kunci | Key idea | provisional [native] |
| Why it matters | Pendahuluan (0.3; was *Mengapa Ini Penting*) | Introduction | provisional [native] (style_id §9; the opener paragraph is a plain introduction) |
| Before you start | Pengetahuan Prasyarat | Prerequisite knowledge | provisional [native] |
| Sections (opener field) | Subbab | Sections | provisional [native] |
| Chapter summary | Rangkuman Bab | Chapter summary | approved |
| Practice and challenges | Latihan dan Tantangan | Practice and challenges | provisional [native] |
| Your turn (the third `\step` word) | Giliran Anda | Your turn | provisional [native] |
| Try it in the web edition | Coba sendiri di edisi daring | Try it yourself in the online edition | provisional [native] |
| Try it | Coba Sendiri | Try it yourself | provisional [native] |
| Solutions | Pembahasan | Worked discussions | provisional [native] |
| Section | Subbab | Section | approved |
| Chapter | Bab (ID-P's, confirmed) | Chapter | approved |
| Chapters | Bab (no plural marking) | Chapters | approved |
| Part | Bagian (confirmed) | Part | approved |
| Figure; Table; Contents; Index | Gambar; Tabel; Daftar Isi; Indeks (confirmed) | Picture; Table; List of contents; Index | approved |
| Back matter | Bagian Akhir | Final part | provisional [native] (Indonesian book anatomy; not *Lampiran*, which is "appendix") |
| Run LaTeX again | Jalankan LaTeX lagi | Run LaTeX again | provisional (a build message, never in a finished PDF) |
| Semester | Semester (confirmed) | Semester | approved |

The worked example's other two `\step` words are the translators': **Strategi** (Method) and **Penyelesaian**
(Answer). The bracketed answer of Your turn is written *[Jawaban: …]*.

### 1c. Other entries (the remaining fallbacks)

| Key | Value | Status |
| --- | --- | --- |
| `PRACTICE_LETTER`, `CHALLENGE_LETTER` | `"L"`, `"T"` (L10.4, T10.2) | provisional [native] |
| `TITLE` | `Kimia Fisik` | provisional [native] (R12) |
| `BOOK_TITLE` | `Kimia Fisik: Buku Ajar yang Terus Diperbarui dan Dapat Diadaptasi` | provisional [native] |
| `BOOK_PARTS` | Thermodynamics `Termodinamika`; Kinetics `Kinetika Kimia`; Quantum mechanics `Mekanika Kuantum`; Spectroscopy `Spektroskopi`; Statistical mechanics `Mekanika Statistik` | approved; [native] |
| `CHAPTER0_TITLE` | `Dasar-Dasar` | approved |
| `COVER_LINES` | "PHYSICAL CHEMISTRY" → `KIMIA FISIK`, one line (OS, 2026-11-26: the English breaks its title only because it is too wide; as the Spanish and Chinese covers; ID-F2); "A living, adaptable textbook" → `Buku Ajar yang Terus Diperbarui dan Dapat Diadaptasi`; "Started by Oliver Steinbock" → `Dirintis oleh Oliver Steinbock` | provisional [native]; check the cover preview (the subtitle is about 1.8 times the English length) |
| `COVER_ALT` | `Simulasi gelombang kimia di atas latar putih: pita emas yang berangsur menjadi merah, masing-masing bertepi gelap tipis, melengkung menjadi gelombang spiral yang pecah di kanan bawah, dengan pecahan yang lebih kecil di kiri bawah.` (back-translation: Simulated chemical waves on a white background: gold bands that gradually turn red, each with a thin dark edge, curl into a spiral wave breaking at the lower right, with smaller fragments at the lower left.) | provisional |
| `COVER_WORDS` | Cover `Sampul`; Cover verso `Balik Sampul` | provisional |
| `BUILD_TITLE_WORDS` | section `Subbab`, sections `Subbab`, chapter `Bab`, chapters `Bab`, pilot `uji coba`; the PDF title of a section build reads **Kimia Fisik, Subbab 10.4 (uji coba)** (the English order works) | provisional |
| `DATACARD` | Quantity `Besaran`; Value `Nilai`; Source `Sumber`; Used in `Digunakan dalam` | approved |
| `INDEX_SYMBOLS`, `INDEX_NUMBERS` | `Simbol`, `Angka` | provisional |
| `PILOT_NOTE` | `Ini adalah terjemahan uji coba yang hanya mencakup bagian awal buku dan satu subbab. Terjemahan ini dibuat oleh agen kecerdasan buatan Claude dan belum dibaca oleh penutur asli bahasa Indonesia.` | provisional; OS item 2 |
| `PILOT_NOTE` back-translation (for OS, not printed) | This is a trial translation that covers only the front part of the book and one section. This translation was made by Claude artificial-intelligence agents and has not yet been read by a native speaker of Indonesian. | – |
| Translation line on the small-print page (in `src/frontmatter_copyright.tex`, the translator's) | `Terjemahan bahasa Indonesia dari versi~\opchemversion{} edisi bahasa Inggris.` | provisional; OS item 2 |
| Version line of the title page | `versi \opchemversion{}, November 2026` (month from `\opchemdate` through the month table of `strings/common.py`, R26) | provisional |
| Month table | babel's names in `strings/common.py` `MONTHS` (Januari … Desember), confirmed; a date reads 26 November 2026 | approved |

### 1d. HTML interface words (`_UI`, `_B`, `HTML_UI_RE`)

Exact replacement strings; ID-P's suggestions are confirmed except where a change is given.

| English (as written by the build) | Indonesian (the replacement) | Status |
| --- | --- | --- |
| `aria-label="Book contents"`; `<summary>Book contents</summary>` | `aria-label="Daftar isi buku"`; `<summary>Daftar isi buku</summary>` (change: "Isi buku" is "the contents of the book", the text itself) | approved |
| `aria-label="Previous and next (top)"` / `(bottom)` | `aria-label="Sebelumnya dan berikutnya (atas)"` / `(bawah)` | approved |
| `<span class="navword">Up:</span>` | `<span class="navword">Naik:</span>` (as Spanish *Subir*) | provisional [native] |
| `<span class="navword">Previous:</span>`; `Next:` | `Sebelumnya:`; `Berikutnya:` | approved |
| `aria-label="Contents"`; `aria-label="Contents: ` | `aria-label="Daftar Isi"`; `aria-label="Daftar Isi: ` (ID-P's, confirmed) | approved |
| `<summary>Long description and data</summary>`; `<summary>Long description</summary>` | `<summary>Deskripsi lengkap dan data</summary>`; `<summary>Deskripsi lengkap</summary>` | provisional [native] |
| `aria-label="Data plotted in the figure, file ` | `aria-label="Data yang diplot dalam gambar, berkas ` | approved |
| `<caption>Data plotted in the figure (<a href=` | `<caption>Data yang diplot dalam gambar (<a href=` | approved |
| `>download as CSV</a>)</caption>` | `>unduh sebagai CSV</a>)</caption>` | approved |
| `title="Solution of ` | `title="Pembahasan ` (reads "Pembahasan L10.4"; Indonesian puts the item after the word, so the prefix works) | provisional |
| `, wide figure (scrolls sideways on a narrow screen)"` | `, gambar lebar (dapat digeser ke samping pada layar sempit)"` | approved |
| `<h6 class="ltx_title ltx_title_theorem">Try it</h6>` | `…>Coba Sendiri</h6>` (from `NAMES`) | provisional [native] |
| index `see also` / `see` | `lihat juga` / `lihat` (babel, confirmed) | approved |
| opener labels `Why it matters.` `Sections.` `Before you start.` | `Pendahuluan.` (0.3) / `Subbab.` / `Pengetahuan Prasyarat.` (the English period kept, R35; the first comes from `NAMES`) | provisional [native] |
| `keyidea-label">Key idea` | `Gagasan Kunci` | provisional [native] |
| `>Derivation&nbsp;`, `>Example&nbsp;` (box titles) | `>Penurunan&nbsp;`, `>Contoh Soal&nbsp;` | provisional |
| `title="In Derivation `, `title="In Example `, regex `title="In ` (LaTeXML tooltips "In Derivation 10.1 …") | `title="Dalam Penurunan `, `title="Dalam Contoh Soal `, `title="Dalam ` | provisional |
| `title="Derivation `, `title="Example ` | `title="Penurunan `, `title="Contoh Soal ` | provisional |
| regex `aria-label="(Tabel [^"]*?), rows ([^"]*?) to ([^"]*)"` | `aria-label="\1, baris \2 sampai \3"` | approved |
| visually-hidden `Chapter 10: `; `Chapter 10` (page titles, breadcrumbs); `Part II` | `Bab 10: `; `Bab 10`; `Bagian II` (ID-P's regexes, confirmed) | approved |
| `>Back matter<` | `>Bagian Akhir<` | provisional [native] |
| PILOT start-page sentence | the `PILOT_NOTE` above, as a paragraph | provisional; OS item 2 |
| `ENGLISH_LEFT`, `_STRICT` (the checks) | unchanged; once the names above are filled, the strict checks apply to them automatically | – |

Proposed for `book/postprocess_html.py` (ID-P's diff, not applied; outside this pilot's area): `TOCWORD["id"] = "Daftar
Isi"`, `SUBWORD["id"] = "indeks"`. Confirmed.

## 2. `strings/common.py`: labels shared by many sections

Pattern for axis titles: quantity name, comma, symbol/unit, as in English, sentence case (R58a).

| English (as matplotlib receives it) | Indonesian | Status |
| --- | --- | --- |
| Temperature, $T$/K | Temperatur, $T$/K | approved |
| Temperature, $T$/K (logarithmic scale) | Temperatur, $T$/K (skala logaritmik) | provisional |
| Pressure, $p$/bar | Tekanan, $p$/bar | approved |
| Volume, $V$/L | Volume, $V$/L | approved |
| Molar volume, $V_\mathrm{m}$/(L mol$^{-1}$) | Volume molar, $V_\mathrm{m}$/(L mol$^{-1}$) | approved |
| Compression factor, $Z$ | Faktor kompresibilitas, $Z$ | provisional (no term-base row yet; memory) |
| Equilibrium constant, ln $K$ | Tetapan kesetimbangan, ln $K$ | approved |
| Time, $t$/s; Time, $t$/h | Waktu, $t$/s; Waktu, $t$/h | approved |

| CSV head (Unicode) | Indonesian | Status |
| --- | --- | --- |
| Temperature/K | Temperatur/K | approved |
| Pressure/bar | Tekanan/bar | approved |
| Volume/L | Volume/L | approved |
| Time/s; Time/h | Waktu/s; Waktu/h | approved |

Number words (`ID_NUMBERS`, `NUMBER_WORDS`): ID-P's table (*nol* … *dua puluh*, *seratus*) is right (memory, certain).
`auto_value` for date ranges writes *sampai* ("7 sampai 9 November 1773"): confirmed (R22). `OTHER_WORDS` *ya*, *tidak*:
confirmed.

## 3. `strings/ch10_04.py`: Section 10.4

### 3a. Figure texts (`FIG`)

| English | Indonesian | Status |
| --- | --- | --- |
| least-squares line | garis kuadrat terkecil | provisional [native] |
| circles: canister A\nsquares: canister B | lingkaran: tabung gas A\npersegi: tabung gas B | provisional [native] (*tabung gas*) |
| Inverse temperature, #0 K/$T$ | #0 K/$T$ (0.3; was *Kebalikan suhu, #0 K/$T$*: the symbol alone, style_id R58a) | provisional [native] |
| Rate constant,\nln[$k$/(cm$^3$ molecule$^{-1}$ s$^{-1}$)] | Tetapan laju,\nln[$k$/(cm$^3$ molekul$^{-1}$ s$^{-1}$)] | provisional [native] (*tetapan*, *molekul*) |
| Temperature, $T$/K | Temperatur, $T$/K (common.py) | approved |
| measured, #0 K | terukur, #0 K | approved |
| three-parameter\nexpression | persamaan\ntiga parameter (0.3) | provisional [native] |
| Arrhenius line,\nextended | garis Arrhenius,\ndiperpanjang | approved |
| range of\nthe line | rentang\ngaris | provisional |

### 3b. CSV heads (`CSV`)

| English | Indonesian | Status |
| --- | --- | --- |
| Temperature/K | Temperatur/K (common.py) | approved |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], three-parameter expression (#0–#1 K), extended | ln[k/(cm³ molekul⁻¹ s⁻¹)], persamaan tiga parameter (#0–#1 K), diperpanjang (0.3) | provisional [native] |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], Arrhenius line (#0–#1 K), extended | ln[k/(cm³ molekul⁻¹ s⁻¹)], garis Arrhenius (#0–#1 K), diperpanjang | approved |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], measured | ln[k/(cm³ molekul⁻¹ s⁻¹)], terukur | approved |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, lower end of error bar | ln[k/(cm³ molekul⁻¹ s⁻¹)], terukur, ujung bawah batang galat | provisional [native] (*batang galat*) |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, upper end of error bar | ln[k/(cm³ molekul⁻¹ s⁻¹)], terukur, ujung atas batang galat | provisional [native] |
| Local activation energy/(kJ mol⁻¹), three-parameter | Energi aktivasi lokal/(kJ mol⁻¹), persamaan tiga parameter (0.3) | provisional [native] |
| Canister | Tabung gas | provisional [native] |
| k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹), measured | k/(10⁻¹⁴ cm³ molekul⁻¹ s⁻¹), terukur | approved |
| Uncertainty of k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹) | Ketidakpastian k/(10⁻¹⁴ cm³ molekul⁻¹ s⁻¹) | approved |
| ln[k/(cm³ molecule⁻¹ s⁻¹)], least-squares line | ln[k/(cm³ molekul⁻¹ s⁻¹)], garis kuadrat terkecil | provisional [native] |

The comma before a word in these heads is a list comma, never next to a digit, so it cannot be read as a decimal comma.
The "Canister" column's cells (A, B) need no translation.

### 3c. Word values and alt texts (`VALUES`)

| Key | Indonesian | Note | Status |
| --- | --- | --- | --- |
| s104-b-nT ("seven", 10.4 line 74) | tujuh | *tujuh temperatur nominal* (no plural after the numeral, R24) | approved |
| s104-e4-ratio ("four", solutions lines 74–75) | empat | "responds about four times as steeply … about four times the activation energy": write *kemiringannya sekitar empat kali kemiringan tetapan laju ini* and *sekitar empat kali energi aktivasinya* (R46: *n kali B*, never *n kali lebih curam*) | approved |
| s104-fig1-alt | `Plot ln k terhadap 1/T untuk OH + CH4: empat belas titik pengukuran terletak dekat garis lurus; dari kemiringannya diperoleh energi aktivasi.` (0.3) | 141 characters; back-translation: "Plot of ln k against 1/T for OH + CH4: fourteen measurement points lie near a straight line; from its slope the activation energy is obtained." Was *… yang kemiringannya memberikan …* (R39a) | provisional |
| s104-fig2-alt | `Plot ln k terhadap 1/T untuk OH + CH4 dari #0 sampai #1 K: kurva yang direkomendasikan melengkung ke atas, jauh di atas perpanjangan garis lurus.` (0.3) | 148 characters filled (#0 = 200, #1 = 1234; under the 150 limit, above the 145 target); back-translation: "… from #0 to #1 K: the recommended curve bends upward, far above the extension of the straight line." Was *kurva hasil evaluasi melengkung naik* | provisional |
| s104-fig3-alt | `Profil energi skematis: energi meningkat dari reaktan melewati penghalang, kemudian turun ke produk yang letaknya lebih tinggi daripada reaktan.` (0.3) | 144 characters; back-translation: "Schematic energy profile: the energy rises from the reactants over the barrier, then falls to products that lie higher than the reactants." *meningkat*, *kemudian* for *naik*, *lalu* (R39a item 6) | provisional |

### 3d. Long descriptions (proposals; each placeholder once, checked by the decider's script: 0 typed data digits, every placeholder used once; the runner checks again; the 4 of CH4 is a formula digit, R1a)

**s104-fig1-long** (#0–#13):

> Sumbu horizontal adalah #0 kelvin dibagi T, dari #1 sampai #2; skala di bagian atas menunjukkan temperaturnya, dari #3
> sampai #4 kelvin. Sumbu vertikal adalah logaritma alami tetapan laju k reaksi OH + CH4 dalam sentimeter kubik per
> molekul per detik, dari #5 sampai #6. Empat belas titik hasil pengukuran, tujuh dengan metana dari tabung gas A
> (lingkaran kosong besar) dan tujuh dari tabung gas B (persegi kosong kecil), terletak pada tujuh temperatur nominal antara
> #7 dan #8 kelvin, masing-masing dengan batang galat vertikal yang pendek. Titik-titik itu mengikuti garis lurus
> kuadrat terkecil yang naik dari #9 pada titik terdingin (kanan) ke #10 pada titik terpanas (kiri), dengan
> kemiringan #11 per satuan sumbu, yaitu #12 kelvin. Titik-titik tersebar di sekitar garis kira-kira #13 persen
> dalam k.

0.3: *kebalikan suhu* dropped (the axis is named by what it is, #0 kelvin divided by T); *titik hasil pengukuran*
for *titik terukur* in prose; *dengan kemiringan* for *kemiringannya* (R39a). Every placeholder still once.

**s104-fig2-long** (#0–#21):

> Sumbu horizontal adalah #0 kelvin dibagi T, dari #1 sampai #2; skala di bagian atas menandai #3, #4, #5, dan #6
> kelvin. Sumbu vertikal adalah logaritma alami tetapan laju k reaksi OH + CH4 dalam sentimeter kubik per molekul per
> detik, dari #7 sampai #8. Sebuah pita berarsir menandai #9 sampai #10 kelvin, rentang berlakunya persamaan Arrhenius
> yang direkomendasikan. Garis lurusnya (putus-putus) berjalan dari #11 pada #12 kelvin ke #13 pada #14 kelvin.
> Persamaan tiga parameter (kurva utuh), yang dicocokkan dengan data pengukuran antara #15 dan #16 kelvin dan
> digambar melampaui rentang itu, mengikuti garis di dalam pita dan melengkung di atas garis pada temperatur yang lebih
> tinggi, dan mencapai #17 pada #18 kelvin. Satu titik hasil pengukuran pada #19 kelvin (persegi kosong, dengan batang
> galat) terletak pada #20, pada kurva itu, dengan k sekitar #21 kali nilai k menurut garis.

0.3: *kebalikan suhu* dropped; *persamaan Arrhenius yang direkomendasikan* for *ekspresi Arrhenius hasil evaluasi*;
*persamaan tiga parameter* for *ekspresi tiga parameter* (this English sentence does not say "evaluated", so neither
does the Indonesian); *data pengukuran*, *titik hasil pengukuran* in prose. Every placeholder still once.

Notes: the top-scale values #3–#6 are integers, so commas between them cannot be read as decimal commas (R27). The
English ends "about #21 times above the line"; on a logarithmic axis that is a ratio of k values, which the Indonesian
states (as the Spanish and Chinese did); "source wording?" listed in `checks/questions_id.md` Part C. "on the curve" is
*pada kurva*, never *di atas kurva* (trap 13).

**s104-fig3-long** (no numbers):

> Energi digambarkan ke atas terhadap jalannya reaksi, tanpa skala. Garis datar di kiri menandai reaktan. Kurva naik
> tajam ke satu maksimum yang mulus, berlabel puncak penghalang, kemudian turun ke garis datar di kanan, yaitu produk,
> yang letaknya sedikit lebih tinggi daripada setengah tinggi gambar. Panah berkepala dua di kiri membentang dari garis
> reaktan ke puncak, yaitu energi aktivasi reaksi maju. Panah kedua di kanan membentang dari garis produk ke puncak,
> yaitu energi aktivasi reaksi balik. Panah ketiga di paling kanan membentang dari garis reaktan, yang diperpanjang
> sebagai garis titik-titik, ke garis produk dan berlabel selisih kedua energi aktivasi.

The level of a line in an energy profile is *garis reaktan*, *garis produk*, never *tingkat energi* (trap 12). "a
little more than halfway up" is stated as "a little higher than half the height of the figure", which keeps the
comparison and its direction.

### 3e. TikZ labels (`TIKZ["ch10_04_profile"]`)

| English | Indonesian | Status |
| --- | --- | --- |
| {Energy} | {Energi} | approved |
| {Progress of the reaction} | {Jalannya reaksi} | provisional [native] (trap 1) |
| {reactants} | {reaktan} | approved |
| {products} | {produk} | approved |
| {top of the barrier} | {puncak penghalang} | provisional [native] |
| {$E_\mathrm{a,f}$}, {$E_\mathrm{a,r}$}, {$E_\mathrm{a,f}-E_\mathrm{a,r}$} | unchanged (R50: f and r stay); identity entries, or listed in `TIKZ_KEEP` | approved |

## 4. The constants page (`frontmatter/strings_front.py`)

`CONSTANTS_PHRASES`, applied in order to every line (the TeX around the words kept exactly; no digit added or removed):

| English substring | Indonesian | Status |
| --- | --- | --- |
| `Physical constants` | `Tetapan Fisika` | provisional [native] (trap 2) |
| `{\raggedright Each row reads as an equation: ` | `{\raggedright Setiap baris dibaca sebagai persamaan: ` | provisional |
| `$ means $` | `$ berarti $` | approved |
| `The relative uncertainty is the estimated uncertainty divided by the value of the constant, using values recommended by CODATA.` | `Ketidakpastian relatif adalah ketidakpastian yang ditaksir dibagi dengan nilai tetapan itu; nilai-nilainya adalah nilai yang direkomendasikan CODATA.` | provisional |
| `\subsection*{Constants}` | `\subsection*{Tetapan}` | approved |
| `\subsection*{Combinations at ` | `\subsection*{Kombinasi pada ` | approved |
| `\subsection*{Conversions}` | `\subsection*{Konversi}` | approved |
| `Constant & Quantity/unit & {CODATA 2022 value} & Relative uncertainty & {In this book}\\` | `Tetapan & Besaran/satuan & {Nilai CODATA 2022} & Ketidakpastian relatif & {Dalam buku ini}\\` | approved |
| `Combination & Quantity/unit & {Full value} & Relative uncertainty & {In this book}\\` | `Kombinasi & Besaran/satuan & {Nilai lengkap} & Ketidakpastian relatif & {Dalam buku ini}\\` | approved |
| `Conversion & Quantity/unit & {Full value} & Relative uncertainty & {In this book}\\` | `Konversi & Besaran/satuan & {Nilai lengkap} & Ketidakpastian relatif & {Dalam buku ini}\\` | approved |
| `{\tablenote{The text uses the values in the last column and carries more digits only inside a` | `{\tablenote{Teks memakai nilai pada kolom terakhir dan menyertakan lebih banyak digit hanya di dalam` | provisional |
| `calculation that needs them. An exact value has no uncertainty; an ellipsis means that its` | `perhitungan yang memerlukannya. Nilai eksak tidak memiliki ketidakpastian; elipsis menandakan bahwa` | provisional |
| `digits continue.}\par}` | `digitnya berlanjut.}\par}` | provisional |

`CONSTANTS_HEADS = ("Tetapan", "Kombinasi", "Konversi")`; `CONSTANTS_EXACT = "eksak"` (approved).

`CONSTANT_NAMES` (sentence case, R36; the term base §D rows; math kept):

| English | Indonesian |
| --- | --- |
| Cesium-133 hyperfine frequency | Frekuensi transisi hiperhalus sesium-133 |
| Speed of light in vacuum | Laju cahaya dalam vakum |
| Planck constant | Tetapan Planck |
| Elementary charge | Muatan elementer |
| Boltzmann constant | Tetapan Boltzmann |
| Avogadro constant | Tetapan Avogadro |
| Luminous efficacy | Efikasi cahaya |
| Reduced Planck constant | Tetapan Planck tereduksi |
| Gas constant | Tetapan gas |
| Faraday constant | Tetapan Faraday |
| Electron mass | Massa elektron |
| Proton mass | Massa proton |
| Atomic mass constant | Tetapan massa atom |
| Vacuum permittivity | Permitivitas vakum |
| Bohr radius | Jari-jari Bohr |
| Hartree energy | Energi Hartree |
| Rydberg constant | Tetapan Rydberg |
| Fine-structure constant | Tetapan struktur halus |
| Bohr magneton | Magneton Bohr |
| Electron $g$-factor | Faktor-$g$ elektron |
| Molar thermal energy | Energi termal molar |
| Thermal energy per molecule | Energi termal per molekul |
| The same in electron volts | Sama, dalam elektronvolt |
| Thermal voltage | Tegangan termal |
| Energy per tenfold change in $K$ | Energi per perubahan $K$ dengan faktor sepuluh (0.2; *kali lipat* avoided, R46; provisional [native]) |
| Thermal energy as a wavenumber | Energi termal sebagai bilangan gelombang |
| Ideal-gas molar volume, $p^\circ=\SI{1}{\bar}$ | Volume molar gas ideal, $p^\circ=\SI{1}{\bar}$ |
| Electron volt as a molar energy | Elektronvolt sebagai energi molar |
| Molar energy per wavenumber | Energi molar per bilangan gelombang |
| Photon energy times wavelength | Energi foton kali panjang gelombang |
| Second radiation constant | Tetapan radiasi kedua |
| Hartree energy in electron volts | Energi Hartree dalam elektronvolt |
| Hartree energy as a molar energy | Energi Hartree sebagai energi molar |
| Standard atmosphere | Atmosfer standar |

Status: as the term base §D rows. The generator's digit check passes: no name contains a digit except "sesium-133" and
`\SI{1}{\bar}`, both copied from the English.

## 5. Phrase kit for alt texts and long descriptions (R46, R58)

| English | Indonesian |
| --- | --- |
| The horizontal axis is …; the vertical axis is … | Sumbu horizontal adalah …; sumbu vertikal adalah … |
| from a to b (one quantity) | dari a sampai b; antara a dan b |
| a scale along the top gives / marks | skala di bagian atas memberikan / menandai |
| #0 kelvin divided by T | #0 kelvin dibagi T |
| the natural logarithm of … in cubic centimeters per molecule per second | logaritma alami … dalam sentimeter kubik per molekul per detik |
| large open circles; small open squares; open square | lingkaran kosong besar; persegi kosong kecil; persegi kosong |
| error bar; with an error bar | batang galat; dengan batang galat |
| solid curve; dashed line; dotted line; shaded band | kurva utuh; garis putus-putus; garis titik-titik; pita berarsir |
| two-headed arrow | panah berkepala dua |
| rises from y₁ at the coldest point to y₂ at the warmest | naik dari y₁ pada titik terdingin ke y₂ pada titik terpanas |
| runs from y₁ at T₁ kelvin to y₂ at T₂ kelvin | berjalan dari y₁ pada T₁ kelvin ke y₂ pada T₂ kelvin |
| reaching y at T kelvin | dan mencapai y pada T kelvin |
| per unit of the axis | per satuan sumbu |
| scatter about the line by about x percent | tersebar di sekitar garis kira-kira x persen |
| on the curve; above the line | pada kurva; di atas garis |
| labeled … | berlabel … |
| schematic, no scale | skematis, tanpa skala |
