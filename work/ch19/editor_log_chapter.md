# Chapter 19 editor log: chapter reader's flags

Chapter editor, 2026-11-15. Flags: `work/ch19/flags_chapter.json` (C01–C30). Working copy:
`sandboxes/c19` (Chapter 19 files only). Decisions follow the orchestrator's instructions for this
run; notation questions go to the editor-in-chief with `work/ch19/notation_proposals_ch19.md`.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C01 | accept | 19.4 printed 18.1's roots with the labels reversed and no word; 19.2's label note came 17 lines after its equation | 19.4: after `eq-ch19-pol-levels`, "We keep the labels of Section 19.2, so the bonding level E₊ is the lower root, the one that Section 18.1 calls E₋". 19.2: the "Notice that the subscripts follow the sign in front of β" sentence moved to directly after `eq-ch19-lca-epm` (reworded: "E₊ will turn out to be the lower one, which Section 18.1 calls E₋"), removed from its old place |
| C02 | accept | 18.1 teaches the unequal 2×2 quadratic, its roots and both limits | 19.4: the determinant, quadratic and root-finding replaced by one sentence citing 18.1's secular equations with H₁₁ = α_A, H₂₂ = α_B, H₁₂ = β and `eq-ch18-app-quadratic`; the roots display kept (cited later); the limits reduced to one clause (Δα = 0) and one sentence citing 18.1 for "mixing pushes the two levels apart". The coefficient formula and the strong-asymmetry limit, which are new, are unchanged |
| C03 | accept | Penetration is taught and termed in 18.2 | 19.1 (C–H lengths) and 19.3 (2s–2p gap): `sec-ch18-pauli` → `sec-ch18-helium` |
| C04 | accept | Reader cannot tell that ↑/↓ are 18.3's α/β | 19.1: one sentence after the paired spin function: written there as α(1)β(2) − β(1)α(2); this chapter writes arrows because α and β name two integrals in 19.2 (the sentence also moves the "spin part of helium's ground state" clause out from between subject and verb) |
| C05 | accept | h is Planck's constant, used in the same section | 19.1 Math note, `chl-ch19-pai-vbcurve` (b), and the solutions of `prc-ch19-pai-curv` and `chl-ch19-pai-vbcurve`: step h → ΔR, (ΔR)² in the curvature |
| C06 | accept | 15.3, 19.1 and 19.2 write the harmonic wavenumber as ν̃ | `prc-ch19-dia-vib`, `chl-ch19-dia-states` and its solution: ω_e → ν̃, ω_e x_e → x_e ν̃, zero-point term written ½ν̃ − ¼x_e ν̃ as in 19.1 |
| C07 | accept | Interim rule: measured ionization energies at 0.001 eV; one value one way in a section | Script: I(N₂) to X prints 15.581 and I(O₂) 12.070 in text, practice item, long description and CSV; the derived O₂⁺ states print 16.10, 17.05, 18.17 eV (was 16, 17, 18.2) in text, long description and CSV alike ("near" dropped); N₂/O₂ difference 3.511 eV; N₂⁺ excited states stay at 0.01 eV (approximate zero-point terms; I(N₂) ± 0.008 eV), the same in text, figure data and solutions |
| C08 | accept (CO); reject for HF | CO stored as 14.014 eV; HF is stored as 16.03 ± 0.040 eV, so 16.03 is the registry's own precision | Script: `s194-ie-co` 14.01 → 14.014; HF unchanged, reason in a script comment |
| C09 | reject (here) | Outside Chapter 19 (18.3); left for the part editor as instructed | none |
| C10 | reject | 19.2 explains its extra digit in the cycle; left as instructed | none |
| C11 | accept | 19.4's CCCBDB bond lengths (0.1 pm) print differently from 15.3/16.3's r_e | 19.4: one sentence at the ionic limit: the bond lengths are those listed with the measured dipoles, to the nearest tenth of a picometer, and agree with the r_e of 15.3 and 16.3 within that rounding. Nothing else changed |
| C12 | accept | Years were typed by hand | Script: `s194-year-pa`, `s194-year-mu` read from the history entries' sources (asserted against the statements); 19.4: "In \val{s194-year-mu} Mulliken…", "Earlier, in \val{s194-year-pa}, Pauling…" (the typed "two years" dropped) |
| C13 | accept | Opener was the stub; 19.3 refers back to its liquid oxygen | `ch19_opener.tex`: Why it matters (61 words) delivers the hook (liquid oxygen held between the poles of a magnet, liquid nitrogen pours through), with one number, the 9.2 pm shortening of the O₂ bond on ionization (`s193-dre-o2`); Before you start (64 words) lists ten prerequisites by `\ref` (3.2, 11.1, 13.2, 15.3, 17.2, 17.3, 18.1, 18.2, 18.3, 18.4) |
| C14 | accept | D₀(N₂) is not printed in the Your turn the item cited | `prc-ch19-pai-photon`: D₀ is now "twice the enthalpy of formation of nitrogen atoms at 0 K given in the Your turn of Example 19.1" |
| C15 | accept | The Math note re-derived 19.2's normalization integral | 19.4 Math note opens "The normalization integral of Eq. 19.x, found in Section 19.2, holds for any two coefficients"; the weighted-average and cross-term sentences kept |
| C16 | accept | He₂ belongs to 19.3; 19.2 repeated it | 19.2 misconception ends at "costs energy on balance" (helium clause cut). 19.1's valence-bond clause and 19.3's paragraph kept |
| C17 | accept | The box repeated the paragraph above it; the 1s core was explained twice | 19.3 misconception cut to what is new (pairs by construction; same bond order; right about bond order, silent about spins). The second 1s-core sentence shortened to "The four 1s electrons, which fill 1σg and 1σu, are left out." |
| C18 | defer (symbol); accept (first use) | Symbol choice is in the notation batch; the convention must be stated at first use | 19.1 at the first φ: "Throughout this chapter φ names an orbital centered on one atom and ψ a function of the whole molecule"; 19.2's sentence now cites 19.1 |
| C19 | accept | A Morse curve only approximates the Born–Oppenheimer curve away from the minimum | 19.1: the variation-principle sentence now compares with the true Born–Oppenheimer curve and adds that the curve from measured constants stands in for it near the well, while away from the minimum a Morse-form curve only approximates it |
| C20 | accept | 19.4 uses photoelectron data only to identify lone pairs (HF 1π, CO 5σ) | 19.3's last pointer: "In molecules made of two different atoms, the same measurements tell a lone pair from a bonding orbital (Section 19.4)" |
| C21 | accept | Second paragraphs listed the subsections | 19.3: second paragraph rewritten as the answer to the opening puzzle (N₂ loses a bonding, O₂ an antibonding electron; both ions end at bond order 2.5; two unpaired O₂ electrons explain the magnet), no list, no "Finally". 19.4: cut to its claim and one number (the measured dipole places 1.415 of the two bonding electrons of HF on fluorine). 19.2 kept (shortest) |
| C22 | accept | 19.2's item (c) repeated 19.3's Worked example interpretation | `prc-ch19-lca-cycle` part (c) and its solution dropped; (a) and (b) kept |
| C23 | accept | The dot product is 16.2's, and the item repeated 16.2's Math-skill item | `prc-ch19-pai-tetra` now cites 16.2, drops "(Math skill)", and gives the item a new job: read the directions of φ₃ and φ₄ from their signs and show that all six pairs make the tetrahedral angle (the four hybrids are equivalent); solution rewritten |
| C24 | accept | The Challenge asked for values the text prints | `chl-ch19-dia-states` (a) now asks to show that the data give the printed 16.70 and 18.75 eV; old (b) (bond lengths, answered in the text) replaced by a new (b): repeat with T_e alone (16.72, 18.74 eV) and explain from the wavenumbers why the zero-point terms lower A (−151.4 cm⁻¹) and raise B (+104.6 cm⁻¹). New script keys `s193-c-{A,B}-{dG,Teev,TeI}` |
| C25 | accept (say why) | NaCl's 0 K formation enthalpy is ± 2.1 kJ/mol, so 0.1 kJ/mol is not supported | 19.4: D₀(NaCl) stays 407 kJ/mol (4.22 eV), "rounded to the nearest kilojoule per mole because the enthalpy of formation of NaCl is uncertain by 2.1 kJ/mol" (new key `s194-D0-NaCl-unc`) |
| C26 | defer (Δ); accept (W) | Pauling's Δ against Δα is in the notation batch; W is kept as a local shorthand | 19.4: W is now "a shorthand used only in this derivation"; Δ unchanged |
| C27 | defer | Symbol I for ionization energy is in the notation batch; used consistently in 19.3 and 19.4 | none |
| C28 | reject (here) | Chapter 20 items, left as instructed | none |
| C29 | reject (here) | Chapter 20 item, left as instructed | none |
| C30 | accept | Fits where H₂ enters 19.3's table, the one molecule both pictures treat | 19.3: one paragraph (about 110 words) after the He₂ paragraph: both electrons in the bonding orbital give the covalent sum of Eq. 19.x and the ionic structures with the same coefficient, against 19.1's best coefficient of 0.16 (`s191-ion-w`); the orbital picture overweights the ionic structures, the simple electron-pair function leaves them out, and the best mixture lies between |

Counts: accepted 23 (C01–C08, C11–C17, C19–C25, C30; C08 for CO only), rejected 4 (C09, C10, C28,
C29: outside the chapter or already explained), deferred 3 (C18, C26, C27; their in-chapter parts,
φ's convention at first use and W as a local shorthand, applied).

## Deferred to the editor-in-chief

1. C18: *φ* for atom-centered orbitals in Chapters 19–20, against *ψ*<sub>1s</sub> in 17–18 and the
   azimuthal angle *φ* of 16–17 (add the collision to `notation.md` §8?).
2. C26: Pauling's bond-energy excess as bare Δ (beside Δ*α* in 19.4) or Δ<sub>P</sub>.
3. C27: *I* for ionization energy (19.3, 19.4) against 18.2's *E*<sub>b</sub> and the moment of inertia *I*.
4. Also in the batch: one Part III convention for *E*<sub>±</sub> (18.1: *E*<sub>−</sub> lower; 19.2, 19.4: *E*<sub>+</sub>
   bonding), now stated in both 19.2 and 19.4.
