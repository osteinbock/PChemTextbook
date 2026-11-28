# Chapter 6 notation proposals, one batch for the part editor

Chapter reader, 2026-11-12. Collected from the merged text of Sections 6.1–6.4 (`book/src/ch06_0*.tex`,
exercises and solutions), from the four writer notes (`work/ch06/06-0N/draft/writer_note.md`) and from
what the Chapter 7 packets already assume. Rows are in the format of `spec/notation.md` §9. Nothing here
is in `spec/notation.md` yet; the part editor decides each row, and decided symbols move into §3 and §8.
Editor logs were not read (outside this role's sources), so proposals made only there are missing.

## Proposed symbols

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *p*\* (`p^*`) | vapor pressure of a pure liquid, or sublimation pressure of a pure solid; written as a function of temperature where it matters, *p*\*(*T*), *p*\*(*T*<sub>1</sub>), *p*\*(*T*<sub>2</sub>), never *p*\*<sub>1</sub>. The Clapeyron equation keeps a plain *p* (it holds on every line, the melting line included). Chapter 7 continues the superscript \* for every pure-substance quantity (*p*<sub>A</sub>\*, *μ*<sub>A</sub>\*, *V*<sub>m,A</sub>\*). Collision: \* is the complex conjugate in Part III (*ψ*\*), a different part | 6.1 (`\term`s vapor pressure), 6.3, 6.4; 6.2 once | proposed |
| *p*\* with a phase | the vapor pressure of a stated phase. 6.2's cloud problem writes *p*\*(l) and *p*\*(s), putting the phase where 6.1 and 6.3 put the temperature (flag C16). Options: *p*\*<sub>l</sub>, *p*\*<sub>s</sub>, or the phase in words | 6.2 (P exr-ch06-coe-cloud) | needs a decision |
| *T*<sub>trs</sub> | temperature of a transition at the given pressure, the transition named in words. Already proposed in the Chapter 4 batch; Chapter 6 uses it in the same form (6.2 Eq. eq-ch06-coe-dgtrs, 6.3 solutions). Never *T*<sub>b</sub>, *T*<sub>f</sub>, *T*<sub>m</sub> | 4.2, 6.2, 6.3 | proposed (Chapter 4 batch) |
| Δ<sub>trs</sub>*G*, Δ<sub>fus</sub>*G* | molar Gibbs energy of transition, chemical potential of the new phase minus that of the old, Δ<sub>fus</sub>*G* = *μ*<sub>B</sub>(l) − *μ*<sub>B</sub>(s); molar without subscript m, by Chapter 3's convention for Δ<sub>trs</sub>*H* | 6.2 (text, Eq. eq-ch06-coe-dgtrs, E, P) | proposed (follows §1) |
| Δ<sub>trs</sub>*V*, Δ<sub>fus</sub>*V*, Δ<sub>vap</sub>*V*, Δ<sub>sub</sub>*V* | molar volume of transition, *V*<sub>m</sub>(new phase) − *V*<sub>m</sub>(old phase), in m³ mol⁻¹ (the unit of the Clapeyron slope depends on it) | 6.3 (Eq. eq-ch06-bnd-clapeyron, table tab-ch06-bnd-slopes) | proposed (follows §1) |
| Δ<sub>fus</sub>*C*<sub>*p*</sub> | molar heat capacity of the liquid minus that of the solid, on the pattern of Chapter 3's Δ<sub>r</sub>*C*<sub>*p*</sub>° | 6.2 (P exr-ch06-coe-curve, P exr-ch06-coe-cloud) | proposed (follows §1) |
| *μ*<sub>B</sub>(1), *μ*<sub>B</sub>(2); *V*<sub>m</sub>(1), *S*<sub>m</sub>(1) | quantities of B in a generic phase 1 or 2. Already proposed in the Chapter 5 batch for regions. **Collision:** in the same sections the liquid is (l), and upright 1 and l are nearly indistinguishable in print (flag C15; the 6.2 writer flagged the risk). Options: named phases throughout, with "any pair" said in words; or primes *μ*<sub>B</sub>′, *μ*<sub>B</sub>″ (the prime is otherwise only on *B*′, *C*′ and the dummy *p*′ of 5.4) | 6.2 (Derivation, Eq. eq-ch06-coe-equal), 6.3 (Derivation) | needs a decision |
| *γ* | surface tension, in N m⁻¹ = J m⁻² (values in mN m⁻¹), defined as (∂*G*/∂*A*<sub>s</sub>)<sub>*T*,*p*</sub>; never with a species label ("the surface tension of water, *γ*"). New collision row: *γ* heat-capacity ratio (Chapter 2 only); surface tension (Section 6.4 and later, bare); activity coefficient (always *γ*<sub>B</sub>, Chapter 7). *σ* is unavailable (collision cross-section of 1.2, Lennard-Jones size). The 07-05 packet already relies on this rule | 6.4 | proposed |
| *A*<sub>s</sub> (`A_\mathrm{s}`) | area of a surface (IUPAC); never a bare *A*, which is the Helmholtz energy | 6.4 | proposed |
| *θ* | contact angle, measured through the liquid (0° complete wetting, above 90° depression). **Collision:** *θ* is the Celsius temperature (§1, provisional; `\term`ed in 1.1). New collision row: a section that uses the contact angle writes every temperature in kelvin, or in °C without the symbol *θ*. 6.4 does so; no Chapter 6 section uses Celsius *θ* | 6.4 | proposed |
| *ρ* | mass density, kg m⁻³ or g mL⁻¹ (not amount density, which Chapter 6 writes in words, "amount density", in mol L⁻¹). The 07-01 packet already cites it as "proposed by the Chapter 6 batch" | 6.3 (ice), 6.4 (liquids) | proposed |
| *g* | acceleration of free fall (registry `standards.g_n`); name it "acceleration of free fall" everywhere (6.2's exercise says "acceleration of gravity", flag C11). Collision row: degeneracy *g*<sub>*i*</sub> (Part V) and *g*-factor (Part IV), different parts | 6.3, 6.4 | proposed |
| *h* | height of a liquid column (capillary rise, 6.4) or thickness of an ice sheet (6.3), in the hydrostatic pressure *ρgh*. Collision row: Planck constant *h* (§2), which does not appear in Part I | 6.3, 6.4 | proposed |
| *r* | radius of a drop, a bubble or a capillary tube, named at each use; never *R* (gas constant) | 6.4 | proposed |
| Δ*p* | pressure inside a curved surface minus that outside (the Laplace pressure, Eq. eq-ch06-srf-laplace); elsewhere in the chapter Δ*p* is an ordinary pressure change (6.2 Quick example), which the §1 Δ convention covers | 6.4 | proposed (define in words at first use, as 6.4 does) |
| *r*<sub>crit</sub>, Δ*G*<sub>crit</sub> (`r_\mathrm{crit}`) | critical radius of a nucleus and the height of the Gibbs energy barrier, in joules per nucleus. Not *r*<sub>c</sub> (subscript c is the critical point of 1.4 and 6.1; 6.4 says in a clause that the two meanings are unrelated) and not *r*\* (\* marks the pure substance) | 6.4 | proposed |
| Δ*G*(*r*) | Gibbs energy of forming a spherical drop of radius *r* from supersaturated vapor (Eq. eq-ch06-srf-nucleus) | 6.4 | proposed |
| *N*/*V* | number density, as in 1.2 (Chapter 1 batch) | 6.4 (E exr-ch06-srf-estimate) | proposed (Chapter 1 batch) |

## No new symbol (decisions to record)

- **Supersaturation** is the ratio *p*/*p*\*, named in words; never *S* (entropy). (6.4)
- **Triple point** and its pressure are written in words with values; no *T*<sub>tp</sub>, *p*<sub>tp</sub> needed. (6.1–6.3)
- **Phase labels** (s), (l), (g) in parentheses as in Chapter 3; polymorphs named in words (ice Ih, ice III,
  graphite, diamond); no *α*, *β* phase labels (*α* is the expansion coefficient). (all sections)
- **Two temperatures** in the integrated Clausius–Clapeyron equation are *T*<sub>1</sub>, *T*<sub>2</sub> (3.3's
  form), never *T*<sub>i</sub>, *T*<sub>f</sub>. (6.3)
- **Skater's mass and blade area** are in words with values, not *m* and *A* (6.3).
- **Molar mass** *M* (6.1 Example, 6.4 Example) follows the Chapter 1 batch.

## Drift the chapter reader suggests removing rather than listing

- A bare *x* for the fraction of a cylinder's volume filled by liquid (6.1 Example ex-ch06-pha-cylinder and
  the solution of P exr-ch06-pha-tube). Chapter 7 introduces *x*<sub>B</sub> for the mole fraction in a liquid
  right after this chapter, and a bare *x* in a liquid–vapor problem invites the wrong reading. Say "the
  liquid fills a fraction of the volume" and give that fraction in words, or keep *x* and say once that it is
  a volume fraction, not a mole fraction. (Generic *x* in Math notes and in the *x* = (*T* − *T*<sub>trs</sub>)/*T*<sub>trs</sub>
  substitution of 6.2's problem is fine.)
