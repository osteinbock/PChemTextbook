# Writer note: Section 8.3 Equilibria in solution and in biochemistry

Writer, Chapter 8 wave, 2026-11-12. Sandbox `sandboxes/s83/`. Files: `src/ch08_03.tex`,
`src/ch08_03_exercises.tex`, `src/ch08_03_solutions.tex`, `compute/ch08/ch08_03.py` (writes
`compute/out/ch08_03.tex`, 206 values), `figures/ch08_03_fractions.{pdf,svg,csv}`,
`figures/ch08_03_agcl.{pdf,svg,csv}`; registry additions in `registry/data.json` (below).

## Length

About 2,980 words by `tools/prose_stats.py` (displays, figures and inline math not counted)
against the target of 3,200 (4 pages x 800), so about 7 percent below the target and well inside
the band. In print the section fills a little under five pages including two figures (pp. 115–119
of the sandbox PDF, starting below the chapter opener). Every item of the outline row and the packet's scope is covered: K_a and pK_a from
Delta_r G°, the Math note, the proton convention, pH through the activity with one number for
the activity coefficient, K_w (Quick example), K_a K_b = K_w, the weak-acid estimate with its
check, buffers and Henderson–Hasselbalch with a figure and a worked number, the blood box, K_sp
from formation values and with gamma_±, salt and common-ion effects (Worked example and a second
figure), the biochemical standard state with the Delta_r G'° relation derived, ATP hydrolysis,
coupled reactions (glucose phosphorylation, at standard and at red-cell concentrations) and the
misconception. I stopped there rather than add a paragraph without a number behind it (the
obvious candidates, the kinetic stability of ATP and a measured K_sp of AgCl, have no registry
source; see below).

Prose stats: median sentence 20 words, 1 short paragraph opener (the "(a)" line of the Worked
example's answer), 4 colons (1.3 per 1,000 words), 1 "Hence", 2 "accordingly", no "notice",
"very" or "really", no sentence over 40 words outside displays, no paragraph over six sentences,
no numbers of 10,000 or more in prose.

## Registry values added (sandbox registry, `materials`)

Both entries written with `tools/registry_json.py dump()`; the file re-dumped byte-identical
before the edit.

1. `materials.blood_acid_base` (4 properties): apparent pK' 6.10 of CO2/HCO3- in plasma at 37 °C;
   CO2 solubility coefficient 0.0306 mmol L-1 mmHg-1 = 0.23 mmol L-1 kPa-1; reference point pH
   7.40, pCO2 5.33 kPa = 40 mmHg, plasma bicarbonate 24.5 mmol/L, 37.0 °C; reference ranges for
   arterial blood (women pH 7.38–7.44, men 7.37–7.43, with pCO2 and bicarbonate ranges). Source:
   O. Siggaard-Andersen, "Acid-Base Balance", article for the Encyclopedia of Respiratory Medicine
   (Laurent and Shapiro, eds., Elsevier/Academic Press, 2006), author's manuscript of February
   2005 posted at https://www.siggaard-andersen.dk/AcidBaseBalance.pdf (text read from the PDF;
   pK and alpha on manuscript p. 3, reference point in the Van Slyke table legend p. 3, ranges in
   Table 1 p. 4). This replaces the NCBI source the registry agent could not reach (its "Missing"
   list: blood pH and bicarbonate). Unsure: the printed encyclopedia's page numbers are not in the
   manuscript, so the entry cites manuscript pages; the source rounds alpha to 0.23 per kPa
   (0.0306 x 7.50062 = 0.2295), and the text uses its 0.23.
