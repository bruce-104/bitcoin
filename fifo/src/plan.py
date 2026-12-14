"""Read the ordered cohorts once for reruns, offline inventory and CSV summaries."""
from pathlib import Path
import shlex
def plan():
    for line in Path(__file__).with_name('series.sh').read_text().splitlines():
        if not line.startswith('run '):continue
        _,tag,mode,*args=shlex.split(line)
        i=next((i for i,x in enumerate(args) if x.startswith('--')),len(args))
        options=dict(zip(args[i::2],args[i+1::2],strict=True))
        count=int(options.get('--blocks',288))
        cache=options.get('--dbcache','default')
        temp=options.get('--condition','cold')
        label=f'{count}-{cache}-{temp}-01' if mode=='replay' else f'{mode}-{temp}'
        for arm in args[:i]:
            yield f'{tag}-{label}-{arm}',options
