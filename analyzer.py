import pandas as pd
import ta

class Analyzer:
    def analyze(self, ohlcv):
        df = pd.DataFrame(
            ohlcv,
            columns=["time","open","high","low","close","volume"]
        )
        close = df["close"]
        rsi   = ta.momentum.RSIIndicator(close, 14).rsi().iloc[-1]
        macd  = ta.trend.MACD(close).macd().iloc[-1]
        ema20 = ta.trend.EMAIndicator(close, 20).ema_indicator().iloc[-1]
        ema50 = ta.trend.EMAIndicator(close, 50).ema_indicator().iloc[-1]
        return {
            "rsi": float(rsi),
            "macd": float(macd),
            "ema20": float(ema20),
            "ema50": float(ema50),
            "price": float(close.iloc[-1]),
        }
