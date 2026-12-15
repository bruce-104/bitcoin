// Lab-only regenerated database. Uses public DB APIs and ELF link wrappers for counts.
// Not linked to the native node. NEVER pass a live database or a source directory.
#include "leveldb/cache.h"
#include "leveldb/db.h"
#include "leveldb/filter_policy.h"
#include "leveldb/write_batch.h"
#include <openssl/evp.h>
#include <atomic>
#include <cassert>
#include <chrono>
#include <sys/resource.h>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fcntl.h>
#include <fstream>
#include <iostream>
#include <memory>
#include <string>
#include <sys/mman.h>
#include <unordered_set>
#include <unistd.h>
#include <vector>
using namespace leveldb;
namespace {
std::atomic<uint64_t> nread{},bytes{},hints{},hint_bytes{},random_files{},rejected{};
void check(Status status) {
  if (!status.ok()) {std::cerr<<status.ToString()<<"\n";std::abort();}
}
struct Hash {
  EVP_MD_CTX* h=EVP_MD_CTX_new();
  Hash(){assert(h && EVP_DigestInit_ex(h,EVP_sha256(),nullptr)==1);}
  ~Hash(){EVP_MD_CTX_free(h);}
  void add(Slice s) {
    uint64_t n=s.size(); // little endian in the x86-64 lab
    assert(EVP_DigestUpdate(h,&n,8)==1 && EVP_DigestUpdate(h,s.data(),s.size())==1);
  }
  std::string finish() {
    unsigned char result[32];unsigned n;
    assert(EVP_DigestFinal_ex(h,result,&n)==1 && n==32);
    std::string digest;
    for(auto c:result){char str[3];std::snprintf(str,3,"%02x",unsigned(c));digest+=str;}
    return digest;
  }
};
struct Database {
  std::unique_ptr<const FilterPolicy> filter{NewBloomFilterPolicy(10)};
  std::unique_ptr<Cache> cache;
  std::unique_ptr<DB> db;
  Database(const std::string& path,int mib,bool create=false):cache(NewLRUCache(mib<<20)){
    Options o;
    o.create_if_missing=create;
    o.error_if_exists=create;
    o.compression=kNoCompression;
    o.paranoid_checks=true;
    o.filter_policy=filter.get();
    o.block_cache=cache.get();
    o.write_buffer_size=16<<20;
    o.max_file_size=8<<20;
    o.block_size=4096;
    DB* raw;
    check(DB::Open(o,path,&raw));
    db.reset(raw);
  }
};
std::vector<std::string> keys;
ReadOptions reads;
void build(const char* clone,const char* dest){
  Database source(clone,4), target(dest,4,true);
  std::unordered_set<std::string> required(keys.begin(),keys.end());
  assert(required.size()==16384);
  reads.fill_cache=false;
  WriteBatch batch;
  WriteOptions write;
  size_t seen=0,kept=0,hits=0;
  Hash hash;
  std::unique_ptr<Iterator> it(source.db->NewIterator(reads));
  for(it->Seek("C");it->Valid();it->Next()){
    Slice k=it->key();
    if(k.empty()||k[0]!='C')break;
    assert(k.size()>=34);++seen;
    bool chosen=(static_cast<unsigned char>(k[9])&15)==0;
    if(required.count(k.ToString())){chosen=true;++hits;}
    if(!chosen)continue;
    hash.add(k);hash.add(it->value());
    batch.Put(k,it->value());
    if((++kept%4096)==0){check(target.db->Write(write,&batch));batch.Clear();}
  }
  check(it->status());
  if(kept%4096)check(target.db->Write(write,&batch));
  assert(seen==165734792 && hits==keys.size());
  target.db->CompactRange(nullptr,nullptr);
  std::cout<<"BUILT "<<seen<<" "<<kept<<" "<<hits<<" "<<hash.finish()<<std::endl;
}
using Clock=std::chrono::steady_clock;
struct Stamp{
  rusage u{}; Clock::time_point t;
  Stamp(){assert(!getrusage(RUSAGE_SELF,&u));t=Clock::now();}
};
int64_t us(timeval tv){return tv.tv_sec*1000000LL+tv.tv_usec;}
void record(Stamp& start,const char* phase,Hash& hash,size_t n,Database& db){
  Stamp end;
  std::cout<<phase<<" "<<n<<" "<<hash.finish()<<" "<<db.cache->TotalCharge()<<" "
           <<nread<<" "<<bytes<<" "<<hints<<" "<<hint_bytes<<" "<<random_files<<" "<<rejected<<" "
           <<std::chrono::duration_cast<std::chrono::nanoseconds>(end.t-start.t).count()<<" "
           <<us(end.u.ru_utime)-us(start.u.ru_utime)<<" "
           <<us(end.u.ru_stime)-us(start.u.ru_stime)<<std::endl;
}
void signal(const char* phase){
  std::string ack;
  std::cout<<"WAIT "<<phase<<std::endl;
  assert(std::getline(std::cin,ack)&&ack=="GO");
}
void trial(const char* clone,int capacity){
  Database db(clone,capacity);
  for(auto pass:{"first","repeat","hot","scan"}){
    Hash hash;
    size_t n=0;
    signal(pass);
    Stamp start;
    if(std::string(pass)=="scan"){
      reads.fill_cache=false;
      std::unique_ptr<Iterator> it(db.db->NewIterator(reads));
      for(it->SeekToFirst();it->Valid();it->Next()){
        hash.add(it->key());hash.add(it->value());n++;
      }
      check(it->status());
    }else{
      std::string value;
      size_t modulo=std::string(pass)=="hot"?1024:keys.size();
      for(;n<keys.size();n++){
        auto& k=keys[n%modulo];
        check(db.db->Get(reads,k,&value));
        hash.add(k);hash.add(value);
      }
    }
    record(start,pass,hash,n,db);
  }
  signal("stop");
}
}
extern "C" int __real_posix_fadvise(int,off_t,off_t,int);
extern "C" int __real_posix_madvise(void*,size_t,int);
extern "C" ssize_t __real_pread(int,void*,size_t,off_t);
extern "C" int __wrap_posix_fadvise(int f,off_t off,off_t n,int kind){
  assert(kind==POSIX_FADV_RANDOM);
  ++random_files;
  auto status=__real_posix_fadvise(f,off,n,kind);
  if(status)++rejected;
  return status;
}
extern "C" int __wrap_posix_madvise(void* p,size_t n,int kind){
  assert(kind==POSIX_MADV_WILLNEED);
  ++hints;hint_bytes+=n;
  auto status=__real_posix_madvise(p,n,kind);
  if(status)++rejected;
  return status;
}
extern "C" ssize_t __wrap_pread(int f,void* buf,size_t n,off_t off){
  ++nread;bytes+=n;
  return __real_pread(f,buf,n,off);
}
int main(int argc,char**argv){
  assert(argc==5);
  std::ifstream input(argv[2],std::ios::binary);
  int n;
  while((n=input.get())!=EOF){
    assert(n>=34&&n<=38);
    std::string k(n,0);
    assert(input.read(k.data(),n));
    keys.push_back(k);
  }
  assert(keys.size()==16384);
  reads.verify_checksums=true;
  auto mode=std::string(argv[1]);
  if(mode=="build")build(argv[3],argv[4]);
  else {assert(mode=="trial");trial(argv[3],std::stoi(argv[4]));}
}
