# Check: number-heavy sentences (English 2.1)

- Role: checker, science and numbers combined (`agents/checker_science.md`, `agents/checker_numbers.md`); flags only, no edits
- Model: claude-opus-5-5
- Date: 2026-11-24
- Read: `CLAUDE.md`, `agents/checker_science.md`, `agents/checker_numbers.md`, `work/v21/numbers_brief.md`,
  `work/v21/changelog/numbers.md`, `git diff -- book/src`, the values behind every `\val` key in the diff
  (`book/compute/out/*.tex`), and the paragraphs around each hunk plus the section's practice items and solutions
- Scope: the current diff. The orchestrator reverted the three Common misconception box edits (ch08_02:175,
  ch08_03:486, ch04_02:435), so they are not checked here. The diff now covers 12 files, not 11: ch03_02, ch04_02 (two
  hunks: 158 and 248), ch05_02, ch08_03 (Ksp only), ch09_02, ch09_03, ch10_04, ch12_02, ch19_04, ch20_04, ch24_02,
  ch24_03.

## What was verified

- **Every claim follows from the values.** O₂/H₂O: 1.229 − 0.0100 − 0.4141 = 0.805 V. The pH term is 414.1 of the
  424 mV drop (98%), so "almost all of the drop comes from the pH term" holds. Fe: −0.44 − 0.1775 = −0.62 V. Drive:
  1.42 V, 2F × 1.4225 V = 274 kJ. Ksp: 65.72 − 298.15 × 0.03380 = 55.64 kJ mol⁻¹, giving Ksp = 1.8 × 10⁻¹⁰. Viscosity:
  1.017 × 1.115 = 1.134. "Nearly all of the rise" holds, since the viscosity term carries 87% of ln 1.13. γ±: −2 ×
  0.025693 × ln 0.889 = +6.0 mV. E_a: 1258 R = 10.5 and 1656 R = 13.8 kJ mol⁻¹. b = 2.129/0.461 = 4.6. k_c = 2.221 ×
  32 Hz = 71 ≈ 70 s⁻¹. B = 6.295 × 10⁻²⁴ / 1.857 × 10⁻²³ = 339 mT. δ = 1.114/7.19 = 0.155 and μ = 0.949 D (13% low).
  ΔS_fus = 6007/273.15 = 21.99 and ΔS_vap = 40650/373.12 = 108.9. N₂: 35.24 is 3.6% below 36.56. ΔU = 1.23 L bar = 123 J.
  Methane: 2660.4 − 3462.6 = −802.2 kJ.
- **No hand-typed numbers.** Every digit in the added lines is inside a `\val`, a `\ref`, a chemical formula, a
  stoichiometric 2 or a power of 10 already in the source. Every key exists in `compute/out`. No value is attached to the
  wrong quantity, unit or condition.
- **Back-references.** Every dropped key was searched for in `book/src`. Practice items and solutions that use dropped
  keys (s93-co-tpo2, s93-slope298, s122-se-eta30, s122-se-T30, s243-h/muB/gmuB, s242-pi-sqrt2, s42-p-std) state their own
  inputs, and none refers back to the removed text. ch09_03_practice:22 still finds E(Fe²⁺/Fe) = −0.62 V in the
  section. Example ex-ch04-ent-ice still finds ΔfusH "above", and its melting temperature is given in the example
  itself. pK_sp is used nowhere else. Every `\ref` and `\label` is intact, and braces, `$…$` and `\SI{}{}` are balanced
  in every hunk.
- **Changelog line spans.** Every removed `\val` falls within its row's v2.0 line span (checked against
  `git diff v2.0`).

## Flags

### N1
- Where: `book/src/ch05_02.tex:263–265`
- Severity: should-fix
- Current text: `When \SI{\val{s52-du-n}}{\mole} of nitrogen expands at constant temperature from \SI{\val{s52-du-Vi}}{\litre} to \SI{\val{s52-du-Vf}}{\litre}, the last line gives $\Delta U=\SI{\val{s52-du-J}}{\joule}$.`
- Problem: the edit dropped the one input that is specific to nitrogen, its van der Waals `a`. The sentence no longer
  states `a` or says where to find it. A reader gets n, V_i and V_f but cannot reproduce 123 J. The section first gives
  `a` 30 lines later (line 293, in a quick check). The brief keeps "the inputs a reader needs to picture the case".
- Fix (no new number): `…to \SI{\val{s52-du-Vf}}{\litre}, the last line, with the $a$ of Table~\ref{tab-ch01-vdw-critical}, gives $\Delta U=\SI{\val{s52-du-J}}{\joule}$.` (The next paragraph already cites that table for the same `a`.)

