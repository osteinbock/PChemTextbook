# Editor log: Section 9.2 Standard potentials and the Nernst equation

Editor, 2026-11-13. Sandbox `sandboxes/s92`. Brief: `work/prompts/editor_common_v3.md` plus the
orchestrator's points to fix at the root. `book/opchem-print.sty` (with `\allowdisplaybreaks[1]`)
copied over the sandbox's before the build. Files changed: `src/ch09_02.tex`,
`src/ch09_02_exercises.tex`, `src/ch09_02_solutions.tex`, `compute/ch09/ch09_02.py`, and two
writer-added registry entries in `registry/data.json` (`materials.ph_standard_buffers`,
`materials.hydrogen_silver_chloride_cell`).

## Flags

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | The fit's slope doubles over the range (−0.49 to −0.96 mV/K); "almost linearly" contradicts the figure | Text: falls steadily, nearly linearly near room temperature, slope steepens from `s92-hc-sl-lo` at 273 K to `s92-hc-sl-hi` at 363 K, so ΔrS changes with T; caption "falls steadily"; new script keys from the fit's derivative at its two ends |
| S2 | accept | Fit ends at 363 K; the 368 K point lies beyond it | Long description: fit drawn from 273 to 363 kelvin, passes through the points it spans, last point at 368 kelvin beyond its end; slopes at the ends added (script, true minus signs). Fit range now a registry number (`E0_fit_bates_bower.t_range`), used by script and plot |
| S3 | accept | Certified pH(S) belongs to fixed molalities | "0.025 mol/kg each of KH2PO4 and Na2HPO4", "0.05 mol/kg potassium hydrogen phthalate"; molalities added as numbers to the writer's registry entries (from the certificates' conditions) and printed through `s92-buf-bphos`, `s92-buf-bphth` |
| S4 | accept | Most table values are computed, not measured | Lead: "each referred to the same reference electrode" (lead rewritten with T2) |
| S5 | accept | Two-decimal E°(Fe2+/Fe): 5 mV at z = 2 moves K by about 1.5 | Your turn: ln K to the units place (−94), K ≈ 2 × 10⁻⁴¹ to one figure, with the clause that the two-decimal potential allows no more |
| S6 | accept | The sentence justified accuracy, not the printed digit | "Two significant figures match the last printed digit of E°" |
| S7 | accept | A convention cannot be tested | "shows the convention at work" |
| S8 | accept | The derivative is taken at fixed composition | Derivation assumptions: "constant pressure and fixed composition" |
| S9 | accept | CuCl and CuI are insoluble and keep | "A soluble copper(I) salt, such as copper(I) sulfate, ..." |
| S10 | accept | The hydrogen row does not shift | Table note: "each value other than that of the hydrogen couple" |
| S11 | accept | The two routes are different finite differences | P9.2 solution: "as they should, since both rest on the slope between the same two potentials" |
| N1 | accept | Same as S5 | Script: `lnK_yt` to 0 decimals, `sci(..., 1)` |
| N2 | accept in part | Text prints 310 K; slope was the 310.15 K value | Script computes the 37 °C slope at the printed 310 K: 61.51 mV (kept to 0.01 mV, the chapter rule for the Nernst slope, rather than 61.5); E9.6 percentage recomputed (99.1%) |
| N3 | accept | Section 7.5 prints 0.141 and 0.0719 at 0.0200 mol/kg | Script: root to three figures with `sig`, log from the printed root |
| N4 | accept | Same as S2 | Long description |
| N5 | accept | Same as S10 | Table note |
| N6 | accept, other fix | Rounding γ±b first gives a tie (0.8755) | Solution computes γ± = e^(−ln)/b in one step (0.875, as Bates–Bower); the γ±b keys dropped |
| N7 | accept | T dE°/dT and the bracket carried five figures from a three-figure slope | Both to 0.1 mV in the text (−0.1926 V, 0.4149 V) and in P9.2 (new key `s92-p2-TdE`, 0.4170 V); ΔrH° unchanged |
| N8 | accept | (−0.34 + 0.4285)/2 ties | Root printed to five decimals (0.42849); script asserts x follows from it |
| N9 | accept | The Bates–Macaskill reaffirmation was not read | Registry `table_source` cut to "Bates and Bower 1954 (NBS)"; the text never used it |
| N10 | accept | 298 typed by hand | `s92-T25K` computed from `T_celsius_zero` + 25 |
| T1 | reject | Standard name of a concept; the packet and the orchestrator keep it | none |
| T2 | accept | Lead repeated the Key idea | Lead: "Behind that reading stand two results. A single table of potentials ... replaces a table of reaction Gibbs energies, and the Nernst equation adjusts each potential to the actual composition ..." |
| T3 | accept | Dangling "written in electrical form" | "because it restates in electrical form the convention of Section 8.3 that gives H⁺(aq) zero ..." |
| T4 | accept | Hydrogen electrode's inconvenience said twice | "For the reasons that make the hydrogen electrode a poor reference electrode, the glass electrode replaces it at the bench." |
| T5 | accept | Setup line | "Calibration fixes the constant, but it needs solutions of known pH, and pH is defined through ..." |
| T6 | accept in part | Voice target, not an error | "we" added only where the text changed anyway (half-reaction Gibbs energy sentence; "We set E = 0 and Q = K"); no other rewording |
| T7 | accept | Unnamed manufacturer | "A probe is usually accepted for use if its slope lies between 95% and 103% of the Nernst slope." (source stays in the registry) |
| T8 | accept | "Keep" idiom | Title "Why copper(I) is unstable in water"; "is hence unstable" |
| T9 | accept | "for K for" | "solve K = a(Cu²⁺)/a(Cu⁺)² for the activity of Cu⁺" |
| T10 | accept | Hand-typed 10⁻⁸ | New keys `s92-ex-a1sqm`, `s92-ex-a1sqe` from `sci()` |
| T11 | accept | Bare z for an ion's charge | Copper case written out (E° = ΔfG°(Cu²⁺)/2F); the general statement in words ("divided by zF ... the number of electrons transferred, z, equals the charge number of the ion"); E9.2 and its solution also rewritten without M^{z+} |
| P1 | accept | Base-10 form never written; no link to general chemistry | Display E = E° − (0.05916 V/z) log₁₀ Q at 298.15 K after the Math note, and one sentence: general chemistry rounds the slope to 0.0592 V and writes n for z (new key `s92-slope-V3`) |
| P2 | accept | 0.025693 V used before being named | After the Nernst equation: RT/F is a potential (a joule per coulomb is a volt), RT/F = 0.025693 V at 298.15 K |
| P3 | accept | The exponential-inverse reason did not support the claim | K = exp(zFE°/RT) from the inverse (8.1); "Because the exponential of a sum is a product, exp(a + b) = exp(a) exp(b), each 0.1 V added ... multiplies K by the same factor, exp(0.1 V/0.025693 V) = 49" |
| P4 | accept | Three steps hidden in the 6.0 mV | Product rule named, ln γ± = 2.303 × (−0.0510) = −0.1175 (factor of the Math note), term = 2 × 0.025693 V × 0.1175 = 6.0 mV (new key `s92-act-lng`; shift now from printed inputs, same 6.0) |
| P5 | accept | Sign change unexplained | "and since ln(1/x) = −ln x," |
| P6 | accept | Sign and J/kJ steps hidden | Align rows −TΔrS° = −298.15 K × (−101.9 J K⁻¹ mol⁻¹) = +30.4 × 10³ J mol⁻¹ = +30.4 kJ mol⁻¹; E° = −(282.5 × 10³ J mol⁻¹)/(96,485 C mol⁻¹), "since a joule per coulomb is a volt" |
| P7 | accept | Gibbs energy of a half-reaction unexplained | Two sentences: a half-reaction cannot run alone; we attach the −zFE° of its cell against the hydrogen electrode, a difference taken against that electrode; the hydrogen parts cancel when half-reactions combine |
| P8 | accept | No exercise combines half-reactions | New E9.3 `exr-ch09-nrn-copper-combine` (Cu²⁺/Cu⁺ and Cu⁺/Cu against Cu²⁺/Cu, Bratsch rows): ΔrG° −15.5 + −50.0 = −65.5 kJ mol⁻¹, E° = 0.339 V = table, wrong sum 0.679 V; solution and script keys `s92-cc-*` (script asserts agreement with the table row) |
| P9 | reject | Exercise count is now 8, the upper limit, after P8; the reference-scale conversion and the formation-value route are shown in the text | none |
| P10 | accept | Sign flip and ln Q < 0 left to the reader | Line −zFE = −zFE° + RT ln Q and the sign remark; "ln Q is negative"; 0 = E° − (RT/zF) ln K before Eq. nrn-k |
| P11 | accept | q = TΔrS unexplained | "(Eq. 4.x at constant temperature)", citing `eq-ch04-ent-def` |
| P12 | accept | Natural place to reinforce the misconception | Your turn bracket: "(the iron(III) half-reaction is doubled to match z = 2, but its E° is not)" |
| P13 | accept, other fix | Printed potentials fall by 59 and 60 mV | Solution adds that the potentials rounded to 1 mV show the drops as 59 and 60 mV (keys from the printed values); potentials stay at 1 mV |
| P14 | accept | Platinum side is not oxidized | "At which electrode does oxidation occur ...?" |
| P15 | accept | "releases" a negative amount | "gives off 28.4 kJ of heat per mole of silver deposited" (new key `s92-e7-qabs`) |
| P16 | accept | Same as T10 | as T10 |
| B1–B4 | accept | Bars read as fences in HTML MathML | Section cell diagrams: `\mathrel{|}`, split piece's double bar `{}\mathrel{\|}`, second piece of the hydrogen–silver chloride diagram `{}\mathrel{|}` |
| B5–B9 | accept | Same, and E9.1's piece did not parse | Exercises E9.1, E9.8 (silver entropy), P9.1: same forms; `\mathrm{HCl}(\mathrm{aq},b)` |
| B10 | accept | Stretched lines | Cured by B5–B9 (relations allow line breaks) |
| B11 | accept | Same as S2 | Long description |
| B12 | accept | K⁺/K rows did not parse | No bracket spans two rows: (S°(K) − S°(K⁺)) with its unit on one row, −½ × S°(H₂) with its unit on the next (a first try with the whole sum on one row overflowed at 320 px); the E° step and the E9.3 solution's last step rewritten as "with ΔrG° = ... and F = ... it is ..." for the same reason |
| B13 | defer | Style-file issue (siunitx thousands group as two numbers in HTML), outside the section | none; for the orchestrator (postprocess or LaTeXML binding) |

