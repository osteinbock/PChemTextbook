# Indonesian kinetics teaching texts: corpus sources (ID-C, step 1)

Accessed 2026-12-01. Citations only; no text from the sources is reproduced here.

## Status: corpus NOT collected by ID-C (see the update at the end)

The plain-text corpus could not be built under the agreed rules:

- **WebFetch does not parse PDFs here.** Every PDF tried (ITB, UI OCW) came back as raw compressed bytes, so their text could not be read. The rules ban opening the saved bytes with any other tool, so these files were not opened.
- **WebFetch will not return verbatim text.** Its page reader paraphrases and refuses to copy whole pages. This happened even for CC BY-SA Wikipedia wikitext. The only exception was one very short stub.
- **Copyright.** The lecture notes carry no open license, so copying them in full is not something the agent will do, even to a private local folder.
- **Search coverage was thin.** Searches kept returning the same 6 to 8 items. Two of them refused automated access (403).

As a result, `corpus_local/` holds only `wp_persamaan_arrhenius.txt` (CC BY-SA, verbatim). The other three Wikipedia pages exist, but the reader would only summarize them. Their links are below.

The table lists candidate sources found by search. Unless marked "read", none was opened, so the entries for kind, size, prose and translation status are based on search-result metadata and are unverified.

## Candidate course texts

| file (planned) | title | institution | author | URL | kind | approx. words | continuous kinetics prose? | translation signs / notes |
|---|---|---|---|---|---|---|---|---|
| itb_kinetika.txt | Kinetika Kimia (General Chemistry IIA, Edunex) | ITB | not given | https://cdn-edunex.itb.ac.id/44971-General-Chemistry-IIA/149411-Kinetika-Kimia/1674708772724_KINETIKA-KIMIA.pdf | lecture PDF, probably slides (5.7 MB) | unknown | unverified; snippets show short definitional sentences | none seen; uses "komplek teraktivasi" spelling |
| ui_kinetika_bab1.txt | Bab I Kinetika Kimia (Kimia Dasar I, FMIPA-UI 2020) | Universitas Indonesia (OCW) | not given | https://ocw.ui.ac.id/mod/resource/view.php?id=8494 | module (22 pp., produced in Word, learning objectives) | ~5000? | likely; unverified | none seen; snippets use "temperatur" and "tetapan laju" |
| ui_kinetika_2.txt | Kinetika Kimia (Kimia Dasar I) companion file | Universitas Indonesia (OCW) | not given | https://ocw.ui.ac.id/mod/resource/view.php?id=8493 | unknown (slides or module) | unknown | unverified | — |
| uns_kinetika_p6.txt | Kinetika reaksi, pertemuan 6 | Universitas Sebelas Maret (lecturer site nurma.staff.uns.ac.id) | Nurma (lecturer page) | https://nurma.staff.uns.ac.id/wp-content/blogs.dir/458/files/2009/08/kinetika-reaksi-pertemuan-6.pdf | lecture handout/slides (2009) | unknown | unverified | — |
| ut_peki4437.txt | Kimia Fisika 3 (PEKI4437/4419): kinetics of elementary and complex reactions, collision theory, activated complex | Universitas Terbuka (via CORE) | not given in snippet | https://core.ac.uk/download/198234313.pdf | distance-learning module (UT writes its own) | long (multi-module) | likely; unverified | UT modules are written in-house; none seen |
| ut_core_198234542.txt | UT module (title unknown; appeared in the Kimia Fisika search) | Universitas Terbuka (via CORE) | not given | https://core.ac.uk/download/198234542.pdf | module | unknown | unverified | — |
| ut_peki4310_tm.txt | Kimia Fisika 2 (PEKI4310): course overview; modules 8–9 are Kinetika Kimia 1–2 | Universitas Terbuka | not given | https://pustaka.ut.ac.id/lib/wp-content/uploads/pdfmk/PEKI4310-TM.pdf | course overview (TM) | short | probably not (overview only) | — |
| ut_kimd4110_tm.txt | Kimia Dasar I (KIMD4110): course overview | Universitas Terbuka | not given | https://pustaka.ut.ac.id/lib/wp-content/uploads/pdfmk/KIMD4110-TM.pdf | course overview (TM) | short | unverified | — |
| ut_pang4112a_tm.txt | PANG4112A (solutions and reaction kinetics module) | Universitas Terbuka | not given | https://pustaka.ut.ac.id/lib/wp-content/uploads/pdfmk/PANG4112A-TM.pdf | course overview (TM) | short | unverified | food-science course, not chemistry |
| unpam_trk1.txt | Teknik Reaksi Kimia 1 (TKM0402) | Universitas Pamulang | not given | https://repository.unpam.ac.id/8883/1/TKM0402-TEKNIK%20REAKSI%20KIMIA%201.pdf | course module (chemical engineering) | unknown | unverified | **403 to WebFetch** |
| unesa_rps_kf3.txt | RPS Kimia Fisika III (Kinetika) | Universitas Negeri Surabaya | not given | https://statik.unesa.ac.id/profileunesa_konten_statik/uploads/s1pkimia/file/3119b13e-8cdd-4e89-b7dc-9b5604523acb.pdf | syllabus (RPS) | short | no (syllabus) | useful only for term lists |
| unesa_rps_kinetika.txt | RPS Kinetika Kimia | Universitas Negeri Surabaya | not given | https://sindig.unesa.ac.id/rps-pdf/s1-kimia/kinetika-kimia | syllabus (RPS) | short | no | useful only for term lists |

