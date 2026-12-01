# Collocations: what Indonesian course texts say where Section 10.4 speaks (rerun 2, step 2)

ID-M (Claude Opus 5.5), 2026-12-01. Notes are in US English.

## How to read this file

- **Sources:**
  - Corpus: `termwork/corpus_local/`, about 7,400 words of course text from two institutions:
    - ITB slides;
    - UI module (UI1) and UI slides (UI2), one course.
  - Indonesian Wikipedia (WP) is counted apart.
- **What is quoted:** short collocations and frames only, never sentences. Full passages for internal use are in
  `register_model.md` (gitignored).
- **Counts:**
  - Counts are regex searches (see `term_use.md`, Method).
  - "course n" gives the total; the files follow in brackets where they differ.
  - A frame with *temperatur* in the corpus is listed as is. Whether the book says *suhu* or *temperatur* is a separate
    question (`term_use.md`, row "temperature"); the frame works with either.
- **Pilot references:**
  - Pilot wording is cited as file:line in `translations/id/src/`.
  - "Pilot n" is the count in 10.4 / opener / practice.
- **How much the counts carry:** the counts are small. A frame seen two or three times in two courses shows that
  lecturers write it. A 0 shows only that this small corpus never does.

## 1. Plotting ln k against 1/T

| Corpus frame | Search | Pilot 1 wording | Pilot | Note |
| --- | --- | --- | --- | --- |
| *plot ln k terhadap 1/T* | course 1 (UI2); the same pattern *plot Y terhadap X* 8 (UI1 5, UI2 3) | *ln k yang diplot terhadap 1/T* (10.4:7); *Logaritma tekanan uap yang diplot terhadap 1/T* (10.4:125–126) | *diplot* 3, *memplot* 1 (10.4:109) | course *diplot* 0; the noun *plot* takes the place of the participle |
| *grafik Y terhadap X* | course 4 (UI1 2, UI2 2) | *Grafik ln k terhadap 1/T disebut grafik Arrhenius* (10.4:78) | 1 | the frame matches the course; only the name (*grafik/plot Arrhenius*) is open |
| *(akan) menghasilkan garis lurus* | course 4 (UI1 2, UI2 2) | *berupa garis lurus* (10.4:7, 73, 401) | 3 | *berupa garis lurus* 0 in course and WP |
| *(akan) memberikan garis lurus* | course 2 | – | 0 | – |
| *hubungan linier antara ln k terhadap 1/T* | course 1 (UI1) | *bentuk linear … berupa garis lurus* (10.4:72–73) | – | UI1 writes *linier* |
| *dibuat grafik … terhadap waktu* | course 2 (UI1, UI2) | – | 0 | an impersonal "a graph is drawn" |
| *ditentukan secara grafik* / *dengan grafik* | course 1 each (UI2; UI1 caption) | – | 0 | for "found graphically" |
| *terletak pada garis lurus* | course 0 | *terletak pada garis lurus terhadap 1/T* (10.4:116, caption); *Titik-titik itu terletak pada garis lurus* (10.4:82–83) | 2 (+1 str) | the course says the plot *menghasilkan garis lurus*; it does not say points "lie on" a line |
| *1/T* written as a symbol | *terhadap 1/T* course 2 | *Kebalikan Suhu* (10.4:54); *Kebalikan suhu, 1000 K/T* (strings:19) | 1 (+3 str) | *kebalikan suhu* 0 in both corpora |

## 2. Reading a slope and an intercept

