# Questions on the Indonesian pilot (questions_id.md)

2026-11-26, from ID-D, the decider (Claude Opus 5.5), after `termwork/research_norms.md` (ID-N),
`termwork/research_terms.md` (ID-T, 253 rows) and the pipeline report `checks/pipeline_report.md` (ID-P, 40 TODO
interface words). Belongs to `spec/style_id.md` (rules, cited R n), `spec/termbase_id_pilot.md` (terms) and
`spec/strings_glossary_id.md` (build and figure words). Part A is for OS: only what a non-speaker can decide from
evidence, each with options, one line of evidence, a recommendation and how sure I am; the recommendation is in use
until he decides. Part B is for the native reader next week. Part C lists English wording that the translation had to
interpret (R48). Same layout as `translations/zh/checks/questions_zh.md`, so the two pilots can be read side by side.

**Updated 2026-11-26 by ID-R** for rules 0.2 (after the external review, `checks/review_rules_gpt_disposition.md`):
Part A item 5 dropped (OS gave up the KBBI account; its words are B21); Part B reordered for a two-hour session, with
new items B21–B25 and the review's new evidence; counts below are those of term base 0.2.

## Summary

- **Rule file** (`style_id.md` 0.2): 59 numbered rules, R0–R58, plus R1a (protected identifiers) (R44 in six parts,
  R58 in seven), topic by topic parallel to the Chinese file; every rule a native speaker could overturn is marked
  [native]; four wait on Part A. 0.2 fixed the two points that had to be right before any translator prompt: *kita*
  or *kami* by who takes part (R10), and identifiers such as Psi4 1.11 never localized (R1a).
- **Term base 0.2**: 314 rows plus 23 traps. **Locked (approved; verified) 102**; approved but not verified 103;
  **provisional 109** (81 for the native reader, 16 of them verified; 28 with no source). Fewer locked rows than
  Chinese: thinner corpus for physical chemistry, KBBI's daily limit, PASTI entries often in unrelated domains.
- **Strings glossary 0.2** (0.1 as follows, plus the protected value keys and the tenfold label): every TODO of `strings_id.py` filled (all 40 fallbacks, plus part titles, Chapter 0 title,
  data-card heads and the HTML words that are not counted as fallbacks), the constants page of `strings_front.py`, the
  shared and 10.4 figure strings, alt texts and three long descriptions (placeholders checked by script: each once, no
  typed digit). ID-P's settings confirmed; one HTML word changed (*Daftar isi buku* for "Book contents").
- **Judgment calls**: the eight norm-versus-classroom pairs (Part A item 1); *Penurunan* for Derivation despite its
  second sense "decrease"; *laju rata-rata* for molecular speed against the classroom *kecepatan rata-rata*; item
  letters L and T; one watermark look for both pilots.

## Part A. Decisions for OS (4; still open, the recommendations are in use, provisional)

**1. The eight norm-versus-classroom choices** (`style_id.md` R12 table; each changes hundreds of sentences in the full
book)
By your principle (classroom form where the counts clearly favor it across several universities, official form named
once, marked for the native reader):

