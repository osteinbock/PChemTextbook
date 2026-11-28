# Chapter 3 notation proposals, one batch for the part editor

Chapter reader, 2026-11-12. Collected from the merged text (`book/src/ch03_0*.tex`, exercises and
solutions) and from the three writer notes (`work/ch03/03-0N/draft/writer_note.md`). Rows are in
the format of `spec/notation.md` §9; "From" gives the section that first prints the symbol. Nothing
here is decided; decided rows move into `spec/notation.md` §3 (editor-in-chief's approval,
`spec/CHANGELOG.md`).

## A. Proposed symbols

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| Δ<sub>trs</sub>*H* (`\Delta_\mathrm{trs}H`) | enthalpy of a general phase transition (IUPAC "trs"); Chapter 4 writes Δ<sub>trs</sub>*S* in the same form | 3.1 | proposed |
| Δ<sub>c</sub>*H*° (`\Delta_\mathrm{c}H^\circ`) | standard enthalpy of combustion, per mole of the substance burned, products CO<sub>2</sub>(g) and H<sub>2</sub>O(l) (IUPAC "c") | 3.1 (also 3.2, 3.3) | proposed |
| Δ<sub>c</sub>*U*°, Δ<sub>c</sub>*U* | internal energy of combustion: standard (3.1) and as a bomb measures it (3.3); see question 1 | 3.1, 3.3 | proposed, needs decision |
| Δ*ν*<sub>g</sub> (`\Delta\nu_\mathrm{g}`) | Σ*ν*<sub>B</sub> over the gaseous species, a pure number, so that Δ<sub>r</sub>*H* − Δ<sub>r</sub>*U* = Δ*ν*<sub>g</sub>*RT* in J mol⁻¹ (not Δ*n*<sub>g</sub>) | 3.1 (Eq. eq-ch03-trn-dnug; also 3.3) | proposed |
| *n*<sub>gas</sub>, Δ*n*<sub>gas</sub> (`n_\mathrm{gas}`) | total amount of gas in the reacting system (Derivation der-ch03-trn-hu), Δ*n*<sub>gas</sub> = Δ*ν*<sub>g</sub>Δ*ξ* | 3.1 | proposed |
| *H*<sub>m</sub>(B) | molar enthalpy of species B in the state the equation gives (Eq. eq-ch03-trn-rh); same form as the pending *U*<sub>m</sub>, *H*<sub>m</sub> of the Chapter 2 batch | 3.1 | proposed (with Chapter 2 batch) |
| Δ*H*<sub>reverse</sub>, Δ*H*<sub>forward</sub> | descriptive labels in Eq. eq-ch03-trn-reverse | 3.1 | proposed (labels, not new letters) |
| Δ<sub>at</sub>*H*° (`\Delta_\mathrm{at}H^\circ`) | standard enthalpy of atomization (IUPAC "at") | 3.2 | proposed |
| (none) | bond dissociation enthalpy and mean bond enthalpy, written in words ("the mean C–H bond enthalpy"); *D* stays with diffusion and *D*<sub>0</sub> (Part IV) | 3.2 | proposed: no symbol |
| Δ<sub>r</sub>*C*<sub>*p*</sub>° (`\Delta_\mathrm{r}C_p^\circ`) | reaction heat capacity, Σ*ν*<sub>B</sub>*C*<sub>*p*,m</sub>°(B) (Eq. eq-ch03-cal-drcp); follows the Δ<sub>r</sub> rule of §1 | 3.3 | proposed (listing only) |
| Δ*c*<sub>*k*</sub>, better Δ<sub>r</sub>*c*<sub>*k*</sub> (`\Delta_\mathrm{r}c_k`) | Σ*ν*<sub>B</sub>*c*<sub>*k*</sub>(B), coefficients of Δ<sub>r</sub>*C*<sub>*p*</sub>° in the polynomial of Eq. eq-ch02-cap-poly; the printed Δ*c*<sub>*k*</sub> meets Δ<sub>c</sub> (combustion) in the same section (flag C11) | 3.3 | proposed, form needs decision |
| *C*<sub>cal</sub> (`C_\mathrm{cal}`) | calorimeter heat capacity (term chosen: "calorimeter heat capacity", not "calorimeter constant"); always with the subscript, because a bare *C* is the third virial coefficient | 3.3 | proposed |
| Δ<sub>unf</sub>*H*, Δ<sub>unf</sub>*C*<sub>*p*</sub> (`\Delta_\mathrm{unf}H`) | enthalpy and heat-capacity change of protein unfolding (Chapter 4 will need Δ<sub>unf</sub>*S* or Δ<sub>trs</sub>*S* for the same protein) | 3.3 | proposed |
| Δ<sub>vap</sub>*C*<sub>*p*</sub> | heat-capacity change of vaporization; printed as Δ*C*<sub>*p*</sub> in the solution to P exr-ch03-cal-vap (flag C12) | 3.3 | proposed (follows §1) |
| *T*<sub>trs</sub> | temperature of a transition. Not used in Chapter 3 (3.1 names the normal boiling point and the melting point in words; 3.3 names the unfolding midpoint in words, deliberately not *T*<sub>m</sub>). The Chapter 4 packets (4.2, 4.4) tell their writers to use *T*<sub>trs</sub> "in the form the merged Section 3.1 uses"; there is none, so decide it here or in the Chapter 4 batch | (Chapter 4) | open |

## B. Uses of existing symbols to note

- *ν*<sub>B</sub> with the formula as species label (`\nu_\mathrm{CH_4}`), and *ξ* defined with `\term`
  in 3.1 (both already in §3).
- *C*<sub>*p*</sub> without subscript for the heat capacity of the solution and cup of a
  constant-pressure calorimeter (3.3, line 177), next to *C*<sub>cal</sub> for the bomb; one
  symbol for the calorimeter's heat capacity in both cases may read more clearly.
- Δ<sub>vap</sub>*H*° for the standard enthalpy of vaporization (3.1), next to Δ<sub>vap</sub>*H*
  for the value at coexistence; follows §1.
- *τ* = *T*/(1000 K) and *c*<sub>0</sub> … *c*<sub>−2</sub> as in Section 2.3 (already pending in §9).

## C. Questions for the part editor

1. **Δ<sub>c</sub>*U*° or Δ<sub>c</sub>*U*.** 3.1 writes the standard internal energy of
   combustion with ° (from Δ<sub>c</sub>*H*° with Δ*ν*<sub>g</sub>*RT*); 3.3 writes the bomb value
   without it, because a bomb is not at standard conditions. Proposal: keep both, and add one clause
   in 3.3 (flag C10). The two sections also name the quantity differently ("reaction internal
   energy", "energy of combustion").
2. **Δ*c*<sub>*k*</sub> or Δ<sub>r</sub>*c*<sub>*k*</sub>** (flag C11).
3. **The standard-state sign in the HTML.** LaTeXML writes `^\circ` as U+2218 RING OPERATOR (3.1
   writer note); screen readers will likely announce it as "ring operator". The fix is book-wide
   (postprocess or macro), so it needs the editor-in-chief (flag C19). The plimsoll is described in
   words in 3.1, because neither TeX Gyre Termes nor its math font has U+29B5.
4. ***T*<sub>trs</sub>** (row above): decide now, so the four Chapter 4 writers use one form.
