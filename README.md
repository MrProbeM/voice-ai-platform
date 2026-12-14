# Voice AI Platform (Bangla)

A product-led plan and working prototype for a **Bangla-first Voice AI platform** for Bangladeshi businesses: AI phone agents that answer calls, qualify leads, book appointments, and follow up, in the language customers actually speak.

This repository holds the product documentation behind the build — a complete PRD, a business plan, and the cost model — plus the platform itself: a static build of the full app (dashboard, agent builder, knowledge base, batch calling, call logs, post-call analysis, billing) in [`app/index.html`](app/index.html).

## Live platform

**The platform is live at [yeasinahammed.com/voiceai](https://yeasinahammed.com/voiceai/).**

The static build in `app/index.html` is the same app that runs there:

- **Google sign-in** with per-user data saved in **Firestore**, so agents, knowledge bases, and call logs persist between visits
- **Browser test calls**: talk to your agent through the microphone, with text-to-speech replies in Bangla and English, driven from the saved agent prompt and knowledge base
- Dashboard, simple + Flow Builder agent creation, knowledge base, phone numbers, batch calls, call logs, post-call analysis, **agent analytics**, and billing by minutes

### Update — 14 Dec 2026 (AI Projects Week, Day 2)

- **Agent Analytics screen**: total calls, minutes, average call length, completion rate, calls over the last 7 days, caller-sentiment split, top knowledge-base topics, and a per-agent performance table. Everything is computed live from your own call logs in the app (including the sample calls it starts with) — no invented metrics.
- **Smarter browser test calls**: synonym-aware knowledge-base matching across Bangla, English and Roman Bangla (so "dam koto?" or "bayna ferot?" can find the right KB entry), title-weighted scoring, caller-name memory during the call, complaint/human-handoff handling with a callback offer, Bangladeshi phone-number capture (Bangla digits included), clarifying questions that list what the agent can answer, and escalation to a callback after two unanswered questions. This is client-side keyword logic in the browser — no LLM is called during a test call.
- The updated build is in [`app/index.html`](app/index.html) in this repo. Uploading it to yeasinahammed.com/voiceai needs the site owner's device browser, so the live site may lag this repo until that upload happens.

One honest limit: **real phone and batch calling still need a telephony provider connection**, so outbound/inbound phone calls are simulations for now. Browser test calls are real. Connecting a telephony provider is the next milestone.

## Why Bangla voice AI

Most voice-AI tooling is built for English. Bangladesh runs on Bangla phone calls: clinics, e-commerce COD confirmation, logistics, real estate, education counselling. A platform that handles Bangla (including dialect variation and Bangla-English code-mixing) with low latency and predictable per-minute pricing opens a market global tools serve poorly.

## What the platform does

- **AI voice agents** created two ways: a simple prompt-based builder and a visual Flow Builder for branching conversations
- **Knowledge base** per agent, with vector search so answers come from the business's own documents
- **Phone numbers** and inbound/outbound calling, including **batch call** campaigns from a contact list
- **Call logs and transcripts** for every conversation
- **Post-call analysis**: summaries, extracted fields, and outcome tagging after each call
- **Agent analytics**: per-agent calls, minutes, average length, completion, sentiment and top topics, computed from your own call logs
- **Billing** by minutes used, with usage visibility per agent
- **Test calls** from the browser before an agent goes live

## Repository contents

| File | What it is |
| --- | --- |
| `app/index.html` | The platform itself: static build live at [yeasinahammed.com/voiceai](https://yeasinahammed.com/voiceai/) — Google sign-in, Firestore persistence, browser test calls (mic + TTS, Bangla/English) |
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

## Tech stack (live build)

- Static single-file web app (`app/index.html`): dashboard, agent builder (simple + flow), knowledge base, phone numbers, batch calls, call logs, post-call analysis, billing
- Google sign-in (Firebase Auth) and Firestore for per-user persistence
- Browser test calls with microphone input and text-to-speech replies in Bangla and English, driven from the saved agent prompt and knowledge base
- Telephony provider integration is the next milestone; real phone/batch calls are simulations until a provider is connected

## Status

Platform live at [yeasinahammed.com/voiceai](https://yeasinahammed.com/voiceai/) and clickable end to end. Product documentation complete. Next steps: connect a telephony provider for real calls, pilot with first businesses, and finalise a single unified cost model.

---

Built by **Yeasin Ahammed**, Product Manager, Dhaka.
[yeasinahammed.com](https://yeasinahammed.com) · [LinkedIn](https://www.linkedin.com/in/yeasin-ahammed)
