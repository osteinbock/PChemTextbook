# Editor log: Section 13.3 Discrete energies in atoms and solids

Editor agent (claude-opus-5-5), 2026-11-14, prompt editor_common_v4 plus the orchestrator's root points.
Sandbox `sandboxes/s133`; files edited: `src/ch13_03.tex`, `src/ch13_03_practice.tex`,
`src/ch13_03_solutions.tex`, `compute/ch13/ch13_03.py`, the Fraunhofer entry of `registry/images.json`.

## Root fixes (several flags, one cause each)

1. **Air against vacuum wavelengths** (science S2; numbers N4, N5; pedagogy P5; style S2, S22). The text now says
   once, at the first line wavelength, why air wavelengths matter: light is about 0.03% slower in air (`s133-airvac-pct`,
   from the sodium D2 air wavelength and its vacuum level wavenumber), so the air wavelength is shorter by that
   fraction and frequency, wavenumber and photon energy follow from the vacuum wavelength. The fitted 4/λ∞ prints to
   four figures (1.097 × 10^5 cm^-1; the script asserts that air and vacuum agree there), with "to the four figures
   given here, air and vacuum wavelengths give the same value"; "It turns out" is gone. C13.3 now asks for 1/λ of the
   air wavelengths "as in the fitted formula" and for the predicted wavelength in air; its solution says these are
   about 0.03% above the true wavenumbers and uses 4/λ∞ = 109,709 cm^-1 labeled as the air value. P13.2(c) is now
   taught by the text. The sodium energies (2.1044 and 2.1023 eV from vacuum level wavenumbers) are unchanged and
   agree with 17.3.
2. **Hydrogen level 2** (science S3; pedagogy P3). "Common floor"/"the floor" are gone; the text says level 2 is the
   lower end of these lines, not the lowest level of the atom; the same clause is in the caption and the long
   description of Figure 13.2. The k_BT paragraph now says thermal collisions practically never supply a step of this
   size, and P13.4 (was P13.3) and its solution ask/answer how often collisions supply the energy of the jump.
3. **"Holds heat"** (science S1; style S1, S20; pedagogy P13). Key idea (now 31 words; "light only in sharp lines",
   "fall below the classical heat capacity"), heading "Solids that take up less energy than they should" (renamed under
   the rule file, not the commercial-title rule), misconception ("has the heat capacity 3R"), Example 13.1 title
   "Graphite's heat capacity at room temperature", "has only about a third", closing "takes up energy" and "missing
   heat capacity", P13.7(b) "has only".
4. **Debye T^3 only near absolute zero** (science S4): "Near absolute zero, far below the lowest temperature of the
   figure, their sum makes ...".
5. **Three false number statements**: graphite curve "departs from the measured points by at most 10.2%" (sig 3);
   "rises by a factor of 2.5" (`s133-gr-rise`); H-alpha/H-beta components "within 0.0141 nm of one another" (sig 3,
   asserted to bound 0.01408). Copper's "within 3%" checked: the largest departure is 2.88%, so it stays.
6. **Steps for a weak student**: the level matching is displayed (E_n = −hc(4/λ∞)/n^2 + constant, the minus sign
   makes E rise toward the constant from below, then E_n − E_2 in two aligned lines) (P1); (e^x)^2 = e^(2x) and
   division subtracts exponents, citing Section 0.2 (P2); the first eV cites Section 0.1 with hc/λ (P4); the 4.4
   sentence now reads "the order that the reasoning of Section 4.4 predicts, with the stiff solid of light atoms
   lowest" (P6).
7. **Style root items**: S2 (it turns out), S4 (ν, λ redefined: now defines E_upper, E_lower), S5 (R = N_A k_B
   after Eq. 13.5 deleted), S6 (least squares said once; the solids fit refers back to the λ∞ fit), S7 (independence
   folded into "the classical picture of independent atoms"; two assumptions follow), S3 (lead: "matter itself").
8. **Numbers root items**: lead's Θ_E = 50 K is now found in the script (bisection on lead's 100 K row, rounded to
   10 K, asserted 50) and the P13.7 solution says so (N7); RT = 2.479 kJ/mol as in Section 0.1, ratio still 73 (N10);
   Table 13.1's measured column printed to 0.001 nm for every line, so the column aligns on the decimal point in print;
   all seven differences unchanged (N9, B4); P13.2 solution prints 16,973.366 and 16,956.170 with \num (B5).
9. **Build root items**: images.json `used_in` "Section 13.3, Figure 13.1" (B1); the paper title in curly double
   quotes (B2); "(1787–1826)" with an en dash (B3).

