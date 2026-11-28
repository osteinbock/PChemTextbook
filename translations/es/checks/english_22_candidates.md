# English 2.2 candidates from the Spanish edition ("source wording?", estilo_es.md R43c)

Collected 2026-11-25 by the book-wide consistency pass (Claude Opus 5.5, `claude-opus-5-5`, high effort)
from the "Source wording?" sections of every `checks/chNN/check_flags.md` (the checkers) and the items
marked "source wording?" in every `checks/chNN/english_issues.md` (the translators). Each item names the
English file and line, quotes the English and says why it misleads (or what is meant); a proposal for
2.2 is given where the source gave one. These are wording issues only: no checker or translator found an
error of science, sign or number that is not listed here. A checker's item and the translator's item on
the same sentence are both kept (they sometimes differ in the proposal). The Spanish translates what is
meant (R43c); nothing in `book/` was changed. For OS's team to decide; not applied.

141 items in 28 chapters.

## Chapter 0 (`checks/ch00/`)

- (checker) `book/src/ch00_02.tex:99`: "The fourth is the second with $x$ replaced by 1": the second rule needs $x\to1$ **and** $y\to x$ (the translator's `english_issues.md` item 1; confirmed).
- (checker) `book/src/ch00_opener.tex:3–4`: "a film about 2.5 nm thick, an estimate of the length of a molecule": the apposition names the film as the estimate; "a film thickness of about 2.5 nm, an estimate …" would be exact (E1).
- (checker) `book/src/ch00_03.tex:126–127`: "we bounded the work of an expanding gas between two rectangles": the phrase can attach to "expanding"; "we bounded between two rectangles the work of …" or "placed the work … between" (E33).
- (translator) **Source wording? (not an error)** `book/src/ch00_02.tex`, line 99: "The fourth is the second with $x$ replaced by 1". The fourth rule, ln(1/x) = −ln x, is the second, ln(x/y) = ln x − ln y, with x replaced by 1 **and y by x**; as written, the second rule with only x → 1 gives ln(1/y) = −ln y, which is the fourth rule in another letter. A reader sees what is meant. The Spanish translates the English as it stands ("con $x$ sustituido por 1"). Candidate for English 2.2: "with $x$ replaced by 1 and $y$ by $x$".

## Chapter 1 (`checks/ch01/`)

- (checker) `book/src/ch01_04.tex:218-219`: "on each side the powers subtract" means the exponents subtract; "the exponents subtract" would be exact (E24).
- (checker) `book/src/ch01_03.tex:134-135`: "each further term shrinks the error by another factor of x" — "by a factor of x" with x < 1 is ambiguous (multiply or divide); "multiplies the error by another factor of x" (E25).
- (checker) `book/src/ch01_01.tex:159-160` (long description of Figure 1.1): "stand in a line across a country road" leaves the line's direction unclear (along or across the road).

## Chapter 2 (`checks/ch02/`)

- (checker) No new item. Both of the translator's items in `english_issues.md` are endorsed: "cells" in `book/src/ch02_03.tex:101`, and the two senses of "gives up" in `book/src/ch02_02.tex:116, 123`.
- (translator) Translator of Chapter 2 (Claude Opus 5.5, high effort), es_tr02, 2026-11-24. No source error found; two "source wording?" items for the English 2.2 candidate list (estilo_es.md R43c). The Spanish translates the meaning stated in each row.
- (translator) book/src/ch02_03.tex:101 — "Most chemistry happens in open flasks, beakers, and cells at the constant pressure of the atmosphere" — source wording? "cells" can be living cells (2.1 names "a single living cell" as a system) or electrochemical cells (Chapter 9) — *células* (living cells, the reading 2.1 supports)
- (translator) book/src/ch02_02.tex:116, 123; compute/ch02/ch02_02.py figure label "work given up" — "the less work an expansion gives up"; "the work it gives up" — source wording? In the same section "gives up" also means "transfers" ("the gas gives up energy as work", line 70, 241); in the caption it means the work forgone relative to the reversible path — *pierde* / *trabajo perdido* in caption and figure; *cede* in the text

## Chapter 3 (`checks/ch03/`)

- (checker) `book/src/ch03_02.tex:418`: "Forgetting the condensation would have cost far more than the averaging of the bonds": "cost" stands for an error; "would have caused a far larger error than averaging the bonds" says it.
- (checker) `book/src/ch03_03.tex:344`: "the two routes cost the same": the routes change the enthalpy by the same amount anyway; meant is that the two warmings take up the same heat.

## Chapter 4 (`checks/ch04/`)

- (checker) `book/src/ch04_01.tex:169` (the translator's item): "falls to half its peak value at a fraction 0.19 away from the even split" can be read as "at the fraction 0.19"; "when the fraction is 0.19 away from one half".
- (checker) `book/src/ch04_03.tex:165-167`: "the adiabatic compression at the end takes exactly the same amount back" does not say who takes what back; "requires exactly the same amount of work" (E1).
- (checker) `book/src/ch04_03_practice.tex:21`: "the least work it needs on each day" refers to days the question never introduces (the solution calls them the mild and the cold day); "at each of the two outdoor temperatures" (E2).
- (translator) **Source wording?** (`book/src/ch04_01.tex`, line 169): "falls to half its peak value at a fraction 0.19 away from the even split" — "at a fraction 0.19 away" can be read as "at the fraction 0.19". The Spanish says "cuando la fracción se aleja 0.19 del reparto a partes iguales". Candidate for English 2.2: "when the fraction is 0.19 away from one half".

## Chapter 5 (`checks/ch05/`)

- (checker) `book/src/ch05_01.tex:515-516`: "the reaction loses less entropy than the hydrogen cell, −81 J K⁻¹ mol⁻¹, and it releases far more heat" — the value follows "the hydrogen cell" and reads as that cell's entropy; it is the methanol reaction's. Suggest "the reaction, with ΔcS° = …, loses less entropy than the hydrogen cell".
- (checker) The translator's two items in `checks/ch05/english_issues.md` (5.1:112 "doubling of a mole"; 5.3:62 "that much larger") are confirmed; the Spanish states the meaning.
- (translator) **source wording?** `book/src/ch05_01.tex:112`: "In the reversible doubling of a mole at ... K" means the reversible doubling of the volume of a mole of gas; the Spanish says so ("duplicación reversible del volumen de un mol").
- (translator) **source wording?** `book/src/ch05_03.tex:62`: "A gas accordingly responds to pressure about N times as strongly as a liquid, because its molar volume is that much larger": fine as English, but "that much larger" reads as N + 1 times in a strict reading; the Spanish says "ese múltiplo del volumen molar del líquido".

## Chapter 6 (`checks/ch06/`)

- (checker) `book/src/ch06_04_practice.tex:12-13` (prc-ch06-srf-soap a): "By what factor does the excess pressure … exceed that inside an air bubble" asks for a ratio (solution: "The factor is 2"); the translator's item 1, agreed. Candidate: "What is the ratio of …".
- (checker) `book/src/ch06_02.tex:198, 279, 287` ("the liquid overtakes it", "could overtake the ice", "the vapor overtakes ice") and `:218` ("the phase with the larger molar volume gains more"): in a chemical-potential argument the winner is the lower line, so "overtake" and "gain" leave the direction to the reader; the Spanish took the wrong reading in E2–E5. Candidate: "falls below", "rises more". Optional; the English reads correctly in context.
- (translator) **source wording?** `book/src/ch06_04_practice.tex`, item prc-ch06-srf-soap (a): "By what factor does the excess pressure inside a soap bubble exceed that inside an air bubble" asks for a ratio (the solution says "The factor is 2"), not for an excess. Spanish: *¿Cuántas veces es … el valor de …?* (R43d). Candidate for English 2.2: "What is the ratio of …".

## Chapter 7 (`checks/ch07/`)

- (checker) `book/compute/ch07/ch07_03.py:311` (s73-fig-long): missing space after the comma, "at every molality,1.02 K at 0.3 moles per kilogram"; a screen reader runs the words together.
- (checker) `book/src/ch07_03.tex:452–454`: "a pressure difference across the membrane, higher on the blood side and larger than this small osmotic pressure, which filters water": "which" can attach to the osmotic pressure (see E15).
- (checker) `book/src/ch07_01.tex:121` and `ch07_01_practice.tex` (chl-ch07-pmq-tangent): "the two intercepts of the tangent": only the value at x_B = 0 is an intercept in the usual sense (translator's `english_issues.md`; the Spanish's *ordenadas de la tangente en los extremos* is right).
- (translator) None that changes the science. One wording point for the English 2.2 candidate list ("source wording?", R43c):

## Chapter 8 (`checks/ch08/`)

- (checker) `book/src/ch08_03.tex:106-108`: "has ΔrH° = 52 kJ/mol of its ΔrG° = 53 kJ/mol" reads loosely (also the translator's english_issues.md 1); e.g. "whose ΔrH° of 52 kJ/mol makes up nearly all of its ΔrG° of 53 kJ/mol".
- (checker) `book/src/ch08_02_solutions.tex:20`: "Compressing the gas above it makes Q>K": "above it" can mean the gas above the solids or a pressure above the equilibrium value; the Spanish chose the gas above the solids.
- (checker) `book/src/ch08_01_solutions.tex:80-81`: "changes the reaction quotient by the factor a" leaves open whether Q is multiplied or divided (E2).
- (translator) **Source wording?** (`book/src/ch08_03.tex`, end of the subsection on acid constants): "the ammonium ion … has ΔrH° = 52 kJ/mol of its ΔrG° = 53 kJ/mol" reads loosely ("supplies … of its"). The Spanish keeps the structure ("tiene ΔrH° = … de su ΔrG° = …"); a clearer English would be "…, whose ΔrH° of … makes up nearly all of its ΔrG° of …". For the 2.2 candidate list only.
- (translator) **Source wording?** (`book/src/ch08_04.tex`, bisection paragraph): "still \val{s84-q-side3}, so the root lies …" leaves "K" implicit after a word value; the Spanish adds "$K$" for grammar. Nothing to change in the English.

## Chapter 9 (`checks/ch09/`)

- (checker) `book/compute/ch09/ch09_03.py:414, 422–423` (s93-fig-alt, s93-fig-long): "near the potassium ion level", "below the sodium ion level". In a physiology figure "potassium level" also reads as the potassium concentration; "near the potassium equilibrium potential" (as the caption says) is unambiguous. The Spanish proposals E23–E25 state the meaning the figure supports.
- (checker) `book/src/ch09_02.tex:404–405`: "a Gibbs energy falls with temperature at a rate equal to the entropy" (already in the translator's `english_issues.md`): "rate" is a slope per kelvin, not a rate in time.
- (translator) One wording note (R43c, "source wording?", for the English 2.2 candidate list; nothing changed in Spanish):
- (translator) Added by the Chapter 9 fixer (es_fix09, 2026-11-24), from the checker's "Source wording?" item 1 (orchestrator decision 4):

## Chapter 10 (`checks/ch10/`)

- (checker) `book/compute/ch10/ch10_04.py`, s104-fig2-long: "about 9.1 times above the line" on a logarithmic axis (translator's item 1, still open).
- (checker) `book/src/ch10_04.tex:118`: "the slope is −Ea/R, an energy that belongs to the rate": the apposition calls a temperature an energy (translator's item 2; the Spanish already avoids it).
- (checker) `book/src/ch10_04.tex:12`: "the absolute temperature" where the book's term is thermodynamic temperature (it forces E24 in Spanish); consider "the temperature in kelvins".
- (translator) **Carried over from the pilot, still open** (`book/compute/ch10/ch10_04.py`, long description `s104-fig2-long`): "on the curve and about 9.1 times above the line". On a logarithmic axis the point is not 9.1 times "above" the line; its k is 9.1 times the line's k. The Spanish says the latter (pilot, unchanged in 2.1). Source wording?
- (translator) **Source wording?** (`book/src/ch10_04.tex`, "Here the slope is −Ea/R, an energy that belongs to the rate of a reaction"): the apposition calls the slope an energy, but −Ea/R is a temperature (the English says so earlier, "Ea/R is a temperature, in kelvins"). The Spanish says "la pendiente es −Ea/R y da una energía, la de activación, que pertenece a la velocidad" (R43f). A 2.2 candidate: "…whose slope, −Ea/R, gives an energy that belongs to…".

## Chapter 11 (`checks/ch11/`)

- (checker) `book/compute/ch11/ch11_02.py:520` (s112-fig3-long): "The simulation used 10 and 25." names neither the quantities nor the units (k_cat[E]₀ in µmol L⁻¹ s⁻¹ and K_M in mmol L⁻¹); a screen-reader user cannot tell what the numbers are.
- (checker) `book/src/ch11_01.tex:213-215`: "which leaves its order of magnitude unchanged but moves that of F + CH4 from about a half to 0.29": "that of" can be read as "the order of magnitude of F + CH4"; "the steric factor of F + CH4" is clearer.
- (checker) As the translator noted (`english_issues.md` 1): "energetic collisions" in the 11.1 title, key idea and text means collisions above the threshold.
- (translator) **Source wording?** (`book/src/ch11_01.tex`, section title, key idea and about a dozen sentences; `ch11_01_practice.tex`, `ch11_01_solutions.tex`): "energetic collisions" means collisions whose energy along the line of centers exceeds the threshold, as the text defines. The pilot's external reading flagged the same phrase in 25.1 as ambiguous (energetic = vigorous). The Spanish writes *colisiones con energía suficiente* throughout (R43g). A 2.2 candidate: "collisions above the threshold" in the title and key idea.
- (translator) Added by the Chapter 11 fixer (2026-11-24), from the checker's "source wording?" list (`check_flags.md`); the Spanish already says the clearer thing in each case.
- (translator) **Source wording?** (`book/compute/ch11/ch11_02.py:520`, s112-fig3-long): "The simulation used 10 and 25." names neither the quantities nor the units ($k_\mathrm{cat}[\mathrm{E}]_0$ in µmol L⁻¹ s⁻¹ and $K_\mathrm{M}$ in mmol L⁻¹); a screen-reader user cannot tell what the numbers are. The Spanish follows the English for now.
- (translator) **Source wording?** (`book/src/ch11_01.tex:213-215`): "moves that of F + CH4 from about a half to 0.29": "that of" can be read as "the order of magnitude of F + CH4"; "the steric factor of F + CH4" is clearer. The Spanish (E3) now says *el factor estérico de F + CH4*.

## Chapter 12 (`checks/ch12/`)

- (checker) `book/src/ch12_01.tex:215`: "while the smaller heat capacity costs a factor of \val{s121-he-fc}" (0.599): neither multiply nor divide is said (the pilot's "costs a factor"). Agree with the translator's `english_issues.md`.
- (checker) `book/src/ch12_02_solutions.tex:155-156`: "their encounters are about three times more frequent than $8RT/(3\eta)$ suggests": "three times more" can be read as 3 or 4 times, and "three" is typed for the computed \val{s122-c3-fac} (R1). Candidate: "about \val{s122-c3-fac} times as frequent as".
- (translator) book/src/ch12_01.tex:215 — "while the smaller heat capacity costs a factor of \val{s121-he-fc}" (0.599) — source wording? "Costs a factor" with a factor below 1 does not say whether the conductivity is multiplied or divided (the pilot's "costs a factor" pattern, R43c). Meant: the conductivity is multiplied by 0.599. Candidate for 2.2: "while the smaller heat capacity multiplies it by \val{s121-he-fc}". — "mientras que la menor capacidad calorífica reduce la conductividad, multiplicándola por el factor 0.599"

## Chapter 13 (`checks/ch13/`)

- (checker) `book/src/ch13_02.tex:73` and `ch13_02_solutions.tex` (challenge rjlimit, last sentence): "far in the infrared" for wavelengths from 13.3 µm, which is mid-infrared by the usual ranges; "at long infrared wavelengths" would not be read as the named far-infrared region. Wording only; the numbers are right.
- (translator) From English 2.1 (`book/src` at 0130b9a0). No source error found (no wrong sign, mislabeled figure or number that contradicts the text). No "source wording?" flag either: where the English is idiomatic ("runs away", "starve the short waves that classical physics overfeeds", "frozen out"), the Spanish states the meaning the section supports.
- (translator) ## Added by the fixer (2026-11-24, from check flags E2, E3 and "Source wording?")

## Chapter 14 (`checks/ch14/`)

- (checker) `book/src/ch14_01.tex:107`: "the energy levels that Eq. 14.1 gives for the hydrogen atom": Eq. 14.1 is one-dimensional; the hydrogen atom needs its three-dimensional form (translator's item 1; confirmed).
- (checker) `book/src/ch14_04.tex:305`: "placed in a mixture of the plane waves": *mixture* is a statistical mixture in quantum mechanics; the state of Example 14.3 is a superposition (translator's item 2; the Spanish says *superposición*).
- (checker) `book/src/ch14_03.tex:115`: "it returns −ħk e^{−ikx}, the momentum of a particle …": the apposition makes the function the momentum (R43f; translator's item 4; the Spanish says *cuyo factor es el momento*).
- (checker) `book/src/ch14_02.tex:136` and `ch14_02_solutions.tex` (chl-ch14-bor-sum): "the constant comes out of the integral squared" can be read as "the squared integral"; "comes out of the integral as its square" would be unambiguous (E2-E3).
- (translator) Translator es_tr14, 2026-11-24. Read `book/src/ch14_*.tex` at commit 0130b9a0 (identical in Chapter 14 to v2.0, which the pilot read for 14.1). No error in numbers, signs, conditions or cross-references found. Items translated by their meaning, as R43c asks; each is a "source wording?" candidate for English 2.2, not a fix.

## Chapter 15 (`checks/ch15/`)

- (checker) `book/src/ch15_02.tex:340`: "the amplitude falls roughly by the factor e^{−κd}": falling by a factor below 1 is loose (falling by a factor f usually means dividing by f); "is multiplied by the factor e^{−κd}" would be exact (as pilot S25-1; E11).
- (checker) `book/src/ch15_03_practice.tex:59-61` and `ch15_03_solutions.tex:139`: *a* is the Gaussian width there but the exponent constant μω/(2ħ) in Derivation 15.x (`ch15_03.tex:204-248`) (translator's item 1, confirmed); a third *a* is the amplitude in the integral of `ch15_03_practice.tex:69` (`arcsin(x/a)`), and 15.2's corral caption uses *a* for a semi-major axis. Candidate: σ for the width, *x*<sub>tp</sub> in the integral.
- (checker) `book/src/ch15_01.tex:263`: "the quantum share departs from it by at most 1/(nπ)": "share" can be read as the second, oscillating term; "the quantum probability" would be unambiguous (E4).
- (translator) **source wording?** `book/src/ch15_03_practice.tex`, line 59–61 (challenge chl-ch15-osc-virial) and `ch15_03_solutions.tex`, line 210: the challenge calls the Gaussian width $a$, with $a^2=\hbar/(2\mu\omega)$, while Derivation 15.x in the same section (`ch15_03.tex`, lines 204–248, and the text after it) uses $a$ for the exponent constant of $\mathrm{e}^{-ax^2}$, $a=\mu\omega/(2\hbar)$. The two $a$ are different quantities (one is about the inverse square of the other). The challenge states its own definition, so nothing is wrong, but a student who uses the derivation's $a$ gets a wrong result. Candidate for English 2.2: call the width $\sigma$, as Eq. 14.x does. Spanish keeps $a$, as the English.
- (translator) **source wording?** (added by the Ch. 15 fixer, es_fix15, 2026-11-24, on the orchestrator's ruling that this is an English source item; no symbol changed in Spanish). The symbol $a$ has three meanings in Chapter 15, beyond item 1: the exponent constant $\mu\omega/(2\hbar)$ of Derivation 15.x (`ch15_03.tex`, lines 204–248), the Gaussian width of the challenge chl-ch15-osc-virial (`ch15_03_practice.tex`, 59–61; `ch15_03_solutions.tex`, 139), and the classical amplitude in the integral with $\arcsin(x/a)$ (`ch15_03_practice.tex`, 69); 15.2's corral caption also uses $a$ for a semi-major axis. Candidate for English 2.2 (checker, `check_flags.md`): $\sigma$ for the width, $x_\mathrm{tp}$ in the integral.
- (translator) **source wording?** `book/src/ch15_02.tex`, line 340: "the amplitude falls roughly by the factor $\mathrm{e}^{-\kappa d}$": falling by a factor below 1 is loose; "is multiplied by" would be exact (flag E11; the Spanish says *disminuye, multiplicándose por*).
- (translator) **source wording?** `book/src/ch15_01.tex`, line 263: "the quantum share departs from it by at most 1/(nπ)": "share" can be read as the oscillating second term; "the quantum probability" is unambiguous (flag E4; the Spanish says *la probabilidad cuántica*).

## Chapter 16 (`checks/ch16/`)

- (checker) `book/src/ch16_02.tex:332` "a real one multiplies it by a function of the distance": in a passage about the complex function x + iy, "real" invites the reading "real-valued". "an acceptable one" or "an actual wavefunction" would say what is meant. (Spanish E1.)
- (checker) `book/src/ch16_02.tex:295` "Only the two first derivatives survive": "the two first-order derivatives" or "the two terms with first derivatives" is unambiguous. (Spanish E2.)
- (checker) The translator's `english_issues.md` item 2 (the three bands "strong, weaker, weakest") is noted; the Spanish *intensa, débil, más débil* reads correctly and needs no change.
- (translator) **ch16_01.tex:394-400** "strong", "weaker", "weakest" band: in a list of three, "weaker" is ambiguous in translation (rendered *débil*; notes item 2). "Source wording?" only if other editions meet the same problem.

## Chapter 17 (`checks/ch17/`)

- (checker) `book/src/ch17_03.tex:333-334`: "the spin–orbit energy ends up smaller than the binding energy by a factor of order α², about 5 × 10⁻⁵": a factor below 1 cannot make a quantity "smaller by" it; "is a fraction of order α² of the binding energy" says what is meant. Spanish proposal E6 states the meaning.
- (checker) `book/src/ch17_02.tex:425, 427` (translator's english_issues 1): `\mathrm{e}^{-Zr/2a_0}` where the rest of the chapter writes `-Zr/(2a_0)`.
- (checker) `book/compute/ch17/ch17_02.py:438` (s172-f1-long): "in units of one over pi times the Bohr radius cubed" is ambiguous read aloud; "one over the product of pi and the Bohr radius cubed".
- (translator) **source wording? (minor)** `book/src/ch17_02.tex`, Eq. `eq-ch17-orb-real` (lines 425 and 427): the exponent is written `\mathrm{e}^{-Zr/2a_0}`, while every other place in the chapter writes `\mathrm{e}^{-Zr/(2a_0)}`. Read literally, `Zr/2a_0` could be taken as `(Zr/2)a_0`. The Spanish keeps the English equation unchanged (R1, R43c); a candidate for English 2.2.
- (translator) **source wording?** (added by the Chapter 17 fixer, 2026-11-24, from check flag E6) `book/src/ch17_03.tex:333-334`: "the spin–orbit energy ends up smaller than the binding energy by a factor of order α², about 5 × 10⁻⁵". A factor below 1 cannot make a quantity "smaller by" it; "is a fraction of order α² of the binding energy" says what is meant. The Spanish states that meaning (*acaba siendo, respecto de la energía de enlace, una fracción del orden de α²*; R43c, R43d: *menor en un factor de n* only for n > 1). A candidate for English 2.2.

## Chapter 18 (`checks/ch18/`)

- (checker) `book/src/ch18_02.tex:155-156`: "the two electrons repel each other on average as strongly as two point charges a distance 8a₀/(5Z) apart": what is equal is the average repulsion energy, not the strength (force); "have the same average repulsion energy as" would be exact (E9).
- (checker) `book/src/ch18_03.tex:178-179` ("the second although …"): as the translator reported in `english_issues.md`.
- (translator) Source wording? `book/src/ch18_03.tex:178-179`: "The same holds for β(1)β(2) and for [α(1)β(2)+β(1)α(2)]/√2, the second although each of its terms has opposite values of m_s." "The second" means the second of the two functions named in this sentence, but the paragraph has just listed three spin parts, so a reader may count α(1)α(2) as the first. The Spanish says *en este último caso* ("in the latter case"). Candidate for English 2.2: "the latter although …".
- (translator) Added by the fixer (2026-11-24), from the checker's "Source wording?" list (`check_flags.md`):
- (translator) Source wording? `book/src/ch18_02.tex:155-156`: "the two electrons repel each other on average as strongly as two point charges a distance 8a₀/(5Z) apart". What is equal (Eq. 18.8) is the average repulsion energy, not the force; "have the same average repulsion energy as" would be exact. The Spanish now says *tienen en promedio la misma energía de repulsión que* (flag E9). Candidate for English 2.2.

## Chapter 19 (`checks/ch19/`)

- (checker) `book/src/ch19_04.tex:108-109` and `:365`: "the lower atom" for the atom whose orbital lies lower; the section defines B that way at line 41, but "lower atom" alone is loose (E39, E42).
- (checker) `book/src/ch19_01.tex:155-156`: "with the elements in their reference states at zero" in an example set at 0 K can be read as "at zero kelvin"; "with zero enthalpy of formation for the elements in their reference states" (E2).
- (checker) `book/src/ch19_03.tex:239-240`: "B2 holds its atoms X times as strongly" means the ratio of the dissociation energies (translator's item 3, confirmed; the Spanish states the ratio).
- (translator) Translator of Chapter 19 (Claude Opus 5.5, high effort), job es_tr19, 2026-11-24. No source error found; the Spanish translates what the English says. Wording notes for the English 2.2 candidate list (R43c, "source wording?"):
- (translator) `ch19_03.tex` table note (line 217) and `ch19_03_practice.tex` line 34: "rounded to \SI{10}{kJ/mol}" and "rounds it to the nearest 10 kJ/mol". The first can be read as "rounded to the value 10 kJ/mol". The Spanish says "redondeados al múltiplo de 10 kJ/mol más cercano" in both places. Source wording?
- (translator) `ch19_03.tex` line 239–240: "B2 holds its atoms X times as strongly" means the ratio of the dissociation energies (`tab-ch19-dia-order`). The Spanish states it plainly ("la energía de disociación del B2 es X veces la del F2"). Source wording?
- (translator) Added by the Chapter 19 fixer (Claude Opus 5.5, high effort), job es_fix19, 2026-11-24, from the checker's "Source wording?" list (`check_flags.md`):
- (translator) `ch19_04.tex` lines 108-109 and 365: "the lower atom" for the atom whose orbital lies lower; the section defines B that way at line 41, but "lower atom" alone is loose. The Spanish says "el átomo cuyo orbital está más bajo" (E39, E42). Source wording?
- (translator) `ch19_01.tex` lines 155-156: "with the elements in their reference states at zero" in an example set at 0 K can be read as "at zero kelvin"; "with zero enthalpy of formation for the elements in their reference states" would be plain. The Spanish says "tomando como cero la entalpía de los elementos en sus estados de referencia" (E2). Source wording?

## Chapter 20 (`checks/ch20/`)

- (checker) `book/src/ch20_04.tex:147-148`: "the square brackets mark a functional, a number computed from a whole function": the apposition calls the functional a number (it is the rule that turns a function into a number). The Spanish keeps the English.
- (checker) The translator's three items in `checks/ch20/english_issues.md` (20.3:113-114 "shrinks by a factor of about 0.07"; 20.1 solutions:44-45 "emptied orbital"; 20.1:168-169 the referent of "which") stand; the checker agrees with all three.
- (translator) From English 2.1 (`book/src` at 0130b9a0). No source error found (no wrong sign, mislabeled figure or number that contradicts the text). Three places where the English wording is loose; the Spanish states the meaning the section supports (R43c), and each goes to the English 2.2 candidate list as "source wording?".
- (translator) Source wording? `book/src/ch20_03.tex:113-114`: "its distance from the converged value shrinks by a factor of about 0.07 (s203-it-fac) ... in each round". "Shrinks by a factor of" a number below 1 is loose (falling by a factor f usually means dividing by f). Spanish: *disminuye en cada ciclo, multiplicándose por un factor de aproximadamente* 0.07 (R43d row "falls by the factor f").
- (translator) Source wording? `book/src/ch20_01_solutions.tex:44-45` (prc-ch20-hyb-ion): "how the energy of the emptied orbital changes on bending". Only one of its two electrons is removed. Spanish: *la energía del orbital del que procede el electrón*.
- (translator) Source wording? `book/src/ch20_01.tex:168-169`: "the sum and difference of 1b1 and the outward combination of 2a1 and 3a1, which the spectrum sees at different energies": "which" can attach to the two lone pairs or to 1b1 and 3a1 (the spectrum sees 1b1 and the a orbitals, not the outward combination). Spanish keeps the relative clause after the same nouns, as ambiguous as the English.

## Chapter 21 (`checks/ch21/`)

- (checker) `book/src/ch21_02.tex:274-275` "perpendicular to the principal axis or the molecule's only symmetry element besides E": parses also as "perpendicular to [the axis or the only element]"; e.g. "whether it is perpendicular to the principal axis or is the molecule's only symmetry element besides E".
- (checker) `book/src/ch21_01.tex:290-292` "The rare groups … are chiral too": molecules of those groups are chiral, not the groups (the translator's english_issues item 1).
- (checker) `book/src/ch21_01.tex:246-247` "reverses the part of a vector perpendicular to the plane": "the component of a vector that is perpendicular to the plane" would remove the attachment ambiguity (minor).
- (translator) **ch21_01.tex:290-292** "The rare groups with several high-order axes and no mirror plane ... are chiral too": groups are not chiral, molecules of those groups are. Translated as the English has it (*son también quirales*); "source wording?" only.
- (translator) **ch21_02.tex:274-275** "perpendicular to the principal axis or the molecule's only symmetry element besides E" (checker, "source wording?" 1): parses also as "perpendicular to [the axis or the only element]". Suggested for English 2.2: "whether it is perpendicular to the principal axis or is the molecule's only symmetry element besides E". The Spanish now says *sea porque es perpendicular al eje principal, sea porque es el único elemento de simetría* (fixer, E4).
- (translator) **ch21_01.tex:246-247** "reverses the part of a vector perpendicular to the plane" (checker, "source wording?" 3, minor): "the component of a vector that is perpendicular to the plane" removes the attachment ambiguity. The Spanish now reads *invierte, en todo vector, la componente perpendicular al plano* (fixer, E16).
- (translator) Checker's "source wording?" 2 ("the rare groups ... are chiral too") is item 1 above.

## Chapter 22 (`checks/ch22/`)

- (checker) book/src/ch22_01.tex:346: "only the value of the exponential at u = 0, 1, and its slope there, −1" reads as "at u = 0 and 1"; "at u = 0, which is 1," is unambiguous (E9).
- (checker) book/src/ch22_01.tex:100–102: the closing "while the dashed line … marks no level of the molecule" does not fit the anti-Stokes sentence it ends (translator's note; confirmed).
- (checker) book/src/ch22_04.tex:104–105: "(B̃₁ − B̃₀)J², which is negative and grows with J": it grows in magnitude (translator's note; confirmed, E37).
- (checker) book/compute/ch22/ch22_03.py, s223-fig2-long template: "Forty points" and "all forty" are typed number words. They would not follow a change in the fit range (R1). The Spanish copies them as "Cuarenta".
- (translator) book/src/ch22_01.tex:100-102 — source wording? — "…emerges with more energy than it brought, while the dashed line in Figure 22.1 marks no level of the molecule." The "while" clause is unrelated to the anti-Stokes case it is attached to (it repeats the caption). Translated literally ("mientras que la línea discontinua…"); an English 2.2 candidate could make it a separate sentence.
- (translator) book/src/ch22_04.tex:104-105 — source wording? — "(B̃₁ − B̃₀)J², which is negative and grows with J": it grows in magnitude. Translated literally.
- (translator) book/src/ch22_01.tex:346 — source wording? — "only the value of the exponential at u = 0, 1, and its slope there, −1" reads as "at u = 0 and 1"; "at u = 0, which is 1," is unambiguous. Spanish now "en $u=0$, que es 1," (checker E9, fixer es_fix22).
- (translator) book/compute/ch22/ch22_03.py, s223-fig2-long template — source wording? (R1) — "Forty points" and "all forty" are typed number words that would not follow a change in the fit range; the Spanish copies them as "Cuarenta" (checker, fixer es_fix22).

## Chapter 23 (`checks/ch23/`)

- (checker) `book/src/ch23_02.tex:352`: "The efficiency changes between about half and twice $R_0$" names the efficiency where the range is one of distances ("changes over distances between about half and twice $R_0$").
- (checker) `book/src/ch23_02.tex:61-63`: "the forces that couple two states without light act on the charges of the electrons as well" leaves implicit the point (these forces, like light, act only on the charges and so cannot flip a spin).
- (checker) The translator's note on `ch23_02.tex:162-163` ("falls by the factor e"): agreed, no change needed.
- (translator) One wording note, not an error (R43c "source wording?"):

## Chapter 24 (`checks/ch24/`)

- (checker) `book/src/ch24_01.tex:87-90` (caption of Table 24.1), the translator's item: "shift each frequency slightly, by tens of parts per million for 1H". This holds for the shielding relative to a bare nucleus (water 25.7 ppm, 24.2), but a reader who compares it with the δ scale (about 10 ppm for protons, Table 24.2) reads it as the spread of shifts. "by some tens of parts per million (the shielding; shifts relative to TMS span about 10 ppm for 1H)" or similar would remove the ambiguity. This is wording, not an error.
- (checker) `book/src/ch24_03.tex:151-152`: "cannot be told apart from frequencies closer than about 1/T2" is elliptical ("closer to it than"); the Spanish proposal of E18 states the meaning.
- (translator) book/src/ch24_01.tex:88-89 (table caption) — source wording? — "The electrons of a molecule shift each frequency slightly, by tens of parts per million for 1H" — Proton chemical shifts span about 10 ppm (Table 24.2); "tens of ppm" fits the shielding itself (25.7 ppm for water, 24.2), not the spread of shifts. Translated as written ("en decenas de partes por millón"); for the English 2.2 candidate list.

## Chapter 25 (`checks/ch25/`)

- (checker) `book/src/ch25_04.tex:398-399`: "In between lies a peak, the Schottky heat capacity, also called the two-level heat capacity." The apposition names the peak itself the heat capacity; the peak is usually the Schottky anomaly (term base 25.04, context column). Candidate: "In between lies a peak, the Schottky anomaly; the contribution itself is the Schottky, or two-level, heat capacity."
- (checker) `book/src/ch25_03.tex:115`: "make $\Lambda$ shorter, in proportion to $(mT)^{-1/2}$" says the shortening, not $\Lambda$, is proportional. Candidate: "make $\Lambda$ shorter, since $\Lambda$ is proportional to $(mT)^{-1/2}$".
- (checker) The translator's `english_issues.md` items (25.1 lines 9, 16/279, 127, 346-348, 421) stand; the Spanish states the meaning in each, as R43c asks.
- (translator) book/src/ch25_01.tex:16, 279 — "whose number of microstates falls by the factor exp(−Δε/(k_BT))" — source wording? (pilot S25-1) A fall "by" a factor below 1 does not say multiply or divide. Candidate: "is multiplied by the factor …". — *disminuye, multiplicándose por el factor …*
- (translator) book/src/ch25_01.tex:346-348 — "A step of one k_BT costs the factor 2.72" — source wording? (external reading) The quantity and the direction are left to the reader. Candidate: "each k_BT the surroundings give up divides their count by 2.72". — *en un salto de un k_BT el número de microestados del entorno se divide por el factor 2.72*
- (translator) book/src/ch25_01.tex:9 — "the share of energetic collisions" — source wording? (external reading) Meant: collisions above the threshold energy. — *colisiones con energía suficiente*
- (translator) book/src/ch25_01.tex:421 — "none of its four lowest populations" — source wording? (external reading) Reads as the four smallest populations; meant: the populations of the four lowest levels. — *la población de ninguno de sus cuatro niveles más bajos*
- (translator) book/src/ch25_01.tex:127 — "seven whole molecules cannot follow a smooth curve" — source wording? "whole molecules" = integer populations. — *con solo siete moléculas las poblaciones, que son números enteros, no pueden seguir una curva suave* (fixer, E2)
- (translator) book/src/ch25_04.tex:398-399 — "In between lies a peak, the Schottky heat capacity, also called the two-level heat capacity." — source wording? (checker es, ch25) The apposition names the peak itself the heat capacity; the peak is usually the Schottky anomaly. Candidate: "In between lies a peak, the Schottky anomaly; the contribution itself is the Schottky, or two-level, heat capacity." — as the English
- (translator) book/src/ch25_03.tex:115 — "make Λ shorter, in proportion to (mT)^(−1/2)" — source wording? (checker es, ch25) Says the shortening, not Λ, is proportional. Candidate: "make Λ shorter, since Λ is proportional to (mT)^(−1/2)". — as the English

## Chapter 26 (`checks/ch26/`)

- (checker) `book/src/ch26_01.tex:116–118`: "differentiating the sum gives −⟨E²⟩" (the factor 1/Q is meant); already listed by the translator in `english_issues.md`. Confirmed: the sentence is right only with 1/Q in mind.
- (checker) `book/src/ch26_01.tex:13`: "a real gas, however, is a crowd" uses the book's term "real gas" for an actual gas; already listed by the translator. Confirmed.
- (checker) `book/src/ch26_02_practice.tex:58–60`: "their rotational temperatures X, Y, and Z K, and their vibrational temperatures, … and above, keep every molecule in v=0" can be read with both sets of temperatures as the subject of "keep" (the cause of E14).
- (translator) ch26_01.tex:13 — source wording? — "a real gas, however, is a crowd" — "real gas" here means an actual gas, not a non-ideal one, which the book's own term "real gas" names (Section 1.3) — *en un gas, en cambio, las moléculas forman una multitud*
- (translator) ch26_01.tex:116-118 — source wording? — "differentiating the sum gives −⟨E²⟩" — strictly the derivative of the sum times 1/Q gives −⟨E²⟩; the sentence reads correctly only with the factor 1/Q of the product rule in mind — translated as written

## Chapter 27 (`checks/ch27/`)

- (checker) `book/src/ch27_01.tex:393–394`, "each of methane's four hydrogen atoms can be met with the hydrogen of OH in any of three positions": the agent is implicit and "met with the hydrogen" invites the misreading of E2 (the translator's `english_issues.md` item 1 agrees). Candidate: "OH can attack each of methane's four hydrogen atoms with its own hydrogen in any of three positions about the C–H–O line".
- (checker) `book/src/ch27_02.tex:25`, "Tunneling can exceed this limit": tunneling lets the isotope effect exceed the limit; the subject is the process, not the ratio. Candidate: "With tunneling, the ratio can exceed this limit".
- (checker) `book/src/ch27_01.tex:222`, "an energy divided by an energy times a time": the grouping (energy × time) is left to the reader. Candidate: "an energy divided by the product of an energy and a time".
- (translator) **Source wording?** (`book/src/ch27_01.tex`, example 27.x, "each of methane's four hydrogen atoms can be met with the hydrogen of OH in any of three positions"): "met with" leaves the subject implicit (the OH radical attacks each H atom of methane, with its own H in one of three positions). The Spanish says *cada uno de los cuatro átomos de hidrógeno del metano puede ser atacado con el hidrógeno del OH en cualquiera de tres posiciones*. A 2.2 candidate: "each of methane's four hydrogen atoms can be attacked with the hydrogen of OH in any of three positions".
- (translator) ## Added by the fixer (es_fix27, 2026-11-24), from the checker's "Source wording?" list
- (translator) **Source wording?** (`book/src/ch27_01.tex:393–394`; checker, agreeing with item 1): the agent is implicit and "met with the hydrogen" invites the misreading the Spanish had (checker E2, now fixed to *atacado por el OH, con el hidrógeno de este en …*). Checker's 2.2 candidate: "OH can attack each of methane's four hydrogen atoms with its own hydrogen in any of three positions about the C–H–O line".
- (translator) **Source wording?** (`book/src/ch27_02.tex:25`, "Tunneling can exceed this limit"): tunneling lets the isotope effect exceed the limit; the subject is the process, not the ratio. Candidate: "With tunneling, the ratio can exceed this limit".
- (translator) **Source wording?** (`book/src/ch27_01.tex:222`, "an energy divided by an energy times a time"): the grouping (energy × time) is left to the reader (checker E21, Spanish now names the product). Candidate: "an energy divided by the product of an energy and a time".
