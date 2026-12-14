// Linux-only test. Intercept only the optional hint, never the data read.
#include <leveldb/env.h>
#include <algorithm>
#include <atomic>
#include <cassert>
#include <cerrno>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <fcntl.h>
#include <limits>
#include <memory>
#include <sys/mman.h>
#include <thread>
#include <unistd.h>
#include <vector>
using leveldb::RandomAccessFile;
using leveldb::Slice;

namespace {
size_t page;
std::string data;
std::atomic<unsigned> hints{0}, widened{0};
thread_local uintptr_t address;
thread_local size_t span;
std::unique_ptr<RandomAccessFile> open_file(const char* path) {
  RandomAccessFile* f=nullptr;
  assert(leveldb::Env::Default()->NewRandomAccessFile(path,&f).ok());
  return std::unique_ptr<RandomAccessFile>(f);
}
const char* read(RandomAccessFile& f, size_t off){
  Slice got;
  char scratch[101];
  assert(f.Read(off,sizeof scratch,&got,scratch).ok());
  assert(got.data()!=scratch && got.size()==sizeof scratch);
  assert(!memcmp(got.data(),data.data()+off,got.size()));
  return got.data()-off;
}
}
// Every hint fails deliberately. The hint must never be needed for the result.
extern "C" int __wrap_posix_madvise(void* addr, size_t n, int advice){
  assert(advice==POSIX_MADV_WILLNEED && n>0);
  address=reinterpret_cast<uintptr_t>(addr);
  span=n;
  assert(address%page==0);
  ++hints;
  if(n>4*page)++widened;
  return EINVAL;
}
int main(int argc,char**argv) {
  assert(argc==3);
  std::string policy(argv[2]);
  bool pairs=policy=="pairs";
  size_t target=policy=="defer"?512:1;
  page=static_cast<size_t>(sysconf(_SC_PAGESIZE));
  for(size_t sz:{(32UL<<20)+211,(1UL<<20)+211}){
    data.resize(sz);
    for(size_t i=0;i<sz;i++)data[i]=char(i*23%251);
    std::string path=std::string(argv[1])+std::to_string(sz);
    int fd=open(path.c_str(),O_RDWR|O_EXCL|O_CREAT,0600);
    assert(fd>=0);
    assert(write(fd,data.data(),sz)==static_cast<ssize_t>(sz));
    close(fd);
    auto f=open_file(path.c_str());
    uintptr_t base=reinterpret_cast<uintptr_t>(read(*f,0));
    assert(base%page==0);
    hints=0;
    f->Prefetch(sz,page);
    f->Prefetch(UINT64_MAX,128);
    assert(hints==0);
    for(unsigned i=1;i<1025;i++){
      size_t off=page*2-3,n=101,unit=page*(pairs?2:1);
      f->Prefetch(off,n);
      size_t goal=policy=="once"?std::min(sz/16,2UL<<20):std::min(sz/8,3UL<<20);
      if(!pairs && i==target)n=goal;
      size_t stop=pairs?(off+n+unit-1)/unit*unit:off+n;
      assert(hints==i && address==base+off/unit*unit && span==stop-off/unit*unit);
      read(*f,off);
    }
    f->Prefetch(sz-1,std::numeric_limits<size_t>::max());
    assert(hints==1025 && address+span==base+sz);
    // Force the only speculative hint to straddle EOF.
    f=open_file(path.c_str());
    base=reinterpret_cast<uintptr_t>(read(*f,0));
    for(size_t i=0;i<target;i++)f->Prefetch(sz-102,101);
    assert(address+span==base+sz);
    read(*f,sz-102);
    // A fresh mapping is eligible again. All threads race for the same one.
    f=open_file(path.c_str());
    hints=widened=0;
    std::vector<std::thread> threads;
    for(int t=0;t<8;t++)threads.emplace_back([&,t]{
      for(int j=0;j<1024;j++){
        size_t off=(127*t+329*j)%(sz/4);
        f->Prefetch(off,101);
        read(*f,off);
      }
    });
    for(auto& t:threads)t.join();
    assert(hints==8192 && widened==unsigned(!pairs));
    printf("PASS %s size=%zu unaligned, EOF, oversized length, failed advice, re-open, 8 readers and correct data\n",argv[2],sz);
  }
}
