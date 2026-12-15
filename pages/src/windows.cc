// Replay fixed guest page intervals. No kernel, time or hardware simulation.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
struct Event{uint32_t id, off, len, mask;};
struct Table {int bytes=0,first=0;std::vector<unsigned char> pages;};
constexpr int page=4096;
int main(){
  int files, n1, n36, n72, n144, n288;
  assert(scanf("%d%d%d%d%d%d",&files,&n1,&n36,&n72,&n144,&n288)==6);
  std::vector<Table> tables(65536);
  for(int i=0;i<files;i++){
    int id, bytes, off;
    assert(scanf("%d%d%d",&id,&bytes,&off)==3);
    auto& t=tables.at(id);
    assert(!t.bytes && off>=0 && off<=bytes);
    t.bytes=bytes;
    t.first=off/page;
    t.pages.resize((bytes+page-1)/page);
  }
  assert(getchar()=='\n');
  std::vector<Event> trace(n288);
  assert(fread(trace.data(),sizeof(Event),n288,stdin)==trace.size());
  puts("window_KiB,policy,blocks,initial_B,read_B,point_spans,missing_B,missing_spans");
  for(int kib:{128,512,2048,4096,8192})for(int policy:{0,1,2}){
    // Cold data faults fetch the window centred on the faulting page.
    // Open upper bounds include the entire metadata suffix on all files.
    const int width=kib*1024/page;
    int64_t count=0, spans=0, missing=0, all=0;
    for(auto& t:tables)if(t.bytes){
      int n=t.pages.size();
      int start=std::max(0,std::min(t.first,n-1-width/2));
      if(policy==2){
        const int suffix=std::min(t.bytes/5,6<<20);
        // The explicit hint replaces the normal footer fault window.
        start=std::min(t.first,(t.bytes-suffix)/page);
      }
      std::fill(t.pages.begin(),t.pages.end(),0);
      std::fill(t.pages.begin()+start,t.pages.end(),1);
      all+=n;
      count+=n-start;
      missing+=(start>0);
    }
    auto initial=count;
    for(int i=0;i<n288;++i){
      const auto& e=trace[i];
      auto& t=tables.at(e.id);
      assert(e.off+e.len<=uint32_t(t.bytes));
      auto& seen=t.pages;
      const int n=seen.size();
      auto fetch=[&](int from,int to){
        bool inside=false;
        for(int j=std::max(0,from);j<std::min(n,to);++j){
          if(seen[j]){inside=false;continue;}
          count++;
          spans+=!inside;
          inside=true;
          missing+=(j>0&&!seen[j-1])+(j+1<n&&!seen[j+1])-1;
          seen[j]=1;
        }
      };
      int lo=e.off/page,hi=(e.off+e.len+page-1)/page;
      if(policy==0){
        for(int j=lo;j<hi;++j)if(!seen[j])fetch(j-width/2,j+width/2);
      }else fetch(lo,hi);
      int block=i+1==n1?1:i+1==n36?36:i+1==n72?72:i+1==n144?144:i+1==n288?288:0;
      if(block)printf("%d,%s,%d,%ld,%ld,%ld,%ld,%ld\n",kib,
          policy==0?"centred":policy==1?"precise":"bulk",block,
          long(initial*page),long(count*page),long(spans),long((all-count)*page),long(missing));
    }
  }
}
