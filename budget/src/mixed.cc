// Test-only driver. Run in a child with prlimit. Compare the native LevelDB
// readers on the same mapped and non-mapped workload under genuine FD limits.
#include <leveldb/env.h>
#include "util/env_posix_test_helper.h"
#include <cassert>
#include <cstdarg>
#include <cstdio>
#include <cstring>
#include <cstdint>
#include <memory>
#include <vector>
#include <chrono>
#include <fcntl.h>
#include <unistd.h>
#include <sys/mman.h>
#include <sys/resource.h>

namespace leveldb {
class EnvPosixTest {
 public:
  static void Set() { EnvPosixTestHelper::SetReadOnlyMMapLimit(128); }
};
}
using namespace leveldb;
static unsigned long opens, fadvice, madvice;
extern "C" int __real_open(const char*,int,...);
extern "C" int __wrap_open(const char* name,int flags,...) {
  ++opens;
  if ((flags & O_CREAT)!=0) {
    va_list args;
    va_start(args,flags);
    int mode=va_arg(args,int);
    va_end(args);
    return __real_open(name,flags,mode);
  }
  return __real_open(name,flags);
}
extern "C" int __real_posix_fadvise(int,off_t,off_t,int);
extern "C" int __wrap_posix_fadvise(int fd,off_t start,off_t n,int mode) {
  ++fadvice;
  assert(mode==POSIX_FADV_WILLNEED);
  return __real_posix_fadvise(fd,start,n,mode);
}
extern "C" int __real_posix_madvise(void*,size_t,int);
extern "C" int __wrap_posix_madvise(void* p,size_t n,int mode) {
  ++madvice;
  assert(mode==POSIX_MADV_WILLNEED);
  return __real_posix_madvise(p,n,mode);
}
static int count_open() {
  int n=0;
  for (int i=0;i<16384;++i)n+=fcntl(i,F_GETFD)>=0;
  return n;
}
static double seconds(timeval t){return t.tv_sec+t.tv_usec*1e-6;}
int main(int argc,char** argv) {
  assert(argc==4);
  rlimit r{};
  assert(getrlimit(RLIMIT_NOFILE,&r)==0);
  const int limit=r.rlim_cur, expected=atoi(argv[2]);
  assert(limit==atoi(argv[3]));
  EnvPosixTest::Set();
  auto env=Env::Default();
  const int before=count_open();
  std::vector<std::unique_ptr<RandomAccessFile>> files;
  for(int i=0;i<192;++i) {
    RandomAccessFile* f=nullptr;
    assert(env->NewRandomAccessFile(std::string(argv[1])+"/"+std::to_string(i),&f).ok());
    files.emplace_back(f);
  }
  const int held=count_open()-before;
  const int ordinary=std::min(64,limit/5-expected);
  assert(held==ordinary+expected);
  auto check=[&](int i,int j) {
    char buf[64];
    Slice s;
    size_t pos=4050+(j%32);
    if(i<128)files[i]->Prefetch(pos,sizeof(buf));
    assert(files[i]->Read(pos,sizeof(buf),&s,buf).ok());
    assert(s.size()==sizeof(buf) && (s.data()!=buf)==(i<128));
    assert(uint8_t(s[0])==i && uint8_t(s[63])==i);
  };
  for(int i=0;i<192;++i)check(i,0);
  assert(fadvice==unsigned(expected) && madvice==128-fadvice);
  unsigned long warm_fd=fadvice, warm_map=madvice;
  opens=0;
  rusage a{},b{};
  constexpr unsigned rounds=2000;
  assert(getrusage(RUSAGE_SELF,&a)==0);
  auto t=std::chrono::steady_clock::now();
  for(unsigned j=0;j<rounds;++j)
    for(int i=128;i<192;++i)check(i,j);
  double elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count();
  assert(getrusage(RUSAGE_SELF,&b)==0);
  const unsigned long reopens=opens;
  assert(reopens==(64-ordinary)*rounds);
  files.clear();
  assert(count_open()==before);
  printf("%d,%lu,%lu,%d,%d,%u,%lu,%.9f,%.9f,%.9f\n",limit,warm_fd,warm_map,ordinary,held,
         64*rounds,reopens,elapsed,seconds(b.ru_utime)-seconds(a.ru_utime),seconds(b.ru_stime)-seconds(a.ru_stime));
}
