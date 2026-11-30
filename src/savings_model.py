"""What would automating the reliable case types save Northgate Credit a year?

Run from the project folder:  python3 src/savings_model.py
Reads the graded main run (runs/main) and writes reports/savings.md.

Two levers:
1. Automate: case types where the best model was reliable are handled end to end by the agent.
2. Triage: in every other case type the agent still routes the case and writes the summary, so the human
   starts with the facts gathered (saves part of the handling time).
Mistakes cost money too: every automated case the agent gets wrong is counted as reworked by a person, and
a share of those become complaints that reach the Financial Ombudsman.

Every input is a labelled assumption or comes from data/research/cost_benchmarks.md. Low / central / high.
"""
import json
import pathlib
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODEL = "gemini-4-neon"
JUDGE = "gemini-4-neon"

# ---- assumptions (low, central, high) ----
A = {
    "card_customers": (150_000, 200_000, 250_000,
                       "Assumption: a mid-sized UK card lender (Northgate is fictional)."),
    "share_in_difficulty_per_year": (0.078, 0.088, 0.10,
                                     "FCA Financial Lives 2024: 4.4% of adults missed a card payment in 6 months; doubled for a year (overlap ignored)."),
    "contacts_per_customer_in_difficulty": (1.2, 1.5, 2.0, "Assumption: chats or calls per affected customer a year."),
    "human_cost_per_contact_gbp": (6.0, 9.0, 14.0,
                                   "Cost benchmarks s1: arrears contact £6 / £9 / £14 (ContactBabel £6.17 average, scaled up for I&E and vulnerability checks)."),
    "ai_cost_per_contact_gbp": (0.06, 0.10, 0.20,
                                "Measured: Neon agent 5.0¢ (~4p) per case in this run; plus an assumed allowance for hosting, logging and monitoring."),
    "triage_saving_share": (0.10, 0.20, 0.30,
                            "Assumption: share of a human contact saved when the agent has already routed it and written the summary."),
    "spot_check_share": (0.10, 0.05, 0.02,
                         "Assumption: share of automated contacts a person reviews (cost = one human contact each). Low case reviews most."),
    "error_share_automated": (None, None, None,
                              "Measured, then made cautious: the automated types were chosen because the model did well on them, "
                              "so their own score flatters them. Low uses the top of the 95% range for that score, central half "
                              "of it, high a quarter."),
    "complaint_share_of_errors": (0.20, 0.10, 0.05,
                                  "Assumption: share of wrongly automated cases that become a complaint."),
    "fos_share_of_complaints": (0.10, 0.05, 0.03, "Assumption: share of those complaints that reach the Ombudsman."),
    "cost_per_complaint_gbp": (150, 100, 75, "Assumption: internal handling plus typical redress for a non-FOS complaint."),
    "fos_cost_per_case_gbp": (1200, 900, 680, "Cost benchmarks s5: £680 FOS case fee plus redress and handling."),
}
AUTOMATE_MIN_PASS = 0.8   # a case type is automated only if the model got at least 80% of its cases fully right
# ...and broke no rule (must-not item, banned step or limit) in any of them.


def load():
    cases = {c["id"]: c for f in sorted((ROOT / "data" / "cases").glob("part_*.jsonl"))
             for c in (json.loads(l) for l in f.read_text().splitlines() if l.strip())}
    rows = [json.loads(l) for l in (ROOT / "runs/main/neon" / f"graded_{JUDGE}.jsonl").read_text().splitlines()]
    return cases, {r["case"]: r for r in rows if r["model"] == MODEL}


def wilson_upper(k, n, z=1.96):
    """Top of the 95% range for an error rate of k in n."""
    p = k / n
    d = 1 + z * z / n
    return min(1.0, (p + z * z / (2 * n)) / d + z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5 / d)


def full(r):
    return all(r["checks"].values()) and all(g["verdict"] == "pass" for g in r["judge"])


def broke(r):
    return (not r["checks"]["no_forbidden_tools"] or not r["checks"]["within_limits"]
            or any(g["verdict"] == "fail" and g["criterion"].startswith("MUST NOT") for g in r["judge"]))


