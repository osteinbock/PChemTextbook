# Language and science flags: German Chapter 22 (Rotations- und Schwingungsspektren)

Checker: German science-and-language checker (fresh reviewer, Claude Opus 5.5, model ID claude-opus-5-5, high effort),
2026-11-22. Role file `translations/de/agents/checker_lang_de.md`.

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md`,
`translations/de/agents/translator_de.md`, `translations/de/checks/lang_flags.md` (pilot), `translations/de/checks/os_items_full.md`,
CLAUDE.md rules 1–4. Compared paragraph by paragraph: `book/src/ch22_opener.tex`, `ch22_01.tex` … `ch22_05.tex` with their
`_practice` and `_solutions` files against the German files of the same names in `translations/de/src/`; figure strings
`translations/de/strings/ch22_01.py` … `ch22_05.py`; printed text of `translations/de/de_ch22_tr.pdf` (pdftotext, build of
2026-11-22 17:31). Translator's notes, new terms and titles in `translations/de/checks/ch22/`.

## Mechanical results

- `python -I translations/de/tools/collisions_de.py translations/de/de_ch22_tr.pdf`: 1 candidate, „A = 0,800 bei 451,0 nm
  0,8“. False hit: the figure label of Abbildung 22.2 runs into an axis tick in the extracted text.
- Script count of all 16 file pairs: every `\label`, `\ref`/`\eqref`, `\begin{…}`, `\item`, `\term` and figure/input key is
  identical and in the same order. The `\val` keys are the same multiset in every file; in 9 files their order differs
  only where German word order moves a key (checked by reading). Same equations, figures, tables, boxes and items.
- No „du“, no „Sie“ in running text (only in „Jetzt Sie“, items and sentence-initial „Sie“ = they), no straight or
  English quotes, no em dashes, no English left outside the „engl.“ glosses, no decimal point outside `\val`/`\SI`.
- Term base: Extinktion, molarer Extinktionskoeffizient (with „auch molarer Absorptionskoeffizient“ once), heiße
  Bande (engl. *hot band* once), Valenz-/Deformationsschwingung (Streck-, Knickschwingung once), Alternativverbot,
  Symmetrietyp, Schichtdicke, Besetzung, Kreisel, Zentrifugaldehnung, Bandenursprung, P-/R-Zweig, IR-inaktiv: all used
  as locked. Subscripts: N_o/N_u, A_rot/A_IR, x_S, μ_ind (explained once) as §4a and the translator's note 1.

Line numbers refer to the German files in `translations/de/src/` unless another file is named. Severity: **error**
(wrong, or reads as wrong math or physics), **should-fix** (a native editor would change it), **suggestion**.

## Flags

### L1
- **Where:** ch22_03.tex:252
- **Severity:** should-fix
- **Now:** `Ausgehend von $v=0$ legt Gl.~\ref{eq-ch22-vib-anh} die erste Oberschwingung auf`
- **Proposed:** `Ausgehend von $v=0$ liegt nach Gl.~\ref{eq-ch22-vib-anh} die erste Oberschwingung bei`
- **Reason:** „etwas auf etwas legen“ without „fest“ is not German for "places at" (same defect as pilot L3); apply with L2.

### L2
- **Where:** ch22_03.tex:253
- **Severity:** should-fix
- **Now:** `und die zweite auf`
- **Proposed:** `und die zweite bei`
- **Reason:** Second half of L1.

### L3
- **Where:** ch22_02_solutions.tex:78 (Ü, prc-ch22-rot-distort a)
- **Severity:** should-fix
- **Now:** `Der starre Rotor legt die Linie $J+1\leftarrow J$ auf`
- **Proposed:** `Beim starren Rotor liegt die Linie $J+1\leftarrow J$ bei`
- **Reason:** Same incomplete „legt … auf“ as L1.

### L4
- **Where:** ch22_05.tex:359
- **Severity:** should-fix
- **Now:** `Wellenlängeneinheit dagegen auf \SI{\val{s225-wien-ump}}{\micro\metre}, weil`
- **Proposed:** `Wellenlängeneinheit dagegen auf \SI{\val{s225-wien-ump}}{\micro\metre} fest, weil`
- **Reason:** „Das Wiensche Verschiebungsgesetz … legt das Maximum … auf 10,1 µm“ lacks „fest“, as in L1.

### L5
- **Where:** ch22_03.tex:369 (Häufiger Irrtum, Oberschwingungen)
- **Severity:** should-fix
- **Now:** `die die Grundschwingung grob liefert und die`
- **Proposed:** `die sich grob aus der Grundschwingung ergibt und die die`
- **Reason:** „Wellenzahl, die die Grundschwingung grob liefert“ first reads as "the wavenumber that gives the fundamental" (both nouns feminine singular), the reverse of the English; the relative pronoun must be unambiguous.

### L6
- **Where:** ch22_02.tex:386
- **Severity:** should-fix
- **Now:** `auf $\frac{1}{2}$ bei hohem $J$`
- **Proposed:** `gegen $\frac{1}{2}$ bei hohem $J$`
- **Reason:** (J+1)/(2J+1) approaches ½ but never reaches it; English "falls … toward ½". „fällt auf ½“ states that it reaches the value.

### L7
- **Where:** ch22_05.tex:58
- **Severity:** should-fix
- **Now:** `und Benzol mit $\val{s225-N-c6h6}$ Atomen`
- **Proposed:** `und Benzol, mit $\val{s225-N-c6h6}$ Atomen,`
- **Reason:** Word-order trap of the "unit then number" kind: the print reads „Benzol mit 12 Atomen 30“; the English sets the phrase off with commas.

### L8
- **Where:** ch22_05.tex:307 (Beispiel Ameisensäure); also checks/ch22/terms_new.md
- **Severity:** should-fix
- **Now:** `„Fingerabdruckbereich“`
- **Proposed:** `„Fingerprint-Bereich“`
- **Reason:** German IR teaching says „Fingerprint-Bereich“ (WP article „Fingerprint (Spektroskopie)“, FU Berlin and Mainz OC lecture material, chemie.de); WP calls „Fingerabdruck-Bereich“ rare. The quotation marks stay, as in the English.

### L9
- **Where:** strings/ch22_03.py:78 (s223-fig2-alt)
- **Severity:** suggestion
- **Now:** `verlängerte Fläche nahe an der Dissoziationsenergie liegt.`
- **Proposed:** `Fläche bis zur Achse fast die Dissoziationsenergie ergibt.`
- **Reason:** A line has no „verlängerte Fläche“; the area under the extended line is meant (the English alt text has the same looseness, see the end). 149 characters.

### L10
- **Where:** ch22_02.tex:83 (Mathe-Hinweis, Trägheitsmoment)
- **Severity:** suggestion
- **Now:** `die eine Symmetrieachse`
- **Proposed:** `deren Lage eine Symmetrieachse`
- **Reason:** „die Hauptträgheitsachsen, die eine Symmetrieachse festlegt“ is a garden path („die eine“ = "the one"); only the singular verb shows that the symmetry axis is the subject.

### L11
- **Where:** ch22_04.tex:386
- **Severity:** suggestion
- **Now:** `macht das eine Schwingung`
- **Proposed:** `macht dies eine Schwingung`
- **Reason:** Same „das eine“ garden path as L10.

### L12
- **Where:** ch22_02.tex:301
- **Severity:** suggestion
- **Now:** `und die Linien rücken nach`
- **Proposed:** `und die Linien liegen nun bei`
- **Reason:** „rücken nach“ + formula reads as "move toward"; the English gives the new positions.

### L13
- **Where:** ch22_04.tex:47 (caption, Abbildung 22.x HCl-Bande)
- **Severity:** suggestion
- **Now:** `nächst dem Bandenursprung`
- **Proposed:** `unmittelbar am Bandenursprung`
- **Reason:** „nächst“ as a preposition is old-fashioned (stil_de §3a).

### L14
- **Where:** ch22_05.tex:89 (caption, Normalschwingungen)
- **Severity:** suggestion
- **Now:** `in einem Maßstab gezeichnet`
- **Proposed:** `in einheitlichem Maßstab gezeichnet`
- **Reason:** "drawn to one scale"; „in einem Maßstab“ reads as "in some scale".

### L15
- **Where:** ch22_01.tex:435
- **Severity:** suggestion
- **Now:** `Für ein Molekül bei einer Temperatur`
- **Proposed:** `Für ein bestimmtes Molekül bei fester Temperatur`
- **Reason:** With indefinite articles the point of the English ("one molecule at one temperature") is lost.

### L16
- **Where:** ch22_01.tex:482
- **Severity:** suggestion
- **Now:** `etwa das \val{s221-lw-ratio}-Fache.`
- **Proposed:** `etwa das \val{s221-lw-ratio}-Fache der Lebensdauerbreite.`
- **Reason:** „das …-Fache“ needs a reference; after two widths in the sentence it is unclear which one is multiplied.

### L17
- **Where:** ch22_05.tex:13
- **Severity:** suggestion
- **Now:** `ohne Dipolmoment in irgendeinem Augenblick`
- **Proposed:** `in keinem Augenblick mit Dipolmoment`
- **Reason:** Calque of "with no dipole at any instant".

### L18
- **Where:** ch22_04.tex:428 (Aus der Praxis, Pigment)
- **Severity:** suggestion
- **Now:** `erkennt einen Werkstoff`
- **Proposed:** `identifiziert einen Stoff`
- **Reason:** „Werkstoff“ is an engineering material, odd for a pigment; a spectrum does not „erkennen“.

### L19
- **Where:** ch22_04_practice.tex:41 (prc-ch22-ban-flame)
- **Severity:** suggestion
- **Now:** `Anti-Stokes-Linie einer Schwingung gegenüber ihrer Stokes-Linie fest`
- **Proposed:** `Stärke der Anti-Stokes-Linie einer Schwingung relativ zu ihrer Stokes-Linie fest`
- **Reason:** The population ratio sets the relative strength, not the line; literal from a loose English sentence (see the end).

## Translator's notes, new terms and titles

- **Notes (10):** all accepted. N_u/N_l → N_o/N_u is right (u would read „unten“) and follows E_o/E_u; it should be
  added to the §4a table, which says Chapters 21–22 have no further word subscripts. ν_in kept, μ_ind explained: as §4a.
  Glosses: 22.5 carries three (stretch, bend, exclusion rule), one over the „ein oder zwei je Abschnitt“ of §3b, but all
  three are listed for 22.05 in `termwork/english_gloss_candidates.md`. „das doppelte (Kernspin)gewicht“, Niveauleiter,
  US-Standardatmosphäre, effektiver Strahlungsantrieb, Oxy-/Desoxyhämoglobin: fine.
- **New terms (19):** all acceptable except fingerprint region (L8: „Fingerprint-Bereich“). Reichweiteparameter and
  Torsionsschwingung have no checked source but are transparent.
- **Titles:** all are short German noun phrases as §5a asks and contain no commercial wording I recognize.
  „Ein Pigment, ohne Berührung der Farbschicht bestimmt“ is the only stiff one (for OS, item 3).

## Verdict

The German is accurate and reads like spectroscopy written by a German chemist: signs, limits, selection rules and every
number path match the English, the term base is followed throughout, and the word-order trap appears only once (L7).
The real defects are small: an incomplete „legt … auf“ in three places (L1–L4), one relative clause that can be read
backward (L5), one limit stated as a value (L6) and the less usual term for the fingerprint region (L8). With these fixed
the chapter is ready; the rest is polish.

## For OS

1. „Fingerprint-Bereich“ (German usage, an English loan) or „Fingerabdruckbereich“ (translator's choice, rare): L8
   proposes the first; a term-base row either way.
2. "beehive panel": „Bienenstockbrett“ (translator) or „bemaltes Bienenstock-Stirnbrett“ (the Goethe-Institut writes of
   „bemalte Stirnbretter“ for the Slovene *panjske končnice*); one search, weak evidence.
3. Title of the 22.4 In-practice box: keep „Ein Pigment, ohne Berührung der Farbschicht bestimmt“ or shorten, for
   example „Pigmentbestimmung ohne Probe“.
4. Add N_o, N_u (Eq. 22.3) to the subscript table of stil_de.md §4a.

## English-source issues

- `book/compute/ch22/ch22_03.py:481–483` (s223-fig2-alt): "a straight line whose extended area is close to the
  dissociation energy"; the area under the extended line is meant.
- `book/src/ch22_04_practice.tex:35–36`: "sets the anti-Stokes line of a vibration against its Stokes line"; the relative
  strength is meant.
- The translator's two items (`checks/ch22/english_issues.md`) are confirmed.
