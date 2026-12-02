# Indonesian term base for the pilot (termbase_id_pilot.md)

Version 0.3 (2026-12-01, ID-R, rerun 2); 0.1 by ID-D (the decider, Claude Opus 5.5), 0.2 (2026-11-26) by ID-R (the
reviser, Claude Opus 5.5) after the external review `checks/review_rules_gpt.md` (dispositions in
`checks/review_rules_gpt_disposition.md`; the changes are listed at the top of `spec/style_id.md`). Scope: the cover,
the front matter, the Chapter 10 opener, Section 10.4 with its practice items, solutions and figures, and the Chapter
10 vocabulary that 10.4 points back to. Built from `termwork/research_terms.md` (ID-T, 253 rows; "RT") and
`termwork/research_norms.md` (ID-N; "RN"). Rules are in `spec/style_id.md` (cited as R n); figure and interface words
in `spec/strings_glossary_id.md`. Written in English for OS; Indonesian only for the forms. Same structure as the
Chinese term base (`translations/zh/spec/termbase_zh_pilot.md`), section by section.

**0.3.1 (2026-12-02):** *temperatur* replaces *suhu* in every row, with *temperatur absolut* and *temperatur ruang* (a native reader; reasons in `spec/style_id.md`, Changes in 0.3.1). Evidence columns keep their counts.

**0.3 (rerun 2):** rows changed after step 2's check of the term base against Indonesian course texts:
- **Sources:** `checks/rerun2/term_use.md` ("TU") and `checks/rerun2/collocations.md` ("CO"); "course n" = n hits
  in about 7,400 words of course text from ITB and UI.
- **Changed:**
  - traps 6, 14 and 21;
  - rate constant, encounter, pre-exponential factor, Arrhenius plot, Arrhenius expression, the 10 K rule;
  - notes only: frequency factor, radical, top of the barrier, barrier;
  - intercept, graph/plot, plotted against, measured, evaluated, three-parameter expression, inverse temperature,
    temperature, hydroxyl radical, parcel of air, climate model;
  - a new row "rise in temperature";
  - Why it matters (§G).
- **Rules:** style_id R2a, R2b, R39a item 8, R43, R46, R53, §9.
- Rows not named here are unchanged. The course texts confirm *tetapan laju*, *energi aktivasi*, *laju reaksi*,
  *tumbukan*, *reaksi elementer*, *hukum laju*, *kemiringan* and *dapat* (TU §A–B).

## How to read the tables

Columns (the external review of the Spanish rules, point 1, applied from the start):

- **Preferred**: use exactly this form, in running text, figure labels, alt texts, long descriptions and CSV heads. A
  form may be affixed or reduplicated by grammar (*tetapan lajunya*, *reaksi-reaksi*) without counting as a departure.
- **True synonym [once]**: the same concept under another name. "[once: yes]" = named once in parentheses at the
  definition (`\term`) with *juga disebut* (R13), never again; "[once: no]" = acceptable, not named, not used.
- **Context form (not a synonym)**: a related but different concept, sense or use, with the word that names it. Never
  inserted as a synonym.
- **Avoid / note**: forms not to use, and why; editorial notes.
- **Evidence**: "C n/g" = n occurrences in g source groups of ID-T's corpus (35 university PDFs), with the largest
  groups where they matter; "PASTI [domain]" = Badan Bahasa's term database; "KBBI" = KBBI VI daring as quoted in RT
  (about 90 words were looked up before the daily limit; **"KBBI not checked"** = beyond the limit); "EYD" = the
  spelling rules, edition V; "WP" = id.wikipedia title (a lead only), "WP text n" = articles containing the phrase;
  "memory" = no source.
- **Status** has two fields (review point 2):
  - **approved** = chosen for this edition by the decider (no row is decided by OS yet); **provisional (native)** = the
    decider's choice, on the native reader's list (`checks/questions_id.md` Part B), used meanwhile; **provisional (no
    source)** = plausible standard wording that no opened source confirms.
  - **verified** = an opened source uses the preferred form for the same concept: a PASTI entry in the domain of the
    concept (chemistry, physics, chemical engineering, mathematics; information technology for software words), a
    KBBI entry with that sense, an EYD rule, the Creative Commons deed, or corpus counts in at least three source
    groups for the form in that sense. A WP title or redirect, a PASTI hit from an unrelated domain or in another
    sense, a search summary, a single document, counts of a word in all its senses, or "built from verified parts"
    does not verify; such a row may still be approved.
  - **Locked** for the pilot = "approved; verified". Every other row may change before the full book.

## T. Traps (read first)

