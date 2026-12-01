# Blind translation-detection test, before and after (rerun 2, step 6, 2026-12-01)

Run by the main session (Claude Opus 5.5) as planned in `../rerun2_plan.md`.

## Design

- **Passages.**
  - Six paragraphs of 10.4 running prose (no boxes, no derivations), each in pilot 1 (git HEAD, 2026-11-26) and in
    the rewrite.
  - Six paragraphs of Chinese course prose from six institutions (`blind_native_reserve.md`, internal), none of
    them seen by the rewriters.
  - All passages turned into plain text by `to_plain.py`: values filled, formulas as Unicode. Spaces from PDF
    extraction removed and Chinese punctuation made full-width by `make_blind_sets.py`.
- **Two sets**, so that no judge sees both versions of one paragraph:
  - A = old P1–P3, new P4–P6, plus the six native passages;
  - B = new P1–P3, old P4–P6, plus the same six native passages.
  - The order is shuffled per judge.
- **Judges:**
  - fresh agents on Claude Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.2, each given set A and, separately, set B
    (eight runs);
  - each judge was told only that the passages are Chinese chemistry prose;
  - per passage it answered "originally Chinese (O) or translated (T)", with a confidence of 1–5 and the deciding
    phrase.
- **Raw answers and key:** `blind_runs/` and `blind_key.md` (gitignored: they quote third-party passages). Scores:
  `score_blind.py`, output in `blind_scores.txt`.

## Result

| Passages | Called "translated" | Mean signed confidence (+5 sure translated, −5 sure original) |
| --- | --- | --- |
| Pilot 1 (old) | 22 of 24 (92%) | +3.4 |
| Rewrite (new) | 22 of 24 (92%) | +3.1 |
| Chinese course texts | 1 of 48 (2%) | −4.3 |

By judge, old and new are identical in share:

- Opus, Sonnet and Fable called all 12 book passages translated.
- Haiku called 4 of 6 old and 4 of 6 new passages translated, at low confidence.

Per paragraph (signed confidence, mean of four judges, old → new):

| Paragraph | Old | New |
| --- | --- | --- |
| P1 | +4.2 | +3.5 |
| P2 | +2.5 | +3.8 |
| P3 | +2.5 | +1.8 |
| P4 | +3.8 | +2.2 |
| P5 | +3.5 | +3.8 |
| P6 | +4.0 | +3.8 |

**The rewrite did not make the prose pass as originally Chinese to these judges.** The change in confidence
(−0.3) is within the scatter between paragraphs.

## What the judges said decided it

- **For the book passages, old and new alike, the judges cited discourse more than words:**
  - one running example (OH + CH₄) carried through the argument;
  - an English order of argument ("not because … but because", "the price of a straight line is …");
  - the explanatory 我们;
  - glosses of English terms (取自英文 forward 和 reverse);
  - prose without slips.
- **Few cited the collocations the faculty readers objected to.**
  - 相遇 and 原样飞离告终 were cited for the old version.
  - For the new version they cited 碰撞后两者原样分开, which still carries the English image of the two
    molecules separating unchanged.
- **For the course texts they cited:**
  - set phrases (千差万别, 方能, 被称做);
  - enumerations closed by 等;
  - small native slips (很好的解释 for 很好地解释; the doubled 原因是……所造成的).

## Limits

- **Four models from one vendor.** Judges of the same family as the writer may share its idea of what
  "translated" looks like.
- **Book and course texts differ in more than language**, in genre and in content:
  - the course passages come from lecture notes, teaching plans and one journal article;
  - the book passages come from a textbook with a running example and cross-references.
  - So the absolute rates measure genre as much as translation.
  - The before/after comparison is the measure, and it shows no change.
- **Two cross-references** (a figure and a derivation number) printed as "?" in one paragraph pair. The labels
  were not resolvable while the PDF was being rebuilt. Both versions of that pair had the same gap, so the
  comparison is unaffected. One judge cited it.
- **No native reader took part.** The test cannot say whether a Chinese chemist would now find the text better.
  It says only that these models still detect a translation.

## Optional

`blind_set_A.txt` and `blind_set_B.txt` (gitignored) are the same two sets as plain files, for a judge outside
Claude (ChatGPT, run by OS). Regenerate them with `make_blind_sets.py` after the build, so that the
cross-references resolve.
