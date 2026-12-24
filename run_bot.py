import time
from any_exchange import connect
from pro_analyzer import ProAnalyzer
from pro_trader import ProTrader
from risk import RiskManager
from executor import Executor
from report_hook import start_scheduler, on_trade_close

# ---------- تنظیمات ----------
EXCHANGE   = "binance"          # یا bybit, nobitex, wallex, ...
API_KEY    = "YOUR_KEY"
API_SECRET = "YOUR_SECRET"
PASSWORD   = ""                 # okx/kucoin
TESTNET    = True
SYMBOL     = "BTC/USDT"
TIMEFRAME  = "15m"
BALANCE    = 10000
# --------------------------------

def run():
    ex = connect(EXCHANGE, API_KEY, API_SECRET, PASSWORD, TESTNET)
    analyzer = ProAnalyzer()
    trader   = ProTrader()
    risk     = RiskManager(BALANCE)
    executor = Executor(ex, risk)

    start_scheduler(hour=23)
    print(f"🤖 ربات دنا | {EXCHANGE} | {SYMBOL} | {TIMEFRAME}")

    while True:
        try:
            ohlcv = ex.fetch_ohlcv(SYMBOL, TIMEFRAME, limit=300)
            a = analyzer.analyze(ohlcv)
            print(f"price={a['price']:.2f} rsi={a['rsi']:.1f} "
                  f"score={a['score']} conf={a['confidence']}%")

            if not executor.open_orders:
                signal = trader.decide(a)
                if signal:
                    r = executor.open_trade(signal, SYMBOL)
                    print(f"OPEN {signal['side']} @ {signal['entry']:.2f} | {r}")

            price = ex.fetch_ticker(SYMBOL)["last"]
            closed = executor.manage(price, SYMBOL)
            if closed:
                print(f"CLOSE @ {closed['price']:.2f}")
                on_trade_close(0)   # pnl را دقیق‌تر در executor حساب کن

        except Exception as e:
            print("ERR:", e)
        time.sleep(60)

if __name__ == "__main__":
    run()
