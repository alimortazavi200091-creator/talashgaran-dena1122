import ccxt

ex = ccxt.binance({
    "apiKey": "YOUR_TESTNET_KEY",
    "secret": "YOUR_TESTNET_SECRET",
    "enableRateLimit": True,
})
ex.set_sandbox_mode(True)

print("قیمت BTC/USDT:", ex.fetch_ticker("BTC/USDT")["last"])
print("موجودی:", ex.fetch_balance()["total"])
