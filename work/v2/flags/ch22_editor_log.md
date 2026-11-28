# Editor log, Chapter 22 (version 2, lead as fix editor, 2026-11-22)

Flags from `ch22_science.json` (6), `ch22_numbers.json` (6), `ch22_style.json` (13), `ch22_build.json` (2).

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | the first sentence stated a peak "at 17.7 µm" before saying per what | "its emission per unit wavenumber peaks in the infrared" (ch22_05.tex) |
| science S2 | accept | PC-185 limits the comb to linear molecules; the box still gave every polar molecule a comb | "Each polar molecule has its own pattern of lines" (ch22_02.tex In practice) |
| science S3 | accept (through N3, N4) | the shown steps of C22.7 and C22.8(b) should give the printed results | x₀ printed as 101.66; ρ and ρ² to six decimals (scripts) |
| science S4 | accept | the derivation assumes straight-line spacings, for which the area is exact; ≈ contradicted the new sentence | the two displays of Derivation 22.1 write "=" |
| science S5 | accept | the factor drops by a third between the first two lines; "only slowly" understated it | "falls from 1 for the first line toward ½ at high J" (ch22_02.tex) |
| science S6 | reject | the Key idea of 22.4 is already at the word limit (style S9) and the text says at once that the rule holds for HCl in its ground state; NO's Q branch lies outside the chapter | none |
| numbers N1 | accept | PC-031/D24: the Answer still fed the printed 10.44 and 10.13 back in, so 0.31 and 0.303 stood eight lines apart | `s224-ex-dB` 0.31 → 0.30, `s224-ex-dBpct` 3.0 → 2.9 (from the combination differences) |
| numbers N2 | accept | the same PC-031 pattern, and fixing N1 alone would have made 10.44 + ½ × 0.30 print 10.60 | C22.9 at full precision: B̃ₑ 10.59, Iₑ 2.644 × 10⁻⁴⁷ kg m², rₑ 127.5 pm |
| numbers N3 | accept | the shown product must give the printed area | `s223-c1-x0` 101.7 → 101.66 |
| numbers N4 | accept | same, for C22.8(b) | `s223-c2-rho` 0.717203, `s223-c2-rho2` 0.514380 |
| numbers N5 | accept | changelog line numbers 105/123 should be 106/122 | changelog row corrected; compare.py now 0 untraced |
| numbers N6 | accept | D24: a four-figure wavelength in prose that no argument needs | new key `s225-wien-ump` (10.1 µm) in the Wien sentence |
| style S1 | accept | same as science S2 | (above) |
| style S2 | accept | nine D23 sites missed, one in my own new sentence | commas added at all nine |
| style S3 | accept | the where-clause separated the result from its verdict | Your turn of Example 22.4 reworded as proposed |
| style S4 | accept | five sentences opening "At … cm⁻¹," read as a chain; appositives misread as subjects | C22.13 in three sentences, as proposed |
| style S5 | accept | 41-word sentence; "needs its isotopic forms" | split as proposed ("needs the spectra of its isotopic forms as well") |
| style S6 | accept | "allowed … allowed" | "because symmetry then lets the transition dipole differ from zero" |
| style S7 | accept | "its" ambiguous, no comparison | "each state of that level holds fewer molecules than a state of the lower one" |
| style S8 | accept | compressed participle in the misconception box | "read from its harmonic wavenumber, which the fundamental gives roughly and the overtones correct" |
| style S9 | accept | Key ideas grew past about 30 words | 22.2, 22.3 and 22.4 Key ideas shortened as proposed |
| style S10 | accept | same as numbers N5 | (above) |
| style S11 | accept | PC-420 made N₂'s Raman spectrum rotational; the rule now names absorption | "gross selection rule for a pure rotational absorption spectrum" |
| style S12 | accept | indentation left over from the reverted display trials, and a stray blank line | v1 indentation restored; blank line removed |
| style S13 | accept | serial commas in the letter | three lists in the letter |
| build B1 | accept | the \text labels of Eq. 22.3 wrapped at 320 px and Chrome hid their second lines; the page fails the gate even though v1 failed the same way | labels "upper-level states" / "lower-level states" |
| build B2 | accept | same as numbers N5 | (above) |

Also changed while fixing: the changelog row for OS [123] / PC-659 (the float move, verified on the rebuilt pages) had been
missing and is now in.

Counts: science 5 accepted, 1 rejected; numbers 6 accepted; style 13 accepted; build 2 accepted; none deferred.
