// Exercise the real mapped prefetch and LevelDB Get paths with synthetic data.
// Link directly with each saved archive. Never instrument a timed node.
#include <leveldb/db.h>
#include <leveldb/env.h>
#include <leveldb/filter_policy.h>
#include <leveldb/point_window.h>
#include <atomic>
#include <cassert>
#include <cerrno>
#include <cstdio>
#include <memory>
#include <string>
#include <sys/mman.h>
#include <thread>
#include <vector>

using namespace leveldb;
thread_local bool fail;
thread_local unsigned hints;
extern "C" int __real_posix_madvise(void*,size_t,int);
extern "C" int __wrap_posix_madvise(void* p,size_t n,int policy) {
    assert(n>0 && policy==POSIX_MADV_WILLNEED);
    ++hints;
    return fail ? EINVAL : __real_posix_madvise(p,n,policy);
}

struct Queue {
    DB* db;
    unsigned n;
    unsigned id;
    unsigned calls{}, claimed{}, done{}, depth{}, peak{};
    unsigned hot{}; // every other step returns without submitting a hint
    unsigned first_done{};
    bool next() noexcept {
        ++calls;
        if (claimed>=n) return false;
        const unsigned k=claimed++;
        peak=std::max(peak,++depth);
        if (!hot || k%2==0) {
            const unsigned key=100000+(k*41+id*7)%2048;
            std::string out;
            ReadOptions options;
            options.verify_checksums=true;
            assert(db->Get(options,std::to_string(key),&out).ok());
            assert(out==std::string(1053,char(key%251)));
        }
        if (++done==1) first_done=k;
        --depth;
        return true;
    }
    static bool step(void* p) noexcept { return static_cast<Queue*>(p)->next(); }
};

static void run(DB* db, unsigned id, unsigned bound) {
    for (unsigned miss=0;miss<2;++miss) {
        fail=miss;
        for (unsigned hot=0;hot<2;++hot) {
            Queue q{db,151,id};
            q.hot=hot;
            hints=0;
            PointWindow window(&q,&Queue::step);
            do {
                window.Begin(bound-1);
            } while (q.next());
            assert(hints==(hot?76:151));
            assert(q.claimed==151 && q.done==151 && q.depth==0);
            assert(q.calls<=153);
            assert(q.peak<=(miss?1:bound));
            if (!hot) {
                assert(q.peak==(miss?1:bound));
                assert(q.first_done==q.peak-1);
            }
        }
    }
    fail=false;
    Queue empty{db,0,id};
    Queue one{db,1,id};
    {
        PointWindow outer(&one,&Queue::step);
        outer.Begin(bound-1);
        {
            PointWindow inner(&empty,&Queue::step);
            inner.Begin(bound-1);
            PointWindow::Issued();
            PointWindow::Issued();
            assert(empty.calls==1 && one.calls==0);
        }
        PointWindow::Issued();
        assert(one.done==1 && one.calls==2);
    }
    PointWindow::Issued();
    assert(one.calls==2 && empty.calls==1);
}

int main(int argc,char** argv) {
    assert(argc==3);
    unsigned bound=std::stoul(argv[2]);
    assert(bound==4 || bound==12);
    std::unique_ptr<const FilterPolicy> bloom{NewBloomFilterPolicy(10)};
    Options opts;
    opts.create_if_missing=true;
    opts.compression=kNoCompression;
    opts.filter_policy=bloom.get();
    DB* db{};
    assert(DB::Open(opts,argv[1],&db).ok());
    for(unsigned k=100000;k<102048;++k)
        assert(db->Put({},std::to_string(k),std::string(1053,char(k%251))).ok());
    db->CompactRange(nullptr,nullptr);
    delete db;
    assert(DB::Open(opts,argv[1],&db).ok());
    std::vector<std::thread> threads;
    for(unsigned id=0;id<8;++id) threads.emplace_back(run,db,id,bound);
    for(auto& t:threads)t.join();
    delete db;
    assert(DestroyDB(argv[1],opts).ok());
    printf("PASS cap %u, eight threads, 4832 inputs, nested Gets and CRCs, mixed hits, hint failures, exhausted queue, restored scopes\n",bound);
}
