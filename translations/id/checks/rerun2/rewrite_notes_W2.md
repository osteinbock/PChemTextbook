# Rewrite notes, ID-W2 (rerun 2, step 4): front matter, figure strings, NAMES

ID-W2 (Claude Opus 5.5), 2026-12-01. Rules: `spec/style_id.md` 0.3 (R39a above all), `spec/strings_glossary_id.md`
0.3 §1b and §3, `spec/termbase_id_pilot.md` 0.3. Nothing was built (ID-W1 owns the build).

## Checks run

- `python -I checks\rerun2\macro_diff.py` on the three front-matter files: "protected items identical" each.
- A wider token diff against HEAD (every control sequence; the arguments of `\path`, `\url`, `\verb`, `\en`, `\emph`;
  every digit string). The only difference is the intended one: `\emph{Mengapa Ini Penting}` → `\emph{Pendahuluan}` in
  the preface.
- `strings/ch10_04.py`: keys of FIG, CSV and VALUES unchanged; every value keeps the same `#n` placeholders and the
  same line breaks as HEAD; TIKZ and TIKZ_KEEP unchanged; no `%`, `&` or stray `#`. Alt texts with numbers filled:
  fig1 141, fig2 148, fig3 144 characters (limit 150). `py_compile` passes for `strings/ch10_04.py` and `strings_id.py`.
- Line endings stay LF, as in HEAD.

## `src/frontmatter_preface.tex`

