// A deterministic LevelDB probe. The verifier executable alone wraps advice.
#include "db/db_impl.h"
#include <leveldb/filter_policy.h>
#include <leveldb/write_batch.h>

#include <algorithm>
#include <atomic>
#include <cassert>
#include <cerrno>
#include <fcntl.h>
#include <cstdio>
#include <cstring>
#include <limits>
#include <memory>
#include <mutex>
#include <string>
#include <sys/mman.h>
#include <thread>
#include <vector>

using namespace leveldb;

thread_local bool ignore_hint;
thread_local unsigned advised, descriptor;
extern "C" int __real_posix_fadvise(int,off_t,off_t,int);
extern "C" int __wrap_posix_fadvise(int fd,off_t offset, off_t n,int a) {
  assert(n>0 && offset>=0 && a==POSIX_FADV_WILLNEED);
  ++descriptor;
  return ignore_hint ? EINVAL : __real_posix_fadvise(fd,offset,n,a);
}
extern "C" int __real_posix_madvise(void*,size_t,int);
extern "C" int __wrap_posix_madvise(void* p, size_t n, int a) {
  assert(n && a==POSIX_MADV_WILLNEED);
  ++advised;
  return ignore_hint ? EINVAL : __real_posix_madvise(p,n,a);
}

namespace {
struct Trace {
  std::string events;
  std::vector<uint64_t> starts, reads;
  unsigned checks=0;
  int error=0;
};
thread_local Trace* tracing=nullptr;
struct File : RandomAccessFile {
  std::unique_ptr<RandomAccessFile> file;
  explicit File(RandomAccessFile* f) : file(f) {}
  void Prefetch(uint64_t off,size_t n) const override {
    if(tracing) {
      tracing->events.push_back('H');
      tracing->starts.push_back(off);
    }
    file->Prefetch(off,n);
  }
  Status Read(uint64_t off,size_t n,Slice* result,char* scratch) const override {
    if(tracing) {
      tracing->events.push_back('R');
      tracing->reads.push_back(off);
      if(tracing->error==1 && tracing->reads.size()==3)
        return Status::IOError("deliberate read failure");
    }
    Status s=file->Read(off,n,result,scratch);
    if(s.ok() && tracing && tracing->error==2 && tracing->reads.size()==3) {
      assert(n>5 && result->size()==n);
      if(result->data()!=scratch) std::memcpy(scratch,result->data(),n);
      scratch[0]^=1;
      *result=Slice(scratch,n);
    }
    return s;
  }
  std::string GetName() const override {return file->GetName();}
};
struct TestEnv : EnvWrapper {
  TestEnv(): EnvWrapper(Env::Default()) {}
  Status NewRandomAccessFile(const std::string& path,RandomAccessFile** f) override {
    auto s=target()->NewRandomAccessFile(path,f);
    if(s.ok())*f=new File(*f);
    return s;
  }
};
// An always-positive filter forces the fallback to search older tables.
struct Positive : FilterPolicy {
  const char* Name() const override {return "research.test.Positive";}
  void CreateFilter(const Slice*,int,std::string* dest) const override {dest->push_back('1');}
  bool KeyMayMatch(const Slice&,const Slice&) const override {
    if(tracing)++tracing->checks;
    return true;
  }
};
std::string key(int n) {return std::to_string(100000+n);}
std::string value(int n) {return std::string(1103,char(n%251));}

struct Group {
  std::vector<std::string> keys;
  std::vector<DB::ReadRequest> q;
  explicit Group(std::vector<std::string> in): keys(std::move(in)),q(keys.size()) {
    for(size_t i=0;i<q.size();++i)q[i].key=keys[i];
  }
  void get(DB& db,const ReadOptions& opt) {
    db.GetMany(opt,q.data(),q.size());
  }
  void check(DB& db,const ReadOptions& opt) {
    get(db,opt);
    for(auto& r:q){
      std::string v;
      auto s=db.Get(opt,r.key,&v);
      assert(r.status.ToString()==s.ToString());
      if(s.ok())assert(v==r.value);
    }
  }
};
void same_view(DB& db,ReadOptions opt) {
  std::vector<std::string> keys;
  for(int i=0;i<48;++i)keys.push_back("epoch"+key(i));
  auto put=[&](int epoch){
    WriteBatch b;
    for(const auto& k:keys)b.Put(k,std::to_string(epoch));
    assert(db.Write({},&b).ok());
  };
  put(0);
  std::atomic<unsigned> ready{0};
  std::atomic<bool> start{false};
  std::vector<std::thread> readers;
  for(int i=0;i<4;++i)readers.emplace_back([&]{
    Group g(keys);
    ++ready;
    while(!start.load())std::this_thread::yield();
    for(int round=0;round<200;++round){
      g.get(db,opt);
      for(auto& q:g.q)assert(q.status.ok() && q.value==g.q[0].value);
    }
  });
  while(ready.load()!=4)std::this_thread::yield();
  start=true;
  for(int i=1;i<=150;++i){
    put(i);
    if(i%40==0)db.CompactRange(nullptr,nullptr);
  }
  for(auto& t:readers)t.join();
}
} // namespace