### N2
- Where: `book/src/ch12_02.tex:342–343`
- Severity: suggestion
- Current text: `The ratio of the temperatures contributes a factor of \val{s122-se-Tr}`
- Problem: the sentence before gives the temperatures only in °C (25 and 30). Without the removed 303.15/298.15, a
  student who divides 30 by 25 gets 1.2, not 1.017.
- Fix: `The ratio of the absolute temperatures contributes a factor of \val{s122-se-Tr}`

### N3
- Where: `book/src/ch09_03.tex:225–226`
- Severity: suggestion
- Current text: `$Q=1/a_\mathrm{Fe^{2+}}$, and the Nernst equation gives $E(\mathrm{Fe^{2+}/Fe})=\SI{\val{s93-co-Fe}}{\volt}$.`
- Problem: E°(Fe²⁺/Fe) = −0.44 V (s93-co-Efe) no longer appears or is pointed to. The oxygen sentence just above names
  its E°, so the iron sentence is the odd one out. This wording is the editor-in-chief's approved model, so it is his
  call.
- Fix (no new number): `$Q=1/a_\mathrm{Fe^{2+}}$, and the Nernst equation with $E^\circ$ from Table~\ref{tab-ch09-nrn-series} gives …` (the table lists Fe²⁺/Fe).

### N4
- Where: `book/src/ch09_02.tex:283–284`
- Severity: suggestion
- Current text: `and the activity coefficient adds the term $-(2RT/F)\ln\gamma_\pm$ to $E$, which raises $E$ by \SI{\val{s92-act-shift}}{\milli\volt}`
- Problem: "which" attaches to the nearest noun, $E$, so the sentence reads as "E, which raises E".
- Fix: `…adds the term $-(2RT/F)\ln\gamma_\pm$ to $E$, a term that raises $E$ by \SI{\val{s92-act-shift}}{\milli\volt}…`

### N5
- Where: `book/src/ch04_02.tex:158–159`
- Severity: suggestion
- Current text: `For nitrogen heated from \SI{\val{s42-n2-Ti}}{\kelvin} to \SI{\val{s42-n2-Tf}}{\kelvin}, the polynomial of Eq.~\ref{eq-ch02-cap-poly}…`
- Problem: the editor is right that the pressure value does not enter, because the polynomial is an ideal-gas C_p. But
  "at 1 bar" was the only sign in this sentence that the heating is at constant pressure, which is the condition under
  which C_p applies.
- Fix (optional): `For nitrogen heated at constant pressure from …`

## The four kept sentences

All four are kept correctly under the rule:
- **ch11_03:279** (first Euler step): working the step number by number is the teaching point, and the table continues it.
- **ch00_01:302** (RT with kelvins canceling): the unit cancellation is the lesson.
- **ch25_01:37** (dice): the counts are the lesson, and they are small integers.
- **ch07_02:380** (oxygen solubility): it has no arithmetic. Two values and their comparison make the claim, and the
  kelvin values are required next to °C by `spec/formatting.md` §7.

## The editor's two questions for the editor-in-chief

**(a) ch05_02: ΔU = 123 J, without "(because 1 L bar = 100 J)".**
- Reporting 123 J alone is right under the rule. The energy in joules is the message, and OS rejected converting
  intermediates into the unit of the result.
- The conversion is not lost to the reader: Chapter 0 states it (ch00_02:400), and the worked example on the same page
  (ch05_02:406) tells the reader to "convert with 1 L bar = 100 J".
- The real gap here is `a`, not the conversion (N1).

**(b) ch07_02:380: both 7.56 mg/L and "33% less".**
- Keep both. The two concentrations make the case concrete, and "33% less" is the comparison that makes the point
  (fish in a warm pond).
- No arithmetic is shown, so the rule has nothing to remove.
- Replacing the percentage with "a third less" would type a computed result by hand in words. Dropping it would make
  the reader do the division to see the message.

## Verdict

The edit is sound. Every number is a `\val` that matches its quantity, every new claim follows from the computed
values, and no back-reference or label is broken. One should-fix remains: ch05_02 now reports ΔU without saying where
nitrogen's `a` comes from, which a table reference fixes. The other four flags are optional wording.

## Triage (orchestrator, 2026-11-24)

N1 applied as proposed. N2 applied ("absolute temperatures"). N4 applied ("a term that raises"). N5 applied ("heated at
constant pressure"). N3 not applied: the wording of the 9.3 passage is the one OS approved.
