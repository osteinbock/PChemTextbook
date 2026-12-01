# Term use in pilot 1 against Indonesian course texts (Section 10.4, Chapter 10 opener, practice)

ID-M (Claude Opus 5.5), rerun 2, step 2, 2026-12-01. Notes are in US English. This file is for the rule revision
(ID-R, `spec/style_id.md` 0.3) and the rewrite (ID-W1, ID-W2). Quotations from third-party texts are kept short
(at most about 15 words). The longer passages are in `register_model.md`, which is internal and gitignored.

## Method and how much the counts are worth

- **Corpus:** `termwork/corpus_local/` (sources in `termwork/corpus_sources.md`).
  - **Course text:** about 7,400 words in three files from **two institutions**:
    - ITB: slides, about 1,900 words, including some English exercises;
    - UI1: the UI Kimia Dasar I module, the only continuous prose, about 3,300 words;
    - UI2: the slides of the same UI course, about 2,200 words.
  - UI1 and UI2 share author, course and examples, and both follow an English general-chemistry textbook. Read
    "course n (ITB a, UI1 b, UI2 c)" as **two sources**, not three.
  - **Wikipedia (WP):** seven Indonesian pages, about 7,400 raw words, 5,100 of them in *Katalisis*. They are counted
    apart because they are partly translated from English.
- **Counts:** case-insensitive regex searches over the normalized text. Line breaks are joined and wiki markup and
  `<ref>` blocks are stripped.
  - Thirty-nine ITB exercise lines were stored in a shifted font. I decoded them and included them in the ITB counts.
  - "search" in a cell means a count from this script, not from memory.
  - **Pilot counts** cover `src/ch10_04.tex` / `src/ch10_opener.tex` / `src/ch10_04_practice.tex`, with solutions and
    figure strings added as (+sol, +str) where they matter.
- **The earlier, wider corpus.** ID-T's 35-PDF corpus (`termwork/research_terms.md`, about 430,000 words from many
  universities, theses and school-teacher books) is quoted as "ID-T C n/g". It was not re-run here; its files were not
  kept. Where the two disagree, the verdict says so.
  - The local corpus is two university courses, much of it slides. Counts of 0–3 cannot rank rare phrasings.
  - A 0 means "not seen in about 7,400 words", not "not used".
- **Verdicts:**
  - *keep*;
  - *replace with X*;
  - *unclear (native reader)*.
  - "memory" marks a judgment with no corpus support.

## A. The terms the brief names

