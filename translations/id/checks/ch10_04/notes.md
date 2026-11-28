# Notes for OS: Chapter 10 opener and Section 10.4 in Indonesian (ID-T1, 2026-11-26)

Translator ID-T1 (Claude Opus 5.5, `claude-opus-5-5`). Source: English 2.1.1 (tag v2.1.1, commit 8ae61457), the four
files `book/src/ch10_opener.tex`, `ch10_04.tex`, `ch10_04_practice.tex`, `ch10_04_solutions.tex`. Rules:
`spec/style_id.md` 0.2, `spec/termbase_id_pilot.md` 0.2, `spec/strings_glossary_id.md` 0.2. Files written:
`translations/id/src/ch10_opener.tex`, `ch10_04.tex`, `ch10_04_practice.tex`, `ch10_04_solutions.tex`,
`translations/id/strings/ch10_04.py`, and this folder.

## Size and time

- Source: 4,748 words by `wc -w` over the four files (markup included; 4,620 without comments). Indonesian: 4,481
  without comments, 0.97 of the English (counted the same way). The ratio is below R38's 1.1–1.3 because the
  markup and math, counted as words, are identical on both sides; in running prose the Indonesian is longer.
- Time: start 11:13 ET; translation and figure strings done 11:28; build and gate from 11:29 (see the end).

## Checks run before the build

- `\val`, `\label`, `\ref`, `\begin`/`\end`, `\term`, `\SI`, `\step`, items and solutions: the same keys, each as
  often as in the English, in all four files (a short script).
- `tools/numbers_id.py --comma`: 4 files, 0 problems (`\val` 205, 73, 183, 4).
- `compute/run_id.py ch10_04 --look`: passes; alt texts 140, 140 and 135 characters; previews of the three figures
  read by eye: no label touches a curve, an axis or another label.

## Choices a native reader should look at first

1. **The misconception's opening** (10.4, the box after "Pengaruh Pemanasan Kecil …"): *Mudah sekali membawa dari
   kimia dasar aturan bahwa laju setiap reaksi menjadi dua kali laju semula setiap kali suhu naik 10 K.* ("It is very
   easy to carry over from general chemistry the rule that …"). R43's opener *Mudah sekali mengira bahwa* would have
   lost "carry over from general chemistry". Is *membawa … aturan* natural, or should it be *terbawa oleh aturan …*?
2. **R46 recasts.** Every "n times faster / slower / below / too fast" follows the table: *menjadi n kali nilai
   semula*, the larger quantity as subject (In practice: *laju penghilangan molekul metana di dekat permukaan bumi
   yang hangat adalah 5,3 kali laju penghilangannya di udara dingin itu*; P10.x pentoxide solution: *lajunya pada
   T₂ sekitar 30,4 kali lajunya di dalam penangas es*), *n kali laju yang sebenarnya* for "too fast". Two phrases
   are outside the table and are my choices: "underestimates the rate constant by this factor" (C10.x local) became
   *memberikan tetapan laju yang terlalu rendah dengan faktor sebesar ini*; "changes 1/T less, by the factor 1.16"
   (P10.x double) became *perubahan 1/T di sekitar suhu kamar adalah 1,16 kali perubahan pada suhu yang lebih
   tinggi itu*. "agree within x" became *sesuai … dalam batas x* (the table has only "differ by less than").
3. **The fourteen measurements** (10.4, Arrhenius-plot paragraph): "made at seven nominal temperatures with methane
   from each of two gas canisters" became *pada setiap suhu dengan metana dari dua tabung gas, satu pengukuran untuk
   setiap tabung* ("at each temperature with methane from two canisters, one measurement per canister"). This makes
   explicit what the English implies (14 = 7 × 2, "paired points"); I found no shorter Indonesian that keeps "each of
   two" unambiguous.
4. **"We"** (R10): *kita* 7 times in 10.4 (about 2 per 1,000 words), only where the English reasons with the reader
   ("we obtain", "we differentiate", "we insert"); "We sketch this in Figure 10.5" became a passive (*Hal ini
   digambarkan pada Gambar 10.5*), since the authors drew the figure. The opener's "We use the ideal gas law …"
   became *Bab ini memakai …* ("This chapter uses …"), the usual wording of a prerequisite list; neither *kita* nor
   *kami* fits a list cleanly. *Anda* once (Giliran Anda); exercises are bare imperatives without *-lah*.
5. **The English term once at each `\term`** (R14): *persamaan Arrhenius*, *energi aktivasi*, *faktor
   praeksponensial*, *grafik Arrhenius*, *profil energi*, each with `\en{\textit{…}}`. "also called the frequency
   factor" is translated (*yang juga disebut faktor frekuensi*), nothing added (R13). No other synonym is named: the
   term base's "[once: yes]" rows for this vocabulary belong to earlier chapters (konstanta laju 10.1, gradien,
   logaritma natural, aturan rantai, temperatur).
