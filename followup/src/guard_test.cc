// Isolated Linux test of the selected library with deterministic syscall substitutes.
// Uses the exact archive from the mainnet binary. The wrappers never supply data.
#include <leveldb/env.h>
#include <cassert>
#include <cerrno>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fcntl.h>
#include <memory>
#include <sys/mman.h>
#include <thread>
#include <unistd.h>
#include <vector>
using leveldb::RandomAccessFile;
using leveldb::Slice;

namespace {
thread_local int probes, hints;
thread_local int answer=1;
thread_local int hint_result=0;
thread_local size_t last_range;
size_t page;
std::string bytes;
std::unique_ptr<RandomAccessFile> open_file(const char* path) {
  RandomAccessFile* f = nullptr;
  assert(leveldb::Env::Default()->NewRandomAccessFile(path,&f).ok());
  return std::unique_ptr<RandomAccessFile>(f);
}
void check(RandomAccessFile& f,size_t off) {
  Slice got; char buf[101];
  f.Prefetch(off, sizeof(buf));
  assert(f.Read(off,sizeof(buf),&got,buf).ok());
  assert(got.size()==sizeof(buf));
  assert(!memcmp(bytes.data()+off,got.data(),got.size()));
}
}

extern "C" int __wrap_mincore(void* addr,size_t length,unsigned char* vec) {
  assert(reinterpret_cast<uintptr_t>(addr)%page==0 && length==1);
  ++probes;
  if(answer<0){errno=EAGAIN;return -1;}
  *vec=static_cast<unsigned char>(answer);
  return 0;
}
extern "C" int __wrap_posix_madvise(void* addr,size_t length,int advice) {
  assert(reinterpret_cast<uintptr_t>(addr)%page==0 && length>0);
  assert(advice==POSIX_MADV_WILLNEED);
  ++hints;
  last_range=length;
  return hint_result;
}
int main(int argc,char** argv){
  assert(argc==2);
  page=static_cast<size_t>(sysconf(_SC_PAGESIZE));
  bytes.resize(page*8+211);
  for(size_t i=0;i<bytes.size();++i)bytes[i]=char(i*23%251);
  int fd=open(argv[1],O_RDWR|O_EXCL|O_CREAT,0600);
  assert(fd>=0);
  assert(write(fd,bytes.data(),bytes.size())==static_cast<ssize_t>(bytes.size()));
  close(fd);
#ifdef TEST_RESIDENT
  std::thread([&]{
    auto f=open_file(argv[1]);
    f->Prefetch(bytes.size(),page);
    assert(probes==0 && !hints);
    for(int j=0;j<512;++j)check(*f,page+5);
    assert(probes==8 && hints==448);
    // A cold page must resume ordinary point hints on the same call.
    answer=0;
    hint_result=EINVAL;
    check(*f,2*page-3);
    assert(probes==9 && hints==449 && last_range==page+98);
    f->Prefetch(bytes.size()-1,static_cast<size_t>(-1));
    assert(last_range==211 && hints==450);
    for(int j=2;j<64;++j)check(*f,42);
    assert(hints==512);
    answer=-1;
    check(*f,128);
    assert(hints==513 && probes==10);
    for(int j=1;j<64;++j)check(*f,42);
    answer=1;
    for(int j=0;j<1024;++j)check(*f,2*page);
    assert(probes==26 && hints==576+448);
  }).join();
  puts("PASS hit streak, first cold sample, probe error, hint failure, EOF and re-entry");
#else
  std::thread([&]{
    auto f=open_file(argv[1]);
    f->Prefetch(bytes.size(),page);
    for(int j=0;j<16;++j) check(*f,j*53);
    assert(probes==0 && hints==0);
    answer=-1;
    for(int j=0;j<16;++j) check(*f,page+1);
    assert(probes==1 && !hints);
    answer=0;
    hint_result=EINVAL;
    check(*f,2*page-3);
    assert(probes==2 && hints==1 && last_range==page+98);
    f->Prefetch(bytes.size()-1,static_cast<size_t>(-1));
    assert(last_range==211 && hints==2);
    f->Prefetch(bytes.size()+4096,128);
    assert(hints==2);
    answer=1;
    for(int j=2;j<2048;++j)check(*f,4*page+42);
    assert(hints==2048);
    for(int j=0;j<128;++j)check(*f,5*page+17);
    assert(hints==2048);
  }).join();
  puts("PASS first sample, resident, probe failure, eviction, hint failure, unaligned and EOF, budget expiry");
#endif
  auto f=open_file(argv[1]);
  std::vector<std::thread> pool;
  for(int i=0;i<8;++i)pool.emplace_back([&,i]{
    answer=(i%2==0)?1:0;
    for(int j=0;j<2048;++j)check(*f,(i*127+j*329U)%(bytes.size()-101));
#ifdef TEST_RESIDENT
    assert(probes==32 && hints==(answer?448:2048));
#else
    assert(probes>=127 && probes<=128);
    if(answer)assert(hints==0);else assert(hints>=2032);
#endif
  });
  for(auto& t:pool)t.join();
  puts("PASS eight concurrent readers, independent thread state and matching data");
}
