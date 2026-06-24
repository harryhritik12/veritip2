# VeriTip — Pitch Deck Content
*Drop this content into the mandatory Hack2skill template slide-by-slide. Each section below = one slide.*

---

## Slide 1 — Title

**VeriTip**
*Verify before you buy.*

An AI immune system against pump-and-dump stock manipulation, protecting India's retail investors in real time.

Challenge 1: Build an AI System

---

## Slide 2 — Which Challenge

**Challenge 1 — Build an AI System**

VeriTip is a multi-agent AI system: autonomous agents ingest, verify, score, and translate stock tip risk in real time — exactly the kind of technical AI-native architecture this challenge calls for.

---

## Slide 3 — The Problem

India's retail investing boom runs on unverified tips from Telegram, WhatsApp, and YouTube finfluencers. SEBI enforcement is real but happens *after* the damage:

- SEBI's order against finfluencer Avadhut Sathe involved impounding over **Rs 546 crore**
- A separate finfluencer network's trade value surged from Rs 548 crore to over **Rs 1,023 crore** during a single manipulation window, with profits up 242%
- Retail investors have **no tool to check a tip before they act on it** — by the time SEBI investigates, the loss has already happened

The gap: enforcement is reactive. Retail investors need a *real-time* defense.

---

## Slide 4 — The Solution

**VeriTip: four AI agents working together on every incoming tip**

1. **Ingestion Agent** — monitors Telegram, YouTube, and other public channels; extracts structured claims (ticker, target price, sender) from raw tip text using Gemini, with a regex fallback for reliability
2. **Verification Agent** — checks the sender against SEBI's registered-advisor list and the stock's real corporate filings (promoter holding, share pledging)
3. **Pattern Agent** — scores manipulation likelihood: trading volume/price anomalies, and language matched against real SEBI enforcement case patterns
4. **Risk Translator Agent** — converts the technical verdict into a plain-language warning, in English, Hindi, Tamil, and Telugu

High-confidence cases (≥75% manipulation score) **auto-draft a SEBI SCORES complaint**, ready for the investor to review and submit — turning every flagged tip into a contribution to a crowdsourced early-warning map.

---

## Slide 5 — How It Works (Architecture)

*[Insert architecture diagram here — the one already built: sources → Ingestion → Verification → Pattern → Risk Translator → shared store → risk card / SEBI report]*

Each tip flows through all four agents in under a few seconds. The system is designed to degrade gracefully — if an external AI call fails, it falls back to rule-based logic rather than failing the user.

---

## Slide 6 — User Journey

1. A retail investor receives a tip on WhatsApp: *"GTLINFRA target 5, 100% guaranteed, buy now!"*
2. They paste it into VeriTip (standalone app, or embedded widget inside their broker app — Zerodha/Groww/Upstox style)
3. Within seconds, they get a **Risk Card**:
   - Manipulation score: 90% — HIGH RISK
   - Sender is NOT SEBI-registered
   - Stock shows a 9.4x volume spike and 140% price gain in 30 days
   - Promoter holding is critically low, shares heavily pledged
   - Tip language matches known pump-and-dump patterns
4. The investor decides **not to buy** — and optionally submits the pre-drafted SEBI complaint with one click
5. Over time, every flagged tip strengthens the system's pattern recognition for the next investor

---

## Slide 7 — Why This Is Different

- Not another "AI helps you trade better" tool — this **defends** investors instead of chasing returns
- Grounded in real SEBI enforcement cases, not hypothetical fraud patterns
- Multilingual by design — most affected investors don't read SEBI's English-language orders
- Designed for broker-app integration, meeting investors where the tip actually lands, not as a separate destination they have to remember to visit

---

## Slide 8 — Current Status

This isn't just a concept — a working prototype already exists:
- FastAPI backend with a full four-agent pipeline
- SQLite store with live tip/verdict/sender data
- Tested end-to-end: correctly distinguishes HIGH, MODERATE, and LOW risk tips
- Auto-generates submission-ready SEBI complaint drafts
- 7/7 automated tests passing

*(Optional: include a screenshot of the `/check-tip` API response or the widget UI here if available.)*

---

## Slide 9 — What's Next

- Live data integration: `yfinance`/`nsepython` for real NSE/BSE price-volume data, periodic scraping of SEBI's SIP advisor registry
- Telegram Bot API integration for direct, real-time tip ingestion (no copy-paste needed)
- Scale path: TF-IDF similarity → vector database (Qdrant) if tip volume grows beyond flat-file matching
- Partnership conversations with discount brokers for in-app widget integration

---

## Slide 10 — Closing

**VeriTip doesn't predict the market. It protects the investor.**

Every retail investor deserves to know who's really talking to them before they risk their savings.
