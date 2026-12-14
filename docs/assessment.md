# Is this ready for Bitcoin Core?

The read-amplification problem is reproducible on a Linux guest with unusually large read-ahead. Blanket MADV_RANDOM is a poor default. The most promising design here is the existing native point-read prefetch proposal. Retain it for research. Its reduction in transferred bytes is compelling under memory pressure, but the results do not justify a general speedup claim or enabling it unconditionally.

## Sustained mainnet test

Each primary row uses the first matched 288-block pair for the cache setting and state. All controls used the original executable. The first 64 MiB cold group also included a separate MADV_RANDOM control. The later 64 MiB cold repeat is reported separately in [sustained.md](../results/sustained.md), which gives the individual comparisons and absolute savings. A warm start had at least 99.994% of original table pages resident when timing began. No other lab tests ran during these trials.

| dbcache MiB | Cold stock s | Cold point s | Cold process GB, stock → point | Cold CPU increase | Warm stock s | Warm point s |
|---|---:|---:|---:|---:|---:|---:|
| 64 | 63.68 | 64.02 | 11.361 → 5.063 | 9.0% | 56.41 | 54.45 |
| 256 | 58.80 | 61.87 | 11.649 → 5.024 | 11.7% | 57.01 | 62.37 |
| 512 | 68.89 | 72.95 | 11.467 → 5.024 | 12.4% | 58.40 | 60.30 |
| 1,024 | 61.10 | 61.28 | 11.361 → 5.024 | 7.1% | 54.99 | 57.38 |
| Default | 55.67 | 64.69 | 11.361 → 5.027 | 21.5% | 59.37 | 57.75 |
| 2,048 | 60.13 | 65.22 | 11.361 → 5.024 | 18.9% | 55.70 | 60.70 |

The six initial cold pairs each showed 55.4–56.9% fewer process read bytes. The median paired change across settings was 55.8% fewer bytes, 50.5% less peak RSS, 5.6% more elapsed time and 12.0% more CPU time. The first 36 blocks were faster in each native run with median savings of 13.1%. The next 252 were slower in each, with median overhead of 9.6%. This split was examined after the short replay. Each timing reflects one replay and one particular transaction sequence.

The six warm pairs recorded 20,480–909,312 bytes of process reads per run. Point prefetch finished faster twice and slower four times. The median across settings was 3.8% more time and 5.9% more CPU. Small differences in a single pair can come from scheduling or guest variation. Automatic and explicit 1 GiB settings produced equivalent allocation budgets and noticeably different run times. These are descriptive medians across configured cases. They cannot substitute for repeated trials on independent systems.

The actual guest request count helps explain the difference between traffic and latency. At an explicit 1 GiB cold start, stock used 6,012 guest read requests and 3.82 kernel CPU seconds. Point prefetch used 489,383 requests and 15.06 kernel CPU seconds. User CPU time was similar at 144.49 and 143.77 seconds. Major faults alone understate the I/O initiated explicitly by WILLNEED. Some requests begin before a mapped page is touched. A claim about a specific syscall's cost would require profiling each build.

The 64 MiB runs flushed during replay. At larger settings the initially populated database remained far larger than the in-memory coin changes. The first comparisons at 256 MiB and above showed zero timed batch completions or compactions. Work still occurred through shutdown. The LevelDB allocation is capped at 8 MiB and rebalanced between snapshot and background states. The additional memory mainly changes the size of the cache above LevelDB. These results do not imply that increasing dbcache causes or fixes storage amplification.

## Limits of the evidence

