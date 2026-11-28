# English version 2.1: run plan (written 2026-11-23, to start after the weekly-quota reset)

Scope: `work/v2/v2.1_notes.md` ("Scope of English 2.1 as decided by OS"), items 1–5, plus the three English items
from OS's German reading (`translations/de/checks/os_comments_2026-11-23.md`, last section), marked below as
"proposed, OS to confirm". Source: tag `v2.0`. Page-neutral overall (649 pages); 13.2 and 17.3 net zero.

## Step 0 (orchestrator, before any lead)

- Confirm with OS the three proposed items (17.2 Δr, 17.2 math note, 17.3 "at every angle").
- Regression baseline from v2.0: `work/v2/regression/` compares against v1; build the same inventory for tag `v2.0`
  (`work/v21/regression/v2.0`) so 2.1 is traced against 2.0, not v1.
- Changelog per chapter in `work/v21/changelog/chNN.md`; questions in `work/v21/questions/chNN.md`.

## Leads (one per chapter, Opus 5.5 high, in parallel; brief `work/v21/lead.md`)

| Chapter | Items | Expected size |
| --- | --- | --- |
| 3 | Eq. 3.4: `\sum_{\mathrm{B\ (gas)}}` → `\sum_{\mathrm{B}(\mathrm{g})}`, with the sentence before saying the sum runs over the gases only | one line |
| 10 | 10.4 Key idea and chapter summary: "a straight line whose slope, −E_a/R, gives the activation energy" (not "measures the barrier"); C10.10 and its solution: `k=C(T/\mathrm{K})^n\exp(-D/T)`, n ln(T/K); "many laboratories" → "other sets of measurements" (text line 464, solutions line 111); weighted fit: "gives E_a/R = 1711 K" | four small edits, numbers unchanged |
| 13 | 13.2: Stefan–Boltzmann law (one equation, its origin as Planck's law integrated over all wavelengths, σ computed in the script from h, c, k_B (exact since 2019; σ is not in the registry), one application, e.g. the net power a person radiates, reusing the body-temperature example); room from the math note "Writing x = hν/(k_BT) …" (lines 103–110) rolled into one or two sentences. 13.4: cut the In practice box "Seeing with electron waves" (lines 260–269), keep one sentence after the Quick example (electrons of tens of kV have pm wavelengths, far below bond lengths, so electron microscopes can show single atoms; values `s134-em-*` stay in the script), fold one math note into the text: four boxes | about 0.3 page in, 0.3 out |
| 17 | 17.3: normal Zeeman effect after the Bohr magneton (2l+1 levels spaced by μ_B B, three lines under Δm_l = 0, ±1, one sentence that spin makes most real patterns anomalous); room from trimming the early term-symbol material, keeping the label 17.3 needs, with a forward reference to 18.4. Proposed, OS to confirm: 17.2 Quick example Δr for the finite shell (P(a₀)Δr ≈ …), 17.2 math note (line 330) rewritten plainly; 17.3 line 156 "at every angle" | about 0.5 page in, 0.5 out |
| 25 | 25.1 practice prc-ch25-bol-solvent (c): "two states" → "two levels" | one word |

Chapters 3, 10 and 25 are small enough for one lead with a single combined checker each; 13 and 17 get the full four
checkers (science, numbers, style, build), as in v2.

## After the leads

1. Merge each chapter after its checks; full print build (now with the fourth-pass rule) and HTML build; veraPDF,
   axe, reflow, regression with 0 untraced lines; page count (target 649 ± 1).
2. Reply-letter style changelog `work/v21/changes.md` (short), diary entries in `process_diary_v2.md`, ledger run v21.
3. Tag `v2.1` only after OS's ok; push only when he asks.
4. Translations: German takes the 2.1 changes together with OS's comment patterns and the fluency pass; Spanish
   translates from 2.1.

Estimated cost: about 10–15% of a weekly quota (leads and checkers about 8–12%, builds and orchestration the rest).
