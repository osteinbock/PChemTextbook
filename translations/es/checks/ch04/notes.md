# Notes for OS, Chapter 4

Translator of Chapter 4 (Claude Opus 5.5, `claude-opus-5-5`, high effort), 2026-11-24, from English 2.1 (commit
0130b9a0). Each item: my choice, one line of reason. Open term-base rows were used in their Preferred form.

1. **Book-specific subscripts (§6a):** sur → *ent* (entorno), hot/cold → *caliente*/*frío* (229 uses in this chapter,
   including the accented `\mathrm{frío}`), low → *baja* (*T*<sub>baja</sub>, defined in the same sentence as the
   English: "la temperatura más baja a la que se ha medido la capacidad calorífica"), cell → *celda*, w (water) →
   *agua*, and the one-off labels coffee, room, kitchen, freezer, ice, sea → *café*, *habitación*, *cocina*,
   *congelador*, *hielo*, *mar*. No added explanation: each reads as Spanish.
2. **W<sub>even</sub> → W<sub>igual</sub>** ("even split" = *reparto a partes iguales*, in text, figure label and CSV);
   not in §6a. German used W<sub>max</sub>.
3. **Equivalents named once (R11)**, rows whose term-base section is 4.x: *cambio espontáneo*, *segundo principio*,
   *foco térmico*, *rendimiento* (efficiency), *máquina frigorífica*, *coeficiente de rendimiento* (COP), *tercer
   principio*, *ley cúbica de Debye*. Note that *rendimiento* is thus named twice in 4.3 for two concepts (efficiency
   and COP), both as the term base asks; a reader may find that odd.
4. **Carnot's title page (figure 4.x plate):** the long description quotes Thurston's English page inside `\en{}`
   (as German did); the short alt text paraphrases the opening sentence in Spanish instead of quoting it, so that no
   untagged English reaches the alt attribute.
5. **"Kettle"** = *tetera* (understood everywhere; *hervidor* is Spain, *pava* Argentina); "scuba tank" avoided as
   "el aire para un equipo de buceo" (no regional word for the tank).
6. **Lists of decimal numbers** (4.4 example and practice) separated by semicolons, as Chapter 3 did, so the comma build
   cannot run them together.
7. **Btu and kilowatt-hora** kept as the English has them (4.3 challenge); no metric value is added, since the English
   gives the ratio itself through `\val`.
8. **"Arrow of change"** (chapter title) = *sentido del cambio*; see titles.md.
9. **TikZ figure 4.1 (arrangements):** the column heads "left"/"right" are *izq.*/*der.*: the full words overlapped in
   the small boxes. The engine label in figure 4.3a is set one size smaller to fit its circle.
