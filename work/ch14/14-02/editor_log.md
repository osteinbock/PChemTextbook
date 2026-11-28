# Editor log: Section 14.2 What the wavefunction tells us

Editor agent, 2026-11-14. Prompt: `work/prompts/editor_common_v4.md` and the orchestrator's brief
(points to fix at the root). Sandbox `sandboxes/s142`. Style-checker ids are written st-S1 … st-S23
to keep them apart from the science ids S1 … S12.

## Science (12: 12 accepted)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Only a normalized ψ carries m^−1/2; e^ikx and the unnormalized Gaussian do not | "belongs to every one-dimensional wavefunction scaled so that the total probability is 1, and a result for such a ψ that lacks it contains an error" (the term "normalized" comes in the next subsection) |
| S2 | accept | Two sentences contradicted each other | "Four conditions decide which solutions … can describe a particle, each for a physical reason, and the first two follow from the Born interpretation." Kept "The other two conditions come from the Schrödinger equation itself." |
| S3 | accept | The Born rule holds at every instant for every state; what is special is constant probabilities | Paragraph now opens "The Born interpretation applies at every instant, to \|Ψ(x,t)\|² at that instant. What sets the stationary states … apart is that their density does not change in time, so the probability … stays the same as well." |
| S4 | accept | The single-electron experiment rules out electrons acting on one another, not an ensemble reading | "Nor can the fringes come from electrons acting on one another, because each electron crosses the apparatus alone …" |
| S5 | accept | Unsourced causal history | Cut "The topic suited the moment …" |
| S6 | accept | Unsourced gloss, in tension with the sourced debate paragraph | Cut "Not complete is not the same as wrong. His objection …"; Einstein's "not yet complete … not won over" (registry) joined to the first paragraph of the box |
| S7 | accept | "continued for years" and "one by one" not in the entries | "The debate that began in Brussels was fought with thought experiments …"; "To meet them, Bohr developed a theory of measurement …" |
| S8 | accept | "Finite" let a weak infinity pass and its reason supports only normalizability | Second condition is now "ψ must be normalizable, because the total probability must be 1"; the Gaussian sentence drops "finite"; P14.4 solution (c), (d) say "neither continuous nor normalizable" |
| S9 | accept | A finite packet has a central wavelength, not one sharp value | "a central wavelength and, by the de Broglie relation …, a momentum near ħk₀" |
| S10 | accept | One dot where \|ψ\|² is zero would refute a wavefunction | "A single dot, accordingly, cannot confirm a wavefunction …"; the point is practiced in the new P14.7 |
| S11 | accept | The examples invite the misreading that experiments say nothing about hidden variables; packet allows the general form | Examples dropped; the sentence joined to the next so that the paragraph does not open short |
| S12 | accept | Energies are sharp predictions; only single outcomes are probabilistic | Key idea: "… for a single measurement, quantum mechanics predicts only such probabilities" (30 words, with st-S5) |

## Numbers (7: 7 accepted)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | 13.4 prints the same entry as digits | Script prints str(int(…)); text "about 1 electron per second", "about 2 hours" |
| N2 | accept | Year typed by hand | Box title `Brussels, \val{s142-sol-year}`; prints in both builds (PDF box title checked; HTML h3) |
| N3 | accept | formatting §7 | 90\% in the text, P14.1 and its solution |
| N4 | accept | 0.341 did not follow from the printed 0.683 | Your turn answer computed as sig(0.683/2, 2) = 0.34, "half of the area between −σ and +σ"; assert that the strip sum agrees at two figures |
| N5 | accept | Width did not follow from the printed half-width | Half-width printed to three figures, 0.164 nm (1.64σ, σ chosen), width 2 × 0.164 → 0.33 nm |
| N6 | accept | Axis ranges typed in the f-strings; "±0.3 nm" by eye | Ranges formatted from XMAX, YLIM1, YLIM2; the fade-out point computed where the envelope is 0.05 of its peak (0.35 nm) |
| N7 | accept | N2 of the registry check concerns the double-slit key | Docstring reworded; the writer note (not an editor file) keeps the old wording |

