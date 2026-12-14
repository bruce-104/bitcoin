// Diagnostic build only. Uses the same private counters page as count.cc.
#include <cerrno>
#include <cstdint>
#include <cstdlib>
#include <fcntl.h>
#include <sys/mman.h>
#include <unistd.h>
extern "C" int __real_mincore(void*,size_t,unsigned char*);
static uint64_t* counters() {
  int fd=open(std::getenv("F2_TRACE"),O_RDWR|O_CLOEXEC);
  if (fd<0) std::abort();
  void* data=mmap(nullptr,4096,PROT_READ|PROT_WRITE,MAP_SHARED,fd,0);
  close(fd);
  if (data==MAP_FAILED) std::abort();
  return static_cast<uint64_t*>(data);
}
extern "C" int __wrap_mincore(void* addr,size_t len,unsigned char* vec) {
  const int rc=__real_mincore(addr,len,vec);
  const int saved=errno;
  static uint64_t* fields=counters();
  __atomic_fetch_add(fields+6,1,__ATOMIC_RELAXED);
  if(rc)__atomic_fetch_add(fields+7,1,__ATOMIC_RELAXED);
  else if(len && !(*vec & 1))__atomic_fetch_add(fields+8,1,__ATOMIC_RELAXED);
  errno=saved;
  return rc;
}
