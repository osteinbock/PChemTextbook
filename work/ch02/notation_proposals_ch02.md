# Notation proposals, Chapter 2 (batch for the Part I editor)

Collected by the chapter reader on November 11, 2026, from the merged text (`book/src/ch02_0*.tex`)
and the five writer notes (`work/ch02/02-0N/draft/writer_note.md`). Format of `spec/notation.md`
§9. Symbols already decided in `spec/notation.md` §3 (*p*<sub>ex</sub>, *q*<sub>rev</sub>,
*w*<sub>rev</sub>, subscripts i and f, *q*<sub>*V*</sub>, *q*<sub>*p*</sub>, *γ*, *α*,
*κ*<sub>*T*</sub>, *μ*<sub>JT</sub>) are not repeated. Nothing in `spec/` was edited.

## A. Symbols the chapter now prints and that need a decision

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *τ* | reduced temperature *T*/(1000 K) in heat-capacity fits (Eq. for *C*<sub>*p*,m</sub>, Table of coefficients, Example on CO<sub>2</sub>); also wanted for Kirchhoff's law in Section 3.3 | 2.3 | proposed (already in §9); printed in 2.3 |
| *c*<sub>0</sub>, *c*<sub>1</sub>, *c*<sub>2</sub>, *c*<sub>3</sub>, *c*<sub>−2</sub> | coefficients of *C*<sub>*p*,m</sub> = *c*<sub>0</sub> + *c*<sub>1</sub>*τ* + *c*<sub>2</sub>*τ*² + *c*<sub>3</sub>*τ*³ + *c*<sub>−2</sub>/*τ*² (NIST Shomate A–E); subscript = power of *τ*. Avoids *a*, *b* (van der Waals) and the NIST letters (*A*, *B*, *C*, *D*, *E* all collide). Residual: *c* is the speed of light (Part III), *c*<sub>B</sub> concentration (always with a species label) | 2.3 | proposed (already in §9); printed in 2.3 |
| *π*<sub>*T*</sub> | internal pressure, (∂*U*/∂*V*)<sub>*T*</sub>, always with the subscript *T* (IUPAC usage); distinct from osmotic pressure *Π* (Chapter 7) and the constant π. Needed again in Section 5.2 | 2.5 | proposed; printed in 2.5 (Eq. dep-du, dep-cpcv) |
| đ*q*, đ*w* | inexact differentials, now used in 2.5 (d*U* = đ*q* + đ*w*). Listed in §3 as provisional with δ*q* as the alternative: decide the glyph, and add a `\dbar` macro to both wrappers (2.5 types `\text{đ}`) | 2.1, 2.2, 2.5 | provisional in §3; decision needed before Chapter 4 |
| *C* (no subscript) | heat capacity under unstated conditions, used once to introduce *q* = *C*Δ*T*. Collides with the third virial coefficient *C* (Section 1.3); they never meet in one section | 2.3 | proposed (list in §8 collisions) |
| *U*<sub>m</sub>, *H*<sub>m</sub>, Δ*H*<sub>m</sub> | molar internal energy, molar enthalpy, molar enthalpy change, by the general subscript-m rule; printed in 2.3 (figure, Eq. dh-poly) and 2.5 ((∂*H*<sub>m</sub>/∂*p*)<sub>*T*</sub>) | 2.3, 2.5 | proposed (for completeness) |

## B. Quantities the chapter writes in words, for which a symbol may be wanted later

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| (none; words) | inversion temperature (2.5 writes it in words throughout; Section 5.2 may want *T*<sub>inv</sub>, upright subscript) | 2.5 | open: keep words, or adopt *T*<sub>inv</sub> |
| *I* | electric current (2.1 writes electrical work as "voltage times current times time") | 2.1 | proposed, only if a later chapter needs it (Chapter 9) |
| *P* | power | 2.1 | proposed, only if needed |
| *t* | time (now only in *t*<sub>1/2</sub>) | 2.1 | proposed, only if needed (Part II will) |
| Δ*φ* | electric potential difference (*V* would collide with volume) | 2.1 | proposed, only if needed; Chapter 9 uses *E* for the cell potential |
| (none; words) | piston area (spelled out to avoid Helmholtz *A*) | 2.2 | no symbol needed |
| (none; words) | altitude, acceleration of gravity, density in the rising-air case (*z*, *g*, *h* all taken); 2.4 uses pressure ratios and altitudes in words | 2.4 | no symbol needed in Chapter 2 |

## C. Notes on generic letters in Math notes (no decision needed unless the editor wants a rule)

- Section 2.5 uses *x*, *y*, *z* and *f* in its Math notes on partial derivatives. *f* is also
  fugacity (§3), in a different chapter, so the collision rule allows it.
- Section 2.4's Math note writes e<sup>ln *A*</sup> = *A* and ln *A* = ln *B* with *A*, *B* generic;
  *A* is the Helmholtz energy and *B* the second virial coefficient in Part I. Allowed by §8, but
  *x*, *y* would match 2.5 (flag C14 in `work/ch02/flags_chapter.json`). A one-line rule in §8,
  "Math notes use *x*, *y*, *z*, *f* as generic variables", would settle it for later chapters.
- ∮ (closed-path integral) appears in 2.1's Math note and E2 sys-cycle; it is an operator, not a
  quantity symbol.
