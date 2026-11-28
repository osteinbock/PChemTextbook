# Chapter 4 notation proposals, one batch for the part editor

Chapter reader, 2026-11-12. Collected from the merged text of Sections 4.1–4.4 (with exercises
and solutions) and from the four writer notes (`work/ch04/04-0N/draft/writer_note.md`). Rows in
the format of `spec/notation.md` §9; "From" names the section that uses the symbol first. The
column "Reader's note" says where the merged chapter deviates or where a decision is needed. All
forms below are already used consistently across the four sections unless the note says
otherwise.

## Symbols proposed for §3 (Part I)

| Proposed | Meaning | From | Status | Reader's note |
| --- | --- | --- | --- | --- |
| Δ*S*<sub>sur</sub> (`\Delta S_\mathrm{sur}`) | entropy change of the surroundings; label on *S* because it names a body, not a process; plain Δ*S* is the system's | 4.1 (all four sections; Chapter 5 packets use it) | proposed | used identically in 4.1–4.4 |
| Δ*S*<sub>tot</sub> (`\Delta S_\mathrm{tot}`) | total entropy change of system and surroundings | 4.1 (all four) | proposed | identical in 4.1–4.4 |
| *q*<sub>sur</sub> (`q_\mathrm{sur}`) | heat received by the surroundings, *q*<sub>sur</sub> = −*q* | 4.1 (also 4.2) | proposed | |
| *T*<sub>sur</sub> (`T_\mathrm{sur}`) | temperature of the surroundings that supply the heat, in the Clausius inequality d*S* ≥ đ*q*/*T*<sub>sur</sub> | 4.3 (Chapter 5 will use it) | proposed | 4.1, 4.2 and 4.4 write the same temperature as plain *T* in Δ*S*<sub>sur</sub> = −*q*/*T*; see flag C19 |
| *T*<sub>hot</sub>, *T*<sub>cold</sub> (`T_\mathrm{hot}`, `T_\mathrm{cold}`) | temperatures of a hot and a cold body or reservoir | 4.1 (also 4.3) | proposed | replaces the outline's *T*<sub>h</sub>, *T*<sub>c</sub> (*T*<sub>c</sub> is the critical temperature); no *T*<sub>h</sub>/*T*<sub>c</sub> anywhere in the chapter |
| *q*<sub>hot</sub>, *q*<sub>cold</sub> (`q_\mathrm{hot}`, `q_\mathrm{cold}`) | heat the working substance receives from the hot and from the cold reservoir in one cycle (*q*<sub>cold</sub> < 0 for an engine) | 4.3 | proposed | |
| *η* | efficiency of a heat engine, *η* = −*w*/*q*<sub>hot</sub> (IUPAC Green Book symbol) | 4.3 | proposed | needs a §8 collision row: *η* is viscosity in Part II (§4); the two never meet in one section |
| COP (`\mathrm{COP}`, upright) | coefficient of performance; refrigerator *q*<sub>cold</sub>/*w*, heat pump −*q*<sub>hot</sub>/*w*, the device named in words | 4.3 | proposed | the same symbol carries two definitions in Eqs. `eq-ch04-car-cop-ref` and `eq-ch04-car-cop-hp` of one section; the part editor may prefer COP<sub>ref</sub>, COP<sub>hp</sub> or keep the words. Not *ε* (Lennard-Jones) or *β* (Part V) |
| *V*<sub>1</sub> … *V*<sub>4</sub> | volumes at the numbered states 1–4 of a cycle (upright digit subscripts) | 4.3 | proposed | letters avoided (*A* Helmholtz, B species label) |
| *T*<sub>trs</sub> (`T_\mathrm{trs}`) | temperature of a phase transition at the given pressure, the transition named in words at each use | 4.2 (also 4.4) | proposed | Chapter 3 introduces Δ<sub>trs</sub> but never writes *T*<sub>trs</sub>; avoids *T*<sub>f</sub> (final) and *T*<sub>b</sub> (beside *T*<sub>B</sub>, Boyle) |
| *W* | number of microstates, *S* = *k*<sub>B</sub> ln *W* | 4.1 (also 4.4) | proposed: move or copy from §7 to §3 | listed only for Part V; now used in Part I as the outline asks. Collision with *w* (work) by case only; 4.1 says so at first use |
| *N*<sub>L</sub> | number of molecules in the left half of a two-part box | 4.1 | proposed | *n* is the amount of substance in the same section |
| *N*<sub>cell</sub> | number of cells into which a volume is divided for counting positions | 4.1 (Derivation) | proposed | |
| *W*<sub>even</sub> | number of microstates at the even split (figure axis) | 4.1 | proposed | |
| *W*<sub>1</sub>, *W*<sub>2</sub>; *S*<sub>1</sub>, *S*<sub>2</sub> | microstates and entropies of two separate systems | 4.1 | proposed | generic numbered subscripts; may need no listing |
| *S*<sub>m</sub>° (`S_\mathrm{m}^\circ`) | standard molar entropy | 4.4 | proposed | follows §1 conventions; listing it makes the superscript-after-subscript form explicit |
| Δ<sub>r</sub>*S*° (`\Delta_\mathrm{r}S^\circ`) | standard reaction entropy, Σ*ν*<sub>B</sub>*S*<sub>m</sub>°(B) | 4.4 | proposed | follows §1; "Δ<sub>f</sub>*S*°" deliberately never written |
| *T*<sub>low</sub> (`T_\mathrm{low}`) | lowest temperature at which a heat capacity was measured (start of the Debye extrapolation) | 4.4 | proposed | descriptive subscript; the writer listed it as such |
| *T*′ | integration variable for temperature, distinct from the upper limit *T* | 4.4 | proposed (convention) | Section 3.3's Kirchhoff's law integrates over *T* with limits *T*<sub>1</sub>, *T*<sub>2</sub> and no prime; the part editor may want one convention for Part I |
| Δ*ν*<sub>g</sub> | change in the amount of gas per mole of reaction (sum of *ν*<sub>B</sub> over gaseous species) | 3.1 (used in 4.4; Chapter 5 packets use it) | proposed (from Chapter 3) | not yet in notation.md; the 4.4 writer asked for it to be checked |
| Δ<sub>r</sub>*C*<sub>*p*</sub>° | reaction heat capacity, Σ*ν*<sub>B</sub>*C*<sub>*p*,m</sub>°(B) | 3.3 (used in 4.4) | proposed (from Chapter 3) | 4.4 uses it exactly as Eq. `eq-ch03-cal-drcp` defines it |

## Descriptive body labels (probably no listing needed)

Used in examples and solutions only, each defined in words where it appears: Δ*S*<sub>coffee</sub>,
Δ*S*<sub>room</sub> (4.1 Example), Δ*S*<sub>kitchen</sub>, Δ*S*<sub>freezer</sub> (4.1 solutions),
*T*<sub>Cu</sub>, *T*<sub>w</sub>, *C*<sub>Cu</sub>, *C*<sub>w</sub>, Δ*S*<sub>Cu</sub>,
Δ*S*<sub>w</sub> (4.2 problem `exr-ch04-ent-quench`), *T*<sub>ice</sub>, *T*<sub>sea</sub> (4.3
solution `exr-ch04-car-ship`), Δ*S*<sub>1</sub> … Δ*S*<sub>3</sub> for the steps of a path (4.2).
The part editor may decide once that such ad hoc body labels are allowed without listing.

## Symbols considered and not used

- *Θ*<sub>D</sub> (Debye temperature): not used; 4.4 writes the Debye law as a proportionality
  through the lowest measured point (Eq. `eq-ch04-thl-debye`). No proposal needed now.
- A symbol for residual entropy (for example *S*<sub>m,0</sub>): not used; 4.4 writes "residual
  entropy" in words.
- A separate symbol for the Carnot efficiency: not used; 4.3 writes 1 − *T*<sub>cold</sub>/*T*<sub>hot</sub>.

## Pending proposals from earlier chapters that Chapter 4 also uses

| Proposed | Meaning | From | Status | Reader's note |
| --- | --- | --- | --- | --- |
| *τ* | reduced temperature *T*/(1000 K) in heat-capacity fits | 2.3 | proposed | used again in the solution of `exr-ch04-ent-co2` (4.2) |
| *c*<sub>0</sub> … *c*<sub>−2</sub> | coefficients of a heat-capacity polynomial | 2.3 | proposed | used again in the same 4.2 solution |
| Δ<sub>unf</sub> | process subscript for protein unfolding | 3.3 (Δ<sub>unf</sub>*C*<sub>*p*</sub>) | not in §9 yet | 4.2's packet asked for the unfolding entropy in words, and 4.2 complies (plain Δ*S*); if Δ<sub>unf</sub> is accepted for Chapter 3, 4.2's exercise could use Δ<sub>unf</sub>*S* |
