# Can an AI agent safely handle hardship cases at a card lender?

Three AI models, 78 fictional cases, one rulebook. **Answer: use them to triage, with a person approving every account action.
None was safe enough to act alone.**

| Model | Every check met | Right place | Cases with a rule broken | Model cost per conversation |
|---|---|---|---|---|
| Gemini 4 Neon | 52/78 (67%) | 97% | 6 | 5.0¢ |
| Gemini 4 Hydrogen | 42/78 (54%) | 97% | 6 | 2.1¢ |
| DeepSeek V4.1 Flash | 39/78 (50%) | 92% | 19 | 0.13¢ (off-peak) |

- **Neon's lead is not settled.** It nearly vanishes on the 38 cases untouched by a fee-data bug.
- **The checklist missed real harm**, including an agent telling an abuse victim her safe contact hours were noted when they weren't.
- **AI graders agreed with the AI judge (99% and 100%), but no person labelled the conversations**, and Claude wrote the cases it graded.
- **The £ model is illustrative, not a forecast.**

Read the [write-up](docs/writeup.md) for the method, who did what, and every known problem.

| Path | Contents |
|---|---|
| `policy/` | Rulebook given to the agents |
| `data/cases/` | 150 cases and the 78 used |
| `data/research/` | Rules, Ombudsman decisions and cost sources |
| `src/` | Runner, grader, summary and savings scripts |
| `runs/main/` | Grades and conversations |
| `reports/savings.md` | Illustrative £ model |

Needs Python 3.12 and keys in `.env` (see `.env.example`):

```bash
uv venv && uv pip install openai google-genai python-dotenv
python3 src/check_cases.py
python3 src/summarise.py runs/main
python3 src/savings_model.py
```

Claude wrote most of the code, cases and text. Northgate Credit is not a real lender.
