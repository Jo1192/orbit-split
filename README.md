# OrbitSplit — Stellar Hacks: Full Orbit

Deterministic payment splitter for Stellar: split XLM (in stroops, 1 XLM = 10,000,000 stroops)
across recipients by basis-point weights with largest-remainder rounding, so no stroop is
lost or created. For creators, DAOs, and small teams who need an auditable, reproducible
way to divide a payment (revenue share, royalties, prize pools) before sending it on Stellar.

## What it does
- `split(amount_stroops, weights_bps)` — weights must sum to 10,000 bps; returns integer
  stroop amounts that always sum exactly to the input (largest-remainder method).
- `validate_stellar_address(a)` — basic shape check for a Stellar public key (G..., 56 chars).
- `demo_testnet.py` — funds throwaway testnet accounts via Friendbot and sends one
  multi-operation payment transaction (50/30/20 split of 1 XLM) on Stellar testnet.

## Testnet proof (verifiable)
- Network: Stellar testnet
- Transaction: `05611cd430283e4128e65b9982504cec226f7c59b60fe8d1b821f982731332d3`
- Ledger: 6364323, successful: true
- Explorer: https://stellar.expert/explorer/testnet/tx/05611cd430283e4128e65b9982504cec226f7c59b60fe8d1b821f982731332d3
- Source: `GBS33N6YWWQBTZJHPEBVTKT7SXQGJVQHRLU4CNI36FN2BUKQ43JOJRII`
- Recipients (50/30/20 of 1 XLM = 5,000,000 / 3,000,000 / 2,000,000 stroops):
  `GAEULQNZFVTFPOV5R4RUL6VQLHI7365F53XA7TK7B5Q2ZYRZSVCT6WBM`,
  `GA5FQYV7TD2ZXQ33JCTMYYANSKTMI3OQFBWAQFJOGDD7BUQJLQPQMDFM`,
  `GD347HBVZEDAOO6SY7UN32NBRLINUTNYBY2MI4KGF7WMLDRUTNTLKILG`
- Full record: `testnet-proof.json`

## How to run
```bash
python3 test_orbit_split.py        # 6 tests, no dependencies
pip install stellar-sdk            # only for the testnet demo
python3 demo_testnet.py            # creates + funds testnet accounts, sends split tx
```
No environment variables or secrets required; the demo generates throwaway testnet
keypairs and stores them locally in `.testnet-secrets.json` (git-ignored, never commit).

## Honest status / limitations
Working: splitter logic + tests + a real Stellar testnet multi-payment transaction.
Not yet: Soroban smart contract, mainnet deployment, web UI. Address validation is a
shape check only (no checksum/StrKey decode yet).
