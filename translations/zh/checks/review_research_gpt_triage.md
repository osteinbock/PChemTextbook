# Triage of ChatGPT's review of the Chinese research (2026-11-26, orchestrator)

Suggestions only (CLAUDE.md rule 3). Each point is checked against its source by the revision agent before anything
changes. All changes go into one revision, `style_zh.md` 0.2 and the term base, after ChatGPT's comparison with the
rule package arrives. Nothing here blocks the translators, who are on hold anyway.

| # | Point | Verdict | What changes in 0.2 |
| --- | --- | --- | --- |
| 1 | GB 3101 and GB 3102.8 are now recommended standards (GB/T), not mandatory | Accept if the official registry entry confirms it (link given) | Citations read GB/T; the authority order in the rule file follows (the national standard stays the first authority for names and symbols, as a recommended standard) |
| 2 | CY/T 154—2017 (Chinese publications with embedded English) is missing | Accept after opening the standard | Rules on English inside Chinese text (punctuation inside English, spacing, italics for English titles, font matching) cite it; differences from the current rules are listed |
| 3 | Make scientific distinctions binding: 活化能 as the Arrhenius quantity (can depend on T, can be negative) apart from 能垒 / 势垒高度 / 阈能; "slow step" not automatically 速率控制步骤; 反应进度 / 反应进程; measured / fitted / evaluated / recommended | Accept; this is the fidelity rule's job | Term-base rows and traps for each pair, and a fidelity-rule line; the agricultural definition of 活化能 is not used as evidence |
| 4 | Digit grouping: `group-minimum-digits=5` alone also groups decimals | Documentation gap only: `strings_zh.py:208` already sets `group-digits=integer` (checked by the parent session) | The rule file says so; the smoke test adds 8.314462618 and 12345.67890 |
| 5 | Keep bar and the English quantities; 1 bar = 100 kPa at first use; any change of unit goes through the value system | Matches question A5 option (b) in substance | Left to OS (A5) |
| 6 | Chinese math speech is untested; NVDA's MathCAT may offer only Traditional Chinese (zh-TW) and fall back to English | Accept as a test to run, not as a finding: this machine has no Mandarin voice, so the test goes to the native reader's session next week (record NVDA/MathCAT version, voice, settings, reader; a fraction, a negative exponent, a formula, a compound unit) | A test item in `questions_zh.md` Part B; the rule file stops calling the fallback harmless |
| 7 | Evidence labels: some "high" labels exceed the stated criteria; record confidence, authority checked, field and independent usage separately | Partly: the term base already separates "approved" and "verified"; relabel rows whose evidence does not meet the stated criterion, and keep a retrievable entry or edition for normative choices | Status corrections where the criterion fails; no new columns unless the blind check shows a pattern |
| 8 | Typography acceptance at reading size (body size, leading, captions, mixed-font matching); protect code, URLs, DOIs, software versions (`1.11`), reference identifiers from punctuation and spacing transformations; keep short references and quantities together across lines | Accept; the version-number point is the same defect found in the German and Spanish 2.1.1 (Psi4 "1,11") | A protected-strings rule in the rule file; the build checker checks typography at print size and the line-break rules for references and quantities |

Also from the review, for the native reader: put the Arrhenius section title, the names of individual constants, the
box name "In practice" and the readability of the typography first in Part B, and drop ordinary phrases that merely lack
a source from the list of open terms.

The pipeline setting `NUMBERS["unit_product"]` is "dot" in `strings_zh.py:48`, while `questions_zh.md` A2 recommends the
space: the setting follows OS's answer to A2 in the revision.
