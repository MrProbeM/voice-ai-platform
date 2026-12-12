#!/usr/bin/env python3
"""Single source of numbers for the Voice AI business plan.
All rates: vendor published list prices checked Nov-Dec 2026 (see Sources page).
FX: 1 USD = 125 BDT (planning rate; Bangladesh Bank reference 124.69 on 9 Dec 2026).
"""
import json, os

FX = 125.0
OUT = os.path.dirname(os.path.abspath(__file__))

# ---- Per-minute stacks (USD per conversation minute) ----
# Talk pattern assumption: in 1 conversation minute the agent speaks ~30 sec
# (~750 characters of speech) and the caller speaks ~30 sec.
stacks = {
    "A_twilio": {  # chained API + Twilio Bangladesh termination
        "stt": 0.0092,      # Deepgram Nova-3 Multilingual streaming, list
        "llm": 0.0030,      # GPT-4o-mini class, prompt+RAG+answer, estimated
        "tts": 0.0600,      # ElevenLabs Multilingual v2 $0.08/1000 chars x 750 chars
        "telephony": 0.0560,  # Twilio SIP termination to BD mobile
        "infra": 0.0080,    # media server, recording, storage, monitoring (amortised)
    },
    "A_local": {  # chained API + local BD SIP trunk + cheaper TTS
        "stt": 0.0078,      # Deepgram Flux Multilingual streaming
        "llm": 0.0030,
        "tts": 0.0300,      # ElevenLabs Flash/Turbo $0.04/1000 chars x 750 chars
        "telephony": 0.0160,  # local SIP/IPTS route ~2.0 BDT/min
        "infra": 0.0080,
    },
    "B_local": {  # OpenAI Realtime mini (speech-to-speech) + local SIP
        "realtime": 0.0300,  # mini: caller audio $0.006 + assistant audio $0.024
        "tools": 0.0050,     # text/tool/RAG overhead allowance
        "telephony": 0.0160,
        "infra": 0.0080,
    },
    "B_flagship_twilio": {  # OpenAI Realtime flagship + Twilio BD
        "realtime": 0.0960,  # flagship: caller $0.019 + assistant $0.077
        "tools": 0.0050,
        "telephony": 0.0560,
        "infra": 0.0080,
    },
    "C_own": {  # self-hosted Bangla models on rented GPU + local SIP, at scale
        "gpu": 0.0040,       # A100 $1.39/hr, ~20 concurrent streams, ~30% utilisation allowance
        "telephony": 0.0160,
        "infra": 0.0080,
    },
}
stack_totals = {}
for k, v in stacks.items():
    usd = sum(v.values())
    stack_totals[k] = {"usd": round(usd, 4), "bdt": round(usd * FX, 2)}

# Web-call-only variant of A_local (no telephony leg)
web_usd = stacks["A_local"]["stt"] + stacks["A_local"]["llm"] + stacks["A_local"]["tts"] + stacks["A_local"]["infra"]
web = {"usd": round(web_usd, 4), "bdt": round(web_usd * FX, 2)}

# ---- Scenario P&L: blended selling price 12 BDT/min, variable = Stack A-Local ----
price = 12.0
var_bdt = stack_totals["A_local"]["bdt"]
fixed = 600000  # BDT/month, Phase 2 lean team + fixed cloud/tools (see team table)
contribution = round(price - var_bdt, 2)
scenarios = {}
for mins in (10000, 50000, 200000):
    rev = mins * price
    var = round(mins * var_bdt)
    gross = rev - var
    scenarios[str(mins)] = {"minutes": mins, "revenue": rev, "variable": var,
                            "gross": gross, "fixed": fixed, "net": gross - fixed}
be_minutes_only = round(fixed / contribution)
platform_fee_rev = 15 * 20000  # 15 clients x 20,000 BDT/month
be_with_fees = round((fixed - platform_fee_rev) / contribution)
# scenario with platform fees added (15 clients, only realistic at 50k+; show for all as illustration at 50k/200k)
scen_fees = {}
for mins in (50000, 200000):
    s = dict(scenarios[str(mins)])
    s["revenue"] += platform_fee_rev
    s["gross"] += platform_fee_rev
    s["net"] += platform_fee_rev
    scen_fees[str(mins)] = s

