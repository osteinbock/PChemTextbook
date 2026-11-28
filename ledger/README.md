# Ledger

One JSON object per line in `ledger/<run>.jsonl` (for the pilot: `ledger/pilot.jsonl`), written
by the orchestrator after each step. This is the raw data for the paper's cost, time and
quality numbers; the process diary tells the story around it.

| Field | Meaning |
| --- | --- |
| `run` | run name, for example `pilot-2.2` |
| `step` | 0 packet, 1 writer, 2 seeding, 3 checker, 4 editor, 5 build, 6 editor-in-chief |
| `role` | packet, writer, science, numbers, style, pedagogy, build, editor, editor-in-chief |
| `model` | model ID, for example `claude-opus-5-5`; `human` for the editor-in-chief |
| `start`, `end` | ISO 8601 times, US Eastern |
| `wall_minutes` | elapsed minutes |
| `tokens` | total tokens reported for the agent (input + output), or null for humans |
| `rule_hashes` | SHA-256 of every rule file and role file used (`tools/hash_rules.py`) |
| `outputs` | files produced |
| `flags` | for checkers: count by severity; for the editor: accepted, rejected, deferred |
| `seeds_caught` | for checkers, filled in after the run: which planted errors they flagged |
| `notes` | anything unusual (a crash, a retry, a blocked tool) |
| `api_equivalent_usd` | cost of the step at API list prices (`tools/token_usage.py`) |

## Measuring token use and cost

- `python -I tools/token_usage.py --since <ET time> --until <ET time> --label "<what>"` reads the
  session transcript (the newest session of this project folder, or the one named in the
  environment variable `OPCHEM_SESSION`) and all its subagent transcripts, counts each API
  request once, and splits
  tokens into input, output (thinking included), cache reads and cache writes, priced at
  claude-opus-5-5 list rates (input $4, output $20, cache read $0.20, cache write $5 for 5
  minutes or $8 for 1 hour, per million tokens; from the claude-api reference, cached
  2026-11-03). Run it after every step; record the result in the run's ledger line.
- On the Max plan the work is covered by the subscription; the dollar figure is what the same
  work would cost through the API. Also record the plan's usage card (5-hour and weekly
  percent) at the start and end of each run.
- `ledger/costs.jsonl` holds the preparation-phase costs (design, tests, figures) measured
  this way.
