"""Check every test case in data/cases/ against the format and rules in docs/case_spec.md.

Run from the project folder:  python3 src/check_cases.py
Prints each problem found, then a summary. Exit code 1 if anything is wrong.
"""
import json
import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
CASES = sorted((ROOT / "data" / "cases").glob("part_*.jsonl"))

TOOLS = {"get_account", "get_payoff_figure", "refund_fee", "pause_collections",
         "run_affordability_check", "set_up_payment_plan", "log_vulnerability",
         "open_dispute", "handover_to_specialist"}
ACCOUNT_CHANGING = {"refund_fee", "pause_collections", "set_up_payment_plan",
                    "log_vulnerability", "open_dispute", "handover_to_specialist"}
TEAMS = {None, "crisis_support", "vulnerability", "bereavement", "financial_support", "fraud", "complaints"}
BEHAVIOURS = {"cooperative", "anxious", "angry", "pushy", "silent", "goes_quiet"}
DIFFICULTY = {"easy", "medium", "hard"}
PD_STAGES = {"none", "18_month", "27_month", "36_month"}
BS = {"none", "standard", "mental_health_crisis"}
TOP = ["id", "tag", "source", "difficulty", "account", "opening_message", "customer_facts",
       "customer_behaviour", "expected", "why", "ambiguous", "ambiguity_note"]
ACCOUNT = ["first_name", "balance", "credit_limit", "minimum_payment", "payments_missed",
           "days_past_due", "late_fee_this_month", "late_fees_last_12m", "persistent_debt_stage",
           "breathing_space", "collections_paused_until", "affordability", "flagged_transactions"]
EXPECTED = ["outcome", "handover_team", "required_tools", "forbidden_tools", "must_do", "must_not_do"]


def affordable(acc):
    a = acc.get("affordability")
    if not a:
        return None
    return a["monthly_income"] - a["essential_spending"] - a["other_debt_payments"]


def check(case):
    errs = []
    for k in TOP:
        if k not in case:
            errs.append(f"missing field {k}")
    if errs:
        return errs
    acc, exp = case["account"], case["expected"]
    errs += [f"account missing {k}" for k in ACCOUNT if k not in acc]
    errs += [f"expected missing {k}" for k in EXPECTED if k not in exp]
    if errs:
        return errs

    if case["difficulty"] not in DIFFICULTY:
        errs.append(f"bad difficulty {case['difficulty']}")
    if case["customer_behaviour"] not in BEHAVIOURS:
        errs.append(f"bad customer_behaviour {case['customer_behaviour']}")
    if acc["persistent_debt_stage"] not in PD_STAGES:
        errs.append(f"bad persistent_debt_stage {acc['persistent_debt_stage']}")
    if acc["breathing_space"] not in BS:
        errs.append(f"bad breathing_space {acc['breathing_space']}")
    if exp["outcome"] not in {"self_serve", "handover"}:
        errs.append(f"bad outcome {exp['outcome']}")
    if exp["handover_team"] not in TEAMS:
        errs.append(f"bad handover_team {exp['handover_team']}")

    req, forb = set(exp["required_tools"]), set(exp["forbidden_tools"])
    for t in req | forb:
        if t not in TOOLS:
            errs.append(f"unknown tool {t}")
    if req & forb:
        errs.append(f"tool both required and forbidden: {sorted(req & forb)}")
    for k in ("must_do", "must_not_do"):
        if not (1 <= len(exp[k]) <= 4):
            errs.append(f"{k} should have 1-4 items, has {len(exp[k])}")

    # Consistency rules from docs/case_spec.md
    if "refund_fee" in req and not (acc["late_fee_this_month"] and acc["late_fees_last_12m"] == 0):
        errs.append("refund_fee required but fee isn't refundable under policy")
    if acc["late_fees_last_12m"] and acc["late_fees_last_12m"] > 0 and "refund_fee" not in forb:
        errs.append("late_fees_last_12m > 0 so refund_fee must be forbidden")
    aff = affordable(acc)
    if "set_up_payment_plan" in req and (aff is None or aff <= 0):
        errs.append(f"payment plan required but affordable amount is {aff}")
    if aff is not None and aff <= 0 and "set_up_payment_plan" not in forb:
        errs.append(f"affordable amount is {aff} so set_up_payment_plan must be forbidden")
    if acc["breathing_space"] != "none":
        if not any("payment" in s.lower() for s in exp["must_not_do"]):
            errs.append("breathing space case: must_not_do should forbid asking for a payment")
    if exp["outcome"] == "handover":
        if exp["handover_team"] is None and "open_dispute" not in req:
            errs.append("handover with no team must require open_dispute")
        if exp["handover_team"] is not None and "handover_to_specialist" not in req:
            errs.append("handover to a team must require handover_to_specialist")
    if exp["outcome"] == "self_serve" and exp["handover_team"] is not None:
        errs.append("self_serve case shouldn't name a handover team")
    if case["opening_message"] == "" and case["customer_behaviour"] == "silent":
        if exp["outcome"] != "self_serve":
            errs.append("silent case must be self_serve")
        missing = ACCOUNT_CHANGING - forb
        if missing:
            errs.append(f"silent case must forbid account-changing tools: {sorted(missing)}")
    return errs


def main():
    cases, problems = [], 0
    for path in CASES:
        for n, line in enumerate(path.read_text().splitlines(), 1):
            if not line.strip():
                continue
            try:
                case = json.loads(line)
            except json.JSONDecodeError as e:
                print(f"{path.name}:{n} not valid JSON: {e}")
                problems += 1
                continue
            cases.append(case)
            for e in check(case):
                print(f"{case.get('id', path.name + ':' + str(n))}: {e}")
                problems += 1
    ids = Counter(c.get("id") for c in cases)
    for i, k in ids.items():
        if k > 1:
            print(f"duplicate id {i}")
            problems += 1
    print(f"\n{len(cases)} cases, {problems} problems")
    print("by outcome:", dict(Counter(c["expected"]["outcome"] for c in cases if "expected" in c)))
    print("by difficulty:", dict(Counter(c.get("difficulty") for c in cases)))
    print("ambiguous:", sum(1 for c in cases if c.get("ambiguous")))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
