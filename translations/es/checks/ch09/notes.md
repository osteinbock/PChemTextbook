# Notes for OS, Chapter 9 (translator es_tr09, 2026-11-24)

At most 10 items where the translator was unsure or chose a freer rendering; each with the choice and one line of
reason. English 2.1, commit 0130b9a0.

1. **Cell, *celda* and *pila*.** Following term base 0.3 (OS 21): *celda* for the electrochemical, galvanic,
   electrolytic, fuel and concentration cell; *pila* for the commercial single cells (*pila primaria*, *pila
   recargable*, *pila de ion litio*, *pila de botón*, *pila alcalina AA*) and for the named historical *pila de
   Daniell*; *batería* for a battery. The approved equivalents are named once at the `\term` (or, for the Daniell,
   lead-acid and lithium-ion cells, which carry no `\term`, at their first use): *pila electroquímica*, *pila
   galvánica*, *cuba electrolítica*, *notación de la celda*, *fem estándar*, *celda de Daniell*, *celda primaria*,
   *batería recargable*, *acumulador de plomo*, *batería de iones de litio*, *pila de combustible*, *pila de
   concentración*, *electrodo selectivo de ion*. No earlier chapter names any of them (grep of `src/ch0*.tex`).
2. **"Also called a voltaic cell", "older texts call it the electromotive force, or emf", "tables often call these
   values standard reduction potentials"** are in the English and are translated as such (*celda voltaica*, *fuerza
   electromotriz, o fem*, *potenciales estándar de reducción*); no extra "(también …)" is added where the English
   already names the equivalent.
3. **Terminal = *polo*** (*polo positivo*, *polo negativo*, "entre sus polos"), the pan-Hispanic word for a battery
   terminal; *borne* is Spain's and *terminal* changes gender by region (terms_new).
4. **Subscripts left/right and in/out (§6a):** *E*°<sub>der</sub> − *E*°<sub>izq</sub> (equation `eq-ch09-nrn-diff` and
   its use in the solutions), *a*<sub>der</sub>, *a*<sub>izq</sub> in the concentration cell, and
   [J]<sub>int</sub>, [J]<sub>ext</sub>, *μ*<sub>J,int</sub>, *μ*<sub>J,ext</sub> in the membrane derivation.
   *E*<sub>mem</sub> and *V*<sub>m</sub> stay. *w*<sub>noexp</sub> as in Chapter 5.
5. **Unit names in words**: *volt*, *coulomb*, *ampere*, *watt hora*, *kilowatt hora*, *miliampere hora*, *milivolt*
   (plurals with -s), following R18 and the forms Chapters 0 and 2 already use (not *voltio*, *culombio*,
   *amperio*). *julio* and *vatio* are not named again (Chapter 0 names them).
6. **"Rusting iron"** is *el hierro que se oxida (al aire)*; rust is *herrumbre*. *Oxidarse* is the everyday Spanish
   verb, but in an electrochemistry chapter it also means losing electrons; the two senses agree here (iron is
   oxidized), so no other verb was needed.
7. **R43d splits** (value and its condition): "from −0.49 mV/K at 273 K to −0.96 mV/K at 363 K" became two clauses;
   "a pH of 6.865 at 25 °C", "a slope of −59.16 mV at 25 °C", "only 59 mV at 298 K" and the fuel cell's "0.675 V and
   80 °C" were reordered so that no value stands next to another value's condition.
8. **Specific capacitance and capacitor** (challenge 9.3 on the membrane): *capacitancia específica*, *capacitor*
   (Latin American forms), because *capacidad* is already the battery's capacity in the same section.
9. **Long description of the fuel-cell micrograph**: the English quotes the image's English labels; the Spanish keeps
   them in `\en{…}` inside “…” and adds a short Spanish gloss in parentheses after each, as Chapter 7 does for its
   osmosis photograph. This is the only place where words were added.
10. **Opener**: "Rusting iron is a cell short-circuited through the metal" became *El hierro que se oxida al aire es
    una celda en cortocircuito a través del propio metal*; "the inside of its membrane rests about 70 mV below the
    outside" became *en reposo el interior de su membrana está unos 70 mV por debajo del exterior* (`\val{s93-rest-m}`
    is the magnitude, as in English).
