# Indonesian pilot: language and typesetting norms (research_norms.md)

Research agent ID-N (norms; Opus 5.5, high effort), 2026-11-26. Briefs: `translations/pilots/BRIEF.md`,
`translations/es/termwork/BRIEF.md`. Model: `translations/es/termwork/research_norms.md`. About 60 web requests,
plus local checks of the installed MiKTeX (babel, babel-indonesian, hyphenation, siunitx, LaTeXML bindings, Windows
voices) and one small LuaLaTeX test build (scratchpad only; nothing written outside this folder).

**How to read the evidence.** "Opened" means I fetched the page or PDF and read it; for PDFs the text was extracted with
`pdftotext` and counted by `grep` (counts are approximate: OCR-free PDFs, but layout breaks some phrases). "Search
summary" means only the search tool's summary of top hits, which is weaker (0–1 hits there is weak evidence of
absence). "From memory, not verified" is labeled as such. Sites that refused automated fetches: every BSN host
(bsn.go.id, js.bsn.go.id: connection refused), peraturan.go.id (connection refused), repository.unmul.ac.id (HTTP 468),
core.ac.uk (403), static.buku.kemdikbud.go.id (DNS failure), unppress.unp.ac.id (500). **KBBI daring** answered three
lookups and then showed its anonymous daily limit ("Pencarian Anda telah mencapai batas maksimum dalam sehari"); the
term collectors will hit the same wall (see Blockers).

**Corpus opened and counted** (cited below by the short name in brackets):

| Short name | Source | What it is |
| --- | --- | --- |
| [EYD] | ejaan.kemendikdasmen.go.id, pages *tanda koma*, *tanda titik*, *angka dan bilangan*, *huruf miring*, *huruf tebal*, *huruf kapital*, *tanda petik*, *tanda petik tunggal*, *pemenggalan kata*, *unsur serapan* | Official spelling rules, EYD edition V (Badan Bahasa decree 0424/I/BS.00.01/2022) |
| [PUPI] | id.wikisource.org/wiki/Pedoman_Umum_Pembentukan_Istilah | *Pedoman Umum Pembentukan Istilah*, 3rd ed. (decree 146/U/2004; Pusat Bahasa 2007 printing) |
| [MS] | download.microsoft.com, *Indonesian Localization Style Guide* (47 pp.) | Microsoft's style guide for Indonesian |
| [UT] | pustaka.ut.ac.id, PEKI4310 *Kimia Fisika 2*, course overview and Module 1 (11,800 words) | Universitas Terbuka (open university) physical chemistry module for chemistry-teacher students |
| [UNNES] | zenodo.org/records/3988760, *Kimia Analitik Dasar* (M. Alauhdin, UNNES; CC BY-SA 4.0; 38,300 words) | Open university textbook (analytical, not physical, chemistry) |
| [UI-OCW] | ocw.ui.ac.id resource 8494, *Bab I Kinetika Kimia* (4,300 words) | Universitas Indonesia open course notes, chemical kinetics |
| [ITB-K] | cdn-edunex.itb.ac.id, General Chemistry IIA, *Kinetika Kimia* slides (2,300 words) | ITB first-year kinetics slides (part Indonesian, part English textbook pages) |
| [UI-K] | aset.sci.ui.ac.id, *Kurikulum Prodi S1 Kimia 2024* (40,700 words) | UI chemistry curriculum |
| [ITB-C] | chem.itb.ac.id, *Kurikulum S1 Kimia ITB* (2021 upload) | ITB chemistry curriculum |
| [ITS-C] | its.ac.id/kimia, *Dokumen Kurikulum Kimia S1* (2023; 61,400 words) | ITS chemistry curriculum |
| [UGM-C] | chemistry.ugm.ac.id, *Rencana dan Pelaksanaan Kurikulum*; *struktur organisasi departemen* (2019) | UGM curriculum and department structure |
| [IPB-S] | chem.ipb.ac.id, syllabus KIM1241 Thermodynamics (2020) | IPB syllabus (English, with Indonesian field names) |

---

## 1. Standards

### 1a. Spelling: EYD edition V (2022)

- **Status.** EYD V replaced PUEBI (2015). The site calls itself the "pedoman resmi yang dapat dipergunakan oleh instansi
  pemerintah dan swasta" ([EYD] home, opened; the decree number is on the Wikisource copy, opened). The current
  address is ejaan.kemendikdasmen.go.id (the older ejaan.kemdikbud.go.id is named in search summaries).
- **KBBI daring** (kbbi.kemendikdasmen.go.id) is the official dictionary. Opened: *kimia fisika* has an entry
  ("cabang kimia tentang aspek teori dari kimia berdasarkan partikel materi…"); *kimia fisik*: "Entri tidak
  ditemukan." Further lookups were blocked by the anonymous daily limit (above).

### 1b. Decimal marker and digit grouping

