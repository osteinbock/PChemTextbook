# Feedback for the GPT review of version 1 (2026-11-16)

Review: `Claude Handoff.md` (223 findings: 14 error, 149 should-fix, 60 suggestion) of the 630-page V1 release.
Probe by Claude (orchestrator), three error claims checked against the sources; no corrections made yet.

| ID | Claim | Verdict |
| --- | --- | --- |
| PC-006 | §25.4 writes the equilibrium hydrogen partition function as q_para + 3q_ortho although §25.3 already includes the spin weight 3 in q_ortho | **Confirmed, a real error.** ch25_03.tex line 392 defines q_ortho with the weight; ch25_04.tex line 453 multiplies by 3 again. The script and Fig. 25.10 are right; only the printed formula is wrong. A cross-section inconsistency of exactly the kind our chapter stage exists to catch. |
| PC-034 | §0.2 misconception box: "Multiplying the slope by 2.303 gives k" returns −k because the slope was defined as −k/ln 10 | **Confirmed in substance, severity too high.** The box also speaks of the line "falling by" so many decades per day (a magnitude), so a student is unlikely to get the sign wrong; a two-word fix ("the magnitude of the slope"). Should-fix, not error. |
| PC-184 | Eq. 21.3 omits complex conjugation; the direct-product note treats a multidimensional character as a multiplier | **Mathematically right, but it overrides a deliberate scope decision.** The packets restrict Chapter 21 to groups with real characters (the 21.2 editor rejected the same point for that reason). The minimal fix is one scope sentence ("every group in this chapter has real characters"), plus the trace-of-product sentence for the Math note; not conjugation machinery and dual representations. Should-fix. |

## What was useful

- Stable IDs, section and object locators, short quotes, source file paths and a proposed correction for every finding; a machine-readable log. This maps directly onto our chapter-editor briefs.
- Independent recomputation (V02–V04) before opening the manuscript, and honest statements of what was not checked.
- It found real cross-section errors that our section-level chain missed (PC-006), which is the strongest evidence for the value of an outside read.
- The "material to preserve" list is useful for the editors and for the paper.

## What to change for the next round

1. **Calibrate severity.** Reserve `error` for a wrong result or rule a student would carry into a calculation. A sign that the surrounding text already fixes, or a scope limit, is `should-fix` at most. Two of the three probed "errors" were overrated.
2. **Read the scope decisions before flagging their absence.** The outlines (`outline/part*.md`), the section packets (`work/chNN/NN-SS/packet.md`) and the editor logs record deliberate choices (real characters only in Chapter 21; no Lagrange multipliers in Part V; tabulated values labeled as computed). Flag a choice only if it produces a wrong statement inside its stated scope.
3. **Prefer the smallest correction.** Our rule 3: fix real errors minimally, no defensive additions. Several proposals add advanced material (dual representations, MRI phase encoding in full) where one clause would do; offer the one-clause version first.
4. **Prioritize.** 223 findings is more than one revision round can absorb well. Please mark the top 30 by student impact, and group recurring patterns (e.g. rounding chains, precision) as one finding with a list of locations.
5. **Locators that survive a rebuild.** Page numbers change with every build; keep section, object label (eq-, fig-, prc- labels) and the quote, as you did.
6. **Not yet covered:** HTML edition. Our own audit of the V1 HTML: 241 pages, axe 0 violations in 964 runs; 3 pages wider than 320 px (Section 26.3 and two back-matter pages). A screen-reader sample would add what neither of us has checked.
