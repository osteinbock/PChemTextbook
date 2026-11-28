# Indonesian pilot: fixes after the language check and the build check (ID-F, 2026-11-26)

Fixer: ID-F, Claude Opus 5.5 (`claude-opus-5-5`), a fresh agent; role model `translations/es/agents/fixer_es.md`.
Read in full: `translations/pilots/BRIEF.md`, `BUILD.md`, `spec/style_id.md` 0.2, `spec/termbase_id_pilot.md` 0.2,
the strings glossary rows the flags touch, `checks/pilot_check.md` (E1–E14), `checks/build_check.md` (B1–B5),
`checks/wiring.md`. Every replacement checked against the English 2.1.1 (`book/src/`, `book/compute/ch10/ch10_04.py`)
and read once in context after the script. No `\val`, `\SI`, `\label`, `\ref`, `\term` or placeholder changed; no
number typed. No commits.

## Language and fidelity flags (E1–E14)

| Flag | Verdict | What changed | Where |
| --- | --- | --- | --- |
| E9 (priority) | applied | *ke puncak, yaitu energi aktivasi reaksi maju/balik* → *ke puncak dan menandai energi aktivasi reaksi maju/balik*: the arrow, not the top of the barrier, stands for the activation energy. (The English long description has the same apposition, "to the top, the forward activation energy"; a candidate for the 2.2 list.) | `strings/ch10_04.py:117–118` (`s104-fig3-long`) |
| E4 (priority) | applied | *Aturan itu hanya menjadi pegangan yang cukup baik untuk …* → *Aturan itu menjadi pegangan yang cukup baik hanya untuk …* (R44.1: *hanya* restricts what follows) | `src/ch10_04.tex:256` |
| E6 (priority) | applied, both parts | *… dijumlahkan, dan tetapan laju jalur yang penghalangnya lebih tinggi, yang dapat diabaikan pada suhu rendah, bertambah lebih cepat …*: the rate constant gains, not the path; the comma clause can no longer attach to the barrier | `src/ch10_04.tex:447–448` |
| E1 | applied | *Akibatnya, tetapan laju bergantung pada suhu dengan cara yang dirangkum oleh \term{persamaan Arrhenius}* (`\term` unchanged) | `src/ch10_04.tex:30` |
| E2 | applied | full stop before *Suhu kedua titik …* | `src/ch10_04.tex:81` |
| E3 | applied | *membawa aturan dari kimia dasar bahwa …* | `src/ch10_04.tex:233` |
| E5 | applied | *… yang bereaksi, diplot terhadap jalannya reaksi.* | `src/ch10_04.tex:267` |
| E7 | applied | *… menghasilkan energi aktivasi negatif.* (the meaning the section supports, R48; English "produces it" already on the source-wording list) | `src/ch10_04.tex:474` |
| E8 | applied | *sebagai fungsi suhu menurut ekspresi hasil evaluasi …* | `src/ch10_04.tex:487` |
| E10 | applied | *mencapai keadaan akhirnya* | `src/frontmatter_preface.tex:13` |
| E11 | applied | *Draf teks, gambar, dan skrip buku ini ditulis, diperiksa, dan disunting …* | `src/frontmatter_copyright.tex:42` |
| E12 | applied | *… untuk versi PDF dan HTML sekaligus, …* | `src/frontmatter_instructors.tex:35` |
| E13 | applied | *ketidakpastian yang ditaksir* | `frontmatter/strings_front.py:19` and the same string in `spec/strings_glossary_id.md` §4 |
| E14 | applied | *dan menyertakan lebih banyak digit* | `frontmatter/strings_front.py:31` and glossary §4 |

None rejected: each Proposed text was found once, keeps the English meaning and leaves no pronoun with two possible
referents that changes the sense (E6's *yang dapat diabaikan* can attach to *tetapan laju* or *jalur*; both are what
the English says).

## Build flags (B1–B5)

