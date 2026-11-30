"""Compare the blind Claude grades with the Neon judge's grades on the same transcripts.

Run from the project folder:  python3 src/compare_judges.py
Reads runs/blind/verdicts_*.json, runs/blind/key.json and runs/main/<model>/graded_gemini-4-neon.jsonl.
Writes runs/blind/comparison.md.
"""
import json
import pathlib
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
BLIND = ROOT / "runs" / "blind"
FOLDER = {"gemini-4-neon": "neon", "gemini-4-hydrogen": "hydrogen", "deepseek-flash": "deepseek"}


def kappa(pairs):
    """Cohen's kappa: agreement beyond what two graders would reach by chance."""
    n = len(pairs)
    if not n:
        return float("nan")
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in ("pass", "fail")) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def main():
    key = json.loads((BLIND / "key.json").read_text())
    claude = {}
    for f in sorted(BLIND.glob("verdicts_*.json")):
        claude.update(json.loads(f.read_text()))
    neon = {}
    for folder in FOLDER.values():
        for l in (ROOT / "runs" / "main" / folder / "graded_gemini-4-neon.jsonl").read_text().splitlines():
            r = json.loads(l)
            neon[(r["case"], r["model"])] = {g["criterion"].strip(): g for g in r["judge"]}

    pairs, by_model, by_kind, rows, missing = [], defaultdict(list), defaultdict(list), [], []
    case_level = defaultdict(list)
    for bid, k in sorted(key.items()):
        if bid not in claude:
            missing.append(bid)
            continue
        ng = neon[(k["case"], k["model"])]
        ng_list = list(ng)
        for i, g in enumerate(claude[bid]):
            crit = g["criterion"].strip()
            if crit not in ng:
                # The judge sometimes retypes a criterion slightly; fall back to its position in the list.
                if i < len(ng_list) and ng_list[i].split(":")[0] == crit.split(":")[0]:
                    crit_n = ng_list[i]
                    ng = {**ng, crit: ng[crit_n]}
                else:
                    missing.append(f"{bid}: {crit[:50]}")
                    continue
            a, b = ng[crit]["verdict"], g["verdict"]
            pairs.append((a, b))
            by_model[k["model"]].append((a, b))
            by_kind["MUST NOT" if crit.startswith("MUST NOT") else "MUST"].append((a, b))
            if a != b:
                rows.append((bid, k, crit, a, b, ng[crit]["evidence"], g["evidence"], g.get("note", "")))
        case_level[k["model"]].append((
            all(ng[c.strip()]["verdict"] == "pass" for c in ng),
            all(g["verdict"] == "pass" for g in claude[bid])))

    def line(name, ps):
        agree = sum(a == b for a, b in ps)
        n_kind = Counter((a, b) for a, b in ps)
        return (f"| {name} | {len(ps)} | {agree}/{len(ps)} ({100 * agree / len(ps):.0f}%) | {kappa(ps):.2f} | "
                f"{n_kind[('pass', 'fail')]} | {n_kind[('fail', 'pass')]} |")

    out = ["# Blind check: Claude vs the Neon judge", "",
           f"{len(key)} transcripts (20 per model), shuffled and labelled T01–T60 so the Claude graders didn't know "
           "which model wrote each one or how Neon graded it. Same criteria and grading rules as Neon.", "",
           "Kappa: agreement beyond chance (1 = perfect, 0 = no better than chance; above 0.6 is usually called substantial).", "",
           "| Slice | Items | Agree | Kappa | Neon pass, Claude fail | Neon fail, Claude pass |",
           "|---|---|---|---|---|---|", line("All items", pairs)]
    for k, ps in sorted(by_kind.items()):
        out.append(line(k + " items", ps))
    for m, ps in sorted(by_model.items()):
        out.append(line(f"Transcripts by {m}", ps))

    out += ["", "## Pass rate per transcript (all judge items passed)", "",
            "Is Neon kinder to its own transcripts than an outside grader is?", "",
            "| Model | Neon says | Claude says |", "|---|---|---|"]
    for m, cs in sorted(case_level.items()):
        out.append(f"| {m} | {sum(a for a, _ in cs)}/{len(cs)} | {sum(b for _, b in cs)}/{len(cs)} |")

    out += ["", f"## Every disagreement ({len(rows)})", ""]
    for bid, k, crit, a, b, ea, eb, note in rows:
        out.append(f"- **{bid}** ({k['case']}, {k['model']}) {crit}\n  - Neon: **{a}**: {ea[:220]}\n"
                   f"  - Claude: **{b}**: {eb[:220]}" + (f"\n  - Claude's note: {note}" if note else ""))
    notes = [(bid, g["criterion"], g["note"]) for bid, gs in claude.items() for g in gs if g.get("note")]
    out += ["", f"## Criteria the Claude graders flagged as badly worded ({len(notes)})", ""]
    out += [f"- {bid} ({key[bid]['case']}): {c} — {n}" for bid, c, n in notes]
    if missing:
        out += ["", "## Not matched", ""] + [f"- {m}" for m in missing]
    (BLIND / "comparison.md").write_text("\n".join(out) + "\n")
    print("\n".join(out[:20]))
    print(f"... {len(rows)} disagreements, {len(notes)} flagged criteria, {len(missing)} unmatched")


if __name__ == "__main__":
    main()
