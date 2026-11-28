# Fixes, Chapter 4 (translator, after checks/ch04/lang_flags.md)

Translator Chapter 4 (Claude Opus 5.5, `claude-opus-5-5`, high effort), 2026-11-22.

## Applied

- **Error L1:** word value `s42-tr-n` = „sechs" in `strings/ch04_02.py`.
- **Should-fix L2 to L24:** all applied as proposed. For L9 the water subscript is now `\mathrm{H_2O}` (OS item 33,
  provisional): C_H2O, T_H2O, ΔS_H2O in the 4.2 quench solution. L12: the equation `eq-ch04-car-firstlaw` now ends
  with a period, followed by „Sie ist die aufgenommene Wärme abzüglich der abgegebenen“. L16: the displayed equation
  ends with a period, and „Megajoule ab.“ is removed.
- **Suggestions L25 to L57:** all applied.
  - L25: W_max instead of W_gleich in the caption and in the figure's axis label (OS item 34). The English W_even is the
    value of W at the even split, which is the maximum of W (it is not the maximum work), so max is the right subscript.
  - L57: „Zyklen (Kreisprozessen)“ once in 4.3 (OS item 35).
  - Derivation title in 4.2 changed to „Entropieänderung bei Erwärmung und Expansion“, as the checker proposed under
    Titles.
- **OS items, provisional choices:**
  - „(Nernstsches Wärmetheorem)“ moved from the S = 0 statement to the weaker form, the ΔS → 0 statement in 4.4
    (checker's For-OS item 4). Historically, Nernst's theorem is this weaker form.
  - „Jahresarbeitszahl“ named once in the heat-pump box: „(diese Jahresarbeitszahl lag bei einzelnen Geräten zwischen
    … und …)“.
- **Book-wide v1.2 rules:**
  - „kürzt … heraus“ in the 4.3 derivation is now „fallen … heraus“. Elsewhere the chapter already says „kürzt sich
    weg“.
  - Unit–number collisions were checked with `tools/collisions_de.py` after the build (see the next section).

## Rejected

None.

## Figures

The four string modules are done: `strings/ch04_01.py` to `ch04_04.py`. `run_de.py` passes for all four, and I
looked at all seven previews. For `ch04_03_flows`, the node „Maschine“ did not fit its circle, so it now breaks over
two lines („Ma-/schine“, node widened to `align=center`). Three alt texts are 153 to 155 characters long; the runner
gives a warning only.

## Build

- The last build was run with `-Draft` because there is no English aux snapshot yet. The 24 cross-chapter references
  print `??`; a build without `-Draft` is needed once the snapshot exists.
- English fallbacks: 0. German pass: 0 problems. veraPDF UA-2: PASS.
- `collisions_de.py`: one real hit, „auf Weg A 7,20 kJ“, fixed to „auf Weg A insgesamt …“. Two candidates are left,
  and both have a full stop between the unit and the next number („… verletzt. Je 1,00 kJ“, „… mol−1. Zu −198,11“).