# ---- Team (Phase 2 lean, BDT/month) - Dhaka market bands ----
team = [
    ("Founder / Product Manager (Yeasin)", 0, "Nijer somoy; salary hisabe dhora hoyni"),
    ("Senior backend / voice engineer (WebRTC, SIP)", 180000, "Dhaka senior band 1,60,000-2,10,000"),
    ("ML / voice engineer (STT-TTS tuning)", 150000, "Mid-senior band"),
    ("Frontend developer (dashboard)", 100000, "Mid-level band"),
    ("Sales + customer support (1 jon)", 60000, "Part-time theke full-time"),
    ("Office, device, misc", 30000, ""),
    ("Cloud fixed + tools (GitHub, monitoring, domain)", 50000, "Variable API khoroch alada"),
    ("Accounting, legal, compliance retainer", 30000, ""),
]
team_total = sum(r[1] for r in team)

# ---- Phase budgets (BDT) ----
phases = {
    "phase0": {"name": "Phase 0 - Validation (week 1-2)", "items": [
        ("API credit + test call", 15000), ("Landing page + domain", 10000),
        ("Customer interview + travel", 10000), ("Misc", 5000)], },
    "phase1": {"name": "Phase 1 - MVP (week 3-8)", "items": [
        ("2 developer, 2 mash (lean/contract mix)", 500000),
        ("API + telephony test budget", 60000), ("Cloud infra", 40000),
        ("Design + misc", 30000)], },
    "phase2": {"name": "Phase 2 - Pilot SaaS (month 3-6)", "items": [
        ("Team burn, 4 mash x 6,00,000", 2400000),
        ("SIP route setup + legal + RJSC/trade licence", 300000),
        ("Sales + PoC delivery support", 200000)], },
    "phase3_reserve": {"name": "Phase 3 reserve - nijer Bangla model (month 7-12, shorto sapekkhe)", "items": [
        ("Voice data collection + annotation (200-300 hour)", 1200000),
        ("GPU training + inference (6 mash)", 900000),
        ("ML team uplift + misc", 500000)], },
}
phase_totals = {k: sum(i[1] for i in v["items"]) for k, v in phases.items()}
total_12m = sum(phase_totals.values())

# ---- One-time setup (inside phase budgets, shown separately on team page) ----
setup = [("RJSC Pvt Ltd (authorised capital 10 lakh) + stamps", 16000),
         ("Trade licence (Dhaka, IT/services) + TIN/BIN", 12000),
         ("Lawyer + professional filing fee", 30000),
         ("Trademark filing (1 class)", 10000),
         ("Bank account + seal + misc", 7000)]
setup_total = sum(x[1] for x in setup)

# ---- Verbex rate card (published) ----
verbex = [("Basic", 1000, 100, 10.00), ("Advance", 2000, 235, 8.50),
          ("Professional", 5000, 628, 8.00), ("Enterprise (20,000+ min/mash)", None, None, None)]

data = {"fx": FX, "stacks": stacks, "stack_totals": stack_totals, "web_only": web,
        "price_blended": price, "var_bdt": var_bdt, "contribution": contribution,
        "fixed_monthly": fixed, "scenarios": scenarios, "scenarios_with_fees": scen_fees,
        "be_minutes_only": be_minutes_only, "be_with_fees": be_with_fees,
        "platform_fee_rev": platform_fee_rev, "team": team, "team_total": team_total,
        "phases": phases, "phase_totals": phase_totals, "total_12m": total_12m,
        "setup": setup, "setup_total": setup_total, "verbex": verbex}
with open(os.path.join(OUT, "model.json"), "w") as f:
    json.dump(data, f, indent=1, ensure_ascii=False)
print(json.dumps({"stack_totals": stack_totals, "web_only": web,
                  "contribution": contribution, "be_minutes_only": be_minutes_only,
                  "be_with_fees": be_with_fees, "team_total": team_total,
                  "phase_totals": phase_totals, "total_12m": total_12m,
                  "setup_total": setup_total}, indent=1))
print("scenarios:", json.dumps(scenarios))
print("scen_with_fees:", json.dumps(scen_fees))
