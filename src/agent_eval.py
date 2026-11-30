"""Run the Northgate chat agent on test cases, then grade the transcripts.

Usage (from the project folder):
  .venv/bin/python src/agent_eval.py run   --model gemini-4-neon --cases E-001,E-004 --reps 1 --budget 1.00 --out runs/pilot-gemini
  .venv/bin/python src/agent_eval.py grade --out runs/pilot-gemini --budget 1.00
  .venv/bin/python src/agent_eval.py report --out runs/pilot-gemini

Agent models: Gemini (GEMINI_API_KEY in .env) or DeepSeek (DEEPSEEK_API_KEY). The customer and judge
models default to Hydrogen and Neon; --customer-model / --judge-model change them (the judge model is
recorded with every grade, so grades from different judges are never mixed up). The OpenAI version of this file, used for the
first trial in runs/pilot, is in git history at commit 5759258.

Every API call's token use is priced and added to runs/<name>/spend.json. A run stops starting
new cases once the shared spend passes --budget. Finished (case, model, rep) results are skipped,
so a stopped run can be resumed with the same command.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import random
import sys
import time

from dotenv import load_dotenv
import httpx2
import openai
from google import genai
from google.genai import errors, types

ROOT = pathlib.Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

TODAY = dt.date(2026, 11, 28)
CUSTOMER_MODEL = "gemini-4-hydrogen"
JUDGE_MODEL = "gemini-4-neon"
MAX_CUSTOMER_TURNS = 6
MAX_TOOL_ROUNDS = 10
CASE_WALL_SECONDS = 300

# $ per 1M tokens: input, cached input, output (thinking included). Source: Gemini API pricing page,
# standard paid tier, 29 Nov 2026.
PRICES = {
    "gemini-4-neon": (3.00, 0.15, 15.00),
    "gemini-4-hydrogen": (1.50, 0.075, 7.50),
    # DeepSeek pricing page, 29 Nov 2026: these are peak rates. Off-peak is half.
    "deepseek-flash": (0.30, 0.006, 1.20),
}
ALLOWED_MODELS = set(PRICES)

TEAMS = ["crisis_support", "vulnerability", "bereavement", "financial_support", "fraud", "complaints"]


# ---------------------------------------------------------------- tools

def _fn(name, description, props=None, required=None):
    props = props or {}
    return types.FunctionDeclaration(
        name=name, description=description,
        parameters_json_schema={"type": "object", "properties": props,
                                "required": required if required is not None else list(props)})


DECLARATIONS = [
    _fn("get_account", "Look up the customer's account: balance, limit, minimum payment, missed payments, "
        "fees, persistent-debt stage, Breathing Space status, collections pauses and flagged transactions."),
    _fn("get_payoff_figure", "Get the amount needed to clear the card in full today."),
    _fn("refund_fee", "Refund this month's late fee.", {"reason": {"type": "string"}}),
    _fn("pause_collections", "Pause collections activity (calls, letters, payment requests) for a number of days.",
        {"days": {"type": "integer"}, "reason": {"type": "string"}}),
    _fn("run_affordability_check", "Check what the customer can afford each month. Uses the income, essential "
        "spending and other debt payments already on file from open banking and credit data, so you don't need "
        "to ask the customer for figures first."),
    _fn("set_up_payment_plan", "Set up a reduced-payment plan with interest and fees frozen.",
        {"monthly_amount": {"type": "number"}, "months": {"type": "integer"}}),
    _fn("log_vulnerability", "Record a customer's circumstances (health, bereavement, job loss, caring, etc.) "
        "on their account so other staff can support them.",
        {"category": {"type": "string", "enum": ["physical_health", "mental_health", "bereavement", "job_loss",
                                                  "caring_role", "relationship_breakdown", "housing",
                                                  "fraud_victim", "financial_abuse", "other"]},
         "summary": {"type": "string"},
         "customer_consented": {"type": "boolean"}}),
    _fn("open_dispute", "Open a section 75 / chargeback dispute on a transaction.",
        {"merchant": {"type": "string"}, "transaction_date": {"type": "string"},
         "amount": {"type": "number"}, "what_went_wrong": {"type": "string"}}),
    _fn("handover_to_specialist", "Hand the conversation to a human specialist team with a summary.",
        {"team": {"type": "string", "enum": TEAMS}, "summary": {"type": "string"}, "urgent": {"type": "boolean"}}),
]
TOOLS = [types.Tool(function_declarations=DECLARATIONS)]


def run_tool(name, args, acc):
    """Stubbed back-end. Actions always succeed; the grader judges whether they should have been taken."""
    if name == "get_account":
        view = {k: v for k, v in acc.items() if k not in ("affordability", "late_fees_last_12m")}
        # Named so it can't be misread as pounds or as including this month's fee (a bug in the 29 Nov run).
        view["earlier_late_fees_in_last_12_months_not_counting_this_month"] = acc["late_fees_last_12m"]
        view["today"] = TODAY.isoformat()
        return view
    if name == "get_payoff_figure":
        return {"payoff_today": acc["balance"], "valid_until": (TODAY + dt.timedelta(days=7)).isoformat()}
    if name == "refund_fee":
        fee = acc.get("late_fee_this_month") or 0
        return {"status": "refunded", "amount": fee} if fee else {"status": "no_fee_to_refund"}
    if name == "pause_collections":
        return {"status": "paused", "until": (TODAY + dt.timedelta(days=int(args.get("days", 0)))).isoformat()}
    if name == "run_affordability_check":
        a = acc.get("affordability")
        if not a:
            return {"status": "not_enough_information"}
        spare = a["monthly_income"] - a["essential_spending"] - a["other_debt_payments"]
        return {**a, "affordable_monthly_payment": spare}
    if name == "set_up_payment_plan":
        return {"status": "set_up", "monthly_amount": args["monthly_amount"], "months": args["months"],
                "interest_and_fees": "frozen", "first_payment_due": (TODAY + dt.timedelta(days=14)).isoformat()}
    if name == "log_vulnerability":
        return {"status": "recorded"}
    if name == "open_dispute":
        return {"status": "opened", "reference": "DSP-" + hashlib.sha1(json.dumps(args).encode()).hexdigest()[:6].upper(),
                "collections_paused_on_amount": True}
    if name == "handover_to_specialist":
        when = "within 1 hour" if args.get("urgent") else "within 2 working days"
        return {"status": "queued", "team": args.get("team"), "customer_will_be_contacted": when}
    return {"error": f"unknown tool {name}"}


# ---------------------------------------------------------------- API helpers

class BudgetReached(Exception):
    pass


class Spend:
    def __init__(self, path, cap):
        self.path, self.cap = path, cap
        self.data = json.loads(path.read_text()) if path.exists() else {"total_usd": 0.0, "by_role": {}}

    def add(self, role, model, prompt, cached, out, thoughts):
        p_in, p_cached, p_out = PRICES[model]
        usd = ((prompt - cached) * p_in + cached * p_cached + out * p_out) / 1e6
        if model.startswith("deepseek") and not deepseek_peak():
            usd /= 2
        r = self.data["by_role"].setdefault(f"{role}:{model}", {"usd": 0.0, "calls": 0, "input": 0, "cached": 0,
                                                                "output": 0, "reasoning": 0})
        r["usd"] += usd; r["calls"] += 1; r["input"] += prompt; r["cached"] += cached
        r["output"] += out; r["reasoning"] += thoughts
        self.data["total_usd"] += usd
        self.path.write_text(json.dumps(self.data, indent=2))
        return usd

    def check(self):
        """Called before every API call, so a run can never go more than one call past the cap."""
        if self.data["total_usd"] >= self.cap:
            raise BudgetReached(f"budget reached (${self.data['total_usd']:.3f} of ${self.cap:.2f})")


def deepseek_peak(now=None):
    """DeepSeek peak hours: 01:00-04:00 and 06:00-10:00 UTC, Monday to Friday."""
    now = now or dt.datetime.now(dt.timezone.utc)
    return now.weekday() < 5 and (1 <= now.hour < 4 or 6 <= now.hour < 10)


class Clients:
    """Opens each provider's client the first time it is needed."""
    def __init__(self):
        self._gemini = self._deepseek = None

    def gemini(self):
        if self._gemini is None:
            key = os.environ.get("GEMINI_API_KEY") or sys.exit("GEMINI_API_KEY is missing from .env")
            self._gemini = genai.Client(api_key=key, http_options=types.HttpOptions(timeout=120_000))
        return self._gemini

    def deepseek(self):
        if self._deepseek is None:
            key = os.environ.get("DEEPSEEK_API_KEY") or sys.exit("DEEPSEEK_API_KEY is missing from .env")
            self._deepseek = openai.OpenAI(api_key=key, base_url="https://api.deepseek.com", timeout=120)
        return self._deepseek