Counts: science 11 accepted; numbers 10 accepted; style 10 accepted, 1 rejected; pedagogy 15
accepted, 1 rejected; build 12 accepted, 1 deferred.

## Other changes from the orchestrator's brief

- Kept "The electrochemical series" (standard name; T1).
- No forward pointers in the section (none before, none added).
- 37 °C printed as 310 K with its 310 K slope; the limiting-law step at 0.0200 mol/kg prints 0.141 and
  0.0719 as Section 7.5 does.

## Builds and checks

- Compute script reruns cleanly; every `\val{s92-…}` key in the three files exists.
- Print (lualatex ×3, veraPDF): `PASS ... book_print.pdf ua2`; no Overfull boxes and no badness-10000
  lines in the section's files (the stretched E9.1, E9.8 and P9.1 lines are gone; diagrams now wrap at
  a phase boundary). `tools/column_gaps.py --pages 138-145`: 0 columns with a gap over 10%.
- HTML (LaTeXML): "Conversion complete: No obvious problems"; no unparsed math on Ch9.S2 or Ch9.Sx2
  (the cell diagrams and the K⁺/K rows now parse; no |…| fences).
- axe (audit_all.js, FILTER `/^(Ch9\.S2|Ch9|Ch9\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 15 pages,
  60 runs, 0 violations, no overflow at 320 px (a first rebuild overflowed on the K⁺/K align and two
  solution steps; fixed as noted under B12). axe.min.js removed.
- prose_stats: 3,259 words (target 3,200), median sentence 20 words, 2.8 short sentences per 1k,
  0 short openers, 0.6 colons per 1k, no short pairs.
- Observation, no change: in the HTML MathML the salt-bridge bar `\mathrel{\|}` comes out as U+2225
  (PARALLEL TO), which a screen reader may announce as "parallel to"; the same form Section 9.1 uses, so
  any change belongs to the style files for the whole chapter.
