from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()

HTML_WIDGET_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>D-Street Terminal + Veritip</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-color: #0d0f14;
            --card-bg: rgba(22, 26, 37, 0.7);
            --border-color: rgba(255, 255, 255, 0.08);
            --primary: #3b82f6;
            --primary-glow: rgba(59, 130, 246, 0.35);
            --success: #10b981;
            --warning: #f59e0b;
            --danger: #ef4444;
            --text-main: #f3f4f6;
            --text-muted: #9ca3af;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Outfit', sans-serif;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-main);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
            background-image: 
                radial-gradient(at 0% 0%, rgba(29, 78, 216, 0.15) 0, transparent 50%),
                radial-gradient(at 100% 100%, rgba(16, 185, 129, 0.1) 0, transparent 50%);
        }

        .terminal-container {
            width: 1000px;
            max-width: 100%;
            background: var(--card-bg);
            border: 1px solid var(--border-color);
            border-radius: 16px;
            backdrop-filter: blur(12px);
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.5);
            overflow: hidden;
            display: grid;
            grid-template-columns: 1.2fr 1fr;
        }

        /* Order Terminal Left side */
        .order-pane {
            padding: 30px;
            border-right: 1px solid var(--border-color);
        }

        .header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 24px;
        }

        .brand {
            font-weight: 700;
            font-size: 20px;
            letter-spacing: 1px;
            background: linear-gradient(to right, #60a5fa, #34d399);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .badge-live {
            background: rgba(16, 185, 129, 0.15);
            color: var(--success);
            font-size: 11px;
            padding: 4px 8px;
            border-radius: 12px;
            border: 1px solid rgba(16, 185, 129, 0.3);
            text-transform: uppercase;
            font-weight: 600;
            letter-spacing: 0.5px;
        }

        .form-group {
            margin-bottom: 20px;
        }

        label {
            display: block;
            font-size: 12px;
            color: var(--text-muted);
            margin-bottom: 6px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        select, textarea, input {
            width: 100%;
            background: rgba(15, 23, 42, 0.6);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 12px;
            color: var(--text-main);
            font-size: 14px;
            outline: none;
            transition: all 0.3s;
        }

        select:focus, textarea:focus, input:focus {
            border-color: var(--primary);
            box-shadow: 0 0 0 3px var(--primary-glow);
        }

        .preset-feed {
            background: rgba(255, 255, 255, 0.02);
            border: 1px dashed var(--border-color);
            border-radius: 10px;
            padding: 15px;
            margin-bottom: 20px;
        }

        .preset-title {
            font-size: 13px;
            font-weight: 600;
            color: var(--text-muted);
            margin-bottom: 10px;
        }

        .feed-item {
            font-size: 12px;
            background: rgba(15, 23, 42, 0.4);
            padding: 8px 12px;
            border-radius: 6px;
            margin-bottom: 8px;
            cursor: pointer;
            border: 1px solid transparent;
            transition: all 0.2s;
        }

        .feed-item:hover {
            border-color: rgba(255, 255, 255, 0.15);
            background: rgba(15, 23, 42, 0.8);
        }

        .btn-check {
            width: 100%;
            background: linear-gradient(135deg, var(--primary), #2563eb);
            color: #fff;
            border: none;
            padding: 14px;
            font-size: 15px;
            font-weight: 600;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s;
            box-shadow: 0 4px 14px var(--primary-glow);
        }

        .btn-check:hover {
            transform: translateY(-1px);
            box-shadow: 0 6px 20px rgba(59, 130, 246, 0.5);
        }

        /* Veritip Widget Right side */
        .widget-pane {
            background: rgba(15, 23, 42, 0.4);
            padding: 30px;
            display: flex;
            flex-direction: column;
            justify-content: flex-start;
        }

        .widget-header {
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 24px;
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 15px;
        }

        .widget-logo {
            font-weight: 800;
            font-size: 18px;
            color: #fff;
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .widget-logo span {
            color: var(--warning);
        }

        /* Score Display Card */
        .score-card {
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 20px;
            text-align: center;
            margin-bottom: 20px;
            position: relative;
            overflow: hidden;
            display: none; /* Shown dynamically */
        }

        .score-val-container {
            margin: 15px 0;
            position: relative;
            display: inline-flex;
            justify-content: center;
            align-items: center;
        }

        .score-circle {
            width: 100px;
            height: 100px;
            border-radius: 50%;
            border: 6px solid rgba(255,255,255,0.05);
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 24px;
            font-weight: 700;
            transition: all 0.5s;
        }

        .risk-text {
            font-size: 14px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-top: 8px;
        }

        /* Lang switcher */
        .lang-tabs {
            display: flex;
            gap: 5px;
            background: rgba(0,0,0,0.2);
            padding: 4px;
            border-radius: 8px;
            margin-bottom: 15px;
        }

        .lang-tab {
            flex: 1;
            text-align: center;
            padding: 6px 0;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            border-radius: 6px;
            color: var(--text-muted);
            transition: all 0.2s;
        }

        .lang-tab.active {
            background: rgba(255,255,255,0.08);
            color: #fff;
            border: 1px solid rgba(255,255,255,0.05);
        }

        .verdict-box {
            font-size: 13.5px;
            line-height: 1.6;
            background: rgba(255, 255, 255, 0.01);
            border: 1px solid var(--border-color);
            padding: 16px;
            border-radius: 8px;
            margin-bottom: 20px;
            min-height: 100px;
            display: none;
        }

        /* Checkbox lists */
        .factor-list {
            margin-bottom: 20px;
            font-size: 13px;
        }

        .factor-item {
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 8px;
            color: var(--text-muted);
        }

        .factor-item.active {
            color: var(--text-main);
        }

        .factor-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: var(--text-muted);
        }

        .btn-scores-draft {
            width: 100%;
            background: rgba(239, 68, 68, 0.1);
            color: var(--danger);
            border: 1px solid rgba(239, 68, 68, 0.3);
            padding: 12px;
            font-size: 13px;
            font-weight: 600;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.2s;
            display: none;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }

        .btn-scores-draft:hover {
            background: rgba(239, 68, 68, 0.2);
        }

        .placeholder-widget {
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            height: 100%;
            color: var(--text-muted);
            text-align: center;
            padding: 40px 0;
        }

        .placeholder-icon {
            font-size: 40px;
            margin-bottom: 12px;
            opacity: 0.5;
        }

        /* Animation */
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.03); }
            100% { transform: scale(1); }
        }

        .pulse-active {
            animation: pulse 2s infinite ease-in-out;
        }
    </style>
