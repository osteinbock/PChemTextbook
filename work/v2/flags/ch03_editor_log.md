# Chapter 3, version 2: fix step (editor log)

Chapter lead acting as fix editor (Opus 5.5), 2026-11-21/22, sandbox `sandboxes/v2c03`. Flags from
`work/v2/flags/ch03_{science,numbers,style,build}.json`.

| flag | decision | reason | what changed |
| --- | --- | --- | --- |
| S1 (science) | accept | "Excess heat capacity" is defined from the native baseline (62 at the peak); P3.17's 57.0 is the height above the dashed curve | P3.17(a) asks for "the height of the peak above the dashed curve, as a heat capacity per mole of protein"; solution "the peak rises above the dashed curve by … = 57.0" |
| S2 (science) | accept | −1365 − 2.48 gives −1367, not the printed −1368; changelog and letter misstated it | Δ_cU and Δ_cH of Example 3.3 print to 0.1 kJ/mol (`formatting.md` §7): −1365.4 − 2.48 = −1367.9; changelog and letter corrected |
| S3 (science) | accept | "The area of the peak" named a heat as a part of a heat capacity | "One part is the peak, whose area is the heat …; the other is the baseline beneath it, which rises …" |
| N1 (numbers) | accept | same as S2 | as S2 |
| Y1 (style) | accept | OS asked for unrequested changes to be noted in the letter | letter: new entries NEW-ch03-1, D23, D24 (with PC-031 in C3.5), D47 with the renumbering |
| Y2 (style) | accept | "two C–H bonds and one C–C bond" said twice | dropped from the first sentence of the OS [160] rewrite |
| Y3 (style) | accept | "readings … readings" and a trailing phrase | "which recovers, within the rounding of the readings, the tabulated … from which they were built"; same in the C3.5 solution |
| Y4 (style) | accept | "A common reading takes …" is an odd construction | "A common reading of a bomb-calorimeter measurement is that the heat it records is the enthalpy of combustion." |
| Y5 (style) | accept | same point as S3 | as S3 |
| Y6 (style) | accept | 60-word sentence with a forward reference in the Fig. 3.5 long description | split; new last sentence "Above the dashed curve the peak is 57 kJ per kelvin per mole high and about 7.1 K wide at half height." |
| Y7 (style) | accept | D23 comma missing in new text | "In the first reaction, the products …" |
| Y8 (style) | accept | D23 site missed in pass 2 | "For HCl(g) → H(g) + Cl(g), it is" |
| Y9 (style) | accept in part | "switch sign" is unusual; the first clause is the triage's wording for PC-631 and stays | "reverse sign" |
| Y10 (style) | accept | naming the three substances is shorter than pointing to the caption | "…uses the measured enthalpies of combustion of ethanol, glucose, and tristearin." |
| Y11 (style) | reject | "which" follows "factors" directly and reads as intended; low confidence | none |
| Y12 (style) | accept | "the temperature of the tables" is odd | "at 298.15 K" through `\val{s33-T0}` |
| Y13 (style) | reject | the triage's PC-632 wording; "for reactions of gases where no tabulated value exists" reads as one condition, and reordering the Key idea would change OS-visible text for a low-confidence reading | none |
| build | — | 0 flags | — |

Counts: science 3 accepted; numbers 1 accepted; style 11 accepted (Y9 in part), 2 rejected; build 0. Deferred: none.

After the fixes: scripts rerun (only the intended keys differ from v1); figures restored to the v1 files (the
regenerated PDF and SVG differed only in metadata; CSVs identical). Print build (by the build checker, on the fixed
sources): 56 pages, no undefined references, veraPDF PDF/UA-2 PASS. HTML: axe 0 violations on the 8 changed pages
(32 runs); `tools/v2_reflow_check.py` on Ch3, Ch3.S1–S3, Ch3.Sx1–Sx2, Chx6.Sx1: FAIL 0 (OVERHANG 4, OK-SCROLL 3, as in
v1), rerun by the lead. compare.py: 38 differences, 0 untraced.