| Corpus frame | Search | Pilot 1 wording | Pilot | Note |
| --- | --- | --- | --- | --- |
| *(garis lurus) dengan kemiringan …* | course 6 (UI1 4, UI2 2) | *garis lurus yang kemiringannya … memberikan energi aktivasi* (10.4:7–8, 17–18); caption 10.4:117 | *kemiringannya* 5 (+1 practice) | *kemiringannya* 0 in course; "whose slope gives" is English syntax |
| *dengan kemiringan …, sehingga nilai tetapan laju k = …* | course 1 (UI1) | *memiliki kemiringan …, sehingga E_a = R × …* (10.4:84–85) | – | close; *memiliki* where the course has *dengan* |
| *kemiringan grafik merupakan –k* | course 1 (UI1) | *kemiringan m = –E_a/R* (10.4:74) | – | fine |
| *Gradien garis = –Ea/R* | course 1 (ITB, worked example) | – | 0 | the ITB example writes the slope as an equation and solves it in one line |
| *potongan sumbu y sama dengan / merupakan ln A* | course 4 (UI1 3, UI2 1) | *titik potong b = ln A* (10.4:74) | *titik potong* 4 (+1 practice) | *titik potong* 0 in course |
| *intersep ln A* | course 1 (UI2) | *Titik potongnya, ln A = …* (10.4:86) | – | the course's Arrhenius slide |
| slope read off the drawn graph | course 0 (no sentence reads a slope with a ruler) | *Kemiringan itu juga dapat dibaca dari grafik dengan penggaris* (10.4:102) | *dibaca* 3 | no corpus frame; *ditentukan dari grafik* (frame of row 1) is the nearest |

## 3. Introducing measured data

| Corpus frame | Search | Pilot 1 wording | Pilot | Note |
| --- | --- | --- | --- | --- |
| *data berikut* / *dari data berikut* | course 3 (ITB, UI1, UI2) | – | 0 | the course introduces numbers as *data* (16); the pilot says *data* 1 |
| *data yang diperoleh adalah sebagai berikut* | course 1 (ITB); *sebagai berikut* 8 | – | 0 | – |
| *Data berikut diperoleh dari reaksi …* | course 1 (UI1) | *Pengukuran OH + CH₄ … juga dilakukan pada beberapa suhu* (10.4:9–11) | – | the pilot's frame is attested too: *Pengukuran … dilakukan dalam …* (ITB 1) |
| *diukur pada beberapa konsentrasi* | course 1 (UI1); *diukur* 4 | *tetapan laju … yang terukur adalah …* (10.4:175); *Tetapan laju yang terukur pada suhu itu* (10.4:408) | *terukur* 5 (+8 str) | *terukur* 0 in course; *yang diukur* is the verb form |
| *Berikut data tetapan laju (k) … pada dua suhu berbeda* | course 1 (ITB exercise) | *Dengan metana dari tabung gas A, tetapan laju … yang terukur adalah* (10.4:175) | – | ITB opens an exercise with *Berikut data …* |
| *dengan mengukur nilai k pada beberapa temperatur* | course 1 (UI1) | *tetapan laju yang diukur pada beberapa suhu* (10.4:17) | – | close |
| *Data ini menunjukkan bahwa …* | course 2 (UI1) | – | 0 | for drawing a conclusion from data |
| *Gambar n menunjukkan …* / *Pada gambar (tersebut) terlihat bahwa …* | course 3 / 2 (UI1) | *Gambar … menunjukkan grafik semacam itu* (10.4:79); *seperti ditunjukkan oleh ekor distribusi …* (10.4:25–26) | – | the pilot's *Gambar … menunjukkan* matches; *Pada gambar terlihat bahwa* is the course's way to read a figure |
| *hasil evaluasi* (pilot) | course 0, WP 0 | *Ekspresi Arrhenius hasil evaluasi …* (10.4:403, 453, 478; practice:17, 42, 55, 60) | 10 / 0 / 4 | no counterpart; native reader (`term_use.md`) |

## 4. Statements about a temperature change

