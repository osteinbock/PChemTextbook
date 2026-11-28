"""Packet-builder briefs for Part V from the Part IV 23-24 brief: python -X utf8 -I mkpk5.py"""
R = r"."
S = r"<scratchpad>"
t = open(S + r"\pk2324.txt", encoding="utf-8").read()
ALL = {
    "25.1": ("The Boltzmann distribution", "sec-ch25-boltzmann", "bol-"),
    "25.2": ("The molecular partition function", "sec-ch25-partition", "par-"),
    "25.3": ("Translation and rotation", "sec-ch25-transrot", "trr-"),
    "25.4": ("Mean energy and heat capacity", "sec-ch25-energy", "ene-"),
    "26.1": ("The canonical ensemble", "sec-ch26-canonical", "can-"),
    "26.2": ("Statistical entropy", "sec-ch26-entropy", "ent-"),
    "26.3": ("Equilibrium constants from partition functions", "sec-ch26-equilibrium", "equ-"),
    "27.1": ("Rate constants from partition functions", "sec-ch27-rates", "rat-"),
    "27.2": ("Entropy of activation and isotope effects", "sec-ch27-activation", "act-"),
}
GROUPS = {"25": ["25.1", "25.2", "25.3", "25.4"], "26-27": ["26.1", "26.2", "26.3", "27.1", "27.2"]}


def rows(secs):
    out = []
    for s in secs:
        title, lab, pre = ALL[s]
        ch, ss = s.split(".")
        out.append(f"  {s} {title}: {lab}, {pre}, s{ch}{ss}-, folder ROOT\\work\\ch{ch}\\{ch}-0{ss}, sandbox ROOT\\sandboxes\\s{ch}{ss}")
    return "\n".join(out)


