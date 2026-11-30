# Cost and volume benchmarks for the Northgate Credit business case

Research date: 27 November 2026. Every figure has a source and a status:
- **Verified on page:** I read the number on the primary source, a page or PDF from the organisation that produced it.
- **Secondary source:** reported by someone else (a charity digest, trade press or search summary), or a primary page that only reports another organisation's figure.
- **Derived:** my own calculation from the figures above. The working is shown.
- **Assumption:** no public figure found; my estimate for modelling. Replace it if better data appears.

---

## 1. Quick sizing table (low / central / high)

| Parameter | Low | Central | High | Basis |
|---|---|---|---|---|
| Share of UK adults who missed a credit/store card payment in 6 months | 3.9% | 4.4% | 4.4% | FCA Financial Lives 2022 vs 2024 (s2.1) |
| Share of adults in persistent credit card debt | 4% | 5% | 5% | FCA FLS 2022 (4%) vs 2024 (5%); StepChange/YouGov Dec 2025 also 5% (s2.1, s2.4) |
| Annualised credit card write-off rate | 1.6% | 1.8% | 2.0% | Derived from BoE Q2 2026 write-offs £376m vs £83.7bn stock (s2.2); range ±0.2pp for quarter-to-quarter noise (assumption) |
| Cost per inbound call (all sectors) | £5.58 | £6.17 | £6.26 | ContactBabel 2024 / 2026 / 2023-24 editions (s3.1) |
| Cost per arrears / financial-difficulty call | £6 | £9 | £14 | **Assumption.** Longer than average (I&E, vulnerability checks); scaled from the £6.17 average by 1.0x / 1.5x / 2.3x |
| Fully loaded cost per productive agent hour | £28 | £38 | £48 | Derived (s3.2) |
| Average handle time, general customer service | 6 min | 7.8 min | 9 min | maxcontact 2024 survey: mean 7.82 min, 44% of teams at 6 to 9 min (s4) |
| Average handle time, arrears call with I&E | 12 min | 18 min | 30 min | **Assumption.** No public figure found (s4) |
| FOS case fee per chargeable complaint (2026/27) | £680 | £680 | £680 | FOS Plans and Budget 2026/27 (s5) |
| FOS full cost per case (the FOS's own unit cost) | £991 | £1,029 | £1,219 | FOS 2026/27 budget / 2024/25 actual / 2025/26 forecast (s5) |
| FOS credit card uphold rate | 26% | 27% | 30% | FOS Q4 2025/26 26%, Q1 2026/27 27%; all-product 2025/26 30% (secondary) (s5) |

---

## 2. Credit card arrears and financial-difficulty volumes

### 2.1 FCA Financial Lives 2024 (survey Feb to Jun 2024, published 16 May 2025)
Source: https://www.fca.org.uk/publication/financial-lives/financial-lives-survey-2024-key-findings.pdf. **Verified on page** (PDF read). Base: 17,950 UK adults.

| Figure | Value |
|---|---|
| Held a credit card now or in the previous 12 months | 65% (35.3m adults) |
| Used a credit card | 59% (31.8m) |
| Revolved a balance (did not clear in full) | 19% (10.1m) |
| **Persistent credit card debt** (paid more in interest, fees and charges than principal) | **5% (2.8m)**, up from 4% in 2022 |
| In financial difficulty (missed domestic bills or credit commitments in 3+ of the last 6 months) | 8% (4.5m); 11% (5.6m) in the January 2023 recontact survey |
| Missed or fell behind on a **credit or store card** payment in the last 6 months | **4.4%** of adults (3.9% in 2022, 4.4% in 2020). Read from the Figure 3.8 data labels. |
| Missed a payment on any regulated credit agreement in 6 months | 2.9m adults (5.4%) |
| Low financial resilience | 24% (13.1m) |

FCA Financial Lives cost of living recontact survey (Jan 2024): 5.5m adults had missed or fallen behind on a bill or credit payment in the previous six months, and 7.4m were struggling to pay bills and credit repayments. **Secondary source** (search summary of the FCA press release; not opened).

### 2.2 Bank of England data (via The Money Charity, November 2026)
Source: The Money Statistics, November 2026, https://themoneycharity.org.uk/wp-content/uploads/2026/11/November-2026-Money-Statistics.pdf. **Secondary source** (I read the charity's PDF; the figures are its summary of Bank of England data to September 2026).

| Figure | Value |
|---|---|
| Outstanding credit card debt, end Sept 2026 | **£83.7bn**, +9.3% (£7.1bn) year on year |
| Average credit card debt | £2,882 per household; £1,482 per adult |
| Total consumer credit outstanding | £261.2bn |
| Lender write-offs, Q2 2026 | £913m in total, of which **£376m credit card** |
| StepChange clients with credit card debt (Oct 2026) | 74% |
| StepChange clients given debt advice (Oct 2026) | 16,717 in the month |

**Conflicting growth figure.** Trade press (Trading Economics, AJ Bell / Alliance News) gives BoE annual credit card *borrowing growth* as **13.1%** in September 2026. The Money Charity gives a **9.3%** rise in outstanding balances. **Secondary source** for both. My interpretation, not checked: the BoE headline growth rate is seasonally adjusted and based on flows, so it excludes write-offs and reclassifications, while 9.3% is the simple change in the stock. For sizing, use **9% to 13%** balance growth.

**Derived: annualised credit card write-off rate** = £376m × 4 ÷ £83.7bn ≈ **1.8%** of balances a year. This is a stock-versus-flow approximation, not an official BoE rate.

### 2.3 UK Finance Household Finance Review, Q2 2026 (published 1 Sep 2026)
Source: https://www.ukfinance.org.uk/system/files/2026-09/20260901%20Household%20Finance%20Review%202026%20Q2%20FINAL.pdf. **Verified on page** (PDF text read).
- Overall, unsecured borrowing showed no signs of stress, and cards are increasingly used just to pay for things.
- The interest-bearing share of card balances was **47.3% in April 2026, a record low, and 47.6% in June**.
- External data (Equifax) points to a rise in early missed payments among *recent* borrowers on cards and personal loans.
- **This review gives no credit card arrears rate.** UK Finance's public reviews report mortgage arrears (86,340 mortgages in arrears at end Q2 2026) but not card arrears counts. I could not find a public UK credit card "2+ months in arrears" rate. **Gap.**

### 2.4 Other indicators (secondary sources)
- **Bank of England Credit Conditions Survey, 2026 Q2** (published 2 July 2026): lenders reported credit card default rates rising. StepChange describes this as the highest level since 2009. Source: StepChange press release, 29 July 2026, https://www.stepchange.org/media-centre/press-releases/credit-card-debts-a-burden.aspx. **Secondary source.** The BoE survey reports net balances (the share of lenders reporting a rise minus a fall), not rates.
- **StepChange / YouGov:** 15% of UK adults (8m+) find card repayments a large burden (July 2026); about 2.5m (5%) are in persistent card debt (December 2025). **Secondary source** (charity-commissioned survey).

---

## 3. Contact centre costs

### 3.1 Cost per contact

| Figure | Value | Source | Status |
|---|---|---|---|
| Average cost of an inbound call (2026 edition) | **£6.17**; calls cost about a quarter more than email and 83% more than webchat | ContactBabel, *2026 UK Contact Centre Decision-Makers' Guide*, https://www.contactbabel.com/?p=11197 (no publication date shown) | Verified on page (ContactBabel's own summary page) |
| Average cost of an inbound call (2024 edition) | **£5.58** | CallCentreHelper, 9 Feb 2024, https://callcentrehelper.com/2024-contactbabel-report-232966.htm | Secondary source |
| Typical cost per call (2023-24 CX guide) | £6.26 | CallCentreHelper (search result citing ContactBabel) | Secondary source |
| Webchat cost, derived | about **£3.37** (£6.17 ÷ 1.83) | Derived from ContactBabel ratio | Derived |
| Email cost, derived | about **£4.9** (£6.17 ÷ ~1.25) | Derived from "about a quarter more" | Derived |

