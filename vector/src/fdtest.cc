// Deterministic descriptor-lifetime and fallback checks with the native archive.
#include <leveldb/env.h>
#include "util/env_posix_test_helper.h"
#include <cassert>
#include <cerrno>
#include <cstdio>
#include <cstring>
#include <fcntl.h>
#include <memory>
#include <sys/mman.h>
#include <unistd.h>
namespace leveldb {
class EnvPosixTest {
 public:
  static void Set() {
    EnvPosixTestHelper::SetReadOnlyFDLimit(1);
    EnvPosixTestHelper::SetReadOnlyMMapLimit(10);
  }
};
}
static int fd_calls=0, mapped=0, last_fd=-1;
static int answer=0;
extern "C" int __wrap_posix_fadvise(int fd, off_t start, off_t len, int advice){
  assert(advice==POSIX_FADV_WILLNEED && start==4093 && len==101);
  assert(fcntl(fd,F_GETFD)>=0);
  assert((fcntl(fd,F_GETFD)&FD_CLOEXEC)!=0);
  last_fd=fd;
  ++fd_calls;
  return answer;
}
extern "C" int __wrap_posix_madvise(void*, size_t n,int advice){
  assert(n==4194 && advice==POSIX_MADV_WILLNEED);
  ++mapped;
  return EINVAL;
}
int main(int argc,char** argv){
  assert(argc==2 && sysconf(_SC_PAGESIZE)==4096);
  leveldb::EnvPosixTest::Set();
  std::string data(8192,'q');
  int fd=open(argv[1],O_WRONLY|O_CREAT|O_EXCL,0600);
  assert(fd>=0 && write(fd,data.data(),8192)==8192);
  close(fd);
  // Hold a single-page mapping open while every multi-page test below
  // checks that the one descriptor slot is still free.
  std::string tiny=std::string(argv[1])+".small";
  int small=open(tiny.c_str(),O_WRONLY|O_CREAT|O_EXCL,0600);
  assert(small>=0 && write(small,data.data(),4096)==4096);
  close(small);
  leveldb::RandomAccessFile* ptr=nullptr;
  assert(leveldb::Env::Default()->NewRandomAccessFile(tiny,&ptr).ok());
  std::unique_ptr<leveldb::RandomAccessFile> one(ptr);
  char tiny_buf[1];
  leveldb::Slice tiny_data;
  assert(one->Read(4095,1,&tiny_data,tiny_buf).ok() && tiny_data[0]=='q');
  auto open_file=[&]{
    leveldb::RandomAccessFile* f=nullptr;
    assert(leveldb::Env::Default()->NewRandomAccessFile(argv[1],&f).ok());
    return std::unique_ptr<leveldb::RandomAccessFile>(f);
  };
  auto get=[&](auto& f){
    leveldb::Slice got;
    char scratch[101];
    f->Prefetch(4093,101);
    assert(f->Read(4093,101,&got,scratch).ok());
    assert(got.size()==101 && got.data()!=scratch && !memcmp(got.data(),data.data(),101));
  };
  for(int test=0;test<100;test++){
    fd_calls=mapped=answer=0;
    auto a=open_file(),b=open_file();
    a->Prefetch(8192,101);
    a->Prefetch(1,0);
    assert(fd_calls==0 && mapped==0);
    get(a);
    assert(fd_calls==1 && mapped==0);
    get(b);
    assert(fd_calls==1 && mapped==1);
    answer=EINVAL;
    get(a);
    assert(fd_calls==2 && mapped==2);
    a.reset();
    assert(fcntl(last_fd,F_GETFD)==-1 && errno==EBADF);
    answer=0;
    auto c=open_file();
    get(c);
    assert(fd_calls==3 && mapped==2);
  }
  puts("PASS one-page exclusion, close-on-exec flag, descriptor limit, zero length, EOF, advice failure, mapped fallback, release, data and reuse x100");
}
