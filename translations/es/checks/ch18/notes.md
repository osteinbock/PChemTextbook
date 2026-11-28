# Notes for OS, Chapter 18 (translator, 2026-11-24)

Translator of Chapter 18 (Claude Opus 5.5, high effort), job es_tr18, from English 2.1 (`book/src` at 0130b9a0).
Choices where I was unsure, each with one line of reason.

1. **English synonyms that Spanish does not have.** "Variation principle (also called the variational principle)":
   both English names are *principio variacional* in Spanish, so the parenthesis and its `\index{...|see}` are
   dropped. The other three English synonyms became the term base's named-once equivalents: shielding "or
   screening" → *apantallamiento (también efecto pantalla)*; "also called the Aufbau principle after the German word
   for building up" → *principio de construcción progresiva, también llamado principio de Aufbau (en alemán,
   “construcción”)*; "also called LS coupling" → *también llamado acoplamiento LS*. Their English `\index` see-entries
   are left to the build's generated "véase" entries.
2. **"Core" (the 1s² core, the argon core, noble-gas core)** is *capa interna* (singular for 1s²) or *capas internas*
   (argon, the last noble gas). *Núcleo interno*, the first draft, collided with *núcleo* (nucleus) in the same
   sentences ("the core screens the nucleus"). Listed in terms_new.md.
3. **"Swap" (labels of two electrons)** is *permutar*, not *intercambiar*, so that *intercambio* stays reserved for
   the `\term` "exchange" defined later in 18.3.
4. **ψ_trial, E_trial** are ψ_p, E_p (estilo_es §6a, "by principle"); Chapter 18 is their first use in the book. Not
   explained, since *p* reads as *prueba* next to the term *función de prueba*.
5. **Interval rule.** The term base's preferred form is *regla del intervalo de Landé*, which adds Landé's name that
   the English does not have; I followed the term base and named *regla de intervalos* once. If OS prefers no added
   name, the term base row should change, not this chapter alone.
6. **Hund's pronunciation (R59a)**: "roughly 'hoont'" became *se pronuncia aproximadamente “junt”, con una jota
   suave*, the closest Spanish spelling of the German sound.
7. **ψ(1,2) in the source** is written `\psi(1,{}2)` (prints the same) because `tools/numbers_es.py` reads "1,2"
   as a typed decimal comma. Tool note: the check could exempt digit pairs inside parentheses in math.
8. **"Ground configuration"** is *configuración fundamental* throughout (opener, 18.3, 18.4, figure CSV), the usual
   short Spanish form.
9. **"Thousands of wavenumbers", "tens of wavenumbers"** are *miles de cm⁻¹*, *decenas de cm⁻¹*: Spanish
   spectroscopy does not use *número de onda* as a unit word.
10. **"Changes severalfold"** (18.4 In practice) is *cambia en un factor de varias unidades*; R43d has no row for it,
    and a native reviewer may prefer another idiom.
