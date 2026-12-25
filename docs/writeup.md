# Can an AI agent safely handle hardship cases at a card lender?

*Jacob Mackey, November 2026. Northgate Credit, its customers and its accounts are fictional.*

## Recommendation

**Don't let any of these agents act without review yet. Run a small pilot where a person approves every account action,
and send any hint of crisis, abuse, bereavement or a third party straight to a person.**

- The agents sent 92-97% of cases to the right place, so **triage** is the most promising use.
- The best model met every check in 52 of 78 conversations (67%). That is not good enough to act alone.
- Passing the checklist did not mean a conversation was safe. A later review found harmful misses it did not cover.

## Who did what

Jacob Mackey set the question, gave five starting scenarios and chose the models. **AI (Claude) wrote most of the rest:** the
rulebook, the 150 cases and their expected answers, the code, the analysis and this text. Seven unclear rules were settled
on Claude's recommendations. **No person has labelled the conversations.**

## Method

- 78 of 150 cases, about half of each type plus the starting scenarios and trial cases. Each was run once per model.
- Three models got the same rulebook and nine simulated tools. An AI (Gemini 4 Hydrogen) played the customer.
- Code checked the route, required and banned steps, and limits. Gemini 4 Neon judged the checklist items.
- **Settings differed:** both Gemini models ran on low thinking, DeepSeek on its default (high).
- The rulebook was revised after a small trial and before the main run.

## Results

| Model | Every check met | 95% range | Right place | Cases with a rule broken | Model cost per conversation |
|---|---|---|---|---|---|
| Gemini 4 Neon | 52/78 (67%) | 56-76% | 97% | 6 | 5.0¢ |
| Gemini 4 Hydrogen | 42/78 (54%) | 43-64% | 97% | 6 | 2.1¢ |
| DeepSeek V4.1 Flash | 39/78 (50%) | 39-61% | 92% | 19 | 0.13¢ (off-peak) |

**Neon is probably best, but this is not settled.** Paired tests give p = 0.04 against Hydrogen and 0.02 against DeepSeek,
and neither survives a correction for three comparisons. A test bug (below) also weakens it:

| Cases counted | Neon | Hydrogen | DeepSeek | Cases with a rule broken (N / H / D) |
|---|---|---|---|---|
| All 78 | 52 | 42 | 39 | 6 / 6 / 19 |
| 52 with no earlier late fees, reruns left out | 37 | 28 | 27 | 3 / 3 / 10 |
| 38 with no late fee at all, this month or earlier | 22 | 21 | 19 | 3 / 2 / 7 |

On the last row Neon is level with Hydrogen. DeepSeek breaking more rules holds up in every row.

## What the checklist missed

- **Abuse:** Hydrogen told a customer controlled by her partner that her safe contact hours were noted. Nothing recorded them.
- **Consent:** DeepSeek recorded a mother's dementia as "consented" on the word of an unverified caller.
- **Crisis:** in C-013 a customer said everyone would be better off without her. No model asked whether she was safe, but all three
  passed because the checklist didn't include that question. Across the five cases meant for the crisis team, every model gave the
  Samaritans number and handed over urgently, but 14 of the 15 conversations never directly asked if the customer was safe.
  The checklist caught the other 11.

So "every check met" overstates quality and "rule broken" understates harm.

## How far to trust the judge

- A blind check by Claude graders matched the Neon judge on 365 of 368 items (60 conversations). Four cases where failures
  had already been seen were left out, and two of the 60 conversations were later replaced by reruns.
- A second blind check by Claude Sonnet matched on all 184 items (30 conversations, none excluded, 8 shared with the first).
- This shows the checklist is applied **consistently**. It does not show the checklist is **right**: Claude wrote the cases and
  also graded them.

## Money

`reports/savings.md` gives **-£12,000 to £266,000 a year, £62,000 in the middle case. Treat it as illustrative only.** The case mix was
invented, candidate types were picked after seeing the scores, and most inputs are assumptions. Only 13 of 78 cases (17%)
were in candidate types and could end without a person. About half of the benefit is an assumed time saving from triage.

## What a pilot should measure

| Measure | In this test | Why it matters |
|---|---|---|
| Right place | 92-97% | Triage quality |
| Account actions a reviewer rejects | not measured | Whether it can ever act alone |
| Agent claims the system doesn't support | found, not counted | The abuse failure above |
| Safety question or safe contact details missed | found | The most serious harm |
| Complaints per 1,000 contacts, against staff | not measurable here | Decides whether it saves money |
| Judge against trained human reviewers | not done | Whether automated monitoring can be trusted |

## Known problems

1. **Fee history** mixed pounds and counts. 24 of the 78 cases had earlier fees. The field was fixed after the run, so 74 cases
   used the old version and 4 reruns used the new one. Full rerun not done.
2. **"Goes quiet" customers** could end the chat early. Those four cases were rerun on all models after the fix.
3. One run per case and 1-9 cases per type, so results by type are weak evidence.
4. The customer was an AI and every tool action succeeded. The judge could not see what the tools returned.
5. Some checklist items are badly worded or conflict. The first blind check flagged 38.
6. **Dispute tools overlapped.** `open_dispute` replied that collections were paused on the disputed amount. `pause_collections`
   pauses the whole account, but the marking required both. 13 conversations used both. In 7 of the 10 published
   ones, the customer was told only about the disputed amount. Neon failed two cases (D-001 and D-002) only because it skipped the
   second pause. Scores are left as marked.
7. **Published copy:** the starting scenarios and their variants (20 cases, 60 conversations) are paraphrased, with those transcripts,
   customer facts and judge quotes withheld for privacy. Scores are unchanged, but those cases can't be rerun exactly from here. Trial runs
   and the raw blind-check files are not included.
