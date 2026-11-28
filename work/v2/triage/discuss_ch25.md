# Discuss items, Chapter 25

### OS [004] — Section 25.1 (Lagrange multipliers in Part V)

You now want Lagrange multipliers in the book but worry that they take lecture time. This reverses outline decision 3
of 2026-11-15 ("no Lagrange multipliers anywhere in Part V"). How should they come in?

What v1 has: Section 25.1 counts configurations with Eq. 25.1, reduces ln W with Stirling's approximation to
−N Σ (N_i/N) ln(N_i/N) (ch25_01.tex:164–178), and then finds the Boltzmann distribution without maximizing anything:
Derivation 25.1 takes the ratio of two populations from the surroundings' count, and the 1/T enters through
dS = dq/T (lines 211–300). Section 26.1 reuses that reservoir argument for the canonical ensemble. Challenge C25.2
(chl-ch25-bol-three) already maximizes ln W for three levels by eliminating N_0 and N_1 with the two conditions.

1. **An optional Derivation box after the Stirling form of ln W (recommended).** Title along the lines of "The most
   probable configuration by Lagrange multipliers". The box explains the method in its own steps (a constrained
   maximum; why the gradient of the function is a combination of the gradients of the constraints; one multiplier per
   condition), applies it to ln W with Σ N_i = N and Σ N_i ε_i = E, obtains N_i ∝ exp(−βε_i), and identifies β with
   1/k_BT by comparison with Derivation 25.1 (the two routes then confirm each other). Derivation boxes may be skipped
   on a first reading (formatting §5), so a lecturer who shares your concern skips it, and the reservoir route,
   which 26.1 needs, stays the main line. C25.2 gains a part (b′): "repeat with multipliers". Cost: about +0.7 page
   (box 0.5, lead-in and the challenge part 0.2); lecture time 15–20 minutes if presented, none if skipped. Needs: a
   multiplier symbol in notation.md §7 (α for the population condition is free in Part V; α is the expansion
   coefficient only in Part I), and an update of outline decision 3.
2. **Multipliers as the main route.** Replace "Populations from a ratio" with the maximization; keep the reservoir
   argument only to identify β (and for 26.1). This is the conventional textbook order, but every student meets the
   method, and the section's "Where the 1/T comes from" must be rewritten around it. Cost: about +0.4 page net, plus a
   half page in Chapter 0 for constrained extrema (the method needs more than the four sentences a Math note allows,
   formatting §5a); lecture time 30–40 minutes, not skippable.
3. **A challenge only.** Rewrite C25.2 so that its statement teaches the method in a few sentences and asks for the
   three-level maximum with multipliers, then for the general ladder; one sentence in 25.1 points to it. Cost: about
   +0.2 page; no lecture time (30–45 minutes of homework). Students who skip the challenge never see multipliers.

Recommendation: option 1. It brings in the standard route at the place where ln W has just been reduced, keeps the
shorter physical derivation that Chapter 26 builds on, and leaves the lecture-time decision to each instructor.
