"""Separate shutdown and verifier records. Check the overlap before counting recovery."""
from pathlib import Path
import csv,gzip,json,re,sys
out=Path(__file__).resolve().parents[1]/'results'
records=[]
for folder in sorted((out/'replays').glob('*-288-*')):
    if '--partial' in sys.argv and not (folder/'result.json').exists():continue
    state=json.loads((folder/'result.json').read_text())
    log=gzip.decompress((folder/'debug.log.gz').read_bytes()).decode()
    lines=''.join(s for s in log.splitlines(keepends=True) if '[leveldb]' in s)
    combined=(folder/'restart-leveldb.log').read_text()
    assert combined.startswith(lines)
    stock=combined[len(lines):]
    assert 'Recovering log' in stock
    def logs(text,action):
        return ' '.join(re.findall(action+r' #(17\d\d)\b',text))
    records.append(dict(run=folder.name,db_change_B=state['db_end']-state['db_start'],
        removed_by_test=logs(lines,'Delete type=0'),recovered_by_stock=logs(stock,'Recovering log'),
        removed_by_stock=logs(stock,'Delete type=0'),observed_restart_compactions=stock.count('Compacted '),
        start_s=state['startup_s'],stop_s=state['stop_s'],stock_restart_s=state['restart_s'],
        stock_hash_s=state['hash_s'],scan_batch_flushes=state['transition']['work']['batch_flushes'],
        scan_flush_B=state['transition']['work']['flush_bytes']))
if '--partial' not in sys.argv:assert len(records)==6
with (out/'shutdown.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(records[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(records)
print('Checked stock-reader LevelDB log excerpts against',len(records),'original shutdown logs.')
