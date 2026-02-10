import streamlit as st
import pandas as pd

from blockscout import get_erc20_txs
from scanner import find_pack_buys, find_claim_tokens
from price import get_prices

st.set_page_config(layout="wide")
st.title("💎 Rips $25 Pack Scanner (Base)")

st.sidebar.header("Scan Settings")
num_packs = st.sidebar.number_input(
    "Số pack cần scan",
    min_value=1,
    max_value=300,
    value=20
)

if st.button("🚀 Scan Packs"):
    with st.spinner("Fetching USDC transfers..."):
        usdc_txs = get_erc20_txs(
            address="0x7f84b6cd975db619e3f872e3f8734960353c7a09",
            sort="desc"
        )

    packs = find_pack_buys(usdc_txs)

    results = []

    for pack in packs:
        buyer_txs = get_erc20_txs(
            address=pack["buyer"],
            startblock=pack["block"],
            sort="asc"
        )

        tokens = find_claim_tokens(buyer_txs, pack)
        if not tokens:
            continue

        token_list = list({t["token"] for t in tokens})
        prices = get_prices(token_list)

        value = sum(t["amount"] * prices.get(t["token"], 0) for t in tokens)

        results.append({
            "buyer": pack["buyer"],
            "block": pack["block"],
            "tokens": len(tokens),
            "value_usd": round(value, 2)
        })

        if len(results) == num_packs:
            break

    df = pd.DataFrame(results)
    st.success(f"Found {len(df)} packs")
    st.dataframe(df, use_container_width=True)
