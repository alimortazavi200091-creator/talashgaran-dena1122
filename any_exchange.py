import ccxt

# هر صرافی که ccxt پشتیبانی می‌کند: binance, bybit, okx, kucoin,
# coinex, gate, mexc, bitget, nobitex, wallex, ...

SUPPORTED = ["binance","bybit","okx","kucoin","coinex",
             "gate","mexc","bitget","kraken","coinbase"]

def connect(exchange_name: str, api_key: str, api_secret: str,
            password: str = "", testnet: bool = True):
    name = exchange_name.lower()
    if not hasattr(ccxt, name):
        raise ValueError(f"صرافی {name} پشتیبانی نمی‌شود")

    cfg = {"apiKey": api_key, "secret": api_secret, "enableRateLimit": True}
    if password:
        cfg["password"] = password          # برای okx / kucoin

    ex = getattr(ccxt, name)(cfg)

    if testnet:
        try:
            ex.set_sandbox_mode(True)
        except Exception:
            print(f"⚠️ {name} تست‌نت ندارد — روی حالت واقعی می‌ماند")

    # تست اتصال
    try:
        ex.load_markets()
        print(f"✅ اتصال به {name} برقرار شد | بازارها: {len(ex.markets)}")
    except Exception as e:
        print(f"❌ خطا در اتصال به {name}: {e}")
        raise

    return ex


# ---------- نمونه استفاده ----------
if __name__ == "__main__":
    # فقط این ۴ خط را عوض کن:
    ex = connect(
        exchange_name="binance",        # یا bybit, nobitex, wallex, ...
        api_key="YOUR_KEY",
        api_secret="YOUR_SECRET",
        password="",                    # فقط okx/kucoin لازم دارند
        testnet=True,
    )

    print("قیمت BTC/USDT:", ex.fetch_ticker("BTC/USDT")["last"])
    print("موجودی:", ex.fetch_balance()["total"])
