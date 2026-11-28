"""Five checker briefs for a Part V section: python -X utf8 -I chk5.py 22.1 [role]"""
import json
import sys

R = r"."
sec = sys.argv[1]
roles = sys.argv[2:] or ["science", "numbers", "style", "pedagogy", "build"]
ch, ss = (int(x) for x in sec.split("."))
plan = json.load(open(R + r"\work\ch%d\chapter_plan.json" % ch, encoding="utf-8"))
title = [s["title"] for s in plan["sections"] if int(s["ss"]) == ss][0]
reg = 25
sb = "s%d%d" % (ch, ss)
common = (f'You are the {{role}} checker of Section {sec} "{title}" of an open, accessible undergraduate physical chemistry '
          f'textbook written by supervised AI agents (Part V Statistical mechanics, Chapter {ch} "{plan["title"]}"). First read '
          f'work\\prompts\\checker_common_v4.md and follow it exactly; '
          f'it is part of this brief; then ROOT\\work\\prompts\\writer_part5_2026-11-15.md (what the Part V writers were told; '
          f'its audit and ownership rules apply to you too). Role: {{role}}. Section {sec}, chapter {ch} (NN = {ch}, SS = {ss:02d}). '
          f'SB = ROOT\\sandboxes\\{sb} (a short book of Part V; references to Chapters 0–24 print plain numbers from '
          f'src\\short_refs.tex; the other Part V sections are placeholders written in parallel; their packets and drafts are in '
          f'ROOT\\work\\chNN\\NN-0S). WORK = ROOT\\work\\ch{ch}\\{ch}-{ss:02d}. The writer note (WORK\\draft\\writer_note.md) gives '
          f'the storyline, the paragraph first sentences and the share before the main result. Registry notes '
          f'ROOT\\work\\ch{reg}\\registry_values.md and check ROOT\\work\\ch{reg}\\flags_registry.json. The book map '
          f'ROOT\\work\\book_map.md lists what Chapters 0–20 teach; Chapters 21–24 are merged in ROOT\\book\\src too (read the sections themselves there). '
          f'End-of-chapter sets are Practice items and Challenges (files _practice.tex); every solution ends with an "Answer:" line. '
          f'Use only uniquely named files in your scratch folder (it may be shared with other agents). ')
extra = {
    "science": "Check every physical statement, derivation and approximation, every historical statement against the registry's history entries, the selection rules and sign conventions, and the figures against their captions and long descriptions. Check that what the section cites from Chapters 0–24 is what those sections say, and that the derivations of Part V are right in their limits (high and low temperature, classical limit).",
    "numbers": "Check that every printed number comes from the registry or the section's script (rerun the script on a copy in a uniquely named scratch folder, never inside the sandbox), that printed results follow from printed inputs, that values shared with Chapters 0–24 print the same way (a short book cannot load earlier values, so the script must compute and assert them), that computed spectra or line lists say they are computed, and how the writer handled each registry-check finding. Check each \"Answer:\" line against its solution.",
    "style": "Common misconception boxes open with \"Some students\" or another opener, never \"Many students\". spec\\style_guide.md §3 (main clause kept together) is low priority: flag only long insertions between subject and verb or verb and object. Titles: CLAUDE.md rule 4 as revised on 2026-11-15 (standard names of the field are fine). Forward pointers: very sparingly. Proportion: flag a box or figure that has grown beyond its one job.",
    "pedagogy": "Check that every step a weak student needs is shown, that the reader knows by the end of the first printed page where the section is going (storyline rule, spec\\voice_textbook.md §6 item 10), that the section builds on Chapters 0–24 by citation without teaching them again, and that the Practice items train the section's ideas inside chemical questions and do not ask for what the text prints. Judge length and proportion against the scope.",
    "build": (f"The writer's final builds should be newer than every section source; if so, check them without rebuilding (a short-book "
              f"print build takes about a minute, HTML a few minutes; never pipe a build script into Select-Object -First). Run the "
              f"headless axe audit yourself (copy ROOT\\tools\\axe\\axe.min.js into SB\\html, run node ROOT\\tools\\axe\\headless_axe.mjs "
              f"http://localhost:8770/sandboxes/{sb}/html/index.html ROOT\\tools\\axe\\audit_all.js <your scratch>\\axe_{sb}_build.json, "
              f"remove axe.min.js); no page may be wider than 320 px. Run ROOT\\tools\\column_gaps.py and ROOT\\tools\\si_comma_check.py. "
              f"Look at every figure in print and SVG with its long description and data table; check character tables and other "
              f"tables for header rows. Never end a turn while a background command is still running."),
}
for r in roles:
    print("=== " + r)
    print(common.replace("{role}", r) + extra[r])
