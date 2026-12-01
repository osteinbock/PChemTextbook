# Fidelity check, ID-K2 (rerun 2, step 5), 2026-12-01

Checker: ID-K2 (Claude Opus 5.5). I did not write the text and changed nothing except this file. US English.

Scope: `spec/style_id.md` 0.3 R1, R44, R44a, R46, R47 and `spec/termbase_id_pilot.md` 0.3. Meaning only: claims,
hedges, conditions and scope, signs and directions, quantitative relations (R46), numbers and references, and the term
traps (activation energy vs barrier height, rate vs rate constant, internal energy vs enthalpy, measured vs fitted vs
evaluated). No comments on wording unless the wording changes the meaning.

## Method

1. Read `checks/rerun2/rewrite_notes_W1.md` and `rewrite_notes_W2.md`, including their doubts.
2. For each file, read the English (`book/src/`) and the Indonesian (`translations/id/src/`) side by side, paragraph by
   paragraph, including boxes, captions, the Example, the derivation, the practice items and all solutions. Checked
   the new opener lead sentence, the misconception box and every sentence that lost *kita*.
3. `strings/ch10_04.py`: FIG, CSV and VALUES against the English figure labels and against the English alt texts and
   long descriptions in `book/compute/out/ch10_04.tex` (keys `s104-fig1/2/3-alt/long`). `strings_id.py`: the one NAMES
   change.
4. Checked the direction and size of every comparison against the values in `book/compute/out/ch10_04.tex` (for
   example `s104-m-T1/T2` = 288/298 K, `m-T3/T4` = 373/383 K, `e3-T1/T2` = 310/320 K, `e3-ratio` = 1.16,
   `e3-pct` = 16, `n4-gap` = 3.4 kJ/mol, `n4-res` = 0.9 kJ/mol, `c-k3p` = 4.34 against `c-khigh` = 4.3 ± 0.9).
5. Ran `git diff --word-diff` over `src/` and `strings/` and searched the changed spans for qualifiers (*hanya*,
   *sering*, *biasanya*, *kira-kira*, *sekitar*, *paling*, *tidak*, *setiap*, *kebanyakan*, *sebagian*) to catch moved
   or lost hedges.
6. Compared the literal digits outside `\val`, `\SI`, `\num`, `\ref` and math in every file with the English (a
   scratch script, not kept).

## Mechanical results

`python -I checks\rerun2\macro_diff.py src\<file>`, run from `translations\id` (compares against HEAD):

| File | Result |
| --- | --- |
| `ch10_04.tex` | one difference: `term:{faktor praeksponensial}` → `term:{faktor pra-eksponensial}` (the approved spelling, expected) |
| `ch10_04_practice.tex` | protected items identical (176) |
| `ch10_04_solutions.tex` | protected items identical (400) |
| `ch10_opener.tex` | protected items identical (16) |
| `frontmatter_preface.tex` | protected items identical (4) |
| `frontmatter_instructors.tex` | protected items identical (3) |
| `frontmatter_authors.tex` | protected items identical (5) |
| `frontmatter_copyright.tex` | protected items identical (5) |
| `frontmatter_title.tex`, `frontmatter_version.tex` (unchanged) | identical (1 each) |

The spelling *faktor pra-eksponensial* is now the same in all three uses (`ch10_04.tex` 38 and 452,
`ch10_04_practice.tex` 8); no *praeksponensial* is left in `src/` or `strings/`.