| English | Pilot 1 form; pilot uses | Term-base basis | Search, course | Search, WP | ID-T C | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| rate constant | *tetapan laju*; 38 / 0 / 12 (+6 sol, +3 str) | trap 2; PASTI [Kimia], [Teknik Kimia]; KBBI *konstanta* (Kim) = *tetapan*; provisional (native) | *tetapan laju* 35 (ITB 10, UI1 20, UI2 5); *konstanta laju* 0; *koefisien laju* 0 | *tetapan laju* 0; *konstanta laju* 3 (2 pages); *koefisien laju* 2 | 80/11 against *konstanta laju* 63/13 | **keep.** Both lecturer sources use only *tetapan laju*. The wider corpus is split, so *konstanta laju* named once at 10.1 stays right. Gas constant: *tetapan gas* 2 (ITB, UI2) against *konstanta gas* 2 (UI1), a split; keep trap 2. |
| temperature | *suhu*; 50 / 0 / 5 (+9 sol, +9 str) | KBBI; PASTI [Fisika]; WP *Temperatur* → *Suhu*; approved, verified | *suhu* 5 (ITB 4, all in exercises; UI2 1, an axis label); *temperatur* 54 (ITB 7, UI1 26, UI2 21) | *suhu* 23 (4 pages); *temperatur* 0 | *suhu* 849/21 against *temperatur* 277/16; ID-T already named UI as the *temperatur* outlier | **keep *suhu*, unclear (native reader).** The local count favors *temperatur*, but 47 of its 54 hits are the one UI course. The wider corpus favors *suhu* 3:1 across 21 source groups. This word alone does not explain "stiff". The phrases built on it do (sections C and D). If the reader prefers *temperatur*, the compounds follow the course texts: *temperatur ruang* (course 5; *suhu kamar* 0, *suhu ruang* 0) and *temperatur absolut* (course 2; *suhu mutlak* 0). |
| activation energy | *energi aktivasi*; 29 / 0 / 4 (+4, +5) | KBBI entry; PASTI [Fisika], [Teknik Kimia]; WP title; approved, verified | 31 (ITB 9, UI1 12, UI2 10); *energi pengaktifan/-pengaktivan* 6 (ITB only, exercises) | 29 (5 pages); *tenaga penggiat* 1 | 183/18 against 8/5 | **keep.** |
| pre-exponential factor; frequency factor | *faktor praeksponensial* (10.4:38, 10.4:443, practice:8); *faktor frekuensi* once (10.4:38–39) | PASTI [Kimia] *faktor praeksponensial*; EYD rule for joined *pra-*; provisional (native) | *faktor praeksponensial* 0; *pra-eksponensial* 0; *pre-eksponensial* 0; *faktor frekuensi* 4 (ITB 2, UI1 1, UI2 1); ITB also once calls A *frekuensi tumbukan* | *pra-eksponensial* 1; joined form 0 | *pre-* 14/4, *pra-* 6/3, joined *prae-* 2/2; *faktor frekuensi* 11/8 | **replace the spelling with *faktor pra-eksponensial*.** It beats the joined form in every count that has either. After the definition, let ***faktor frekuensi*** carry the running text: it is the only form the course texts use. Whether to lead with it is for the native reader. |
| collision | *tumbukan* (10.4:24, 27) | PASTI [Fisika], [Kimia]; approved, verified | 70 in all forms (ITB 18, UI1 32, UI2 20); *bertumbukan* 11; *tumbukan efektif* 9; *benturan/tabrakan* 0 | 20; *benturan/tabrakan/penabrakan* 3 | 312/19 | **keep, and use it where pilot 1 says *pertemuan* (10.4:22).** *pertemuan* has 0 hits in the course texts; ID-T's 32 hits are mostly meetings. |
| activated complex; transition state | not used in the pilot's 10.4 prose | approved, verified (both rows) | *kompleks teraktivasi* 3 (ITB spells *komplek*); *keadaan transisi* 7; UI pairs them as *kompleks teraktivasi atau keadaan transisi* | 0; 10 (4 pages) | 18/8; 40/11 | **keep both rows.** Related: the pilot's ***puncak penghalang*** ("top of the barrier", 10.4:268–269, 4 in strings) has 0 hits. UI says *energi tertinggi pada jalan reaksi* or *keadaan energi teratas*. Unclear (native reader); the English avoids transition-state theory on purpose. |
| Arrhenius plot | *grafik Arrhenius* 10 / 0 / 0; *grafik* 19 in 10.4 | row 44, provisional (native); PASTI *alur Arrhenius* rejected | *grafik Arrhenius* 0; *plot Arrhenius* 0; *alur* 0. Frames: *plot Y terhadap X* 8 (UI1 5, UI2 3), *grafik Y terhadap X* 4, *kurva Y terhadap X* 2 (ITB). The one Arrhenius-plot sentence begins *Plot ln k terhadap 1/T* (UI2) | 0 for every noun; *diplot* 1 | 0 for every noun | **unclear (native reader)** for the name, *grafik Arrhenius* or *plot Arrhenius*. In running text, write the attested ***plot ln k terhadap 1/T***. Drop *diplot* (course 0; pilot 3) and *memplot* (0; pilot 1). Never *alur*. |
| slope | *kemiringan* 13 / 0 / 1 (+2 sol) | C 37/9 against *gradien* 29/9; provisional (native) | *kemiringan* 8 (ITB 1, UI1 4, UI2 3); *gradien* 1 (ITB *Gradien garis*); *slope* 0; *lereng* 0 | 0 | 37/9; *gradien* 29/9; *slope* 18/6 | **keep.** Change the frame, though: *dengan kemiringan …* is in the course 6 times and *yang kemiringannya* 0 times (pilot 5 in 10.4; see collocations). |
| intercept | *titik potong* 4 / 0 / 1 (10.4:74, 86, 211; practice:13–14; +1 sol) | provisional (native); PASTI [Kimia] *perpotongan* | *titik potong* 0; *perpotongan* 0; *intersep* 1 (UI2, the Arrhenius slide); *potongan sumbu y* 4 (UI1 3, UI2 1, incl. UI1's Arrhenius paragraph) | 0 | *titik potong* 4/2; *intersep* 2/2; WP full text 30 against 13 | **unclear (native reader); lean *intersep*** for ln A, which lies off the drawn axes at 1/T = 0, and ***potongan sumbu y*** in the math note's y = b + mx. Never *perpotongan*. Thin: five hits in one course. |
| inverse temperature (1/T) | *kebalikan suhu*: heading 10.4:54; axis title and two long descriptions in strings (str:19, 74, 96) | row "inverse temperature", provisional (native) | 0; *suhu invers* 0; the course writes the symbol: *ln k terhadap 1/T* 2 (UI1, UI2) | 0 | 0 for every form | **replace with the symbol.** Use *1/T* in the heading and *1000 K/T* alone as the axis title (memory: Indonesian figures label the axis by the quantity). *Kebalikan* for a reciprocal elsewhere (10.4:98, 189) is unclear; *nilai 1/T* reads more naturally (memory). |
| elementary reaction; elementary step | *tahap elementer* 2 / 1 / 0 (10.4:429, 441; opener:8) | approved, verified; *reaksi dasar* listed as avoid | *reaksi elementer* 14 (ITB 3, UI1 10, UI2 1); *tahap elementer* 1; *tahapan elementer* 5 (UI2); *proses elementer* 1; *reaksi dasar* 0 | *reaksi elementer* 2 | 103/11; *tahap elementer* 1/1; *reaksi dasar* 0 | **keep.** Never *reaksi dasar*. *tahap* against *tahapan*: UI writes *tahapan* (23), ITB writes *tahap* (6). Both are lecturer forms; keep *tahap* (unclear). |
| radical; how OH is written | *radikal hidroksil* (10.4:22, 441, 482); *radikal* (10.4:380, 381); OH without a dot in every formula: 12 / 0 / 4 (+3 sol, +6 str) | PASTI [Kimia] *radikal hidroksil*; approved, verified | *radikal* 1 (an ITB slide title, *Radikal Bebas*); *hidroksil* 0; *radikal OH* 0; ·OH / •OH 0 | *radikal* 4 (*radikal bebas klorin*); *hidroksil* 1 (used for hydroxide) | *radikal hidroksil* 0 | **unclear (native reader); the corpus is silent.** From memory: Indonesian environmental and antioxidant texts write *radikal hidroksil* in words and often *•OH* in formulas; *radikal OH* also occurs. The Chinese reader asked for the dot. Decide for the whole book, not per section. |
| can (modal) | *dapat* 10 / 0 / 0 (+2 sol) | R9 (*dapat* over *bisa*), memory | *dapat* 43 (ITB 7, UI1 28, UI2 8); *bisa* 0; *mampu* 9 (UI1, learning objectives only) | *dapat* 50; *bisa* 3 | – | **keep.** Usage agrees with R9, so this is not a cause of stiffness. |
| headings | see section E | R36 (title case); style_id §9 heading table | see section E | – | – | **replace the clause and image headings with topic headings** (section E). |

## B. Other term-base rows that 10.4, the opener and the practice use

| English | Pilot 1 form; uses | Search, course | Search, WP | Verdict |
| --- | --- | --- | --- | --- |
| reaction rate | *laju reaksi*; 4 / 2 / 0 | 129 (all three files); *kecepatan reaksi* 5 | 50; 3 | keep |
| reactant | *reaktan*; 6 / 0 / 0 (+6 str) | 48 (UI 45, ITB 3); *pereaksi* 28 (ITB only) | 19; 6 | keep (UI usage; ITB's *pereaksi* is also lecturer usage) |
| rate law | *hukum laju*; 0 / 2 / 0 | 63; *persamaan laju* 13 | 1; 3 | keep |
| Arrhenius equation | *persamaan Arrhenius*; 1 / 0 / 0 | 7 | 7 | keep |
| Arrhenius expression; three-parameter expression | *ekspresi (Arrhenius, tiga parameter)*; 14 / 0 / 5 (+7 sol, +5 str) | *ekspresi* 0; the course calls every formula a *persamaan* | 0 | **unclear (native reader).** At 31 uses it is the most frequent word with no course support. Memory: lecturers say *persamaan* for a fitted k(T). Trap 6 keeps the general law apart, e.g., as *persamaan Arrhenius yang direkomendasikan untuk 200–300 K*. |
| evaluated (data, expression) | *hasil evaluasi*; 10 / 0 / 4 (+3 sol, +2 str) | 0 | 0 | **unclear (native reader).** 0 here and 0 in ID-T for any rendering. Memory: *yang direkomendasikan* (recommended) carries the sense. In any case, say it once per paragraph, not in every noun phrase. |
| energy profile | *profil energi*; 2 / 0 / 0 (+1 str) | 2; *diagram energi (potensial)* 1 | 1; 1 | keep |
| progress of the reaction (axis) | *jalannya reaksi*; 1 / 0 / 0 (+2 str) | *jalannya reaksi* 2, but in the sense "how the reaction proceeds"; *jalan reaksi* 1 (the energy path); *koordinat reaksi* 0 | *koordinat reaksi* 3 | unclear (native reader); *jalan reaksi* is the energy-axis sense in UI1 |
| forward / reverse reaction | *reaksi maju / balik*; 9 / 0 / 0; 8 / 0 / 0 | *reaksi baliknya* 1, *reaksi kebalikannya* 1; *reaksi maju* 0 | 1; 0 | keep (ID-T *reaksi maju* 3/3) |
| barrier | *penghalang* 11 / 0 / 0 (+3 str); *tinggi penghalang* 2 | *energi penghalang* 2 (UI1); *penghalang* alone 0; *tinggi penghalang* 0 | *penghalang energi* 2 | keep *penghalang*, but speak of the barrier as energy where the corpus does (*energi minimum*, *energi penghalang*); see collocations |
| exothermic / endothermic | *eksotermik / endotermik*; 1 / 0 / 0 each | bare *eksoterm/endoterm* 6, *-ik* 1 | bare 1 | keep (ID-T's wider corpus has *-ik* ahead: 19/4 and 18/7) |
| straight line; linear | *garis lurus* 12 / 1 / 0; *linear* 2 (10.4:73, 132) | *garis lurus* 7; *linier* 3 (UI1); *linear* 0 | 0 | keep *garis lurus*; *linear* against *linier* unclear (KBBI *linear*; UI writes *linier*) |
| natural logarithm | *logaritma alami*; 3 / 0 / 0 (+2 str) | *logaritma natural(nya)* 1; *alami* 0 | 0 | unclear; lean *logaritma natural* (memory: the school phrase; ID-T 1/1 each; WP title *alami*) |
| Maxwell–Boltzmann distribution; its tail | *distribusi Maxwell–Boltzmann*; *ekor distribusi* (10.4:26) | *Maxwell* 0; *distribusi energi kinetik* 2 (UI1); *ekor* 0 | 0 | keep the name; *ekor distribusi* unclear (UI1 describes the same thing as the molecules with energy at or above Ea) |
| fraction of molecules | *fraksi molekul*; 1 | 5 | 0 | keep |
| mean speed of molecules | *laju rata-rata molekul* (10.4:13) | *laju rata-rata* 3, but meaning the average reaction rate; molecules *bergerak lebih cepat* 1 | 0 | unclear; the term is right (trap 3), and a verb frame (*molekul bergerak … lebih cepat*) is the course's way |
| fit; least squares; weighting | *pencocokan* 12 / 0 / 2 (+5, +1); *kuadrat terkecil* 2 / 0 / 1 (+1, +3) | 0; 0 | 0; 0 | unclear (native reader); memory: *regresi linear* and the English *fitting* are what lab courses say (ID-T: *fitting* 13/2 in one thesis, *pencocokan* 5/1) |
| uncertainty; error bar | *ketidakpastian* 5 / 0 / 1; *batang galat* (str 4) | 0; 0 | 0 | keep *ketidakpastian* (ID-T 12/5); *batang galat* unclear |
| measured | *terukur* 5 / 0 / 0 (+8 str) | 0; *diukur* 4; *percobaan* 10; *data* 16 | 0 | unclear; lean *yang diukur* / *data pengukuran* (course frames with *data*; see collocations) |
| range | *rentang* 8 / 0 / 0 (+2, +4) | 0 (*selang* 3, for time) | 0 | keep (memory: *rentang suhu* is common); unclear |
| equilibrium (constant) | *kesetimbangan* 6 / 1 / 1 | 0; *keseimbangan* 3 (UI) | 10; 0 | keep (memory: *kesetimbangan kimia* is the standard school and university term; UI's form is a variant) |
| dissociation; recombination | *disosiasi* 2 / 0 / 2; *rekombinasi* 3 / 0 / 0 | 0; 0 (*dekomposisi* 10, *penguraian/terurai* 12, both for decomposition; UI writes *dekomposisi N₂O₅*) | 2; 0 | keep (the English says dissociation); unclear |
| warming, heated | *pemanasan / dipanaskan*; 4 / 1 / 2 (+2 sol) | 0 | 2 | **replace with *kenaikan suhu* or *suhu dinaikkan*** (course frames: *temperatur dinaikkan* 3, *kenaikan temperatur* 2) |
| nitric oxide | *nitrogen monoksida*; 2 / 0 / 2 | 0; UI1 writes *oksida nitrit* once for NO | 1 | keep (trap 9: the calque suggests nitrite) |
| methane; ozone | *metana*; *ozon* | 0; 3 | 1; 1 | keep |
| general chemistry | *kimia dasar*; 3 / 0 / 0 | 5 | 0 | keep |
| climate model; air parcel; troposphere | *model iklim*, *parsel udara* (10.4:486–489); *troposfer atas* (10.4:478) | 0; 0; 0 | 0 | **replace *parsel udara* with plain wording** (memory: *udara di setiap tempat dan ketinggian*). *Model iklim* is unclear (a known Indonesian phrase, memory). These are the atmospheric-science words that feedback item 3 flags. |
| gas canister; flow tube | *tabung gas*; *tabung alir* | *tabung* 1 (a vessel) | 5 | unclear (no evidence) |
| box labels | *Contoh Soal*, *Strategi*, *Penyelesaian*, *Giliran Anda*, *Catatan Matematika*, *Miskonsepsi Umum*, *Dalam Praktik* | *Contoh n.* 9 (UI1), *Contoh* (ITB), *Jawab* 11, *Soal* 14, *Latihan* 14; *Contoh Soal* 0, *Penyelesaian* 0 | – | keep *Contoh Soal* and *Penyelesaian* (ID-T C 70/10, 136/12). The rest are unclear: no evidence either way. The opener label *Mengapa Ini Penting*: UI1's syllabus table has a column *Pentingnya mempelajari topik ini* (1), the same idea as a noun phrase. |

## C. Frequent phrases and function words (10.4)

Rates per 1,000 words: course text about 7,400 words, pilot 10.4 about 2,500 words of prose (search).

| Pilot 1 habit | Pilot 10.4 | Course | Corpus alternative | Verdict |
| --- | --- | --- | --- | --- |
| *naik* for k or T | 9 (3.6) | 0 | *meningkat* 12, *bertambah* 4; for T *dinaikkan*, *naiknya temperatur*, *kenaikan* | replace with *meningkat* for k; *suhu dinaikkan* or *kenaikan suhu* for T |
| *seiring (kenaikan suhu)*; *bersama(nya)* | 2; 3 | 0; 0 | *dengan naiknya temperatur* 3; *bila temperatur dinaikkan* 3 | replace |
| *memberikan* ("the slope gives E_a") | 11 (4.4) | 2 (0.3) | *menghasilkan* 22; *sehingga nilai … =* | replace most |
| *yang X-nya* ("whose X") | 11 (4.4) | 2 (0.3) | *dengan kemiringan …*, *dengan energi …* | replace most |
| *berupa garis lurus* | 3 | 0 | *menghasilkan garis lurus* 4; *memberikan garis lurus* 2 | replace |
| *kita* (*kita memperoleh*, *memberi tahu kita*) | 8 (3.2) | 0 in prose | *diperoleh :* 3; *sehingga :* 2; *dapat ditentukan* 6 | replace with impersonal forms. This changes R10's rate of 3–4 *kita* per 1,000 words. |
| *memberi tahu* ("tells us") | 2 | 0 | *menunjukkan* | replace |
| *lalu* | 5 (2.0) | 0 | *kemudian* 2; a new sentence | replace in prose; *lalu* in imperatives ("…, lalu bandingkan") is unclear |
| *sebagian besar* | 3 | 0 | *kebanyakan* 8 | replace |
| *padahal* | 1 | 0 | *sedangkan* 8; *tetapi* 5 | replace (10.4:12) |
| *hal itu* | 3 | 0 | *hal ini* 3 | replace |
| *jika* only | 6 | *bila* 28 (UI), *jika* 9 (ITB) | either | keep *jika*; add *maka* where a consequence follows (course 27, pilot 1) |
| *menjadi n kali nilai/laju semula* | *semula* 6 (+1 opener, +4 practice, +4 sol) | *semula* 0 | *n kali lebih cepat* 1; *dua kalinya* 1; *berapa kali … meningkat* 1 | replace; R46's ambiguity worry goes to the native reader |
| *Sebagai contoh / misalnya* | 0 | 14 | – | add where the English gives an example |
| *X disebut Y* | 3 | 28 | – | prefer for definitions |

## D. Notes on two rules

- **R9 (*dapat*, no colloquial forms) is confirmed by usage.** The trouble lies elsewhere: the English kept in clause
  shapes and images, the heading forms, and *kita*.
- **Trap 2 (*tetapan*) is confirmed for the rate constant** by both lecturer sources.

The local corpus does not settle *suhu* against *temperatur*. Do not change it on this evidence alone.

## E. Heading forms

Course headings, by search over the three files:

- ***X dan Y*:** *Temperatur dan laju reaksi* (UI1, and as the UI2 slide title on many slides), *Konsentrasi dan laju
  reaksi*, *Laju reaksi dan stokiometri reaksi*.
- **pe-an and meN- forms:** *Penentuan energi aktivasi* (UI2 2), *Perubahan laju dengan waktu*, *Menentukan hukum laju
  menggunakan laju awal*, *Menentukan Laju Reaksi* (ITB).
- **A plain noun:** *Energi aktivasi*, *Persamaan Arrhenius*, *Model tumbukan*, *Faktor orientasi*, *Teori Tumbukan*,
  *Keadaan Transisi*, *Mekanisme reaksi*, *Waktu Paruh*.
- ***Hubungan X dengan/antara Y*:** 14 in running text and syllabus cells.
- **Relative clauses:** one heading uses *yang*: *Faktor yg Mempengaruhi Laju Reaksi* (ITB). No heading is figurative.
- **Capitalization:** the UI module uses sentence case and the slides use title case, so R36's title case is fine.

| Pilot 1 heading | File:line | Verdict | Topic heading in the corpus's forms (memory, built on the forms above) |
| --- | --- | --- | --- |
| *Energi Aktivasi dan Grafik Arrhenius* | 10.4:5 | keep the form | *grafik/plot* per row "Arrhenius plot" |
| *Tetapan Laju yang Naik bersama Suhu* | 10.4:20 | replace | *Suhu dan Tetapan Laju* |
| *Garis Lurus terhadap Kebalikan Suhu* | 10.4:54 | replace | *Penentuan Energi Aktivasi secara Grafik*, or *Plot ln k terhadap 1/T* |
| *Energi Aktivasi dari Dua Suhu* (example) | 10.4:173 | keep | – |
| *Pengaruh Pemanasan Kecil pada Tetapan Laju* | 10.4:226 | replace | *Pengaruh Kenaikan Suhu pada Tetapan Laju* |
| *Satu Penghalang Dilihat dari Dua Sisi* | 10.4:262 | replace | *Energi Aktivasi Reaksi Maju dan Reaksi Balik* |
| *Energi Aktivasi Reaksi Maju dan Balik serta Energi Reaksi* (derivation) | 10.4:285 | unclear | *Hubungan Energi Aktivasi dengan Energi Reaksi*, if the subsection takes the name above |
| *Grafik Arrhenius yang Melengkung* | 10.4:398 | unclear | *Grafik Arrhenius yang Melengkung* is a plain noun phrase; the *yang* is less marked here than in a clause |
| *Metana di Udara Dingin* (In practice) | 10.4:476 | keep | – |
| *Laju Reaksi dan Tahap-Tahap di Baliknya* (chapter) | opener:3 | replace | *Laju dan Mekanisme Reaksi* (*mekanisme reaksi* 27; a heading in UI1 and ITB) |

## Where pilot 1 departs most

Fifteen places in the pilot where the wording reads as translated against the course texts. Pilot quotations are
shortened with "…". The corpus wording is given as frames, at most a few words, with search counts. Line numbers are
those of the file named.

1. **Key idea, 10.4:6–7:** "Tetapan laju sering naik seiring kenaikan suhu … ln k yang diplot terhadap 1/T berupa
   garis lurus yang kemiringannya … memberikan energi aktivasi."
   - Corpus: *tetapan laju meningkat dengan naiknya temperatur* (UI1, UI2) and *plot ln k terhadap 1/T akan
     menghasilkan garis lurus dengan kemiringan –Ea/R* (UI2).
   - Departing parts: *naik seiring* (0), *diplot … berupa* (0), *yang kemiringannya … memberikan* (0).
2. **Heading, 10.4:20:** "Tetapan Laju yang Naik bersama Suhu".
   - Corpus: a topic heading, *Temperatur dan laju reaksi* (UI1, UI2).
   - *naik bersama* has 0 hits; the course has no clause headings.
3. **10.4:15–18:** "Pada sebagian besar reaksi, kepekaan ini mengikuti satu hukum … mengubah tetapan laju … menjadi
   garis lurus".
   - Corpus: *Pada kebanyakan reaksi* (*kebanyakan* 8, *sebagian besar* 0) and *energi aktivasi dapat ditentukan
     dengan mengukur nilai k pada beberapa temperatur* (UI1).
   - The image "a law turns rate constants into a straight line" has no counterpart.
4. **10.4:22–23:** "Sebagian besar pertemuan antara radikal hidroksil dan molekul metana berakhir dengan keduanya
   saling menjauh lagi tanpa berubah."
   - Corpus: *hanya sebagian kecil dari tumbukan yang menyebabkan reaksi* (UI1) and *tidak semua tumbukan menghasilkan
     produk reaksi* (UI2).
   - Departing parts: *pertemuan* 0, *berakhir* 0, *menjauh* 0.
5. **10.4:25–27:** "Fraksi molekul yang cukup cepat bertambah tajam seiring kenaikan suhu … tetapan laju ikut
   bertambah bersamanya."
   - Corpus: *pada temperatur yang lebih tinggi lebih banyak fraksi molekul … sehingga laju reaksi juga lebih besar*
     (UI1).
   - Molecules "fast enough" are, in the course texts, molecules with *energi kinetik yang cukup* (5).
6. **Heading, 10.4:54:** "Garis Lurus terhadap Kebalikan Suhu".
   - Corpus: *Penentuan energi aktivasi* (UI2 2); 1/T is written as a symbol (*kebalikan suhu* 0 in both corpora).
7. **10.4:61–62 and 90:** "… sehingga 1/T berdiri sendiri, kita memperoleh".
   - Corpus: *persamaan … diubah dalam bentuk logaritma naturalnya* (UI1); equations are introduced with *diperoleh :*
     (3) and *sehingga :* (2).
   - Course *kita* in prose: 0.
8. **10.4:78:** "Grafik ln k terhadap 1/T disebut grafik Arrhenius".
   - *grafik/plot Arrhenius*: 0 in both corpora. Corpus frame: *Plot ln k terhadap 1/T* (UI2).
   - The frame "X disebut Y" itself is idiomatic (*disebut* 28). Only the name is in question (native reader).
9. **10.4:86–88:** "Titik potongnya, ln A = …, terletak pada 1/T = 0, jauh di luar grafik".
   - Corpus: *intersep ln A* (UI2) and *potongan sumbu y sama dengan ln A* (UI1); *titik potong* 0.
10. **10.4:109–111:** "Harga yang harus dibayar untuk garis lurus itu adalah sumbu yang suhunya berjalan terbalik".
    - This is an English idiom ("the price paid for"). The corpus has nothing like it.
    - A plain statement (memory): *Akibatnya, suhu pada sumbu itu makin tinggi ke arah kiri.*
11. **Heading and lead, 10.4:226–229:** "Pengaruh Pemanasan Kecil pada Tetapan Laju" / "… juga memberi tahu kita
    seberapa besar suatu pemanasan tertentu mempercepat reaksi".
    - Corpus: *kenaikan temperatur* (2), *temperatur dinaikkan* (3), *berapa kali laju reaksi akan meningkat* (ITB).
    - Departing parts: *pemanasan* 0, *memberi tahu kita* 0.
12. **Misconception, 10.4:233–234:** "… laju setiap reaksi menjadi dua kali laju semula setiap kali suhu naik 10 K."
    - Corpus: *hampir dua kalinya untuk setiap kenaikan 10 °C* (UI1).
    - Departing parts: *laju semula* 0, *suhu naik* 0.
13. **10.4:247–250 (also opener:7, practice:58):** "… hanya menjadi X kali nilai semula, dan tetapan laju … menjadi Y
    kali nilai semula."
    - Corpus: *menjadi 2,86 kali lebih cepat* (ITB) and *berapa kali … meningkat* (ITB); *nilai semula* 0.
    - The pilot repeats *nilai semula* 15 times across 10.4, the opener and practice (+4 in solutions). R46 caused this;
      the native reader decides the form.
14. **Heading, 10.4:262, and 10.4:264–265:** "Satu Penghalang Dilihat dari Dua Sisi" / "… reaksi balik melintasi
    penghalang yang sama dari sisi yang lain".
    - Corpus: UI1 says the reverse reaction's *energi penghalangnya adalah jumlah dari ΔE dan Ea* and talks of
      energies, not of crossing.
    - *melintasi* 0, *didaki* (10.4:381, 472) 0.
15. **Chapter title and opener, opener:3–8:** "Laju Reaksi dan Tahap-Tahap di Baliknya" / "Separuh dosis amoksisilin
    meninggalkan tubuh dalam waktu …"
    - Corpus headings: *Mekanisme reaksi* (UI1, ITB). UI1 opens its chapter plainly: *Bidang kimia yang menyangkut laju
      reaksi disebut kinetika kimia*, then *akan dipelajari …*.
    - The English hook and *di baliknya* have no counterpart. This is the same finding as the Chinese opener.

Also departing, but on thinner evidence:

- *ekspresi … hasil evaluasi* at 10.4:403, 412, 453, 462 and practice:17, 42, 55, 60: 0 for both words in the course
  texts, and 31 + 19 uses in the pilot.
- *model iklim … parsel udara* at 10.4:486–489: 0 in both corpora.
- The axis title *Kebalikan suhu, 1000 K/T* at strings:19.
