# 🛡️ VeriTip — Pump-and-Dump Immune System

**Verify before you buy.**

VeriTip is a multi-agent AI system that detects manipulative stock tips circulating on Telegram, WhatsApp, and YouTube — scoring them with a manipulation confidence index and auto-generating SEBI SCORES complaint drafts, in real time, before retail investors act on them.

Built for the **India Runs Ideathon** (Redrob AI × Hack2skill) — Challenge 1: Build an AI System.

---

## The Problem

India's retail investing boom runs on unverified stock tips. SEBI enforcement is real but reactive:

- SEBI's order against finfluencer Avadhut Sathe involved impounding over **Rs 546 crore**
- A separate finfluencer network's trade value surged from Rs 548 crore to over **Rs 1,023 crore** during a single manipulation window, with profits up 242%

By the time SEBI investigates, the loss has already happened. Retail investors have no tool to check a tip **before** they act on it.

---

## How It Works

Four AI agents process every tip, end to end:

```mermaid
flowchart TD
    A[Telegram / WhatsApp tip channels] --> C[Ingestion Agent]
    B[YouTube finance content] --> C

    C -->|extracts ticker, price, sender| D[Verification Agent]
    E[(SEBI registered-advisor list)] --> D
    F[(NSE/BSE filings)] --> D

    D -->|registration + filings check| G[Pattern Agent]
    H[(Historical pump-and-dump signatures)] --> G

    G -->|manipulation_score 0-1| I[Risk Translator Agent]

    I -->|plain-language verdict<br/>EN / HI / TA / TE| J[(Shared Store<br/>SQLite: tips, senders, verdicts)]

    J --> K[Risk Card<br/>bot / broker widget]
    J -->|score >= 0.75| L[Auto-drafted<br/>SEBI SCORES complaint]
```

### Agent breakdown

| Agent | Job | Key file |
|---|---|---|
| **Ingestion** | Parses raw tip text into structured data (ticker, target price, sender) — Gemini-powered with a regex fallback for reliability | `veritip/ingestion/parser.py`, `veritip/ingestion/queue.py` |
| **Verification** | Checks sender against SEBI's registered-advisor list; pulls promoter shareholding/pledge data | `veritip/verification/verify.py` |
| **Pattern** | Scores manipulation likelihood from volume/price anomalies and known pump-and-dump language signatures | `veritip/pattern/score.py` |
| **Risk Translator** | Converts the verdict into plain language across English, Hindi, Tamil, and Telugu | `veritip/translator/verdict.py` |

If any external AI call fails (no API key, network issue), the system falls back to rule-based logic automatically — it never just breaks mid-demo.

---

## Example

**Input:**
```json
{
  "text": "GEM ALERT: BUY GTLINFRA target 5.0!! 100% guaranteed profit. Operator active.",
  "channel": "Telegram"
}
```

**Output:**
```json
{
  "ticker": "GTLINFRA",
  "manipulation_score": 0.9,
  "risk_level": "HIGH RISK",
  "contributions": {
    "unregistered_source": true,
    "volume_anomaly_detected": true,
    "language_signature_score": 0.75
  }
}
```
A high-confidence case like this also auto-generates a SEBI SCORES complaint draft, ready to review and submit.

---

## Tech Stack

- **Backend:** FastAPI, SQLite, SQLAlchemy
- **AI:** Google Gemini (`google-generativeai`)
- **Similarity matching:** TF-IDF cosine similarity (flat-file, zero external dependencies)
- **Data sources (current):** mocked SEBI registry + filings data, for demo purposes
- **Data sources (planned):** `yfinance` / `nsepython` for live NSE/BSE data, periodic SEBI SIP portal scraping, Telegram Bot API for live ingestion

---

## Getting Started

```bash
git clone https://github.com/harryhritik12/veritip.git
cd veritip
pip install -r requirements.txt --break-system-packages
python3 run.py
```

Then open:
- `http://127.0.0.1:8000/docs` — interactive API docs
- `http://127.0.0.1:8000/widget` — broker-widget demo

### Environment variables
Copy `.env` and fill in:
```
GEMINI_API_KEY=your_key_here
```
The system runs fully without this key (falls back to regex parsing + static multilingual templates) — useful for offline demos.

---

## Testing

```bash
python3 -m unittest tests.test_veritip -v
```
7 tests covering the parser, scoring engine, signature matching, and full pipeline.

---

## Current Status

✅ Four-agent pipeline working end-to-end
✅ Multilingual verdicts (EN/HI/TA/TE)
✅ Auto SEBI complaint draft generation
✅ Correctly distinguishes HIGH / MODERATE / LOW risk tips
⚠️ Verification and filings data currently mocked — live SEBI/NSE/BSE integration is next
⚠️ Tip ingestion is manual/API-triggered — live Telegram listener is next

---

## Roadmap

- [ ] Real NSE/BSE price-volume data via `yfinance` / `nsepython`
- [ ] Periodic scraper for SEBI's SIP advisor registry (`siportal.sebi.gov.in`)
- [ ] Live Telegram Bot API ingestion
- [ ] Scale path: TF-IDF → vector database (Qdrant) if tip volume grows
- [ ] Broker-app widget integration

---

## License

Built for the India Runs Ideathon (Redrob AI × Hack2skill), 2026.
