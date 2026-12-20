from blockchain import (
    load_chain_suggested,
    add_record,
    mine_block,
    validate_chain,
)
from merkle import merkle_proof_synthetic, verify_proof_synthetic


def print_menu():
    print("\n--- Blockchain CLI ---")
    print("1. Add record to pending")
    print("2. Mine pending records")
    print("3. Show blockchain")
    print("4. Validate chain")
    print("5. Generate and verify Merkle proof")
    print("0. Exit")


def main():
    while True:
        print_menu()
        choice = input("Select action: ").strip()

        if choice == "1":
            record = input("Enter record text: ").strip()
            if record:
                add_record(record)
                print("Record added to pending.")
            else:
                print("Empty record ignored.")

        elif choice == "2":
            miner = input("Enter miner name: ").strip() or "miner1"
            block = mine_block(miner=miner, difficulty=3)
            if block:
                print(f"Block #{block['index']} mined! Nonce: {block['nonce']}, Hash: {block['hash']}")
            else:
                print("No pending records to mine.")

        elif choice == "3":
            data = load_chain_suggested()
            print(f"\nTotal blocks: {len(data['blocks'])} | Pending records: {len(data['pending'])}")
            for b in data["blocks"]:
                print(f"\n[Block #{b['index']}] Miner: {b['miner']} | Nonce: {b['nonce']}")
                print(f"  Prev Hash:   {b['prev_hash']}")
                print(f"  Merkle Root: {b['merkle_root']}")
                print(f"  Hash:        {b['hash']}")
                print(f"  Records:     {b['records']}")
            if data["pending"]:
                print(f"\nPending: {data['pending']}")

        elif choice == "4":
            is_valid, message = validate_chain(difficulty=3)
            print(f"Validation result: {is_valid} — {message}")

        elif choice == "5":
            data = load_chain_suggested()
            try:
                b_idx = int(input("Enter block index: ").strip())
                r_idx = int(input("Enter record index in block: ").strip())
                block = data["blocks"][b_idx]
                record = block["records"][r_idx]
                proof = merkle_proof_synthetic(block["records"], r_idx)
                verified = verify_proof_synthetic(record, proof, block["merkle_root"])
                print(f"Record: '{record}'")
                print(f"Proof: {proof}")
                print(f"Verified against Merkle root: {verified}")
            except (ValueError, IndexError):
                print("Invalid block or record index.")

        elif choice == "0":
            print("Exiting.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()