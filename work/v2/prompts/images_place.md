# Brief: version 2 image placement (after all chapters are merged)

Read `work/v2/prompts/common.md` and follow it, with `spec/figures_and_accessibility.md` §1a and §5 in full. All
chapters are merged into `book/`. Place the approved third-party images in `book/` itself. The book-wide agent edits
math in the same files at the same time: re-read each file just before you edit it, use the Edit tool only (never a
script that rewrites a whole file), and commit after each image.

Images and their records: `work/v2/images/records.md` (caption, alt text, long description, license, target) and
`work/v2/decisions.md`. Place exactly these:
- D10 Carnot, Fig. 4.6 in Section 4.3: the cropped `carnot/carnot_reflections_1897_p37_crop.jpg` replaces the plate;
  keep the label `fig-ch04-car-plate`; caption as in `work/v2/images/carnot/fig4_6_review.tex`; long description
  the full transcription of the page; the old image's `images.json` entry replaced.
- D17 quantum dots, Section 15.2: `qd_candidates/CdSe_Quantum_Dots_Rice_crop.jpg` (OS chose it; crop recorded).
- D19 Bunsen–Kirchhoff spectroscope, opening of 17.3 (crop to the top engraving as the record says).
- D12 MEA micrograph, Section 9.3 (Fuel cells), unmodified (CC BY-SA 4.0).
- D14 two intergranular-corrosion panels, Section 9.3 (Corrosion), crop and brightening as the record says, plus the
  two sentences the Chapter 9 lead prepared (see `work/v2/changelog/ch09.md`).
- D13 red blood cells, Section 7.3 (an SVG: convert for print as the record says; unmodified content).
- The BZ dish photo for OS [064]/[082], Chapter 11 (caption keys `s113-dish-*` exist; see `work/v2/changelog/ch11.md`).
Not D9 (skipped) and not the OS [012] opalescence photo (none downloaded).

For each: copy the file to `book/figures/thirdparty/`, insert it with `\figphoto{file}{alt}{long description}` where
the chapter lead left its place (grep the chapter's changelog for "images agent"), add the `images.json` record
(file, source URL, title, creator, date, license, license URL, date checked, modification), and make sure the text
refers to the figure. Credits are generated from `images.json` (`compute/make_credits.py`; D18 prints modifications
and license links). Build a short book of each changed chapter (`tools/make_sandbox.py --short NN --name v2img_NN`),
look at the placed image on the page, run veraPDF on it, and fix placement problems. Record the changes in
`work/v2/changelog/images.md` and letter entries in `work/v2/letter/images.md`. Report in under 120 words.
