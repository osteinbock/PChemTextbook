# Editor log: Section 2.5 How internal energy and enthalpy depend on conditions

Sprint wave 1, November 11, 2026. Sandbox `sandboxes/s25`. Files edited: `src/ch02_05.tex`,
`src/ch02_05_exercises.tex`, `src/ch02_05_solutions.tex`, `compute/ch02/ch02_05.py`,
`figures/src/ch02_05_throttle.tex` (and the rebuilt `figures/ch02_05_throttle.{pdf,svg}`).

## Decisions

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | pi_T > 0 is not true of helium at 298 K (registry C_p,m − C_V,m < R) | "In nitrogen, carbon dioxide, and most other real gases at ordinary pressures the attractions win, as their compression factors below 1 in Section 1.3 show." |
| S2 | accept | same scope error as S1 | "For a gas in which the attractions win, such as nitrogen, the slope at constant pressure is larger" |
| S3 | accept | a nozzle converts enthalpy into kinetic energy, against the Derivation's assumption | "a porous plug, a partly opened valve, or a narrow capillary" |
| S4 | accept | expansion turbines and cryocoolers make "every liter" false | last sentence: "In many liquefiers a throttling valve still produces the liquid in the last stage, cooled by …"; no historical claim added |
| S5 | accept | an air gap equal to the expansion would be compressed to nothing | P2.7(b) solution: the air space must be several times larger than the expansion (number via `\val`) |
| S6 | accept | "natural" collides with natural variables of Chapter 5 | "a convenient pair"; "most conveniently treated as a function of" |
| S7 | accept | benzene expands less than a factor of 3 below the ideal gas, not "far less" | Table 2.2 caption: "A liquid compresses far less than a gas and expands less, but …" |
| S8 | reject | the molecular picture is hedged and "repulsions dominate" matches mu_JT C_p ≈ 2a/RT − b; the flow-work account belongs to Section 5.2 (packet §2) | none |
| N1 | accept | Your turn repeats an estimate of the final pressure, but the answer gave only the rise | new key `s25-yt-pf`; answer "[Answer: 26.0 bar, a rise of 25.0 bar]" |
| N2 | accept | printed steps did not reproduce the printed results | E2.17 slopes and terms to 4 s.f., V_i and V_f to 6 s.f.; asserts that the printed steps add up |
| N3 | accept | benzene row did not reproduce its own ratio | benzene alpha printed to 4 s.f. (1.206e-3) in the table and the P2.7 solution; asserts added |
| N4 | accept | inputs carry 3 s.f. | `s25-e2-w-times` to 3 s.f. (11.1) |
| N5 | defer (EIC) | decimal alignment needs siunitx S columns; LaTeXML 0.8.8's S column has char alignment commented out, so HTML would not align; a book-wide table convention | none (see B3) |
| N6 | accept | two solidi in a row are ambiguous | heading `$(\alpha/\kappa_T)$/(bar K⁻¹)` |
| T1 | accept | 44 words, dangling "Measured this way" | split into two sentences ("Such responses show …"; "… in particular, reveals …") |
| T2 | accept | vague "gentler effect of a related kind"; "since" misused | "A gas escaping through a valve responds to its conditions as well; nitrogen …" |
| T3 | accept | Key idea too abstract | rewritten together with P5 (29 words) |
| T4 | accept | 41-word clause chain | split into two sentences (in the moved Math note, see T5) |
| T5 | accept | step said twice, Math note after its use | mountain Math note moved before the dU display; lead-in shortened to "… the changes it causes in a function of those variables add." and "For U the steps are dT and dV, so" |
| T6 | accept | path (in)dependence said twice | removed the two path sentences from the exact-differential Math note; the text keeps one statement of each (see P3) |
| T7 | accept | 52 words, announces the result | split into two sentences, reference moved to the end |
| T8 | accept | "small" in place of a number | "is small, and" dropped |
| T9 | accept | dangling "which" | split: "(Section 1.4). That is … below room temperature, while …" |
| T10 | accept | list of assumptions misparses | semicolon-separated list with "so that" |
| T11 | accept | question hard to parse | P2.7(b): "find by how much the volume of the benzene grows when it is warmed by … at constant pressure, which is the volume the air space must give up" (with P8) |
| T12 | accept | "22,000 times less" is ambiguous | "an ideal gas … is 22,000 times as compressible as water" |
| T13 | accept | "the excess" had no referent | "show that C_p,m − C_V,m of such a gas exceeds R" ("such" keeps S1/S2's scope; helium is the exception) |
| T14 | accept | "we" rate low; two reasoning sentences convert naturally | "We can find the rate of that rise …"; "With the total differential of U we can also see why …" |
| T15 | accept | idiom | "completely filled with water"; "never filled completely" |
| T16 | accept | subsection title identical to a commercial text's heading (CLAUDE.md rule 4); the term stays bold and indexed in the text | subsection renamed "Throttling a gas" |
| T17 | accept | superseded by S4 | sentence containing "dewar" replaced under S4 |
| T18 | accept | "far below" overstates hydrogen (201 K) | "below it, at 201 K and 45 K" via `\val` |
| P1 | accept | V_i and V_f of the Derivation were not visible | schematic redrawn as two panels, (a) before (gas fills V_i upstream) and (b) after (gas fills V_f downstream); caption, alt text and long description rewritten; rendered and inspected. Schematic still needs the human review of figures spec §4 |
| P2 | accept | product form asserted, not derived | inverse-rule Math note now multiplies the ratio form by (∂z/∂x)_y(∂y/∂z)_x and uses (∂z/∂y)_x(∂y/∂z)_x = 1 |
| P3 | accept | path independence stated three times | cut from the Math note (with T6) |
| P4 | reject | the proposed argument (attractions alone make pi_T > 0) is false for helium at 298 K (S1); Z < 1 does imply pi_T > 0, and S1's restricted wording fixes the scope | none beyond S1 |
| P5 | accept | Key idea vague, two ideas | "In a real substance U and H depend on volume and pressure as well as on temperature, and a throttled real gas changes its temperature because its enthalpy depends on pressure." |
| P6 | reject | the suggested items repeat the ideal-gas reduction the text already shows or need a pi_T value the section deliberately lacks (writer note 4); 8 items is within budget; coverage gap, not an error | none |
| P7 | accept | P2.8 needs H_f − H_i = q, which the section never states | hint "(Repeat Derivation 2.3 with heat q entering the gas.)" |
| P8 | accept | with T11 | see T11 |
| P9 | accept (number, not figure) | the claim that mu_JT grows as T falls had no number | parenthesis with mu_JT of N2 at 1 bar: 0.0152 K/bar at 560 K (registry isobar) and 0.215 K/bar at 298.15 K; new keys `s25-n2-Thot`, `s25-n2-mu-hot` |
| P10 | accept | Delta U = 0 in a free expansion also needs q = 0 | "an expansion into a vacuum inside insulated walls, in which q = 0 and w = 0, so …" |
| P11 | accept | two unnamed elementary steps | "by the power rule d(1/p)/dp = −1/p²"; "sum to zero, and dividing by V gives" |
| P12 | accept | df/dx along a path not identified with (∂U/∂T)_p | one sentence added to the chain-rule Math note |
| P13 | accept | "any two" fails across a phase change | "a pure substance in one phase" |
| B1 | defer (orchestrator) | fault of the shared wrapper `book_html.tex` (box labels attach to the enclosing heading); fixed at merge; no workaround in the text | none |
| B2 | accept | 334 px math piece overflowed at 320 px | split before `\times` into two math pieces |
| B3 | defer (EIC), integer column fixed | decimal alignment is the same book-wide question as N5 | inversion-temperature column of Table 2.3 set `r` |
| B4 | reject | cosmetic underfull lines in the solutions column, no accessibility or content effect; B2's split shortens the worst chain | none |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| Science | 7 | 1 | 0 |
| Numbers | 5 | 0 | 1 |
| Style | 18 | 0 | 0 |
| Pedagogy | 11 | 2 | 0 |
| Build | 1 | 1 | 2 |

## Deferred questions

1. **Editor-in-chief (N5, B3):** decimal alignment in tables whose columns mix precisions or
   scientific notation. siunitx S columns would align the print edition, but LaTeXML 0.8.8
   parses S columns without decimal alignment (`align => 'char:…'` is commented out in its
   siunitx binding). Book-wide convention needed: S columns in print only, `r` columns with
   matched decimals, or accept centered columns.
2. **Orchestrator (B1):** HTML references to Derivation (and Example) boxes show the enclosing
   section's number; fix in `book_html.tex` / `opchemhtml.sty.ltxml`.
3. **Editor-in-chief, from the writer's note (not flags):** notation proposal pi_T for the
   internal pressure (notation.md §9); a `\dbar` macro for đ (now `\text{đ}`); a `practice`
   (In practice) environment in both wrappers, which the packet's liquefaction box would need.

## Checks after editing

- `compute/ch02/ch02_05.py`: runs, all asserts pass (new: printed E2.17 steps add up, P2.7
  answer unchanged with the 4 s.f. alpha, mu_JT(560 K) < mu_JT(298 K)).
- `build_figures.ps1`: ch02_05_throttle PDF + SVG (24 text elements); rendered and inspected, no
  label overlaps a line, rod or arrow.
- `build_print.ps1`: `PASS …\sandboxes\s25\book_print.pdf ua2`; no missing characters, undefined
  references, overfull boxes or unknown `\val` keys in the log; pages 12–14 inspected.
- `build_html.ps1`: conversion complete; 7 warnings, all "no image processing module" for SVG sizes.
- axe-core 4.14 via `tools/axe/audit_all.js`, FILTER
  `/^(Ch2\.S5|Ch2|Ch2\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`: 7 pages, 28 runs, 0 violations, no
  320 px overflow (B2's solutions page now fits).
- `prose_stats`: 2,614 words, median sentence 19 words, 0 short paragraph openers, 0.4 colons per
  1,000 words, 1 short pair (the math-as-X artifact the writer noted).