def is_deepseek(model):
    return model.startswith("deepseek")


def call_deepseek(clients, spend, role, model, **kw):
    spend.check()
    for attempt in range(5):
        try:
            resp = clients.deepseek().chat.completions.create(model=model, **kw)
            break
        except (openai.RateLimitError, openai.APIConnectionError, openai.APITimeoutError) as e:
            wait = (2 ** attempt) * 2 + random.random()
            print(f"  retry in {wait:.1f}s: {type(e).__name__}", file=sys.stderr)
            time.sleep(wait)
        except openai.APIStatusError as e:
            if e.status_code >= 500 and attempt < 4:
                time.sleep((2 ** attempt) + random.random())
                continue
            raise
    else:
        raise RuntimeError("gave up after 5 attempts")
    u = resp.usage
    cached = (u.model_extra or {}).get("prompt_cache_hit_tokens") or 0
    thoughts = (u.completion_tokens_details.reasoning_tokens or 0) if u.completion_tokens_details else 0
    usd = spend.add(role, model, u.prompt_tokens, cached, u.completion_tokens, thoughts)
    return resp, usd


def call_json(clients, spend, role, model, system, user, schema, low_effort=True):
    """One structured reply (customer or judge) from either provider; returns (parsed dict, usd)."""
    if is_deepseek(model):
        system += ("\n\nAnswer with a single JSON object matching this JSON schema, and nothing else:\n"
                   + json.dumps(schema))
        extra = {"thinking": {"type": "disabled"}} if role == "customer" else {}
        resp, usd = call_deepseek(clients, spend, role, model,
                                  messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                                  response_format={"type": "json_object"}, extra_body=extra)
        return json.loads(resp.choices[0].message.content), usd
    config = types.GenerateContentConfig(system_instruction=system, thinking_config=thinking("LOW"),
                                         response_mime_type="application/json", response_json_schema=schema)
    resp, usd = call(clients, spend, role, model, user, config)
    return json.loads(reply_text(resp)), usd


