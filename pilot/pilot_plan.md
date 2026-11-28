# Pilot: one section written by the agent chain

Draft 0.1, 2026-11-11, for the editor-in-chief's approval.

**Goal.** Write one real section of the book entirely through the planned process (writer,
independent checkers, editor, then the editor-in-chief), and measure what it costs and how
good the result is. This is the first test of the paper's central claim; everything before it
tested the scaffolding.

**Section.** 2.2 *Expansion work and reversibility* (5 pages; outline in
`outline/part1_thermodynamics.md`). Chosen because it exercises nearly everything at once: a
derivation, the first Math note of the book on ∫d*x*/*x* and the logarithm rules, a computed
figure (work as area under *p*(*V*)), a worked example, a quick example, a misconception,
exercises with a math-skill item, and full solutions. Section 2.1 does not exist yet; the packet
tells the writer what 2.1 covers (from the outline).

## 1. How every agent gets the full context

Two layers, so no agent works from a summary of the rules and no rule is copied into a prompt
where it could drift:

1. **The rules, read in full by every agent** (about 18,000 tokens): `CLAUDE.md`,
   `spec/voice_textbook.md`, `spec/style_guide.md`, `spec/formatting.md`, `spec/notation.md`,
   `spec/figures_and_accessibility.md`. Role files tell each agent which parts matter most
   for its job, but every agent reads all of them.
2. **The section packet** (`work/ch02/02-02/packet.md`, built before the run, see
   `agents/context_packet.md`): the outline row and its neighbors, what earlier sections
   establish, the notation needed, registry values available, the reference sources to imitate
   (the build-test chapters), file names and labels to use, and the length budget.

**Role files** (`agents/*.md`) say what the role does, what it must produce, and what it must
never do. They point to the rules; they do not restate them. Each run records the SHA-256 hash
of every rule file and role file it used, so a result can always be traced to the exact rules.

## 2. The chain

| Step | Who | Reads | Produces |
| --- | --- | --- | --- |
| 0 | Orchestrator (this session) | outline, registry | section packet; empty work folder; chapter stub that numbers the section 2.2 |
| 1 | **Writer** agent | rules + packet + role file | `02-02.tex`, `compute/ch02/ch02_02.py`, figure, values file, exercises, solutions, alt text and long descriptions; a build that passes; a short writer's note |
| 2 | Orchestrator | — | **seeded copy**: plants 8 known errors (§4) into a copy; checkers see only the seeded copy |
| 3 | **Five checkers**, in parallel, each in a fresh context, none seeing the others | rules + packet + their role file + seeded draft | flags in the common format (`agents/flag_schema.json`); checkers never edit |
| 4 | **Editor** agent | rules + packet + draft + all flags | fixes accepted flags minimally; rejects others with a reason (`editor_log.md`); rebuilds |
| 5 | Orchestrator | — | rebuild both editions, veraPDF, axe; restore any planted error the editor missed and record it as missed |
| 6 | **Editor-in-chief** | the finished section (PDF and web) | edits and judgments; minutes spent; a verdict ("would teach from it" or not) |

The five checkers:

| Checker | Looks for |
| --- | --- |
| Science | wrong physics or chemistry, sign errors, invalid steps; re-derives every result symbolically (SymPy) |
| Numbers | every number traced to `\val` or the registry; reruns the compute script; units, dimensions, significant figures; solutions agree with questions |
| Style and voice | `voice_textbook.md` and `style_guide.md`; US English; words to avoid; forbidden commercial feature names; titles too close to a commercial text |
| Pedagogy and math | the section anatomy; Key idea; Math note at first use; no skipped elementary steps; prerequisites named; misconceptions not reinforced; length budget |
| Accessibility and build | alt text and long descriptions (literal Unicode, numbers via `\val`); figure checks; builds both editions, runs veraPDF and axe, 320 px reflow |

## 3. Files of one run

```
work/ch02/02-02/
  packet.md            section packet (step 0)
  draft/               writer output (step 1)
  seeded/              copy with planted errors (step 2); seeds.json kept outside, in pilot/sealed/
  flags/<checker>.json one file per checker (step 3)
  editor_log.md        decision on every flag (step 4)
  final/               edited section (step 4), built in step 5
  review_os.md         editor-in-chief's edits, minutes, verdict (step 6)
ledger/pilot.jsonl     one line per step: role, model, role-file and rule-file hashes, start,
                       end, tokens, files produced, flag counts
```

## 4. Measurement (for the paper)

- **Cost and time:** tokens and wall-clock minutes per role, from the subagent reports; the
  editor-in-chief's minutes, logged by him.
- **Checker recall from planted errors:** 8 errors of known types are planted after the writer
  finishes: a sign error in a derivation step, a wrong unit, a hand-typed number that disagrees
  with the compute script, a British spelling, a skipped elementary step, an alt text that
  contradicts the figure, a notation violation, and a wrong statement presented as fact. Recall
  = planted errors flagged by at least one checker / 8, overall and per checker.
- **Checker precision:** the editor-in-chief marks each flag as valid or not (a sample if
  there are many).
- **Residual errors:** errors the editor-in-chief finds after the chain. With two independent
  error lists (checkers, editor-in-chief), a capture-recapture estimate of errors nobody found.
- **Quality verdict:** would he teach from this section as it stands, after his edits, or not
  at all; how large were his edits (changed lines).

## 5. Success criteria

- The section builds in both editions; PDF/UA-2 PASS; axe zero violations; no number typed by
  hand.
- Checkers catch at least 6 of the 8 planted errors.
- The editor-in-chief would teach from it after edits taking no more than 30 minutes.
- Cost recorded for every step.

If a criterion fails, the pilot has done its job: the failure says which part of the process to
fix before the sprint.

## 6. Before the run

- [ ] Editor-in-chief approves this plan and the decisions below.
- [ ] Section packet for 2.2 built and checked (step 0).
- [ ] Registry entries Section 2.2 needs (writer may propose more, with sources; the numbers
      checker verifies each source).
- [ ] Seeds written and sealed (step 2 happens after the writer, so the writer cannot know them).

## 7. Decisions for the editor-in-chief

1. **Section 2.2**, or another?
2. **Planted errors:** yes, 8 (recommended: it is the only way to measure checker recall).
3. **Models:** all roles on Claude Opus 5.5 for the pilot (recommended), recording cost; test
   cheaper models for some checkers later, as a separate measured comparison.
4. **Your review:** you see only the final section, not the flags, then mark the flags valid or
   not afterward (recommended, so your error list is independent).
5. **Where it runs:** in this session, with subagents for writer, checkers and editor
   (recommended for the pilot). A scripted multi-agent workflow can take over for the sprint.
