# Part IV writers: what differs from Part III (2026-11-15)

Read this after `writer_common_v4.md`; where they differ, this file wins.

- **Your sandbox is a short book of Part IV** (front matter, Chapters 21–24, back matter); references to
  Chapters 0–20 print their numbers from `src\short_refs.tex` without links. Chapters 0–20 are final and in full in
  `ROOT\book\src`: read the sections your packet names. Other Part IV sections are heading-only placeholders written in
  parallel: cite them by label only. The chapter opener `src\chNN_opener.tex` is a stub: do not edit it.
- **Registry:** `ROOT\work\ch21\registry_values.md` and `ROOT\work\ch21\flags_registry.json` cover Chapters 21–22;
  `ROOT\work\ch23\registry_values.md` and `ROOT\work\ch23\flags_registry.json` cover Chapters 23–24. Read your pair's
  notes and its numbers check in full before you finalize any number; each finding concerns every section of the pair.
  The book registry already holds Parts I–III's data (constants, diatomic constants, CCCBDB data, nuclides).
- **Answers:** every solution ends with one line `Answer: …` (the final value with units, or a one-line result). The
  print book will carry only these answers (formatting.md §10, 2026-11-15); the orchestrator converts the line to
  `\answer{…}` once the macro exists.
- **Accessibility audit:** use the headless audit, not the browser pane: copy `ROOT\tools\axe\axe.min.js` into your
  sandbox's html folder, run `node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/sNNS/html/index.html
  ROOT\tools\axe\audit_all.js <your scratch>\axe_sNNS.json`, then remove axe.min.js. It audits every page of the short
  book in a minute or two. Pass: 0 violations, no page wider than 320 px (the front-matter overflow is fixed now; any
  overflow is real).
- **Book-wide decisions since Part III:** title rule 4 revised (standard names of the field are fine); the azimuth is
  `\varphi`; vectors with `\vect`; measured ionization energies at 0.001 eV; constants in the text at four figures, more
  digits only inside a chain that needs them, said where it happens; four-digit numbers ungrouped; never a `\val` key
  with a thousands comma inside `\SI`; code listings straight quotes are handled by the post-processor.
- **Ownership across Part IV (orchestrator):** 22.1 owns absorption, emission, the Beer–Lambert law as spectroscopists
  use it, the transition dipole and level populations (later sections cite it). 21.3 states the parity (g/u) selection
  rule in general and says in one sentence that weak symmetry-forbidden bands still appear; 23.1 names the Laporte rule,
  applies it to d–d bands and explains vibronic coupling. No Einstein A and B symbols (they clash with absorbance and the
  field); 23.3 uses rate constants. 17.3 printed g_e with a negative sign; EPR g-values are positive: 24.1 and 24.3 say
  so in one sentence. Precession is first explained in 24.1.
- **Proportion** (the editor-in-chief cut an overgrown box and a figure from Part III this morning): keep boxes short,
  every figure doing one job, and the section near its page target.