| Source | Rule (quotation ≤ 15 words, or paraphrase) | Strength |
| --- | --- | --- |
| [EYD] *tanda koma* rule 12 | "Tanda koma digunakan sebelum angka desimal atau di antara rupiah dan sen"; examples "12,5 m", "27,3 kg" | official, opened |
| [EYD] *tanda titik* rule 8 | "Tanda titik digunakan untuk memisahkan bilangan ribuan atau kelipatannya yang menunjukkan jumlah"; "13.000 pulau", "7.000.000 orang" | official, opened |
| [EYD] *tanda titik* rule 9 | no point in numbers that are not amounts: years (1998), page numbers (1553), account and ID numbers | official, opened |
| [EYD] *angka dan bilangan* rule 3 | examples "0,5 sentimeter", "Rp5.000,00", "US$3,50" | official, opened |
| [PUPI] III.14 | the SI allows comma or point; "beberapa negeri, termasuk Belanda dan Indonesia, masih menggunakan tanda koma desimal"; decimals always start with a digit ("0,52" not ",52"); in tables, digits in groups of three "dipisahkan oleh spasi" ("3 105 724", not "3,105,724" or "3.105.724"); the author should state which marker the text follows | official (term-formation guide), opened |
| [MS] | "In Indonesian a comma is used" (decimal); thousands "In Indonesian a period is used" ("1.526", "$1.526,75") | industry style guide, opened |
| babel `babel-id.ini` (local MiKTeX file, opened) | `decimal = ,`, `group = .`, `minimumGroupingDigits = 1` (from CLDR) | local, opened |
| SNI / BSN | SNI 19-2746 (*Satuan Sistem Internasional*) and the BSN guide to writing SNI (Perka BSN 4/2016) exist (search summaries); their text could not be opened (every BSN and peraturan.go.id host refused the connection). PP 10/1987 makes the SI the legal unit system (search summary). | **not verified** |

**What teaching materials print** (opened, counted; "comma" = digit,digit tokens; points in these files are mostly
section and equation numbers such as 1.3):

| Source | Decimal marker | Example | Thousands |
| --- | --- | --- | --- |
| [UT] physical chemistry module | comma (216 tokens) | "0,01 M", "36,5 gram", "0,125mol" | — |
| [UNNES] open textbook | comma (809 tokens) | | point, "1.000", "50.000" |
| [UI-OCW] kinetics notes | comma (106 tokens) | "0,54 M", "1,00 mol" | — |
| [ITB-K] kinetics slides | comma in the Indonesian slides ("8,314", "2,86 kali"); point in the English textbook pages pasted in ("38.5 s", "0.0010 M") | | |
| id.wikipedia "Konstanta gas" (opened) | point ("8.314472"; a table taken over from English) | | |
| id.wikipedia full-text search (API, opened) | "8,314": 4 hits (2 of them the gas constant, "Gas", "Titik didih"); "8.314": 16 hits, of which most are **thousands** ("2.534 m (8.314 kaki)", election vote counts) or coordinates; 2 are the gas constant | | |