2. `materials.erythrocyte_nucleotides` (2 properties): ATP 1729 and ADP 240 micromol per liter of
   red cells (medians, HPLC) and Pi 1.11 mmol per liter of red cells (mean), venous blood of 15
   sedentary young men at rest; Pi 1.39 mmol/L right after exercise. Source: Dudzinska et al., J.
   Physiol. Sci. 68, 293–305 (2018; online 2017), doi:10.1007/s12576-017-0536-x, CC BY 4.0, Table 3
   and Table 2 (full text via Europe PMC, PMC5887001). Unsure: medians and a mean are mixed as the
   paper reports them; the paper's Table 3 has internal inconsistencies in other cells (post-exercise
   medians outside their quartile ranges), not in the rest values used here. These are total
   concentrations (free plus Mg-bound), which matches the "sum of species" convention of the
   IUBMB tables. No open source gave all three of ATP, ADP and Pi for muscle or liver (31P MRS
   cannot see ADP; Veech et al. 1979 is behind a 403).

## Registry findings (`work/ch08/flags_registry.json`)

- N3 (K_b of ammonia): handled. E8.2 takes pK_w from the IAPWS formula
  (`species.H2O.pKw_formula_iapws`, evaluated in the script at 298.15 K and 1 bar with the WebBook
  density; all six IAPWS check values reproduced to 2e-6), 13.9944, printed 13.99; the two-decimal
  table is not used.
- N1 (Haber–Bosch year), N2 (K of steam reforming dimensionless) and N4 (entry counts) do not
  concern this section.

## Choices and departures from the packet

- **Acetic acid from formation values: not possible.** The registry has no aqueous formation values
  of acetic acid or acetate (registry note: the NBS tables have no text layer). Acetic acid enters
  through its measured Delta_r G° and pK_a (Goldberg et al.); the formation-value calculation is
  done for the H2PO4-/HPO4^2- pair from CODATA (pK_a 7.21 against the measured 7.20). The honest
  lesson the packet asked for is carried by the CODATA uncertainty: 1.5 kJ/mol in one formation
  enthalpy is 0.26 pK_a units. I chose phosphate over carbonate because the registry note flags
  the carbonate agreement as a consistency check only (both rest on the same measurements); it
  flags no such dependence for phosphate, but I have not checked the CODATA sources myself.
- **K_sp of AgCl has no measured comparison.** No measured K_sp or solubility of AgCl is in the
  registry; the text gives the CODATA value only. A measured solubility would be a good addition.
- **Debye–Hückel slope.** The text uses A_DH = 0.510, from 3 A_phi/ln 10 of the Fernandez et al.
  entry (0.50977). The Hamer–Wu 0.5108 would print 0.511; the script checks that it changes no
  printed result (gamma_± at 0.0100 mol/kg: 0.889 either way). If Section 7.5 prints 0.511 or
  0.5108, the chapter reader may want one value.
- **Temperature in the misconception box:** 298.15 K for both terms (the tables' temperature),
  said in the box; the 310 K result is given in one clause (−55.2 kJ/mol; the standard value moved
  to 310 K with the table's Delta_r H'°).
- **Delta_r G'° relation** is derived in the text in two lines (no Derivation box: the four-box
  budget is used by Quick example, In practice, Worked example, Common misconception). Labeled
  `eq-ch08-eqs-prime`. The text says that the tables also sum over protonated and Mg-bound
  species, so the simple n-proton formula is the principle, not the tables' recipe.
- **Coupled reaction at cellular concentrations.** I added the equilibrium ratio
  [Glc6P]/[Glc] with phosphate alone (1.0e-5) and coupled to ATP (3.3e4) at the red-cell
  concentrations, which makes "coupling" concrete and introduces the red-cell data before the
  misconception uses them.
- **Activity and the weak acid.** One paragraph shows that with gamma_± the pH of a weak acid is
  unchanged to first order (a_H+ = (K_a c)^1/2), while the amount ionized rises by 1/gamma_±
  (4.4 percent). This is correct but may surprise a checker; it follows from K_a = gamma_±^2 x^2/c.
