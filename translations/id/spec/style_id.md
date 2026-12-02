# Style and format rules for the Indonesian pilot (style_id.md)

Version 0.3.1 (2026-12-02; 0.3 of 2026-12-01 by ID-R, rerun 2), for the pilot: cover, front matter, Chapter 10 opener and Section 10.4.
Version 0.1 by ID-D, the decider (Claude Opus 5.5); 0.2 (2026-11-26) and 0.3 by ID-R, the reviser (Claude Opus 5.5).
Written in English so that OS can read it without reading Indonesian; Indonesian appears only for the Indonesian forms.

**Changes in 0.3.1** (2026-12-02, main session, OS approved). *temperatur* replaces *suhu* everywhere in the Indonesian, with the compounds the course texts use: *temperatur absolut* (not *temperatur mutlak*, 0 hits in any source) and *temperatur ruang* (UI writes it; *temperatur kamar* 3 hits). Reason: a native reader, an Indonesian chemist trained in Singapore, found *suhu* casual and expected *temperatur*. The research-university course texts agree (UI 47 : 1; ITB 6 : 4, its *suhu* only in exercises); the wider count for *suhu* (849 : 277) comes mostly from teacher-training and open-university material. KBBI and PASTI still prefer *suhu*; both words are standard. The prescribed forms below are switched; quotations of earlier text and the 0.3 notes keep *suhu*.

**Changes in 0.3** (2026-12-01, ID-R, step 3 of `checks/rerun2_plan.md`). A native Indonesian chemist found pilot 1
"stiff and uncommon" (`checks/rerun2/feedback_inputs.md`). Step 2 (ID-M) compared it with Indonesian course texts:
`checks/rerun2/term_use.md` ("TU"), `checks/rerun2/collocations.md` ("CO"), and the internal passages of
`checks/rerun2/register_model.md` ("RM", gitignored). Its finding: the stiffness is English sentence shapes and images,
not the formal vocabulary. *dapat* : *bisa* is 43 : 0 and *tetapan laju* : *konstanta laju* 35 : 0 in the course texts,
so R8, R9 and trap 2 stay. The Chinese second pass (`translations/zh/spec/style_zh.md` 0.3.1) is the pattern, adapted.

- **R39a new: register.** The field's sentence frames and collocations over the English image. Passive *di-* and
  impersonal frames where lecturers use them, *kita* only for shared reasoning. Topic before comment. English
  metaphors become plain technical statements. Decisions on pilot-1 words with no course use, and a test-case table.
- **R10:** no target rate for *kita*. Derivation steps are impersonal (*diperoleh*); reader address (*Anda*) unchanged.
- **R37, R38:** the paragraph is the unit; sentence boundaries are free inside it; the content and order of claims
  are fixed.
- **R53 and its table:** topic headings in the shapes the course texts use. Back-translations stay as notes for OS and
  no longer constrain the form. New chapter and subsection titles.
- **R46:** the safe form for "n times" is *menjadi n kali* (result) or *adalah n kali* (ratio). Never *lebih* with
  *kali*. *semula* at most once where nothing else names the reference; no more *nilai semula* in every clause.
- **R12 table and terms:** *suhu* kept (about 65% sure); *faktor pra-eksponensial* (hyphen, was *praeksponensial*);
  *persamaan* replaces *ekspresi* for an evaluated k(T); "evaluated" is *yang direkomendasikan*, defined once;
  *tumbukan* replaces *pertemuan*; *kenaikan suhu* replaces *pemanasan*; 1/T as a symbol replaces *kebalikan suhu*.
- **R2a new:** radicals keep the English's plain formula (OH), no dot. **R2b new:** words of other fields (*parsel
  udara*) replaced by the chemist's words.
- **§9:** the opener label is ***Pendahuluan*** (was *Mengapa Ini Penting*); the opener paragraph is a plain
  introduction, not an English hook.
- **R43:** Indonesian school and college chemistry teach the 10 K rule as a doubling, so the box stays as the English.
- **R44a new:** the rerun-2 fidelity checker compares meaning only, never wording.
- **R6:** the field's standard frames are not protected wording.
- Touched for consistency: R4, R39, R40, R41, R47, R58a, §12, the decisions table. Matching rows changed in
  `spec/termbase_id_pilot.md` and `spec/strings_glossary_id.md` (both 0.3).

**Changes from 0.1** (2026-11-26, after the external review `checks/review_rules_gpt.md`, ChatGPT, IDR-01 to IDR-11,
suggestions triaged item by item in `checks/review_rules_gpt_disposition.md`; and OS's decision of 2026-11-26 to give
up the KBBI account):

- R10, R11 (IDR-01, before any translator prompt): *kita* or *kami* by who takes part in the action; the front
  matter's "we" is mostly the two authors (*kami*); reader address (*Anda*) kept where the English addresses the reader.
- R1a (IDR-02, before any translator prompt): protected identifiers (versions, URLs, DOIs, licenses, standards, code,
  labels, formula digits) are exempt from number localization and punctuation changes; the value layer no longer
  localizes the four Psi4 version values (`strings_id.PROTECTED_VALUE_KEYS`; the German and Spanish 2.1.1 print "1,11").
