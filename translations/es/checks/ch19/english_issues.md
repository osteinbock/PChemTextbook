# English issues, Chapter 19 (source: book/src at commit 0130b9a0)

Translator of Chapter 19 (Claude Opus 5.5, high effort), job es_tr19, 2026-11-24. No source error found; the
Spanish translates what the English says. Wording notes for the English 2.2 candidate list (R43c, "source wording?"):

1. `ch19_03.tex` table note (line 217) and `ch19_03_practice.tex` line 34: "rounded to \SI{10}{kJ/mol}" and "rounds it
   to the nearest 10 kJ/mol". The first can be read as "rounded to the value 10 kJ/mol". The Spanish says "redondeados
   al múltiplo de 10 kJ/mol más cercano" in both places. Source wording?
2. `ch19_01.tex` lines 139–141: "two free atoms probably take up a little more enthalpy than the one molecule". The
   hedge "probably" sits on a claim the practice solution (prc-ch19-pai-thermal) then computes (5/2 against 7/2
   N_A k_B T). Kept as "probablemente" in Spanish; flagged only as a possible English 2.2 tightening.
3. `ch19_03.tex` line 239–240: "B2 holds its atoms X times as strongly" means the ratio of the dissociation energies
   (`tab-ch19-dia-order`). The Spanish states it plainly ("la energía de disociación del B2 es X veces la del F2"). Source
   wording?

Added by the Chapter 19 fixer (Claude Opus 5.5, high effort), job es_fix19, 2026-11-24, from the checker's
"Source wording?" list (`check_flags.md`):

4. `ch19_04.tex` lines 108-109 and 365: "the lower atom" for the atom whose orbital lies lower; the section defines B
   that way at line 41, but "lower atom" alone is loose. The Spanish says "el átomo cuyo orbital está más bajo" (E39,
   E42). Source wording?
5. `ch19_01.tex` lines 155-156: "with the elements in their reference states at zero" in an example set at 0 K can be
   read as "at zero kelvin"; "with zero enthalpy of formation for the elements in their reference states" would be
   plain. The Spanish says "tomando como cero la entalpía de los elementos en sus estados de referencia" (E2). Source
   wording?
6. Item 3 above (B2 "holds its atoms X times as strongly") was confirmed by the checker; the Spanish states the ratio.
