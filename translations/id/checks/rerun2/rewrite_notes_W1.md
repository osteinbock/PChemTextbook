# Rewrite notes, ID-W1 (rerun 2, step 4, 2026-12-01)

Files: `src/ch10_04.tex`, `src/ch10_opener.tex`, `src/ch10_04_practice.tex`, `src/ch10_04_solutions.tex`, rewritten in
place from the English meaning, with pilot 1 as the base for terms and markup. Rules: `spec/style_id.md` 0.3 and
`spec/termbase_id_pilot.md` 0.3. The first comment line of each file records the rewrite.

`python -I checks\rerun2\macro_diff.py` against HEAD: "protected items identical" for all four files (624, 16, 176 and
400 items). One protected item should change under the 0.3 term base but was left as it is (Doubt 1).

Build: `.\build_id.ps1 -Pilot -Sections 10.4 -NoHtml` (log `build_rerun2_W1_log.txt`), with the figure step and ID-W2's
strings as they stood at the time: exit 0, 0 English fallbacks, `id_pilot.pdf` PDF/UA-2 PASS, no overfull boxes or
undefined references in `id_pilot.log`. The new headings and the chapter title appear in the PDF. HTML not built; the
gate was not run.

Notes are in US English. "Old" is pilot 1; "new" is the rewrite. The quoted phrases are short.

## 1. Headings (R53), with back-translations for OS

| Where | English | Pilot 1 | Rerun 2 | Literal back-translation | Change of emphasis |
| --- | --- | --- | --- | --- | --- |
| Chapter 10 | Reaction rates and the steps behind them | Laju Reaksi dan Tahap-Tahap di Baliknya | Laju dan Mekanisme Reaksi | Rates and mechanisms of reactions | as the R53 table: "the steps behind them" becomes "mechanism" |
| Section | Activation energy and the Arrhenius plot | Energi Aktivasi dan Grafik Arrhenius | kept | Activation energy and the Arrhenius graph | none |
| Subsection 1 | Rate constants that climb with temperature | Tetapan Laju yang Naik bersama Suhu | Pengaruh Suhu terhadap Tetapan Laju | The effect of temperature on the rate constant | the image "climb" becomes the topic; the first paragraph says that k rises |
| Subsection 2 | A straight line in the inverse temperature | Garis Lurus terhadap Kebalikan Suhu | Penentuan Energi Aktivasi secara Grafik | Determining the activation energy graphically | names what the straight line is for; the line in 1/T is in the text |
| Subsection 3 | What a small warming does to a rate constant | Pengaruh Pemanasan Kecil pada Tetapan Laju | Perubahan Tetapan Laju pada Kenaikan Suhu Tertentu | The change of the rate constant for a given rise in temperature | "small warming" becomes "a given rise in temperature"; "small" is left to the text |
| Subsection 4 | One barrier seen from both sides | Satu Penghalang Dilihat dari Dua Sisi | Energi Aktivasi Reaksi Maju dan Reaksi Balik | Activation energies of the forward and reverse reactions | the image becomes what is seen |
| Subsection 5 | Plots that bend | Grafik Arrhenius yang Melengkung | Kelengkungan Grafik Arrhenius | The curvature of the Arrhenius graph | a *ke-an* noun for the *yang* clause |
| Example | The activation energy from two temperatures | Energi Aktivasi dari Dua Suhu | kept | Activation energy from two temperatures | none |
| Derivation | The two activation energies and the energy of reaction | Energi Aktivasi Reaksi Maju dan Balik serta Energi Reaksi | Hubungan Energi Aktivasi dengan Energi Reaksi | The relation of the activation energies to the energy of reaction | "two" no longer explicit (the subsection heading above names forward and reverse) |
| In practice | Methane in cold air | Metana di Udara Dingin | kept | Methane in cold air | none |

All are the R53 table's candidates. The five subsection headings differ in shape and head noun (*Pengaruh*,
*Penentuan*, *Perubahan*, *Energi Aktivasi*, *Kelengkungan*). The derivation title (*Hubungan … dengan …*) does not
repeat the head noun of the subsection above it.

## 2. ch10_04.tex, paragraph by paragraph

