# Editor log: Section 15.2 Boxes in more dimensions, and tunneling

Editor agent (claude-opus-5-5), 2026-11-14/15. Prompt `work/prompts/editor_common_v4.md` plus the
orchestrator's brief (the photograph decision of the editor-in-chief, 2026-11-14, and the points to fix at
the root). Sandbox `sandboxes/s152`. Files changed: `src/ch15_02.tex`, `src/ch15_02_practice.tex`,
`src/ch15_02_solutions.tex`, `compute/ch15/ch15_02.py`, `registry/data.json` (one new entry, one widened
`_name`), `registry/images.json` (one new entry).

## The photograph (editor-in-chief's decision, 2026-11-14)

- Placed `figures/thirdparty/li2020_corrals_a_e.png` (panels a and e of Li et al., Nat. Commun. 11, 1400
  (2020), Fig. 1, CC BY 4.0) as Figure 15.3, `fig-ch15-tun-agcorral`, with `\figphoto`, after the computed
  Figure 15.2 and before the In practice box (floats cannot sit inside the breakable box). Looked at in
  full: 12 adatoms in panel a (counted), no watermark or damage; the arrows r and a remain and are
  described. The single-panel `li2020_ag111_corral_fig1a` plan of the writer note is not used (its file
  stays in `figures/thirdparty/`, untouched).
- Caption, alt text (`s152-fig3-alt`, no digits, asserted) and long description (`s152-fig3-long`,
  149 words) cover both panels; the ellipse's wall atoms are called "atoms", never iron, and no count is
  printed for them; no mirage is mentioned; no energy is named for the image (science S9). Every size and
  year comes from a key: `s152-ag-r0`, `s152-ag-n`, `s152-ag-T`, `s152-ag-year` (parsed from the source
  string), new `s152-ag-ell-a` (6.8) and `s152-ag-ell-ecc` (0.5), `s152-cr-year`.
- Registry: added `materials.quantum_corral_ag111.elliptical_corral_li_2020` next to
  `circular_corral_li_2020` (a = 6.8 nm, eccentricity 0.5; source the article, Fig. 1e caption and Results,
  as the numbers checker read them in the Europe PMC XML; added_by the editor), written with
  `tools/registry_json.py dump()`; a script confirmed that nothing else changed except the group's
  `_name`, widened to cover both corrals (it described only the circular one).
- `images.json`: entry for `li2020_corrals_a_e.png` adapted from the writer note (title for both panels,
  modification "panels a and e cropped and placed side by side; panel letters and size labels removed,
  arrows kept", used_in Figure 15.3, notes on the counts and the unknown wall element, no release
  blockers). The color scale of the original (0–270 pm) is not printed: no registry key holds it, and the
  caption says only that brighter colors mark greater apparent height.
