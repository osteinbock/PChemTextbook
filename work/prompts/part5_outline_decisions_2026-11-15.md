# Part V outline: apply the editor-in-chief's decisions (2026-11-15)

ROOT = .. Edit only ROOT\outline\part5_statmech.md (draft 0.2)
and ROOT\outline\part5_sections.md. US English; never type a data number; keep each file's style and line endings.
Read both files in full first, and ROOT\CLAUDE.md.

Decisions (the editor-in-chief, with the rest delegated to the orchestrator, 2026-11-15):

1. **No Lagrange multipliers** (OS: "a difficult concept ... students tend not to know them and teaching them takes
   up too much time"). Section 25.1 derives the Boltzmann distribution without them, by the argument from the ratio
   of populations: a molecule moving from level j to level i while a large surroundings at temperature T gives up
   the energy difference; the count of the surroundings' microstates changes by the factor exp(-Δε/k_BT), from
   S = k_B ln W (Section 4.1) and dS = dq_rev/T (Section 4.1/4.2 as the book states it; check where), so
   N_i/N_j = (g_i/g_j) exp(-(ε_i-ε_j)/k_BT). Keep "why one configuration dominates when N is large" (W and Stirling,
   Section 7.2) as the reason populations are sharp; β = 1/k_BT then needs no separate identification step, so say
   how the promise of Section 4.1 ("the dependence is exactly 1/T") is kept by this route. Remove every mention of
   Lagrange multipliers (scope, math notes, storyline, owns, practice items that use the Lagrange result: give them
   a job from the ratio argument). Decision 3 in the outline becomes "decided".
2. **Ortho- and para-hydrogen**: keep as draft 0.2 has it (about a page in 25.3 and the heat-capacity figure in 25.4).
3. **Kinetic salt effect: dropped** from Section 27.2 (it is a Debye–Hückel application, the section is full, and
   it needs an ion–ion data set). Remove its subsection, practice items, cited Eq. 7.28, owned terms and its registry
   rows; use the half page for what 27.2 already holds (isotope effects, where TST fails).
4. **Titles**: the draft 0.2 titles are approved as listed.
5. **Symbols**: decision 8's proposals are approved as listed (scoped reuse, never two meanings in one section);
   capital Greek letters used as quantum numbers or term labels print upright (the TeX default), and local symbols
   defined inside a single Challenge are fine.
6. Decisions 2, 5, 6 and 9: as recommended in draft 0.2.

Rewrite the "Decisions for the editor-in-chief" section of part5_statmech.md as "Decisions (2026-11-15)" recording
each outcome in one line, and add to the 0.2 history paragraph: "Approved on 2026-11-15 with the decisions below."
End with a report under 120 words listing what you changed.
