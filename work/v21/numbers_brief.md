# Brief: decluttering the 20 most number-heavy sentences (English 2.1, prompt version 1, 2026-11-24)

Role: editor (`agents/editor.md` sets your rights: you edit; checkers only flag). Model: Claude Opus 5.5, high effort.
You edit `book/src/` directly; the orchestrator rebuilds afterward. Commit nothing.

## Why

OS read the 2.1 PDF and found main-text sentences so loaded with numbers that a reader loses the flow (p. 180,
Section 9.3, "Because the circuit closes …" and the next paragraph). His rule (OS, 2026-11-24): **ask what each number
is for. Not every simple calculation has to be shown. When the equation is displayed just above or cited, report the
result.** Keep the numbers that carry the message (the inputs a reader needs to picture the case, the result, a
comparison that makes the point); drop arithmetic the reader can do with the equation in front of them. Keep the
elementary-math explanations (log rules, unit cancellation): students need them; they just should not share a sentence with five numbers. A late edit, so keep it small.

OS approved this rewrite of the p. 180 passage as the model (book/src/ch09_03.tex:219–237):

> In water open to air, p_O₂/p° = 0.2095. At pH 7 and 25 °C, the equation gives E(O₂/H₂O) = 0.805 V, well below
> E° = 1.229 V; almost all of the drop comes from the pH term. The iron couple needs an activity for its ions, because
> water in contact with fresh iron at first holds almost none of them; we choose a low value, a(Fe²⁺) = 10⁻⁶. For
> Fe²⁺ + 2 e⁻ → Fe, Q = 1/a(Fe²⁺), and the Nernst equation gives E(Fe²⁺/Fe) = −0.62 V. The driving potential of
> rusting is the difference, 1.42 V, worth 274 kJ per mole of iron dissolved.

(Write it in LaTeX with the existing `\val{}` keys; "25 °C" must come from a key or from wording that needs no
number, e.g. "at room temperature" if 298.15 K is the book's standard; check how the section states it. A claim such
as "almost all of the drop comes from the pH term" must follow from the computed values.) Not wanted (OS rejected
it): converting intermediate values into the unit of the result and rounding them.

## The 20 sentences

From `work/v21/number_load.md` (rank, file:line in the current `book/src/`, count of numbers). The ranking parser is
crude: some rows join a sentence with the text after a display (ranks 12, 20 and others); read the actual passage.

1 ch09_03.tex:219 (13) · 2 ch08_03.tex:269 (12) · 3 ch12_02.tex:342 (12) · 4 ch08_02.tex:175 (9) ·
5 ch11_03.tex:281 (8) · 6 ch04_02.tex:251 (7) · 7 ch08_03.tex:486 (8) · 8 ch24_03.tex:364 (7) ·
9 ch04_02.tex:435 (7) · 10 ch09_02.tex:283 (7) · 11 ch24_02.tex:322 (9) · 12 ch05_02.tex:255 (9) ·
13 ch10_04.tex:433 (8) · 14 ch07_02.tex:380 (8) · 15 ch00_01.tex:302 (6) · 16 ch25_01.tex:37 (9) ·
17 ch04_02.tex:158 (8) · 18 ch03_02.tex:374 (6) · 19 ch20_04.tex:354 (7) · 20 ch19_04.tex:375 (7)

For each, decide first what the numbers are for. Where the arithmetic itself is the teaching point (for example
Chapter 0 showing how units cancel in RT, or the first Euler step in 11.3, or the dice probabilities in 25.1), you may
keep it, lighten it or leave it; say so with a reason. Edit the surrounding sentences of the same paragraph only as
far as the flow needs.

## Hard rules

- CLAUDE.md, in full, and the rule files it names, in full: `spec/voice_textbook.md`, `spec/style_guide.md`,
  `spec/formatting.md`, `spec/notation.md`. US English.
- **Never type a number.** Every number that remains is a `\val{}` (or `\SI{\val{}}`) already in the source. If a
  sentence needs a value that no key holds, add the key to the section's compute script in `book/compute/chNN/`,
  run it (`python -I book/compute/chNN/<script>.py`), and check the output in `book/compute/out/`. Do not change any
  existing value or its rounding. Keys that are no longer used stay in the scripts.
- Small integers that are part of the language or the chemistry (two moles, pH 7 when `\val`-free in the source
  already, "one" significant figure) follow the source's existing practice.
- Worked examples (`example`), data cards, derivations, math notes, quick checks, practice items and solutions stay
  untouched. Do not touch labels, equation numbers, figure files or the German translation.
- No new hedges, no new content. Shorter or equal length only: the book is 649 pages and must not grow.
- Do not break a `\ref` target: if you remove a sentence that is the only place a value or claim is cited from
  elsewhere (search `book/src` for the keys you drop and for references into the paragraph), keep it.

## Output

1. The edits in `book/src/` (and in a compute script only if needed).
2. `work/v21/changelog/numbers.md`: a header as in `work/v21/changelog/ch10.md`, then one row per change:
   `| file:line (v2.0) | change (old → new, short) | reason |`. Line numbers are those of tag v2.0
   (`git show v2.0:book/src/<file>`); the regression tool traces each removed `\val` by file and line, so every
   removed key must fall in a row's line span. Rows for sentences you left unchanged: "kept", with the reason.
3. A final report (at most 25 lines): per rank, changed or kept, the count of numbers before → after, and the four
   pairs you think best show the change (file:line), for OS.