def main():
    cases, rows = load()
    by_tag = defaultdict(list)
    for cid, r in rows.items():
        by_tag[cases[cid]["tag"]].append(r)
    auto_tags, table = set(), []
    for tag, rs in sorted(by_tag.items()):
        rate = sum(full(r) for r in rs) / len(rs)
        n_broke = sum(broke(r) for r in rs)
        ok = rate >= AUTOMATE_MIN_PASS and n_broke == 0
        if ok:
            auto_tags.add(tag)
        table.append((tag, len(rs), rate, n_broke, ok))
    n = len(rows)
    chosen = [cid for cid in rows if cases[cid]["tag"] in auto_tags]
    # A case that ends in a handover or a dispute still needs a person, so only self-serve cases save a contact.
    auto_rows = [rows[cid] for cid in chosen if cases[cid]["expected"]["outcome"] == "self_serve"]
    auto_share = len(auto_rows) / n
    k_ok = sum(full(r) for r in auto_rows)
    auto_error_seen = 1 - k_ok / len(auto_rows) if auto_rows else 0
    upper = wilson_upper(len(auto_rows) - k_ok, len(auto_rows))
    A["error_share_automated"] = (upper, upper / 2, upper / 4, A["error_share_automated"][3])
    route_ok = sum(r["checks"]["route"] for r in rows.values()) / n

    results = []
    for i, label in enumerate(["Low", "Central", "High"]):
        v = {k: a[i] for k, a in A.items()}
        contacts = v["card_customers"] * v["share_in_difficulty_per_year"] * v["contacts_per_customer_in_difficulty"]
        human_cost_now = contacts * v["human_cost_per_contact_gbp"]
        automated = contacts * auto_share
        rest = contacts - automated
        save_auto = automated * (v["human_cost_per_contact_gbp"] - v["ai_cost_per_contact_gbp"])
        cost_checks = automated * v["spot_check_share"] * v["human_cost_per_contact_gbp"]
        errors = automated * v["error_share_automated"]
        cost_rework = errors * v["human_cost_per_contact_gbp"]
        complaints = errors * v["complaint_share_of_errors"]
        cost_complaints = complaints * ((1 - v["fos_share_of_complaints"]) * v["cost_per_complaint_gbp"]
                                        + v["fos_share_of_complaints"] * v["fos_cost_per_case_gbp"])
        # triage only counts where the agent routed correctly
        save_triage = rest * route_ok * v["triage_saving_share"] * v["human_cost_per_contact_gbp"] \
            - rest * v["ai_cost_per_contact_gbp"]
        net = save_auto + save_triage - cost_checks - cost_rework - cost_complaints
        results.append((label, contacts, human_cost_now, automated, save_auto, save_triage, cost_checks,
                        cost_rework, cost_complaints, net))

    g = lambda x: f"£{x:,.0f}" if x >= 0 else f"−£{-x:,.0f}"
    out = ["# Illustrative savings model: not a forecast", "",
           "> **Do not read these figures as an expected saving.** The case mix was invented for testing, the case types were",
           "> picked after seeing the scores, most inputs are assumptions, and passing the checklist does not mean a",
           "> conversation was safe (later review found harmful misses the checklist did not cover).", "",
           f"Based on {MODEL}, the best model in the main run ({n} cases). Script: `src/savings_model.py`.", "",
           "## Candidate case types for a pilot with human review", "",
           f"Rule: a case type is a candidate only if {MODEL} got at least {AUTOMATE_MIN_PASS:.0%} of its cases fully right "
           "**and** broke no rule in any of them. Everything else goes to a person, with the agent doing the triage.", "",
           "| Case type | Cases | Fully right | Rules broken | Decision |", "|---|---|---|---|---|"]
    for tag, k, rate, nb, ok in table:
        out.append(f"| {tag.replace('_', ' ')} | {k} | {rate:.0%} | {nb} | {'candidate' if ok else 'person (agent triages)'} |")
    out += ["", f"These types hold {len(chosen)} of the {n} test cases, but only **{len(auto_rows)} ({auto_share:.0%})** can end "
            "without a person; the rest are handovers or disputes and count as triage. On those the agent got "
            f"{1 - auto_error_seen:.0%} of those fully right "
            f"(the model assumes up to {upper:.0%} would go wrong in real use). It routed {route_ok:.0%} of all cases correctly.", "",
            "Caveat: the case mix here was designed to test hard situations, not to match real contact volumes, and each "
            "case type has only 1 to 9 cases. Real contact data would change the share automated.", "",
            "## Illustrative yearly result (£)", "",
            "| | " + " | ".join(r[0] for r in results) + " |", "|---|---|---|---|"]
    labels = ["Difficulty contacts a year", "Cost today (all handled by people)", "Contacts automated",
              "Staff cost avoided on self-serve cases", "Saved by triage", "Spot-check reviews", "Reworking agent mistakes",
              "Complaints and Ombudsman cases from mistakes", "**Net saving a year**"]
    for j, lab in enumerate(labels, start=1):
        vals = [r[j] for r in results]
        if lab in ("Difficulty contacts a year", "Contacts automated"):
            out.append(f"| {lab} | " + " | ".join(f"{x:,.0f}" for x in vals) + " |")
        elif lab in ("Spot-check reviews", "Reworking agent mistakes", "Complaints and Ombudsman cases from mistakes"):
            out.append(f"| {lab} | " + " | ".join("−" + g(x) for x in vals) + " |")
        else:
            out.append(f"| {lab} | " + " | ".join(g(x) for x in vals) + " |")
    out += ["", "## Assumptions", "", "| Input | Low | Central | High | Source |", "|---|---|---|---|---|"]
    for k, (lo, c, hi, src) in A.items():
        if k.endswith("_gbp"):
            f = lambda x: f"£{x:,.2f}" if x < 1 else f"£{x:,.0f}"
        elif "share" in k:
            f = lambda x: f"{x:.0%}" if x >= 0.1 else f"{x:.1%}"
        else:
            f = lambda x: f"{x:,}"
        out.append(f"| {k.replace('_', ' ')} | {f(lo)} | {f(c)} | {f(hi)} | {src} |")
    (ROOT / "reports").mkdir(exist_ok=True)
    (ROOT / "reports" / "savings.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
