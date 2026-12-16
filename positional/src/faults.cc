// Test binary only. Exercise the production archive with link-time syscall wrappers.
#include "leveldb/env.h"
#include "leveldb/table.h"
#include "leveldb/table_builder.h"
#include "table/format.h"
#include "util/env_posix_test_helper.h"
#include <atomic>
#include <cassert>
#include <cerrno>
#include <cstdint>
#include <cstring>
#include <fcntl.h>
#include <filesystem>
#include <iostream>
#include <memory>
#include <string>
#include <sys/mman.h>
#include <thread>
#include <unistd.h>
#include <vector>

namespace leveldb {
class EnvPosixTest {
 public:
  static void limits(int maps) {
    EnvPosixTestHelper::SetReadOnlyMMapLimit(maps);
    EnvPosixTestHelper::SetReadOnlyFDLimit(1);
  }
};
}
using namespace leveldb;
namespace {
std::atomic<int> preads{},advice{},mapped{},issue{},lastfd{-1};
enum Fault { None, Interrupt, Error, Short, Damaged, NoAdvice, NoHint };
std::string key(int i){return std::to_string(1000000+i);}
std::string value(int i){return std::string(176,char(i%227));}
size_t fdcount(){
  size_t n=0;
  for(const auto& f:std::filesystem::directory_iterator("/proc/self/fd")){(void)f;n++;}
  return n;
}
}
extern "C" int __real_posix_fadvise(int,off_t,off_t,int);
extern "C" int __real_posix_madvise(void*,size_t,int);
extern "C" ssize_t __real_pread(int,void*,size_t,off_t);
extern "C" int __wrap_posix_fadvise(int f,off_t off,off_t n,int kind){
  assert(kind==POSIX_FADV_RANDOM && off==0 && n==0);
  advice++;
  if(issue==NoAdvice)return EINVAL;
  lastfd=f;
  return __real_posix_fadvise(f,off,n,kind);
}
extern "C" int __wrap_posix_madvise(void* p,size_t n,int kind){
  assert(kind==POSIX_MADV_WILLNEED && n>0);
  mapped++;
  if(issue==NoHint)return EINVAL;
  return __real_posix_madvise(p,n,kind);
}
extern "C" ssize_t __wrap_pread(int f,void* buf,size_t n,off_t off){
  preads++;
  if(issue==Interrupt){issue=None;errno=EINTR;return -1;}
  if(issue==Error){errno=EIO;return -1;}
  auto count=__real_pread(f,buf,n,off);
  if(issue==Short && count>0)return count-1;
  if(issue==Damaged && count>0)static_cast<char*>(buf)[0]^=1;
  return count;
}
int main(int argc,char**argv) {
  assert(argc==4);
  const bool keep=std::string(argv[2])=="rkeep";
  const bool maps=std::stoi(argv[3])!=0;
  EnvPosixTest::limits(maps?32:0);
  Env* env=Env::Default();
  Options opts;
  opts.compression=kNoCompression;
  opts.paranoid_checks=true;
  std::string path=argv[1];
  WritableFile* out;
  assert(env->NewWritableFile(path,&out).ok());
  TableBuilder writer(opts,out);
  for(int i=0;i<4096;i++)writer.Add(key(i),value(i));
  assert(writer.Finish().ok()&&out->Close().ok());
  delete out;
  auto len=writer.FileSize();
  const auto baseline=fdcount();
  auto openfile=[&](){
    RandomAccessFile* r=nullptr;
    assert(env->NewRandomAccessFile(path,&r).ok());
    return std::unique_ptr<RandomAccessFile>(r);
  };
  if(maps){
    const std::string small=path+".single";
    assert(WriteStringToFile(env,std::string(sysconf(_SC_PAGESIZE),'a'),small).ok());
    RandomAccessFile* tiny=nullptr;
    assert(env->NewRandomAccessFile(small,&tiny).ok());
    assert(fdcount()==baseline && advice==0);
    delete tiny;
    assert(env->DeleteFile(small).ok());
  }
  auto a=openfile();
  if(std::string(argv[2])=="fallback" && maps){
    assert(fdcount()==baseline && advice==0);
    char bytes[128];
    bool allow=true;
    Slice v,w;
    assert(a->ReadPoint(0,128,&v,bytes,&allow).ok() && v.size()==128);
    assert(a->Read(0,128,&w,bytes).ok() && w==v && v.data()!=bytes && allow);
    Table* raw;
    assert(Table::Open(opts,a.get(),len,&raw).ok());
    std::unique_ptr<Table> table(raw);
    ReadOptions ro;
    ro.verify_checksums=true;
    std::unique_ptr<Iterator> it(table->NewIterator(ro));
    it->SeekToFirst();
    for(int i=0;i<4096;i++){assert(it->Valid()&&it->key()==key(i)&&it->value()==value(i));it->Next();}
    assert(!it->Valid()&&it->status().ok());
    it.reset();table.reset();a.reset();
    assert(!advice&&!mapped&&!preads&&fdcount()==baseline);
    assert(env->DeleteFile(path).ok());
    std::cout<<"PASS fallback ordinary mapped point and walk, no retained descriptor or advice\n";
    return 0;
  }
  assert(fdcount()==baseline+1);
  char scratch[128];
  Slice normal;
  assert(a->Read(0,128,&normal,scratch).ok());
  std::string expected=normal.ToString();
  assert((normal.data()!=scratch)==maps);
  if(!maps) {
    bool allow=true;
    Slice v;
    assert(a->ReadPoint(0,128,&v,scratch,&allow).ok()&&v==expected&&allow);
    assert(advice==0&&mapped==0&&preads==2);
    a.reset();
    assert(fdcount()==baseline);
    std::cout<<"PASS "<<argv[2]<<" unmapped fallback\n";
    return 0;
  }
  assert(advice==1&&preads==0&&mapped==0);
  const int fd=lastfd;
  assert(fd>=0 && fcntl(fd,F_GETFD)!=-1);
#if HAVE_O_CLOEXEC
  assert(fcntl(fd,F_GETFD)&FD_CLOEXEC);
#endif
  // A second mapping is legal even after the sole descriptor token was taken.
  auto b=openfile();
  assert(fdcount()==baseline+1 && advice==1);
  bool allow=true;
  Slice copy;
  issue=NoHint;
  assert(b->ReadPoint(0,128,&copy,scratch,&allow).ok() && copy==expected);
  assert(copy.data()!=scratch && mapped==1 && preads==0 && allow);
  issue=Interrupt;
  assert(a->ReadPoint(0,128,&copy,scratch,&allow).ok() && copy==expected);
  assert(copy.data()==scratch && preads==2 && allow==keep);
  assert(!a->ReadPoint(len-1,2,&copy,scratch,&allow).ok()&&copy.empty());
  assert(!a->ReadPoint(UINT64_MAX,3,&copy,scratch,&allow).ok()&&copy.empty());
  assert(preads==2);
  issue=None;
  // Table initialization and walks use the mapped reader without point hints.
  Table* raw;
  assert(Table::Open(opts,a.get(),len,&raw).ok());
  std::unique_ptr<Table> table(raw);
  ReadOptions ro;
  ro.verify_checksums=true;
  {
    std::unique_ptr<Iterator> it(table->NewIterator(ro));
    it->SeekToFirst();
    for(int i=0;i<4096;i++){assert(it->Valid()&&it->key()==key(i)&&it->value()==value(i));it->Next();}
    assert(!it->Valid()&&it->status().ok());
    it->SeekToLast();
    for(int i=4095;i>=0;i--){assert(it->Valid()&&it->key()==key(i));it->Prev();}
    assert(!it->Valid()&&it->status().ok());
  }
  assert(preads==2&&mapped==1);
  table.reset();
  // Decode the real index handle and use it to exercise the common validator.
  Footer foot;
  Slice trailer;
  char footer[Footer::kEncodedLength];
  assert(a->Read(len-sizeof(footer),sizeof(footer),&trailer,footer).ok());
  assert(foot.DecodeFrom(&trailer).ok());
  for(auto fault:{Error,Short,Damaged,None}){
    issue=fault;
    BlockContents data;
    auto s=ReadBlock(a.get(),ro,foot.index_handle(),&data,true);
    if(fault==Error)assert(s.IsIOError());
    else if(fault!=None)assert(s.IsCorruption());
    else{
      assert(s.ok()&&data.heap_allocated&&data.cachable==keep);
      delete[] data.data.data();
    }
  }
  assert(mapped==1 && preads==6);
  std::vector<std::thread> readers;
  for(int t=0;t<8;t++)readers.emplace_back([&,t](){
    char buf[128];
    for(int j=0;j<1000;j++){
      uint64_t off=(j*13057+t*1234)%(len-128);
      bool cache=true;
      Slice v,w;
      assert(a->Read(off,128,&w,buf).ok() && w.data()!=buf);
      assert(a->ReadPoint(off,128,&v,buf,&cache).ok() && cache==keep);
      assert(v==w && v.data()==buf);
    }
  });
  for(auto& t:readers)t.join();
  assert(preads==8006);
  a.reset();
  assert(fcntl(fd,F_GETFD)==-1 && errno==EBADF && fdcount()==baseline);
  issue=NoAdvice;
  auto reject=openfile();
  assert(advice==2&&fdcount()==baseline);
  issue=None;
  auto restored=openfile();
  assert(advice==3&&fdcount()==baseline+1);
  // Neither retained-file nor mapped-fallback reads reopen a file by name.
  assert(env->DeleteFile(path).ok());
  assert(restored->ReadPoint(0,128,&copy,scratch,&allow).ok()&&copy==expected);
  assert(reject->ReadPoint(0,128,&copy,scratch,&allow).ok()&&copy==expected);
  assert(mapped==2&&preads==8007);
  restored.reset();reject.reset();b.reset();
  assert(fdcount()==baseline);
  std::cout<<"PASS "<<argv[2]<<" descriptor lifecycle, advice rejection, EINTR, EIO, short read, CRC failure, mapped scans, 8000 concurrent comparisons\n";
}
