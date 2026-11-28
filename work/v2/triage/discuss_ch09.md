# Discuss items, Chapter 9

### OS [014] — 9.3, Corrosion (new figure)

Should version 2 add SEM micrographs of intergranular corrosion (Liu et al., *Materials* 12, 1385 (2019),
doi:10.3390/ma12091385, Fig. 5a–d, aging at 750 °C for 10–120 min), brightened uniformly with the adjustment
disclosed in the credit?

What it would take: the corrosion subsection of v1 (ch09_03.tex:171–235) covers rusting, differential aeration and
protective oxide films, and mentions the chromium film of stainless steel (line 234), but not intergranular attack.
The figure needs two or three sentences that link to that line (grain boundaries depleted in chromium lose the
protective film and corrode first), a one-column four-panel figure with alt text and long description, an entry in
`registry/images.json`, and a source for the historical/metallurgical statement in the registry. The license and the
alloy could not be checked here: the publisher refused automated access, so the license must be read on the article
page itself (figures_and_accessibility.md §1a). The rule file lists third-party images only as historical images;
a modern research micrograph is a new category, so the decision also sets a precedent.

1. **Adopt, after the license check, with two panels (10 and 120 min) and two sentences (recommended).** It is the
   only real image of corrosion in the chapter, it shows something the text already implies (films fail locally),
   and two panels carry the "evolution" with less page cost (about +0.3 page) than four.
2. **Adopt with all four panels** (about +0.4 page). Fuller sequence; small panels at one-column width may be hard to
   read in print.
3. **Do not add it.** Keeps 9.3 at its scope and avoids a new image category; the corrosion text stands without it.

If adopted, `spec/figures_and_accessibility.md` §1 should gain one line allowing modern third-party scientific images
(micrographs, spectra) under the same §1a license rules (a rule-file change, recorded in `spec/CHANGELOG.md`).
