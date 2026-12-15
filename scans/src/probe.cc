// Isolated correctness tests. Only this executable supplies a recording file.
#include "leveldb/env.h"
#include "leveldb/table.h"
#include "leveldb/table_builder.h"

#include <algorithm>
#include <atomic>
#include <cassert>
#include <cstring>
#include <cstdio>
#include <memory>
#include <string>
#include <thread>
#include <vector>

using namespace leveldb;
namespace {
struct Hint { uint64_t at; size_t n; };
struct Log {
  std::vector<Hint> hints;
  bool ignore=false;
  int fail=0;
  uint64_t last=0;
};
thread_local Log record;
struct Probe : RandomAccessFile {
  std::unique_ptr<RandomAccessFile> file;
  uint64_t size;
  Probe(RandomAccessFile* f, uint64_t bytes): file(f),size(bytes) {}
  void Prefetch(uint64_t p, size_t n) const override {
    assert(n && p<size && n<=size-p);
    record.hints.push_back({p,n});
    if(!record.ignore) file->Prefetch(p,n);
  }
  Status Read(uint64_t off,size_t n,Slice* result,char* scratch) const override {
    record.last=off;
    if(record.fail==1)return Status::IOError("test read failure");
    auto status=file->Read(off,n,result,scratch);
    if(record.fail==2 && status.ok()){
      assert(n>5 && result->size()==n);
      if(result->data()!=scratch) std::memcpy(scratch,result->data(),n);
      scratch[0]^=1;
      *result=Slice(scratch,n);
    }
    return status;
  }
  std::string GetName() const override { return file->GetName(); }
};
std::string key(int i){return std::to_string(1000000+i);}
std::string value(int i){return std::string(3000,char(i%251));}
constexpr int count=4096;
using Iter=std::unique_ptr<Iterator>;
void verify(Iterator& it,int i){
  assert(it.Valid() && it.status().ok());
  assert(it.key()==key(i) && it.value()==value(i));
}
void exercise(Table* t,bool rolling,bool lead,bool grow,bool ignore) {
  record={};
  record.ignore=ignore;
  ReadOptions opts;
  opts.fill_cache=false;
  opts.verify_checksums=true;
  Iter it(t->NewIterator(opts));
  it->SeekToFirst();
  verify(*it,0);
  assert(record.hints.size()==size_t(lead));
  if(lead)assert(record.hints.front().at==0 && record.hints.front().n==65536);
  for(int i=1;i<=3;i++){it->Next();verify(*it,i);}
  assert(record.hints.size()==size_t(lead));
  it->Next(); verify(*it,4);
  assert(record.hints.size()==size_t(lead)+rolling);
  if(rolling){
    const auto& hint=record.hints.back();
    assert(hint.at==(lead?65536:record.last) && hint.n==(512U<<10));
  }
  for(int i=5;i<count;++i){it->Next();verify(*it,i);}
  it->Next();
  assert(!it->Valid() && it->status().ok());
  if(rolling){
    const auto& hints=record.hints;
    assert(grow ? hints.size()==7 : (hints.size()>=24 && hints.size()<=26));
    unsigned window=524288;
    for(size_t i=lead;i<hints.size();++i){
      if(i)assert(hints[i].at==hints[i-1].at+hints[i-1].n);
      if(i+1==hints.size())assert(hints[i].n<window);
      else assert(hints[i].n==window);
      if(grow)window=std::min(2*window,4U<<20);
    }
  }else assert(record.hints.empty());
  record.hints.clear();
  it->SeekToLast();
  for(int i=count-1;i>=0;--i){verify(*it,i);it->Prev();}
  assert(record.hints.empty()&&!it->Valid()&&it->status().ok());
  for(int i=0;i<25;++i){
    it->Seek(key(i*21)); verify(*it,i*21);
    for(int k=1;k<4;++k){it->Next();verify(*it,i*21+k);}
  }
  assert(record.hints.size()==25*size_t(lead));
  it->Prev();record.hints.clear();
  for(int i=0;i<3;++i)it->Next();
  assert(record.hints.empty());
  it->Next();
  assert(record.hints.size()==size_t(rolling));
  if(rolling)assert(record.hints.front().n==524288);
  record.hints.clear();
  it->Seek(key(count-2));
  verify(*it,count-2);
  assert(record.hints.size()==size_t(lead));
  if(lead)assert(record.hints.front().n<65536);
  // The last index separator is "2", past the final "1004095".
  // A miss below the separator may legitimately hint the final block.
  it->Seek(key(count+1));
  assert(!it->Valid()&&it->status().ok()&&record.hints.size()==2*size_t(lead));
  if(lead)assert(record.hints.back().n < record.hints.front().n);
  it->Seek("9");
  assert(!it->Valid()&&it->status().ok()&&record.hints.size()==2*size_t(lead));
  opts.fill_cache=true;
  record.hints.clear();
  Iter ordinary(t->NewIterator(opts));
  ordinary->SeekToFirst();
  for(int i=0;i<count;++i){verify(*ordinary,i);ordinary->Next();}
  assert(record.hints.empty()&&!ordinary->Valid()&&ordinary->status().ok());
}
} // namespace
int main(int argc,char**argv){
  assert(argc==3);
  const std::string arm=argv[2];
  bool grow=arm=="sgrow",lead=grow||arm=="slead",rolling=lead||arm=="sroll";
  auto* env=Env::Default();
  Options opts;
  opts.compression=kNoCompression;
  opts.paranoid_checks=true;
  opts.block_size=2048;
  WritableFile* out=nullptr;
  assert(env->NewWritableFile(argv[1],&out).ok());
  TableBuilder write(opts,out);
  for(int i=0;i<count;i++)write.Add(key(i),value(i));
  assert(write.Finish().ok()&&out->Close().ok());
  delete out;
  RandomAccessFile* raw=nullptr;
  assert(env->NewRandomAccessFile(argv[1],&raw).ok());
  Probe f(raw,write.FileSize());
  Table* table=nullptr;
  assert(Table::Open(opts,&f,write.FileSize(),&table).ok());
  assert(record.hints.empty());
  for(bool ignore:{false,true})exercise(table,rolling,lead,grow,ignore);
  std::vector<std::thread> readers;
  for(int i=0;i<6;++i)readers.emplace_back([=]{exercise(table,rolling,lead,grow,i%2==1);});
  for(auto& th:readers)th.join();
  for(int failure:{1,2}){
    ReadOptions r;
    r.fill_cache=false;
    r.verify_checksums=true;
    Iter it(table->NewIterator(r));
    it->SeekToFirst();
    for(int i=0;i<3;i++)it->Next();
    record.fail=failure;
    it->Next();
    assert(!it->status().ok());
    assert(failure==1?it->status().IsIOError():it->status().IsCorruption());
    record.fail=0;
    it->Seek(key(77));
    assert(it->Valid()&&it->key()==key(77)&&!it->status().ok());
  }
  delete table;
  std::printf("PASS %s, four crossings, clipped range, seeks, reversal, ignored advice, checksum and I/O failures, six concurrent readers\n",argv[2]);
}
