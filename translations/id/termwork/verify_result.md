# Blind verification of 40 locked rows of the Indonesian term base: result (2026-11-26)

Frame, stated after the external review (ID-R, 2026-11-26): 40 of the 100 locked rows of sections A–F of term base
0.1; the 6 locked rows of section G were not in the frame (`verify_sample.md`). The result below is unchanged.

Verifier: ID-V, an independent agent (Claude Opus 5.5) judging blind. I read only `translations/pilots/BRIEF.md`,
`translations/zh/termwork/verify_result.md` (as the model for the method) and `verify_sample.md`. I did not open
`translations/id/spec/`, the research files or anything else from the decider. The shared scratchpad already held
two files named `pasti_terms.txt` and `pasti_view.txt` from another agent; I did not open them, and queried PASTI
myself instead.

## Method and what "evidence" means here

- **PASTI** (`P:`): Badan Bahasa's term database at pasti.kemendikdasmen.go.id (172,931 terms, 59 domains), queried
  by script through its public search form, exact match ("Persis") over all domains, plus "contains" searches limited
  to the Kimia and Fisika domains. "P: x => y [Kimia]" means the English entry x has the Indonesian equivalent y in
  that domain. "P: none" means no entry.
- **KBBI daring: not used.** The first anonymous lookup was redirected to the daily-limit page
  (kbbi.kemendikdasmen.go.id/Beranda/BatasSehari). No account was created. No row rests on KBBI.
- **Course PDFs** (`C:`): university PDFs I downloaded, converted to text and searched (counts are occurrences in
  that file):
  Universitas Indonesia, FMIPA, Kimia Dasar I, Kinetika Kimia slides, 2020 (ocw.ui.ac.id, resource id=8493, "UI-s");
  Universitas Indonesia, Kimia Dasar, Bab I Kinetika Kimia, lecture text (ocw.ui.ac.id, resource id=8494, "UI-t");
  ITB, General Chemistry IIA, Kinetika Kimia slides (cdn-edunex.itb.ac.id, "ITB");
  ITS Surabaya, Dinamika Kimia B, compiled student lab reports on kinetics (a public Google Docs export, ID
  11DPiXVX..., "ITS"; student writing, so it shows classroom usage, not lecturer usage).
  Downloads refused or blocked: Universitas Terbuka modules PEKI4419 and PEKI4437 ("Request Rejected"),
  UNP Press Termodinamika Kimia (HTTP 500), UNMUL repository PDFs, CORE, UNPAD, UNESA and Jayabaya (HTML or
  bot-check pages instead of the PDF). Only physical-chemistry kinetics material could be read; no Indonesian
  thermodynamics or physical-constants text was obtained.
- **id.wikipedia** (`W:`): MediaWiki API. "W: OK" means an article exists under that title; "A -> B" a redirect;
  "lead" quotes the opening of the article. `n=` is the exact-phrase full-text hit count (all subjects; small
  numbers are weak evidence).
- "From memory, not verified" marks what is only my own knowledge.
- Requests: about 100 PASTI term queries (exact and contains), 1 KBBI attempt, 1 id.wiki title batch, 3 lead-text
  batches, about 55 phrase counts, 22 PDF download attempts (4 read), 9 web searches.

## Table

