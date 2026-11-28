# Suspected problems in the English source of 10.4 and the Chapter 10 opener (ID-T1, 2026-11-26)

English 2.1.1 (tag v2.1.1, commit 8ae61457). None is fixed in the Indonesian (style_id R48); the Indonesian translates
the meaning the section supports. No wrong number or sign was found: every quantitative claim of 10.4, its practice
items and its solutions was checked against the values in `book/compute/out/ch10_04.tex` (ratios, percentages,
differences, the "four times" of the P10.x percent solution).

1. **Source wording?** `book/compute/ch10/ch10_04.py`, long description of Figure 10.6 (`s104-fig2-long`), last
   sentence: "about 9.1 times above the line". On a logarithmic axis "times above" mixes a vertical distance with a
   ratio of k values. The Indonesian says "with k about 9.1 times the value of k from the line" (as the Spanish and the
   glossary did). Already listed in `checks/questions_id.md` Part C.
2. **Source wording?** `book/src/ch10_04.tex` lines 444–446: "Near 600 K, the rate constant passes through a minimum
   and then rises again". The evaluated expression just quoted, k = A exp(+530 K/T), falls monotonically and has no
   minimum; 600 K is the upper end of its range. The sentence is presumably about the measured rate constant beyond
   that range, but a reader can take "the rate constant" as the expression. The Indonesian keeps the English
   reference ("tetapan laju"). A word such as "the measured rate constant" would remove the doubt.
3. **Source wording? (minor)** `book/src/ch10_opener.tex` lines 11–12: "the difference between the reaction enthalpy
   and internal energy of gases". "internal energy" stands for the reaction internal energy (Δ_rU), as Section 3.1
   and 10.4 use it. The Indonesian says *energi dalam reaksi* (reaction internal energy), which is what the section
   means.