for g, secs in GROUPS.items():
    other = [s for s in ALL if s not in secs]
    head = ("You build section packets for an open physical chemistry textbook written by supervised AI agents. Folder "
            ". (ROOT). Write %d packets for %s (Part V Statistical "
            "mechanics, the last part of the book), one per section, to ROOT\\work\\chNN\\NN-SS\\packet.md (create the folders). "
            "Use the Write tool. Another agent builds the %s packets at the same time.\n\n") % (
        len(secs),
        'Chapter 25 "Partition functions"' if g == "25" else 'Chapter 26 "Thermodynamics from molecular properties" and Chapter 27 "Transition-state theory"',
        "Chapter 26–27" if g == "25" else "Chapter 25")
    body = t[t.index("Read first, in full:"):]
    body = body.replace("ROOT\\outline\\part4_spectroscopy.md in full (draft 0.2, approved by the editor-in-chief on 2026-11-15: the header with \"what earlier chapters already teach\", the Chapter 23 and 24 rows, the decisions; decision 3 is settled as recommended: EPR stays as a short last subsection of 24.3)",
                        "ROOT\\outline\\part5_statmech.md in full (draft 0.2, approved by the editor-in-chief on 2026-11-15 with the decisions at its end: no Lagrange multipliers (25.1 derives the Boltzmann distribution from the ratio of populations); the kinetic salt effect is dropped; ortho- and para-hydrogen kept; the symbols of decision 8 approved)")
    body = body.replace("ROOT\\outline\\part4_sections.md (the approved section structure", "ROOT\\outline\\part5_sections.md (the approved section structure")
    body = body.replace("ROOT\\work\\book_map.md (Chapters 0–20 as written, regenerated 2026-11-15: use it for heading 12, what the book already teaches by label and which worked examples, molecules and data sets are taken; open the sections in ROOT\\book\\src where you need detail, especially 10.1, 11.1, 13.2, 13.3, 17.3, 18.3, 18.4, 19.3, 20.2, and the Chapter 10 kinetics of first-order and parallel reactions)",
                        "ROOT\\work\\book_map.md (Chapters 0–20 as written: use it for heading 12, what the book already teaches by label and which worked examples, molecules and data sets are taken) and, for Part IV, the merged sources ROOT\\book\\src\\ch21_*.tex to ch24_*.tex (grep their \\section, \\subsection, \\term, \\label and \\keyidea lines; read 22.1, 22.2, 22.4, 22.5 and 24.1 where Part V overlaps: populations, rotational populations, spin statistics, normal modes, the two-level excess); open the sections in ROOT\\book\\src where you need detail, especially 1.2, 2.3, 2.4, 4.1, 4.2, 4.4, 5.3, 7.2, 8.1, 8.2, 11.1, 13.2, 13.3, 15.1–15.3, 16.3, 18.3, 18.4 and 19.1")
    body = body.replace("ROOT\\work\\ch19\\19-03\\packet.md (copy its structure", "ROOT\\work\\ch24\\24-01\\packet.md (copy its structure")
    a = body.index("- Labels and keys")
    b = body.index("- Sandboxes are short books")
    labels = ("- Labels and keys (section label, free-part prefix for eq-/fig-/tab- and Practice/Challenge labels, \\val prefix, work folder, sandbox):\n"
              + rows(secs) + "\n  Other Part V labels (for cross-references): " + ", ".join(ALL[s][1] for s in other) + ".\n"
              "  Files: src\\chNN_SS.tex, src\\chNN_SS_practice.tex, src\\chNN_SS_solutions.tex, compute\\chNN\\chNN_SS.py, compute\\out\\chNN_SS.tex, figures\\chNN_SS_*.\n")
    body = body[:a] + labels + body[b:]
    a = body.index("- Sandboxes are short books")
    b = body.index("- Registry:")
    body = body[:a] + ("- Sandboxes are short books (ROOT\\work\\short_sandbox_2026-11-14.md) with front matter and Part V only; references into Chapters 0–24 print the right numbers without links; the writer reads Chapters 0–24 in ROOT\\book\\src. Values of earlier chapters do not load in a short book: a section that prints an earlier chapter's value computes it in its own script from the registry with the same rounding and asserts that it matches (24 editor, 2026-11-15). Other Part V sections are heading-only placeholders while they are written in parallel; cite them by their labels (25.1 owns the Boltzmann distribution and β; 25.2 owns q and its limits; 25.4 owns mean energies and heat capacities; 26.1 owns Q; 26.3 owns K from partition functions: later sections cite them).\n") + body[b:]
    a = body.index("- Registry:")
    b = body.index("- Notation:")
    body = body[:a] + ("- Registry: being filled now by a registry agent: ROOT\\work\\ch25\\registry_values.md (all of Part V); its numbers check will be ROOT\\work\\ch25\\flags_registry.json. Point writers to them (every section reads both in full before finalizing any number); earlier registries: ROOT\\work\\ch21, ch23, ch19. Do not copy registry values into packets.\n") + body[b:]
    a = body.index("- Notation:")
    b = body.index("- Part III conventions")
    body = body[:a] + ("- Notation: list the symbols each section needs from spec\\notation.md with every collision rule, and the outline's decision 8 symbols (Λ thermal wavelength; σ symmetry number, never in a section that also needs the cross-section; N_i populations and N_i/N fractions, no p_i; ε_i molecular levels and ⟨ε⟩; E_i system levels; K‡; Δ‡G° with c°; κ transmission coefficient; ΔE_0; β = 1/k_BT, with the spin label β written in words where both would meet); q and Q are partition functions and heat is written in words wherever q means a partition function; the reaction quotient is Q_r. Capital Greek letters used as quantum numbers or labels print upright (OS, 2026-11-15); a symbol defined inside one Challenge is fine.\n") + body[b:]
    body = body.replace("- Part III conventions to keep:", "- Conventions to keep (Parts III–IV):")
    a = body.index("- Figures:")
    b = body.index("- Interactives:")
    body = body[:a] + ("- Figures: computed by the script wherever data or a formula exist (populations against energy or J, partition functions against T, heat capacities against T compared with stored data, ortho/para ratios, Sackur–Tetrode against tabulated entropies, K against T, isotope effects against T); schematics in TikZ only where needed (flag them for human review); no downloads, no AI images; photographs only with an existing PD/CC0/CC BY image recorded in images.json (none planned).\n") + body[b:]
    body = body.replace("Keep each packet about the length of the 19.3 packet.", "Keep each packet about the length of the 24.1 packet.")
    out = head + body
    assert "23.1" not in out and "part4_sections" not in out, g
    open(R + r"\work\prompts\part5_packets_%s_2026-11-15.md" % g, "w", encoding="utf-8", newline="\n").write(out)
    print(g, len(out))
