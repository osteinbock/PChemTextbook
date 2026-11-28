# Chapter 5 notation proposals, one batch for the part editor

Chapter reader, 2026-11-12. Collected from the merged text of Sections 5.1–5.4 (`book/src/ch05_0*.tex`,
exercises and solutions) and from the four writer notes (`work/ch05/05-0N/draft/writer_note.md`).
Rows are in the format of `spec/notation.md` §9. Nothing here is in `spec/notation.md` yet; the part
editor decides each row, and decided symbols move into §3.

## Proposed symbols

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *π*<sub>*T*</sub> | internal pressure, (∂*U*/∂*V*)<sub>*T*</sub> (`\pi_T`); not the number π and not the osmotic pressure *Π* | 2.5 (`\term`ed there), 5.2 | proposed |
| *w*<sub>nonexp</sub> | non-expansion work done **on** the system (electrical, muscle); the most a change can deliver is −*w*<sub>nonexp</sub> ≤ −Δ*G* (`w_\mathrm{nonexp}`) | 5.1 (packet's form; *w*<sub>e</sub> and *w*<sub>add</sub> rejected) | proposed |
| *w*<sub>exp</sub> | expansion work done on the system, *w* = *w*<sub>exp</sub> + *w*<sub>nonexp</sub> (`w_\mathrm{exp}`); used once, in Derivation 5.1 | 5.1 | proposed (decide with *w*<sub>nonexp</sub>) |
| Δ<sub>c</sub> | combustion, as a process subscript on Δ; used for Δ<sub>c</sub>*H*° since Chapter 3, extended in 5.1 to Δ<sub>c</sub>*G*°, Δ<sub>c</sub>*S*°, Δ<sub>c</sub>*A*°; missing from the §1 list of process subscripts | Ch. 3, 5.1 | proposed (add to §1) |
| Δ<sub>f</sub>*S*° | standard entropy of formation (compound minus elements, with their amounts) | 5.1 (text, E1) | proposed (follows §1) |
| Δ<sub>r</sub>*A* | reaction Helmholtz energy (Δ<sub>r</sub>*G* − Δ<sub>r</sub>*A* = Δ*ν*<sub>g</sub>*RT*) | 5.1 (text, P2) | proposed (follows §1) |
| *G*<sub>m</sub>° | standard molar Gibbs energy, at *p*° and the temperature of interest (`G_\mathrm{m}^\circ`; `\term`ed in 5.3) | 5.3, 5.4 | proposed (follows §1, §3) |
| *μ*<sub>B</sub>° | standard chemical potential, = *G*<sub>m</sub>° for a pure substance (`\mu_\mathrm{B}^\circ`) | 5.4 | proposed |
| *μ*<sub>B</sub><sup>id</sup> | chemical potential an ideal gas would have at the same *T* and *p* (superscript id of §1) | 5.4 | proposed |
| *μ*<sub>B</sub>(1), *μ*<sub>B</sub>(2) | chemical potential of B in region (or phase) 1 and 2: location in parentheses, species label kept; Chapter 6 plans *μ*<sub>B</sub>(l), *μ*<sub>B</sub>(g) in the same form | 5.4; Ch. 6 packets | proposed |
| *μ*<sub>N<sub>2</sub></sub>, *μ*<sub>H<sub>2</sub></sub>, *μ*<sub>CO<sub>2</sub></sub> | chemical potential of a named gas, formula as the label (used wherever the virial coefficient *B* is nearby, to avoid the *B* label/coefficient collision) | 5.4 | proposed (record the rule in §8 under *B*) |
| *φ* | fugacity coefficient, typeset `\varphi` (the curly form §3 prints) in both editions | 5.4 | confirm glyph |
| *p*′ | dummy variable of integration for pressure, ∫<sub>0</sub><sup>*p*</sup>(*Z* − 1)/*p*′ d*p*′; the prime is the same mark as in *B*′, *C*′ | 5.4 | editor's choice (alternative: the looser ∫(*Z* − 1)/*p* d*p*) |
| *T*<sub>sur</sub>, Δ*S*<sub>sur</sub>, Δ*S*<sub>tot</sub> | temperature and entropy change of the surroundings, total entropy change (plain Δ*S* is the system's) | Ch. 4 forms, used in 5.1, 5.2 | proposed with the Chapter 4 batch, if not already there |

## No new symbol (decisions to record)

- **Crossover temperature** (where Δ*G* = 0 with Δ*H*, Δ*S* constant): written in words; Eq. eq-ch05-gib-cross
  writes plain *T* = Δ*H*/Δ*S* (5.1). Never *T*<sub>c</sub> or a bare *T*\*.
- **Inversion temperature**: written in words, as in 2.5 (5.2). Never *T*<sub>i</sub>.
- **Generic Math-note letters** in 5.2: *x*, *y*, *z*, *M*, *N*, with no *f*, because *f* is the fugacity in 5.4.
- **One-off symbols defined in place**: *y* = (*Z* − 1)/*p* and *y*<sub>left</sub>, *y*<sub>right</sub> for the
  trapezoid integrand (5.4 Example and P1); *u*, *v* in the product rule (5.3 misconception box).
- **Superscript \*** for a pure substance: not used in Chapter 5; Chapter 6 needs it first (*p*\* for vapor
  pressure) and proposes it there.

## Drifts the chapter reader suggests removing rather than listing (flags C14, C15)

- *p*<sub>0</sub> for "a low pressure" and *f*<sub>0</sub> (5.4 Derivation and problem exr-ch05-fug-co2table): looks
  like *p*°; use *p*<sub>1</sub>, *f*<sub>1</sub>.
- Subscript i for a reference state of *U*(*S*, *V*) (5.2: *T*<sub>i</sub>, *V*<sub>i</sub>, *S*<sub>i</sub>): §3
  reserves i for "initial".
- *n*<sub>gas</sub>, Δ*n*<sub>gas</sub> in the solution of 5.1 P2, next to Section 3.1's Δ*ν*<sub>g</sub> for the same
  quantity: use Δ*ν*<sub>g</sub>.
