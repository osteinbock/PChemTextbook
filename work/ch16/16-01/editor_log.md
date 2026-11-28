# Editor log: Section 16.1 Motion on a ring

Editor agent (claude-opus-5-5), 2026-11-15, prompt `work/prompts/editor_common_v4.md` plus the
orchestrator's points to fix at the root. Sandbox `sandboxes/s161`. Files edited:
`src/ch16_01.tex`, `src/ch16_01_practice.tex`, `src/ch16_01_solutions.tex`,
`compute/ch16/ch16_01.py` (and its outputs: `compute/out/ch16_01.tex`, `figures/ch16_01_*`).

**Item numbering changed.** A new Practice item on the cyclic boundary condition
(`prc-ch16-rin-cyclic`) is now P16.1, so the writer's P16.1–P16.7 print as P16.2–P16.8. Flags below
keep the checkers' old numbers; labels are given where it matters.

## Science

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | P16.7 (`prc-ch16-rin-classical`) solution lost all three divisors, probably in the 320 px split | Restored ${}/(I)$, ${}/(2I)$ and ${}/\hbar$ as separate math pieces; (c) now divides by the text's ħ = 1.055 × 10⁻³⁴ J s (5.7). Every other split chain in text, practice and solutions checked against its meaning: no other loss |
| S2 | accept (say less) | On a circular ring +3 and −3 stay degenerate even with repulsion; only the hexagon couples them. The one-unit/three-unit assignment has no registry source | Three-bands paragraph: the four HOMO→LUMO promotions are degenerate for independent electrons on a smooth ring; repulsion and the hexagon's potential "together split the one transition into the three bands", hedged as the accepted explanation (the registry note's claim plus the hexagon). Assignment dropped. Registry proposal below |
| S3 | accept | Zeeman splitting is not the cause of the net circulation in a closed shell | "The field also adds to every π electron, whatever its m_l, a circulation in one and the same sense, so that in the ring model the circulations of a filled pair no longer cancel." |
| S4 | accept | Figure 16.1 marked fixed "nodes" on running waves, whose density is uniform | Node dots and "n nodes" labels removed from the figure; panels now say "constant", "1 wavelength", "2 wavelengths", "3 wavelengths". Caption: the line is cos m_lφ, the real part at one instant; it turns around the ring in time and the density is uniform. Long description updated. The standing-wave paragraph now says the crossings of the dotted ring are the standing waves' nodes |
| S5 | accept | "one, two, or three units" read as a maximum | "one, two, three, or more units" |
| S6 | accept | Sign conventions need the sense in which φ grows | "the angle φ measured counterclockwise around the circle, seen from above, from a chosen direction" |
| S7 | accept | 4n + 2 rings step by four electrons | C16.3 solution: "each step from one such ring to the next, four more π electrons, …" |

