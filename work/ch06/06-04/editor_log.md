# Editor log: Section 6.4 Drops, bubbles, and capillary rise

Editor agent, 2026-11-12. Sandbox `sandboxes/s64/`. Files edited: `src/ch06_04.tex`,
`src/ch06_04_exercises.tex`, `src/ch06_04_solutions.tex`, `compute/ch06/ch06_04.py`,
`figures/src/ch06_04_capillary.tex`. Rule files, style files, other sections and the registry
untouched.

## Root fixes for points raised by two or more checkers

- **Film tension** (science S1, pedagogy P1): a surface pulls with γ per meter, a film with its
  two surfaces with 2γ, consistent with the soap-bubble derivation.
- **Barrier in kBT** (science S5, S6; numbers N1): text and P1 solution now agree with the
  computed barriers. 170 kBT (p/p* = 2) is practically never crossed. A few tens of kBT (42.1 at
  p/p* = 4, 31.1 at 5.00) can be crossed, because small clusters form and break up so often;
  real drops form on particles at small supersaturations. No rate number is printed.
- **Math note on maxima** (style S10, pedagogy P2): it now cites Section 1.4 for the rule and the
  peak of the speed distribution (Section 1.2) as the example of a maximum; Section 1.4's critical
  point is an inflection point.
- **Benzene polarizability** (science S2): the reason is dropped ("Benzene has a higher one");
  the book cannot support a replacement without new registry data.
- **298 K versus 298.15 K** (numbers N1): the script now computes γ, RT and kBT at the printed
  298 K. Registry rows at 298.15 K (density, saturation data) remain the inputs, printed as
  997.0 kg m⁻³ and so on. Changed: RT 2478 J mol⁻¹, kBT 4.11 × 10⁻²¹ J, barrier 170 and
  42.1 kBT, P1 8.25 × 10⁵ kBT.
- **Significant figures from two-figure radii** (numbers N2): one rule, written in the script
  header. Results from a chosen two-figure radius are printed to two figures: 0.14 kPa,
  1.4 bar, 1.4 × 10² bar (lead and Laplace paragraph); 0.11%, 11%, 2.9 (Kelvin); E1 2.9 bar and
  3.9 bar; In practice 2.1 bar, 395 K, 22 K; P2 0.12 bar, 1.13 bar, 0.23; P3 0.11%, 1.1%; E5
  0.053, 1.054, 5.4%. Sums keep the decimals of the coarser term.
- **Hyphen-minus in the long description** (style S11, build B3): now "from −200 to 300" (U+2212).
- **Capillary schematic labels** (build B1): `\small` instead of `\footnotesize` gives 8.97 pt in
  the figure, 8.3 pt at final size (figure 266.7 pt wide, scaled to the 246.6 pt column). Panel
  gap reduced from 5.0 to 4.8 cm; tube bottoms raised so the "mercury" label clears the wall;
  contact-angle arcs enlarged (B2). Rendered and inspected after each change.
- **Subsection headings** "Surface tension" and "Capillary rise" (style S19): kept as generic
  standard terms (orchestrator instruction).

