// Direct test of the bundled table cache. Interpose only in this probe.
#include "db/filename.h"
#include "db/table_cache.h"
#include "leveldb/env.h"
#include "leveldb/table_builder.h"

#include <algorithm>
#include <cassert>
#include <cstdio>
#include <memory>
#include <string>
#include <vector>

using namespace leveldb;
struct Event { char op; uint64_t offset; size_t bytes; };
struct Recorder {
  std::vector<Event> events;
  bool reject = false;
  size_t Hints() const {
    return std::count_if(events.begin(), events.end(), [](Event e){return e.op=='H';});
  }
};
struct RecordingFile : RandomAccessFile {
  std::unique_ptr<RandomAccessFile> inner;
  Recorder& r;
  RecordingFile(RandomAccessFile* f, Recorder& r_in) : inner(f), r(r_in) {}
  void Prefetch(uint64_t off, size_t len) const override {
    r.events.push_back({'H',off,len});
    if (!r.reject) inner->Prefetch(off,len);
  }
  Status Read(uint64_t off, size_t len, Slice* result, char* scratch) const override {
    r.events.push_back({'R',off,len});
    return inner->Read(off,len,result,scratch);
  }
  std::string GetName() const override {return inner->GetName();}
};
struct RecordingEnv : EnvWrapper {
  Recorder r;
  RecordingEnv() : EnvWrapper(Env::Default()) {}
  Status NewRandomAccessFile(const std::string& path, RandomAccessFile** f) override {
    auto s=target()->NewRandomAccessFile(path,f);
    if(s.ok()) *f=new RecordingFile(*f,r);
    return s;
  }
};
static void receive(void* out, const Slice& k, const Slice& v) {
  assert(k==Slice("100001"));
  *static_cast<std::string*>(out)=v.ToString();
}
int main(int argc,char** argv) {
  assert(argc==3);
  const bool bulk=std::string(argv[2])=="pbulk";
  RecordingEnv env;
  auto& r=env.r;
  Options opt;
  opt.compression=kNoCompression;
  opt.env=&env;
  ReadOptions read;
  read.verify_checksums=true;
  read.fill_cache=false;
  assert(env.CreateDir(argv[1]).ok());
  for (int rows : {1024,34000}) {
    const auto path=TableFileName(argv[1],rows);
    WritableFile* out=nullptr;
    assert(env.NewWritableFile(path,&out).ok());
    TableBuilder builder(opt,out);
    for (int i=0;i<rows;++i) {
      builder.Add(std::to_string(100000+i),std::string(1024,char(i%251)));
    }
    assert(builder.Finish().ok());
    const auto size=builder.FileSize();
    assert(out->Close().ok());
    delete out;
    auto cap=std::min<uint64_t>(size/5,6U<<20);
    assert((rows==1024)==(cap<6U<<20));
    for (bool reject : {false,true}) {
      TableCache cache(argv[1],opt,16);
      r.reject=reject;
      auto check_batch=[&](bool fresh) {
        r.events.clear();
        TableCache::Pending pending;
        assert(cache.Prepare(rows,size,"100001",&pending).ok() && pending.index);
        std::string v;
        assert(cache.Finish(read,"100001",&pending,&v,receive).ok());
        assert(v==std::string(1024,1) && !pending.index);
        bool wide=fresh&&bulk;
        assert(r.Hints()==1+wide);
        if(wide) {
          auto e=r.events.front();
          assert(e.op=='H' && e.offset==size-cap && e.bytes==cap);
        }
        if(fresh) {
          auto footer=r.events[wide];
          assert(footer.op=='R' && footer.offset+footer.bytes==size);
        }
        const auto e=r.events[r.events.size()-2], a=r.events.back();
        assert(e.op=='H' && a.op=='R' && e.offset==a.offset && e.bytes==a.bytes);
      };
      check_batch(true);
      check_batch(false);
      cache.Evict(rows);
      r.events.clear();
      std::string v;
      assert(cache.Get(read,rows,size,"100001",&v,receive).ok());
      assert(v==std::string(1024,1) && r.Hints()==1 && r.events.front().op=='R');
      check_batch(false);
      cache.Evict(rows);
      r.events.clear();
      {
        std::unique_ptr<Iterator> it(cache.NewIterator(read,rows,size));
        int n=0;
        for(it->SeekToFirst();it->Valid();it->Next(),++n) {
          assert(it->key().ToString()==std::to_string(100000+n));
          assert(it->value().ToString()==std::string(1024,char(n%251)));
        }
        assert(it->status().ok() && n==rows && r.Hints()==0);
      }
      check_batch(false);
      cache.Evict(rows);
      check_batch(true);
      std::printf("PASS rows=%d bytes=%llu bulk=%d cap=%llu reject=%d\n",
          rows,(unsigned long long)size,bulk,(unsigned long long)cap,reject);
    }
    assert(env.DeleteFile(path).ok());
  }
  assert(env.DeleteDir(argv[1]).ok());
}
