from exchange import ExchangeClient
from pro_analyzer import ProAnalyzer
from pro_trader import ProTrader

def backtest(symbol="BTC/USDT", tf="15m", limit=1000, balance=10000):
    ex = ExchangeClient("", "", testnet=True)
    ohlcv = ex.ohlcv(symbol, tf, limit)
    analyzer = ProAnalyzer()
    trader = ProTrader()

    equity = balance
    wins = losses = 0
    position = None

    for i in range(200, len(ohlcv)):
        window = ohlcv[i-200:i]
        a = analyzer.analyze(window)

        if position:
            price = a["price"]
            if (position["side"] == "buy" and (price <= position["sl"] or price >= position["tp"])) or \
               (position["side"] == "sell" and (price >= position["sl"] or price <= position["tp"])):
                pnl_pct = (price - position["entry"]) / position["entry"]
                if position["side"] == "sell":
                    pnl_pct = -pnl_pct
                pnl = position["size"] * position["entry"] * pnl_pct
                equity += pnl
                if pnl > 0: wins += 1
                else: losses += 1
                position = None
        else:
            signal = trader.decide(a)
            if signal:
                size = (equity * 0.01) / abs(signal["entry"] - signal["sl"])
                position = {**signal, "size": size}

    total = wins + losses
    wr = (wins / total * 100) if total else 0
    print(f"معاملات: {total} | برد: {wins} | باخت: {losses}")
    print(f"نرخ برد: {wr:.1f}%")
    print(f"سرمایه نهایی: {equity:.2f} (شروع: {balance})")
    print(f"سود/زیان: {equity - balance:+.2f}")

if __name__ == "__main__":
    backtest()
