# Chapter 25: notes for OS (translator es_tr25, 2026-11-24)

From English 2.1 (commit 0130b9a0). Section 25.1 starts from the pilot files and takes in the pilot fixes, the
external reading (`review_pilot_gpt.md`, its eight 25.1 items) and the 2.1 role-file lessons; the opener, left English
in the pilot, is now Spanish.

1. **Equipartition: two term-base rows disagree.** Row 13.02 makes *equipartición de la energía* the term and names
   *teorema de equipartición* once (Section 13.2 does so), which puts *teorema de equipartición* off limits as a plain
   word (role-file lesson); row 25.04 makes *teorema de equipartición* the preferred form for "equipartition theorem".
   I followed 13.02: 25.4 writes *la equipartición de la energía* (index entry *equipartición de la energía*, as the
   English `\index`) and "La equipartición no se aplica aquí" for "The theorem does not apply here". The term-base
   owner may want to retire one row.
2. **Named once** (grep of `translations/es/src` first; none named earlier): *distribución de Boltzmann (también ley
   de distribución de Boltzmann)* 25.1, *longitud de onda térmica (también longitud de onda térmica de De Broglie)*
   25.3, *energía media (también energía promedio)* 25.4. Section 18.2 and 18.4 already use *energía promedio* as a plain
   word (not my files; flagged for the Chapter 18 checker). "(o temperatura vibracional)" and "a menudo llamada
   temperatura rotacional" translate the English's own words.
3. **25.1 against the external reading:** *corresponden a una configuración* (not *realizan*), *la población de un
   estado … es proporcional a* (not *contiene moléculas en proporción a*), *colisiones con energía suficiente* (not
   *energéticas*), *el número de microestados del entorno se divide por el factor e* (not *cuesta el factor*), *el
   cociente de las poblaciones se acerca al …*, *la población de ninguno de sus cuatro niveles más bajos*, poblaciones
   that are *números enteros* (not *moléculas enteras*), *cuán deprisa crece su recuento* (not *rapidez*); 2.1's
   "two levels" in prc-ch25-bol-solvent.
4. **Speed against velocity** (25.3 challenge on Maxwell-Boltzmann): as Section 1.2 of the Spanish edition, speed is
   *velocidad* and a velocity is a *vector velocidad* with *módulo v*; *rapidez* is avoided (role-file lesson).
5. **Subscripts** (§6a): q_ortho, x_ortho → *q*<sub>orto</sub>, *x*<sub>orto</sub>; "J even/odd" under a sum →
   *J par/impar*; ΔS_sur, W_sur → ent; N_upper/N_lower → N_sup/N_inf. C_V,m(trans/rot/vib/el) kept (read as Spanish).
6. **A typed 2.9 in a solution** (prc-ch25-ene-half, "At x = 2.9"): `\num{2.9}` fails gate check 4, because
   `numbers_es.py` exempts the English "x=2.9" as a version string but counts the Spanish `\num{2.9}`. I wrote
   `$x=2.9$` as the English does; the comma build will print a point there. Tool fix suggested (exempt `x=\num{…}` too).
7. **Table 25.3**, Θ_R of NH₃ and CH₄: English "none" → *no aplica* (a symmetric or asymmetric top has no single Θ_R).
8. **Photo of the hydrogen sphere** (alt text and long description): the English quotes the red sign
   ("Liquefied hydrogen, flammable gas"); the Spanish says the sign announces, in English, liquefied hydrogen and
   flammable gas, so that no untagged English sentence enters an alt attribute.
9. **Figure fixes:** the y label of Figure 25.10 (hydrogen heat capacity) is set on two lines and the "hidrógeno
   normal" legend moved (dx −15, dy −0.12) so that neither leaves the plot; the alt text of Figure 25.2 was shortened
   from the pilot's 172 characters to 156 (the runner now stops above 160).
10. **Laboratory and everyday words:** bend = *flexión* (no term-base row; *estiramiento* is the stretch row),
    spin weight = *peso de espín*, normal hydrogen = *hidrógeno normal*, "boil off" = *evaporar*, a cryostat =
    *criostato*, the NBS is kept in English in `\en{National Bureau of Standards}` (R59d).
