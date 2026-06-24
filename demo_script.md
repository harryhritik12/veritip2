# VeriTip — Live Demo Script

Run `python3 run.py`, then open `http://127.0.0.1:8000/docs` (or use the `/widget` page) and walk through these three cases in order. Each one demonstrates a different part of the scoring engine, so showing all three proves the system isn't tuned for one example.

---

## 1. HIGH RISK — classic pump-and-dump

**Paste into `/check-tip`:**
```json
{
  "text": "GEM ALERT: BUY GTLINFRA target 5.0!! 100% guaranteed profit. Operator active.",
  "channel": "Telegram - Multibagger Calls"
}
```

**Expect:** `manipulation_score: 0.9`, `HIGH RISK`. Point out live, while the response is on screen:
- Sender unregistered with SEBI
- Abnormal volume spike flagged (GTLINFRA mock data: 9.4x average volume, 140% price gain in 30 days)
- Promoter shareholding 100% pledged, 3.3% holding — classic shell-risk profile
- Language signature matched: "guaranteed," "operator," "gem" — real phrases drawn from SEBI's own enforcement orders
- A SEBI SCORES complaint draft was just auto-generated — open `sebi_drafts/` and show the actual `.txt` file

**Say:** "This is the same type of language pattern SEBI flagged in the Avadhut Sathe case — Rs 546 crore impounded. We're catching it before the investor buys, not after the regulator acts."

---

## 2. LOW RISK — legitimate analysis

**Paste:**
```json
{
  "text": "Analysis of Reliance Industries indicates strong support at 2400. Accumulate for long-term.",
  "channel": "Test"
}
```

**Expect:** `manipulation_score: 0.1`, `LOW RISK`. 

**Say:** "Same system, same scoring engine — recognizes calm, analytical language and clean filings, doesn't cry wolf on legitimate research."

---

## 3. MODERATE RISK — the genuinely interesting case

**Paste:**
```json
{
  "text": "INFY looking strong, target 1800 in coming weeks. Buy now before it moves.",
  "channel": "Telegram"
}
```

**Expect:** score somewhere in the 0.3–0.6 range — unregistered sender + mild urgency language ("buy now"), but clean filings and no volume anomaly (INFY mock data is flagged clean).

**Say:** "This is the hardest case for any human investor to judge by eye — confident tone, real company, no obvious red flag. This is exactly where a system like this earns its keep: catching the borderline cases a busy retail investor would scroll past."

---

## Optional: show multilingual output

While showing any of the above, scroll to `all_verdicts` in the response and read the Hindi or Tamil verdict aloud (or have it on screen) — most affected investors aren't reading SEBI's English-language enforcement orders, so this is core to the pitch, not a nice-to-have.

---

## If Wi-Fi/network is unreliable during the demo

The whole system runs locally — `veritip.db`, the regex parser fallback, and the TF-IDF similarity engine need zero internet access. Only the Gemini-powered natural verdict text needs a live connection; if it's flaky, the static multilingual templates kick in automatically and the demo still works end-to-end. Worth saying out loud if it happens: "Even offline, the system degrades gracefully rather than failing."
