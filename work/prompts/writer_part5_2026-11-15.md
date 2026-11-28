# Part V writers: what differs from Part IV (2026-11-15)

Read this after `writer_common_v4.md`; where they differ, this file wins.

- **Your sandbox is a short book of Part V** (front matter, Chapters 25–27, back matter); references to Chapters 0–24
  print their numbers from `src\short_refs.tex` without links. Chapters 0–24 are final and in full in `ROOT\book\src`:
  read the sections your packet names. Other Part V sections are heading-only placeholders written in parallel: cite
  them by label only. The chapter opener `src\chNN_opener.tex` is a stub: do not edit it.
- **Values of earlier chapters do not load in a short book** (`\val{s01-RT}` stops the build). Where you print a value
  an earlier chapter also prints, compute it in your own script from the registry with the same rounding, give it your
  own key, and assert in the script that it equals the earlier chapter's printed value (read from
  `ROOT\book\compute\out\chNN_SS.tex`).
- **Registry:** `ROOT\work\ch25\registry_values.md` and `ROOT\work\ch25\flags_registry.json` cover all of Part V (the
  check is running while you write: read the flag file again before you finalize any number; each finding concerns
  every section). The book registry already holds Parts I–IV's data. Items the notes list as missing (calorimetric
  entropies of CO, H2O, N2, HCl; a measured K for H2 + D2 ⇌ 2HD; measured low-temperature heat capacities of hydrogen;
  an activated-complex geometry for H + H2 or F + H2) need the fallback your packet names, labeled honestly
  (computed, or tabulated rather than measured), unless the registry check names an open source; never invent one.
- **Answers:** every solution ends with one line `Answer: …` as its own paragraph (`\par` before it): the final value
  with units, or a one-line result. The orchestrator converts it to `\answer{…}` later.
- **Accessibility audit:** the headless audit: copy `ROOT\tools\axe\axe.min.js` into your sandbox's html folder, run
  `node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/sNNS/html/index.html ROOT\tools\axe\audit_all.js
  <your scratch>\axe_sNNS.json`, then remove axe.min.js. Pass: 0 violations, no page wider than 320 px.
- **Book-wide decisions since Part IV** (all in the sandbox's style files already):
  - a `\val` holding a thousands comma now prints correctly inside plain math, but never put one inside `\SI`, `\num`
    or `\qty` (`python -I ROOT\tools\si_comma_check.py <sandbox>` must report no siunitx hit in your files);
  - `\term[sort key]{…}` sorts an index entry that starts with math or a symbol (`\term[g-value]{$g$-value}`);
  - `\figimagewide` for a wide figure in `figure*` (the image at its natural width up to the text width);
  - capital Greek letters used as quantum numbers or labels print upright (TeX's default); a symbol defined inside a
    single Challenge is fine;
  - isotopes: write the mass number as a prescript in one form across your section, as Chapter 22 does
    (`\mathrm{H}^{35}\mathrm{Cl}`; D for deuterium in formulas such as HD and CD4);
  - the Bohr magneton and other constants in the text at four figures, more only inside a chain that needs them and
    said where it happens; four-digit numbers ungrouped; vectors with `\vect`.
- **No Lagrange multipliers anywhere in Part V** (editor-in-chief): 25.1 derives the Boltzmann distribution from the
  ratio of populations; later sections cite it.
- **Photographs** (both in `ROOT\book\figures\thirdparty`, recorded in `ROOT\book\registry\images.json`; copy the file
  into your sandbox's `figures\thirdparty`): 25.1 Boltzmann's grave (`boltzmann_grave_vienna_2021.jpg`; the caption or
  box says that "log" on the stone is the natural logarithm, as was usual then); 25.3 the liquid-hydrogen sphere at
  Launch Complex 39B (`lh2_sphere_artemis2_lc39b_2026.jpg`). Name the figure number in your writer note (the
  orchestrator updates images.json). No other photographs; no downloads; no AI images.
- **Proportion:** keep boxes short, every figure doing one job, and the section near its page target.
