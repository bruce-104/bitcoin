"""Extend the upstream regtest for a 35-input spend and a subsequent repair.

Only the two test framework nodes use these database files. They are newly
created under a random test directory. No benchmark node uses this path.
"""
from pathlib import Path
import os,subprocess as sp,sys,tempfile
if not __debug__:raise RuntimeError('Assertions required')
project=Path(__file__).resolve().parents[1]
functional=Path('pages-core/test/functional').resolve()
source=(functional/'feature_utxo_abort_on_error.py').read_text()
assert (Path('pages-build/bin/bitcoind').read_bytes()==Path('pbulk/bin/bitcoind').read_bytes())
with tempfile.TemporaryDirectory(dir='tmp') as tmp:
    path=Path(tmp).resolve()
    for index in [0,11,12,23,34]:
        test=source.replace('COINBASE_MATURITY + 1','COINBASE_MATURITY + 35').replace('COINBASE_MATURITY + 2','COINBASE_MATURITY + 36')
        test=test.replace('self.num_nodes = 2','self.num_nodes = 2\n        self.extra_args = [["-prevoutfetchthreads=2"], []]')
        test=test.replace("coinbase_txid = node0.getblock(node0.getblockhash(1))['tx'][0]",
            f"""coinbases = [node0.getblock(node0.getblockhash(h))['tx'][0] for h in range(1, 36)]
        coinbase_txid = coinbases[{index}]
        self.log.info("Testing 35 inputs at index {index}")""")
        first=test.index('        utxo = wallet0.get_utxo(')
        last=test.index('        self.log.info("Sync node1',first)
        test=test[:first]+"""        coins = [wallet0.get_utxo(txid=t, vout=0, mark_as_spent=False) for t in coinbases]
        spend_tx_hex = wallet0.create_self_transfer_multi(utxos_to_spend=coins, fee_per_output=50000)['hex']
        assert_equal(len(node0.decoderawtransaction(spend_tx_hex)['vin']),35)

"""+test[last:]
        end=test.index("if __name__ ==")
        test=test[:end]+"""        self.stop_node(0)
        with plyvel.DB(chainstate_path, create_if_missing=False, compression=None) as db:
            db.put(coin_key, existing_value, sync=True)
        self.start_node(0)
        node0.submitblock(node1.getblock(spending_block_hash, 0))
        self.wait_until(lambda: node0.getbestblockhash() == spending_block_hash)
        assert_equal(node0.gettxoutsetinfo()['hash_serialized_3'], node1.gettxoutsetinfo()['hash_serialized_3'])
        self.log.info("Restored coin, accepted spending block and matched full UTXO hashes")


"""+test[end:]
        assert 'expected_ret_code=-6' in test and 'unexpected_msgs=["bad-txns-inputs-missingorspent"]' in test
        file=path/'feature_grouped_abort.py'
        file.write_text(test)
        env=dict(os.environ,PYTHONPATH=str(functional)+os.pathsep+os.environ.get('PYTHONPATH',''))
        dest=project/'results/tests'/f'bad-coin-{index}.log'
        with dest.open('w') as log:
            sp.run([sys.executable,file,'--configfile='+str(Path('pages-build/test/config.ini').resolve()),
                    '--tmpdir='+str(path/f'case{index}'),'--cachedir='+str(path/'cache'),
                    '--timeout-factor=4','--randomseed=4712510583798965244'],env=env,stdout=log,
                    stderr=sp.STDOUT,timeout=240,check=True)
        print('passed',index,flush=True)