None of these are specific to collections. Arrears calls are usually longer and need more skilled staff: I&E capture, vulnerability handling, regulated disclosures. The arrears call cost in the table in section 1 is therefore an **assumption** (1.0x to 2.3x the average).

### 3.2 Fully loaded cost per productive agent hour (derived)
- **Pay floor:** National Living Wage **£12.71/hour from 1 April 2026** (21 and over; up from £12.21). Source: GOV.UK press release, https://www.gov.uk/government/news/national-living-wage-increases-to-1271-per-hour. **Secondary source** (confirmed via search summaries of GOV.UK and SI 2026/357; I did not open the page).
- **Assumptions** (no public collections pay data found):
  - Collections or specialist-support agent pay £13 to £16/hour.
  - Employer NIC, pension, holiday and training together add about 1.35x.
  - Shrinkage (breaks, coaching, absence) means about 70% of paid hours are productive.
  - Overheads (team leaders, QA, systems, premises) add about 1.3x to 1.5x.
- **Working:** £13 × 1.35 ÷ 0.70 × 1.3 ≈ **£33**. £16 × 1.35 ÷ 0.70 × 1.5 ≈ **£46**.
- **Cross-check:** £6.17 per call ÷ ~9.3 minutes per call (7.82-minute AHT plus about 1.5 minutes of wrap-up) ≈ 6.4 calls per hour ≈ **£40 per productive hour**. The two methods broadly agree, so a **central figure of about £38** is used (range £28 to £48).

---

## 4. Average handling times

