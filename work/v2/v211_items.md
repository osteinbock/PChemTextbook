# Version 2.1.1: items approved by OS (running list)

Started 2026-11-25. The big run (English, German, Spanish point and comma) starts only on OS's go, after ChatGPT's
second review is merged in. Sources: ChatGPT's Spanish review
(`OpenPChem_Paper/OpenPChem_Spanish_v2_1_Review_for_Claude_2026-11-25.md`, items T, S, L, E) and OS's own read of
English 2.1 (diary, 2026-11-25T09:53).

## Approved

1. **Fig. 17.6, six panels** (OS, 10:16): 1s, 2p_z / 3p_z cut open (front quarter removed) / 3d_z2, 3d_xy / 4f_xyz,
   all on the common viewpoint (elevation 6° for 1s, 2p_z, 3p_z; azimuth −45° for all). Full column width as now;
   height 3.42 → 5.05 in. Test render and code: `work/v2/samples/fig17_6_test/` (orb3d_six_v3.png, orbext.py,
   six_tail_c.py). To do in `book/compute/ch17/ch17_02.py`: surfaces, sign labels, ray CSV rows, axis values, alt text,
   long description; caption of 17.6 (both kinds of node; the cut; axis reach for 3p and 4f); German and Spanish strings.
2. **Text at Fig. 17.6** (ch17_02.tex, the sentence "The surfaces themselves appear in Figure … none of these has a
   radial node …"), OS 10:19: list all six orbitals; the 3p_z surface is cut open to show the inner lobes inside its
   nodal sphere; in 4f_xyz (l = 3) the three angular nodes are the planes xy, yz, xz, which divide it into eight lobes
   of alternating sign.
3. **Eyring, Section 11.1**: Δ‡G belongs to an equilibrium constant from which one degree of freedom of the activated
   complex (the motion along the path) has been removed and turned into kBT/h; pointer to 27.1. Fixed together with S21
   (K‡/A_col dimensional error, ch27_01:334).
4. **Fig. 9.4 caption and alt text**: "pits" → short grooves along the grain boundaries (intergranular attack, not
   pitting).
5. **Equation line breaks** (OS's list of 23, pp. 53–507): each tried; kept only where it fits the column and the HTML
   reflows at 320 px. Same edits carried to German and Spanish.
6. **Brighter photos** in Figs. 7.6 and 7.9 (7.9 gently); credits say "brightened".
7. **Fig. 15.5**: λ/arrow features moved up slightly, aligned minimum to minimum.
8. **Dense passages**: p. 99 paragraph before "Integrating Eq. 5.30 …", p. 420 "Taking out the common factor …".

## Decided: no change

- German subtitle "anpassbar" stays (OS, 09:58).
- German "mal" vs. "multipliziert": both normal; no change.
- Front-matter "we" sentence on the instructors' page stays (OS, 10:16: reads either way; "we" = OS and the AI models).

## Decided 10:23 (OS)

- Spanish questions left to Claude ("no opinion on the Spanish"): R38 softened from a ban to "prefer the
  alternative" for asumir, aplicar, rango, tasa, en base a; cover text and the labels "Cubierta" / "Apéndices" kept
  as built; English labels inside the third-party photos 7.6 and 9.3 listed as a known issue, not relabeled.
- No native reviewer: the Spanish and German editions are released as machine translations checked by agents; the
  known-issues lists say so and promise no review.
- Tag `v2.1.1` on the corrected set; `v2.1` stays.
- Known-issues lists (en-2.1, de-2.1, es-2.1) go to OS as drafts before GitHub.

## Decided 10:26 (OS: "i trust you")

- No further ChatGPT review unless Claude asks for one.
- S-items: all fixed except S15 (correlation energies, left as is), at Claude's judgment.
- Fig. 4.3: the two "adiabatic" labels get their own key entries (English figure script; carries to all editions).

## Decided 10:30 (OS)

- Caption pass for German and Spanish: finding sentence unchanged; details as short full sentences; semicolons only
  between full clauses, never in parameter lists; no sentence over about 25 words; values, labels, alt text unchanged.
  English captions keep their form.
- Spanish, from a Perplexity read of 0.2/0.3 (OS): "defendibles" → "bien justificados"; "se desvía en una cantidad que
  puede estimarse" → "el error que introduce puede estimarse"; "semilogarítmica decimal" → "semilogarítmica de base 10";
  "tomarla por −k" → "confundirla con −k". Rejected: the impersonal recasting ("En fisicoquímica rara vez se obtienen…")
  and "constituye un resultado útil" for the Key idea, which would undo the book's voice.

## From the second Perplexity read (10:34), Claude's judgment (OS: "i trust you")

Every phrase Perplexity called conversational comes from the English voice; only literal renderings sound colloquial
in Spanish. Taken:
- **English (all editions):** 25.2 "its ground state is not a single state. Its ground state X…" mixes level and
  state → "its ground level is not a single state. The level X…" (and "consists of … states"). 16.1, the overloaded
  sentence "Its m_l = 0 state spreads evenly … pays no kinetic energy for it, and its sharp L_z = 0 …" split in two.
- **Spanish only, a targeted calque pass** (one Opus agent, grep-led, not a full read): literal renderings of English
  metaphors and idioms, e.g. "se une consigo misma de forma trivial" (→ cumple trivialmente la condición de
  periodicidad), "no paga energía cinética", "no tiene una fracción que merezca contarse" (→ su población es
  despreciable), "dónde debe empezar la temperatura" (→ dónde está el cero de la temperatura), "está … más arriba".
  Keep metaphors that are natural in Spanish ("curvarse cuesta energía cinética").
Not taken: "energía de punto cero" (both forms are standard; "del punto cero" is the common one), the impersonal
recasting, "a efectos prácticos" hedges, and the two physics claims it asked to check (both hold at the book's level:
ZPE needs a potential that localizes; the uncertainty argument needs a bounded coordinate).

## Pending

- Spanish T/L/E items, German `\en{}` reference hole, version line 2.1.1, tag v2.1.1 (v2.1 stays).
- Spanish: point edition built first; the comma edition last, only if usage allows (OS, 10:23).
- Interactives (about 15, web only): at the end, if at all, after the weekly reset.
