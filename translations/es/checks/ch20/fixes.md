# Chapter 20 fixes (Spanish edition)

- **Fixer:** Spanish fixer (role `translations/es/agents/fixer_es.md` v1), fresh agent.
- **Model:** Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- **Date:** 2026-11-24.
- **Input:** `checks/ch20/check_flags.md` (E1-E47: 1 error, 26 should-fix, 20 suggestions).
- **Method:** scratch Python script (exact replacement, whitespace-tolerant across line breaks, one match
  required per flag); every replaced sentence read once afterward with `git diff --no-index --word-diff`
  against a backup. No earlier fixer run on this chapter (the files are untracked; no `fixes.md` existed).

## Applied (all 47 flags, 49 replacements)

| Flag | File:line | Change |
| --- | --- | --- |
| E1 | `src/ch20_01.tex:35` | *llegan al* → *corresponden al* nivel vibracional más bajo |
| E2 | `src/ch20_01.tex:148` | *pesos desiguales, un cambio de base* → *pesos desiguales; es un cambio de base* |
| E3 | `src/ch20_01.tex:307` | *están dos orbitales p* → *hay dos orbitales p* |
| E4 | `src/ch20_01_solutions.tex:53` | *la de mayor pendiente* → *la de pendiente más pronunciada* (two lines joined) |
| E5 | `src/ch20_01_solutions.tex:70` | *orbital, que no cambia ni…* → *orbital, un cambio que no altera ni…* |
| E6 | `src/ch20_01.tex:153` | *Estos son las orejas* → *Son las orejas* |
| E7 | `src/ch20_01.tex:139` | *describe* → *describa* (after *sea cual sea*) |
| E8 | `src/ch20_01.tex:326` | *desciende bruscamente* → *desciende de forma pronunciada*; aligned as the flag allows: the same English "falls steeply" in `src/ch20_01_solutions.tex:49, 56` (*baja bruscamente* → *baja de forma pronunciada*) and in `strings/ch20_01.py` `s201-fig-walsh-alt` and `s201-fig-walsh-long` |
| E9 | `src/ch20_01.tex:339` | *No puede dar* → *El diagrama no puede dar* |
| E10 | `src/ch20_01.tex:96` (caption) | *niveles de pares solitarios diferentes* → *niveles distintos de pares solitarios* |
| E11 | `src/ch20_01_practice.tex:13` | *asigne cada uno a uno* → *haga corresponder cada ángulo con uno* |
| E12 | `src/ch20_01_practice.tex:25`, `src/ch20_01_solutions.tex:48` | *cerca del del agua* → *cerca del valor del agua* (both) |
| E13 | `src/ch20_02.tex:215` | *ese enlace iguala a 1 M[…] y M[…]* → *ese enlace da el valor 1 a M[…] y a M[…]* (code unchanged) |
| E14 | `src/ch20_02.tex:414` | *longitud de onda, el orden que explica* → *longitud de onda, y este orden es el que explica* |
| E15 | `src/ch20_02_solutions.tex:71` | *gana enlace π* → *gana carácter enlazante π* |
| E16 | `src/ch20_02_practice.tex:46` | *debería ganar enlace π* → *debería ganar carácter enlazante π* |
| E17 | `src/ch20_02.tex:292-293` | *entre el enlace simple … y el doble enlace* → *entre el del enlace simple … y el del doble enlace* |
| E18 | `src/ch20_02.tex:167` | *reducidas dice* → *reducidas es* |
| E19 | `src/ch20_02.tex:4` (key idea) | *baja su energía* → *baja la energía* |
| E20 | `src/ch20_03.tex:38` | *de su distribución promedio* → *de la distribución promedio de esos electrones* |
| E21 | `src/ch20_03.tex:105` | *El valor de partida* → *El punto de partida* |
| E22 | `strings/ch20_03.py:83` (`s203-fig1-long`) | *la energía del valor de partida, el orbital de un electrón* → *la energía del orbital de partida, el de un electrón* |
| E23 | `src/ch20_03.tex:316` | *texto sencillo* → *texto sin formato* |
| E24 | `src/ch20_03_practice.tex:38` | *del recuadro En la práctica “Cómo leer…”* → *del recuadro “En la práctica” titulado “Cómo leer…”* |
| E25 | `src/ch20_03_solutions.tex:20` | *como no es mucho menor que 1* → *como su valor absoluto no es mucho menor que 1* |
| E26 | `src/ch20_03.tex:123` | *disminuye del mismo modo* → *disminuye en la misma proporción* |
| E27 | `src/ch20_03.tex:10` | *cada electrón es empujado por todos los demás* → *todos los demás empujan a cada electrón* |
| E28 | `src/ch20_03.tex:441` | *pone un número a esta diferencia* → *cuantifica esta diferencia* |
| E29 | `src/ch20_03_practice.tex:47` | *escribiendo ζ para el exponente* → *donde ζ es el exponente* |
| E30 | `src/ch20_03.tex:240` | *una suma de dos y una sola* → *una suma de dos gaussianas y una gaussiana sola* |
| E31 (error) | `src/ch20_04.tex:469` | *en TextEdit … Convertir a texto normal* → *en Editor de Texto (TextEdit) … Convertir a texto sin formato*, as the checker gives Apple's Spanish guide; menu *Formato* unchanged; code and program output untouched |
| E32 | `src/ch20_04.tex:247` (caption) | *son demasiado altos en varios puntos porcentuales* → *son varios por ciento más altos de lo debido* |
| E33 | `src/ch20_04.tex:537` | *Ninguna frecuencia vibracional puede ser imaginaria* → *… debe ser imaginaria*. The English "No vibrational frequency may be imaginary" is a requirement of the check (the next sentences say how one would appear and what it would mean), not a statement that one cannot occur; *no debe* renders that deontic "may not" |
| E34 | `src/ch20_04.tex:32` | *de un instante a otro* → *en cada instante* |
| E35 | `src/ch20_04.tex:282` | *son fundamentales, los saltos* → *son bandas fundamentales, es decir, los saltos* |
| E36 | `src/ch20_04.tex:221` | *La base mínima de HF/STO-3G* → *El conjunto de base mínima de HF/STO-3G* |
| E37 | `src/ch20_04.tex:443` | *recuadro En la práctica al final* → *recuadro “En la práctica” del final* |
| E38 | `src/ch20_04.tex:39` | *este descuido* → *esta omisión* |
| E39 | `src/ch20_04.tex:83` | *al cruzarlos* → *al atravesar la barrera* |
| E40 | `src/ch20_04.tex:162` | *una energía del metanol … tardó* → *el cálculo de una energía del metanol … tardó* |
| E41 | `src/ch20_04.tex:519` (table header) | *Este libro* → *Cálculo del libro* |
| E42 | `src/ch20_04_solutions.tex:29` | *las longitudes de enlace correlacionadas* → *las longitudes de enlace de los métodos correlacionados* |
| E43 | `src/ch20_04.tex:113` (table header) | *Parte (TZ)* → *Fracción (TZ)* |
| E44 | `src/ch20_04.tex:341` | *cada una a la energía en una única estructura* → *cada una calculada en una única estructura* |
| E45 | `src/ch20_04.tex:95` | *electrones sueltos* → *electrones individuales* |
| E46 | `src/ch20_04.tex:561` | *Una primera instalación puede detenerse todavía* → *Aun así, una primera instalación puede detenerse* |
| E47 | `strings/ch20_04.py:52` (`s204-fig-alt`) | *según el tamaño de la base, metanol:* → *frente al tamaño de la base para el metanol:*; the result was 157 characters, so *CCSD(T), el más alto y empinado* → *CCSD(T), más alto y empinado* (154 characters; README: about 150, runner stops above 160) |

