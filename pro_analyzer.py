import pandas as pd
import ta

class ProAnalyzer:
    def analyze(self, ohlcv):
        df = pd.DataFrame(ohlcv, columns=["time","open","high","low","close","volume"])
        c, h, l, v = df["close"], df["high"], df["low"], df["volume"]

        rsi   = ta.momentum.RSIIndicator(c, 14).rsi().iloc[-1]
        macd  = ta.trend.MACD(c)
        macd_line = macd.macd().iloc[-1]
        macd_sig  = macd.macd_signal().iloc[-1]
        ema20 = ta.trend.EMAIndicator(c, 20).ema_indicator().iloc[-1]
        ema50 = ta.trend.EMAIndicator(c, 50).ema_indicator().iloc[-1]
        ema200 = ta.trend.EMAIndicator(c, 200).ema_indicator().iloc[-1]
        adx   = ta.trend.ADXIndicator(h, l, c, 14).adx().iloc[-1]
        atr   = ta.volatility.AverageTrueRange(h, l, c, 14).average_true_range().iloc[-1]
        bb    = ta.volatility.BollingerBands(c, 20, 2)
        bb_up, bb_lo = bb.bollinger_hband().iloc[-1], bb.bollinger_lband().iloc[-1]
        vol_ma = v.rolling(20).mean().iloc[-1]
        vol_now = v.iloc[-1]

        score = 0
        if ema20 > ema50 > ema200: score += 3
        if ema20 < ema50 < ema200: score -= 3
        if macd_line > macd_sig:   score += 2
        if macd_line < macd_sig:   score -= 2
        if 40 < rsi < 70:          score += 1
        if 30 < rsi < 60:          score -= 1
        if adx > 25:               score += 1
        if c.iloc[-1] < bb_lo:     score += 2
        if c.iloc[-1] > bb_up:     score -= 2
        if vol_now > vol_ma * 1.5: score += 1

        return {
            "price": float(c.iloc[-1]),
            "rsi": float(rsi),
            "macd": float(macd_line),
            "macd_sig": float(macd_sig),
            "ema20": float(ema20),
            "ema50": float(ema50),
            "ema200": float(ema200),
            "adx": float(adx),
            "atr": float(atr),
            "score": score,
            "confidence": min(abs(score) * 15, 95),
        }