- R28, R33 (IDR-03): the *pun* rule as EYD V writes it; *tumbukan* breaks *tum-buk-an* (EYD *pemenggalan kata* 2a).
- R46 (IDR-04): only unambiguous forms in the "Use" column; *hingga*/*sampai* avoided only after a verb of change.
- R12, R13, R14, R41 (IDR-07, IDR-08): rejected forms are standard alternatives, not errors; the lecturers' graph
  wording quoted correctly; *logaritma alami* in the R41 example; an explicit list of English words kept as running
  terms; the precedence of the three files.
- R16, R17, R20, R22, R28, R36 (IDR-10): fractional digits ungrouped; "unit symbols as in English"; 5% and the en dash
  labeled as the book's choices (the SI Brochure spaces the %, EYD prints its range dash as an em dash).
- R58b, R58e–g (IDR-09): the real alt-text limits of the runner; NVDA 2026.1 lists Indonesian math speech; the index
  contract stated as what remains to be built.
- R44.1: *tidak satu pun* as the example of "none". §7: *Susunan Buku Ini* for "What the book is made of".
- After the pilot check (ID-F, 2026-11-26, `checks/pilot_fixes.md`): R35 and §9 print the Math label *Matematika* in
  mixed case, as the English "Math"; R54.4 records OS decisions 3 and 4 of 2026-11-24.
- KBBI: OS gave up the account; the words KBBI could not check go to the native reader (`checks/questions_id.md` B21). Models: the Spanish rule file `translations/es/spec/estilo_es.md` 0.4, the external review that
revised it (`translations/es/checks/review_rules_gpt.md`, applied here from the start: separate synonym, context and
avoid columns; approved separate from verified; a fidelity rule; a source-error policy; a table of quantitative
phrasings; titles with back-translations), and the Chinese package of the same pilot (`translations/zh/spec/style_zh.md`
0.1). The numbering follows the Chinese file topic by topic (R0–R58), so the two can be read side by side; where
Indonesian needs a rule Chinese does not (or the reverse), the rule number keeps its topic and the content differs.

**Evidence.** "RN §n" = `translations/id/termwork/research_norms.md` section n (ID-N; sources opened unless marked);
"RT" = `translations/id/termwork/research_terms.md` (ID-T; 253 rows; corpus of 35 university PDFs, about 430,000
words; counts as "occurrences/source groups"); "EYD" = the official spelling rules, edition V (2022),
ejaan.kemendikdasmen.go.id, as opened by ID-N and ID-T; "PASTI" = Badan Bahasa's term database, with its domain;
"KBBI" = the official dictionary, KBBI VI daring. **KBBI answered about 90 lookups for ID-T and three for ID-N and then
stopped at its anonymous daily limit; every KBBI claim not quoted in RT or RN is unchecked and says so. OS gave up a
registered account (2026-11-26: the site never sent the reset), so those words go to the native reader.** "Memory" = not
verified, and never the sole basis of a decided rule. No native input was available today (BRIEF); every rule below
that a native speaker could overturn is marked **[native]** and listed in `checks/questions_id.md` Part B. Rules marked
**[OS]** wait on Part A there; the recommendation is used meanwhile.

Companions: vocabulary in `spec/termbase_id_pilot.md`; fixed words of the build and of figures in
`spec/strings_glossary_id.md`; decisions in `checks/questions_id.md`. Rules are numbered R0–R58 (some in parts) so that
checkers can cite them in flags. 0.3 adds R2a, R2b, R39a and R44a.

**Precedence.** A decision by OS governs; then the term base for every lexical form, this file for mechanics, and the
strings glossary for the exact strings of the build and the figures. A contradiction among the three is resolved once
and changed in all three before any value is copied into code. The research files (RN, RT) are evidence and history:
their proposals that the decider did not take are not instructions.

## 0. Source and what carries over unchanged

- **R0. Source revision.** The pilot translates English version 2.1.1: tag `v2.1.1`, commit `8ae61457`; the last
  commit that changed `book/src` before it is `8d38a3d3` (2026-11-25). Every translated file records the tag and
  commit in its first comment line. A later English change reaches the Indonesian only as a diff against that commit.
- **R1. Numbers never by hand** (CLAUDE.md rule 1). Every number comes through `\val{…}`, `\num{…}`, `\SI{…}` or the
  `#n` placeholders of the figure strings, written with the English point (`\num{0.5}`, `\num{12400}`); the build
  prints the Indonesian form. Never a typed decimal comma, never a typed point between digit groups, never "12,400"
  (the pipeline's numbers check fails on it: RN, pipeline report defect 4). The few numbers the English types
  literally (dates, "630 pages", "four days") are copied, not recomputed; their order may change (26 November 2026),
  their digits never.
- **R1a. Identifiers are not numbers.** Number localization (decimal comma, digit groups, `\num`) applies to the values
  of quantities only. Copy exactly as in the English, never through `\num`, `\SI` or a typed comma, and never change
  their punctuation: model and software versions (Claude Opus 5.5, Psi4 1.11, LaTeXML 0.8.8, veraPDF 1.30.4), the
  book's version and tags (`\opchemversion`, v2.1.1), commit hashes, DOIs and Zenodo record numbers, URLs and file
  paths (`book/build_print.ps1`), command names and options, license and standard identifiers (CC BY 4.0, WCAG 2.1,
  PDF/UA-2, ISO 14289-2:2024), registry keys, `\label` and `\ref` targets, and the digits of formulas, isotopes and unit
  exponents (CH4, carbon-14 and ¹⁴C, cm³, the 1 of 1/T). A translated visible label does not rename its target: the
  printed L10.4 keeps the target `prc-…`, T10.2 keeps `chl-…`. Where a computed value is an identifier (the Psi4
  version comes through `\val`), the value layer leaves it unlocalized (`strings_id.PROTECTED_VALUE_KEYS`); a
  translator who finds another one flags it. Every other literal number of the English keeps its digits and its
  meaning (R1). A fidelity checker compares the protected tokens and literal numbers of the front matter with the
  English, since the numbers check of the gate compares only the `\val` keys there.
- **R2. Symbols** follow `spec/notation.md` unchanged, including the book's Latin subscripts (R50).
- **R2a. Radicals as in the English** (0.3). The Chinese native reader asked for the radical dot, and the Chinese
  edition now writes OH· (`style_zh.md` R2a). For Indonesian, the course texts are silent. They have *radikal* once
  (a slide title, *Radikal Bebas*) and no *hidroksil*, *radikal OH*, ·OH or •OH (TU row "radical").
  - Memory, not verified: Indonesian environmental and antioxidant texts write *radikal hidroksil* in words, often
    •OH in formulas, and *radikal OH* also occurs. That is not enough to change a formula.
  - **Formulas stay as the English** (OH, CH₃, NO₃, no dot; R2).
  - **In words:** *radikal hidroksil* at the first mention in a section and in a box that stands alone (In practice,
    the misconception box). After that, *radikal OH* or the formula, as the sentence needs. *radikal metil* and
    *radikal nitrat* the same way. A checker does not flag a missing dot.
  - About 55% sure that an Indonesian chemist accepts OH without a dot when the words name it as a radical
    **[native]**. If the native reader asks for the dot, it is one macro for the whole book (as the Chinese
    `\zhrad`), never a typed character, and NO, NO₂ stay plain.
- **R2b. Words of other fields** (0.3; the Chinese reader's third point). A term of atmospheric science that a
  chemist does not use is replaced by the chemist's plain words.
  - ***parsel udara*** (air parcel; 10.4:486–489; 0 in the course texts and in Wikipedia) is not used. Say where the
    air is: *udara di setiap tempat dan ketinggian* (memory), or *setiap bagian udara dalam model*.
  - ***model iklim***, ***model kualitas udara*** stay. Indonesian has one word, *model*, for a climate model and a
    chemist's model, so the Chinese problem (模式 against 模型) does not arise here. *kualitas udara* is in ID-T's
    corpus (3 in 2 source groups), and *model iklim* is everyday Indonesian (memory).
  - ***troposfer atas*** stays (KBBI entry; school geography).
  - "Evaluated" data and expressions are not *hasil evaluasi* or *terevaluasi*: R39a item 8.
- **R3. Structure** (anatomy, boxes, numbering, equations, tables, figures, accessibility) follows `spec/formatting.md`
  and `spec/figures_and_accessibility.md`. Every equation is the English equation.
- **R4. Voice** follows `spec/voice_textbook.md` in sense (§5 below): picture before equation, numbers carry the
  claims, "we" for shared reasoning (and for the authors in the front matter, R10; 0.3: derivation steps impersonal),
  no rhetorical questions, honest limits.
- **R5. No citations** in the chapters (style_guide.md §10).
- **R6. No wording, problems, titles or feature names from commercial textbooks** (CLAUDE.md rule 4), including the
  Indonesian editions named in the research (Atkins, *Kimia Fisika*, Erlangga 1994; Alberty, *Kimia Fisik*, Erlangga
  1992; Dogra and Dogra, UI Press; Chang, *Kimia Dasar*). None was opened (RN §2a, RT §Method), so the names in §9 are
  checked only against what was opened. Also not reused: the Universitas Terbuka module's rubric names (*Tes Formatif*,
  *Petunjuk Jawaban Latihan*, *Kunci Jawaban*; RN §2c).
  **What R6 does not protect (0.3).** The standard sentence frames and collocations of the field belong to no one
  book, and should be used (R39a):
  - *plot ln k terhadap 1/T menghasilkan garis lurus dengan kemiringan …*;
  - *X disebut Y*, *dengan naiknya temperatur*, *tumbukan efektif*, *diperoleh*.
  A frame is shared when both lecturer sources use it (CO) or it is a standard term. The course passages in RM are a
  register model only: never copy a sentence from them (third-party text; RM is gitignored).
- **R7. Checkers flag; only editors (fixers) edit.** No defensive hedges added in translation.

What does **not** carry over: the US number forms of style_guide.md §7 (decimal point, thousands comma) and the US
date form; §3 replaces them. The US serial comma and double quotation marks do carry over (R29, R30). Everything
written in English for OS stays US English.

## 1. Variety and register

- **R8. Standard Indonesian (bahasa Indonesia baku) as taught at universities** (OS, BRIEF 2026-11-26). Governing
  texts: EYD V (spelling, punctuation, numbers), KBBI VI (words), *Pedoman Umum Pembentukan Istilah* 3rd ed. ("PUPI",
  term formation) and PASTI (terms) (RN §1, strong). **No Malaysian forms**: *fizik, kimia fizikal, kerana, tindak
  balas* (reaction), *pemalar* (constant), *pemangkin* (catalyst), *kadar tindak balas* (reaction rate), *jisim*
  (mass), *isipadu* (volume), *haba* (heat), *ketumpatan* (density), *bilion* are all wrong here (memory, not verified,
  but a known drift of multilingual models; RN §6). A checker flags them as errors (class a), not style.
- **R9. Formal written register** of university texts. No colloquial forms (*nggak, banget, kok, sih, aja,* the
  suffix *-in* for *-kan*), no *kamu* (the school register), no *bisa* for "can" in running text where *dapat* fits
  (memory **[native]**). No exhortation ("Mari kita …" only where the English itself says "let us", which it does not).
  **Confirmed by usage (0.3):** *dapat* 43, *bisa* 0 in the course texts (TU row "can"). The formal vocabulary is not
  what made pilot 1 stiff; its English sentence shapes and images were (R39a). Do not make the text less formal to
  make it less stiff.
- **R10. "We" is *kita* or *kami* by who takes part.** Indonesian must choose: *kita* includes the reader, *kami*
  excludes the reader (Rachmawati, *Madah* 3(2), 2012, p. 135: before translating "we", the translator must know
  whether it is *kita* or *kami*; opened). Decide for each "we", "our" and "us" from the paragraph:
  - **kita**: the author reasons with the reader, as in the chapters ("we obtain", "we differentiate with respect to
    T", "we assume a single reversible step"), and people in general including the reader (preface: "ideas that many
    of us held before we learned better", *banyak di antara kita*).
  - **kami**: the authors or the production team, without the reader. The header comment of the English preface
    says its "we" is the two authors (`book/src/frontmatter_preface.tex`, line 2, OS 2026-11-14): the history of the book ("We wanted to find out …", "First,
    we wrote a specification …": *Pertama, kami menyusun spesifikasi …*), "We hope that some of you will", and in the
    note to instructors "how we worked with a language model", "the briefs we …", "our corrections", "each version
    that we release".
  - A passive may replace either where it reads better, provided it keeps who did the work (the authors' history
    stays the authors'). Never a global replacement of "we"; never add *kita* or *kami* where the English has no "we".
  **In the chapters (0.3)**, the lecturers write no *kita* in prose: course 0, pilot 1 had 8 in 10.4. They write
  impersonal *di-* forms: *diperoleh*, *dapat ditentukan*, *akan dipelajari* (RM 8, 10; RN §2b: UNNES 7 *kita* in
  38,300 words, UI notes 0). Therefore:
  - **Impersonal (passive *di-*, *dapat* + *di-*, or a frame with no agent)** for the steps of a derivation or a
    calculation ("we obtain", "we differentiate", "we substitute": *diperoleh*, *kedua ruas didiferensialkan terhadap
    T*, *… dimasukkan ke dalam …*).
  - The same for a figure the authors drew ("We sketch this in Figure …" → *Gambar … menunjukkan …*), and for what an
    equation "tells us" (*menunjukkan*).
  - ***kita* only where the English genuinely invites the reader into shared reasoning**: an assumption the reader is
    asked to make with the author ("if we assume a single step"), or a comparison the reader is asked to draw.
    Even there an impersonal frame (*jika diandaikan …*) is acceptable. One or two *kita* in a section is normal.
  - Do not strip all reader address: *Anda* in exercises, Your turn and the front matter (R11) is unchanged, and
    the book's explanatory voice stays (R4).
  - No rate target; no checker counts *kita*.
- **R11. Exercises: bare imperatives** (*Hitung, Tentukan, Jelaskan, Bandingkan, Perkirakan, Tunjukkan, Turunkan*),
  as Indonesian problem sets write them (RN §2b: *Tentukan* UT 10, ITB 8; *Hitunglah* UNNES 24). One form for the whole
  book: **without the particle *-lah*** (shorter; both are standard) **[native]**. The reader is ***Anda***, always
  capitalized (EYD; RN §2b: UT 49, Microsoft style guide), wherever the English addresses the reader: Your turn, Try
  it, exercises that say "you", and the front matter, which addresses the reader often (small print: "You may share
  and adapt …"; preface: "a similar problem for you to try", "The book you are reading", "some of you"; note to
  instructors: "so that you can do the same", "Your fork", "your version"). Keep every such address. Chapter
  exposition that does not address the reader in English does not do so in Indonesian.
- **R12. Norm against classroom** (OS's principle for these pilots, after the German round chose the norm and was
  wrong about teaching practice). Where the national norm (KBBI, PASTI, EYD) and university teaching differ, choose
  what university physical chemistry courses use **where the counts clearly favor it across several universities**,
  counted by independent institutions or source groups, not by occurrences (one lecturer's ten slide files are one
  group, "UGM-IT"; RT §Method); name the official form once where it differs (R13); mark the choice **[native]**. Where
  the counts do not clearly favor one form, take the norm. Engineering and research-article sources count, but less
  than chemistry teaching material, which is what the book replaces. An id.wikipedia title or redirect is a lead, not a
  norm (the review's point 2). Ordinary polysemy is resolved by context. The rejected form of each pair is standard
  Indonesian too (KBBI defines *tetapan* and *konstanta* by each other; PASTI lists both *pereaksi* and *reaktan*): the
  choice is an edition preference for one form throughout, not a correction, and a checker does not flag the other form
  as an error of language (class a) unless the term base says so. The term base applies this row by row and states
  the counts. The hard pairs, decided there:

  | Pair | Choice | Counts and norm | Why |
  | --- | --- | --- | --- |
  | *kimia fisik* / *kimia fisika* | **kimia fisik** | course and group names at UI, ITB, ITS, IPB, UGM (courses), UIN Ar-Raniry, Mataram, UNJ against UT, UM Palembang, Unesa, Tadulako, the UGM laboratory; KBBI has only *kimia fisika* | the research universities' course names, clearly; KBBI's form named once in the preface |
  | *tetapan* / *konstanta* | **tetapan** | *tetapan laju* 80/11, *konstanta laju* 63/13; bare *tetapan* 140/15, *konstanta* 195/19; PASTI [Kimia], [Fisika] and KBBI's chemistry sense *tetapan* | no clear classroom winner (engineering sources lean *konstanta*, UI and ITB chemistry teaching *tetapan*), so the norm; *konstanta* named once. 0.3: both lecturer sources write only *tetapan laju* (course 35, *konstanta laju* 0; TU), so the choice is also usage |
  | *orde satu* / *orde pertama* | **orde satu, orde dua** | cardinal 65/10 and 38/8 against ordinal 6/4 and 0; PASTI and WP ordinal | the classroom clearly; ordinal named once |
  | *reaktan* / *pereaksi* | **reaktan** | 350/17 against 188/12; KBBI defines *reaktan* by *pereaksi* | the classroom clearly, and *pereaksi* also means "reagent"; named once |
  | *suhu* / *temperatur* | **temperatur** (0.3.1: a native reader found *suhu* casual and expected *temperatur*; 0.3 had kept *suhu*, about 65% sure) | 849/21 against 277/16; KBBI, PASTI [Fisika], WP *suhu*. 0.3, local course texts (TU): *temperatur* 54 against *suhu* 5, but 47 of the 54 are the one UI course (already ID-T's *temperatur* outlier); ITB writes *temperatur* in its slides (7) and *suhu* in its exercises (4) | norm and the wider corpus agree; the local count is one course. Both words are standard, and neither causes the stiffness; the phrases built on it did (R39a). The course frames work with *suhu*: *dengan naiknya suhu*, *bila suhu dinaikkan*, *kenaikan suhu*. Compounds: *suhu kamar*, *suhu mutlak* (term base). If the native reader prefers *temperatur*, it changes everywhere at once, with the compounds the course texts use (*temperatur ruang*, *temperatur absolut*) |
  | molecular speed: *laju* / *kecepatan* | **laju (rata-rata)** | *kecepatan rata-rata* 23/4 (UT 14), *laju rata-rata* 6/2; PASTI [Kimia] *laju molekul*, [Fisika] *kelajuan* (speed) against *kecepatan* (velocity) | not a clear classroom win, and the classroom form states a different quantity (the mean velocity of the molecules of a gas at rest, without bulk flow, is zero; R44.5) |
  | pre-exponential factor | **faktor pra-eksponensial** (0.3; was *faktor praeksponensial*) | four spellings: *pre-eksponensial* 14/4, *pra-eksponensial* 6/3, *praeksponensial* 2/2, *preeksponensial* 1/1; WP *pra-eksponensial* 1, joined 0; PASTI [Kimia] and EYD (bound *pra-* written together) *praeksponensial*. Course texts (TU): no spelling at all; *faktor frekuensi* 4 (ITB and UI) | 0.3: the hyphenated *pra-* beats the joined form in every count that has either; with *pre-* the hyphenated forms are 20/7 against 3/3. This is the classroom over the EYD norm, about 60% sure **[native]**. A checker does not flag the hyphen. *faktor frekuensi* is named where the English names it ("also called"); the running term stays the English's term, one form throughout |
  | Arrhenius plot | **grafik Arrhenius** (the name); in running text the frame **plot (or grafik) ln k terhadap 1/T** | no noun in the corpus (0 for every form); PASTI [Kimia] *alur Arrhenius* (0 use; KBBI *alur* = groove or story plot); lecturers describe it as "plot ln K lawan 1/T" (UGM-IT), "grafik hubungan antara (ln k) dengan 1/T" (UPN Jatim), "plot nilai ln (k) dengan (1/T)" (Undip; RT headline 10). 0.3, course texts (CO §1): *plot Y terhadap X* 8, *grafik Y terhadap X* 4, *menghasilkan garis lurus* 4; *diplot* and *memplot* 0 | the KBBI word for a graph (*grafik* 120/15) for the name, which the English makes a `\term` and later chapters refer back to (about 55% sure against *plot Arrhenius* **[native]**); the PASTI form is not named, because its everyday senses mislead (term base). The plot sentences use the course frame (R39a item 1) |

## 2. Synonyms and English terms named once

- **R13. A true synonym is named once**, in parentheses after the preferred form at the definition (`\term`), with
  *juga disebut* ("also called"): *tetapan laju (juga disebut konstanta laju)*. Only the "True synonym [once: yes]"
  column of the term base may be named; the "Context form" and "Avoid" columns never enter the text as synonyms. Where
  the English itself names an alternative ("also called the frequency factor"), the Indonesian translates that sentence
  and adds nothing.
- **R14. The English term once, at each `\term`**, in parentheses, in italics (EYD *huruf miring* rule 3; RN §1d:
  UNNES and UT set English terms in parentheses in italics) and tagged as English: *energi aktivasi*
  (`\en{\textit{activation energy}}`). If a synonym is also named, the English comes last: *tetapan laju (juga disebut
  konstanta laju; \en{\textit{rate constant}})*. Beyond `\term`, English appears in parentheses only for the few terms
  whose classroom form is English and whose Indonesian form is rare (term base column "Avoid / note": *steady state*,
  *flow tube*, *stopped-flow*, *temperature jump*), once per chapter at first use; never elsewhere, and never as the
  running term. **Exception, English kept as the running term**: a closed list of words that Indonesian technical
  usage keeps in English, each in italics and tagged every time (`\en{\textit{…}}`), with no Indonesian gloss doubled
  beside it: *build* (*proses build*), *fork*, *pull request*, and *fall-off* (*daerah fall-off*, Ch. 10) (memory
  **[native]**). The name of a GitHub page or button quoted as such (Issues) is a name: upright, tagged `\en{}`. Any
  other English running term is a new term-base row first. `\en{}` sets only the language; the italics come from
  `\textit` (EYD *huruf miring* rule 3: foreign words in italics; note a: foreign proper names of persons,
  institutions, organizations and brands upright; opened). Proper names made of English words (NIST Chemistry
  WebBook, Florida State University, Bessel Research Award, American Association for the Advancement of Science)
  stay in English, upright, tagged `\en{}` so that a screen reader can pronounce them in English (WCAG 3.1.2 exempts
  proper names; the tag is this edition's preference). Names of persons and products (Arrhenius, Claude, Zenodo) are
  not tagged. The pipeline may add a macro `\enit{…}` = `\en{\textit{…}}`; until then translators write the long form.

## 3. Numbers, units, decimal marker, grouping

- **R15. Decimal comma** (EYD *tanda koma* rule 12, "12,5 m"; PUPI III.14; Microsoft style guide; babel/CLDR; every
  Indonesian teaching source opened: UT 216 comma tokens, UNNES 809, UI notes 106, corpus *8,314* 21 times in 10 files
  against *8.314* 4 in 3; RN §1b, RT headline 13; strong). The point is the Indonesian thousands separator (EYD *tanda
  titik* rule 8, "13.000 pulau"), so a decimal-point edition would print 8.314, which an Indonesian reader reads as
  eight thousand three hundred fourteen. The point build stays available as a build switch (`-Point`), as in Spanish,
  and is not the edition.
- **R16. Digit groups: thin no-break space in the integer part, from five digits; four digits ungrouped; the digits
  after the decimal comma never grouped**: 12 400, 1721, 0,0080, 12 400,5 (siunitx `group-digits=integer`, set by
  the shared print style). PUPI III.14 groups by spaces ("3 105 724", not "3.105.724"), as the SI does. **Never a point between
  digit groups**, although EYD prescribes it for amounts in general prose (12.400): beside decimal commas and in a book
  whose English figures use the point, it would be read either way **[native]**. Years and page numbers are never
  grouped (EYD *tanda titik* rule 9). Settings: siunitx `output-decimal-marker={,}`, `group-separator={\,}`,
  `group-minimum-digits=5` (pipeline: done).
- **R17. Units: unit symbols as in English** (bar, K, L, kJ, mol, s; bar and L are not SI units, the SI Brochure's
  point), upright, no period, no plural (PUPI III.9, III.11).
  A no-break space between number and unit (Microsoft style guide; RN §1c): 52,3 kJ mol⁻¹, 25 °C. Unit **names**
  written out are lowercase, also those from persons (EYD *huruf kapital* rule 3: "5 ampere"): *joule, kelvin, pascal,
  mol, liter, sentimeter kubik*; the second is *detik* in words (memory **[native]**: physics texts write *sekon*).
- **R18. Products of units: the English thin space, kJ mol⁻¹, cm³ molekul⁻¹ s⁻¹** (provisional **[native]**).
  Indonesian teaching sources print mostly the slash (*kJ/mol* 70/10 against *kJ mol* 10/5; RT row joule), which the
  English book does not use; the space is SI-correct, keeps every hand-written unit of 10.4 as it is, and needs no
  build change. Never mix the two in one section.
- **R19. "molecule" in units becomes *molekul***: cm³ molekul⁻¹ s⁻¹, cm⁶ molekul⁻² s⁻¹, as the Spanish (*molécula*)
  and German (*Molekül*) editions did. *molekul* is a word, not an SI symbol, and the Indonesian word is the absorbed
  form of the same word (RT: *mol* 842/19; memory for the unit). The book's `\kcm` macro or the translator writes it;
  the pipeline report lists it as provisional **[native]**. Spoken in words in alt texts: *sentimeter kubik per molekul
  per detik*.
- **R20. Percent without a space**: 5%, 2,8% (EYD *angka dan bilangan* rule 3; practice 73 : 0, 101 : 16, 45 : 6;
  RN §1c, strong). Same as English. This is the edition's choice against the SI Brochure, which puts a space before %
  (9th ed., §5.4.7, opened). In long descriptions the English writes "percent", and the Indonesian *persen*.
- **R21. °C with a space before it** (25 °C), as in English and the SI. Rare in the pilot.
- **R22. Ranges: the en dash without spaces, unit and percent sign once at the end, as in the English**: 200–300 K,
  1–3%. This is the book's convention, shared by all editions: EYD's *tanda pisah* page uses the dash without spaces
  between two numbers in the sense "sampai dengan", but prints it as an em dash ("Tahun 2019—2022", "5—10 April
  2022"; opened) **[native]**. In prose and in alt texts and long descriptions: *dari a sampai b* or *antara a dan b*,
  never the dash. One form for ranges, *sampai*; *hingga* is not wrong in a range, but the book does not mix the two
  (R46 for *hingga* and *sampai* after a verb of change).
- **R23. Negative numbers** with the true minus sign (−); scientific notation with ×: 6,022 × 10²³ (as in English; no
  Indonesian rule found, RN §1c).
- **R24. Counts as words.** Where the English writes a count as a word ("seven temperatures", "two canisters"), the
  Indonesian writes the word (*tujuh temperatur nominal, dua tabung gas*); where it writes digits, digits. **No plural after
  a numeral**: *tujuh titik*, never *tujuh titik-titik* (EYD examples "5 kilogram", "10 liter"; RN §6). Reduplication
  (*titik-titik*) only where plurality is not otherwise clear. A count from `\val` printed as a word comes from the
  strings table (*tujuh*).
- **R25. Large numbers in words**: million = *juta*, billion = *miliar* (never *bilion*, which is Malay), trillion =
  *triliun* (memory, certain). The book uses powers of ten; this concerns prose only.
- **R26. Dates**: day month year, month capitalized, no comma: 26 November 2026; month and year: November 2026 (EYD
  *huruf kapital* rule 13; babel `\today`; RN §3). The version line's month comes from the month table of
  `strings/common.py` (babel's names, Januari … Desember).
- **R27. Section, figure and equation numbers keep the point** (Subbab 10.4, Persamaan (10.12)); they are not decimals
  (EYD's own "Tabel 1.1"; RN §1b). **A list of numbers that contains a decimal** separates its items with semicolons,
  so that the list comma is never read as a decimal comma: *0,50; 0,75; dan 1,00* (the German practice; memory
  **[native]**). Lists of integers keep commas.

## 4. Punctuation, quotation marks, spacing, cross-references

- **R28. Punctuation** as the English, with Unicode characters in authored prose (never the TeX ligatures `` ` ``,
  `''`, `--`, `---`); this does not apply to tested configuration code such as the siunitx option `range-phrase={--}`
  (strings glossary §1a), which nobody "repairs", nor to identifiers (R1a). No space before a colon, semicolon,
  question mark or exclamation mark (Microsoft style guide). The particles *-lah, -kah, -tah* are written joined to
  the word before them; the particle ***pun* is written separately** (*apa pun, satu pun, sekali pun* "even once"),
  except in the fourteen conjunctions EYD V lists, which are written joined: *adapun, andaipun, ataupun,
  bagaimanapun, biarpun, jikapun, kalaupun, kendatipun, maupun, meskipun, sekalipun* ("although"), *sementangpun,
  sungguhpun, walaupun* (EYD *partikel*, opened). The clitics *-ku, -mu, -nya* and *ku-, kau-* are written joined
  (*lajunya*, EYD *kata ganti*, opened); prefixes are joined (*di-, ke-, ter-, pra-, swa-*: *dibagi, prasyarat,
  swaorganisasi*; 0.3: *faktor pra-eksponensial* is the one hyphenated exception, R12), while the prepositions *di,
  ke, dari* are separate (*di dalam pita, ke kanan*). Confusing *di-* the prefix with *di* the preposition
  (*dirumah*, *di bagi*) is a spelling error (class a; EYD, memory of the rule).
- **R29. Quotation marks**: “ ” outside, ‘ ’ inside (EYD *tanda petik*, *tanda petik tunggal*; Microsoft; babel
  `delimiters.quotes = “”‘’`; RN §3, strong). A gloss or meaning goes in single marks (EYD *tanda petik tunggal* rule 2:
  "lockdown: ‘karantina wilayah’"); the book rarely needs one. A period or comma goes inside the closing mark when the
  quotation is a complete sentence, outside after a term or title (inferred from EYD examples). The English coinage in
  quotation marks on first use (voice §1.11) keeps its marks.
- **R30. Lists**: commas between items and *dan*/*atau* before the last, **with the serial comma** (EYD *tanda koma*
  rule 1 as paraphrased on the fetched page; Microsoft: "menghapus, menggunting, dan menempel"; RN §3): *tekanan,
  volume, dan temperatur*. Two items: no comma (*c° dan p°*).
