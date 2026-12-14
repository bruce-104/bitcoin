from pathlib import Path
import struct,gzip,collections,statistics as st,json
p=Path('lab/pointcost/results/replays/capture-288-default-cold-01-pointtrace')
bounds=json.loads((p/'boundaries.json').read_text())
def main():
 files=collections.Counter()
 pages=collections.Counter()
 misses=collections.Counter()
 blocks=collections.Counter()
 hot=0
 hits=0
 prev=set()
 prev_blocks=set()
 first_resident=set()
 nonres=set()
 overlaphot=0
 for i,(f,o,n,m) in enumerate(struct.iter_unpack('=4I',gzip.open(p/'trace.bin.gz','rb').read()),1):
  files[f]+=1
  a=o//4096; k=(o+n+4095)//4096-a
  pages[k]+=1
  misses[k-m.bit_count()]+=1
  blocks[(f,o)]+=1
  for j in range(k):
   key=(f,a+j)
   if key not in prev:
    (first_resident if m>>j&1 else nonres).add(key)
   elif not (m>>j&1):overlaphot+=1
   prev.add(key)
  if i in (bounds[1]-bounds[0],bounds[36]-bounds[0],bounds[144]-bounds[0],bounds[-1]-bounds[0]):
   print(i,'files',len(files),'observations',pages,'new misses',misses,'unique blocks',len(blocks),'unique pages',len(prev),'cold unique',len(nonres),'hot unique',len(first_resident),'repeat miss',overlaphot,'non-target',files[0])
 print('file count min/median/max',min(files.values()),st.median(files.values()),max(files.values()),'most',files.most_common(10))
 print('resident based on file offsets',collections.Counter(p//256 for f,p in first_resident))
 print('miss by MiB',collections.Counter(p//256 for f,p in nonres))
if __name__=='__main__':main()
