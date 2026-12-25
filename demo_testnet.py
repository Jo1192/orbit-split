import json, os, urllib.request, urllib.parse
from stellar_sdk import Keypair, Server, TransactionBuilder, Network, Asset
from orbit_split import split
base=os.path.expanduser("~/workspace/goals/daily-new-tasks-sweep/hidden_files/no1498-stellar-full-orbit")
sec=os.path.join(base,".testnet-secrets.json")
if os.path.exists(sec):
    d=json.load(open(sec)); src=Keypair.from_secret(d["source"]); recips=[Keypair.from_secret(s) for s in d["recipients"]]
else:
    src=Keypair.random(); recips=[Keypair.random() for _ in range(3)]
    json.dump({"source":src.secret,"recipients":[r.secret for r in recips]},open(sec,"w")); os.chmod(sec,0o600)
    req=urllib.request.Request("https://friendbot.stellar.org/?"+urllib.parse.urlencode({"addr":src.public_key}),headers={"User-Agent":"Mozilla/5.0"})
    urllib.request.urlopen(req,timeout=60)
def fund(pub):
    req=urllib.request.Request("https://friendbot.stellar.org/?"+urllib.parse.urlencode({"addr":pub}),headers={"User-Agent":"Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req,timeout=60) as r: return r.status
    except Exception as e: return str(e)
for r in recips: print("fund recip",r.public_key,fund(r.public_key))
server=Server("https://horizon-testnet.stellar.org")
amount=10_000_000; parts=split(amount,[5000,3000,2000]); print(parts)
acct=server.load_account(src.public_key)
tb=TransactionBuilder(acct,Network.TESTNET_NETWORK_PASSPHRASE,base_fee=1000)
for r,p in zip(recips,parts):
    tb.append_payment_op(destination=r.public_key,asset=Asset.native(),amount=f"{p/10_000_000:.7f}")
tx=tb.add_text_memo("OrbitSplit 50/30/20").set_timeout(60).build(); tx.sign(src)
resp=server.submit_transaction(tx)
proof={"network":"Stellar testnet","source":src.public_key,"recipients":[r.public_key for r in recips],"weights_bps":[5000,3000,2000],"amount_stroops":amount,"parts_stroops":parts,"tx_hash":resp["hash"],"ledger":resp.get("ledger"),"successful":resp.get("successful"),"explorer":f"https://stellar.expert/explorer/testnet/tx/{resp['hash']}"}
json.dump(proof,open(os.path.join(base,"testnet-proof.json"),"w"),indent=2)
print(json.dumps(proof,indent=2))
