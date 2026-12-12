# Outline - Voice AI Business Plan (Verbex-like, Bangladesh)

Section: Cover + verdict
Claim: API diye shuru korle per-minute khoroch Verbex er dam er upore pore; niche + setup fee + platform fee chara business darabe na.
Source: parent answer, cost model computed in model.py.

Section: 1. Ek nojore purota (executive summary)
Claim: Tin phase, 12 mase lean budget ~72 lakh BDT, prothom niche telephone survey/research.
Source: model.py phase budgets.

Section: 2. Bajar ar protijogi
Claim: Verbex 8-10 BDT/min beche nijer model diye; notun local player ra 5-7 BDT/min porjonto neme geche, tai dam diye lorai kora jabe na.
Source: verbex.ai/pricing, docs.verbex.ai billing, NexxVoice + Rebnal published rates (search, Dec 2026).

Section: 3. Product - tin phase e banano
Claim: MVP (API) -> SaaS (dashboard/billing/SIP) -> nijer Bangla model; prottek phase er alada kaj ar somoy.
Source: parent answer phases.

Section: 4. Per-minute khoroch - asol hisab
Claim: Stack A (chained API + Twilio BD) ~16.4 BDT/min, Stack A-Local (local SIP) ~8.1, Stack B (Realtime mini + local) ~7.4, Stack C (nijer model) ~3.5. Telephony ar TTS-i boro khoroch.
Source: Deepgram, ElevenLabs, OpenAI, Twilio BD published rates Nov-Dec 2026; FX 125 BDT/USD (Bangladesh Bank ref 124.69, 9 Dec 2026).

Section: 5. Dam kivabe rakhbo
Claim: Verbex er 8 takay minute becha jabe na; setup fee + monthly platform fee + 12 BDT/min blended, ba per-completed-survey pricing lagbe.
Source: cost model + Verbex rate card.

Section: 6. Scenario - 10k / 50k / 200k minute
Claim: Minute-only model e break-even ~1,54,000 min/mash; platform fee thakle ~77,000 min/mash. 200k minute ei prothom profit.
Source: model.py scenario table, fixed cost 6,00,000 BDT/month.

Section: 7. Team, mashik burn ar mot budget
Claim: Phase 2 lean team 5 jon, mashik burn ~6 lakh; 12 mase mot ~72 lakh lean, ~1.1 crore comfortable.
Source: Field Nation Dhaka postings (senior backend 1.6-2.1 lakh), EOR Bangladesh bands 2026; RJSC/trade licence breakdowns.

Section: 8. Prothom customer kivabe pabo (GTM)
Claim: Product er age 2-3 ta paid PoC; survey/research firm, MFI, clinic chain, e-commerce COD confirm - ei krom e.
Source: parent answer GTM advice.

Section: 9. Legal ar compliance
Claim: BTRC/SIP route, call recording consent, AI disclosure, data residency - PoC er agei thik korte hobe.
Source: parent answer; Twilio BD page notes no BD numbers.

Section: 10. Risk ar sabdhanota
Claim: Latency, Bangla accuracy, hallucination, dollar rate, ek client nirbhorota - prottektar biporite plan ache.
Source: parent answer difficulties.

Section: 11. 90 diner action plan ar decision gate
Claim: 30/60/90 dine porimap joggo gate; gate fail hole theme jete hobe, taka dhala jabe na.
Source: plan synthesis.

Section: Sources and assumptions
Claim: Sob dam Dec 2026 e check kora published rate; hisab bodlale shiddhanto bodlabe.
Source: URL list from searches (verbatim URLs only).
