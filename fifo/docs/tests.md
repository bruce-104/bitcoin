# Testing the ordered path

All source changes, binary digests, counts and [test logs](../results/tests) are local. These tests cover the observed builds and Linux test environment. They cannot prove every platform, concurrency interleaving, corruption mode or power-loss outcome.

## Mainnet commitments

All 39 private replay clones reopened under the independent unmodified reader. All 31 long replays and eight short ones matched each ordered block tip and the final transaction output count, amount and hash. The eight additional in-process scans matched the 288-block commitment before shutdown. The raw records include every per-block elapsed checkpoint and the separate verification times.

| Height | UTXOs | hash_serialized_3 |
|---|---:|---|
| [965,036](../../results/result-36.json) | 165,732,866 | `e2aaaeeabb54ed22db14e77648720c7e73113b8878fec49be83691eaf9563da3` |
| [965,288](../../results/result-288.json) | 165,542,149 | `38db8b9eb1d22dd64d4aa512ac3d27239967696bf70d44ef3d86304305587907` |

## Independent checks

| Build | Linked LevelDB probe | Overlay and database wrapper cases | Full Core suite | Functional variants | LevelDB suites |
|---|---:|---:|---:|---:|---:|
| Ordered 12 | 5/5 | 23/23 | 852/852 | 18/18 | 5/5 |
| Grouped serial | 5/5 | 23/23 | — | — | — |
| Ordered 48 | 5/5 | 23/23 | — | — | — |
| Ordered 12 + delay | 5/5 | 23/23 | 852/852 | 18/18 | 5/5 |
| Delay with warning fix | 5/5 | 23/23 | 852/852 | 18/18 | 5/5 |

The 23 focused cases are a subset of the 852. Two new cases exercise mixed cache hits and misses, tombstones, duplicates, pre-existing output values, no cache filling, empty input and sixty rounds of cancelling, partially consuming or exhausting the queue. The existing no-worker suite checks the scalar fallback. The same functional test names under different transport settings count as variants. The [harness](../src/tests.sh) and [additional checks](../../followup/src/extra-tests.sh) cover validation, AssumeUTXO, snapshot creation, chainstate hashing, invalidation, reindexing, reorganisations, lookup errors, relay and IBD behaviour on regtest. LevelDB tests cover DB operations, POSIX files, tables, fault injection and recovery.

The [separate linked probe](../src/stage_test.cc) starts with 35 mapped data hits under checksum verification. Its wrapper observes the order of hints and reads. The public group interface presents windows of 16, 16 and 3 to the database. The serial control alternates one hint with one read. The test compares offsets and the number of filter checks. It also forces rejected hints, I/O failure and a corrupt block, requiring ordinary hint fallback and per-key error statuses. Additional cases cover reused statuses, an always-positive filter over overlapping tables, an older snapshot, deleted records, long and empty keys, compaction and reopen. Four readers issue 800 groups while a writer replaces 48 values in a single batch per epoch. Values within every group must agree. No timed binary wraps a syscall.

The [threshold check](../results/tests/fifo12defer-threshold.log) repeats two file sizes five times each with eight concurrent readers. A separate GCC build ran the linked LevelDB probe five times under [AddressSanitizer and UndefinedBehaviorSanitizer](../results/tests/fifo12defer-sanitized.log). RTTI is disabled by the standalone LevelDB build, so vptr checking is excluded. This instrumentation did not cover the full node. The [compiler report](../results/frames.csv) lists individual frames. In this release configuration `GetMany` used 4,848 bytes of bounded stack, the DB coin view 1,488 bytes, `ReadBatch` 1,104 bytes and `ProcessInput` 304 bytes. These are not whole-thread maxima.

## Corrupt coins across group boundaries

Core's standard abort-on-error test spends one input, which takes the scalar path here. The [extra regtest](../src/bad_coin.py) spends 35 mature coinbase outputs in one transaction, with two prevout workers. The victim node starts from a fresh local database. One deliberately short value is installed while it is stopped. Each case expects the deserialization error, SIGABRT and absence of a missing-input error. On restart the spending block must not be marked permanently invalid. The test then restores the original coin, resubmits the same block, verifies the tip and compares full UTXO hashes with a second node.

All five cases passed at zero-based positions [0](../results/tests/bad-coin-0.log), [11](../results/tests/bad-coin-11.log), [12](../results/tests/bad-coin-12.log), [23](../results/tests/bad-coin-23.log) and [34](../results/tests/bad-coin-34.log). They cover a group start, a boundary, the next group and the last partial group. Only temporary regtest databases were altered.

## Compiler diagnostics

The first decoder reset each output optional before testing whether a value was present. GCC 14 diagnosed two possible uninitialised accesses in the inlined script destructor reached via `emplace`. The [cleanup](../patches/fifo12tidy.patch) moves `reset` to the missing case. For hits `emplace` itself replaces any previously engaged coin. The [isolated build](../src/check_reset.py) reproduced both [warnings](../results/tests/original-compile.log). The [fixed source](../results/tests/tidy-compile.log) compiled with `-Werror=maybe-uninitialized`. The [full rebuilt candidate](../results/tests/build-fifo12tidy.log) was also warning-free. The LevelDB archives match byte for byte. Earlier timing results retain their original branch names. A warning disappearing alone cannot prove memory safety.

## Recovery after interrupted database writes

The [fresh run](../results/tests/fifo12tidy-crash.log) of [feature_dbcrash.py](../src/crash.sh) passed all 40 regtest rounds on the warning-clean delayed build. The test requested 2,500 transactions per round. The three nodes recorded 18, 4 and 2 restarts, with 16 crashes during restart. Test processes ran alongside a separate build for part of this run. No elapsed result from this test is used in the benchmarks. The [earlier interrupted run](../results/tests/fifo12tidy-crash-partial.log) logged the start of iteration 34 and is excluded. These checks exercise simulated write interruption, restart and reorganisation in regtest.

## Limits

The mainnet experiment submits a local contiguous sequence above a loaded snapshot. It does not perform a genesis-to-tip sync, simultaneous background mainnet validation, a long-running reorg or a production storage power cut. Role counts include both chainstates, even when background workers are idle. No hardware-level I/O or power-failure tester, non-Linux runtime, HDD, SATA or physical NVMe device was available.
