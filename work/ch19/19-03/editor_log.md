# Editor log: Section 19.3 Bond order and magnetism in diatomic molecules

Editor agent (claude-opus-5-5), 2026-11-15, prompt `work/prompts/editor_common_v4.md` plus the
orchestrator's root points. Sandbox `sandboxes/s193`; files edited: `src/ch19_03.tex`,
`src/ch19_03_practice.tex`, `src/ch19_03_solutions.tex`, `compute/ch19/ch19_03.py` (and its outputs:
`compute/out/ch19_03.tex`, `figures/ch19_03_pes.{pdf,svg,csv}`). The writer's draft is preserved in
`work/ch19/19-03/draft/`. Storyline unchanged (puzzle of the two ions → σ/π and g/u → s–p mixing →
bond order → magnetism → the ions → photoelectron evidence); the lead now opens on the N₂⁺ numbers.

## Root fixes (several checkers, one cause)

| Cause | Flags | What changed |
| --- | --- | --- |
| 1s core "left out because their effects cancel" contradicted He₂, 19.2 and the C19.2 solution | sci S6, ped P2 | Reason is now that the compact 1s orbitals barely overlap at the bond length, so the pair is hardly split and barely changes the bond energy |
| g/u argued by "atoms trade places" for σ, by inversion for π | sci S8, ped P1, ped P5 (g/u part) | σ case argued by inversion too ("the same test gives the opposite result for the π orbitals"); new Practice item P19.1 (`prc-ch19-dia-gu`): 1πg is g and 3σu is u by inversion, and the bonding-σ-g / bonding-π-u rule |
| General rule "held more tightly in the molecule than in the atom means bonding" | ped P3 | Restricted to the electron removed first (where it is the cycle read backward); the general sentence cut |
| D₀ "from the molecule at rest" | sci S1, style Y21 (part) | "the energy needed to separate the molecule into atoms from its lowest vibrational level (Section 19.1)" |
| "Three bands in the valence region" for N₂ | sci S2, ped P7 | "three bands in the outer valence region, one for each of its three highest occupied orbitals"; one sentence that 2σg holds its electrons more tightly than the figure shows (no typed number; no 2σg value is stored) |
| O₂⁺ A state 17.050 vs 17.038 eV | sci S11, num N6 | Text keeps "near 16 and 17 eV". Script docstring corrected: the WebBook's A–X ν00 (40068.1 cm⁻¹) is referred to the center of the X doublet, 197.3/2 = 98.65 cm⁻¹ above its lower component (T_e + G_A(0) − G_X(0) − ν00 = 98.61 cm⁻¹), while I(O₂) = 12.070 eV and the stored T_e are referred to the lower component; adding ν00 to I(O₂) mixes the two reference points and lands 0.012 eV low. **17.050 eV is the consistent value; the registry check's 17.038 eV is off by half the ground-state splitting.** The assert now checks 17.050 and the 98.65 cm⁻¹ offset. Registry and check file not edited |
| Worked example re-derived 19.2's H₂⁺ cycle | ped P4 | Method opens "Use the cycle that gave D₀(H₂⁺) in Section 19.2, now for nitrogen" and lists the three steps in one sentence; Eq. 19.2 kept (packet label) |
| Photoelectron energy balance in words only, no practice | ped P5, ped P9 | Display Eq. 19.3, E_k = hν − I (`eq-ch19-dia-pes`), "the photoelectric law for a metal with the ionization energy in place of its work function" (13.2 is cited in the paragraph's first sentence; its equation label is not defined in the short sandbox, so it is not \ref'd); new Practice item P19.7 (`prc-ch19-dia-pes`): helium 1s2p singlet → ground photons, 21.22 eV from `species.He.energy_levels_asd` (already in the registry), kinetic energies of the N₂ and O₂ photoelectrons |
| Near-repeat items and untaught error propagation | ped P5, P6 | F₂⁺ item (P19.6) dropped (repeated the O₂⁺ Your turn and P19.1); P19.2 reduced to B₂ only: D₀ from the formation enthalpies and why the table rounds to the nearest 10 kJ mol⁻¹ (the B₂ value alone is ±15); F₂ part (a) and the quadrature/correlated-error step dropped |
| "Ladder" used 12 times, never introduced | style Y4 | Key idea says "one set of σ and π molecular orbitals"; the lead introduces "ladder" in quotation marks once; five later uses changed to "the levels", "the diagram" or "deeper down" |

## Per-flag decisions

