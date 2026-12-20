# Contains suggested lines from Gemini
import json
import os
import time
from mysha.sha256 import sha256
from merkle import merkle_root


def calculate_block_hash(index, timestamp, prev_hash, root, miner, nonce):
    header = f"{index}|{timestamp}|{prev_hash}|{root}|{miner}|{nonce}"
    return sha256(header)


def create_genesis_block():
    records = ["Genesis block"]
    root = merkle_root(records)
    timestamp = int(time.time())
    block_hash = calculate_block_hash(0, timestamp, "0" * 64, root, "system", 0)
    return {
        "index": 0,
        "timestamp": timestamp,
        "prev_hash": "0" * 64,
        "merkle_root": root,
        "miner": "system",
        "nonce": 0,
        "hash": block_hash,
        "records": records
    }


def load_chain_suggested(filename="chain.json"): # suggested
    if not os.path.exists(filename): # suggested
        data = {"blocks": [create_genesis_block()], "pending": []} # suggested
        save_chain_suggested(data, filename) # suggested
        return data # suggested
    with open(filename, "r", encoding="utf-8") as f: # suggested
        return json.load(f) # suggested


def save_chain_suggested(data, filename="chain.json"): # suggested
    with open(filename, "w", encoding="utf-8") as f: # suggested
        json.dump(data, f, indent=2) # suggested
def add_record(record, filename="chain.json"):
    data = load_chain_suggested(filename)
    data["pending"].append(record)
    save_chain_suggested(data, filename)


def mine_block(miner, difficulty=3, filename="chain.json"):
    data = load_chain_suggested(filename)
    if not data["pending"]:
        return None

    prev_block = data["blocks"][-1]
    index = prev_block["index"] + 1
    prev_hash = prev_block["hash"]
    records = list(data["pending"])
    root = merkle_root(records)
    timestamp = int(time.time())
    prefix = "0" * difficulty

    nonce = 0
    while True:
        block_hash = calculate_block_hash(index, timestamp, prev_hash, root, miner, nonce)
        if block_hash.startswith(prefix):
            break
        nonce += 1

    new_block = {
        "index": index,
        "timestamp": timestamp,
        "prev_hash": prev_hash,
        "merkle_root": root,
        "miner": miner,
        "nonce": nonce,
        "hash": block_hash,
        "records": records
    }

    data["blocks"].append(new_block)
    data["pending"] = []
    save_chain_suggested(data, filename)
    return new_block
def validate_chain(difficulty=3, filename="chain.json"):
    data = load_chain_suggested(filename)
    blocks = data["blocks"]
    prefix = "0" * difficulty

    for i, block in enumerate(blocks):
        if i == 0:
            if block["prev_hash"] != "0" * 64:
                return False, "Invalid genesis prev_hash"
        else:
            if block["prev_hash"] != blocks[i - 1]["hash"]:
                return False, f"Broken link at block {i}"
            if not block["hash"].startswith(prefix):
                return False, f"Invalid Proof of Work at block {i}"

        if merkle_root(block["records"]) != block["merkle_root"]:
            return False, f"Tampered records (Merkle root mismatch) at block {i}"

        recalculated_hash = calculate_block_hash(
            block["index"],
            block["timestamp"],
            block["prev_hash"],
            block["merkle_root"],
            block["miner"],
            block["nonce"]
        )
        if recalculated_hash != block["hash"]:
            return False, f"Invalid block hash at block {i}"

    return True, "Blockchain is valid"