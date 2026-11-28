# Editor log: Section 19.2 One electron, two nuclei: the LCAO method

Editor, 2026-11-15. Prompt: `work/prompts/editor_common_v4.md` plus the orchestrator's root points. Sandbox
`sandboxes/s192`. Files edited: `src/ch19_02.tex`, `src/ch19_02_practice.tex`, `src/ch19_02_solutions.tex`,
`compute/ch19/ch19_02.py` (figures and CSVs regenerated). No registry entry added. Storyline kept (question,
six steps, entry by the D0 ratio); the first page still states the two-level result.

Root fixes (several checkers, one cause each):

- **E± condition and labels** (S3, P1, Y14, P3, S10): the condition for E+ below E− is stated once, at the
  first place E+ is called lower ("exactly when β − αS is negative", from cross-multiplying the two roots;
  negative at every distance by the closed forms). One "Notice that" sentence says that the subscripts follow
  the sign in front of β and that Section 18.1 calls the lower root E−. 19.2 keeps the packet's E± (19.3,
  19.4 and 20.2 cite them). The next subsection now says only "the same negative numerator".
- **The Coulomb-integral argument** (P14, Y7, S11, S6): rewritten; "farther from A than nucleus B does";
  the false "hardly attract" replaced by "repel one another at every distance, imperceptibly when far apart
  and strongly when close", with the proof now a Challenge (new C19.2).
