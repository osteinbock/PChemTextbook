# Suspected issues in the English source, Chapter 0 (estilo_es.md R43c)

Translator of Chapter 0 (Opus 5.5 high), 2026-11-24, English 2.1 (commit 0130b9a0). No error of science, sign or
number found in `book/src/ch00_*.tex` or in the figure texts of `book/compute/ch00/ch00_0{1,2,3}.py`.

1. **Source wording? (not an error)** `book/src/ch00_02.tex`, line 99: "The fourth is the second with $x$ replaced by
   1". The fourth rule, ln(1/x) = −ln x, is the second, ln(x/y) = ln x − ln y, with x replaced by 1 **and y by x**;
   as written, the second rule with only x → 1 gives ln(1/y) = −ln y, which is the fourth rule in another letter. A
   reader sees what is meant. The Spanish translates the English as it stands ("con $x$ sustituido por 1"). Candidate
   for English 2.2: "with $x$ replaced by 1 and $y$ by $x$".
