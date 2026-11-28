# Language and science flags: German Chapter 24 (Magnetische Resonanz)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
`claude-opus-5-5`, high effort, 2026-11-22. Role file `translations/de/agents/checker_lang_de.md` (v1).

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md`,
`translations/de/agents/translator_de.md` (with the book-wide rules v1.1, v1.2),
`translations/de/checks/os_items_full.md`, the pilot's `translations/de/checks/lang_flags.md`, CLAUDE.md rules 1–4.
Compared paragraph by paragraph `book/src/ch24_opener.tex`, `ch24_01.tex` … `ch24_03.tex` with `_practice` and
`_solutions` against the German files of the same names in `translations/de/src/`; read
`translations/de/strings/ch24_01.py` … `ch24_03.py`, the translator's notes, new terms, titles and English issues in
`checks/ch24/`, and the printed text of `translations/de/de_ch24_tr.pdf` (pdftotext; for word values and number lists).

## Mechanical results

- `python -I translations/de/tools/collisions_de.py translations/de/de_ch24_tr.pdf`: 1 candidate, a false hit (the
  figure label „Fett (CH2) 1,3 ppm, 166 Hz" in Abbildung 24.5). Reading every sentence with math I found no
  formula–formula, formula–number or equation-number–formula collision; the translator consistently writes „ergibt …
  den Wert", „beträgt", „ist gleich", and adds „bei" in the answer lines (Ü zu 24.1: „$^{13}$C bei 94,3 MHz").
- Script count over all ten files: the same `\label`, `\ref`/`\eqref` and `\begin{…}` sequences as the English; the
  same multiset of `\val` keys in every file (order moves only by German word order). `\term`: 24.3 shows two fewer
  `\term{` in the German only because „Spinecho" and „Feldgradient" use `\term[…]{…}`; the total (18) matches and
  nothing is missing (but see L8 for what the optional argument does).
- Register: „wir" in the text, „Sie" in items and „Jetzt Sie", no „du". Quotation marks „…", box names per §5,
  decimal comma everywhere, including figure labels and alt texts.
- Term base: used as locked throughout (Kernspinresonanz, gyromagnetisches Verhältnis, Abschirmungskonstante,
  entschirmt, Radiofrequenzpuls (RF-Puls), rotierendes Koordinatensystem, freier Induktionszerfall, longitudinale /
  transversale Relaxation with Spin-Gitter-/Spin-Spin-Relaxation once, Inversion-Recovery, Elektronenspinresonanz (ESR)
  with EPR once, Hyperfeinkopplungskonstante, Spinlabel, Halbwertsbreite, Periodendauer, „man meint leicht"). §3b
  glosses (*chemical shift*, *magnetic resonance imaging*) and the §4a explanation of „ref" are given once; B_loc → B_lok
  as §4a requires.
- Number lists: four lists of decimal numbers still use commas (L4, OS item 7).

Line numbers refer to `translations/de/src/` unless another file is named. Every **Now** is an exact, unique substring
of the named file (checked by script).

## Flags

### L1
- **Where:** ch24_02.tex:29 (caption of Abbildung 24.2)
- **Severity:** should-fix
- **Now:** `Die vergrößerten Felder zeigen`
- **Proposed:** `Die vergrößerten Teilbilder zeigen`
- **Reason:** In a chapter about magnetic fields „Felder" for figure panels is first read as fields; the rest of the German book says „Teilbild" (Kap. 6, 10–19, 23, 25).

### L2
- **Where:** strings/ch24_02.py, s242-f1-long
- **Severity:** should-fix
- **Now:** (a) `Zwei vergrößerte Felder darüber` (b) `Das linke Feld zeigt` (c) `Das rechte Feld zeigt`
- **Proposed:** (a) `Zwei vergrößerte Teilbilder darüber` (b) `Das linke Teilbild zeigt` (c) `Das rechte Teilbild zeigt`
- **Reason:** As L1.

### L3
- **Where:** strings/ch24_03.py, s243-fig2-long and the CSV heading
- **Severity:** should-fix
- **Now:** (a) `Zwei berechnete Felder, bei` (b) `Feld (a) zeigt` (c) `Feld (b) zeigt` (d) `"panel": "Feld der Abbildung"`
- **Proposed:** (a) `Zwei berechnete Teilbilder, bei` (b) `Teilbild (a) zeigt` (c) `Teilbild (b) zeigt` (d) `"panel": "Teilbild"`
- **Reason:** As L1; „Feld (a) … bei 3 T" reads as a magnetic field (a).

### L4
- **Where:** ch24_03.tex:262 (Beispiel 24.3); ch24_01_solutions.tex:9; ch24_02_practice.tex:36; strings/ch24_02.py (s242-f1-long); strings/ch24_03.py (s243-fig3-long)
- **Severity:** should-fix
- **Now:** (a) ch24_03.tex `\val{s243-ex-s1}$, $\val{s243-ex-sgn2}` (b) ch24_03.tex `\val{s243-ex-s2}$,` (c) ch24_01_solutions.tex `\val{s241-p1-g2pic}$,` (d) ch24_02_practice.tex `bei \val{s242-dmf-cho},` (e) strings/ch24_02.py `vier Linien bei #8, #9, #10 und` (f) strings/ch24_02.py `drei Linien bei #18, #19 und` (g) strings/ch24_03.py `Vier Linien erscheinen bei #2, #3, #4 und #5`
- **Proposed:** (a) `\val{s243-ex-s1}$; $\val{s243-ex-sgn2}` (b) `\val{s243-ex-s2}$;` (c) `\val{s241-p1-g2pic}$;` (d) `bei \val{s242-dmf-cho};` (e) `vier Linien bei #8; #9; #10 und` (f) `drei Linien bei #18; #19 und` (g) `Vier Linien erscheinen bei #2; #3; #4 und #5`
- **Reason:** Lists of decimal numbers take semicolons (OS item 7); the print reads „−0,694, −0,216, +0,127 und +0,374", „10,71, 40,08 und 17,24", „8,02, 2,96 und 2,88 ppm", „−1,5, −0,5, +0,5 und +1,5".

### L5
- **Where:** ch24_03.tex:367–368 (Kasten „Gadolinium macht ein Leck sichtbar")
- **Severity:** should-fix
- **Now:** `Schranke zwischen Blut und Gehirn geschädigt ist`
- **Proposed:** `Blut-Hirn-Schranke geschädigt ist`
- **Reason:** The English "barrier between blood and brain" is plain wording for the blood–brain barrier; German has one fixed word for it, and the paraphrase sounds evasive (translator's note 8). German WP, „Gadotersäure": „die geschädigte Blut-Hirn-Schranke überwinden".

### L6
- **Where:** ch24_03_solutions.tex:51–52 (Ü prc-ch24-pul-agent)
- **Severity:** should-fix
- **Now:** `um seine Relaxivität mal seiner Konzentration`
- **Proposed:** `um das Produkt aus seiner Relaxivität und seiner Konzentration`
- **Reason:** Case mismatch after „um" (accusative, then dative).

### L7
- **Where:** ch24_03.tex:28
- **Severity:** should-fix
- **Now:** `Etwas mehr Momente liegen entlang des Feldes als entgegen.`
- **Proposed:** `Etwas mehr Momente liegen entlang des Feldes als entgegengesetzt dazu.`
- **Reason:** „entgegen" needs an object; „als entgegen" is incomplete.

### L8
- **Where:** ch24_01.tex:67; ch24_02.tex:311; ch24_03.tex:48, 247, 298
- **Severity:** should-fix
- **Now:** (a) ch24_01.tex `\term{gyromagnetische Verhältnis}` (b) ch24_02.tex `\term{chemischen Austausch}` (c) ch24_03.tex `\term{rotierenden Koordinatensystem}` (d) ch24_03.tex `\term[Spinecho]{Spinechos}` (e) ch24_03.tex `\term[Feldgradient]{Feldgradienten}`
- **Proposed:** (a) `\opchemterm{gyromagnetische Verhältnis}\index{gyromagnetisches Verhältnis}` (b) `\opchemterm{chemischen Austausch}\index{chemischer Austausch}` (c) `\opchemterm{rotierenden Koordinatensystem}\index{rotierendes Koordinatensystem}` (d) `\opchemterm{Spinechos}\index{Spinecho}` (e) `\opchemterm{Feldgradienten}\index{Feldgradient}`
- **Reason:** `\term` writes its text to the index, and the optional argument is only a sort key (`\index{key@text}`, opchem-print.sty), so the index would list „gyromagnetische Verhältnis", „chemischen Austausch", „Spinechos". The chapter already uses this pattern (`\opchemterm{Abschirmung}\index{…}`, 24.2; Kap. 21 likewise).

### L9
- **Where:** ch24_03.tex:311–314 (Bilder aus Kernspins)
- **Severity:** suggestion
- **Now:** (a) `wird dann zu einer Karte,` (b) `deren Höhe bei jeder Frequenz` (c) `erweitern die Karte zu einem Bild`
- **Proposed:** (a) `wird dann zu einem Ortsprofil,` (b) `dessen Höhe bei jeder Frequenz` (c) `erweitern das Profil zu einem Bild`
- **Reason:** A „Karte" with a „Höhe" at each frequency is a calque of "map"; the one-dimensional result is a profile along x. OS rejected „Karte" for "map" in Kap. 6 (item 37).

### L10
- **Where:** ch24_03.tex:411
- **Severity:** suggestion
- **Now:** `Wie stark, spiegelt die Atome wider`
- **Proposed:** `Das Ausmaß der Abweichung spiegelt die Atome wider`
- **Reason:** The elliptic „Wie stark, …" is spoken German and here has no verb to lean on.

### L11
- **Where:** ch24_02.tex:295 (Beispiel 24.2)
- **Severity:** suggestion
- **Now:** `Auch das Singulett zeigt keine Kopplung`
- **Proposed:** `Das Singulett zeigt auch keine Kopplung`
- **Reason:** "either" belongs to the coupling (no neighbors, and also no long-range coupling); „Auch das Singulett" implies that another signal also shows none.

### L12
- **Where:** ch24_02.tex:130–131 (caption of Tabelle 24.2)
- **Severity:** suggestion
- **Now:** (a) `die des Benzols noch jenseits` (b) `derer des Ethens`
- **Proposed:** (a) `die des Benzols noch weiter als` (b) `die des Ethens`
- **Reason:** „jenseits derer des Ethens" is stilted; result: „die des Benzols noch weiter als die des Ethens".

### L13
- **Where:** ch24_02.tex:28–29 (caption of Abbildung 24.2)
- **Severity:** suggestion
- **Now:** `wie Spektren gedruckt werden`
- **Proposed:** `wie in gedruckten Spektren üblich`
- **Reason:** „wie Spektren gedruckt werden" also reads "how spectra are printed".

### L14
- **Where:** ch24_02_practice.tex:10 (Ü prc-ch24-shi-hertz)
- **Severity:** suggestion
- **Now:** `liegt sein $\mathrm{CH_3CO}$-Singulett`
- **Proposed:** `liegt das $\mathrm{CH_3CO}$-Singulett des Esters`
- **Reason:** „sein" first attaches to the neuter noun just before it, „einem Gerät"; the following „sein OCH2-Quartett" then refers to the ester.

### L15
- **Where:** ch24_03_solutions.tex:37 (Ü prc-ch24-pul-recover b)
- **Severity:** suggestion
- **Now:** `Bei einer Erholung um`
- **Proposed:** `Bei einer Erholung auf`
- **Reason:** The English means recovery to 95 % of M0; „um" says "by".

## Translator's notes, new terms and titles

- **Notes 1–10:** all accepted. ESR (note 1) follows the term base and the German WP title. „Tieffeld" (note 5) is
  attested (German WP, Kernspinresonanzspektroskopie: „Das Tieffeld ist rechts" in a caption). „Extremstelle" (note
  10), „Liquor", „graue/weiße Substanz", „Großhirnrinde" (note 8), `B_c`, `k_c`, `t_p` (note 6), the dropped "also
  called the gyromagnetic ratio" (note 3) are right. Note 8's literal blood–brain barrier: L5. Note 2: see OS item 1.
- **New terms (21):** all acceptable. „Kippwinkel" is fine (MRT texts say Flip- or Kippwinkel; neither appeared in the
  German WP articles I read, weak evidence). „Koaleszenz-Geschwindigkeitskonstante" is long but follows the term base.
- **Titles:** all short German noun phrases and none borrowed; accepted. „Präzession um das Feld", „Besetzungsüberschuss
  und Feldstärke" and „Relaxation nach dem Puls" are plainer than the English and say the content.

## For OS

1. **„Relaxationsrate" for 1/T₁ and for the relaxivity's contribution** (24.3, Gadolinium box, Ü prc-ch24-pul-agent;
   translator's note 2), against stil_de.md §3 („nie Rate"). The German WP articles on Spin-Gitter-Relaxation,
   Magnetresonanztomographie, Kontrastmittel and Gadotersäure speak only of „Relaxationszeiten" and do not use either
   word (weak evidence). In German NMR and MRT teaching „Relaxationsrate R₁ = 1/T₁" is the usual term, as far as I know
   but without a source I checked; „Relaxationsgeschwindigkeit" would sound odd there. I recommend keeping „Rate"
   here as a field-specific exception, like "rate" per kelvin in OS item 13, and adding it to the term base.

## English-source issues

None found.

## Counts

| Severity | Count |
| --- | --- |
| error | 0 |
| should-fix | 8 |
| suggestion | 7 |
| **total** | **15** |

## Verdict

The physics, signs and conditions are carried over correctly, the term base is followed, and no formula collision
survives: the chapter reads like a German NMR lecture text. The should-fix items are mechanical or local (panel
„Felder" in a magnetic-field chapter, semicolons in decimal lists, inflected index entries, one case error, one
incomplete comparison, the literal blood–brain barrier); none changes the meaning. Once they are applied, the chapter is
ready, pending OS's decision on „Relaxationsrate".
