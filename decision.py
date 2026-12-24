class Decision:
    def decide(self, a):
        trend_up = a["ema20"] > a["ema50"]
        if trend_up and a["rsi"] < 70 and a["macd"] > 0:
            p = a["price"]
            return {
                "side": "buy",
                "entry": p,
                "sl": p * 0.99,
                "tp": p * 1.02,
            }
        return None
