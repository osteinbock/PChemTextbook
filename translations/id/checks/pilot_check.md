# Indonesian pilot: language and fidelity check of the Chapter 10 opener, Section 10.4 and the front matter

Checker: ID-K, a fresh agent (Claude Opus 5.5, `claude-opus-5-5`); did not translate. 2026-11-26, 11:58 ET. Role
model `translations/es/agents/checker_es.md` (scope, classes, severities, format), applied with the Indonesian files.
I flag; I do not edit. Not native: every judgment of Indonesian usage below is from memory, not verified, unless it
cites a rule file.

**Read in full:** `translations/pilots/BRIEF.md`; `translations/id/spec/style_id.md` 0.2,
`termbase_id_pilot.md` 0.2, `strings_glossary_id.md` 0.2; `checks/review_rules_gpt.md` and
`checks/review_rules_gpt_disposition.md`; the translators' notes in `checks/ch10_04/` (notes, english_issues,
terms_new, titles) and `checks/frontmatter/` (the same four); `spec/voice_textbook.md`;
`translations/es/agents/checker_es.md`; the counts of `translations/es/checks/pilot_check.md` and
`translations/de/pilot_report.md`.

**Compared sentence by sentence, against English 2.1.1:** `translations/id/src/ch10_opener.tex`, `ch10_04.tex`,
`ch10_04_practice.tex`, `ch10_04_solutions.tex` against `book/src/` of the same names; `translations/id/strings/ch10_04.py`
(figure labels, CSV heads, TikZ labels, alt texts, long descriptions, word values) against `book/compute/ch10/ch10_04.py`
and `book/compute/out/ch10_04.tex`; the filled Indonesian alt texts and long descriptions in
`build_comma/compute/out/`; `src/frontmatter_title.tex`, `_version.tex`, `_copyright.tex`, `_authors.tex`,
`_preface.tex`, `_instructors.tex` and `frontmatter/strings_front.py` against `book/src/frontmatter_*.tex`; the cover
lines, cover alt text and `PILOT_NOTE` in `strings_id.py` against `book/cover/cover.tex` and `cover_inter.tex`.

**Build read:** `translations/id/id_pilot.pdf`, comma build, copied at 11:54 while ID-W's rebuild held `build.lock`
(started 11:52), and the gate log of the previous run (`build_gate_log.txt`).

## Mechanical results