| Figure | Value | Source | Status |
|---|---|---|---|
| Mean AHT, customer service contact centres (talk plus hold) | **7.82 minutes**; 44% of teams at 6 to 9 min | maxcontact, *UK Contact Centre KPI Benchmarking Insights Report* (2024), https://www.callcentrehelper.com/images/resources/2024/maxcontact-benchmarking-insights-report-240703.pdf | Verified on page (PDF read) |
| Debt collection: mean first call resolution | over **42%** | same report (survey of 100 debt collection leaders) | Verified on page |
| Debt collection: right party contact rate | **26%** | same report | Verified on page |
| Agent turnover | 30.2% a year | same report | Verified on page |
| AHT for an **arrears or financial-difficulty call with a full I&E** | **No public figure found** | none | **Assumption:** 12 / 18 / 30 min (low / central / high). A Standard Financial Statement I&E alone usually takes most of a call. |

Search for a published UK collections AHT turned up only general benchmarks and vendor blogs (4 to 6 minutes, not sector-specific). ContactBabel's full guide may hold sector AHTs, but the free 2025 PDF I downloaded is mostly charts with no readable values. **Gap.**

---

## 5. Financial Ombudsman Service: fees and volumes

Source: FOS *Plans and Budget 2026/27* (final, March 2026), https://www.financial-ombudsman.org.uk/files/324743/Plans-and-Budget-2026-27-v3.pdf. **Verified on page** (PDF read). The consultation was published 27 Nov 2025 (https://www.financial-ombudsman.org.uk/news/financial-ombudsman-service-driving-reform-delivering-improvements-sets-plans-next-year; verified on page).

| Figure | 2025/26 | 2026/27 |
|---|---|---|
| **Case fee per chargeable case (respondent firm)** | £650 | **£680** |
| **Free-case allowance** | 3 free cases (group-fee firms: none) | **Replaced by a £2,000 case-fee allowance** for respondent firms and professional representatives; group firms treated the same. At £680 a case, £2,000 covers about 2.9 cases (derived). |
| Professional representative fee | £250 (£75 if the outcome changes in the consumer's favour) | £260 (£80 if in the consumer's favour) |
| Compulsory jurisdiction levy | £70m (read from the pricing-history chart; which year each value belongs to is not certain) | £86m (stated in text) |
| FOS unit cost (its own cost per case resolved) | £1,219 (latest forecast); £1,029 in 2024/25 | £991 (budget) |
| New complaints expected (all products) | 210,000 (forecast) | 199,000 |
| **Credit card complaints expected** | 21,100 (latest forecast) | **22,800** (final budget). The FOS expects affordability issues to keep featuring. |

**Recent credit card complaint data:**
- **Q1 2026/27 (Apr to Jun 2026):** 5,783 new credit card complaints; **27%** upheld (all products 26%). Source: https://www.financial-ombudsman.org.uk/businesses/resolving-complaint/our-insight/quarterly-complaints-data-q1-2026-27, published 22 July 2026. **Verified on page.**
- Q4 2025/26: 6,238 credit card complaints, 26% upheld. Full year 2025/26: about 22,800 credit card complaints (8,800 about irresponsible or unaffordable lending), with 30% of all complaints upheld. **Secondary source** (search summary of FOS pages). Note this differs from the 21,100 "latest forecast" in the Plans and Budget.

**Business-case use:**
- Each complaint that reaches the FOS costs the firm **£680** once the £2,000 allowance is used up.
- On top of that come redress, compensation and handling time. The cases in fos_cases.md show awards mostly of **£50 to £500**, with larger refunds for s75 failures.
- Avoiding one FOS referral is therefore worth roughly £700 to £1,200+ in direct cost. This is derived and excludes the internal complaint-handling cost.

---

## 7. Gaps and caveats

- **No public UK credit card arrears rate** (share of accounts or balances 2+ months behind) was found in UK Finance or BoE public releases. Use FCA Financial Lives (4.4% of adults missed a card payment in six months) and the derived 1.8% write-off rate instead.
- **No public collections-specific AHT or cost per call.** The arrears call cost and AHT values are labelled assumptions.
- The ContactBabel 2026 figure comes from ContactBabel's own summary page; the full report is paid and was not read.
- The BoE figures are taken from The Money Charity's summary, not BoE Bankstats directly.
- The FOS 2025/26 credit card complaint count differs by source: 21,100 (forecast in Plans and Budget) vs about 22,800 (annual figure, secondary).

## Spot-check by the main session (27 Nov 2026)
- **DRN-6330614:** checked against the decision PDF, and the entry is accurate: a Barclaycard direct debit was returned while the customer was in hospital with a mental health condition, a late payment was reported, and the final decision reads "I don't uphold this complaint" (7 Oct 2026).
- **£680 case fee for 2026/27:** confirmed by secondary sources (Regulation Tomorrow, A&O Shearman FinReg) summarising the FOS final Plans and Budget of 31 Mar 2026.
  - The same sources say the firm's fee **falls to £500 when the case is found in the firm's favour**. The cost model should use £680 for complaints that are upheld and £500 for those that are not.
- **£2,000 case-fee allowance:** NOT confirmed. Search results did not mention it. Treat it as unverified until it is read in the Plans and Budget PDF (https://www.financial-ombudsman.org.uk/files/324743/Plans-and-Budget-2026-27-v3.pdf).
