## Audit methodology and provenance

### Request and authorization

The user asked for a comprehensive audit of the **current German edition**, not a scientific re-review. The requested checks covered grammar, syntax, agreement, idiom, mistranslation and false friends, translationese, terminology and register, punctuation, compounds and hyphenation, residual English, and user-facing figure/interface labels. Findings had to be verified against the live source after the 2026-11-22 flags and fixes, with exact file and 1-based line, current wording, proposed replacement, rationale, and a distinction between objective defects and optional polish. Matching English was to be consulted only when needed to establish intended meaning. The authorization was strictly read-only for `OpenPChemTextbook2026`: no source edit, rename, deletion, generation, or implementation was permitted; only Markdown audit artifacts under `~/Documents\New project` were authorized.

### Team and division of work

The audit used **one coordinator and three subagents**—four Codex agents in total. The primary assignments were deliberately nonoverlapping:

| Role | Primary assignment | Later phases |
|---|---|---|
| Coordinator | Decompose the corpus, maintain the authorization boundary, integrate and deduplicate reports | Initial consolidation, cross-book adjudication, final pruning and assembly |
| Subagent 1 | Chapters 00–09, including opener/main/practice/solution TeX and early chapter strings | New-findings-only deep pass and adversarial verification |
| Subagent 2 | Chapters 10–18 and their chapter strings | Paragraph-level deep pass, then adversarial QA of proposed findings and replacements |
| Subagent 3 | Chapters 19–27, all front matter and backmatter, late/global strings, and relevant user-facing style labels | Adversarial QA of the initial reports, then a late/global deep pass and recurring-pattern checks |

No per-agent model or reasoning-effort override was used. The agents shared the same read-only source corpus and wrote separate report artifacts, allowing the coordinator to compare locations, remove duplicates, and reject edits that were merely stylistic or risked changing scientific meaning.

### Audit phases

1. **Primary band audits.** Each chapter-band agent reread its assigned current TeX files. User-visible Python string values were audited separately from English keys, comments, identifiers, and extraction scaffolding. The Chapters 19–27 assignment also covered all six frontmatter files, four backmatter modules, `opchem-de.sty`, the German style specification, the locked termbase, and current build/editorial flags.
2. **Initial consolidation and adversarial review.** The first reports were merged by exact current location. A separate adversarial pass checked whether any proposed replacement was unnecessary, scientifically unsafe, LaTeX-unsafe, duplicated, or overstated in severity.
3. **Deep second passes.** All three chapter bands were reread for **new findings only**. These passes searched systematically for siblings of known defects: ambiguous pronouns, English absolute or independence constructions, missing reflexive `sich`, dangling modifiers, malformed factor/unit/proportional phrasing, display-sentence brackets, compound and hyphen inconsistencies, literal-label syntax, and recurrent agreement errors.
4. **Cross-book micro-audits and final pruning.** Targeted whole-corpus searches tested recurring families across TeX, strings, and backmatter. Candidate hits were reopened in context, checked against the controlling style/termbase and English where necessary, and deduplicated against the consolidated queue. The governing-case review of mathematical `mal`, for example, retained true mismatches but rejected grammatical datives governed by `gleich`, `von`, `zu`, or `proportional zu`.

### Coverage

Artifact-backed coverage records show:

- all **339 TeX files** under `translations/de/src` (**68,652 physical lines**): the three agents read all 337 content files, and the two infrastructure files were checked separately;
- all **102 German string modules** (**8,032 physical lines**), with only rendered/user-visible German treated as translation copy;
- all **four backmatter Python files** (**1,737 physical lines**);
- the **175-line German style overlay** and its user-facing labels;
- the locked German style guide and termbase, current fixes/flags, and matching English passages where meaning required confirmation.

The band totals recorded in the primary reports were 127 TeX files/24,641 lines for Chapters 00–09, 102/22,372 for Chapters 10–18, and 108/21,247 for Chapters 19–27 plus front matter. This was a language and translation audit. It did not conduct a fresh science, rendered-PDF, layout, or automated accessibility review, except that proposed wording was rejected when it would unmistakably alter scientific meaning.

### Model and tool disclosure

The runtime identifies the auditing system only as **Codex in the GPT-5 family**. The exact deployment/model identifier and the reasoning-effort setting were not exposed to the agents, and no overrides were supplied. Per-agent and aggregate token counts were likewise not exposed; none are estimated here.

A brief local experiment with **Ollama `llama3:8b`** was attempted and then abandoned. It was not used as an adjudicator or evidentiary source, and **no retained finding, replacement, severity judgment, coverage claim, or conclusion depends on it**.

### Verifiable timing evidence and its limits

All times below are local America/New_York time (`UTC−05:00`). They are reported only where supported by a report’s explicit metadata or by the artifact’s filesystem timestamp.

| Evidence | Timestamp or interval | What it does—and does not—show |
|---|---|---|
| Earliest audit artifact in the output folder, `german_audit_ch19_27_frontback.md` | created **2026-11-23 20:37:55** | Earliest visible report-file creation, not the start of reading or reasoning |
| Primary report artifacts | created/written from **20:37:55 through 20:51:46** | Output-production window for the initial band/string reports; agents worked concurrently |
| Initial consolidated artifact | created **20:54:55**, last written **20:58:23** | File assembly timestamps, not full consolidation labor time |
| Chapters 10–18 deep pass | first explicitly captured in-pass time **21:10:30**; explicitly captured review end **21:19:36** | An observed interval of **9 minutes 6 seconds**; it excludes work before the first captured timestamp and is not the full pass runtime |
| Chapters 10–18 adversarial QA | completion recorded **21:28:29** | Completion timestamp only |
| Cross-book micro-audit | completion recorded **21:34:54** | Completion timestamp only |
| Chapters 00–09 QA/deep artifacts | QA completion **21:37:15**; deep-pass completion **21:39:55** | Artifact/report completion times, not full elapsed runtimes |
| Chapters 19–27/global deep pass | review end recorded **21:41:26**; report last written **21:41:29** | End/write evidence only |

The filesystem timestamps therefore give a visible audit-artifact window of **1 hour 3 minutes 34 seconds** from 20:37:55 to 21:41:29. That interval must **not** be presented as total audit runtime: work began before the first report was created, agents ran in parallel, file creation and last-write times measure artifact production rather than reading/reasoning, and final integration continued afterward. Full per-agent and overall elapsed wall times were not exposed and are not estimated.

### Read-only compliance

The audit reports consistently record zero writes under `OpenPChemTextbook2026`. All deliverables were Markdown reports in the separate output directory. The resulting consolidated queue is therefore an editorial handoff, not an implemented patch; any source correction requires a later, explicit write authorization.

