# Suspected issues in the English source, Chapter 11 (estilo_es.md R43c)

Translator of Chapter 11, job es_tr11, 2026-11-24. Source: `book/src/ch11_*.tex` and `book/compute/ch11/*.py` at commit
0130b9a0. No error of science, sign or number found. The Spanish translates what the English says.

1. **Source wording?** (`book/src/ch11_01.tex`, section title, key idea and about a dozen sentences; `ch11_01_practice.tex`,
   `ch11_01_solutions.tex`): "energetic collisions" means collisions whose energy along the line of centers exceeds the
   threshold, as the text defines. The pilot's external reading flagged the same phrase in 25.1 as ambiguous (energetic
   = vigorous). The Spanish writes *colisiones con energía suficiente* throughout (R43g). A 2.2 candidate: "collisions
   above the threshold" in the title and key idea.
2. **Minor, wording** (`book/src/ch11_01.tex`, "the fraction ... is a different quantity, larger and of a different
   form" and "the pre-exponential factor is how often the molecules meet"): fine as English; noted only because "meet"
   in the gas sections and the defined term "encounter" in the liquid section are one word in Spanish (*encuentro*);
   the Spanish keeps them apart (notes item 5). No change needed in English.

Added by the Chapter 11 fixer (2026-11-24), from the checker's "source wording?" list (`check_flags.md`); the Spanish
already says the clearer thing in each case.

3. **Source wording?** (`book/compute/ch11/ch11_02.py:520`, s112-fig3-long): "The simulation used 10 and 25." names
   neither the quantities nor the units ($k_\mathrm{cat}[\mathrm{E}]_0$ in µmol L⁻¹ s⁻¹ and $K_\mathrm{M}$ in
   mmol L⁻¹); a screen-reader user cannot tell what the numbers are. The Spanish follows the English for now.
4. **Source wording?** (`book/src/ch11_01.tex:213-215`): "moves that of F + CH4 from about a half to 0.29": "that of" can
   be read as "the order of magnitude of F + CH4"; "the steric factor of F + CH4" is clearer. The Spanish (E3) now says
   *el factor estérico de F + CH4*.
