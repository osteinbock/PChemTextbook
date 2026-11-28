# Notes for OS, Chapter 20 (translator, 2026-11-24)

Translator of Chapter 20 (Claude Opus 5.5, high effort), job es_tr20, from English 2.1 (`book/src` at 0130b9a0).
Choices where I was unsure, each with one line of reason.

1. **Chapter title.** "Computation" became *cálculo* (*Moléculas poliatómicas y cálculo*). *Química computacional* would
   be more idiomatic for the chapter's content, but it names a field, which the English title does not.
2. **Section 20.2 title.** *Método de Hückel y aromaticidad*, not *Teoría de Hückel*: the term base makes *método de
   Hückel* the preferred form and *teoría de Hückel* the equivalent named once at the `\term`, so it cannot also be the
   title.
3. **4n+2 rule.** The `\term` is *regla de Hückel*, with *(regla 4n+2)* after it, the order of the term base's
   preferred form; the English has "4n+2 rule (Hückel's rule)". The text afterward says *regla 4n+2*, as the English.
4. **SCF.** *campo autoconsistente (CAC; también SCF, del inglés* self-consistent field*)*: CAC is the term base's
   preferred acronym (still open for the native reviewer, R59c); SCF is needed because the English says programs call
   the calculation "SCF". The `\index{SCF|see{...}}` now points to *campo autoconsistente*.
5. **English terms named once (R59b, German list):** *conjunto de base* (basis set), *funciones de polarización*
   (polarization functions), *brecha HOMO-LUMO* (HOMO–LUMO gap), *nivel de teoría* (level of theory), *factor de
   escala* (scale factor), and *método de clústeres acoplados* (coupled cluster, part of the term base's preferred
   form). The English acronym DFT is not introduced, because the English never uses it.
6. **Localized "bond orbitals"** are *orbitales de los enlaces O–H*, never *orbital de enlace*, which the term base
   reserves as the named-once equivalent of *orbital enlazante* (bonding orbital). "Core" follows Chapter 18: *capa
   interna*; "frozen core" is *capa interna congelada* (no term-base row; terms_new.md).
7. **Register of the installation steps (20.4).** The numbered steps and the In practice box address the reader with
   *usted* imperatives (*Instale*, *Guarde*), as exercises do; *nosotros* would misstate who types. The worked
   examples' Method steps use *nosotros* (*Llenamos*, *Aplicamos*).
8. **Software words.** "Environment" (conda) is *entorno de conda*: *entorno* is the Chapter 2 term for surroundings,
   but conda's Spanish documentation uses it and the context leaves no doubt (alternative: *ambiente*). Menu labels are
   the Spanish interface names as I recall them, not verified on current Windows or macOS: *Bloc de notas*, *Tipo*,
   *Todos los archivos*, *Formato*, *Convertir a texto normal*; the key is *Enter*; folder names `cd Downloads`,
   `cd Documents` stay as typed commands.
9. **Program code and output stay English** (brief): the NumPy listing with its comments `# carbons`, `# bonds`, the
   Psi4 inputs, and Psi4's output headings (`Final optimized geometry and variables`, `Harmonic Vibrational
   Analysis`). R60 would translate code comments; the brief overrides it.
10. **Opener.** "within a picometer and about one percent of experiment" is split into two clauses (structure within a
    picometer, vibrations within about one percent), which is what the English means (20.4, Table of the run).
