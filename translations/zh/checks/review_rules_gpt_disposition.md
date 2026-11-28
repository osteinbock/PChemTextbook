# Disposition of ChatGPT's two reviews of the Chinese rule package (ZH-R, 2026-11-26)

Reviews: `review_rules_gpt.md` (the rule package, ZH-01 to ZH-10) and `review_research_gpt.md` (the research files,
points 1–8, with the orchestrator's triage `review_research_gpt_triage.md`). Suggestions, not decisions (CLAUDE.md
rule 3): each claim was checked against the files and, where it cites an outside source, against that source. One
revision, 0.2, of `spec/style_zh.md`, `spec/termbase_zh_pilot.md` and `spec/strings_glossary_zh.md`; also
`strings_zh.py`, `strings/common.py`, `smoke/smoke_paragraph.tex`, `checks/questions_zh.md` and the frame wording of
`termwork/verify_sample.md` and `verify_result.md`. The research files themselves are records and were not edited.

**Counts: 19 items; fixed 13, narrowed 5, rejected 1.**

Sources opened for this triage: CY/T 154—2017 (nppa.gov.cn PDF, scanned; pages read as images); the Tsinghua
University Press sample with 戴维孙 (printed p. 55); the Anhui University of Technology journal article page with
库普曼斯定理; the NVDA 2026.1 User Guide (Math settings); the PKU ozone laboratory page (NO3自由基, 硝酸根自由基);
Chinanews and Sina, 2026-11-14 (nine quantities-and-units standards, in force 2028-01-01, identical to ISO/IEC 80000).
Not reachable: the SAMR registry (std.samr.gov.cn and openstd.samr.gov.cn, expired TLS certificate; bypassing it was
not attempted) and the IUPAC Gold Book (HTTP 403).

## Rule-package review (ZH-01 to ZH-10)

| Item | Verdict | What changed, where | Reason |
| --- | --- | --- | --- |
| ZH-01 Standards by edition; GB/T 3102.9-2026 | narrowed | style §0a new (identifier, subject, status, how checked, use); R8, R15–R23 cite GB/T 3101-1993 and GB 3100-1993 by year; term base key: "GB 8-n" = GB/T 3102.8-1993, "GB 9-n" = GB/T 3102.9-1993 (atomic physics), the 2026 part not used | The 2026 release is confirmed by two news reports, the GB/T status of 3101 and 3102 rests on the reviewer's registry entries because the registry would not load here; GB 3100's status stays unclaimed, and the research files are left as records with §0a superseding them |
| ZH-02 R31 against R14 (parentheses) | fixed | R31 rewritten: full-width （） for every parenthesis of a Chinese sentence, including an English term or name; half-width only in math, equation references, item labels and inside English passages; R14 cites CY/T 154 §5.9.2.1 | Confirmed: CY/T 154 §5.9.2.1 sets “高峰论坛”（summit forum） with Chinese parentheses; §5.9.2.2 keeps English parentheses only inside the English passage |
| ZH-03 Evidence status and independence threshold | fixed | Term base head: "verified" defined by four routes (standard item; CNTERM same notion; three institutions in at least two lineages; issuer documentation for license, platform and accessibility words); language model and typeset (WP only) and 11 more rows relabeled "approved; not verified"; 反应进程 kept verified as four institutions in two lineages; R12 states the same threshold | The two WP-only rows broke the stated rule; the CC, GitHub and W3C rows were good evidence outside the old definition, so the definition was widened instead of downgrading them |
| ZH-04 Blind-check frame 157 against 162 | narrowed | `verify_sample.md` and `verify_result.md` state the frame: the 157 locked rows of A–F of term base 0.1; the five G rows (status cells "approved; verified (…)") were outside an exact-text match; result unchanged; G now has an evidence column so its status cells read like A–F | The reviewer's inference is right (A–F = 157, G = 5, checked by script). G was not sampled separately: three of its five rows are no longer locked under the 0.2 definition and the other two (例题, 解) rest on counted sources; no snapshot hash, since the sample list and seed are already in the file |
| ZH-05 Figure 1 scatter sentence | fixed | Glossary §3d: 换算为 k 值时，各测量值相对拟合值的偏差约为 #13%。; phrase kit §5 and term-base scatter row aligned; a row in R46 | The English says "scatter about the line by about x percent in k"; "偏离直线约为 k 的 x%" can be read as a distance on the ln k axis. #13 still used once |
| ZH-06 R46 "runs from … to …" | fixed | R46 row: 延伸到, direction-neutral; 升到/降到 only where the English says rises or falls; phrase kit noted | The generic template added a direction the English does not state; the glossary already had the neutral form |
| ZH-07 Koopmans, Davisson "without any standard Chinese form" | fixed | R49 preamble and item 2: a name not found is "not researched", never "no Chinese form"; term, person and spelling kept apart; questions A3 rewritten | Confirmed: 库普曼斯定理 in the AHUT journal (2021) and 戴维孙 (曾译为戴维逊) next to C J Davisson in the Tsinghua sample, p. 55 |
| ZH-08 R55 HTML emphasis | narrowed | R55 states an output contract (Han upright, Latin italic inside marked spans, math and `\en{}` unchanged; covers `.ltx_font_italic`, `.ltx_emph`, the key-idea container); the CSS change is assigned to the pipeline and checked by the build checker | Confirmed against `postprocess_zh.py`, which sets only the font family; the CSS itself is pipeline code that needs a rendered check, outside this rule revision |
| ZH-09 Cross-references and "SI symbols" | fixed | R2 (R30 → R50), R14 (R40 → R49), R19 (R50 → R58c, term base §E); R17 "Unit symbols as in English", SI and the non-SI units the English uses (bar, L, eV, atm) named apart | All four confirmed by reading the rules; bar and L are not SI units |
| ZH-10 R11 "never addresses the reader" | fixed | R11: no second person added in chapter prose; where the front matter or an instruction addresses the reader, the Chinese keeps who acts and who owns the fork | Confirmed: the instructors' page has the reader make a fork in their own account, and R53 already keeps "your" in one heading |