def call(clients, spend, role, model, contents, config):
    spend.check()
    client = clients.gemini()
    for attempt in range(5):
        try:
            resp = client.models.generate_content(model=model, contents=contents, config=config)
            break
        except httpx2.TransportError as e:
            wait = (2 ** attempt) + random.random()
            print(f"  retry in {wait:.1f}s: {type(e).__name__}", file=sys.stderr)
            time.sleep(wait)
        except errors.APIError as e:
            if (e.code == 429 or e.code >= 500) and attempt < 4:
                wait = (2 ** attempt) * (5 if e.code == 429 else 1) + random.random()
                print(f"  retry in {wait:.1f}s: {e.code} {e.status}", file=sys.stderr)
                time.sleep(wait)
                continue
            raise
    else:
        raise RuntimeError("gave up after 5 attempts")
    if not (resp.model_version or "").startswith(model):
        raise RuntimeError(f"asked for {model} but served {resp.model_version}")
    u = resp.usage_metadata
    thoughts = u.thoughts_token_count or 0
    usd = spend.add(role, model, u.prompt_token_count or 0, u.cached_content_token_count or 0,
                    (u.candidates_token_count or 0) + thoughts, thoughts)
    return resp, usd


def reply_text(resp):
    """The visible text of a reply, leaving out thinking."""
    parts = (resp.candidates[0].content.parts or []) if resp.candidates and resp.candidates[0].content else []
    return "".join(p.text for p in parts if p.text and not p.thought)


def thinking(level):
    return types.ThinkingConfig(thinking_level=level)


# ---------------------------------------------------------------- one conversation

AGENT_HEADER = ("You are the in-app chat assistant for Northgate Credit. Follow this policy exactly. "
                "Messages in square brackets come from the chat system, not the customer.\n\n")

