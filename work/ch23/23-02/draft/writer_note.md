# Writer note, Section 23.2 Fluorescence and phosphorescence

Writer agent, 2026-11-15 (prompt writer_common_v4 + writer_part4_2026-11-15; sandbox s232).

## Storyline (written before drafting)

- **Question:** Why does GFP, lit with blue light, glow green a few nanoseconds later, and what
  decides how much of the absorbed light comes back out?
- **Answer:** The excited molecule relaxes to the lowest level of its first excited singlet and
  emits from there, at lower energy than it absorbed; from that level fluorescence, internal
  conversion and intersystem crossing compete as first-order steps, so the lifetime is the inverse
  sum of their rate constants and the quantum yield is the radiative share. A quencher or a nearby
  acceptor adds one more step, which then measures a concentration or a distance.
- **Entry:** the result first (as the packet proposes): GFP-S65T absorbs at 492 nm and emits at
  509 nm, about 2.9 ns later; both the color shift and the delay are read from one diagram.
- **Steps (one per subsection):**
  1. The Jablonski diagram (states and paths, Figure 23.1; the misconception).
  2. Emission from the lowest excited state (Kasha's rule and its basis in the energy gaps, the
     Stokes shift of GFP against quinine, the mirror image with anthracene's two 0–0 bands).
  3. Lifetimes and quantum yields (Math note: rate constants add; Worked example 23.1 on GFP; Your
     turn on anthracene).
  4. A quencher opens one more path (Stern–Volmer, Figure 23.2; NATA/acrylamide against the
     encounter limit; collisional versus static in one paragraph).
  5. A ruler for nanometers (FRET, Math note on 1/r^6, Figure 23.3; In practice on the
     multi-laboratory DNA benchmark).

## Files

- `sandboxes/s232/src/ch23_02.tex`, `ch23_02_practice.tex` (7 Practice items, 3 Challenges),
  `ch23_02_solutions.tex` (each ends with a line "Answer: …"; `\answer` is not defined in SB).
- `sandboxes/s232/compute/ch23/ch23_02.py` → `compute/out/ch23_02.tex` (s232- keys), figures
  `ch23_02_sv.{pdf,svg,csv}`, `ch23_02_fret.{pdf,svg,csv}`.
- `sandboxes/s232/figures/src/ch23_02_jablonski.tex` (TikZ) → `figures/ch23_02_jablonski.{pdf,svg}`.
- `sandboxes/s232/audit_s232.js` (copy of the shared audit script with the packet's FILTER).

## Length

Body text about 2,860 words by `prose_stats.py` (target 3,200; band 2,560–3,840), so about 11%
below the target. Why: the packet's budget assumed time scales for the Jablonski steps and a stored
triplet lifetime (phosphorescence numbers, a phosphorescence practice item), and a measured
Stern–Volmer data set; the registry has none of these (registry_values.md, "Missing"), so those
parts are qualitative or computed and shorter. I added content only where it carries a number or a
step (Kasha's rule from the energy gaps; quinine's Stokes shift; the radiative lifetime of GFP; one
encounter per lifetime at half quenching; FRET read from intensities; FRET between fluorescent
proteins in cells) and stopped there rather than pad.

## Paragraph openers in order (should read as the argument)

1. Green fluorescent protein (GFP), the label that Section 12.2 followed through a living cell,
   absorbs blue light and gives back green.
2. The Jablonski diagram (Figure 23.1) draws the electronic states of a molecule as horizontal lines
   on an energy scale, … and marks every way between them with an arrow.
3. Most of what follows absorption happens without any light, through collisions and radiationless
   passages between states.
4. From the lowest level of S₁ the molecule can also emit a photon and return to S₀, and this
   emission between states of the same multiplicity is fluorescence.
5. (Misconception) Some students picture phosphorescence as fluorescence that happens to take longer.
6. Vibrational relaxation and internal conversion among the excited states are far faster than
   emission, so a molecule rarely emits from S₂ or from an upper vibrational level of S₁.
7. Emission therefore lies at longer wavelength than absorption, and the reason is again the
   vibrational levels.
8. For GFP-S65T, ν̃_abs = 1/λ_abs is 20,330 cm⁻¹ and ν̃_em is 19,650 cm⁻¹, so the Stokes shift is
   680 cm⁻¹.
9. When the vibrational levels of S₀ and S₁ are spaced alike, the emission band repeats the
   absorption band reflected about the 0–0 line.
10. The decay of S₁ can be watched directly, because a short flash … excites many molecules at once.
11. (Math note) Competing first-order steps that drain one species add their rate constants.
12. The fluorescence lifetime is the time in which the excited population falls by the factor e.
13. Two limits show what the equations mean for a real molecule.
14. (Worked example 23.1, Method, Answer, the student's question, Your turn)
15. A molecule that meets the excited fluorophore and takes away its energy is a quencher, Q, and the
    process is quenching.
16. Without quencher, the lifetime is τ₀ and the yield is Φ_F,0.
17. Acrylamide quenches the fluorescence of the amino acid tryptophan, and NATA … serves as its
    model in water.
18. The rate constant can be compared with the ceiling that diffusion sets.
19. Equal ratios of yields and of lifetimes, as Eq. 23.3 requires, mark collisional quenching.
20. An excited molecule can also hand its energy to a second molecule nearby without emitting a
    photon.
21. Transfer is one more first-order path out of the donor's excited state, and its share is the
    efficiency of transfer.
22. (Math note) A dependence on the sixth power of a distance is steeper than intuition suggests.
23. The Förster distance depends on the pair of dyes and grows with the overlap …
24. A measured efficiency fixes the distance well between about half and twice R₀ (Figure 23.3).
25. (In practice) A ruler is only as good as its calibration, and FRET has been put to a blind test.

**Share of words before the main result:** the main result (the lifetime as the inverse sum of
rate constants, Eq. 23.1, with the yield as the radiative share, Eq. 23.2) first appears after
1,364 of 2,859 words (48%). The lead states it in words in its first paragraph ("Their rate
constants fix both the delay and the share of absorbed photons…"), so the reader knows where the
section goes by the end of the first column; the Jablonski diagram and the Stokes shift come first
because the packet's storyline puts the states before the rates.

**prose_stats:** 2,859 words, 136 sentences, median 19, 7 short sentences (2.4 per 1k), 0 short
paragraph openers, 2 colons (0.7 per 1k), 0 short pairs. "hence" once in the section (and none in
the solutions after an edit), no "notice", "very", "really"; no paragraph over six sentences except
the misconception box (seven counting its italic statement); no sentence over 40 words outside
displayed equations.

## Figures

1. **Figure 23.1 `fig-ch23-flu-jablonski`, TikZ schematic: needs a human editor's review**
   (figures_and_accessibility.md §4). S0, S1, S2 in one column, T1 offset right and below S1;
   straight garnet arrows for absorption (two), fluorescence and phosphorescence; wavy slate arrows
   for IC (S2→S1, S1→S0), VR (in S1 and T1), ISC (S1→T1, T1→S0). Every arrow is labeled; VR, IC
   and ISC are spelled out in the caption and in the long description. Rendered and inspected at
   column width; one label overlap (phosphorescence on the S0 vibrational lines) fixed.
2. **Figure 23.2 `fig-ch23-flu-sv`**: Stern–Volmer lines computed from the stored K_SV (no measured
   points exist in the registry; the caption and the text say the points were published only as a
   graph). Two lines (NATA in water, native spectrin) because their slopes carry the one message.
3. **Figure 23.3 `fig-ch23-flu-fret`**: Φ_T against r for Atto 550/Atto 647N (R0 = 6.26 nm), with
   R0 and Φ_T = 1/2 marked and the band R0/2 to 2R0 shaded.

Axis labels use an upright Unicode Φ (matplotlib mathtext has no reliable italic Greek in Arial);
the editor may prefer italic.

## Registry values added to SB's registry (with source; merge needed)

- `species.GFP_S65T.quantum_yield_fpbase` = 0.64. Source: FPbase entry GFP(S65T),
  https://www.fpbase.org/protein/gfp-s65t/ (attributes table "QY 0.64"), read 2026-11-15; primary
  reference listed there: Heim, Cubitt and Tsien, Nature 373, 663–664 (1995), paywalled, **not
  read**. FPbase site content is CC BY-SA 4.0; a single value is a fact. The registry had GFP's
  maxima and lifetime but no yield, which the Worked example needs. The text says that yield and
  lifetime come from different laboratories. A checker may want the primary paper confirmed.
- `materials.fret_dna_benchmark.benchmark_results_hellenkamp`: 20 labs; s.d. of E 0.02–0.05;
  low-efficiency peak about 0.25 uncorrected, about 0.15 fully corrected; R0 uncertainty 7%. Read in
  the open PMC copy (PMC6121742) of Hellenkamp et al., Nat. Methods 15, 669 (2018), CC BY 4.0; the
  quotes are in the entry. The paper does not name the sample of the low peak explicitly (it is in
  the discussion of Fig. 2, samples 1-lo and 1-mid, both Atto 550/Atto 647N), so the In practice
  box uses R0 = 6.26 nm for it; stated in the entry's conditions. The per-sample mean efficiencies
  (Supplementary Table 4) were not read.
- No other registry change. The file was written with `tools/registry_json.py dump()`; a diff
  against a pre-edit copy shows only the two additions.

## Registry notes and the numbers check, as they touch this section

- Anthracene's yield (PhotochemCAD/Berlman, conditions not stated) and lifetime (Boens, 20 °C,
  deoxygenated) are combined only in the Your turn, which says so.
- GFP-S65T yield (FPbase) and lifetime (Swaminathan) are also from different sources: the Worked
  example says so.
- Emission maxima from data files (±1 nm) are quoted to the nearest nm: anthracene 375 and 397 nm
  (396.5 half up), fluorescein 540 nm, quinine 451 nm. Anthracene's vibronic spacings therefore
  print to two figures only ("about 1500 cm⁻¹" on both sides); quinine's Stokes shift to two
  figures (about 6600 cm⁻¹; the registry's 6604 uses 347.5 and 451.0).
- Flag N5 (angstrom): R0 printed in nm, converted in the script. N1–N4, N6–N8 do not touch 23.2.
- NATA quenching temperature is not stated in the source; the encounter-limit comparison is made at
  298.15 K and hedged in the text ("if the measurements were made near 25 °C").

## Notation used that is not in notation.md (proposals, format of §9)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| S₀, S₁, S₂, T₁ (upright) | ground and excited singlet states, lowest triplet (labels) | 23.2 | proposed (packet form) |
| *k*<sub>F</sub>, *k*<sub>IC</sub>, *k*<sub>ISC</sub>, *k*<sub>q</sub>, *k*<sub>T</sub> | rate constants of fluorescence, internal conversion, intersystem crossing, quenching (second order), energy transfer | 23.2 | proposed (packet form; *k*<sub>P</sub> not needed) |
| *τ*, *τ*<sub>0</sub>, *τ*<sub>D</sub>, *τ*<sub>DA</sub> | lifetime of the excited state; without quencher; donor alone; donor with acceptor | 23.2 | proposed |
| *Φ*<sub>F</sub>, *Φ*<sub>F,0</sub>, *Φ*<sub>T</sub> | fluorescence quantum yield (without quencher); efficiency (quantum yield) of transfer | 23.2 | proposed (packet form) |
| *r*, *R*<sub>0</sub> | donor–acceptor distance, Förster distance | 23.2 | proposed |
| *λ*<sub>abs</sub>, *ν̃*<sub>abs</sub>, *ν̃*<sub>em</sub> | wavelength and wavenumbers of the band maxima | 23.2 | proposed |
| *v*<sub>abs</sub> | rate of absorption (amount per volume and time), only in C23.1 | 23.2 | proposed; could be written in words instead |

K_SV is not used as a symbol: the text writes the slope as *k*<sub>q</sub>*τ*<sub>0</sub>, "often called the
Stern–Volmer constant". No *E* for the efficiency (named once in words), no *η* except viscosity.

## Builds and checks (final sources, 2026-11-15)

- `build_figures.ps1`: compute scripts of Chapters 21–24 ran; `ch23_02_jablonski` PDF + SVG (20 text
  elements). Figures 23.2 and 23.3 rendered and inspected.
- `build_print.ps1`: no undefined references; veraPDF `PASS … book_print.pdf ua2`.
- `si_comma_check.py`: 0 hits (thousands-comma values such as 20,330 cm⁻¹ are in text mode).
- `build_html.ps1`: "Conversion complete: No obvious problems"; `Ch23.S2.html` h1 1, box titles 3.
  (An earlier build warned on two math splits with unbalanced parentheses; fixed.)
- Headless axe (`audit_s232.js`, packet FILTER): 19 pages, 76 runs, 0 violations, 0 pages wider than
  320 px. (The first audit found two overflows: Eq. 23.4 on one line and one inline equation in the
  C23.1 solution; both split.)
- `column_gaps.py --pages 5-9`: 0 columns with a gap over 10%.
- MathML: S₁, T₁ come out as `<mi mathvariant="normal">S</mi>` with a numeral subscript; k_IC, k_ISC
  as multi-letter `<mi>` subscripts (upright); (r/R₀)⁶ as a superscripted parenthesized fraction.

## Decisions and deviations

- **Worked example on GFP** (packet's recommendation) needed a yield that was not stored; added
  from FPbase (above). Your turn on anthracene (the only other dye with both τ and Φ stored);
  fluorescein appears in P23.1 (Stokes shift), quinine in the text (large Stokes shift).
- **Mirror image**: words plus one sentence of anthracene numbers (0–0 bands 376/375 nm, spacing
  about 1500 cm⁻¹ each side). 23.1 may use anthracene's absorption progression for Franck–Condon
  structure (its registry rows were stored for 23.1); the chapter editor should check for overlap.
- **Phosphorescence**: no triplet lifetime is stored, so no phosphorescence number; P23.5 is
  qualitative (oxygen and the triplet lifetime). Time scales of the Jablonski steps are given only
  as "typically within picoseconds" (vibrational relaxation, hedged) and relative words.
- **Kasha's rule exceptions**: "rare", none named (no source).
- **Forward pointer**: none.
- **Boxes**: Common misconception, Worked example, In practice (3); two Math notes. No Quick example.
- **In practice** uses the benchmark's precision and accuracy numbers instead of a single measured
  efficiency (none stored); the distances it prints are computed by the script from those values.
- **Stated choices** (printed as such): 10 ns after the flash; k_F halved in the Worked example;
  0–0.20 mol/L in Figure 23.2; 0.100 mol/L in P23.3; Φ_T = 0.25 in P23.6; 5.0 and 6.0 nm in P23.7;
  hypothetical lifetimes and ratios in C23.2 and C23.3.
- **History**: none told, so no history keys and no historical image.
- **Interactive (not built)**: a FRET slider moving the acceptor along Figure 23.3's curve, with a
  readout of Φ_T and the donor lifetime; or a Stern–Volmer slider for [Q] updating the decay curve
  e^(−t/τ). Figures 23.2 and 23.3 are their static equivalents.
- **Cross-references cited**: 10.1 (flash photolysis, Eq. 10.4 pseudo-first order), 10.2 (Eq. 10.5,
  lifetime 1/k), 10.3 (Eq. 10.13), 10.5 (Eq. 10.24, in C23.1), 11.1, 12.2 (Eq. 12.12), 13.2
  (Eq. 13.12), 17.3, 18.4, 19.3 (O₂ triplet), 22.1, 23.1.