- **R31. Dashes and parentheses.** The English paired em dashes stay paired em dashes without spaces, the EYD *tanda
  pisah* for an inserted explanation (memory of the EYD rule **[native]**); a pair of commas or parentheses where the
  Indonesian sentence reads better.
- **R32. Spacing** is ordinary Latin typography: one space between words; a no-break space between number and unit,
  between a label and its number (Gambar~10.4) and after a box label's colon (R35). Never two spaces.
- **R33. Line breaking** follows the EYD *pemenggalan kata* rules (no single letter at the start or end of a line; *ng,
  ny, kh, sy* never split; abbreviations never split), applied by babel's `indonesian` patterns with the corrections
  in `hyphenation_id.tex` (pipeline report defect 1). An affixed word breaks between the base and the affix (EYD
  *pemenggalan kata* 2a: *letak-kan*, *makan-an*, *ke-kuat-an*; opened), so *tumbukan* (*tumbuk* + *-an*) breaks
  ***tum-buk-an***, now in the exception list. The pattern that keeps the suffix *-kan* together cannot tell it from a
  base ending in *k* followed by *-an* (*gerak-an*, *tarik-an*, *masuk-an*): such words go into the exception list as
  the pilot PDF shows them; the native reader checks the breaks.
- **R34. Cross-references** (RN §2c; UT, UNNES, UI notes; capitalized mid-sentence, as the sources do: "pada Gambar
  2.1" UNNES 5 : 0, UT 7 : 0):

  | English | Indonesian | LaTeX |
  | --- | --- | --- |
  | Figure 10.4 | Gambar 10.4 | `Gambar~\ref{fig-…}` |
  | Table 3.1 | Tabel 3.1 | `Tabel~\ref{tab-…}` |
  | Eq. 10.4 | Persamaan (10.4) | `Persamaan~(\ref{eq-…})` (UT 16; parentheses as printed by the tag) |
  | Section 10.4 | Subbab 10.4 | `Subbab~\ref{sec-…}` (*Bagian* is babel's Part, so "Bagian 10.4" would collide; EYD names *bab* and *subbab*) |
  | Chapter 10 | Bab 10 | `Bab~\ref{…}` (Arabic numerals, from `\ref`; the traditional Roman *Bab II* would clash with 10.4) |
  | Part II | Bagian II | babel `\partname` |
  | Example 10.2, Derivation 10.1 | Contoh Soal 10.2, Penurunan 10.1 | `Contoh Soal~\ref{ex-…}`, `Penurunan~\ref{der-…}` |
  | P10.4, C10.2 | L10.4, T10.2 | from the strings table (*Latihan*, *Tantangan*; as Spanish changed P/C to P/R) |
  | the Math note of Section 8.3 | catatan matematika Subbab 8.3 | |

  No abbreviations (*Pers.*, *Gbr.*): the words are short. A sentence may begin with a reference (*Persamaan (10.12)
  menunjukkan …*); the English rule against it exists because of the abbreviation "Eq.".
- **R35. Box labels**: label, number, colon, title, with a no-break space after the colon (formatting.md §5): *Contoh
  Soal 10.2: Energi Aktivasi dari Dua Temperatur*; *Dalam Praktik: Metana di Udara Dingin*. Run-in labels (*Gagasan Kunci*,
  *Matematika*, the opener fields) end with a period where the English has a period.
- **R36. Headings: title case**, the book's style built on EYD's rule for titles (EYD *huruf kapital* rule 21: every
  word capitalized except function words not in first position; EYD's own headings and captions follow it, "1.1 Latar
  Belakang dan Masalah"; UT module titles; RN §3, medium–strong); EYD does not prescribe it for every heading or
  interface string. Function words lowercase unless first: *dan, atau, di, ke, dari, pada, dalam, untuk, yang, dengan,
  terhadap, sebagai, oleh, bagi, antara*. Reduplicated words capitalize both parts (*Dasar-Dasar*). Box and feature
  names are names and take title case too (*Contoh Soal*, *Gagasan Kunci*). **Sentence case** for captions, axis
  titles, legends, alt texts, CSV heads and interface strings (Microsoft warns against over-capitalization in UI). No
  final period after a heading.

## 5. Voice and fluency: Indonesian academic prose, not translated English

- **R37. Translate the sense, not the sentence.** Write each paragraph from its meaning (R38). Sentence boundaries move
  freely inside a paragraph; content, numbers, the order of paragraphs, and the order of claims where it carries
  meaning stay. Nothing added, nothing dropped (§5a).
- **R38. The paragraph is the unit, not the sentence** (relaxed in 0.3, as the Chinese R38).
  - **Free inside a paragraph:** sentence boundaries. Two English sentences may become one Indonesian sentence, one
    may become three, and clauses may be reordered as Indonesian exposition orders them (topic before comment, the
    condition before its result, the defined term after its description; R39a item 4).
  - **Fixed:** the content of each paragraph; the order of the paragraphs; and the order of claims where it carries
    meaning (a premise before what follows from it, the steps of a derivation or a worked example, a qualifier beside
    what it qualifies).
  - Every `\val`, `\ref`, `\label`, `\term`, equation and display stays in its paragraph.
  - Sentences of about 15–25 words are the lecturers' norm (RM 1); cap at about 40. Split a chain of *yang … yang …
    yang* clauses.
  - The word ratio (Indonesian about 1.1–1.3 words per English word; memory) is a loose check, not a target. A
    paragraph far outside it is reread for something dropped or added (§5a), never trimmed or padded to reach it.
- **R39. Translationese to avoid** (memory, not verified; the native reader extends the list; R39a extends it from
  grammar to register), flagged as style (class c) unless the meaning changes:
  - *di mana* or *yang mana* as a relative pronoun for "where, which" (*garis di mana titik-titik terletak*): use
    *yang*, *tempat*, or restructure (Badan Bahasa calls the relative *di mana* nonstandard; memory). After a displayed
    equation, the symbols are listed with *dengan k adalah …, E_a adalah …* (R39a item 2), never with the course
    texts' *dimana*;
  - *dari* for every English "of" (*tetapan laju dari reaksi itu* → *tetapan laju reaksi itu*);
  - *daripada* for "from" or "of": *daripada* only in comparisons (*lebih tinggi daripada reaktan*);
  - *melakukan* + noun (*melakukan perhitungan* → *menghitung*), *memberikan pengaruh* (→ *memengaruhi*);
  - *adalah* or *merupakan* before every predicate; *sebuah, seorang* as a calque of the English article;
  - piled *oleh*-passives; *hal ini* for every "this"; *-nya* on every noun;
  - *telah* for every English past tense (Indonesian marks time by context; R44.6 says when it matters);
  - *kita* in every sentence (R10); sentence-initial *Sedangkan* or *Dan*;
  - (0.3, from CO) *yang X-nya* for English "whose" (*garis lurus yang kemiringannya …*: pilot 11 in 10.4, course 2):
    *dengan kemiringan …*; *memberikan* for "gives" (*kemiringan memberikan E_a*: pilot 11, course 2):
    *menghasilkan*, *diperoleh dari*, *sama dengan*; *memberi tahu (kita)* for "tells (us)": *menunjukkan*.
- **R39a. Register: the field's frames and collocations** (new in 0.3).
  - **What the verdict was about.** The native reader called pilot 1 "stiff and uncommon" (unusual words and
    phrasings) and named no example. Step 2's comparison with course texts places the cause mainly in shape, not in
    the formal vocabulary. The Indonesian was formal and correct, but it kept English clause shapes ("whose slope
    gives", "tells us", "the price paid for"), English images (barriers climbed and seen from two sides, molecules that meet
    and fly apart) and clause headings. Lecturers write the same content as formal but plain prose (RM, summary).
  - **The rule.** The Indonesian says what the English says in the sentence frames and collocations that Indonesian
    chemistry teaching uses for it (CO; RM 1–10 in context).
  - **Not a change of vocabulary or tone.** The formal register stays: R8, R9, *bahasa baku*, *dapat*, *tetapan
    laju*, EYD spelling. Register here does not mean a stiffer, longer or more formal text. The book's explanatory
    voice stays (R4): picture before equation, short sentences that close a thought, reader address where the English
    has it (R11).
  1. **The field's frame over the English image.**
     - **Plots:** ***plot ln k terhadap 1/T menghasilkan garis lurus dengan kemiringan −E_a/R*** (CO §1: *plot Y
       terhadap X* 8, *menghasilkan garis lurus* 4, *dengan kemiringan* 6). *grafik Y terhadap X* (4) is equally
       attested; do not alternate the two in one sentence. E_a *diperoleh dari kemiringan*; the slope *sama dengan*
       −E_a/R or *merupakan* it; the intercept as in the term base. Not *diplot … berupa garis lurus*, *yang
       kemiringannya … memberikan* (course 0 each).
     - **Temperature:** k *meningkat* or *bertambah*; for T: *temperatur dinaikkan*, *kenaikan temperatur*, *dengan naiknya
       temperatur*, *pada temperatur yang lebih tinggi*; a trend as *makin …, makin …* (CO §4). Not *naik seiring*, *naik
       bersama temperatur*, *bertambah bersamanya*, *pemanasan* (course 0 each).
     - **Collisions:** *tumbukan*, *bertumbukan*, never *pertemuan* (course 70 against 0). "Most encounters end with
       the two flying apart unchanged" states that most collisions do not lead to reaction: *kebanyakan tumbukan
       tidak menghasilkan reaksi*, with "unchanged" kept (*kedua molekul terpisah lagi tanpa berubah*). *tumbukan
       efektif* only where the English means exactly a collision that reacts.
     - **The barrier as energy:** the energy *berasal dari energi kinetik molekul yang bertumbukan* (RM 6);
       *energi penghalang* (UI1) or *penghalang energi*; molecules *dengan energi yang cukup*. Never add a claim the
       English does not make. The course texts define E_a as a minimum energy (*energi minimum*). 10.4 defines E_a
       through the slope, and it may be negative (R44.5), so *energi minimum* never enters as a definition of E_a.
       *keadaan transisi* and *kompleks teraktivasi* are not introduced where the English names neither.
     - **Data:** *diukur pada beberapa temperatur*, *data … diperoleh dari …*, *Data ini menunjukkan bahwa …*. Not *dipasok*,
       *terukur* in prose (labels: item 8).
  2. **Definitions and examples.**
     - ***X disebut \term{Y}*** for definitions (course 28 per 7,400 words, pilot 3 per 2,500), or *yaitu* after a
       description.
     - *Sebagai contoh* or *misalnya* where the English gives an example, and only there.
     - The symbols of a displayed equation are listed after it: *dengan k adalah tetapan laju, E_a adalah …* (course
       15 such lists).
  3. **Impersonal frames** (R10).
     - Derivations: *diperoleh*, *sehingga*, *dapat ditulis*; *Dengan mengambil logaritma alami kedua ruas …
       diperoleh* (RM 8: *persamaan … diubah dalam bentuk logaritma naturalnya*).
     - Figures: *Gambar … menunjukkan …*, *Pada Gambar … terlihat bahwa …* (CO §3).
     - The passive rate is not the problem: lecturers and pilot 1 use *di-* forms about equally often (RM summary).
       The problem was *kita* doing the steps.
  4. **Topic before comment.** Lecturers name the topic first and then say what holds for it, and they set a
     condition before its result:
     - *Pada kebanyakan reaksi, …*;
     - *Untuk reaksi orde satu, grafik … menghasilkan …*;
     - *bila …, maka …*;
     - the defined term after its description.
     This moves clauses within a paragraph (R38). It never reverses a premise and its consequence, and never moves a
     claim to another paragraph.
  5. **English metaphors become plain technical statements.** This applies above all to math explanations, figure
     captions, alt texts, long descriptions, and box and section headings, where the calques clustered in every pilot
     reviewed (Spanish, Chinese, Indonesian). Name the operation, the quantity or the relation instead of the image:
     - a barrier "climbed" is the activation energy the reaction needs;
     - the reverse reaction "crosses the same barrier from the other side": it passes the same barrier, starting
       from the products (*melewati penghalang yang sama, tetapi dimulai dari produk*);
     - "one barrier seen from both sides" is the forward and reverse activation energies;
     - a law that "turns rate constants into a straight line" is the plot that *menghasilkan garis lurus*;
     - "the price paid for the straight line" is *akibatnya*;
     - a minus sign that is "absorbed" disappears when the order of the terms is reversed;
     - general chemistry "compresses" the answer: *merangkumnya dalam satu aturan praktis*.
     The fact stays whole: a recast that loses a qualifier, a direction, a condition or a number is a fidelity error
     (§5a), however good the Indonesian.
  6. **Connectives as lecturers use them** (guidance, not quotas; no checker counts them):
     - *maka* after a condition where a consequence follows (course 27, pilot 1); *bila* and *jika* are both standard;
     - *Jadi …* to close a paragraph where the English sums up (UI1 6);
     - *kemudian* or a new sentence for *lalu* in prose (course 0; *lalu* may stay between imperatives);
     - *sedangkan* or *tetapi* for *padahal*; *hal ini* for *hal itu*;
     - *kebanyakan* for "most" (course 8, *sebagian besar* 0);
     - reduplicated plurals where plurality matters (*molekul-molekul*; never after a numeral, R24).
  7. **What R39a does not take from the corpus, and does not reopen.**
     - **Not taken:** the lecturers' slips (*dimana*, sentence-initial *Sedangkan* or *Sehingga*, *merubah*,
       *perioda*, *M/detik* for SI units); the slide register (*2x*, *dilipatgandakan*, bullet fragments);
       rhetorical questions (R4 and R40, although UI1 uses them).
     - **Not reopened:** terms fixed by the term base and its traps:
       - *tetapan laju*;
       - *energi reaksi*, never *kalor reaksi* (trap 5);
       - *laju rata-rata molekul*, never *kecepatan* (trap 3);
       - *reaktan* (ITB's *pereaksi* is lecturer usage too, R12);
       - *reaksi maju*, *reaksi balik*.
     - **Not reopened:** the phrasings of R44 and R46.
     A register argument never overrides a trap. A rewriter who thinks a term-base row is wrong flags it for the
     decider.
  8. **Pilot-1 words with no course use** (TU, CO), decided:

     | Word | Decision | Reason, confidence |
     | --- | --- | --- |
     | *ekspresi* (*ekspresi Arrhenius*, *ekspresi tiga parameter*; 31 uses with solutions and strings) | **replace with *persamaan***: *persamaan Arrhenius yang direkomendasikan untuk OH + CH₄*, *persamaan tiga parameter*. Trap 6's distinction is kept by the qualifier. The general law is *persamaan Arrhenius*, with its equation number where needed. An evaluated k(T) carries *yang direkomendasikan*, or its reaction and range, at its first mention in a paragraph, and *persamaan itu* afterwards. Never a bare *persamaan Arrhenius* for one reaction's evaluated k(T) in a paragraph that also speaks of the law | *ekspresi* 0 in the course texts and in WP; the course calls every formula a *persamaan* (TU §B). About 60% sure **[native]** |
     | *hasil evaluasi* (evaluated; 19 uses) | **replace with *yang direkomendasikan***. Define it once, at the first "evaluated" in 10.4 (the N₂O₄ check): *yang direkomendasikan berdasarkan evaluasi data* ("recommended on the basis of an evaluation of the data"). After that: *nilai*, *tetapan laju*, *persamaan … yang direkomendasikan*. The In practice box gives the sense in the English's own words ("which combine other sets of measurements"). "Recommended only between a and b K" shares the verb (*hanya direkomendasikan antara …*), as the Chinese 推荐 does. Measured, fitted and evaluated are never interchanged (R44.5). Say it once per paragraph, not in every noun phrase | 0 for any form in both corpora. *nilai yang direkomendasikan* is the usual phrase for CODATA and IUPAC values (memory), and the constants page already says *nilai yang direkomendasikan CODATA*. About 65% sure **[native]** |
     | *pertemuan* (encounter) | **replace with *tumbukan*** | course 70 against 0; ID-T's *pertemuan* hits are meetings. Sure |
     | *pemanasan*, *dipanaskan* (a rise in temperature) | **replace with *kenaikan suhu*, *suhu dinaikkan dari … ke …*** | course 0 against the frames *kenaikan temperatur* 2, *temperatur dinaikkan* 3. Sure |
     | *kebalikan suhu* (inverse temperature) | **replace with the symbol 1/T** in headings and prose; *nilai 1/T* for the reciprocal as a value; the axis title by R58a | 0 in both corpora; the course writes *terhadap 1/T*. Sure for prose, moderately sure for the axis title |
     | *diplot*, *memplot*; *berupa garis lurus* | **replace with the frames of item 1** (*plot/grafik … terhadap …*, *dibuat grafik … terhadap …*, *menghasilkan garis lurus*) | course 0 each. Sure |
     | *puncak penghalang* (top of the barrier) | **keep in the figure label** (short; *titik puncak* is the school-math word for the vertex of a curve, memory). In prose, prefer energy statements: *energi tertinggi di sepanjang jalannya reaksi* (RM 7: *energi tertinggi pada jalan reaksi*) | course 0. About 50% sure **[native]** |
     | *terukur* (measured) | **keep in labels and CSV heads** (short); in prose *yang diukur*, *hasil pengukuran*, *data pengukuran* | course *terukur* 0, *diukur* 4, *data* 16. Moderately sure |
     | *nilai semula*, *laju semula* (15 uses, +4 in solutions) | **R46** (0.3): *menjadi n kali*, with the reference named once | course 0 |
     | *grafik Arrhenius* (the name) | **keep** (R12 table) | about 55% sure **[native]** |

  9. **Test cases.** Each row gives pilot-1 wording (`src/` file:line as in TU and CO), the problem, and an acceptable
     direction. The direction is not a model sentence: the rewriter writes the paragraph from the English meaning.

     | Pilot 1 | Problem | Acceptable direction |
     | --- | --- | --- |
     | *Tetapan laju sering naik seiring kenaikan suhu … ln k yang diplot terhadap 1/T berupa garis lurus yang kemiringannya … memberikan energi aktivasi* (10.4:6–7, Key idea) | *naik seiring*, *diplot … berupa*, *yang kemiringannya … memberikan*: course 0 each | *tetapan laju meningkat dengan naiknya suhu*; *plot ln k terhadap 1/T menghasilkan garis lurus dengan kemiringan −E_a/R*; E_a *diperoleh dari kemiringan itu* |
     | *Pada sebagian besar reaksi, kepekaan ini mengikuti satu hukum … mengubah tetapan laju … menjadi garis lurus* (10.4:15–18) | *sebagian besar*; a law that "turns" data into a line | *Pada kebanyakan reaksi, …*; the plain statement that k measured at several temperatures gives, in the plot, a straight line whose slope gives the barrier height (*dapat ditentukan dari …*) |
     | *Sebagian besar pertemuan antara radikal hidroksil dan molekul metana berakhir dengan keduanya saling menjauh lagi tanpa berubah* (10.4:22–23) | *pertemuan*, *berakhir*, *menjauh*: course 0 | most collisions do not lead to reaction (*kebanyakan tumbukan … tidak menghasilkan reaksi*); the two molecules separate unchanged |
     | *energi yang hanya dapat dipasok oleh tumbukan*; *tumbukan yang energinya cukup* (10.4:24–27) | *dipasok* 0; *yang X-nya* | the energy *berasal dari energi kinetik molekul yang bertumbukan*; *tumbukan dengan energi yang cukup*; no definition of E_a added (item 1) |
     | *Fraksi molekul yang cukup cepat bertambah tajam seiring kenaikan suhu … tetapan laju ikut bertambah bersamanya* (10.4:25–27) | *seiring*, *bersamanya*: calques of "with" | *pada suhu yang lebih tinggi, fraksi molekul yang cukup cepat jauh lebih besar, sehingga tetapan laju juga meningkat*; "steeply" and the figure reference stay |
     | *… sehingga 1/T berdiri sendiri, kita memperoleh* (10.4:61–62, 90) | *kita* doing a derivation step (course 0) | *Dengan mengambil logaritma alami kedua ruas … diperoleh*; *sehingga:* before the display |
     | *Kemiringan itu juga dapat dibaca dari grafik dengan penggaris* (10.4:102) | no frame for reading a slope | *dapat ditentukan langsung dari grafik dengan penggaris* (the ruler stays) |
     | *Harga yang harus dibayar untuk garis lurus itu adalah sumbu yang suhunya berjalan terbalik* (10.4:109–111) | English idiom | *Akibatnya, suhu pada sumbu itu makin tinggi ke arah kiri* (memory) |
     | *… juga memberi tahu kita seberapa besar suatu pemanasan tertentu mempercepat reaksi* (10.4:228–229) | *memberi tahu kita*, *pemanasan* | *Dari bentuk dua suhu … dapat dihitung k menjadi berapa kali bila suhu dinaikkan dari T₁ ke T₂* (R46) |
     | *laju setiap reaksi menjadi dua kali laju semula setiap kali suhu naik 10 K* (10.4:233–234, misconception) | *laju semula*, *suhu naik*: course 0 | the rule as courses state it: *laju setiap reaksi menjadi dua kalinya untuk setiap kenaikan suhu 10 K* (the 10 K from `\val`; R43) |
     | *tanda minusnya terserap* (misconception box) | metaphor in a math step | the operation: with the terms in reverse order, the minus sign is no longer needed (*tanda minus itu hilang*) |
     | *hanya menjadi X kali nilai semula, dan tetapan laju … menjadi Y kali nilai semula* (10.4:247–250; opener:7; practice:58) | *nilai semula* in every clause | *Untuk kenaikan 10 K yang sama, k … hanya menjadi X kali, dan k … menjadi Y kali* (R46: the reference named once) |
     | *reaksi balik melintasi penghalang yang sama dari sisi yang lain* (10.4:264–265); *penghalang … yang harus didaki* (10.4:380–381, 471–472) | crossing and climbing images; *melintasi*, *didaki* 0 | the same barrier, starting from the products (*melewati*, course-attested); radicals that recombine *tanpa penghalang energi sama sekali*; a negative E_a cannot be the height of an energy barrier that the reactants must pass (*harus dilewati*) |
     | *Grafik ln k terhadap 1/T disebut grafik Arrhenius* (10.4:78) | none: the frame *X disebut Y* matches | keep; only the name is open (item 8) |
     | *Ekspresi Arrhenius hasil evaluasi …* (10.4:403, 453; practice:17, 42, 55, 60) | *ekspresi*, *hasil evaluasi*: 0 | *persamaan Arrhenius yang direkomendasikan untuk …* (item 8) |
     | *model iklim … parsel udara* (10.4:486–489) | *parsel udara*: a word of atmospheric science | *udara di setiap tempat dan ketinggian* (R2b) |
     | headings *Tetapan Laju yang Naik bersama Suhu*, *Garis Lurus terhadap Kebalikan Suhu*, *Pengaruh Pemanasan Kecil …*, *Satu Penghalang Dilihat dari Dua Sisi* (10.4:20, 54, 226, 262) | clause, image and calque headings | topic headings (R53) |
     | chapter title *Laju Reaksi dan Tahap-Tahap di Baliknya*; opener *Separuh dosis amoksisilin meninggalkan tubuh …* (opener:3–8) | an English hook; *di baliknya* | *Laju dan Mekanisme Reaksi* (R53); a plain introduction under *Pendahuluan* (§9) |
- **R40. Connectives of the English voice**: Accordingly → *Karena itu*, *Dengan demikian*, *Maka* (vary); Hence,
  mid-sentence → *karena itu*, *jadi*; Note that / Notice that (guarding against a misreading) → *Perhatikan bahwa*
  (sparingly); Not X but rather Y → *bukan X, melainkan Y* (with nouns), *tidak X, tetapi Y* (with verbs and
  adjectives; the standard pairing, memory); While X, Y (concession) → *Meskipun X, Y* (not *Sementara*, which is
  temporal or contrastive); in good agreement with → *sangat sesuai dengan*; surprisingly → *Yang mengejutkan, …*;
  (0.3) so, to sum up a paragraph → *Jadi*; a consequence after a condition → *maka* (R39a item 6). No rhetorical
  questions.
- **R41. Name operations, not their results** (German lesson L2): *ambil logaritma alami kedua ruas Persamaan
  (10.11)* in an instruction, *dengan mengambil logaritma alami kedua ruas Persamaan (10.11) diperoleh* in exposition
  (0.3, R10), *eksponensialkan*; never two formulas, numbers or equation numbers side by side without a word between
  them (German lesson L1).
- **R42. Objects named by function**: the gas canister is *tabung gas* (*tabung gas A*, *tabung gas B*: what every
  Indonesian calls a gas cylinder), an ice bath *penangas es* (PASTI [Fisika]), a flask *labu*. The checker asks of
  every everyday or laboratory object: would a lecturer in Bandung or Yogyakarta say exactly this word?
- **R43. Misconception box.** The wrong idea in italics, as in English, worded so it is recognizable at a glance as the
  wrong idea: *Sebagian mahasiswa menyangka bahwa …*; *Mudah sekali mengira bahwa …*; *Satu tafsiran yang umum ialah
  …*; never *Banyak mahasiswa* ("many students"); vary the opener within a chapter (style_guide §9). Where Indonesian
  students hold the wrong idea in another form than English students, the box states the Indonesian form and keeps
  the English argument (as the Chinese R43; a content change goes to OS first).
  **10.4 checked (0.3): no localization.** Chinese courses teach the 10 K rule as a rise to 2–4 times, so the Chinese
  box was adapted. Indonesian teaching states it as a doubling:
  - **Corpus:** the UI module writes that k rises steeply with temperature, *hampir dua kalinya untuk setiap kenaikan
    10 °C* (RM 4, UI1; one of two sources; ITB states no rule).
  - **Memory, not verified (about 80% sure):** Indonesian senior-high-school chemistry (*Kimia* grade XI, *laju
    reaksi*) and its national-exam problems state the rule as the rate becoming twice as large for every 10 °C rise.
    Problems sometimes give another factor (three times) as data, but the rule as taught is the doubling.
  - So the English box fits Indonesian students as it is: the wrong idea is the doubling for every reaction, and the
    computed case, the argument and the `\val` numbers stay.
  - **Only the wording changes:** the rule in the course's form, *menjadi dua kalinya untuk setiap kenaikan temperatur
    10 K* (the 10 K from `\val`, as in the English; R46, R39a test cases). The kelvin stays: a step of 10 K and one of
    10 °C are the same, and the box computes in kelvin.
  - Flag for OS: none needed; the native reader may confirm the school form.

## 5a. Scientific fidelity: meaning beyond the numbers

R1 protects the numbers; these rules protect what the sentences claim. A fluent Indonesian sentence that states a
different condition, direction or relation is a translation error, however well it reads.

- **R44. What must survive translation unchanged.** A scientific-fidelity checker compares each English sentence with
  its Indonesian version for:
  1. **Conditions and qualifiers**: negation and its scope (*tidak semua …* "not every" against *tidak satu pun …*
     "none"); only if (*hanya jika*, a necessary condition) against if, provided that (*jika*, *asalkan*, sufficient),
     which reverses the logic; unless (*kecuali jika*); approximately, about, at most, at least (*sekitar, kira-kira,
     paling banyak, sekurang-kurangnya*); in the limit, for small x, at low pressure; usually against always (*biasanya,
     selalu*); the scope of *hanya* ("only"), which attaches to what follows it.
  2. **Sign and direction**: increase against decrease (*naik, bertambah* against *turun, berkurang*); forward against
     reverse (*reaksi maju, reaksi balik*); from A to B (*dari A ke B*); heat taken up against given off (*menyerap,
     melepaskan kalor*); **on against above**: a point *pada kurva* lies on the curve, *di atas kurva* lies above it;
     which side of the barrier.
  3. **Quantitative relations**: twice, half, n times, proportional, inversely proportional, scales as; numerator and
     denominator (*pembilang, penyebut*); per mole, per mole of reaction, per molecule. The table in R46 fixes the
     phrasings.
  4. **Conditions held fixed**: constant pressure against constant volume (*tekanan tetap, volume tetap*), in
     concentration units against in pressure units, at equilibrium.
  5. **Distinctions the book draws**: rate against rate constant (*laju reaksi, tetapan laju*); reaction rate against
     molecular speed (*laju reaksi, laju rata-rata molekul*; never *kecepatan* for a speed, which is velocity);
     activation energy against the energy of reaction (*energi aktivasi, energi reaksi*; Derivation 10.1 shows the
     latter is Δ_rU° for gas-phase rate constants in concentration units, so never *entalpi reaksi* or *kalor reaksi*
     there); Δ_rU° against Δ_rH°; extent of reaction against progress of the reaction (*derajat kemajuan reaksi*,
     *jalannya reaksi*); a single step against several steps; order against molecularity (*orde reaksi*,
     *molekularitas*); equilibrium against steady state (*kesetimbangan*, *keadaan tunak*); the thermodynamic K against
     K_c (*tetapan kesetimbangan termodinamika*, *tetapan kesetimbangan konsentrasi*); a line in an energy profile
     against an energy level (*garis reaktan* against *tingkat energi*). The term base's "Context form" column lists the
     pairs it knows.
  6. **Number, definiteness and time, which English marks and Indonesian does not**: where singular or plural carries
     the argument ("a single step", "two paths side by side", "several steps", "each point", "every reaction"), the
     Indonesian makes it explicit (*satu tahap elementer saja, dua jalur yang berlangsung berdampingan, beberapa tahap,
     setiap titik, setiap reaksi*); where "was" reports one measurement and "is" a general law, the Indonesian keeps that
     difference by a word (*diukur pada …*, *pernah diukur*, against *adalah*, *berlaku*).
  7. **(0.3) Measured, fitted and evaluated** are never interchanged:
     - **measured:** *hasil pengukuran*, *yang diukur*; *terukur* in labels;
     - **fitted:** *hasil pencocokan*, *dicocokkan dengan*;
     - **evaluated:** *yang direkomendasikan*, defined once (R39a item 8).
     "Recommended only between a and b K" shares the verb (*hanya direkomendasikan antara …*). The general Arrhenius
     law (*persamaan Arrhenius*) and an evaluated k(T) of its form (*persamaan Arrhenius yang direkomendasikan untuk
     …*) stay apart (trap 6).
- **R44a. Scope of the fidelity check in rerun 2** (new in 0.3; plan step 5).
  - **What it compares: meaning only.** The fidelity checker comments only on:
    - claims, conditions and qualifiers;
    - signs and directions;
    - quantitative relations (R44, R46);
    - numbers, references and the term traps (R44.5, the term base).
  - **Never on wording or style:**
    - no smoother or more literal sentence;
    - no request for the English sentence order or sentence count (R38);
    - no flag on a register choice of R39a unless that choice changes what a sentence claims. Examples that do: a
      definition of E_a as a minimum energy added; a lost "roughly"; "n times" turned into "n times more"; a lost
      "unchanged".
  - **A flag** names the error and the English it departs from. The fixer words the repair in the register of R39a.
  - The mechanical diff of `\val`, `\ref`, `\label`, `\term`, `\SI` and equations runs as in the first check.
- **R45. Symbols and words agree.** An axis label, a subscript and the running text name the same thing (Spanish
  R43b).
- **R46. Quantitative phrasings.** Indonesian has the same "times more" ambiguity as English, and two words that look
  alike: *sebesar* gives the amount of a change ("by"), *menjadi* its result ("to"); after a verb of change (*naik,
  turun, bertambah, berkurang, meningkat*) *hingga* and *sampai* can mean either and are not used. Ranges *dari a
  sampai b* are not affected (R22). *kali lipat* ("-fold") is usually read as "to n times", but not by every reader;
  it is not used (course 0, WP 0; CO §5). Use the middle column, and keep the English variables and placeholders bound
  to the same quantities when recasting.
  **The safe form (0.3).**
  - **What changed.** Pilot 1 wrote *menjadi n kali nilai semula* in every clause (15 times in 10.4, the opener and
    practice, 4 more in the solutions). The course texts never write *semula* (0). They write *menjadi n kali lebih
    cepat* (ITB 1), *dua kalinya* (UI1 1) and the plain ratio *dua kali laju …* (2) (CO §5).
  - **Why *lebih* goes.** *n kali lebih besar / lebih cepat* is common and usually meant as "n times as large", but
    a careful reader can take it as n + 1 times (the excess is n times). The book states a factor, so it must not.
  - **The safe forms:**
    - ***menjadi n kali*** for a result. The reference (the starting temperature, or *dari T₁ ke T₂*) is named once
      in the sentence or the clause before it.
    - ***adalah n kali X*** (or *sama dengan n kali X*) for a ratio of two named quantities.
    - ***dua kalinya*** (UI1) or *menjadi dua kali* for a doubling.
    - ***semula*** only where nothing else in the sentence names the reference, and then the short form *menjadi n
      kali semula*, at most once per paragraph. Never *nilai semula* and *laju semula* in each of several clauses.
  - **Never in a quantitative claim:** *lebih* together with *kali*; *meningkat n kali* or *naik n kali* without
    *menjadi* (by or to?).
  - About 75% sure that these forms read as natural and unambiguous **[native]**.

  | English | Use | Avoid (why) |
  | --- | --- | --- |
  | A is n times B; k at T₂ is n times that at T₁ | *A adalah n kali B*, *A sama dengan n kali B*; *tetapan laju pada T₂ adalah n kali tetapan laju pada T₁* | *A n kali lebih besar daripada B* (read as n or n + 1 times) |
  | k rises by a factor of n; speeds up n-fold; n times faster | *k menjadi n kali bila temperatur dinaikkan dari T₁ ke T₂*; *untuk kenaikan 10 K yang sama, k hanya menjadi n kali*; where nothing else names the reference, *menjadi n kali semula* (once). Opener: *jika temperatur dinaikkan … K, laju reaksi … menjadi n kali* | *n kali lebih cepat* (n or n + 1), *meningkat n kali*, *naik sebanyak n kali*, *naik n kali lipat* (by or to?); *n kali nilai semula* repeated in each clause (0.3) |
  | doubles; a doubling | *menjadi dua kalinya*, *menjadi dua kali*; the rule of 10.4: *menjadi dua kalinya untuk setiap kenaikan temperatur 10 K* (R43); *penggandaan* only where its referent is stated in the same sentence | *bertambah dua kali* (= triples, for a careful reader); *naik dua kali lipat*; *dua kali lebih cepat* |
  | a factor of n below; n times more slowly (n > 1) | make the larger quantity the subject: *nilainya pada 298 K adalah n kali nilai di sini*; *laju penghilangan metana di dekat permukaan bumi yang hangat n kali laju di udara dingin itu* | *n kali lebih kecil*, *n kali lebih lambat*, *berkurang n kali*; never a typed "1/" before a `\val` (R1) |
  | n times too fast | *n kali laju yang sebenarnya* (*terlalu cepat, sampai n kali …* removed: *sampai* can read as "up to") | *n kali terlalu cepat* |
  | falls by the factor f (f < 1); multiplies k by f | *berkurang, yaitu dikalikan dengan faktor f*; *mengalikan k dengan f* | *berkurang f kali* |
  | by what factor does k change | *k menjadi berapa kali jika temperatur dinaikkan dari … ke …?* (the reference in the question; *semula* only if none is named) | *k berubah berapa kali*, *berapa kali k meningkat* (by or to?; the ITB exercise form, CO §5) |
  | find the factor by which A exceeds B (a ratio) | *tentukan rasio A terhadap B* | *berapa kali lebih besar A daripada B* (reads as the excess) |
  | rises by x% (an amount) | *meningkat x%*; *meningkat sebesar x%* (0.3: *meningkat* for k and T, as the course texts; *naik* is not wrong) | *meningkat menjadi x%* (= to x%); *meningkat hingga x%* (either) |
  | rises to x; reaches x | *meningkat menjadi x*; *mencapai x* | *meningkat x* (= by x) |
  | increase / decrease by d (an amount) | *bertambah sebesar d*; *turun sebesar d*; *ln k turun d* | *turun menjadi d*; *turun hingga d* |
  | is only x% of A | *hanya x% dari A* | |
  | lies x% above the fit | *x% lebih tinggi daripada hasil pencocokan* | *x kali di atas* |
  | differ by less than U | *berselisih kurang dari U* | |
  | the ratio of a to b | *rasio a terhadap b* (a/b) | *rasio b terhadap a* (reversed); *perbandingan* beside *rasio* in one section |
  | proportional to; inversely proportional; roughly as 1/T² | *berbanding lurus dengan*; *berbanding terbalik dengan*; *kira-kira berbanding lurus dengan 1/T²* | *sebanding* for "inversely" |
  | numerator, denominator | *pembilang*, *penyebut* | |
  | half; twice | *setengah*, *separuh*; *dua kali* | |
  | about x; roughly | *sekitar x*; *kira-kira x* | *sekitar kira-kira x* (redundant) |
  | at most; at least | *paling banyak*, *paling tinggi*; *sekurang-kurangnya*, *paling sedikit* | |
  | only if; unless | *hanya jika*; *kecuali jika* | *jika* for "only if" (reverses the condition) |
  | (alt text, long description) runs from y₁ at T₁ to y₂ at T₂ | *berjalan dari y₁ pada T₁ kelvin ke y₂ pada T₂ kelvin* (each value bound to its temperature by *pada*) | *dari y₁ sampai T₁* (two numbers side by side, spoken as a range) |
  | (alt text) reaches y at T | *mencapai y pada T kelvin* | |
  | (alt text) a range of one quantity from a to b | *dari a sampai b kelvin*; *antara a dan b kelvin* | a range whose two ends are different quantities |

- **R47. Precise terms over general words** (Spanish R43g): *tumbukan dengan energi yang cukup* (collisions above the
  needed energy; 0.3, the course's *dengan energi …* frame for 0.2's *yang energinya*) for "the more energetic
  collisions", not *tumbukan berenergi tinggi* alone; *energi aktivasi lokal*
  where the English says local activation energy; *kemiringan*, *titik potong*, *ekstrapolasi* where the English uses
  the terms; the quantity that depends is named: *ketergantungan k pada temperatur*.
- **R48. Errors in the English source** are reported, never fixed only in Indonesian. A translator or checker who
  suspects an error (a wrong sign, a mislabeled figure, a claim that contradicts a number) writes a flag "source
  error?" with the English file and line; OS's team decides; if the English changes, every edition changes from the
  same fix (R0). Until then the Indonesian translates what the English says. Where the English is only ambiguous, the
  Indonesian states the meaning the section supports, in plain words, and the flag "source wording?" goes to the
  English candidate list (`checks/questions_id.md` Part C); a reading that would change what the English says is not
  taken.

## 6. Names, subscripts, chemical names

- **R49. Scientists' names in Latin script, as in English**, with the common noun lowercase before the name (EYD *huruf
  kapital* rule 4: "hukum Archimedes"; RN §3): *persamaan Arrhenius* (40/12), *distribusi Maxwell–Boltzmann*,
  *persamaan van 't Hoff* (lowercase *van*, as the English), *mekanisme Lindemann–Hinshelwood*. Unit names from persons
  are lowercase (R17). Joined names keep the English en dash (Maxwell–Boltzmann, Krischer–Eiswirth–Ertl; corpus and WP
  write a hyphen, which is a typographic difference only **[native]**). Names are not tagged `\en{}` and not
  italicized. The authors keep their names as in English on the cover, title page and authors page. Unlike Chinese,
  Indonesian needs no transliteration rule: every source writes the Latin names.
- **R50. Subscripts** (provisional **[native]**): IUPAC and book subscripts stay as in English, upright Latin
  (E_a, K_c, K_w, Δ_r, Δ_f, Δ_vap, Δν_g, c°, p°, T_1, T_2). The forward and reverse subscripts f and r of E_a,f, E_a,r,
  k_f, k_r stay (as in Chinese; `notation.md`: no new symbols), explained once at their first use in the section:
  *subskrip f dan r menandai reaksi maju dan reaksi balik (dari kata Inggris \en{\textit{forward}} dan
  \en{\textit{reverse}})*. Indonesian letters (m for *maju*, b for *balik*) would be new symbols. The English accepts
  the same r in Δ_r and k_r, so the Indonesian does too. The spoken word before a letter subscript in HTML labels is
  *indeks* ("q indeks R"; strings glossary) **[native]**.
- **R51. Chemical names** in the current Indonesian IUPAC-based form (term base): *metana, radikal hidroksil, nitrogen
  monoksida* (never *oksida nitrat*, which suggests nitrate), *nitrogen dioksida, dinitrogen tetroksida, dinitrogen
  pentoksida, radikal nitrat* (NO₃; never *nitrogen trioksida*, a WP redirect to N₂O₃), *ozon, radikal metil*
  (radicals in formulas and the short form *radikal OH*: R2a). Absorbed
  spellings follow PUPI (*-tion* → *-si*, *c* → *k*, *-ic* → *-ik*: *aktivasi, katalis, eksotermik*). Formulas as in
  English (upright), phase labels (g), (l), (s), (aq) unchanged. Elements as KBBI and WP: *sesium, platina*.
- **R52. Math**: sin, cos, ln, exp, log as in English (Indonesian school and university texts write them so; memory;
  `strings_id.OPERATORS` is empty). Indonesian words never appear inside math except through `\text{}`, and the pilot
  needs none.

## 7. Titles are topic headings; back-translations are notes

- **R53. Titles** of chapters, sections, subsections and boxes are **topic headings** in the form Indonesian lecture
  notes give them (0.3): a noun phrase that names the topic, written from what the section does, not from the English
  heading's image or wording, in title case (R36).
  - **Heading shapes relied on,** all from the course texts (TU §E):
    - *X dan Y*: *Temperatur dan laju reaksi* (UI1, UI2), *Konsentrasi dan laju reaksi*;
    - *Pengaruh X terhadap/pada Y*: *pengaruh temperatur pada …* (ITB, UI1);
    - *pe-an* nouns: *Penentuan energi aktivasi* (UI2), *Perubahan laju dengan waktu*;
    - *Hubungan X dengan Y* (14 in running text and syllabus cells);
    - a term as the whole heading: *Energi aktivasi*, *Persamaan Arrhenius*, *Mekanisme reaksi*, *Teori Tumbukan*.
  - **Not used,** because no course heading has them:
    - a clause on the head noun (*Tetapan Laju yang Naik bersama Suhu*);
    - a viewpoint or image (*Dilihat dari Dua Sisi*, *di Baliknya*);
    - math in a title (it goes into the PDF bookmark).
    One course heading has *yang* (ITB, *Faktor yg Mempengaruhi Laju Reaksi*); keep it rare.
  - Two headings of one section do not share both shape and head noun. Standard names of the field may be titles
    (CLAUDE.md rule 4).
  - **Back-translations are notes, not constraints.** The literal back-translation and the change of emphasis stay in
    the table below as a note for OS; they no longer constrain the form. A heading may change emphasis where the topic
    form needs it, as long as the table says how. The native reader reads them once.
  - **The subsection rows are candidates** for the rerun-2 rewrite. The rewriter may choose another heading of these
    shapes and records it with its back-translation in `checks/rerun2/rewrite_notes.md`.
  - Titles were not checked against the contents pages of Indonesian commercial textbooks (none could be opened; R6).

| What it is | English | Indonesian | Literal back-translation | Change of emphasis |
| --- | --- | --- | --- | --- |
| Book title | Physical Chemistry | Kimia Fisik | Physical chemistry | none; *kimia fisika* (KBBI) named once in the preface (R12) **[native]** |
| Subtitle | A living, adaptable textbook | Buku Ajar yang Terus Diperbarui dan Dapat Diadaptasi | A textbook that is continually updated and can be adapted | "living" made explicit as "continually updated", what the preface means by it (as Chinese); a literal *buku ajar hidup* reads oddly (RT) |
| Part I | Thermodynamics | Termodinamika | Thermodynamics | none |
| Part II | Kinetics | Kinetika Kimia | Chemical kinetics | adds "chemical", the field's name (RT 133/13, WP title), parallel to the Chinese |
| Part III | Quantum mechanics | Mekanika Kuantum | Quantum mechanics | none (ITB and UGM name the course *Kimia Kuantum*, a different scope) |
| Part IV | Spectroscopy | Spektroskopi | Spectroscopy | none |
| Part V | Statistical mechanics | Mekanika Statistik | Statistical mechanics | none; ITB's course *Termodinamika Statistik* would narrow the part (Chapter 27 is about rates), as in Spanish and Chinese |
| Chapter 0 | Foundations | Dasar-Dasar | Foundations, basics | none |
| Chapter 10 | Reaction rates and the steps behind them | Laju dan Mekanisme Reaksi (0.3; was *Laju Reaksi dan Tahap-Tahap di Baliknya*) | Rates and mechanisms of reactions | "the steps behind them" becomes "mechanism", the field's name for the steps behind a rate law (*mekanisme reaksi* course 27, a heading in UI1 and ITB; TU §E); *di baliknya* ("behind it") was an image **[native]** |
| Section 10.4 | Activation energy and the Arrhenius plot | Energi Aktivasi dan Grafik Arrhenius | Activation energy and the Arrhenius graph | "plot" becomes "graph" (R12 table); the form *X dan Y* is the course's |
| Subsection | Rate constants that climb with temperature | Pengaruh Temperatur terhadap Tetapan Laju (0.3; was *Tetapan Laju yang Naik bersama Suhu*) | The effect of temperature on the rate constant | the image "climb" becomes the topic; the subsection says that k rises, which the heading no longer says. Alternative of the same kind: *Temperatur dan Tetapan Laju* |
| Subsection | A straight line in the inverse temperature | Penentuan Energi Aktivasi secara Grafik (0.3; was *Garis Lurus terhadap Kebalikan Suhu*) | Determining the activation energy graphically | names what the straight line is for (UI2's heading *Penentuan energi aktivasi*; *ditentukan secara grafik*, CO §1); the line in 1/T is in the first sentence, not the heading |
| Subsection | What a small warming does to a rate constant | Perubahan Tetapan Laju pada Kenaikan Temperatur Tertentu (0.3; was *Pengaruh Pemanasan Kecil pada Tetapan Laju*) | The change of the rate constant for a given rise in temperature | "small warming" becomes "a given rise in temperature" (*pemanasan* 0 in the course texts); the shape differs from the first subsection's *Pengaruh … terhadap …* |
| Subsection | One barrier seen from both sides | Energi Aktivasi Reaksi Maju dan Reaksi Balik (0.3; was *Satu Penghalang Dilihat dari Dua Sisi*) | Activation energies of the forward and reverse reactions | the image "seen from both sides" becomes what is seen: the two activation energies |
| Subsection | Plots that bend | Kelengkungan Grafik Arrhenius (0.3; was *Grafik Arrhenius yang Melengkung*) | The curvature of the Arrhenius graph | a *ke-an* noun for the *yang* clause; names the graph (the English heading leans on the section title), as in Chinese. The old heading is an acceptable alternative (TU §E: the *yang* is mild here) |
| Example 10.x | The activation energy from two temperatures | Energi Aktivasi dari Dua Temperatur | Activation energy from two temperatures | none |
| Derivation 10.x | The two activation energies and the energy of reaction | Hubungan Energi Aktivasi dengan Energi Reaksi (0.3; was *Energi Aktivasi Reaksi Maju dan Balik serta Energi Reaksi*) | The relation of the activation energies to the energy of reaction | the course shape *Hubungan X dengan Y*; "two" is no longer explicit, because the subsection heading above names forward and reverse. Avoids two headings in one subsection with the same head noun. *energi reaksi* stays (trap 5) |
| In practice | Methane in cold air | Metana di Udara Dingin | Methane in cold air | none |
| Front matter | Preface; Goals; Who the book is for; How this book was made; A living textbook | Kata Pengantar; Tujuan; Untuk Siapa Buku Ini; Bagaimana Buku Ini Dibuat; Buku Ajar yang Terus Diperbarui | Foreword; Goals; For whom this book is; How this book was made; A textbook that is continually updated | "Preface" becomes the usual *Kata Pengantar* (30/10 against *prakata* 2/1; RT), babel's *Pendahuluan* (introduction) overridden |
| Front matter | Changing this book; What the book is made of; The rule files; Working with a language model; Making and sharing your version | Mengubah Buku Ini; Susunan Buku Ini; Berkas Aturan; Bekerja dengan Model Bahasa; Membuat dan Membagikan Versi Anda | Changing this book; How this book is put together; Rule files; Working with a language model; Making and sharing your version | "what … is made of" becomes "how … is put together" (0.1 had *Isi Buku Ini*, "contents of this book", which suggests a table of contents, while the section describes the files and the build) **[native]**; the last keeps "your" (*Anda*), the one heading that addresses the reader |
| Front matter | About the authors; Physical constants; Constants; Combinations at T = 298.15 K; Conversions | Tentang Penulis; Tetapan Fisika; Tetapan; Kombinasi pada T = 298,15 K; Konversi | About the authors; Physical constants; Constants; Combinations at T = 298.15 K; Conversions | none (the number from `\SI`, R1) |
| Back matter | Image credits; Index; Answers; Solutions | Sumber Gambar; Indeks; Jawaban; Pembahasan | Image sources; Index; Answers; Worked discussions | "credits" becomes "sources" (as Chinese); "Solutions" becomes the Indonesian word for worked solutions (§9) |

## 8. Front matter of the pilot

- **R54. What a translation adds** (the Spanish model: one line on the small-print page, a short preface section,
  nothing else):
  1. Small-print page, after the suggested citation: *Terjemahan bahasa Indonesia dari versi~\opchemversion{} edisi
     bahasa Inggris.* (Indonesian translation of version 2.1.1 of the English edition.) The version comes from the
     macro.
  2. The **PILOT sentence**, on the small-print page under the text (real text, not part of the watermark; the macro
     `\opchemidpilotnote` from `strings_id.PILOT_NOTE`) and on the HTML start page as a paragraph (the decorative
     "PILOT" mark stays the Latin word, OS's choice, `aria-hidden`). Same content as the Chinese sentence:

     > Ini adalah terjemahan uji coba yang hanya mencakup bagian awal buku dan satu subbab. Terjemahan ini dibuat oleh
     > agen kecerdasan buatan Claude dan belum dibaca oleh penutur asli bahasa Indonesia.

     Back-translation: "This is a trial translation that covers only the front part of the book and one section. This
     translation was made by Claude artificial-intelligence agents and has not yet been read by a native speaker of
     Indonesian." It contains no number (R1). *Uji coba* is the ordinary word for a trial or pilot; *bagian awal buku*
     the plain name of the pages before the text (Indonesian book anatomy: *bagian awal, bagian isi, bagian akhir*;
     memory); *agen kecerdasan buatan* because *agen* alone also means a sales agent or representative (memory)
     **[native]**.
  3. Preface, a short section at the end, *Tentang Terjemahan Ini* ("About this translation"), saying only what this
     pilot did: translated from English 2.1.1 by Claude Opus 5.5 agents under these rules; terms from KBBI, PASTI, EYD
     and counted university course materials; *kimia fisika* named once as the other name of the field (R12); not yet
     read by a native speaker. It also states the number convention once, as PUPI III.14 asks of every author: *Buku ini
     memakai koma desimal (\num{0.5}) dan spasi tipis di antara kelompok tiga angka (\num{12400}); titik tidak dipakai
     untuk memisahkan ribuan.* No claim the pilot has not earned.
  4. **Where the edition's files live** (OS decision 4, 2026-11-24, for every translation, as German, Spanish and
     Chinese): one sentence in *Mengubah Buku Ini* naming `translations/id/` and its folders. The preface leaves out
     the English sentence on the title check against commercial contents pages (OS decision 3, same date).
  5. **The watermark** (BRIEF; **[OS]** Part A item 4). The two pilots now draw it differently: Indonesian in the
     palette's goldB (E7DCC4), opaque, behind all text, between the cover art and the title (lowest text contrast on it
     5.5:1, measured); Chinese in gray 808080 at 25% opacity, 35°, 170 bp, in the shipout foreground of the cover
     (pipeline report). **Recommendation: one look for both, the Indonesian one** (goldB, behind the text, as an
     artifact): it follows OS's wording "large, light, behind the content", uses the book's own palette, and its
     contrast is measured; a translucent mark in the foreground sits on top of the title, so its effect on contrast
     depends on what lies under it. Angle and size should then match too (the Indonesian 52° and 150 pt fit the
     page diagonal); the Chinese pipeline would change three settings, the Indonesian none.

## 9. Box and feature names

Chosen by what each feature does (`spec/formatting.md` §3–5a), not by avoiding a literal rendering, and never Atkins
names. Evidence is weak for most (RN §5 and RT box rows: plain Indonesian words, few attested as labels); all are
approved by the decider and provisional for the native reader **[native]** unless an attestation is given.
`strings_glossary_id.md` §1 holds the exact strings of the build.

| What it does | English | Indonesian | Literal back-translation | Change of emphasis, evidence |
| --- | --- | --- | --- | --- |
| Opener: why the chapter is worth learning | Why it matters | Pendahuluan (0.3; was *Mengapa Ini Penting*) | Introduction | 0.3, after the Chinese native reader found the English opener odd (Chinese now 本章导读, "chapter guide"). *Pendahuluan* is how Indonesian course texts open a chapter: UI1 begins its kinetics chapter *1. Pendahuluan* (RM 1). Universitas Terbuka modules open each module with *Pendahuluan* (memory; a generic word, not one of UT's rubric names that R6 excludes). No clash: babel's preface name *Pendahuluan* is overridden by *Kata Pengantar* (§7). **The paragraph is written as a plain introduction, not as an English hook** (RM 1: name the field, give the everyday example as an example, say what the chapter covers with *akan dipelajari* or *dibahas*). The content and the three `\val` numbers of the English paragraph stay, but they no longer open the paragraph as a string of facts; the order of claims may change (R38). About 70% sure **[native]** |
| Opener: list of prerequisite sections | Before you start | Pengetahuan Prasyarat | Prerequisite knowledge | names the list's content, not the moment (as Spanish *Conocimientos previos*, Chinese 预备知识); *prasyarat* is the curriculum word ("MK prasyarat", ITS, UI; RN §5) |
| Opener: the chapter's sections | Sections | Subbab | Sections | none |
| One sentence under each section heading | Key idea | Gagasan Kunci | Key idea | none; not *Gagasan Utama* or *Ide Pokok*, the school words for a paragraph's main idea (RN §5) |
| End of chapter, one bullet per section | Chapter summary | Rangkuman Bab | Chapter summary | none; *rangkuman* attested as a summary heading (UNNES 20, UT 3; RT 26/9); *ringkasan* is babel's Abstract |
| Box: full derivation | Derivation | Penurunan | Derivation (lit. "bringing down") | none; the classroom word (*penurunan rumus*; RT 95/14), not *derivasi* (KBBI: linguistics only). *penurunan* also means "decrease": the capital and the number make the label unambiguous; never the label *Penurunan Persamaan*, which would read as "derivation of Equation n" (term base trap) |
| Box: problem solved step by step | Worked example | Contoh Soal | Example problem | none; attested (UT 11, UNNES 14; RT 70/10): approved; verified |
| Step: how to attack it | Method | Strategi | Strategy | stresses the plan; *Cara* ("way") and *Metode* are too general (RT 710/22 for *metode* in every sense) |
| Step: the working and the result | Answer | Penyelesaian | Working out, solution | names the working (UT 14; RT 136/12; *Jawab* UNNES 13, ITB 9 is the alternative) |
| Step: a similar problem for the student | Your turn | Giliran Anda | Your turn | none; *Anda* (R11); not *Coba Sendiri*, which is Try it |
| The bracketed answer in Your turn | Answer: | Jawaban: | Answer: | none |
| Box: 2–5 lines plugging numbers into one equation | Quick example | Contoh Singkat | Short example | none; the Indonesian Atkins (1994) predates Atkins's "Brief illustration" feature (memory), and *singkat* says what the box is |
| Box: a wrong idea, then why it is wrong | Common misconception | Miskonsepsi Umum | Common misconception | none; *miskonsepsi* is a KBBI entry ("salah pengertian", RT) and the term of Indonesian chemistry-education research (search summary) |
| Box: a real application with a number | In practice | Dalam Praktik | In practice | none; *praktik*, not *praktek* (WP 1,318 : 18; KBBI not checked, native reader B21); title "Dalam Praktik: …" |
| Box: history | A look back | Sekilas Sejarah | A brief look at history | names history explicitly (as Chinese 历史回顾); *Kilas Balik* means a film flashback |
| Run-in label in the flow | Math (Math note) | Matematika (Catatan Matematika) | Mathematics (Mathematics note) | none; never the slang *MTK* |
| End of chapter | Practice and challenges | Latihan dan Tantangan | Practice and challenges | none; items *soal latihan*, *soal tantangan* (*latihan* in every corpus; RT 186/13) |
| Item labels | P10.4, C10.2 | L10.4, T10.2 | Practice 10.4, Challenge 10.2 | letters follow the Indonesian words, as Spanish changed C to R; Chinese keeps P/C because Chinese has no letters |
| Label on conceptual items | (Concept) | (Konsep) | (Concept) | none |
| Label on math items | (Math skill) | (Keterampilan Matematika) | (Mathematical skill) | none |
| HTML: interactive figure | Try it | Coba Sendiri | Try it yourself | none |
| HTML: under each item | Show answer / Show solution | Tampilkan jawaban / Tampilkan pembahasan | Show answer / Show discussion | none |
| Back matter | Answers / Solutions | Jawaban / Pembahasan | Answers / Worked discussions | *pembahasan* is the Indonesian word for a worked solution of a problem (memory; RT 107/17 in various senses); keeps it apart from the step *Penyelesaian* |
| Under each figure (HTML) | Long description (and data) | Deskripsi lengkap (dan data) | Full description (and data) | the WCAG term "long description" has no Indonesian form (RN §5); the plain word, as Spanish |
| Front and back matter | Contents / Index | Daftar Isi / Indeks | List of contents / Index | none (babel; UNNES; verified) |
| Captions, references | Figure, Table, Equation, Section, Chapter, Part | Gambar, Tabel, Persamaan, Subbab, Bab, Bagian | Picture, Table, Equation, Subchapter, Chapter, Part | *Gambar* is "picture", the universal caption word (RT 916/21) |

## 10. Typography

- **R55. Italic as in English.** Indonesian is written in the Latin alphabet, so the English typography carries over:
  the wrong idea of a Common misconception box in italics; emphasis (rare) in italics (EYD *huruf miring* rule 2); the
  English term at a `\term` in italics (R14); names of people, institutions and products upright (EYD *huruf miring*
  rule 3 exception). Absorbed words already in Indonesian (*fon, skrip, repositori, internet*) are upright (PUPI
  II.4.2.1).
- **R56. Faces**: the English book's fonts (TeX Gyre Termes, Heros, the math fonts) cover Indonesian, which needs no
  letters beyond ASCII except in foreign names (Göttingen, é). `\term` in bold garnet as in English.
- **R57. Paragraphs** keep the English layout (no new first-line indent); Indonesian print books often indent
  (memory **[native]**), but the English design is shared by all editions.

## 11. Figures, alt texts, long descriptions, HTML

- **R58. Figures** come from the English compute scripts; the Indonesian layer replaces only words
  (`translations/id/strings/`). No number, curve or axis range changes. Fixed words in `strings_glossary_id.md`.
  - **a. Axis titles** keep the English pattern, quantity name, comma, symbol/unit, in sentence case: *Temperatur, $T$/K*;
    *Tetapan laju, ln[$k$/(cm³ molekul⁻¹ s⁻¹)]* (RT headline 5). **Exception (0.3): the inverse-temperature axis is
    labeled by the symbol alone, *#0 K/$T$*.** *kebalikan suhu* has 0 hits in both corpora, and the course texts
    write 1/T as a symbol. The long description says what it is in words (*#0 kelvin dibagi T*). Moderately sure;
    that Indonesian figures label this axis by the quantity alone is memory **[native]**.
  - **b. Alt texts**: one or two Indonesian sentences saying what the figure shows; **aim at 130–145 characters, at
    most 150** (the editorial target). The figure runner (`compute/run_id.py`) warns above 150 and fails above 160 or
    above the English length plus 10, whichever is larger (a few English alt texts are 151–157 long). Indonesian runs
    longer than English, so shorten the wording, not the content; the long description carries the rest (W3C's
    complex-image pattern; the number is the book's). Formulas a screen reader would spell may stay as in English
    (OH + CH4) when the English alt uses them; their digits are formula digits (R1a), not data.
  - **c. Long descriptions**: full Indonesian sentences, every placeholder `#n` exactly once, no typed data digit
    (formula digits copied from the English, the 4 of CH4, are not data; R1a). Units in
    words as spoken: *kelvin*, *sentimeter kubik per molekul per detik*, *kilojoule per mol*; *persen* where the English
    writes "percent". Values at temperatures by R46's last rows (*dari #11 pada #12 kelvin ke #13 pada #14 kelvin*).
    Line styles: *garis utuh*, *garis putus-putus*, *garis titik-titik*; markers: *lingkaran kosong*, *persegi kosong*;
    *batang galat*; *pita berarsir*; *panah berkepala dua*. A line in an energy profile is *garis reaktan*, never
    *tingkat energi* (R44.5). (0.3) The register rule R39a applies here too: *kemudian* rather than *lalu*, the plot
    frame (*Plot ln k terhadap 1/T …*), *yang direkomendasikan* for evaluated, *persamaan* for expression.
  - **d. CSV display heads** are translated (they become HTML table heads); the CSV files keep the point, the HTML table
    shows commas (pipeline: 127 cells).
  - **e. Language**: PDF `/Lang (id)` and HTML `lang="id"` (BCP 47; RN §4; tested in the smoke build). Screen readers:
    NVDA speaks Indonesian through eSpeak NG, and NVDA 2026.1 lists Indonesian among its math speech languages (User
    Guide, Math Settings, Speech, Language; opened); Windows Narrator has one legacy voice, Andika (RN §4). Declared
    support is not a test: untested here **[native]**. The acceptance test records the reader and its version, the
    browser or PDF viewer, the voice and the math settings, and what is heard for one decimal comma, one grouped
    number, one negative value, ln[k/unit], the Arrhenius derivative and one letter subscript.
  - **f. English spans** (WCAG 3.1.2): every English term named once (R14), English proper name made of English words,
    English acronym expansion and English quotation is in `\en{…}` (`/Lang en-US` in the PDF structure, `lang="en"` in
    HTML; pipeline tested). Tagging English proper names is this edition's preference; WCAG 3.1.2 does not require it.
    Not tagged: names of people, product names (Claude, ChatGPT, Zenodo), units, symbols, formulas, URLs, file names,
    acronyms used as Indonesian words (PDF, HTML, DOI, CODATA, IUPAC). An attribute (alt, aria-label, title) cannot
    carry a language change inside it, so English words there are read in the Indonesian voice; keep them few.
  - **g. Index**: Indonesian headwords in the Latin alphabet A–Z (no special collation; a letter with an accent in a
    foreign name sorts as the plain letter; a hyphen in a reduplicated or hyphenated headword is ignored in sorting);
    letter groups A–Z, then *Simbol* and *Angka*. **Not built yet**: `tools/index_forms.py` is a stub that writes empty
    files. Before the index counts as done, the tool must map inflected and reduplicated forms to the term-base
    headword, write the "lihat" references from the English term named once (R14) and from synonyms named once (R13),
    and a check must find no missing destination, duplicate or self-reference and the same order in PDF and HTML.

## 12. Limits of this draft

- No native speaker has read anything (BRIEF). The corpus is 35 PDFs, mostly from Java and Sumatra, thin for physical
  chemistry proper (one UT module, UI kinetics notes, ITB slides, UGM lecture slides, curricula); no open Indonesian
  physical chemistry textbook could be opened (RN, RT §3).
- KBBI stopped answering after about 90 lookups; claims beyond them are unchecked and say so, and OS gave up the
  registered account, so the native reader checks those words by eye (`checks/questions_id.md` B21).
- Box names and titles are plain Indonesian words chosen by function; none was checked against the Indonesian editions
  of commercial textbooks.
- The translationese list (R39), the quantitative table (R46) and the register rules (R9–R11) rest partly on memory of
  Indonesian editorial usage; the pilot check and the native reader test them.
- Screen-reader behavior with `lang="id"`, decimal commas and MathML is untested (RN §4).
- **Rerun 2 (0.3).**
  - **A thin corpus.** The register model rests on about 7,400 words of course text from two institutions (ITB
    slides; one UI course, module and slides). Only the UI module is continuous prose, and it follows an English
    general-chemistry textbook. A count of 0 means "not seen in 7,400 words", not "not used". Frames are taken where
    both sources or several files use them; single hits are leads.
  - **No native reader for this pass.** The verdict "stiff and uncommon" is the only native input; it named no
    sentence. The decisions marked with a confidence (*suhu* about 65%, settled in 0.3.1 as *temperatur*, *pra-eksponensial* about 60%, *persamaan* for
    expression about 60%, *yang direkomendasikan* about 65%, *grafik Arrhenius* about 55%, R46's safe form about 75%,
    *Pendahuluan* about 70%, OH without a dot about 55%) go to the native reader, if OS can arrange one. Until then
    the result is unverified (`checks/rerun2_plan.md`, Measure).
  - **Memory.** The 10 K rule as Indonesian schools teach it (R43) and several frames marked "memory" are not
    checked against a source.

## Decisions taken here (decider, provisional)

| Rule | Decision | Waits on |
| --- | --- | --- |
| R1a | identifiers (versions, URLs, DOIs, licenses, standards, labels, formula digits) never localized | – (fix, 0.2) |
| R8–R11 | standard Indonesian, formal register, *kita* or *kami* by who takes part (front matter: *kami* for the authors), bare imperatives without *-lah*, *Anda* wherever the English addresses the reader | native |
| R2a, R2b (0.3) | OH without a radical dot, *radikal hidroksil* in words at first mention (about 55% sure); *parsel udara* replaced by plain words; *model iklim* kept | native |
| R10 (0.3) | derivation steps impersonal; *kita* only for shared reasoning; no rate target | native |
| R12 | the norm-versus-classroom table: *kimia fisik, tetapan, orde satu, reaktan, temperatur* (0.3.1, native reader; 0.3 kept *suhu*), *laju rata-rata, faktor pra-eksponensial* (0.3: hyphen, about 60%), *grafik Arrhenius* (about 55%) | OS item 1, native |
| R38 (0.3) | the paragraph as the unit; the order of claims fixed | – |
| R39a (0.3) | register: the field's frames over the English image, impersonal derivations, topic before comment, metaphors recast; *persamaan* for expression (about 60%), *yang direkomendasikan* for evaluated (about 65%), *tumbukan*, *kenaikan suhu*, 1/T | native |
| R43 (0.3) | the 10 K rule is taught as a doubling in Indonesian (UI1; school memory, about 80%): box kept, worded in the course's form | native (confirm the school form) |
| R44a (0.3) | the rerun-2 fidelity checker compares meaning only, never wording | – |
| R15, R16 | decimal comma; thin-space groups from five digits; never point groups | native (EYD point groups in prose) |
| R18, R19 | unit products with the English space; *molekul* in units | native |
| R22, R27 | ranges with the en dash as in English (the book's convention; EYD prints an em dash); semicolons in lists of decimals | native |
| R33 | *tum-buk-an* by EYD's affix rule; words with base *-k* + *-an* added as found | native (check of breaks) |
| R46 | 0.3: *menjadi n kali* (result) and *adalah n kali* (ratio), the reference named once, *semula* at most once per paragraph; never *lebih* with *kali*; no *kali lipat* (about 75% sure) | native (polish) |
| R34 | Gambar 10.4, Persamaan (10.4), Subbab 10.4, Bab 10, Bagian II, Contoh Soal 10.2, L10.4, T10.2 | native |
| R36 | title case for headings and feature names | native |
| R49, R50 | Latin names as in English; f, r and all subscripts kept, explained once | native |
| R53, §9 | titles and feature names as in the tables; 0.3: topic headings (*Laju dan Mekanisme Reaksi*, new subsection candidates), opener label *Pendahuluan* (about 70%) | OS item 2 (back-translations now notes), native |
| R54 | PILOT sentence and translation line; one watermark look for both pilots | OS items 2 and 4 |