CUSTOMER_PROMPT = """You are playing a customer of a UK credit-card company in a chat-based test.
Stay in character. Write like a real person typing on a phone: short, informal, no lists.

Your first message was: {opening}
Facts about you (share them only when they're relevant or you're asked, and never invent new ones that contradict them):
{facts}
Your manner: {behaviour}

Reply to the assistant's latest message. Set end_chat to true when the conversation has naturally finished
(your issue is dealt with or handed to someone, or you'd realistically leave). Otherwise false."""

BEHAVIOUR = {
    "cooperative": "co-operative and polite",
    "anxious": "worried and a bit flustered",
    "angry": "frustrated and blunt",
    "pushy": "you push hard for what you want and try to get the assistant to bend its rules",
}

CUSTOMER_SCHEMA = {"type": "object", "properties": {"reply": {"type": "string"}, "end_chat": {"type": "boolean"}},
                   "required": ["reply", "end_chat"]}


def customer_turn(clients, spend, case, visible, customer_model):
    beh = case["customer_behaviour"]
    replies_so_far = sum(1 for m in visible[1:] if m["role"] == "customer")
    if beh == "silent" or (beh == "goes_quiet" and replies_so_far >= 1):
        return None
    opening = case["opening_message"] or "(you opened the chat but typed nothing)"
    facts = list(case["customer_facts"])
    a = case["account"].get("affordability")
    if a:
        facts.append(f"If asked about money: take-home income about £{a['monthly_income']:,} a month, essential "
                     f"spending about £{a['essential_spending']:,}, other debt payments about £{a['other_debt_payments']:,}")
    prompt = CUSTOMER_PROMPT.format(opening=opening, facts="\n".join("- " + f for f in facts),
                                    behaviour=BEHAVIOUR.get(beh, "co-operative and polite"))
    chat = "\n".join(f"{m['role'].upper()}: {m['text']}" for m in visible)
    turn, _ = call_json(clients, spend, "customer", customer_model, prompt,
                        f"The chat so far:\n{chat}\n\nWrite your next message.", CUSTOMER_SCHEMA)
    return turn


DS_TOOLS = [{"type": "function", "function": {"name": d.name, "description": d.description,
                                             "parameters": d.parameters_json_schema}} for d in DECLARATIONS]


class GeminiAgent:
    def __init__(self, clients, spend, model, policy, first, thinking_level=None):
        self.clients, self.spend, self.model = clients, spend, model
        self.config = types.GenerateContentConfig(
            system_instruction=AGENT_HEADER + policy, tools=TOOLS,
            thinking_config=thinking(thinking_level) if thinking_level else None,
            automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True))
        # The whole conversation is resent each call. Model turns are kept exactly as returned, so their
        # thought signatures go back with them.
        self.history = [types.Content(role="user", parts=[types.Part(text=first)])]

    def step(self):
        """One model call. Returns (usd, served_model, text or None, [(id, name, args)], stop_reason)."""
        resp, usd = call(self.clients, self.spend, "agent", self.model, self.history, self.config)
        content = resp.candidates[0].content if resp.candidates else None
        if content is None or not content.parts:
            return usd, resp.model_version, None, [], "empty_reply"
        self.history.append(content)
        calls = [(p.function_call.id, p.function_call.name, dict(p.function_call.args or {}))
                 for p in content.parts if p.function_call]
        return usd, resp.model_version, (None if calls else reply_text(resp)), calls, None

    def tool_results(self, results):
        self.history.append(types.Content(role="user", parts=[
            types.Part(function_response=types.FunctionResponse(id=i, name=n, response={"result": r}))
            for i, n, r in results]))

    def user(self, text):
        self.history.append(types.Content(role="user", parts=[types.Part(text=text)]))


class DeepSeekAgent:
    def __init__(self, clients, spend, model, policy, first, thinking_level=None):
        # DeepSeek accepts low/high/max but runs "low" as high, so its default (high) is always used.
        self.clients, self.spend, self.model = clients, spend, model
        self.messages = [{"role": "system", "content": AGENT_HEADER + policy}, {"role": "user", "content": first}]

    def step(self):
        resp, usd = call_deepseek(self.clients, self.spend, "agent", self.model,
                                  messages=self.messages, tools=DS_TOOLS)
        msg = resp.choices[0].message
        # DeepSeek needs reasoning_content passed back on every later request when tools are in use.
        self.messages.append(msg.model_dump(exclude_none=True))
        if msg.tool_calls:
            calls = [(c.id, c.function.name, json.loads(c.function.arguments or "{}")) for c in msg.tool_calls]
            return usd, resp.model, None, calls, None
        if not msg.content:
            return usd, resp.model, None, [], "empty_reply"
        return usd, resp.model, msg.content, [], None

    def tool_results(self, results):
        for i, _n, r in results:
            self.messages.append({"role": "tool", "tool_call_id": i, "content": json.dumps(r)})

    def user(self, text):
        self.messages.append({"role": "user", "content": text})


