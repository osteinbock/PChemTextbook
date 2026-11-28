# Changelog: In practice box on Bragg's law, Section 13.4 (version 2)

ID: **OS 2026-11-22** ("let's do it"), follow-up of OS [018] and D16. Figure 13.11 stayed the head-on drawing with one
sentence contrasting Bragg's law (`work/v2/changelog/os_rc.md`, item C); OS then approved an In practice box on
Bragg's law and X-ray crystallography. Edited in `book/` directly (no other agent edits it now); checked in the
short-book sandbox `sandboxes/bragg13` (Chapter 13). Lead: Bragg box agent (Opus 5.5), 2026-11-22.

| item IDs | file:line (HEAD 7f25de5) | change (old → new, short) | kind |
| --- | --- | --- | --- |
| OS 2026-11-22 | ch13_04.tex:148 (after the paragraph ending "…rather than from the normal to the crystal face.") | New figure `fig-ch13-mat-bragg` (Figure 13.12; later figures of the chapter renumber by one, all through `\ref`) and new In practice box "Bragg's law and X-ray crystallography" (277 words): X-rays diffracted by planes of atoms; reflection at θ_B from the planes; path difference 2d sin θ_B; unnumbered display nλ = 2d sin θ_B, `\term{Bragg's law}`; 2θ_B to the direct beam; NaCl worked number (2θ_B = 31.7°, θ_B = 15.85°, sin θ_B = 0.2731, d = 0.15406 nm/(2 × 0.2731) = 0.282 nm, the Na–Cl nearest-neighbor distance); Braggs' 1915 Nobel Prize; Franklin's photograph and the double helix (1953), Kendrew's myoglobin model by X-ray analysis (1958). No equation number added, so Eq. 13.24 and later keep their numbers | new content |
| OS 2026-11-22 | ch13_04.tex:148 | "The same condition tells us why a crystal suited …" → "The condition of Eq. 13.23 also tells us why a crystal suited …": with the box between them, "the same condition" could be read as Bragg's law | clarity |
| OS 2026-11-22 | figures/src/ch13_04_bragg.tex (new; `_svg.tex`, PDF, SVG) | The Bragg drawing of `work/v2/samples/os_fixes/bragg_panel/bragg_standalone_source.tex`, unchanged in geometry; labels θ → θ_B, d sin θ → d sin θ_B, 2θ → 2θ_B (the angle labels at the top atom moved out from radius 1.03 to 1.1 for the wider label); header comment rewritten | new content |
| OS 2026-11-22 | compute/ch13/ch13_04.py | New values `s134-br-2th` 31.7, `s134-br-th` 15.85, `s134-br-sin` 0.2731 (guard digit in the shown step, D24), `s134-br-d` 0.282; asserts that the shown step and a/2 of the lattice constant give the same 0.282 nm and that the history statement holds the three wordings used; alt text `s134-fb-alt` (112 characters) and long description `s134-fb-long`. All other values of the section unchanged (compute/out diff: additions only) | new content |
| OS 2026-11-22 | registry/data.json | Three new entries, each read on its source: `species.NaCl.lattice_constant_nbs1953` (a = 5.6402 Å at 26 °C) and `species.NaCl.xrd_200_reflection_nbs1953` (d = 2.821 Å, I = 100, Cu Kα1 1.5405 Å), both Swanson and Fuyat, NBS Circular 539 Vol. II (1953), pp. 41–43, read on the page images; `history.xray-crystallography-bragg-dna-myoglobin` (Bragg and Bragg 1913 title via Crossref; Nobel motivations 1915 Physics and 1962 Chemistry via the Nobel Prize API; NLM Profiles in Science on Franklin's photograph; Kendrew et al. 1958 title via Crossref). The Cu Kα1 wavelength is the existing NIST entry `species.Cu.K_alpha1_xray_nist` | new content |

| flags N1, S1 (science) | compute/out/ch13_04.tex | Output regenerated: the committed long description `s134-fb-long` predated the script's last wording ("inside the left triangle, the angle θB is marked again at the top atom") | accessibility |
| flag S5 (style) | ch13_04.tex, box | "wavelengths of the size of the distances between atoms" → "wavelengths comparable to the distances between atoms" | style |
| flag S2 (style) | ch13_04.tex, box | "we find the planes $d=\ldots=0.282$ nm apart, which …" → "we find the spacing of the planes, $d=\ldots=0.282$ nm, which …" | style |
| flags S1 (style), N2 (numbers) | ch13_04.tex, box | One 42-word sentence split in two; "crucial clues" → "key clues" (words to avoid); "in 1958, John Kendrew and his co-workers obtained a three-dimensional model … by X-ray analysis" → "In 1958, … published a three-dimensional model … obtained by X-ray analysis" (1958 is the year of publication). Box now 277 words | style |
| flag S3 (style) | work/v2/letter/ch13.md:8, 74, 110, 199 | Figure numbers after the new Figure 13.12: buildup 13.12 → 13.13, slits 13.13 → 13.14 | fix |

The measured angle: the circular prints d-spacings measured as Bragg angles with its stated 1.5405 Å, so the angle is
recovered by inverting Bragg's law with that wavelength (31.69°, printed 31.7°); the box then uses the NIST value
0.15406 nm, as the rest of 13.4 does. Not added: a practice item (the box carries its one number; a second NaCl line
would repeat the step), a notation.md row (θ_B stays local to 13.4, as before).

## Needed elsewhere

None. No other chapter mentions Bragg's law (grep of `book/src/`).
