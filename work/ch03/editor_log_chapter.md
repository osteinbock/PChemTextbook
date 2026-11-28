# Chapter 3 editor log: chapter reader's flags

Editor, 2026-11-12. Flags from `work/ch03/flags_chapter.json` (checker "chapter"), resolved in the
working copy `sandboxes/c03` (Chapter 3 files and `registry/data.json` only). Counts: 15 accepted
(C13 in part), 1 rejected, 5 deferred.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | Methane's standard enthalpy of combustion is quoted as a datum in 3.1 (measured, -890.7) and 3.3 E2(d) (table-derived, -890.3) | Resolved with C5: 3.3 E2(b), (d) now use butane, so the measured -890.7 of 3.1 is the only value quoted as a datum; 3.2's table-derived -890.2 appears in its derivation, labeled as from the table (C2) |
| C2 | accept | Three values for one quantity within two lines of 3.2 | Dropped "(-890.3 from the unrounded data)" and key `s32-dcH-ch4-full`; the sentence now says "found from the table" and calls -890.7 "the measured value of Section 3.1" |
| C3 | accept | One data value, one precision across the chapter; 3.2's table (0.1 kJ/mol) is the chapter's table, and the option changes fewest files | `ch03_03.py` quotes every formation enthalpy as the table prints it (`dfh()`, half-up to 0.1): NH3 -45.9, H2O(l) -285.8, H2O(g) -241.8; results that start from them print to 0.1 kJ/mol and the JANAF values they are compared with likewise (Kirchhoff example -105.2 vs -105.2, constant-Cp -109.6, Your turn, E5 -243.8 vs -243.8, still equal "to the digits shown", asserted; P3 -243.0 vs -242.8; sensitivity sentence; misconception on hydrogen -285.8/-282.1). `ch03_01.py`: E2 (hydrogen) prints -285.8 and -571.6 |
| C4 | reject | Each value is labeled with its source (3.2's misconception says the table gives it; 3.1 P1 builds on the measured value), as the chapter's methane decision prescribes; the bond-sum arithmetic of the misconception needs the table value | none |
| C5 | accept | 3.3 E2(b), (d) asked what the 3.1 text works out for methane | E2(b), (d) now use n-butane gas (Delta nu_g = -7/2); (d) asks for Delta_c H° from Table 3.2 and Delta_c U; solution and new keys `s33-e2-but-*`, `s33-e2-co2`, `-h2o`, `-but`, `-4co2`, `-5h2o` |
| C6 | accept | The 3.1 ethanol exercise repeated the 3.3 worked example; glucose's Delta nu_g = 0 stated three times | 3.1 exercise replaced (registry holds no other free combustion enthalpy) by Delta_vap U of liquid ammonia from Table 3.1 (`exr-ch03-trn-ammonia`, keys `s31-e4-RT`, `-U`, `-pct`; `s31-RT0` dropped); glucose sentence cut from the 3.3 misconception (kept in 3.1 and the 3.3 Your turn) |
| C7 | accept | 3.3 re-taught the sign of Delta_r H - Delta_r U from 3.1 | Paragraph cut to one sentence that applies the 3.1 result to combustion; sentence on further bomb corrections kept |
| C8 | accept | 3.3 cited sections where equations exist and redefined Delta nu_g | "Eq. eq-ch03-trn-hu relates the two", definition of Delta nu_g dropped (assumptions kept); Example method cites Eq. eq-ch03-trn-hu; ammonia example cites Eq. eq-ch03-frm-sum |
| C9 | accept | 3.1 promises, and Chapter 4 needs, Kirchhoff's law for a transition enthalpy | New short paragraph in 3.3 before the phase-change limits: the same law with the heat capacity of the new phase minus the old; water's Delta_vap C_p negative, Delta_vap H from 43.99 (298.15 K) to 40.65 kJ/mol (normal boiling point), into the coexisting vapor. The 3.1 promise is kept |
| C10 | defer | Notation decision (Delta_c U° in 3.1 vs Delta_c U for a bomb in 3.3) and the one name for the quantity are question 1 of the notation batch | none |
| C11 | defer | Notation decision (Delta c_k or Delta_r c_k), question 2 of the batch | none |
| C12 | accept | Process subscript on the Delta follows notation.md §1; c for specific heat was ruled out by the packet | Solution of P exr-ch03-cal-vap writes Delta_vap C_p; 3.3 text describes the general-chemistry formula in words |
| C13 | accept in part | P2 printed 43.99 as "the" enthalpy of vaporization at 298.15 K | P2 now says "into the coexisting (saturated) vapor". Not changed: 3.2's 44.0, a difference of two table entries at the table's precision, which the table note states |
| C14 | accept | P1(c) asked for the energy per gram of tristearin that 3.2 prints (at another precision) | Part (c) and its solution dropped; keys `s33-p1-perg`, `s33-p1-kcal`, `s33-cal` removed |
| C15 | accept | 3.1 (Eq. eq-ch03-trn-comb, beyond its outline scope) and 3.2's derivation made the same two-stage argument; 3.2 owns the route through reference substances per the packets | 3.1 paragraph with Eq. eq-ch03-trn-comb cut (no other reference to it); 3.2 sentence restating the reversal and scaling rules of 3.1's Math note cut |
| C16 | accept | 3.1 promises that 3.2 turns Eq. eq-ch03-trn-rh into a table; the link was missing | One sentence after Eq. eq-ch03-frm-sum: measured from the elements' zero, Delta_f H°(B) is the standard molar enthalpy of B, so Eq. frm-sum is Eq. trn-rh with H_m(B) replaced by it |
| C17 | defer | Duplicate registry quantity (benzene and methanol Delta_vap H at the normal boiling point under `dHvap` and `saturation_enthalpies`). Both keys stay: `saturation_enthalpies` is read by `ch03_01.py` (and `ch03_02.py`, `ch03_03.py` for other rows), and `dHvap` is assigned to the Section 4.2 Trouton plot (`work/ch04/registry_values.md`, 4.2 writer note), whose script is not yet in `compute/ch04` | none (no value changed); part editor picks which value Chapter 4 prints |
| C18 | accept | Opener was the wave-1 stub | "Why it matters" (66 words, two numbers through `\val`: fat versus sugar, 33.1 MW methanol plant) and "Before you start" (60 words, `\ref` to Sections 2.1, 2.3, 2.5, 1.1) rewritten, keeping the outline's idea |
| C19 | defer | Book-wide accessibility fix of the ring operator (postprocess or macro) needs the editor-in-chief and a screen-reader test | none |
| C20 | accept | Hard rule 1 | `ch03_02.py` and `ch03_03.py` read `standards.T_conventional` |
| C21 | defer | Whether the saturated-vapor value of methanol is an acceptable stand-in for the ideal-gas standard state at 298.15 K is a science judgment (the size of the nonideality correction for methanol vapor is not checked); the flag leaves it to the part editor | none |

## Deferred questions

1. C10: Delta_c U° (3.1) and Delta_c U (3.3) as two symbols, and one name for the quantity
   ("reaction internal energy" or "internal energy of combustion")?
2. C11: Delta c_k or Delta_r c_k for the signed sums of heat-capacity coefficients?
3. C17: benzene and methanol at the normal boiling point, 30.75 and 35.28 kJ/mol
   (`saturation_enthalpies`, Table 3.1) or 30.72 and 35.21 kJ/mol (`dHvap`, Majer and Svoboda,
   Chapter 4's Trouton plot)? One value per liquid in the book.
4. C19: map the superscript ring to the degree sign in the HTML (or a standard-state macro with an
   accessible name), then test with NVDA.
5. C21: keep the saturated-vapor enthalpy of vaporization for methanol vapor in Table 3.2, or say
   so in the table note?

## Notes

- Section word counts after the edits (prose_stats): 3.1 2,996, 3.2 2,992, 3.3 3,173, all
  within 2,560-3,840; at most one short paragraph opener and under 1 colon per 1,000 words each.
- The notation batch (`notation_proposals_ch03.md`) is untouched; Delta_vap C_p, now in the 3.3
  text as well as the solution, is already listed there ("proposed, follows §1").

## Build and checks (2026-11-12)

- Compute scripts `ch03_01.py`, `ch03_02.py`, `ch03_03.py` rerun without assertion failures.
- `build_figures.ps1`, `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`.
- `build_html.ps1`, then axe-core (`tools/axe/audit_all.js`, Chapter 3 filter) on 12 pages
  (Ch3, its three sections, exercise pages, Chx solution pages, idx), 48 runs at 320 px and
  1000 px with details closed and open: 0 violations, no page wider than 320 px.