| Corpus frame | Search | Pilot 1 wording | Pilot | Note |
| --- | --- | --- | --- | --- |
| *bila temperatur dinaikkan* | course 3 (UI1 1, UI2 2) | *jika suhu kedua reaksi dinaikkan sebesar 10 K* (practice:7) | – | match |
| *dengan naiknya temperatur* | course 3 | *seiring kenaikan suhu* (10.4:6, 25) | *seiring* 2 | *seiring* 0 in course |
| *dengan kenaikan temperatur*; *setiap kenaikan 10 °C* | course 2 (UI1) | *Untuk kenaikan 10 K yang sama* (10.4:244) | *kenaikan suhu* 2 | match |
| *ketika temperatur meningkat* | course 2 (ITB, UI1) | *ketika T naik* (10.4:45); *ketika suhu naik* (10.4:461) | *suhu/T naik* 2+ | the course has 0 *naik* for temperature as a finite verb; it writes *meningkat*, *dinaikkan*, or the noun *kenaikan* |
| *pada temperatur yang lebih tinggi* | course 1 (UI1) | *pada suhu yang lebih tinggi* (10.4:255) | 1 (+2 sol) | match |
| *makin tinggi temperatur, makin cepat …* | *makin/semakin* course 14 (UI) | *bilangan … yang makin besar ketika T naik* (10.4:45) | 1 | the course states a trend as *makin …, makin …* |
| *bila temperatur berubah* / *berubah dengan temperatur* | course 1 / 2 | *berubah dengan suhu* (10.4:141, 445, …) | 6 | match |
| *pengaruh temperatur pada …* | course 2 (ITB, UI1 caption) | *Pengaruh Pemanasan Kecil pada Tetapan Laju* (10.4:226) | – | the frame matches; *pemanasan* is 0 in course |
| *pemanasan / dipanaskan* (pilot) | course 0 | *suatu pemanasan tertentu* (10.4:229); *pemanasan dari T₁ ke T₂* (10.4:237); *jika gas dipanaskan dari … ke …* (practice:58); opener:6 | 4 / 1 / 2 | "warming" as a noun is English; the course turns it into *kenaikan temperatur* |
| *bersama suhu* (pilot) | course 0 | *Naik bersama Suhu* (10.4:20); *naik bersama suhu* (10.4:449–450); *bertambah bersamanya* (10.4:26–27) | 3 | calque of "with temperature" |

## 5. How much faster: statements with *kali*

| Corpus frame | Search | Pilot 1 wording | Pilot | Note |
| --- | --- | --- | --- | --- |
| *(hampir) dua kalinya untuk setiap kenaikan 10 °C* | course 1 (UI1) | *menjadi dua kali laju semula setiap kali suhu naik 10 K* (10.4:233–234) | – | the course states the rule in eight words |
| *menjadi n kali lebih cepat* | course 1 (ITB) | *menjadi n kali nilai semula* (10.4:247–248, 253–254); *menjadi n kali laju semula* (10.4:250; opener:7) | *semula* 6 / 1 / 4 (+4 sol) | *semula* 0 in course; R46 chose *semula* to avoid the "n times faster" ambiguity, which the native reader should weigh |
| *berapa kali laju reaksi akan meningkat* | course 1 (ITB exercise) | *Nilai k menjadi berapa kali nilai semula jika …* (practice:57–58) | 1 | the ITB question is the direct model |
| *laju menjadi 2x, 3x …*; *dilipatgandakan 2x* | course *nx* 9, doubling verbs 3 (UI1) | – | 0 | the slide register; not for the book |
| *dua kali laju pembentukan …* | course 2 (UI1, UI2) | *tetapan laju pada [T_hi] adalah n kali tetapan laju pada [T_lo]* (10.4:11–12) | – | match: a plain ratio with *adalah n kali* |
| *kali lipat* | course 0, WP 0 | – | 0 | R46 bans it; the corpus agrees |

## 6. Collisions that lead, or do not lead, to reaction

| Corpus frame | Search | Pilot 1 wording | Pilot | Note |
| --- | --- | --- | --- | --- |
| *harus bertumbukan supaya terjadi reaksi* | course 3 (UI1 1, UI2 2) | – | 0 | – |
| *tumbukan … menghasilkan (produk) reaksi* | course 8 | – | 0 | – |
| *hanya sebagian kecil dari tumbukan yang menyebabkan reaksi* | course 1 (UI1); *tumbukan … menyebabkan* 4 | *Sebagian besar pertemuan … berakhir dengan keduanya saling menjauh lagi tanpa berubah* (10.4:22–23) | – | *pertemuan* 0, *berakhir* 0, *menjauh* 0 in course; the course states the same fact from the other side |
| *tidak semua tumbukan menghasilkan produk reaksi* | course 1 (UI2) | (same place) | – | a shorter alternative |
| *tumbukan efektif* | course 9 (ITB 7, UI2 2) | – | 0 | ITB's name for a collision that reacts |
| *energi (kinetik) yang cukup / mencukupi* | course 5 | *tumbukan yang energinya cukup* (10.4:24–25) | – | the course puts *yang cukup* after *energi*; the pilot uses a *yang X-nya* clause |
| *bertumbukan dengan orientasi yang benar* | *orientasi yang benar/sesuai* course 5 | – | 0 | 10.4 does not discuss orientation |
| *energi … dipasok oleh tumbukan* (pilot) | course 0 (*dipasok* 0) | *energi yang hanya dapat dipasok oleh tumbukan* (10.4:24); *energi yang harus dipasok oleh suatu tumbukan* (10.4:27) | 2 | the course says the energy *berasal dari energi kinetik* of the colliding molecules (UI1 1) |

