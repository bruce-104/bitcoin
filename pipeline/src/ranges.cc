// Replay the earlier diagnostic trace in a persistent cache. Cost units are
// contiguous runs of absent pages. Device merging and splitting are excluded.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <vector>
#include <string>
struct Item {uint32_t file,off,bytes,mask;};
struct State { int n=0; std::vector<uint8_t> ready; };
int main() {
    int files,first,n;
    assert(scanf("%d%d%d",&files,&first,&n)==3);
    std::vector<int> sizes(65536);
    for(int j=0;j<files;++j){
        int k,len;
        assert(scanf("%d%d",&k,&len)==2);
        sizes.at(k)=len;
    }
    assert(getchar()=='\n');
    std::vector<Item> trace(n);
    assert(fread(trace.data(),sizeof(Item),n,stdin)==size_t(n));
    puts("policy,tail_pages,first_at,prefix_pages,blocks,GB,missing_runs,tail_GB,extra_runs");
    auto run=[&](const char* policy,int tail,int when,int width){
        std::vector<State> tables(sizes.size());
        long pages=0,spans=0,bulk=0;
        for(int i=0;i<(int)sizes.size();++i) if(sizes[i]){
            auto& vec=tables[i].ready;
            vec.resize(sizes[i]);
            int t=std::min(tail,sizes[i]);
            std::fill(vec.end()-t,vec.end(),1);
            pages+=t;
        }
        long initial=pages;
        for(int i=0;i<n;++i){
            auto x=trace[i];
            auto& t=tables.at(x.file);
            int a=x.off/4096,b=(x.off+x.bytes+4095)/4096;
            assert(b<=(int)t.ready.size());
            auto issue=[&](int lo,int hi){
                bool missing=false;
                for(int j=lo;j<std::min(hi,(int)t.ready.size());++j){
                    if(!t.ready[j]){
                        ++pages;
                        if(!missing)++spans;
                        t.ready[j]=1;
                        missing=true;
                    } else missing=false;
                }
            };
            if(++t.n==when){
                long before=spans;
                issue(0,std::min(width,int(t.ready.size())/5));
                bulk+=spans-before;
            }
            if(std::string(policy)=="pair"){a&=~1;b=(b+1)&~1;}
            issue(a,b);
            if(i+1==n||i+1==first)
                printf("%s,%d,%d,%d,%d,%.6f,%ld,%.6f,%ld\n",policy,tail,when,width,i+1==n?288:36,4096e-9*pages,spans,4096e-9*initial,bulk);
        }
    };
    for(int tail:{256,320,512,768,1025,1280,1536,1664,1792}){
        run("point",tail,0,0);
        run("pair",tail,0,0);
        for(int when:{1,64,256,512})
            for(int p:{512,640,768,1024,1280,1408})run("prefix",tail,when,p);
    }
}
