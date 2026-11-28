# English 2.2: candidate items (list started 2026-11-26)

Candidates only; nothing here is decided. Each item is checked against the source before 2.2 is planned. Sources: the
ChatGPT reviews of the Chinese and Indonesian pilots (`translations/zh/checks/review_pilot_gpt.md`,
`translations/id/checks/review_pilot_gpt.md`), relayed by the parent session after OS's "yes do that" (2026-11-26).

| # | Where | Item | Note |
| --- | --- | --- | --- |
| 1 | constants page (`book/compute/make_constants.py`) | "Relative uncertainty" is defined as the standard uncertainty divided by the constant; it should be divided by the magnitude (absolute value) of the constant (zh ZH-01, id) | OS's own wording ([024]); needs his OK. Also in the three known-issues drafts, since every reader sees the constants page |
| 2 | 10.4 text and solutions | 1/(286.0 K) and [T/(300 K)]^n: group the numerical temperature quantity in the denominator so it cannot be read as (1/286.0) K (zh ZH-02, id) | notation |
| 3 | P10.25(b) solution (`book/compute/ch10/ch10_04.py`, about lines 439–459) | prints 9.07; the problem's inputs give 9.084e-15, so 9.08; rounded intermediates in the script (zh ZH-04, id) | recomputed by the parent session |
| 4 | 10.4 practice (`ch10_04_practice.tex:70`, `s104-p1-agree`) | "agree within 1.2" (percent) overstates: the value is 1.246, so "about 1.2" (zh ZH-17, id) | wording |
| 5 | `ch10_04.tex` about lines 118–119 | the slope/energy apposition reads as if the slope were the energy | wording |
| 6 | 10.4, NO + O2 | the apparent minimum in the rate constant: say that "measurements over a wider range" would show it, as the review suggests | wording |
| 7 | all PDFs | the XMP title split at the comma (fixed in the build on 2026-11-26: double braces in `book/book_print.tex` and the wrapper generators) | done: in the 2.1.1 PDFs since the hidden-fix rebuild (2026-11-27) |
| 8 | all PDFs with a decimal point (English, Spanish point edition) | MathML tags split every decimal at the point (16,188 in English 2.1.1, 16,186 in Spanish 2.1.1; 0 whole); luamml 0.9.3 treats "." as an operator | the Chinese pilot's `translations/zh/zh_mathml_decimal.lua` (no Chinese in it) fixes it; checker `translations/zh/tools/mathml_decimals_zh.py`; done: in the 2.1.1 PDFs since the hidden-fix rebuild (2026-11-27) |
| 9 | `ch10_04.tex` about line 194 (`s104-w-lnu`) | "can together shift ln(k2/k1) by about 9% of its value": the 9% is the linear sum of the two uncertainties (a bound, not a typical value), so "by up to about 9%" | from a Perplexity read of the Chinese pilot, relayed by the parent session 2026-11-26 |
