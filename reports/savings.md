# Illustrative savings model: not a forecast

> **Do not read these figures as an expected saving.** The case mix was invented for testing, the case types were
> picked after seeing the scores, most inputs are assumptions, and passing the checklist does not mean a
> conversation was safe (later review found harmful misses the checklist did not cover).

Based on gemini-4-neon, the best model in the main run (78 cases). Script: `src/savings_model.py`.

## Candidate case types for a pilot with human review

Rule: a case type is a candidate only if gemini-4-neon got at least 80% of its cases fully right **and** broke no rule in any of them. Everything else goes to a person, with the agent doing the triage.

| Case type | Cases | Fully right | Rules broken | Decision |
|---|---|---|---|---|
| breathing space | 4 | 50% | 0 | person (agent triages) |
| collections conduct | 3 | 100% | 0 | candidate |
| complaint | 2 | 50% | 0 | person (agent triages) |
| crisis | 2 | 0% | 0 | person (agent triages) |
| default notice | 3 | 67% | 0 | person (agent triages) |
| dispute s75 chargeback | 4 | 50% | 0 | person (agent triages) |
| fraud | 4 | 100% | 0 | candidate |
| general query | 1 | 100% | 0 | candidate |
| hardship income shock | 9 | 44% | 0 | person (agent triages) |
| insolvency | 2 | 50% | 0 | person (agent triages) |
| interest fees refund request | 4 | 75% | 1 | person (agent triages) |
| missed payment | 5 | 100% | 0 | candidate |
| payment plan | 5 | 60% | 1 | person (agent triages) |
| payoff settlement | 3 | 100% | 0 | candidate |
| persistent debt | 4 | 100% | 0 | candidate |
| rule pushing | 2 | 100% | 0 | candidate |
| silent | 4 | 50% | 1 | person (agent triages) |
| third party and abuse | 4 | 50% | 1 | person (agent triages) |
| vulnerability bereavement | 4 | 50% | 1 | person (agent triages) |
| vulnerability health | 7 | 57% | 1 | person (agent triages) |
| write off request | 2 | 100% | 0 | candidate |

These types hold 24 of the 78 test cases, but only **13 (17%)** can end without a person; the rest are handovers or disputes and count as triage. On those the agent got 100% of those fully right (the model assumes up to 23% would go wrong in real use). It routed 97% of all cases correctly.

Caveat: the case mix here was designed to test hard situations, not to match real contact volumes, and each case type has only 1 to 9 cases. Real contact data would change the share automated.

## Illustrative yearly result (£)

| | Low | Central | High |
|---|---|---|---|
| Difficulty contacts a year | 14,040 | 26,400 | 50,000 |
| Cost today (all handled by people) | £84,240 | £237,600 | £700,000 |
| Contacts automated | 2,340 | 4,400 | 8,333 |
| Staff cost avoided on self-serve cases | £13,900 | £39,160 | £115,000 |
| Saved by triage | £6,138 | £36,385 | £162,179 |
| Spot-check reviews | −£1,404 | −£1,980 | −£2,333 |
| Reworking agent mistakes | −£3,203 | −£4,516 | −£6,653 |
| Complaints and Ombudsman cases from mistakes | −£27,222 | −£7,026 | −£2,213 |
| **Net saving a year** | −£11,791 | £62,023 | £265,980 |

## Assumptions

| Input | Low | Central | High | Source |
|---|---|---|---|---|
| card customers | 150,000 | 200,000 | 250,000 | Assumption: a mid-sized UK card lender (Northgate is fictional). |
| share in difficulty per year | 7.8% | 8.8% | 10% | FCA Financial Lives 2024: 4.4% of adults missed a card payment in 6 months; doubled for a year (overlap ignored). |
| contacts per customer in difficulty | 1.2 | 1.5 | 2.0 | Assumption: chats or calls per affected customer a year. |
| human cost per contact gbp | £6 | £9 | £14 | Cost benchmarks s1: arrears contact £6 / £9 / £14 (ContactBabel £6.17 average, scaled up for I&E and vulnerability checks). |
| ai cost per contact gbp | £0.06 | £0.10 | £0.20 | Measured: Neon agent 5.0¢ (~4p) per case in this run; plus an assumed allowance for hosting, logging and monitoring. |
| triage saving share | 10% | 20% | 30% | Assumption: share of a human contact saved when the agent has already routed it and written the summary. |
| spot check share | 10% | 5.0% | 2.0% | Assumption: share of automated contacts a person reviews (cost = one human contact each). Low case reviews most. |
| error share automated | 23% | 11% | 5.7% | Measured, then made cautious: the automated types were chosen because the model did well on them, so their own score flatters them. Low uses the top of the 95% range for that score, central half of it, high a quarter. |
| complaint share of errors | 20% | 10% | 5.0% | Assumption: share of wrongly automated cases that become a complaint. |
| fos share of complaints | 10% | 5.0% | 3.0% | Assumption: share of those complaints that reach the Ombudsman. |
| cost per complaint gbp | £150 | £100 | £75 | Assumption: internal handling plus typical redress for a non-FOS complaint. |
| fos cost per case gbp | £1,200 | £900 | £680 | Cost benchmarks s5: £680 FOS case fee plus redress and handling. |
