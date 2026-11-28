# Notes for OS, Chapter 21 (Spanish full run)

Translator es_tr21 (Claude Opus 5.5, `claude-opus-5-5`, high effort), 2026-11-24. Each item: what I chose and why.

1. **Named once here** (grep of `src/ch*.tex` found no earlier naming): *plano de simetría* (también plano
   especular), 21.1; *matriz representativa* (también matriz de la representación), 21.2; *combinación lineal
   adaptada por simetría* (CLAS; también SALC, por sus siglas en inglés), 21.3, in the form Chapter 19 used for
   CLOA/LCAO; *activa en el infrarrojo* (también activa en IR) and *transición prohibida* (también transición no
   permitida), 21.3. The `\index{SALC|see{…}}` of the English became `\index{CLAS|see{…}}`.
2. **"Mirror plane" is *plano de simetría*** (term base). It reads more general than the English, but every Spanish
   group-theory text I know uses it this way; *imagen especular* ("mirror image") is a different phrase and stays.
3. **No R59b English terms added.** *rotación impropia*, *especie de simetría*, *modo normal* and *tabla de
   caracteres* are direct cognates of the English, unlike the German *Drehspiegelung* or *Symmetrierasse*, which is
   why the German edition named the English there. The Psi4 output line `Irrep A1 A1 B2` stays as printed.
4. **HOMO** is expanded once in 21.2 (*el HOMO (el orbital molecular ocupado de mayor energía)*), as R59c asks at
   the first use in each chapter; the English does not expand it there.
5. **"Carries several operations"** (an element and its operations) is *lleva asociadas varias operaciones*
   throughout; *genera* was avoided because "generator" has its own meaning in group theory.
6. **Debye** in prose is plural, *1.633 debyes* (opener and 21.1), as unit names in words take a plural (R18,
   term base G); in formulas the symbol D stays.
7. **"Bond orbitals"** in 21.2 (the two p orbitals pointing along the O–H bonds) became *orbitales dirigidos según los
   enlaces*, because *orbital de enlace* is the named-once equivalent of "bonding orbital" (19.2) and is off limits
   as a plain phrase. "Soccer ball" is *pelota de fútbol*, since *balón* is the named-once equivalent of "flask".
8. **Vibration names**: *estiramiento simétrico / antisimétrico* (term base 22.05, no `\term` here, so *tensión* is
   not named), *flexión* for the bend (as Chapter 2), *aleteo* for the CH₂ wag, *respiración del anillo* for ring
   breathing. Native reviewer.
9. **Box names in running text**: "the Quick example" is *el ejemplo breve*; "the Your turn of Example 21.3" is
   *el apartado Ahora usted del ejemplo 21.3*. Method and Answer steps are in *nosotros* (running text), Your turn in
   *usted*, as the pilot.
10. **Word values**: the numerals 2 to 9 need no gender; `s213-f-oop-vib-w` is *una* (*una vibración*);
    `s213-exc2-dir`/`s213-exc4-dir` ("none", unused in the text) are *ninguna*.