The decisive observation: in Indonesian the **point is the thousands separator** (EYD rule 8, the official examples,
[MS], [UNNES], Wikipedia's own "8.314 kaki" = 8314 feet). A decimal-point edition would print "8.314 J K⁻¹ mol⁻¹",
which an Indonesian reader trained on EYD reads as eight thousand three hundred fourteen. Spanish could choose the
point because the RAE recommends it; Indonesian has no such authority, and every Indonesian-language teaching source I
opened prints the comma. The only points come from English material pasted in unchanged.

**Options**

- A. **Decimal comma** (EYD, PUPI, [MS], babel, all four Indonesian teaching sources). Digit groups from five digits
  with a thin no-break space (12 400), as in the SI, PUPI III.14 (for tables) and the German and Spanish editions.
- A′. Decimal comma with **point** groups (12.400), as EYD rule 8 and [MS] prescribe for amounts in general prose.
  Contradicts the SI and PUPI III.14 for tables; in a science book also risks confusion with the English figures.
- B. Decimal point (identical to the English numbers; no conversion bugs). Evidence against it is strong: it collides
  with the thousands point that every Indonesian reader knows.

In every option: four-digit numbers ungrouped (1721), years and page numbers never grouped (EYD rule 9); section,
figure and equation numbers keep the point (10.4: EYD's own examples "Tabel 1.1", "1.1 Latar Belakang").

**Recommendation: A** (comma, thin-space groups from five digits), with one sentence in the front matter saying so
(PUPI III.14 asks the author to state the convention). Evidence strength: **strong** for the norm (two official Badan
Bahasa documents opened, one industry guide, babel/CLDR) and **medium–strong** for practice (four teaching sources,
all comma). Not a technical blocker: the Spanish comma build (`translations/es/`, `-Comma`, gated as es-coma) and the
German build already do this, and the Indonesian pipeline's `strings_id.py` already defaults to `comma`.

### 1c. Percent, units, symbols, spacing

- **Percent.** [EYD] *angka dan bilangan* rule 3 examples: "5%" (no space) and "7 persen". [PUPI] has none. Practice
  (opened, counted): closed "n%" against spaced "n %": [UI-K] 73 : 0, [ITS-C] 101 : 16, [UT] 45 : 6 (the spaced ones in
  exercises, "36,0 % massa"), [UNNES] about 30 : 2. The SI (BIPM brochure) asks for a space (from memory, not
  verified here). Options: "5%" (EYD, practice; same as English) or "5 %" (SI, Spanish edition). **Recommend 5%**, as
  EYD; evidence **strong**.
- **Number and unit.** EYD examples "0,5 sentimeter", "10 liter" (unit names); [PUPI] III.11 prints "293 K" but also
  "5A", "6N" (no space; old examples); [MS] "Do not use a space for this purpose as a space separates the numeral from
  the abbreviation" (i.e. a space between number and unit symbol: "5,25 cm"); [UT] "0,5 L" but also "0,125mol".
  **Recommend the SI space with a no-break space** (12,5 kJ mol⁻¹), as in English. Evidence medium.
- **Unit symbols** upright, no period, symbols from personal names capitalized ([PUPI] III.9, III.11: "Lambang huruf
  tidak diikuti tanda titik"). **Unit names from persons lowercase** ([EYD] *huruf kapital* rule 3: "5 ampere",
  "15 watt", "mesin diesel"), but laws named after persons keep the capital ([EYD] rule 4: "hukum Archimedes",
  "teori Darwin"). So *persamaan Arrhenius*, *hukum Raoult*, but *joule*, *kelvin*. Unit names in words in Indonesian
  are the SI names, sometimes adapted (*sentimeter*, *liter*, *kilogram* in EYD examples); *joule*, *kelvin*, *pascal*
  stay (from memory, not verified; the term collectors should count *joule* vs *jul*).
- **Quantity symbols** in italics: no Indonesian rule found ([PUPI] has none); follows ISO 80000 / IUPAC as in English.
- **Multiplication sign, ×10ⁿ**: no rule found; the sources use "1,24 × 10⁶" style (UT has "1,24 106" after
  extraction). Follow English.

### 1d. Foreign words and term formation

- [EYD] *huruf miring* rule 3: "Huruf miring digunakan untuk menuliskan kata atau ungkapan dalam bahasa daerah atau
  bahasa asing"; example "*Weltanschauung* bermakna 'pandangan dunia'". Exception: names of people, institutions and
  brands are not italicized.
- [PUPI] II.4.2.1 item 4: unadapted foreign terms are printed in italics (*in vitro*, *status quo*); words already
  common in the general vocabulary upright (*golf*, *internet*, *sonar*).
- [PUPI] II.4: foreign terms are matched "lewat penerjemahan, penyerapan, atau gabungan penerjemahan dan penyerapan";
  the main reference is the international English term. [EYD] *unsur serapan*: absorbed words are adapted only as far
  as needed for the Indonesian form to stay comparable with the source.
- [PUPI] IV.1.1: the everyday words *tenaga* and *daya* were narrowed to translate *energy* and *power*. In chemistry
  teaching, *energi* is what the sources write (*energi aktivasi* in [UI-OCW] 9, [ITB-K] 8; *energi pengaktifan* only
  in [ITB-K] 4); a term-collector question.
- Practice, checked by font (PyMuPDF span flags, opened PDFs): English terms in parentheses are **italic** in [UNNES]
  ("(*sensitivity*)", "(*reproducibility*)", "(*true value*)", "(*aqueous*)") and [UT] ("(*solute*)", "(*solvent*)"),
  while an absorbed word in running text is upright ([UNNES] "buffer": 34 upright, 1 italic in parentheses).
- **Meaning or translation in single quotes**: [EYD] *tanda petik tunggal* rule 2, "mengapit makna, padanan, atau
  penjelasan kata"; examples "lockdown: 'karantina wilayah'", "retina: 'dinding mata sebelah dalam'".

### 1e. Hyphenation (line breaks)

[EYD] *pemenggalan kata*: split between vowels (*bu-ah*), before a single consonant (*ba-pak*), between two consonants
(*ban-tu*); *ng, ny, kh, sy* are not split; affixed words split between base and affix (*ber-jalan*, *makan-an*); no
split that leaves one letter at the start or end of a line ("Pemenggalan kata yang menyebabkan munculnya satu huruf di
awal atau akhir baris tidak dilakukan"); abbreviations never split. babel's Indonesian minimums are 2/2
(`babel-id.ini` and `indonesian.ldf`, opened), which matches the one-letter rule. The pipeline agent's probe
(`translations/id/hyphenation_id.tex`, read only) found systematic faults of the 1997 patterns (-kan split as k-an;
ng pulled into the next syllable) and adds corrective patterns; that is its area, not mine.

## 2. How Indonesian universities write physical chemistry

### 2a. The field's name: *Kimia Fisik* or *Kimia Fisika*

| Institution or source | Form | Evidence |
| --- | --- | --- |
| UI (Depok) | **Kimia Fisik**: "Praktikum Kimia Fisik", "Kimia Fisik Terapan", "KSK Fisik I"; counts *kimia fisik* 34, *kimia fisika* 5 (the latter mostly "besaran kimia fisika") | [UI-K], opened |
| ITB (Bandung) | **Kimia Fisik**: research group *Kimia Fisik dan Anorganik* (search summary of chem.itb.ac.id staff pages; the page itself timed out); curriculum lists the elective field "Fisik"; courses *Energetika Kimia* (KI2241), *Kimia Kuantum*, *Termodinamika Statistik*, *Dinamika Kimia Lanjut* | [ITB-C], opened; group name search summary |
| ITS (Surabaya) | **Kimia Fisik**: 15 : 0; course "SK234755 Kimia Fisik"; prerequisites *Termodinamika Kimia*, *Dinamika Kimia* | [ITS-C], opened |
| IPB (Bogor) | **Kimia Fisik**: "Divisi/Bidang Ilmu: Kimia Fisik/Termodinamika" (syllabus otherwise in English) | [IPB-S], opened |
| UGM (Yogyakarta) | **both**: courses "Praktikum Kimia Fisik I/II" (4 : 0), but the lab is "LABORATORIUM KIMIA FISIKA"; courses *Termodinamika Kimia*, *Kimia Kuantum*, *Spektroskopi & Termodinamika Statistik* | [UGM-C], opened |
| Universitas Terbuka | **Kimia Fisika** 1, 2, 3 (33 : 0 in Module 1) | [UT], opened |
| Unesa, Tadulako | Kimia Fisika (course titles) | search summary |
| UIN Ar-Raniry, Mataram, UNJ | Kimia Fisik (I, II; Praktikum) | search summary |
| KBBI daring | only *kimia fisika* | opened |
| id.wikipedia | article title **"Kimia fisik"**; "Kimia fisika" is a redirect to it (API, opened); full-text hits 189 ("kimia fisik") vs 217 ("kimia fisika", inflated by lists like "kimia, fisika, biologi", since the search ignores commas) | opened |
| Commercial translations (named only) | Atkins, *Kimia Fisika* (Erlangga, 1994); Alberty, *Kimia Fisik* (Erlangga, 1992): both in the [IPB-S] reading list; Dogra & Dogra, *Kimia Fisik dan Soal-soal* (UI Press) or *Kimia Fisika dan Soal-soal* (search summary of a Pakuan RPS, form uncertain) | opened (IPB), search summary |

Grammar (from memory, not verified): *fisik* is the adjective "physical", *fisika* the noun "physics"; *kimia fisik*
reads as "physical chemistry", *kimia fisika* as "chemistry of physics". KBBI lists only the second.

**Options**: *Kimia Fisik* (the five large research universities' course and group names, Wikipedia's title) or
*Kimia Fisika* (KBBI, Universitas Terbuka, the Indonesian Atkins). **Recommend *Kimia Fisik*** as the title, with
"kimia fisika" named once in the preface; mark for the native reader. Strength: **medium–strong** (institutions
counted, not occurrences; UGM split).

### 2b. Register

**Running text.** Counts of *kita* (inclusive "we": authors with readers), *Anda* (formal "you") and *kamu* (informal
"you"):

| Source | kita | Anda | kamu | Notes |
| --- | --- | --- | --- | --- |
| [UT] module | 14 | 49 | 0 | "Sekarang kita akan bandingkan…"; *Anda* in study instructions ("Cocokkanlah jawaban Anda…") |
| [UNNES] textbook | 7 | 0 | 0 | mostly impersonal passive |
| [UI-OCW] notes | 0 | 0 | 0 | impersonal, note style |
| [ITB-K] slides | 0 | 0 | 0 | |
| id.wikipedia (Persamaan Arrhenius, Energi aktivasi) | 0 | 0 | 0 | impersonal passive ("dinyatakan", "didefinisikan") |
| [MS] | | Anda throughout | | "(+) Bukumu/Buku Anda" lists both; examples use Anda |
| W3C WAI tips, Indonesian translation (w3.org/WAI/tips/writing/id, opened) | | | | imperatives "Tulis…", "Gunakan…", "Sediakan…" |

Pattern: Indonesian academic prose leans on the impersonal *di-* passive; where the author reasons with the reader,
*kita* is used ([UT], [UNNES]); the reader is addressed as *Anda*, never *kamu* in university material (*kamu* is the
school-book register, from memory, not verified). A trap for translators (from memory; standard grammar): English
"we" in the book includes the reader, so it is **kita**, never *kami* (exclusive "we" = the authors without the reader).

**Exercises.** Imperatives, bare or with the polite particle *-lah*: "Tentukan" ([UT] 10, [ITB-K] 8, [UI-OCW] 2),
"Hitunglah" ([UNNES] 24, [UT] 3), "Jelaskan" ([UT] 4, [UNNES] 4), "Tuliskan", "Bandingkan"; instructions
"kerjakanlah latihan berikut!" ([UT]). *-lah* is written joined to the word ([EYD] *partikel*, from the site's
structure; page not opened).

**Options and recommendation**: running text **kita** for shared reasoning and the *di-* passive elsewhere (as the
English "we" and the German/Spanish choices); exercises in the **imperative** (bare form "Hitung", "Tentukan",
"Jelaskan"; *-lah* acceptable, one form chosen for consistency); "Your turn" and "Try it" address the reader as
**Anda**. Never *kamu*, never *kami* for the book's "we". Strength: **medium** (five sources; register is what the
native reader will judge first).

### 2c. Names of parts, cross-references, features

| Item | Forms seen | Evidence |
| --- | --- | --- |
| Chapter | **Bab** ("BAB I KINETIKA KIMIA" [UI-OCW]; "BAB I. PENGANTAR…" [UNNES]; EYD bold rule example "BAB I PENDAHULUAN"; babel `\chaptername` Bab). Roman numerals are traditional for *Bab*; EYD *angka* rule 7 example "Bab II, Pasal 3, halaman 13" | opened |
| Section | **Subbab** ([EYD] *huruf tebal* rule 2: "bab atau subbab", example "1.1 Latar Belakang dan Masalah"); *Bagian* is babel's `\partname` (Part), so "Bagian 10.4" would collide with Part. No textbook use of "Subbab 10.4" as a cross-reference was found (one search; weak) | opened (EYD), search |
| Part | **Bagian** (babel) | opened |
| Figure | **Gambar 1.1** ([UT], [UNNES], [UI-OCW]; EYD example "Gambar 3 Alat Ucap Manusia"); capitalized mid-sentence: "pada Gambar 2.1" — [UNNES] 5 : 0, [UT] 7 : 0, [UI-OCW] 3 : 2 | opened |
| Table | **Tabel 5.1**, capitalized mid-sentence ("dapat dilihat pada Tabel 5.1": [UNNES] 6 : 0) | opened |
| Equation | **Persamaan (1.3)** with parentheses ([UT]: "Persamaan (1.3)" 16 incl. sentence starts, "persamaan (1.7)" 9 mid-sentence; mixed case) | opened |
| Caption punctuation | [EYD] *tanda titik* rule 6: no period after the last digit of a caption number ("Tabel 1.1 Kondisi…"); the sources do print "Gambar 1.1." with a period ([UNNES], [UI-OCW]) | opened |
| Worked example | **Contoh Soal 1.1.** ([UT] 11, [UNNES] 14), **Contoh 1.** ([UI-OCW] 9) | opened |
| Solution step | **Penyelesaian:** ([UT] 14); **Jawab:** ([UNNES] 13, [ITB-K] 9); *Pembahasan* ([UNNES] 5) | opened |
| Practice | **Latihan** ([UT] "LATIHAN"; [UNNES] "Latihan Soal", "Soal Latihan"; [ITB-K] "Latihan soal") | opened |
| Self-test, key | *Tes Formatif*, *Kunci Jawaban*, *Petunjuk Jawaban Latihan* ([UT]) | opened |
| Summary | **Rangkuman** ([UNNES] 20, [UT] 3); *Ringkasan* 1 ([UNNES]); babel uses *Ringkasan* for "Abstract" | opened |
| Note | *Catatan* ([UNNES] 11) | opened |
| Preface | *PRAKATA* ([UNNES]); babel's `\prefacename` is *Pendahuluan*, which is "introduction"; *Kata Pengantar* is the other usual form (from memory) | opened (UNNES, babel) |
| Contents, Index, References | *DAFTAR ISI*, *INDEKS*, *Daftar Pustaka* ([UNNES]; babel *Daftar Isi*, *Indeks*) | opened |

**English kept in parentheses.** Frequent: in the first 40 parenthesized lowercase phrases of [UNNES], 19 are English
terms (sensitivity, precision, repeatability, reproducibility, true value, trace analysis, solvent, solute, aqueous,
reversible…), all italic; [UT] "(solute)", "(solvent)". [ITB-K] pastes whole English textbook slides; [IPB-S] is in
English; ITS publishes "Bilingual" RPS (search summary). So students meet the English term constantly, and giving it
once in parentheses and italics at the definition is normal Indonesian practice (as the German and Spanish editions
do, R59b there).

## 3. Typography

- **Quotation marks.** [EYD] *tanda petik*: double quotes for direct quotations, titles of articles and chapters, and
  little-known scientific terms or words with a special meaning ("Peladen" komputer…); [EYD] *tanda petik tunggal*:
  single quotes for a quotation inside a quotation and for a meaning or gloss. [MS]: "...", and inside a quotation
  '...'. babel `babel-id.ini`: `delimiters.quotes = “”‘’`. The EYD web pages use straight quotes; typeset text should
  use “ ” and ‘ ’. Punctuation placement: inside the closing mark when the quotation ends the sentence, outside for
  titles and terms (inferred from EYD examples). **Recommend “…” with ‘…’ inside**, glosses in ‘…’. Strength: strong.
- **Capitalization of titles.** [EYD] *huruf kapital* rule 21: in titles of books, articles and papers, every word is
  capitalized "kecuali kata tugas yang tidak terletak pada posisi awal" ("Dari Ave Maria ke Jalan Lain ke Roma"). EYD's
  own caption and heading examples are in this title case ("Tabel 5 Sikap Bahasa Generasi Muda Berdasarkan
  Pendidikan", "1.1 Latar Belakang dan Masalah"); [UT] module titles likewise ("Hantaran Listrik dalam Larutan").
  Against it: id.wikipedia headings are sentence case ("Kimiawan fisika terkemuka"; a Wikipedia convention), and the
  W3C WAI Indonesian translation uses sentence case for most headings. [MS] warns against over-capitalization in UI
  strings. **Recommend EYD title case for chapter, section and box titles** (function words *dan, di, ke, dari, yang,
  untuk, dalam, pada* lowercase unless first) and sentence case for captions that are sentences and for interface
  strings. Strength: medium–strong (official rule for titles; headings in prose documents follow it in EYD's own
  examples).
- **Emphasis.** [EYD] *huruf miring* rule 2: italics "untuk menegaskan atau mengkhususkan huruf, bagian kata, kata, atau
  kelompok kata"; [EYD] *huruf tebal*: bold to emphasize something already italic, and for chapter and section
  headings. So emphasis is italic, as in English; defined terms (`\term`) may stay bold as a book convention.
- **Names of laws, equations**: lowercase common noun, capitalized name: *hukum Archimedes*, *teori Darwin* ([EYD]
  rule 4) → *persamaan Arrhenius*, *plot Arrhenius* (the noun for "plot" is a term question).
- **Dates.** Day month year, months capitalized ([EYD] rule 13; babel `\today` gives "26 November 2026").
- **Serial comma.** Indonesian uses a comma before *dan* in a list of three or more: [EYD] *tanda koma* rule 1
  (paraphrased on the fetched page as commas between items of a list); the example on [MS] "menghapus, menggunting, dan
  menempel" shows it. So the English serial comma survives (from the MS example, opened; EYD example not quoted).
- **Colon**: no space before ([MS]).

## 4. Technical: LaTeX, tagging, LaTeXML, HTML, screen readers

**Checked locally (MiKTeX at `%LOCALAPPDATA%\Programs\MiKTeX`)**

- **babel-indonesian 1.0n (2025/06/01) is installed**: `tex/latex/babel-indonesian/indonesian.ldf` plus the aliases
  `bahasai.ldf`, `bahasa.ldf`, `indon.ldf` (each `\input indonesian.ldf`). The file is minimal: captions (Bab, Gambar,
  Tabel, Bagian, Daftar Isi, Indeks, Lampiran, Pendahuluan, Ringkasan, Pustaka, Bukti…), the date, hyphen minimums
  2/2; **no shorthands, no active characters, no math or number changes** (`\extrasindonesian` is empty). Far safer
  than babel-spanish. babel itself marks the name `bahasai` as deprecated ("Use 'indonesian' instead",
  `locale/invalid/babel-bahasai.tex`): use `indonesian`.
- **babel locale `babel-id.ini`** (v1.4, 2025-11-21): BCP 47 `id`, captions as above, `decimal = ,`, `group = .`,
  quotes “”‘’, months Januari…Desember.
- **Hyphenation patterns installed and registered**: `hyph-id.tex` (hyph-utf8, Knappen and Mart, 1997, 143 pattern
  lines; that Terry Mart is a physicist at UI is from memory, not verified), `language.dat` line 45 `indonesian loadhyph-id.tex`, and an entry in
  `language.dat.lua`. No download needed.
- **siunitx 3.6.7** (2026-11-06) reads the babel ini at `\begin{document}` and switches its output decimal marker to a
  comma when the ini says `decimal = ,` (code read, `siunitx.sty` lines 4626–4675; it reads only `decimal`, not
  `group`). With Indonesian as main language, siunitx prints a comma **by default** (confirmed in the test build:
  `\num{8.314}` → "8,314"). Set the marker explicitly in the overlay anyway, as the Spanish R56 does, so a point build
  is possible and the marker never depends on the language tag.
- **Test build** (scratchpad, `\DocumentMetadata{lang=id, pdfversion=2.0, pdfstandard=ua-2, tagging=on}`,
  `\usepackage[american,main=indonesian]{babel}`, fontspec, unicode-math, siunitx; LuaHBTeX 1.25.7, LaTeX 2026-11-01,
  babel 26.15): compiles cleanly; **veraPDF 1.30.4 `--flavour ua2`: PASS**; catalog `/Lang (id)`; captions Gambar,
  Tabel, Daftar Isi, Bab; `\today` "26 November 2026"; `\num{12400}` "12 400"; hyphenation
  "ter-mo-di-na-mi-ka ke-se-tim-bang-an pe-ngak-tif-an". **Finding**: `\foreignlanguage{american}{…}` alone puts **no**
  `Lang` attribute into the structure tree (only `/Lang(id)` in the catalog); the Spanish edition's `\en{…}` macro in
  `translations/es/opchem-es.sty` (an explicit `Span` structure with `lang=en-US`) is what produces the tagged English
  span, and should be copied.
- **LaTeXML 0.8.8** has babel bindings only for french, frenchb, german, ngerman (and generic babel files); none for
  Indonesian. As in German and Spanish, the HTML build should load no babel and take the words from an overlay and the
  post-processor (the pipeline already has `opchem-html-id.tex` and `postprocess_id.py`).
- **HTML**: `lang="id"`. `id` is the ISO 639-1 code; the old code `in` is deprecated (from memory, not verified: the
  IANA lookup page needs JavaScript). Browser hyphenation (`hyphens: auto`) for Indonesian: support not verified (from
  memory, Chrome and Firefox ship dictionaries for many but not all languages); test in the pilot.
- **Screen readers.**
  - eSpeak NG lists Indonesian: "| `poz` | `id` | Malayo-Polynesian | Indonesian |" (github.com/espeak-ng, languages.md,
    opened). NVDA "is bundled with eSpeak NG" (NVDA user guide, opened). The old eSpeak site called Indonesian "an
    initial guess, no feedback yet" (search summary; may be outdated). So NVDA can speak Indonesian out of the box,
    with eSpeak quality.
  - Windows Narrator: "Indonesian (Indonesia) | Andika | Not applicable" (one male legacy voice, no natural voice;
    support.microsoft.com Narrator appendix A, opened). It must be added under "Add legacy voices".
  - The NVDA interface list (first part of the guide, opened) does not include Indonesian among its 56 languages.
  - This machine has only en-US voices (registry, Speech_OneCore: David, Mark, Zira), so an audio check of the
    Indonesian HTML here needs NVDA (not installed) or Andika (a download needing OS's approval).
  - Numbers aloud: a screen reader in Indonesian reads "8,314" as a decimal; "8.314" would be read as a thousands number
    (from memory, consistent with §1b; worth one listening test).

## 5. Interface words the book needs (proposals)

Evidence column: "seen" = form found in the opened corpus with count; "memory" = proposal from general knowledge, not
verified. None of these is a commercial feature name I could identify, but I could not inspect the feature lists of
Indonesian editions of commercial books (weak). Title case per §3.

| English | Proposal | Alternatives | Evidence |
| --- | --- | --- | --- |
| Contents | **Daftar Isi** | | babel; [UNNES] "DAFTAR ISI"; seen |
| Index | **Indeks** | | babel; [UNNES]; seen |
| Preface | **Prakata** | Kata Pengantar | [UNNES] "PRAKATA"; babel's *Pendahuluan* means introduction (memory) |
| Chapter / Section / Part | **Bab** / **Subbab** / **Bagian** | Seksi (calque, avoid) | §2c |
| Figure / Table / Equation | **Gambar** / **Tabel** / **Persamaan** (10.4) | Grafik (only for a plot) | §2c, seen |
| Key idea | **Gagasan Kunci** | Ide Pokok; Inti | memory; "ide pokok"/"gagasan utama" are school terms for a paragraph's main idea (search summary), so avoid them |
| Why it matters | **Mengapa Ini Penting** | | memory |
| Before you start | **Pengetahuan Prasyarat** | Sebelum Memulai | *prasyarat* is the curriculum word for prerequisites ("MK prasyarat", [ITS-C], [UI-K]; seen) |
| Derivation | **Penurunan Persamaan** | Penurunan | memory ("penurunan rumus/persamaan" is the usual phrase) |
| Worked example | **Contoh Soal** 10.6 | Contoh 10.6 | [UT] 11, [UNNES] 14, [UI-OCW] "Contoh 1."; seen |
| – Method | **Strategi** | Langkah, Cara | memory |
| – Answer (the working) | **Penyelesaian** | Jawab | [UT] 14 vs [UNNES] 13, [ITB-K] 9; seen |
| – Your turn | **Giliran Anda** | Sekarang Anda; Coba Sendiri | memory; *Anda* register (§2b) |
| – Answer: (result) | **Hasil:** | Jawaban: | memory |
| Quick example | **Contoh Singkat** | | memory |
| Common misconception | **Miskonsepsi Umum** | Salah Kaprah; Kesalahpahaman Umum | *miskonsepsi* is the standard term of Indonesian chemistry-education research (several journals and proceedings, search summary); KBBI lookup blocked by the limit |
| In practice | **Dalam Praktik** | Penerapan | id.wikipedia "dalam praktik" 1,318 hits vs "dalam praktek" 18 (API, opened); *praktik* is the standard spelling (memory: KBBI marks *praktek* nonstandard; lookup blocked) |
| A look back | **Kilas Balik** | Sekilas Sejarah | memory |
| Math note (label MATH) | **Catatan Matematika** (label **MATEMATIKA**) | | *Catatan* seen ([UNNES] 11); never the slang "MTK" |
| Practice / Challenge | **Latihan** (L10.4) / **Tantangan** (T10.2) | Soal Latihan; Soal Tantangan | *Latihan* seen in all corpora; *Tantangan*: memory (one search found no "Soal Tantangan" heading; weak) |
| (Concept), (Math skill) | (Konsep), (Keterampilan Matematika) | | memory |
| Chapter summary | **Rangkuman Bab** | Ringkasan Bab | [UNNES] 20, [UT] 3; *Ringkasan* is babel's Abstract; seen |
| Solutions (back matter) | **Penyelesaian** | Pembahasan | [UT]; seen |
| Answers | **Jawaban** | Kunci Jawaban | [UT] "Kunci Jawaban"; seen |
| Try it (HTML) | **Coba Sendiri** | Cobalah | memory |
| Show answer / solution (HTML) | **Tampilkan jawaban** / **Tampilkan penyelesaian** | | memory; *tampilkan* is the [MS]-style UI verb (memory) |
| Long description (and data) | **Deskripsi Lengkap (dan Data)** | Deskripsi Panjang; Uraian Gambar | no Indonesian accessibility source opened uses a term for it (W3C WAI Indonesian tips: none; the web.dev "?hl=id" page is English); *teks alternatif*/"alternatif teks" for alt text (W3C WAI id, opened), *takarir* for captions (same page) |
| Small print / version / translated by | Hak Cipta; Versi; Diterjemahkan oleh | | memory |
| PILOT sentence | "Terjemahan uji coba satu subbab, belum dibaca penutur asli." | | memory; for the native reader |

## 6. Things a native editor expects that an English, German or Spanish model gets wrong

- **Thousands point.** "8.314" means 8314 in Indonesian (§1b). Any English number left with its point (in a figure, a
  CSV-derived HTML table, an alt text) is a misreading, not a style slip. The comma build must reach figures, alt texts,
  long descriptions and HTML tables (the German and Spanish comma bugs: figure numbers, plus-signed values).
- **kita, not kami**, for the book's "we" (§2b; memory, standard grammar).
- **No plural marking on nouns after numbers** and no plural of units: "5 kilogram", "10 liter" (EYD examples), "tiga
  kali"; reduplication (*molekul-molekul*) only where plurality is not otherwise clear (memory). Unit symbols never
  pluralized ([PUPI] III.9, by implication).
- **Absorbed spellings**: *-tion* → *-si* (*aktivasi*), *-ty* → *-tas*, *c* → *k* (*katalis*, [PUPI] II.4.2.2a
  "catalyst → katalis"), *ph* → *f*, *th* → *t*, *-ic* → *-ik*, *-ics* → *-ika* (*kinetika*, *termodinamika*; memory); the full table is on the
  EYD *serapan khusus/umum* pages, not opened here (the fetch returned only the introduction). *analisis* not
  *analisa* ([UNNES] 196 : 0); *praktik* not *praktek*; *kesetimbangan* (chemical equilibrium; [UNNES] 71) not
  *keseimbangan* ([UI-OCW] 1).
- **Term pairs for the term collectors** (counts in the corpus, not decisions): *tetapan* vs *konstanta* ([UT] 7 : 0,
  [UI-OCW] 22 : 2, [ITB-K] 9 : 0, [UNNES] 16 : 49); *suhu* vs *temperatur* ([UT] 19 : 2, [UI-OCW] 0 : 26, [UNNES] 5 :
  22, [ITB-K] 4 : 5); *laju reaksi* ([UI-OCW] 49, [ITB-K] 28) vs *kecepatan reaksi* ([ITB-K] 1); *energi aktivasi* (17)
  vs *energi pengaktifan* (4); id.wikipedia: *koefisien laju reaksi* in Energi aktivasi, link target *Konstanta laju
  reaksi*, *faktor pra-eksponensial* (opened).
- **Malay contamination** (from memory, not verified): machine translation and multilingual models drift into Malaysian
  forms (*fizik*, *kimia fizikal*, *kerana*, *boleh* for "can", *sistem* fine but *tenaga* for energy is Malay usage).
  The hyphenation patterns and eSpeak are also shared with Malay. A checker should flag Malay forms.
- **Things the German and Spanish rounds found that apply here too**: never two numbers or formulas side by side without
  a word; name operations, not their results; computed number words need a strings table (Indonesian has no gender, so
  this is simpler: *satu*, *se-* prefix in *sekali*, *setengah*).

---

## Decisions for the decider (with recommendations)

| No. | Decision | Recommendation | Evidence |
| --- | --- | --- | --- |
| I1 | Decimal marker | **Comma** (EYD rule 12, PUPI III.14, [MS], babel/CLDR, all four Indonesian teaching sources); the point is the Indonesian thousands separator, so a point edition would be misread. State the convention once in the front matter (PUPI asks for it) | strong |
| I2 | Digit groups | Thin no-break space from five digits (12 400), as the SI and PUPI III.14 (tables), German and Spanish; not EYD's point groups (12.400), which conflict with the SI. Years and page numbers never grouped | medium–strong |
| I3 | Percent | **5%** without space (EYD example; practice 73 : 0 and 101 : 16) | strong |
| I4 | Title of the book | ***Kimia Fisik*** (UI, ITB, ITS, IPB, id.wikipedia title), *kimia fisika* named once in the preface (KBBI, UT, UGM lab) | medium–strong; native question |
| I5 | Register | Running text *kita* and *di-* passive; exercises imperative ("Hitung", "Tentukan"; one form, with or without *-lah*); *Anda* in Your turn and Try it; never *kamu*, never *kami* for "we" | medium |
| I6 | Cross-references | Bab 10, Subbab 10.4, Bagian II (Part), Gambar 10.4, Tabel 10.1, Persamaan (10.4); capitalized mid-sentence ("pada Gambar 10.4"), as the sources do | medium |
| I7 | Headings | EYD title case for chapter, section and box titles (function words lowercase); sentence case for sentence captions and interface strings | medium–strong |
| I8 | Quotation marks | “…”, ‘…’ inside and for glosses | strong |
| I9 | Foreign words | English term once, in parentheses and italics, at the definition (wrapped in the Spanish `\en{}` macro for the PDF Lang tag); absorbed words upright | strong |
| I10 | babel | `\usepackage[american,main=indonesian]{babel}` (installed `indonesian.ldf`, no shorthands); `\DocumentMetadata{lang=id}`; siunitx marker set explicitly; captions overridden where babel's word is wrong (*Pendahuluan* → *Prakata* for the preface); passes PDF/UA-2 in a test | strong (tested) |
| I11 | HTML | `lang="id"`, no babel in LaTeXML, words from the overlay; test browser hyphenation | strong / untested |
| I12 | Box names | as §5 (Contoh Soal, Penyelesaian, Latihan, Rangkuman Bab are attested; the rest are proposals for the native reader) | weak–medium |

## Blockers and limits

- **Decimal marker: not a blocker.** The evidence is one-sided (comma), the pipeline already defaults to the comma, and
  the Spanish comma build is the tested model. The only risk is the known class of comma-conversion bugs.
- **KBBI daring rate limit**: anonymous users get only a few lookups a day. The term collectors need either a
  registered account (OS's decision; creating one is an account the user must make) or must rely on Wikipedia and
  course materials, labeling KBBI claims "not checked".
- **SNI/BSN texts not read**: every BSN host refused the connection; the national SI standard's wording on the decimal
  marker is unverified. PUPI III.14 (Badan Bahasa) is the official statement used instead.
- **Thin corpus for physical chemistry proper**: one UT module (solutions), UI kinetics notes, ITB slides, curricula;
  the open UNNES book is analytical chemistry. No open Indonesian physical-chemistry textbook could be opened (UNMUL and
  UNP press refused).
- **Box names** rest largely on memory; the native reader should see §5 first.
