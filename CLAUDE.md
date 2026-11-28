# Open Physical Chemistry Textbook: read this first

An open, accessible (WCAG 2.1 AA), English-only undergraduate physical chemistry
textbook of about 525 printed pages, written by supervised agents in a two-week sprint.
Structure: front matter with a constants page, Chapter 0 Foundations, thermodynamics (Ch. 1–9),
kinetics (10–12), quantum mechanics (13–20), spectroscopy (21–24), statistical mechanics
(25–27), data collections by substance, answers, image credits, index; the full worked
solutions are a companion PDF and collapsible in the HTML edition (details in
`spec/formatting.md` §1 and §10; OS, 2026-11-15).
Editor-in-chief: Oliver Steinbock.

## Rule files: read before writing, editing or checking anything

| File | Covers |
| --- | --- |
| `spec/voice_textbook.md` | The editor-in-chief's voice for the textbook: what to keep from his paper voice and what to shave. Read before drafting any section |
| `spec/style_guide.md` | Mechanics: sentences, terminology, US spelling and the table of British usages to avoid, words to avoid |
| `spec/formatting.md` | Book structure, chapter and section anatomy, box types, Math notes, equations, numbers and units, tables, cross-references, LaTeX commands |
| `spec/figures_and_accessibility.md` | Figure code, palette, labels, alt text, interactives, accessibility checks |
| `spec/notation.md` | Symbols and conventions for the whole book, and known symbol collisions |

These files are the specification. When a rule here conflicts with habit or with a general
writing guideline, the rule here wins. Changes to them need the editor-in-chief's approval;
record each change with its date and reason in `spec/CHANGELOG.md`.

## Hard rules

1. **Never type a number by hand.** Data values come from `registry/data.json`; worked
   examples, answers and figure data are computed by the section's script in `compute/`.
2. **Never invent a symbol.** Use `spec/notation.md`; propose additions there instead.
3. **Checkers flag; only editors edit.** Fix real errors minimally. Do not add defensive
   hedges or qualifications in response to vague worries.
