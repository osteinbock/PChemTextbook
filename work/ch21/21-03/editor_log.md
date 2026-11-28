# Editor log: Section 21.3 Symmetry and selection rules

Editor agent (claude-opus-5-5), 2026-11-15. Sandbox `sandboxes/s213`. Prompts: `work/prompts/part4_checks/21.3_editor.md`,
`editor_common_v4.md`, `writer_part4_2026-11-15.md`. Files changed: `src/ch21_03.tex`, `src/ch21_03_practice.tex`,
`src/ch21_03_solutions.tex`, `compute/ch21/ch21_03.py`, `figures/src/ch21_03_salc.tex`. No registry entry changed.

## Numbers

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| N1 | accept | C21.1 Answer said "four species"; methane's A1 + E + 2T2 has three | New key `s213-ch4-nspec-w` (counted from Γvib, asserted Raman active); Answer: "all three species (A1, E, T2) Raman active" |
| N2 | accept | Valence-orbital counts were typed in the script and "one of species b1" in the prose | Script counts a1, b1, b2 from `O_SP` plus the reduced H 1s representation (asserted 3, 1, 2; total six); new `s213-n-b1-w` in the text |
| N3 | accept (text); registry note deferred | The registry stores 2917 and 1534 cm⁻¹ as Shimanouchi fundamentals without the method, so "in the Raman spectrum" was an inference | Entry: the symmetric stretch "has its fundamental at 2917 cm⁻¹ but absorbs no infrared light; it can only scatter light, as in a Raman spectrum" (the scattering is the symmetry result, not a measured-band claim); the misconception's last sentence (Raman band at 2917) cut (S2); "the E bend at 1534 cm⁻¹" reduced to "the E bend". Recording the method per mode (Raman for ν1, ν2) in the CH4 registry note is for a registry agent |
| N4 | accept | P21.3 did not say which A1 band is the bend | Item now gives "as in water, the antisymmetric stretch lies highest and the bend lowest" (together with P4's rewrite) |
| N5 | accept | Counts under ten printed as digits | C21.1 solution `s213-ch4-nvib-w`; C21.2 Answer `-nvib-w`, `-nfreq-w` |

## Style

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | therefore/thus 8 vs accordingly/hence 3 | "hence" at the zero overlap and at water's activity; "therefore" dropped from the H 1s characters and from the g/u rule; now therefore 2, thus 2, accordingly 3, hence 2 |
| S2 | accept | Box's last sentence repeated the entry's Raman point | Sentence deleted; box ends on "cannot drive the motion directly" |
| S3 | accept | "all the same" is an idiom | "The other vibrations still take place." |
| S4 | accept, reworded | "not weak by accident" negates nothing a student holds | "Its band and those of the other missing vibrations are absent rather than weak, because each of these vibrations ..." (bands, not vibrations, are absent) |
| S5 | accept | Teaser opener | Paragraph opens on the claim ("In a molecule with a center of inversion, inversion turns ..."); repeated scope clause cut |
| S6 | accept | Insertion split the rule between subject and verb | "unless its integrand contains the totally symmetric species, with the integrand taken as a product ..." |
| S7 | accept | Ten measured wavenumbers in Example 21.1 and Your turn | Example: "six fundamentals, from the wag at 1167 to the antisymmetric C–H stretch at 2843 cm⁻¹" (script asserts these are the extremes); ammonia's four wavenumbers cut from the Your turn answer |
| S8 | accept | The opening never gave "four distinct frequencies" | "the nine vibrations of the opening paragraph at four distinct frequencies" |
| S9 | accept | Backward sentence | "The sum and the difference of the two orbitals carry these two species." |
| S10 | accept, shortened | Vague filler | "a combination of a few motions of the whole molecule" ("independent" left to the next sentence) |
| S11 | accept | Two sentences on the agreement | Merged as suggested |
| S12 | accept | Odd phrase | "Most integrals in quantum chemistry" |

## Science

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | Unscoped sentence contradicted methane's inactive stretch | "Electronic bands that symmetry forbids ..." (same fix as pedagogy P3) |
| S2 | accept | Ring breathing is not a C–H stretch | "in which the carbon ring expands and contracts uniformly" |
| S3 | accept | x in the vibrational integral was undefined | "x, y and z stand for the components of the molecule's dipole moment (Section 19.4), which have the species of the coordinates" (no transition-dipole term) |
| S4 | accept | The A1 normal mode is not exactly the bond-stretch sum | "The symmetry of the two stretches is built like that of the hydrogen orbitals ..." |
| S5 | accept | E × A2 = E is not larger | "The product of two degenerate species, such as E × E, is a larger representation" |
| S6 | accept | Programs work in an abelian subgroup for methane | "work with the point group, or for a molecule such as methane with a subgroup whose species are all one-dimensional" |
| S7 | defer | Phase choice in Figure 21.1 is arbitrary (low confidence); a schematic gets the human review anyway | None; for the editor-in-chief's figure review: rotate the 2pz so its + lobe points toward the hydrogens? |

## Pedagogy

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| P1 | accept | Example 21.1 used the IR and Raman rules before the text stated them | Example moved after the Raman paragraph, before the band-strength paragraph; ", and so are all six of formaldehyde's" deleted |
| P2 | accept | Unmoved atom under C3 and class weighting never given | Root fix: the reduction formula, now at its first use, says a class of several operations (2C3 in C3v) counts once for each; Your turn adds "An atom that C3 leaves in place contributes 0 (script), and ... the classes 2C3 and 3σv count once for each of their operations"; P21.2 carries the weighting clause |
| P3 | accept | As science S1 | As science S1 |
| P4 | accept | P21.3 repeated water's printed counting | P21.3 now places SO2 in the xz plane: Γ3N (9, −1, 3, 1), Γvib = 2A1 + B1 (script, new molecule `SO2xz`, asserted), why B2 becomes B1, then the band assignment; solution and Answer rewritten |
| P5 | accept | Reduction formula displayed after its first use | Display moved to the H 1s reduction, worked there (n(A1), n(B2), n(A2) = n(B1) = 0, script keys); water's Γ3N now uses it without repeating it |
| P6 | accept | Step from three-factor integrand to the rule left out | "The integrand then has the species of the mode times that of x, y or z, and by Eq. 21.1 ..." |
| P7 | accept | g × u rule used without statement | "Because g × u = u while g × g = u × u = g, as for the even and odd functions of Section 15.3, ..." |
| P8 | accept in part | Products never written out | The B2 reduction of the H 1s orbitals writes the products out once (script key); the water subtraction is not expanded (the translation and rotation sums are printed beside it) |
| P9 | reject | The new work of P21.1 is the full product table; applying it to a pair whose answer is known checks it, and orthogonality by symmetry is a valid reason | None |
| P10 | accept | Water's valence orbitals have no a2 | Text: "In any C2v molecule, an excitation between orbitals of species a1 and a2 ..."; P21.4: "An electron in a C2v molecule such as water ..." |
| P11 | accept | Entry and box repeated the Raman point | As style S2 |
| P12 | accept | Dipole and species explanations not joined | With science S3: dipole components have the species of x, y, z; "Such a vibration, which can change the dipole moment, is infrared active" |
| P13 | reject | Applying the rules to the derived species is a short, natural last step of the challenge (low confidence) | None |

## Build

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| B1 | accept | Sums split before each plus gave prefix pluses in MathML | `red_text()` in the script now returns the whole sum as one math piece; every `-t` value breaks only at the equals sign before it |
| B2 | defer (book-level) | Table header rows tagged TD in print is a shared-style matter | None; for the orchestrator (table/header-rows for body tables) |
| B3 | accept | Figure key at 7.1 pt | Key in \footnotesize and shortened ("Molecule in the yz plane; x toward the reader."); measured 8.3 pt in book_print.pdf |

## Not changed

- Headings: "Integrals that vanish" is close to Atkins's "Vanishing integrals" but "vanishing integral" is a standard name of
  the field (title rule 4, revised 2026-11-15) and the packet chose it; kept, no rename.
- Forward pointers: one, to Section 22.1, kept.

## Checks after editing

- Compute script: all assertions pass (new: SO2 in the xz plane gives 2A1 + B1; valence-orbital counts; methane's three
  Raman-active species; formaldehyde's lowest and highest fundamentals).
- Figure 21.1 rebuilt and looked at; key now 8.3 pt in print.
- Print: veraPDF `PASS ... book_print.pdf ua2`; no overfull boxes; column_gaps pages 9–13 and 17–18: 0 columns over 10%.
- HTML rebuilt; headless axe over all 39 pages (156 runs): 0 violations, 0 pages wider than 320 px; species sums are single
  MathML pieces (alttext `3\mathrm{A}_{1}+\mathrm{A}_{2}+...`). axe.min.js removed.
- si_comma_check: 0 hits. prose_stats: 3,116 words, median 20, 2.9 short sentences per 1k, 0.6 colons per 1k, one short
  pair (a sentence ending in the Γvib display, as before), one "short opener" (the table header row, a parsing artifact).
- One extra edit from prose_stats: the two short sentences on water's Γ3N characters and its A1 reduction joined into one.