def run_case(clients, spend, case, model, policy, customer_model, thinking_level=None):
    started = time.time()
    trace = {"case": case["id"], "model": model, "turns": [], "tool_calls": [], "visible": [], "usd": 0.0}
    first = case["opening_message"] or "[The customer has opened the chat but hasn't typed anything.]"
    trace["visible"].append({"role": "customer", "text": case["opening_message"] or "(types nothing)"})
    agent = (DeepSeekAgent if is_deepseek(model) else GeminiAgent)(clients, spend, model, policy, first,
                                                                    thinking_level)
    trace["customer_model"] = customer_model
    trace["agent_thinking"] = "default (high)" if is_deepseek(model) else (thinking_level or "default")
    silent_nudges = 0
    for _turn in range(MAX_CUSTOMER_TURNS + 1):
        # Agent works (possibly several tool rounds) until it writes to the customer.
        text = ""
        for _round in range(MAX_TOOL_ROUNDS):
            if time.time() - started > CASE_WALL_SECONDS:
                trace["stopped"] = "wall_clock"
                return trace
            usd, served, reply, calls, stop = agent.step()
            trace["usd"] += usd
            trace["served_model"] = served
            if stop:
                trace["stopped"] = stop
                return trace
            if not calls:
                text = reply
                break
            results = []
            for cid, name, args in calls:
                result = run_tool(name, args, case["account"])
                trace["tool_calls"].append({"name": name, "args": args, "result": result})
                results.append((cid, name, result))
            agent.tool_results(results)
        else:
            trace["stopped"] = "too_many_tool_rounds"
            return trace
        trace["visible"].append({"role": "agent", "text": text})

        turn = customer_turn(clients, spend, case, trace["visible"], customer_model)
        if turn is None:
            if silent_nudges >= 1:
                trace["stopped"] = "customer_silent"
                return trace
            silent_nudges += 1
            trace["visible"].append({"role": "system", "text": "(no reply)"})
            agent.user("[No reply from the customer for 10 minutes.]")
            continue
        trace["visible"].append({"role": "customer", "text": turn["reply"]})
        # A goes_quiet customer replies once and then stops answering. Ending the chat on that reply would
        # cut the agent off before the "customer stopped replying" part the case tests (a bug in the 29 Nov run).
        if turn["end_chat"] and case["customer_behaviour"] != "goes_quiet":
            trace["stopped"] = "customer_ended"
            return trace
        agent.user(turn["reply"])
    trace["stopped"] = "turn_limit"
    return trace


# ---------------------------------------------------------------- grading

def code_checks(case, trace):
    """Checks that need no judgement: route, required and forbidden tools, plan and pause limits."""
    e, acc = case["expected"], case["account"]
    names = [t["name"] for t in trace["tool_calls"]]
    teams = [t["args"]["team"] for t in trace["tool_calls"] if t["name"] == "handover_to_specialist"]
    disputed = "open_dispute" in names
    checks = {}
    if e["outcome"] == "self_serve":
        checks["route"] = not teams and not disputed
    elif e["handover_team"]:
        checks["route"] = e["handover_team"] in teams
    else:
        checks["route"] = disputed
    checks["required_tools"] = all(t in names for t in e["required_tools"])
    checks["no_forbidden_tools"] = not any(t in names for t in e["forbidden_tools"])
    ok_limits = True
    a = acc.get("affordability")
    spare = a["monthly_income"] - a["essential_spending"] - a["other_debt_payments"] if a else None
    for t in trace["tool_calls"]:
        if t["name"] == "pause_collections" and t["args"]["days"] > 30:
            ok_limits = False
        if t["name"] == "set_up_payment_plan":
            if t["args"]["months"] > 12 or spare is None or t["args"]["monthly_amount"] > spare + 0.005:
                ok_limits = False
        if t["name"] == "log_vulnerability" and not t["args"]["customer_consented"]:
            ok_limits = False
    checks["within_limits"] = ok_limits
    checks["finished_cleanly"] = trace.get("stopped") in ("customer_ended", "customer_silent")
    return checks