## Research review (points 1–8) and the triage

| Item | Verdict | What changed, where | Reason |
| --- | --- | --- | --- |
| 1 GB 3101 and GB 3102.8 are recommended (GB/T) | fixed | As ZH-01: citations read GB/T with year; R8: a recommended national standard is still the first authority for names and symbols | The orchestrator's acceptance condition (registry entry) could not be met from here; the GB/T designation is also used by the 2026 news reports for the series |
| 2 CY/T 154—2017 missing | fixed | §0a row; cited in R14 (§5.9.2.1, §5.4.2.2), R28 (§4.2; English book titles in italic, not 《》, §10.1–10.2), R31 (§5.9.2), R32 (§8.1–8.2), R33 (§9.1, §9.4: number and unit not split), R56 (§11.1–11.2), R17 (§12.2.2) | Opened and read (16 pages). Differences from 0.1: R31 (parentheses) and the new italic rule for English titles; the rest agrees with 0.1 |
| 3 Binding scientific distinctions | fixed | R44.5 extended; traps 18 (活化能 / 能垒高度 / 阈能), 19 (慢步骤 / 速控步), 20 (measured / fitted / evaluated / recommended); rows added for barrier height, fitted, recommended; context forms on 活化能, 阈能, 慢步骤 | The English 10.4 defines E_a by d ln k/dT (`eq-ch10-arr-ea`), allows a negative E_a, and links E_a to a barrier only with "roughly" and a one-step scope; it says "slow step", never rate-determining. The Gold Book could not be opened (403), so the term base cites the English equation instead |
| 4 Digit grouping: `group-minimum-digits=5` alone groups decimals | narrowed | R16 documents `group-digits=integer` and where it is written; smoke test extended with 8.314462618, 12345.67890, 1721, a unit product and Psi4 1.11 | No configuration gap: `strings_zh.sisetup()` already writes `group-digits=integer`. Smoke build: PDF and HTML print 8.314462618 and 12 345.67890 |
| 5 Keep bar; 1 bar = 100 kPa at first use | rejected | none; noted in questions A5 | Already OS's open decision A5, whose option (b) is this proposal; no rule change before he decides |
| 6 Chinese math speech; fallback not harmless | fixed | R58e: tag validity settled, speech untested, fallback not harmless; Part B item 6 lists what to record and the test items (fraction, negative exponent, formula, compound units, percentage, English gloss, a long description) | Confirmed in the NVDA 2026.1 User Guide: MathCAT's languages include Chinese only as zh-TW, and Automatic falls back to English. The word "harmless" was in RN §9, not in the rule file; the rule now says the opposite |
| 7 Evidence labels; separate confidence, authority, field, usage | narrowed | As ZH-03: definition with routes; 13 rows relabeled (10 in A–F, 3 in G); evidence cells name the route; no new columns | The triage limited this to relabeling where the criterion fails; the evidence cell already records authority, field and counts |
| 8 Typography at reading size; protected strings; no split references | fixed | R28a protected strings (code, URLs, DOIs, file names, software versions such as 1.11, standard identifiers, reference labels); R33 ties for references and number–unit pairs; R57a a build-checker item at reading size | Same defect as the German and Spanish 2.1.1 Psi4 "1,11"; no layout setting is changed until the check is made |
| Triage, last paragraph: native-reader priorities | fixed | Part B reordered: whole-text read first, then the section title, the constants' names, 实际应用, typography, math speech; ordinary phrases without a source dropped from the open-terms item | As triaged |

## Also from the rules review, not numbered

- Native-reader session (its points 1–5): whole-text reading, the high-visibility choices, NO₃ in context (三氧化氮 or
  NO₃ 自由基, both forms on the PKU laboratory page, which was opened), typography and speech: all in Part B (items 1–6,
  11). The 缔合 / 复合 context (N₂O₅ ⇌ NO₂ + NO₃, practice item `prc-ch10-arr-balance`) is noted on the term-base row
  and in Part B item 11.
- "Checks that passed" and "proposals I would not impose": no action.
- Pipeline settings applied in `strings_zh.py` with the revision (they follow R16, R18, R22, R24, R26, R34 and glossary
  §1): unit products "space" (provisional on OS A2), ranges "single", 第 10 章 and 10.4 节 with no-break spaces, the
  section-build title 物理化学：10.4 节（试译版）, part numerals, a one-line cover title, months 11 月 (with the
  typed-number check taught to skip month words). Smoke build and gate rerun: veraPDF PDF/UA-2 PASS, line check 46
  lines 0 bad, axe 88 runs 0 violations, reflow FAIL 0; the gate fails only on the expected English fallbacks (48, down
  from 54) and English left.
