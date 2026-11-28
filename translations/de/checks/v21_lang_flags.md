# Language and science flags: German update for English 2.1

Checker: German science-and-language checker (fresh reviewer, Claude Opus 5.5, model ID claude-opus-5-5), 2026-11-24.
Read in full: `translations/de/agents/checker_lang_de.md`, `translations/de/spec/stil_de.md` (with §3a, §3c, §5),
`translations/de/agents/translator_de.md`, `translations/de/checks/lang_flags.md`, `translations/de/checks/os_comments_2026-11-23.md`
(P3, P4 and the English-source items), CLAUDE.md rules 1–4; `translations/de/spec/termbase_de_book.md` searched (header,
sections A, D, E, G; rows for level, upper/lower level, stoichiometric number, evaluated, Planck distribution, blackbody,
per unit area, the four new v2.1 rows). Compared: the English 2.1 diff against the German diff, and the changed German
passages in context in `translations/de/src/` ch03_01, ch10_04, ch10_04_practice, ch10_04_solutions, ch13_02, ch13_04,
ch17_02, ch17_03, ch25_01_practice, against `book/src/` (same names). No PDF; judged from the LaTeX source, every
sentence with math read for the word-order trap. No web searches were needed (all new terms are standard forms).

Scope: only the passages English 2.1 changed and their German counterparts.

Mechanical: counts were checked before this review (`\val`, `\label`, `\ref`, `\term`, environments match); in the
changed passages the new keys (s132-sb, s132-skin-C/K, s132-sb-body, s132-Troom, s132-sb-net, s134-em-kV/pm,
s173-zee-B/cm) are present and the dropped ones (s132-mn-*, s134-mn2-* outside the new sentence, s134-vis-*,
s134-em-ratio, s134-em-rel) are gone, as in the English; ch03_01.tex:236 changes no visible text.

Severity: **error** (wrong, or reads as wrong math or physics), **should-fix** (a native editor would change it),
**suggestion** (a clear improvement, editor's choice). Line numbers refer to `translations/de/src/`.

## Flags

### L1
- **Where:** ch17_03.tex:193–194 (normal Zeeman effect)
- **Severity:** should-fix
- **Now:** `zu jedem Wert von $\Delta m_l$ genau eine Energie gehört, und jede Linie spaltet sich in drei auf:`
- **Proposed:** `zu jedem Wert von $\Delta m_l$ genau eine Energie gehört und jede Linie sich in drei aufspaltet:`
- **Reason:** After the „sodass" clause, „, und jede Linie spaltet sich …" restarts a main clause, so the threefold splitting no longer reads as a consequence of the equal spacing, as the English "so … and" says; it is also the ", und" chain of P3.

## Suggestions

### L2
- **Where:** ch17_03.tex:196
- **Severity:** suggestion
- **Now:** `Er tritt nur auf, wo sich die Spins der`
- **Proposed:** `Er tritt nur auf, wenn sich die Spins der`
- **Reason:** English "where" states a condition here; German uses „wenn", „wo" is a calque of the place word.

### L3
- **Where:** ch17_02.tex:347 (Math note)
- **Severity:** suggestion
- **Now:** `so ändert sie sich mit dem Quadrat des Faktors, mit dem wir $n$`
- **Proposed:** `so wächst sie um das Quadrat des Faktors, mit dem wir $n$`
- **Reason:** English says "grows by"; „ändert sich mit" is vaguer, and „mit dem … mit dem" repeats.

### L4
- **Where:** ch13_04.tex:83
- **Severity:** suggestion
- **Now:** `ist kurz genug, dass Elektronenmikroskope einzelne Atome sichtbar`
- **Proposed:** `ist so kurz, dass Elektronenmikroskope einzelne Atome sichtbar`
- **Reason:** „genug, dass" is colloquial; written German says „so kurz, dass" (or „kurz genug, um …").

### L5
- **Where:** ch13_02.tex:361–362 (In practice: warm bodies)
- **Severity:** suggestion
- **Now:** `führt auch Wärme ab. Haut ist in einem angenehm temperierten Raum`
- **Proposed:** `führt auch Wärme ab. Die Haut ist in einem angenehm temperierten Raum`
- **Reason:** English generic "Skin is"; German puts the article here, as the same box does two sentences later („und die Haut ist").

### L6
- **Where:** ch13_02.tex:365
- **Severity:** suggestion
- **Now:** `die Wände mit \SI{\val{s132-Troom}}{\kelvin} strahlen`
- **Proposed:** `die \SI{\val{s132-Troom}}{\kelvin} warmen Wände strahlen`
- **Reason:** „Wände mit 293 K" is spoken German; „die 293 K warmen Wände" matches „… (306 K) warm" two lines above.

## Counts

| Severity | Count |
| --- | --- |
| error | 0 |
| should-fix | 1 |
| suggestion | 5 |
| **total** | **6** |

## Verdict

The update carries the English 2.1 changes over exactly: the sum over the gases B(g), the (T/K)^n form and its
derivative, the Stefan-Boltzmann law with its constant and the skin's net loss, the 300 kV electron wavelength, the
small-angle error, Δr with ≈, the n² math note, "at every angle", the normal and anomalous Zeeman effect, the shortened
term-symbol paragraph and "energy level" in Ü25.x all mean what the English means. There is no word-order collision, §3c
holds (formulas stand at their nouns: „der Stefan-Boltzmann-Konstante σ = …", „der Nettoverlust σ[…] beträgt",
„mit der z-Komponente +ħ, 0 oder −ħ"), the term base is used (Niveau, Energieniveau, stöchiometrischer Koeffizient,
empfohlen, Planck-Verteilung for the distribution itself, the four new terms), wir/Sie hold, and every number goes
through `\val`. After L1 the passages read as native German; the rest is polish.

## For OS

1. The four new term-base rows (Stefan-Boltzmann-Gesetz, Stefan-Boltzmann-Konstante, normaler/anomaler Zeeman-Effekt)
   are marked „neu v2.1", not „gesperrt"; they are the standard German forms and can be locked.
2. Ü25 (prc-ch25-bol-solvent) says „von einem tieferen in ein höheres Energieniveau"; the term-base row "upper / lower
   level → oberes / unteres Niveau, nicht: höheres" concerns "upper", while the English here has the comparative
   "higher", so no change is proposed.

## English-source issues

None found in the changed passages.