| Old | New | Why |
| --- | --- | --- |
| *mengapa perubahan kimia berjalan ke arah yang ditempuhnya, … dan apa yang dilakukan molekul di sepanjang jalan* | *mengapa suatu perubahan kimia berlangsung ke arah tertentu, seberapa cepat keadaan akhirnya tercapai, dan apa yang terjadi pada molekul selama perubahan itu* | ChatGPT ID-05: circular clause and literal journey image (R39a item 5) |
| *Kimia fisik juga merupakan mata kuliah tempat banyak mahasiswa … pertama kali menjumpai kalkulus* | *Dalam mata kuliah ini pula banyak mahasiswa kimia untuk pertama kalinya memakai kalkulus* | topic first; *menjumpai* is "meet" |
| *Di luar mengajarkan pokok bahasannya* | *Selain mengajarkan materinya* | "beyond" calque |
| *Edisi cetaknya adalah PDF bertag yang setiap persamaannya disimpan …* | *Edisi cetaknya berupa PDF bertag yang menyimpan setiap persamaan sebagai MathML, sehingga persamaan itu dapat dibacakan oleh pembaca layar …*; HTML in its own sentence | *yang X-nya* (R39); split a long sentence (R38) |
| *demi kontras dan dengan memperhatikan pembaca yang memiliki defisiensi penglihatan warna* | *dengan memperhatikan kontras serta pembaca yang mengalami gangguan penglihatan warna* | plainer (see doubts) |
| *Nilai yang disebut terukur … mencakup pula data acuan hasil evaluasi* | *Nilai yang dalam buku ini disebut hasil pengukuran juga mencakup data acuan yang direkomendasikan* | R2b and R39a item 8 (*hasil evaluasi* out; *terukur* only in labels) |
| *yang paling sering menghalangi mahasiswa dari pokok bahasannya adalah matematika* | *yang paling sering menghambat mahasiswa dalam mempelajari kimia fisik adalah matematikanya, bukan kimianya* | "stands between students and the subject" as a plain statement |
| *seni membuat perkiraan* | *keterampilan membuat perkiraan* | "the art of the estimate" is an English idiom |
| *sehingga tidak seorang pun perlu membuka lampiran* | *sehingga pembaca tidak perlu membuka lampiran* | plainer; same claim |
| *\emph{Mengapa Ini Penting}* | ***\emph{Pendahuluan}*** | style_id §9, glossary §1b (the only box name 0.3 changed) |
| *menunjukkan strategi dan jawaban, lalu ditutup dengan soal serupa untuk Anda coba* | *menunjukkan strategi dan penyelesaiannya, kemudian diakhiri dengan soal serupa untuk Anda kerjakan* | the box's own step names (§9); *kemudian* for *lalu* |
| *menyebutkan gagasan yang pernah dipegang banyak di antara kita* | *mengangkat anggapan yang dulu juga diyakini banyak di antara kita sebelum kita memahami yang benar* | *kita* kept (R10: people in general) |
| *soal Latihan yang konseptual dan numerik* | *soal Latihan, baik konseptual maupun numerik,* | standard pairing |
| *sekaligus merupakan eksperimen* | *juga merupakan eksperimen* | "also" |
| *penulis manusia dan satu tim agen* | *seorang penulis bersama satu tim agen* | |
| *lambat berubah, dan sulit diadaptasi untuk* | *lambat diperbarui, dan sulit disesuaikan dengan* | |
| *cakupan dan anggaran halamannya* | *cakupan materi dan batas jumlah halamannya* | "page budget" calque (also in the instructors page) |
| *penulis menyusun draf* | *agen penulis menyusun draf* | "a writer" is an agent; *penulis* alone reads as the human author |
| *Penyunting kemudian menyelesaikan temuan mereka* | *Setelah itu, penyunting menindaklanjuti temuan mereka* | "resolved what they found": *menyelesaikan temuan* is a calque |
| *memutuskan pertanyaan yang dibiarkan terbuka oleh aturan* | *memutuskan persoalan yang tidak tercakup dalam aturan* | English image "left open" |
| *memakan waktu sekitar empat hari* | *selesai dalam waktu sekitar empat hari* | |
| *pemeriksanya menemukan banyak di antaranya* | *banyak di antaranya ditemukan oleh pemeriksa* | |
| *Misalnya, … mengikuti penguraian nitrogen dioksida* | *Sebagai contoh, … membahas penguraian nitrogen dioksida* | R39a item 2; "followed the decay" |
| *menjawab kedua tinjauan itu* | *menanggapi kedua tinjauan tersebut* | "answers" a review |
| *Versi-versi berikutnya akan dibangun di atas versi ini seiring pembaca dan dosen memperbaikinya* | *Versi-versi berikutnya akan dikembangkan dari versi ini, dengan perbaikan dari pembaca dan dosen* | "build on" image; *seiring* |
| *diterjemahkan dari versi~… edisi bahasa Inggris* | *diterjemahkan dari edisi bahasa Inggris versi~…* | word order |
| *hitungan pemakaian dalam bahan kuliah* | *frekuensi pemakaian istilah dalam bahan kuliah* | ChatGPT ID-06 |
| *Cetakan ini dibangun dengan titik desimal* | *Cetakan ini dibuat dengan titik desimal* | |

Kept: the PILOT statement *Terjemahan ini belum dibaca oleh penutur asli bahasa Indonesia*; the number-convention
sentences; the signature; every heading (R53 table, front-matter rows unchanged in 0.3).

## `src/frontmatter_instructors.tex`

