# Changelog, third-party images, version 2

Images agent (Opus 5.5, claude-opus-5-5), 2026-11-22, about 02:40–03:35 ET, brief `work/v2/prompts/images_place.md`.
Edited in `book/` directly (the book-wide agent had not started; no chapter lead was editing Chapters 4, 7, 9, 11, 15
or 17). Records: `work/v2/images/records.md`; decisions D10, D12, D13, D14, D17, D19 and OS [064]/[082]. One commit
per placement (Chapter 9's two images in one commit, since both sit in `ch09_03.tex`). Line numbers are those of
`book/src` before this pass. Credits regenerated with `compute/make_credits.py` after each placement (the book's
generator; the front/back-matter version that finds each credit's figure from the sections is in its own merge).

| item IDs | file:line | change | kind |
| --- | --- | --- | --- |
| D10, OS [005] | ch04_03.tex:104–118 (`fig-ch04-car-plate`, Figure 4.6) | the 1824 plate replaced by `carnot_reflections_1897_p37_crop.jpg` (first page of Carnot's text in Thurston's translation, top margin cropped as OS asked) at 0.78 column width, the size OS approved in the mock-up; caption as approved in `work/v2/images/carnot/fig4_6_review.tex`; alt text from the record; long description the full transcription of the page; label kept, so the text's one reference (ch04_03.tex:91) is unchanged | new content |
| D10 | registry/images.json; figures/thirdparty/carnot_reflexions_plate_1824.jpg | the plate's entry replaced by the new page's (license PD-US, modification "cropped the blank top margin (425 of 2181 px) to just above the heading 'III.'"); the plate file removed from `book/` (`git rm`; it stays in tag v1.0). History `carnot-plate-1824` is kept in the registry, now describing an image no longer printed | new content |
| D10 | registry/data.json, history.carnot-meteores (new) | source for the caption's French wording, "la chute des pluies et des autres météores" (Wikisource transcription of the 1824 text, read through the Wikisource API), and for the sense of "météore" (Dictionnaire de l'Académie française, 8th ed., read on CNRTL) | new content |
| D13, OS [161] | ch07_03.tex:380 and new figure after :383 (`fig-ch07-col-rbc`, Figure 7.6) | "… as the cell's interior." → "… as the cell's interior (Figure 7.6)."; new figure, one column: `rbc_tonicity_zephyris_2012.png`, caption, alt text and long description from the record. The long description says the labels stand above the panels (the record said below) and the panels are tall, not square | new content |
| D13 | figures/thirdparty/rbc_tonicity_zephyris_2012.png; images.json | format conversion only: Wikimedia's own PNG rendering of the SVG (3840 px thumbnail, fetched from thumb.wikimedia.org; it sets the labels in DejaVu Sans as the SVG asks; a local MuPDF rendering substituted a serif font, and no local renderer had DejaVu Sans), flattened on white, scaled to 2560 × 1160, grayscale. Credit: "converted from SVG to PNG; content unchanged" | new content |
| D12, OS [011] | ch09_03.tex:127–128 and new figure after :131 (`fig-ch09-app-mea`, Figure 9.3) | "The hydrogen ions cross the membrane, and …" → "The hydrogen ions cross the membrane (Figure 9.3), and …"; new figure, unmodified `mea_cross_section_yin_2017.jpg` (CC BY-SA 4.0); caption and alt text from the record; long description from the record, with the membrane's thickness corrected after measuring the image ("somewhat thinner" than the cathode layer, "about half" the 100 µm scale bar; the record said "roughly a third as thick" and "a fraction of that length") | new content |
| D14, OS [014] | ch09_03.tex:234–235 and new figure after it (`fig-ch09-app-igc`, Figure 9.4) | two sentences added at the end of the oxide-film paragraph (the Chapter 9 lead left them to this pass, `work/v2/questions/ch09.md` item 7): "Even stainless steel can lose its film along its grain boundaries, where the small crystals of the metal meet, if it has been held hot for too long, for example during welding. Chromium-rich carbides and nitrides then grow at the boundaries and draw chromium from the metal next to them, and these chromium-depleted zones corrode first (Figure 9.4)."; new figure `liu2019_igc_steel_a_d.jpg`; caption from the record with the numbers through `\val` and the temperature also in kelvin (`formatting.md` §7) | new content |
| D14 | figures/thirdparty/liu2019_igc_steel_a_d.jpg; images.json | panels (a) and (d) of Liu et al. 2019, Figure 5 (CC BY 4.0), cropped at the panel seams found from the pixel rows (392 × 294 px each), set side by side with a 12 px white gap, both brightened by one gamma, out = 255 (in/255)^0.70 (mean gray 68.6 → 100.2 and 66.0 → 97.7); labels, data bars and scale bars kept | new content |
| D14 | registry/data.json, materials.stainless_steel_crmnnincu_liu2019 (new), history.stainless-steel-intergranular-corrosion (new); compute/ch09/ch09_03.py | aging temperature 750 °C and times (a) 10 min to (e) 300 min from the article's Figure 5; the metallurgy of the two sentences quoted from the article's introduction, abstract and Section 3 (read on the PMC copy, 2026-11-22). New keys `s93-igc-T` (750), `s93-igc-TK` (1023), `s93-igc-t1` (10), `s93-igc-t2` (120); no other value of `compute/out/ch09_03.tex` changed | new content |
| D14 (ripple) | Figure numbers of Chapter 9 | the nerve-membrane figure, Figure 9.3 in version 1, is now Figure 9.5 (all references through `\ref`) | — |
| OS [064], OS [082] | ch11_03.tex:506 and new figure after :514 (`fig-ch11-osc-dish`, Figure 11.8) | "In an unstirred thin layer of the same mixture, the oxidation …" → "In an unstirred thin layer of the same mixture (Figure 11.8), the oxidation …"; new figure `bz_dish_steinbock_lab_2026.jpg` (CC BY 4.0), caption from the record with the recipe through the existing keys `s113-dish-*` in the form of the Chapter 11 changelog (bromide and ferroin in mmol/L); alt text from the record; long description from the record, corrected after looking at the photo (the lettering runs along the bottom of the rim; the band-free region is at the lower left; a small new disk near the bottom) | new content |
| OS [082] | figures/thirdparty/bz_dish_steinbock_lab_2026.jpg; images.json | downscaled 3843 × 3024 → 1800 × 1416 (JPEG quality 90), as the record suggests; no crop | new content |
| D17, OS [093] | ch15_02.tex:198–199 and new figure after :199 (`fig-ch15-tun-qdots`, Figure 15.4) | "… nearly the entire visible range." → "… nearly the entire visible range (Figure 15.4)."; new figure, OS's crop `cdse_quantum_dots_rice_crop.jpg` (CC BY-SA 3.0, one-time crop exception recorded in images.json); caption from the record D17-A with CdSe named; alt text and long description repeat the five sizes through `\val`; the long description drops the logo and "CdSe QDs" sentence, which the crop removed | new content |
| D17 | registry/data.json, materials.quantum_dots_cdse.photo_sizes_rice (new); compute/ch15/ch15_02.py | the five sizes labeled in the photo, 2.0, 2.5, 3.0, 3.9, 4.2 nm, source the Commons file; keys `s152-qd-photo-d1` … `-d5`; no other value of `compute/out/ch15_02.tex` changed | new content |
| D17 (ripple) | Figure numbers of Section 15.2; images.json (li2020_corrals_a_e) | the barrier figure becomes 15.5 and the quantum corral 15.6 (references through `\ref`); the corral's `used_in` changed to "Section 15.2, Figure 15.6". `spec/figures_and_accessibility.md` §1 still says "the quantum corral of Figure 15.5" (a rule file; left for OS) | — |
| D19, OS [008] | ch17_03.tex:10–11 and new figure after :15 (`fig-ch17-spi-spectroscope`, Figure 17.7) | one sentence of history after the opening sentence: "In 1860, Kirchhoff and Bunsen observed the lines of flames with an instrument of this kind (Figure 17.7) and matched them with the dark lines of the Sun's spectrum." (year through `\val{s173-kb-year}`); new figure `bunsen_kirchhoff_spectroscope_1907.png`; alt text and long description from the record; the caption uses the record's shortened second sentence, because no source documents the roles of the engraved tubes A, B and C: "A prism spectroscope spreads the light of a flame into separate lines. Light from a flame passes through a slit and a prism at the center and is viewed through a telescope. The spectroscope of Bunsen and Kirchhoff, an engraving from a French textbook of 1907." | new content |
| D19 | figures/thirdparty/bunsen_kirchhoff_spectroscope_1907.png; images.json | cropped to the top engraving (box 10, 26, 700, 546 of the 730 × 1030 scan), removing the printed caption, Fig. 16 and the show-through near the caption; saved as PNG (lossless); public domain | new content |
| D19 | registry/data.json, history.bunsen-kirchhoff-spectroscope-engraving (new); compute/ch17/ch17_03.py | the instrument of the 1860 memoir (slit tube, prism, telescope; read in Brace's 1901 translation, pp. 102–103, Internet Archive text) and the engraving's book and year (Vibert, 1907, per the file page); keys `s173-kb-year` (1860, from the existing history entry `kirchhoff-bunsen-solar-sodium-1860`) and `s173-kb-eng-year` (1907) | new content |
| D19 (ripple) | Figure numbers of Section 17.3 | the Stern–Gerlach schematic becomes 17.8 and the level diagram 17.9 (references through `\ref`) | — |

## Not placed

- D9 (strontium clock, Section 0.1): skipped, as the brief says; the NIST page states no public-domain status
  (`records.md`, Skipped). The Chapter 0 letter (`work/v2/letter/ch00.md`, OS [010]) still says the photograph goes into
  0.1; corrected in `work/v2/letter/images.md`.
- OS [012] (critical opalescence, Section 7.4): no image was downloaded, so nothing to place. The Chapter 7 letter says
  "placed in the images pass"; corrected in `work/v2/letter/images.md`.

## Build and checks

- Short books `sandboxes/v2img_04`, `_07`, `_09`, `_11`, `_15`, `_17` (`tools/make_sandbox.py --short NN`), print
  build with `build_print.ps1`: all six veraPDF PDF/UA-2 **PASS**. Page counts 73, 75, 64, 68, 67, 67 (each also
  carries the merged front and back matter, which grew in its own merge, so these are not comparable with the
  chapter leads' counts). Each placed figure was looked at on its page: Figure 4.6 at the top of the column above
  "The Carnot cycle", on the page of its reference; 7.6, 9.3, 9.4, 11.8, 15.4 and 17.7 each on the page of the
  paragraph that refers to it; the red-blood-cell labels and the "20 µm" bar legible at one column (about 6 pt); no
  overlap, no float pushed to the chapter end.
- Log: no new overfull boxes (the two 0.6–0.7 pt ones at lines 661 and 797 of a back-matter file are in every short
  book); the only undefined references are the credits page's `\ref`s to new figure labels of chapters outside each
  short book (the front/back-matter credits generator prints "Section~\ref{…}, Figure~\ref{…}"), which a full build
  resolves.
- First builds of Chapters 9 and 11 stopped on the credits page: the spectroscope's source URL contained "%26" (the
  encoded "&" of its Commons title), which ends the `\imagecredit` argument as a comment. Fixed in the registry by
  linking the Commons page by id (`index.php?curid=17377911`), commit 9640f26; the credits generator (front/back
  matter) could escape "%" in URLs for the future.
- HTML (`sandboxes/v2img_07`, LaTeXML "No obvious problems"): Figure 7.6 has its alt text and the long description
  in a details element; `tools/v2_reflow_check.py` on Ch7.S3 at 320 px: FAIL 0, OVERHANG 0 (one OK-SCROLL, the data
  table of Figure 7.5, as before). The same for `sandboxes/v2img_09`, Ch9.S3 with Figures 9.3 and 9.4: alt texts and
  two long descriptions present, reflow FAIL 0, OVERHANG 0. axe-core was not run in this pass (no new markup type:
  the same `\figphoto` construct as the version 1 photographs).
- Compute output: `ch09_03`, `ch15_02`, `ch17_03` gained only the new keys listed above (diffed against the previous
  output); no other value changed. The scripts also rewrote their figure files, which were not committed.

## OS [012] critical opalescence (placed 2026-11-22, morning)

Images agent (Opus 5.5, claude-opus-5-5), 2026-11-22, about 07:45–08:30 ET, brief `work/v2/prompts/images_place.md`
for one image, after OS supplied the figure and its caption (`work/v2/decisions.md`, "OS [012] opalescence"). This
supersedes the "Not placed" entry for OS [012] above. The book-wide agent was editing `book/` at the same time; the
file was re-read before each edit and only this pass's files were committed.

| item IDs | file:line | change | kind |
| --- | --- | --- | --- |
| OS [012] | ch07_04.tex:276, end of the first paragraph of "Partially miscible liquids" | one sentence added after the cloud-point sentence: "Near the critical solution temperature, a mixture of the critical composition turns milky throughout, because its composition varies widely from one small region to the next and these regions scatter light strongly, the same critical opalescence that a fluid shows near its liquid–vapor critical point (Section 1.4 and Figure 7.9)." (both through `\ref`; the term is introduced in Section 1.4) | new content |
| OS [012] | ch07_04.tex, new figure after that paragraph (`fig-ch07-bin-opal`, Figure 7.9) | `kalabinski2022_opalescence_bottom.jpg`, one column; caption: "A liquid mixture turns milky at its critical solution temperature before it separates into two layers. Photographs of a sealed ampoule of 3-picoline and heavy water (D₂O) near the critical composition, at a series of temperatures through the critical point: from left to right the clear liquid scatters more and more blue light, turns milky white, and then clears as a meniscus appears between two layers. This pair mixes completely only below a lower critical solution temperature, so the two layers at the right are the state above that temperature."; alt text and a long description of the twelve frames written from the image | new content |
| OS [012] | figures/thirdparty/kalabinski2022_opalescence_bottom.jpg; registry/images.json; src/credits.tex | the bottom row of Figure 2 of Kalabiński, Drozd-Rzoska and Rzoska, Eur. Phys. J. E 45, 73 (2022), CC BY 4.0 (license statement and caption read on the PMC copy, PMC9458598): box (0, 506, 1915, 1048) of OS's 1915 × 1048 file, found from the white gap between the rows by `work/v2/images/opalescence/crop_bottom.py`, JPEG quality 92; credit "Modified: Cropped to the bottom row"; credits regenerated (`compute/make_credits.py`, 15 credits) | new content |
| OS [012] (ripple) | Figure numbers of Chapter 7 | the eutectic diagram becomes Figure 7.10 and the two figures of 7.5 become 7.11 and 7.12 (all references through `\ref`) | — |

- **Source caption and direction of temperature.** The article's caption says the lower row was taken "with lowering
  temperature (from left to right)". The article's own text describes the mixture as one with a lower critical
  consolute temperature, homogeneous below it and separated above it, so the meniscus frames at the right lie above
  the critical temperature, which would make the row one of rising temperature. The book's caption states what the
  frames show and which side of the lower critical solution temperature the two layers are on, and gives no direction
  of the temperature change. The closed loop of this pair is not mentioned: the article reports only the lower
  critical point.
- **Sentence placement.** The lead asked for the sentence beside the cloud-point sentence, which describes cooling
  toward an upper critical solution temperature; the new sentence says "near the critical solution temperature"
  without a direction, so it holds for both kinds, and the caption names the lower one.
