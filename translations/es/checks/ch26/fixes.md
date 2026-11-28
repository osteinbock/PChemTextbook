# Chapter 26 fixes (Spanish edition)

- **Fixer:** Spanish fixer (role `agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- **Date:** 2026-11-24.
- **Input:** `checks/ch26/check_flags.md` (E1–E26) and the orchestrator's rulings on its "for OS" items 1 and 2.
- **Method:** Python scripts (exact string replacement, one match required), then each replaced sentence read once.

## Flags

| Flag | Where | Result |
| --- | --- | --- |
| E1 | 26_01:22 | applied (*todo lo que puede medirse*) |
| E2 | 26_01:309 | applied (*solo de forma despreciable*) |
| E3 | 26_03:100 | applied (*en un valor*) |
| E4 | 26_03:207 | applied (*en un valor igual*) |
| E5 | 26_01:369 | applied (*desde la energía del par separado*) |
| E6 | 26_01:381 | applied (*una temperatura que ahora podemos atribuir*) |
| E7 | 26_01_practice:41–42 | applied (causation now unambiguous) |
| E8 | 26_01_practice:72 | applied (*un solo factor*) |
| E9 | 26_01:21 | applied (*en relación con su media*) |
| E10 | 26_02:359 | applied (*sus medidas de la capacidad calorífica*) |
| E11 | 26_02:385 | applied (*disposiciones … permitidas por*; agrees with *disposiciones*) |
| E12 | 26_02:286 | applied (*alargamiento*) |
| E13 | 26_02:220 | applied (*cuantifica*) |
| E14 | 26_02_practice:61–62 | applied, both parts (two sentences; only the vibrational temperatures keep v=0) |
| E15 | 26_02_solutions:135 | applied (*que el D₂*) |
| E16 | 26_03:264; 26_03_solutions:41–42 | applied, both parts (*en el que se encuentra*) |
| E17 | 26_03:278 | applied (*expresada con una precisión de*) |
| E18 | 26_03:315; strings/ch26_03.py (s263-f1-alt) | applied, both parts (*línea*) |
| E19 | 26_03:304 | applied (*en qué punto*) |
| E20 | 26_03:452 | applied (*hacen luego que K quede por debajo de*) |
| E21 | 26_03_solutions:63 | applied (*el recuento se queda corto*) |
| E22 | 26_03_solutions:133 | applied (*supera a la cantidad que daría el emparejamiento al azar*) |
| E23 | strings/ch26_02.py (s262-fig-alt) | applied, both parts (153 characters with placeholders) |
| E24 | 26_03:259, 268 | applied, both parts |
| E25 | 26_01:322–323 | applied in the orchestrator's form: *la “Nota de matemáticas”* (not *el recuadro “…”*) |
| E26 | 26_01:233 | applied (*cobre masivo*) |

Not applied: none.

## Orchestrator rulings

1. **rms spread** (for OS 1): Chapter 12 convention, *raíz de la dispersión cuadrática media*. Six places:
   26_01:9, 26_01:119–120 ("por su raíz cuadrada, la raíz de la dispersión cuadrática media ΔE_rms"),
   26_01:185 caption (*Las raíces de las dispersiones cuadráticas medias relativas*), 26_01:201 (Example 26.1),
   26_01_practice:40, strings/ch26_01.py s261-fig-long (*una raíz de la dispersión cuadrática media relativa*).
   Plain *dispersión* and *dispersión relativa* elsewhere unchanged.
2. **Box names in quotation marks:** E25 as above; no other box name in running text in Chapter 26.

## "Así que" varied

74 occurrences before (E24 replaced 2). 33 more replaced by *de modo que* or *por lo que*, chosen where two
stood close together or in the same paragraph: 26_01: 143, 210, 310, 323; 26_01_solutions: 7, 23, 46, 56, 102,
123, 128; 26_02: 238, 315, 414; 26_02_solutions: 42, 87, 112; 26_03: 63, 108, 208, 281, 289, 344, 408, 430, 448;
26_03_solutions: 13, 53, 60, 88, 92, 106, 128. 39 remain (26.1 text 5, 26.3 text 10).

## Build and gate

Build `es_fix26` (slot 2): PDF and HTML built, 0 English fallbacks, 0 overfull boxes in `es_fix26.log`; one LaTeXML
MathParser warning at ch26_03.tex:377 (not a line these fixes touched). Gate `es_fix26` passed, all 7 checks:
veraPDF PDF/UA-2 PASS (/Lang es); axe 44 runs, 0 violations, 0 pages wider than 320 px (reflow FAIL 0, OVERHANG 0);
numbers_es 10 files, 0 problems; labels_es 54 labels, 0 differ; English fallbacks 0; English left 0.
`collisions_es.py es_fix26.pdf`: 0 candidates.
