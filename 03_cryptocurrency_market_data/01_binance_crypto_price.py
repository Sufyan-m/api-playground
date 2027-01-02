# Pair	        Meaning
# BTCUSDT	    Bitcoin / USDT
# BTCUSDC	    Bitcoin / USDC
# ETHUSDT	    Ethereum / USDT
# ETHBTC	    Ethereum / Bitcoin
# BNBUSDT	    BNB / USDT
# SOLUSDT	    Solana / USDT
# XRPUSDT	    XRP / USDT
# DOGEUSDT	    Dogecoin / USDT
# ADAUSDT	    Cardano / USDT
# LTCUSDT	    Litecoin / USDT


import requests

user = input("₿ Enter Crypto Pair (e.g. BTCUSDT):  ").strip().upper()

url = f"https://api.binance.com/api/v3/ticker/price?symbol={user}"

response = requests.get(url) 




data = response.json()

# responses = data.keys()

print(data["price"])
print(data["symbol"])

