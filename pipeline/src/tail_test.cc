// Verify pre-open hints separately from data hints. Stock decoding and checksum
// verification must still work after an injected failure of every OS hint.
#include <leveldb/db.h>
#include <leveldb/env.h>
#include <algorithm>
#include <atomic>
#include <cassert>
#include <cerrno>
#include <cstdio>
#include <memory>
#include <string>
#include <sys/mman.h>
using namespace leveldb;
static std::atomic<unsigned> opens{0},points{0},advice{0};
static bool wide;
extern "C" int __wrap_posix_madvise(void*,size_t n,int policy) {
    assert(n>0 && policy==POSIX_MADV_WILLNEED);
    ++advice;
    return EINVAL;
}
struct Reader : RandomAccessFile {
    std::unique_ptr<RandomAccessFile> file;
    uint64_t size;
    mutable std::atomic<bool> seen{false};
    Reader(RandomAccessFile* f,uint64_t n): file(f),size(n) {}
    Status Read(uint64_t off,size_t n,Slice* s,char* buf) const override {
        seen=true;
        return file->Read(off,n,s,buf);
    }
    void Prefetch(uint64_t off,size_t n) const override {
        assert(n>0 && off<size && n<=size-off);
        if (!seen) {
            const uint64_t expected=wide?std::min<uint64_t>(size/5,6656U<<10):std::min<uint64_t>(size,1280U<<10);
            assert(n==expected && off+n==size);
            ++opens;
        } else ++points;
        file->Prefetch(off,n);
    }
    std::string GetName() const override {return file->GetName();}
};
struct EnvTest : EnvWrapper {
    EnvTest():EnvWrapper(Env::Default()) {}
    Status NewRandomAccessFile(const std::string& path,RandomAccessFile** f) override {
        Status status=target()->NewRandomAccessFile(path,f);
        if(status.ok()){
            uint64_t n;
            assert(target()->GetFileSize(path,&n).ok());
            *f=new Reader(*f,n);
        }
        return status;
    }
};
int main(int argc,char** argv) {
    assert(argc==3);
    wide=std::string(argv[2])=="widetail";
    EnvTest env;
    Options opts;
    opts.env=&env;
    opts.create_if_missing=true;
    opts.compression=kNoCompression;
    opts.write_buffer_size=64U<<20;
    opts.max_file_size=64U<<20;
    ReadOptions read;
    read.verify_checksums=true;
    for(int count:{20,3000,35000}){
        DB* db{};
        assert(DB::Open(opts,argv[1],&db).ok());
        auto value=[](int k){return std::string(1053,char(k%251));};
        for(int k=0;k<count;++k)
            assert(db->Put({},std::to_string(100000+k),value(k)).ok());
        db->CompactRange(nullptr,nullptr);
        delete db;
        opens=points=advice=0;
        assert(DB::Open(opts,argv[1],&db).ok());
        std::string v;
        for(int k:{1,10,2}){
            assert(db->Get(read,std::to_string(100000+k),&v).ok());
            assert(v==value(k));
        }
        delete db;
        assert(opens==1 && points==3 && advice==4);
        opens=points=advice=0;
        assert(DB::Open(opts,argv[1],&db).ok());
        Iterator* it=db->NewIterator(read);
        int k=0;
        for(it->SeekToFirst();it->Valid();it->Next()){
            assert(it->key().ToString()==std::to_string(100000+k));
            assert(it->value().ToString()==value(k));
            ++k;
        }
        assert(k==count && it->status().ok());
        delete it;
        delete db;
        assert(opens==0 && points==0 && advice==0);
        assert(DestroyDB(argv[1],opts).ok());
        printf("PASS %s, %d rows, point-open 1, data 3, hint failures 4, scan 0, verified CRCs\n",argv[2],count);
    }
}
