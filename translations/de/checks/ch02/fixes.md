# Fixes, Chapter 2 (translator, after `lang_flags.md`)

Translator Chapter 2 (Claude Opus 5.5, `claude-opus-5-5`, high effort), 2026-11-22.

## Applied

- Errors L1–L2 and should-fix L3–L25: all applied as proposed. For L6 I also changed one more signed "Betrag" in 2.4
  („ändert sich um denselben Betrag“ → „um ebenso viel“). The remaining „Betrag“ uses are magnitudes (infinitesimal
  amounts, „dem Betrag nach“), so they stay.
- Suggestions L26–L56: all applied as proposed.
- L57: the first half is applied as proposed („bezüglich einer von ihnen“). The second half is modified: „pro Einheit
  Druckanstieg“ → „pro Druckeinheit“ (term base F pattern „pro Volumeneinheit“), not „pro Einheit des Druckanstiegs“.
- Provisional OS choices (os_items_full.md 13–16):
  - „überqueren“ is gone everywhere (L3, L9).
  - „Glaskolben“/„Gefäß“ for flask is kept.
  - The 2.5 title is kept.
  - „verschenkt“ is kept; the checker accepts it.
  - No „Geschwindigkeit“ is left for a change per kelvin or per bar.
- Book-wide semicolon rule for lists of decimal numbers, applied at four places:
  - Ü/V 2.2 steps (practice and solution).
  - V 2.3 (five terms; three terms in the Math-skill solution).
  - The caption of Figure 2.x adiabat (L; bar; K).
  - Appositions such as „bei 298 K, 37,1 J K⁻¹ mol⁻¹, ergibt“ are not lists and keep the comma.

## Figures (after the flags)

- `strings/ch02_01.py` to `ch02_05.py` are filled, with three word values: unter/über, „vier“ and „fünf“.
- Every preview checked. One fix: the label „verschenkte Arbeit“ (2.2) was broken onto two lines, because it ran
  into the right frame.

## Rejected

None.
