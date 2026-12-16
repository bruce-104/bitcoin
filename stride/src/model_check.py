"""Reconcile block-level scheduling model with node input counts and trace controls."""
from pathlib import Path
import csv,json
root=Path(__file__).resolve().parents[1]
def rows(path):
    with path.open() as f:return list(csv.DictReader(f))
blocks=json.loads((root.parent/'results/blocks-288.json').read_text())
log=rows(root/'results/blocks.csv')
claims=[{k:int(v) for k,v in r.items()} for r in rows(root/'results/claims.csv')]
assert len(claims)==len(blocks)==288
for b,r in zip(blocks,claims):
    assert r['height']==b['height'] and r['transactions']==b['transactions']
    assert 0<=r['older']<=r['inputs']
    for w in (32,64):
        assert r[f'claims{w}']==(r['inputs']+w-1)//w
        assert r[f'batches{w}']==r[f'claims{w}']+r[f'multi{w}']-r[f'empty{w}']
    assert r['batches64']<=r['batches32']
for row in log:
    c=claims[int(row['height'])-965001]
    assert int(row['inputs'])==c['inputs']+c['same_block']
for n in [36,288]:
    totals={k:sum(r[k] for r in claims[:n]) for k in claims[0] if k!='height'}
    assert totals['older']==(110733 if n==36 else 721013)
    print(n,totals)
grid=rows(root/'results/windows.csv')
assert len(grid)==len({(r['hints_per_window'],r['max_gap_pages']) for r in grid})==80
for r in grid:
    assert int(r['bytes'])==4096*(int(r['initial_pages'])+int(r['additional_pages']))
    if r['max_gap_pages']=='0':assert int(r['bytes'])==5028171776
    if r['hints_per_window']=='1':assert int(r['missing_runs'])==488656
    if r['hints_per_window']=='0':
        for prior in rows(root.parent/'pointcost/results/locality.csv'):
            if prior['blocks_in_batch']=='1' and prior['max_gap_pages']==r['max_gap_pages']:
                assert all(r[k]==v for k,v in prior.items() if k!='blocks_in_batch')
print('Reconciled worker claim model and window controls.')
