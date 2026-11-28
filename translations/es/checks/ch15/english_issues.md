# English source issues, Chapter 15

Translator of Chapter 15 (Claude Opus 5.5), job es_tr15, 2026-11-24. Source: English 2.1, commit 0130b9a0. The
Spanish translates what the English says (estilo_es R43c); none of these was fixed only in Spanish.

1. **source wording?** `book/src/ch15_03_practice.tex`, line 59–61 (challenge chl-ch15-osc-virial) and
   `ch15_03_solutions.tex`, line 210: the challenge calls the Gaussian width $a$, with $a^2=\hbar/(2\mu\omega)$,
   while Derivation 15.x in the same section (`ch15_03.tex`, lines 204–248, and the text after it) uses $a$ for the
   exponent constant of $\mathrm{e}^{-ax^2}$, $a=\mu\omega/(2\hbar)$. The two $a$ are different quantities (one is
   about the inverse square of the other). The challenge states its own definition, so nothing is wrong, but a
   student who uses the derivation's $a$ gets a wrong result. Candidate for English 2.2: call the width $\sigma$, as
   Eq. 14.x does. Spanish keeps $a$, as the English.
2. **source wording?** (added by the Ch. 15 fixer, es_fix15, 2026-11-24, on the orchestrator's ruling that this is an
   English source item; no symbol changed in Spanish). The symbol $a$ has three meanings in Chapter 15, beyond item 1:
   the exponent constant $\mu\omega/(2\hbar)$ of Derivation 15.x (`ch15_03.tex`, lines 204–248), the Gaussian width of
   the challenge chl-ch15-osc-virial (`ch15_03_practice.tex`, 59–61; `ch15_03_solutions.tex`, 139), and the classical
   amplitude in the integral with $\arcsin(x/a)$ (`ch15_03_practice.tex`, 69); 15.2's corral caption also uses $a$
   for a semi-major axis. Candidate for English 2.2 (checker, `check_flags.md`): $\sigma$ for the width,
   $x_\mathrm{tp}$ in the integral.
3. **source wording?** `book/src/ch15_02.tex`, line 340: "the amplitude falls roughly by the factor
   $\mathrm{e}^{-\kappa d}$": falling by a factor below 1 is loose; "is multiplied by" would be exact (flag E11; the
   Spanish says *disminuye, multiplicándose por*).
4. **source wording?** `book/src/ch15_01.tex`, line 263: "the quantum share departs from it by at most 1/(nπ)":
   "share" can be read as the oscillating second term; "the quantum probability" is unambiguous (flag E4; the Spanish
   says *la probabilidad cuántica*).
