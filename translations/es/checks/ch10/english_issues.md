# Suspected issues in the English source, Chapter 10 (estilo_es.md R43c)

Translator of Chapter 10, job es_tr10, 2026-11-24. Source: `book/src/ch10_*.tex` and `book/compute/ch10/*.py` at commit
0130b9a0. No error of science, sign or number found. The Spanish translates what the English says.

1. **Carried over from the pilot, still open** (`book/compute/ch10/ch10_04.py`, long description `s104-fig2-long`):
   "on the curve and about 9.1 times above the line". On a logarithmic axis the point is not 9.1 times "above" the
   line; its k is 9.1 times the line's k. The Spanish says the latter (pilot, unchanged in 2.1). Source wording?
2. **Source wording?** (`book/src/ch10_04.tex`, "Here the slope is −Ea/R, an energy that belongs to the rate of a
   reaction"): the apposition calls the slope an energy, but −Ea/R is a temperature (the English says so earlier,
   "Ea/R is a temperature, in kelvins"). The Spanish says "la pendiente es −Ea/R y da una energía, la de activación,
   que pertenece a la velocidad" (R43f). A 2.2 candidate: "…whose slope, −Ea/R, gives an energy that belongs to…".
3. **Minor, wording** (`book/src/ch10_03_solutions.tex`, prc-ch10-seq-acid (b)): "Pure water has τ = \val{s103-w-tau-us} µs,
   \val{s103-p3-fold} times longer" compares with the acid's τ without naming it; the Spanish names it ("veces el valor en el
   ácido"). No change needed in English unless the editor wants it.
