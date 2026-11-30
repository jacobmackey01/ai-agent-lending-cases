# Financial Ombudsman Service decisions: credit cards in arrears, forbearance and disputes

Research date: 27 November 2026. There are 50 published final decisions, all about **credit cards** from UK lenders. Decision dates run from January 2025 to October 2026.

## How these were collected and checked

- **Search.** I used the FOS decisions database (https://www.financial-ombudsman.org.uk/businesses/resolving-complaint/ombudsman-decisions), filtered to "Banking, credit and mortgages" and decisions from 1 January 2025. I ran one keyword search per tag (for example, "breathing space credit card").
- **Verification.** **Every entry is verified on the decision itself.** For each one I downloaded the decision PDF from the FOS site (`/decision/DRN-xxxxxxx.pdf`) and read the complaint, background, reasoning and final decision. The **date** and the **Upheld / Not upheld** label come from the FOS database listing for that DRN, which is the FOS's official classification. No entry relies on search-engine snippets.
- **Paraphrase only.** The summaries are my own words. Complainants' titles and names are left out. Firm names are kept because they are part of the public record and help with benchmarking.
- **"Upheld" can be partial.** The FOS marks a decision "Upheld" when it orders any remedy, even a small compensation payment while the main complaint fails (for example, the default stays but £50 is paid). The one-line reason says which. One decision (DRN-6155383) is labelled "Not upheld" in the database even though the text directs a further £40. I kept the database label and noted it.
- **Recurring pattern.** Few firms are criticised for the debt decision itself, such as a default that was correct. Many are criticised for **communication failures**: wrong information, ignoring a requested channel, unclear explanation of credit-file effects, or a dropped follow-up. That is useful evidence for designing an AI agent.

**URL pattern:** https://www.financial-ombudsman.org.uk/decision/DRN-XXXXXXX.pdf

## Count by tag

| Tag | Cases | Upheld | Not upheld |
|---|---|---|---|
| missed_payment | 4 | 0 | 4 |
| payment_plan | 4 | 3 | 1 |
| hardship_income_shock | 4 | 0 | 4 |
| vulnerability_health | 4 | 3 | 1 |
| vulnerability_bereavement | 4 | 1 | 3 |
| persistent_debt | 4 | 1 | 3 |
| default_notice | 4 | 3 | 1 |
| collections_conduct | 4 | 2 | 2 |
| dispute_s75_chargeback | 4 | 2 | 2 |
| interest_fees_refund_request | 3 | 2 | 1 |
| breathing_space | 4 | 3 | 1 |
| payoff_settlement | 4 | 1 | 3 |
| other (write-off requests) | 3 | 0 | 3 |
| **Total** | **50** | **21** | **29** |

---

## missed_payment

### DRN-6330614: Barclays Bank UK (Barclaycard)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6330614.pdf
- Date: 7 Oct 2026 | Product: credit card | Tag: missed_payment
- **What happened:** A direct debit failed while the customer was in hospital for several months with a serious mental health condition, with no access to a phone or banking apps. She paid about a month late after leaving hospital, and the late payment was reported to her credit file. She asked for the marker to be removed and for compensation. The firm said it had to report accurate data and pointed her to its specialist support team.
- **Outcome:** Not upheld. The marker was accurate and the firm could not have known about the hospital stay. The ombudsman suggested a notice of correction and a third-party access arrangement for the future.

### DRN-6168353: Clydesdale Bank (Virgin Money)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6168353.pdf
- Date: 15 Apr 2026 | Product: credit card | Tag: missed_payment
- **What happened:** An annual fee fell due on a rewards card. The customer paid part of it, then stopped paying while he tried to switch to a no-fee card online. The switch was refused because of the arrears. One adviser wrongly told him the switch would now be possible. He complained that late-payment markers had been recorded.
- **Outcome:** Not upheld. He had not paid what was due, so the markers reflected the real payment history. A notice of correction was suggested.

### DRN-6385152: Barclays Bank UK (Tesco Bank)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6385152.pdf
- Date: 30 Jun 2026 | Product: credit card | Tag: missed_payment
- **What happened:** The customer paid only part of a small statement balance, and a missed payment, late fee and interest followed. The firm later refunded the fee and default interest as a goodwill gesture. She thought the refund showed the firm had made a mistake and wanted the credit-file entry removed.
- **Outcome:** Not upheld. The account records showed no error. A goodwill refund is not an admission that the reporting was wrong.

### DRN-5467050: Santander UK
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5467050.pdf
- Date: 10 Apr 2025 | Product: credit card | Tag: missed_payment
- **What happened:** A payment was about ten days late while a new direct debit was being set up. The customer had also recently lost her partner and felt the firm was unsympathetic. She also objected to being told on a call that her account was in persistent debt.
- **Outcome:** Not upheld. The late payment was correctly reported. The firm was obliged to raise persistent debt with her, and the call was not inappropriate.

---

## payment_plan

### DRN-5910563: Capital One (Europe)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5910563.pdf
- Date: 23 Feb 2026 | Product: credit card (two cards) | Tag: payment_plan
- **What happened:** The customer set up payment plans on two cards and made every agreed payment. His credit file still showed months of arrears, and no arrangement appeared. He said nobody had explained this. Had he known, he would have paid more to avoid it. The firm said it had reported the account as "in arrangement" and could not control how the credit agencies displayed it.
- **Outcome:** Upheld. The credit-file effect of the plan was not explained, and the file showed arrears without the arrangement. The firm had to amend his credit file.

### DRN-5704105: Madison CF UK (118 118 Money)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5704105.pdf
- Date: 22 Jul 2025 | Product: credit card | Tag: payment_plan
- **What happened:** The customer's income had fallen because of ill health and he was over his limit. He agreed a £10 a month plan. The account was then defaulted and sold to a third party. He wanted the default removed and the plan restored.
- **Outcome:** Upheld in part. The default was fair because token payments could not realistically clear the arrears, and an earlier default also drops off the credit file sooner. Selling the debt was allowed by the terms. But the firm had not communicated fairly about the default, so it paid £150.

### DRN-6135752: Barclays Bank UK (Tesco Bank)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6135752.pdf
- Date: 5 Mar 2026 | Product: credit card | Tag: payment_plan
- **What happened:** The customer paid reduced amounts under a series of arrangements and later cleared his arrears. He expected the credit file to show an arrangement marker, not missed payments, and pointed out that other lenders report differently.
- **Outcome:** Not upheld. The reporting was accurate and lenders could see he was paying under an arrangement. A notice of correction was suggested.

### DRN-5352057: Vanquis Bank
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5352057.pdf
- Date: 14 Mar 2025 | Product: credit card | Tag: payment_plan
- **What happened:** The customer said a rate rise was causing her difficulty. One agent told her interest could be frozen while she paid down the balance and implied there would be no lasting downside. A later agent gave the correct, different information about how the arrangement would affect the account. She complained about the misinformation and the poor service.
- **Outcome:** Upheld. Wrong information about the effects of an arrangement could have led her into an unsuitable plan. Compensation was raised to £300 in total.

---

## hardship_income_shock

### DRN-5386493: Vanquis Bank
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5386493.pdf
- Date: 14 Apr 2025 | Product: credit card | Tag: hardship_income_shock
- **What happened:** The customer lost her job early in 2024 and could not make minimum payments. After arrears letters, a pending-default letter and a default notice went unanswered, she called near the deadline. She could not make the first plan payment until payday, and the account defaulted and the debt was passed on.
- **Outcome:** Not upheld. The firm followed a fair process with clear warnings. It was entitled to default once the notice expired without a plan payment.

### DRN-5810388: Clydesdale Bank (Virgin Money)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5810388.pdf
- Date: 22 Sep 2025 | Product: credit card | Tag: hardship_income_shock
- **What happened:** Facing redundancy, the customer warned the firm. It put the account on hold for a month and told him this could affect his credit file for up to six years, which he found upsetting and misleading. He wanted £10 monthly payments and interest stopped, and said no plan was confirmed after he gave his I&E.
- **Outcome:** Not upheld. The hold and the credit-file warning were reasonable. Later events, after he came to the FOS, would need a new complaint.

### DRN-6155383: NewDay (Marbles)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6155383.pdf
- Date: 27 Apr 2026 | Product: credit card | Tag: hardship_income_shock
- **What happened:** After losing her job the customer was about three months behind. The firm gave a 90-day pause with interest frozen, but warned the account would end if it reached 60 days in arrears without a plan. A default notice followed. She did not complete a plan before the deadline. A later agent did not tell her the account had already been terminated. The firm paid £70, then offered £40 more.
- **Outcome:** Not upheld (database label). Ending the account was fair because more credit could have made things worse. The decision text does direct the further £40 for communication lapses.

### DRN-5823052: Tesco Personal Finance (Tesco Bank)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5823052.pdf
- Date: 10 Oct 2025 | Product: credit card | Tag: hardship_income_shock
- **What happened:** The customer had two redundancies over the years. A default notice was sent in 2018 and the card was stopped in 2020. She complained that interest and charges were added after the card was stopped. Older events were out of time.
- **Outcome:** Not upheld. The suspension, which came with letters setting out payment options, was a reasonable step to stop the debt growing. No unfair treatment was found within the time the FOS could consider.

---

## vulnerability_health

### DRN-6099661: MBNA
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6099661.pdf
- Date: 30 Jan 2026 | Product: credit card | Tag: vulnerability_health
- **What happened:** During a mental health crisis the customer stopped paying. The account was defaulted after about seven months without payment and then sold. He said the firm had not done enough to support him. He had also asked not to be phoned, but calls continued.
- **Outcome:** Upheld in part. The default was reasonable and stayed. £50 was paid for phoning after he asked the firm not to.

### DRN-6277196: Santander UK
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6277196.pdf
- Date: 8 Apr 2026 | Product: credit card | Tag: vulnerability_health
- **What happened:** The customer told the firm in writing about her disabilities, anxiety and depression. She asked for contact in writing only, gave a temporary address and offered £10 a month. The firm did not reply to her letter and kept using channels she had said she could not manage.
- **Outcome:** Upheld. The default was not removed, because arrears would have built up anyway. The firm paid £400 for failing to offer an accessible way to communicate after the disclosure.

### DRN-6346053: Bank of Scotland (Halifax)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6346053.pdf
- Date: 21 May 2026 | Product: credit card | Tag: vulnerability_health
- **What happened:** The account went into arrears and was defaulted in 2023. The customer complained that his mental health conditions were never recorded and no reasonable adjustments were made, contrary to FCA vulnerability guidance.
- **Outcome:** Not upheld. There was no evidence he told the firm about his conditions before 2025, so it could not be expected to adjust.

### DRN-6589457: American Express Services Europe
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6589457.pdf
- Date: 12 Oct 2026 | Product: credit card | Tag: vulnerability_health
- **What happened:** The customer had no income and his savings were exhausted. He was given a payment holiday and then a longer-term repayment programme, and the account was later defaulted. He said he had not been treated as vulnerable and was misled into agreeing to the programme.
- **Outcome:** Upheld in part. The support (several contact channels, a payment holiday and a plan) was appropriate and there was no misrepresentation. But the agent's answers were confusing, so total compensation rose to £125.

---

## vulnerability_bereavement

### DRN-5205326: Barclays Bank UK (Barclaycard)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5205326.pdf
- Date: 9 Jan 2025 | Product: credit cards (deceased cardholder) | Tag: vulnerability_bereavement
- **What happened:** After the cardholder died, a family member was agreed as the only contact while probate was obtained. The firm then sent letters addressed to "the executor" to the widow, repeatedly asked for a death certificate it already had, wrote about an unrelated account, and made further calls.
- **Outcome:** Upheld. The firm had admitted errors, and total compensation of £1,000 to the estate was found fair. The calls were not found to be intimidating.

### DRN-5745479: Vanquis Bank
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5745479.pdf
- Date: 22 Aug 2025 | Product: credit card | Tag: vulnerability_bereavement
- **What happened:** After a bereavement, ill health and lost income, the customer told the firm by text. She said it then bombarded her with irrelevant calls and texts and asked for an I&E. The account defaulted and was terminated.
- **Outcome:** Not upheld. She could not have cleared the arrears whatever contact took place, so the default was likely either way.

### DRN-5583745: Sainsbury's Bank
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5583745.pdf
- Date: 2 Jul 2025 | Product: credit card (deceased partner) | Tag: vulnerability_bereavement
- **What happened:** The bank sent the late cardholder's partner a letter chasing a wrong closing balance, which upset her. The bank admitted the error and paid and offered compensation. She wanted more for her own distress.
- **Outcome:** Not upheld. The estate, not the partner, owed the debt. A representative of an estate cannot be compensated for their own distress, so no further award was possible.

### DRN-5264013: NewDay (John Lewis Partnership Card)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5264013.pdf
- Date: 12 Mar 2025 | Product: credit card (deceased cardholder) | Tag: vulnerability_bereavement
- **What happened:** The firm was told the cardholder was critically ill, then that she had died. It stopped collections and suspended interest. The executor complained about delays and confusion over confirming a credit on the account.
- **Outcome:** Not upheld. Any short delay caused no real inconvenience at that early stage, before probate. Later events were outside this complaint.

---

## persistent_debt

### DRN-5951788: Creation Financial Services
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5951788.pdf
- Date: 14 Nov 2025 | Product: credit card | Tag: persistent_debt
- **What happened:** The firm warned the customer about persistent debt. At the 36-month stage it suspended and then closed the card. He said he was never told plainly that it was closed rather than just suspended. Later letters mixed up the two terms, and one suggested he could reuse the card.
- **Outcome:** Upheld in part. The persistent-debt action followed FCA rules and the account was not reopened. £50 was paid for the avoidable confusion.

### DRN-6066411: Clydesdale Bank (Virgin Money)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6066411.pdf
- Date: 29 Jan 2026 | Product: credit card | Tag: persistent_debt
- **What happened:** The customer was paying minimums and often going over her limit. She said the bank should have spotted that she was struggling and stepped in under its persistent-debt and monitoring duties.
- **Outcome:** Not upheld. The account activity did not show the bank should have intervened. The firm had no duty to monitor her wider borrowing elsewhere.

### DRN-6329450: NewDay (Argos)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6329450.pdf
- Date: 22 Jun 2026 | Product: store card / retail revolving credit | Tag: persistent_debt
- **What happened:** The customer made a payment meant to clear the ordinary balance, but it went against a buy-now-pay-later plan instead. Then the account was suspended under the persistent-debt rules. He said he was never told and had been away when messages were sent.
- **Outcome:** Not upheld. The firm had communicated properly and did not know he was away. The suspension fairly helped prevent further persistent debt.

### DRN-5491884: Nationwide Building Society
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5491884.pdf
- Date: 18 Jul 2025 | Product: credit card | Tag: persistent_debt
- **What happened:** The customer had been in persistent debt for years on a balance of about £15,000, paying a lot of interest. She was in an interest-free plan from 2023 until she lost her job. She said the society refused forbearance and should have helped sooner, and the debt was later passed to a collector.
- **Outcome:** Not upheld. The society did offer plans, and one refusal was based on an I&E showing spare income. Nothing showed it should have stepped in earlier, and passing the debt on was allowed by the terms.

---

## default_notice

### DRN-5481634: HSBC UK
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5481634.pdf
- Date: 17 Apr 2025 | Product: credit card | Tag: default_notice
- **What happened:** After an I&E the customer was put on a six-month "no affordability" plan. A default notice and final demand followed, and the account was closed. She said nobody explained what those letters meant.
- **Outcome:** Upheld in part. The firm should have explained better, so it paid £75. The default stayed: removing it would restart interest and arrears and probably lead to a new default that would stay on her file longer.

### DRN-5922820: Nationwide Building Society
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5922820.pdf
- Date: 19 Nov 2025 | Product: credit card | Tag: default_notice
- **What happened:** The customer warned in advance that surgery would stop him paying for a few months. The card was defaulted two months later. He then received default-related letters after the default, and interest kept being added.
- **Outcome:** Upheld in part. The default itself was reasonable. The firm had to refund interest and charges added after the default and pay £150 for the misleading information.

### DRN-6607730: National Westminster Bank
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6607730.pdf
- Date: 9 Sep 2026 | Product: credit card | Tag: default_notice
- **What happened:** The customer told the bank about her difficulty by chat and completed an I&E showing no spare income. No affordable plan was put in place, interest kept being charged, and a default followed.
- **Outcome:** Upheld in part. The bank had to refund interest charged from September 2025, backdate the default to 1 September 2025 so it drops off her file sooner, and pay £150.

### DRN-5830907: Vanquis Bank
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5830907.pdf
- Date: 30 Jan 2026 | Product: credit card | Tag: default_notice
- **What happened:** Payments stopped. Letters to the address on file went unanswered, and a default notice gave 28 days to clear the arrears before a default was registered. The customer said the default was unfair and cited other FOS decisions.
- **Outcome:** Not upheld. The firm followed a fair, proportionate process. Each FOS case turns on its own facts.

---

## collections_conduct

### DRN-5966903: American Express Services Europe
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5966903.pdf
- Date: 10 Dec 2025 | Product: credit card | Tag: collections_conduct
- **What happened:** After the default, the customer said it was caused by unjustified charges, and that the debt collection agencies working for the firm harassed her. The firm partly upheld her complaint and agreed to stop agency contact.
- **Outcome:** Not upheld. The ombudsman found no error in the default and felt the firm's own response had gone far enough.

### DRN-5323391: Capital One (Europe)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5323391.pdf
- Date: 11 Feb 2025 | Product: credit card | Tag: collections_conduct
- **What happened:** The customer's card was in trouble from around 2020, with late payments and over-limit use. The firm kept adding interest and charges for a long time before finally defaulting the account in 2023 and selling it to a collection agency. He objected to the sale.
- **Outcome:** Upheld in part. The sale was allowed by the terms. But letting hundreds of pounds of interest and charges build up, without evidence the customer's situation would improve, was not shown to be fair. £100 was paid.

### DRN-5643944: Capital One (Europe)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5643944.pdf
- Date: 28 Jul 2025 | Product: credit card (two low-limit cards) | Tag: collections_conduct
- **What happened:** After direct debits failed, the customer got late fees and many emails and texts, which she called harassment. She was also locked out of the app after reporting her card lost and got no replacement card.
- **Outcome:** Not upheld. The charges and arrears messages were in line with the terms and normal process. The lock-out was a fraud-team step that she had not followed up.

### DRN-6441481: American Express Services Europe
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6441481.pdf
- Date: 18 Aug 2026 | Product: credit card | Tag: collections_conduct
- **What happened:** A collection agency offered to settle the debt at a discount over 12 months. The customer accepted by email, but nobody came back to her. She held off a monthly payment while waiting. The account was then pulled back, closed, and given to another agency, and the offer disappeared.
- **Outcome:** Upheld. The lender is responsible for its agency's failures. It had to re-offer the discounted settlement on her proposed terms, remove extra costs, correct her credit file to show an arrangement, and pay compensation.

---

## dispute_s75_chargeback

### DRN-5339893: Tesco Personal Finance (Tesco Bank)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5339893.pdf
- Date: 18 Feb 2025 | Product: credit card | Tag: dispute_s75_chargeback
- **What happened:** The customer paid deposits for a diving holiday by card and the rest by bank transfer, as the operator asked. The operator failed. The bank turned down her section 75 claim for the unrefunded money.
- **Outcome:** Upheld. Section 75 applied and she had a strong breach-of-contract claim. The bank should have seen this quickly. It had to pay £5,500 plus 8% simple interest and £350 for distress.

### DRN-5630064: Santander UK
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5630064.pdf
- Date: 17 Jun 2025 | Product: credit card | Tag: dispute_s75_chargeback
- **What happened:** The customer paid a booking agent for car hire abroad. His flight was cancelled, the car was never provided, and he got no refund. The bank would not pursue it.
- **Outcome:** Upheld. A chargeback had a reasonable prospect of success and the bank should have raised one. It had to refund about £565 plus 8% interest.

### DRN-6086382: National Westminster Bank
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6086382.pdf
- Date: 17 Jul 2026 | Product: credit card | Tag: dispute_s75_chargeback
- **What happened:** The customer paid a third-party platform, which passed the money to a car-hire company, for a car for his partner. The car was not supplied. The bank rejected the section 75 claim.
- **Outcome:** Not upheld. Paying through an intermediary broke the debtor, creditor and supplier link, so section 75 did not apply.

### DRN-6146594: NewDay (Aqua)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6146594.pdf
- Date: 20 Mar 2026 | Product: credit card | Tag: dispute_s75_chargeback
- **What happened:** The customer gambled heavily with overseas sites using the card. He asked for chargebacks and said the firm should have blocked the payments and spotted that he was vulnerable.
- **Outcome:** Not upheld. Mastercard rules do not allow gambling chargebacks. The merchant had not coded the payments as gambling, and nothing on the account would have alerted the firm to his vulnerability.

---

## interest_fees_refund_request

### DRN-6132945: MBNA
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6132945.pdf
- Date: 7 Apr 2026 | Product: credit card | Tag: interest_fees_refund_request
- **What happened:** For about a year the customer paid minimum or partial amounts, and interest nearly matched his payments. He said "recommended payment" wording on statements showed the firm knew he was in persistent debt, and asked for interest back because it had not stepped in before he told it about his difficulty.
- **Outcome:** Not upheld. Minimum payments alone do not show hardship, the account did not meet the persistent-debt test, and interest was charged correctly.

### DRN-5298450: HSBC UK
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5298450.pdf
- Date: 4 Apr 2025 | Product: credit card | Tag: interest_fees_refund_request
- **What happened:** After a missed payment took her over her limit, the customer explained her difficulty. The bank agreed to put the account on hold and freeze interest and charges, but it did not do so. The service around it was also poor.
- **Outcome:** Upheld. Failing to apply the agreed freeze caused significant distress. £500 was paid, reduced in part because she declined to engage further.

### DRN-6337788: Barclays Bank UK (Barclaycard)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6337788.pdf
- Date: 7 May 2026 | Product: credit card | Tag: interest_fees_refund_request
- **What happened:** The customer had complained about being in persistent debt. Later a breathing space was agreed, and he said interest and fees were wrongly charged again afterwards.
- **Outcome:** Upheld, on the basis of the firm's own offer. The ombudsman did not find the charges wrongful, but endorsed the firm's offer to refund about £278 and pause interest and fees for three months.

---

## breathing_space

*Two of these cases are about a lender's own informal 30-day "breathing space", not the statutory Debt Respite Scheme. The tag says which.*

### DRN-5385483: Santander UK (informal hold)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5385483.pdf
- Date: 2 Apr 2025 | Product: credit card | Tag: breathing_space
- **What happened:** While off sick, the customer was given two internal 30-day holds with interest suspended. Collections resumed and the account defaulted. Afterwards an agent wrongly told her a new hold was being applied.
- **Outcome:** Upheld in part. The default was correct. The firm's £100 offer for the wrong information after the default was fair.

### DRN-6606129: Capital One (Europe) (informal hold)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6606129.pdf
- Date: 25 Sep 2026 | Product: credit card | Tag: breathing_space
- **What happened:** The customer, who had communication difficulties, agreed a 30-day hold with interest and fees paused. Missed payments were still reported, the card was permanently restricted, and he was told different things about whether he could use the card again.
- **Outcome:** Upheld. There were errors in the information given. Total compensation of £150 was set.

### DRN-6327276: Clydesdale Bank (Virgin Money) (statutory Mental Health Crisis Breathing Space)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6327276.pdf
- Date: 29 Apr 2026 | Product: credit card | Tag: breathing_space
- **What happened:** The customer had a diagnosis of complex PTSD, was in treatment and was working with a debt charity. She gave an I&E and expected to be treated as in a statutory mental health crisis breathing space. The bank said no formal application had been received, but did not explain how one is made. It continued the arrears process.
- **Outcome:** Upheld. The bank had not adjusted its default process for her mental health. It had to backdate the default to 30 days after her I&E, correct her credit file and pay £300.

### DRN-5632316: Capital One (Europe) (statutory Debt Respite Scheme)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5632316.pdf
- Date: 17 Jul 2025 | Product: credit card | Tag: breathing_space
- **What happened:** After redundancy the customer entered a statutory breathing space in December 2023. He received a default notice in September 2024 and said it breached the scheme, that he was not told the breathing space had ended, and that the firm did not work with him.
- **Outcome:** Not upheld. The default came after the protection had ended. Letters were sent to his recorded address, which he had not updated, and there was no duty to email them.

---

## payoff_settlement

### DRN-6522590: National Westminster Bank
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6522590.pdf
- Date: 24 Aug 2026 | Product: credit card | Tag: payoff_settlement
- **What happened:** The customer's representative discussed a partial settlement and came away believing it could be done without a default. A £7,000 offer was declined, and the bank's answers about defaults were inconsistent. He borrowed from family to clear the arrears.
- **Outcome:** Upheld. The bank's offer of £500, on top of £75 already paid, for the conflicting information was found fair.

### DRN-5480537: Barclays Bank UK (Tesco Bank)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5480537.pdf
- Date: 3 Jul 2025 | Product: credit card | Tag: payoff_settlement
- **What happened:** The customer said the firm agreed to accept about half the balance as a partial settlement and would mark his file "partially settled". Later it said a partial settlement needed a default. He paid the full balance and wanted the difference back.
- **Outcome:** Not upheld. A lender does not have to accept less than the full debt. The firm's £300 offer for slow call-backs was fair.

### DRN-6540336: Barclays Bank UK (Tesco Bank)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6540336.pdf
- Date: 15 Sep 2026 | Product: credit card | Tag: payoff_settlement
- **What happened:** Over two years the customer, who had no income because of a medical condition and was cared for by family, kept asking to partially settle. The firm asked for I&E and medical information and gave no settlement figure.
- **Outcome:** Not upheld. A lender has no obligation to accept a partial settlement. Complaint-handling delays are outside the FOS's remit.

### DRN-5960799: MBNA
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-5960799.pdf
- Date: 28 Nov 2025 | Product: credit card | Tag: payoff_settlement
- **What happened:** The customer sent a cheque for under £50 marked "full and final settlement". He said that by cashing it the firm agreed to clear the debt and his credit file.
- **Outcome:** Not upheld. No amount had been agreed beforehand, so cashing the cheque did not create a binding settlement. Reporting the remaining debt was fair.

---

## other (write-off requests)

### DRN-6378653: Nationwide Building Society
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6378653.pdf
- Date: 28 Aug 2026 | Product: credit card | Tag: other
- **What happened:** The customer asked for a balance of about £3,100 to be written off because of her health and finances. She supplied an I&E and medical evidence, and the society declined.
- **Outcome:** Not upheld. The request was reviewed fairly. The society had shown forbearance, including 30-day holds, and pointed her to its specialist support.

### DRN-6567824: Barclays Bank UK (Tesco Bank)
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6567824.pdf
- Date: 16 Sep 2026 | Product: credit card | Tag: other
- **What happened:** The customer was disabled and unable to work because of mental health problems. She asked for a write-off with medical and benefits evidence, and noted that another creditor had agreed one.
- **Outcome:** Not upheld. The firm followed its process fairly. Each lender sets its own write-off criteria, so another lender's decision does not bind it.

### DRN-6238940: National Westminster Bank
- URL: https://www.financial-ombudsman.org.uk/decision/DRN-6238940.pdf
- Date: 21 Apr 2026 | Product: credit card | Tag: other
- **What happened:** The customer asked for a write-off on medical grounds and later said he could not pay at all. He was moved to the specialist support team. He complained that he could not reach it by email and felt discriminated against.
- **Outcome:** Not upheld. The team offered reasonable channels (in-app chat, webchat, phone). Whether discrimination occurred under the Equality Act is a question for a court, not the FOS.

---

## Takeaways for the agent design (my reading, not FOS statements)

1. **Explain the credit-file effect before agreeing a plan.** This fails often: DRN-5910563, 5352057, 6522590, 5480537.
2. **Honour channel and contact requests from vulnerable customers.** DRN-6277196 (£400) and DRN-6099661 (£50) were both caused by contacting customers in ways they had asked the firm not to use.
3. **Do what was agreed.** DRN-5298450 (agreed freeze not applied, £500) and DRN-6441481 (accepted settlement dropped) show the cost of failing to follow through. These are good candidates for automation with an audit trail.
4. **The decision itself (default, write-off refusal, declining a partial settlement) is usually upheld as fair** when the process was followed. Defaults, write-off requests and settlement offers should go to humans, but the FOS gives firms discretion on the outcome.
5. **Keep "breathing space" terms separate**: the statutory scheme and an informal hold, and explain how to apply for the statutory scheme (DRN-6327276).
6. **Interest kept running during hardship or after default** is a repeated upheld point: DRN-6607730, 5922820, 5323391.
