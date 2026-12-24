from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import threading, time
from exchange import ExchangeClient
from analyzer import Analyzer
from decision import Decision
from risk import RiskManager
from executor import Executor

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_methods=["*"], allow_headers=["*"])

STATE = {"running": False, "price": 0, "pnl": 0, "trades": []}
KEY = "YOUR_TESTNET_KEY"
SECRET = "YOUR_TESTNET_SECRET"
SYMBOL = "BTC/USDT"

def loop():
    ex = ExchangeClient(KEY, SECRET, testnet=True)
    analyzer, decision = Analyzer(), Decision()
    risk, executor = RiskManager(10000), None
    executor = Executor(ex, risk)

    while STATE["running"]:
        try:
            a = analyzer.analyze(ex.ohlcv(SYMBOL, "5m", 200))
            signal = decision.decide(a)
            if signal and not executor.open_orders:
                r = executor.open_trade(signal, SYMBOL)
                STATE["trades"].append({"t": time.time(), "type": "open", "r": str(r)})
            price = ex.price(SYMBOL)
            STATE["price"] = price
            closed = executor.manage(price, SYMBOL)
            if closed:
                STATE["trades"].append({"t": time.time(), "type": "close", "p": price})
        except Exception as e:
            print("ERR:", e)
        time.sleep(30)

@app.post("/start")
def start():
    if not STATE["running"]:
        STATE["running"] = True
        threading.Thread(target=loop, daemon=True).start()
    return STATE

@app.post("/stop")
def stop():
    STATE["running"] = False
    return STATE

@app.get("/status")
def status():
    return STATE
