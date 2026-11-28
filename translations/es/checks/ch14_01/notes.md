# Notes for OS, Section 14.1 (Spanish pilot)

Translator es_tr14_01 (Claude Opus 5.5, `claude-opus-5-5`, high effort), 2026-11-23. Each item: what I chose and why,
in one or two lines.

1. **sen.** Every `\sin` stays `\sin` in the source (27 in the section, 47 in practice and solutions, as the English);
   the overlay prints "sen". In running words the function is *seno*/*coseno*; the figure label "sin θ" became
   "sen θ" and the alt texts say "sen θ", "sen kx" (R46, strings README).
2. **Unit circle: *círculo unitario*** (Latin American school usage) rather than Spain's *circunferencia unidad*;
   strictly, *circunferencia* is the curve and *círculo* the disk, so a native reviewer from Spain may object. Used
   the same way in text, caption, figure label and long description.
3. **Momentum: *momento*,** following the term base's "operador de momento". No term-base row exists for momentum
   itself (terms_new.md); *momento lineal* would be clearer once, but the first use is in Chapter 13, not here.
4. **Direction of travel: *sentido*, not *dirección*.** "Two waves that run in opposite directions" is *en sentidos
   opuestos*; "the complex solutions differ ... in having a direction" is *en que avanzan en un sentido
   determinado*; "no single direction" is *ningún sentido definido*. This is how Spanish physics separates the line
   from the way along it; a literal *dirección* would be read as the line only.
5. **Hamiltonian** named once with its term-base equivalent: "el hamiltoniano $\hat{H}$ (también operador
   hamiltoniano)". No English term named (R59b): *hamiltoniano* is transparent. Complex conjugate likewise: "el
   complejo conjugado (también conjugado complejo)". The modulus sentence already names "valor absoluto" in the English.
6. **"a few hundredths of an electronvolt times a square nanometer"** (end of Example 14.1) is written "unas pocas
   centésimas de $\mathrm{eV\,nm^2}$": a word-by-word *de electronvoltio por nanómetro cuadrado* would mean eV/nm²,
   the wrong unit (R43a). This adds one unit symbol (no number); the inline-math count differs from the English by it.
7. **Word-order collision avoided in the caption of Figure 14.2:** "con la energía del ejemplo 14.1, es decir,
   1.00 eV" (added *es decir*) so that the example number and the value do not meet (R41). In solutions I added
   *se tiene*, *da*, *se obtiene* in five places where the English joins two formulas with only a comma.
8. **"Note that" in running text** became *Conviene notar que* and *Hay que tener en cuenta que* (R37), to avoid the
   usted form *nótese* in nosotros text.
9. **Two titles changed in emphasis** (titles.md): "Numbers with two parts" became *Números con parte real e
   imaginaria* (the literal *Números con dos partes* reads oddly in Spanish), and "A particle with no forces on it"
   became the standard name *La partícula libre*.
10. **"recipe"** for the operator stays *receta*, as informal in Spanish as in English; *período* (with accent) is used
    throughout, one of the two RAE forms the term base leaves to the native reviewer.
