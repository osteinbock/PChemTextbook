# Suspected issues in the English source, Chapter 27 (estilo_es.md R43c)

Translator of Chapter 27, job es_tr27, 2026-11-24. Source: `book/src/ch27_*.tex` and `book/compute/ch27/*.py` at commit
0130b9a0. No error of science, sign or number found. The Spanish translates what the English says.

1. **Source wording?** (`book/src/ch27_01.tex`, example 27.x, "each of methane's four hydrogen atoms can be met with
   the hydrogen of OH in any of three positions"): "met with" leaves the subject implicit (the OH radical attacks each
   H atom of methane, with its own H in one of three positions). The Spanish says *cada uno de los cuatro átomos de
   hidrógeno del metano puede ser atacado con el hidrógeno del OH en cualquiera de tres posiciones*. A 2.2 candidate:
   "each of methane's four hydrogen atoms can be attacked with the hydrogen of OH in any of three positions".
2. **Minor, wording** (`book/src/ch27_02.tex`, "exp(−Δ‡G°/(RT)) falls by the ratio of the two standard
   concentrations"; `ch27_02_solutions.tex`, "falls 1000-fold"): "falls by the ratio" means "is divided by the
   ratio"; the Spanish writes *disminuye en un factor igual al cociente* (R43d). No change needed in English.

## Added by the fixer (es_fix27, 2026-11-24), from the checker's "Source wording?" list

3. **Source wording?** (`book/src/ch27_01.tex:393–394`; checker, agreeing with item 1): the agent is implicit and "met
   with the hydrogen" invites the misreading the Spanish had (checker E2, now fixed to *atacado por el OH, con el
   hidrógeno de este en …*). Checker's 2.2 candidate: "OH can attack each of methane's four hydrogen atoms with its own
   hydrogen in any of three positions about the C–H–O line".
4. **Source wording?** (`book/src/ch27_02.tex:25`, "Tunneling can exceed this limit"): tunneling lets the isotope effect
   exceed the limit; the subject is the process, not the ratio. Candidate: "With tunneling, the ratio can exceed this
   limit".
5. **Source wording?** (`book/src/ch27_01.tex:222`, "an energy divided by an energy times a time"): the grouping (energy
   × time) is left to the reader (checker E21, Spanish now names the product). Candidate: "an energy divided by the
   product of an energy and a time".