# Notes for OS, Chapter 0 (translator, 2026-11-24)

Translator of Chapter 0 (Opus 5.5 high), English 2.1 (commit 0130b9a0). At most ten items; each with the choice
made and one line of reason.

1. **Half an acre in the opener (R59e against gate check 4).** R59e asks for the metric value of Franklin's "half
   an acre" at every occurrence, openers included, but the numbers check fails any `\val` key the English file does
   not have. The opener therefore prints the English script's value through a chapter macro, `\eschceroacre`
   (`macros/ch00.tex`, key `s03-fr-A`), so the opener's keys equal the English ones. Nothing is typed by hand. If the
   orchestrator prefers the plain `\val` in the opener, the gate's check 4 needs an allowance for R59e.
2. **"Decimal point" as "separador decimal".** The text says "the decimal point moves ten places" four times. The
   term base's "punto decimal" would sit next to decimal commas in the comma build; "separador decimal" is right in
   both builds.
3. **First uses in the book, named once here:** *joule (también julio)* and *watt (también vatio)* in 0.1 (R18, OS 9);
   *semivida (también tiempo de vida media)* in 0.2 (OS 13); *logaritmo natural (también logaritmo neperiano)* at
   its `\term` in 0.2; *rms* explained once in 0.2 (R45, "del inglés root mean square"). The term base lists
   half-life under 10.2, so the Chapter 10 translator should be told not to name *tiempo de vida media* again.
4. **Equivalents not named in Chapter 0.** Words whose term-base row has a "[once: yes]" equivalent but which
   Chapter 0 only uses, without defining them (`\term`), are not named here: matraz/balón, pistón/émbolo, placa
   calefactora/parrilla de calentamiento, ordenada en el origen/intercepto, solución/disolución, entorno/
   alrededores, ley de los gases ideales, constante de los gases ideales, intermedio/intermediario, solución
   amortiguadora/tampón. They belong at their definitions in later chapters (R11).
5. **SI unit names ampere and volt**, by analogy with OS 9 (joule, watt): the term base has no row for them.
   *amperio* and *voltio* are not named.
6. **"Relative standard uncertainty"** as *incertidumbre estándar relativa* (Latin America); Spain says
   *incertidumbre típica*. Not named (no term-base row).
7. **Everyday words:** banana → *plátano* (Mexico, Spain); cheeseburger → *hamburguesa con queso*; US food
   Calories kept as *Calorías* with a capital C, as the English distinguishes them from calories.
8. **Quotations translated, not kept in English:** Franklin's "not more than a tea spoonful", "perhaps half an
   acre", and the ibuprofen label's "virtually complete" appear in Spanish within “…”. *Nature* and the *U.S.
   Standard Atmosphere* (once, in the 0.3 caption) are tagged as English (`\en{}`).
9. **Speed is *velocidad*** (stone, molecules), as the term base does for the speed of light and the rms speed;
   "rate of change" is *velocidad de cambio*, so 0.2 has "la velocidad de cambio de $v_\mathrm{rms}$".
10. **"Ten times smaller" and "n times above"** are rephrased by R43d: "la décima parte del volumen inicial",
    "vale \val{} veces la cota inferior", "\val{} veces ese valor".