Literal digits against the English: none added and none lost. The only differences are the unit macros (`\kcm`,
`\kcmenam` for the English's typed cm³ molecule⁻¹ s⁻¹ and cm⁶ molecule⁻² s⁻¹ in display math, unchanged since pilot 1),
"S1" (twice) in the preface, and "Claude Opus 5.5" in the added section *Tentang Terjemahan Ini* (R54.3).

## Findings

Line numbers are those of the working copy. "New" means the rewrite introduced the departure; "pilot 1" means it was
already in HEAD and the rewrite kept it.

### 1. `src/ch10_04.tex:259–261`: scope of *hanya* moved (new). **Must.**

- Class: condition and scope (R44.1, the scope of *hanya*).
- English (`book/src/ch10_04.tex:241–242`): "The rule is a fair guide only for activation energies near
  \SI{…m-Ea} and temperatures near room temperature."
- Indonesian: *Aturan itu hanya menjadi pegangan yang cukup baik untuk energi aktivasi di sekitar … dan suhu di sekitar
  suhu kamar.*
- Problem: pilot 1 had *menjadi pegangan yang cukup baik hanya untuk energi aktivasi …*, where "only" restricts the
  conditions. The rewrite put *hanya* before the predicate, where it can be read as "is merely a fairly good guide"
  for those conditions. That reading loses the claim the box ends on: outside those conditions the rule fails.
- Fix: *Aturan itu menjadi pegangan yang cukup baik hanya untuk energi aktivasi di sekitar
  \SI{\val{s104-m-Ea}}{\kilo\joule\per\mole} dan suhu di sekitar suhu kamar.*

### 2. `src/ch10_opener.tex:8–9`: what rate laws do with "such numbers" (new). **Must.**

- Class: claim changed.
- English (`book/src/ch10_opener.tex:8`): "Rate laws turn such numbers into predictions".
- Indonesian: *Dalam bab ini dibahas hukum laju, yang memungkinkan angka-angka seperti itu diprediksi* ("rate laws,
  which allow such numbers to be predicted").
- Problem: in the English the half-lives and the factor are what the rate law starts from; predictions are made from
  them. The Indonesian makes them the output, so rate laws would predict the half-life of amoxicillin. That is a
  different and stronger claim. Pilot 1 had the English's direction (*mengubah angka-angka seperti itu menjadi
  prediksi*).
- Fix: *Dalam bab ini dibahas hukum laju, yang memungkinkan angka-angka seperti itu dipakai untuk membuat prediksi,
  serta tahap-tahap elementer suatu reaksi, yang menjelaskan asal hukum lajunya.*

### 3. Rate written where the number is a rate-constant ratio (pilot 1). **Should.**

- Class: term trap, rate against rate constant (R44.5).
- a. `src/ch10_04.tex:251–253`. English (`:232–234`): "The dissociation N₂O₅ → NO₂ + NO₃, with E_a = …, speeds up
  \val{s104-m-n5}-fold." Indonesian: *Laju disosiasi N₂O₅ …, dengan E_a = …, menjadi \val{s104-m-n5} kali.* The number
  comes from the same E_a calculation as the two k ratios just before it (*tetapan laju … menjadi … kali*). The
  English verb is loose, but the Indonesian names the rate itself.
  Fix: *Tetapan laju disosiasi $\mathrm{N_2O_5}\rightarrow\mathrm{NO_2}+\mathrm{NO_3}$, dengan …, menjadi
  \val{s104-m-n5} kali.*
- b. `src/ch10_04_solutions.tex:53–55`. English (`:51–52`): "Cooling to the ice bath slows the dissociation about
  \val{s104-e2-f}-fold." Indonesian: *lajunya pada $T_2$ sekitar \val{s104-e2-f} kali lajunya dalam penangas es*. The
  item asks for, and the solution computes, a ratio of rate constants.
  Fix: *tetapan lajunya pada $T_2$ sekitar \val{s104-e2-f} kali tetapan lajunya dalam penangas es.*
- Both statements are true for a first-order step at equal concentration, so this is should, not must.

### 4. `src/ch10_04.tex:97` and `:428`: "good agreement" made "very" (pilot 1). **Should (optional).**

- Class: claim strengthened.
- English (`:88`, `:398`): "in good agreement" (twice).
- Indonesian: *yang sangat sesuai dengan hasil di atas*; *sangat sesuai dengan nilai yang diukur*.
- Fix: drop *sangat*: *yang sesuai dengan hasil di atas*; *sesuai dengan nilai yang diukur*. (The data would support
  "very" in both places, so this is a hedge mismatch only, not an error.)

### 5. Preface `:77` and instructors `:62`: "resolved" became "followed up on" (new). **Should.**

- Class: claim weakened.
- English (preface `:70`): "An editor then resolved what they found." Instructors `:49`: "an editor resolved their
  findings".
- Indonesian: *Setelah itu, penyunting menindaklanjuti temuan mereka*; *penyunting menindaklanjuti temuan mereka*.
- Problem: *menindaklanjuti* says the editor acted on the findings, not that each was settled. W2 dropped
  *menyelesaikan temuan* as a calque.
- Fix (both places): *penyunting menangani temuan mereka sampai tuntas*.

### 6. `src/ch10_opener.tex:6–8`: *laju reaksi … menjadi \val{s104-b-ratio} kali*. **No Indonesian change (note).**

- Class: R46 kali form; rate against rate constant.
- English: "a warming of \SI{…b-dT}{\kelvin} makes the reaction that removes methane from the air \val{s104-b-ratio}
  times faster".
- Indonesian: *Untuk reaksi yang menghilangkan metana dari udara, kenaikan suhu sebesar … membuat laju reaksi menjadi
  \val{s104-b-ratio} kali.*
- *menjadi n kali* with the rise named in the same clause is R46's safe "n times" form. It has no *lebih*, so it
  cannot be read as n + 1 times. It is R46's own opener row. *laju reaksi* says what the English "faster" says. The
  2.8 is a ratio of rate constants (`ch10_04.tex` 11–12), so the looseness belongs to the English, and W1 §7 has
  already raised it as "source wording?" (R48). If OS changes the English to the rate constant, the Indonesian
  becomes *… membuat tetapan laju reaksi itu menjadi \val{s104-b-ratio} kali.*

## Checked, no flag

- **Opener lead sentence** (W1 doubt 4): *Berbagai proses berlangsung dengan laju yang sangat berbeda* states what the
  English "while" contrast shows (minutes against thousands of years). It adds no scientific claim, and *proses*
  correctly covers radioactive decay. Acceptable. *Dalam bab ini dibahas* adds no claim.
- **Misconception box**: the rule *laju setiap reaksi menjadi dua kalinya untuk setiap kenaikan suhu 10 K* keeps
  "every" and "each". The rewrite dropped *semula*, but every *menjadi n kali* has its reference: *Untuk kenaikan 10 K
  yang sama* (the 288 → 298 K step) and *bila suhu dinaikkan dari T₃ ke T₄* (373 → 383 K, the English computation;
  W1 doubt 6 confirmed). There is no *lebih* with *kali*, and "only" stays on 1.17 and 1.52. *tanda minus di depannya
  hilang* describes the reordered equation correctly. "roughly as 1/T²" is kept (*kira-kira berbanding lurus dengan
  1/T²*).
- **kita removed** (8 sentences in 10.4; derivation *Diandaikan*): no meaning changed. The derivation's assumptions
  (single reversible step, ideal gases, concentration units, E_a by Eq. ea) are all kept.
- **R46 elsewhere**: Example and Your turn *… % lebih tinggi daripada hasil pencocokan* (percent, R46 row); 9.1 times
  as a ratio (*sekitar … kali nilai prediksi tersebut*); In practice, with the larger quantity as subject and the
  direction right (warm = 5.3 × cold); "too fast" as *… kali laju yang sebenarnya*; smog *menjadi berapa kali* and
  *berkurang sekitar …%*; double (b) *… kali perubahan pada suhu yang lebih tinggi itu*, where 1.16 > 1 matches
  "changes 1/T less" and *dengan faktor yang sama* is exact, since E_a scales as the inverse of Δ(1/T).
- **Signs and directions**: forward and reverse barriers, endothermic and exothermic (*merupakan kebalikan dari keadaan
  pada Gambar*), the warmest point at the left end of the axis, and "rises from −32.95 at the coldest point (right)".
  N₂O₄: the recommended value is *lebih rendah 0.9 kJ/mol daripada* the prediction, and *bagian terbesar* of the
  3.4 kJ/mol gap comes from RT (2.48). Negative E_a: k passes through a minimum, then rises.
- **Hedges kept**: "often", "most reactions" (*kebanyakan*), "roughly" on E_a,f only (as in the English), "at least
  about", "usually", "about", "at most".
- **Term traps**: barrier height only where the English says it. Δ_rU° against Δ_rH° (*energi dalam reaksi standar*).
  Measured (*diukur, hasil pengukuran*), fitted (*hasil pencocokan, dicocokkan*) and evaluated (*yang direkomendasikan*,
  defined once at the N₂O₄ check) are never swapped. "Recommended only between" shares the verb. Trap 6: the general
  law against the recommended k(T).
- **Preface**: *data acuan yang direkomendasikan* for "evaluated reference data" follows the term base (definition in
  10.4). Its following clause keeps the point that these values are computed from fitted equations. *seorang penulis*
  keeps "human" through the classifier. The omitted title-check sentence is OS decision 3.
- **Copyright gloss** *cakupan oksigen (fraksi permukaan yang ditempati oksigen)*: a correct definition of coverage;
  80 s and 610 µm are unchanged.
- **Figure strings**: alt texts and long descriptions match the English. The 1/T axis is named by its symbol (R58a).
  *rentang berlakunya* for "the range of" the evaluated expression is that expression's recommended range. "9.1 times
  above the line" is a k ratio (Part C note). *terukur* is used only in labels and CSV heads. NAMES "Why it matters" →
  *Pendahuluan* is the planned §9 change.

## Counts

| # | File | Class | Severity | Origin |
| --- | --- | --- | --- | --- |
| 1 | ch10_04.tex | condition/scope (*hanya*) | must | new |
| 2 | ch10_opener.tex | claim changed | must | new |
| 3a, 3b | ch10_04.tex, ch10_04_solutions.tex | rate vs rate constant | should | pilot 1 |
| 4 | ch10_04.tex (2 places) | claim strengthened | should (optional) | pilot 1 |
| 5 | frontmatter_preface.tex, frontmatter_instructors.tex | claim weakened | should | new |
| 6 | ch10_opener.tex | R46 / source wording | note, no change | English |

Totals: must 2; should 4 entries (6 places); note 1. Number or reference errors: 0. Mechanical differences: 1
(expected).

## Not checked

- The build, the PDF and the HTML; how `\kcm`, `\kcmenam` and the NAMES label render; the gate.
- `frontmatter_title.tex`, `frontmatter_version.tex`, `frontmatter_constants.tex` and the parts of
  `frontmatter_copyright.tex` that did not change, beyond the mechanical run.
- *Tentang Terjemahan Ini* (no English counterpart) and the other `strings_id.py` entries; only the NAMES diff.
- The TikZ labels beyond their word meaning; figure placement.
- Whether the English source is right, except the opener wording already raised by W1.
- Native naturalness and the [native] items in the rule files.
