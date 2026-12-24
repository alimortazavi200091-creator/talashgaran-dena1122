import time
from exchange import ExchangeClient
from pro_analyzer import ProAnalyzer
from pro_trader import ProTrader
from risk import RiskManager
from executor import Executor

KEY = "YOUR_TESTNET_KEY"
SECRET = "YOUR_TESTNET_SECRET"
SYMBOL = "BTC/USDT"
TIMEFRAME = "15m"
BALANCE = 10000

def run():
    ex = ExchangeClient(KEY, SECRET, testnet=True)
    analyzer = ProAnalyzer()
    trader = ProTrader()
    risk = RiskManager(BALANCE)
    executor = Executor(ex, risk)

    print(f"ربات حرفه‌ای دنا روشن شد — {SYMBOL} {TIMEFRAME}")

    while True:
        try:
            ohlcv = ex.ohlcv(SYMBOL, TIMEFRAME, 300)
            a = analyzer.analyze(ohlcv)
            print(f"price={a['price']:.2f} rsi={a['rsi']:.1f} "
                  f"adx={a['adx']:.1f} score={a['score']} conf={a['confidence']}%")

            if not executor.open_orders:
                signal = trader.decide(a)
                if signal:
                    r = executor.open_trade(signal, SYMBOL)
                    print(f"✅ OPEN {signal['side']} @ {signal['entry']:.2f} "
                          f"SL={signal['sl']:.2f} TP={signal['tp']:.2f} | {signal['reason']}")
                    if not r["ok"]:
                        print("⚠️ رد شد:", r["reason"])
            else:
                price = ex.price(SYMBOL)
                closed = executor.manage(price, SYMBOL)
                if closed:
                    print(f"🔒 CLOSE @ {closed['price']:.2f}")

        except Exception as e:
            print("ERROR:", e)
        time.sleep(60)

if __name__ == "__main__":
    run()
