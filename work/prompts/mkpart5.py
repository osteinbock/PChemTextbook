"""Chapter plans and opener stubs for Part V (outline/part5_statmech.md draft 0.2, approved 2026-11-15)."""
import json
import os

R = r"."
P = {
    25: ("Partition functions", [("The Boltzmann distribution", "boltzmann"),
                                 ("The molecular partition function", "partition"),
                                 ("Translation and rotation", "transrot"),
                                 ("Mean energy and heat capacity", "energy")]),
    26: ("Thermodynamics from molecular properties", [("The canonical ensemble", "canonical"),
                                                      ("Statistical entropy", "entropy"),
                                                      ("Equilibrium constants from partition functions", "equilibrium")]),
    27: ("Transition-state theory", [("Rate constants from partition functions", "rates"),
                                     ("Entropy of activation and isotope effects", "activation")]),
}
for ch, (title, secs) in P.items():
    os.makedirs(R + r"\work\ch%d" % ch, exist_ok=True)
    plan = {"chapter": ch, "title": title,
            "sections": [{"ss": "%02d" % (i + 1), "title": t, "label": "sec-ch%d-%s" % (ch, lab)} for i, (t, lab) in enumerate(secs)]}
    s = json.dumps(plan, ensure_ascii=False, indent=1)
    s = s.replace('{\n   "ss"', '{"ss"').replace('",\n   "title"', '", "title"').replace('",\n   "label"', '", "label"').replace('"\n  }', '"}')
    open(R + r"\work\ch%d\chapter_plan.json" % ch, "w", encoding="utf-8", newline="\n").write(s + "\n")
    stub = ("%% Chapter %d opener (orchestrator stub from outline/part5_statmech.md draft 0.2, 2026-11-15;\n"
            "%% the chapter editor rewrites both fields).\n"
            "\\chapteropener{%d}{%s}%%\n"
            "{Why it matters: to be written by the chapter editor.}%%\n"
            "{Before you start: to be written by the chapter editor.}\n") % (ch, ch, title)
    open(R + r"\book\src\ch%d_opener.tex" % ch, "w", encoding="utf-8", newline="\n").write(stub)
    print(ch, title, [x["label"] for x in plan["sections"]])