4. **No copying from commercial texts**: not their wording, problems, figure designs or
   pedagogical feature names (for example Atkins's "Justification", "Brief illustration",
   "Checklist of concepts", "Checklist of equations", "Self-test", "What do you need to know
   already?", "The chemist's toolkit"). Use the names in `spec/formatting.md` §3–5a. Chapter and section titles in `outline/` are
   checked against the contents pages of Atkins, Engel & Reid, McQuarrie & Simon and Levine
   before approval; near-identical titles are renamed. Rename only borrowed wording: a whole
   commercial title copied or lightly reworded, or two of one book's titles joined. Standard
   names of the field belong to no one and stay, alone or combined, even when a commercial
   heading uses them (harmonic oscillator, hydrogenic atoms, Pauli principle, particle in a box,
   integrated rate laws, term symbols, Hückel theory). Prefer the plain standard title to a
   contrived one; short titles like the rest of the book (OS, 2026-11-15).
5. **Accessibility is part of "done".** A section is not finished until its alt text, long
   descriptions, figure data tables and static equivalents of interactives exist.
6. **Log everything** to `ledger/` (role, model ID, prompt version, spec version, tokens, time).
   Also append the story to `process_diary.md`: every decision, detour, win, loss and
   compromise, dated, as it happens. It is the source for the paper on the process; never
   rewrite past entries.
7. **No citations in the chapters.** Sources live in the registries; there is no chapter-end
   "Sources and further reading" (`spec/style_guide.md` §10).
8. **No AI-generated images; third-party images only under PD, CC0 or CC BY** (BY-SA case by
   case), each recorded in `registry/images.json` (`spec/figures_and_accessibility.md` §1a).
9. **US English only, in the book and in everything written for the editor-in-chief.** No
   British usage: not "perfect gas", "eqn", dm³, ⦵ (except one historical mention), colour, behaviour, vapour, litre, centre,
   analyse, modelling, maths, per cent, single quotes or day-first dates. Full table:
   `spec/style_guide.md` §7a. voice.md contains British spellings; do not copy them.

## Reference material

- **Agent roles and the pilot:** `agents/` holds one role file per agent (writer, five checkers,
  editor), the section-packet definition and the flag format; `pilot/pilot_plan.md` is the plan
  for the first agent-written section; `ledger/README.md` defines the run log. Every agent reads
  the rule files in full, never a summary.

- **Repository:** https://github.com/osteinbock/PChemTextbook, this folder is its
  working copy (moved here from `<earlier-project-folder>` on 2026-11-11). Commit after each
  step of a run; push only when the editor-in-chief asks. Never commit planted errors
  (`pilot/sealed/` is ignored), and commit a run's `work/` folder only after its editor step,
  because the seeded copies reveal the planted errors. Build outputs are not tracked.

- **The paper** is a deliverable equal to the book (OS, 2026-11-11). `paper/README.md` holds
  the working claim, the measures, the venue options and the open decisions. Anything the
  paper will report is logged as the work happens (diary, ledger, flags, reviews).

- **Content outlines:** `outline/` holds the section-by-section plan for each part (titles,
  page budgets, scope, math notes). Part I (`outline/part1_thermodynamics.md`) is draft 0.1,
  awaiting the editor-in-chief's review. Writers draft only sections listed there.

- **Book-level build test:** `design_samples/book_test/` (2026-11-11): the whole pipeline for
  two chapters, semester and part pages, contents, solutions and index; see
  `spec/formatting.md` header for what it taught us.
- **Design references:** `design_samples/sample3/`: `body.tex` (content) with `print.tex`
  (tagged LuaLaTeX build) and `html.tex` + `build_html.ps1` (LaTeXML build). `sample3.tex` and
  `sample3_tagged.tex` are superseded drafts. (LaTeX; current
  look: garnet and gold, light boxes, 10/12 leading); accessible HTML edition
  `design_samples/sample2/sample.html`. Color roles, spacing and the contrast rule are in
  `spec/formatting.md` §11. The print PDF is typeset with LaTeX, never printed from HTML.
- Pilot chapter on real gases (content reference, written before these rules; its blue color
  scheme is superseded):
  `reference/real_gases_chapter/` (real_gases.tex, make_figs.py). It predates several rules: it uses
  British spelling, Atkins-style box names, "eqn" references, a red–green palette and the ° symbol
  for the ideal-gas molar volume, and says "perfect gas". Port it to these rules rather than copying it.
- Source format: **LaTeX** (decided 2026-11-11). Print PDF: LuaLaTeX with tagging (PDF/UA-2,
  MathML-tagged equations), MiKTeX installed per-user at
  `%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64`. HTML edition: LaTeXML from the same source.
  Tagging constraints (no titlesec, no caption package, babel not polyglossia, alt text on
  every image) are in `spec/formatting.md`.
- **HTML build:** LaTeXML 0.8.8 in a portable Strawberry Perl 5.42 at
  `<tools>/strawberry`. Run `design_samples\sample3\build_html.ps1`
  (LaTeXML, then `postprocess_html.py`, `opchem.css`, fonts). Audit with axe-core over a local
  web server, including a 320 px reflow test. Sample 3 HTML: zero axe violations, no
  horizontal scrolling at 320 px (2026-11-11).
- **PDF validation:** veraPDF 1.30.4 with a portable Java 21 runtime, both in
  `<tools>/` (system Java 8 is untouched). Run from PowerShell:
  `$env:JAVA_HOME='<tools>/jre21\jdk-21.0.13+9-jre'; $env:PATH="$env:JAVA_HOME\bin;$env:PATH"; & <tools>/verapdf\verapdf.bat --flavour ua2 --format text <file.pdf>`.
  The tagged sample 3 passes PDF/UA-2 (2026-11-11). It fails PDF/UA-1 by design (PDF 2.0,
  MathML tags); build a separate UA-1 variant only if a checker requires it.
