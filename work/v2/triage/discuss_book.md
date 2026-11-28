# Discuss items: whole book

Recommendation first in each list. Every item can be answered in one line.

### OS [016] (with OS [017]) — box-title separator, all titled boxes

Print sets "In practice", "A look back", "Example 10.2" and "Derivation 10.1" followed by an en space and the title
(`opchem-print.sty:426–436`). The HTML already prints "In practice: …" and "A look back: …", but "Example 10.2 …"
without a colon (`book_html.tex:62–63`, `opchemhtml.sty.ltxml:70–79`), so the two editions differ today. There are
201 titled boxes: 102 examples, 44 derivations, 47 In practice and 8 A look back. Which convention?

1. **A colon after the label in all four box types, in both editions** (recommended): "In practice: Warm bodies glow
   in the infrared", "Example 10.2: …", "Derivation 10.1: …". Join the label and the first word of the title with a
   no-break space so a label or colon never ends a line alone (OS [017]). It is one rule for every box, and it
   matches what the HTML does for two of the types. The change is two macros plus `formatting.md` §5 ("title printed
   as 'In practice' plus the title" becomes "… a colon and the title") and a CHANGELOG row. Render check: the longest
   titles in the narrowest boxes.
2. **A colon only for the unnumbered boxes** (In practice, A look back), where the label runs straight into the
   title. Numbered boxes keep the number as the separator, as in most textbooks. This is also defensible, but it is
   two conventions instead of one.
3. **No punctuation, typographic separation instead**: the label in garnet bold and the title in regular weight.
   It has no stranding risk, but it differs from the HTML and is a smaller visual change than OS asked for.

### OS [069] — ν and v look alike (Eq. 13.1 and elsewhere)

In TeX Gyre Termes Math the Greek ν is a v-like glyph. Eq. 13.1 reads v = λ/T = λν (`ch13_01.tex:110–112`), and
frequency ν and an italic v (speed, rate or vibrational quantum number) meet in ten section files (`book.md`, pass
7). The other textbooks keep both symbols (ν for frequency, v for speed and the vibrational quantum number, as in
`notation.md` §§4–6) and rely on a typeface whose ν is clearly Greek. How should the book handle it?

1. **Take only the ν glyph from a second OpenType math font whose ν has the Greek curl** (recommended). Use
   unicode-math's `range=` option in `opchem-print.sty` and the same font for MathML in `opchem.css`. Show OS a
   rendered sample of Eq. 13.1 and one spectroscopy page with two or three candidate fonts before adopting one. The
   six matplotlib figures with a v-like ν (`work/part4_queue_2026-11-15.md`) get the fallback already tested there.
   There are no symbol changes and no edits to the chapters.
2. **Change the symbol where the two meet**, e.g. write the wave speed of Eq. 13.1 as c for light and spell out
   "wave speed" elsewhere. This needs a `notation.md` change and leaves the look-alike glyph everywhere else.
3. **Keep everything as is.** It follows the other textbooks' symbols, but OS's confusion as a reader is evidence
   that students will stumble too.

### OS [103] — commas after introductory expressions

`style_guide.md` §7 has no rule on commas after introductory phrases, and `voice_textbook.md` welcomes short
openers ("At high pressure, …"). In v1, 249 sentences open with a phrase that ends in inline math and run on
without a comma ("For $l=0$ the …", "At $J=1$ the …"; column B in `book.md`). What rule should `style_guide.md` §7
gain?

1. **"Put a comma after an introductory phrase or clause of four or more words, and after any introductory phrase
   that ends in a symbol, a number or an equation"** (recommended). The second half removes the ambiguous cases,
   where a symbol is followed by "the …". The first half matches common US usage. Apply it in the serial-comma pass
   (pass 1) and check it in the second pass.
2. **Only the second half** (phrases ending in math or a number). This is a smaller change with fewer edits, but it
   leaves "In the limit of high temperature the …" to taste.
3. **A comma after every introductory phrase.** Mechanical, but it adds commas after two-word openers ("At first,
   …"), which reads stiffly.

### OS [147] with PC-031 — digits in running text, 298.15 K, and guard digits in the scripts

OS finds six-figure numbers in the main text disruptive and asks whether 298.15 K might often read better as room
temperature. In v1 the section prose prints 98 numbers with six or more significant figures and 502 with five or
more (ch06 67, ch07 38, ch03 36, ch05 35, ch26 34); "298.15" appears 178 times in prose. `formatting.md` §7 already
says to write 298.15 K "only where the exact standard temperature is meant". Separately, PC-031 documents about 155
results in 25 chapters where a script rounds an intermediate before the last step. Example: `ch05_03.py:279–284`
adds two terms after rounding each (printed 32.1); PC-031 reports 32.2 from the unrounded terms. The two questions meet in one rule for
`formatting.md` §7. Which?

1. **Recommended rule, in three sentences:**
   (a) Scripts carry full precision to every printed result and round once, at display.
   (b) Running prose gives a value to the figures its point needs, usually two or three. Full precision stays in
   tables, the Data cards, the Method lines of worked examples and the solutions, where a reader reproduces the
   arithmetic and the intermediates carry one guard digit.
   (c) 298.15 K appears in prose only where the standard temperature itself matters; elsewhere "room temperature
   (298 K)" or "25 °C".
   The chapter editors apply it with the compute scripts: short display keys for prose, and corrected rounding at
   the PC-031 sites. Printed results change only in their last digit. Each change is listed in the reply letter.
2. **Fix only PC-031** (guard digits) and leave the prose precision as is. This corrects the last-digit
   inconsistencies, but the long numbers OS finds hard to read stay.
3. **Fix only the prose precision** (OS [147]). It reads better, but the printed finals still disagree with their
   own inputs at the PC-031 sites.

### OS [153] — originality check of the problems and challenges

What v1 did: CLAUDE.md rule 4 and every writer brief forbid copying wording, problems or figure designs
(`agents/writer.md:49`). The style checker screened phrasing that "reads like a known textbook passage"
(`agents/checker_style.md:16–19`). Every number comes from the registry's real data through a script, so a problem
copied with its textbook numbers is ruled out. What v1 did not do: compare the 922 prompts with the commercial
problem sets, which are not available to the agents. Which check should v2 run?

1. **A sampled, measured check first** (recommended). Draw 60 prompts at random (both semesters, practice and
   challenges). An agent searches the web for each prompt's distinctive phrasing and setup and records any close
   match. With no hit, report the result in the preface or paper as measured. With a hit, rewrite it and extend the
   screen to the whole chapter. Cost is about one agent hour.
2. **A full screen of all 922 prompts.** One agent flags prompts that resemble a well-known textbook problem from
   its own knowledge, then web-searches the flagged ones. It is complete, but it relies partly on model memory and
   costs about three agent hours.
3. **No further check.** Rely on the rules and the registry-numbers argument above; the answer to OS stays
   "probably clean, not measured".
