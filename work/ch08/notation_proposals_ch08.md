# Chapter 8 notation proposals (batch for the Part I editor)

Chapter reader, 2026-11-13. Collected from the merged text (`book/src/ch08_*.tex`, with exercises and
solutions) and the four writer notes (`work/ch08/08-0N/draft/writer_note.md`). Every form below is
used in the merged chapter as listed; none is yet in `spec/notation.md` §3 or §8. Format of
`spec/notation.md` §9. Forms already proposed in the Chapter 7 batch (`work/ch07/notation_proposals_ch07.md`)
are listed once at the end, with where Chapter 8 uses them.

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *G*(*ξ*) | Gibbs energy of a reacting mixture as a function of the extent of reaction (functional form, as Chapter 6's *p*\*(*T*)) | 8.1 | proposed |
| Δ*G* (no subscript) | finite change in the Gibbs energy of the whole mixture between two states, contrasted once with the derivative Δ<sub>r</sub>*G* (8.1, line 121) | 8.1 | proposed |
| Π<sub>B</sub> | product over the species of a reaction, read like Σ<sub>B</sub>; first use in the book in Eq. eq-ch08-rgk-q (an operator, not a quantity; listed so that later chapters explain it the same way) | 8.1 | convention |
| *K*<sub>p</sub>, *K*<sub>c</sub> | general chemistry's pressure and concentration ratios, upright subscripts, used only in the paragraph that relates them to *K* (8.1, "What the equilibrium constant refers to"); never working symbols | 8.1 | proposed |
| *K*<sub>*y*</sub> | quotient of the equilibrium mole fractions of a gas reaction, Π<sub>B</sub>*y*<sub>B</sub><sup>*ν*<sub>B</sub></sup> = *K*(*p*/*p*°)<sup>−Δ*ν*<sub>g</sub></sup>; italic *y* because it names the mole fraction; not a thermodynamic constant | 8.2 | proposed |
| *K*(*T*), *K*(*T*<sub>1</sub>), *K*(*T*<sub>2</sub>) | equilibrium constant at a stated temperature (functional form; avoids subscripts that look like *K*<sub>a</sub>, *K*<sub>b</sub> and 8.4's reaction labels *K*<sub>1</sub>, *K*<sub>2</sub>) | 8.2 | proposed |
| Δ<sub>r</sub>*V* | reaction volume, change of volume per mole of reaction (follows the Δ<sub>r</sub> convention; 5.3 said "reaction volume" in words) | 8.2 | proposed |
| *u* | local dummy variable *u* = 1/*T* in the chain-rule Math note of 8.2 | 8.2 | proposed (local) |
| *y*<sub>B</sub> for any gas mixture | §3 lists *y*<sub>B</sub> as "mole fraction in a vapor"; Chapter 8 (like 1.1) uses it for every reacting gas mixture, and *x*<sub>B</sub> only for a liquid (8.1, water in a dilute solution) | 8.1, 8.2, 8.4 | clarifies §3 |
| *K*<sub>a</sub>, *K*<sub>b</sub>, *K*<sub>w</sub>, *K*<sub>sp</sub> | acid ionization constant, base ionization constant, ion product of water, solubility product; upright descriptive subscripts; each a thermodynamic *K* in activities. Collision: *K*<sub>b</sub> is also 7.3's ebullioscopic constant (Chapter 7 batch); the two never meet in one section | 8.3 (8.4 exercises) | proposed |
| p*K*<sub>a</sub>, p*K*<sub>b</sub>, p*K*<sub>w</sub>, p*K*<sub>sp</sub>, pH, pOH, pMg | upright p for the operator −log<sub>10</sub>; pH = −log<sub>10</sub> *a*<sub>H<sup>+</sup></sub>, pMg likewise for Mg<sup>2+</sup>. Collision: italic *p* pressure (both appear in the blood box; the upright p keeps them apart) | 8.3, 8.4 | proposed |
| H<sup>+</sup>(aq) | the hydrated proton, standing for H<sub>3</sub>O<sup>+</sup> and larger clusters; with Δ<sub>f</sub>*H*° = Δ<sub>f</sub>*G*° = *S*° = 0 by convention (8.3); Chapter 9 follows it | 8.3 | convention |
| Δ<sub>r</sub>*G*′°, Δ<sub>f</sub>*G*′°, Δ<sub>r</sub>*H*′°, Δ<sub>r</sub>*S*′°, Δ<sub>r</sub>*G*′, *K*′ | transformed (biochemical) standard quantities at stated pH, pMg and ionic strength, and the reaction Gibbs energy and apparent equilibrium constant on that scale; the prime marks a transformed quantity, not a derivative (IUBMB–IUPAC). **Decision needed:** 8.3's blood box also writes p*K*′ for the clinical apparent constant of CO<sub>2</sub>/HCO<sub>3</sub><sup>−</sup>, which is not a transformed quantity (flag C13). Keep the prime for transformed quantities only and name the clinical constant in words, or give it another mark | 8.3 | proposed, decision needed |
| quotient without H<sup>+</sup> | 8.3's text writes *Q*/*a*<sub>H<sup>+</sup></sub><sup>*n*</sup>; its solutions write a bare *Q* for the same quotient (flag C14). Either keep the explicit form everywhere or adopt *Q*′ (which inherits the decision on the prime above) | 8.3 | decision needed |
| [B] in units of *c*° | amount concentration divided by *c*°, as used in the Henderson–Hasselbalch equation and the biochemistry part (§3 lists [B]; the "in units of *c*°" reading is new) | 8.3 | clarifies §3 |
| *c*<sub>HA</sub>, *b*<sub>acid</sub> | concentration (8.3) and molality (8.4, problem "acetic") of the acid as made up, before ionization | 8.3, 8.4 | proposed (local) |
| *x* | two local unknowns in consecutive sections: the concentration that ionizes in a weak-acid estimate (8.3, general chemistry's ICE variable) and the extent as a pure number, *x* = *ξ*/mol (8.4, after 1.4's *x* = *V*<sub>m</sub>/(L mol<sup>−1</sup>)). Collision: *x*<sub>B</sub> liquid mole fraction (§3). Accept both as local, or write *ξ*/mol in 8.4 (flag C15) | 8.3, 8.4 | decision needed |
| *n*<sub>B</sub>(0) | amount of B at *ξ* = 0 (functional form; not *n*<sub>B,0</sub> or *n*<sub>B,i</sub>, because i and f mean initial and final states of a process) | 8.4 | proposed |
| *ξ*<sub>1</sub>, *ξ*<sub>2</sub>; *K*<sub>1</sub>, *K*<sub>2</sub>; Δ<sub>r</sub>*G*<sub>1</sub>°, Δ<sub>r</sub>*G*<sub>2</sub>°; *ν*<sub>B,1</sub>, *ν*<sub>B,2</sub> | extents, constants, standard reaction Gibbs energies and stoichiometric numbers of simultaneous reactions, upright numerals as reaction labels in the order the text numbers the reactions | 8.4 | proposed |
| *φ*<sub>B</sub> | fugacity coefficient of B in a mixture (5.4's *φ* with a species label, `\varphi`) | 8.4 | proposed |
| *K*<sub>*φ*</sub> | Π<sub>B</sub>*φ*<sub>B</sub><sup>*ν*<sub>B</sub></sup>, the factor that multiplies the ideal-gas mole-fraction quotient at high pressure (Eq. eq-ch08-cmp-real) | 8.4 | proposed |
| *s* | local abbreviation *s* = (27*K*)<sup>1/2</sup>*p*/*p*° in the square-root reduction of the ammonia equation. Collision: none in Part I (*S* entropy is capital) | 8.4 | proposed (local) |
| *ξ*<sub>eq</sub> | equilibrium extent, proposed in the 8.1 and 8.4 packets; **not used** in the merged chapter | 8.1, 8.4 packets | withdraw |

**Already in the Chapter 7 batch, used in Chapter 8 as proposed there:**
*b*° and *c*° (8.1, 8.3, 8.4); superscript \* for a pure substance, *μ*<sub>A</sub>\*, *p*\* (8.1, 8.2);
*γ*<sub>±</sub>, *z*<sub>+</sub>, *z*<sub>−</sub>, *I*, *A*<sub>DH</sub> (8.3); *ν*<sub>+</sub>, *ν*<sub>−</sub> and
the bare *ν* = *ν*<sub>+</sub> + *ν*<sub>−</sub> as the exponent of *γ*<sub>±</sub> in Eq. eq-ch08-eqs-ksp
(8.3). The last depends on the Chapter 7 row marked "decision needed" (flag C25): if the bare *ν*
is renamed, Eq. eq-ch08-eqs-ksp changes with it. log<sub>10</sub> written `\log_{10}` (8.3 carries the
full Math note on the change of base that the Chapter 7 row anticipated).

Not proposed: *K*, *Q*, *ξ*, *ν*<sub>B</sub>, Δ*ν*<sub>g</sub> (3.1), *a*<sub>B</sub>, *γ*<sub>B</sub>,
*b*<sub>B</sub>, *f*, *φ* (§3), Δ<sub>r</sub>*G*, Δ<sub>r</sub>*G*° (§1 convention), *B* (§3), all already listed.
The degree of dissociation has no symbol (written in words, as the packets required).
