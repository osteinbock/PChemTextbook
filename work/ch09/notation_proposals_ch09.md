# Chapter 9 notation proposals (batch for the Part I editor)

Chapter reader, 2026-11-13. Collected from the merged text (`book/src/ch09_*.tex`, with exercises and
solutions) and the three writer notes (`work/ch09/09-0N/draft/writer_note.md`). Every form below is
used in the merged chapter as listed; none is yet in `spec/notation.md` §3 or §8. Format of
`spec/notation.md` §9. Forms already proposed in earlier batches (Chapters 1, 5, 7 and 8) are listed
once at the end, with where Chapter 9 uses them.

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| Cell diagram | single bar for a phase boundary, double bar for a salt bridge whose junction potential is taken as negligible, comma between species in one phase, oxidation at the left electrode, metals at the outer ends; typeset `\mathrel{|}` and `\mathrel{\|}`, split at a bar into two math pieces for 320 px reflow; the first diagram also read out in words (MathML announces "vertical bar"). All three sections use the same form | 9.1, 9.2, 9.3 | convention |
| e⁻ | the electron as a species in half-reactions, upright (`\mathrm{e^-}`), written `2\,\mathrm{e^-}`; distinct from the italic elementary charge *e* (§2) and the upright Euler number e. 9.2's running text writes `2e^-` inside one `\mathrm` group (flag C17) | 9.1, 9.2, 9.3 | convention |
| *E*°(Ox/Red), *E*(Ox/Red) | standard and actual electrode potential of a couple, oxidized form first, with a slash (`E^\circ(\mathrm{Cu^{2+}/Cu})`); a reduction potential by convention, "standard reduction potential" named once; the hydrogen couple is zero at every temperature | 9.2, 9.3 | proposed |
| *E*°<sub>right</sub>, *E*°<sub>left</sub> | standard potentials of the right-hand and left-hand electrodes of a cell diagram, upright descriptive subscripts (not R and L, which would sit next to the gas constant *R*), in *E*° = *E*°<sub>right</sub> − *E*°<sub>left</sub> | 9.2 | proposed |
| *z* (bare), clarification | §3 lists *z* as the charge number of the cell reaction. Chapter 9 adds: for one electrode's Nernst equation, the electrons of its half-reaction (9.2); general chemistry's *n* is named once and replaced, because *n* is the amount of substance (9.1, 9.2) | 9.1, 9.2 | clarifies §3 |
| d*E*°/d*T*, (∂*E*/∂*T*)<sub>*p*</sub> | temperature coefficient of a standard potential (ordinary derivative, pressure fixed at *p*°) and of a cell potential at other compositions (partial derivative at constant pressure); in mV K⁻¹; `\term`'d in 9.2 | 9.2 | proposed |
| *E*°<sub>1</sub>, *E*°<sub>2</sub>, *E*°<sub>3</sub>; *z*<sub>1</sub>, *z*<sub>2</sub>, *z*<sub>3</sub>; Δ<sub>r</sub>*G*°<sub>1</sub> … Δ<sub>r</sub>*G*°<sub>3</sub> | labels of three half-reactions combined in 9.2's misconception; upright numerals as in the Chapter 8 row for numbered reactions (8.4 writes Δ<sub>r</sub>*G*<sub>1</sub>°, `G_1^\circ`; 9.2 writes `G^\circ_1`; both render alike). The text does not yet say which half-reaction is 1, 2 or 3 (flag C21) | 9.2 | follows the Chapter 8 row |
| *E*<sub>mem</sub> | membrane potential, the potential inside a cell relative to outside (`E_\mathrm{mem}`); physiologists' *V*<sub>m</sub> named once. Not *E*<sub>m</sub>, because subscript m means molar (§1); not a difference of inner potentials *φ*, because *φ* is the fugacity coefficient | 9.3 | proposed |
| *E*<sub>J</sub>; *E*<sub>K⁺</sub>, *E*<sub>Na⁺</sub>, *E*<sub>Cl⁻</sub> | equilibrium potential of ion J across a membrane (Nernst or reversal potential, named once), `E_{\mathrm{K^+}}`; the ion label always carries its charge, so K⁺ never meets the kelvin or the constant *K* | 9.3 | proposed |
| [J]<sub>in</sub>, [J]<sub>out</sub>; *a*<sub>J,in</sub>, *a*<sub>J,out</sub>; *μ*<sub>J,in</sub>, *μ*<sub>J,out</sub> | concentration, activity and chemical potential of ion J inside and outside a cell; upright descriptive subscripts after the species label | 9.3 | proposed |
| *a*<sub>left</sub>, *a*<sub>right</sub> | activities of the ion in the left and right half-cells of a concentration cell (Eq. eq-ch09-app-conc) | 9.3 | proposed (local) |
| no symbol: charge, current, power, capacity, energy of a cell, specific energy, efficiency, overpotential | written in words with units. *Q* is the reaction quotient, *q* heat, *I* the ionic strength, *P* unassigned, *η* the efficiency of 4.3 and IUPAC's overpotential; the overpotential is "the voltage lost at the electrodes", an efficiency is a percentage in words. Charge passed per Δ*ξ* is written *zF*Δ*ξ* | 9.1, 9.3 | convention |
| no symbol: the Nernst slope | (*RT* ln 10)/*F* written out, or "the Nernst slope" in words, 59.16 mV at 298.15 K (flags C3, C7 on its printed precision) | 9.2, 9.3 | convention |
| Δ*ξ* | a small finite advance of the extent of reaction in 9.1's derivation of Δ<sub>r</sub>*G* = −*zFE* (*ξ* is in §3; Δ*ξ* follows the Δ convention) | 9.1 | convention |
| mA h, W h, W h kg⁻¹, kW h | non-SI battery and industry units, each named once and converted (1 mA h = 3.6 C, 1 W h = 3.6 kJ, 1 kW h = 3.6 MJ), with computation in SI units (`formatting.md` §7) | 9.1, 9.3 | convention |

**Proposed new rows for §8 (known collisions):**

| Symbol | Meanings | Rule |
| --- | --- | --- |
| *F* | Faraday constant (§2); number of degrees of freedom in the phase rule (7.4); Helmholtz energy in other books | The phase rule's *F* never appears in Chapter 9; the Helmholtz energy is *A* in this book and needs no remark |
| *E* | cell or electrode potential (Part I); energy (Part III, §5); *E*<sub>a</sub> activation energy (Part II) | Different parts; in Chapter 9 an energy is Δ<sub>r</sub>*G*, *w* or written in words, never *E* |
| *z* | charge number of the cell reaction (bare); charge number of an ion (*z*<sub>J</sub>, *z*<sub>+</sub>, *z*<sub>−</sub>); overall mole fraction *z*<sub>A</sub> (7.4) | The ion's charge number always carries a label; *z*<sub>A</sub> never appears in Chapter 9 (extends the Chapter 7 row) |
| K⁺, K, *K* | potassium ion; kelvin; equilibrium constant | The ion always carries its charge (`\mathrm{K^+}`), the unit is `\kelvin` inside `\SI`, the constant is italic; alt text and long descriptions write "potassium ion", "kelvin" and "equilibrium constant" in words (9.2, 9.3) |
| *I*, *Q* | ionic strength, reaction quotient; current, charge in physics | Current and charge are written in words in Part I |

**Already in earlier batches, used in Chapter 9 as proposed there:**
*M* molar mass (Chapter 1 batch; 9.3 for Li, Pb and Zn, `M=\SI{...}{\gram\per\mole}`; 9.1 writes
"the molar mass of zinc" in words); *w*<sub>nonexp</sub> (Chapter 5 batch; 9.1's derivation);
*μ*<sub>B</sub>° (Chapter 5 batch; 9.3 writes *μ*<sub>J</sub>° for an ion); *b*°, *γ*<sub>±</sub>,
*I*, *A*<sub>DH</sub>, J as a running ion label and *z*<sub>J</sub>, *z*<sub>+</sub>, *z*<sub>−</sub>
(Chapter 7 batch; 9.2's hydrogen–silver chloride cell and ion-selective electrodes, 9.3's membrane
potentials with *z*<sub>K⁺</sub> = +1 and *z*<sub>Cl⁻</sub> = −1); log<sub>10</sub> written
`\log_{10}` (Chapter 7 batch; 9.2's Math note is the brief repeat of 8.3's base-change note that the
Chapter 7 and 8 batches anticipated); pH with upright p and H⁺(aq) with the 8.3 convention (Chapter 8
batch; 9.2, 9.3); Δ<sub>r</sub>*G*′° and a primed quotient *Q*′ = [ADP][P<sub>i</sub>]/[ATP]
(Chapter 8 batch, "decision needed"; 9.3's problem exr-ch09-app-pump writes *Q*′, so it follows
whatever the part editor decides for 8.3).

Not proposed: *E*, *E*°, *z*, *F*, *e*, *N*<sub>A</sub>, *K*, *Q*, *ξ*, *ν*<sub>B</sub>,
*a*<sub>B</sub>, *γ*<sub>B</sub>, *b*<sub>B</sub>, *c*<sub>B</sub> and [B], *p*<sub>B</sub> (as
*p*<sub>H<sub>2</sub></sub>, *p*<sub>O<sub>2</sub></sub>), Δ<sub>r</sub>*G*, Δ<sub>r</sub>*H*,
Δ<sub>r</sub>*S* and their standard forms; all already listed in §1–3. No section writes
*E*<sub>cell</sub>, bare *ν*, *η* or *θ* (checked by search, 2026-11-13).