6. **flow tube.** R14 lists *flow tube* among the English terms named once per chapter at first use. In the full
   book that is Section 10.1; in this pilot 10.4 is the chapter's only section, so I put *tabung alir*
   (`\en{\textit{flow tube}}`) in 10.4's first sentence. When 10.1 is translated, the English moves there and 10.4
   drops it.
7. **Subscripts f and r** (R50) are kept and explained once, in a parenthesis after E_a,r in "Satu Penghalang Dilihat
   dari Dua Sisi": *subskrip f dan r menandai reaksi maju dan reaksi balik, dari kata Inggris forward dan reverse*.
   The TikZ figure keeps them (`TIKZ_KEEP = ["_a,f", "_a,r"]`, which the runner needs to accept them).
8. **Number mechanics.** Every value through `\val`, `\SI` or `\num`; no typed decimal. The typed numbers of the
   English (0 and 1, ln 2, the 2 of 2 NO, 4pt) are copied. Lists of decimals use semicolons (R27): the seven rate
   constants of C10.x pairs and the six activation energies of its solution. The typed ranges `200–300 K` and
   `4,0–5,1%` use the Unicode en dash (R28) instead of the English `--`; the printed result is the same. Where the
   English set two numbers side by side, a word now separates them (R41): "at 2.95" became *pada nilai sumbu 2,95*;
   "The evaluated 53.7 kJ mol⁻¹ lies 0.9 kJ mol⁻¹ below this" became *Nilai hasil evaluasi, 53,7 kJ mol⁻¹, lebih
   rendah 0,9 kJ mol⁻¹ daripada nilai ini*.
9. **"constant" inside math.** The P10.x smog solution writes `\text{constant}` in an equation; the Indonesian
   writes `\text{tetapan}` (trap 2). Inside math is the one place where an English word would otherwise have been
   left untagged.
10. **Idioms rendered by sense**: "the price of the straight line" kept as *harga yang harus dibayar untuk garis
    lurus itu* (a native reader may prefer *konsekuensinya*); "the kinetic face of an equally large equilibrium
    constant" became *sisi kinetik* ("kinetic side"); "the intercept fares worse" became *lebih terpengaruh* ("is more
    affected").

## Build and gate (comma build, `-Pilot -Sections 10.4`)

- Build 11:29–11:33 (4.3 min), gate to 11:34. **GATE FAILED: English fallbacks**, and only on them: 30 fallbacks, all
  of kind `string` in `strings_id.py` (`NAMES`, `BUILD_TITLE_WORDS`, P/C letters, index headings), none from my
  sources, figures or figure texts (sources 0, figures 0, figure texts 0). Every other check passes: PDF/UA-2 and
  `/Lang id`, PILOT mark, axe 88 runs with 0 violations, reflow 320 px with 0 overflow, numbers (10 files, 0
  problems), numbering (21 labels, 0 differ), English left 0 hits. The gate passes once the decider's glossary
  values (§1b–1c) are copied into `strings_id.py`.
- The PDF pages of 10.4 (pp. 1–8 of the main matter) read by eye: decimal commas everywhere (61,3 min; 340,7 K;
  −26,90; 1,2%), thin-space groups (11 080 K), figure labels in Indonesian and clear of curves, Giliran Anda spaced
  as the English. Two fixes made after the first build: "van 't Hoff" broke between 't and Hoff (now `van~'t~Hoff`);
  C10.10's first lines were very loose because of long unbreakable inline formulas (now split at the relation sign,
  `$k$ ${}=…$`, the book's own convention). Rebuilt and gated again 11:40–11:45: the same result (only the 30
  `strings_id.py` fallbacks fail; all else passes), and both fixes are visible in the PDF. Logs of the second run:
  `build_log.txt`, `gate_log.txt` in this folder. Total time 11:13–11:47 ET, about 34 minutes.
- The 291 LaTeXML warnings "\opchemidgroupmin isn't numeric" are a pipeline matter; ID-P's earlier English-fallback
  build had the same 291.

## Hyphenation (for the owner of `hyphenation_id.tex`; outside my write area)

Wrong or poor breaks seen in the 10.4 pages: *eksp-resi* (should be **eks-pre-si**), *meng-alikan* (**me-nga-li-kan**,
the prefix meng- before a vowel), *kemiri-nganlah* (reads as *kemiri* "candlenut"; **ke-mi-ring-an-lah**, and
*kemiringan* as **ke-mi-ring-an**), *Arr-henius* (the name; **Ar-rhe-nius**). Acceptable but worth a native look:
*ja-uh*, *ru-as* (KBBI's own syllables), the two-letter breaks *pa-da*, *Da-ri*, *la-gi*, *bu-ku*. C10.x's solution
list of six energies with semicolons sets with wide gaps in a narrow column; left as is.

## Not done or open
- The feature words (`strings_id.py` `NAMES`, the P/C letters) were still `None` when I started; they are not mine.
  The spacing before *Giliran Anda* works only once `NAMES["Your turn"]` is *Giliran Anda* (glossary §1b), because
  the overlay compares the step word with that name.