## Checks against the 13.2 draft (work/ch13/13-02/draft)

13.2 states equipartition as ½k_BT for every motion whose energy grows as the square of a speed or of a
displacement, with a standing wave getting one term for its motion and one for its stretch: the potential-energy share
that 13.3 cites is delivered. Its Eq. (mean energy) is ⟨E⟩ = hν/(e^(hν/k_BT) − 1), measured from the lowest level
(energies 0, hν, 2hν, ...), the same symbol and form 13.3 restates; its Math note gives both limits (small x: k_BT;
large x: x e^(−x)). 13.2 also notes the per-wave k_BT against the per-mole RT of 11.1, so the P12 clause here is short.
Note for the chapter reader: while checking for an air/vacuum statement I grepped the 13.1 draft once (outside my
brief); it also gives the air-vacuum fraction, so the chapter may state it twice.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | heat as content (style_guide §9) | root fix 3 |
| science S2 | accept | air value called a constant of nature at six figures | root fix 1 |
| science S3 | accept | level 2 read as the room-temperature state | root fix 2 |
| science S4 | accept | T^3 law needs its condition | root fix 4 |
| science S5 | accept | eye-sensitivity reading unsourced | caption: "Shading shows how bright each part of the spectrum appeared, darkest where it looked faintest" |
| science S6 | accept | text says D double, plate shows one line | caption clause: at the plate's scale the pair at D is drawn as one |
| science S7 | reject | checker asks for no change; text matches the registry entry | none |
| science S8 | accept | 10.2% and factor 2.54 | root fix 5 |
| science S9 | accept | 0.01408 nm | root fix 5 |
| numbers N1 | accept | rounding turned a maximum into a false bound | root fix 5 |
| numbers N2 | accept | same for the components | root fix 5 |
| numbers N3 | accept | "nearly triples" | root fix 5 |
| numbers N4 | accept | C13.3 wavenumbers from air wavelengths | root fix 1 |
| numbers N5 | accept | six-figure air constant | root fix 1 |
| numbers N6 | accept | "the fit gives" printed rounded values | one sentence: values given, "both rounded to the nearest 10 K because ..." |
| numbers N7 | accept | hand-typed 50 K | root fix 8 |
| numbers N8 | accept | uneven precision in Math note 2 | e^−20 to two figures (2.1 × 10^−9); "at ten times, at twenty times" (S24) |
| numbers N9 | accept | one precision per column | root fix 8 |
| numbers N10 | accept | consistency with 0.1 | root fix 8 |
| pedagogy P1 | accept | level matching compressed | root fix 6 |
| pedagogy P2 | accept | exponent rules skipped | root fix 6 |
| pedagogy P3 | accept | level 2 | root fix 2 |
| pedagogy P4 | accept | no citation of 0.1 for eV | root fix 6 |
| pedagogy P5 | accept | P13.2(c) not taught | root fix 1 |
| pedagogy P6 | accept | 4.4 gives no such order | root fix 6 |
| pedagogy P7 | accept | no item on naming an element from its lines (the section's share of the chapter idea) | new P13.3 `prc-ch13-dis-identify`: dark lines in a star's spectrum at two Table 13.1 lines and the D pair; name the elements, explain coincidence with Eq. 13.3; solution added. Copper frequency item kept (now P13.8); a Dulong–Petit specific-heat item not added (needs molar masses; 8 items is the cap) |
| pedagogy P8 | accept | bisection steps skipped | solution: each halving keeps the sign change; after six more halvings (computed) the root lies between 2.977 and 2.984, both rounding to 2.98 |
| pedagogy P9 | accept | (e^y − 1)^2/e^y step skipped | C13.1(b) solution shows the intermediate line; the Challenge cites the chain rule as Eq. 0.4 |
| pedagogy P10 | accept | "Level n" presumes levels | heading "Line n" |
| pedagogy P11 | accept | k_BT paragraph breaks the level argument; "sums" unshown | paragraph moved after sodium, where it leads into the solids; "differences" only |
| pedagogy P12 | accept | per vibration vs per mole | Math note 2 clause: here per vibration with k_BT in place of the RT per mole |
| pedagogy P13 | accept | a wavelength is not a jump; 33 words | root fix 3 (Key idea) |
| style S1 | accept | heat as content | root fix 3 |
| style S2 | accept | "it turns out" | root fix 1 |
| style S3 | accept | garden path | "matter itself" |
| style S4 | accept | redefined ν, λ | root fix 7 |
| style S5 | accept | R redefined | root fix 7 |
| style S6 | accept | least squares twice | root fix 7 |
| style S7 | accept | two vs three assumptions | root fix 7 |
| style S8 | accept | a value is not a law | "The rule that every solid element has this molar heat capacity is the Dulong–Petit law." |
| style S9 | accept | reason vs explanation | "In both places the book stated the fact without explaining it." |
| style S10 | accept | dangling appositive | "... in a solid and so gave the first quantum theory of heat capacity" |
| style S11 | accept | numeral under ten | word key `s133-nfit-cu-w` ("four rows") |
| style S12 | accept | serial comma in long description | script: "n = 8 at 3.19, and n = 9 at 3.23"; "..., 388.9, and 383.5 nanometers" |
| style S13 | accept | no antecedent | "The simplest sharp lines come from a flame colored yellow by a pinch of table salt." |
| style S14 | accept | "fall on a formula" | "obey a formula" |
| style S15 | accept | subject–verb insertion | "In 1814 and 1815, while measuring ..., Joseph von Fraunhofer reported" |
| style S16 | accept | insertion; "sums" | "That differences of observed wavenumbers give new lines is a strong test ..." |
| style S17 | accept | tacked-on appositive | "Spectroscopists give level energies as wavenumbers, E/hc, and these two lie ..." |
| style S18 | accept | staged question | "A single frequency for every atom of the crystal is not realistic. ..." (lengthened so it is not a short opener) |
| style S19 | accept | shows ... shows | "The single frequency fails at the lowest temperatures, as graphite shows." |
| style S20 | accept | announcement, "heat a solid can hold" | sentence deleted |
| style S21 | accept | same as P10 | "Line n" |
| style S22 | accept | not the only number | "the only fitted number" |
| style S23 | accept | jammed numbers | "and Eq. 13.2 has n1 = 2" |
| style S24 | accept | repeated phrase | "... at ten times, and ... at twenty times" |
| style S25 | accept | paragraphs with two ideas | split at "A spectrum made of such separate lines" and at "A real crystal has a range"; the C_p/C_V aside joined to the Figure 13.3 paragraph instead of standing as a two-sentence paragraph |
| style S26 | accept | repeat of "one number per solid" | phrase dropped |
| style S27 | accept | "nearly triples" | root fix 5 |
| style S28 | accept | "In air light" | comma added |
| style S29 | accept | mixed fraction styles | 4 × (1/4) |
| build B1 | accept | raw label on the credits page | root fix 9 |
| build B2 | accept | single quotes | root fix 9 |
| build B3 | accept | hyphen in a range | root fix 9 |
| build B4 | accept | decimal alignment | root fix 8 (one precision per column; right alignment then aligns the points) |
| build B5 | accept | two forms of one number | root fix 8 |

Counts: science 8 accepted, 1 rejected, 0 deferred; numbers 10/0/0; pedagogy 13/0/0; style 29/0/0; build 5/0/0.

Heading renamed: "Solids that hold less heat than they should" → "Solids that take up less energy than they should"
(style_guide §9, not a commercial-title match).

Deferred to the editor-in-chief: none. The writer's notation proposals (λ∞, Θ_E, E_upper/E_lower, ⟨E⟩, x inside
the Worked example) stay for the chapter batch; ⟨E⟩ matches 13.2's draft.

Forward pointers: one (Section 17.1, the fitted constant), unchanged.

## Builds and checks (after editing, 2026-11-14)

- Compute script reruns with all asserts passing (air/vacuum agreement of 4/λ∞ at four figures, the 0.0141 nm
  bound, lead's 50 K, the bisection count, the unchanged table differences 5, 3, −2, −1, −2, −2, −2 pm).
- Print: no undefined references; `PASS ...\sandboxes\s133\book_print.pdf ua2`; the two overfull boxes are the
  Chapter 19 and 20 stub openers, as before. `column_gaps.py --pages 3-9`: 0 columns over 10%. Pages looked at:
  Table 13.1 aligns on the decimal point; the credits page reads "Section 13.3, Figure 13.1", curly double quotes,
  "(1787–1826)".
- HTML: "Conversion complete: No obvious problems". axe (FILTER as given, own tab): 19 pages, 76 runs,
  0 violations; at 320 px only Chx1.html is too wide (known). A first audit after editing found Ch13.S3.html 4 px
  too wide from the new E_n − E_2 display; it now has three aligned lines, and the rerun is clean.
- prose_stats: 3,762 words, median 19, colons 0.5 per 1,000, one listed short opener (the table note, not prose).