| No. | The forms | What each means | Rule |
| --- | --- | --- | --- |
| 1 | *jalannya reaksi* / *derajat kemajuan reaksi* / *koordinat reaksi* / *tingkat reaksi* | *jalannya reaksi* = the progress of the reaction, the horizontal axis of an energy profile (C 4/4); *derajat kemajuan reaksi* = the extent of reaction ξ, a quantity in mol (PASTI [Kimia] has *jauh reaksi*, 0 use); *koordinat reaksi* = the defined reaction coordinate (PASTI [Kimia]); *tingkat reaksi* = used in the corpus both for reaction order and for conversion (UAD, UPN Yogyakarta) | Figure 10.4's axis and the alt text say *jalannya reaksi*; the opener's "extent of reaction" is *derajat kemajuan reaksi*; *tingkat reaksi* is never used (R44.5) |
| 2 | *tetapan* / *konstanta* | the same word "constant": *tetapan* is KBBI's chemistry sense and PASTI's form in [Kimia] and [Fisika]; *konstanta* dominates WP and engineering sources (R12 table) | *tetapan* for every constant of the book (rate, equilibrium, gas, Planck, Boltzmann); the *konstanta* form named once at the definition of each of the three chemistry constants (gas constant Ch. 1, equilibrium constant Ch. 8, rate constant 10.1), never mixed in running text. On the constants page every row says *tetapan* |
| 3 | *laju* / *kelajuan* / *kecepatan* | *laju reaksi* = reaction rate (KBBI Kim; PASTI [Kimia]); *laju*, *kelajuan* = speed (PASTI [Fisika] *kelajuan cahaya*, [Kimia] *laju molekul*); *kecepatan* = velocity, a vector (PASTI [Fisika]) | reaction rate *laju reaksi*, never *kecepatan reaksi*; molecular mean speed *laju rata-rata*, never *kecepatan rata-rata* (which a physicist reads as the mean velocity, zero for a gas at rest, without bulk flow); speed of light *laju cahaya* |
| 4 | *penurunan* / *diturunkan* | derivation (*penurunan rumus*); also "decrease" (*penurunan temperatur*); *diturunkan* = derived, lowered, or differentiated | the box label *Penurunan 10.1* (capital, number); in running text a decrease is *turun, berkurang*; "differentiate" is *mendiferensialkan* or *turunan … terhadap T*, never *diturunkan terhadap T*; never the label *Penurunan Persamaan* (reads as "derivation of Equation n") |
| 5 | *energi reaksi* / *entalpi reaksi* / *kalor reaksi* | the English "energy of reaction" in 10.4 is deliberately general; Derivation 10.1 shows it is Δ_rU° for gas-phase rate constants in concentration units | "energy of reaction" = *energi reaksi*; *entalpi reaksi* only where the English says enthalpy; *kalor reaksi* not in the pilot |
| 6 | *persamaan Arrhenius* / *persamaan Arrhenius yang direkomendasikan untuk …* | the general law k = A exp(−E_a/RT) / an evaluated k(T) of that form for one reaction over a stated range | the book draws this distinction. 0.3: one noun, *persamaan* (the course calls every formula so; *ekspresi* 0), and the distinction is carried by the qualifier. The evaluated k(T) names *yang direkomendasikan*, or its reaction and range, at its first mention in a paragraph, then *persamaan itu*. Never a bare *persamaan Arrhenius* for it in a paragraph that also speaks of the law (style_id R39a item 8). Was *ekspresi Arrhenius* |
| 7 | *keadaan tunak* / *keadaan stasioner* | steady state (kinetics; PASTI, WP) / stationary state (quantum mechanics, Ch. 13 on) | *pendekatan keadaan tunak*; never *keadaan stasioner* in kinetics |
| 8 | *penghalang energi* / *sawar* | the barrier of an energy profile (WP *Energi aktivasi*: "penghalang potensial (kadang-kadang disebut penghalang energi)") / PASTI [Fisika] *sawar energi*, *sawar potensial*; KBBI *sawar* = a fence or trap for animals (RT) | *penghalang* in Chapter 10 and for the potential barrier of Ch. 15 (*penghalang potensial*); *sawar* not used (0 in the corpus) |
| 9 | *oksida nitrat* / *nitrat oksida* / *nitrogen oksida* | calques of "nitric oxide" that suggest nitrate (UNIMED 3; WP redirects) / NOₓ in general | NO is *nitrogen monoksida* (WP title; WP text 85); *nitrogen oksida* only for the class |
| 10 | *endoterm* / *endotermik* / *endotermis* | KBBI *endoterm* is an animal (biology); KBBI points *endotermik* to *endotermis*; PASTI [Fisika], [Farmasi] *endotermik*; C *endotermik* 18/7, *endotermis* 6/1, *endoterm* 5/3 | *endotermik* and *eksotermik* as a pair (classroom, PASTI); KBBI's *endotermis* is a spelling variant, not named |
| 11 | *gas sempurna* | the "perfect gas" calque (UT 7, UGM-IT 2), banned by the English rules (CLAUDE.md rule 9) | *gas ideal* always |
| 12 | *tingkat energi* / *garis reaktan* | a quantized energy level (Part III) / the height of the reactant or product line in an energy profile | the long description of Fig. 10.4 says *garis reaktan*, *garis produk*; never *tingkat* there |
| 13 | *pada kurva* / *di atas kurva* | on the curve / above the curve | a point that lies on the curve is *pada kurva* (R44.2) |
| 14 | *sebesar* / *menjadi* / *hingga* / *kali lipat* / *n kali lebih …* | by (amount) / to (result) / either / -fold, usually read as "to" / n times as much, or n + 1 times for a careful reader | R46 table: *hingga* and *sampai* never after a verb of change (ranges *dari a sampai b* are fine); *kali lipat* not used; 0.3: *menjadi n kali* (result) or *adalah n kali* (ratio), with the reference named once; *semula* at most once per paragraph; never *lebih* with *kali* |
| 15 | *tabung* | a gas canister (*tabung gas*, what Indonesians call a gas cylinder) and a tube (*tabung alir*, flow tube) | the canister is always *tabung gas* (*tabung gas A*); the flow tube *tabung alir* with the English once (R14) |
| 16 | *nitrogen trioksida* | WP redirects it to *Dinitrogen trioksida* (N₂O₃), another compound | NO₃ is *radikal nitrat* |
| 17 | Malaysian forms | *kadar* (Malay: rate; Indonesian: content, concentration), *tindak balas*, *pemalar*, *pemangkin*, *tenaga* for energy, *jisim*, *haba*, *fizik* (memory; RN §6) | flagged as errors (R8) |
| 18 | *ketidakpastian* / *galat* / *kesalahan* | a stated uncertainty (metrology) / an actual error (*galat* = error in numerical work, KBBI "kekeliruan") / a mistake | "stated uncertainty" *ketidakpastian yang dinyatakan*; "each end point carries its own error in full" *galat* (an actual error is meant); error bar *batang galat* (a convention, not a claim) |
| 19 | *minimum* / *nilai terkecil* | a local minimum (k(T) "passes through a minimum") / the smallest value overall | *melewati suatu minimum* for 2 NO + O₂ in 10.4 |
| 20 | *pereaksi* | reactant, and also a laboratory reagent (PASTI [Farmasi] *reagent* → *pereaksi*) | *reaktan* for reactants (R12); *pereaksi* named once |
| 21 | *derivasi*, *alur*, *plot*, *parsel*, *isu*, *garpu*, *naskah*, *apendiks* | KBBI/PASTI senses that mislead: *derivasi* linguistics only (KBBI); *alur*, *plot* a story plot (KBBI); *parsel* a gift hamper (memory; *parsel udara* is BMKG's term, row B); *isu* a rumor (memory); *garpu* the cutlery fork; *naskah* a film script (PASTI); *apendiks* the anatomical appendix | Derivation *Penurunan*; the named plot *grafik Arrhenius*; 0.3: the noun *plot* only in the lecturers' frame *plot Y terhadap X* (course 8), never alone as a name; no verb *memplot*/*diplot* (course 0); 0.3: no *parsel udara* (style_id R2b); GitHub's Issues, fork, pull request stay English (R14); script *skrip*; appendix *lampiran* |
| 22 | *kesetimbangan* / *keseimbangan* | chemical equilibrium (PASTI [Fisika]; C 234/19) / balance in general, and pharmacy's form (C 87/13) | *kesetimbangan* in every chemical sense |
| 23 | *rasio a terhadap b* | a/b, the first named is the numerator | never reverse the order in translation (R46) |

## A. Kinetics vocabulary (Chapter 10 as 10.4 uses it)

| English | Where | Preferred | True synonym [once] | Context form (not a synonym) | Avoid / note | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| chemical kinetics (the field) | opener, preface | kinetika kimia | kinetika reaksi [once: no] | – | – | C 133/13; *kinetika reaksi* 100/19; WP title | approved; verified |
| reaction rate, rate of reaction | 10.4 | laju reaksi | – | *laju* alone = speed in kinetic theory (trap 3) | *kecepatan reaksi* (77/10, 42 in one engineering slide set) | C 871/22; KBBI Kim entry; PASTI [Kimia], [Fisika] | approved; verified |
| rate constant | 10.4 throughout | tetapan laju | konstanta laju [once: yes] (at the definition, 10.1) | – | *konstanta kecepatan* (old engineering), *koefisien laju* (WP) | C 80/11 against 63/13; PASTI [Kimia], [Teknik Kimia] *tetapan laju*; KBBI *konstanta* (Kim) = *tetapan*; WP *Konstanta laju reaksi* (R12); 0.3: course 35 (ITB 10, UI 25), *konstanta laju* 0 (TU) | approved; verified |
| rate law | opener | hukum laju | persamaan laju [once: yes] | – | *hukum kecepatan* | C 213/13 against 97/12; PASTI [Kimia] *hukum laju*, [Fisika] *persamaan laju* | approved; verified |
| integrated rate law | Ch. 10 | hukum laju terintegrasi | – | – | – | C 8/3 (UI-M, UHAMKA, UI-S) | approved; verified |
| order of reaction | Ch. 10 | orde reaksi | – | – | *tingkat reaksi* (trap 1) | C 131/13; PASTI [Kimia], [Teknik Kimia] | approved; verified |
| first-, second-, third-, zero-order reaction | 10.4 (third-order) | reaksi orde satu, orde dua, orde tiga, orde nol | reaksi orde pertama, orde kedua [once: yes] (at the definition, 10.2) | – | *orde ke-nol* (PASTI) | C *orde satu* 65/10, *orde dua* 38/8 against *orde pertama* 6/4, *orde kedua* 0; PASTI [Kimia] ordinals; WP text ordinals (R12) | provisional (native); verified |
| partial order; overall order | Ch. 10 | orde parsial; orde keseluruhan | – | – | – | C 0; memory | provisional (no source); not verified |
| pseudo-first-order | Ch. 10 | orde satu semu | – | – | PASTI's *orde pertama pertama-semu* (sic) | C 2/1 (USU) | provisional (native); not verified |
| initial rate | Ch. 10 | laju awal | – | – | – | C 53/7 | approved; verified |
| reactant(s); product(s) | 10.4, Fig. 3 | reaktan; produk | pereaksi [once: yes] (at the definition, Ch. 3); hasil reaksi [once: no] | *pereaksi* also = reagent (trap 20) | – | C *reaktan* 350/17 against *pereaksi* 188/12; *produk* 472/20; KBBI *reaktan* (Kim); PASTI [Kimia] both (R12) | provisional (native); verified |
| elementary reaction, elementary step | opener, 10.4 | reaksi elementer; tahap elementer | – | "a single step" = *satu tahap elementer saja* (R44.6) | *langkah elementer* (0), *reaksi dasar* (0) | C 103/11; PASTI [Teknik Kimia]; WP *Mekanisme reaksi* writes *tahap* 28, *langkah* 0 | approved; verified |
| molecularity | Ch. 10 | molekularitas | – | order *orde reaksi* (R44.5) | – | C 17/8; PASTI [Kimia] | approved; verified |
| unimolecular, bimolecular, termolecular | Ch. 10 | unimolekuler, bimolekuler, termolekuler | – | – | *-molekular* (KBBI marks *molekular* non-standard for *molekuler*), *trimolekuler* | C even split (*bimolekuler* 11/5, *bimolekular* 11/6); KBBI *molekuler*; WP *Molekularitas* *-molekuler* only | approved; verified |
| reaction mechanism | 10.4 | mekanisme reaksi | – | – | – | C 226/20; PASTI [Kimia] | approved; verified |
| intermediate | Ch. 10 | zat antara | intermediat [once: yes] (KBBI spelling) | – | *intermediet* (common, not in KBBI) | C 24/8 against 11/6 and 10/1; KBBI *zat antara*, *intermediat* (Kim); PASTI [Kimia] *intermediat reaksi* | approved; verified |
| rate-determining step | Ch. 10 | tahap penentu laju | – | – | *langkah penentu laju* | C 16/5; WP title | approved; verified |
| the slow step (of a mechanism) | 10.4 | tahap lambat | – | rate-determining step (a defined term; 10.4 says only "slow") | – | C 1/1 (ULM) | provisional (native); not verified |
| fast (pre-)equilibrium | 10.4 ("a fast equilibrium ahead of the slow step") | kesetimbangan cepat | prakesetimbangan [once: no] (EYD bound form; 0 use) | – | *pra-kesetimbangan* | C 0 for every form | provisional (native); not verified |
| steady-state approximation | Ch. 10 | pendekatan keadaan tunak | – | stationary state *keadaan stasioner* (trap 7) | English *steady state* once per chapter (R14; lecturers keep it: C 13/5) | C *keadaan tunak* 5/4; WP title; WP *Tahap penentu laju* | approved; verified |
| half-life | opener (Ch. 10.2) | waktu paruh | – | mean lifetime *waktu hidup rata-rata* | *umur-paruh* (PASTI [Kimia], 0 use), *waktu paro* (KBBI: non-standard spelling) | C 78/7; KBBI Kim (two senses); WP title, WP text 1,556 | approved; verified |
| radiocarbon dating | opener context | penanggalan radiokarbon | – | – | *penarikhan* (PASTI [Fisika], older) | WP title, WP text 155 | approved; not verified |
| collision; collision theory | 10.4 | tumbukan; teori tumbukan | – | – | *benturan, tabrakan* | C 312/19, 25/8; PASTI [Fisika], [Kimia] | approved; verified |
| collision frequency | Ch. 10 | frekuensi tumbukan | – | – | – | C 15/7; PASTI [Fisika] | approved; verified |
| encounter (of two molecules) | 10.4, Ch. 10 | tumbukan (0.3; was *pertemuan*) | – | – | *pertemuan* (course 0; ID-T's 32/5 are mostly meetings) | the collision row; course *tumbukan* 70 (ITB, UI); style_id R39a item 8 | approved; verified |
| transition state | Ch. 10 | keadaan transisi | – | – | – | C 40/11; KBBI Kim | approved; verified |
| activated complex | Ch. 10 | kompleks teraktivasi | – | – | *kompleks teraktifkan* (PASTI [Kimia], 0 use) | C 18/8 (R12: classroom clearly) | approved; verified |
| reaction coordinate | Ch. 10 | koordinat reaksi | – | progress of the reaction *jalannya reaksi* (trap 1) | – | PASTI [Kimia]; WP title; C 1/1 | approved; verified |
| progress of the reaction (axis, alt text) | 10.4, Fig. 3 | jalannya reaksi | – | ξ *derajat kemajuan reaksi*; *koordinat reaksi* | trap 1 | C 4/4 (UAD, UHAMKA, UI-S, UI-M) | provisional (native); verified |
| barrier, energy barrier | 10.4 | penghalang energi; penghalang | *energi penghalang* [once: no] (UI's word, course 2) | potential barrier (Ch. 15) *penghalang potensial* | *sawar*, *rintangan* (trap 8); 0.3: no images of climbing or crossing (*didaki*, *melintasi*; course 0): speak of the barrier as energy (style_id R39a) | C *penghalang* 17/4; WP text 10; WP *Energi aktivasi* | provisional (native); verified |
| top of the barrier | 10.4, Fig. 3 | puncak penghalang (figure label) | – | in prose (0.3): *energi tertinggi di sepanjang jalannya reaksi* (UI1 *energi tertinggi pada jalan reaksi*) | *keadaan transisi*, *kompleks teraktivasi* (10.4 names neither) | C 0; course 0; *titik puncak* is the school-math word for a vertex (memory) | provisional (no source); not verified |
| level (the reactant or product line in a profile) | 10.4 long description | garis reaktan; garis produk | – | *tingkat energi* (trap 12) | – | decider (R44.5) | approved; not verified |
| activation energy | 10.4 title, throughout | energi aktivasi | – | – | *energi pengaktifan* (PASTI [Fisika], ITB 4; the purist form) | C 183/18; KBBI entry; PASTI [Fisika], [Teknik Kimia]; WP title | approved; verified |
| forward / reverse activation energy | 10.4, Fig. 3 | energi aktivasi reaksi maju / reaksi balik | – | – | – | built from verified parts; C 0 for the phrase | approved; not verified |
| local activation energy (E_a at one temperature) | 10.4, CSV head, C10.x | energi aktivasi lokal | – | *energi aktivasi pada temperatur itu* in running text where it reads better | – | C 0 | provisional (native); not verified |
| negative activation energy | 10.4 | energi aktivasi negatif | – | – | – | C 0 | provisional (no source); not verified |
| apparent activation energy | Ch. 10 | energi aktivasi semu | – | – | – | memory | provisional (no source); not verified |
| Arrhenius (the name) | throughout | Arrhenius (Latin, R49) | – | – | – | every source | approved; verified |
| Arrhenius equation | 10.4 | persamaan Arrhenius | – | Arrhenius expression (trap 6) | *hukum Arrhenius* (0) | C 40/12; PASTI [Kimia] | approved; verified |
| Arrhenius plot | 10.4 title, Fig. 1 | grafik Arrhenius | – | in running text (0.3) the course frame ***plot ln k terhadap 1/T menghasilkan garis lurus dengan kemiringan …*** (*plot Y terhadap X* course 8, UI2 has the Arrhenius sentence; *grafik Y terhadap X* 4); no verb *memplot*/*diplot* (course 0) | *alur Arrhenius* (PASTI [Kimia]; 0 use; KBBI *alur* = groove, story plot); *plot Arrhenius* (WP text 1) as the name | C 0 for every noun; course 0 for every noun; *grafik* 120/15; KBBI *grafik* (R12); about 55% sure against *plot Arrhenius* | provisional (native); not verified |
| Arrhenius expression (an evaluated k(T) of Arrhenius form) | 10.4, Fig. 2, practice | persamaan Arrhenius yang direkomendasikan (untuk OH + CH₄; antara a dan b K) (0.3; was *ekspresi Arrhenius*) | – | the Arrhenius equation, the general law (trap 6: kept apart by the qualifier) | *ekspresi* (course 0, WP 0) | the course calls every formula *persamaan* (TU §B); about 60% sure (style_id R39a item 8) | provisional (native); not verified |
| Arrhenius line (figure) | Fig. 2 | garis Arrhenius | – | – | – | no source | approved; not verified |
| pre-exponential factor | 10.4 | faktor pra-eksponensial (0.3; was *faktor praeksponensial*) | – | – | *pre-eksponensial* (14/4, half-adapted English *pre-*), *praeksponensial* (2/2; PASTI, EYD), *preeksponensial* (1/1) | C *pra-eksponensial* 6/3 against the joined form 2/2; WP *pra-eksponensial* 1, joined 0; PASTI [Kimia] and EYD *Kata Turunan* rule 1b (bound *pra-* joined) have the joined form; course 0 for every spelling (TU). The hyphen is the classroom over the norm, about 60% sure (R12) | provisional (native); verified |
| frequency factor | 10.4 ("also called") | faktor frekuensi | – | – | named because the English names it (R13); not the running term (one form throughout, R12), although it is the only form the course texts use | C 11/8; PASTI [Teknik Kimia]; course 4 (ITB 2, UI 2) | approved; verified |
| Boltzmann factor | (not named in 10.4) | faktor Boltzmann | – | – | – | memory | provisional (no source); not verified |
| Maxwell–Boltzmann distribution | 10.4 | distribusi Maxwell–Boltzmann | – | "the tail of the distribution" *ekor distribusi* | – | C 6/5; PASTI [Fisika] | approved; verified |
| energy profile | 10.4, Fig. 3 | profil energi | – | *diagram energi* (C 4/4) | – | C 3/3; PASTI [Kimia] | approved; verified |
| forward / reverse reaction | 10.4 | reaksi maju / reaksi balik | – | – | *reaksi ke kanan, ke kiri* | C 3/3 (PASTI [Kimia] *reaksi maju*), 6/4 | approved; verified |
| reversible (step) | 10.4 ("a single reversible step") | tahap reversibel | bolak-balik [once: no] | "a single reversible step" (10.4, Fig. 3 caption, Derivation 10.1) = *satu tahap reversibel* (R44.6); opposing reactions as a kinetic scheme | *reaksi teralikkan* (PASTI, 0 use) | C *reaksi reversibel* 8/4, *bolak-balik* 9/3; PASTI [Farmasi], [Kedokteran]; WP title | approved; verified |
| parallel reactions; "two paths side by side" | 10.4 | reaksi paralel; dua jalur yang berlangsung berdampingan | – | – | *reaksi sejajar* | C 4/2 | approved; not verified |
| consecutive reactions; "a sequence of steps" | 10.4 | reaksi berurutan; serangkaian tahap | reaksi konsekutif [once: no] (UGM-IT 5) | – | – | PASTI [Kimia] *reaksi berturutan*; C 0 for *berurutan* | provisional (native); not verified |
| chain reaction | Ch. 10 | reaksi berantai | – | – | *reaksi rantai* (biology) | C 30/3; PASTI [Teknik Kimia]; WP text 242 | approved; verified |
| chain carrier; chain branching | Ch. 10 | pembawa rantai; percabangan rantai | – | – | – | C 0 | provisional (no source); not verified |
| initiation, propagation, termination | Ch. 10 | inisiasi, propagasi, terminasi | – | – | – | C 4/1 each (UGM-IT); PASTI [Fisika] *terminasi* | approved; not verified |
| inhibition | Ch. 10 | inhibisi | – | – | – | C 5/3 | approved; verified |
| detailed balance | 10.4 derivation (not named) | kesetimbangan terperinci | – | microscopic reversibility *reversibilitas mikroskopis* | – | memory | provisional (no source); not verified |
| flash photolysis | Ch. 10 | fotolisis kilat | – | – | *fotolisis kilas* (PASTI [Kimia]) | C 2/1 (USU) | provisional (native); not verified |
| relaxation; temperature jump; stopped-flow | Ch. 10 | relaksasi; lompatan temperatur; aliran terhenti | – | – | English *temperature jump*, *stopped-flow* once (R14) | PASTI [Fisika] *relaksasi*; C 0 for the others | provisional (no source); not verified |
| flow tube; flow-tube measurements | 10.4 | tabung alir; pengukuran dengan tabung alir | – | gas canister *tabung gas* (trap 15) | English *flow tube* once (R14) | C 0 | provisional (no source); not verified |
| high-pressure limit | 10.4, practice | limit tekanan tinggi | – | k∞ = *tetapan laju pada limit tekanan tinggi* | *batas tekanan tinggi* | C 0 | provisional (no source); not verified |
| third body | Ch. 10 | benda ketiga (M) | – | – | – | C 0 | provisional (native); not verified |
| Lindemann–Hinshelwood mechanism | Ch. 10 | mekanisme Lindemann–Hinshelwood | – | – | – | name kept | approved; not verified |
| falloff (region) | Ch. 10 | daerah *fall-off* (`\en{\textit{fall-off}}`) | – | – | English kept as the running term (R14 exception) | C 0 | provisional (no source); not verified |
| recombination (of radicals); association | 10.4, P10.x | rekombinasi; asosiasi | – | – | *penggabungan kembali* | C 1/1, 7/2; KBBI *rekombinasi* | approved; not verified |
| dissociation | 10.4, practice | disosiasi | – | *penguraian* = decomposition, a broader notion | – | C 24/4; KBBI Kim | approved; verified |
| radical, free radical | 10.4 | radikal; radikal bebas | – | – | 0.3: no radical dot in formulas (style_id R2a) | PASTI [Kimia] *radikal hidroksil*; memory for the general word; course *Radikal Bebas* 1 (ITB slide title) | approved; not verified |
| catalyst | Ch. 10 | katalis | – | – | *katalisator* (3/2), *pemangkin* (Malay) | C 1,900/18 | approved; verified |
| temperature coefficient (of k) | 10.4 ("this forward temperature coefficient") | koefisien temperatur | – | – | – | memory | provisional (no source); not verified |
| the rule that rates double per 10 K | 10.4 misconception | the English's description, translated, in the course's form (0.3): *laju setiap reaksi menjadi dua kalinya untuk setiap kenaikan temperatur 10 K* (the number from `\val`) | – | – | do not add a name the English does not give (R13); not *menjadi dua kali laju semula* (R46, 0.3) | UI1 *hampir dua kalinya untuk setiap kenaikan 10 °C* (RM 4); school form from memory (style_id R43: no localization) | approved; not verified |
| concentration | 10.4 | konsentrasi | – | *kadar* (content; Malay "rate", trap 17) | – | C 623/20 | approved; verified |
| number concentration (molecule cm⁻³) | units | konsentrasi molekul | – | – | – | memory | provisional (no source); not verified |
| concentration units (rate constants in) | 10.4 derivation | satuan konsentrasi | – | pressure units *satuan tekanan* | – | plain phrase | approved; not verified |
| endothermic / exothermic (step) | 10.4 | endotermik / eksotermik | – | – | *endoterm* (KBBI: an animal), *eksoterm*, *-mis* (trap 10) | C 18/7, 19/4; PASTI [Fisika] both; KBBI *eksotermik* a Kim | approved; verified |
| equilibrium constant in concentrations K_c | opener, 10.4 | tetapan kesetimbangan konsentrasi K_c | – | the thermodynamic K (R44.5) | – | C 0 for the phrase; built on trap 2 | approved; not verified |
| integrated van 't Hoff equation | 10.4 | bentuk integral persamaan van 't Hoff | – | – | – | plain phrase | approved; not verified |
| Euler method; isolation method; semi-log plot | Ch. 10 | metode Euler; metode isolasi; grafik semilog | – | – | – | C 0 | provisional (no source); not verified |

## B. Section 10.4: data, fitting, graphs, chemistry, atmosphere

| English | Where | Preferred | True synonym [once] | Context form (not a synonym) | Avoid / note | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| slope | 10.4 | kemiringan | gradien [once: yes] (at the first use in the book; the school word for the slope of a line, memory) | gradient of a field ∇ *gradien* (Ch. 12) | English *slope* (18/6) not used; *lereng* (PASTI [Matematika]; a hillside) | C *kemiringan* 37/9, *gradien* 29/9 (no clear winner; KBBI both); WP title | provisional (native); verified |
| intercept | 10.4 | titik potong | intersep [once: no] | – | *perpotongan* (PASTI [Kimia], 0 use) | C 4/2 against 2/2; WP text 30 against 13; KBBI not checked, native reader (questions B21). 0.3: course *titik potong* 0, *potongan sumbu y* 4 (UI only), *intersep* 1 (UI2's Arrhenius slide): one course, too thin to change; TU leans *intersep*; the native reader decides | provisional (native); not verified |
| straight line | 10.4 | garis lurus | – | – | – | C 29/9; PASTI [Matematika] | approved; verified |
| linearize; linear form | 10.4 Math note | linearisasi; bentuk linear | – | – | *linierisasi* | PASTI [Matematika]; KBBI *linear* a Mat | approved; verified |
| graph; plot (noun); to plot | 10.4 | grafik; 0.3: the noun *plot* in the frame *plot Y terhadap X*; for the verb, a noun frame (*plot/grafik ln k terhadap 1/T menghasilkan …*) or *dibuat grafik … terhadap …* | – | curve *kurva* | *alur* (trap 21); 0.3: *memplot*, *diplot* (course 0; pilot 4) | C *grafik* 120/15, *plot* 43/9; KBBI *grafik*; course *plot Y terhadap X* 8, *grafik Y terhadap X* 4, *dibuat grafik* 2 (CO §1) | approved; verified |
| plotted against (y against x) | 10.4 | … terhadap … | – | – | *lawan* (UGM-IT 4), *versus* | C *terhadap* 641/24 counts the preposition in every sense; the graph sentences quoted in RT use *lawan* (UGM-IT) and *dengan* (UPN Jatim, Undip), none *terhadap*. 0.3: course *plot/grafik/kurva Y terhadap X* 14 (ITB and UI; CO §1): two institutions, below the verification bar | approved; not verified |
| least-squares method; least-squares line | 10.4, Fig. 1 | metode kuadrat terkecil; garis kuadrat terkecil | – | the fit as a regression *regresi linear* | – | WP text 27; C 0 (lecturers say *regresi linear*); ITB GD2202 *Komputasi Geodetik* (curriculum 2024, six.itb.ac.id/pub/kur2024/matakuliah/50468, opened) pairs *prinsip kuadrat terkecil* and *kuadrat terkecil berbobot* with the English (one source; not the phrase *garis kuadrat terkecil*) | provisional (native); not verified |
| fit (noun, verb) | 10.4 | pencocokan; dicocokkan (dengan) | – | – | English *fitting* (UI thesis 12) not used | C 5/1 (Undip); PASTI [Biologi] *penyesuaian kurva* | provisional (native); not verified |
| unweighted / weighted fit | 10.4 | pencocokan tanpa pembobotan / berbobot | – | – | – | C *berbobot* 6/3 | provisional (native); not verified |
| variance; weighting by the inverse variance | 10.4 | variansi; pembobotan dengan kebalikan variansi | ragam [once: no] | – | – | KBBI *variansi* (Stat), *varians* = *variansi*; C *ragam* 18/5 (from statistics course titles in curricula, *Analisis Ragam*, not chemistry text) | provisional (native); verified |
| uncertainty, stated uncertainty | 10.4 | ketidakpastian; ketidakpastian yang dinyatakan | – | error *galat* (trap 18) | – | C 12/5; WP *Ketidakpastian pengukuran* | approved; verified |
| relative uncertainty | 10.4, constants page | ketidakpastian relatif | – | – | – | C 0; built from a verified part | approved; not verified |
| error bar | Figs. 1, 2 | batang galat | – | – | *error bar*, *bar kesalahan* | C 0; WP text 1; KBBI *galat* = *kekeliruan* | provisional (native); not verified |
| scatter (of the points about the line) | 10.4, long description | sebaran (titik data) | – | – | *hamburan* (light scattering, PASTI [Fisika] *hambur*) | C 14/4 | approved; verified |
| extrapolation; extended (a line drawn beyond its range) | 10.4 | ekstrapolasi; diperpanjang | – | – | – | KBBI entry; PASTI [Fisika] | approved; verified |
| measured value; measured (label) | 10.4, figures | *terukur* in labels and CSV heads; 0.3: in prose *yang diukur*, *hasil pengukuran*, *data pengukuran* | – | fitted *hasil pencocokan*; evaluated *yang direkomendasikan* (R44.7) | *terukur* in running prose (course 0) | memory; KBBI not checked, native reader (questions B21); course *diukur* 4, *data* 16, *terukur* 0 | provisional (native); not verified |
| evaluated (data, expression, rate constant) | 10.4, practice, figures | yang direkomendasikan (0.3; was *hasil evaluasi*); defined once at the first use in 10.4 as *yang direkomendasikan berdasarkan evaluasi data* | – | recommended (only between …) *hanya direkomendasikan antara …*: now the same verb, as the Chinese 推荐 | *hasil evaluasi*, *terevaluasi*, *data terevaluasi* (0 in both corpora; style_id R2b) | C *dievaluasi* 12/6 (other senses); course and WP 0 for every form; *nilai yang direkomendasikan* for CODATA values (memory; the constants page, §D); about 65% sure | provisional (native); not verified |
| three-parameter expression | 10.4, Fig. 2 | persamaan tiga parameter (0.3; was *ekspresi tiga parameter*) | – | the "modified Arrhenius equation" is an attested name of this form; the English deliberately says "three-parameter expression" | do not substitute the modified-Arrhenius name; *ekspresi* (course 0) | follows the Arrhenius expression row | provisional (native); not verified |
| inverse temperature (axis) | Figs. 1, 2, 10.4 heading | the symbol 1/T (0.3; was *kebalikan suhu*); *nilai 1/T* for the reciprocal as a value; axis title `#0 K/$T$` alone (style_id R58a) | – | – | *kebalikan suhu*, *suhu invers* | C 0 for every form; course and WP 0; lecturers write *terhadap 1/T* (course 2) | approved; not verified |
| temperature | 10.4 | temperatur (0.3.1; was *suhu*) | suhu [once: yes] (at the definition, Ch. 1) | – | – | C 849/21 against 277/16; KBBI; PASTI [Fisika]; WP *Temperatur* → *Suhu*; UI material prefers *temperatur* (R12). 0.3: course *temperatur* 54 against *suhu* 5, 47 of the 54 in the one UI course; kept, about 65% sure (style_id R12 table) | approved; verified (0.3.1: a native reader expected *temperatur*; UI 47 : 1, ITB 6 : 4) |
| absolute (thermodynamic) temperature | 10.4 ("the absolute temperature rose by only …") | temperatur absolut (0.3.1; was *suhu mutlak*) | – | – | *temperatur mutlak* (0 in every source), *suhu mutlak*, *suhu absolut* | C 8/4; PASTI [Teknik Mesin], [Teknik Dirgantara]; KBBI not checked, native reader (questions B21) | approved; verified |
| rise in temperature; warming ("a small warming", "warming from T₁ to T₂", "heated") | 10.4, opener, practice | kenaikan temperatur; temperatur dinaikkan dari … ke … (0.3; 0.3.1 *temperatur*) | – | – | *pemanasan*, *dipanaskan* for a change of temperature (course 0; pilot 7); *naik seiring/bersama suhu* | course *kenaikan temperatur* 2, *temperatur dinaikkan* 3, *dengan naiknya temperatur* 3 (UI1, UI2; CO §4) | approved; not verified |
| room temperature | 10.4 | temperatur ruang (0.3.1; was *suhu kamar*; UI writes it 5 times) | *temperatur kamar* [once: no] | – | – | C 21/6; PASTI [Farmasi]; WP title | approved; verified |
| mean speed (of molecules) | 10.4 | laju rata-rata (molekul) | – | velocity *kecepatan* (trap 3) | *kecepatan rata-rata* (23/4; the classroom form, but a velocity) | PASTI [Kimia] *laju molekul*, [Fisika] *kelajuan*; C *laju rata-rata* 6/2 (R12) | provisional (native); verified |
| nominal temperature | 10.4 | temperatur nominal | – | – | – | memory | provisional (no source); not verified |
| consistency check; independent test | 10.4 | pemeriksaan konsistensi; uji independen | – | the English contrasts the two | – | plain phrases | approved; not verified |
| schematic, not to scale | Fig. 3 caption | skematis, tidak menurut skala | – | – | – | plain phrase | approved; not verified |
| rule of thumb | 10.4 | aturan praktis | – | – | English *rule of thumb* | C 0 | provisional (no source); not verified |
| fractional rise (of k) per kelvin | 10.4, P10.x | kenaikan relatif per kelvin | – | – | *kenaikan fraksional* | C *perubahan relatif* 4/3 | approved; not verified |
| slope read off a graph: a fall of d over a run of r, per unit of the axis | 10.4, P10.x | ln k turun sebesar d sepanjang r satuan sumbu; per satuan sumbu | – | – | *turun menjadi d* (R46) | plain phrase | approved; not verified |
| minimum (of k as a function of T) | 10.4 | minimum (*melewati suatu minimum*) | – | *nilai terkecil* (trap 19) | – | memory (mathematics) | approved; not verified |
| axis; horizontal / vertical axis; scale along the top | figures, long descriptions | sumbu; sumbu horizontal / vertikal; skala di bagian atas | – | – | – | C *sumbu* 60/8 | approved; verified |
| ice bath | P10.x | penangas es | – | – | *bak es* | PASTI [Fisika]; C 1/1 | approved; verified |
| flame | C10.x | nyala api | – | – | – | PASTI [Kimia] *nyala*; C 23/3 | approved; verified |
| gas canister ("canister A", "canister B") | 10.4, figs., practice | tabung gas (tabung gas A, tabung gas B) | – | flow tube *tabung alir* (trap 15) | *kanister* (KBBI, 0 use), *wadah* (any container) | function rule R42; C *tabung* 85/11 counts the word in every sense (also "tube"); no opened source shows *tabung gas* for a gas sample canister | provisional (native); not verified |
| hydroxyl radical | 10.4 | radikal hidroksil (first mention in a section or a stand-alone box); then *radikal OH* or OH | – | OH in formulas, no dot (style_id R2a, 0.3) | *gugus hidroksil* (the group) | PASTI [Kimia]; WP title; course 0 for every form (TU) | approved; verified |
| methane | 10.4 | metana | – | – | – | C 199/7; WP title; KBBI not checked, native reader (questions B21) | approved; verified |
| methyl radical | 10.4 | radikal metil | – | – | – | memory | approved; not verified |
| hydrogen-atom abstraction ("pulls a hydrogen atom off methane") | 10.4 | menarik satu atom hidrogen dari metana (phrase) | – | the term *abstraksi hidrogen* | do not turn the English phrase into a term | memory | approved; not verified |
| nitric oxide NO | 10.4, practice | nitrogen monoksida | – | NOₓ *nitrogen oksida* | *oksida nitrat*, *nitrat oksida* (trap 9) | WP title, WP text 85; C 2/1 | approved; not verified |
| nitrogen dioxide | 10.4 | nitrogen dioksida | – | – | – | C 13/6; WP title | approved; verified |
| dinitrogen tetroxide | 10.4 | dinitrogen tetroksida | – | – | – | WP title; C 1/1 | approved; not verified |
| dinitrogen pentoxide | P10.x | dinitrogen pentoksida | – | – | – | C 6/3; WP title | approved; verified |
| nitrate radical NO₃ | 10.4, practice | radikal nitrat | – | the nitrate ion *ion nitrat* | *nitrogen trioksida* (trap 16) | C 0; systematic | approved; not verified |
| ozone | 10.4 | ozon | – | – | – | C 22/4; WP title | approved; verified |
| oxidation of nitric oxide | P10.x | oksidasi nitrogen monoksida | – | – | – | built from verified parts | approved; not verified |
| smog (practice item label only) | label | asbut | – | – | not printed | KBBI *asbut* (Fis); PASTI [Biologi], [Pertanian]; WP title | approved; verified |
| nitric oxide from traffic | P10.x | nitrogen monoksida dari kendaraan bermotor | – | – | – | plain phrase | approved; not verified |
| troposphere; upper troposphere | 10.4 In practice | troposfer; troposfer atas | – | – | – | KBBI entry; WP title | approved; verified |
| parcel of air | 10.4 In practice | 0.3: plain words for where the air is: *udara di setiap tempat dan ketinggian* (memory), *setiap bagian udara dalam model* | – | air mass *massa udara*, another notion | *parsel udara* (a term of atmospheric science; style_id R2b); *parsel* alone (a gift hamper, trap 21) | C 0; course 0, WP 0; BMKG uses *parsel udara* (*Buletin Cuaca Bandar Udara Sangia Nibandera*, Edisi V Mei 2026, glossary, PDF p. 32; one source), which a chemist does not | approved; not verified |
| near the (warm) surface; at the ground | 10.4 In practice | di dekat permukaan bumi (yang hangat); di permukaan tanah | – | – | *permukaan* alone (a surface in general) | plain phrase | approved; not verified |
| climate model; air-quality model | 10.4 In practice | model iklim; model kualitas udara | – | – | *mutu udara* (PASTI [Kimia]) | C *kualitas udara* 3/2; PASTI lists both. 0.3: kept; Indonesian has one word *model* for both senses, so the Chinese problem does not arise (style_id R2b) | approved; not verified |
| the reaction that removes methane from the air | opener | reaksi yang menghilangkan metana dari udara | – | – | – | plain phrase | approved; not verified |
| amoxicillin | opener | amoksisilin | – | – | – | WP title | approved; not verified |
| dose (of a drug) | opener | dosis | – | – | – | C 15/4; PASTI [Farmasi] | approved; verified |
| carbon-14 | opener | karbon-14 | – | ¹⁴C (formula) | – | C 8/2; WP title | approved; not verified |
| charcoal | opener | arang | – | – | – | C 5/3; PASTI [Fisika] | approved; verified |
| general chemistry (the course) | 10.4, preface | kimia dasar | – | – | *kimia umum* (1/1) | C 248/10; every curriculum's first-year course | approved; verified |

## C. Thermodynamics and mathematics that 10.4 and the opener refer back to

| English | Where | Preferred | True synonym [once] | Context form (not a synonym) | Avoid / note | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ideal gas | opener, 10.4 | gas ideal | – | – | *gas sempurna* (trap 11) | C 99/12; PASTI [Fisika] | approved; verified |
| ideal gas law | opener | hukum gas ideal | persamaan gas ideal [once: no] (WP title) | – | – | C 15/6 against 14/8; PASTI [Fisika] *hukum gas ideal* | approved; verified |
| distribution of molecular speeds | opener | distribusi laju molekul | – | *distribusi Maxwell–Boltzmann* (the named form) | *distribusi kecepatan molekul* (UGM-IT 6, UT 3; trap 3) | PASTI [Kimia] *laju molekul*; C 0 for the phrase | provisional (native); not verified |
| extent of reaction | opener | derajat kemajuan reaksi | – | progress of the reaction *jalannya reaksi* (trap 1) | *luas reaksi* (a calque meaning "area"), *tingkat reaksi*, PASTI's *jauh reaksi* (0 use) | no classroom form found; IUPAC's alternative name "degree of advancement" (memory) | provisional (native); not verified |
| reaction enthalpy | opener | entalpi reaksi | – | heat of reaction *kalor reaksi* (trap 5) | – | C 6/3 | approved; verified |
| standard reaction enthalpy Δ_rH° | 10.4 | entalpi reaksi standar | – | – | – | C 0 for the phrase | approved; not verified |
| internal energy U | opener | energi dalam | energi internal [once: yes] (at the definition, Ch. 2; PASTI [Fisika]) | – | – | C 27/8 against 7/3; PASTI [Teknik Kimia] *energi dalam*; WP title | approved; verified |
| standard reaction internal energy Δ_rU° | 10.4 | energi dalam reaksi standar | – | – | – | built from verified parts | approved; not verified |
| energy of reaction (10.4's general phrase) | 10.4, Fig. 3 caption, derivation title | energi reaksi | – | Δ_rU° or Δ_rH° where the English names them | *entalpi reaksi*, *kalor reaksi* (trap 5) | C 4/3; decider (R44.5) | approved; verified |
| enthalpy of formation | 10.4 | entalpi pembentukan (standar) | – | – | *kalor pembentukan* | WP *Perubahan entalpi pembentukan standar* | approved; not verified |
| enthalpy of vaporization Δ_vapH | 10.4 | entalpi penguapan | – | – | *entalpi vaporisasi*, *kalor penguapan* | WP title; C 2/1 | approved; not verified |
| vapor pressure | 10.4 | tekanan uap | – | – | – | C 13/6; WP title | approved; verified |
| equilibrium | opener, 10.4 | kesetimbangan | – | balance *keseimbangan* (trap 22) | – | C 234/19; PASTI [Fisika] | approved; verified |
| equilibrium constant | opener, 10.4 | tetapan kesetimbangan | konstanta kesetimbangan [once: yes] (at the definition, Ch. 8; trap 2) | – | – | PASTI [Kimia]; C 5/4 against 15/6 (R12: trap 2 decides for the whole book) | provisional (native); verified |
| thermodynamic equilibrium constant K | 10.4 derivation | tetapan kesetimbangan termodinamika | – | K_c *tetapan kesetimbangan konsentrasi* | – | C 1/1 (*konstanta* form) | approved; not verified |
| van 't Hoff equation | opener, 10.4 | persamaan van 't Hoff | – | – | – | name kept | approved; not verified |
| ion product of water K_w | opener (the symbol only) | tetapan ionisasi air | hasil kali ion air [once: no] | – | – | C 0 for every form; school chemistry uses *tetapan kesetimbangan air* (memory); the external review reports *hasil kali ion air* for "ion product of water" in Badan Bahasa's *Kamus Kimia: Kimia Fisika* (1993, p. 50), not opened here (the repository refused the connection, 2026-11-26); the native reader and Ch. 8 decide | provisional (native); not verified |
| activity | 10.4 | aktivitas | keaktifan [once: no] (PASTI [Fisika]) | – | – | C 211/13 (every sense) | approved; verified |
| standard concentration c° | 10.4 | konsentrasi standar | – | – | *konsentrasi baku* | C 0; must match 10.3 | approved; not verified |
| standard pressure p° | 10.4, constants | tekanan standar | – | – | *tekanan baku* | memory; follows *konsentrasi standar* | approved; not verified |
| standard state | 10.4 | keadaan standar | – | – | – | memory | approved; not verified |
| dilute solution | 10.4 | larutan encer | – | – | – | C 1/1 | approved; not verified |
| stoichiometric number; Δν_g | 10.4 | bilangan stoikiometri; jumlah bilangan stoikiometri gas Δν_g | – | – | – | memory | provisional (no source); not verified |
| heat (taken up, given off) | 10.4 | kalor (menyerap, melepaskan kalor) | – | – | *panas* as a noun in physics sense; *haba* (Malay) | memory (standard school physics) | approved; not verified |
| natural logarithm | 10.4 | logaritma alami | logaritma natural [once: yes] (at the first use, Ch. 0) | – | *logaritma alam* | PASTI [Matematika]; WP title; C 1/1 each (R12: no classroom winner) | provisional (native); verified |
| logarithm of a product / of a ratio | 10.4 Math notes | logaritma hasil kali / logaritma hasil bagi | – | – | – | PASTI [Matematika] *hasil kali* | approved; not verified |
| exponential (function); the exponential factor | 10.4 | fungsi eksponensial; faktor eksponensial | – | exponent *eksponen* | – | C 32/12; PASTI [Matematika] | approved; verified |
| exponent | 10.4 ("the exponent tends to zero") | eksponen | – | – | – | memory | approved; not verified |
| derivative; differentiate with respect to T | 10.4 | turunan; mendiferensialkan terhadap T, turunan … terhadap T | – | – | *diturunkan terhadap T* (trap 4); *derivatif* (finance) | C *turunan* 63/12 | approved; verified |
| chain rule | 10.4 Math note | kaidah rantai | aturan rantai [once: yes] | – | – | PASTI [Matematika]; WP title; C *aturan rantai* 3/2 (R12: not clear, so the norm) | provisional (native); verified |
| common denominator; write over a common denominator | P10.x | penyebut yang sama; menyamakan penyebut | – | – | – | memory (school mathematics) | approved; not verified |
| separating variables | opener | pemisahan variabel | pemisahan peubah [once: no] (PASTI) | – | – | WP title; C 0 | approved; not verified |
| pure number | 10.4 | bilangan murni | – | *besaran tak berdimensi* = a dimensionless quantity, not a number | – | memory | provisional (no source); not verified |
| calculus; estimate | preface | kalkulus; perkiraan | – | – | – | memory | approved; not verified |

## D. Constants page (generated; one row per printed name)

Rule (trap 2): *tetapan* for every named constant; PASTI [Fisika] names where it has them. The column heads translate
the English heads; "exact" is PASTI [Matematika]'s *eksak*.

| English | Preferred | True synonym [once] | Context form | Avoid / note | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- |
| Physical constants (page title); a physical constant | Tetapan Fisika | – | – | PASTI [Fisika] *konstanta fisis*; WP *Konstanta fisika* (trap 2 keeps *tetapan*) | RT | provisional (native); not verified |
| Constant / Combination / Conversion (column heads) | Tetapan / Kombinasi / Konversi | – | – | – | plain words | approved; not verified |
| Quantity/unit (column head) | Besaran/satuan | – | – | – | memory | approved; not verified |
| CODATA 2022 value / Full value / In this book | Nilai CODATA 2022 / Nilai lengkap / Dalam buku ini | – | – | – | plain phrases | approved; not verified |
| Relative uncertainty | Ketidakpastian relatif | – | – | – | §B | approved; not verified |
| exact | eksak | – | – | – | PASTI [Matematika]; C 23/4 | approved; verified |
| Cesium-133 hyperfine frequency | Frekuensi transisi hiperhalus sesium-133 | – | – | *cesium* | PASTI [Fisika] *struktur hiperhalus*; element *sesium* (WP) | approved; not verified |
| Speed of light in vacuum | Laju cahaya dalam vakum | kecepatan cahaya [once: no] | – | trap 3 | WP title *Laju cahaya*; PASTI [Fisika] *kelajuan cahaya*; *vakum* C 17/7 | provisional (native); not verified |
| Planck constant | Tetapan Planck | konstanta Planck [once: no] | – | – | PASTI [Fisika] | approved; verified |
| Elementary charge | Muatan elementer | – | *muatan elektron* = the charge of the electron, −e; e is positive | never as a synonym of e; "the magnitude of the electron charge" where a gloss is needed | PASTI [Fisika] | approved; verified |
| Boltzmann constant | Tetapan Boltzmann | konstanta Boltzmann [once: no] | – | – | PASTI [Fisika]; C 5/2 | approved; verified |
| Avogadro constant | Tetapan Avogadro | – | *bilangan Avogadro* (the number, classroom 12/6 and WP title) | – | C 4/2; WP text 10 | provisional (native); not verified |
| Luminous efficacy | Efikasi cahaya | – | – | KBBI *efikasi* = efficacy (medical) | no source | provisional (no source); not verified |
| Reduced Planck constant | Tetapan Planck tereduksi | – | – | – | follows Planck | approved; not verified |
| Gas constant | Tetapan gas | konstanta gas [once: yes] (at the definition, Ch. 1; trap 2) | – | – | PASTI [Fisika]; C 5/5 against 17/9 | provisional (native); verified |
| Faraday constant | Tetapan Faraday | – | – | – | PASTI [Fisika] | approved; verified |
| Electron mass; Proton mass | Massa elektron; Massa proton | – | – | *jisim* (Malay) | PASTI [Fisika] | approved; verified |
| Atomic mass constant | Tetapan massa atom | – | atomic mass unit *satuan massa atom* | – | no source | provisional (no source); not verified |
| Vacuum permittivity | Permitivitas vakum | – | – | – | WP title; WP text 12; KBBI *permitivitas* (Tek) | approved; verified |
| Bohr radius | Jari-jari Bohr | radius Bohr [once: no] (PASTI [Fisika]) | – | – | WP title; WP text 10 against 7; C 0 for both; PASTI [Fisika] has *radius Bohr*, so R12 would point to the norm; kept for now beside *jari-jari atom* (memory), the native reader decides | provisional (native); not verified |
| Hartree energy | Energi Hartree | – | – | – | no source | approved; not verified |
| Rydberg constant | Tetapan Rydberg | – | – | – | PASTI [Fisika] | approved; verified |
| Fine-structure constant | Tetapan struktur halus | – | – | – | WP *Konstanta struktur halus* | approved; not verified |
| Bohr magneton | Magneton Bohr | – | – | – | PASTI [Fisika] | approved; verified |
| Electron g-factor | Faktor-g elektron | – | – | – | no source | provisional (no source); not verified |
| Combinations at T = 298.15 K | Kombinasi pada T = 298,15 K | – | – | the number through `\SI` (R1) | – | approved; not verified |
| Molar thermal energy RT | Energi termal molar | – | – | – | PASTI [Fisika] *energi termal* | approved; not verified |
| Thermal energy per molecule k_BT | Energi termal per molekul | – | – | – | as above | approved; not verified |
| The same in electron volts | Sama, dalam elektronvolt | – | – | – | KBBI, PASTI [Fisika] *elektronvolt* | approved; verified |
| Thermal voltage RT/F | Tegangan termal | – | – | – | no source | provisional (no source); not verified |
| Energy per tenfold change in K, RT ln 10 | Energi per perubahan K dengan faktor sepuluh | – | – | K changes by a factor of ten; *sepuluh kali lipat* avoided (R46) | the review's draft; native polish | provisional (native); not verified |
| Thermal energy as a wavenumber | Energi termal sebagai bilangan gelombang | – | – | – | PASTI [Fisika] *bilangan gelombang* | approved; verified |
| Ideal-gas molar volume, p° = 1 bar | Volume molar gas ideal, p° = 1 bar | – | – | bar unchanged | PASTI [Teknik Kimia] *volume molar* | approved; verified |
| Electron volt as a molar energy | Elektronvolt sebagai energi molar | – | – | – | – | approved; not verified |
| Molar energy per wavenumber | Energi molar per bilangan gelombang | – | – | – | – | approved; not verified |
| Photon energy times wavelength | Energi foton kali panjang gelombang | – | – | – | PASTI [Fisika] *panjang gelombang* | approved; not verified |
| Second radiation constant | Tetapan radiasi kedua | – | – | – | no source | provisional (no source); not verified |
| Hartree energy in electron volts / as a molar energy | Energi Hartree dalam elektronvolt / sebagai energi molar | – | – | – | – | approved; not verified |
| Standard atmosphere | Atmosfer standar | – | – | – | PASTI [Teknik Dirgantara], [Teknik Kapal Terbang] (aerospace, where it likely names the model atmosphere, not the pressure unit); WP *Atmosfer (satuan)* lead (blind check row 4) | approved; not verified |
| Note: "using values recommended by CODATA" | nilai yang direkomendasikan CODATA | – | – | CODATA not expanded (the English does not) | – | approved; not verified |
| Note: "an ellipsis means that its digits continue" | elipsis menandakan bahwa digitnya berlanjut | – | – | – | EYD *tanda elipsis* | approved; not verified |

## E. Units as words (alt texts, long descriptions, rare prose)

Symbols never change (R17). Spoken names lowercase (EYD *huruf kapital* rule 3).

| Unit | Spoken / written name | Note | Status |
| --- | --- | --- | --- |
| K | kelvin | C 21/7; never *derajat kelvin* | approved; verified |
| J, kJ | joule, kilojoule | C *joule* 29/7; KBBI not checked, native reader (questions B21; *jul* not seen) | approved; verified |
| kJ mol⁻¹ | kilojoule per mol | built from the two verified rows | approved; not verified |
| J K⁻¹ mol⁻¹ | joule per kelvin per mol | – | approved; not verified |
| mol | mol | C 842/19; PASTI [Fisika] | approved; verified |
| s; min | detik; menit | *sekon* in physics texts (memory) **[native]** | provisional (native); not verified |
| L | liter | EYD example "10 liter" | approved; verified |
| bar | bar | unchanged; no conversion (R17) | approved; not verified |
| atm | atmosfer | – | approved; not verified |
| eV | elektronvolt | KBBI, PASTI [Fisika], WP agree | approved; verified |
| Hz, C, V, T, F m⁻¹, lm W⁻¹ | hertz, coulomb, volt, tesla, farad per meter, lumen per watt | constants page only | approved; not verified |
| m, cm, nm, μm; kg | meter, sentimeter, nanometer, mikrometer; kilogram | EYD example "0,5 sentimeter" | approved; verified |
| cm³ | sentimeter kubik | WP title; C 2/1 | approved; not verified |
| cm³ molekul⁻¹ s⁻¹ | sentimeter kubik per molekul per detik | the symbol writes *molekul* (R19) | provisional (native); not verified |
| cm⁶ molekul⁻² s⁻¹ | sentimeter pangkat enam per molekul kuadrat per detik | a long-description form; rephrase if clumsy **[native]** | provisional (no source); not verified |
| % | % in alt texts, *persen* where the English writes "percent" | no space (R20; EYD *angka dan bilangan* rule 3) | approved; verified |

## F. Front matter and book apparatus

| English | Where | Preferred | True synonym [once] | Context form | Avoid / note | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Physical Chemistry (title, the field) | title, cover | Kimia Fisik | kimia fisika [once: yes] (in the preface's translation section, R54) | – | – | course and group names at UI, ITB, ITS, IPB, UGM (courses), UIN Ar-Raniry, Mataram, UNJ; ITB chemistry curriculum 2024: KI2042 and KI2142 *Kimia Fisik*, KI2043 *Praktikum Kimia Fisik* (six.itb.ac.id/pub/kur2024/105, opened); WP title; KBBI only *kimia fisika* (RN §2a; R12) | provisional (native); verified |
| A living, adaptable textbook | subtitle | Buku Ajar yang Terus Diperbarui dan Dapat Diadaptasi | – | – | back-translation in style_id R53 | decider | provisional (native); not verified |
| textbook | preface | buku ajar | buku teks [once: no] | – | – | C 40/9 against 15/3; WP title | approved; verified |
| version; edition | small print, cover | versi; edisi | – | *edisi* = a printed edition, also "edisi daring" (online edition) | – | memory; C *edisi* 57/7 (curricula) | approved; not verified |
| thermodynamics; kinetics; quantum mechanics; spectroscopy; statistical mechanics | parts, preface | termodinamika; kinetika kimia; mekanika kuantum; spektroskopi; mekanika statistik | – | *kimia kuantum*, *termodinamika statistik* = course names of other scope | – | RN §2a (ITB, UGM, ITS course lists) | approved; not verified |
| undergraduate; two-semester course | preface | mahasiswa sarjana (S1); mata kuliah dua semester | – | – | – | C *sarjana* 109/10, *mahasiswa S1* 6/3 | approved; verified |
| instructor | instructors | dosen | pengajar [once: no] | – | *instruktur* (a trainer) | C 243/11 | approved; verified |
| introductory physics | preface | fisika dasar | – | – | – | memory (UNIMED's *Fisika Dasar*) | provisional (native); not verified |
| chemistry, biochemistry, chemical engineering | preface | kimia, biokimia, teknik kimia | – | – | – | memory; standard department names | approved; not verified |
| copyright | small print | hak cipta | – | – | – | C 29/8; PASTI | approved; verified |
| license; MIT License | small print | lisensi; Lisensi MIT | – | – | – | KBBI *lisensi*; WP | approved; not verified |
| Creative Commons Attribution 4.0 International License (CC BY 4.0) | small print | Lisensi Creative Commons Atribusi 4.0 Internasional (CC BY 4.0) | – | the deed's verbs: *Berbagi*, *Adaptasi* | copy the deed's wording | the CC deed in Indonesian, opened by ID-T | approved; verified |
| repository | small print, instructors | repositori | – | – | – | PASTI [Teknologi Informasi]; KBBI | approved; verified |
| fork; pull request; issues | instructors, small print | *fork*, *pull request* as English running terms in italics (`\en{\textit{fork}}`, R14 exception); the page name Issues upright (`\en{Issues}`, a name) | – | – | *garpu*, *isu* (trap 21) | GitHub's interface is not localized into Indonesian (memory) | provisional (native); not verified |
| Corrections and suggestions | small print | Koreksi dan saran | – | – | – | plain phrase | approved; not verified |
| Online edition (HTML); web edition | small print, Try it | edisi daring (HTML) | – | – | *edisi web* beside *edisi daring* | *daring* is the standard word (KBBI's own name, "KBBI daring") | approved; not verified |
| Source files, data, and scripts | small print | berkas sumber, data, dan skrip | – | – | *naskah* (trap 21) | PASTI [Matematika] *berkas sumber*; KBBI *skrip* (film senses only; software sense memory) | approved; not verified |
| font | small print | fon | – | – | *fonta* | PASTI [Teknologi Informasi]; KBBI *fon* | approved; verified |
| Suggested citation | small print | Sitasi yang disarankan | – | – | – | KBBI *sitasi* | approved; not verified |
| DOI; Zenodo | small print | DOI; Zenodo | – | – | not expanded | – | approved; not verified |
| accessibility | small print, preface | aksesibilitas | – | – | WP's *keterjangkauan* | PASTI [Teknologi Informasi]; KBBI | approved; verified |
| WCAG 2.1 level AA | small print | WCAG 2.1 tingkat AA | – | – | the English title, if named, in `\en{}` | no Indonesian translation of the title opened | approved; not verified |
| screen reader | preface | pembaca layar | – | – | – | PASTI [Teknologi Informasi]; WP text 14 | approved; verified |
| alt text; text description | preface | teks alternatif; deskripsi teks | – | – | – | W3C WAI Indonesian tips (RN §5); WP text 4 | approved; not verified |
| reflow (to a 320-pixel-wide screen) | small print, instructors | penataan ulang, with the English once in parentheses (`\en{\textit{reflow}}`, R14) | – | – | – | no source | provisional (native); not verified |
| tagged PDF; PDF/UA-2; MathML | small print, preface | PDF bertag; PDF/UA-2; MathML | – | – | standards in Latin | no source | provisional (native); not verified |
| color-vision deficiency | preface | defisiensi penglihatan warna | – | *buta warna* (color blindness; whether it also covers partial deficiency is for the native reader) | – | WP *Buta warna* | approved; not verified |
| language model; large language model | small print, instructors | model bahasa; model bahasa besar | – | – | – | WP title *Model bahasa besar* | approved; not verified |
| AI agent(s) | preface, instructors, PILOT sentence | agen kecerdasan buatan; agen | – | – | *agen* alone at first mention (also a sales agent) | memory; *kecerdasan buatan* WP title (memory) | provisional (native); not verified |
| token (of a language model); parameter count | authors | token; jumlah parameter | – | – | – | memory | provisional (no source); not verified |
| generative image model | small print | model pembangkit gambar | – | – | – | memory | provisional (no source); not verified |
| build (the pipeline) | small print, instructors | proses *build* (`\en{\textit{build}}` each time, no doubled gloss; R14 exception) | – | – | – | memory (Indonesian software usage keeps *build*) | provisional (native); not verified |
| typeset | small print | diatak | – | *disusun* = composed, compiled (broader) | – | KBBI *atak* (Graf) "tata letak huruf yang akan dicetak" | provisional (native); not verified |
| specification; rule files | preface, instructors | spesifikasi; berkas aturan | – | – | – | plain words | approved; not verified |
| writer, checker, editor (agent roles) | preface, instructors | penulis, pemeriksa, penyunting | – | editor-in-chief *penyunting utama* (not printed) | – | KBBI *penyunting* (memory) | provisional (native); not verified |
| registry (data registry) | preface, instructors | registri data | – | – | not in KBBI | RT | provisional (native); not verified |
| page budget | preface | anggaran halaman | – | – | – | plain phrase | approved; not verified |
| reply letter | small print, preface | surat tanggapan | – | – | – | plain phrase | provisional (no source); not verified |
| independent review (by ChatGPT) | small print, preface | tinjauan independen | – | – | – | plain phrase | approved; not verified |
| chemical waves; spiral wave | small print (cover) | gelombang kimia; gelombang spiral | – | – | – | transparent; no source | approved; not verified |
| Krischer–Eiswirth–Ertl model | small print | model Krischer–Eiswirth–Ertl | – | – | names in Latin (R49) | – | approved; not verified |
| oxidation of carbon monoxide on a platinum (110) surface | small print | oksidasi karbon monoksida pada permukaan platina (110) | – | – | *platinum* | WP *Platina*; C 1/1 | approved; not verified |
| oxygen coverage | small print | cakupan oksigen | – | – | *liputan* (PASTI [Biologi]) | no surface-science source | provisional (native); not verified |
| numerical simulation | small print | simulasi numerik | – | – | – | WP redirect | approved; not verified |
| self-organization; complexity | authors | swaorganisasi; kompleksitas | organisasi diri [once: no] | – | – | EYD bound *swa-* joined; WP text 8; KBBI: *swaorganisasi* not found | provisional (native); not verified |
| reaction–diffusion; fluid flow; patterns | authors | reaksi–difusi; aliran fluida; pola | – | – | – | memory | provisional (native); not verified |
| mathematical modeling; computation | authors | pemodelan matematis; komputasi | – | – | – | WP redirect *Pemodelan matematis* | approved; not verified |
| biophysics | authors | biofisika | – | – | – | PASTI [Biologi] *biofisika*; C 2/2 (ITS-C, TAHTA) | approved; verified |
| materials science | authors | ilmu material | – | – | *ilmu bahan* (WP redirect to *Ilmu material*) | WP title; C 2/1 (TAHTA); PASTI none | approved; not verified |
| University of Göttingen | authors | Universitas Göttingen | – | – | – | memory (Indonesian writes *Universitas* + city) | approved; not verified |
| Dr. rer. nat. | authors | Dr. rer. nat. | – | – | unchanged | – | approved; not verified |
| Max-Planck-Institut für Ernährungsphysiologie, Dortmund | authors | unchanged (German name) | – | – | not translated | – | approved; not verified |
| Florida State University; Bessel Research Award; Cottrell Family Professor of Chemistry | authors | unchanged, in `\en{}`, upright (R14) | – | – | do not add the awarding foundation (R37) | – | provisional (native); not verified |
| a Fellow of the American Association for the Advancement of Science | authors | *Fellow* (`\en{\textit{Fellow}}`, an English title) and the full name upright, `\en{American Association for the Advancement of Science}` | – | – | no acronym AAAS (the English does not use it); the name not translated (R37) | source `book/src/frontmatter_authors.tex`, lines 36–37; WP *Fellow* → *Rekan* | provisional (native); not verified |
| Anthropic, Claude Opus 5.5, ChatGPT, OpenAI | small print, authors | Latin | – | – | not tagged `\en` (names) | – | approved; not verified |
| NIST Chemistry WebBook | preface | NIST Chemistry WebBook (`\en{}`) | – | – | not expanded | – | approved; not verified |
| IUPAC; CODATA | 10.4, constants | IUPAC; CODATA | – | – | the English uses only the acronyms | – | approved; not verified |
| semester; chapter; section | preface | semester; bab; subbab | – | *bagian* = Part | *seksi* (PASTI [Biologi], a cut) | C *bab* 430/13; EYD *subbab* | approved; verified |
| appendix (if needed) | – | lampiran | – | – | *apendiks* (trap 21) | C 77/7 | approved; verified |
| Tallahassee, Florida | preface | Tallahassee, Florida | – | – | unchanged | – | approved; not verified |
| Started by Oliver Steinbock (cover) | cover | Dirintis oleh Oliver Steinbock | – | – | – | decider (*merintis* = to pioneer, initiate) | provisional (native); not verified |
| Image credits | small print, back matter | Sumber Gambar | – | – | – | decider | approved; not verified |
| front matter; back matter | PILOT sentence, HTML | bagian awal buku; bagian akhir | – | *Bagian II* = Part II | – | Indonesian book anatomy *bagian awal, isi, akhir* (memory) | provisional (native); not verified |

## G. Box and feature names (the forms of style_id.md §9, one row each, for the counts)

| English | Preferred | Status |
| --- | --- | --- |
| Why it matters | Pendahuluan (0.3; was *Mengapa Ini Penting*; style_id §9) | provisional (native); not verified |
| Before you start | Pengetahuan Prasyarat | provisional (native); not verified |
| Sections (opener) | Subbab | provisional (native); not verified |
| Key idea | Gagasan Kunci | provisional (native); not verified |
| Chapter summary | Rangkuman Bab | approved; verified (*rangkuman* UNNES 20, UT 3; C 26/9) |
| Derivation | Penurunan | provisional (native); not verified (C 95/14 counts *penurunan* in every sense, "decrease" included; trap 4) |
| Worked example | Contoh Soal | approved; verified (UT 11, UNNES 14; C 70/10) |
| Method | Strategi | provisional (native); not verified |
| Answer (step) | Penyelesaian | approved; verified (UT 14; C 136/12) |
| Your turn | Giliran Anda | provisional (native); not verified |
| Answer: (in Your turn) | Jawaban: | provisional (native); not verified |
| Quick example | Contoh Singkat | provisional (native); not verified |
| Common misconception | Miskonsepsi Umum | provisional (native); not verified |
| In practice | Dalam Praktik | provisional (native); not verified |
| A look back | Sekilas Sejarah | provisional (native); not verified |
| Math; Math note | Matematika; Catatan Matematika | provisional (native); not verified |
| Practice and challenges; practice item; challenge | Latihan dan Tantangan; soal latihan; soal tantangan | provisional (native); verified (*latihan* C 186/13; UT, UNNES, ITB) |
| P, C item letters | L, T | provisional (native); not verified |
| (Concept); (Math skill) | (Konsep); (Keterampilan Matematika) | provisional (native); not verified |
| Try it; Try it in the web edition | Coba Sendiri; Coba sendiri di edisi daring | provisional (native); not verified |
| Show answer; Show solution | Tampilkan jawaban; Tampilkan pembahasan | provisional (native); not verified |
| Answers; Solutions (back matter) | Jawaban; Pembahasan | provisional (native); not verified |
| Long description (and data) | Deskripsi lengkap (dan data) | provisional (native); not verified |
| Contents; Index | Daftar Isi; Indeks | approved; verified (babel; UNNES; C 36/12, 23/9) |
| Figure; Table; Equation (in references) | Gambar; Tabel; Persamaan | approved; verified (UT, UNNES, UI notes; C 916/21, 468/21, 1,161/22) |
| Section; Chapter; Part | Subbab; Bab; Bagian | approved; verified (EYD *bab atau subbab*; babel; C *bab* 430/13) |
| Preface | Kata Pengantar | provisional (native); verified (C 30/10; KBBI entry) |

## Counts

<!-- recounted by ID-R's script over the Status cells of sections A–G, 2026-12-01 (0.3) -->
- **315 rows** (A kinetics 76, B Section 10.4 58, C thermodynamics and mathematics 34, D constants page 41, E units 16,
  F front matter 63, G feature names 27), plus 23 trap entries in T. 0.2 split one F row (biophysics; materials
  science) into two; 0.3 added one B row (rise in temperature).
- **Locked for the pilot (approved; verified): 104** (0.2: 102; 0.1: 106).
  - 0.3 locked *tetapan laju*, now confirmed by both lecturer sources, and "encounter", now *tumbukan*.
  - 0.2 had unlocked four rows that did not meet the verification bar on a closer reading: *… terhadap …*,
    *Jari-jari Bohr*, *Atmosfer standar*, *kilojoule per mol*. *biofisika* stays locked; *ilmu material* is its own
    unverified row.
- **Approved but not verified: 105** (a principle applied, a plain phrase, a name kept, or evidence that does not
  reach the verification bar).
  - 0.3 moved four rows here from provisional: *… terhadap …*, 1/T, the plain words for "parcel of air", and the new
    row.
  - 0.3 moved one row from here to provisional: three-parameter expression.
- **Provisional: 106.**
  - **79 on the native reader's list.** 15 of these are verified: the form is attested, and its choice over a rival
    is the question, as for *reaktan*, *orde satu*, *kimia fisik*, *faktor pra-eksponensial*.
  - **27 with no source.** 0.3 moved the Arrhenius expression from "no source" to the native list.
- Fewer rows are locked than in Chinese: the Indonesian corpus is thinner for physical chemistry proper, KBBI stopped
  answering after about 90 lookups, and PASTI often has an entry only in an unrelated domain.
- Nothing is decided by OS yet; `checks/questions_id.md` Part A holds the four items that wait on him (the KBBI
  account, item 5 of 0.1, was dropped: OS gave it up).