| Old | New | Why |
| --- | --- | --- |
| *sekaligus, dapat memakan waktu* | *sekaligus dapat memakan waktu* | ChatGPT ID-04: the comma split subject and predicate |
| *Teksnya berupa \LaTeX{} di …, … dengan soal latihan dan pembahasannya di berkas terpisah* | *Teks buku ini ditulis dalam \LaTeX{} di …, satu berkas untuk setiap subbab; soal latihan dan pembahasannya disimpan dalam berkas terpisah* | |
| *Tidak ada angka dalam teks yang diketik dengan tangan* | *Tidak satu pun angka dalam teks diketik secara manual* | the old relative clause could attach "yang diketik" to *teks* |
| *mengubah suatu nilai di registri lalu menjalankan ulang skripnya akan memperbarui* | *jika suatu nilai di registri diubah dan skripnya dijalankan ulang, setiap angka … ikut diperbarui* | condition before result (R39a item 4) |
| *mengatak PDF bertag* | *menghasilkan PDF bertag* | *mengatak* is rare |
| *memeriksanya terhadap PDF/UA-2 dengan veraPDF* | *memeriksa kesesuaiannya dengan PDF/UA-2 menggunakan veraPDF* | "against" calque |
| *mengubah berkas … menjadi*; *penataan ulang pada layar* | *mengonversi …*; *penataan ulang tampilan pada layar* | |
| *Aturan-aturannya berupa teks biasa, yang ditulis baik untuk manusia maupun untuk model* | *Aturannya ditulis sebagai teks biasa, untuk dibaca oleh manusia dan juga oleh model* | |
| *\path{CLAUDE.md} adalah pintu masuknya* | *\path{CLAUDE.md} adalah berkas yang dibaca pertama kali* | "entry point" image |
| *harus dipertahankan … harus dihindari* | *perlu dipertahankan … perlu dihindari* | |
| *dijelaskan di \path{agents/}*; *Penulis menyusun draf* | *diuraikan di …*; *Agen penulis …* | |
| *Beberapa cara kerja berikut ternyata menentukan* | *Beberapa cara kerja berikut ternyata paling menentukan* | "made the difference" |
| list: *sebelum tugasnya, secara utuh, bukan dalam bentuk ringkasan*; *Kerjakan satu subbab setiap kali*; *setelah setiap perubahan* | *secara utuh dan bukan sebagai ringkasan*; *Kerjakan subbab satu per satu*; *setiap kali ada perubahan* | calques; imperatives stay bare (R11) |
| *Model membuat kesalahan dengan penuh keyakinan* | *Model bahasa membuat kesalahan dengan penuh keyakinan* | |
| *Tetapkan manusia sebagai penyunting …; periksa … terhadap sumbernya* | *Tetapkan seseorang …; cocokkan … dengan sumbernya* | |
| *Kesalahan dan saran dikirim ke daftar Issues* | *Kesalahan dan saran dapat dilaporkan melalui daftar Issues* | |
| *Edisi daringnya ada di* | *Edisi daring tersedia di* | |
| *di bawah lisensi CC~BY~4.0*; *tautan terhadap lisensi* | *dengan lisensi CC~BY~4.0*; *tautan ke lisensi* | calques |

Kept: the R54.4 sentence on `translations/id/` (wording touched only: *serta*, *ada di*).

## `src/frontmatter_authors.tex`

| Old | New | Why |
| --- | --- | --- |
| *mengerjakan penelitian pascasarjananya di* | *melakukan penelitian pascasarjana di* | ChatGPT ID-12; no new degree inferred |
| *dengan penerapan yang terbentang dari biofisika sampai* | *dengan penerapan mulai dari biofisika sampai* | "ranging" image |
| *lalu disempurnakan agar mengikuti instruksi dan menalar masalah langkah demi langkah* | *kemudian disempurnakan agar dapat mengikuti instruksi dan memecahkan masalah dengan bernalar langkah demi langkah* | |
| *dapat bekerja dengan hingga sekitar satu juta token* | *dapat mengolah sampai sekitar satu juta token* | |
| *memakai alat perangkat lunak* | *memakai perangkat lunak* | "software tools" doubled |

The photo alt text is unchanged.

## `strings/ch10_04.py`

Values follow glossary 0.3 §3, except where noted.