## Decisions, one row per flag

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | a film has two surfaces | "A liquid surface pulls … with a force γ …, and a film, which has two surfaces, pulls with 2γ." |
| science S2 | accept | polarizability argument unsupported and points the wrong way | reason dropped; "Benzene has a higher one" |
| science S3 | accept | confirms the hedged ethanol explanation is standard | no change (OH wording from style S13) |
| science S4 | accept | rubber elasticity is not bond stretching | "because the material of the skin itself is deformed further" |
| science S5 | accept | 42 kBT can be crossed; text implied otherwise | barrier sentence rewritten with the computed 170 kBT and "a few tens of kBT … can be crossed" |
| science S6 | accept | P1 solution contradicted the computed 31 kBT barrier | P1 solution: a few tens of kBT allow drops without particles; real drops form on particles at small supersaturations |
| science S7 | accept | salt nuclei act through solution (Chapter 7), not as a wetting surface | "a salt particle," removed |
| science S8 | accept | air in the pocket lowers the vapor pressure needed; the number is an upper bound | "reaches at most 1.025 bar (the air it holds helps)" |
| science S9 | accept | Laplace excess is over the total gas pressure | "above that of the gas around it" |
| numbers N1 | accept | printed 298 K, computed at 298.15 K | script computes at printed 298 K; see root fixes |
| numbers N2 | accept | inconsistent figures from two-figure radii | two-figure rule throughout; see root fixes |
| numbers N3 | accept | 1.05 and 5.4% disagreed | E5 ratio printed 1.054 from ln = 0.053 |
| numbers N4 | accept | E5 borrowed P1's key | new key s64-e5-S (1.010) computed from the 1.0% target |
| numbers N5 | accept | 13,530 has an ambiguous zero | mercury density printed 13,533 kg m⁻³ (5 figures, registry supports it); E4 denominator 66.4 Pa |
| numbers N6 | accept | labels typed by hand | figure labels and CSV headings built from S_lo, S_hi |
| numbers N7 | accept | CSV headings parsed as p/p* = 2/(kBT) | headings "Bulk term/(kB T), p/p* = 2" and so on (same as build B4) |
| numbers N8 | accept | WebBook values are IAPWS-95 calculations, not measurements | "Tabulated vapor pressures" |
| style S1 | accept | long chained sentences | split lines 36–38 and 72–73; lead, derivation lead-in and mercury step shortened under S2, S3, S7; median 24 → 23 words |
| style S2 | accept | lead repeated the Key idea and the molecular picture | neighbor sentence and three-consequence list removed; lead ends on "do not appear … but rather need a push" |
| style S3 | accept | derivation steps told in advance | one sentence leads into the Math note |
| style S4 | accept | p_in, p_out not in notation | Derivation step rewritten without them |
| style S5 | accept | V_m redefined after the Kelvin equation | "where V_m is …" deleted; display ends with a period |
| style S6 | accept | "therefore" and "thus" outnumbered the signature connectives | "Accordingly, a small drop …"; nucleation sentence uses "hence" |
| style S7 | accept | 40-plus-word chained sentence in the worked example | split into three sentences |
| style S8 | accept | "below its melting point" twice | "can stay liquid when cooled" |
| style S9 | accept | odd "data place at" | "Tabulated vapor pressures show that water reaches it at …" (N8 wording) |
| style S10 | accept | 1.4's critical point is an inflection point | see root fixes |
| style S11 | accept | hyphen-minus in long description | U+2212 |
| style S12 | accept | odd word | "newly formed bubbles" |
| style S13 | accept | "hydroxy" is the prefix | "OH groups" |
| style S14 | accept | idiom and "times higher" | "do not end up the same size … 3.0 times as high" |
| style S15 | accept | circular defining phrase | "Forming a new phase starts with a small first piece of it, a step called nucleation, and this step hence meets a barrier." |
| style S16 | accept | awkward | "We treat the drop as bulk liquid plus a separate surface." |
| style S17 | reject | wording is correct and clear; low-confidence taste | none |
| style S18 | accept | radius 1.52 nm stated twice as new | "the critical drop, of the radius 1.52 nm found above, holds about 490 molecules" |
| style S19 | reject | standard names of the quantity and phenomenon (title principle, CHANGELOG 2026-11-12) | headings kept |
| pedagogy P1 | accept | same as science S1 | see root fixes |
| pedagogy P2 | accept | same as style S10 | see root fixes |
| pedagogy P3 | accept | r/cos θ asserted without the triangle | sentence on the perpendicular radius and the cosine; 2γ/(r/cos θ) = 2γ cos θ/r shown; figure not changed |
| pedagogy P4 | accept | Math note skipped steps | constant factor, derivative as change per unit r, and the cancellation 8πr/(4πr²) = 2/r shown (four sentences) |
| pedagogy P5 | accept | skipped steps to r_crit | cancellation of the 3 noted; 0 = 2γ − (r/V_m)RT ln(p/p*) shown |
| pedagogy P6 | accept | fraction arithmetic hidden | second term (8π/3)γr² and an align* line 4πγr² − (8π/3)γr² = (4π/3)γr² |
| pedagogy P7 | accept | intermediate lines missing | Δp dV = (2γ/r) dV in the Derivation; RT ln(p/p*) = 2γV_m/r before dividing by RT |
| pedagogy P8 | accept | step from dn to n implicit; "falls as −r³" | clause "this difference does not change as the drop fills …"; "is negative and grows in size as r³" |
| pedagogy P9 | accept | implied capillarity needs air pressure | "Water flows up the tube until …" |
| pedagogy P10 | accept | capillary length unexplained | one sentence comparing γ/r with ρgr |
| pedagogy P11 | accept | volume ratio unexplained | V_m(l)Δp against V_m(g)Δp stated |
| pedagogy P12 | accept | no dimension check for the Kelvin length | units clause; "ln(p/p*) is this length divided by the radius of the drop, a pure number, as it must be" |
| pedagogy P13 | accept | missing step for large drops growing | clause on the vapor settling between the two equilibrium values |
| pedagogy P14 | accept | misconception box did not link two bubbles to constant γ | sentence "Because the film of a larger bubble pulls no harder …, 4γ/r depends on the radius alone." |
| pedagogy P15 | accept | E2(b) repeated the box | E2(b) now asks how the small bubble's excess pressure rises as it shrinks from 2.0 to 1.0 cm (factor 2.0; at least 5.0 times the large one) and whether the flow stops; new keys s64-e2-r3, s64-e2-ratio2 |
| build B1 | accept | labels 7.3 pt at final size | `\small`, 8.3 pt at final size |
| build B2 | accept | panel (a) arc barely visible | arc radius 0.3 in (a); 0.22 in (b), where a larger arc rose above the curved meniscus |
| build B3 | accept | same as style S11 | U+2212 |
| build B4 | accept | same as numbers N7 | new CSV headings |
| build B5 | accept | superscript asterisk floated high | `$p/p$*` with Arial's own raised asterisk; rendered and checked |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| science | 9 | 0 | 0 |
| numbers | 8 | 0 | 0 |
| style | 17 | 2 | 0 |
| pedagogy | 15 | 0 | 0 |
| build | 5 | 0 | 0 |

