# Chapter 11, version 2: decisions on the checkers' flags

Chapter lead acting as fix editor (Opus 5.5, high effort), 2026-11-22, sandbox `sandboxes/v2c11`.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | "every starting point lies on a cycle of its own" missed the PC-064 scoping | ch11_03.tex:176 "every starting point other than the steady state lies on a cycle of its own" |
| science S2 | accept | k_cat (35 °C) and k_non (25 °C) are not at one temperature | P11.12 key: "…is exp(lowering/RT); taking both constants as valid near room temperature, the lowering is …" |
| numbers N1 | reject | The encounter ceiling is a one-figure guide value ("about 7×10⁹"); the carbonic anhydrase ratio of the same example uses it the same way, and a reader dividing the printed numbers gets 5×10³. Comment added in `ch11_02.py` | comment only |
| numbers N2 | accept | the C11.1 key printed 14.8 − 1.24 = 13.5 | new key `s111-c1-Ea` = 14.76 (four figures, as 1775 K) in the key: 14.76 − 1.24 = 13.5 |
| numbers N3 | accept | e^1.78 printed as 5.95 | `s111-c2-x` to four figures, 1.784 |
| numbers N4 | accept | the difference is in the fifth decimal | "They differ only in the fifth decimal, …" |
| numbers N5 | accept | 35 °C and pH 6.7 were typed in the script | `T_C`, `pH` added to `trehalase_mori_2009` (sandbox and book registry, Edit tool); script reads them |
| numbers N6 | accept in substance, differently | P11.6: the key's own chain (stated Δ‡G 155.2 kJ/mol, the section's RT = 2.478 kJ/mol, k_BT/h = 6.21×10¹² s⁻¹) gives k = 3.92×10⁻¹⁵ s⁻¹ unrounded and 5.6×10⁶ years with or without intermediate rounding; the review's 5.65×10⁶ uses an unrounded RT. The first-round change to 5.7×10⁶ is undone, v1 values restored | `ch11_01.py` P11.6 block back to v1 (comment added); letter and changelog updated |
| style S1–S3 | accept | 17 more D23 sites | commas added at all 17 (ch11_01.tex :8, :25, :142, :211, :449, :455, :463; ch11_01_solutions.tex :63, :83; ch11_02.tex :62, :169, :321, :491; ch11_02_solutions.tex :66; ch11_03.tex :283, :354; ch11_03_solutions.tex :44) |
| style S4 | accept | garden path in the concept answer | "oscillations cannot occur close to it" |
| style S5 | accept | the PC-119 sentence did not name the quantity | "At either end of this range, the steric factor of F + CH₄ stays far above that of OH + CH₄." |
| style S6 | accept | "about half" restated a fraction 11.1 no longer asserts | concept item reworded to compare the two steric factors (Table 11.1) |
| style S7 | accept | answers over 60 words | both answers trimmed (59 and 60 words) |
| style S8 | accept | letter/changelog omissions | PC-064 row and letter name the Lotka–Volterra flaw sentence; PC-801 row and letter name the new P11.12 clause |
| style S9 | accept | "accordingly" followed the inserted sentence | PC-688 sentence moved after Δ‡H = E_a − RT |
| style S10 | accept | clause attached to "activation energy" | "(taken as its activation energy)" in parentheses |
| style S11 | accept | the two halves of the Fig. 11.6 caption were qualified differently | "each start other than the steady state keeps its own cycle; in the Brusselator, every start other than its steady state ends on the same one" |
| style S12 | accept | doubled "again" | opener "back to red again and again" |
| style S13 | accept | "the unit" ambiguous | "the concentration unit … by that unit" |
| build B1 | accept | the joined Lotka–Volterra X line is 327 px wide at 320 px | X line broken again as in v1; the Y line stays joined |
| build B2 | reject | an underfull line moves with every rebuild; the rule asks to reword only tails and breaks that persist after the final build (PC-428) | none |
| build B3 | accept | long description of Fig. 11.5 over 150 words (was 154 in v1, 158 after PC-330) | last sentence shortened ("The two fitted lines cross near the points close to the origin and diverge toward the point at the lowest concentration.") |
| build B4 | reject | leader line touching the label is in v1 too and no item asks for it | none |
