"""Writer launch prompts for Part V: python -X utf8 -I wr5.py 25.1 -> prints the prompt"""
import json
import sys

R = r"."
sec = sys.argv[1]
ch, ss = (int(x) for x in sec.split("."))
plan = json.load(open(R + r"\work\ch%d\chapter_plan.json" % ch, encoding="utf-8"))
title = [s["title"] for s in plan["sections"] if int(s["ss"]) == ss][0]
NOTES = {
    "25.1": "Section notes: no Lagrange multipliers; open with the two distinguishable dice (packet), then the population-ratio derivation; Boltzmann's grave photograph with the note that 'log' on the stone is ln; registry check N1: the history entry on the tombstone claims more than its source supports, so print only what the check confirms.",
    "25.2": "Section notes: Cl and I fine-structure levels from NIST ASD (registry); q_V as the named sum of Section 13.2, not taught again.",
    "25.3": "Section notes: the liquid-hydrogen sphere photograph in the In practice on ortho/para hydrogen; the ortho/para data of Woolley, Scott and Brickwedde 1948 (registry); one Θ_R convention as the packet says; σ (symmetry number), I (moment of inertia) and v (speed) collisions as the packet resolves them.",
    "25.4": "Section notes: registry check N7: the WebBook low-pressure Cp of hydrogen are computed values that match the book's own model, so they are not measured points: label them 'tabulated (computed)' and do not present the comparison as theory against experiment; never digitize a figure.",
    "26.1": "Section notes: the second virial coefficient of argon: no open Lennard-Jones set fitted to B(T) exists; fit the two parameters to Section 1.3's argon B(T) data in your script and label them as fitted here; Section 1.3 does not teach the Lennard-Jones potential (a Chapter 0 challenge and a 15.3 item use it), so define it in one sentence.",
    "26.2": "Section notes: registry check N3: CO's residual entropy prints as 4.6 J K⁻¹ mol⁻¹ (two figures), with its source named; calorimetric entropies of CO, H2O, N2, HCl have no open source: Figure 26.2's comparison uses the packet's fallback, labeled honestly.",
    "26.3": "Section notes: registry check N4: a measured K for H2 + D2 ⇌ 2HD is open after all (UCRL-52391, Table 5, OSTI): add it with its full source to your sandbox registry if you print it; the In practice is isotope paleothermometry (packet); I2 dissociation against JANAF (registry; mind the reference-state jumps in iodine's formation columns).",
    "27.1": "Section notes: registry check N2: 'independently of Eyring' (Evans and Polanyi 1935) claims more than the source supports: print only what the check confirms; no measured activated-complex geometry exists in the registry: use the packet's fallback (Psi4 is installed, ROOT\\work\\psi4_setup_2026-11-14.md, if the packet calls for a computed one); the counted steric factor may miss Table 11.1 by more than ten-fold: show it honestly.",
    "27.2": "Section notes: registry check N6: E_a = Δ‡H + 2RT for a bimolecular gas reaction does not change with a pressure standard state (the registry notes said otherwise): state the condition correctly and let the script check the 2RT; the deuterated drug is the entry only (no In practice on it); quote no half-life ratio from the two drug labels.",
}
p = (f'You are the writer of Section {sec} "{title}" of an open, accessible undergraduate physical chemistry textbook written by supervised AI agents '
     f'(Part V Statistical mechanics, Chapter {ch} "{plan["title"]}"). ROOT = .. First read '
     f'ROOT\\work\\prompts\\writer_common_v4.md and follow it exactly, then ROOT\\work\\prompts\\writer_part5_2026-11-15.md (where they differ, the second wins); '
     f'both are part of this brief.\n\nYour packet: ROOT\\work\\ch{ch}\\{ch}-{ss:02d}\\packet.md. Your sandbox: ROOT\\sandboxes\\s{ch}{ss} (short book of Part V). '
     f'Your section file there (src\\ch{ch}_{ss:02d}.tex) is a heading-only placeholder: replace it, and put its \\keyidea in first. Write only in the sandbox and in '
     f'ROOT\\work\\ch{ch}\\{ch}-{ss:02d}\\draft\\writer_note.md. Registry: ROOT\\work\\ch25\\registry_values.md and the check ROOT\\work\\ch25\\flags_registry.json '
     f'(read both in full). Axe: http://localhost:8770/sandboxes/s{ch}{ss}/html/index.html with the headless audit. {NOTES[sec]} '
     f'Use only uniquely named files in your scratch folder. Never end a turn while a background command is still running.')
print(p)
