"""Loopback-only RPC with Core cookie auth. No live peer connections."""
import base64, http.client, json, os, socket, subprocess, time
from pathlib import Path

BASE = '00000000000000000001595977e6000ce56129f5c9b4073e31ccc30b90b97da9'
UTXO = '4a8d794337118c0c615b574f817c7306c687584a537184b8d233df42bf477ec2'
def cmd(method,*parms,i=1):
    return dict(jsonrpc='2.0',id=i,method=method,params=parms)
class Node:
    def __init__(self, datadir, exe, db=64, env=None, extra=(), par=3, limited=False):
        with socket.socket() as s:
            s.bind(('127.0.0.1',0))
            port=s.getsockname()[1]
        self.root=Path(datadir).resolve()
        self.root.mkdir(exist_ok=True,parents=True)
        self.args=[str(Path(exe).resolve()),'-datadir='+str(self.root),'-connect=0','-dnsseed=0','-listen=0','-networkactive=0','-discover=0','-server=1',f'-rpcport={port}','-maxmempool=8',f'-par={par}','-assumevalid=0','-printtoconsole=0','-logtimemicros=1','-persistmempool=0','-debug=leveldb','-debug=bench',*extra]
        if db!='default': self.args.append('-dbcache='+str(db))
        self.start=time.monotonic()
        self.p=subprocess.Popen((['prlimit','--nofile=256:256','--'] if limited else [])+self.args,env=env)
        self.con=http.client.HTTPConnection('127.0.0.1',port,timeout=3600)
        try:
            while self.p.poll() is None and time.monotonic()-self.start<300:
                try:
                    self.auth=base64.b64encode((self.root/'.cookie').read_bytes().strip()).decode()
                    self.info=self.rpc('getblockchaininfo')
                    self.ready=time.monotonic()
                    return
                except (FileNotFoundError,OSError,http.client.HTTPException,RuntimeError):
                    self.con.close()
                    time.sleep(.05)
            raise RuntimeError('node failed, see '+str(self.root/'debug.log'))
        except BaseException:
            if self.p.poll() is None: self.p.terminate(); self.p.wait()
            raise
    def request(self,j):
        self.con.request('POST','/',json.dumps(j,separators=(',',':')),{'Content-Type':'application/json','Authorization':'Basic '+self.auth})
        r=self.con.getresponse()
        ans=r.read()
        if r.status!=200: raise RuntimeError((r.status,ans[:300]))
        return json.loads(ans)
    def rpc(self,method,*parms):
        r=self.request(cmd(method,*parms))
        if r.get('error'): raise RuntimeError(r['error'])
        return r['result']
    def stop(self):
        try:
            self.con.close()
            if self.p.poll() is None: self.rpc('stop')
        finally:
            self.con.close()
            rc=self.p.wait(timeout=600)
            if rc: raise RuntimeError('bitcoind exit '+str(rc))
    def __enter__(self): return self
    def __exit__(self,*_): self.stop()