Box names in running text now take quotation marks everywhere in the chapter (E24, E37; grep for *recuadro* and
*En la práctica* finds no other running-text box name; `ch20_04.tex:153` "En la práctica, el método…" is the
ordinary phrase "in practice").

## Not applied

None. No flag touched a `\val`, `\SI`, `\label`, `\ref`, `\eqref`, `\term`, `\en` or placeholder, and none typed a
number. *s201-fig-walsh-alt* is 150 characters after the E8 alignment.

## Left for OS (from the check, not acted on)

For-OS items 1-5 and the source-wording items of `check_flags.md` stand unchanged (Notepad labels unverified on a
Spanish Windows; *orden* versus *comando*; the typed *cuatro* in `s203-fig1-long`; *conjuntos/bases de correlación
consistente*; *convergido*).

## Build and gate

- Slot `build/locks/slot4` taken and removed.
- `.\build_es.ps1 -Chapters 20 -Job es_fix20`: done in 6.9 min; HTML Spanish pass 0 problems, 0 English spans;
  0 English fallbacks.
- `.\gate_es.ps1 -Chapters 20 -Job es_fix20`: **GATE PASSED**, all 7 checks. veraPDF: PASS `es_fix20.pdf` ua2,
  /Lang es; axe: 48 runs, 0 violations, 0 pages wider than 320 px (8 OK-SCROLL tables); numbers_es: 13 files, 0
  problems; labels_es: 75 labels, 0 differ; English fallbacks 0; English left 0 hits, 0 allowed.
- `es_fix20.log`: 0 overfull hboxes.
- `collisions_es.py es_fix20.pdf`: 3 candidates, all false hits ("H 1s" twice in the orbital table, "O 2s … H 1s" in
  a solution). The E13 case ("iguala a 1 M[…]") is gone; the 18.6 eV label and the 27.211 eV fraction hits of the
  check no longer appear.