- **Blood box without alpha.** The clinical solubility coefficient is usually written alpha, which
  notation.md reserves for the expansion coefficient; the box writes it in words ("0.23 mmol/L for
  each kilopascal") and uses [CO2], so no new symbol is needed. pK' follows the packet. The acute
  hyperventilation example (pCO2 4.00 kPa, bicarbonate held) is a model case chosen in the script.
- **Symbols used that are not yet in notation.md** (the packet's batch): K_a, K_b, K_w, K_sp, pK_a,
  pK_w, pK_sp, pK_b (exercises), pH, pOH (one exercise solution), pMg, pK' (blood), b°, c°,
  gamma_±, nu_+, nu_−, nu, I, A_DH, Delta_r G'°, Delta_f G'°, Delta_r G', K'. The unknown x of the
  weak-acid estimate is the general-chemistry ICE-table variable, as the packet's own wording
  uses it. No other new symbols; the Worked example writes the solubility as b_Ag+ rather than a
  new letter.
- **Interpretive sentence, hedged:** the entropy of acid ionization is attributed to water bound
  and oriented by the new ions ("The usual interpretation is ..."). A checker may want it cut.
- **Hexokinase** is named once as the enzyme of the coupled step; "red blood cells draw their
  energy from glucose" is general physiology without a registry source.
- **Numbers written as words or digits by hand:** only definitional ones (b° = 1 mol/kg,
  c° = 1 mol/L, activity 1 = pH 0, 1 mmHg). pH 7, pMg 3 and 0.25 mol/L come from `\val`, checked
  against the registry's condition string.

## Figures

- `fig-ch08-eqs-fractions` (`ch08_03_fractions`): fractions of acetic acid and acetate against pH,
  pK_a and half marked by dotted lines, buffer band shaded; labels on the plot, garnet solid and
  blue dashed. Rendered and checked; the pK_a label first sat on the dashed curve and was moved
  below the crossing, with the vertical dotted line stopped above it.
- `fig-ch08-eqs-agcl` (`ch08_03_agcl`): solubility of AgCl against added KNO3 and NaCl on a log
  axis, computed with the limiting law up to 10 mmol/kg, ionic strength including the dissolved
  AgCl (iterated). The NaCl label first overlapped its curve and was moved above it.
- Both have alt text (under 150 characters, asserted) and long descriptions through `\val`, and CSV.

## Exercises

Six exercises and two problems: pK_a and K_a of the ammonium ion from Delta_r G° (Math skill
label, the one place the ln/log10 conversion is the point); K_b of ammonia (flag N3); pH of an
ammonia solution with the check; K_w and neutral pH at 310 K by van 't Hoff (cites 8.2 and 3.3);
Delta_r G' of ATP after exercise (measured Pi from the same source); number of ATP for a chosen
endergonic step (+80.0 kJ/mol, an input chosen in the script); P: derive Delta_r G'° − Delta_r G°
and evaluate it for ATP4- hydrolysis; P: an acid load on the bicarbonate buffer with and without
the lungs. The packet's suggested mineral-in-seawater exercise and the iterated solubility problem
were left out: the registry holds no sparingly soluble carbonate or sulfate (CODATA lacks the
solids, registry note).

## Build and checks

- `build_figures.ps1` ran (all compute scripts and TikZ figures), then `build_print.ps1`: no
  undefined references, veraPDF `PASS ... book_print.pdf ua2` (final build, 2026-11-12).
  Pages 115–119 rendered and checked by eye.
- `build_html.ps1`: Ch8.S3.html has 4 box titles, no leftovers. MathML checked: pH is a single
  upright `<mi>pH</mi>`, pK_a an upright p, the prime an `<mo>′</mo>`, ion charges as
  superscript `<mo>+</mo>`/`<mo>−</mo>`.
- axe-core with the packet's FILTER (14 pages: Ch8, Ch8.S3, Ch8.Sx1–2, Chx1, Chx2, Chx1.Sx1–7,
  idx; 56 runs at 320 and 1000 px, details closed and open): 0 violations. The first run found
  320 px overflow from inline reaction equations, two wide aligns and two long inline chains in
  the solutions; reactions were split at the arrow (`$A$ ${}\rightleftharpoons B$`), the aligns
  re-set on shorter lines, and the final run has no overflow. `axe.min.js` removed afterward.
- The placeholders in the sandbox carry the new labels (`sec-ch08-constant`, `-shifting`,
  `-compositions`), so no reference prints as ??.
- Source files are CRLF, like the rest of `book/src`.
