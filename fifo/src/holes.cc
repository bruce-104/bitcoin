// Counterfactual only. The old mainnet point trace is held fixed.
// Model contiguous missing intervals in a persistent 4 KiB guest cache.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>

struct Event {uint32_t file, off, length, mask;};
struct Table {uint64_t size{}; int calls{}; std::vector<uint8_t> seen;};
int main() {
    int n, n36, n72, n144, n288;
    assert(scanf("%d%d%d%d%d",&n,&n36,&n72,&n144,&n288)==5);
    std::vector<Table> orig(65536);
    int64_t total=0, base=0, holes=0;
    for(int i=0;i<n;++i){
        int file,length;
        assert(scanf("%d%d",&file,&length)==2);
        auto& t=orig.at(file);
        t.size=length;
        int len=(length+4095)/4096,tail=std::min(1025,len);
        t.seen.resize(len);
        std::fill(t.seen.end()-tail,t.seen.end(),1);
        total+=len;
        base+=tail;
        holes+=(len!=tail);
    }
    assert(getchar()=='\n');
    std::vector<Event> trace(n288);
    assert(fread(trace.data(),sizeof(Event),n288,stdin)==size_t(n288));
    puts("gate,width_KiB,blocks,point_bytes,point_spans,remaining_bytes,remaining_spans,total_spans,widened");
    auto simulate=[&](int gate,int kib){
        auto tables=orig;
        int64_t pages=base, spans=0, remaining=holes;
        int wide=0;
        for(int i=0;i<n288;++i){
            auto x=trace[i];
            auto& t=tables[x.file];
            uint64_t length=x.length;
            assert(t.size>=x.off+length);
            if(++t.calls==gate) {
                uint64_t enlarged=std::max(length,std::min(t.size/8,uint64_t(kib)*1024));
                enlarged=std::min(t.size-x.off,enlarged);
                wide+=(enlarged>length);
                length=enlarged;
            }
            bool inside=false;
            const int end=(x.off+length+4095)/4096;
            for(int j=x.off/4096;j<end;++j){
                if(t.seen[j]){inside=false;continue;}
                ++pages;
                spans+=!inside;
                inside=true;
                // Filling an isolated hole removes one run. Filling the middle
                // of a hole splits it. Extending a resident run keeps the count.
                int left=j>0&&!t.seen[j-1];
                int right=j+1<int(t.seen.size())&&!t.seen[j+1];
                remaining+=left+right-1;
                t.seen[j]=1;
            }
            int blocks=i+1==n36?36:i+1==n72?72:i+1==n144?144:i+1==n288?288:0;
            if(blocks)
                printf("%d,%d,%d,%ld,%ld,%ld,%ld,%ld,%d\n",gate,kib,blocks,
                    long(pages*4096),long(spans),long((total-pages)*4096),
                    long(remaining),long(spans+remaining),wide);
        }
    };
    simulate(0,0);
    for(int when:{1,64,256,320,352,384,416,448,480,512,576,640,768,1024,1536})
        for(int kib:{512,1024,1536,2048,2560,3072,3584,4096})
            simulate(when,kib);
}
