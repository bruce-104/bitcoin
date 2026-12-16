// Replay real mainnet offsets against the native LevelDB file implementations.
// Only immutable tables are opened, without a database or writer.
#include <leveldb/env.h>
#include <algorithm>
#include <array>
#include <atomic>
#include <barrier>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <memory>
#include <thread>
#include <vector>
#include <unistd.h>
using namespace leveldb;
struct Item {uint32_t file, off, bytes, mask;};
int main(int argc,char** argv){
  assert(argc==2 && sysconf(_SC_PAGESIZE)==4096);
  const int workers=atoi(argv[1]);
  assert(workers==1 || workers==4);
  int count,n;
  assert(scanf("%d %d",&count,&n)==2 && count==331);
  std::vector<std::unique_ptr<RandomAccessFile>> files(65536);
  std::vector<unsigned> sizes(65536);
  std::vector<int> ids;
  for(int i=0;i<count;++i){
    int id;
    unsigned size;
    char path[4096];
    assert(scanf("%d %u %4095s",&id,&size,path)==3);
    RandomAccessFile* f=nullptr;
    assert(Env::Default()->NewRandomAccessFile(path,&f).ok());
    assert(!files.at(id));
    files[id].reset(f);
    sizes[id]=size;
    ids.push_back(id);
  }
  std::array<int,289> bounds;
  for(auto& v:bounds)assert(scanf("%d",&v)==1);
  assert(bounds.front()==0 && bounds.back()==n && getchar()=='\n');
  std::vector<Item> trace(n);
  assert(fread(trace.data(),sizeof(Item),n,stdin)==size_t(n));
  unsigned used=0;
  for(const auto& x:trace){
    if(x.file==1726)continue;
    assert(files.at(x.file) && x.bytes && x.bytes<=65536 && uint64_t(x.off)+x.bytes<=sizes[x.file]);
    ++used;
  }
  assert(used==721013);
  // Common setup outside the clock. Touch every suffix page after an exact hint.
  std::vector<char> buf(1025*4096);
  uint64_t tail=0;
  for(int id:ids) {
    auto& f=files[id];
    const int len=sizes[id];
    int start=std::max(0,(len+4095)/4096-1025)*4096;
    f->Prefetch(start,len-start);
    Slice s;
    assert(f->Read(start,len-start,&s,buf.data()).ok() && s.size()==size_t(len-start));
    for(size_t i=0;i<s.size();i+=4096)tail=tail*33+uint8_t(s[i]);
  }
  printf("READY %u %llu\n",used,(unsigned long long)tail);
  fflush(stdout);
  for(;;){
    int mode=getchar();
    if(mode=='q')return 0;
    assert(mode=='h' || mode=='n');
    std::vector<uint64_t> values(n);
    std::atomic<int> next{0};
    std::barrier gate(workers,[&]() noexcept {next.store(0,std::memory_order_relaxed);});
    std::vector<std::thread> pool;
    for(int k=0;k<workers;++k)pool.emplace_back([&]{
      std::array<char,65536> scratch;
      for(int b=0;b<288;++b){
        for(;;){
          const int lo=bounds[b]+next.fetch_add(32,std::memory_order_relaxed);
          if(lo>=bounds[b+1])break;
          const int hi=std::min(lo+32,bounds[b+1]);
          if(mode=='h')for(int i=lo;i<hi;++i){
            const Item& x=trace[i];
            if(x.file!=1726)files[x.file]->Prefetch(x.off,x.bytes);
          }
          for(int i=lo;i<hi;++i){
            const Item& x=trace[i];
            if(x.file==1726)continue;
            Slice s;
            assert(files[x.file]->Read(x.off,x.bytes,&s,scratch.data()).ok());
            assert(s.size()==x.bytes && s.data()!=scratch.data());
            uint64_t sum=1;
            for(unsigned j=0;j<x.bytes;j+=4096)sum=sum*33+uint8_t(s[j]);
            values[i]=sum*33+uint8_t(s[x.bytes-1]);
          }
        }
        gate.arrive_and_wait();
      }
    });
    for(auto& t:pool)t.join();
    uint64_t checked=0;
    for(auto v:values)checked=checked*33+v;
    printf("DONE %llu\n",(unsigned long long)checked);
    fflush(stdout);
  }
}
