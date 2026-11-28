# Kapitel 8: Fixes after the language check (lang_flags.md)

Translator Chapter 8 (Claude Opus 5.5, claude-opus-5-5), 2026-11-22.

## Applied

- L1 (error), L2–L9 (should-fix): all applied as proposed.
- L10–L39 (suggestions): all applied as proposed. None rejected.
- "Cancel" rule (orchestrator, OS items 30–32, provisional): besides L4, every remaining „kürzen sich … heraus“ /
  „herauskürzt“ in Chapter 8 now reads „fallen … heraus“ / „herausfällt“ (ch08_04.tex, ch08_04_solutions.tex, two
  places). No „sich herausheben“ is left in the chapter.
- K_B kept; „scheinbare Gleichgewichtskonstante“ kept for K′.
- Titles of 8.3 („Gekoppelte Reaktionen“) and 8.4 („Gekoppelte Gleichgewichte“) kept: 8.3 defines coupling through an
  enzyme that joins an endergonic to an exergonic reaction, and 8.4 defines the term as reactions that share species
  and come to equilibrium together, so the text keeps the two apart.

## Rejected

None.

## Figures (strings/ch08_01.py … ch08_04.py)

Filled; `run_de.py ch08_0N --look` passes for all four. Word values: above → über, below → unter, two → zwei. Two
labels changed after looking at the previews: the 8.4 axis label is „Stoffmengenanteil, x(NH₃)“ (the longer
„Stoffmengenanteil des Ammoniaks, …“ was cut off at the top), and the 8.3 AgCl axis label is broken into two lines.
Three alt texts were shortened to stay under 150 characters.