## Numbers

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| N1 | accept | Same as S1 | See S1 |
| N2 | accept | 3.64 × 10⁻⁵⁰ kg m² gives 0.954 eV, not 0.952 | `s161-p1-I` to four figures (3.644 × 10⁻⁵⁰), with an assert that printed I and ħ give the printed 0.952 eV |
| N3 | accept | 2.109 × 10⁻³⁴ J s does not follow from the text's printed ħ | Your turn answer to three figures, ±2.11 × 10⁻³⁴ J s (assert: both printed ħ give it) |
| N4 | accept | "5ħ and 6ħ" typed | `s161-p7-lo`, `s161-p7-hi` from floor(L/ħ) in the script |
| N5 | accept | The extra figure of ħ was never explained | Quick example: "with ħ to five figures for a four-figure result". The P16.3 solution that also printed 1.0546 is gone (its part (a) was replaced, P12); P16.7(c) uses 1.055 |
| N6 | accept | λ column mixed precision | `\midrule` before the ring-model row; table note: "The model value is given to the three figures the calculation justifies." |
| N7 | accept (log only) | CCCBDB benzene r_CC = 1.397 Å, reference 1966Herzberg, confirmed by the numbers checker on the live page 2026-11-14 | No section change. **For the registry:** record on `species.C6H6.bond_length_CC_cccbdb` that the value and locator were checked on 2026-11-14 (https://cccbdb.nist.gov/expgeom2x.asp?casno=71432&charge=0, row rCC, reference 1966Herzberg) |

## Style

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | Same as science S1 | See science S1 |
| S2 | accept | Lead had 9 sentences and said the classical-formula point that the text makes at its place | Deleted "Quantum mechanics keeps the classical formula …"; new paragraph at "Benzene puts the rule to a test" (5 + 3 sentences) |
| S3 | accept | "the angular velocity, the particle covers" collided; ω and 13.1's angular frequency said twice; Math note used ω before the text named it | Angular velocity now defined in the opening paragraph ("The rate ω = dφ/dt at which the angle changes is the angular velocity …"), then Math note 1, which now says once that ω is the same kind of quantity as 13.1's angular frequency under the same symbol. The note went from five sentences to four |
| S4 | accept | Even spread said three times | Deleted "A state of definite m_l thus does not place the particle anywhere …"; the uncertainty paragraph now says "Every state of Eq. 16.4 is in this respect the counterpart of a free particle with a sharp momentum …" |
| S5 | accept | "therefore" 7 times | Three changed (accordingly, hence, and one removed in rewrites); now therefore 3, hence 3, accordingly 2, thus 1 |
| S6 | accept | "The classical bead behaves alike" | "The same holds for the classical bead, which has the same kinetic energy …" |
| S7 | accept | "Notice that" pointed out a feature; degeneracy said three times | Degeneracy sentence deleted; "Notice that nothing is quantized so far, …" guards the real misreading |
| S8 | accept | Same as science S5 | See science S5 |
| S9 | accept | "steps shrink" read as contradicting "gaps widen" | "although the gaps widen as m_l grows, they shrink relative to the energy itself, …" (with pedagogy P5) |
| S10 | accept | Operators called momenta | "the momentum operator is −iħ d/ds, and the operator for the angular momentum is r times it" |
| S11 | accept in part | Hexagon said twice | Intro paragraph keeps only the π-density point ("a model choice, since their density in fact lies above and below the plane …"); the hexagon now appears once, in the three-bands paragraph, where science S2 needs it as a cause |
| S12 | accept | Text answered P16.2(b) (now P16.3(b)) in full | Text states the result only (odd-n box levels and the ring's m_l = 0 have no counterpart); P16.3(b) now asks why, in terms of the wavelengths that fit |
| S13 | accept | "smooth closures that remain" | "Figure 16.1 shows waves that do join smoothly; from one panel to the next, one more wavelength fits around the ring." |
| S14 | accept | Idiom | "… cannot be described classically" |
| S15 | accept | "only whole numbers" lacked its noun | "only whole-number values of m_l" |

## Pedagogy

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| P1 | accept | Same as science S1 | See science S1 |
| P2 | accept | The benzene treatment is 15.1's free-electron model on a ring | "We apply the free-electron model of Section 15.1 to these six electrons, with the box replaced by a ring." Filling rule cited: "As in Section 15.1, each state holds at most two electrons, and the lowest absorption lifts one electron from the HOMO to the LUMO" (spelled out once there; the example uses the abbreviations). Example: "A box as in Section 15.1 would be the wrong boundary condition here, …" |
| P3 | accept | P16.5's answer (5% wider, 21 nm) was printed in the text | Text keeps the 21 nm (the claim needs its number); P16.5 (now P16.6, label kept `prc-ch16-rin-wider`) asks the inverse: the radius that puts the model's gap at the weaker band's first peak, 6.07 eV (137.2 pm, about 2% below the bond length). New keys `s161-p5-ut`, `-rt`, `-rpct` |
| P4 | accept | π^-1/2 normalization stated without the step | "Because cos² m_lφ and sin² m_lφ average to ½ over a full turn, as the squared sine of the box does (Section 15.1), each integrates to π from 0 to 2π, and normalized the two become …" |
| P5 | accept | (2m_l + 1)/m_l² repeated 15.1's (2n + 1)/n² | Replaced by one clause citing 15.1 ("they shrink relative to the energy itself, as the gaps of the box in Section 15.1 do") |
| P6 | accept | Water-flow analogy reused from 14.1 | Dropped; "while its probability density stays uniform, as for the free particle's running wave there" (14.1 cited in the same sentence) |
| P7 | accept | Degeneracy three times; energies derived twice | Degeneracy: see style S7. Energies: Eq. 16.7 now introduced as the Schrödinger result restricted to whole m_l, with the agreement with L²/2I in one sentence |
| P8 | accept | Math note 2 used two exponent rules unnamed | "where the first step splits the exponent by the rule e^{a+b} = e^a e^b (Section 0.2)"; modulus chain ends "= e⁰ = 1, by the same rule". Still four sentences |
| P9 | accept | Second-derivative chain-rule step skipped | Two-line `align*`: d²ψ/ds² = (1/r) d/dφ[(1/r) dψ/dφ] = (1/r²) d²ψ/dφ², "with r constant on the ring" |
| P10 | accept | m_l appeared without a reason | "Because the arc length s = rφ is proportional to the angle, … m_l, the change of phase per radian, is for the moment any real number" |
| P11 | accept | 14.2's reason (one probability density) does not exclude non-integer m_l | "The wavefunction itself, and not only its probability density, must have one value at each point and join smoothly there (Section 14.2), because Eq. 16.2 needs its derivatives everywhere on the ring." The new P16.1(b) trains exactly this |
| P12 | accept | P16.3(a) repeated the Your turn; no item on the cyclic condition | P16.3 (now P16.4): (a) energy, (b) the partner state, (c) new: wavelengths around the ring, 292.6 pm (`s161-p3-lam`); `s161-p3-L` removed. New P16.1 `prc-ch16-rin-cyclic` (Math skill): e^{2πi m_l} for m_l = 1.5 and 2 by Euler's formula; why the condition is on ψ and not on \|ψ\|². Practice items now 8 |
| P13 | accept | P16.4 had a natural benzene framing | Now "a π electron of benzene in the standing wave π^-1/2 cos φ, with φ = 0 at carbon atom 1 … nearer carbon 1 than any other carbon"; the 30° is computed from six carbons 60° apart (`s161-p4-sep`) |
| P14 | accept | Antiderivative's 1/4 not shown | Solution adds the chain-rule step (derivative of sin 2φ is 2 cos 2φ, Section 0.2) |
| P15 | accept in part | Link to 15.1's chains | One closing clause in the C16.3 solution ("much as each added CH=CH unit nearly does for the dye chains of Section 15.1"); no new part, the challenge is already three parts |
| P16 | accept | Key idea used m_l before its definition | "… and the energy grows as the square of the number of units." |

## Build

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| B1 | accept | Same as science S1 | See science S1 |
| B2 | accept | CSV columns named only "Quantum number n"; "-0.000" cells | Headers "cos(m_l φ), m_l = 0" … 3; values rounded then + 0.0, so no negative zeros |

## Counts

Science 7 accepted, 0 rejected, 0 deferred. Numbers 7, 0, 0. Style 15, 0, 0. Pedagogy 16, 0, 0.
Build 2, 0, 0. (S11 and P15 accepted in part.)

## Questions and notes for the editor-in-chief and the registry

1. **Perimeter-model assignment (optional).** The text now says only that repulsion and the hexagonal
   shape together split the one ring transition into three bands. If the editor-in-chief wants the
   one-unit/three-unit bookkeeping back (ΔL_z = ±1 pairs give the strong band; the ±3 pair, coupled by
   the hexagon, gives the weaker and weakest), the registry needs a source for it; the science checker
   names J. R. Platt, J. Chem. Phys. 17, 484 (1949) (the perimeter free-electron model). Not opened here.
2. **CCCBDB check (N7):** record on `species.C6H6.bond_length_CC_cccbdb` that 1.397 Å (rCC, reference
   1966Herzberg) was confirmed on the live CCCBDB page on 2026-11-14.
3. **ħ in Part III:** the section prints 1.055 × 10⁻³⁴ J s in the text and 1.0546 × 10⁻³⁴ J s once, in
   the Quick example, where a four-figure chain needs it and the text now says so. The chapter reader
   may want one Part III convention.

## Checks after editing

- `compute/ch16/ch16_01.py` (python -I): all asserts pass; every `\val` key used is defined.
- `tools/si_comma_check.py`: 0 hits.
- `build_figures.ps1`; figures rendered and inspected (Figure 16.1 without node markers, labels clear).
- `build_print.ps1`: no undefined references; overfull boxes only in the Chapter 19 and 20 opener stubs
  (not this section). veraPDF: `PASS …\sandboxes\s161\book_print.pdf ua2`.
- `tools/column_gaps.py --pages 12-17`: 0 columns with a gap over 10 percent.
- Printed P16.8 solution now reads ω = L/I = (6.0 × 10⁻³⁴ J s)/(3.0 × 10⁻⁴⁶ kg m²) = 2.0 × 10¹² s⁻¹,
  E = (3.6 × 10⁻⁶⁷ J² s²)/(2 × 3.0 × 10⁻⁴⁶ kg m²) = 6.0 × 10⁻²² J, L/ħ = (6.0 × 10⁻³⁴ J s)/(1.055 × 10⁻³⁴ J s) = 5.7.
- `build_html.ps1`: "Conversion complete: No obvious problems". axe (own tab, FILTER
  `/^(Ch16\.S1|Ch16|Ch16\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, 19 pages, 76 runs): **0 violations**;
  at 320 px only Chx1.html (front matter, known) overflows. Figure 16.1's data table has the new
  headers and no "-0.000". axe.min.js removed, tab closed.
- `prose_stats.py`: 3,397 words, 156 sentences, median 21, 8 short sentences, 0 short paragraph
  openers, 1 colon (0.3 per 1,000), no short pairs.
