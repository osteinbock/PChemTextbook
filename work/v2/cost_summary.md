# Version 2: cost and time by stage

Computed by `work/v2/ledger_backlog.py` on 2026-11-22 from the transcripts of the version 2 orchestrator's
session and its 205 subagent transcripts (children of chapter leads, triage agents and readers included).
API-equivalent cost at claude-opus-5-5 list prices (`tools/token_usage.py`); the work ran on a subscription.
The two non-Opus agents (the Sonnet extraction and one Haiku lookup) are priced at Opus rates too, which
overstates them by at most a few dollars. Elapsed is first start to last end of the stage (agents overlap);
agent hours is the sum over its agents. Not included: the German translation sessions and this release session.

| Stage | Agents | API-equivalent cost (USD) | Elapsed (h) | Agent hours |
| --- | --: | --: | --: | --: |
| extraction | 1 | 1 | 0.1 | 0.1 |
| triage and decisions list | 18 | 103 | 0.5 | 3.7 |
| images | 5 | 24 | 10.9 | 1.4 |
| infrastructure and rule files | 5 | 53 | 2.7 | 3.5 |
| sample loop (Section 2.1) | 6 | 13 | 0.7 | 0.9 |
| chapter leads with their checkers | 148 | 1077 | 9.9 | 88.7 |
| book-wide pass | 2 | 31 | 1.3 | 1.5 |
| release checks | 2 | 3 | 6.0 | 0.1 |
| cross-chapter readers | 7 | 45 | 0.3 | 1.4 |
| fixes after readers and OS | 11 | 49 | 4.7 | 4.5 |
| all subagents | 205 | 1399 | 18.2 | 105.8 |
| orchestrator (610 requests) | 1 | 83 | 20.1 | |
| **version 2 total** | | **1482** | | |

Agents from 2026-11-21 20:02 to 2026-11-22 14:16 ET. Builds, audits and merges ran in the orchestrator itself.
