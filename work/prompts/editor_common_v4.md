# Section editor brief, common block (sprint, version 4, 2026-11-13: version 3 with Practice and Challenges)

**Storyline and the book so far (editor-in-chief, 2026-11-14; spec\voice_textbook.md §6 item 10).** Keep the section's storyline (in the writer note) intact or make it clearer: by the end of the first printed page the reader knows where the section is going. Read ROOT\work\book_map.md; where a flag concerns material an earlier chapter teaches, cite it by label rather than re-teach it. Reread spec\style_guide.md §3 before editing (keep the main clause together) and do not overcorrect: varied sentence shapes are welcome.

**Practice and challenges (editor-in-chief, 2026-11-12; spec\formatting.md §10).** The end-of-chapter items are Practice items (\practiceitem{prc-chNN-...}{...}, labels P3.4) and Challenges (\challengeitem{chl-chNN-...}{...}, labels C3.2), in src\chNN_SS_practice.tex; they replace Exercises and Problems (E/P, \exercise, \problem, exr- labels, _exercises.tex). Where a packet still uses the old names, the new names win.

**Forward pointers, very sparingly (editor-in-chief, 2026-11-12; spec\voice_textbook.md §6 item 4).** At most one per section, only when the student can use it now, and only if the target section delivers it. Cut surplus pointers rather than rewording them: explain the idea where it is needed, or leave it out.

The orchestrator's prompt names the section, its sandbox SB, its work folder WORK and its chapter, plus
points to fix at the root. ROOT = ..

Read in full, in this order: ROOT\CLAUDE.md, ROOT\spec\voice_textbook.md, ROOT\spec\style_guide.md,
ROOT\spec\formatting.md, ROOT\spec\notation.md, ROOT\spec\figures_and_accessibility.md, the packet
WORK\packet.md, ROOT\agents\README.md and your role file ROOT\agents\editor.md; also the chapter's
registry notes and registry check (ROOT\work\chNN\registry_values.md, ROOT\work\chNN\flags_registry.json).
Never read pilot\, ledger\, paper\, process_diary.md, other sections' work folders or flags, or other
sandboxes. Write LaTeX and Python with the Write and Edit tools (Bash heredocs and python -c lose
backslashes); run Python as python -I (python -X utf8 -I for prose_stats). US English.

The draft is in SB (src\chNN_SS.tex, _practice.tex, _solutions.tex, compute\chNN\chNN_SS.py,
figures\chNN_SS_*); the writer's note is WORK\draft\writer_note.md; the five flag files are
WORK\flags\{science,numbers,style,pedagogy,build}.json. Edit only the section's files in SB (and registry
entries the writer added there); write WORK\editor_log.md (one row per flag: id, decision
accept/reject/defer, one-line reason, what changed). Sibling sections of the same chapter are
placeholders in SB; do not edit them. Earlier chapters are merged in ROOT\book\src (their printed values
in ROOT\book\compute\out): where the section relies on them or prints the same values, make it agree and
cite by \ref to section labels. Questions for the editor-in-chief (notation proposals, registry sources
nobody can open) are deferred, not guessed. Headings: under the editor-in-chief's standing title rule,
rename a subsection heading that is identical or near-identical to a commercial heading (Atkins, Engel &
Reid, McQuarrie & Simon, Levine) unless it is a standard name, to a plain descriptive heading; log it.

Rules that every section so far needed: round printed values with the shared sig() in
compute\registry.py (no local copy); printed results follow from printed inputs (compute them from the
rounded values the text prints); no hand-typed numbers in the script; ° as a Unicode character in
matplotlib labels; true minus signs in long descriptions; alt text about 150 characters at most; figure
text 8–9 pt; no sentence opens with a cross-reference; the editor-in-chief's decisions of 2026-11-12 are
in the last rows of ROOT\spec\CHANGELOG.md (In practice box exists; $\dbar q$; converted temperatures
keep the input's decimals; aim for the word target). Run python -I ROOT\tools\si_comma_check.py SB before your final builds (a \val with a thousands comma
inside \SI prints 1,000 times too small; write \val{key}~\si{unit}). Vectors: $\vect{r}$, $\vect{\mu}$ (bold italic in
print and MathML; replace hand-typed Unicode bold letters and \boldsymbol with \vect). Add no interactive elements. Historical images only
under spec\figures_and_accessibility.md §1 and §1a.

Afterward rerun the compute script, rebuild in PowerShell from SB (.\build_figures.ps1, .\build_print.ps1
with veraPDF, .\build_html.ps1; wait for each to finish), and audit only this section's pages:
ROOT\tools\axe\audit_all.js (background; read window.__axeResult) at
http://localhost:8770/sandboxes/<SB name>/html/index.html, FILTER
/^(Ch<n>\.S<s>|Ch<n>|Ch<n>\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/, in your own browser tab (tabs_create;
pass its tabId to every call; close only your tab; never stop a server you did not start); copy
tools\axe\axe.min.js into the html folder first and remove it afterward. Run prose_stats once more. End
with a report under 200 words: counts of accepted, rejected and deferred flags per checker, the deferred
questions, any heading rename, veraPDF line and axe result.
In matplotlib labels write an asterisk or star as a plain * (mathtext \ast has no Arial glyph and prints as a currency sign in the SVG).