| # | English | chosen | verdict | my form if different | evidence |
| --: | --- | --- | --- | --- | --- |
| 1 | energy of reaction (10.4's general phrase) | energi reaksi | CORRECT | | Plain compositional phrase, no term entry needed. P: none for "energy of reaction" or "reaction energy"; W n=17; C: UI-t uses it once |
| 2 | ideal gas | gas ideal | CORRECT | | W: OK; C: UI-t (2), UI-s (1), ITS (22) |
| 3 | order of reaction | orde reaksi | CORRECT | | P: order of reaction => orde reaksi [Kimia], [Teknik Kimia]; W: OK; C: UI-t (13), ITB (5), ITS (224) |
| 4 | Standard atmosphere | Atmosfer standar | CORRECT | | P: standard atmosphere => atmosfer standar [Teknik Dirgantara]; W: Atmosfer (satuan), lead "Atmosfer standar (simbol: atm) adalah satuan tekanan"; W n=33, "atmosfer baku" n=0 |
| 5 | eV | elektronvolt | CORRECT | | P: electronvolt => elektronvolt [Fisika] (a second entry "electron volt => elektron volt" also exists); W: OK, n=28 vs "elektron volt" 13 |
| 6 | intermediate | zat antara | CORRECT | | Assumed: reaction intermediate. P: reaction intermediate => intermediat reaksi [Kimia]; intermediate compound => "senyawa intermediat; senyawa antara"; active intermediate => "intermediat aktif; zat antara aktif" [Kimia]. C: UI-t "Zat antara NO3(g) dihasilkan secara lambat" (2 hits, intermediet 1); UI-s intermediet 1; ITS intermediet 16, zat antara 1. W n: zat antara 248, intermediet 117. The native form is in PASTI and in the UI lecturer's text; students also say intermediet. For the native reader |
| 7 | uncertainty, stated uncertainty | ketidakpastian; ketidakpastian yang dinyatakan | CORRECT | | W: Ketidakpastian OK; n("ketidakpastian pengukuran")=30. P: no measurement entry; its Fisika entries use the short form only for the quantum notion (uncertainty principle => asas ketakpastian). For measurement, ketidakpastian is the usual word (from memory, not verified). The second is a plain phrase, not a term |
| 8 | absolute (thermodynamic) temperature | suhu mutlak | CORRECT | | P: absolute temperature => suhu mutlak [Biologi], [Teknik Mesin], [Teknik Dirgantara]; thermodynamic temperature => suhu termodinamik [Fisika]. W n=13. Note: the chemistry PDFs prefer "temperatur" (UI-s 23 vs suhu 1; UI-t 26 vs 0); ITS prefers suhu (266 vs 5). Both words are standard; the book should use one throughout |
| 9 | J, kJ | joule, kilojoule | CORRECT | | P: joule => joule (3 engineering domains); none for kilojoule. W: Joule OK; n(joule)=232, n(kilojoule)=41. Unit names unchanged in Indonesian (from memory, not verified: SNI follows the SI Brochure) |
| 10 | inhibition | inhibisi | CORRECT | | P: inhibition => "penghambatan; inhibisi" [Biologi], [Farmasi]; "inhibisi; hambatan" [Kedokteran Hewan]. W n=67; C: ITS (1, inhibitor 5). PASTI lists penghambatan first; inhibisi is the course word for the kinetics notion |
| 11 | K | kelvin | CORRECT | | P: kelvin => Kelvin [Teknik Mesin] (capitalized there; the SI unit name is lowercase); W: Kelvin OK, lead "satuan pokok untuk besaran suhu termodinamika" |
| 12 | undergraduate; two-semester course | mahasiswa sarjana (S1); mata kuliah dua semester | CORRECT | | Assumed: "undergraduate (students)". W n("mahasiswa sarjana")=206, n("sarjana S1")=405; P: undergraduate student => mahasiswa program sarjana [Farmasi], a longer form of the same. "Mata kuliah" is the standard word for a course (from memory, not verified) |
| 13 | repository | repositori | CORRECT | | P: repository => repositori [Teknologi Informasi]; "repositori; pusat simpanan" [Pendidikan] |
| 14 | half-life | waktu paruh | CORRECT | | P: half-life => umur-paruh [Kimia], waktu paruh [Kelautan], waktu-paruh [Perikanan]. W: Waktu paruh OK; W n("umur paruh")=8. C: UI-t (10), ITB (5), UI-s (2), ITS (2); umur paruh 0 in all four. The chosen form follows classroom usage against PASTI's Kimia entry; defensible |
| 15 | troposphere; upper troposphere | troposfer; troposfer atas | CORRECT | | P: troposphere => troposfer [Biologi], [Kelautan], [Teknik Listrik] (troposfera, troposfir in two other domains); W: Troposfer OK; W n("troposfer atas")=9 |
| 16 | ice bath | penangas es | CORRECT | | P: ice bath => penangas es [Fisika]; W n=8; C: ITS uses penangas (penangas air) 10 times |
| 17 | concentration | konsentrasi | CORRECT | | P: concentration => konsentrasi (5 domains); W: OK; C: all four PDFs |
| 18 | Boltzmann constant | Tetapan Boltzmann | CORRECT | | P: Boltzmann constant => tetapan Boltzmann [Fisika]. W: article title Konstanta Boltzmann, lead "Konstanta Boltzmann atau tetapan Boltzmann"; W n: konstanta 55, tetapan 4. C: the lecturers write tetapan (UI-s "R adalah tetapan gas", UI-t tetapan 22 vs konstanta 2, ITB tetapan 9 vs 0); ITS students write konstanta (127 vs 12). Follows the official form and lecturer usage. For the native reader (konstanta is common too) |
| 19 | transition state | keadaan transisi | CORRECT | | P: transition state => keadaan transisi [Matematika]; W: OK; C: ITB (4), UI-s, UI-t, ITS |
| 20 | Elementary charge | Muatan elementer | CORRECT | | P: elementary charge => muatan elementer [Fisika]; W n=28 vs "muatan dasar" 9 (W: Muatan elementer -> Muatan listrik partikel) |
| 21 | Vacuum permittivity | Permitivitas vakum | CORRECT | | P: no entry for vacuum permittivity; relative permittivity => permitivitas relatif [Kimia]; electric permittivity => "permitivitas elektrik; permitivitas listrik" [Fisika], so the noun is confirmed. W: Permitivitas vakum OK; W n=12 vs "permitivitas ruang hampa" 9; "permisivitas" n=3 |
| 22 | smog (practice item label only) | asbut | CORRECT | | P: smog => asbut [Biologi], [Pertanian]; oxidizing smog => asbut pengoksidasi [Kimia]. W: Asbut OK, lead "Asbut atau kabut asap". Everyday writing more often says kabut asap (W n=158 vs 16); asbut is the chemistry term |
| 23 | ozone | ozon | CORRECT | | P: ozone => ozon [Biologi], [Farmasi], [Pertanian]; W: OK |
| 24 | methane | metana | CORRECT | | P: methane => metana [Kimia]; W: OK |
| 25 | The same in electron volts | Sama, dalam elektronvolt | CORRECT | | Constants-page label; follows row 5 |
| 26 | reversible (step) | satu tahap reversibel | ACCEPTABLE | tahap reversibel | P: reversible reaction => "reaksi reversibel; reaksi teralikkan" [Kimia]; reversible work => kerja reversibel [Kimia]. W n: reaksi reversibel 15, reaksi bolak-balik 7. The word is right. "Satu" (one) belongs in the entry only if the English sentence says "a single" or "one" reversible step; as a term-base entry "tahap reversibel" is the general form |
| 27 | activity | aktivitas | CORRECT | | Assumed: thermodynamic activity. W: Aktivitas (kimia) -> Aktivitas termodinamika, lead "aktivitas (simbol a) adalah suatu ukuran konsentrasi efektif"; P: mean ionic activity => aktivitas ion rerata [Kimia] (PASTI also lists keaktifan in some entries) |
| 28 | reaction mechanism | mekanisme reaksi | CORRECT | | P: reaction mechanism => mekanisme reaksi [Kimia]; W: OK; C: all four PDFs |
| 29 | catalyst | katalis | CORRECT | | P: catalyst => katalis (5 domains); W: Katalis -> Katalisis; C: all four PDFs |
| 30 | m, cm, nm, μm; kg | meter, sentimeter, nanometer, mikrometer; kilogram | CORRECT | | P: micrometer => mikrometer [Kimia]; micrometre => mikrometer [Biologi]; nanometer => nanometer [Kimia]; kilogram => kilogram [Matematika]; none for centimeter. W n(mikrometer)=234. Sentimeter is the standard spelling (from memory, not verified) |
| 31 | flame | nyala api | CORRECT | | P: flame => nyala [Kimia]. W n("nyala api")=297. Nyala alone is the technical form in compounds (uji nyala, from memory, not verified); in a running sentence nyala api is natural. Either is fine |
| 32 | Thermal energy as a wavenumber | Energi termal sebagai bilangan gelombang | CORRECT | | P: thermal energy => energi termal [Fisika], [Geofisika]; W: Bilangan gelombang OK; W n(energi termal)=116 |
| 33 | endothermic / exothermic (step) | endotermik / eksotermik | CORRECT | | P: endothermic => endotermik [Fisika], [Farmasi]; exothermic => eksotermik [Fisika], [Kelautan]. W: both articles OK; n 96/142 vs endoterm/eksoterm 27/22. C: ITB and UI write "reaksi eksoterm / endoterm" (1-2 hits each). Follows the official form; the short form is common in classrooms. For the native reader |
| 34 | hydroxyl radical | radikal hidroksil | CORRECT | | P: hydroxyl radical => radikal hidroksil [Kimia]; W: OK |
| 35 | straight line | garis lurus | CORRECT | | P: straight line => garis lurus [Matematika]; C: UI-t "menghasilkan garis lurus dengan kemiringan" (4), UI-s (3) |
| 36 | biophysics; materials science | biofisika; ilmu material | CORRECT | | P: biophysics => biofisika [Biologi]; none for materials science or material science. W: Ilmu material OK, lead "Ilmu material atau teknik material atau ilmu bahan"; n 216 vs ilmu bahan 55 |
| 37 | dose (of a drug) | dosis | CORRECT | | P: dose => dosis [Biologi], [Farmasi]; W: OK |
| 38 | reaction coordinate | koordinat reaksi | CORRECT | | P: reaction coordinate => koordinat reaksi [Kimia]; W: OK, lead "koordinat abstrak satu dimensi"; W n=10 |
| 39 | reaction rate, rate of reaction | laju reaksi | CORRECT | | P: rate of reaction => laju reaksi [Kimia]; reaction rate => laju reaksi [Fisika], [Teknik Kimia]. W: OK; n 130 vs kecepatan reaksi 16; C: UI-t (64), ITB (31), ITS (443) |
| 40 | rate-determining step | tahap penentu laju | CORRECT | | P: none for the step; rate limiting reaction => reaksi penentu laju [Teknik Kimia], which confirms "penentu laju". W: Tahap penentu laju OK, n=12 vs "langkah penentu laju" 2. C: ITB "Laju reaksi keseluruhan ditentukan oleh laju pada tahap penentu laju" (3); ITS (13); UI-s says "reaksi penentu laju" |

## Counts

| Verdict | Rows | Count |
| --- | --- | --: |
| CORRECT | all but 26 | 39 |
| ACCEPTABLE | 26 (drop "satu" unless the sentence needs it) | 1 |
| WRONG | none | 0 |
| For the native reader (correct, but a second form is common) | 6 (zat antara vs intermediet), 18 (tetapan vs konstanta), 33 (endotermik vs endoterm) | 3 |

## Error rate

- **WRONG / 40 = 0%.** Exact 95% interval (Clopper–Pearson): 0% to 8.8%. Across the 100 rows marked "approved;
  verified" that means at most about 9 wrong terms at 95% confidence.
- *Frame (added 2026-11-26 by ID-R after the external review IDR-07; verdicts and counts unchanged):* the 100 rows are
  sections A–F of term base 0.1 with the Status cell exactly "approved; verified" (`verify_sample.md` gives the file
  hash and reproduces the draw). The term base counted 106 locked rows; the 6 locked feature-name rows of section G
  were outside the frame, so the interval applies to the 100 rows of A–F, not to all 106, nor to the provisional
  rows, the synonyms or the rules. In term base 0.2 one sampled row changed status (row 4, *Atmosfer standar*, now
  approved but not verified: its PASTI entries are aerospace) and row 26 takes the variant proposed here.
- Counting the acceptable row and the three native-reader notes as soft misses: 4/40 = 10%, 95% interval 2.8% to
  23.7%.

## Pattern

The sample is easy. About half of it is units, SI names, common substances, everyday or school words and plain
phrases (rows 1, 5, 7, 9, 11, 12, 13, 15, 16, 22, 23, 24, 25, 30, 31, 35, 36, 37), and the rest is introductory kinetics that every Indonesian general-chemistry
course teaches (order, rate, mechanism, transition state, half-life, catalyst). No term from quantum mechanics,
spectroscopy or statistical mechanics was drawn, so the 0% says little about the harder parts of the term base. The
chosen forms follow PASTI wherever PASTI has an entry, with one departure toward classroom usage that the PDFs
support (waktu paruh, not PASTI's Kimia "umur-paruh"). Where Indonesian has a native form and an English-derived
form in use side by side, the term base takes the form Badan Bahasa prefers (zat antara, tetapan, endotermik), which
is also what the UI and ITB lecturers write; students and id.wikipedia lean the other way (intermediet, konstanta).
That is defensible for a textbook, but the native reader should confirm it. Two points outside the sample came up in the
searches. First, suhu vs temperatur: the UI chemistry texts write temperatur, while PASTI and the term base write
suhu. Second, PASTI's Fisika domain writes the quantum uncertainty principle as "asas ketakpastian", not with
ketidakpastian as in row 7, so the quantum chapters will need their own decision.