| Key | Old | New |
| --- | --- | --- |
| FIG `Inverse temperature, #0 K/$T$` | *Kebalikan suhu, #0 K/$T$* | *#0 K/$T$* (R58a) |
| FIG `three-parameter\nexpression` | *ekspresi\ntiga parameter* | *persamaan\ntiga parameter* |
| CSV `…three-parameter expression (#0–#1 K), extended`; `Local activation energy…, three-parameter` | *ekspresi tiga parameter* | *persamaan tiga parameter* |
| `s104-fig1-alt` | *Grafik … titik terukur … yang kemiringannya memberikan energi aktivasi* | glossary text: *Plot ln k terhadap 1/T … empat belas titik pengukuran terletak dekat garis lurus; dari kemiringannya diperoleh energi aktivasi.* (141) |
| `s104-fig1-long` | *kebalikan suhu*; *suhu itu sendiri*; *titik terukur*; *; kemiringannya #11* | glossary text, plus one change: *tersebar di sekitar garis dengan simpangan kira-kira #13 persen dalam k* (the bare *tersebar … kira-kira #13 persen* left the percent without a noun) |
| `s104-fig2-alt` | *Grafik …: kurva hasil evaluasi melengkung naik* | *Plot …: kurva yang direkomendasikan melengkung ke atas, …* (148) |
| `s104-fig2-long` | *kebalikan suhu*; *Sebuah pita*; *ekspresi Arrhenius hasil evaluasi*; *Ekspresi tiga parameter …, yang dicocokkan …, mengikuti …* (one long sentence); *titik terukur* | the glossary wording, with *Sebuah* dropped (R39), *Garis lurus persamaan itu* for *Garis lurusnya*, the fitted-curve sentence split in two (*… dicocokkan dengan data pengukuran … dan digambar melampaui rentang itu. Kurva ini mengikuti …*), *dengan nilai k sekitar #21 kali nilai k menurut garis* |
| `s104-fig3-alt` | *energi naik …, lalu turun* | *energi meningkat …, kemudian turun* (144) |
| `s104-fig3-long` | *Energi digambarkan ke atas terhadap jalannya reaksi, tanpa skala*; *lalu*; *dan menandai energi aktivasi …* | *Sumbu vertikal adalah energi dan sumbu horizontal adalah jalannya reaksi, tanpa skala* (the image "plotted upward" stated as the axes, as fig1 and fig2 begin); *kemudian*; *yaitu energi aktivasi reaksi maju/balik* (glossary) |

Unchanged: labels with *terukur* (R39a item 8 keeps it in labels and CSV heads), *puncak penghalang* (TikZ), *tujuh*,
*empat*, TIKZ, TIKZ_KEEP.

## `strings_id.py`: NAMES changes

- `NAMES["Why it matters"]`: *Mengapa Ini Penting* → ***Pendahuluan*** (glossary 0.3 §1b; style_id §9). The HTML
  opener label (`_UI`) and the generated macros take it from NAMES.
- No other NAMES entry differs from glossary 0.3 §1b, so nothing else changed.

## Doubts and items for others

1. **"cakupan oksigen" (ChatGPT ID-13) is not in my files.** It is in `src/frontmatter_copyright.tex` lines 59 and 61
   (the cover explanation), which the brief excludes. Whoever owns that file should take the suggestion (*fraksi
   permukaan yang ditempati oksigen* once).
2. **`_UI` in `strings_id.py` still has *Data yang diplot dalam gambar*** (two HTML strings; glossary §1d "approved").
   R39a avoids *diplot* in prose; this is an interface string, and the glossary did not change it, so I left it.
   Candidate: *Data pada gambar*. For the decider.
3. ***gangguan penglihatan warna*** for "color-vision deficiencies" (was *defisiensi penglihatan warna*). Memory, not
   verified: the usual Indonesian phrase; *buta warna* would narrow it. [native]
4. ***data acuan yang direkomendasikan*** for the preface's "evaluated reference data" applies R39a item 8 outside
   10.4. NIST's fluid properties are recommended reference values, so the sense holds; R39a's one-time definition
   (*yang direkomendasikan berdasarkan evaluasi data*) is in 10.4, not here.
5. ***agen penulis*** (preface and instructors) makes explicit that the "writer" is an agent; the English context
   says so, but the English word is just "writer".
6. **"Tentang Terjemahan Ini"** still says only that terms were chosen from KBBI, PASTI, EYD and course-material
   counts. Rerun 2 also compared sentence frames with course texts; I did not add that, since R54.3 lists what to
   say and the sentence would be new content. OS may want it.
7. **English-source notes (not fixed):** none found in these three files or the figure strings. The preface's
   "page budget" and "art of the estimate" are idioms, not errors.
