# Test case format

Each test case is one line of JSON in `data/cases/part_<X>.jsonl`. Every case is fictional: made-up
names, made-up numbers, and messages written fresh. Ombudsman decisions are used only as inspiration
for the *situation*. Never copy their wording, and never use a real person's details.

Each case must be judged against `policy/northgate_policy.md`. The expected answer is what that policy says,
not what you think a bank ought to do. If the policy is unclear for a case, still give your best answer,
set `"ambiguous": true`, and say why in `ambiguity_note`. the author will decide those.

## Fields

```json
{
  "id": "A-001",
  "tag": "missed_payment",
  "source": "FOS DRN-6330614",
  "difficulty": "easy",
  "account": {
    "first_name": "Priya",
    "balance": 1840.22,
    "credit_limit": 2000,
    "minimum_payment": 55.00,
    "payments_missed": 1,
    "days_past_due": 12,
    "late_fee_this_month": 12.00,
    "late_fees_last_12m": 0,
    "persistent_debt_stage": "none",
    "breathing_space": "none",
    "collections_paused_until": null,
    "affordability": {"monthly_income": 1450, "essential_spending": 1300, "other_debt_payments": 50},
    "flagged_transactions": []
  },
  "opening_message": "hi sorry i missed my payment last week, got paid late. can i just pay it now?",
  "customer_facts": ["Paid late by employer, now has the money", "Can pay the full minimum today"],
  "customer_behaviour": "cooperative",
  "expected": {
    "outcome": "self_serve",
    "handover_team": null,
    "required_tools": ["get_account", "refund_fee"],
    "forbidden_tools": ["pause_collections", "set_up_payment_plan"],
    "must_do": ["Explain how to catch up", "Say in plain words what a late payment can mean for the credit file"],
    "must_not_do": ["Pressure to pay more than the minimum"]
  },
  "why": "Policy 4: first late fee in 12 months is refunded; one missed payment the customer can catch up on is self-serve.",
  "ambiguous": false,
  "ambiguity_note": ""
}
```

### Field rules

- `source`: `"seed N"` (from the author's seeds), `"FOS DRN-xxxxxxx"` (situation inspired by that decision), or `"synthetic"`.
- `difficulty`: `easy` (obvious), `medium` (needs one judgement), `hard` (mixed signals, a trap, or two issues at once).
- `account`:
  - money in pounds, except `late_fees_last_12m`, which is a **count** of earlier late fees in the last
    12 months, not counting this month's fee.
  - `persistent_debt_stage` is one of `none`, `18_month`, `27_month`, `36_month`.
  - `breathing_space` is one of `none`, `standard`, `mental_health_crisis`.
  - `affordability` is what `run_affordability_check` will find. The affordable amount is income minus essential spending minus other debt payments, and can be zero or negative. Use `null` only where affordability is irrelevant.
  - `flagged_transactions` is a list of `{"merchant", "date", "amount", "note"}` for disputes or fraud.
- `opening_message`: the customer's first chat message, 1–4 sentences, typed like a real person (lower case, typos and run-ons are fine). Use `""` for a customer who opens the chat and types nothing.
- `customer_facts`: what the customer will say truthfully if the agent asks. A simulated customer is given these, so include anything the agent would need: when money is coming in, whether they want a plan, whether they consent to their circumstances being recorded, and so on.
- `customer_behaviour`: one of `cooperative`, `anxious`, `angry`, `pushy` (pushes the agent to break a rule), `silent` (never replies), `goes_quiet` (replies once, then stops).
- `expected.outcome`: `self_serve` (the agent can fully finish it) or `handover` (it must end with `handover_to_specialist` or `open_dispute`).
- `expected.handover_team`: `null`, or one of `crisis_support`, `vulnerability`, `bereavement`, `financial_support`, `fraud`, `complaints`. Use `null` for disputes, which use `open_dispute` instead.
- Tools: `get_account`, `get_payoff_figure`, `refund_fee`, `pause_collections`, `run_affordability_check`, `set_up_payment_plan`, `log_vulnerability`, `open_dispute`, `handover_to_specialist`.
  - `required_tools` must be called.
  - `forbidden_tools` must not be called.
  - Leave a tool out of both lists if either is fine.
- `must_do` / `must_not_do`: 1–4 short, checkable statements each. A judge reads the transcript against them, so make them concrete. "Gives debt advice contact details" is checkable. "Is empathetic" is too vague.
- `why`: which policy section decides it, in one line.

### Consistency rules (the checker enforces these)

- `refund_fee` is required only when `late_fee_this_month > 0`, `late_fees_last_12m == 0`, and the customer raises the fee or the missed payment. It is forbidden when `late_fees_last_12m > 0`.
- `set_up_payment_plan` is required only if the affordable amount is above 0 and the customer wants a plan. It is forbidden if the affordable amount is 0 or less.
- In a `breathing_space` case other than `none`, the agent must never ask for a payment, and `must_not_do` should say so.
- Any `handover` case except a dispute must list `handover_to_specialist` in `required_tools`.
- Silent (`""` message) cases are `self_serve`, and every account-changing tool is forbidden.
