# Editor log: Section 9.3 Electrochemistry at work

Editor agent, 2026-11-13, sandbox `sandboxes/s93`. Files changed: `src/ch09_03.tex`,
`src/ch09_03_exercises.tex`, `src/ch09_03_solutions.tex`, `compute/ch09/ch09_03.py`, and the
writer's own entries in `registry/data.json` (Yuasa source text; a note on the eight atomic weights).
The orchestrator's points to fix at the root are covered by the flags below (each named in the row).

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | With no work done the heat is −ΔrH, not −ΔrG (brief) | Corrosion paragraph: no work leaves, the Gibbs energy a cell could have used is lost, and the reaction releases its whole enthalpy −ΔrH as heat; lead paragraph says the same |
| S2 | accept | K⁺ moves with the membrane potential (brief) | P9.2(a): sodium against both; potassium against its ratio but helped by the potential |
| S3 | accept | 1.229 V claim beside a 2 V aqueous cell (brief) | Says a cell above 1.229 V has the Gibbs energy to split water; lead–acid gets by because water splits slowly on its plates, a question of rate thermodynamics does not decide |
| S4 | accept | Potential tied to rate (brief; style_guide §9) | "so the driving potential for corrosion grows"; "iron rusts faster" and the E9.4 pointer cut |
| S5 | accept | 1.00 A was a chosen value printed as a design figure (brief) | In practice counts per ampere: 1 A (exact) × 365 days × 86400 s = 3.15 × 10⁷ C |
| S6 | accept | Chloride near rest unexplained (brief) | Text and caption: chloride pulls the potential negative as potassium does; leaking sodium holds rest above both |
| S7 | accept | Name the lead–acid form (brief) | E9.2 and P9.3(a) name the hydrogen sulfate form; text names it beside E° = 1.925 V |
| S8 | accept | "At least" and aluminum's film (brief) | "at least" for all three metals; anode is "an aluminum alloy made so that it forms no protective oxide film" |
| S9 | accept | 0.760 V is the DOE design point (brief) | "is designed to deliver its rated power at 0.760 V and 80 °C (353 K)" |
| S10 | accept | "decides" overstated | "The potential sets the direction, and the supply of oxygen to the rim keeps the cathode there." |
| S11 | accept | Role mapping misleads on the sign | Kept only "has the same form as Eq. (conc)" |
| S12 | accept | Water in battery acid is not near unit activity (brief) | E9.2(b) solution: Q = a(H2O)²/(a(H⁺)² a(HSO4⁻)²), Q grows for both reasons |
| S13 | reject | Needs a graphite-vs-Li⁺/Li value the registry does not hold (registry note) | none |
| N1 | accept | AA energy is nominal, not delivered (brief) | Both cells' energies are said to be "at its nominal voltage"; values unchanged |
| N2 | accept | Driving potential rounded twice (brief) | Script rounds once from unrounded values: 1.42 V, 274 kJ mol⁻¹ (E9.4 likewise, 1.57 V unchanged) |
| N3 | accept | 10⁻⁶ threshold unsourced (brief) | Attribution to corrosion engineers removed; "We choose a low value for the calculation"; exponent from the script's a_fe |
| N4 | defer | The derive text of `lead_acid_battery.cell_voltage_nobel` is the registry agent's entry, not the writer's | Question: name the sulfate form (2.042 V SO4²⁻; 1.925 V HSO4⁻) in that derive text, and have the chapter reader check 9.1/9.2 |
| N5 | accept | Units kJ where 2F × V gives kJ mol⁻¹ (brief) | Quick example in kJ mol⁻¹ |
| N6 | accept | P9.2 precision from "approximately −70 mV" (brief) | Solution keeps working digits, states the result as about 45 kJ mol⁻¹ and Q′ as about 8 × 10⁻³ to one figure |
| N7 | accept in part | Remark names no sheet | "older Yuasa sheets give 2.65 kg" removed from the three writer entries; 12 V kept from the NP7-12 key (a 12 V lead–acid battery) |
| N8 | accept | Atomic weights vs NIST molar masses of Chapters 1–7 | `note` added to the eight writer molar_mass entries |
| N9 | accept | Axis range typed in the long description | YLIM in the script feeds set_ylim and the description |
| P1 | accept | Key idea echoed 9.1's misconception (brief) | "its stock of reactants sets its capacity" |
| P2 | accept | mA h and V × A h = W h steps (brief) | 1 mA h = 0.001 C s⁻¹ × 3600 s = 3.6 C; "a volt times an ampere is a watt", so A h × V gives W h |
| P3 | accept | Split of 4.9 into 1.8 × 2.7 unstated | "Since the energy per kilogram is the voltage times the charge per kilogram…"; plus why 2.7 is far below the bare metals' 15 |
| P4 | accept | zF/M (brief) | F/M for lithium and 2F/M for lead, with both molar masses |
| P5 | accept | 163 mol of zinc (brief) | Charge, then charge/2F = 163 mol, then 10.7 kg |
| P6 | accept | Concentration-cell Q and log rule (brief) | Q = a_left/a_right, E = −(RT/zF) ln Q, rule −ln(x/y) = ln(y/x) named |
| P7 | accept | Oxygen-couple Q and log rules (brief) | Q written; ln(1/x), ln(xy), ln y⁴ named; the 4 cancels z; ln a(H⁺) = −pH ln 10 explained, citing 9.2 |
| P8 | accept | Correction terms without factors | Printed ¼ × 25.693 mV × ln 0.2095, 7 × 59.16 mV, −6 × 59.16 mV/2 (with Q = 1/a(Fe²⁺)), 2F × 1.42 V |
| P9 | accept | Same as S4 | as S4 |
| P10 | accept | μ° canceling and ln a − ln b (brief) | Both stated in the derivation, subtraction written out |
| P11 | accept | TΔrS° skipped | Lead–acid prints TΔrS° = +11.0 kJ mol⁻¹ |
| P12 | accept | E9.2(a) repeated the text's six-cell value (brief) | Three cells, 5.775 V (new keys) |
| P13 | accept | Water activity (brief) | as S12 |
| P14 | accept | Step to one impulse's 110 mV swing (brief) | P9.1 solution: 110/70 × the charge, 8 × 10⁶ Na⁺ against 3.0 × 10¹⁰ in the cell, about 3 × 10⁻⁴ |
| P15 | accept | Unit conversions in P9.1 | r = 1.00 × 10⁻³ cm; volume in cm³ then L with 1 L = 1000 cm³ |
| P16 | reject | A new misconception exercise adds scope; the box already answers it with two cells and E9.1(b) practices energy from a label | none |
| P17 | accept | Forward pointers beyond one | E9.4 pointer and the P9.1 pointer removed; the in-section "below" pointer kept |
| P18 | accept | First Nernst use uncited | Citation to Section 9.2 added |
| T1 | accept | Hyphens for minus (brief) | The four values in \SI |
| T2 | accept | British idiom (brief) | "the other way around" |
| T3 | accept | 42-word sentence (brief) | Split into four sentences (with P4's zF/M) |
| T4 | accept | Same as S4 | as S4 |
| T5 | accept | Garden path; rusting iron exchanging work (brief) | Comma added; "while rusting iron delivers none" |
| T6 | accept | E unnamed in its introducing sentence | "A cell reaction sets up a cell potential E that follows from its reaction Gibbs energy" |
| T7 | accept | Repeated fuel-cell sentence (brief) | Deleted |
| T8 | accept | Repeated water-drop sentence (brief) | "shows what decides where the anode and the cathode form" |
| T9 | accept | Ambiguous relative clause (brief) | "The block is joined to the steel and corrodes in its place." |
| T10 | accept | "0.17 of the energy" (brief) | "17% of the energy" (new key s93-cr-pct) |
| T11 | accept | 80 °C without kelvin (brief) | 80 °C (353 K) |
| T12 | accept | "tiny fraction" without a number (brief) | Sentence deleted (P9.1 carries the number) |
| T13 | accept | Word order | "Its size sets the capacity of the cell instead" |
| T14 | accept | Repeat of "same couple" | "The standard potential is therefore zero" |
| T15 | accept | Said twice | Merged into one sentence |
| T16 | accept | Hard-to-parse back reference | Reworded without opening on the cross-reference |
| T17 | accept | Paragraphs of seven and eight sentences | Lead split after the displayed relation; water drop split before "The iron dissolves" |
| T18 | accept in part | "Accordingly" did not follow | "is sold as six cells"; the unsourced claim about concentrated acid not added |
| T19 | accept | Third telling; "times more" | "39 times as concentrated …, so the potential settles near E(K⁺)" |
| T20 | accept | Straw man | "A battery stores neither charge … nor energy in its voltage but rather reactants …" |
| T21 | reject | Generic names, cleared by the packet and the brief | Headings kept |
| T22 | accept in part | Fingerprint thin | "We write the oxygen couple…", "We choose…", "Notice that the sulfuric acid … is a reactant" |
| B1 | accept | Fence pairing in MathML (brief) | Bars as \mathrel{|} and {}\mathrel{\|} |
| B2 | accept | Same in E9.6 (brief) | Same form |
| B3 | accept | Same as T1 | as T1 |
| B4 | accept | Loose first line of E9.6 (brief) | Diagram moved to the start of the item and split into three math pieces; no underfull box left in E9.6 (a two-line display was tried and lost the hanging indent) |
| B5 | accept | LaTeXML not_parsed warning (brief) | Piece split before "=" |
| B6 | accept | "310 K" typed in the CSV (brief) | Formatted from TB |

Counts: science 12 accepted, 1 rejected; numbers 8 accepted (N7 in part), 1 deferred; pedagogy 17
accepted, 1 rejected; style 21 accepted (T18, T22 in part), 1 rejected; build 6 accepted.

Section ending: unchanged; it closes on the nerve cell's gradients as its battery, the section's own
consequence, not a summary of Part I.

Also fixed, no flag: the E9.4 solution piece "(RT/4F) ln 0.2095 = −10.0 mV" split at the relation
(an underfull line of badness 10000 in print).

## Checks after editing (2026-11-13)

- Compute script rerun; figure, CSV (temperature from TB) and long description (axis range from YLIM) rebuilt.
- Print: `PASS ... book_print.pdf ua2` (veraPDF). `tools/column_gaps.py` on pages 138-142: 0 columns
  with a gap over 10%.
- HTML: no LaTeXML not_parsed warning; cell-diagram bars are flat `<mo>` (fence="false"), no fenced
  group. axe-core over 15 pages (Ch9.S3, Ch9, exercise and solution pages, index), 60 runs at 320 and
  1000 px with details closed and open: 0 violations, no 320 px overflow.
- `prose_stats`: 3,209 words (target 3,200), median 18, 0 short paragraph openers, 0.3 colons per
  1,000 words.
