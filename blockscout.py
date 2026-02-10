import requests

BASE_API = "https://base.blockscout.com/api"


def get_erc20_txs(address, startblock=0, endblock=99999999, sort="desc", limit=1000):
    params = {
        "module": "account",
        "action": "tokentx",
        "address": address,
        "startblock": startblock,
        "endblock": endblock,
        "sort": sort
    }

    r = requests.get(BASE_API, params=params, timeout=15).json()

    if r.get("status") != "1":
        return []

    return r["result"][:limit]
