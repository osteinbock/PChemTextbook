# Editor log: Section 18.2 Two electrons: estimating the energy of helium

Editor agent, 2026-11-15. Brief: `work/prompts/editor_common_v4.md` plus the orchestrator's points to
fix at the root. Sandbox `sandboxes/s182`; files edited: `src/ch18_02.tex`, `src/ch18_02_practice.tex`,
`src/ch18_02_solutions.tex`, `compute/ch18/ch18_02.py`. No registry entry changed. Sources consulted for
citations: drafts of 17.1 (mean kinetic and potential energy of e^(-r/a)), 17.2 (2s outer peak beyond
2p), 18.1 (misconception box: energy error second order in the function's error; second order named,
negative for a ground state), 20.3 (best orbital product -2.8616 E_h, by number only; no number
copied).

Root fixes (several flags, one cause): S1 (two parts of the 1.92%); P1 + S2 + ST5 (sign from the bound,
size from the second-order sensitivity); S3 + P9 + S6 + P3 + ST14 (penetration and expansion
arguments); N1 (hartree 27.211 eV); N2 + N6 + B2 (exact maxima, one value with its unit); N3 (Li+
energy is accurate, not measured); N4 + S8 (fixed-nucleus hydrogen-like n = 3); P11 + N5 (C18.2
replaced).

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | 20.3's best orbital product leaves 1.4%, so about a quarter of the gap is the single-exponential shape | Paragraph after the screening paragraph: "has two parts"; a smaller part from forcing each orbital into one exponential, which a better-shaped orbital product recovers; the larger part probably the electrons avoiding each other (no new numbers) |
| S2 | accept | The bound fixes the sign, not the size | First-order paragraph rewritten: sign from the trial-energy bound; size because an energy's error is second order in the function's error (Section 18.1) and 1s orbitals of charge Z are a fair first guess |
| S3 | accept | False for real lithium; no footing in the equal-charge model | "The electron that is bound more tightly is thus ... farther" deleted; sentence kept inside the model ("yet only 2s visits the core") |
| S4 | accept | Overstated; net charge 1.45 at the inner maximum, 1.8 averaged inside the core radius | "Inside that radius the core screens the nucleus only partly"; new script value s182-f2-net (1.8, average of 3 - 2F(r) over the 2s density within the 90% core radius), "rising to nearly the full +3e close to the nucleus" |
| S5 | accept | "Contribute most" misreads as the total | "Each pair of positions close together counts more in this average than a distant pair" |
| S6 | accept | "Balance" misleads; the one-electron sum is at its minimum at Z_eff = Z | With P3 |
| S7 | reject | The text already says once that nuclear motion changes the measured energy by about 0.01% and that it compares directly; a further qualifier would be a defensive hedge | none |
| S8 | accept | 1.512 eV is the fixed-nucleus value | "A hydrogen-like level with n = 3, a charge of 1 and a fixed nucleus is bound by hcR_inf/9 = 1.512 eV" (with N4) |
| P1 | accept | Same as S2 | With S2 |
| P2 | accept | 17.1 gives the mean energies of e^(-r/a); cite instead of "standard integrals" | Paragraph rewritten: 17.1's hbar^2/(2 m_e a^2) and -Ze^2/(4 pi eps0 a) with a = a0/Z_eff and E_h = hbar^2/(m_e a0^2) = e^2/(4 pi eps0 a0) give Z_eff^2 E_h/2 and -Z Z_eff E_h per electron; scaling sentences shortened (ST10) |
| P3 | accept | Sum at its minimum at Z_eff = Z; kinetic energy falls on expansion | "the sum of the kinetic energy and the attraction is at its minimum, as it is for a lone electron (Section 17.1) ... the attraction weakens faster than the kinetic energy falls, and the expansion stops where this net loss catches up with the saving in repulsion" |
| P4 | accept | Elementary steps | "so that 2Z_eff = 2Z - 5/8 and, dividing both sides by 2,"; energy display now shows (Z_eff^2 - 2 Z_eff^2) E_h = -Z_eff^2 E_h |
| P5 | accept | First deviation should show both signs | First percent deviation set as a three-line display: 100 x [-4 - (-2.9034)]/2.9034 = 100 x (-4 + 2.9034)/2.9034 = -37.77% (a two-line version was 383 px wide at 320 px and was split again) |
| P6 | accept | Hidden algebra | "needs the energy E_b = Z_eff^2 hcR_inf/n^2 to escape ... Multiplying both sides by n^2/(hcR_inf) and taking the square root turns ..." (also fixes ST6) |
| P7 | accept | Ambiguous "exact ground state" | "The exact ground state of this atom without repulsion" |
| P8 | accept | Three repulsion numbers unreconciled | New "Notice that" paragraph after first order: 34.0 eV in the unchanged orbitals exceeds the 29.8 eV by which the repulsion raises the measured energy; the difference is exactly the first-order error. P18.5 solution: neither 28.7 nor 34.0 eV is the 29.8 eV, which also contains the kinetic and attraction changes |
| P9 | accept | 17.2 already states the 2s outer peak beyond 2p | "Surprisingly" dropped; "As in hydrogen (Section 17.2), the main maximum of the 2s curve lies farther out ..." |
| P10 | accept | Box repeated the lithium numbers | Box trimmed: statement, not-X-but-rather-Y, lithium in words (only 3d shows the rule's charge 1; 2s and 2p feel more), helium's 5/16 |
| P11 | accept | C18.2 repeated Example 18.1 and 17.1 | Replaced by chl-ch18-hel-gain: the variation gains exactly (5/16)^2 = 25/256 E_h at every Z; as a percentage 3.36% (He) and 1.34% (Li+), equal to the drops in the deviations; why it matters less as Z grows. New keys s182-c2-gain-frac, -he-pct, -li-pct; virial keys removed |
| P12 | accept | Energies add once separated | "... a product of two functions and an energy that is the sum of their two energies" |
| N1 | accept | 27.211 eV in 17.1, 18.1, 18.3, 19.2, 20.3 | EH_P = sig(EH, 5) = 27.211, HCR_P = 13.606 (as 18.3); all printed-from-printed asserts pass; no printed result changed |
| N2 | accept | Grid argmax rounded 0.765 up | All four maxima computed exactly ((3 -/+ sqrt 5)/Z, 4/Z, 1/Z_core), grid asserted within one step; inner maximum prints 0.76 |
| N3 | accept | Li II and Li III IEs are ab initio | Li+ called "accurate" (Your turn, Li+ paragraph, P18.2 and solution, C18.2) |
| N4 | accept | As S8 | With S8 |
| N5 | accept (moot) | The item it concerned was replaced under P11 | C18.2 virial solution removed |
| N6 | accept | 5.24 vs 5.2 | Long description prints the main maximum as 5.2 Bohr radii (s182-f2-outer2s precision) |
| N7 | defer | Chapter reader: 18.3 prints IEs to 0.01 eV | Per the brief, one sentence says the section keeps three decimals because its comparisons need them |
| N8 | accept | One rounding rule | Six keys (p5-frac, p5-frac-fo, p6-pct, f2-ratio, f2-corepct, p1-kJ) and the long-description numbers now use fix(); values unchanged |
| ST1 | accept | US "canceled" | Box |
| ST2 | accept | Sentence opened with a cross-reference | "The model of Figure 18.2 gives 2s and 2p the same charge, so that only their shapes differ." |
| ST3 | accept | Comma splice | Caption: "..., while the 2p electron hardly does." |
| ST4 | accept | Math note had five sentences | Last sentence moved into the text: "a standard calculation that we do not reproduce gives" |
| ST5 | accept | As P1 | With P1 |
| ST6 | accept | Dangling "Turned around" | With P6 |
| ST7 | accept | Charge equated with the exponential | "replace the charge Z in each orbital, e^(-Zr/a0), by" |
| ST8 | accept | Odd picture | "each is closer to the nucleus than the other only part of the time" |
| ST9 | accept | Odd picture | "the more its electron behaves like the electron of a hydrogen atom" |
| ST10 | accept | Chain of short sentences, repeat | Scaling sentences merged in the P2 rewrite |
| ST11 | accept | Repeat of the lead-in | Sentence after the Hamiltonian display cut |
| ST12 | accept | Repeated the table caption | Paragraph opens on the new point (with S1) |
| ST13 | accept | Trailing "with 0.35%" | "about 10 times the 0.35% of the 2p electron" |
| ST14 | accept | As S6 | With P3 |
| ST15 | accept | Unclear antecedent | Shell theorem given as the reason ("because a spherical shell ...") |
| ST16 | accept | "simply" | Removed (C18.1 solution) |
| ST17 | accept | "distance" for an energy | "one measure of the miss" |
| ST18 | accept | Key idea 34 words | Shortened to the checker's form, 32 words ("estimated" and "level" dropped) |
| ST19 | accept | Connective rates | "Helium is hence a hard test"; "We can find the three averages ..."; "Lithium's third electron accordingly occupies"; "thus" now 1, "therefore" 1 |
| ST20 | accept | "farther" for distance | Changed |
| ST21 | accept | "partial hiding" | "Applied to lithium, the same partial screening explains ..." |
| ST22 | accept | "it" pointed to the term | "can estimate the energy" |
| ST23 | accept | A deviation does not lie | Table note: "a positive deviation means that the estimate lies above" |
| ST24 | accept | "reason" twice | Last two sentences reworded |
| ST25 | accept | Echo of the earlier sentence | "Where one electron is found then does not depend on where the other is" |
| ST26 | accept | Subject split from verb at a term | "The orbital approximation writes the wavefunction ..." |
| ST27 | accept | Missing E_h | "-2 Z_eff (Z - 5/16) E_h = -2 Z_eff^2 E_h" |
| ST28 | accept | Idiom | "Read as the energy of the ion, it predicts ..." |
| ST29 | accept | Ambiguous "can only improve" | "a variational calculation whose trial functions include the unperturbed one cannot do worse than first order" |
| B1 | defer | Book-level (chapter-end headings without keep-with-next); brief says leave it | none |
| B2 | accept | As N6 | With N6 |
| B3 | accept | Rebuild after editing | Rebuilt figures, print and HTML |
| B4 | accept | Stretched line at "= +5.28%" | Both worked percent deviations set as displays; the underfull boxes of the section are gone from the log |

Counts: science 7 accepted, 1 rejected, 0 deferred; numbers 7 accepted, 0 rejected, 1 deferred;
style 29 accepted; pedagogy 12 accepted; build 3 accepted, 1 deferred.

Headings: none renamed (none matches a commercial heading).
Forward pointers: one ("Section 18.3 explains why" two electrons can share 1s), unchanged.

Checks after editing (2026-11-15): compute script rerun (only the intended keys changed); si_comma_check 0 hits;
print `PASS ...\sandboxes\s182\book_print.pdf ua2`, no undefined references, no underfull or overfull box in
the section; column_gaps 0 columns over 10% (PDF pages 14-18, 21-22); HTML "Conversion complete: No obvious
problems"; axe FILTER /^(Ch18\.S2|Ch18|Ch18\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/: 19 pages, 76 runs,
0 violations, only Chx1.html (known front matter) wider than 320 px; prose_stats 3,196 words, median 21,
0 short openers, 0.3 colons per 1,000 words.
