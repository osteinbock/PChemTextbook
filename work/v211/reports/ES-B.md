# ES-B report: Spanish Chapters 14–27, version 2.1.1 (2026-11-25)

Agent ES-B (Claude Opus 5.5, `claude-opus-5-5`, high effort), brief `work/v211/translation_passes.md`. Every change is
listed in `work/v211/changelog/ES-B.md` (64 item and calque rows, 127 caption rows). Nothing committed.

## Items done

- **T08** (P21.6 solution): *lleva asociada también la operación S₄³*. **T09** (27.1): *la frecuencia de salida hacia
  los productos es [k_BT/(2πm)]^½/δ* at both sites; the nearby *velocidad a la que cada uno abandona la cima* and
  *velocidad de salida* became *frecuencia*; the true forward speed keeps *velocidad*.
- **L06–L16** applied. L08 at the five named sites plus the definition sentence in 18.2 ("llega … al interior de los
  electrones internos los penetra"), same collocation. L10 without the review's added hedge ("aproximadamente …
  entornos semejantes"): *Los orbitales localizados describen los enlaces, y esa descripción se puede trasladar de una
  molécula a otra.* L12 is in the first sentence of the Fig. 22.9 caption (the only finding sentence changed).
- **L01 desplegamiento**: no occurrence in Chapters 14–27; no term-base row from ES-B.
- **N05, N12, N14, regional words, Perplexity phrases**: none occur in Chapters 14–27.
- **Hund (18.4)**: *se pronuncia aproximadamente “hunt”, con h aspirada y la d final pronunciada como t* (no IPA
  glyph, so no font risk).
- **20.2 code comments**: `# carbonos`, `# enlaces`.
- **Calque pass** (grep for pagar, costar, merecer, ganar, perder, comprar, precio, cobrar, “más arriba”, “consigo
  misma”, “debe empezar”, saber/contar una historia, quedarse corto; each hit read in context): 37 changes in 21
  files, including the named examples in 16.1 (*cumple trivialmente la condición de periodicidad*; *no paga energía
  cinética* → *ni tiene energía cinética*) and 25.2 (*la población del estado a es despreciable*; *está … por
  encima*), and “X eV más arriba” for an energy → *por encima* (text “de más arriba” and diagram positions kept). Kept
  as natural Spanish: *cuesta energía*, *merece confianza*, *el precio* of computing time (20.3, 20.4), *gana* in the
  sense “wins” (25.1 dice), *vive* for a lifetime.
- **Caption pass**: 121 of 134 captions rewritten by the rules (13 already met them); finding sentences unchanged
  except L12; every `\val`, `\SI`, `\ref`, math span and digit run checked unchanged per caption by script; no
  semicolon left outside a first sentence; long sentences split (a few list sentences stay at 26–30 words counting
  symbols). The 17.6 caption was passed too; the English carry-over rewrites it.

## Gates

Built and gated as `es_v211b_ch14` and four group jobs (`build_es.ps1 -Chapters 15,16,17 -Job es_v211b_ch15_16_17`,
then `gate_es.ps1` with the same arguments; one build at a time). The HTML run of `es_v211b_ch21_22_23` hung
(latexmlc at zero CPU, stopped by the orchestrator at 14:52); rerun with `-NoPrint -Reuse`, then gated. All checks:
PDF/UA-2, axe 0 violations, reflow 0 FAIL, numbers, numbering, 0 English fallbacks, English left 0 hits, Spanish pass
0 problems, 0 overfull boxes. Evidence: `translations/es/build/gate/es_v211b_*`.

| Job | Gate |
| --- | --- |
| es_v211b_ch14 | PASS |
| es_v211b_ch15_16_17 | PASS |
| es_v211b_ch18_19_20 | PASS |
| es_v211b_ch21_22_23 | PASS (HTML rerun) |
| es_v211b_ch24_25 | PASS |
| es_v211b_ch26_27 | PASS |

**Pages** (chapter body; before = the 2.1 chapter builds `es_fixNN.pdf`): 14: 22 → 22, 15: 19 → 19, 16: 17 → 17,
17: 19 → 19, 18: 20 → 20, 19: 22 → 22, 20: 23 → 23, 21: 15 → 15, 22: 26 → 27, 23: 16 → 16, 24: 15 → 15, 25: 22 → 22,
  26: 17 → 17, 27: 12 → 12. Only Chapter 22 grew, by one page; the
  cause was not traced (probably float placement after the longer captions).

## Files changed

`translations/es/src/`: ch14_01–04, ch15_01–03, ch16_01, ch16_01_solutions, ch16_02, ch16_03, ch17_01–03, ch18_01,
ch18_02, ch18_02_solutions, ch18_03, ch18_03_solutions, ch18_04, ch19_01, ch19_01_solutions, ch19_02, ch19_03,
ch19_03_solutions, ch19_04, ch20_01–04, ch21_01, ch21_01_solutions, ch21_02, ch21_03, ch22_01–03, ch22_04,
ch22_04_practice, ch22_04_solutions, ch22_05, ch23_01–03, ch24_01–03, ch25_01–04, ch26_01, ch26_02, ch26_03,
ch26_03_solutions, ch27_01, ch27_02 (all `.tex`); `translations/es/strings/ch16_01.py`, `ch23_01.py` (one long
description each); `work/v211/changelog/ES-B.md`; this report.

## For OS

- Two possible calques left alone because they are titles (titles go to OS): 24.3 “Cómo se olvida un pulso” and the
  example title “¿Con qué velocidad olvida un pulso la sustancia gris?”.
- The carry-over will meet these Spanish edits in 16.1 (the split sentence), 17.2 (Fig. 17.6 caption), 18.2 (Fig.
  18.2 caption, N16) and 27.1 (S21 next to T09).
