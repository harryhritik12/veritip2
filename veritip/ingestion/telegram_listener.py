import time
import random
import threading
from typing import Callable, List, Dict, Any

# Sample realistic Telegram messages from typical "stock tip" groups in India
SAMPLE_TELEGRAM_TIPS = [
    {
        "sender": "@multibagger_calls",
        "channel": "Premium Wealth Alerts",
        "text": "🚀🚀 GEM OF THE WEEK: BUY TATASTEEL target 180 in 2 days!! Safe buy. Low risk. Volume spike starting. Don't miss this multibagger opportunity!! 🚀🚀"
    },
    {
        "sender": "@nifty_jackpot",
        "channel": "Option Masters",
        "text": "EXCLUSIVE tip from big operator: Buy INFY at current market price 1420. Target 1550 by next week. Keep stoploss 1380. High conviction trade!"
    },
    {
        "sender": "@rocket_investing",
        "channel": "Penny Stock Jackpot",
        "text": "💥 BOMB Stock Alert 💥: Buy GTLINFRA target 5.0 (CMP 1.8). Operator buying heavily. 200% returns guaranteed in 1 month. Circuit starter! 💥"
    },
    {
        "sender": "@sebi_registered_advisor_direct",
        "channel": "Prudent Advisory Services",
        "text": "Educational alert: Analysis of Reliance Industries (RELIANCE) shows strong support at 2400. Investors may look to accumulate with long-term target 2800. This is not a direct buy/sell recommendation. Always check SEBI registration INA120004561."
    },
    {
        "sender": "@insider_deals",
        "channel": "D-Street Leak",
        "text": "🚨 URGENT: Operators shifting to ZOMATO. Bulk deal happening tomorrow morning. Target 220, buy now before lower circuit ends and it hits upper circuits daily."
    }
]

class MockTelegramListener:
    def __init__(self, callback: Callable[[Dict[str, Any]], None] = None):
        self.callback = callback
        self.is_running = False
        self._thread = None

    def start(self):
        if self.is_running:
            return
        self.is_running = True
        self._thread = threading.Thread(target=self._run_loop, daemon=True)
        self._thread.start()
        print("Mock Telegram Listener started...")

    def stop(self):
        self.is_running = False
        if self._thread:
            self._thread.join(timeout=1.0)
        print("Mock Telegram Listener stopped.")

    def _run_loop(self):
        while self.is_running:
            # Sleep between 10 to 30 seconds to simulate real-time tips
            time.sleep(random.uniform(10.0, 30.0))
            if not self.is_running:
                break
            
            if self.callback:
                tip = random.choice(SAMPLE_TELEGRAM_TIPS).copy()
                # Run callback
                try:
                    self.callback(tip)
                except Exception as e:
                    print(f"Error in Telegram listener callback: {e}")

# Global instance for simulation
telegram_listener = MockTelegramListener()
