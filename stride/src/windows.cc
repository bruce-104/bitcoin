// What can a perfectly informed scheduler merge? Sort every batch by file and
// offset. Cache demand pages forever. At most 'gap' unused pages may be read
// to bridge two ranges. Do not count resident pages as bridgeable gaps.
// This does not assume that Bitcoin Core could obtain future handles for free.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <utility>
#include <vector>
using namespace std;
struct Hint {uint32_t file, off, bytes, mask;};
int main(){
  int files, n36, n;
  if(scanf("%d %d %d",&files,&n36,&n)!=3)return 1;
  vector<vector<unsigned char>> start(65536);
  int base=0;
  for(int i=0;i<files;i++){
    int id,len;
    if(scanf("%d %d",&id,&len)!=2)return 2;
    start.at(id).resize(len);
    const int tail=min(1025,len);
    fill(start[id].end()-tail,start[id].end(),1);
    base+=tail;
  }
  vector<int> bounds(289);
  for(int &v:bounds)if(scanf("%d",&v)!=1)return 3;
  assert(bounds[0]==0 && bounds[36]==n36 && bounds.back()==n);
  const int sep=getchar();assert(sep=='\n');
  vector<Hint> h(n);
  if(int(fread(h.data(),sizeof(Hint),n,stdin))!=n)return 4;
  puts("hints_per_window,max_gap_pages,blocks,initial_pages,additional_pages,bytes,missing_runs,non_demand_pages_at_issue");
  for(const int batch:{1,16,32,64,128,256,512,1024,4096,0})for(const int gap:{0,4,16,64,128,256,512,1024}){
    auto cache=start;
    int runs=0,pages=0,extra=0;
    vector<pair<int,int>> todo;
    // Never cross a block boundary. Zero allows the entire current block.
    for(int block=0;block<288;++block){
      const int width=batch ? batch : n;
      for(int first=bounds[block];first<bounds[block+1];first+=width){
        todo.clear();
        for(int i=first;i<min(first+width,bounds[block+1]);++i){
          const auto &x=h[i];
          for(int p=x.off/4096;p<int((x.off+x.bytes+4095)/4096);++p){
            if(!cache.at(x.file).at(p))todo.emplace_back(x.file,p);
          }
        }
        sort(todo.begin(),todo.end());
        int last_file=-1,last=-1;
        for(auto [f,p]:todo){
          auto& a=cache[f];
          if(a[p])continue;
          if(f==last_file && p-last<=gap+1 &&
             all_of(a.begin()+last+1,a.begin()+p,[](auto c){return !c;})){
            fill(a.begin()+last+1,a.begin()+p,1);
            extra+=p-last-1;
            pages+=p-last-1;
          }else ++runs;
          a[p]=1;
          ++pages;
          last=p;
          last_file=f;
        }
      }
    }
    printf("%d,%d,288,%d,%d,%lld,%d,%d\n",batch,gap,base,pages,4096LL*(pages+base),runs,extra);
  }
}