## 7. The energy barrier

| Corpus frame | Search | Pilot 1 wording | Pilot | Note |
| --- | --- | --- | --- | --- |
| *energi minimum (yang dibutuhkan / diperlukan)* | course 6, WP 2 | *tinggi penghalang energi antara reaktan dan produk* (10.4:16) | *tinggi penghalang* 2 | the course names the barrier as a minimum energy |
| *energi penghalang* | course 2 (UI1) | *penghalang* alone (10.4, 11×) | 11 (+3 str) | UI1's word; WP has *penghalang energi* 2 |
| *sama atau lebih besar dari (Ea)* | course 4 (UI) | – | 0 | the threshold condition |
| *energi tertinggi pada jalan reaksi*; *keadaan energi teratas* | course 1 each (UI1) | *puncak penghalang* (10.4:268–269; figure label) | 2 (+4 str) | *puncak* 0 in course |
| *memaksa molekul melewati keadaan …* | course 1 (UI1) | *melewati puncak penghalang* (10.4:268) | *melewati* 3 | the verb *melewati* matches |
| *melintasi / didaki* (pilot) | course 0 | *melintasi penghalang yang sama dari sisi yang lain* (10.4:265); *penghalang … yang harus didaki* (10.4:380–381, 471–472) | 3 | English image (climb, cross) |
| *untuk memutuskan ikatan* | course 13 (all forms of *putus*) | *ikatan harus meregang dan tersusun ulang* (10.4:23–24); *Pemutusan ikatan dinitrogen tetroksida* (10.4:378–379) | 5 | match |
| *energi penghalangnya adalah jumlah dari ΔE dan Ea* | course 1 (UI1, the reverse reaction) | *energi aktivasi reaksi balik … adalah tingginya di atas produk* (10.4:269–270) | – | the course states the reverse barrier as a sum of energies |

## 8. Other frames that recur in 10.4

| Corpus frame | Search | Pilot 1 wording | Pilot | Note |
| --- | --- | --- | --- | --- |
| symbols after an equation: *dimana k adalah …, Ea adalah …, R adalah …* | *X adalah* in such lists, course 15 | symbols defined inside the sentence (10.4:36–39); *dengan k₁ dan k₂ tetapan laju pada T₁ dan pada T₂* (10.4:169) | – | write *di mana* (EYD), not the course's *dimana*; with *dengan*, add *adalah* (memory) |
| *persamaan … diubah dalam bentuk logaritma naturalnya* | course 1 (UI1) | *Mengambil logaritma alami kedua ruas … menghasilkan* (10.4:56) | – | close; the course uses an impersonal passive |
| *diperoleh :* / *sehingga :* before a displayed equation | course 3 / 2 | *kita memperoleh* (10.4:62, 90) | *kita* 8 in 10.4 | course *kita* in prose 0 |
| *X disebut Y* | course 28 | *Grafik … disebut grafik Arrhenius* (10.4:78); *Memilih variabel baru … disebut linearisasi persamaan* (10.4:74–75) | 3 | prefer it for every definition |
| *Sebagai contoh …* / *misalnya* | course 14 | – | 0 | – |
| *Pada kebanyakan reaksi* | *kebanyakan* course 8 | *Pada sebagian besar reaksi* (10.4:15) | *sebagian besar* 3 | *sebagian besar* 0 in course (WP 8) |
| *Jadi …* to close a paragraph | course 7 (UI1 6) | *jadi ln k turun sebesar …* (10.4:105–106) | 1 | the course uses it more, at paragraph ends |
| *akan dipelajari* (what the chapter covers) | course 2 (UI1) | the opener hook (opener:4–8) | – | the plain opener frame |
