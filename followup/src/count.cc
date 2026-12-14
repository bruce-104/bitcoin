// Linux diagnostics only. Relink the same objects with --wrap=posix_madvise.
// The control skips only POSIX_MADV_WILLNEED. No changes to reads or returned data.
#include <cerrno>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <fcntl.h>
#include <sys/mman.h>
#include <time.h>
#include <unistd.h>

extern "C" int __real_posix_madvise(void*,size_t,int);

namespace {
struct Stats {
  bool skip;
  uint64_t* counts;
  Stats() {
    const char* m=std::getenv("F2_MODE");
    const char* path=std::getenv("F2_TRACE");
    if (!path || !m || (strcmp(m,"on") && strcmp(m,"off"))) std::abort();
    skip=!strcmp(m,"off");
    int fd=open(path,O_RDWR|O_CLOEXEC);
    if (fd<0) std::abort();
    counts=static_cast<uint64_t*>(mmap(nullptr,4096,PROT_READ|PROT_WRITE,MAP_SHARED,fd,0));
    close(fd);
    if (counts==MAP_FAILED) std::abort();
  }
  uint64_t add(int key,uint64_t delta=1) const {
    return __atomic_fetch_add(counts+key,delta,__ATOMIC_RELAXED);
  }
};
uint64_t ns(){
  timespec t{};
  clock_gettime(CLOCK_MONOTONIC,&t);
  return t.tv_sec*1000000000ULL+t.tv_nsec;
}
}
extern "C" int __wrap_posix_madvise(void* p,size_t n,int a) {
  if (a!=POSIX_MADV_WILLNEED) return __real_posix_madvise(p,n,a);
  const int saved=errno;
  static const Stats meter;
  const auto call=meter.add(0);
  meter.add(1,n);
  if (meter.skip) { errno=saved; return 0; }
  meter.add(2);
  // Every 64th hint. Measures return latency only, not completion of storage I/O.
  const bool sample=(call%64)==0;
  const uint64_t start=sample?ns():0;
  const int rc=__real_posix_madvise(p,n,a);
  if(sample){meter.add(4,ns()-start);meter.add(5);}
  if(rc)meter.add(3);
  errno=saved;
  return rc;
}
