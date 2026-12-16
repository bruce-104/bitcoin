// Test-only stress for native Linux descriptor ownership and failed reservations.
#include <leveldb/env.h>
#include "util/env_posix_test_helper.h"
#include <algorithm>
#include <atomic>
#include <barrier>
#include <cassert>
#include <cstdio>
#include <fcntl.h>
#include <memory>
#include <sys/mman.h>
#include <sys/resource.h>
#include <thread>
#include <unistd.h>
#include <vector>
namespace leveldb {
class EnvPosixTest {
 public:
  static void Set() { EnvPosixTestHelper::SetReadOnlyMMapLimit(160); }
};
}
using namespace leveldb;
using File=std::unique_ptr<RandomAccessFile>;
static std::atomic<int> files{0},maps{0};
extern "C" int __wrap_posix_fadvise(int fd,off_t start,off_t len,int advice) {
    assert(advice==POSIX_FADV_WILLNEED && start==4095 && len==2);
    int flags=fcntl(fd,F_GETFD);
    assert(flags>=0 && (flags&FD_CLOEXEC)!=0);
    files++;
    return 0;
}
extern "C" int __wrap_posix_madvise(void*,size_t len,int advice) {
    assert(advice==POSIX_MADV_WILLNEED && len==4097);
    maps++;
    return 0;
}
static File reader(const char* path) {
    RandomAccessFile* f=nullptr;
    assert(Env::Default()->NewRandomAccessFile(path,&f).ok());
    return File(f);
}
static void check(const File& f) {
    f->Prefetch(4095,2);
    Slice result;
    char scratch[2];
    assert(f->Read(4095,2,&result,scratch).ok() && result.data()!=scratch);
    assert(result.size()==2 && result[0]=='q' && result[1]=='q');
}
int main(int argc,char** argv) {
    assert(argc==3 && sysconf(_SC_PAGESIZE)==4096);
    EnvPosixTest::Set();
    rlimit r{};
    assert(getrlimit(RLIMIT_NOFILE,&r)==0);
    const int shared=r.rlim_cur/5, cap=std::min(64,shared/4);
    auto open_count=[&] {
        int n=0;
        for(int i=0;i<int(r.rlim_cur);++i)n+=fcntl(i,F_GETFD)>=0;
        return n;
    };
    const int base=open_count();
    {
        std::vector<File> tiny,ordinary,large;
        for(int i=0;i<160;i++)tiny.push_back(reader(argv[1]));
        for(int i=0;i<shared;i++)ordinary.push_back(reader(argv[2]));
        tiny.clear();
        assert(open_count()==base+shared);
        // Advisory reservation succeeds but the shared permit is unavailable.
        for(int i=0;i<160;i++){
            large.push_back(reader(argv[2]));
            check(large.back());
        }
        assert(files==0 && maps==160 && open_count()==base+shared);
    }
    assert(open_count()==base);
    std::barrier gate(8);
    std::vector<std::thread> pool;
    for(int j=0;j<8;j++)pool.emplace_back([&]{
        for(int k=0;k<50;k++){
            std::vector<File> held;
            gate.arrive_and_wait();
            for(int i=0;i<20;i++){
                held.push_back(reader(argv[2]));
                check(held.back());
            }
            gate.arrive_and_wait();
            held.clear();
            gate.arrive_and_wait();
        }
    });
    for(auto& t:pool)t.join();
    assert(files==50*cap && maps==160+50*(160-cap));
    assert(open_count()==base);
    printf("PASS limit %lu shared %d cap %d, 160 rollbacks, 50 concurrent rounds, %d FD hints, all descriptors released\n",
           (unsigned long)r.rlim_cur,shared,cap,files.load());
}
