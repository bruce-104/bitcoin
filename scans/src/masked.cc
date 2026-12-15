// Diagnostic only. Standard input names read-only tables and supplies one byte
// of expected residency per 4 KiB page. Never open the database for writing.
#include "db/dbformat.h"
#include "leveldb/env.h"
#include "leveldb/table.h"
#include "table/block.h"
#include "table/format.h"
#include "util/crc32c.h"

#include <cassert>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <memory>
#include <string>
#include <vector>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/resource.h>
#include <sys/stat.h>
#include <unistd.h>
using namespace leveldb;
namespace {
using Iter=std::unique_ptr<Iterator>;
using Clock=std::chrono::steady_clock;
using Bytes=std::vector<unsigned char>;
struct Counts {
  uint64_t hints=0, hinted=0, blocks=0, logical=0, entries=0, payload=0;
  uint32_t crc=0;
  void take(const Iterator& it) {
    ++entries;
    for(Slice item:{it.key(),it.value()}){
      crc=crc32c::Extend(crc,item.data(),item.size());
      payload+=item.size();
    }
  }
};
Counts total;
struct Source : RandomAccessFile {
  std::unique_ptr<RandomAccessFile> real;
  std::unique_ptr<Table> table;
  std::vector<std::string> targets;
  Bytes wanted;
  std::string name;
  size_t len=0;
#ifndef ORIGINAL
  void Prefetch(uint64_t pos,size_t n) const override {
    assert(n && pos<len && n<=len-pos);
    ++total.hints;total.hinted+=n;
    real->Prefetch(pos,n);
  }
#endif
  Status Read(uint64_t pos,size_t n,Slice* result,char* scratch) const override {
    ++total.blocks;total.logical+=n;
    return real->Read(pos,n,result,scratch);
  }
  std::string GetName() const override{return name;}
  void residency(bool stage) const {
    const int fd=open(name.c_str(),O_RDONLY);
    struct stat st;
    assert(fd>=0 && fstat(fd,&st)==0 && uint64_t(st.st_size)==len);
    if(stage){
      assert(fdatasync(fd)==0);
      assert(posix_fadvise(fd,0,0,POSIX_FADV_DONTNEED)==0);
    }
    auto* map=static_cast<char*>(mmap(nullptr,len,PROT_READ,MAP_PRIVATE,fd,0));
    assert(map!=MAP_FAILED);
    if(stage){
      // A separate mapping reconstructs the page set. No advice or PTEs
      // from this VMA survive on the table reader used by the timer.
      for(size_t i=0;i<wanted.size();){
        if(wanted[i]==0){++i;continue;}
        size_t j=i+1;
        // Bound the staging request so a long run is entirely submitted,
        // even when the kernel caps a single WILLNEED request.
        while(j<wanted.size() && wanted[j] && j-i<512)++j;
        assert(!posix_madvise(map+i*4096,(j-i)*4096,POSIX_MADV_WILLNEED));
        i=j;
      }
      assert(!madvise(map,len,MADV_RANDOM));
      const volatile char* touch=map;
      for(size_t i=0;i<wanted.size();i++)if(wanted[i]) (void)touch[i*4096];
    }
    Bytes got(wanted.size());
    assert(!mincore(map,len,got.data()));
    if(got!=wanted){
      size_t missing=0,extra=0;
      for(size_t i=0;i<got.size();i++){
        missing+=got[i]<wanted[i];extra+=got[i]>wanted[i];
      }
      std::cerr<<name<<" mismatched residency stage="<<stage<<" missing="<<missing<<" extra="<<extra<<"\n";
      std::exit(75);  // retry in a new process before the timer starts
    }
    assert(munmap(map,len)==0 && close(fd)==0);
  }
  void load(Options& opts,const ReadOptions& read,bool seek){
    std::cin>>name>>len;
    assert(std::cin.get()=='\n');
    wanted.resize((len+4095)/4096);
    assert(std::cin.read(reinterpret_cast<char*>(wanted.data()),wanted.size()));
    residency(true);
    RandomAccessFile* raw=nullptr;
    assert(Env::Default()->NewRandomAccessFile(name,&raw).ok());
    real.reset(raw);
    Table* opened=nullptr;
    assert(Table::Open(opts,this,len,&opened).ok());
    table.reset(opened);
    if(!seek)return;
    // Pick eight nonmonotone index separators. This touches only metadata
    // that is already resident. These are synthetic iterator seeks, not Gets.
    char scratch[Footer::kEncodedLength];
    Slice input;
    assert(Read(len-sizeof(scratch),sizeof(scratch),&input,scratch).ok());
    Footer footer;
    assert(footer.DecodeFrom(&input).ok());
    BlockContents contents;
    assert(ReadBlock(this,read,footer.index_handle(),&contents).ok());
    Block index(contents);
    Iter it(index.NewIterator(opts.comparator));
    std::vector<std::string> keys;
    for(it->SeekToFirst();it->Valid();it->Next())keys.push_back(it->key().ToString());
    assert(it->status().ok() && keys.size()>256);
    for(int i:{3,13,7,1,9,5,15,11})targets.push_back(keys[keys.size()*i/16]);
  }
};
struct Sample {
  uint64_t rb=0,requests=0,sectors=0;
  rusage ru{};
  Sample(){
    std::ifstream io("/proc/self/io");
    std::string field;
    uint64_t n;
    while(io>>field>>n)if(field=="read_bytes:"){rb=n;break;}
    assert(field=="read_bytes:");
    std::ifstream guest("/sys/block/vda/stat");
    assert(guest>>requests>>n>>sectors);
    assert(getrusage(RUSAGE_SELF,&ru)==0);
  }
};
long us(const timeval& t){return t.tv_sec*1000000L+t.tv_usec;}
}
int main(int argc,char**argv){
  assert(argc==2 && sysconf(_SC_PAGESIZE)==4096);
  int stop=std::stoi(argv[1]);
  int n;
  assert(std::cin>>n && n>0);
  InternalKeyComparator cmp(BytewiseComparator());
  Options opts;
  opts.comparator=&cmp;
  opts.paranoid_checks=true;
  ReadOptions read;
  read.fill_cache=false;read.verify_checksums=true;
  std::vector<Source> tables(n);
  for(auto& f:tables)f.load(opts,read,stop<0);
  for(auto& f:tables)f.residency(false);
  total={};
  Sample before;
  std::vector<long> start_ns;
  start_ns.reserve(n);
  auto begin=Clock::now();
  for(auto& f:tables){
    Iter it(f.table->NewIterator(read));
    if(stop<0){
      for(const auto& target:f.targets){
        it->Seek(target);
        assert(it->Valid());
        total.take(*it);
      }
    }else{
      auto t=Clock::now();
      it->SeekToFirst();
      start_ns.push_back(std::chrono::duration_cast<std::chrono::nanoseconds>(Clock::now()-t).count());
      assert(it->Valid());
      int rows=0;
      while(it->Valid()){
        total.take(*it);
        if(++rows==stop)break;
        it->Next();
      }
      if(stop>0)assert(rows==stop);
    }
    assert(it->status().ok());
  }
  auto ns=std::chrono::duration_cast<std::chrono::nanoseconds>(Clock::now()-begin).count();
  Sample done;
  // Include completions shortly after an early exit in a separate guest counter.
  usleep(50000);
  Sample settled;
  auto a=before.ru,b=done.ru;
  std::cout<<ns<<" "<<us(b.ru_utime)-us(a.ru_utime)<<" "<<us(b.ru_stime)-us(a.ru_stime)
    <<" "<<done.rb-before.rb<<" "<<done.requests-before.requests<<" "<<(done.sectors-before.sectors)*512
    <<" "<<settled.requests-before.requests<<" "<<(settled.sectors-before.sectors)*512
    <<" "<<b.ru_majflt-a.ru_majflt<<" "<<b.ru_minflt-a.ru_minflt
    <<" "<<total.blocks<<" "<<total.logical<<" "<<total.hints<<" "<<total.hinted
    <<" "<<total.entries<<" "<<total.payload<<" "<<total.crc;
  for(auto value:start_ns)std::cout<<" "<<value;
  std::cout<<"\n";
}
