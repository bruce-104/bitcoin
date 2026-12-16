#include <unistd.h>
#include <sys/mman.h>
#include <sys/syscall.h>
#include <sys/uio.h>
#include <cstdio>
#include <cassert>
#include <cerrno>
#include <fcntl.h>
int main(int argc,char** argv) {
  assert(argc==2);
  int s=syscall(SYS_pidfd_open,getpid(),0);
  if(s<0){perror("pidfd_open");return 1;}
  int f=open(argv[1],O_RDONLY|O_CLOEXEC);assert(f>=0);
  auto base=(char*)mmap(nullptr,32768,PROT_READ,MAP_SHARED,f,0);assert(base!=MAP_FAILED);
  iovec r[2]={{base,8192},{base+16384,8192}};
  ssize_t n=process_madvise(s,r,2,MADV_WILLNEED,0);
  if(n<0)perror("process_madvise");
  printf("self advised %zd bytes\n",n);
  munmap(base,32768);
  close(f); close(s);
  return n!=16384;
}
