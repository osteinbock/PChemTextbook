# Chapter 15: items for the editor-in-chief to decide

### OS [093] — 15.2 "Color set by size"

Should Section 15.2 get a photograph of CdSe quantum-dot suspensions of graded size (one-column figure, about
+0.3 page)?

1. **Yes, the public-domain U.S. Department of Energy / Los Alamos image, if its file page confirms public domain and
   the image shows the color series cleanly** (recommended). It is the least restrictive license and shows the
   section's message at a glance; it gets alt text, a long description, an images.json entry and a short caption
   line in "Color set by size". Downloading it needs your permission first.
2. Yes, but the Rice University CdSe vials (CC BY-SA 3.0, with size labels): the size labels teach more, but BY-SA
   is case by case under `spec/figures_and_accessibility.md` §1a and complicates forks of the book.
3. No photo: the text and the Quick example carry the point already.

### OS [094] — 15.3 Taylor expansion of the bond potential

Keep the Taylor expansion that shows the bottom of a bond's potential is a parabola?

1. **Keep it, but lead with one plain sentence ("near its lowest point every smooth curve looks like a parabola")
   so the display becomes the reason rather than the message** (recommended). It is where k_f = V″(r_e) comes from,
   which P15.14 uses, and §22.3 expands the same potential again for anharmonicity.
2. Replace the display by words ("near the minimum the curve is a parabola whose curvature V″(r_e) is the force
   constant") and drop the Taylor series from the opener's prerequisites: about −0.1 page, but §22.3 then meets the
   expansion without a first encounter.
3. Leave it as it is.

### PC-831 — Figure 15.5 image credit (Li et al. 2020, CC BY 4.0)

Should the generated credit state the modification and link the license, as CC BY 4.0 §3(a) asks?

1. **Yes: `make_credits.py` prints the registry's `modification` field (here "Cropped and combined from Fig. 1a and
   1e") and the `license_url` for CC BY images** (recommended). Both are already recorded in images.json; only this
   image is CC BY, so one credit line changes.
2. Add only the words "cropped and combined" to this one credit, without changing the generator.
