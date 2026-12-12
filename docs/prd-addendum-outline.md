# Outline — PRD Addendum v1.1

Section: প্রচ্ছদ ও পটভূমি
Claim: v1.0-এর ৪৩ পৃষ্ঠার স্বচ্ছতা নোটে বলা ৫টি অপঠিত page-এর মধ্যে ৪টি 10 Dec 2026-এ পড়া হয়েছে; change-password এখনো title-only, তবে FR-A-007 থাকায় ঝুঁকি কম — সৎভাবে বলা হয়েছে।
Source: verbatim request background.

Section: FR-P-014 – FR-P-018 (API v3)
Claim: API শুরু থেকেই v3-only; envelope, DELETE, llm update trap, flow agent কাঠামো ও null handling নির্দিষ্ট; v2-এর ৩টি operation-এর সমতুল্য আমাদের বানাতে হবে, version history ছিল আসল gap।
Source: verbatim request section 1 (migrate-from-v2).

Section: FR-L-004 – FR-L-006 (Web Call API)
Claim: create-web-call-এর request, error (422/429/500) ও response enum (status, finish reason) হুবহু নির্দিষ্ট।
Source: verbatim request section 2 (create-web-call).

Section: FR-E-014 – FR-E-016 (Knowledge Base API)
Claim: list API-তে cursor pagination; vector backend বেছে নিতে হবে; embedding default ধরে নেওয়া যাবে না; tenancy-তে 404, FR-T-006-এর সঙ্গে মিল নিশ্চিত।
Source: verbatim request section 3 (list-knowledge-bases).

Section: FR-D-097 – FR-D-101 (Flow Builder tail)
Claim: test call 15 min expiry, ৫ ধরনের non-blocking warning, পুরনো schema import reject, hold acknowledgment LLM context-এ যাবে না, mute নিয়ম; PIA TTS English ও Google bn-IN নিশ্চিতকরণ, global node আগেই ছিল।
Source: verbatim request section 4 (Flow Builder sections 12-16).

Section: Appendix A update
Claim: ৫টি page-এর status ও FR mapping ছক; PRD v1.0 + এই Addendum = v1.1; ৪৩ পৃষ্ঠার নোটের বদলে এই Addendum-এর নোটই এখন ঠিক।
Source: verbatim request closing.
