import requests

PRICE_CACHE = {}


def get_prices(tokens):
    prices = {}

    for token in tokens:
        if token in PRICE_CACHE:
            prices[token] = PRICE_CACHE[token]
            continue

        url = f"https://api.dexscreener.com/latest/dex/tokens/{token}"
        r = requests.get(url, timeout=10).json()

        try:
            price = float(r["pairs"][0]["priceUsd"])
        except:
            price = 0

        PRICE_CACHE[token] = price
        prices[token] = price

    return prices
