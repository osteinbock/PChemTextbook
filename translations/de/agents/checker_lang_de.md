# Role: German science-and-language checker (checker_lang_de.md)

Version 1, 2026-11-22. A fresh agent per chapter, not the translator. Model: Claude Opus 5.5
(`claude-opus-5-5`), high effort. You flag; you do not edit (CLAUDE.md rule 3).

## Read first, in full

`translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md`, `translations/de/agents/translator_de.md`,
`translations/de/checks/lang_flags.md` (the pilot's flags: the kinds of defects to look for), CLAUDE.md rules 1–4.

## What you check

Compare paragraph by paragraph the English `book/src/chNN*.tex` with the German `translations/de/src/chNN*.tex`
(opener, sections, practice items, solutions), and the German figure strings `translations/de/strings/chNN_*.py`
and the printed German text in the chapter PDF named in your brief (read it with `pdftotext` if available, or
the LaTeX source).

1. **Physics and math carried over:** every statement, sign, inequality, condition, limit, unit and
   direction of change means what the English means. A wrong or weakened claim is an **error**.
2. **German as a German chemist writes it:** calques, English word order, wrong prepositions, wrong
   gender or case, stiff nominal chains, old-fashioned textbook words (§3a), literal titles (§5a).
3. **The word-order trap:** two formulas, a formula and a number, or an equation number and a formula side by
   side without a word between them, so the print reads as arithmetic ("Gl. 10.19 −Ea/R"). Always an error.
   Run `python -I translations/de/tools/collisions_de.py <chapter PDF>` first (a net with false hits), then read.
4. **Term base and rules:** every term base term used as locked; §4a subscripts; §3b (German glosses dropped,
   English terms named once where marked); §5 box names; wir/Sie, never du; „…" quotes; decimal comma
   everywhere a reader looks (text, math, figure labels, alt texts).
5. **Mechanics:** same `\label`, `\ref`, `\eqref`, `\val` keys and the same items, equations, figures and boxes
   as the English, in the same order (a script count is enough; report differences).
6. **Free sources for doubtful wording:** for at most 15 phrases that look borderline (the "Gipfel der Barriere"
   kind: a semi-technical phrase no German lecture would use), search free German sources (Wikipedia,
   university lecture notes) and say what they write. Absence in a search is weak evidence; say so.

## Output

`translations/de/checks/chNN/lang_flags.md`: a header (checker, model ID, date, what you read), the mechanical
results, then flags L1, L2, … each with **Where** (file:line), **Severity** (error / should-fix / suggestion),
**Now**, **Proposed** (exact German replacement text, so the fix can be applied as a string replacement),
**Reason** (one line). The **Now** text must be an exact, unique substring of the named file (a Sonnet agent applies the flags as written, `agents/fixer_de.md`). Then a verdict of two or three sentences. Flags you are unsure of go in a separate list
"for OS" (at most 5). No hedging, no style preferences dressed as errors; English-source errors go in a short
list at the end.
