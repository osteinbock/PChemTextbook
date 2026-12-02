# Indonesian pilot, second pass (rerun 2): report

2026-12-01. Plan: `../rerun2_plan.md`. Source unchanged: English 2.1.1 (`v2.1.1`); the English book was not
touched. All roles were Claude Opus 5.5 agents. No native reader took part in this pass.

## Why

A native Indonesian chemist found pilot 1 **stiff and uncommon**. OS has limited access to Indonesian chemists.

## What was done

| Step | Who | Output |
| --- | --- | --- |
| 1 Corpus | ID-C, then the main session | see below; `../../termwork/corpus_sources.md` |
| 2 Register model, term use, collocations | ID-M | `term_use.md`, `collocations.md`; `register_model.md` (internal, gitignored) |
| 3 Rule file 0.3 | ID-R | `../../spec/style_id.md` 0.3: R39a register (with 18 test cases), R10 (derivation steps impersonal), R38 (paragraph level), R53 (topic headings), R46 (kali forms), R2a, R2b, R44a; term base and glossary 0.3 |
| 4 Rewrite | ID-W1, ID-W2 | 10.4, opener, practice, solutions, preface, instructors, authors, figure strings; `rewrite_notes_W1.md`, `rewrite_notes_W2.md` |
| 5 Fidelity check | ID-K2 | `fidelity_check.md`: 2 must-fix and 5 should-fix items, all applied |
| 6 Build and gate | main session | `id_pilot.pdf` (decimal comma) and `id_pilot_point.pdf` |

**Corpus collection.**

- The collecting agent could not read PDFs through its web tool. OS approved downloading the six best candidates.
- Three arrived: ITB (slides) and two UI OpenCourseWare files (Kimia Dasar I, one with continuous prose).
- Three did not:
  - UNS: the site's TLS certificate has expired, and it was not bypassed.
  - Two Universitas Terbuka modules: CORE refuses automated downloads, and this was not worked around.
- Text was extracted locally, and the PDFs were deleted.
- Seven Indonesian Wikipedia pages were counted apart.
- Result: about 7,400 words of course text from two institutions. Thin, and stated so wherever counts are used.

## What the corpus showed

**The stiffness is English sentence shape, not the formal vocabulary.** Lecturers write the formal words pilot 1
used: *dapat* 43 times to *bisa* 0, and *tetapan laju* 35 times to *konstanta laju* 0. What they do not write:

- clause and image headings;
- English-shaped sentences about plots;
- *menjadi n kali … semula* (15 times in pilot 1, 0 in the course texts);
- *kita* in derivations (the courses use *diperoleh* and the passive);
- English images: *naik seiring suhu*, *pemanasan*, *pertemuan … saling menjauh*, *penghalang didaki*, *harga yang
  harus dibayar*.

## What changed in the Indonesian

- **Headings are topic headings:**
  - chapter: *Laju dan Mekanisme Reaksi*;
  - subsections: *Pengaruh Suhu terhadap Tetapan Laju*; *Penentuan Energi Aktivasi secara Grafik*; *Perubahan Tetapan
    Laju pada Kenaikan Suhu Tertentu*; *Energi Aktivasi Reaksi Maju dan Reaksi Balik*; *Kelengkungan Grafik Arrhenius*.
- **Plot sentences** follow the course frame: *plot ln k terhadap 1/T menghasilkan garis lurus dengan kemiringan …*.
- **kali sentences** use *menjadi n kali* with the rise named in the same clause, never *lebih* with *kali* (R46).
- **Derivation steps are impersonal.** No *kita* remains in 10.4.
- **English images** are recast as plain statements.
- **Opener:** labeled *Pendahuluan* (`strings_id.py`) and written as a plain introduction.
- **Terms:**
  - "evaluated" → *yang direkomendasikan*, defined once;
  - *faktor pra-eksponensial*;
  - *radikal hidroksil* named at first mention, with OH kept plain in the formulas (the corpus is silent on a radical
    dot);
  - *suhu* kept (about 65% sure; a native reader should decide *suhu* against *temperatur*).