- **Key idea.** *sering naik seiring kenaikan suhu* → *sering meningkat dengan naiknya suhu*; *ln k yang diplot
  terhadap 1/T berupa garis lurus yang kemiringannya, −E_a/R, memberikan energi aktivasi* → *plot ln k terhadap 1/T
  menghasilkan garis lurus dengan kemiringan −E_a/R; energi aktivasi diperoleh dari kemiringan itu*.
- **Opening paragraph.** Split after "several temperatures". *padahal suhu mutlak hanya naik* → *meskipun suhu mutlak
  hanya meningkat* ("although"; R46 *meningkat x%*). *Pada sebagian besar reaksi, kepekaan ini* → *Pada kebanyakan
  reaksi, ketergantungan pada suhu ini*. The law that "turns rate constants into a straight line" → *Bila tetapan laju
  yang diukur pada beberapa suhu dibuat grafik menurut hukum yang sama, diperoleh garis lurus, dan tinggi penghalang
  itu dapat ditentukan dari kemiringannya* (the course frame *dibuat grafik*; the slope gives the height, as in the
  English).
- **Subsection 1, collisions.** *Sebagian besar pertemuan … berakhir dengan keduanya saling menjauh lagi tanpa
  berubah* → *Kebanyakan tumbukan … tidak menghasilkan reaksi: kedua molekul terpisah lagi tanpa berubah* ("unchanged"
  kept). *hal itu memerlukan energi yang hanya dapat dipasok oleh tumbukan yang energinya cukup* → *Untuk itu diperlukan
  energi, dan energi ini hanya dapat disediakan oleh tumbukan dengan energi yang cukup* (no *dipasok*, no *yang X-nya*;
  no definition of E_a added, and I did not add *berasal dari energi kinetik*, which the English does not say here).
  The figure reference moved first (*Seperti terlihat pada ekor distribusi Maxwell–Boltzmann dalam Gambar …*);
  *bertambah tajam seiring kenaikan suhu … tetapan laju ikut bertambah bersamanya* → *meningkat tajam dengan naiknya
  suhu, sehingga tetapan laju juga meningkat* ("steeply" kept as *tajam*). *dipasok oleh suatu tumbukan* → *disediakan
  oleh tumbukan*; *pertambahan itu* → *peningkatan itu*.