### Science (11: 11 accepted, 0 rejected, 0 deferred)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | D₀ is from the lowest vibrational level (19.1) | Root fix above |
| S2 | accept | 2σg band lies deeper | Root fix above |
| S3 | accept | Contradicted the N₂/O₂ switch | "Carbon stands at the border …" cut; the paragraph ends on the C₂ levels lying close together |
| S4 | accept | 111.6 pm match is a coincidence | Lead: "nearly the same bond length"; the ion paragraph's caveat kept |
| S5 | accept | Sentence pointed the wrong way (π overlap smaller) | B₂-π versus F₂-σ sentence cut |
| S6 | accept | Filled pair does not cancel | Root fix above |
| S7 | accept | Zero overlap alone does not forbid mixing | "their overlap integral S and their resonance integral (Section 19.2) both vanish by symmetry" |
| S8 | accept | Trading atoms is not inversion | Root fix above |
| S9 | accept | 3σg hole also gives two ion states | "takes 18.2 eV to reach the lower of its two states"; the doubling sentence now speaks of "the half-emptied orbital"; CSV row reads "3σg (lower of two states)" |
| S10 | accept | The unpaired electrons are not the bond's | Closing sentence replaced (see Y7) |
| S11 | accept | Script reasoning wrong, text right | Root fix above (docstring, assert, this log) |

### Numbers (6: 3 accepted, 3 rejected, 0 deferred)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | Printed quotient must follow the printed D₀ | D₀ per bond order keeps the table's precision: 290, 300, 313.9, 246.9, 154.5 kJ mol⁻¹ |
| N2 | accept | Typed counts duplicated computed keys | Text uses `s193-nb-n2`, `-na-n2`, `-nb-o2`, `-na-o2`; typed keys dropped; H₂ filled by the same routine (1σg/1σu ladder) |
| N3 | accept | Agree with 15.3 and 19.1 (orchestrator) | H₂ R_e printed as 74.14 pm (the only two-decimal entry in its column, as the shared value requires) |
| N4 | reject | Three decimals justified for the cycle (orchestrator: say nothing) | None |
| N5 | reject | B₂ ±18 kJ mol⁻¹ is right; the note's ±16 is for the registry owner | None in 19.3 |
| N6 | reject | Orchestrator: keep "near 16 and 17 eV" | Script comment corrected under S11 |

### Style (25: 23 accepted, 1 rejected, 1 moot)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| Y1 | accept | US spelling (error) | "canceling" twice (C19.2 solution) |
| Y2 | accept | Serial comma | Both lists in the Figure 19.2 long description |
| Y3 | accept | p is a label (17.2 writes 2\mathrm{p}_z) | Every 2p_x, 2p_y, 2p_z upright p |
| Y4 | accept | Coinage never introduced | Root fix above |
| Y5 | accept | Counts belonged to the molecules | "The six valence electrons of B₂ …"; "With eight valence electrons, C₂ fills …" |
| Y6 | accept | Unclear "it" | "the 2s level is hence pulled down faster than the 2p level" |
| Y7 | accept | "Not X but rather Y" against a straw man | "The Lewis structure is hence right about the bond order and silent about the spins." |
| Y8 | accept | "not only … but rather" | "Photoelectron spectra hence make the ladder … more than a device for counting electrons; they turn it into a set of energies that light can measure." |
| Y9 | accept | Two short sentences in a row | Joined |
| Y10 | accept | "0" and "zero" | Script prints the Ne₂ bond order as the word "zero" |
| Y11 | accept | Digit and word for one count | Word keys `s193-unp-o2m-w`, `-c2-w`, `-c2-unmixed-w`; the F₂⁺ solution is gone (P5) |
| Y12 | accept | Typed count in alt text | "every valence electron of N₂ is paired" |
| Y13 | accept | Repeated verb, wrong subject | "The two orders differ little in energy, but which one holds decides … It fixes the magnetism of B₂ …" |
| Y14 | moot | Sentence cut under S3 | None |
| Y15 | accept | Counterfactual opener repeated by the close | Subsection opens "Photoelectron spectroscopy measures the levels of Figure 19.1 with the photoelectric effect of Section 13.2 …" |
| Y16 | accept | Close on the section's consequence | Technical sentence moved into the Figure 19.2 caption; the 19.4 pointer now comes before the verdict |
| Y17 | accept | Ownership of the electrons | "because each of its molecules has two unpaired electrons" |
| Y18 | accept | Label against number | "Removing an electron takes 15.58 eV from 3σg, 16.70 eV from 1πu, and 18.75 eV from 2σu." |
| Y19 | accept | Figurative verb | "leaves out" |
| Y20 | accept | Fingerprint rates | One "therefore" → "hence" (Y6), "we could fix the order of the levels by two rules", "hence" in the photoelectron paragraph |
| Y21 | accept in part | Definition kept but corrected and shortened (S1 and the orchestrator ask for the definition) | Root fix above |
| Y22 | accept | "at 0 K" twice | Caption: "dissociation energies D₀, calculated from measured enthalpies of formation at 0 K" |
| Y23 | accept | Sentence belonged with the σ/π definitions | Moved to the end of the π paragraph |
| Y24 | accept | Word order; "such as Figure" | "Even the tens digit"; "such as those in Figure 19.2"; "to the tenth" gone with the F₂ part |
| Y25 | reject | The spaces are the 320 px break points; a configuration without them would not reflow | None |