int main(int argc,char** argv){
  assert(argc==3);
  const bool serial=std::string(argv[2])=="serial";
  TestEnv env;
  Positive filter;
  Options options;
  options.create_if_missing=true;
  options.compression=kNoCompression;
  options.env=&env;
  options.filter_policy=&filter;
  options.write_buffer_size=4U<<20;
  options.max_file_size=4U<<20;
  options.max_open_files=64;
  ReadOptions read;
  read.fill_cache=false;
  read.verify_checksums=true;
  DB* db{};
  assert(DB::Open(options,argv[1],&db).ok());
  auto flush=[&] {assert(static_cast<DBImpl*>(db)->TEST_CompactMemTable().ok());};
  for(int i=0;i<512;++i)assert(db->Put({},key(i),value(i)).ok());
  flush();
  std::string v;
  assert(db->Get(read,key(1),&v).ok());
  db->GetMany(read,nullptr,0);
  std::vector<std::string> keys;
  for(int i=0;i<35;++i) keys.push_back(key(i*11));
  Group g(keys);
  for(int mode=0;mode<4;++mode){
    descriptor=advised=0;
    ignore_hint=mode==1;
    Trace t;
    t.error=mode==2?1:mode==3?2:0;
    tracing=&t;
    g.get(*db,read);
    tracing=nullptr;
    assert(descriptor==35 && advised==(ignore_hint?35u:0u) && t.checks==35);
    assert(t.reads.size()==35 && t.reads==t.starts);
    std::string expected;
    for(size_t left=35;left;){
      size_t n=std::min<size_t>(left,serial?1:32);
      expected.append(n,'H'); expected.append(n,'R'); left-=n;
    }
    assert(t.events==expected);
    for(int i=0;i<35;++i){
      auto& r=g.q[i];
      if(i==2 && mode>=2) {
        assert(mode==2?r.status.IsIOError():r.status.IsCorruption());
      } else assert(r.status.ok() && r.value==value(i*11));
    }
  }
  ignore_hint=false;
  // One memtable hit must replace an earlier status in the same request.
  Group reuse({key(812)});
  reuse.get(*db,read); assert(reuse.q[0].status.IsNotFound());
  assert(db->Put({},key(812),"exists").ok());
  reuse.check(*db,read);
  assert(reuse.q[0].status.ok() && reuse.q[0].value=="exists");
  const Snapshot* old=db->GetSnapshot();
  assert(db->Put({},key(0),"new").ok());
  assert(db->Delete({},key(7)).ok());
  assert(db->Put({},key(511),"tail").ok());
  flush();
  Group overlap({key(0),key(77),key(7),key(511),key(77),key(777),key(812)});
  overlap.check(*db,read);
  assert(overlap.q[2].status.IsNotFound() && overlap.q[1].value==value(77));
  Trace t;
  tracing=&t;
  overlap.get(*db,read);
  tracing=nullptr;
  assert(t.checks>overlap.q.size() && t.checks==t.starts.size() && t.starts.size()==t.reads.size());
  ReadOptions at=read;
  at.snapshot=old;
  overlap.check(*db,at);
  assert(overlap.q[2].value==value(7));
  assert(db->Put({},key(7),"reborn").ok());
  assert(db->Delete({},key(77)).ok());
  overlap.check(*db,read);
  overlap.check(*db,at);
  db->CompactRange(nullptr,nullptr);
  overlap.check(*db,at);
  db->ReleaseSnapshot(old);
  auto longkey=std::string(500,'x');
  assert(db->Put({},longkey,"big").ok());
  assert(db->Put({},"","empty").ok());
  Group odd({longkey,"","absent",key(7),key(7)});
  odd.check(*db,read);
  same_view(*db,read);
  delete db;
  assert(DB::Open(options,argv[1],&db).ok());
  overlap.check(*db,read);
  odd.check(*db,read);
  delete db;
  assert(DestroyDB(argv[1],options).ok());
  printf("PASS %s, 35 ordered probes, 4 failure controls, %u overlapping filter probes, snapshots, tombstones, 800 concurrent groups, compaction and reopen\n",argv[2],t.checks);
}
