# Changelog, lead F (English 2.1.1, figures), 2026-11-25

Sandbox `sandboxes/v211_F` (short book, Chapters 4, 7, 15, 17). Line numbers are those of `book/` at tag v2.1.
Figure numbers are the book's: the plan's "Fig. 4.3" (`ch04_03.py:526–527`) is the Carnot-cycle figure of Section
4.3, Fig. 4.7 (`fig-ch04-car-cycle`).

| item IDs | file:line (v2.1) | old → new (short) | kind |
| --- | --- | --- | --- |
| 17.6 (item 1) | compute/ch17/ch17_02.py:1-8, 99-101, 561 | docstring and comments name the six panels; `R(4, 3, r)` added (4f radial function, normalized, asserted) | figure |
| 17.6 (item 1) | compute/ch17/ch17_02.py:755-758 | new block after line 755: 3p_z and 4f_xyz surfaces by the ray-by-ray method extended to a radial node (`humps_x`, `radii_x`, `enclosed_x`, `solve_x`, `lobe_x`; ported from the approved `work/v2/samples/fig17_6_test/orbext.py`), with checks: normalization, \|ψ\| = c on every surface point, sign of each lobe, inner lobes inside and outer lobes outside the node at ρ = 6; ELEV3 1s 15° → 6°, new 3p_z 6° and 4f_xyz 22° (azimuth −45° for all, as six_tail_c.py); `CUT3` removes the front quarter of 3p_z | figure |
| 17.6 (item 1) | compute/ch17/ch17_02.py:796-849 | four panels (3.25 × 3.25 in) → six panels (3.25 × 4.875 in; prints 3.42 × 5.05 in), order 1s, 2p_z / 3p_z cut open / 3d_z², 3d_xy / 4f_xyz; axis half-lengths 3p 32, 4f 45 a0; sign labels on the 3p_z inner and outer lobes and on the 4f lobes that face the viewer; image as the v3 test render | figure |
| 17.6 (item 1) | compute/ch17/ch17_02.py:852-880 | CSV `ch17_02_orb3d.csv`: rows added for "3p z, inner lobe" and "3p z, outer lobe" (θ = 0, 30, 60, 90, 180) and "4f xyz" (six directions; new helper `ray_x`); existing rows unchanged | figure |
| 17.6 (item 1) | compute/ch17/ch17_02.py:886-889 | new values s172-f4-ax-3p (32) and s172-f4-ax-4f (45) for the caption | figure |
| 17.6 (item 1) | compute/ch17/ch17_02.py:890-892 | s172-f4-alt: four orbitals → "Three-dimensional boundary surfaces of 1s, 2p z, 3p z (cut open), 3d z squared, 3d xy, and 4f xyz; gaps between lobes mark nodes." | figure |
| 17.6 (item 1) | compute/ch17/ch17_02.py:893-903 | s172-f4-long rewritten for six panels (146 words): adds 3p z (inner lobe to 5.6, outer to 21, nodal sphere of radius 6, front quarter cut away) and 4f xyz (eight lobes to 30, nodal planes xy, yz, xz); 3d xy "positive where x and y have the same sign" → "alternating in sign" and "each with x, y, and z axes … own scale" dropped, for length (checker C2) | figure |
| 17.6 (item 1) | src/ch17_02.tex:490-496 | caption of Fig. 17.6: both kinds of node (angular in the gaps; in 3p_z also a radial node, the sphere between inner and outer lobes), six orbitals, the cut ("The quarter of the 3p_z surface that faces the viewer is cut away to show its inner lobes."), axis reach 4.5, 15, 32, 30, 45 a0 for 1s, 2p, 3p, 3d, 4f | figure |
| 17.6 (item 2) | src/ch17_02.tex:468-470 | "…for 1s, 2p_z, 3d_z², and 3d_xy; none of these has a radial node, and the l angular nodes … run through the gaps between their lobes." → six orbitals listed; "Of these, only 3p_z has a radial node, and its surface is cut open to show the inner lobes inside its nodal sphere. The l angular nodes … run through the gaps between the lobes; in 4f_xyz (l = 3), they are the planes xy, yz, and xz, which divide it into eight lobes of alternating sign." | text |
| 7.6, 7.9 (item 6) | work/v2/images/brighten_os_rc.py:1-35 | gamma 0.75 → 0.65 (Fig. 7.6) and 0.70 → 0.66 (Fig. 7.9, gently), still from the kept originals, one compression; optional output folder argument (default `book/figures/thirdparty`) | figure |
| 7.6 (item 6) | figures/thirdparty/rbc_tonicity_zephyris_2012.png | rebuilt with gamma 0.65 | figure |
| 7.9 (item 6) | figures/thirdparty/kalabinski2022_opalescence_bottom.jpg | rebuilt with gamma 0.66 | figure |
| 7.6 (item 6) | registry/images.json:182 | modification: "(in/255)^0.75" → "^0.65", with "gamma 0.75 in version 2.1, 0.65 from version 2.1.1, OS 2026-11-25"; credit_modification keeps "brightened" (unchanged) | figure |
| 7.9 (item 6) | registry/images.json:308 | modification: "(in/255)^0.70" → "^0.66", with the history; credit_modification unchanged | figure |
| 15.5 (item 7) | compute/ch15/ch15_02.py:498-503 | λ arrows: from fixed x0 = −1.9 and 0.62 at Re ψ = −2.25 → from one minimum of Re ψ to the next on each side (found in the computed curve; asserted one wavelength apart), at Re ψ = −1.95, both sides at one height | figure |
| 4.7 (OS 10:26, "Fig. 4.3") | compute/ch04/ch04_03.py:526-527 | the two labels "adiabat" (one key for translations) → "adiabat, gas cools" (2 → 3) and "adiabat,\ngas warms" (4 → 1, moved from (0.8, 3.6) to (0.3, 2.85), clear of its curve and of the tick marks): each its own string | figure |
| 4.7 (OS 10:26) | compute/ch04/ch04_03.py:560-563 | s43-fig-cycle-long (fig-ch04-car-cycle): "…to state 3 (…)" → "… (…) as the gas cools"; "rises steeply to state 1" → "… as the gas warms" (matches the new labels) | figure |
| N08 | compute/ch04/ch04_03.py:309-311 | s43-flow-alt (Fig. 4.5, fig-ch04-car-flows): "…into work, and a heat pump delivers its work plus heat drawn from outdoors." → "…into work; a heat pump delivers as heat the work it receives plus outdoor heat." (160 characters; checker C3) | fix |

## Needed elsewhere

- None in English. The translations need the strings listed in `work/v211/reports/F.md` (translators' list); the
  German "Adiabate" label can now be moved on its own.
- Merge note for the orchestrator: the two photos are rebuilt in `book/` by
  `python -I work/v2/images/brighten_os_rc.py` (no argument), or copied from the sandbox; `book/registry/images.json`
  takes the two modification strings from the sandbox.

## Equation trials

None: lead F has no displays in its list.
