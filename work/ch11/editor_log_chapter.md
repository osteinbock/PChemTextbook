# Chapter 11 editor log: the chapter reader's flags

Chapter editor, 2026-11-14. Flags: `work/ch11/flags_chapter.json` (14 flags, 0 errors). Working copy:
`sandboxes/c11` (Chapter 11 files only). Decisions C1–C6 follow the orchestrator's instructions for
this round; the notation batch (`work/ch11/notation_proposals_ch11.md`) and its collisions are left
to the part editor.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | "Many students" is forbidden (style_guide.md §9) | 11.1 misconception: "Some students picture the activated complex …" |
| C2 | accept | 11.2 and 11.3 boxes opened alike | 11.3 misconception: "A common reading of the color changes is that the reaction runs forward and backward in turn, …"; the three boxes now open with "Some students", "It is tempting to think", "A common reading" |
| C3 | accept | 11.1 called JPL "the evaluation" beside 10.4's IUPAC evaluation and compared it with a single-study fit | 11.1 names the JPL evaluation at first use, gives 10.4's IUPAC E_a/R = 1690 K (14.1 kJ/mol), the 5% difference, and one clause on why it keeps to one source; the comparison with the Berg fit (14.3 kJ/mol, 3.1e-3) is removed; "The data evaluation" → "The JPL evaluation". Script: keys s111-EoR-iupac, s111-Ea-iupac, s111-eval-pct from `arrhenius_iupac`; s111-oh104-* removed |
| C4 | accept | Section 0.2 does not teach the limits of a fraction; 10.5's Math note does | 11.2 Math note cites Section~\ref{sec-ch10-mechanisms} |
| C5 | accept | no registry history entry for FKN | 11.3: "was worked out for the cerium-catalyzed reaction and" removed; the label "FKN mechanism" stays, no authors named |
| C6 | accept | stub was one sentence, no number, promised cell clocks the chapter does not treat, prerequisites incomplete | Opener rewritten: Why it matters (64 words; sucrose half-life 400 years against 9.2 h at pH 1, the stirred BZ period 69 s, all through \val; no cells); Before you start (about 59 words) by \ref: 1.2, 2.1, 4.1, 5.1, 8.1, 8.3, 10.1–10.5 |
| C7 | accept | the cold-air item used 220 K for the air that 10.4 puts at 230 K, and its factor differed unexplained | P item at 230 K ("In the upper troposphere"); the solution adds 10.4's factor for k (5.3, IUPAC E/R) against the fraction's 5.8 (JPL E/R) and why they differ. Script: s111-p2-T = 230, new s111-p2-ratio-iupac |
| C8 | accept (11.1 part) | Chapter 10 uses "encounter" for one gas-phase collision; Chapter 10 is not this editor's to change | 11.1: "Such a meeting in a liquid, with its many collisions, is an encounter." The wording in 10.4 line 21 and 10.5 line 21 is left for the part editor |
| C9 | accept | "steady state" of a model's fixed point and the steady-state approximation were not separated | 11.3, at first use: "… changes at all; unlike the steady-state approximation of Section 10.5, nothing is neglected here." |
| C10 | accept | the box restated 10.4 and 10.3 without citing them | 11.2 misconception: (Section~\ref{sec-ch10-arrhenius}) after the pass sentence, (Section~\ref{sec-ch10-sequence}) after the relaxation clause |
| C11 | accept | the RT ln 10 rule appears in 11.1 and 11.2 without a link | 11.2: "(as for the energetic fraction of Section~\ref{sec-ch11-collisions})" |
| C12 | accept (cite, not unnumber) | the packet says later sections may cite both equations, so the numbers stay | Challenge chl-ch11-cls-halfrt now cites Eq. eq-ch11-cls-coll in (a) and eq-ch11-cls-steric in (b) |
| C13 | accept | the ratio came from k_R2/k_R5, not from the printed 77 mmol/L and 1 µmol/L | Script computes bromate / printed [Br−]crit: 8 × 10^4 (was 7 × 10^4) |
| C14 | accept | "chain" meant 10.5's chain reactions earlier in the same section | 11.3: "for the shortest time scale of the sequence A → B → C" |

**Build fix-up (not a flag):** the first HTML build showed Ch11.S3 5 px too wide at 320 px, caused by
the Euler-step display Eq. 11.14, whose two-digit number the merge brought in. Its
[Y]<sub>n+1</sub> line is now split after [Y]<sub>n</sub>, as the [X] line already was. After the
rebuild the HTML has no axe violations and no overflow.

**Counts:** 14 accepted (C8 and C12 in the form described), 0 rejected, 0 deferred.

**For the part editor (not decided here):** the notation batch and its proposed §8 collisions
(*σ*, *θ*, *b*, *P*/P, *E*/E, *A*/A, *k*<sub>1</sub>…); "encounter" for a single gas-phase collision in
10.4 line 21 and 10.5 line 21 (flag C8, Chapter 10's text).
