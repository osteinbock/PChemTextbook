# Discuss items, Chapter 10

### OS [063] — 10.5, step labels in mechanism displays (ch10_05.tex:57–62, 189–195, 330–333; also ch23_03.tex:318–319)

The book sets step labels as text before each reaction, "(1, −1)  A + M ⇌ A* + M", in four displays of 10.5 and in
the Chapman mechanism of 23.3; the FKN table of 11.3 uses R-labels in a column. No rule file covers this. Should the
labels move behind the reactions?

1. **Labels after the reaction, as plain text in a second aligned column, keeping the plain numbers (recommended):**
   "A + M ⇌ A* + M   (1, −1)". This is where readers expect a tag, and the plain numbers match the prose ("step 1",
   "steps −1 and 2"), which an R-prefix would not. The NO mechanism already has a second column ("fast", "slow"); it
   becomes "(1, −1), fast". Apply to ch10_05.tex and ch23_03.tex and add one line to `spec/formatting.md` §6;
   check the 320 px reflow of the widest display (HBr, step 4).
2. **Labels after the reaction with an R-prefix, (R1), (R−1)**, as in 11.3. Matches the FKN table, but every
   "step n" in the prose and solutions of 10.5 would need rewording, a much larger edit.
3. **Keep v1.** Leading labels read like a numbered list and never collide with equation numbers; costs nothing.

### PC-070 — 10.1, 10.5, 27.1: brackets for molecule number densities

Gas-kinetics passages write [CH₄], [M], [N₂] in molecule cm⁻³ (ch10_01.tex:416–425, ch10_05.tex:343 and 409–413,
P10.6, P10.35, the setup of Eq. 27.1), while `spec/notation.md` §3 defines [B] as amount concentration. Section 10.1
(ch10_01.tex:132–143) introduces concentrations in molecule cm⁻³ explicitly and always states the unit, which is
also the usage of the evaluations the data come from.

1. **Keep the brackets and amend `spec/notation.md` (recommended):** "[B] is a concentration; in gas kinetics it may
   be a number concentration in molecule cm⁻³, and the unit is then always stated." One rule-file line and a
   CHANGELOG row; no text change, so no risk of new errors in the 14 Chapter 10 lines that give molecule cm⁻³ (10.1, 10.5 and their solutions) or in the setup of Eq. 27.1.
2. **Rewrite as number densities N_B/V (or C_B, the IUPAC symbol) in Chapters 10 and 27**, as the reviewer
   proposes, with matching per-molecule rate constants. Formally cleaner, but many edits across two chapters and
   their solutions, and it departs from the notation students meet in the kinetics literature.
