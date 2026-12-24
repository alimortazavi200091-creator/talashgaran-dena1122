import time
from exchange import ExchangeClient
from analyzer import Analyzer
from decision import Decision
from risk import RiskManager
from executor import Executor

KEY = "YOUR_TESTNET_KEY"
SECRET = "YOUR_TESTNET_SECRET"
SYMBOL = "BTC/USDT"

ex = ExchangeClient(KEY, SECRET, testnet=True)
analyzer = Analyzer()
decision = Decision()
risk = RiskManager(balance=10000)
executor = Executor(ex, risk)

def run():
    while True:
        try:
            ohlcv = ex.ohlcv(SYMBOL, "5m", 200)
            a = analyzer.analyze(ohlcv)
            signal = decision.decide(a)

            if signal and len(executor.open_orders) == 0:
                result = executor.open_trade(signal, SYMBOL)
                print("OPEN:", result)

            price = ex.price(SYMBOL)
            closed = executor.manage(price, SYMBOL)
            if closed:
                print("CLOSE:", closed)

            print(f"price={price} rsi={a['rsi']:.1f} open={len(executor.open_orders)}")
        except Exception as e:
            print("ERROR:", e)
        time.sleep(60)

if __name__ == "__main__":
    run()
