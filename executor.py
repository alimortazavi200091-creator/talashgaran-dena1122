class Executor:
    def __init__(self, exchange, risk):
        self.ex = exchange
        self.risk = risk
        self.open_orders = {}

    def open_trade(self, signal, symbol="BTC/USDT"):
        if not self.risk.can_trade():
            return {"ok": False, "reason": "daily_limit"}

        size = self.risk.position_size(signal["entry"], signal["sl"])
        order = self.ex.buy(symbol, size) if signal["side"] == "buy" else self.ex.sell(symbol, size)
        self.open_orders[order["id"]] = {
            "order": order,
            "sl": signal["sl"],
            "tp": signal["tp"],
            "size": size,
        }
        return {"ok": True, "order": order}

    def manage(self, price, symbol="BTC/USDT"):
        for oid, o in list(self.open_orders.items()):
            if price <= o["sl"] or price >= o["tp"]:
                self.ex.sell(symbol, o["size"]) if o["order"]["side"] == "buy" else self.ex.buy(symbol, o["size"])
                del self.open_orders[oid]
                return {"closed": oid, "price": price}
        return None
