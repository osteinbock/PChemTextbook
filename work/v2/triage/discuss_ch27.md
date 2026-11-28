# Discuss items, Chapter 27

### OS [006] — Section 27.1 (transition-state theory through explicit kinetics, R ⇌ TS‡ → P)
### PC-007 — Section 27.1, Eq. 27.2, Fig. 27.1, Derivation 27.1 (decided together with OS [006])

You prefer to introduce transition-state theory through the explicit kinetic scheme R ⇌ TS‡ → P. The GPT review
(PC-007) separately objects that v1 counts the motion over the pass as a bound, very low-frequency vibration that
"swings across the top about ν‡ times per second" although it has no restoring force (ch27_01.tex:101–137,
184–198), and prefers the free-translation (flux) argument that v1 already has as Challenge C27.1. How should 27.1
derive k = κ(k_BT/h)K‡?

What does not change under any option: K‡ (Eq. 27.1), Eq. 27.3, the quasi-equilibrium assumption, the two-atom test
against collision theory, the steric-factor count, Table 27.1, the Eyring derivation, and every number.

1. **The scheme as two elementary steps, with the flux argument (recommended).** Write the reaction as
   A + B ⇌ AB‡ (quasi-equilibrium, K‡ times the factor of the motion over the pass) followed by AB‡ → P, a first-order
   step whose rate constant is the rate at which complexes leave a short stretch δ at the top moving forward. One
   sentence says how this differs from the pre-equilibrium of Section 10.5 (the complex is not an intermediate in a
   well, and only forward-moving complexes are counted). The free-translation factor (2πmk_BT)^½δ/h times the forward
   speed (k_BT/2πm)^½/δ gives k_BT/h, with δ and m canceling, which is C27.1 moved into the text. This fixes PC-007
   at the root. Ripple: the Math note on the loose oscillator and Eq. 27.2 go (or shrink to an aside); the
   misconception box speaks of δ and m canceling instead of ν‡; Fig. 27.1's "motion over the pass" arrow and the open
   queue item on its position; P27.4 (prc-ch27-rat-loose) and C27.1 become the oscillator route as a challenge. Cost:
   about +0.3 page; lecture time about as now (15 minutes), and it reuses the pre-equilibrium students met in
   Chapter 10.
2. **Keep the oscillator derivation, framed by the scheme.** Add one paragraph that names the steps R ⇌ TS‡ → P in the
   language of Section 10.5 and apply PC-007's minimal fix: call the loose vibration a counting device and drop "swings
   across the top … each swing carries it over". Cost: about +0.1 page; lecture time unchanged. Least change, but the
   step that PC-007 questions stays the core of the derivation.
3. **The scheme with both crossing arguments in the text.** As option 1, but keep the oscillator route beside the flux
   route. Cost: about +0.5 page; 5–10 more minutes of lecture. It derives the same factor twice, which the voice rules
   advise against (say a thing once).

Recommendation: option 1. It implements your kinetic framing and the reviewer's strongest point in one rewrite of a
single subsection and its derivation, at little page cost.
