# Voice AI Platform (Bangla)

A product-led plan and working prototype for a **Bangla-first Voice AI platform** for Bangladeshi businesses: AI phone agents that answer calls, qualify leads, book appointments, and follow up, in the language customers actually speak.

This repository holds the product documentation behind the build: a complete PRD, a business plan, and the cost model. The interactive platform prototype (dashboard, agent builder, knowledge base, batch calling, call logs, post-call analysis, billing) runs as a hosted app with a server layer, so it cannot be exported to a single HTML file; this repo therefore contains the full product spec and business case rather than the app bundle.

## Why Bangla voice AI

Most voice-AI tooling is built for English. Bangladesh runs on Bangla phone calls: clinics, e-commerce COD confirmation, logistics, real estate, education counselling. A platform that handles Bangla (including dialect variation and Bangla-English code-mixing) with low latency and predictable per-minute pricing opens a market global tools serve poorly.

## What the platform does

- **AI voice agents** created two ways: a simple prompt-based builder and a visual Flow Builder for branching conversations
- **Knowledge base** per agent, with vector search so answers come from the business's own documents
- **Phone numbers** and inbound/outbound calling, including **batch call** campaigns from a contact list
- **Call logs and transcripts** for every conversation
- **Post-call analysis**: summaries, extracted fields, and outcome tagging after each call
- **Billing** by minutes used, with usage visibility per agent
- **Test calls** from the browser before an agent goes live

## Repository contents

| File | What it is |
| --- | --- |
| `docs/prd.html` | Complete Product Requirements Document (44 pages, ~200 ID'd requirements, FR-A to FR-T): agents, flow builder, knowledge base, telephony, batch calls, analysis, billing, roles, API |
| `docs/prd-outline.md` | PRD outline |
| `docs/prd-addendum-v1.1.html` | PRD Addendum v1.1: API rules, web-call finish reasons and error cases, knowledge-base vector backends, Flow Builder warnings |
| `docs/business-plan.html` | Business plan (13 pages): market, product, go-to-market, financials |
| `docs/business-model.py` / `docs/business-model.json` | Financial model behind the business plan |
| `docs/cost-model-build.py` | Per-minute cost model builder (telephony + STT + LLM + TTS stack costing) |
| `docs/cost-model-summary.md` | Cost model summary and key numbers |

## Product approach

- **API-first MVP**: assemble telephony, speech-to-text, LLM, and text-to-speech from providers to reach a sellable product in weeks, then invest in proprietary Bangla speech models where unit economics demand it.
- **Latency and interruption handling** treated as core product requirements, not polish: a voice agent that cannot be interrupted feels broken.
- **Guardrails against hallucination**: agents answer from the knowledge base and retrieved business data, with explicit fallback behaviour.
- **Honest unit economics**: the cost model compares provider stacks per minute against market pricing before any build commitment.

## Tech stack (prototype)

- Hosted web app: dashboard, agent builder (simple + flow), knowledge base, phone numbers, batch calls, call logs, post-call analysis, billing
- Bangla test calls driven from the saved agent prompt and knowledge base
- Telephony provider integration is the next milestone; batch runs are simulations until a provider is connected

## Status

Prototype built and clickable end to end. Product documentation complete. Next steps: connect a telephony provider for real calls, pilot with first businesses, and finalise a single unified cost model.

---

Built by **Yeasin Ahammed**, Product Manager, Dhaka.
[yeasinahammed.com](https://yeasinahammed.com) · [LinkedIn](https://www.linkedin.com/in/yeasin-ahammed)
