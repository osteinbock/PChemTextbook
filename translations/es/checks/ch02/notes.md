# Notes for OS, Chapter 2

Translator of Chapter 2 (Claude Opus 5.5, `claude-opus-5-5`, high effort), job es_tr02, 2026-11-24, from English 2.1
(commit 0130b9a0). Each item: my choice, one line of reason. Open term-base rows were used in their Preferred form.

1. **Chapter title "Primera ley de la termodinámica"**, not the literal "La primera ley": a Spanish chapter title names
   the law in full; the subsection of 2.1 keeps the short "La primera ley".
2. **joule and watt named once** (R18, OS 9): "un watt (también vatio), es decir, un joule (también julio) por
   segundo" in the Method step of Example 2.1. A search of the English Chapters 0–2 (text and compute scripts) found no
   earlier use of the words joule or watt, so this is the first use in the book. If the Chapter 0 or 1 translator
   names them earlier in Spanish (for example in an alt text), the Chapter 2 mention should be dropped. The words volt
   and ampere are written as SI names (Mexico's NOM-008), not *voltio*, *amperio*, and are not named once (R18 lists
   no equivalent for them).
3. **Equivalents named once at the `\term`** (R11): entorno (también alrededores), primera ley de la termodinámica
   (también primer principio de la termodinámica), presión externa (también presión exterior), proceso reversible
   (también cambio reversible), cociente de capacidades caloríficas (también coeficiente adiabático), coeficiente de
   dilatación (también coeficiente de expansión), regla cíclica (también relación cíclica). No English term is named
   (R59b): every Chapter 2 term is transparent in Spanish (the German edition named "heat-capacity ratio" and
   "internal pressure" because of its German terms *Adiabatenexponent*, *Binnendruck*).
4. **"Reversible change" = *proceso reversible*** (term base preferred), so the 2.2 subsection is "Procesos
   reversibles"; "change" stays *cambio* where the English uses it for a change of state ("cambio adiabático
   reversible").
5. **"Gives up" has two senses in 2.2**: energy a gas gives up as work is *cede*; the work an expansion "gives up"
   relative to the reversible path (caption, hatched region, figure label "work given up") is *pierde* / *trabajo
   perdido*. See english_issues.md.
6. **Word values** fixed in the strings modules: s23-p1-mid-dir = "por encima de" (the script gives "above"; the
   Spanish sentence reads "… \val{} lo obtenido en (a)", so "por debajo de" also fits), s24-fg-kword = "cuatro",
   s25-co2-n2-times = "cinco". Tool note: the modules map the key, not the English word, so a future change of the
   script's word would leave the Spanish stale without a warning.
7. **"Insulated flask" = *recipiente aislado térmicamente*** (term base row), "vacuum flask" and "vacuum-jacketed
   flask" = *vaso Dewar* (*termo* is household), "flask" alone = *matraz*.
8. **"n times" phrasings** follow R43d: "tiene una compresibilidad \val{} veces la del agua", "\val{} veces lo que se
   enfría el nitrógeno", "cuesta \val{} veces el trabajo reversible"; "How many times larger is this α" became
   "Calcule el cociente entre este α y el del agua".
9. **"Diesel fuel" = *gasóleo*** (Spain and much of Latin America; *diésel* is also common in Mexico); the native
   reviewer may prefer *diésel*.
10. **Alt texts shortened to the 150-character limit** in 2.1 (paths), 2.3 (both) and 2.4: "calentándola en una
    placa", "Capacidad calorífica molar en función de T: …"; no content dropped, the long descriptions say it in full.