| Pair | Choice | Why, in one line |
| --- | --- | --- |
| field name | *Kimia Fisik* (KBBI's *kimia fisika* named once) | course and group names at UI, ITB (2024 curriculum: *Kimia Fisik*, *Praktikum Kimia Fisik*), ITS, IPB and UGM's courses say *fisik*; KBBI, Universitas Terbuka and UGM's lab say *fisika* |
| constant | *tetapan* (*konstanta* named once) | split (*tetapan laju* 11 groups, *konstanta laju* 13; UI and ITB chemistry lean *tetapan*, engineering *konstanta*), so the norm (PASTI, KBBI's chemistry sense) |
| reaction order | *orde satu, orde dua* (*orde pertama* named once) | 10 groups against 4; the glossary and Wikipedia write ordinals |
| reactant | *reaktan* (*pereaksi* named once) | 17 groups against 12; *pereaksi* is also "reagent" |
| temperature | *suhu* (*temperatur* named once) | 21 groups against 16, and the norm agrees |
| molecular speed | *laju rata-rata* | the classroom *kecepatan rata-rata* (4 groups) means "mean velocity", which is zero for a gas at rest |
| pre-exponential factor | *faktor praeksponensial* | four spellings in class, none prevailing; PASTI and the spelling rules give this one |
| Arrhenius plot | *grafik Arrhenius* | no noun in any course; *grafik* is the dictionary word for a graph; the glossary's *alur Arrhenius* means a groove or a story plot |

Every rejected form is standard Indonesian too: the choice is one form for the whole edition, not a correction (R12).

Options: (a) approve the table; (b) take the norm in every pair (the German-round approach); (c) take the larger count
in every pair, even where it is not clear (this would flip *tetapan* to *konstanta* by a narrow margin).
Recommendation: (a). Sure: medium; *tetapan*/*konstanta* is the closest call and the first question for the native
reader.

**2. Approve the Indonesian wording by its back-translation?** (PILOT sentence, translation line, title, subtitle,
part, chapter and section titles, feature names)
The tables with literal back-translations and the change of emphasis of each are in `style_id.md` §7 (titles) and §9
(feature names); the PILOT sentence is R54, with the same content as the Chinese one:

> Ini adalah terjemahan uji coba yang hanya mencakup bagian awal buku dan satu subbab. Terjemahan ini dibuat oleh agen
> kecerdasan buatan Claude dan belum dibaca oleh penutur asli bahasa Indonesia.
>
> "This is a trial translation that covers only the front part of the book and one section. This translation was made
> by Claude artificial-intelligence agents and has not yet been read by a native speaker of Indonesian."

Changes of emphasis worth your eye: the subtitle says "continually updated and adaptable" for "living, adaptable" (as
Chinese); Part II is "Chemical kinetics" (as Chinese); Section 10.4 says "Arrhenius graph"; "Preface" becomes the usual
*Kata Pengantar* ("foreword"); Derivation is *Penurunan*, a word that also means "decrease" (a capitalized, numbered
label is unambiguous, and it is the classroom word); "What the book is made of" is now *Susunan Buku Ini* ("how this
book is put together", 0.2; 0.1's *Isi Buku Ini* suggested a table of contents); A look back is "A brief look at
history"; Solutions in the back
matter are *Pembahasan* ("worked discussions"), so they stay apart from the worked example's step *Penyelesaian*;
item labels become L10.4 and T10.2 (*Latihan*, *Tantangan*), as Spanish changed C to R. Recommendation: approve; the
native reader reads them for tone. Sure: medium.

**3. Decimal comma for the edition, with the point build as a switch only?** (every number of the book)
Options: (a) comma edition, thin-space digit groups (12 400), never point groups; (b) point edition (identical to the
English); (c) comma with point groups (12.400), as the spelling rules prescribe for amounts in prose.
Evidence: the official spelling rules and the term-formation guide prescribe the comma; every Indonesian teaching
source opened prints it (8,314 in 10 files against 8.314 in 3); the point is the Indonesian thousands separator, so
"8.314" reads as eight thousand three hundred fourteen; the term-formation guide groups digits by spaces in tables.
Recommendation: (a) (pipeline default already). Sure: high on the comma; medium on spaces rather than points for
groups (point groups beside a book of English figures would be read either way).

**4. One watermark look for both pilots?** (cover and small-print page of both pilots, HTML start pages)
Options: (a) both pilots in the Indonesian look: the book's gold (E7DCC4), opaque, behind all text, 52°, 150 pt; (b)
both in the Chinese look: gray at 25% opacity, 35°, 170 bp, in front of the cover art; (c) leave them different.
Evidence: your brief says "large, light, behind the content"; the Indonesian mark is behind the text and its lowest
measured text contrast is 5.5:1; the Chinese mark is drawn in the foreground of the cover, so it lies on top of what is
under it, and its contrast is not measured in the same way. Recommendation: (a); the Chinese pipeline changes three
settings, the Indonesian none. Sure: medium-high (it is a matter of look; both are artifacts and neither is read aloud).

*Item 5 of 0.1 (a registered KBBI account) is dropped: OS gave up the account on 2026-11-26, because the site never
sent the password reset. The six words KBBI could not check go to the native reader (B21).*

## Part B. For the native reader (next week)

Ideally a physical chemist who teaches at an Indonesian university; about two hours. **Order of the session** (0.2,
after the external review, IDR-11):

1. **First hour: read the translated preface and Section 10.4 as whole texts** (item 20), with the cover, title page
   and box labels beside them as they are printed. This is the task term lists cannot replace.
2. **Then the decisions that change many sentences**: items 2 (*tetapan*/*konstanta*), 7 (speed words), 6 (*grafik
   Arrhenius* and its axis), 8 (fit, intercept, error bar), 11 (feature names), 12 and 22 (register, *kita*/*kami*),
   16 (quantitative phrasings).
3. **Then, if time allows, a short batch**: items 21 (the words KBBI could not check), 23–25 and the rest, and the
   term base filtered on "provisional (native)" (81 rows) and "provisional (no source)" (28).

The numbers below are kept from 0.1 so that flags can cite them.

1. **Name of the field.** *Kimia Fisik* (chosen; UI, ITB, ITS, IPB course names) or *Kimia Fisika* (KBBI, Universitas
   Terbuka, the UGM laboratory)? Is either old-fashioned or regional?
2. ***Tetapan* or *konstanta*?** One word for every constant (rate, equilibrium, gas, Planck): *tetapan* chosen, with
   *konstanta* named once. Which do your students hear in lectures and expect in a textbook?
3. ***Reaktan* or *pereaksi*; *suhu* or *temperatur***, in running text and axis titles?
4. ***Orde satu / orde dua*** (chosen) or ***orde pertama / orde kedua*** in a textbook?
5. **Pre-exponential factor**: *praeksponensial* (chosen; PASTI and EYD), *pra-eksponensial* (Wikipedia) or
   *pre-eksponensial* (several lecturers)? And the fast pre-equilibrium: *kesetimbangan cepat* or *prakesetimbangan*?
6. **The Arrhenius plot and its axis**: *grafik Arrhenius* (chosen), *plot Arrhenius*, or the glossary's *alur
   Arrhenius*? Is *kebalikan suhu* natural for the axis "Inverse temperature, 1000 K/T"?
7. **Molecular speed**: *laju rata-rata* (chosen; "speed") or *kecepatan rata-rata* (common in notes, but "velocity" to
   a physicist)? *laju cahaya* for the speed of light?
8. **Slope, intercept, fit**: *kemiringan* (chosen) or *gradien*; *titik potong* or *intersep*; *pencocokan* or the
   English *fitting*; *garis kuadrat terkecil* for the least-squares line; *batang galat* for an error bar?
9. **Energy profile words**: *profil energi*, *penghalang energi* (not *sawar*), *puncak penghalang*, *jalannya
   reaksi* for the axis, *derajat kemajuan reaksi* for the extent of reaction ξ?
10. **The gas canisters** A and B: *tabung gas* (chosen) and the *tabung alir* (flow tube) in the same section: any
    confusion?
11. **Box names** (`style_id.md` §9): *Mengapa Ini Penting, Pengetahuan Prasyarat, Subbab, Gagasan Kunci, Rangkuman
    Bab, Penurunan, Contoh Soal* with *Strategi / Penyelesaian / Giliran Anda, Contoh Singkat, Miskonsepsi Umum, Dalam
    Praktik, Sekilas Sejarah, MATEMATIKA, Latihan dan Tantangan* with L and T, *(Konsep), (Keterampilan Matematika),
    Coba Sendiri, Pembahasan, Kata Pengantar*: natural for a university book? Does *Penurunan* as a box label read as
    "decrease" to anyone? Does any name match a known commercial textbook's feature name?
12. **Register**: *kita* for "we" in the chapters, the *di-* passive elsewhere, bare imperatives in exercises
    (*Hitung*, not *Hitunglah*), *Anda* wherever the English addresses the reader: right for students, or too formal or
    too stiff?
13. **Mathematics words**: *logaritma alami* (chosen; PASTI) or *logaritma natural*; *kaidah rantai* (chosen) or
    *aturan rantai*; *variansi* or *ragam*; *mendiferensialkan* for "differentiate"?
14. **Numbers**: decimal comma with groups by a thin space (12 400), never the point (12.400); four digits ungrouped
    (1721); semicolons between decimals in a list (0,50; 0,75); "5%" without a space; ranges 200–300 K. Do any of these
    look wrong in a science book?
15. **Units**: kJ mol⁻¹ with a space (the English form) where most Indonesian notes write kJ/mol; *molekul* inside units
    (cm³ molekul⁻¹ s⁻¹); *detik* or *sekon* for the second in spoken alt texts?
16. **Quantitative phrasings** (R46, 0.2): the rules now use only *menjadi n kali nilai semula*, *menjadi dua kali
    laju semula* and *rasio A terhadap B*, and avoid *kali lipat* and *n kali lebih cepat*. Do the chosen forms read
    naturally in the opener ("… makes the reaction n times faster") and in 10.4? The constants-page label *Energi per
    perubahan K dengan faktor sepuluh* (RT ln 10, "energy per tenfold change in K"): natural, or a better wording that
    keeps "K changes by a factor of ten"?
17. **Terms with no source, or one**: *tabung alir* (flow tube), *limit tekanan tinggi*, *suhu nominal*, *hasil
    evaluasi* (evaluated data or expressions), *ekspresi Arrhenius*, *benda ketiga* (third body), *aliran terhenti*,
    *lompatan suhu*, *energi aktivasi lokal*, *registri data*, *swaorganisasi*. With one source now: *parsel udara*
    (BMKG's meteorological glossary, May 2026 bulletin); *garis kuadrat terkecil* (ITB's geodesy course pairs
    *kuadrat terkecil* with "least squares"; would *garis hasil pencocokan kuadrat terkecil* read better in prose?);
    K_w: *tetapan ionisasi air* (chosen) or *hasil kali ion air* (reported by the external review from Badan Bahasa's
    1993 *Kamus Kimia: Kimia Fisika*; not opened here)?
18. **Translationese and Malay**: does the sample read like translated English (*di mana* as a relative, *dari* for
    every "of", *melakukan* + noun) or drift into Malaysian forms?
19. **Screen readers**: in NVDA (eSpeak Indonesian; NVDA 2026.1 lists Indonesian among its math speech languages) or
    Narrator (Andika), does a page tagged `lang="id"` read "8,314" as a decimal, and how are one grouped number
    (12 400), one negative value, ln[k/unit], the Arrhenius derivative and one letter subscript spoken? Record the
    reader and version, browser or PDF viewer, voice and math settings. Is "q indeks R" the right spoken form of a
    subscript?
20. **A read of Section 10.4 and the preface as whole texts**, for anything that sounds translated, old-fashioned,
    school-like or Malaysian. The German pilot's "Gipfel" was caught only by a native reader; term lists do not catch
    that kind of error. Back-translations in the rules help OS see emphasis; they do not show whether the Indonesian is
    idiomatic.
21. **Words KBBI could not check** (OS gave up the account; by eye): *titik potong* (intercept), *nilai terukur* and
    *terukur* (measured), *suhu mutlak* (absolute temperature), *metana*, *joule*, *praktik* (not *praktek*, in the box
    name *Dalam Praktik*). Standard spelling and the sense used here?
22. ***kita* and *kami*** (R10, 0.2): in the preface and the note to instructors the English "we" is the two authors,
    so the translation writes *kami* (*Pertama, kami menyusun spesifikasi …*); in the chapters *kita*. Does every
    *kami* and *kita* match who did the work, and does the front matter's *Anda* sound right?
23. **Titles and labels in context**: *Penurunan 10.1* as a numbered box label (counts of *penurunan* include
    "decrease", so they do not validate the label); *Tetapan Laju yang Naik bersama Suhu*, or a wording with *seiring
    kenaikan suhu*; *Pengaruh Pemanasan Kecil pada Tetapan Laju* (does *pemanasan kecil* say "a small rise in
    temperature"?); *Susunan Buku Ini* for "What the book is made of" (the files and the build).
24. **Publishing and surface-science words in their sentences**: *diatak* (typeset), *anggaran halaman* (page
    budget), *cakupan oksigen* (oxygen coverage), *buta warna* against *defisiensi penglihatan warna* (does *buta
    warna* also cover partial deficiency?).
25. **Two term-base choices that go against PASTI**: *Jari-jari Bohr* (chosen; PASTI [Fisika] *radius Bohr*); and
    *… terhadap …* for "y plotted against x" (lecturers' notes write *lawan* and *dengan*: *plot ln K lawan 1/T*,
    *grafik hubungan antara ln k dengan 1/T*). Hyphenation: *tum-buk-an* (now set by EYD's affix rule), and any other
    bad break in the pilot PDF.

**Added 2026-11-26 by ID-F2** from ChatGPT's review of the built pilot (`checks/review_pilot_gpt.md`, ID-05 to ID-13;
disposition in `checks/review_pilot_gpt_disposition.md`). The suggestions are not applied; each is a question with the
current and the suggested form. Page numbers are those of the pilot PDF.

26. **Opening sentence of the preface** (ID-05; PDF p. 6, iv; `src/frontmatter_preface.tex:12–13`; English "why
    chemical change goes the way it does, how fast it gets there, and what molecules are doing along the way").
    Now: *Kimia fisik menjelaskan mengapa perubahan kimia berjalan ke arah yang ditempuhnya, seberapa cepat perubahan
    itu mencapai keadaan akhirnya, dan apa yang dilakukan molekul di sepanjang jalan.* Suggested: *… mengapa perubahan
    kimia berlangsung ke arah tertentu, seberapa cepat perubahan itu mencapai keadaan akhirnya, serta apa yang terjadi
    pada molekul selama proses itu.* Does *ke arah yang ditempuhnya* sound circular, and *di sepanjang jalan* too
    literal? The suggestion also turns "what the molecules are doing" into "what happens to the molecules": keep the
    molecules as the actors if possible.
27. ***hitungan pemakaian*** (ID-06; PDF p. 7, v; `src/frontmatter_preface.tex:103`, usage counts in course materials).
    Now: *hitungan pemakaian dalam bahan kuliah*. Suggested: *frekuensi penggunaan istilah dalam bahan kuliah*. Is the
    current phrase clear, or translated?
28. **Heading of 10.4.1** (ID-07; PDF p. 11; English "Rate constants that climb with temperature"; also item 23). Now:
    *Tetapan Laju yang Naik bersama Suhu*. Suggested: *Tetapan Laju yang Meningkat seiring Kenaikan Suhu*.
29. **Heading of 10.4.2** (ID-08; PDF p. 11; English "A straight line in the inverse temperature"). Now: *Garis Lurus
    terhadap Kebalikan Suhu*. Suggested: *Hubungan Linear antara ln k dan 1/T*, or a form that keeps *kebalikan suhu*.
    Does *terhadap* read as "a line against temperature"? (A symbol in a heading also changes the bookmark and the
    contents line; prefer words if the meaning holds.)
30. **Heading of 10.4.4** (ID-09; PDF p. 13; English "What a small warming does to a rate constant"; also item 23).
    Now: *Pengaruh Pemanasan Kecil pada Tetapan Laju*. Suggested: *Pengaruh Kenaikan Suhu yang Kecil terhadap Tetapan
    Laju*.
31. **Word order in L10.28** (ID-10; PDF p. 16; `src/ch10_04_practice.tex:36`). Now: *tentukan kenaikan relatif per
    kelvin tetapan laju OH + CH₄ pada 298 K*. Suggested: *tentukan kenaikan relatif tetapan laju OH + CH₄ per kelvin
    pada 298 K* (the head noun next to its dependent).
32. **The parallel-pathway sentence** (ID-11; PDF p. 14; `src/ch10_04.tex:447–449`, already corrected once, E6). Now:
    *Tetapan laju kedua jalur itu kemudian dijumlahkan, dan tetapan laju jalur yang penghalangnya lebih tinggi, yang
    dapat diabaikan pada suhu rendah, bertambah lebih cepat ketika dipanaskan dan, jika A-nya lebih besar, akhirnya
    mendominasi.* Suggested: two sentences, for example *Tetapan laju kedua jalur itu kemudian dijumlahkan. Pada suhu
    rendah, jalur yang penghalangnya lebih tinggi hampir tidak berperan; tetapan lajunya bertambah lebih cepat ketika
    dipanaskan dan, jika A-nya lebih besar, jalur itu akhirnya mendominasi.* (the reviewer's idea; the Indonesian
    here is ID-F2's draft of it, from memory, not verified). Is the current sentence too heavy?
33. ***mengerjakan penelitian pascasarjananya*** (ID-12; PDF p. 5, iii; `src/frontmatter_authors.tex:31`, English
    "conducted his graduate research"). Suggested: *melakukan penelitian pascasarjana*. Which collocation is natural?
34. ***cakupan oksigen*** (ID-13; PDF p. 4, ii; `src/frontmatter_copyright.tex:59–61`, the cover note; also item 24).
    Suggested: explain it once, for example *fraksi permukaan yang ditempati oleh oksigen*. Is *cakupan oksigen* the
    surface-science term a reader knows, or does it need the gloss?

## Part C. English wording the translation interprets (R48; for the English candidate list, not fixed in Indonesian)

1. **"about #21 times above the line"** (long description of the figure `fig-ch10-arr-curved`, `s104-fig2-long` in
   `book/compute/ch10/ch10_04.py`): on a logarithmic axis, "times above" can be read as a distance in ln k. The
   Indonesian states the meaning the section supports, that the measured k is about #21 times the k of the line (as the
   Spanish and Chinese editions did). Flag: "source wording?". Same item as the Chinese Part C 1.

No suspected source error was found while writing the rules; the translator and the fidelity checker report any under
R48.
