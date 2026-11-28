# Writer note: Section 5.3 How Gibbs energy depends on temperature and pressure

Writer agent, 2026-11-12. Sandbox `sandboxes/s53/`. Files: `src/ch05_03.tex`,
`src/ch05_03_exercises.tex`, `src/ch05_03_solutions.tex`, `compute/ch05/ch05_03.py` (writes
`compute/out/ch05_03.tex` and `figures/ch05_03_pressure.{pdf,svg,csv}`).

## Structure and why the order differs from the packet's split

1. Two slopes with fixed signs: dG = V dp − S dT stated once from Section 5.2 (unnumbered), then
   (∂G/∂T)_p = −S (`eq-ch05-gtp-dgdt`) and (∂G/∂p)_T = V (`eq-ch05-gtp-dgdp`); their signs
   (Section 4.4) and sizes for nitrogen, liquid water and copper. Common misconception box (water
   vapor: H rises by C_p, TS by S + C_p, G falls by S).
2. The ideal gas under pressure: integral of dp/p (Math note), `eq-ch05-gtp-ideal`, the standard
   molar Gibbs energy (`\term`), why p/p°, the logarithm's limits, the entropy reading, pointer
   to Section 5.4 for real gases, and the two slopes reconciled in S_m = S_m° − R ln(p/p°).
   Figure 5.1 in the sandbox build.
3. Liquids and solids: `eq-ch05-gtp-cond` (V_m constant), tested with κ_T of water; Quick example
   (1 → 200 bar, gas against water); graphite and diamond in the running text (no box).
4. Temperature and the Gibbs–Helmholtz equation: `eq-ch05-gtp-gh`, quotient Math note, Derivation
   (`der-ch05-gtp-gh`) ending in the reaction form `eq-ch05-gtp-ghr`; meaning (sign, 1/T form,
   −ΔG/T as total entropy); the constant-ΔH integral `eq-ch05-gtp-ghint` with the one-sentence
   check that it reproduces Section 5.1's ΔH − TΔS; the constant-ΔC_p form `eq-ch05-gtp-ghcp`;
   Worked example (ammonia at 700 K, Your turn at 600 K).

I put pressure before temperature so that each Math note comes at its first use: the worked
example's constant-ΔC_p integral needs ∫dT/T, which the ideal-gas Math note on ∫dp/p already
explains. With the packet's order, the logarithm integral would first appear inside the
Gibbs–Helmholtz part and the ideal-gas section would repeat it.

## Boxes and figure

