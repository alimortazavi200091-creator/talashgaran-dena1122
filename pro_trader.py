class ProTrader:
    def decide(self, a):
        # اطمینان حداقل ۶۰٪
        if abs(a["score"]) < 4 or a["confidence"] < 60:
            return None

        price = a["price"]
        atr = a["atr"]

        if a["score"] > 0:
            side = "buy"
            sl = price - atr * 1.5
            tp = price + atr * 3.0
        else:
            side = "sell"
            sl = price + atr * 1.5
            tp = price - atr * 3.0

        # قانون قطعی ۱٪ — استاپ هرگز بیشتر از ۱٪ نباشد
        max_sl = price * 0.01
        if abs(price - sl) > max_sl:
            sl = price - max_sl if side == "buy" else price + max_sl

        return {
            "side": side,
            "entry": price,
            "sl": sl,
            "tp": tp,
            "confidence": a["confidence"],
            "reason": f"score={a['score']} rsi={a['rsi']:.1f} adx={a['adx']:.1f}",
        }