</head>
<body>

<div class="terminal-container">
    <!-- Left Panel: Trading Screen -->
    <div class="order-pane">
        <div class="header">
            <div class="brand">D-STREET TERMINAL</div>
            <div class="badge-live">Live Feed</div>
        </div>

        <div class="preset-feed">
            <div class="preset-title">Select a Stock Tip Stream to Simulate:</div>
            <div class="feed-item" onclick="loadTip(0)">
                <strong>Premium Wealth Alerts:</strong> BUY TATASTEEL target 180 in 2 days!! Volume spike...
            </div>
            <div class="feed-item" onclick="loadTip(1)">
                <strong>Option Masters:</strong> Buy INFY at 1420. Target 1550 by next week. SEBI INA120004561.
            </div>
            <div class="feed-item" onclick="loadTip(2)">
                <strong>Penny Stock Jackpot:</strong> Buy GTLINFRA target 5.0. 200% returns guaranteed...
            </div>
            <div class="feed-item" onclick="loadTip(3)">
                <strong>D-Street Leak:</strong> URGENT: ZOMATO bulk deal tomorrow. Upper circuits daily...
            </div>
        </div>

        <div class="form-group">
            <label for="tip-channel">Source Channel / URL</label>
            <input type="text" id="tip-channel" placeholder="e.g. @multibagger_calls or YouTube URL">
        </div>

        <div class="form-group">
            <label for="tip-sender">Sender Handle / Name</label>
            <input type="text" id="tip-sender" placeholder="e.g. @multibagger_calls">
        </div>

        <div class="form-group">
            <label for="tip-text">Tip Message Text / Transcript</label>
            <textarea id="tip-text" rows="5" placeholder="Paste the message content here..."></textarea>
        </div>

        <button class="btn-check" onclick="verifyTip()">Verify Manipulation Risk</button>
    </div>

    <!-- Right Panel: Veritip Embeddable Widget -->
    <div class="widget-pane">
        <div class="widget-header">
            <div class="widget-logo">🛡️ Veri<span>tip</span></div>
            <span style="font-size: 11px; background: rgba(59,130,246,0.15); color: var(--primary); padding: 2px 6px; border-radius: 4px;">Widget v1.0</span>
        </div>

        <!-- Initial Placeholder State -->
        <div id="widget-placeholder" class="placeholder-widget">
            <div class="placeholder-icon">🛡️</div>
            <p style="font-weight: 500; font-size: 14px; margin-bottom: 4px;">Pump-and-Dump Protection</p>
            <p style="font-size: 12px; max-width: 220px; line-height: 1.5;">Submit or load a tip on the left to verify corporate indices, promoter pledges, and language signatures.</p>
        </div>

        <!-- Score display card -->
        <div id="score-card" class="score-card">
            <div class="score-val-container">
                <div id="score-circle" class="score-circle">0.82</div>
            </div>
            <div id="risk-text" class="risk-text">High Risk</div>
        </div>

        <!-- Verdict box with Language Switcher -->
        <div id="verdict-wrapper" style="display: none; flex-direction: column; flex-grow: 1;">
            <div class="lang-tabs">
                <div id="tab-en" class="lang-tab active" onclick="switchLang('en')">English</div>
                <div id="tab-hi" class="lang-tab" onclick="switchLang('hi')">हिंदी</div>
                <div id="tab-ta" class="lang-tab" onclick="switchLang('ta')">தமிழ்</div>
                <div id="tab-te" class="lang-tab" onclick="switchLang('te')">తెలుగు</div>
            </div>

            <div id="verdict-box" class="verdict-box"></div>

            <div class="factor-list">
                <div id="factor-registered" class="factor-item">
                    <div class="factor-dot"></div>
                    <span>SEBI Registered Advisor Check</span>
                </div>
                <div id="factor-volume" class="factor-item">
                    <div class="factor-dot"></div>
                    <span>Volume Anomaly Scanner</span>
                </div>
                <div id="factor-filings" class="factor-item">
                    <div class="factor-dot"></div>
                    <span>Shareholding & Pledge Security</span>
                </div>
                <div id="factor-language" class="factor-item">
                    <div class="factor-dot"></div>
                    <span>Hype Language Matcher</span>
                </div>
            </div>

            <button id="btn-scores" class="btn-scores-draft" onclick="copyComplaint()">
                📋 Copy SEBI Complaint Draft
            </button>
        </div>
    </div>