| Check | Result |
| --- | --- |
| `\val`, `\label`, `\ref`, `\term`, `\begin`, `\SI`, `\step`, item and solution keys, nine source files (my script, comment lines excluded) | identical counts in every file |
| Literal numbers and protected identifiers in the front matter and opener (R1a; versions, ISO 14289-2:2024, CC BY 4.0, WCAG 2.1, 1993, 1999, 630, 80 s, 610 µm, paths, URLs, DOI macro) | all English tokens present; Indonesian-only tokens are the added translation section (Claude Opus 5.5, `\num{0.5}`, `\num{12400}`) and S1 (twice) |
| `tools/english_left.py` on the PDF copy | 0 hits (the gate's run, PDF and HTML: 0) |
| `tools/collisions_id.py` on the PDF copy | 0 candidates |
| `tools/numbers_id.py` (gate log, not rerun) | 10 files, 0 problems |
| Alt texts, filled | 140, 140, 135 characters (translator's run), each placeholder once |

Not flagged here: the poor hyphenation breaks ID-T1 reported (*eksp-resi*, *meng-alikan*, *kemiri-nganlah*,
*Arr-henius*); they belong to `hyphenation_id.tex` and the build check.

**Checked and found right** (not flagged): every number, sign and direction; every R46 recast (*menjadi n kali nilai
semula*, *n kali laju yang sebenarnya*, the larger quantity as subject in In practice and the pentoxide solution,
*rasio … terhadap …*, *sebesar* for amounts); conditions held fixed (concentration units, high-pressure limit,
Δν_g = 0, dilute solution); the book's distinctions (rate and rate constant, Δ_rU° and Δ_rH°, K and K_c, *jalannya
reaksi*, *garis reaktan* and never *tingkat energi*, *pada kurva*, *persamaan* against *ekspresi Arrhenius*);
*kita* only for shared reasoning, *kami* for the authors throughout the preface and the note to instructors, *Anda*
wherever the English addresses the reader, bare imperatives without *-lah*; each `\term` with its English once in
`\en{\textit{…}}`, "also called the frequency factor" translated and nothing added; *apa pun*, *siapa pun*, *mana
pun*, *tidak seorang pun* separate and *meskipun* joined (R28); no Malaysian form (R8); term-base forms used
consistently; semicolons in the lists of decimals (R27); the translator's added explanation of the 14 = 7 × 2
measurements, checked against the long description of Figure 10.4 (seven per canister at seven temperatures).

## Flags

### Chapter 10 opener and Section 10.4

**E1.** Where: `src/ch10_04.tex:30`. Class: C (fluency, with a misreading). Severity: should-fix.
Now: `Ketergantungan pada suhu yang dihasilkannya dirangkum oleh \term{persamaan Arrhenius}`
Proposed: `Akibatnya, tetapan laju bergantung pada suhu dengan cara yang dirangkum oleh \term{persamaan Arrhenius}`
Why: the relative clause sits right after *suhu*, so it first reads "the temperature that it produces", and *-nya*
has no clear referent; the proposal names the quantity that depends (R47) and keeps "that results" as *Akibatnya*.

**E2.** Where: `src/ch10_04.tex:80–82`. Class: C. Severity: suggestion.
Now: `dengan metana dari dua tabung gas, satu pengukuran untuk setiap tabung, dan suhu kedua titik dalam`
Proposed: `dengan metana dari dua tabung gas, satu pengukuran untuk setiap tabung. Suhu kedua titik dalam`
Why: four comma segments in one sentence of about 45 words (R38 cap 40); a full stop before the second claim (the
paired points) reads more easily; content unchanged. The translator's added "one measurement per canister" is
correct (Figure 10.4 long description) and stays.

**E3.** Where: `src/ch10_04.tex:233` (Common misconception, italic statement). Class: C. Severity: should-fix.
Now: `Mudah sekali membawa dari kimia dasar aturan bahwa laju setiap reaksi`
Proposed: `Mudah sekali membawa aturan dari kimia dasar bahwa laju setiap reaksi`
Why: verb, adverbial, then object is English order ("carry over from general chemistry the rule"); Indonesian puts
the object right after the verb. This answers ID-T1's first doubt; *terbawa oleh aturan* would change the subject.

**E4.** Where: `src/ch10_04.tex:256`. Class: A (fidelity, scope of *hanya*). Severity: should-fix.
Now: `Aturan itu hanya menjadi pegangan yang cukup baik`
Proposed: `Aturan itu menjadi pegangan yang cukup baik hanya`
Why: before the verb, *hanya* also reads "the rule is merely a fair guide"; the English restricts where the rule
holds ("a fair guide only for activation energies near … and temperatures near room temperature"), and R44.1 says
*hanya* attaches to what follows. The sentence then reads *… cukup baik hanya untuk energi aktivasi di sekitar … dan
suhu di sekitar suhu kamar.* (The Spanish pilot's S10-1 is the same point.)

**E5.** Where: `src/ch10_04.tex:267`. Class: C. Severity: suggestion.
Now: `yaitu energi molekul-molekul yang bereaksi yang diplot terhadap jalannya reaksi.`
Proposed: `yaitu energi molekul-molekul yang bereaksi, diplot terhadap jalannya reaksi.`
Why: two *yang* in a row (*yang bereaksi yang diplot*), the stacked relative of R38.

**E6.** Where: `src/ch10_04.tex:447–448`. Class: C (fluency, with an attachment risk). Severity: should-fix.
Now (two replacements in the same sentence): (a) `dijumlahkan, dan jalur dengan` and (b)
`penghalang yang lebih tinggi, yang dapat diabaikan pada suhu rendah,`
Proposed: (a) `dijumlahkan, dan tetapan laju jalur yang` and (b)
`penghalangnya lebih tinggi, yang dapat diabaikan pada suhu rendah,`
Why: *jalur … bertambah lebih cepat* says the path itself increases (a calque of "gains"); and after *penghalang yang
lebih tinggi*, the comma clause *yang dapat diabaikan* can attach to the barrier ("a barrier negligible in the
cold"), the opposite of the point. With both changes: *dan tetapan laju jalur yang penghalangnya lebih tinggi, yang
dapat diabaikan pada suhu rendah, bertambah lebih cepat ketika dipanaskan dan, jika $A$-nya lebih besar, akhirnya
mendominasi.*

**E7.** Where: `src/ch10_04.tex:474`. Class: A (referent). Severity: suggestion.
Now: `kesetimbangan cepat sebelum tahap lambat menghasilkannya.`
Proposed: `kesetimbangan cepat sebelum tahap lambat menghasilkan energi aktivasi negatif.`
Why: final *-nya* can point to *tetapan laju yang terukur* (the nearer noun) instead of the negative activation
energy (Spanish S10-2 is the same point; the English "produces it" is also loose).

**E8.** Where: `src/ch10_04.tex:487` (In practice, second paragraph). Class: C. Severity: should-fix.
Now: `sebagai fungsi suhu, yang diambil dari ekspresi hasil evaluasi`
Proposed: `sebagai fungsi suhu menurut ekspresi hasil evaluasi`
Why: the comma clause *yang diambil* follows *suhu* and can read "the temperature, taken from evaluated expressions";
with the next *yang menggabungkan* it is a chain of two relatives (R38). The proposal leaves one relative, which
attaches to *ekspresi*.

**E9.** Where: `strings/ch10_04.py:117` and `:118` (`s104-fig3-long`, read only by screen-reader users). Class: A
(an apposition that identifies one thing with another). Severity: should-fix.
Now: (a) `reaktan ke puncak, yaitu energi aktivasi reaksi maju.` and (b)
`garis produk ke puncak, yaitu energi aktivasi reaksi balik.`
Proposed: (a) `reaktan ke puncak dan menandai energi aktivasi reaksi maju.` and (b)
`garis produk ke puncak dan menandai energi aktivasi reaksi balik.`
Why: *yaitu* right after *ke puncak* says "to the top, namely the forward activation energy", so the top of the
barrier becomes the activation energy; it is the arrow (the height) that stands for it. No number involved; the
runner's placeholder check is unaffected.

### Front matter, cover and PILOT sentence

**E10.** Where: `src/frontmatter_preface.tex:13`. Class: C. Severity: should-fix.
Now: `seberapa cepat perubahan itu sampai ke sana`
Proposed: `seberapa cepat perubahan itu mencapai keadaan akhirnya`
Why: *ke sana* ("there") has no place named before it; the English idiom "how fast it gets there" leaves its
destination implicit, Indonesian needs it said. This answers ID-T2's doubt 4; the first clause (*ke arah yang
ditempuhnya*) reads acceptably.

**E11.** Where: `src/frontmatter_copyright.tex:42`. Class: C. Severity: suggestion.
Now: `Teks, gambar, dan skrip buku ini dibuat drafnya, diperiksa, dan`
Proposed: `Draf teks, gambar, dan skrip buku ini ditulis, diperiksa, dan`
Why: *dibuat drafnya* beside two plain passives breaks the series (ID-T2's doubt 2); the proposal keeps the three
verbs parallel and the agent phrase *oleh sejumlah instans …* for all three. Whether *instans* is understood is for
the native reader.

**E12.** Where: `src/frontmatter_instructors.tex:35`. Class: A (quantity). Severity: suggestion.
Now: `lengkap seluruh buku, dalam versi PDF maupun HTML,`
Proposed: `lengkap seluruh buku untuk versi PDF dan HTML sekaligus,`
Why: *dalam versi PDF maupun HTML* can be read "in either version, a full build takes hours"; the English says the
build of both together can take a few hours.

**E13.** Where: `frontmatter/strings_front.py:19` (constants page note; the same string in `spec/strings_glossary_id.md`
§4). Class: B. Severity: suggestion.
Now: `ketidakpastian taksiran dibagi dengan nilai tetapan itu`
Proposed: `ketidakpastian yang ditaksir dibagi dengan nilai tetapan itu`
Why: the noun–noun *ketidakpastian taksiran* reads "the uncertainty of an estimate"; the English means the estimated
uncertainty.

**E14.** Where: `frontmatter/strings_front.py:31` (constants page table note; same string in the glossary §4).
Class: C. Severity: suggestion.
Now: `dan membawa lebih banyak digit hanya di dalam`
Proposed: `dan menyertakan lebih banyak digit hanya di dalam`
Why: *membawa digit* calques "carries more digits".

## Counts

Word basis: English 2.1.1, `wc -w` with comment lines removed (markup counted). 10.4: the four source files 4,620
words plus 483 words of alt texts and long descriptions = 5,103. Front matter: six files 3,004 words (the generated
constants page 514 included) plus cover lines and cover alt text, about 55 = about 3,060.

| Part | A | B | C | D | Total | error / should-fix / suggestion | Flags per 1,000 English words |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Opener + 10.4 (with figure texts) | 3 | 0 | 6 | 0 | 9 | 0 / 6 / 3 | 1.8 (A 0.6, C 1.2; should-fix 1.2) |
| Front matter, cover, PILOT sentence | 1 | 1 | 3 | 0 | 5 | 0 / 1 / 4 | 1.6 (A 0.3, B 0.3, C 1.0; should-fix 0.3) |
| **All** | **4** | **1** | **9** | **0** | **14** | **0 / 7 / 7** | 1.7 |

Paragraphs (including items, solutions, figure texts) with at least one should-fix: 10.4 about 6 of 67 (9%); front
matter 1 of about 35 (3%).

Comparison for 10.4 (different checkers and bases, so indicative only): German, 46 language flags in 4,603 words
(`wc` with LaTeX, without opener and figure texts; two checkers) = 10.0 per 1,000; Spanish, 16 flags (0 error, 3
should-fix, 13 minor) for 10.4 and the opener = 3.4 per 1,000 on 4,748 words (`wc` with comments). The Indonesian on
the Spanish basis: 9 in 4,748 = 1.9 per 1,000. The R46 table and the fidelity rules, applied before translating,
removed the class of calques that made up most of the Spanish flags (*por qué factor*, *X veces demasiado rápido*).

## Verdict

Read against the English, the Indonesian keeps the meaning everywhere: no number, sign, direction, condition,
quantity held fixed or distinction of the book was changed, and every quantitative phrasing follows R46 correctly.
As far as a non-native checker can judge, it reads as formal university Indonesian with the right *kita*, *kami* and
*Anda*; what remains are a few sentences built in English order and *yang*/*-nya* attachments a reader may misparse
(E1, E3, E6, E8), one *hanya* scope (E4) and one apposition in a long description (E9). None blocks the pilot; the
native reader's continuous read is still the test of fluency.

## For OS (at most 5)

1. **The preface's title-check sentence** (`src/frontmatter_preface.tex:70`): ID-T2 kept it and made it true by
   adding *edisi bahasa Inggris*; German and Spanish dropped it (OS decision 3, 2026-11-24). I find the Indonesian
   sentence accurate as written; keep it, or drop it to match the other editions.
2. **Suggested citation** (`src/frontmatter_copyright.tex:25`): the Indonesian title with the English edition's DOI,
   as Spanish does (ID-T2's choice 1).
3. **No sentence on the Indonesian pipeline's paths** in *Mengubah Buku Ini* (ID-T2's choice 3), against OS
   decision 4 for German and Spanish, which added one.
4. **"Started by Oliver Steinbock" as *Dirintis oleh*** (cover): "pioneered, opened the way", a little stronger than
   "started", as ID-T2 notes; it is OS's own byline. A plainer form would be *Dimulai oleh* (memory, not verified).
5. **Section 10.4, "Di sini kemiringannya adalah −Ea/R, dan Ea adalah energi …"** (`src/ch10_04.tex:128–130`): the
   Indonesian departs from the English on purpose (see the first source-wording item); confirm the departure.

## Source wording? (English 2.1.1, for the 2.2 candidate list)

1. `book/src/ch10_04.tex:118–119`: "Here the slope is −Ea/R, an energy that belongs to the rate …". The apposition
   makes the slope, a temperature in kelvins, "an energy". The Indonesian says that Ea is the energy (R48: the meaning
   the section supports). Possible English: "Here the slope is −Ea/R, and Ea is an energy that belongs to …".
2. `book/compute/ch10/ch10_04.py`, `s104-fig2-long`: "about 9.1 times above the line" (already in
   `checks/questions_id.md` Part C; the Indonesian states the ratio of k values).
3. `book/src/ch10_04.tex:444–446`: "Near 600 K, the rate constant passes through a minimum" follows an expression
   valid to 600 K that falls monotonically (ID-T1's item 2; 600 K is both `s104-t-Thi` and `s104-t-Tmin`).
4. `book/src/ch10_04.tex:449`: "shows how a fast equilibrium ahead of the slow step produces it": "it" can point to
   the measured rate constant or to the negative activation energy (E7).
5. `book/compute/make_constants.py` note, "…, using values recommended by CODATA" dangles (ID-T2's item 1; the
   Indonesian splits the sentence).
