# Language and science flags: German Chapter 20 (Polyatomic molecules and computation)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
claude-opus-5-5, high effort, 2026-11-22. Role file: `translations/de/agents/checker_lang_de.md` (version 1).

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md`,
`translations/de/agents/translator_de.md` (including the v1.1/v1.2 book-wide rules), `translations/de/checks/lang_flags.md`
(pilot), `translations/de/checks/os_items_full.md`, CLAUDE.md rules 1–4. Compared paragraph by paragraph:
`book/src/ch20_opener.tex`, `ch20_01.tex` … `ch20_04.tex` with their `_practice` and `_solutions` files against the
same names in `translations/de/src/`; the figure strings `translations/de/strings/ch20_01.py` … `ch20_04.py` (against
the English texts in `book/compute/ch20/`); the printed text of `translations/de/de_ch20.pdf` (pdftotext). Translator's
notes judged: `translations/de/checks/ch20/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`.

Line numbers refer to the German files in `translations/de/src/`. Severity: **error** (wrong, or reads as wrong math or
physics), **should-fix** (a native editor would change it), **suggestion** (a clear improvement, editor's choice). Every
**Now** text below was checked by script to occur exactly once in the named file. Where a flag has two Now strings, apply
both.

## Mechanical results

- **Counts** (script over all 13 file pairs): every `\label`, `\ref`/`\eqref`, `\val` key and `\begin{…}` environment
  of the English is present in the German, the same number of times; `\item`, `\term` and `\includegraphics` counts
  agree. In 20.3 (text, practice, solutions) and 20.4 practice some `\val` keys move by one position because of German
  word order; correct.
- **Verbatim:** both Psi4 inputs (20.3, 20.4) are identical to the English character for character. The NumPy listing
  in 20.2 differs only in its two comments (`# C-Atome`, `# Bindungen`), as the translator's note 6 says; the code is
  unchanged. Acceptable.
- **Decimal comma:** no decimal point in German text or math outside `\val`, `\SI`, `\num`, labels, verbatim and the
  version number „Python 3.12“ (a version, correctly kept).
- **Collision script** (`collisions_de.py` on `de_ch20.pdf`): 11 candidates, all false hits (orbital labels „O 2s“,
  „H 1s“ in Table 20.1 and in the solution to `prc-ch20-har-count`; a stacked fraction „27,211 eV / 1 Eh“). Reading
  every sentence with math found no word-order collision; the separable verbs do not span displays.