Four boxes, no two alike in a row: Common misconception, Quick example, Derivation, Worked example.
Diamond went into the text of the liquids-and-solids subsection rather than an In practice box
(that would have been a fifth box), and its sensitivity analysis is Problem
`exr-ch05-gtp-diamond`. No historical image (packet: 5.1 holds the chapter's one candidate). No
`\tryit`.

One figure, `fig-ch05-gtp-pressure`: G_m − G_m° against p, 1–300 bar, ideal gas (garnet, solid)
and liquid water (blue, dashed), labels on the curves, CSV with water values to 0.001 kJ/mol.
Rendered and inspected.

## Numbers and registry

No registry values added; everything comes from entries already in the sandbox registry.

- Diamond: ΔfG° = 1.9 − 298.15 × (2.38 − 5.74)/1000 = 2.9018 kJ/mol, printed 2.9; ΔV_m =
  −1.881 cm³/mol; equal Gibbs energies at 1.5428 GPa, printed **1.5 GPa (about 15,000 bar)**,
  with the text saying plainly that the pressure deserves only two figures because ΔfH° has two.
  Problem P quantifies it: ±0.05 kJ/mol in ΔfH° → ±270 bar, ±0.20 J/(K mol) in S° → ±320 bar,
  together about ±420 bar (3%). (Flag N4.)
- Ammonia: the example starts from ΔfH°(NH3) = −45.9 (as Table 3.2 prints it) and the
  CODATA-derived ΔfG°(NH3) = −16.4 (registry convention), so ΔrH° = −91.8 and ΔrG° = −32.8
  kJ/mol. ΔrC_p° = −44.34 J/(K mol) as Section 3.3 prints it. The JANAF ΔfG(T) values are printed
  only at 400, 500, 600, 700 and 1000 K, never the 298.15 K row (flag N2).
- Every printed sum in the example, Your turn, E5.4 and P2 is computed in the script from the
  printed (rounded) terms, so the printed arithmetic adds up.
- Rounding uses the shared `sig()` from `compute/registry.py`; no local copy.
- Converted temperature: 20.0 °C → 293.2 K in E (cylinder).
- Chosen conditions (not data): 200 bar for the Quick example, 300 bar for the figure, 1000 bar
  for the ocean exercise, 150 bar and 300 mol for the oxygen cylinder, 700 K converter (Section
  3.3's choice).

## Math notes (for the chapter reader)

- ∫dp/p = ln(p2/p1), two sentences, citing Section 2.2. **Possible duplicate**: Sections 5.1 and
  5.4 may also explain it; keep the first one in the chapter.
- Derivative of a quotient via the product rule and d(T⁻¹)/dT = −T⁻² (Section 2.3's power rule);
  its last sentence also gives the integral of −1/T², used later for the constant-ΔH integral.

## Cross-references

Chapter 4 only by section label (`sec-ch04-thirdlaw`, `sec-ch04-entropy`,
`sec-ch04-spontaneous`). Sections 5.1, 5.2, 5.4 by section label only. Chapter 3 labels used:
`eq-ch03-cal-const`, `eq-ch03-cal-drcp` (exist in the sandbox). One forward pointer outside
Chapter 5: Section 8.2 (`sec-ch08-response`), for why converters run at high pressure.
Claims I lean on from the parallel sections, to check at the merge: Section 5.1 states that
−ΔG/T at constant T and p is the total entropy change; Section 4.2 gives (∂S/∂T)_p = C_p/T and
ΔS = −R ln(p2/p1) for an isothermal ideal gas.

## Unsure

- "A pressure of the deep ocean" for 1000 bar and "medical oxygen cylinder" at 150 bar are chosen
  conditions with descriptive labels, not registry facts.
- The running text does not point to exercises: `\ref` to an exercise or problem label printed
  "LABEL:..." in the HTML edition (exercises carry only `\hypertarget`s there), and a typed
  "P5.n" would be wrong until the chapter is numbered. The diamond paragraph therefore says "a few
  hundred bar" without naming the problem that computes it.
- The diamond problem takes the uncertainty of ΔfH° as ±0.05 kJ/mol from rounding (the bulletin
  prints "± 0.0"), following flag N4.
- The 1000 bar ocean exercise uses the 298.15 K density and compressibility; real deep water is
  colder. The exercise does not claim otherwise.

## Length

2,658 words by `tools/prose_stats.py` (running prose and boxes; displays and inline math
excluded) against the target of 3,200 (4 pages × 800; lower edge 2,560). In the print build the
section runs from about 40% down page 54 to about 60% down page 57, about 3.2 printed pages.

Why below the target: the section carries 12 display equations (the two slopes, the ideal-gas and
condensed-phase results, the diamond pressure, the Gibbs–Helmholtz equation in three forms, the
derivation and the constant-ΔC_p result), which take page space but no words, and the outline's
scope is covered. I added what the scope still invited (the two slopes reconciled in
S_m = S_m° − R ln(p/p°), −ΔG/T as the total entropy, the pressure that offsets one kelvin, the
reaction-volume generalization, Gibbs–Helmholtz read in reverse) and stopped there rather than
pad. Exercises (6) and problems (2) are not counted.

## Style checks run (spec/voice_textbook.md §6 and the checkers' list)

prose_stats: median sentence 22 words, 1 short paragraph opener (the "Answer" step of the
example), 0.4 colons per 1,000 words, no short pairs. "hence" 1, "accordingly" 2, "Note that" 1,
no "notice", "very" or "really"; no sentence over 40 words, no paragraph over six sentences; the
section ends on its own consequence (when a table at 298.15 K suffices), not a summary; numbers of
10,000 or more carry commas (15,000 bar). One forward pointer outside Chapter 5 (Section 8.2).

## Build results

- Print: veraPDF PDF/UA-2 PASS (`book_print.pdf`, final build after all edits).
- HTML: axe-core 4.14, 11 pages (Ch5, Ch5.S3, Ch5.Sx1–2, Chx1, Chx2, Chx1.Sx1–4, idx), 44 runs
  (320 px and 1000 px, details closed and open): 0 violations, no horizontal overflow at 320 px.
  Two earlier runs found overflow at 320 px in the derivation, Eq. ghcp, the example's first
  step and one solution; all were re-set as stacked lines or split inline math.