## Deferred to the editor-in-chief (notation, from the writer note)

The section uses the packet's forms, which are not yet in `spec/notation.md`: γ for surface tension
(collision with the Chapter 2 heat-capacity ratio and γ_B), A_s, θ for the contact angle
(collision with the Celsius θ, which this section never uses), ρ, g, h (collisions with Planck h,
degeneracy g, g-factor), p* for the vapor pressure of the flat pure liquid, r_crit and ΔG_crit,
and V_m(l), V_m(g) (added by this edit, following the packet's V_m(l) form). These go to the
Chapter 6 notation batch; no flag depended on them.

## Checks after editing

- Compute script rerun (python -I): all asserts pass; values, CSV and figures rewritten.
- `build_figures.ps1`: exit 0; `ch06_04_capillary` PDF + SVG (11 text elements); nucleation
  figure rendered and inspected (labels "p/p* = 2" and "p/p* = 4" read cleanly).
- `build_print.ps1` (rerun after a last text edit): "PASS …\sandboxes\s64\book_print.pdf ua2";
  no undefined references, no overfull boxes. Section 6.4 pages rendered and inspected.
- `build_html.ps1`: exit 0. Long description reads "from −200 to 300"; CSV table headings
  "Bulk term/(kB T), p/p* = 2" and so on.
- axe (audit_all.js, packet FILTER, own tab): 12 pages, 48 runs, violations [], overflow [].
  axe.min.js removed afterward.
- prose_stats: 3,324 words (target 3,200), median sentence 23 words, 1 short paragraph opener,
  0.3 colons per 1,000 words, no short pairs.
