"""OrbitSplit: deterministic Stellar payment splitter (offline prototype).
Splits an amount in stroops (1 XLM = 10_000_000 stroops) across recipients
by basis-point weights, largest-remainder method, no stroop lost/created."""
def split(amount_stroops, weights_bps):
    if amount_stroops < 0: raise ValueError("amount negative")
    if not weights_bps or sum(weights_bps) != 10000: raise ValueError("weights must sum 10000 bps")
    raw = [amount_stroops * w for w in weights_bps]
    base = [r // 10000 for r in raw]
    rem = amount_stroops - sum(base)
    order = sorted(range(len(weights_bps)), key=lambda i: (-(raw[i] % 10000), i))
    for i in order[:rem]: base[i] += 1
    return base
def validate_stellar_address(a):
    return isinstance(a, str) and len(a) == 56 and a[0] == 'G' and a.isalnum() and a.upper() == a
