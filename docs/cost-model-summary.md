# Cost Model Summary

Per-minute economics for the Bangla Voice AI platform, comparing provider stacks (telephony + speech-to-text + LLM + text-to-speech) against market pricing.

Two scenarios were modelled, and they deliberately disagree; the gap is documented rather than hidden:

| Scenario | Team assumption | Monthly burn | Stack A cost per minute | 12-month need |
| --- | --- | --- | --- | --- |
| Business plan (full team) | Full product + engineering team | BDT 600,000 | 17.02 BDT/min | ~BDT 61.7 lakh (lean plan) |
| Cost model workbook (lean team) | Lean founding team | BDT 195,000 | 10.94 BDT/min | ~BDT 22.4 lakh funding need |

Key takeaways:

- API-assembled stacks land around **10-13 BDT per minute**, while the local market reference price is roughly **8-10 BDT per minute**, so margin depends on stack choice, call volume pricing, and eventually proprietary Bangla STT/TTS.
- An API-based MVP is feasible in **2-4 weeks**; a production SaaS takes **3-6 months** with a small team; own Bangla speech models are a **1-2 year** investment.
- The hardest product problems are latency and interruption handling, Bangla dialects and code-mixing, telephony regulation, hallucination guardrails, and per-minute cost.

Source: `cost-model-build.py` builds the workbook model; `business-model.py` and `business-model.json` hold the business-plan financial model.

---

Built by **Yeasin Ahammed**, Product Manager, Dhaka.
