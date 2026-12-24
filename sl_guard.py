from any_exchange import connect

EXCHANGE   = "binance"
API_KEY    = "YOUR_KEY"
API_SECRET = "YOUR_SECRET"
PASSWORD   = ""
TESTNET    = True
SYMBOL     = "BTC/USDT"

def place_with_stop(side: str, amount: float, stop_price: float, tp_price: float = None):
    """
    سفارش market می‌زند و همزمان stop-loss را روی صرافی ثبت می‌کند.
    اگر اتصال قطع شود، صرافی خودش استاپ را اجرا می‌کند.
    """
    ex = connect(EXCHANGE, API_KEY, API_SECRET, PASSWORD, TESTNET)

    # ۱) ورود
    entry = ex.create_order(SYMBOL, "market", side, amount)
    print(f"✅ ورود {side} {amount} @ {entry.get('price', 'market')}")

    # ۲) استاپ روی صرافی (طرف مقابل ورود)
    exit_side = "sell" if side == "buy" else "buy"
    try:
        sl = ex.create_order(
            SYMBOL, "stop_market", exit_side, amount, None,
            {"stopPrice": stop_price, "reduceOnly": True}
        )
        print(f"🛡️ استاپ ثبت شد @ {stop_price}")
    except Exception as e:
        print(f"⚠️ استاپ پشتیبانی نشد، تلاش با stop_loss:")
        try:
            sl = ex.create_order(
                SYMBOL, "stop_loss", exit_side, amount, None,
                {"stopPrice": stop_price, "reduceOnly": True}
            )
            print(f"🛡️ استاپ (نوع ۲) ثبت شد @ {stop_price}")
        except Exception as e2:
            print(f"❌ استاپ ثبت نشد: {e2} — معامله را دستی ببند!")

    # ۳) حد سود (اختیاری)
    if tp_price:
        try:
            ex.create_order(
                SYMBOL, "take_profit_market", exit_side, amount, None,
                {"stopPrice": tp_price, "reduceOnly": True}
            )
            print(f"🎯 حد سود ثبت شد @ {tp_price}")
        except Exception as e:
            print(f"⚠️ حد سود ثبت نشد: {e}")

    return entry


if __name__ == "__main__":
    # نمونه: خرید 0.001 BTC با استاپ 1٪ پایین‌تر
    price = connect(EXCHANGE, API_KEY, API_SECRET, PASSWORD, TESTNET)\
            .fetch_ticker(SYMBOL)["last"]
    place_with_stop("buy", 0.001, price * 0.99, price * 1.02)