- **Error in the build, not in the text (for the orchestrator, not the fixer):** values that the English script stores
  with a leading plus sign keep their decimal point in the German print. `de_ch20.pdf` shows „(+3.1)“, „(+1.74)“,
  „(+0.3)“, „(+0.04)“, „(+0.2)“, „(+0.1)“ in Table 20.5 (`tab-ch20-cor-geometry`) next to „(-4,45)“, and „+1.01°“,
  „+1.1 pm“, „+0.3 pm“, „+0.1 pm“, „+0.04°“, „+0.2 pm“ in the solutions to the 20.4 items `prc-ch20-cor-small` and
  `chl-ch20-cor-value`. Cause: `translations/de/tools/de_values.py`, line 23, `NUM = re.compile(r"^([\-−]?)…")`
  accepts a leading minus but not a plus, so `\opchemsetval{s204-g-hf-sto-3g-dr}{+3.1}` passes through unconverted
  (10 values in `build/compute/out/ch20_04.tex`; no other chapter's output has such values today). Fix: allow `+` in
  the sign group and rebuild Chapter 20. Severity: error (stil_de.md §1).
- **Register and form:** wir in running text, Sie in items and „Jetzt Sie“, no du; „…“ quotes; box names per §5
  („Häufiger Irrtum“, „Aus der Praxis“, „Mathe-Hinweis“, „Jetzt Sie“, „Ergebnis“). Book-wide rules from
  translator_de.md v1.1/v1.2 hold (no „herausheben“, no „überqueren“; „fällt heraus“ used).
- **Term base:** used as locked throughout (Hückel-Methode with „(HMO-Methode)“, Hückel-Regel, Delokalisierungsenergie,
  Säkulardeterminante, Lösungsformel für quadratische Gleichungen, Intervallhalbierung, selbstkonsistentes Feld (SCF),
  mittleres Feld, Slater-Orbitale (STO), Gauß-Orbitale (GTO), Split-Valence-Basissatz, Hartree-Fock-Limit,
  Koopmans-Theorem, Møller-Plesset-Störungstheorie, Coupled-Cluster-Methode, Theorieniveau, Austausch-Korrelations-
  Funktional, Skalierungsfaktor, Valenz- und Deformationsschwingung, Grundschwingung, Boden der Potentialmulde,
  Potentialtiefe, Hasenohren, s-p-Mischung, Skalarprodukt, gliedweise, quadratische Ergänzung). The five English glosses
  of `english_gloss_candidates.md` for Chapter 20 are all present, at most two per section. „Pass“ for a saddle point
  follows the German Chapter 11.
- **Subscripts (§4a):** E_korr throughout (Eq. 20.13, Table 20.4, solutions); E_xc kept with „(xc von engl.
  *exchange–correlation*)“ once. See OS item 1.
- **Free sources:** no phrase in this chapter needed a search; the borderline words (Lappen, Cusp, Frozen Core,
  Single-Point) are covered by the translator's notes and are current German quantum-chemistry usage.

## Flags

### L1
- **Where:** ch20_01_solutions.tex:86 (`chl-ch20-hyb-series` c)
- **Severity:** should-fix
- **Now:** ein Paar, das das Zentralatom allein hält, gewinnt
- **Proposed:** ein Paar, das nur vom Zentralatom gehalten wird, gewinnt
- **Reason:** „das das Zentralatom … hält“ first reads as "a pair that holds the central atom"; the English says the pair is held by the atom.

### L2
- **Where:** ch20_02.tex:109
- **Severity:** should-fix
- **Now:** Ausgerechnet ist diese Säkulardeterminante ein Polynom vom Grad $N$ in $E$, und die Gleichung heißt
- **Proposed:** Ausmultipliziert ist diese Säkulardeterminante ein Polynom vom Grad $N$ in $E$, und die Gleichung heißt
- **Reason:** „Ausgerechnet“ at the head of a sentence reads as "of all things"; the English "Expanded" names the operation.

### L3
- **Where:** ch20_02.tex:300
- **Severity:** suggestion
- **Now:** diesem Bild Bindungen, die sich drei $\pi$-Elektronenpaare auf sechs Glieder teilen.
- **Proposed:** diesem Bild sechs Bindungen, auf die sich drei $\pi$-Elektronenpaare verteilen.
- **Reason:** „Bindungen, die sich … auf sechs Glieder teilen“ makes the bonds share pairs among themselves as links; subject and object of „teilen“ are also ambiguous.

### L4
- **Where:** ch20_02.tex:448
- **Severity:** suggestion
- **Now:** ist der Wechsel der Bindungen eines langen Polyens zwischen kürzer und länger; in diesem Modell
- **Proposed:** ist der Wechsel kürzerer und längerer Bindungen in einem langen Polyen; in diesem Modell
- **Reason:** „Wechsel … zwischen kürzer und länger“ uses bare comparatives as nouns; the proposal is the usual German for bond alternation.

### L5
- **Where:** ch20_03.tex:39
- **Severity:** suggestion
- **Now:** Der Weg nach vorn besteht darin,
- **Proposed:** Der Ansatz besteht darin,
- **Reason:** „Der Weg nach vorn“ is a calque of "The way forward" („Ausweg“ is already used in line 13).

### L6
- **Where:** ch20_03.tex:96
- **Severity:** should-fix
- **Now:** Gl.~\ref{eq-ch19-lca-secular}, die das Hückel-Modell gleich null gesetzt hat.
- **Proposed:** Gl.~\ref{eq-ch19-lca-secular}; das Hückel-Modell hat sie gleich null gesetzt.
- **Reason:** The relative pronoun „die“ attaches to the nearest feminine noun, „Gl.“, so the print says the Hückel model set the equation to zero, not the overlap integrals.

### L7
- **Where:** ch20_03.tex:195–196
- **Severity:** should-fix
- **Now (1):** In einer Dimension zeigt das für Gauß-Funktionen bei 0 und bei
- **Proposed (1):** In einer Dimension zeigt sich das für Gauß-Funktionen bei 0 und bei
- **Now (2):** $d$ die quadratische Ergänzung in der Summe der beiden Exponenten,
- **Proposed (2):** $d$ durch quadratische Ergänzung in der Summe der beiden Exponenten,
- **Reason:** „zeigt das … die quadratische Ergänzung“ reads first as "this shows the completing of the square"; the English says completing the square shows it.

### L8
- **Where:** ch20_03_solutions.tex:22 (`prc-ch20-har-phosphoric` c)
- **Severity:** error
- **Now:** sie nicht weit unter 1 liegt, beseitigt jeder Schritt
- **Proposed:** ihr Betrag nicht weit unter 1 liegt, beseitigt jeder Schritt
- **Reason:** „sie“ is the slope, which is negative and so far below 1; the English "it is not much below 1" means its size.

### L9
- **Where:** ch20_03_solutions.tex:63–64 (`prc-ch20-har-psi4` a)
- **Severity:** should-fix
- **Now (1):** (a) Die letzte Zeile von \texttt{water\_hf.out}, die mit
- **Proposed (1):** (a) Von den Zeilen in \texttt{water\_hf.out}, die mit
- **Now (2):** \texttt{@RHF Final Energy} beginnt, nennt $\val{s203-p6-E-tz}\ E_\mathrm{h}$
- **Proposed (2):** \texttt{@RHF Final Energy} beginnen, nennt die letzte $\val{s203-p6-E-tz}\ E_\mathrm{h}$
- **Reason:** With the German comma the clause also reads as "the last line of the file, which begins with …"; in an optimization the line is printed once per step and is not the file's last line, which is what the English says.

### L10
- **Where:** ch20_04.tex:149
- **Severity:** suggestion
- **Now:** Ein Satz der Quantenmechanik zeigt,
- **Proposed:** Ein Theorem der Quantenmechanik zeigt,
- **Reason:** In this chapter „Satz“ means a set (Basissatz, Satz von Funktionen) dozens of times; „Theorem“ (as in Koopmans-Theorem) avoids the clash.

### L11
- **Where:** ch20_04.tex:162
- **Severity:** should-fix
- **Now:** Auf einer alten Workstation dauerte eine Energie von Methanol in einer
- **Proposed:** Auf einer alten Workstation dauerte die Berechnung einer Energie von Methanol in einer
- **Reason:** An energy does not "take" seconds in German; the calculation does.

### L12
- **Where:** ch20_04.tex:172
- **Severity:** should-fix
- **Now:** Dennoch macht das B3LYP nicht zur besseren Methode.
- **Proposed:** Das macht B3LYP dennoch nicht zur besseren Methode.
- **Reason:** „macht das B3LYP“ is first read as the noun phrase "the B3LYP", which leaves the sentence without an object.

### L13
- **Where:** ch20_04.tex:197 (caption of Table 20.5) and 223
- **Severity:** suggestion
- **Now (1):** Winkel zu weit, während korrelierte
- **Proposed (1):** Winkel zu groß, während korrelierte
- **Now (2):** zu weit. Keine Basis beseitigt diesen Fehler
- **Proposed (2):** zu groß. Keine Basis beseitigt diesen Fehler
- **Reason:** A German angle is „zu groß“, not „zu weit“ (calque of "too wide"); 20.1 already says „ein größerer Winkel“.

### L14
- **Where:** ch20_04.tex:360 (Math note on cost)
- **Severity:** should-fix
- **Now:** Ein größeres Molekül braucht mehr Basisfunktionen im Verhältnis zur Zahl seiner
- **Proposed:** Ein größeres Molekül braucht mehr Basisfunktionen, proportional zur Zahl seiner
- **Reason:** „mehr … im Verhältnis zur Zahl seiner Atome“ reads as "more functions per atom"; the English "in proportion to" means the count grows in step with the atoms.

### L15
- **Where:** ch20_04.tex:515 (caption of Table 20.7)
- **Severity:** should-fix
- **Now:** Die vorgerechnete Rechnung reproduziert die CCCBDB auf demselben Theorieniveau und kommt bis
- **Proposed:** Die Beispielrechnung reproduziert die Werte der CCCBDB auf demselben Theorieniveau und kommt bis
- **Reason:** „vorgerechnete Rechnung“ is a tautology, and a calculation reproduces values, not a database.

### L16
- **Where:** ch20_04.tex:572 (box „Wenn die Rechnung nicht läuft“)
- **Severity:** suggestion
- **Now:** er berät, und getippt wird selbst.
- **Proposed:** er berät, und die Eingaben tippt man selbst.
- **Reason:** An impersonal passive with „selbst“ is awkward and leaves open who types.

### L17
- **Where:** ch20_04_practice.tex:39 (`prc-ch20-cor-total` b)
- **Severity:** suggestion
- **Now:** einen Vergleich, der es könnte.}
- **Proposed:** einen Vergleich, der es stützen würde.}
- **Reason:** The ellipsis „der es könnte“ copies the English "that would"; German needs the verb.

