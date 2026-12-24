from any_exchange import connect

EXCHANGE   = "binance"
API_KEY    = "YOUR_KEY"
API_SECRET = "YOUR_SECRET"
PASSWORD   = ""
TESTNET    = True

def show():
    ex = connect(EXCHANGE, API_KEY, API_SECRET, PASSWORD, TESTNET)
    bal = ex.fetch_balance()

    print("\n💰 موجودی حساب:")
    total_usdt = 0.0
    for asset, amount in bal["total"].items():
        if amount and amount > 0:
            try:
                if asset == "USDT":
                    value = amount
                else:
                    price = ex.fetch_ticker(f"{asset}/USDT")["last"]
                    value = amount * price
                total_usdt += value
                print(f"  {asset}: {amount:.6f}  ≈ {value:.2f} USDT")
            except Exception:
                print(f"  {asset}: {amount:.6f}  (قیمت موجود نیست)")

    print(f"\n📊 ارزش کل ≈ {total_usdt:.2f} USDT")

    # سفارش‌های باز
    try:
        orders = ex.fetch_open_orders()
        print(f"\n📌 سفارش‌های باز: {len(orders)}")
        for o in orders:
            print(f"  {o['symbol']} {o['side']} {o['amount']} @ {o['price']}")
    except Exception as e:
        print("سفارش‌های باز:", e)

if __name__ == "__main__":
    show()