### Pedagogy (18: 17 accepted, 1 rejected, 0 deferred)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Same as S8 | Root fix above |
| P2 | accept | Same as S6 | Root fix above |
| P3 | accept | General rule contradicted by 2σu | Root fix above |
| P4 | accept | 19.2 derives the same cycle | Root fix above |
| P5 | accept | g/u and the energy balance unpracticed; P19.6, P19.2(a) near-repeats | New P19.1 (g/u) and P19.7 (photoelectron); F₂⁺ item and F₂ part dropped |
| P6 | accept | Correlated-error propagation never taught | Dropped; the item asks only why the table rounds |
| P7 | accept | Same as S2 | Root fix above |
| P8 | accept | 19.2 opens with the same move | Lead opens on the N₂⁺ numbers; the expectation follows in a clause |
| P9 | accept | Equation for the energy balance | Eq. 19.3 |
| P10 | accept | Same as S4 | Root fix above |
| P11 | accept | Double bond without σ against 19.1's ethene | "…, unlike the σ and π double bond of ethene (Section 19.1)" |
| P12 | accept | k_BT not printed | k_BT printed (0.0257 eV, script) beside the ratio |
| P13 | accept | Comparison before the numbers | 1πu states given first, then 3σg |
| P14 | accept in part | Lobe signs come from 17.2 | 17.2 cited at the first mention of the 2p lobes; the σ/π definitions are kept (this section owns the σ and π orbital terms), no trim |
| P15 | accept | "Each kind" ambiguous | "Orbitals with the same label (σg, σu, πu, or πg) are numbered …, counting the 1s pair (1σg and 1σu)" |
| P16 | accept | HOMO used before defined | \opchemterm moved to the ion subsection; later uses say HOMO |
| P17 | accept | He₂ repeated 19.2's box | Two sentences, the second citing 19.2 |
| P18 | reject | A new schematic needs the editor-in-chief's review and is not needed to fix an error; candidate for the figure pass | None |

### Build (4: 4 accepted)

| Id | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | Raw identifiers in the data table | CSV orbital labels and molecules in Unicode (3σg, 1πu, N₂ …) |
| B2 | accept | "cancelling" | Same as Y1 |
| B3 | accept | Same as Y3 | Same as Y3 |
| B4 | accept | Capitalized index entry | \opchemterm{Photoelectron spectroscopy}\index{photoelectron spectroscopy} |

Also fixed (rule, not flagged): two sentences opened with a cross-reference ("Table 19.1 sets …",
"Section 11.2 called …"); both reworded.

## Counts

Science 11 accepted / 0 rejected / 0 deferred; numbers 3 / 3 / 0; style 23 / 1 / 0 (Y21 accepted
in part; Y14 moot); pedagogy 17 / 1 / 0 (P14 in part); build 4 / 0 / 0. No questions deferred to the editor-in-chief. No heading renamed (the six
subsection headings are the packet's descriptive ones).

## For the chapter reader and the registry owner

- The registry check's O₂⁺ A-state value (flag N2 of `work/ch19/flags_registry.json`) should read
  17.050 eV, not 17.038 eV (S11 above); the registry note's ±16 kJ mol⁻¹ for D₀(B₂) should read ±18 (N5).
- H₂ R_e now prints 74.14 pm, as 15.3 and 19.1; 19.2's draft prints 74.1.
- Unused keys left in the script (F₂⁺, some ion and count keys) are harmless.

## Builds and checks

- Compute script rerun (every assert passes); `si_comma_check`: 0 hits; every `al` in the three
  files resolves, no duplicate keys.
- Print: `build_figures.ps1`, `build_print.ps1`: veraPDF `PASS …\sandboxes\s193\book_print.pdf ua2`;
  no undefined references; the only overfull boxes are the two chapter-opener titles (not this
  section's). `column_gaps.py --pages 9-13`: 0 columns over 10 percent. The index entry is now
  "photoelectron spectroscopy" (lowercase).
- HTML: `build_html.ps1` without errors; the Figure 19.2 data table shows 3σg, 1πu.
- axe (`audit_all.js`, FILTER `/^(Ch19\.S3|Ch19|Ch19\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  19 pages, 76 runs, **0 violations**; at 320 px only Chx1.html (known front-matter page) is too
  wide. axe.min.js removed afterward.
- prose_stats: 3,563 words (target 4,000, inside ±20 percent), median sentence 20 words, 0 short
  openers, 0.3 colons per 1,000 words, 0 short pairs.
