# Editor log: Section 9.1 Electrochemical cells

Editor, 2026-11-13. Sandbox `sandboxes/s91`; brief `work/prompts/editor_common_v3.md` plus the
orchestrator's root points. `opchem-print.sty` copied from `book/` before building.

## Root points from the orchestrator (all applied)

| Point | What changed |
| --- | --- |
| Aluminum box: heat | Script forms ΔrH° at 1233 K from the registry's JANAF ΔfH rows (+2196.6 kJ/mol, 20.4 MJ/kg). Box now says: Gibbs energy stored 12.8 MJ/kg (25%); enthalpy of the products rises by 20.4 MJ/kg because the reaction takes up TΔrS° (7.6 MJ/kg) as heat; the bath receives about 32 MJ/kg, the electrical energy minus ΔrH°. Agrees with P9.2 |
| Aluminum box: 1.2 V | Now "the same 1.2 V that an energy analysis of the U.S. industry computes as the theoretical minimum"; no "good agreement", no "quoted for industrial cells" |
| Aluminum box: like with like | New registry key `materials.aluminum_smelting.energy_modern_cell_doe` = 14.43 kWh (DC)/kg, DOE report Appendix M, Table M.1, printed p. 131 (read in the PDF's text layer, 2026-11-13: cell total 4.60 V, ACD 4.5 cm, 95% current efficiency). The box's 14 kW h is compared with it; the 1999 range and the 1995 U.S. average are dropped from the box (their registry entries stay) |
| 1.711 V | "At 298.15 K, with solid aluminum, the reaction would need 1.711 V" (JANAF reference state of Al at 298.15 K is the solid) |
| Daniell history | Linda Hall page re-read 2026-11-13: original design in "separate but adjacent jars, connected by a 'salt bridge'" (a pipe); the ceramic jar came later. Text: "with its two solutions in separate but adjacent jars joined by a connecting pipe. At its copper, copper ions rather than hydrogen ions took up the electrons, and so the cell gave off no hydrogen bubbles. It later powered the signals sent during the attempts to lay a cable across the Atlantic." The "rather than sulfuric acid" reason is gone; no solution is named for 1836. Registry `history.daniell-cell-1836` statement rewritten to the page, with a note |
| Lead: Gibbs energy as heat | "The reaction releases its whole reaction enthalpy as heat, and none of it does work." |
| "far on the side of its products" | Now "the composition of such a cell lies far from equilibrium, with ΔrG many times RT below zero"; RT/F scale stated "with z = 1" |
| Derivation: zero current vs charge passed | Assumption now an outside voltage short of E by an infinitesimal amount, current vanishingly small, zero current as the limit of a very small current |
| Sign reason | Derivation: electrons are negative, so they lose energy moving toward the higher potential (as a mass falling), hence the cell delivers zFEΔξ. Cell-diagram paragraph: electrons move toward the higher potential, left to right, and reduce at the right electrode |
| Right-hand electrode rule; diagram exercise | Cell-diagram paragraph: the metal that connects to the wire stands at each outer end, so the right-hand electrode is written in reverse order, metal last (Cu²⁺(aq) | Cu(s)). New exercise `exr-ch09-cel-diagram` (prints E9.7): zinc and hydrogen electrodes described in words; write the diagram, cell reaction and z; full solution |
| Unit check twice | Main-text check deleted; the derivation's check now carries "a volt is a joule per coulomb" |
| Daniell ΔrS° precision | `cell()` takes the decimals of the least precise entropy (units place when S°(Cu²⁺) = −98 enters): ΔrS° = −20 J K⁻¹ mol⁻¹, TΔrS° = −6.0, ΔrG° = −212.3 kJ/mol, E° = 1.100 V (1 mV from 1.101 V), 3.247 kJ/g, P9.1 share 2.7%; Your turn ΔrS° −193 (not printed) |
| Chosen values | Script docstring lists the chosen inputs; comments on V1, E3 and P2 inputs; E9.3 and P9.2 start "Suppose that"; P9.2's voltage printed 3.100 V |
| 2F unit | "The charge that passes per mole of zinc, 2F = 192,970 C mol⁻¹, or 2,952 C g⁻¹" |
| 1.100 V opposed | "Opposed by less than its measured 1.101 V" (`s91-dn-Emeas`) |
| S°(H2) | 130.680, as Section 5.1 prints it |
| E9.2 precision | Both ΔrG° to 0.1 kJ/mol (199.7, 99.9), "half the value of (a) within rounding" |
| e and N_A mantissas | Split from the registry values' repr; no typed strings |
| Derivation title | "Reaction Gibbs energy from the cell potential" renamed **"Electrical work of a cell at balance"** (near-identical to Engel & Reid 1st ed. §11.6, standing title rule); for the CHANGELOG row |
| British usage | "the other way around"; "dead" cell |
| Serial commas | Five lists (text lines of the WE data, Your turn data, the derivation's unit list, the Daniell forward run; E9.4 data twice) |
| Six awkward passages | T7 (electrodes "run"), T8 (Atlantic sentence), T9 (aluminum entropy clause), T11 (charge sentence pair), T12 (Faraday's law clause), T13 (electrode-type topic sentence); also T14 in the P9.2 solution |
| Sentence opening with "Derivation 9.1" | Joined to the previous sentence ("…, which Derivation 9.1 turns into") |
| Bars in MathML | Every cell diagram in text, caption, exercises and solutions now writes single bars as `\mathrel{|}` and a split piece's double bar as `{}\mathrel{\|}` |
| Long description; alt text | Long description ends with the cell diagram in Unicode and in words; alt text 131 characters |
| Figure labels | "high-resistance voltmeter" raised from y = 5.2 to 5.45, clear of the "electrons" labels |
| Plural index entries | `\opchemterm{electrodes}\index{electrode}`, `\opchemterm{half-reactions}\index{half-reaction}` |

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | Electrical energy minus Gibbs energy is not the heat released; TΔrS is taken up | Box energy balance with ΔrH° at 1233 K (root point) |
| S2 | accept | Wrong reason for no bubbles; 1836 construction not in the source | Lead history rewritten to the Linda Hall page; registry statement corrected |
| S3 | accept | Beaker heat is −ΔrH, as the Worked example says | Lead sentence |
| S4 | accept | E at the cell composition says far from equilibrium, not where equilibrium lies | RT/F paragraph |
| S5 | accept | DOE 1.2 V is a computed minimum | Box wording |
| S6 | accept | "Property of the electrodes" contradicted the text | "an intensive property of the cell" |
| S7 | accept | Height-as-voltage analogy muddled | Recast: "only the energy the water gives up as it falls" |
| S8 | accept | Arrows through a high-resistance voltmeter puzzle | Caption clause on what the arrows show |
| S9 | accept | Sign of the Gibbs energy per charge | "the fall in Gibbs energy of the reaction per unit of charge passed" |
| S10 | accept | 298.15 K value is for solid Al | "with solid aluminum" |
| N1 | accept | S°(Cu²⁺) = −98 is given to the units place | ΔrS° −20 and all that follows (root point) |
| N2 | accept | 3.10 V does not support 598.2 | P9.2 voltage 3.100 V |
| N3 | accept | Same as S5 | Box wording |
| N4 | accept | 2F is in C mol⁻¹ | Misconception box |
| N5 | accept | Chosen inputs unlabeled | Docstring and comments |
| N6 | accept | P9.2's voltage read as a fact | "Suppose that…" (also E9.3) |
| N7 | accept | Hand-typed mantissas | Split from registry repr |
| N8 | accept | Mixed bases; direct check exists | 14.43 kWh/kg key added and used; range and 1995 average dropped from the box |
| N9 | accept in part | S°(H2) appears at two precisions in the book | 130.680 as in 5.1; S°(OH⁻), S°(Cl⁻) left as stored (no other printing to agree with in scope) |
| N10 | accept | Two precisions side by side | Both 0.1 kJ/mol, "within rounding" |
| N11 | accept | Real cell balances at the measured E° | `s91-dn-Emeas` |
| N12 | reject | The entry's conditions already quote "4.60 V(dc)" from p. 45; the script's format follows that quotation | none |
| N13 | reject | The source says the porous jar came later; the statement is rewritten to the source instead | Registry statement (see S2) |
| T1 | accept | Box title near-identical to Engel & Reid §11.6 | Renamed "Electrical work of a cell at balance" |
| T2 | accept | Unit check twice | Main-text check deleted |
| T3 | accept | Sentence opened with a cross-reference | Joined to previous sentence |
| T4 | accept | British | "around" |
| T5 | accept | British | "dead" |
| T6 | accept | Serial commas | Five places |
| T7 | accept | "Runs" a half-reaction | "the half-reaction … is", "has the half-reaction" |
| T8 | accept | Awkward | Rewritten, wording kept within the source (it names "communications", not operators) |
| T9 | accept | Loose causal chain | Checker's wording, with "with solid aluminum" |
| T10 | reject | The ratio is E9.6's answer; S4's fix addresses the sentence | none |
| T11 | accept | Split thought | One sentence |
| T12 | accept | Note-like phrase | Checker's wording |
| T13 | accept | Abstract topic sentence | Checker's wording |
| T14 | accept | P9.2 explanation mixed reversible heat and dissipation | Checker's wording |
| T15 | accept | Bath never introduced | "The cell stands in a water bath." |
| T16 | accept | Long description lacked the diagram | See B2 |
| P1 | accept | Zero current vs charge passed | Derivation assumption (root point) |
| P2 | accept | Sign step asserted | Derivation and cell-diagram paragraph |
| P3 | accept | Rule for the right-hand electrode missing | Cell-diagram paragraph |
| P4 | accept | No item asks for a diagram | New exercise `exr-ch09-cel-diagram` (E9.7) with solution |
| P5 | accept | Same as T2 | — |
| P6 | accept | Same as S4 | — |
| P7 | accept | Same as S3 | — |
| P8 | accept | Hidden algebra in the Worked example | ΔrG° = ΔrH° − TΔrS° named; TΔrS° = 298.15 K × (−20 J K⁻¹ mol⁻¹) shown; −(−6.0) written out |
| P9 | accept | Work-to-voltage step skipped | Clause: the source does zF times its voltage per mole of reaction |
| P10 | accept | E9.3 needs current × time = charge | "A current of one ampere carries one coulomb per second…" |
| P11 | accept | Same as S8 | Caption clause |
| P12 | accept | Half of E9.6 copied the text's value | E9.6 compares with the text's 25.7 mV; solution uses `s91-RTF` |
| B1 | accept | Paired bars grouped as absolute-value fences | `\mathrel{|}`, `{}\mathrel{\|}` throughout (root point); print spacing checked |
| B2 | accept | Long description lacked the diagram | Added in Unicode and words |
| B3 | accept | Alt text 161 characters | 131 |
| B4 | accept | Crowded labels in the SVG | Voltmeter label raised |
| B5 | accept | Plural index entries | `\opchemterm` + singular `\index` |
| B6 | defer | Book-wide: LaTeXML splits 96,485 into mn, mo, mn; a fix belongs in `postprocess_html.py` for the whole book, not in this section | none |

Counts: science 10 accepted; numbers 11 accepted (one in part), 2 rejected; style 15 accepted,
1 rejected; pedagogy 12 accepted; build 5 accepted, 1 deferred.

Deferred question for the editor-in-chief: B6 (merge thousands-separated numbers into one `<mn>` in
`postprocess_html.py`, book-wide).

## Builds and checks

- Compute script rerun; `build_figures.ps1` (ch09_01_daniell PDF + SVG, 41 text elements; rendered
  and looked at: voltmeter label clear of the electron labels); `build_print.ps1`; `build_html.ps1`
  ("Conversion complete: No obvious problems"; Ch9.S1 4 box titles). Final build after the last edit.
- veraPDF: `PASS …\sandboxes\s91\book_print.pdf ua2`. No undefined references.
- `tools/column_gaps.py --pages 138-142`: 0 columns with a gap over 10%. The section prints on
  pp. 138–141.
- Print spacing of the bars: `\mathrel{|}` gives a thick space (5 mu) instead of `\,`; the diagram
  reads evenly. Before a split `{}\mathrel{\|}` piece the gap is the interword space plus the thick
  space, a little wider than after it, the same as the book's split arrows (`${}\rightarrow`).
- HTML MathML: every bar is a flat `<mo fence="false">|</mo>` between species mrows, no fence
  grouping (checked in Ch9.S1, Ch9.Sx2, Chx1.Sx8); the double bar is U+2225 (B1's noted side
  effect, a chapter-wide form for the chapter reader).
- axe (FILTER `/^(Ch9\.S1|Ch9|Ch9\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 15 pages, 60 runs,
  0 violations, no 320 px overflow. `axe.min.js` removed.
- prose_stats: 3,115 words (target 3,200), median sentence 20 words, 2.9 short sentences per 1k,
  0 short openers, 0.6 colons per 1k. Alt text 131 characters; long description 149 words.
- Registry (sandbox): `history.daniell-cell-1836` statement corrected and a note added;
  `materials.aluminum_smelting.energy_modern_cell_doe` added; nothing else changed (checked by
  script against a backup; written with `tools/registry_json.py dump()`).
- Exercise numbering: the new diagram exercise is the last exercise (E9.7), so E9.1–E9.6 and
  P9.1–P9.3 keep their numbers.