- Text and figures reconciled (science S7, S8; pedagogy P4, P10): Math note 3 now names the order of a
  Bessel function (nodal lines through the center; order zero largest at the center, higher orders zero
  there); the 65.8 meV level is introduced with the first zero of order one (3.832, `s152-z11`); the
  Ag(111) Fermi wavelength (7.4 nm, computed, new `s152-ag-lamf`) against 2.97 nm on Cu(111), so the
  silver corral is only 1.2 wavelengths across (`s152-ag-across`); the order-one level at the Fermi energy
  vanishes at the center and peaks 2.2 nm out (`s152-ag-rmax`, from the first zero of J1'), matching the dark
  center and single bright ring of the image; the IBM paragraph and Figure 15.2's caption now say that the
  computed map is the IBM corral's, "from a peak at the center to the rim", and the closing sentence says
  the two figures show different corrals that one model explains.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | error: reflections alone give no degeneracy (rectangle, 15.1 box) | two sentences: the symmetry that counts exchanges equivalent directions; the stretched rectangle keeps reflections but its pairs split |
| science S2 | accept | constant gap only on an evenly spread electron density | "On a surface whose electrons are spread evenly, …" |
| science S3 | accept | crystals grown in glass, absorption measured at 4.2 K | "grown in glass, measuring their absorption at 4.2 K" |
| science S4 | accept | 1/L² overclaims for real CdSe | "the trend it captures, … grows roughly as 1/L²"; Quick example "smaller by roughly the factor" |
| science S5 | accept | all three terms carry 1/L² | "Every term of the box energy carries 1/L²" |
| science S6 | accept | packet asked for a hedge | "is usually read as a sign of hydrogen tunneling" |
| science S7 | accept | photo and text disagreed | order-one level explains panel a; Ag λF 7.4 nm; IBM statements marked as IBM (see above) |
| science S8 | accept | strings described one panel | caption, alt and long description for both panels; ellipse in the registry; no iron, no mirage |
| science S9 | accept | "near E_F" fits the Ag image only loosely | photo caption names no energy; "near E_F" kept only for the IBM image |
| science S10 | accept | ASCII hyphen as minus (same as numbers N4, build B2, style S17) | `XL_TXT` with U+2212 |
| numbers N1 | accept | (131)^1/2 rounds to 11.4 | 131.2 and 105.0 printed (4 figures); κ computed from the printed squares |
| numbers N2 | accept | exponent typed | `add_sci('s152-p6-inv', …, 4)`; `\val{s152-p6-inv-e}` |
| numbers N3 | accept | 13.2 prints 1239.8 eV nm | `sig(HC, 5)`; P15.3 answers 520 and 590 nm |
| numbers N4 | accept | true minus | as science S10 |
| numbers N5 | accept | numbers typed into alt strings | Figure 15.2 alt uses the computed spacing (asserted equal to λF/2); Figure 15.3 strings from registry variables |
| numbers N6 | accept | values typed that registry or computation hold | slo-c from T_C, slo-T = round(T_C + 273.15), cr-year from the history entry, cube-1/2 and five from the computed levels, P6 temperatures from the same; asserts for "STM at 4 K", "measured at 4.2 K"; ag-year parsed from the source string |
| numbers N7 | accept | 5.9e-5 rested on rounding 1.41 | the deuterium paragraph prints 1.414 (`s152-rd4`) and 5.7 × 10⁻⁵ |
| numbers N8 | accept (parts 1–3), reject part 4 | 23.3 pm, 23.0 and 2.07 eV overprecise; part 4 is a stated supposition | 23 pm, 2κd = 23, onset 2.1 eV (590 nm); Quick example unchanged |
| numbers N9 | accept | units did not balance | 2.1 kcal mol⁻¹ × 4.184 kJ kcal⁻¹ |
| numbers N10 | accept | ellipse keys missing | registry entry and script keys (see above) |
| style S1 | accept | calque | "On the night of" |
| style S2 | accept | "in two directions" reads as dimensions | "changes the box … in two ways" |
| style S3 | accept | wavefunction as subject of "tunnels" | Key idea rewritten, 31 words, particle tunnels through a thin wall |
| style S4 | accept | "therefore" 10 times, "hence" none | now therefore 5, hence 4, accordingly 4, thus 1 |
| style S5 | accept | clause mismatch in Math note 1 | "…leaves the second term unchanged, so the first term must be a constant, and by the same argument so must the second" |
| style S6 | accept | partial derivative explained twice | text now only cites Section 2.5; the Math note explains |
| style S7 | accept | "the occurrence" | "the sharing of one energy by several states" |
| style S8 | accept | "third term" (as science S5) | as science S5 |
| style S9 | accept | "stored dots" is registry jargon | "the smallest CdSe dots"; "have a confinement energy smaller by roughly the factor" |
| style S10 | accept | garden path | "slows a reaction that tunnels much more than it slows one that passes over its barrier" |
| style S11 | accept | "both effects" unclear, long insertion | "Soybean lipoxygenase-1 removes … and shows both a small activation energy and a large isotope effect." |
| style S12 | accept | "in just this way" vague | "The double mutation probably holds … farther apart, which widens the barrier and so raises the ratio." |
| style S13 | accept | serial commas | added in all listed places (text, practice, solutions) |
| style S14 | accept | real misconception, voice construction | "not … but rather standing waves of the copper's own electrons" |
| style S15 | accept | nonstandard name | "the Bessel function of order zero" |
| style S16 | accept | 55-word caption sentence, bare "(chosen)" | Figure 15.2 caption split; "a value chosen for the figure" |
| style S17 | accept | minus (duplicate) | as science S10 |
| style S18 | accept | fragment in long description | "The density is computed for …" |
| style S19 | accept | noun stack | "For a barrier the same height above its energy, its κ is accordingly …"; practice item (b) likewise |
| style S20 | accept | four-clause chain, citation twice | split; the first citation of 14.2 dropped |
| pedagogy P1 | accept | separation stopped one step short | trial named as functions of x and y alone; Math note gives the reason; new display with the one-dimensional equation and its wall conditions; E_x and E_y follow from 15.1 |
| pedagogy P2 | accept | first double integral asserted | prefactor split and a three-line display of the integral as a product, with the reason the y factor leaves the inner integral |
| pedagogy P3 | accept | "square of the zero" unexplained | link to 15.1 through the sine's nth zero nπ, without a bare k (packet collision rule) |
| pedagogy P4 | accept | 65.8 meV used an unnamed zero | Math note 3 names the order; the order-one zero 3.832 printed where the level is given |
| pedagogy P5 | accept | P15.7 gives only order zero | "51 standing waves of all orders, 5 of them of order zero (P15.7)" (`s152-p7-n`, asserted equal to the count) |
| pedagogy P6 | accept | as science S5 | as science S5 |
| pedagogy P7 | accept | quotient rule unnamed; division hidden | rule e^a/e^b = e^(a−b) named with Section 0.2 and the exponent shown; κ = (5 eV/0.0381 eV nm²)^1/2 = (131.2 nm⁻²)^1/2; the 4 eV line shows its division too |
| pedagogy P8 | accept | STM height picture against density ripples | science S2 clause, and in the box: the feedback pulls the tip back where more electrons are found; the ripples are in the density, the copper is flat |
| pedagogy P9 | accept | e^−310 beyond calculators | solution converts with Eq. 0.3: 10^(−310/2.3026) = 10^−134.63 = 10^0.37 × 10^−135 ≈ 2.3 × 10^−135 (new keys) |
| pedagogy P10 | accept | photo missing; figures not like with like | photo placed; each figure says which corral; reconciling paragraph |
| pedagogy P11 | accept | as style S2 | as style S2 |
| pedagogy P12 | accept | as style S3 | as style S3 |
| pedagogy P13 | accept | κd of Figure 15.1 not given | "For the barrier of Figure 15.1, κd is only 1.5, so there the estimate is rough, and the caption gives the exact fraction." |
| pedagogy P14 | accept | recalled results uncited | Section 14.1 for linearity, Section 14.3 for superpositions of different energy |
| pedagogy P15 | reject | the conversion inside an Arrhenius item is harmless practice of Section 0.1 and costs one line | none |
| pedagogy P16 | accept | product wavefunction's nodal lines never practiced | P15.2(d): the nodal lines of (2,2) and (1,4), with a solution |
| pedagogy P17 | accept | chosen value not marked | "(a value chosen for this item)" |
| build B1 | accept | Example 15.1 title alone at a column foot | `%` after the `\label` (no paragraph break after the title); rebuilt: the example now starts with its title and statement together (printed page 8, right column) |
| build B2 | accept | minus (duplicate) | as science S10 |
| build B3 | accept | "(b)" crowded the axis | panel labels placed in axes coordinates |
| build B4 | accept | axis labels without names | "Position, x/nm" and "Position, y/nm" |
| build B5 | defer | paragraphs inside tcolorbox boxes have no indent or space; a style-file matter outside this section | none; for the style-file owner and the editor-in-chief |

## Also

- Notation (for `work/ch15/notation_proposals_ch15.md`): E_x and E_y, the energies of the separated
  one-dimensional boxes (pedagogy P1), join the writer's list.
- Registry findings (work/ch15/flags_registry.json): N2, N3, N8 handled by the writer and unchanged; nothing
  new.
- Forward pointers: none. Headings: no rename (the style checker found none near-identical).
- `prose_stats`: 4,713 words, median 19, 0 short paragraph openers, 2 colons (0.4 per 1,000), no short pairs.

## Builds and checks (final state)

- Compute script rerun; `si_comma_check`: 0 hits. Figures rebuilt; Figure 15.2 looked at (labels clear).
- Print: veraPDF `PASS … book_print.pdf ua2`; no undefined references; the two overfull boxes are in the
  Chapter 19 and 20 opener stubs. Section on printed pages 5–10; `column_gaps.py --pages 5-10`: 0 columns
  over 10%. Example 15.1 starts with title and statement together; the In practice box starts at the foot
  of page 9 with five lines; Figure 15.3 at the top of page 10.
- HTML: built without errors; the first build had two LaTeXML math-parse warnings on the normalization
  display (a line starting with ×), fixed by rewriting it as a product of two integrals; final build 0
  parse warnings. Axe (own tab, FILTER for Ch15.S2, Ch15, Ch15.Sx*, Chx*, idx): `{"pages":19,"runs":76,
  "viol":[],"overflow":["Chx1.html"]}` (front matter, known). `axe.min.js` removed.
