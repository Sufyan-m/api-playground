import requests


API_URL = "https://api.binance.com/api/v3/ticker/price"


def main():
    symbol = input("Enter crypto pair (e.g. BTCUSDT): ").strip().upper()
    if not symbol:
        raise SystemExit("Please enter a trading pair, such as BTCUSDT.")

    try:
        response = requests.get(API_URL, params={"symbol": symbol}, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.Timeout:
        raise SystemExit("The request timed out. Check your connection and try again.")
    except requests.exceptions.HTTPError as error:
        status = error.response.status_code if error.response is not None else "unknown"
        raise SystemExit(f"Binance returned HTTP {status} for {symbol}. Check the pair and try again.")
    except requests.exceptions.RequestException as error:
        raise SystemExit(f"Could not reach Binance: {error}")
    except ValueError:
        raise SystemExit("Binance returned an unreadable response. Try again later.")

    if "symbol" not in data or "price" not in data:
        raise SystemExit("Binance returned an unexpected response. Try another trading pair.")

    print(f"{data['symbol']}: {data['price']}")


if __name__ == "__main__":
    main()
