# Outline - Voice AI Platform PRD (Verbex-parity, Bangladesh)

Section: Cover + document control
Claim: Eita development-ready PRD; Verbex er kono documented feature jeno miss na jay, setai lakshya.
Source: verbatim request; docs.verbex.ai llms.txt index (470 lines, ~117 pages).

Section: 1. Product summary
Claim: Bangla-first Voice AI platform; niche-first (survey), Verbex-parity roadmap.
Source: parent conversation, business plan model.json (12 BDT blended, phases).

Section: 2-3. Users, roles, use cases
Claim: Verbex site er 5 channel use case + sob vertical cover korte hobe.
Source: verbex.ai homepage use cases 01-05, FAQ industries.

Section: 4. Scope and release plan
Claim: MVP -> V1 (Verbex parity core) -> V2 (own Bangla model, WAF/KMS advanced).
Source: business plan phases 0-3.

Section: 5. Architecture and voice pipeline
Claim: Chained (STT-LLM-TTS) + realtime dutoi; latency budget-i asol juddho.
Source: Flow Builder doc sections 1, 8; Configure doc realtime models.

Section: 6. Functional requirements (FR-A to FR-T)
Claim: Prottek Verbex module er ID-jukto requirement + acceptance criteria.
Source: docs pages - simple agent, flow builder (9 nodes, edges, operators, variables,
fine-tuning, KB, test agent, validation), configure, advanced settings (defaults),
post-call analysis (4 field types), tools (email/transfer/calendar/custom/Make/Zapier),
KB (limits 100MB/300 pages, chunking, embedding), deploy (Twilio Elastic SIP, BD numbers),
outbound + batch call (CSV E.164), call logs, webhooks (4 events, PUSH/PULL, signing,
72h rotation), billing packages (1000/2000/5000 BDT), workspace, usage, invoice,
RBAC (permission catalog), WAF, KMS, API keys, API v3 (catalog-id agents), dynamic data.

Section: 7-9. Data model, NFR, compliance
Claim: Latency, WER, concurrency target na thakle PRD incomplete.
Source: Flow Builder limits (20k global prompt, timeouts), site WER claims from parent summary.

Section: 10-13. Analytics, edge cases, QA, risks, open decisions
Claim: Gate-based development; open decision gula age thekei flag kora.
Source: business plan gates.

Appendix A: Verbex coverage checklist - prottek docs page -> PRD section mapping.
Appendix B: Glossary. Appendix C: Sources (verbatim URLs from llms.txt).
