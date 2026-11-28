# OS's judgment of 12 Chapter 10 fluency flags (2026-11-24)

Sample drawn by the orchestrator from `fluency_flags.md` (114 flags): 9 should-fix and 3 suggestions, every pattern
(A–G) and every section. Shown to OS one at a time in chat, German text first, then the proposal.

| Flag | Where | Severity, pattern | OS |
| --- | --- | --- | --- |
| F4 | 10.1, opening paragraph | should-fix, B | proposed is better |
| F5 | 10.1, introduction | should-fix, A | ok |
| F10 | 10.1, molecular units | should-fix, G | ok |
| F11 | 10.1, converting rate constants | should-fix, C | ok |
| F18 | 10.1, NO + O₂ runs | should-fix, E | ok |
| F35 | 10.2, meaning of k | should-fix, B | flag right, proposal replaced: OS's rewrite, with the orchestrator's "umgesetzte Anteil" and "genauer gesagt" (below) |
| F68 | 10.3, technetium generator | should-fix, C | ok |
| F76 | 10.4, opening paragraph | suggestion, A | proposed is better |
| F81 | 10.4, worked example, Vorgehen | should-fix, E | proposed is better |
| F84 | 10.4, rate constants and K | should-fix, D | proposed is better |
| F98 | 10.5, chain reactions | suggestion, F | rejected: "now is better" (the proposal's "die" could be read as the subject) |
| F2 | opener, list of tools | suggestion, D | proposed is better |

Result: 11 of 12 flags real; 10 of 12 proposals taken as written, 1 rewritten, 1 rejected.

F35 as OS approved it (replaces the sentence in `src/ch10_02.tex`, macros kept):

> Über ein Intervall $\Delta t$, das kurz gegenüber $1/k$ ist, liegt der umgesetzte Anteil von A nahe bei
> $k\Delta t$; genauer gesagt ist er $1-\mathrm{e}^{-k\Delta t}$. $k$ ist also nahezu der pro Zeiteinheit
> verlorene Anteil.

Lesson for the checker: both proposals that OS did not take as written created an ambiguous relative pronoun
("von A, der reagiert"; "eine Kette …, die Cl und ClO … tragen"). A rewrite must not leave a pronoun that can point to
two nouns or be read as subject and object.