## Excluded or doubtful

| title | institution | URL | reason |
|---|---|---|---|
| Kinetika Kimia, Bab 13 (slides) | Universitas Padjadjaran (LMS) | https://live.unpad.ac.id/mod/resource/view.php?id=376001 | Search snippet says it is adapted from a translated McGraw-Hill (Chang) textbook, so it is excluded as a translation |
| Faktor-faktor yang mempengaruhi kinetika reaksi | ftp.unpad.ac.id mirror (vocational-school e-learning material, not university) | https://ftp.unpad.ac.id/orari/pendidikan/materi-kejuruan/kimia/kimia-industri/faktor_faktor_yang_mempengaruhi_kinetika_reaksi.pdf | 403 to WebFetch; secondary-vocational level |
| Kinetika Kimia (Universitas Musamus) and others | Scribd uploads | https://www.scribd.com/document/561908624/Kinetika-Kimia-s1 | Scribd needs a login to see the full text, and the authors are not verifiable |
| Modul Pengayaan Praktikum Kimia Fisika (Widjajanti and Suwardi, 2007) | Universitas Negeri Yogyakarta | https://staffnew.uny.ac.id/upload/131569340/pengabdian/ppm-prakt-kf.pdf | Lab module for high schools; snippet shows thermodynamics, no kinetics |
| Modul 6 laju reaksi | sandi070.github.io | https://sandi070.github.io/modul6-laju-reaksi.pdf | Unknown author; secondary-school level |
| Wardaya College Hukum Arrhenius modul | private tutoring company | https://www.wardayacollege.com/_images/03-kimia2/03-08-kinetika/03-08-02-hukum-arrhenius_modul.pdf | Not a university text |

## Indonesian Wikipedia (kept separate)

| file | page | URL | status |
|---|---|---|---|
| wp_persamaan_arrhenius.txt | Persamaan Arrhenius (stub) | https://id.wikipedia.org/wiki/Persamaan_Arrhenius | saved verbatim (CC BY-SA 4.0) |
| — | Energi aktivasi | https://id.wikipedia.org/wiki/Energi_aktivasi | exists; WebFetch returned only a summary, not saved |
| — | Laju reaksi | https://id.wikipedia.org/wiki/Laju_reaksi | exists; not saved (same reason) |
| — | Teori tumbukan | https://id.wikipedia.org/wiki/Teori_tumbukan | exists; not saved (same reason) |

## Update (main session, 2026-12-01): what was collected

OS approved downloading the six best candidates. Each PDF went to its own empty scratch folder. Its text was
extracted locally with PyMuPDF (`python -I`) into `corpus_local/`, and the PDF was then deleted.

- **Collected:**
  - `itb_kinetika.txt`: ITB, 86 slides, about 2,300 words;
  - `ui_kinetika_bab1.txt`: UI OCW id=8494, 22 pages, about 4,700 words, a module with continuous prose;
  - `ui_kinetika_2.txt`: UI OCW id=8493, 54 pages, about 3,500 words.
- **Not collected:**
  - UNS: the site's TLS certificate has expired, and it was not bypassed.
  - The two Universitas Terbuka modules via core.ac.uk: CORE answers automated requests with 403, and it was not
    bypassed.
- **Wikipedia:** seven Indonesian Wikipedia pages as raw wikitext (`wp_*.txt`, CC BY-SA 4.0): Energi aktivasi, Laju
  reaksi, Teori tumbukan, Kinetika kimia, Persamaan Arrhenius, Keadaan transisi, Katalisis.

**The corpus is thin:** about 10,000 words of course text from two institutions, much of it slides. Counts from it
can show which of two terms lecturers use; they cannot rank rarer phrasings. Indonesian Wikipedia is partly
translated from English and is counted apart.
