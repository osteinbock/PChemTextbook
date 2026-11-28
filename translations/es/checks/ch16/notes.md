# Notes for OS, Chapter 16 (Spanish full run)

Translator es_tr16 (Claude Opus 5.5, `claude-opus-5-5`, high effort), 2026-11-24. Each item: what I chose and why.

1. **Named once here** (grep of `src/ch*.tex` found no earlier naming): *torque* (también momento de fuerza), 16.1;
   *condición de contorno cíclica* (también condición de contorno periódica), 16.1; *producto vectorial* (también
   producto cruz), 16.2; *coordenadas esféricas* (también coordenadas polares esféricas), 16.3. The English "the cross
   product, also called the vector product" became just *producto vectorial*, since the Spanish preferred term already
   is the "vector product"; the reading "a cross b" is *“a cruz b”*.
2. **Benzene's three bands** (strong, weaker, weakest) are *intensa*, *débil*, *más débil*. *Menos intensa* for
   "weaker" would read as "the least intense" in a list of three, which is the weakest band.
3. **Momentum** is *momento lineal* throughout this chapter, never bare *momento*, because *momento angular* and
   *momento de inercia* sit in the same sentences. "Momentum operator" stays *operador de momento* (term base).
4. **Sharp** is *bien definido*, as in Chapter 14; "spread" is *dispersión*.
5. **Circumference** is *la (longitud de la) circunferencia*, as in 13.1; "circle of latitude / line of longitude"
   are *paralelo* / *meridiano*; "patch" on the sphere is *porción*; "doughnut" is *rosquilla*; "collar" stays
   *collar*; "cloverleaf" is *trébol*.
6. **"Lowest absorption"** is *la absorción de menor energía* (not *más baja*, which could mean the weakest).
7. **Right-handed / left-handed axes**: *dextrógiro* / *levógiro* (16.2 and R16.1). Common in Spanish physics texts,
   but also the optical-activity words; *a derechas* would be the alternative. Native reviewer.
8. **In practice 16.3**: "places the line 1.1% too high" is *sitúa la línea en una frecuencia un … % más alta que la
   medida* (lesson: no "demasiado alta"); "matches to within …%" in the section opening is *coincide, con una
   diferencia de solo un … %*. The date is *En julio de 1970* (`s163-ip-month` = *julio*).
9. **Box names in running text**: "the Quick example" is *el ejemplo breve de esta sección*; "the In practice box" is
   *el recuadro “En la práctica”*; "the Math note" is *la nota de matemáticas*.
10. **TikZ figure 16.2 (cross product)**: the label *b sen θ* needed a third TIKZ row that the skeleton did not list
    (it saw no English word in `$b\sin\theta$`); the alt text and long description of that figure are typed in
    `ch16_02.tex`, as in the English, and are translated there.
