# Blockchain Technologies — Assignment 1

A simple Python blockchain implementation built from scratch without external cryptographic libraries.

## Project Structure
- `mysha/sha256.py` — custom SHA-256 implementation from scratch.
- `tests/test_sha256.py` — unit tests and avalanche effect verification for SHA-256.
- `merkle.py` — Merkle root calculation, Merkle proof generation, and verification.
- `blockchain.py` — block header hashing, genesis block, shared `chain.json` persistence, Proof of Work mining, and chain validation.
- `cli.py` — interactive command-line client.

## How to Run

### 1. Run SHA-256 Unit Tests
```bash
python -m unittest tests/test_sha256.py
```

### 2. Run the Interactive CLI
```bash
python cli.py
```
You can open two terminal windows and run `python cli.py` in both. Every command reloads `chain.json` from disk, so records added or blocks mined in one terminal are immediately visible in the other.