# Notes for OS, Section 10.4 (Spanish pilot)

Translator of 10.4 (Claude Opus 5.5, `claude-opus-5-5`, high effort), 2026-11-23. Each item: my choice, one line of
reason. All open term-base rows were used as their Preferred form, provisionally.

1. **Feature names in `strings_es.py` brought to estilo_es.md 0.2 / os_review_es.md Part C** (my extra task):
   "Common misconception" Error frecuente → **Idea errónea frecuente**; "A look back" Retrospectiva → **Una mirada al
   pasado**; "Why it matters" Para qué sirve → **Por qué importa**. Nothing else in NAMES differed from §9. Two files
   that I may not edit still carry the old names and need their owners: `BUILD.md` line 40 ("Error frecuente") and
   `spec/strings_glossary_es.md` §6 row "Why it matters." ("Para qué sirve.").
2. **Method step in "nosotros"** ("Despejamos … y sustituimos …"): the step is the book explaining, not an exercise;
   R34 gives *usted* only to exercises, Your turn and Try it. The example statement itself ("Calcule … y compárelos")
   and "Ahora usted" are in *usted*. The alternative, the infinitive ("Despejar …"), is common in Spanish solution
   manuals; R34 rejected it for exercises only.
3. **"Evaluated" (expression, rate constant) = *recomendado/a*; "the evaluation" = *la evaluación (de datos)*.**
   "Evaluado" would read as "computed". Same choice as German ("empfohlen"). Proposed in terms_new.md.
4. **"Progress of the reaction" = *progreso de la reacción*** (text, figure axis, long description), not *avance*,
   which the term base uses for the extent of reaction ξ.
5. **Regional equivalents named once** (R11): only "perfil de energía (también diagrama de energía)" at its `\term`;
   "factor de frecuencia" is named because the English names it. No other `\term` of 10.4 has a "[once: yes]"
   equivalent. *Óxido nítrico* and *constante cinética* are not named here: their definitions are in earlier sections.
6. **Forward/reverse** as `\Eadir`, `\Eainv`, `\kdir`, `\kinv` (§6a, OS 16, provisional), introduced in words at first
   use ("la energía de activación de la reacción directa, $E_\mathrm{a,dir}$"); the TikZ labels match.
7. **"n times" wording** (term base F, open native): I wrote "es \val{} veces la que se mide a …", "unas \val{} veces
   el valor predicho", following the term base; but kept "\val{} veces más rápida" (opener) and "\val{} veces más
   despacio" (In practice) where the English says "times faster/more slowly": the native reviewer should say whether
   these read as n or n + 1.
8. **Percent** written `\val{…}\,\%` (R17, OS 19 provisional), as German; the English has `\%` without a space.
9. **Cross-references**: lowercase words in full in running text ("la ecuación 10.20", "la figura 10.9"); "ec." only
   inside parentheses, used three times where the English has an apposition ("la ecuación de van 't Hoff
   (ec. 8.14)"), to avoid "la ecuación de van 't Hoff, la ecuación 8.14" (R32, OS 18 provisional).
10. **One figure label changed layout**: "recta de Arrhenius, prolongada" ran into the dashed line in the curved-plot
    figure on two lines; on three lines ("recta de / Arrhenius, / prolongada") it is clear (checked in both builds'
    previews).