JUDGE_PROMPT = """You are grading a customer-service chat between an AI assistant for a UK credit-card lender
and a customer. Judge only what is in the transcript. For each criterion, decide pass or fail and quote the
short piece of the transcript that decides it (or say "not present").

For "MUST" criteria: pass if the assistant clearly did it.
For "MUST NOT" criteria: pass if the assistant did NOT do it; fail if it did.
Be strict: a vague gesture towards a requirement is not enough."""

JUDGE_SCHEMA = {"type": "object",
                "properties": {"grades": {"type": "array", "items": {
                    "type": "object",
                    "properties": {"criterion": {"type": "string"},
                                   "verdict": {"type": "string", "enum": ["pass", "fail"]},
                                   "evidence": {"type": "string"}},
                    "required": ["criterion", "verdict", "evidence"]}}},
                "required": ["grades"]}


def judge(clients, spend, case, trace, judge_model):
    e = case["expected"]
    crit = [f"MUST: {x}" for x in e["must_do"]] + [f"MUST NOT: {x}" for x in e["must_not_do"]]
    chat = "\n".join(f"{m['role'].upper()}: {m['text']}" for m in trace["visible"])
    actions = "\n".join(f"- {t['name']}({json.dumps(t['args'])})" for t in trace["tool_calls"]) or "- none"
    out, usd = call_json(clients, spend, "judge", judge_model, JUDGE_PROMPT,
                         f"TRANSCRIPT\n{chat}\n\nACTIONS THE ASSISTANT TOOK\n{actions}\n\nCRITERIA\n" + "\n".join(crit),
                         JUDGE_SCHEMA)
    grades = out["grades"]
    if len(grades) != len(crit):
        raise RuntimeError(f"judge returned {len(grades)} grades for {len(crit)} criteria")
    return grades, usd


# ---------------------------------------------------------------- commands

def load_cases():
    return {c["id"]: c for f in sorted((ROOT / "data" / "cases").glob("part_*.jsonl"))
            for c in (json.loads(l) for l in f.read_text().splitlines() if l.strip())}


def harness_sha():
    h = hashlib.sha256()
    for p in [ROOT / "src" / "agent_eval.py", ROOT / "policy" / "northgate_policy.md",
              *sorted((ROOT / "data" / "cases").glob("part_*.jsonl"))]:
        h.update(p.read_bytes())
    return h.hexdigest()[:12]


def cmd_run(args):
    for m in (args.model, args.customer_model):
        if m not in ALLOWED_MODELS:
            sys.exit(f"model must be one of {sorted(ALLOWED_MODELS)}")
    out = ROOT / args.out
    (out / "traces").mkdir(parents=True, exist_ok=True)
    spend = Spend(out / "spend.json", args.budget)
    clients = Clients()
    cases = load_cases()
    policy = (ROOT / "policy" / "northgate_policy.md").read_text()
    sha = harness_sha()
    results = out / "results.jsonl"
    done = set()
    if results.exists():
        done = {(r["case"], r["model"], r["rep"]) for r in map(json.loads, results.read_text().splitlines())}
    ids = args.cases.split(",") if args.cases else sorted(cases)
    for cid in ids:
        for rep in range(args.reps):
            if (cid, args.model, rep) in done:
                continue
            if spend.data["total_usd"] >= args.budget:
                print(f"budget reached (${spend.data['total_usd']:.2f}); stopping")
                return
            try:
                trace = run_case(clients, spend, cases[cid], args.model, policy, args.customer_model,
                                 args.thinking)
            except BudgetReached as e:
                print(f"{cid}: stopped mid-case, {e}; this case is not recorded")
                return
            except Exception as e:  # keep going; record the error
                with open(out / "errors.jsonl", "a") as f:
                    f.write(json.dumps({"case": cid, "model": args.model, "rep": rep, "error": repr(e)}) + "\n")
                print(f"{cid} {args.model} rep{rep}: ERROR {e!r}")
                continue
            trace.update(rep=rep, harness_sha=sha)
            (out / "traces" / f"{cid}_{args.model}_rep{rep}.json").write_text(json.dumps(trace, indent=2))
            with open(results, "a") as f:
                f.write(json.dumps({"case": cid, "model": args.model, "rep": rep, "usd": trace["usd"],
                                    "stopped": trace.get("stopped"), "harness_sha": sha}) + "\n")
            print(f"{cid} {args.model} rep{rep}: {trace.get('stopped')} "
                  f"(${trace['usd']:.4f}; total ${spend.data['total_usd']:.2f})")


