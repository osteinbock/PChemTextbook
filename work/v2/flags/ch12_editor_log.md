# Editor log: Chapter 12, version 2 (lead as fix editor)

Lead, Opus 5.5 (claude-opus-5-5), high effort, 2026-11-21. Sandbox `sandboxes/v2c12`. Flags read:
`ch12_science.json` (0), `ch12_numbers.json` (4), `ch12_style.json` (10), `ch12_build.json` (see below).

| flag | decision | reason | what changed |
| --- | --- | --- | --- |
| numbers N1 (error) | accept | Under D24 the shown division 4.0e-4/8.42e9 gave 4.8, not the printed 4.7. The shown steps now carry one guard digit, so they reproduce the full-precision result | s122-p7-RT 5 s.f. (2520.5), s122-p7-kd-m3 and s122-p7-kd 4 s.f. (8.423) |
| numbers N2 | accept | 1/(7.4e6) gives 0.14; with k_d[A] at three figures, as k_d itself, 1/7.43e6 = 0.13 follows | s122-kd-kA 3 s.f. (7.43e6) |
| numbers N3 | accept | "Together" invites multiplying the three printed factors (3.52); two figures (3.5) agree with both routes and with the 2-figure measured ratio beside it | s121-he-fprod 2 s.f. |
| numbers N4 | reject | The text says "about" and "approximately"; 0.57 s × 3.2 gives 1.8 s, and printing D_cyt with three figures would carry more precision than the factor 3.2 justifies | none |
| style S1 | accept | The two Your-turn intermediates are not printed anywhere | letter and changelog: five printed results, two unprinted intermediates |
| style S2 | accept | D23 applies to the PC-124 rewording | "at $t=0$, a thin layer" |
| style S3 | accept | "solution" had two meanings in one sentence | "holds the liquid" |
| style S4 | reject the prompt change, accept the letter fix | The triage limited PC-061 to the Method and P12.10(b); P12.11(a)'s solution states t = x²/2D. The letter misstated it | letter PC-061 |
| style S5 | accept | Removes the insertion between subject and verb and names what the boundaries do | Method of Example 12.2 |
| style S6 | reject | The new Method says what is computed; the example title and prompt are v1 wording that no item asks to change | none |
| style S7 | accept | Clearer antecedent, shorter sentence | C12.1(c) solution |
| style S8 | accept | Fewer nested commas | prc-ch12-flx-concept answer |
| style S9 | accept | Two sentences of a short box opened alike | "In a large animal, most cells must …" |
| style S10 | accept | Counts and serial commas in the letter; double quotes in the changelog | letter, changelog |

## Counts

- Science: no flags.
- Numbers: 3 accepted, 1 rejected, 0 deferred.
- Style: 8 accepted (S4 as a letter fix only), 2 rejected (S6; S4's prompt change), 0 deferred.
- Build: see the section below.

## Build checker

0 flags. Print and HTML rebuilt from the final sources: 54 pages (v1 54), veraPDF PDF/UA-2 PASS, no undefined
references, no overfull boxes, column gaps 0; axe 0 violations (29 pages); 320 px reflow FAIL 0, 4 OVERHANG as in v1;
Eq. 12.12 first line 175 px. Notes, no action here: the P12.10–P12.18 labels touch their text in print (also in v1;
the v2infra label-width macro, pass 4, fixes it); PC-658's float split is a layout-review item.

## Final gate

PASS: print without undefined references, PDF/UA-2 PASS, axe 0, reflow FAIL 0 on the changed pages, compare.py 0
UNTRACED (42 differences). Scripts rerun after the numbers fixes; compute output current.