- **Arrhenius equation paragraph.** *dengan cara yang dirangkum oleh* → *dapat dinyatakan dengan*. After the display,
  the symbols are listed with *adalah* (R39a item 2): *$E_a$ adalah energi aktivasi …, dan $A$ adalah faktor
  praeksponensial …, yang juga disebut faktor frekuensi* (the English's "also called" kept, R13). *A memiliki satuan k*
  → *A memiliki satuan yang sama dengan satuan k*; *E_a/R adalah suatu suhu, dalam kelvin* → *E_a/R berdimensi suhu
  dan dinyatakan dalam kelvin*.
- **Positive E_a paragraph.** *menyatakan bahwa* → *menunjukkan bahwa*; *yang makin besar ketika T naik* → *dan
  bilangan itu makin besar dengan naiknya T*; *reaksi yang energi aktivasinya kecil* → *reaksi dengan energi aktivasi
  yang kecil*; *penghalang* → *penghalang energi*.
- **Subsection 2, log form.** *Mengambil logaritma alami kedua ruas … menghasilkan* → *Dengan mengambil logaritma alami
  kedua ruas …, diperoleh*; *kita memperoleh* → *diperoleh* (R10). *ln k berarti* → *ln k menyatakan*.
- **Math note 1.** *logaritma membalikkan fungsi eksponensial* → *logaritma adalah invers fungsi eksponensial* (the
  operation named); *berupa garis lurus* → *merupakan persamaan garis lurus*; *Memilih variabel baru … disebut* →
  *Pemilihan variabel baru … disebut*.
- **Arrhenius-plot paragraph.** Definition *X disebut \term{grafik Arrhenius}* kept; the figure sentence separate
  (*Gambar … menunjukkan grafik Arrhenius untuk …*). The canister sentence shortened (*pada setiap suhu dengan metana
  dari kedua tabung gas*); *Titik-titik itu terletak pada garis lurus* → *membentuk garis lurus* (CO §1: *terletak
  pada* 0). *Garis kuadrat terkecil … memiliki kemiringan* → *Pencocokan kuadrat terkecil … menghasilkan garis dengan
  kemiringan*. *kita memperoleh* → *diperoleh*; *Dengan mengeksponensialkan nilai itu (operasi yang membalikkan
  logaritma)* → *Dengan mengambil eksponensialnya (operasi kebalikan logaritma)*. *memberikan* → *menghasilkan* (twice).
- **Ruler paragraph.** *dapat dibaca dari grafik dengan penggaris* → *dapat ditentukan langsung dari grafik dengan
  penggaris* (test case; the ruler stays). *Memplot ln k terhadap T* → *Plot ln k terhadap T itu sendiri*. *Harga yang
  harus dibayar untuk garis lurus itu adalah sumbu yang suhunya berjalan terbalik, dengan titik terpanas di sebelah
  kiri* → *Akibatnya, suhu pada sumbu grafik yang lurus ini makin tinggi ke arah kiri, dan titik dengan suhu tertinggi
  berada di ujung kiri* (R39a item 5; "warmest point on the left" kept).
- **Figure 1 caption.** *Logaritma tetapan laju … terletak pada garis lurus terhadap 1/T, yang kemiringannya −E_a/R*
  → *Plot logaritma tetapan laju … terhadap 1/T menghasilkan garis lurus dengan kemiringan −E_a/R*; *diukur dengan
  metana* → *hasil pengukuran dengan metana*.
- **Third-graph paragraph.** *Logaritma tekanan uap yang diplot terhadap 1/T* → *Plot logaritma tekanan uap terhadap
  1/T*; *logaritma tetapan kesetimbangan* → *plot logaritma tetapan kesetimbangan*; *dari jenis ini* → *yang sejenis*.
- **IUPAC paragraph.** *Tidak ada yang menjamin bahwa* → *Tidak ada jaminan bahwa*, split into two sentences.
- **Math note 2.** *yang tidak lain adalah* → *yaitu*; *turunan ini adalah kenaikan relatif* → *turunan ini menyatakan
  kenaikan relatif*. Otherwise kept.
- **Two-point paragraph.** *Dengan menuliskan …, lalu mengurangkan …, ln A hilang* → *Bila Persamaan … dituliskan
  untuk T₂ dan untuk T₁, kemudian persamaan kedua dikurangkan dari persamaan pertama, suku ln A hilang*; *Karena
  selisih dua logaritma sama dengan logaritma hasil bagi, mengeluarkan faktor … menghasilkan* → *Selisih dua logaritma
  sama dengan logaritma rasio keduanya, sehingga dengan mengeluarkan faktor … diperoleh*; *dengan k₁ dan k₂ tetapan
  laju* → *dengan k₁ dan k₂ adalah tetapan laju*; *berbentuk sama dengan* → *mempunyai bentuk yang sama dengan*.
- **Example.** *yang terukur adalah* → *diukur sebesar* (one measurement, R44.6); *titik terdingin dan titik terpanas*
  → *suhu terendah dan suhu tertinggi*; *lalu bandingkan dengan* → *dan bandingkan hasilnya dengan*. Method: *lalu* →
  *kemudian*; the reason for e^(−x) put in parentheses. Answer: kept, except *Energi aktivasi … lebih tinggi daripada
  hasil pencocokan, dan A … lebih tinggi daripada hasil pencocokan* → the second *daripada hasil pencocokan* dropped
  (the reference is named once); *Setiap titik ujung membawa galatnya sendiri secara penuh* → *Galat masing-masing
  titik ujung terbawa sepenuhnya ke dalam hasil*; the long extrapolation sentence split at the semicolon. Your turn:
  *pengukuran terdingin dan terpanas memberikan* → *pengukuran pada suhu terendah dan tertinggi menghasilkan*.
- **Subsection 3 lead.** *juga memberi tahu kita seberapa besar suatu pemanasan tertentu mempercepat reaksi* → *Dari
  bentuk dua suhu … dapat juga dihitung seberapa besar reaksi dipercepat oleh kenaikan suhu tertentu*; *Kimia dasar
  sering meringkas jawaban itu menjadi satu aturan praktis* → *Kimia dasar sering merangkumnya dalam satu aturan
  praktis* (R39a item 5).
- **Misconception box.** Opener *Mudah sekali membawa aturan …* → *Mudah sekali menerapkan begitu saja aturan …*; the
  rule in the course form *laju setiap reaksi menjadi dua kalinya untuk setiap kenaikan suhu 10 K* (R43; was *menjadi
  dua kali laju semula setiap kali suhu naik*). *tanda minusnya terserap* → *tanda minus di depannya hilang*.
  *pemanasan dari T₁ ke T₂ mengalikan k dengan* → *bila suhu dinaikkan dari T₁ ke T₂, k dikalikan dengan*. *agar k
  menjadi dua kali nilai semula* → *agar k menjadi dua kalinya*. *hanya menjadi X kali nilai semula, dan … menjadi Y
  kali nilai semula … menjadi Z kali laju semula* → *Untuk kenaikan 10 K yang sama, … hanya menjadi X kali, dan … menjadi
  Y kali … menjadi Z kali* (R46: reference named once, no *semula*). Second paragraph: *hanya membuat k menjadi X kali
  nilai semula antara T₃ dan T₄* → *k hanya menjadi X kali bila suhu dinaikkan dari T₃ ke T₄* ("between" read as the
  rise from T₃ to T₄, as in the English computation).
- **Subsection 4 paragraph.** *Reaksi yang berjalan maju …; reaksi balik melintasi penghalang yang sama dari sisi yang
  lain* → *Reaksi yang berlangsung ke arah maju juga dapat berlangsung ke arah balik. Untuk reaksi yang hanya terdiri
  atas satu tahap, reaksi balik melewati penghalang yang sama, tetapi dimulai dari produk* (test case). *Hal ini
  digambarkan … diplot terhadap jalannya reaksi* → *Hal ini ditunjukkan pada Gambar … dalam bentuk profil energi,
  yaitu grafik energi molekul-molekul yang bereaksi terhadap jalannya reaksi*. *melewati puncak penghalang* → *melewati
  energi tertinggi di sepanjang jalannya reaksi* (term base row "top of the barrier": label only in figures). The two
  activation energies as energy differences: *selisih antara energi tertinggi itu dan energi reaktan / energi produk*
  (was "height of the top above"). *beda tinggi produk di atas reaktan* → *besarnya energi produk di atas energi
  reaktan*. "roughly" kept on E_a,f only, as in the English.
- **Figure 3 caption.** *tinggi satu penghalang yang dilihat dari kedua sisinya* → *tinggi penghalang yang sama, diukur
  dari reaktan dan dari produk*.
- **Derivation.** *Kita mengandaikan* → *Diandaikan* (R10 allows *kita* here; the impersonal form reads like the course
  texts). *Kedua ruas kita diferensialkan … lalu kita kalikan* → *Dengan mendiferensialkan kedua ruas … dan mengalikannya
  …, diperoleh*; *dengan baris terakhir memakai* → *dan baris terakhir diperoleh dengan menerapkan*. *yang aktivitas
  gasnya adalah* → *dengan aktivitas gas*. *Mengumpulkan faktor kedua … menghasilkan* → *Jika faktor kedua … dikumpulkan,
  diperoleh*. *suku-suku tetap yang turunannya nol* → *suku-suku tetap dengan turunan nol*. *Akhirnya, kita masukkan …,
  kalikan …, dan gunakan …* → passive *dimasukkan …, dikalikan …, digunakan, sehingga diperoleh*.
- **ΔU paragraph.** Split after "standard reaction internal energy" with *Jadi*; *tempat c_B/c° berperan sebagai
  aktivitas dan faktor … tidak pernah muncul* → *yang memakai c_B/c° sebagai aktivitas dan tidak pernah memuat faktor
  …*; *jika* → *bila*.
- **N₂O₄ paragraph.** Topic first: *Untuk disosiasi N₂O₄ ⇌ 2 NO₂, tetapan laju kedua arah reaksi telah diukur,
  sehingga reaksi ini dapat dipakai untuk memeriksa konsistensi Persamaan …*. First "evaluated" defined here (R39a item
  8): *tetapan laju reaksi maju antara T_lo dan T_hi yang direkomendasikan berdasarkan evaluasi data*; afterwards *Nilai
  yang direkomendasikan* (was *Nilai hasil evaluasi*). *selisihnya adalah* (would be) → *selisihnya akan sebesar*;
  *suku RT menjelaskan sebagian besar selisih itu* → *bagian terbesar selisih itu berasal dari suku RT* (*sebagian
  besar* avoided). *evaluasi data itu mengaitkan* kept (the evaluation as an act).
- **Endothermic paragraph.** *Puncak penghalang tidak mungkin terletak di bawah produk* → *Energi tertinggi di sepanjang
  jalannya reaksi tidak mungkin lebih rendah daripada energi produk*; *tanpa penghalang apa pun yang harus didaki* →
  *tanpa penghalang energi sama sekali* (test case).
- **Exothermic paragraph.** *memperlihatkan sisi lain dari Gambar* → *merupakan kebalikan dari keadaan pada Gambar*;
  *menempatkan penghalang reaksi balik pada* → *energi aktivasi reaksi balik menurut Persamaan … adalah*; *sisi kinetik
  dari tetapan kesetimbangan* ("kinetic face") → *cerminan kinetik dari tetapan kesetimbangan*.
- **Subsection 5, first paragraph.** *berupa garis lurus, tetapi … tidak lagi* → *lurus, tetapi … tidak lagi lurus*;
  *Ekspresi Arrhenius hasil evaluasi untuk …* → *Persamaan Arrhenius yang direkomendasikan untuk …*; *ekspresi itu
  memprediksi* → *persamaan itu memprediksi*; *Tetapan laju yang terukur* → *yang diukur*.
- **Three-parameter paragraph.** *Evaluasi itu juga memberikan ekspresi tiga parameter* → *Evaluasi data yang sama
  juga menghasilkan persamaan tiga parameter* (the antecedent kept explicit, the Chinese checker's finding 3);
  *Ekspresi ini mengikuti* → *Pada suhu rendah, persamaan ini mengikuti …, kemudian melengkung …*; *nilai terukur* →
  *nilai yang diukur*; *memberikan energi aktivasi lokal yang naik dari … menjadi …* → *diperoleh energi aktivasi lokal
  yang meningkat dari … menjadi …*.
- **Figure 2 caption.** *ekspresi tiga parameter hasil evaluasi* → *persamaan tiga parameter yang direkomendasikan*;
  *ekspresi Arrhenius hasil evaluasi* → *persamaan Arrhenius yang direkomendasikan*; *terukur pada* → *hasil
  pengukuran pada*.
- **Single-step paragraph.** *radikal hidroksil* → *radikal OH* (second mention in the section, R2a); *bertambah dengan
  suhu* → *meningkat dengan naiknya suhu*; *memberi tahu kita bahwa* → *menunjukkan bahwa*; *Hal itu* → *Hal ini*. The
  parallel-path sentence (ID-11) split in three: the rate constants add; *Pada suhu rendah, jalur dengan penghalang yang
  lebih tinggi dapat diabaikan, tetapi tetapan lajunya meningkat lebih cepat bila suhu dinaikkan, dan jika faktor A
  jalur itu lebih besar, jalur itu akhirnya mendominasi* (the condition "if its A is larger" kept; the barrier itself
  does not grow). *naik bersama suhu* → *meningkat dengan naiknya suhu*; *grafik saja tidak cukup untuk membedakan
  kasus-kasus ini* → *kasus-kasus ini tidak dapat dibedakan dari grafiknya saja*.
- **NO + O₃ paragraph.** *Ekspresi Arrhenius hasil evaluasinya … hanya direkomendasikan antara* → *Persamaan Arrhenius
  yang direkomendasikan untuk reaksi ini … hanya direkomendasikan antara* (the shared verb, R39a item 8);
  *lengkungan* → *kelengkungan*.
- **Negative E_a paragraph.** *Tetapan laju yang turun ketika suhu naik* → *Tetapan laju yang berkurang bila suhu
  dinaikkan*; *ekspresi hasil evaluasi* → *persamaan yang direkomendasikan*; *lalu naik lagi* → *kemudian meningkat
  lagi*; *penghalang yang harus didaki reaktan* → *penghalang energi yang harus dilewati reaktan* (test case); the
  second *Energi aktivasi negatif* → *Hal ini*; *tetapan laju yang terukur menggabungkan* → *tetapan laju yang diukur
  merupakan gabungan*.
- **In practice.** *Udara beberapa kilometer di atas permukaan tanah* → *Udara pada ketinggian beberapa kilometer*;
  *Ekspresi Arrhenius hasil evaluasi … memberikan* → *Persamaan Arrhenius yang direkomendasikan … menghasilkan*;
  *radikal hidroksil* kept (a box that stands alone, R2a). The R46 ratio sentences were already in the safe form and
  stay. Second paragraph: *Model-model itu memuat k sebagai fungsi suhu menurut ekspresi hasil evaluasi seperti ini …
  dan menerapkannya pada suhu setiap parsel udara* → *Dalam model-model itu, k dinyatakan sebagai fungsi suhu menurut
  persamaan yang direkomendasikan seperti ini, yang menggabungkan kumpulan pengukuran lain, dan diterapkan pada suhu
  udara di setiap tempat dan ketinggian* (R2b; the English's own sense of "evaluated" kept). *model iklim*, *model
  kualitas udara*, *troposfer atas* kept (R2b).

## 3. ch10_opener.tex

- **Title:** *Laju dan Mekanisme Reaksi* (R53).
- **Why it matters (now *Pendahuluan*, from `strings_id.py`).** Rewritten as a plain introduction (§9, RM 1): a lead
  sentence, the two half-lives as an example (*Sebagai contoh*), the methane case as its own sentence with the topic
  first, and what the chapter covers (*Dalam bab ini dibahas …*). Old → new: *Separuh dosis amoksisilin meninggalkan
  tubuh* → *keluar dari tubuh*; *pemanasan sebesar 56 K membuat laju reaksi … menjadi 2.8 kali laju semula* → *Untuk
  reaksi yang menghilangkan metana dari udara, kenaikan suhu sebesar 56 K membuat laju reaksi menjadi 2.8 kali* (R46
  opener row); *Hukum laju mengubah angka-angka seperti itu menjadi prediksi* → *hukum laju, yang memungkinkan
  angka-angka seperti itu diprediksi*; *tahap-tahap elementer di balik suatu reaksi* → *tahap-tahap elementer suatu
  reaksi* (no *di balik*). The three `\val` numbers unchanged.
- The lead sentence *Berbagai proses berlangsung dengan laju yang sangat berbeda* ("Various processes run at very
  different rates") states what the English "while" contrast implies. It says *proses*, not *reaksi kimia*, because
  the carbon-14 example is radioactive decay. It covers only the first two examples (the Chinese checker's finding 2);
  the methane example has its own sentence. See Doubt 4.
- **Before you start.** *garis lurus logaritma terhadap 1/T* → *garis lurus pada plot logaritma terhadap 1/T*.
  Otherwise kept.

## 4. ch10_04_practice.tex

- **Concept.** *tetapi reaksi pertama memiliki energi aktivasi yang lebih besar* → *tetapi energi aktivasi reaksi
  pertama lebih besar*; *Tetapan laju mana yang naik lebih banyak jika* → *Tetapan laju reaksi mana yang meningkat lebih
  banyak bila*.
- **Slope.** One long sentence split: *Garis kuadrat terkecil dicocokkan dengan tujuh hasil pengukuran … dari tabung
  gas B saja. Pada sumbu-sumbu Gambar …, garis itu melalui …* ("alone" kept as *saja*).
- **Ozone.** *ekspresi Arrhenius hasil evaluasi* → *persamaan Arrhenius yang direkomendasikan untuk reaksi ini*.
- **Pentoxide.** Kept (R46 ratio form); *tetapan lajunya* → *tetapan laju disosiasi itu*.
- **Double.** *tepat menjadi dua kali nilai semula antara T₁ dan T₂* → *tepat menjadi dua kalinya bila suhu dinaikkan
  dari T₁ ke T₂*; (b) *yang membuat k menjadi dua kali nilai semula antara …* → *energi aktivasi … yang membuat k
  menjadi dua kalinya dari … ke …*; *lalu jelaskan … dengan menyamakan penyebut 1/T₁ − 1/T₂* → *kemudian jelaskan …
  dengan menuliskan 1/T₁ − 1/T₂ dengan penyebut yang sama*.
- **Percent.** ID-10: *kenaikan relatif per kelvin tetapan laju …* → *kenaikan relatif tetapan laju … per kelvin*;
  *pemanasan yang membuat tetapan laju itu menjadi dua kali nilai semula* → *kenaikan suhu yang membuat tetapan laju itu
  menjadi dua kalinya*.
- **Balance.** *tetapan laju hasil evaluasi* → *tetapan laju yang direkomendasikan*; *memberikan* → *menghasilkan*;
  *(\ref… menunjukkan alasannya)* → *(alasannya ditunjukkan dalam \ref…)*; the second *dengan ΔrH° = …* → *; di sini
  ΔrH° = …*.
- **Smog.** *tetapan laju hasil evaluasi* → *tetapan laju yang direkomendasikan*; *Nilai k menjadi berapa kali nilai
  semula jika gas dipanaskan dari … ke …* → *Nilai k menjadi berapa kali jika suhu gas dinaikkan dari … ke …* (R46: the
  reference is in the question).
- **Challenge, local.** *Ekspresi tiga parameter hasil evaluasi* → *Persamaan tiga parameter yang direkomendasikan*;
  *Tunjukkan dari Persamaan* → *Tunjukkan dengan Persamaan*; *dari ekspresi Arrhenius k = …* → *dari persamaan
  Arrhenius yang direkomendasikan, k = …* (trap 6: not the bare general law); the agreement sentence starts with the
  temperature.
- **Challenge, pairs.** *tetapan laju …, dalam 10^… cm³ …, adalah* → *tetapan laju … yang diukur, dalam satuan 10^…
  …, adalah*; *lalu bandingkan* → *kemudian bandingkan*.

## 5. ch10_04_solutions.tex

- **Concept (b).** *hanya A yang lebih besar yang dapat memberinya tetapan laju yang sama* → *tetapan lajunya pada suhu
  itu hanya dapat sama dengan tetapan laju reaksi kedua bila A reaksi pertama lebih besar*; *kemiringan ln k* →
  *kemiringan plot ln k*.
- **Slope.** *Sepanjang sumbu dari … sampai …* → *Dari nilai sumbu … sampai …*; *dengan mengeksponensialkannya* →
  *dengan mengambil eksponensialnya*.
- **Ozone.** *Hasil ini sama dengan ekspresi hasil evaluasi* → *sama dengan persamaan yang direkomendasikan*.
- **Pentoxide.** *memberikan* → *menghasilkan*; *Jadi, di dalam penangas es disosiasi berlangsung lebih lambat* →
  *Jadi, bila didinginkan dalam penangas es, disosiasi menjadi lebih lambat* (R46 form "the larger quantity as
  subject" kept); *Ekspresi hasil evaluasi yang lengkap, dengan faktornya yang lemah* → *Persamaan lengkap yang
  direkomendasikan, dengan faktor lemah*.
- **Double.** *Menjadi dua kali nilai semula berarti* → *Tetapan laju menjadi dua kalinya berarti*; *Dengan menyamakan
  penyebut* → *Dengan penyebut yang sama*; *pemanasan yang sama* → *kenaikan suhu yang sama*; the last long sentence
  split; *agar k menjadi dua kali nilai semula* → *Agar k tetap menjadi dua kalinya*.
- **Percent.** *Agar k menjadi dua kali nilai semula* → *Agar k menjadi dua kalinya*; *diperlukan kira-kira ln 2 dibagi
  …* → *diperlukan kenaikan suhu kira-kira ln 2 dibagi …* (the English "it takes"); *K menjadi dua kali nilai semula
  kira-kira setiap 7 K* → *K menjadi dua kalinya kira-kira setiap kenaikan 7 K*. The comparison sentence was already
  in the R46 ratio form.
- **Balance.** *seperti halnya dinitrogen tetroksida* → *seperti pada dinitrogen tetroksida*.
- **Smog.** *Pemanasan ke … menurunkan tetapan laju sebesar sekitar …%* → *Bila suhu dinaikkan ke …, tetapan laju
  berkurang sekitar …%*.
- **Challenge, local.** *Mengalikannya dengan RT² … menghasilkan* → *Bila turunan ini dikalikan dengan RT² …,
  diperoleh*; *ekspresi hasil evaluasi menggabungkan* → *persamaan yang direkomendasikan menggabungkan*; the agreement
  sentence starts with the temperature; *ekspresi tiga parameter / Arrhenius memberikan* → *persamaan tiga parameter /
  persamaan Arrhenius yang direkomendasikan menghasilkan*; *memberikan tetapan laju yang terlalu rendah* →
  *menghasilkan tetapan laju yang terlalu rendah*.
- **Challenge, pairs.** *lalu dikalikan* → *kemudian dikalikan*; *pencocokan yang hanya melalui tujuh titik* →
  *pencocokan yang hanya memakai tujuh titik*; *memberikan* → *menghasilkan*.

Counts after the rewrite (four files): *semula* 0 (was 19), *ekspresi* 0, *hasil evaluasi* 0, *pemanasan/dipanaskan* 0,
*diplot/memplot* 0, *berupa garis lurus* 0, *seiring/bersama suhu* 0, *pertemuan* 0, *kita* 0 (was 8 in 10.4), *memberi
tahu* 0, *memberikan* 0, *sebagian besar* 0, *lalu* (as a word) 0, *terukur* 0 in prose, *parsel* 0, *didaki/melintasi*
0, *lebih* with *kali* 0.

## 6. Doubts

1. **Protected item not changed: `\term{faktor praeksponensial}`.** Term base 0.3 and R12 change the spelling to
   *faktor pra-eksponensial*. The word is inside `\term{}`, which `macro_diff.py` protects, so I left it and kept the
   two running-text uses (10.4, single-step paragraph; practice concept item) in the same old spelling, so the section
   stays consistent. The change is three edits: `src/ch10_04.tex` lines 39 and 452, `src/ch10_04_practice.tex` line 8
   (search *praeksponensial*). It changes one protected item (`term:{faktor praeksponensial}`), which then shows in
   `macro_diff.py` as the only difference. The decider or OS should approve it. The index (`\term` writes an index
   entry) and any strings that name the term should change at the same time.
2. **"Kebalikan" for a reciprocal value.** R39a item 8 replaces *kebalikan suhu* by the symbol and, for the reciprocal
   as a value, *nilai 1/T*. In the Example's Answer, "The inverse temperatures are …" stays *Kebalikan kedua suhu itu
   adalah …*, because *nilai $1/T$* would add one inline-math item. *kebalikan variansi* and *operasi kebalikan
   logaritma* are ordinary math words, not the banned term. If the fixer wants *nilai $1/T$* there, it is one added
   `$1/T$` (a protected item).
3. **Evaluated, defined once.** The definition (*yang direkomendasikan berdasarkan evaluasi data*) sits in the N₂O₄
   paragraph, the first "evaluated" in 10.4. The practice items and solutions use *yang direkomendasikan* without the
   definition (they stand alone in the solutions appendix). The In practice box gives the sense through "which combine
   other sets of measurements".
4. **Opener lead sentence.** *Berbagai proses berlangsung dengan laju yang sangat berbeda* adds a topic sentence the
   English does not write, as §9 asks (a plain introduction). Its content is the English "while" contrast. The
   fidelity checker should confirm it is acceptable. *Dalam bab ini dibahas* is the §9 frame for "Rate laws … and the
   elementary steps … explain".
5. **Opener: *laju reaksi … menjadi n kali*.** R46's opener row uses *laju reaksi*. The Chinese checker flagged the
   same choice in Chinese (rate against rate constant; the 2.8 is a ratio of rate constants, `ch10_04.tex` line 11).
   The English says the reaction is "2.8 times faster", which is equally loose. I followed R46; see §7.
6. ***menjadi dua kalinya bila suhu dinaikkan dari T₁ ke T₂*** for "doubles between T₁ and T₂" (practice item double,
   misconception box second paragraph "between T₃ and T₄"). The English numbers are computed for a rise from the lower
   to the higher temperature, so the direction is the English's meaning.
7. ***Diandaikan*** opens the derivation. R10 permits *kita* for an assumption; with no *kita* left in the section, the
   section has none at all. The book's voice is carried by *Perhatikan bahwa*, *Jadi*, *Akibatnya*, and reader address
   in Your turn.
8. ***cerminan kinetik*** for "the kinetic face" of the equilibrium constant, and ***bagian terbesar*** for "most of"
   the gap (a mass noun, where *kebanyakan* does not fit). Both are plain, but neither is attested in the course texts.
9. ***berdimensi suhu dan dinyatakan dalam kelvin*** for "is a temperature, in kelvins": the English says the quantity
   is a temperature; I said it has the dimension of temperature. Same meaning for a chemist.

## 7. English-source issues (R48, not fixed)

- **Source wording?** `book/src/ch10_opener.tex` lines 6–8: "a warming of 56 K makes the reaction that removes methane
  from the air 2.8 times faster". The number (`s104-b-ratio`) is a ratio of rate constants (`ch10_04.tex` lines 10–12).
  The rate is 2.8 times faster only at fixed concentrations. The Indonesian follows R46's opener row (*laju reaksi …
  menjadi n kali*); if the English says "the rate constant … 2.8 times larger", every edition follows.
- No other suspected errors in the four files.
