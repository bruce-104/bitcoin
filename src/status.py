"""Summarize completed or pending trial endpoints without touching the node."""
from audit import read,res
from pathlib import Path
import sys
for folder in sorted((res/'trials').iterdir()):
    if len(sys.argv)>1 and not any(folder.name.startswith(tag+'-') for tag in sys.argv[1:]):continue
    file=folder/'result.json'
    if not file.exists():file=folder/'state.json'
    if not file.exists():continue
    p=read(file)
    if 'wall_s' not in p:
        print(p['id'],'in progress')
        continue
    d=p['delta']
    print(f"{p['id']:41} {p['wall_s']:7.2f}s  CPU {d['cpu_s']:6.2f}s   reads {d['read_bytes']/1e9:8.3f} GB  guest {d['device_read_bytes']/1e9:8.3f} GB   {d['major']:7d} maj   cache {p['post']['fraction']:5.1%}   {p['utxo']['hash_serialized_3'][:12] if 'utxo' in p else 'check pending'}")
