# Book cover

The cover is `cover_final.pdf` (letter size; tagged PDF, PDF/UA-2), after the editor-in-chief's
draft `PChemBookCover2.pptx`, slide 3: art at 90 percent of the slide's size; title in Inter
Black, subtitle in Inter Bold (SIL Open Font License; CTAN package `inter`), sized to match the
cap height of the slide's Aptos. Scripts written by Claude (Opus 5.5, Anthropic), 2026-11-14.

Rebuild (Python with numpy, scipy, numba, Pillow; LuaLaTeX with the `inter` font package):

1. `python kee_cover.py` simulates the Krischer-Eiswirth-Ertl model of CO oxidation on Pt(110)
   (241 x 241 grid, 4 um cells, 2 ms steps, 0-200 s) and saves the fields in `output/`.
2. `python make_cover_slide3.py` renders the 80 s oxygen coverage at 300 dpi for the cover
   (`output/cover_art_slide3.png`, `cover_slide3_layout.tex`); it checks its mapping against
   the preview used on the slide.
3. `lualatex cover_inter.tex` (twice), then copy `cover_inter.pdf` to `cover_final.pdf`.

`make_cover.py` holds the shared rendering and mapping code and two experiments with the lower
edge (a portrait-shaped domain; a non-oscillating strip). `kee_seeded_spiral.py` is a
stand-alone experiment: a single spiral grown on an excitable resting surface.
