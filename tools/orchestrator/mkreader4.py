"""Chapter-reader briefs for Part IV: python -X utf8 -I mkreader4.py -> work/prompts/part4_checks/chNN_reader.md"""
import json

R = r"."
SPECIAL = {
    21: ("the character tables of C2v, C3v and the other groups printed the same way (rows, order, signs, header style) "
         "in every section; one notation for χ, Γ, D, n(Γ_i), R, h, E and the operations (21.1–21.3 writer notes hold "
         "notation proposals); matrices typeset one way; who owns what (21.3 owns the general parity rule; 23.1 owns the "
         "Laporte rule and vibronic coupling, so Chapter 21 may point to them only by name, sparingly); orders and class "
         "sizes; projection operators and SALCs taught once; water's and ammonia's vibrational wavenumbers (21.3) as "
         "Chapter 22 prints them"),
    22: ("22.1 owns absorption, Beer–Lambert, transition dipoles and line widths (the lifetime-width convention after "
         "Eq. 22.5; compare 24.3's NMR width and 23.3's use of 22.1's Doppler width); HCl, CO, HBr, HF constants (B̃, "
         "ν̃_e, x_e, r_0, D_0) printed the same way across 22.2, 22.3, 22.4 and against Chapters 15 and 19 (HCl's "
         "zero-point energy 17.7 kJ/mol in 22.3 against 17.89 in Table 15.3; hcN_A 11.963 as in Chapters 19–20; CO's "
         "r_0 113.10 pm in 22.2); one isotope markup for H³⁵Cl, ¹²C¹⁶O, D₂O across the chapter (22.4 editor: MathML reads "
         "H³⁵Cl as 'H to the 35'; flag it for a book-level decision if the chapter cannot be made consistent); the "
         "misconception openers (22.2 and 22.4 both 'Some students'); which section teaches the gross and specific "
         "selection rules, parity of the vibrational levels, the nuclear-spin statistics (22.2 and 22.4) and the normal "
         "modes (22.5 against 21.3); Practice items repeated across sections (C22.1 in 22.1 now uses anthracene: compare "
         "23.1 and 23.2)"),
    23: ("anthracene used in 23.1, 23.2 and 22.1 (overlap or repetition); 23.1 owns the Laporte rule and vibronic "
         "coupling (21.3 must not teach them again); whether 23.2 names Kasha's rule and 23.3 stays consistent with it "
         "(the retinal twist complete within about 200 fs); ruby's d–d bands in 23.1 as 23.3 cites them; Einstein-like "
         "rate statements in 22.1 (equal rates per molecule for absorption and stimulated emission) as 23.3's laser "
         "argument uses them; k_BT printed 0.02568 eV in 23.3 against 0.0257 eV elsewhere (the text must say why); "
         "mercury 253.65 nm as 18.4 prints it; β-carotene 451.0 nm as 15.1 and 20.2 print it; quantum yields and "
         "lifetimes printed the same way in 23.2 and 23.3; the 23.3 misconception box break (check in the source only)"),
    24: ("γ_p (2.6752×10⁸ rad s⁻¹ T⁻¹ and γ/2π 42.577 MHz T⁻¹ in 24.1) printed the same way in 24.2 and 24.3; μ_B "
         "9.274 in Part IV against 9.27 in 17.3 (flag for an editor-in-chief decision, do not change 17.3); the g_e sign "
         "sentence and precession, both owned by 24.1; spin–spin coupling, shielding and chemical shift taught once; "
         "the NMR line width and T_2 in 24.3 against 22.1's lifetime-width convention; Figure 24.1's +y′ direction "
         "(confirmed correct, keep); the 'g-value' index entry; the liver-fat ¹H shifts in 24.3 (registry entry "
         "materials.liver_fat_1H_spectrum; say whether the printed values match the entry)"),
}
for ch in (21, 22, 23, 24):
    plan = json.load(open(R + r"\work\ch%d\chapter_plan.json" % ch, encoding="utf-8"))
    secs = plan["sections"]
    n = len(secs)
    titles = ", ".join('%d.%d "%s"' % (ch, int(s["ss"]), s["title"]) for s in secs)
    reg = 21 if ch in (21, 22) else 23
    last = "1,2,3,4,5"[: 2 * n - 1]
    txt = f'''You are the chapter reader of Chapter {ch} "{plan["title"]}" of an open, accessible undergraduate physical chemistry textbook written by supervised AI agents (Part IV Spectroscopy; Sections {titles}). ROOT = ..

Read in full, in this order: ROOT\\CLAUDE.md, ROOT\\spec\\voice_textbook.md, ROOT\\spec\\style_guide.md, ROOT\\spec\\formatting.md, ROOT\\spec\\notation.md, ROOT\\spec\\figures_and_accessibility.md, ROOT\\agents\\README.md, your role file ROOT\\agents\\chapter_reader.md and ROOT\\agents\\flag_schema.json; the Chapter {ch} rows of ROOT\\outline\\part4_spectroscopy.md and ROOT\\outline\\part4_sections.md; ROOT\\work\\prompts\\writer_part4_2026-11-15.md (what the Part IV writers were told, including which section owns which topic); the packets ROOT\\work\\ch{ch}\\{ch}-0{{{last}}}\\packet.md; ROOT\\work\\ch{reg}\\registry_values.md and ROOT\\work\\ch{reg}\\flags_registry.json; ROOT\\work\\book_map.md (what Chapters 0–20 teach). Then read the merged chapter in ROOT\\book: src\\ch{ch}_opener.tex, then src\\ch{ch}_01.tex to ch{ch}_0{n}.tex, each with its _practice.tex and _solutions.tex, and the values the text prints (compute\\out\\ch{ch}_0N.tex). Also read the places in Chapters 0–20 that Chapter {ch} relies on (merged in ROOT\\book\\src; grep for "sec-ch", "eq-ch", "fig-ch" and "Section "), and the other Part IV chapters (21–24, all merged in ROOT\\book\\src) where Chapter {ch} cites them or overlaps with them. Never read pilot\\, ledger\\, paper\\, process_diary.md, the sections' flag files or the sandboxes; read the editor logs only for deferred notation questions (below). Run Python as python -I. Use only uniquely named files in your scratch folder (it may be shared with other agents).

The {n} sections were written in parallel, then checked by five checkers and edited one by one. Look especially for: the same quantity printed with different values or rounding across sections, across Part IV chapters or against Chapters 0–20 (interim rules: constants in the text at four figures; ionization energies at 0.001 eV; four-digit numbers ungrouped; k_BT 0.0257 eV or 25.7 meV unless a section says why it needs more); a concept taught twice or used before it is taught; symbols that differ or collide (spec\\notation.md, including its known collisions); a citation that says something its target does not; duplicated Math notes; Common misconception openers (never "Many students", varied within the chapter); the storyline across the chapter (agents\\chapter_reader.md, Sameness); forward pointers (very sparingly) and whether they are delivered; cross-references that point to the wrong place; Practice items and Challenges repeated across sections or with earlier chapters; every solution ending in an "Answer:" line. For this chapter in particular: {SPECIAL[ch]}.

The chapter opener src\\ch{ch}_opener.tex is the orchestrator's stub: flag what the chapter editor should rewrite (Why it matters with a number through \\val if one fits; Before you start naming prerequisites by \\ref; the Sections list). Collect every notation proposal the writers and editors made in one batch for the part editor (spec\\notation.md §9 format), from the text, from ROOT\\work\\ch{ch}\\{ch}-0N\\draft\\writer_note.md and from ROOT\\work\\ch{ch}\\{ch}-0N\\editor_log.md (only their deferred notation questions). List schematics that need human review, and interactive candidates, in your report. Book-level layout issues already on the orchestrator's list (Greek ν drawn as v in figure fonts, table header tagging, commas in math, wide figures, example titles at a column foot, opener lists set justified) need no flags. Read the sources, not the PDF.

Flag in the format of flag_schema.json (checker "chapter", section "{ch}"), quoting both locations for every inconsistency, to ROOT\\work\\ch{ch}\\flags_chapter.json; put the notation batch in ROOT\\work\\ch{ch}\\notation_proposals_ch{ch}.md. Never edit any other file. End with a report under 250 words: flag counts by severity, the three most important problems, interactive candidates, what you could not check.
'''
    open(R + r"\work\prompts\part4_checks\ch%d_reader.md" % ch, "w", encoding="utf-8", newline="\n").write(txt)
    print(ch, n, len(txt))
