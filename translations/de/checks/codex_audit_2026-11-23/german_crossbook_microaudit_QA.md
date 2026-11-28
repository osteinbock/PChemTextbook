# Adversarial QA of the cross-book German micro-audit

QA target: `review-workspace/german_crossbook_microaudit.md`  
Current German source: `translations\de`  
Deduplication references:

- `OpenPChem_German_Language_Audit_for_Claude_2026-11-23.md`
- `german_deep_pass_ch19_27_global.md`

## Verdict

Of the original **11 retained groups / 16 concrete occurrences**:

- **5 groups / 9 occurrences: KEEP**;
- **1 group / 1 occurrence: MODIFY** (retain, but improve its replacement);
- **5 groups / 6 occurrences: DROP**.

The final new queue is therefore **6 high-confidence groups covering 10 concrete occurrences**. Three dropped literal-label groups are valid defects but exact duplicates of the late/global deep report. Both `liest sich` groups are dropped on linguistic merit: in explanations of formulas, schemas, and notation, `sich lesen`/`sich als ... lesen` is established and understandable German, not an objective calque that warrants a high-confidence correction.

## Group-by-group decisions

| ID | Location | Decision | Adversarial finding | Final replacement if retained |
|---|---|---|---|---|
| E01 | `src/ch08_03.tex:243–245` | **KEEP — error, high confidence** | `den Anteil einhalb` is not a standard standalone fractional expression. The surrounding caption already uses mathematical notation, and `$1/2$` is exact and LaTeX-safe. No exact duplicate was found in either exclusion report. | `den Anteil $1/2$` |
| E02 | `src/ch25_03.tex:403–404` | **KEEP — should-fix, high confidence** | In formal German physics prose the spin quantum number is conventionally written numerically. Standalone `einhalb` directly mirrors English “spin one half” and is inconsistent with the surrounding mathematical notation. | `Protonen mit dem Spin $1/2$` |
| E03 | `src/ch25_03_solutions.tex:110–112` | **KEEP — should-fix, high confidence** | Same current standalone-number defect as E02. The replacement changes no scientific content. | `Protonen haben den Spin $1/2$` |
| E04 | `src/ch25_04_solutions.tex:59–61` | **MODIFY — retain as should-fix, high confidence** | The defect is real, but `je $1/2$ für jede ...` remains redundant and slightly stiff. A finite clause is clearer and preserves that each rotational axis contributes one half to the exponent. | `Ein nichtlinearer Rotor hat $q_\mathrm{R}\propto T^{3/2}$, also ist $n=\frac{3}{2}$, wobei jede seiner drei Rotationsachsen $1/2$ beiträgt.` |
| L01 | `strings/ch02_01.py:23–27` (four labels) | **KEEP — error, high confidence** | All four phrases reproduce literal arrow text. Without quotation marks, especially `mit am System verrichtete Arbeit`, nominative/accusative label morphology follows dative `mit` and the syntax is broken. Curly German quotation marks are safe inside the Python string. No exact duplicate was found. | Retain the original proposal: quote the complete four labels `„Wärme hinein, q > #0“`, `„Wärme heraus, q < #1“`, `„am System verrichtete Arbeit, w > #2“`, and `„vom System verrichtete Arbeit, w < #3“`. |
| L02 | `strings/ch23_01.py:60–61` | **DROP — exact duplicate** | The quotation-mark correction is warranted, but `german_deep_pass_ch19_27_global.md` already reports this exact location and replacement (`mit „sichtbar“ beschriftet`). It must not enter the final queue twice. | — |
| L03 | `src/ch17_03.tex:102–103` (two labels) | **DROP — exact duplicate** | Both corrections are warranted, but the global deep report already contains separate findings for lines 102 and 103 with the same replacements (`„erwartet“`, `„beobachtet“`). | — |
| L04 | `src/ch23_03.tex:104` (two labels) | **KEEP — should-fix, high confidence** | `schnell` and `Laser, langsam` are literal diagram text. Quotation marks are needed to delimit the adjective and the comma-containing label; no exact duplicate was found. | Retain the original proposal: `mit der Beschriftung „schnell“` and `mit der Beschriftung „Laser, langsam“`. |
| L05 | `src/ch27_01.tex:85–87` | **DROP — exact duplicate** | The correction is valid, but the global deep report already contains this exact location and replacement (`mit „Produkte“ beschriftet`). | — |
| R01 | `src/ch09_01.tex:57–60` | **DROP — acceptable German** | `Das Zellschema ... liest sich so:` is a normal way to introduce how notation is read or expanded. `wird so gelesen` is also possible, but it is an optional register change, not a high-confidence correction. | — |
| R02 | `src/ch17_03.tex:320–322` | **DROP — acceptable German** | In technical exposition, a formula or term symbol can idiomatically `sich als ... lesen`. The sentence is grammatical and unambiguous. `steht für` is a stylistic alternative and slightly shifts the relation from reading/decoding to denotation. | — |

## Final retained queue

| Family | Groups | Concrete occurrences |
|---|---:|---:|
| Standalone `einhalb` | 4 | 4 |
| Literal labels around `beschriftet` | 2 | 6 |
| Calqued `liest sich` | 0 | 0 |
| Clear `weder ... noch` agreement errors | 0 | 0 |
| **Total** | **6** | **10** |

## Duplicate and safety checks

- Exact duplicates of the existing consolidated report among the final retained queue: **0**.
- Exact duplicates of `german_deep_pass_ch19_27_global.md` among the final retained queue: **0**.
- Dropped as global-report duplicates: **L02, L03, L05** (three groups, four occurrences).
- Retained replacements that change scientific meaning: **0**.
- Retained replacements that break the surrounding LaTeX/Python quoting: **0**.
- Source files changed under `OpenPChemTextbook2026`: **0**.