## Counts

| Severity | Count |
| --- | --- |
| error | 1 (plus 1 build error in Mechanical results) |
| should-fix | 9 |
| suggestion | 7 |
| **total** | **17** (plus 1) |

## Translator's notes, new terms and titles

- **notes.md (10 items):** I agree with all ten. Note 1 (no explanation added to E_korr) is right: the subscript is
  now German and stands next to „Korrelationsenergie“; the conflict is in stil_de.md itself (OS item 1). Note 2 (E_xc
  explained once) follows §4a; xc should be added to the §4a list. Note 5: the German Windows and macOS menu names
  („Dateityp“, „Alle Dateien“, „In reinen Text umwandeln“) are the real ones, and `cd Documents` works on German systems.
  Note 9 („freies Paar, senkrecht“ in Figure 20.1) is an acceptable compromise; caption and long description say it
  in full.
- **terms_new.md (21 terms):** all acceptable as written (Basiswechsel, Rumpforbital, Lappen, Fixpunkt, Fock-Operator,
  Spitze (Cusp), korrelationskonsistent, Frozen-Core-Näherung, Single-Point-Energie, Laufzeit, Sprosse, Methodenangabe
  and the rest are current German usage). Candidates for the term base: Frozen-Core-Näherung, Single-Point-Energie,
  korrelationskonsistent, Fock-Operator.
