# Historical images in Chapter 2 (editor task, 2026-11-12)

Requested by the orchestrator after the Chapter 1 images: add historical images to Chapter 2
where a fitting example exists (at most one per section; an experiment, apparatus, event or
result that teaches something), under `spec/figures_and_accessibility.md` §1, §1a.

## Decision per section

| Section | Decision | Why |
| --- | --- | --- |
| 2.1 Systems, work and heat | **added** Joule's paddle-wheel apparatus | The section's opening example and its first-law paragraph describe exactly this experiment (stirring work in an insulated flask, ΔU = w); the engraving shows the falling weight, the paddles and the thermometer |
| 2.2 Expansion work | none | no historical experiment in the text that an image would teach better than the existing piston schematic |
| 2.3 Heat capacity and enthalpy | none | nothing fitting |
| 2.4 Adiabatic processes | none | the diesel-engine passage is about compression, and a period engine drawing would add decoration, not physics |
| 2.5 Internal energy and enthalpy | none | the porous-plug experiment is already drawn as a schematic (two panels); the original Joule–Thomson drawings exist only inside scanned journal volumes, not as a checked single file, and would repeat the schematic. The chapter keeps one historical image |

## Joule's paddle-wheel apparatus (Section 2.1, Figure 2.2, `fig-ch02-sys-joule`)

- **Image:** https://commons.wikimedia.org/wiki/File:Joule's_Apparatus_(Harper's_Scan).png
  (1684 × 1387, grayscale PNG). File: `book/figures/thirdparty/joule_paddle_wheel_harpers_1869.png`,
  unmodified by us (the current Commons version, 2009, has a cleaned background and higher
  contrast than the 2007 upload).
- **Where it was published:** Harper's New Monthly Magazine, Vol. 39, No. 231, August 1869,
  illustration "Joule's Apparatus", p. 327, in Jacob Abbott's article "The new theory of heat"
  (p. 322 on). Checked in the Internet Archive scan `harpersnew39various` (index and text). The
  file page names Abbott as author; he wrote the article, the engraver is not named.
- **License, read on the file page:** {{PD-1923}} (published before 1931 in the US). Country of
  origin is the US (the volume reads "Entered according to Act of Congress, in the year 1869, by
  Harper and Brothers"), so public domain in the US; an engraver working in 1869 died more than
  70 years ago, so public domain elsewhere too.
- **Looked at:** clean, no watermark, no damage.
- **History sources (data.json `history`):** `joule-paddle-wheel`, Science Museum Group
  Collection, object 1876-492, Joule's original paddle-wheel calorimeter
  (https://collection.sciencemuseumgroup.org.uk/objects/co2526/mechanical-equivalent-of-heat-apparatus):
  falling weights turned paddles that churned water, and the temperature rise was in direct
  proportion to the work done; `joule-engraving-1869`, the Harper's volume (above).
- **Text added** (one sentence, after "The stirred, insulated flask of the opening example is
  such a system"): James Prescott Joule ran this experiment with falling weights that turned
  paddles in a vessel of water, and found the rise in temperature in direct proportion to the
  work the weights had done.
- **Figure:** `\figphoto` with a one-sentence alt text and a long description; caption first
  sentence "Work done by a falling weight warms water in proportion to the work."
- **Registry:** `images.json` entry with all §1a fields; credits regenerated with
  `compute/make_credits.py`.

## Builds and checks (2026-11-12)

- veraPDF: `PASS ...\book\book_print.pdf ua2`; Figure 2.2 sits on the page with Example 2.1
  (looked at in the PDF), credits page lists it (Section 2.1, Figure 2.2).
- HTML: `Ch2.S1.html` shows the engraving at 396 px with a "Long description" details element
  under the caption. axe on Ch2, Ch2.S1 and the credits page (Chx2): no violations, no overflow at
  320 px. (The only violations in the joint run are on Ch1.S1, from a postprocess defect described
  in `work/ch01/historical_images_log.md`.)
