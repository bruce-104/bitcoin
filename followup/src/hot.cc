// Synthetic mechanism control. One hot file. No Bitcoin deserialization or disk I/O intended.
#include <leveldb/env.h>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <memory>
#include <random>
#include <sys/resource.h>
#include <time.h>
#include <vector>
static uint64_t ns(clockid_t clock) {
  timespec t{}; assert(clock_gettime(clock,&t)==0);
  return t.tv_sec*1000000000ULL+t.tv_nsec;
}
int main(int argc,char** argv) {
  assert(argc==4);
  bool first=std::atoi(argv[3])%2;
  constexpr size_t size=32U<<20, len=4101;
  std::mt19937 rng(153747);
  std::vector<size_t> points(1<<18);
  for(auto& off:points) off=rng()%(size-len);
  leveldb::RandomAccessFile* f=nullptr;
  assert(leveldb::Env::Default()->NewRandomAccessFile(argv[1],&f).ok());
  std::unique_ptr<leveldb::RandomAccessFile> holder(f);
  leveldb::Slice s;
  char buf[len];
  unsigned checksum=0;
  for(size_t i=0;i<size;i+=4096){
    assert(f->Read(i,1,&s,buf).ok() && s.data()!=buf);
    checksum+=static_cast<unsigned char>(*s.data());
  }
  for(bool advise:{first,!first}){
    unsigned sum=checksum;
    rusage a{},b{};
    assert(getrusage(RUSAGE_THREAD,&a)==0);
    const auto begin=ns(CLOCK_MONOTONIC),cpu=ns(CLOCK_THREAD_CPUTIME_ID);
    for(const auto offset:points){
      if(advise) f->Prefetch(offset,len);
      assert(f->Read(offset,len,&s,buf).ok());
      sum=sum*33U+static_cast<unsigned char>(s.data()[0])+static_cast<unsigned char>(s.data()[len-1]);
    }
    const auto elapsed_cpu=ns(CLOCK_THREAD_CPUTIME_ID)-cpu,elapsed=ns(CLOCK_MONOTONIC)-begin;
    assert(getrusage(RUSAGE_THREAD,&b)==0);
    printf("%s,%s,%d,%zu,%llu,%llu,%ld,%ld,%u\n",argv[2],argv[3],int(advise),points.size(),
           (unsigned long long)elapsed_cpu,(unsigned long long)elapsed,
           b.ru_majflt-a.ru_majflt,b.ru_inblock-a.ru_inblock,sum);
  }
}
