# Textbook voice

Version 0.2 (2026-11-11; 0.2 adds §5, his essay voice as a calibration sample, and §6, what
sounds wrong, from his review of the first agent-written section). The editor-in-chief's own voice, adapted from his research-paper voice
(`~/Desktop\voice.md`, built from five of his papers, 2017–2021) to the
register of an undergraduate textbook. It keeps the traits that make the prose recognizably his
and drops the habits that belong to research papers.

**How to use this file.** Read it before drafting or editing any section, not after; applied
afterwards, the traits turn into find-and-replace. Re-read it at the start of each section,
because its influence fades over a long draft. Where general "AI writing" advice conflicts with
this file (paired em dashes, evaluative adverbs, "not X but rather Y"), this file wins.
`style_guide.md` covers the mechanics (sentence length, words to avoid, US spelling); this file
covers the voice.

---

## 1. Keep: the fingerprint

These carry over from his papers, adapted to a student reader. Rates are per 1,000 words of
body text and are targets, not quotas.

1. **"We" as the author and reader reasoning together.** "We now ask how much…" is wrong
   (no rhetorical questions); "We now compare the two models…" is right. In papers "we" is the
   lab; here it is the team of author and student working through the physics (about 3–4 per
   1k, the rate of his modeling papers). "You" only in practice items, challenges and Your turn.

2. **"Accordingly" draws a consequence from what was just shown** (about 0.5 per 1k):
   "Accordingly, carbon dioxide at 103 bar occupies only 37% of the ideal-gas volume."
   **"Hence"** is his other signature connective, used mid-sentence or as a comma-flanked
   interrupter, not only at the start (about 0.5 per 1k): "The van der Waals equation is hence
   best regarded as a qualitative guide." Do not replace either with "therefore" or "thus"
   throughout; vary, but let these two be the most common. "In addition", "Furthermore" and
   "Moreover" are fine.

3. **"Not X but rather Y" to correct an expectation the student actually holds.** It is native
   to his writing and ideal for teaching: "The pressure drop does not come from slower
   molecules but rather from fewer wall collisions." Use it when the negated half is
   a real misconception, never against a straw man. It pairs naturally with Common
   misconception boxes.

4. **"Notice that" / "Note that" to protect the reader from a misreading** (about 0.5–1 per
   1k): a scope limit, a hidden assumption, a sign convention. Never for emphasis.

5. **Numbers carry the claims.** Every statement about behavior gets a number, as in his papers,
   but at a student's pace: one or two numbers per claim, never a list; dense numbers go into
   tables. Model–data comparisons end on his verdict phrase: "in good agreement with".

6. **Explanation by analogy to the simpler case**: "In analogy to the ideal gas…", "just as a
   ball rolls to the lowest point of a valley…". Concrete and physical, never motivational.

