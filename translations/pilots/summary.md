# Chinese and Indonesian pilots: time, agents and tokens

Computed by `translations/pilots/ledger_pilots.py summary` from `ledger/translations.jsonl` (runs zh-pilot,
id-pilot and the orchestrator's zh-id-pilots). Times US Eastern. API-equivalent cost at claude-opus-5-5 list
prices; the work ran on a subscription. Agent minutes are the sum of each agent's first-to-last transcript time.

## Chinese

| Step | Role | Start | End | Minutes | Tokens (M) | USD |
| --: | --- | --- | --- | --: | --: | --: |
| 1 | norms-research-zh | 09:06 | 09:32 | 26 | 22.6 | 7.57 |
| 2 | term-research-zh | 09:06 | 09:40 | 34 | 27.6 | 9.60 |
| 3 | pipeline-zh | 09:06 | 09:48 | 42 | 51.1 | 15.73 |
| 4 | decider-zh | 09:40 | 10:02 | 22 | 12.6 | 6.86 |
| 5 | verifier-zh | 10:02 | 10:17 | 14 | 4.9 | 2.23 |
| 6 | reviser-zh | 10:49 | 11:05 | 16 | 22.8 | 7.85 |
| 7 | translator-zh-10.4 | 11:13 | 11:45 | 32 | 27.9 | 9.46 |
| 8 | translator-zh-front | 11:13 | 12:14 | 62 | 31.1 | 14.06 |
| 9 | wiring-zh | 11:46 | 12:05 | 20 | 7.3 | 2.69 |
| 10 | checker-zh | 12:06 | 12:18 | 13 | 14.3 | 5.75 |
| 11 | build-checker-zh | 12:06 | 12:19 | 13 | 16.0 | 5.36 |
| 12 | fixer-zh | 12:19 | 13:02 | 42 | 37.5 | 11.13 |
| 13 | fixer2-zh | 13:44 | 14:15 | 31 | 35.8 | 10.71 |
| | **13 agents** | 09:06 | 14:15 | 367 | 311.5 | 109.00 |

## Indonesian

| Step | Role | Start | End | Minutes | Tokens (M) | USD |
| --: | --- | --- | --- | --: | --: | --: |
| 1 | norms-research-id | 09:06 | 09:34 | 28 | 21.3 | 6.93 |
| 2 | term-research-id | 09:06 | 10:03 | 57 | 40.8 | 13.08 |
| 3 | pipeline-id | 09:06 | 09:59 | 53 | 75.8 | 21.69 |
| 4 | decider-id | 10:03 | 10:23 | 20 | 10.1 | 6.15 |
| 5 | verifier-id | 10:23 | 10:43 | 20 | 7.8 | 2.97 |
| 6 | reviser-id | 10:49 | 11:10 | 22 | 22.6 | 7.74 |
| 7 | translator-id-10.4 | 11:13 | 11:45 | 32 | 28.1 | 10.95 |
| 8 | translator-id-front | 11:13 | 11:40 | 28 | 27.2 | 8.80 |
| 9 | wiring-id | 11:46 | 12:18 | 32 | 9.6 | 3.97 |
| 10 | checker-id | 11:46 | 11:59 | 13 | 14.4 | 5.78 |
| 11 | build-checker-id | 12:19 | 12:35 | 16 | 21.7 | 6.79 |
| 12 | fixer-id | 12:35 | 12:58 | 23 | 18.7 | 5.64 |
| 13 | fixer2-id | 13:44 | 14:03 | 19 | 9.9 | 4.10 |
| | **13 agents** | 09:06 | 14:03 | 361 | 308.0 | 104.59 |

## By role (both languages)

| Role | Agents | Agent minutes | Tokens (M) | USD |
| --- | --: | --: | --: | --: |
| norms-research | 2 | 53 | 43.8 | 14.50 |
| term-research | 2 | 90 | 68.4 | 22.68 |
| pipeline | 2 | 95 | 126.9 | 37.42 |
| decider | 2 | 42 | 22.6 | 13.01 |
| verifier | 2 | 34 | 12.7 | 5.20 |
| reviser | 2 | 38 | 45.5 | 15.59 |
| translator | 4 | 154 | 114.3 | 43.27 |
| wiring | 2 | 52 | 16.9 | 6.66 |
| checker | 2 | 25 | 28.7 | 11.53 |
| build-checker | 2 | 29 | 37.7 | 12.15 |
| fixer | 2 | 65 | 56.2 | 16.77 |
| fixer2 | 2 | 50 | 45.7 | 14.81 |

## Totals

- Agents: 26 (13 Chinese, 13 Indonesian), 12.1 agent hours, 620 M tokens, $213.59.
- Orchestrator: 09:04 to 13:10, 247 min wall clock, 38 M tokens, $11.23.
- Whole pilot pair: $224.82 API-equivalent.
