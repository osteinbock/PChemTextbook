# Thousands commas in computed values: hit list (book-level fixes, 2026-11-15)

Tool: `python -I tools/si_comma_check.py <tree>` (extended 2026-11-15). It reports two kinds of hit,
as `file:line key value`:

- **siunitx**: `\SI{\val{key}}`, `\num{\val{key}}` or `\qty{\val{key}}` where the stored value has a
  comma (siunitx reads it as a decimal point: 8,048 prints as 8.048). Fails the check (exit code 1).
- **plain math** (marked `(math)`): `\val{key}` in `$...$`, `\(...\)`, `\[...\]` or a display
  environment (equation, align, gather, multline and the others), outside `\text`/`\mbox` and outside
  siunitx arguments, where the stored value has a thousands comma. Before 2026-11-15 these printed
  "27, 000" in the PDF and split into two numbers in MathML. With the book-level remedy (`\val`
  prints such a value with an ordinary comma in math, in both editions) they print right, so they
  are listed for review and fail the check only with `--math`.

Runs on 2026-11-15, 14:15 ET.

## ROOT\book

| File:line | Key | Value | Kind |
| --- | --- | --- | --- |
| book\src\ch01_01_solutions.tex:38 | s11-e5-nmol | 2,073 | plain math |

0 siunitx hits, 1 plain-math hit.

## Part IV finals (work\ch2[1-4]\*\final, 14 sections: 21.1–21.3, 22.1–22.5, 23.1–23.3, 24.1–24.3)

0 siunitx hits, 0 plain-math hits in every final.

The Part IV writers already kept comma values out of math: they write `$\varepsilon={}$\val{key}`
or `\val{key}~$\mathrm{cm^{-1}}$` (32 such uses of comma-grouped keys in text, for example 22.1
lines 11, 162, 365; 23.1 lines 228, 325; 24.1 line 285). Those print right with or without the
remedy; once the remedy is in the book, writers may also put such values inside math.