| Flag | Verdict | What changed | Where |
| --- | --- | --- | --- |
| B1 | applied | `group-minimum-digits=5` as a literal (as Spanish); new HTML check `digit_groups_id.py --html <dir> [--point]`: fails on a four-digit integer split by a space in any `<mn>` or in the text outside formulas, and in the point build on a comma group in an `<mn>`; on the old builds it found 26 hits (comma) and 26 (point). Gate step 5c, both builds; BUILD.md updated | `opchem-html-id.tex:18`, `tools/digit_groups_id.py`, `gate_id.ps1` (5c), `BUILD.md` |
| B2 | applied | `aria_decimals()`: in `aria-label` values `(\d) , (\d)` → `\1,\2`, comma build only; counted with the joined decimals | `postprocess_id.py` |
| B3 | applied | `@media (forced-colors: active) { .pilot-mark { display: none; } }` in the style the pass writes; the pilot sentence stays | `postprocess_id.py` (CSS) |
| B4 | applied | cover PDF title *Kimia Fisik: sampul (uji coba)*, with the glossary's pilot word (`BUILD_TITLE_WORDS["pilot"]`) | `cover/make_cover_id.py` |
| B5 | applied, different fix | The XMP is written by pdfmanagement (`\DocumentMetadata`), not hyperxmp, so `\xmpcomma` does not apply: pdfmanagement reads `pdftitle` as a comma list. The wrapper now writes `pdftitle={{…}}` (the form latex-lab's title code uses); tested in a minimal LuaLaTeX file: one `dc:title` entry, Info `/Title` unchanged. The English book's title "Physical Chemistry: A living, adaptable textbook" is split the same way (not checked here; English pipeline) | `tools/make_wrappers.py:520` |

## OS decisions of 2026-11-24 and the Math label

| Item | Verdict | What changed | Where |
| --- | --- | --- | --- |
| Decision 3 (for-OS item 1) | applied | preface sentence on the title check against commercial contents pages removed, as German, Spanish, Chinese; header comment updated | `src/frontmatter_preface.tex` |
| Decision 4 (for-OS item 3) | applied | one sentence at the end of the first section of *Mengubah Buku Ini*: *Edisi bahasa Indonesia terdapat di translations/id/: teksnya di src/, kata-kata pada gambar di strings/, daftar istilah dan aturan gayanya di spec/; build_id.ps1 menyusun edisi itu dengan angka yang dihitung oleh skrip edisi bahasa Inggris (petunjuknya di BUILD.md).* (paths in `\path`, as Spanish and Chinese); header comment updated; recorded as R54.4 | `src/frontmatter_instructors.tex:35–39`, `spec/style_id.md` R54 |
| Math label (ID-W's question) | changed | *MATEMATIKA* → *Matematika*: the English prints "Math" in mixed case (`book/opchem-print.sty` l. 581); the glossary's capitals rested on the premise "as the English", which does not hold. Changed in the strings and in the three rule files so they agree (precedence rule) | `strings_id.py` NAMES, `spec/strings_glossary_id.md` §1b, `spec/style_id.md` R35 and §9, `spec/termbase_id_pilot.md` G |

Not applied (for OS or the native reader, as the brief gives no choice): for-OS items 2 (citation with the English
DOI), 4 (*Dirintis oleh*), 5 (the slope sentence); the five source-wording items stay on the 2.2 candidate list.

## Build and gate

`build.lock` taken 12:44, deleted at the end. Logs: `build_fix_log.txt`, `gate_fix_log.txt`, `build_fix_point_log.txt`,
`gate_fix_point_log.txt` (the cover was rebuilt, since `make_cover_id.py` changed).

| Build | Result |
| --- | --- |
| comma, `id_pilot` | **GATE PASSED**: veraPDF UA-2 PASS (book and cover), `/Lang id`, PILOT mark pass (artifact, contrast ≥ 5.47:1, HTML mark), axe 88 runs 0 violations, reflow 0 overflow, numbers 0 problems, **HTML digit groups 0** (26 before), labels 0 differ, fallbacks 0, English left 0; 0 overfull boxes, 20 underfull (as before); `collisions_id.py` 0 candidates |
| point, `id_pilot_point` | **GATE PASSED**: the same, plus PDF digit groups 0 comma groups and HTML 0 grouped four-digit numbers or comma groups |

Verified after the build: HTML prints `<mn>1721</mn>` (comma build; 3 places on the 10.4 page); constants-page table label
"Kombinasi pada T = 298,15 K" (point: 298.15); the forced-colors rule in `index.html`; the Math label *Matematika* in
PDF and HTML; XMP `dc:title` one title (x-default and `id`) in both builds, Info `/Title` "Kimia Fisik, Subbab 10.4
(uji coba)"; cover `/Title` "Kimia Fisik: sampul (uji coba)".

By eye (110 dpi): preface p. iv (sentence gone, paragraph reflows cleanly), *Mengubah Buku Ini* p. vi (new sentence,
paths break at slashes), 10.4 pp. 2–5. Figure pages 2 (Fig. 10.7), 3 (Fig. 10.8, TikZ profile) and 5 (Fig. 10.9)
rendered with both Poppler (`pdftoppm`) and MuPDF (PyMuPDF 1.28.2): every label drawn in both, no difference; cover in
MuPDF as before. Page images in the scratchpad only, not kept.

Open, not mine: the English book's own XMP title ("Physical Chemistry: A living, adaptable textbook") is probably split
at its comma the same way (B5 cause); German and Spanish comma builds have the B2 split label (report only, as ID-B
says).