## Style (23: 22 accepted, 1 merged)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| st-S1 | accept | Re-teaches 13.4 and repeats the misconception box | "Definite but unknown paths" paragraph cut |
| st-S2 | accept | Same as S2 | As S2 |
| st-S3 | accept | Same as S5 | As S5 |
| st-S4 | accept | Box repeated the main text's sentence | Box: "Bohr, Heisenberg and Born defended the Copenhagen view, and Einstein, who held … was not won over"; the content clause stays in the main text only |
| st-S5 | accept | 14.1 defines "modulus" | Key idea and lead say "squared modulus", "square of the modulus" |
| st-S6 | accept | "Born's rule" was never introduced | "The Born interpretation tells us how to calculate probabilities, but not what they mean." |
| st-S7 | accept | Same as N3 | As N3 |
| st-S8 | accept | Long description pointed to "Figure 1" | As B1 |
| st-S9 | accept | Two ideas in one paragraph | Averages sentence moved to the end of the sampling paragraph; the stationary-state paragraph rewritten as S3 |
| st-S10 | merged | The gloss it rewords is cut under S6 | none beyond S6 |
| st-S11 | accept | 14-word insertion between subject and verb | "The fifth Solvay physics conference met in Brussels from October 24 to 29, 1927, under the chair of Hendrik Lorentz, and was devoted to electrons and photons." (all values through \val) |
| st-S12 | accept | Standard term | "fought with thought experiments, imagined rather than carried out in a laboratory" |
| st-S13 | accept | Merriam-Webster "buildup" | The Quick example was rewritten (P10); the word no longer appears |
| st-S14 | accept | Retold 13.4's two arrangements | "complementarity, the term of Section 13.4 for the fact that no single arrangement shows both the fringes and the slit each electron passed"; then the Copenhagen reading |
| st-S15 | accept | "This particle" had no antecedent | One sentence names the density of Figure 14.1 (the Gaussian of Eq. 14.3, σ = 0.10 nm); "this electron" |
| st-S16 | accept | Plain word | "predict" |
| st-S17 | accept | Defensive opener | "By his own account, Born carried the idea over …" |
| st-S18 | accept | Repeated opener; "sign" undersold the phase | "One choice remains open, because normalization fixes only the size of N and not its sign or, more generally, its complex phase." |
| st-S19 | accept | "Plane wave" unnamed | "the plane wave ψ = e^ikx" |
| st-S20 | accept | "then" overused | Two changed: "hence does not contain everything", "is accordingly the complete description" |
| st-S21 | accept | A single fraction cannot scatter | Quick example rewritten (P10); "closer to P than the 0.67 of the first 100" |
| st-S22 | accept | Self-contradiction | "no longer completely dark, because the two contributions no longer cancel" |
| st-S23 | accept | Strip-adding explained three times | Kept in Math note 1; the Method says "add up strips as in the first Math note"; Math note 2's last sentence cut |

