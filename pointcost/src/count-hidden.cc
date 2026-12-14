// Diagnostic only. Wrap the real advice syscall in a separate link of db_test.
#include <atomic>
#include <cstdio>
#include <sys/mman.h>
namespace {
struct Report {
  std::atomic<unsigned> hints{0};
  ~Report(){std::fprintf(stderr,"mapped hints across the entire process %u\n",hints.load());}
} report;
}
extern "C" int __real_posix_madvise(void*,size_t,int);
extern "C" int __wrap_posix_madvise(void* ptr,size_t n,int mode){
  ++report.hints;
  return __real_posix_madvise(ptr,n,mode);
}
