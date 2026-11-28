# Wiring step ID-W (2026-11-26)

Agent ID-W (Opus 5.5). Rule files: `spec/style_id.md` 0.2, `spec/strings_glossary_id.md` 0.2.

## 1. `strings_id.py`: the 30 string fallbacks

Values copied exactly from the glossary. Nothing provisional of my own: the glossary has a value for
every one of the 30.

| Entry | Value | Glossary |
| --- | --- | --- |
| NAMES Derivation, Example, Quick example, Common misconception, In practice, A look back | Penurunan, Contoh Soal, Contoh Singkat, Miskonsepsi Umum, Dalam Praktik, Sekilas Sejarah | §1b |
| NAMES Math | MATEMATIKA | §1b (see note) |
| NAMES Key idea, Why it matters, Before you start, Sections, Chapter summary | Gagasan Kunci, Mengapa Ini Penting, Pengetahuan Prasyarat, Subbab, Rangkuman Bab | §1b |
| NAMES Practice and challenges, Your turn, Try it in the web edition, Try it, Solutions | Latihan dan Tantangan, Giliran Anda, Coba sendiri di edisi daring, Coba Sendiri, Pembahasan | §1b |
| NAMES Section, Chapters, Back matter, Run LaTeX again | Subbab, Bab, Bagian Akhir, Jalankan LaTeX lagi | §1b |
| PRACTICE_LETTER, CHALLENGE_LETTER | L, T | §1c |
| BUILD_TITLE_WORDS section, sections, chapter, chapters, pilot | Subbab, Subbab, Bab, Bab, uji coba | §1c |
| INDEX_SYMBOLS, INDEX_NUMBERS | Simbol, Angka | §1c |

Note for the decider: the glossary gives MATEMATIKA "in capitals, as the English", but the English label
is "Math" in mixed case (`book/opchem-print.sty`, mathnote: `\textsf{\textbf{\small ... Math}}`; HTML
`.mathlabel` has no text-transform), and Spanish prints "Matemáticas". Copied as given; if the capitals
rest on that premise, the value should be "Matematika".

**One step beyond the task, needed for the gate:** with 0 fallbacks the Indonesian pass of the HTML
(`postprocess_id.py`) becomes strict, and the first build failed on 190 English interface words (Book
contents, Previous/Next, Long description, "Solution of L10.23", "In Derivation 10.1"). These are the
HTML interface entries (`_UI`, `_B`, `HTML_UI_RE`), and glossary §1d gives each one, so I copied
those too: Daftar isi buku; Sebelumnya dan berikutnya (atas)/(bawah); Naik:, Sebelumnya:,
Berikutnya:; Deskripsi lengkap (dan data); Data yang diplot dalam gambar(, berkas); unduh sebagai
CSV; Pembahasan (title); gambar lebar (dapat digeser ke samping pada layar sempit); Dalam Penurunan,
Dalam Contoh Soal, Dalam (titles); `\1, baris \2 sampai \3` (table rows). Still `None` (book build
only, not in the pilot): `BOOK_PARTS`, `CHAPTER0_TITLE`, `DATACARD` (and its three data-label pairs).

## 2. `hyphenation_id.tex`

Rules: EYD V pemenggalan kata (ejaan.kemendikdasmen.go.id/eyd/penulisan-kata/pemenggalan-kata/,
opened 2026-11-26): 1c diphthongs ai, au, ei, oi not split; 1e two consonants split between them
(Ap-ril); 1f three or more split after the first (in-stru-men); 2a affixed words split between base and
affix; 2b a changed base splits like a base (me-nu-tup).

| Wrong break in id_pilot.pdf | Entry | Rule |
| --- | --- | --- |
| eksp-resi (translator) | ek-spre-si | 1f |
| meng-alikan (translator); Menga-likannya is right | me-nga-li-kan, me-nga-li-kan-nya, di-ka-li-kan, ka-li-kan | 2b |
| kemiri-nganlah (translator) | ke-mi-ring-an, -an-nya, -an-lah | 2a |
| Arr-henius, Arrhe-nius (translator) | arrhenius (no break) | name |
| Gi-tHub (front matter) | github (no break) | name |
| dia-daptasi (front matter) | di-adap-ta-si, meng-adap-ta-si | 2a |
| diselesa-ikan (front matter) | di-se-le-sai-kan, se-le-sai-kan | 1c |
| turu-nannya (10.4) | tu-run-an, tu-run-an-nya | 2a (as tum-buk-an, R33) |
| peru-bahan (10.4) | per-ubah-an, meng-ubah, meng-ubah-nya | 2a |
| hi-droksil (10.4) | hid-rok-sil | 1e (as Ap-ril) |

For the native reader: ek-spre-si follows EYD 1f literally; KBBI may syllabify eks·pre·si (from memory,
not verified). hid-rok-sil follows 1e; a native reader may prefer hi-drok-sil. ja-uh (jauh) was left as
it is (KBBI ja·uh, from memory, not verified; EYD 1c would keep au together).

## 3. Constants page: digits after the decimal comma

Cause: the English wrapper `book/book_print.tex` (and `book_html.tex`) defines `\opchemconstantstable`
with `\sisetup{group-digits=decimal,...}`, so the CODATA column printed 9,192 631 770 in PDF and HTML.
Fix: `tools/make_wrappers.py` now replaces `group-digits=decimal` by `group-digits=integer` (once, in
both generated wrappers), as R16 says; the English book is unchanged. (This is the wrapper generator,
the one place where the setting lives in this area.)

A second build showed one more: ketida-kpastian (1e, 2a), now ke-ti-dak-pas-ti-an(-nya). The rebuilt
PDF breaks diselesai-kan, me-ngalikan, kemi-ringanlah, per-ubahan, ketidak-pastian, ekspre-si; no Arrhenius
or GitHub break in Indonesian text. The one "Arrhe-nius" left (p. 11) is inside
`\en{\textit{Arrhenius equation}}`, where the English patterns apply; correct English.

## 4. Builds and gates

`build.lock` taken at 11:52, deleted at the end. Logs: `build_wiring_log.txt`, `gate_wiring_log.txt`,
`build_wiring_point_log.txt`, `gate_wiring_point_log.txt`.

| Build | Result |
| --- | --- |
| comma (default), run 1 | build stopped: Indonesian pass, 190 English interface words (see §1) |
| comma, run 2 | GATE PASSED |
| comma, run 3 (final, with ketidakpastian) | **GATE PASSED (id_pilot)**: PDF/UA-2 pass (book and cover), PILOT mark pass, axe 88 runs 0 violations, reflow 0 overflow, numbers 0 problems, labels 0 differ, fallbacks 0, English left 0; constants page prints 9,192631770 in PDF and HTML |
| point | **GATE PASSED (id_pilot_point)**: the same, plus digit_groups 0 comma groups |

Files changed: `strings_id.py`, `hyphenation_id.tex`, `tools/make_wrappers.py` (the constants-table
setting). No commits.
