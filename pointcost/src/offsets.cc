// Linux mechanism experiment using recorded demand offsets. No Bitcoin execution.
// Only immutable table files are opened, read-only. See offsets.py for timing.
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fcntl.h>
#include <string>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
#include <utility>
#include <vector>
using namespace std;
constexpr int page=4096;
struct Item {uint32_t file, off, bytes, mask;};
struct Table {char *p{}; int size{}; vector<unsigned char> covered;};
struct Range {int file,first,end;};
using Clock=chrono::steady_clock;
int main(int argc,char** argv){
  assert(argc==4 && sysconf(_SC_PAGESIZE)==page);
  const int blocks=atoi(argv[1]),gap=atoi(argv[2]),lead=atoi(argv[3]);
  int files,n;
  assert(scanf("%d %d",&files,&n)==2 && blocks>=0 && gap>=0 && lead>0);
  vector<Table> table(65536);
  vector<Range> tail;
  for(int i=0;i<files;i++){
    int id,bytes;
    char path[4096];
    assert(scanf("%d %d %4095s",&id,&bytes,path)==3);
    const int fd=open(path,O_RDONLY|O_CLOEXEC);
    struct stat s;
    assert(fd>=0 && fstat(fd,&s)==0 && s.st_size==bytes && bytes>0);
    Table &t=table.at(id);
    t.p=static_cast<char*>(mmap(nullptr,bytes,PROT_READ,MAP_SHARED,fd,0));
    assert(t.p!=MAP_FAILED);
    close(fd);
    t.size=bytes;
    int len=(bytes+page-1)/page,first=max(0,len-1025);
    t.covered.resize(len);
    fill(t.covered.begin()+first,t.covered.end(),1);
    tail.push_back({id,first,len});
  }
  int ends[289];
  for(int& v:ends)assert(scanf("%d",&v)==1);
  assert(ends[0]==0 && ends[288]==n && getchar()=='\n');
  vector<Item> trace(n);
  assert(fread(trace.data(),sizeof(Item),n,stdin)==size_t(n));
  int used=0;
  for(auto x:trace){
    if(x.file==1726)continue; // Tiny file created only by daemon startup.
    assert(x.bytes>0 && x.off+x.bytes<=uint32_t(table.at(x.file).size));
    ++used;
  }
  printf("READY %d\n",used);
  fflush(stdout);
  assert(getchar()=='g');
  auto start=Clock::now();
  uint64_t sum=0,head=0,calls=0,submitted_pages=0;
  auto hint=[&](Range r){
    auto &t=table[r.file];
    auto offset=page*r.first,length=min(t.size,page*r.end)-offset;
    assert(length>0 && posix_madvise(t.p+offset,length,POSIX_MADV_WILLNEED)==0);
    calls++;
    submitted_pages+=r.end-r.first;
  };
  // Make the same suffix pages independently available under all policies.
  for(auto r:tail){
    hint(r);
    for(int p=r.first;p<r.end;++p)head+=uint8_t(table[r.file].p[p*page]);
  }
  auto middle=Clock::now();
  auto touch=[&](Item x){
    if(x.file==1726)return;
    auto ptr=table[x.file].p;
    uint32_t end=x.off+x.bytes;
    for(uint32_t k=x.off;k<end;k+=page)sum=sum*33+uint8_t(ptr[k]);
    sum=sum*33+uint8_t(ptr[end-1]);
  };
  vector<pair<int,int>> todo;
  vector<Range> tasks;
  for(int b=0;b<288;b+=max(1,blocks)){
    int lo=ends[b],hi=ends[min(b+max(1,blocks),288)];
#ifdef ORDER_STUDY
    if(blocks==1){
      // Same logical hints as the unsorted control. No resident-page model.
      // Sort only within this block and consume data in the original order.
      todo.clear();
      for(int j=lo;j<hi;++j){
        const auto& x=trace[j];
        if(x.file!=1726)todo.emplace_back(x.file,j);
      }
      sort(todo.begin(),todo.end(),[&](auto a,auto b){
        if(a.first!=b.first)return a.first<b.first;
        return trace[a.second].off<trace[b.second].off;
      });
      for(int i=0;i<int(todo.size());i+=lead){
        const int stop=min(int(todo.size()),i+lead);
        for(int j=i;j<stop;j++){
          auto x=trace[todo[j].second];
          hint({int(x.file),int(x.off/page),int((x.off+x.bytes+page-1)/page)});
        }
        for(int j=i;j<stop;j++){
          auto x=trace[todo[j].second];
          const volatile char* p=table[x.file].p;
          (void)p[x.off];
        }
      }
      for(int j=lo;j<hi;j++)touch(trace[j]);
      continue;
    }
#endif
    if(!blocks){
      for(int i=lo;i<hi;i+=lead){
        for(int j=i;j<min(hi,i+lead);++j){
          auto x=trace[j];
          if(x.file!=1726)hint({int(x.file),int(x.off/page),int((x.off+x.bytes+page-1)/page)});
        }
        for(int j=i;j<min(hi,i+lead);++j)touch(trace[j]);
      }
      continue;
    }
    // Give the planner perfect access to the future data block handles in a
    // group. Its coverage estimate is valid only for this no-eviction test.
    todo.clear();tasks.clear();
    for(int j=lo;j<hi;j++){
      auto x=trace[j];
      if(x.file==1726)continue;
      for(int p=x.off/page;p<int((x.off+x.bytes+page-1)/page);p++)
        if(!table[x.file].covered[p])todo.emplace_back(x.file,p);
    }
    sort(todo.begin(),todo.end());
    for(auto [id,p]:todo){
      auto& a=table[id].covered;
      if(a[p])continue;
      if(!tasks.empty() && tasks.back().file==id && p-tasks.back().end<=gap &&
         all_of(a.begin()+tasks.back().end,a.begin()+p,[](auto v){return !v;})){
        fill(a.begin()+tasks.back().end,a.begin()+p,1);
        tasks.back().end=p+1;
      }else tasks.push_back({id,p,p+1});
      a[p]=1;
    }
    // Touch one demand byte per submitted run before passing the scheduling
    // window. The exact original demand stream is consumed in order below.
    for(size_t i=0;i<tasks.size();i+=lead){
      for(size_t j=i;j<min(tasks.size(),i+lead);j++)hint(tasks[j]);
      for(size_t j=i;j<min(tasks.size(),i+lead);j++){
        const auto &r=tasks[j];
        const volatile char *p=table[r.file].p;
        (void)p[r.first*page];
      }
    }
    for(int j=lo;j<hi;j++)touch(trace[j]);
  }
  auto end=Clock::now();
  using Seconds=chrono::duration<double>;
  printf("DONE %llu %llu %llu %llu %.9f %.9f\n",
    (unsigned long long)sum,(unsigned long long)head,(unsigned long long)calls,
    (unsigned long long)submitted_pages,Seconds(middle-start).count(),Seconds(end-middle).count());
  fflush(stdout);
  assert(getchar()=='q');
}
