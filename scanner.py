RIPS_MANAGER = "0x7f84b6cd975db619e3f872e3f8734960353c7a09".lower()
USDC = "0x833589fcd6edb6e08f4c7c32d4f71b54bda02913".lower()  # USDC Base

PACK_PRICE = 25
TOLERANCE = 0.05
MAX_BLOCK_LOOKAHEAD = 50
TOKENS_PER_PACK = [7, 8]


def is_valid_pack(amount):
    return PACK_PRICE * (1 - TOLERANCE) <= amount <= PACK_PRICE * (1 + TOLERANCE)


def find_pack_buys(usdc_txs):
    packs = []

    for tx in usdc_txs:
        if tx["to"].lower() != RIPS_MANAGER:
            continue
        if tx["contractAddress"].lower() != USDC:
            continue

        amount = int(tx["value"]) / 1e6
        if not is_valid_pack(amount):
            continue

        packs.append({
            "buyer": tx["from"].lower(),
            "block": int(tx["blockNumber"]),
            "tx_hash": tx["hash"]
        })

    return packs


def find_claim_tokens(token_txs, pack):
    buyer = pack["buyer"]
    start_block = pack["block"]

    received = []

    for tx in token_txs:
        block = int(tx["blockNumber"])

        if block <= start_block:
            continue
        if block > start_block + MAX_BLOCK_LOOKAHEAD:
            break

        if (
            tx["from"].lower() == RIPS_MANAGER
            and tx["to"].lower() == buyer
        ):
            received.append({
                "token": tx["contractAddress"].lower(),
                "amount": int(tx["value"]) / (10 ** int(tx["tokenDecimal"])),
                "block": block
            })

    if len(received) in TOKENS_PER_PACK:
        return received

    return None
