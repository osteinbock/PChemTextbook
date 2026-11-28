# Notes for OS, Chapter 24 (translator, 2026-11-24)

Translator of Chapter 24 (Claude Opus 5.5, high effort), job es_tr24, from English 2.1 (`book/src` at 0130b9a0).
Choices where I was unsure, each with one line of reason.

1. **g-value: the term-base equivalent *factor g* [once: yes] is not named** at the `\term` *valor g* (24.3). The
   chapter uses *factor g* for the signed g-factors (*g*<sub>N</sub>, *g*<sub>e</sub>, after 17.3), and the English
   separates the positive g-value of EPR from them (24.1, 24.3); naming *factor g* as a synonym there would merge the
   two (R43a.5). Decision for the term-base owner.
2. **"magnetogyric ratio, also called the gyromagnetic ratio"** (24.1): the preferred Spanish term *relación
   giromagnética* already is the "gyromagnetic" form, so the English synonym is rendered by the approved equivalent
   "(también razón giromagnética)". The literal IUPAC form *relación magnetogírica* is not used.
3. **Acronyms** (R59c): RMN, IRM and RPE shown, each with the English acronym named once at its `\term` ("también NMR,
   por sus siglas en inglés"); ESR named with REE in the EPR sentence, as the term base lists them. FID stays
   English ("FID, del inglés *free-induction decay*", tagged `\en`), as Spanish NMR texts write it. The English
   index see-entries are carried over as RMN, IRM, FID.
4. **Multiplet names and "downfield"** have no term-base rows: *singlete, doblete, triplete, cuadruplete,
   septuplete*; *campo bajo* (*hacia campo bajo*). Latin American organic texts also write *singulete* and
   *cuarteto*; for the native reviewer (terms_new.md).
5. **"T1-weighted"** → *potenciada en T1* (radiology usage; *ponderada en T1* is also common). **"flip angle"** →
   *ángulo de inclinación* (no `\term` in the English); **relaxivity** → *relaxividad*; **phantom** → *fantoma*.
6. **Subscripts T1,w and T1,g** (24.3, challenge and solution) are kept as in the English, so the equations stay
   identical; w is explained once in the challenge "(w, del inglés *white*)", g reads as *gris*. A Spanish *b*
   (*blanca*) would change the equations; if OS prefers it, it is a two-file edit.
7. **"n times smaller / larger" and "lies n times closer"** were rephrased by R43d without changing the claim: 24.1
   opening "about N times smaller than the thermal energy RT" → "RT es unas … veces esa diferencia"; the 13C slope in the alt text
   and the benchtop Δν/J in 24.2 solutions → "dividida entre …".
8. **Ratios of three or more terms** (3:2:1, 1:3:3:1) are *la relación*, since *cociente* (term base) is a quotient of
   two numbers and *razón* is off limits as a plain word; two-term ratios are *cociente*.
9. **"voltage"** → *voltaje* (as Chapter 9); **"torque"** as Chapter 16 (*momento de fuerza* named there);
   **"spinning top"** → *trompo* (as 22.2); the two "(also …)" equivalents of relaxation are named here for the first
   time in the book (grep of `src/ch*.tex`).
10. **Figure 24.3 (FID)**: the y label is *Señal (u. a.)* to fit the panel (the glossary's abbreviation of *unidades
    arbitrarias*), and the envelope label is broken over two lines and moved right; the EPR label *intensidad* is
    raised above the tick row so that it does not touch the first "1". Previews checked in `build/look/`.
