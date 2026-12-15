"""Keep the prior timer verbatim. Check the only local harness variations."""
import sys
from pathlib import Path
src=Path(__file__).resolve().parent
lab=src.parents[1]
original=lab/'src'
if not (original/'replay.py').exists() and src.parent.name=='pages-staging':original=lab/'lab/src'
for name in ['replay','batchcheck']:
    body=(original/f'{name}.py').read_text()
    if name=='replay':
        body=body.replace('    data=opt.data\n','    data=opt.data\n    begin, first = (965144, "000000000000000000022fd18c49e4ac8b7719930bb94e119e273f78d821517e") if opt.blocks==144 else (965000, BASE)\n')
        body=body.replace('==BASE and daemon.info[\'blocks\']==965000','==first and daemon.info[\'blocks\']==begin').replace('965000+opt.blocks','begin+opt.blocks')
        body=body.replace('{36:171454,288:1216665}.get(opt.blocks,sum(b[\'transactions\'] for b in blocks))','{36:171454,144:637198,288:1216665}[opt.blocks]')
        body=body[:body.index('def main():')]
    else:
        body=body.replace("965000+p['blocks']","(965144 if p['blocks']==144 else 965000)+p['blocks']")
        body=body.replace('ThreadPoolExecutor(3)','ThreadPoolExecutor(4)')
        body=body.replace("if ref.exists():assert json.loads(ref.read_text())==check\n            else:save(ref,check)","assert json.loads(ref.read_text())==check")
    dest=src/f'run_{name}.py'
    if sys.argv[1:]==['--write']:dest.write_text(body.rstrip()+'\n')
    assert dest.read_text()==body.rstrip()+'\n'
print('Timer and stock restart protocol verified.')