- **titles.md (34 titles):** short German noun phrases, none literal or borrowed; standard terms („Hückel-Theorie und
  Aromatizität“, „Hartree-Fock-Methode und Basissätze“) as allowed. No change proposed.

## Verdict

The German carries the physics of Chapter 20 faithfully: signs, limits, inequalities and every number through `\val`
are right, the term base and §4a subscripts are used as locked, and the Psi4 inputs are untouched. The one real error
in the text is a pronoun that turns "its size is not much below 1" into a statement about a negative slope (L8); the
should-fix items are relative pronouns and pronoun-first clauses that attach to the wrong word (L1, L6, L7, L9, L12),
one meaning shift in the cost Math note (L14) and three stiff phrasings (L2, L11, L15). Separately, the build prints
decimal points in the ten plus-signed deviations of Table 20.5 and two solutions, a one-line fix in `de_values.py`;
after that and the should-fix items the chapter reads as native German.

## For OS

1. **corr in stil_de.md §4a:** the table turns E_corr into E_korr, but the list of kept English subscripts to explain
   still names „corr (Kap. 20, correlation)“. The translator added no explanation, which I think is right. Proposal:
   delete „corr“ from that list and add „xc (Kap. 20, exchange–correlation)“, which the chapter keeps and explains.
2. **„freies Paar“ in the Figure 20.1 labels** (term base: freies Elektronenpaar), shortened for column width (note 9).
   Accept as a figure-label abbreviation, or allow a wider figure?

## English-source issues

- `book/src/ch20_03.tex`, line 88: "the overlap integrals of Eqs.~\ref{eq-ch19-lca-secular}" uses the plural "Eqs."
  for a single label (reported by the translator too; harmless if the label marks a group of equations).