## Pedagogy (14: 14 accepted)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Two exponent steps skipped | Square: exp(−2x²/4σ²) = exp(−x²/2σ²) by (e^a)² = e^2a; N shown in four aligned lines with (ab)^x = a^x b^x and (a^x)^y = a^xy, all cited to Section 0.2; "where the exponential is 1" in the Worked example |
| P2 | accept | Same as st-S1 | As st-S1 |
| P3 | accept | C14.3 repeated 14.1's text and chl-ch14-sch-beat | Replaced by chl-ch14-bor-mix: an electron at a crystal defect in an equal mix of the Gaussian and N₂x exp(−x²/4σ²); normalize ψ₂ with 12.2's mean of x², show ψ₁ψ₂ integrates to zero (C14.1 applies), then P(x > 0) = 1/2 + 0.399 cos[(E₂ − E₁)t/ħ], between 0.101 and 0.899 for every σ, repeating after h/(E₂ − E₁). Uses 14.1's \|Ψ\|² as given, cited by section. The text now cites Section 14.1 for the changing density, then the new challenge |
| P4 | accept | Most items had no chemical setting | P14.2: a one-dimensional model of an electron bound to an atom (infinitely deep narrow well, the reason the kink is allowed), with b = a₀ = 52.9 pm and N = 0.137 pm^−1/2; P14.3: the stretch of a vibrating bond, and the hydrogen electron in three dimensions; P14.4: an electron in a beam; P14.6: an electron of the 600 eV beam of 13.4; C14.1: an electron shared between two sites of a molecule; C14.2: electrons on two molecules of different size; C14.3: an electron at a crystal defect. Math unchanged |
| P5 | accept | No item practiced measurement | New P14.7 (prc-ch14-bor-detector): expected arrivals beyond ±2σ for 100 and 10,000 electrons (4.6, 460), whether one arrival at 0.25 nm (2.5σ, density 0.044 of the peak) confirms or refutes the wavefunction, and what single arrival could refute one |
| P6 | accept | Same as S8 | As S8 |
| P7 | accept | The 4, 0 and 2 needed a line of algebra | Misconception: (ψ₁ + ψ₂)² = 4ψ₁² in step, 0 out of step, against ψ₁² + ψ₂² = 2ψ₁² |
| P8 | accept | Same as st-S14 | As st-S14 |
| P9 | accept | Averages sentence dangled | As st-S9 |
| P10 | accept | A seeded draw is not a Quick example | Kept the box, now plugging into "expected number = number of electrons × P": 68 expected and 67 drawn of 100; 6,830 expected and 6,871 drawn of 10,000 |
| P11 | accept | Integral of an exponential not pointed to | "(the integral of an exponential, Section 0.2)" in P14.2(a) |
| P12 | accept | Same as N4 | As N4 |
| P13 | accept | Same as B1 | As B1 |
| P14 | accept | Same as S5 | As S5 |

## Build (4: 3 accepted, 1 rejected)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | "Figure 1" in Figure 14.2's long description | The script reads the number of fig-ch14-bor-density from book_print.aux ("Figure 14.1" now; after a merge with 14.1's figures one more build updates it; "the preceding figure" if the label is missing) |
| B2 | reject | Solid thin and thick lines plus direct labels separate the curves; a dashed line on a 50 pm oscillation was unreadable (writer) | none; deviation from the 1.2–1.6 pt widths recorded here |
| B3 | accept | Same as N6 | As N6 |
| B4 | accept | Upright x and σ; a leader ending beside its curve | Mathtext $x$ and $\sigma$ in both figures; the leader of "real part of ψ" ends on the trough at x = −4.5λ (−0.225 nm), its y computed |

## Totals

Science 12 accepted. Numbers 7 accepted. Style 22 accepted, 1 merged (st-S10, resolved by S6).
Pedagogy 14 accepted. Build 3 accepted, 1 rejected (B2). Deferred: none.

No heading renamed (the four subsection headings and the box title are the packet's suggestions,
none near a commercial heading).

## Not changed, for the record

- Forward pointers: one, to Section 14.4 in the A look back (allowed by the packet). The new
  references to Section 14.1 for the time-dependent density are backward.
- Length after editing: prose_stats 3,225 words (band 3,200–4,800, target 4,000). The cuts the
  brief asked for (unsourced history, the repeated paths paragraph, retold complementarity) took
  about 130 words; nothing in the scope is missing, so nothing was added to reach the target.
- The writer note's "none concerns the keys read here" (N7) is the writer's file and is left as is.

## Builds and checks (final)

- `python -I compute/ch14/ch14_02.py`: all asserts pass; `tools/si_comma_check.py`: 0 hits.
- `build_figures.ps1`; both figures rendered and inspected (italic x and σ, leader on the trough).
- `build_print.ps1`: no undefined references; `PASS ...\sandboxes\s142\book_print.pdf ua2`. The two
  overfull boxes are in the Chapter 19 and 20 stub openers. `tools/column_gaps.py` on PDF pages 10–14
  and 21–22: 0 columns with a gap over 10%.
- `build_html.ps1` (with the T1 font encoding): "Conversion complete: No obvious problems"; box title
  "Brussels, 1927" and "Figure 14.1" in the long description checked in Ch14.S2.html; no text-mode
  | < > or straight quotes in the section, its items or its alt texts and long descriptions.
- axe (FILTER `/^(Ch14\.S2|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages, 76 runs,
  0 violations; only Chx1.html (front matter, known) wider than 320 px. axe.min.js removed.
