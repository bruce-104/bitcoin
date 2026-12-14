"""One-time initialisation in an isolated empty data directory. Never point at a personal node."""
from node import BASE, Node, cmd
from pathlib import Path
import sys, time, json
data=Path(sys.argv[1]).resolve()
with Node(data/'base',sys.argv[2]) as n:
    print(n.args,n.info,flush=True)
    assert n.info['blocks']==0 and n.info['chain']=='main'
    raw=(data/'headers.bin').read_bytes()
    assert len(raw)==966144*80
    n.con.close()
    start=time.monotonic()
    for h in range(n.info['headers']+1,966144,1000):
        batch=[cmd('submitheader',raw[i*80:i*80+80].hex(),i=i) for i in range(h,min(h+1000,966144))]
        reply=n.request(batch)
        if len(reply)!=len(batch) or any(item.get('error') or 'result' not in item for item in reply):
            raise RuntimeError([item for item in reply if item.get('error')][:3])
        if h%50000==1:print('header',h,time.monotonic()-start,flush=True)
    assert n.rpc('getblockchaininfo')['headers']==966143
    assert n.rpc('getblockheader',BASE)['height']==965000
    print('validated headers', time.monotonic()-start,flush=True)
    while not (data/'utxo.dat').exists():time.sleep(1)
    n.con.close()
    start=time.monotonic()
    print('loading snapshot',flush=True)
    info=n.rpc('loadtxoutset',str(data/'utxo.dat'))
    print(info,time.monotonic()-start,flush=True)
    assert n.rpc('getbestblockhash')==BASE and info['coins_loaded']==165734792
    print(n.rpc('getchainstates'),flush=True)
    (data/'load.json').write_text(json.dumps(info,indent=2))
print('clean shutdown',flush=True)