- **Minimal Gaussian set** (S1, N10, P12, Y25, Y23): the reason is now what the registry supports ("fitted
  to a 1s orbital that is already contracted for use in molecules"; registry: "a contracted, scaled 1s
  function"); the table note no longer restates the row name. No exponent is printed (not stored).
- **Variation bound** (S4, P15, Y5, S8, S7, P16, Y27, S2): the bound is stated once, at the ladder, with its
  two conditions (well depths measured from the exact −Eh/2; "contains a simpler one as a special case" for
  "can only deepen"). The first subsection keeps only the principle and the coefficients; the second
  solution c_A = −c_B is now "the highest energy that the two orbitals allow". "Each step gains less" →
  "The last step gains only 8 meV". P19.5's claim that the variation principle orders 6-31G** and cc-pVDZ
  removed.
- **Derivation** (P2, Y10, S9, Y9, Y11, B8): cites 18.1 for the steps (18.1 is for two orthonormal
  functions; line 134 now says so) and derives only what S changes; Hermitian named; title now "What the
  overlap adds to the two equations". The Hamiltonian split for α and β is in the text (P4), and the
  normalization 2 ± 2S step too (P5).
- **19.1 agreement** (P8): "a common story" → "The picture of Section 19.1, shared electrons between two
  nuclei that both attract them, is a useful one, although the full account also involves the kinetic
  energy ...".
- **Figure 19.2** (P9, B3, B5, Y31/B4): three panels; (b) is the bonding density minus the atomic average
  on its own scale (+0.011 at the midpoint, −0.033 at the nuclei); panel labels inside the axes, clear of
  the ticks; CSV headers in a₀⁻³ with the difference column; alt texts 136 and 139 characters. Text and
  caption refer to (b).
- **C19.2** (P10, B1, N8, N9): the curvature Challenge (a repeat of 19.1's) replaced by
  `chl-ch19-lca-coulomb`: α plus the nuclear repulsion from E1s is (Eh a0/R)(1 + R/a0)e^(−2R/a0) > 0;
  evaluated at 2.00 a0 (0.0275 Eh) and split from the Example's V+ − E1s, so the binding is seen to come
  from the shift with β. All numbers from the script. d²V/dR², the reduced mass and 2πcν̃ are gone.
- **Opening bond lengths** (P13, N3, S14, N5): both bond lengths are now spectroscopic and said to be
  (105 pm, 74.14 pm, as 15.3 and 19.1 print H2's); P19.1 doubles the printed 74.14 pm (148.28 pm).

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | reason for the STO-3G row's place was wrong | reason now the contracted 1s orbital (registry wording) |
| S2 | accept | 6-31G** and cc-pVDZ are not nested | P19.5(b) solution: "consistent with their intermediate size" |
| S3 | accept | β < 0 is not the condition | condition β − αS < 0 stated once, where E+ is first called lower |
| S4 | accept | bound needs exact separated-atom energy and nesting | both conditions stated once, at the ladder |
| S5 | accept | 105 vs 105.7 pm not within stated precision | "lies within a picometer"; indirect origin named |
| S6 | accept | α alone repels at every distance | "repel one another at every distance ..." with C19.2 |
| S7 | accept | the steps do not shrink one after another | "The last step gains only 8 meV" (new key) |
| S8 | accept | c_A = −c_B is the maximum, not a second minimum | "the highest energy that the two orbitals allow" |
| S9 | accept | 18.1 treats orthonormal functions | "for two orthonormal functions ... the overlap adds terms in S" |
| S10 | accept | labels reversed against 18.1 | Notice-that sentence after Eq. psi |
| S11 | accept | ambiguous reading | rewritten with P14 |
| S12 | accept | V+ − E1s is the ion's energy, not the electron's | "With its electron in the bonding orbital, the ion lies 1.46 eV below ..." |
| S13 | accept | axis shows V − E1s | axis label "(V − E1s)/eV" |
| S14 | accept | doubled distance not from the printed value | resolved by N3 (148.28 pm from 74.14 pm) |
| S15 | accept | reason was off | "because an electron on atom A then has the same energy as one on atom B" |
| N1 | accept | printed cycle terms added to 2.650 | cycle printed with a guard digit: 4.4782 + 13.5984 − 15.426 = 2.6506, "or 2.651 eV"; P19.6 uses 13.5984 and checks against 4.4782 − 2.6506 = 1.8276 |
| N2 | accept | "better off by −1.46 eV" | magnitude key `s192-ex-Vp-ev-abs`; sentence rewritten with S12 |
| N3 | accept | 74.1 vs 74.14 pm in 15.3 and 19.1 | `fx(r_H2_pm, 2)`; P19.1 follows |
| N4 | accept | claim contradicted by printed numbers | with S5 |
| N5 | accept | resolved by N3 | P19.1 doubles the printed 74.14 pm |
| N6 | accept | ratio and factor printed to different digits | ratio to two decimals (3.84; Your turn 2.07) |
| N7 | accept | float tie rounded the wrong way in Your turn | `fx()` clears float noise before sig(); β = −0.3734, V− = 3.61 eV |
| N8 | accept | moot | curvature Challenge replaced (P10) |
| N9 | accept | moot | same |
| N10 | accept | registry says contracted, scaled 1s | with S1 |
| N11 | accept | format specifiers, typed axis limits | long descriptions use fx()/sig(); Figure 19.2 limits are constants |
| P1 | accept | same as S3 | see S3 |
| P2 | accept | Derivation retraced 18.1 | box cites 18.1 and derives only the overlap's terms |
| P3 | accept | labels reversed against 18.1 | see S10 (the S = 0 link left out: one sentence is enough) |
| P4 | accept | E1s and E1s S unexplained | Hamiltonian split in words before Eqs. alpha and beta (no new symbol) |
| P5 | accept | 2 ± 2S step only in the box | expansion in the running text |
| P6 | accept | two compact algebra steps | "two numbers with equal squares ..."; intermediate line in each shift |
| P7 | accept | equivalence asserted | "if c = ka and d = kb, then ad − bc = akb − bka = 0" (k local to the Math note) |
| P8 | accept | contradicted 19.1 | see root fixes |
| P9 | accept | claim of panel (a) not visible | three-panel figure |
| P10 | accept | C19.2 repeated 19.1; nothing trained α | new Challenge on α |
| P11 | accept | (b) repeated 18.1's item | new (c): roots with S = 0 against those with S (new keys) |
| P12 | accept | same as S1 | see S1 |
| P13 | accept | computed vs measured not said | both lengths spectroscopic, "both from spectroscopy" |
| P14 | accept | garbled sentence | see root fixes |
| P15 | accept | bound twice | see S4 |
| P16 | accept | wavefunction "from above" | sentence replaced (S7) |
| P17 | accept | hartree defined in 17.1 | "the hartree of Section 17.1" |
| P18 | accept | antibonding is the difference | Key idea: "The sum and the difference ..." |
| Y1 | accept (part) | run of numbers; "molecule-ion" | "The ion H2+"; sentence split after the D0 definition; both kJ/mol values kept (chapter rule prints D0 in both units) |
| Y2 | accept | unclear "It" | "This two-orbital model is also the first rung ..., whose wells deepen toward the measured one" |
| Y3 | accept | as P17 | see P17 |
| Y4 | accept | "turns out" | sentence rewritten (S8) |
| Y5 | accept | bound twice; 18.1 cited in successive paragraphs | see S4; second citation dropped |
| Y6 | accept | announcement | "and ours is the electronic Hamiltonian ..." |
| Y7 | accept | garden path | see P14 |
| Y8 | accept | "Challenge C19.1" | bare \ref (three places) |
| Y9 | accept | Hermitian | in the Derivation |
| Y10 | accept | as P2 | see P2 |
| Y11 | accept | order of cause and consequence | "Because S and the coefficients are pure numbers, ..." |
| Y12 | accept | one-sentence paragraph | joined to the paragraph after Eqs. secular |
| Y13 | accept | apposition | "when ad − bc, the 2 × 2 determinant ..., is zero" |
| Y14 | accept | as S3 | see S3 |
| Y15 | accept | "alone" | "without mixing" |
| Y16 | accept | reason; short paragraph | merged; reason as S15 |
| Y17 | accept | odd phrase | "with the definitions of" |
| Y18 | accept | two "it"s; announcement | "While the two-orbital model captures the bond, its well is too shallow and lies too far out." |
| Y19 | accept | "large-basis" vs "large set of functions" | caption, Example, figure label and long description |
| Y20 | accept | split objects | Example statement reordered, distance sentence separate |
| Y21 | accept | as N2 | see N2 |
| Y22 | accept | box restated the text | back-reference to the shifts; numbers kept |
| Y23 | accept | tautology; "of" | table note rewritten (S1); "from the measured vibrational constants" |
| Y24 | accept | two stacked hedges | "thus too spread out ... probably the main reason" |
| Y25 | accept | as S1 | see S1 |
| Y26 | accept | anthropomorphic | "give the trial function more shapes to combine"; "the density the electron would have if each atom kept its undisturbed 1s orbital" |
| Y27 | accept | as P16 | see S7 |
| Y28 | accept | insertion between subject and verb | "The zero-point energy ..., adds to D0 to give ..." |
| Y29 | accept | "Both densities"; "part of the electron" | "The bonding density and the atomic average both ..."; "part of the density" |
| Y30 | accept | section ended on the forward pointer | pointer first; the section closes on the one-electron bond |
| Y31 | accept | alt texts too long | 136 and 139 characters (asserted ≤ 150 in the script) |
| B1 | accept | d²V+/dR² misparsed | moot: the curvature Challenge is gone |
| B2 | accept | label on the ticks | label beside the point; ylim to −4 eV |
| B3 | accept | (a), (b) touch the 0.3 tick | labels placed in axes coordinates |
| B4 | accept | alt texts > 150 | see Y31 |
| B5 | accept | "a0^-3" in CSV headers | a₀⁻³ |
| B6 | accept | as N1 | see N1 |
| B7 | accept | as N2 | see N2 |
| B8 | accept | derivative parsed oddly | the inline ∂E/∂c_A is gone (stated in words) |
| B9 | reject | the chapter opener band is the orchestrator's | none |

Counts: science 15 accepted; numbers 11 accepted; pedagogy 18 accepted; style 31 accepted (Y1 in part);
build 8 accepted, 1 rejected (B9). Deferred: none.

Heading renames: none (the six subsection headings are the packet's). The Derivation box title changed from
"From a trial orbital to two equations" to "What the overlap adds to the two equations" (its content now).

New `\val` keys: s192-D0-H2-ev4, s192-IE-H4, s192-D0-ev4, s192-db-step-meV, s192-ex-Vp-ev-abs (and yt-),
s192-f2-difmid, s192-f2-difnuc, s192-p2-be-abs, s192-p2-fall, s192-p2-rise, s192-p6-diff3, s192-c2-* (new
Challenge). Removed: the curvature Challenge's keys and the use of constants.m_p.

Checks after editing: compute script reruns with all assertions; si_comma_check 0 hits; print build
`PASS ...\sandboxes\s192\book_print.pdf ua2`, no undefined references; column_gaps pages 15–23: 0 columns
over 10 percent; axe (FILTER of the brief) 19 pages, 76 runs, 0 violations, only Chx1.html (known) wider
than 320 px (a first audit found C19.2's solution formula too wide; split at the relation signs and
rebuilt); prose_stats 3,749 words, median 22, 6 short sentences, 0 short openers, 3 colons (0.8 per 1k).
Both figures rendered and inspected. LaTeXML's two warnings are the missing image-size module (SVG sizes).

For the chapter reader: 18.1 names the lower root E−; 19.2 keeps the packet's E+ for the bonding level and
says so in one sentence. 19.3's draft prints H2's bond length as 74.1 pm (N3).