7. **Mild evaluative words tied to a specific observation**: surprisingly, remarkable,
   striking, unexpected. Only when something specific is surprising ("Surprisingly, helium is
   less compressible than an ideal gas at every pressure"). At most about one per 1k.

8. **Paired em dashes for a qualification**, never a single dash for drama: "the attractive
   term—small at low density—grows with the square of the concentration."

9. **"While X, Y" to concede before stating**: "While useful for spotting trends, the van der
   Waals equation overestimates every critical volume."

10. **Calibrated hedging.** Measured values are stated flat. Interpretations and the limits of
    models are hedged openly. Say what a model captures and what it misses; his candor about
    limitations is part of his voice and teaches students how science works.

11. **Coinages and borrowed labels in quotation marks on first use**, then bare: the
    "van der Waals loops".

12. **Rhythm.** Median sentence about 18 words; long explanatory sentences alternate with short
    declarative ones. No fragments, no stacked short sentences for emphasis, no rhetorical
    questions (his papers have zero in 22,000 words). Short sentences (under 10 words) close or
    turn a thought; they rarely open a paragraph (§6).

13. **Paragraph shape**: observation or claim, then the evidence (equation, figure, number),
    then the interpretation. Figures are referred to as they become relevant.

## 2. Shave: the research-paper habits

| Paper habit | In the textbook |
| --- | --- |
| "We performed, we measured, we observe": the lab as subject | No lab narrative. Experiments are described as facts of nature or as classic experiments ("Andrews compressed carbon dioxide…") |
| Positioning against named prior studies; "Here, we show…" | None. The book presents established knowledge; history goes to A look back |
| Speculation ("We speculate that…", "might arise from…") | Avoid. State the consensus; when a question is genuinely open, say so in one plain sentence |
| Passive for methods | Rarely needed; prefer the active voice |
| Dense runs of measured values | One or two numbers per claim; the rest in tables |
| "Respectively" | Avoid; split the sentence |
| Sentences up to 80 words | Cap at about 40 words |
| Openings with a literary hook (Wilde, Dalí) | Keep the concrete hook, but short and physical: a number, a phenomenon, a device |
| Closings on future studies | Close a section on its own consequence. A forward reference only when the student can use it now, at most one per section; a pointer to a topic chapters away ("the Carnot cycle of Section 4.3…") means little at this point (§6) |
| Promise inflation ("great promise", "plethora") | Never (it is a weakness his own voice file flags) |
| Inline citations | None (`style_guide.md` §10) |

## 3. US English, no British usage

The book is a US college text. **voice.md itself contains British spellings in places
("behaviour", "colour"); do not copy them.** Follow `style_guide.md` §7a. The usual offenders in
physical chemistry: perfect gas (use ideal gas), dm³ and mol dm⁻³ (use L, mol L⁻¹), the ⦵ sign
(use °), "boiling temperature" as a name (boiling point), vapour, litre, metre, analyse,
modelling, labelled, aluminium, caesium, sulphur, per cent, maths, whilst, single quotation
marks, and dates written day-first.

## 4. Example

The same content, in a generic textbook voice and in this voice.

Generic:

> The compression factor of real gases can differ from 1. At moderate pressures it is often
> below 1, and at high pressures it is above 1. This is because of intermolecular forces.

This voice:

> The compression factor of a real gas departs from 1, and the direction of the departure tells
> us which force wins. At moderate pressures attractions dominate and *Z* falls below 1:
> carbon dioxide at 320 K and 103 bar has *Z* = 0.37. Accordingly, it occupies little more than
> a third of the volume an ideal gas would. Notice that this is not because its molecules are
> smaller but rather because they pull on one another. At still higher pressures the repulsive
> cores take over, and *Z* rises above 1 for every gas.

(Values from the van der Waals equation, as in Figure 1.6 of the sample.)

## 5. Calibration sample: his essay voice

Supplied by the editor-in-chief on 2026-11-11 as the voice to aim for: his column "Making
chemistry sing with AI" (*Nature Reviews Chemistry* 10, 515–516, 2026; about 1,000 words). It is
an essay, not a textbook, so it uses "I" and no equations, but its sentence craft carries over.
What it shows:

- **The opening is a plain, broad claim, then concrete cases with numbers.** "Chemistry has
  always had its extras." is followed at once by named examples and counts. One short opener,
  for the whole piece, not one per paragraph.
- **Paragraphs open with a connective or a full claim that ties to the previous paragraph**
  ("In addition, …", "That said, …", "Still, …", "At the same time, …"), not with a short
  stand-alone sentence.
- **Short sentences come late in a thought, as a verdict or a turn**, about four or five per
  1,000 words, never two in a row.
- **A process is told in order** ("First, … Then, …"), in sentences of ordinary length, not as
  a chain of short clauses.
- **Candor, including about his own work**: he admits that the generated text "sometimes got
  worse during my careful scientific interventions". Concessions are granted in full ("These
  are valid concerns") before the pivot.
- **Dry, light humor in passing**, one parenthesis at a time ("(likely none)"), never a joke
  that stops the text.
- **Calibrated hedges**: probably, likely, may; claims about what students will gain are
  hedged, observations are not.
- **Lists of three with the serial comma**, and the piece ends on a concrete, memorable line.
- Two things in the essay do not carry over: it asks questions that the next sentence answers
  (the textbook keeps rule 12, no rhetorical questions, unless the editor-in-chief decides
  otherwise), and it has a British spelling ("sceptical") and single quotation marks (Nature's
  house style), neither of which appears in the book (§3). Apart from the quotation marks, the
  wording is his own: he recalls no word changes in proof editing.

**Second sample: two passages from his book *Before Equilibrium*, confirmed human.** The book
was partly written with AI help, so only passages that Pangram rated 100 percent human
(checked by the editor-in-chief, 2026-11-11) count as his voice. Do not imitate other parts of
that book.

> This book grew from such stories, collected without much deliberate attention over years of
> teaching. Some have returned to my lectures again and again, while many never found room in
> the course. Writing them down also sent me into unfamiliar territory; I had not heard of the
> one-dimensional Tonks gas until I began. I wrote this book primarily for myself, as a place
> to collect these ideas, questions, facts, and answers. It should also be useful to anyone who
> teaches thermodynamics, or is learning it well enough to teach it. Each essay pursues one
> subject as far as I found useful and interesting. The chapters group related themes, but the
> essays can be read selectively, and I would rather you read a handful of them properly than
> all of them dutifully.

> When I was a student in the freshman physics lab, my teaching assistant asked me to comment
> on the following story. He said that he had met a famous mountaineer who had claimed that
> eggs boiled faster on Mount Everest. I forgot how I responded, but the statement is both true
> and misleading. At high altitude, the atmospheric pressure is low, so water boils at a lower
> temperature. On the summit, the pressure is barely a third of sea level and the boiling point
> falls to about 70 °C.

(The rest of the egg paragraph was not confirmed and is not part of the sample. The numbers
here are quoted from his book; in the textbook every number still comes through `\val`.)

What these add to the essay sample, for explaining science:

- **Not one colon** in about 250 words; a semicolon joins two closely linked clauses instead.
- **Sentences of ordinary length, nearly all 12–25 words**, with no stand-alone short opener.
  The paragraph moves by plain causal steps ("the atmospheric pressure is low, so water boils at
  a lower temperature"), each a full sentence.
- **A verdict that holds two truths at once**, stated flat: "both true and misleading". It sets
  up the explanation without a rhetorical question.
- **Candor in small things** ("I forgot how I responded"; "I had not heard of the
  one-dimensional Tonks gas until I began").
- **The end of a paragraph carries the turn**, in a balanced sentence ("properly than all of
  them dutifully"), not in a one-line punch.
- **A concrete, physical case before the principle**: the egg on Everest first, the
  vapor-pressure rule after. The textbook's "picture first" order (`style_guide.md` §5) in his
  hand.

## 6. What sounds wrong

From the editor-in-chief's 35 comments on the first agent-written section (2.2, 2026-11-11).
The numbers in brackets are what that section measured; `tools/prose_stats.py` measures them.

1. **Short opening sentences, used often**, in his words a "bad Claude fingerprint": "For a
   compression the inequality reverses." A paragraph opens with a sentence under 10 words at
   most once per section. Open with a connective that ties to the previous paragraph or with a
   full claim. [2.2: 2 short openers in 27 paragraphs.]
2. **Colon chains.** "We can now account for the energy that the gas gives up as work: heat from
   the bath replaces it. The internal energy … depends only on its temperature: with no forces …"
   At most about 3 colons per 1,000 words of running prose (displays and lists aside), never two
   colon sentences in a row; use "because", a second sentence or a reordering instead.
   [2.2: 9.0 per 1,000 words.]
3. **A mechanism told as a chain of short clauses**, each restating force and distance ("it
   pushes …, it moves this force back through that distance, and work is force times distance").
   Draw the mechanism (a schematic) and describe it in one or two sentences of ordinary length.
4. **Forward pointers to topics the student cannot use yet** (§2). Use forward pointers very
   sparingly: at most one per section, only to the next few sections, and only when the student
   can use it now. Explain the idea where it is needed, or leave it out; do not promise it for
   later. A pointer must be delivered by the section it names (editor-in-chief, 2026-11-12).
5. **Saying a thing twice**, for example a Math note that restates the step the derivation just
   took. Explain each step once, at the place it is used.
6. **Redefining known symbols after an equation.** Define a symbol at its first use in the
   chapter; later, state the conditions instead ("for constant *n* and *T*").
7. **A misconception that reads like the book's own claim.** The italic statement in a Common
   misconception box must be recognizable at a glance as the wrong idea, for example by naming
   who holds it ("Some students expect that …", not "Many students"), or by "It is tempting to
   think that …"; vary the opener so the boxes of a chapter do not all start alike.
8. **Odd word choices for standard things**: use the word a chemistry instructor would use
   (a "light" piston reads oddly; say what matters, a piston of negligible mass, or leave it out).
9. **A worked case should match the question a student would ask**: state an expansion by its
   volumes when the volumes are what change, not by amount and temperature alone.
10. **A section that hides where it is going** (editor-in-chief, 2026-11-14, after the Chapter 1
   storyline pilot). Each section has a storyline: its question, its answer, and three to six
   steps between them, each subsection one step. The packet gives it; the writer keeps it as a
   private map (nothing of it is printed). The entry is free (a puzzle, a historical episode, a
   striking number, an everyday observation, or the result itself), but by the end of the first
   printed page the reader knows where the section is going. Detours that do not serve a step move
   to a box or shrink. Read in order, the first sentences of the paragraphs should read as the
   argument. The sections of a chapter do not all open the same way or follow the same arc. These
   are goals, not a template: a fixed form would make the book monotonous.