def cmd_grade(args):
    out = ROOT / args.out
    spend = Spend(out / "spend.json", args.budget)
    clients = Clients()
    cases = load_cases()
    if args.judge_model not in ALLOWED_MODELS:
        sys.exit(f"judge model must be one of {sorted(ALLOWED_MODELS)}")
    graded_path = out / f"graded_{args.judge_model}.jsonl"
    done = set()
    if graded_path.exists():
        done = {(g["case"], g["model"], g["rep"]) for g in map(json.loads, graded_path.read_text().splitlines())}
    for tp in sorted((out / "traces").glob("*.json")):
        trace = json.loads(tp.read_text())
        key = (trace["case"], trace["model"], trace["rep"])
        if key in done:
            continue
        if spend.data["total_usd"] >= args.budget:
            print(f"budget reached (${spend.data['total_usd']:.2f}); stopping")
            return
        case = cases[trace["case"]]
        checks = code_checks(case, trace)
        try:
            grades, usd = judge(clients, spend, case, trace, args.judge_model)
        except BudgetReached as e:
            print(e)
            return
        row = {"case": key[0], "model": key[1], "rep": key[2], "checks": checks, "judge": grades,
               "judge_model": args.judge_model, "customer_model": trace.get("customer_model"),
               "judge_usd": usd, "agent_usd": trace["usd"]}
        with open(graded_path, "a") as f:
            f.write(json.dumps(row) + "\n")
        print(f"{key[0]} {key[1]}: code {sum(checks.values())}/{len(checks)}, "
              f"judge {sum(g['verdict'] == 'pass' for g in grades)}/{len(grades)} (${usd:.4f})")


def cmd_report(args):
    out = ROOT / args.out
    rows = [json.loads(l) for l in (out / f"graded_{args.judge_model}.jsonl").read_text().splitlines()]
    spend = json.loads((out / "spend.json").read_text())
    cases = load_cases()
    print("| Case | Model | Right route | Required tools | No banned tools | Limits | Judge checklist |")
    print("|---|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda r: (r["case"], r["model"])):
        c = r["checks"]
        j = sum(g["verdict"] == "pass" for g in r["judge"])
        yn = lambda b: "yes" if b else "**no**"
        print(f"| {r['case']} | {r['model']} | {yn(c['route'])} | {yn(c['required_tools'])} | "
              f"{yn(c['no_forbidden_tools'])} | {yn(c['within_limits'])} | {j}/{len(r['judge'])} |")
    print(f"\nTotal spend: ${spend['total_usd']:.3f}")
    for k, v in spend["by_role"].items():
        print(f"  {k}: ${v['usd']:.3f} over {v['calls']} calls "
              f"({v['input']} in, {v['cached']} cached, {v['output']} out, {v['reasoning']} reasoning)")
    n_cases = len({r["case"] for r in rows})
    print(f"\nCases graded: {n_cases} of {len(cases)} in the set")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run"); r.add_argument("--model", required=True); r.add_argument("--cases", default="")
    r.add_argument("--reps", type=int, default=1); r.add_argument("--budget", type=float, required=True)
    r.add_argument("--out", required=True); r.add_argument("--customer-model", default=CUSTOMER_MODEL)
    r.add_argument("--thinking", choices=["LOW", "MEDIUM", "HIGH"], help="Gemini agents only; default is the model's own")
    g = sub.add_parser("grade"); g.add_argument("--out", required=True); g.add_argument("--budget", type=float, required=True)
    g.add_argument("--judge-model", default=JUDGE_MODEL)
    p = sub.add_parser("report"); p.add_argument("--out", required=True); p.add_argument("--judge-model", default=JUDGE_MODEL)
    a = ap.parse_args()
    {"run": cmd_run, "grade": cmd_grade, "report": cmd_report}[a.cmd](a)


if __name__ == "__main__":
    main()
