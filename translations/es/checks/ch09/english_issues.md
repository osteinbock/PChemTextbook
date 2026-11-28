# Suspected errors or ambiguities in the English source, Chapter 9 (translator es_tr09, 2026-11-24)

English 2.1, commit 0130b9a0. None found that changes the physics or a number. Every sentence was translated as the
English says it.

One wording note (R43c, "source wording?", for the English 2.2 candidate list; nothing changed in Spanish):

1. `book/src/ch09_02.tex`, line 405: "a Gibbs energy falls with temperature at a rate equal to the entropy". "Rate"
   here is a slope per kelvin, not a rate in time; the Spanish says "la disminución por kelvin es igual a la entropía"
   so that no word for a time rate (*velocidad*) appears. The English is correct; "falls ... by an amount per kelvin
   equal to the entropy" would remove the time sense.

Added by the Chapter 9 fixer (es_fix09, 2026-11-24), from the checker's "Source wording?" item 1 (orchestrator
decision 4):

2. `book/compute/ch09/ch09_03.py`, lines 414 and 422–423 (s93-fig-alt, s93-fig-long): "near the potassium ion level",
   "above the potassium ion level", "below the sodium ion level". In a physiology figure "potassium level" also reads
   as the potassium concentration; "near the potassium equilibrium potential" (as the caption and the preceding
   sentence of the long description say) is unambiguous. The Spanish follows the English meaning: *cerca de la barra
   del potasio* in the alt text, *potencial de equilibrio del ion potasio / sodio* in the long description (E23–E25).