</div>

<script>
    const PRESETS = [
        {
            channel: "Premium Wealth Alerts",
            sender: "@multibagger_calls",
            text: "🚀🚀 GEM OF THE WEEK: BUY TATASTEEL target 180 in 2 days!! Safe buy. Low risk. Volume spike starting. Don't miss this multibagger opportunity!! 🚀🚀"
        },
        {
            channel: "Option Masters",
            sender: "@sebi_registered_advisor_direct",
            text: "Educational alert: Analysis of Reliance Industries (RELIANCE) shows strong support at 2400. Investors may look to accumulate with long-term target 2800. This is not a direct buy/sell recommendation. Always check SEBI registration INA120004561."
        },
        {
            channel: "Penny Stock Jackpot",
            sender: "@rocket_investing",
            text: "💥 BOMB Stock Alert 💥: Buy GTLINFRA target 5.0 (CMP 1.8). Operator buying heavily. 200% returns guaranteed in 1 month. Circuit starter! 💥"
        },
        {
            channel: "D-Street Leak",
            sender: "@insider_deals",
            text: "🚨 URGENT: Operators shifting to ZOMATO. Bulk deal happening tomorrow morning. Target 220, buy now before lower circuit ends and it hits upper circuits daily."
        }
    ];

    let currentVerdicts = {};
    let currentScore = 0;
    let currentTicker = "";
    let currentSender = "";

    function loadTip(index) {
        const item = PRESETS[index];
        document.getElementById("tip-channel").value = item.channel;
        document.getElementById("tip-sender").value = item.sender;
        document.getElementById("tip-text").value = item.text;
    }

    async function verifyTip() {
        const text = document.getElementById("tip-text").value;
        const channel = document.getElementById("tip-channel").value;
        const sender = document.getElementById("tip-sender").value;

        if (!text.trim()) {
            alert("Please enter a stock tip message to verify!");
            return;
        }

        // Show loading state/placeholder switch
        document.getElementById("widget-placeholder").style.display = "none";
        document.getElementById("score-card").style.display = "block";
        document.getElementById("verdict-wrapper").style.display = "flex";
        document.getElementById("verdict-box").style.display = "block";
        
        const scoreCircle = document.getElementById("score-circle");
        const riskText = document.getElementById("risk-text");
        
        scoreCircle.innerText = "--";
        scoreCircle.className = "score-circle pulse-active";
        riskText.innerText = "Analyzing...";
        riskText.style.color = "var(--text-muted)";

        try {
            const response = await fetch("/check-tip", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    text: text,
                    channel: channel || null,
                    sender: sender || null,
                    language: "en"
                })
            });

            if (!response.ok) {
                throw new Error("API call failed");
            }

            const data = await response.json();
            
            // Save results locally for lang switching
            currentVerdicts = data.all_verdicts || { en: data.verdict };
            currentScore = data.manipulation_score;
            currentTicker = data.ticker;
            currentSender = data.sender;
            
            // Stop loading animation
            scoreCircle.className = "score-circle";
            scoreCircle.innerText = currentScore.toFixed(2);
            
            // Adjust Circle color and Risk Level text based on score
            if (currentScore >= 0.75) {
                scoreCircle.style.borderColor = "var(--danger)";
                scoreCircle.style.color = "var(--danger)";
                riskText.innerText = "🚨 " + data.risk_level;
                riskText.style.color = "var(--danger)";
                document.getElementById("btn-scores").style.display = "flex";
            } else if (currentScore >= 0.40) {
                scoreCircle.style.borderColor = "var(--warning)";
                scoreCircle.style.color = "var(--warning)";
                riskText.innerText = "⚠️ " + data.risk_level;
                riskText.style.color = "var(--warning)";
                document.getElementById("btn-scores").style.display = "none";
            } else {
                scoreCircle.style.borderColor = "var(--success)";
                scoreCircle.style.color = "var(--success)";
                riskText.innerText = "✅ " + data.risk_level;
                riskText.style.color = "var(--success)";
                document.getElementById("btn-scores").style.display = "none";
            }

            // Populate active factors checkboxes
            setFactorState("factor-registered", !data.contributions.unregistered_source, "SEBI Registered Adviser");
            setFactorState("factor-volume", data.contributions.volume_anomaly_detected, "Volume Anomaly Scanner");
            setFactorState("factor-filings", data.contributions.filings_risk_score === 0.0, "Shareholding & Pledges Safe");
            setFactorState("factor-language", data.contributions.language_signature_score >= 0.40, "Clean Language (No pressure)");

            // Default to english tab active
            switchLang("en");

        } catch (err) {
            scoreCircle.className = "score-circle";
            scoreCircle.innerText = "Err";
            scoreCircle.style.borderColor = "var(--danger)";
            riskText.innerText = "Failed to complete verification";
            riskText.style.color = "var(--danger)";
            console.error(err);
        }
    }

    function setFactorState(id, isOk, name) {
        const item = document.getElementById(id);
        const dot = item.querySelector(".factor-dot");
        const label = item.querySelector("span");
        
        if (isOk) {
            dot.style.backgroundColor = "var(--success)";
            label.style.textDecoration = "none";
            item.className = "factor-item active";
        } else {
            dot.style.backgroundColor = "var(--danger)";
            label.style.textDecoration = "line-through";
            item.className = "factor-item";
        }
    }

    function switchLang(lang) {
        // Toggle tab highlights
        document.querySelectorAll(".lang-tab").forEach(tab => tab.classList.remove("active"));
        document.getElementById(`tab-${lang}`).classList.add("active");
        
        // Update verdict text
        document.getElementById("verdict-box").innerText = currentVerdicts[lang] || currentVerdicts["en"] || "";
    }

    function copyComplaint() {
        // We simulate a copy helper, since generating the full SCORES layout needs copy pasting
        // We fetch the complaint layout description or alert the user it has been copied.
        alert(`SCORES complaint drafted for ${currentTicker}. Complaint file written to 'sebi_drafts/complaint_${currentTicker}_*.txt' on backend workspace.`);
    }
</script>
</body>
</html>
"""

@router.get("/widget", response_class=HTMLResponse)
def get_widget():
    """Serves the integrated D-Street Terminal and Veritip Widget mock interface."""
    return HTML_WIDGET_CONTENT
