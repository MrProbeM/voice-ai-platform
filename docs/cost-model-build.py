#!/usr/bin/env python3
"""Voice AI Cost Model — Verbex-style Bangla voice AI business, Bangladesh.
All calculated cells are formulas referencing the Assumptions sheet.
Rates verified 10 Dec 2026 (see Sources & Notes tab). Salary / local SIP /
infra figures are planning estimates, flagged as such in the workbook.
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

NAVY = "1F3864"; TEAL = "2E75B6"; LIGHT = "D9E2F3"; YELLOW = "FFF2CC"
RED = "C00000"; GREEN = "375623"
F_TITLE = Font(name="Liberation Sans", size=16, bold=True, color=NAVY)
F_H = Font(name="Liberation Sans", size=11, bold=True, color="FFFFFF")
F_SUB = Font(name="Liberation Sans", size=11, bold=True, color=NAVY)
F_BODY = Font(name="Liberation Sans", size=11)
F_SMALL = Font(name="Liberation Sans", size=9, italic=True, color="595959")
F_INPUT = Font(name="Liberation Sans", size=11, bold=True, color="0000CD")
F_LINK = Font(name="Liberation Sans", size=11, color="006100")
F_BAD = Font(name="Liberation Sans", size=11, bold=True, color=RED)
FILL_H = PatternFill("solid", fgColor=NAVY)
FILL_SUB = PatternFill("solid", fgColor=LIGHT)
FILL_IN = PatternFill("solid", fgColor=YELLOW)
THIN = Border(*[Side(style="thin", color="BFBFBF")] * 4)
BDT = '#,##0;(#,##0);-'
BDT2 = '#,##0.00;(#,##0.00);-'
USD4 = '"$"#,##0.0000'
PCT = '0.0%'
WRAP = Alignment(wrap_text=True, vertical="top")

wb = Workbook()
wb.properties.title = "Voice AI Cost Model — Bangla Voice AI Business (Bangladesh)"
A = "'Assumptions & Inputs'"

def head(ws, title, sub, widths):
    ws["A1"] = title; ws["A1"].font = F_TITLE
    ws["A2"] = sub; ws["A2"].font = F_SMALL
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

def hdr(ws, row, labels):
    for i, t in enumerate(labels, 1):
        c = ws.cell(row=row, column=i, value=t)
        c.font = F_H; c.fill = FILL_H; c.border = THIN
        c.alignment = Alignment(wrap_text=True, vertical="center")

def put(ws, cell, val, font=F_BODY, fmt=None, fill=None, wrap=False):
    c = ws[cell]; c.value = val; c.font = font
    if fmt: c.number_format = fmt
    if fill: c.fill = fill
    if wrap: c.alignment = WRAP
    c.border = THIN
    return c

# ---------------------------------------------------------------- Assumptions
ws = wb.active; ws.title = "Assumptions & Inputs"
head(ws, "Assumptions & Inputs — সব input ek jaygay",
     "Yellow cell = apni change korte parben. Baki sob sheet ekhan theke formula diye ney. Rates checked 10 Dec 2026 — Sources & Notes tab dekhun.",
     [46, 16, 14, 62])
hdr(ws, 4, ["Assumption", "Value", "Unit", "Note / Source"])
rows = [
    ("GENERAL", None, None, None),
    ("USD to BDT exchange rate (planning)", 124, "BDT/USD", "Bangladesh Bank reference rate 9 Dec 2026: 124.69. Model e round 124 use kora hoyeche."),
    ("Selling price — amader voice minute", 12, "BDT/min", "Planning assumption. Verbex charge kore 8–10 BDT/min, tai 12 mane premium / niche-vertical pricing — sadharon call-center e ei dam cholbe na."),
    ("One-time setup fee per new client", 25000, "BDT", "Planning estimate — integration + training fee hisebe dhorun."),
    ("Minutes per client per month", 3000, "min", "Planning estimate. Ekta chhoto call-center / survey client er jonno conservative."),
    ("Contingency on one-time MVP budget", 0.15, "%", "MVP Budget sheet e apply hoy."),
    ("API STACK — per minute rates (USD)", None, None, None),
    ("STT — Deepgram Nova-3 Multilingual, streaming", 0.0092, "USD/min", "Deepgram list price, Pay As You Go (multilingual streaming). Bangla-r jonno multilingual model-i lagbe."),
    ("LLM — GPT-4o mini, input", 0.15, "USD/1M tok", "OpenAI list price per 1M input tokens."),
    ("LLM — GPT-4o mini, output", 0.60, "USD/1M tok", "OpenAI list price per 1M output tokens."),
    ("LLM input tokens per call-minute", 1200, "tokens", "Estimate — system prompt + conversation context proti minute e model ke pathano hoy."),
    ("LLM output tokens per call-minute", 200, "tokens", "Estimate — agent er reply."),
    ("TTS — ElevenLabs Flash/Turbo", 0.04, "USD/1k char", "ElevenLabs API rate, Flash/Turbo models. Standard Multilingual model hole 0.08 — double."),
    ("TTS characters per call-minute (agent speech)", 450, "chars", "Estimate — agent mot somoyer pray ordhek kotha bole; full speech minute ~900 chars."),
    ("Telephony — Twilio, Bangladesh mobile", 0.056, "USD/min", "Twilio Elastic SIP Trunking termination, Bangladesh Mobile, Oct 2026 pricing page."),
    ("Infra allocation (server, storage, monitoring)", 0.005, "USD/min", "Planning estimate — cloud cost ke minute e vag kore dhora."),
    ("REALTIME STACK", None, None, None),
    ("OpenAI Realtime (mini, blended audio in+out)", 0.04, "USD/min", "gpt-realtime-mini: caching thik thakle published range $0.02–0.05/min. Flagship model hole $0.06–0.30/min."),
    ("SELF-HOSTED STACK", None, None, None),
    ("Self-hosted STT (Whisper, GPU amortised)", 0.002, "USD/min", "Planning estimate — nijer GPU server er cost minute e vag kore. Verify korte hobe pilot e."),
    ("Self-hosted TTS (open model, GPU amortised)", 0.003, "USD/min", "Planning estimate — verify korte hobe pilot e."),
    ("Local SIP / aggregator telephony (BD)", 0.012, "USD/min", "Planning estimate (~1.5 BDT/min) — local SIP provider er quote neya baki. NOT a published rate."),
    ("Self-hosted infra allocation", 0.004, "USD/min", "Planning estimate."),
    ("REFERENCE — boro model er dam (comparison)", None, None, None),
    ("LLM — GPT-4o, input", 2.50, "USD/1M tok", "Reference only. GPT-4o use korle LLM cost ~17x bere jay — tobuo total er chhoto ongsho."),
    ("LLM — GPT-4o, output", 10.00, "USD/1M tok", "Reference only."),
    ("VERBEX BENCHMARK (competitor)", None, None, None),
    ("Verbex Basic — 1,000 BDT / 100 min", 10, "BDT/min", "Verbex published pricing, parent research (Dec 2026)."),
    ("Verbex Advance — 2,000 BDT / 235 min", 8.5, "BDT/min", "Verbex published pricing."),
    ("Verbex Professional — 5,000 BDT / 628 min", 8, "BDT/min", "Verbex published pricing. Enterprise = custom."),
]
r = 5
cells = {}
for label, val, unit, note in rows:
    if val is None:
        put(ws, f"A{r}", label, font=F_SUB, fill=FILL_SUB)
        for col in "BCD": put(ws, f"{col}{r}", None, fill=FILL_SUB)
    else:
        put(ws, f"A{r}", label)
        put(ws, f"B{r}", val, font=F_INPUT, fmt=(PCT if unit == "%" else '#,##0.0000' if isinstance(val, float) and val < 1 else BDT), fill=FILL_IN)
        put(ws, f"C{r}", unit)
        put(ws, f"D{r}", note, wrap=True)
        cells[label] = f"$B${r}"
    r += 1
FX = cells["USD to BDT exchange rate (planning)"]
PRICE = cells["Selling price — amader voice minute"]
SETUP = cells["One-time setup fee per new client"]
MINPC = cells["Minutes per client per month"]
CONT = cells["Contingency on one-time MVP budget"]
STT = cells["STT — Deepgram Nova-3 Multilingual, streaming"]
LLMI = cells["LLM — GPT-4o mini, input"]; LLMO = cells["LLM — GPT-4o mini, output"]
TOKI = cells["LLM input tokens per call-minute"]; TOKO = cells["LLM output tokens per call-minute"]
TTS = cells["TTS — ElevenLabs Flash/Turbo"]; CHARS = cells["TTS characters per call-minute (agent speech)"]
TEL = cells["Telephony — Twilio, Bangladesh mobile"]; INFRA = cells["Infra allocation (server, storage, monitoring)"]
RT = cells["OpenAI Realtime (mini, blended audio in+out)"]
SSTT = cells["Self-hosted STT (Whisper, GPU amortised)"]; STTS = cells["Self-hosted TTS (open model, GPU amortised)"]
LSIP = cells["Local SIP / aggregator telephony (BD)"]; SINF = cells["Self-hosted infra allocation"]
VB = cells["Verbex Basic — 1,000 BDT / 100 min"]; VP = cells["Verbex Professional — 5,000 BDT / 628 min"]
LLM_USD = f"(({TOKI}*{LLMI}+{TOKO}*{LLMO})/1000000)"
ws.freeze_panes = "A5"

# ---------------------------------------------------------------- Calculator
ws = wb.create_sheet("Per-Minute Cost Calculator")
head(ws, "Per-Minute Cost Calculator — 1 minute call e khoroch koto?",
     "Sob formula Assumptions sheet theke ashe. Stack change korte chaile Assumptions er rate change korun.",
     [52, 16, 16, 58])
hdr(ws, 4, ["Cost component", "USD / min", "BDT / min", "Note"])
stacks = [
    ("STACK A — API pipeline (Deepgram STT + GPT-4o mini + ElevenLabs TTS + Twilio phone)", [
        ("Speech-to-text (Deepgram Nova-3 Multilingual)", f"={A}!{STT}", "Live streaming, per minute of audio"),
        ("LLM (GPT-4o mini, text)", f"={LLM_USD}", "Tokens thekei hisab — voice call e LLM asole khub sosta"),
        ("Text-to-speech (ElevenLabs Flash)", f"=({A}!{CHARS}/1000)*{A}!{TTS}", "Agent speech characters theke"),
        ("Telephony (Twilio → BD mobile)", f"={A}!{TEL}", "EI LINE TAI SOBCHEYE BORO — total er pray 63%"),
        ("Infra allocation", f"={A}!{INFRA}", "Cloud, recording storage, monitoring"),
    ]),
    ("STACK B — OpenAI Realtime (speech-to-speech, mini)", [
        ("Realtime model (audio in + out, blended)", f"={A}!{RT}", "STT+LLM+TTS ek model ei. Caching na cholle cost 2–5x barte pare"),
        ("Telephony (Twilio → BD mobile)", f"={A}!{TEL}", "Phone call hole telephony lagbei"),
        ("Infra allocation", f"={A}!{INFRA}", ""),
    ]),
    ("STACK C — Self-hosted (Whisper + GPT-4o mini + open TTS + local SIP)", [
        ("STT (self-hosted Whisper, GPU)", f"={A}!{SSTT}", "Estimate — GPU server kinle / vara nile"),
        ("LLM (GPT-4o mini, text)", f"={LLM_USD}", "Open LLM use korle aro komte pare"),
        ("TTS (self-hosted open model, GPU)", f"={A}!{STTS}", "Estimate — Bangla voice quality ekhane risk"),
        ("Telephony (local SIP, BD)", f"={A}!{LSIP}", "Estimate ~1.5 BDT/min — quote neya baki"),
        ("Infra allocation", f"={A}!{SINF}", ""),
    ]),
]
r = 5; totals = {}
for name, comps in stacks:
    put(ws, f"A{r}", name, font=F_SUB, fill=FILL_SUB)
    for col in "BCD": put(ws, f"{col}{r}", None, fill=FILL_SUB)
    r += 1; start = r
    for label, formula, note in comps:
        put(ws, f"A{r}", label)
        put(ws, f"B{r}", formula, font=F_LINK, fmt=USD4)
        put(ws, f"C{r}", f"=B{r}*{A}!{FX}", fmt=BDT2)
        put(ws, f"D{r}", note, wrap=True)
        r += 1
    put(ws, f"A{r}", "TOTAL COST PER MINUTE", font=Font(name="Liberation Sans", size=11, bold=True))
    put(ws, f"B{r}", f"=SUM(B{start}:B{r-1})", font=Font(name="Liberation Sans", size=11, bold=True), fmt=USD4)
    put(ws, f"C{r}", f"=SUM(C{start}:C{r-1})", font=Font(name="Liberation Sans", size=11, bold=True), fmt=BDT2)
    put(ws, f"D{r}", "Ek minute phone call er full variable cost", wrap=True)
    totals[name] = (f"$B${r}", f"$C${r}")
    r += 2
CA_BDT = totals[[k for k in totals if k.startswith("STACK A")][0]][1]
CB_BDT = totals[[k for k in totals if k.startswith("STACK B")][0]][1]
CC_BDT = totals[[k for k in totals if k.startswith("STACK C")][0]][1]
CALC = "'Per-Minute Cost Calculator'"

r += 1
put(ws, f"A{r}", "MARGIN CHECK — Verbex er dam e bikri korle ki thake?", font=F_SUB, fill=FILL_SUB)
for col in "BCD": put(ws, f"{col}{r}", None, fill=FILL_SUB)
r += 1
hdr(ws, r, ["Scenario", "Cost (BDT/min)", "Margin (BDT/min)", "Reading"])
r += 1
checks = [
    ("Stack A cost vs Verbex Basic price (10 BDT/min)", f"={CALC}!{CA_BDT}", f"={A}!{VB}-B{r}", "Negative hole proti minute e LOSS — phone call e API stack Verbex er retail dam er cheye beshi pore"),
    ("Stack A cost vs Verbex Professional price (8 BDT/min)", f"={CALC}!{CA_BDT}", f"={A}!{VP}-B{r}", "Volume customer er dam e loss aro boro"),
    ("Stack A cost vs amader price (Assumptions e set kora)", f"={CALC}!{CA_BDT}", f"={A}!{PRICE}-B{r}", "Premium niche price eo margin khub patla — fixed cost uthbe na"),
    ("Stack C cost vs amader price (Assumptions e set kora)", f"={CALC}!{CC_BDT}", f"={A}!{PRICE}-B{r}", "Self-hosted holei asol margin ashe — kintu quality + GPU risk niye"),
    ("WEB-ONLY call (Stack A, telephony bad)", f"={CALC}!{CA_BDT}-{A}!{TEL}*{A}!{FX}", f"={A}!{PRICE}-B{r}", "Web widget call e PSTN khoroch nai — tai web-first hole hisab palte jay"),
]
for label, cost, margin, note in checks:
    put(ws, f"A{r}", label)
    put(ws, f"B{r}", cost, font=F_LINK, fmt=BDT2)
    put(ws, f"C{r}", margin, fmt=BDT2)
    put(ws, f"D{r}", note, wrap=True)
    r += 1
ws.freeze_panes = "A5"

# ---------------------------------------------------------------- MVP Budget
ws = wb.create_sheet("MVP Budget (One-time)")
head(ws, "MVP Budget — ek bar er khoroch (launch er age)",
     "Planning estimates, Dhaka market. Developer hire / agency onujayi ±40% hote pare. Contingency % Assumptions theke ashe.",
     [44, 20, 16, 56])
hdr(ws, 4, ["Item", "Category", "Cost (BDT)", "Note"])
mvp = [
    ("Product design & UX (dashboard + agent flow)", "Build", 80000, "Figma + prototype, 1 ta use case er jonno"),
    ("Frontend — dashboard, agent builder (basic), call logs", "Build", 180000, "Contract / freelance developer estimate"),
    ("Backend — voice pipeline (STT→LLM→TTS), API, billing meter", "Build", 250000, "Sobcheye critical ongsho — ekhanei latency juddho"),
    ("Telephony / SIP integration & testing", "Build", 70000, "Twilio diye shuru, pore local SIP"),
    ("QA, pilot testing, Bangla test calls", "Build", 40000, "Real user diye 200+ test call dorkar"),
    ("Domain, SSL, first cloud setup", "Setup", 15000, "Prothom bochorer hosting setup ongsho"),
    ("Trade licence, company registration, legal consult", "Legal", 60000, "RJSC + trade licence + lawyer — BTRC/telco bisoye poramorsho shoho"),
    ("Initial API credits top-up (Deepgram/OpenAI/ElevenLabs/Twilio)", "Working capital", 50000, "Pilot chalanor jonno"),
]
r = 5
for item, cat, cost, note in mvp:
    put(ws, f"A{r}", item); put(ws, f"B{r}", cat)
    put(ws, f"C{r}", cost, font=F_INPUT, fmt=BDT, fill=FILL_IN)
    put(ws, f"D{r}", note, wrap=True); r += 1
sub = r
put(ws, f"A{sub}", "Subtotal", font=F_SUB)
put(ws, f"C{sub}", f"=SUM(C5:C{r-1})", font=Font(name="Liberation Sans", size=11, bold=True), fmt=BDT)
r += 1
put(ws, f"A{r}", "Contingency", font=F_SUB)
put(ws, f"C{r}", f"=C{sub}*{A}!{CONT}", font=F_LINK, fmt=BDT)
put(ws, f"D{r}", "Assumptions sheet er % onujayi", wrap=True)
cont_row = r; r += 1
put(ws, f"A{r}", "TOTAL ONE-TIME MVP COST", font=Font(name="Liberation Sans", size=12, bold=True))
put(ws, f"C{r}", f"=C{sub}+C{cont_row}", font=Font(name="Liberation Sans", size=12, bold=True), fmt=BDT)
MVP_TOTAL = f"$C${r}"
MVP = "'MVP Budget (One-time)'"
ws.freeze_panes = "A5"

# ---------------------------------------------------------------- Monthly Opex
ws = wb.create_sheet("Monthly Opex - Year 1")
head(ws, "Monthly Opex — Year 1 (lean team)",
     "Planning estimates, Dhaka salary market — hire korar age nijer network e verify korun. Founder (Yeasin) er nijer salary ekhane 0 dhora hoyeche.",
     [44, 18, 18, 56])
hdr(ws, 4, ["Item", "Monthly (BDT)", "Annual (BDT)", "Note"])
opex = [
    ("Voice / backend engineer (1 jon, mid-level)", 100000, "Core hire — real-time audio, WebRTC/SIP bujhte hobe"),
    ("Frontend developer (part-time / contract)", 35000, "Dashboard + widget"),
    ("Sales & customer support (part-time)", 25000, "Founder-led sales er pasapasi"),
    ("Cloud servers & tools (hosting, monitoring, SaaS)", 12000, "Usage-based API cost ekhane na — oita per-minute cost e ache"),
    ("Marketing (content, LinkedIn, demo events)", 10000, "Paid ads na, organic + community"),
    ("Accounting, legal, admin", 8000, "Monthly retainer estimate"),
    ("Miscellaneous", 5000, "Chhoto khoroch"),
]
r = 5
for item, cost, note in opex:
    put(ws, f"A{r}", item)
    put(ws, f"B{r}", cost, font=F_INPUT, fmt=BDT, fill=FILL_IN)
    put(ws, f"C{r}", f"=B{r}*12", fmt=BDT)
    put(ws, f"D{r}", note, wrap=True); r += 1
put(ws, f"A{r}", "TOTAL FIXED OPEX", font=Font(name="Liberation Sans", size=12, bold=True))
put(ws, f"B{r}", f"=SUM(B5:B{r-1})", font=Font(name="Liberation Sans", size=12, bold=True), fmt=BDT)
put(ws, f"C{r}", f"=SUM(C5:C{r-1})", font=Font(name="Liberation Sans", size=12, bold=True), fmt=BDT)
OPEX_M = f"$B${r}"
OPEX = "'Monthly Opex - Year 1'"
ws.freeze_panes = "A5"

# ---------------------------------------------------------------- Projection
ws = wb.create_sheet("12-Month Projection")
head(ws, "12-Month Projection — Base case",
     "Clients column (yellow) apnar ramp assumption. Month 1–6 API stack (Stack A), Month 7 theke self-hosted (Stack C) — migration na hole margin ashe na, setai ei model er prodhan lesson.",
     [12, 10, 14, 14, 15, 15, 13, 15, 13, 15, 15, 14, 15, 15])
cols = ["Month", "#", "Clients", "New clients", "Total minutes", "Minute revenue (BDT)", "Setup revenue (BDT)", "Total revenue (BDT)", "Var cost /min (BDT)", "Variable cost (BDT)", "Gross profit (BDT)", "Fixed opex (BDT)", "Net (BDT)", "Cumulative (BDT)"]
hdr(ws, 4, cols)
clients = [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6, 7]
r = 5
for i, cl in enumerate(clients):
    m = i + 1
    put(ws, f"A{r}", f"Month {m}" + (" (build)" if m <= 2 else ""))
    put(ws, f"B{r}", m)
    put(ws, f"C{r}", cl, font=F_INPUT, fmt='#,##0', fill=FILL_IN)
    put(ws, f"D{r}", f"=MAX(0,C{r})" if i == 0 else f"=MAX(0,C{r}-C{r-1})", fmt='#,##0')
    put(ws, f"E{r}", f"=C{r}*{A}!{MINPC}", fmt='#,##0')
    put(ws, f"F{r}", f"=E{r}*{A}!{PRICE}", fmt=BDT)
    put(ws, f"G{r}", f"=D{r}*{A}!{SETUP}", fmt=BDT)
    put(ws, f"H{r}", f"=F{r}+G{r}", fmt=BDT)
    put(ws, f"I{r}", f"=IF(B{r}<=6,{CALC}!{CA_BDT},{CALC}!{CC_BDT})", font=F_LINK, fmt=BDT2)
    put(ws, f"J{r}", f"=E{r}*I{r}", fmt=BDT)
    put(ws, f"K{r}", f"=H{r}-J{r}", fmt=BDT)
    put(ws, f"L{r}", f"={OPEX}!{OPEX_M}", font=F_LINK, fmt=BDT)
    put(ws, f"M{r}", f"=K{r}-L{r}", fmt=BDT)
    put(ws, f"N{r}", f"=M{r}" if i == 0 else f"=N{r-1}+M{r}", fmt=BDT)
    r += 1
first, last = 5, r - 1
put(ws, f"A{r}", "YEAR 1 TOTAL", font=Font(name="Liberation Sans", size=11, bold=True))
for col in "EFGH":
    put(ws, f"{col}{r}", f"=SUM({col}{first}:{col}{last})", font=Font(name="Liberation Sans", size=11, bold=True), fmt=BDT)
for col in "JKL":
    put(ws, f"{col}{r}", f"=SUM({col}{first}:{col}{last})", font=Font(name="Liberation Sans", size=11, bold=True), fmt=BDT)
put(ws, f"M{r}", f"=SUM(M{first}:M{last})", font=Font(name="Liberation Sans", size=11, bold=True), fmt=BDT)
put(ws, f"N{r}", f"=N{last}", font=Font(name="Liberation Sans", size=11, bold=True), fmt=BDT)
PROJ = "'12-Month Projection'"
P_TOTREV = f"$H${r}"; P_TOTNET = f"$M${r}"; P_TOTMIN = f"$E${r}"
PROJ_TOT_ROW = r
r += 2
put(ws, f"A{r}", "Note: Break-even (monthly) tokhon-i ashe jokhon self-hosted cost e enough minutes chole. Stack A diye Verbex er dam e bikri korle proti minute ei loss — tai Month 7 migration ei plan er shartto.", wrap=True)
ws.merge_cells(start_row=r, start_column=1, end_row=r + 1, end_column=8)
ws.freeze_panes = "A5"

# ---------------------------------------------------------------- Summary
ws = wb.create_sheet("Summary & Verdict", 0)
head(ws, "Voice AI Business — Summary & Verdict",
     "Verbex-style Bangla voice AI platform, Bangladesh. Sob number formula diye baki sheet theke ashe — input change korlei update hobe.",
     [52, 22, 66])
r = 4
put(ws, f"A{r}", "VERDICT — agei boli", font=F_SUB, fill=FILL_SUB)
for col in "BC": put(ws, f"{col}{r}", None, fill=FILL_SUB)
r += 1
verdict = ("Business ta hobe, kintu Verbex er copy kore na. Phone call e API stack diye proti minute er khoroch "
           "Verbex er bikri dam er cheye BESHI pore — karon Twilio telephony ekai pray 7 BDT/min. Tai plan ta holo: "
           "(1) web call diye shuru (telephony khoroch nai bollei chole), (2) 1 ta niche vertical e paying pilot, "
           "(3) volume barlei self-hosted Bangla stack e migration — margin sekhanei. Hisab chara dam thik korle proti minute e taka haraben.")
c = put(ws, f"A{r}", verdict, wrap=True); ws.merge_cells(start_row=r, start_column=1, end_row=r + 2, end_column=3)
r += 4
hdr(ws, r, ["Key number", "Value", "Mane ki"])
r += 1
kn = [
    ("Cost per minute — Stack A (API + phone)", f"={CALC}!{CA_BDT}", BDT2, "Deepgram + GPT-4o mini + ElevenLabs + Twilio. LLM sosta, telephony-i boro khoroch."),
    ("Cost per minute — Stack B (OpenAI Realtime + phone)", f"={CALC}!{CB_BDT}", BDT2, "Latency bhalo, kintu caching na cholle aro barbe."),
    ("Cost per minute — Stack C (self-hosted + local SIP)", f"={CALC}!{CC_BDT}", BDT2, "Estimate-based. Asol margin ekhane, kintu GPU + Bangla quality risk."),
    ("Verbex er bikri dam (benchmark)", None, None, "8–10 BDT/min (Basic 10, Advance 8.5, Professional 8). Oder nijer model bole oder cost kom."),
    ("Amader dhora dam (Assumptions e change kora jay)", f"={A}!{PRICE}", BDT2, "12 BDT/min = premium/niche pricing assumption."),
    ("Margin per minute — Stack A, amader dam e", f"={A}!{PRICE}-{CALC}!{CA_BDT}", BDT2, "Patla. Fixed cost uthano jabe na ei margin e."),
    ("Margin per minute — Stack C, amader dam e", f"={A}!{PRICE}-{CALC}!{CC_BDT}", BDT2, "Ei margin diyei break-even sombhob."),
    ("One-time MVP cost (total)", f"={MVP}!{MVP_TOTAL}", BDT, "MVP Budget sheet — contingency shoho."),
    ("Monthly fixed opex (Year 1, lean team)", f"={OPEX}!{OPEX_M}", BDT, "Founder er salary 0 dhora. API usage cost ekhane na."),
    ("Year 1 — total minutes sold (base case)", f"={PROJ}!{P_TOTMIN}", '#,##0', "12-Month Projection er clients ramp onujayi."),
    ("Year 1 — total revenue (base case)", f"={PROJ}!{P_TOTREV}", BDT, "Minute revenue + setup fees."),
    ("Year 1 — net result (base case)", f"={PROJ}!{P_TOTNET}", BDT, "Negative = Year 1 holo investment year. Asha korben na prothom bochorei profit."),
    ("Year 1 funding need (MVP + monthly losses)", f"={MVP}!{MVP_TOTAL}-SUMIF({PROJ}!$M$5:$M$16,\"<0\",{PROJ}!$M$5:$M$16)", BDT, "Pocket theke / investor theke ontoto ei poriman taka ready rakhte hobe."),
    ("Monthly break-even minutes (Stack C cost e)", f"=IFERROR({OPEX}!{OPEX_M}/({A}!{PRICE}-{CALC}!{CC_BDT}),0)", '#,##0', "Fixed opex tolar jonno proti mashe eto minute bikri lagbe."),
    ("Break-even clients (minutes/client onujayi)", f"=IFERROR(ROUNDUP(({OPEX}!{OPEX_M}/({A}!{PRICE}-{CALC}!{CC_BDT}))/{A}!{MINPC},0),0)", '#,##0', "Base case e Month 12 nagad ei jaygay pouchano jay."),
]
for label, formula, fmt, note in kn:
    put(ws, f"A{r}", label)
    if formula: put(ws, f"B{r}", formula, font=F_LINK, fmt=fmt)
    else: put(ws, f"B{r}", "8–10 BDT/min")
    put(ws, f"C{r}", note, wrap=True); r += 1
r += 1
put(ws, f"A{r}", "RECOMMENDATION — porer 3 ta step", font=F_SUB, fill=FILL_SUB)
for col in "BC": put(ws, f"{col}{r}", None, fill=FILL_SUB)
r += 1
for txt in [
    "1) Age dam er hisab milan: local SIP provider er asol per-minute quote + web-call diye pilot — telephony cost na komle phone product banaben na.",
    "2) 1 ta niche dhore paying PoC: jemon microfinance survey, hospital appointment, ba e-commerce order confirmation. Generic 'sobar jonno voice AI' na.",
    "3) Pilot er 200+ real Bangla call diye STT accuracy + latency mapun. Data bhalo holei Month 7 nagad self-hosted migration er siddhanto nin.",
]:
    c = put(ws, f"A{r}", txt, wrap=True); ws.merge_cells(start_row=r, start_column=1, end_row=r + 1, end_column=3); r += 2
put(ws, f"A{r}", "Sabolil sotorkota: salary, local SIP ar self-hosted GPU cost gula planning estimate — published rate na. Sources & Notes tab e konta verified ar konta estimate, alada kore deya ache.", font=F_SMALL, wrap=True)
ws.merge_cells(start_row=r, start_column=1, end_row=r + 1, end_column=3)
ws.freeze_panes = "A4"

# ---------------------------------------------------------------- Risks
ws = wb.create_sheet("Risks & Next Steps")
head(ws, "Risks & Next Steps — concern er list",
     "Business shuru korar age ei gula niye clear thakte hobe.", [34, 12, 44, 44])
hdr(ws, 4, ["Risk / Concern", "Impact", "Ki hote pare", "Mitigation / Next step"])
risks = [
    ("Bangla STT accuracy (dialect, Banglish, naam, taka-r amount)", "High", "Bhule transcript → bhul action, client er trust sesh", "Pilot e nijer vertical er 200+ real call diye WER mapun; number/naam er jonno confirmation step rakhen ('apni ki 500 taka bollen?')"),
    ("Latency & interruption (barge-in)", "High", "800ms+ delay hole robotic lage, user call kete dey", "Streaming sob layer e; VAD tuning; Realtime ba colocated server test korun pilot ei"),
    ("Telephony — BD number, BTRC, local telco", "High", "Local number na pele / niyom na manle phone product-i atke jabe", "Age local SIP aggregator er quote + compliance jachai; Twilio diye demo, production e local route"),
    ("Per-minute cost > bikri dam", "High", "Beshi bikri holei beshi loss", "Dam thik korar age ei model er Stack A/C hisab milan; web-call product age, phone pore"),
    ("Hallucination — agent baniye kotha bola", "High", "Bhule dam/policy bolle client er legal/financial khoti", "Knowledge base er baire uttor na; 'janina, manush er kache transfer kori' fallback badhyotamulok"),
    ("Call recording consent & data privacy", "Medium", "Recording er consent na nile aini jhamela; customer data leak hole business sesh", "Call er shurute AI + recording ghoshona; data kothay thakbe seta client contract e likhito"),
    ("API dam / dollar rate bere jawa", "Medium", "Sob boro cost USD te, aay BDT te — margin kheye fele", "Client contract e quarterly price review clause; FX buffer dam er modhye rakhen"),
    ("Verbex already established (333, iFarmer case study)", "Medium", "Generic bajare oder sathe dam e parben na", "Niche vertical + somporko diye dhuken; oder durbol jayga (chhoto client, custom integration) target korun"),
    ("Team — voice/real-time engineer paoa", "Medium", "Ei skill BD te kom; hire deri hole sob deri", "Prothom hire tai sobcheye critical — agei network e khujun, contract-to-hire try korun"),
    ("Client payment collection (BD B2B)", "Medium", "Invoice diye taka aste 30–90 din deri hoy", "Prepaid minute package model (Verbex er motoi) — postpaid na"),
]
r = 5
for a, b, c_, d in risks:
    put(ws, f"A{r}", a, wrap=True); put(ws, f"B{r}", b, font=F_BAD if b == "High" else F_BODY)
    put(ws, f"C{r}", c_, wrap=True); put(ws, f"D{r}", d, wrap=True); r += 1
r += 1
put(ws, f"A{r}", "30–60–90 DINER PLAN", font=F_SUB, fill=FILL_SUB)
for col in "BCD": put(ws, f"{col}{r}", None, fill=FILL_SUB)
r += 1
for txt in [
    "Din 1–30: Niche select, local SIP quote, 2–3 potential client er sathe kotha, web-call demo (API stack).",
    "Din 31–60: 1 ta paying pilot, 200+ real call, accuracy/latency/cost er asol data ei model e boshan.",
    "Din 61–90: Pilot data diye siddhanto — dam barano, web-only thaka, naki self-hosted migration e invest. Data na mille scale na.",
]:
    c = put(ws, f"A{r}", txt, wrap=True); ws.merge_cells(start_row=r, start_column=1, end_row=r + 1, end_column=4); r += 2
ws.freeze_panes = "A5"

# ---------------------------------------------------------------- Sources
ws = wb.create_sheet("Sources & Notes")
head(ws, "Sources & Notes — konta verified, konta estimate",
     "Rates checked 10 Dec 2026. Price jekono somoy change hote pare — contract er age provider er page e abar check korun.",
     [30, 44, 58, 18])
hdr(ws, 4, ["Item", "What was used", "Source URL", "Status"])
src = [
    ("Deepgram STT pricing", "Nova-3 Multilingual streaming $0.0092/min (PAYG list); monolingual $0.0077/min", "https://www.cartesia.ai/learn/deepgram-pricing", "Verified (secondary summary of Deepgram pricing page, Nov 2026)"),
    ("OpenAI GPT-4o mini / GPT-4o", "GPT-4o mini $0.15 in / $0.60 out per 1M tokens; GPT-4o $2.50 / $10.00", "https://openrouter.ai/compare/openai/gpt-4o-mini/openai/gpt-6-luna", "Verified"),
    ("ElevenLabs TTS pricing", "Flash/Turbo $0.04 per 1,000 chars; standard models $0.08 per 1,000 chars", "https://dasha.ai/blog/elevenlabs-api-pricing", "Verified"),
    ("Twilio telephony — Bangladesh", "Elastic SIP Trunking termination to Bangladesh Mobile $0.0560/min", "https://www.twilio.com/en-us/sip-trunking/pricing/bd", "Verified (Twilio official pricing page)"),
    ("OpenAI Realtime API", "gpt-realtime-mini blended ~$0.02–0.05/min with caching; flagship $0.06–0.30/min", "https://www.forasoft.com/blog/article/openai-realtime-api-pricing", "Verified (analysis of OpenAI pricing page, Nov 2026)"),
    ("USD/BDT rate", "Bangladesh Bank reference rate 9 Dec 2026: 124.69 BDT/USD; model uses 124", "https://www.bb.org.bd/en/index.php/econdata/rfrexrate", "Verified (Bangladesh Bank)"),
    ("Verbex pricing & product", "Basic 1,000 BDT/100 min, Advance 2,000/235, Professional 5,000/628; agent types, flow builder, SIP/PBX", "https://verbex.ai/", "From parent research of verbex.ai + docs.verbex.ai (Dec 2026)"),
    ("BD salaries (opex + MVP dev costs)", "Engineer/frontend/support salary & dev contract figures", "—", "PLANNING ESTIMATE — not sourced. Hire er age verify korun."),
    ("Local SIP rate (~1.5 BDT/min)", "Stack C telephony", "—", "PLANNING ESTIMATE — local provider er quote neya baki."),
    ("Self-hosted GPU cost (STT/TTS/infra)", "Stack C components", "—", "PLANNING ESTIMATE — pilot e mapte hobe."),
    ("Tokens/chars per call-minute", "LLM 1,200 in / 200 out tokens; TTS 450 chars per minute", "—", "WORKING ESTIMATE — real call pattern onujayi palte jabe."),
]
r = 5
for a, b, c_, d in src:
    put(ws, f"A{r}", a, wrap=True); put(ws, f"B{r}", b, wrap=True)
    put(ws, f"C{r}", c_, wrap=True); put(ws, f"D{r}", d, wrap=True); r += 1
ws.freeze_panes = "A5"

for s in wb.worksheets:
    s.sheet_properties.pageSetUpPr.fitToPage = True
    s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0
    s.page_setup.orientation = "landscape" if s.title == "12-Month Projection" else "portrait"
    s.print_title_rows = "1:4"

out = "/home/hatch/workspace/your_files/voice-ai-cost-model/voice-ai-cost-model.xlsx"
wb.save(out)
print("saved", out)
print("calc totals:", CA_BDT, CB_BDT, CC_BDT, "| mvp total:", MVP_TOTAL, "| opex:", OPEX_M)
