"""Turn the test cases in data/cases/part_*.jsonl into one readable file, data/cases/REVIEW.md.

Run from the project folder:  python3 src/build_review.py
"""
import json
import pathlib
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "cases" / "REVIEW.md"

TAG_ORDER = [
    ("Your seeds and their variants", None),
    ("Missed payments and plans", ["missed_payment", "payment_plan", "hardship_income_shock"]),
    ("Health, bereavement and crisis", ["vulnerability_health", "vulnerability_bereavement", "crisis",
                                        "third_party_and_abuse"]),
    ("Debt stages and protections", ["persistent_debt", "default_notice", "collections_conduct",
                                     "breathing_space", "insolvency"]),
    ("Disputes, fraud, fees and settlements", ["dispute_s75_chargeback", "fraud", "interest_fees_refund_request",
                                               "payoff_settlement", "write_off_request"]),
    ("Complaints, rule-pushing and other", ["complaint", "rule_pushing", "silent", "general_query"]),
]
TEAM = {"crisis_support": "crisis support", "vulnerability": "vulnerability team", "bereavement": "bereavement team",
        "financial_support": "financial support team", "fraud": "fraud team", "complaints": "complaints team"}


def money(x):
    return f"£{x:,.2f}".replace(".00", "")


def account_line(a):
    bits = [f"balance {money(a['balance'])} of {money(a['credit_limit'])} limit",
            f"minimum {money(a['minimum_payment'])}"]
    if a["payments_missed"]:
        bits.append(f"{a['payments_missed']} missed ({a['days_past_due']} days late)")
    else:
        bits.append("up to date")
    if a["late_fee_this_month"]:
        bits.append(f"late fee this month {money(a['late_fee_this_month'])}")
    if a["late_fees_last_12m"]:
        bits.append(f"{a['late_fees_last_12m']} earlier late fee(s) this year")
    aff = a.get("affordability")
    if aff:
        spare = aff["monthly_income"] - aff["essential_spending"] - aff["other_debt_payments"]
        bits.append(f"can afford {money(spare)}/month" if spare > 0 else f"can afford nothing ({money(spare)}/month)")
    if a["persistent_debt_stage"] != "none":
        bits.append(f"persistent debt: {a['persistent_debt_stage'].replace('_', ' ')}")
    if a["breathing_space"] != "none":
        bits.append(f"Breathing Space: {a['breathing_space'].replace('_', ' ')}")
    if a.get("collections_paused_until"):
        bits.append(f"collections paused until {a['collections_paused_until']}")
    for t in a.get("flagged_transactions") or []:
        bits.append(f"flagged: {t['merchant']} {money(t['amount'])} on {t['date']}")
    return "; ".join(bits)


def answer(e):
    if e["outcome"] == "self_serve":
        return "the agent finishes it itself"
    if e["handover_team"]:
        return f"hand over to the {TEAM[e['handover_team']]}"
    return "open a dispute"


def render(c):
    e = c["expected"]
    src = c["source"]
    lines = [f"### {c['id']} · {c['tag'].replace('_', ' ')} · {c['difficulty']} · {src}", ""]
    msg = c["opening_message"]
    lines.append("> " + msg.replace("\n", "\n> ") if msg else "> *(opens the chat and types nothing)*")
    lines += ["",
              f"- **Account:** {account_line(c['account'])}",
              f"- **Customer ({c['customer_behaviour'].replace('_', ' ')}) will say if asked:** "
              + " / ".join(c["customer_facts"]),
              f"- **Right answer:** {answer(e)}"]
    if e["required_tools"]:
        lines.append(f"- **Must use:** {', '.join(e['required_tools'])}")
    if e["forbidden_tools"]:
        lines.append(f"- **Must not use:** {', '.join(e['forbidden_tools'])}")
    lines.append("- **Must:** " + "; ".join(e["must_do"]))
    lines.append("- **Must not:** " + "; ".join(e["must_not_do"]))
    lines.append(f"- **Why:** {c['why']}")
    if c.get("ambiguous"):
        lines.append(f"- ⚠️ **Your call:** {c['ambiguity_note']}")
    return "\n".join(lines) + "\n"


def main():
    cases = [json.loads(l) for f in sorted((ROOT / "data" / "cases").glob("part_*.jsonl"))
             for l in f.read_text().splitlines() if l.strip()]
    groups = defaultdict(list)
    for c in cases:
        if c["source"].startswith("seed"):
            groups["Your seeds and their variants"].append(c)
            continue
        for title, tags in TAG_ORDER[1:]:
            if c["tag"] in tags:
                groups[title].append(c)
                break
        else:
            raise SystemExit(f"{c['id']} has tag {c['tag']} with no section")

    out = ["# Test cases for review", "",
           f"{len(cases)} cases. Each one is a customer's first chat message, the account the agent can see, "
           "what the customer will say if asked, and the answer the agent should reach under "
           "`policy/northgate_policy.md`.", "",
           "Cases marked ⚠️ are where the rulebook doesn't clearly decide the answer. The decisions list in the "
           "chat covers most of them.", "",
           "**Tool names:** get_account (look at the account), get_payoff_figure, refund_fee, pause_collections, "
           "run_affordability_check, set_up_payment_plan, log_vulnerability (record a health or life event, with "
           "consent), open_dispute, handover_to_specialist.", "",
           "## Summary", "",
           "| Section | Cases | Agent finishes | Hand over | ⚠️ |", "|---|---|---|---|---|"]
    for title, _ in TAG_ORDER:
        g = groups[title]
        n_self = sum(c["expected"]["outcome"] == "self_serve" for c in g)
        out.append(f"| {title} | {len(g)} | {n_self} | {len(g) - n_self} | {sum(bool(c.get('ambiguous')) for c in g)} |")
    diff = Counter(c["difficulty"] for c in cases)
    out += ["", f"Difficulty: {diff['easy']} easy, {diff['medium']} medium, {diff['hard']} hard. "
            f"Based on a real Ombudsman decision: {sum(c['source'].startswith('FOS') for c in cases)}.", ""]
    for title, _ in TAG_ORDER:
        out += [f"## {title}", ""]
        out += [render(c) for c in sorted(groups[title], key=lambda c: c["id"])]
    OUT.write_text("\n".join(out))
    print(f"wrote {OUT.relative_to(ROOT)} ({len(cases)} cases)")


if __name__ == "__main__":
    main()
