from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import threading, time
from exchange import ExchangeClient
from pro_analyzer import ProAnalyzer
from pro_trader import ProTrader
from risk import RiskManager
from executor import Executor

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_methods=["*"], allow_headers=["*"])

KEY = "YOUR_TESTNET_KEY"
SECRET = "YOUR_TESTNET_SECRET"
SYMBOL = "BTC/USDT"
TIMEFRAME = "15m"
BALANCE = 10000

STATE = {
    "running": False,
    "price": 0,
    "rsi": 0,
    "score": 0,
    "confidence": 0,
    "trades": [],
    "error": "",
}

def loop():
    ex = ExchangeClient(KEY, SECRET, testnet=True)
    analyzer = ProAnalyzer()
    trader = ProTrader()
    risk = RiskManager(BALANCE)
    executor = Executor(ex, risk)

    while STATE["running"]:
        try:
            ohlcv = ex.ohlcv(SYMBOL, TIMEFRAME, 300)
            a = analyzer.analyze(ohlcv)
            STATE.update({
                "price": a["price"],
                "rsi": round(a["rsi"], 1),
                "score": a["score"],
                "confidence": a["confidence"],
                "error": "",
            })

            if not executor.open_orders:
                signal = trader.decide(a)
                if signal:
                    r = executor.open_trade(signal, SYMBOL)
                    STATE["trades"].append({
                        "t": time.time(),
                        "type": "open",
                        "side": signal["side"],
                        "entry": signal["entry"],
                        "sl": signal["sl"],
                        "tp": signal["tp"],
                        "ok": r["ok"],
                    })
            else:
                price = ex.price(SYMBOL)
                closed = executor.manage(price, SYMBOL)
                if closed:
                    STATE["trades"].append({
                        "t": time.time(),
                        "type": "close",
                        "price": closed["price"],
                    })
        except Exception as e:
            STATE["error"] = str(e)
        time.sleep(60)

@app.post("/start")
def start():
    if not STATE["running"]:
        STATE["running"] = True
        threading.Thread(target=loop, daemon=True).start()
    return {"ok": True}

@app.post("/stop")
def stop():
    STATE["running"] = False
    return {"ok": True}

@app.get("/status")
def status():
    return STATE
