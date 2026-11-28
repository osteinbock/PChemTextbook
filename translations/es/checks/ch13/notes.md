# Notes for OS, Chapter 13 (translator, 2026-11-24)

Translator of Chapter 13 (Claude Opus 5.5, high effort), from English 2.1 (`book/src` at 0130b9a0). Choices where I
was unsure, each with one line of reason.

1. **Chapter title** *Pruebas de los cuantos* ("Evidence for the quanta"). *Evidencia* is avoided (R38b); *pruebas*
   is the term-base word for scientific evidence. A native reviewer may prefer *Pruebas experimentales de los cuantos*.
2. **Snapshot / history (13.1)**: *instantánea* / *registro* (record in time). *Historia* reads as narrative history;
   *registro* is what a buoy's height-time record is called. Used the same pair in captions, labels and practice
   items.
3. **Planck distribution**: the term base prefers *ley de Planck* ("distribución de Planck" acceptable, not named), so
   the `\term` is *ley de Planck* and the running text uses it; *distribución de Planck* appears once, in the caption
   of the classical-vs-Planck figure, where the English contrasts the shapes of the two distributions.
4. **Nobel citations and other English quotations** (13.2 Planck, 13.4 Davisson and Thomson) are given in Spanish
   inside “…”, not as English `\en{}` spans: the book quotes them as the reason for the prize, and a reader of the
   Spanish edition needs the meaning. If OS prefers the English wording, they become `\en{…}` spans.
5. **Sine in TikZ labels**: the two TikZ figures of 13.4 carry `d\sin\theta`; the Spanish strings replace it with
   `d\mathop{\mathrm{sen}}\theta` (R46), since the overlay's `\sin` redefinition does not reach standalone TikZ
   sources. No earlier chapter had a TikZ sine; the previews show "d sen θ".
6. **Unit names other than joule and watt** in prose (*volt*, *coulomb*, *hertz*, *ángstrom*): SI names as R18 does
   for joule and watt (Mexico's NOM-008 forms); *voltio* and *culombio* are not named. Worth one line in R18.
7. **Tungsten** is *wolframio* (R49 lists it); Latin American classrooms often say *tungsteno*. Native reviewer.
8. **E_upper, E_lower** in Eq. 13.3x are written E_sup, E_inf (§6a table, "by principle"), not explained.
9. **Fringes** (`\opchemterm`) is *franjas*, index entry *franja*. To avoid two meanings of *franja*, the four
   "strips" of the build-up figure are *paneles* in the alt text and long description.
10. **Equivalents named once in this chapter** (all checked absent from earlier Spanish chapters): *onda progresiva*,
    *diferencia de trayecto*, *radiación de cuerpo negro*, *teorema de equipartición*, *radiación de fondo de
    microondas*, *trabajo de extracción*, *espectro de rayas*, *niveles energéticos*, *dualidad onda-corpúsculo*,
    *principio de complementariedad*. *Momento lineal* is used at the first use in the chapter (13.2), then *momento*.