* Only one KVM guest was available. Host page cache, physical backing media and actual physical reads are unknown. The advertised rotational flag is insufficient to infer HDD performance. No results for physical HDD, SATA SSD or NVMe are claimed. No system-wide kernel tuning was performed.
* The chain was activated by an AssumeUTXO checkpoint. Historical background validation was not supplied on mainnet. The 288-block endpoint remained in IBD mode. The wall time excludes network download, staging, startup and shutdown. This was a validated historical replay and a separate regtest exercise of IBD behaviour. Full genesis-to-tip IBD, long-lived tip operation and later mainnet blocks remain unmeasured.
* The original private archive could not be audited. Different VM cache state, the earlier meter's accounting scope, memory available to the filesystem and table layout can all change the observed magnitudes. The Linux controls test primitives independently. No synthetic number is included in the mainnet aggregate.
* Non-Linux builds and the 32-bit pread fallback were reviewed in source only. Windows and macOS tests are outstanding. Running on devices with smaller read-ahead windows is a priority.
* The repeated measurements share a closed fixture. Each arm gets private writable files and links to the same immutable originals. The closed database was checked before replay. The final full-file rehash log is in results/rehash.log. The stock reader supplies a common verification implementation for all replays. This checks persisted state equality. It cannot rule out a defect shared with the stock implementation.

## Recommended next work

1. On dedicated Linux hosts, record actual storage type, media counters, filesystem, queue read-ahead, kernel, memory and swap. Start with an ordinary SSD/NVMe configuration and an HDD. Test the same trace both below and above the file-cache working set. Avoid changing the global read-ahead setting. Reprovision the fixture if necessary and keep host results separate.
2. Repeat the 288-block cold and warm comparisons with opposite order, including a constrained memory budget. Use at least five matched rounds per primary condition, report run-level changes and pair uncertainty, and separately time steady tip operation and full initial sync. Track full scans, compaction and startup even when favourable.
3. Profile hot and cold range hints separately. Determine how much CPU is in advising, allocating I/O requests, waiting or validation. Investigate bypassing unnecessary hints with existing locality information only if the gain outweighs complexity. A per-lookup mincore probe adds its own syscall. Whole-mapping advice risks shared iterators. No heuristic is ready for production.
4. If the results transfer, send the evidence to the existing subtree discussion only with explicit approval. The current measurements argue against a duplicate PR. Non-Linux CI, forward-porting to the then-current master, repeated scan checks and review of the public LevelDB interface should precede any submission.
5. Defer combined development. If the standalone candidate clears these checks, use the same exact master and fixture for the planned eight independent combinations. Randomise their order within matched rounds, repeat the stock arm and measure interaction effects directly. Two optimisations can reduce the same reads. Their separate percentage savings should not be added.

## Repeat and sequential checks

In the second cold 64 MiB pair the point-only build took 67.846 s against 60.888 s for stock. It used 179.65 CPU seconds against 148.71 and again read 5.063 GB against 11.361. The first 36 blocks took 8.915 versus 10.355 s. The subsequent 252 took 58.931 versus 50.533 s. Across the two cold comparisons at 64 MiB, stock's wall median was 62.285 s (60.888–63.681), versus 65.931 s (64.016–67.846) for native point prefetch. Both repetitions put stock before the native build, with the mapping experiment between them in the first group.

A fresh clone of the 965,000 snapshot was opened for every isolated cold gettxoutsetinfo hash_serialized_3 scan. All five hashes matched the hardcoded checkpoint and the 165,734,792 starting UTXOs. No other full verifier ran at the same time. The stock restart hashes used after block replay were run in groups and are excluded from this performance comparison.

| Order | Stock s | Point prefetch s | Extra s | Extra time | CPU s, stock → point | Process GB, stock → point |
|---|---:|---:|---:|---:|---:|---:|
| Stock first | 83.324 | 86.162 | 2.838 | 3.41% | 80.66 → 83.24 | 11.361 → 11.370 |
| Point first | 85.849 | 88.639 | 2.789 | 3.25% | 83.51 → 86.02 | 11.361 → 11.370 |
| Median | 84.587 | 87.400 | 2.814 | 3.33% | 82.09 → 84.63 | 11.361 → 11.370 |

The metadata extension's single scan was 83.083 s and 11.373 GB. Its single timing cannot establish a scan improvement. The point-only patch misses the 2% scan target in both orders. Most of the difference is user CPU time. The point-data hints are absent from the iterator data path. Neither total I/O nor these two pairs establish why the binaries differ. Isolate iterator cost from serialization and hashing, add a second clean stock build to check compiler and layout sensitivity, and repeat on dedicated hosts before attributing the difference to advising.