- **Preface:** all of ChatGPT's points are applied:
  - the opening journey metaphor;
  - *frekuensi pemakaian istilah*;
  - *melakukan penelitian pascasarjana*;
  - the stray comma.
- **Copyright page:** *cakupan oksigen* is glossed once.
- **Misconception box unchanged in content.** Indonesian courses teach the doubling rule (UI course text; school
  usage from memory, about 80%).
- **Protected markup:** byte-identical to pilot 1 (`macro_diff.py`), except the approved spelling
  `\term{faktor pra-eksponensial}`.

## Fidelity check

The two must-fix items were both introduced by the rewrite:

- *hanya* had moved, so the rule read as "merely a fair guide";
- the opener said rate laws predict the half-lives, not that they turn them into predictions.

The should-fix items:

- *laju* where a rate-constant ratio is meant (two places);
- *sangat sesuai* for "good agreement" (two places);
- *menindaklanjuti* for "resolved" (two places).

All are applied.

## ChatGPT's reading of pass 2

OS had ChatGPT read the pass 2 PDF for language only (not fidelity). It rated the language 8.5 of 10, said a student
would probably not see a translation at once, and would start the full book from this pilot. Its remaining point: English
collocations and sentence shapes inside otherwise good Indonesian. Six of its examples were applied, in single sentences:

| Was | Now |
| --- | --- |
| *Dari titik yang lebih dingin* | *Dari titik data pada suhu yang lebih rendah* |
| *bergantung baik pada energi aktivasi maupun pada suhu* | *bergantung pada energi aktivasi dan suhu* (ChatGPT's form dropped *baik* but kept *maupun*) |
| *Kimia dasar sering merangkumnya …* | *Dalam kimia dasar, hubungan ini sering dirangkum …* |
| *yang tepat memiliki nilai ini* | *yang memiliki nilai persis seperti ini* |
| *keadaan di kedua ujung reaksi itu* | *keadaan awal dan akhir reaksi* |
| *pembaca bab membaca* (preface, instructors) | *penelaah bab membaca* |

Protected markup is unchanged (`macro_diff.py`). Not applied: *praeksponensial* (OS's spelling decision stands),
*regresi* for the least-squares fit (left to the native reader, term base row), and *grafik* against *plot* (already
consistent: *grafik* is the graph, *plot Y terhadap X* the course frame).

## A native reader: *temperatur* (2026-12-02)

An Indonesian postdoc, a chemist trained in Singapore, said the pilot reads like a textbook but is a bit stiff, that
*suhu* is more casual, and that he expected *temperatur*. Checked before the switch:

- The research-university course texts write *temperatur*: UI 47 : 1, ITB 6 : 4 (its *suhu* only in exercises).
- The wider count for *suhu* (849 : 277) comes mostly from teacher-training and open-university material (UNIMED, UAD,
  UHAMKA, UT). KBBI and PASTI prefer *suhu*; both words are standard.
- The compounds follow the *temperatur* texts: *temperatur absolut* (UI; *temperatur mutlak* has 0 hits anywhere) and
  *temperatur ruang* (UI 5; *temperatur kamar* 3).

All 88 uses were switched in 10.4, the opener, practice, solutions and figure strings; rules 0.3.1, term base and
glossary follow. Protected markup unchanged (`macro_diff.py`). "A bit stiff" named no sentence; examples from him
would help more than another rewrite.

## Open for OS

1. ~~*suhu* against *temperatur*~~: settled 2026-12-02 as *temperatur* (section above).
2. The English opener says "2.8 times faster" for what is a ratio of rate constants (R48, source wording). The
   Chinese and Indonesian both follow the English.
3. One reading by the native chemist, if possible. This pass is unverified until then.

## Records

Working repository: one commit. Public snapshot: the same `translations/id/` changes as one commit. Paper repository:
`pilot_translations/Indonesian_pilot_2.pdf`. Nothing is pushed without OS's word.
