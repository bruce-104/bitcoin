"""Apply to vorder only. Each group publishes once, after all result writes."""
from pathlib import Path
def change(name,old,new):
    p=Path('pages-core/src')/name
    s=p.read_text()
    assert s.count(old)==1,old
    p.write_text(s.replace(old,new))
change('coins.cpp','''#if defined(__linux__)
    constexpr uint32_t WIDTH{12};
#else
    constexpr uint32_t WIDTH{1};
#endif
''','')
change('coins.h','''    //! The latest input not yet being fetched. Workers atomically increment this when fetching.''','''#if defined(__linux__)
    static constexpr uint32_t WIDTH{32};
#else
    static constexpr uint32_t WIDTH{1};
#endif
    //! The latest input not yet being fetched. Workers atomically increment this when fetching.''')
change('coins.cpp','''    for (auto& input : inputs) {
        Assert(!input.ready.test_and_set(std::memory_order_release));
        input.ready.notify_one();
    }''','''    // The consumer advances strictly in order. Publish the entire group
    // through its first entry, including a short final group.
    auto& ready{inputs.front().ready};
    Assert(!ready.test_and_set(std::memory_order_release));
    ready.notify_one();''')
change('coins.h','''            // We advance the tail since the input is cached and not accessed through this method again.
            auto& input{m_inputs[m_input_tail++]};
            // Wait until the coin is ready to be read. We need acquire so we match the worker thread's release.
            input.ready.wait(/*old=*/false, std::memory_order_acquire);''','''            // Only this thread advances the tail, one matching entry at a
            // time. The first acquire covers all subsequent coins in the group.
            auto& input{m_inputs[m_input_tail]};
            if (m_input_tail % WIDTH == 0) {
                input.ready.wait(/*old=*/false, std::memory_order_acquire);
            }
            ++m_input_tail;''')
change('coins.h','''        //! Workers set this after setting the coin. The main thread tests this before reading the coin.''','''        //! Only the first entry in each group signals completion to the main thread.''')
change('coins.h','then publishes each result in input order. Different','then publishes the group via its first entry. Different')
change('coins.h',""" * requested outpoint. On a match, m_input_tail is advanced and the entry's ready flag is waited on with an acquire
 * memory order until a worker has finished fetching it. The coin is then moved out and returned.""",""" * requested outpoint. On the first match of each group it waits for the worker to publish all results.
 * Each match advances m_input_tail by one. The coin is moved out and returned.""")
change('dbwrapper.h','size_t READ_GROUP{16};','size_t READ_GROUP{32};')
change('leveldb/db/db_impl.cc','constexpr size_t kMax = 16;','constexpr size_t kMax = 32;')
change('test/coinsviewoverlay_tests.cpp','BOOST_AUTO_TEST_CASE(fetch_inputs_from_db)', '''BOOST_AUTO_TEST_CASE(group_publication_boundaries)
{
    CCoinsViewDB db{{.path = "", .cache_bytes = 1_MiB, .memory_only = true}, {}};
    CCoinsViewCache base{&db};
    CoinsViewOverlay view{&base, MakeStartedThreadPool()};
    for (const int count : {1, 2, 31, 32, 33, 63, 64, 65, 257}) {
        CBlock block;
        CMutableTransaction coinbase;
        coinbase.vin.emplace_back();
        block.vtx.push_back(MakeTransactionRef(coinbase));
        CMutableTransaction tx;
        for (int i = 0; i < count; ++i) {
            tx.vin.emplace_back(Txid::FromUint256(uint256(i + 1)), 0);
        }
        block.vtx.push_back(MakeTransactionRef(tx));
        PopulateView(block, db);
        for (int pass = 0; pass < 8; ++pass) {
            const auto guard{view.StartFetching(block)};
            // Alternate early teardown and crossing each publication boundary.
            const int limit{pass % 2 ? count : count / 2};
            for (int i = 0; i < limit; ++i) {
                const auto& prevout{tx.vin[i].prevout};
                BOOST_CHECK_EQUAL(view.AccessCoin(prevout).out.nValue, 1);
                BOOST_CHECK(!base.HaveCoinInCache(prevout));
            }
        }
    }
}

BOOST_AUTO_TEST_CASE(fetch_inputs_from_db)''')
