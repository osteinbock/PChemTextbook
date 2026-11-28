# Checker brief, common block (sprint, version 4, 2026-11-13: version 3 with Practice and Challenges)

**Storyline and the book so far (editor-in-chief, 2026-11-14; spec\voice_textbook.md §6 item 10).** Read ROOT\work\book_map.md: flag material that re-teaches what an earlier chapter already teaches, or reuses an earlier section's worked example. Pedagogy: flag a section whose reader does not know by the end of the first printed page where it is going (the storyline is at the top of the writer note). Style: spec\style_guide.md §3 (main clause kept together) is low priority; flag only long insertions that split subject from verb or verb from object, never long sentences as such.

**Practice and challenges (editor-in-chief, 2026-11-12; spec\formatting.md §10).** The end-of-chapter items are Practice items (\practiceitem{prc-chNN-...}{...}, labels P3.4) and Challenges (\challengeitem{chl-chNN-...}{...}, labels C3.2), in src\chNN_SS_practice.tex; they replace Exercises and Problems (E/P, \exercise, \problem, exr- labels, _exercises.tex). Where a packet still uses the old names, the new names win.

**Forward pointers, very sparingly (editor-in-chief, 2026-11-12; spec\voice_textbook.md §6 item 4).** Style and pedagogy checkers: flag every forward pointer beyond the first in a section as should-fix, and flag as an error any pointer that the target section does not deliver (judge from the target's text if it is real in ROOT\book, else from its packet). Other roles flag a broken pointer they happen to see.

The orchestrator's prompt names your role (science, numbers, style, pedagogy or build), the section,
its sandbox SB, its work folder WORK and its chapter. ROOT = ..

Read in full, in this order: ROOT\CLAUDE.md, ROOT\spec\voice_textbook.md, ROOT\spec\style_guide.md,
ROOT\spec\formatting.md, ROOT\spec\notation.md, ROOT\spec\figures_and_accessibility.md, the packet
WORK\packet.md, ROOT\agents\README.md, your role file ROOT\agents\checker_<role>.md and
ROOT\agents\flag_schema.json (the build checker also reads ROOT\tools\axe\HOW_TO_AUDIT.md). Never read
pilot\, ledger\, paper\, process_diary.md, other sections' work folders or flags, or other sandboxes.
Run Python as python -I (python -X utf8 -I ROOT\tools\prose_stats.py for prose statistics), scripts
written with the Write tool to your scratchpad (Bash heredocs and python -c lose backslashes). US English.

The draft is in SB: src\chNN_SS.tex, _practice.tex, _solutions.tex, compute\chNN\chNN_SS.py (values in
compute\out\chNN_SS.tex), figures\chNN_SS_*, and the writer's note WORK\draft\writer_note.md (which lists
registry values the writer added). The rendered print edition is SB\book_print.pdf (it may be mid-rebuild
while the build checker works: read the sources and figure files then). Earlier chapters are merged in
ROOT\book\src and their printed values in ROOT\book\compute\out; sections of the same chapter written in
parallel are placeholders in SB.

Role notes:
- science: judge the physics, derivations, limiting cases, signs, figures against captions, and any
  history next to an image against its source; flag claims the book cannot back.
- numbers: rerun the compute script; verify the writer's registry additions against their sources; the
  older registry entries were verified by the chapter's registry check (ROOT\work\chNN\flags_registry.json):
  check how the script handles its findings; check that values shared with earlier chapters print as
  those chapters print them; that printed results follow from printed inputs; that the script uses the
  shared sig() from compute\registry.py; no hand-typed numbers.
- style: prose_stats and spec\voice_textbook.md §6; titles passed a title check
  (ROOT\work\title_check_ch03-09.md): flag a subsection heading only if it matches a commercial heading
  (Atkins, Engel & Reid, McQuarrie & Simon, Levine) that file did not consider, and say how sure you are.
- pedagogy: math scaffolding (the outline's Math note topic for the section), steps a student cannot
  skip, coverage by the practice items and challenges, misconceptions; judge length against the scope, not for its own sake.
- build: build in PowerShell from SB (.\build_figures.ps1, .\build_print.ps1 with veraPDF PDF/UA-2,
  .\build_html.ps1; wait for each); audit with ROOT\tools\axe\audit_all.js (background; read
  window.__axeResult) at http://localhost:8770/sandboxes/<SB name>/html/index.html, FILTER
  /^(Ch<n>\.S<s>|Ch<n>|Ch<n>\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/, in your own browser tab (tabs_create;
  pass its tabId to every call; close only your tab; never stop a server you did not start); copy
  tools\axe\axe.min.js into the html folder first and remove it afterward; look at every rendered figure
  (PDF and SVG; matplotlib mathtext \circ shows as a plus-minus glyph).

Never edit the section's files (build outputs are fine). Five checkers work at once, blind to each
other. Write your flags as JSON to WORK\flags\<role>.json. End with a report under 120 words: flag
counts by severity, what you could not check (the build checker adds its veraPDF line and axe result).
