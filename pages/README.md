# Bitcoin Core LevelDB read-ahead · What happens on a table’s first read?

**Keep precise point prefetch as the small reference patch. Keep Ordered for CPU research. Do not adopt the wider batch opening.** In both cold orders, a larger first read saved about 32,000 guest requests. It required roughly 436 MB more reads, and the CPU benefit changed sign. On a later restart it saved almost no requests. The large gain over master under memory pressure was already present with precise point hints.

[Explore the measurements offline](report.html) · [Individual runs](results/runs.csv) · [Median, min, max and MAD](results/medians.csv) · [Paired differences](results/paired.csv) · [Differences between medians](results/comparisons.csv)

This standalone study rebuilds four native binaries on [Bitcoin Core master f1a8c07a0728a37819f29d5d2fd3d856e948f981](https://github.com/bitcoin/bitcoin/commit/f1a8c07a0728a37819f29d5d2fd3d856e948f981). The previous master had different transaction deserialisation. All times in the comparisons below use the new base. The code stays local. No work from the two other optimisation projects is included.

## What changed

* [Precise](patches/ppoint-master.patch) imports [will’s LevelDB subtree PR 70](https://github.com/bitcoin-core/leveldb-subtree/pull/70) exactly. It hints the mapped block of a point lookup after the index and optional filter. It leaves ordinary read-ahead enabled for iterators and compaction.
* [Ordered](patches/pordered-master.patch) stages up to twelve prevout reads per worker with the [previous non-recursive design](../fifo/docs/design.md). This version includes the decoder cleanup with exact hints. It has no delayed widening.
* [Batch open](patches/pbulk-master.patch) adds [14 lines and removes three](patches/pbulk.patch) on top of Ordered. On a staged table-cache miss it asks for the final fifth of the table, capped at 6 MiB. It does so before the natural footer read. Scalar opens, iterator opens and cache hits do not request this suffix. Point hints remain exact. The aim is to fill one contiguous range before many small requests fragment the remaining work.

The [method](docs/method.md) describes the implementation, the closed clones, 8 MiB guest read-ahead setting and measurement boundaries. GB are decimal process read bytes. Requests are whole-guest virtual device reads. The available counters cannot establish physical storage traffic or predict results on physical SSDs or HDDs.

## 288 blocks from 965,000

These are separate medians of two opposite orders with cold source tables and the default database cache. Each run submitted 1,216,665 genuine transactions with all ordinary checks, `-assumevalid=0` and no peer traffic. The validation clock excludes launch, staging, shutdown and independent hashing.

| Build | Wall s | CPU s | Kernel s | Read GB | Guest requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|
| Master | 60.437 | 142.565 | 4.690 | 11.361 | 5,469 | 11,464 |
| Precise | 64.666 | 167.025 | 16.445 | 5.024 | 489,810 | 5,671 |
| Ordered | 63.666 | 160.280 | 12.390 | 5.025 | 489,923 | 5,648 |
| Batch open | 65.088 | 161.430 | 12.865 | 5.460 | 457,635 | 6,042 |

**Compared with Precise**, Ordered saved 6.745 CPU seconds (4.04%) and 4.055 kernel seconds (24.66%) at the medians. The paired total CPU changes were −13.71 s and +0.22 s. The two kernel CPU changes were −5.18 s and −2.93 s. The scheduling change mainly addresses waiting and kernel work. It left request counts effectively unchanged.

**Compared with Ordered**, Batch open saved 32,288 requests (6.59%). It read 435,777,536 more bytes (8.67%), about 13.5 kB per guest request avoided. Peak RSS rose 393 MiB (6.97%). It took 1.422 s longer (2.23%) and used 1.150 more CPU seconds (0.72%). The opposite orders put bounds on what can be claimed.

| Order | Request change | Process read change | CPU change | Elapsed change |
|---|---:|---:|---:|---:|
| Ordered before Batch open | −32,191 | +434.3 MB | −3.50 s | −0.470 s |
| Batch open before Ordered | −32,385 | +437.2 MB | +5.80 s | +3.313 s |

**Compared with master**, Batch open still saved 5.90 GB (51.94%) but used 18.865 extra CPU seconds (13.23%), took 4.651 s longer (7.70%) and issued about 84 times as many requests. Ordered saved 55.77% of reads and used 12.43% more CPU. Both missed the 5% CPU target. The first and second Precise runs differed by 28.57 CPU seconds. Two pairs do not resolve small differences in overall CPU or elapsed time.

## 36 blocks with memory pressure

Each fresh node had 64 MiB database cache. The harness held 8 GiB of anonymous memory from before cache preparation through shutdown. The 36 blocks contained 171,454 transactions. All four builds appear in both orders.

| Build | Wall s | CPU s | Read GB | Guest requests | Peak RSS MiB | Anonymous at end MiB |
|---|---:|---:|---:|---:|---:|---:|
| Master | 70.076 | 118.460 | 198.473 | 740,089.5 | 1,102 | 581 |
| Precise | 10.881 | 29.755 | 2.024 | 80,972.5 | 2,092 | 579 |
| Ordered | 8.811 | 22.265 | 2.024 | 80,804.5 | 2,088 | 567 |
| Batch open | 9.589 | 23.740 | 2.664 | 75,755.5 | 2,333 | 573 |

Ordered saved 61.265 elapsed seconds (87.43%), 96.195 CPU seconds (81.20%), 196.449 GB (98.98%) and 659,285 guest requests (89.08%) versus master. File refaults in the guest cgroup were 45.9 million and 45.4 million on master, versus 7 and 1 on Ordered. **The low-memory RSS target failed.** Ordered’s peak was 89.5% above master and Batch open’s was 111.8% above master. These peaks include reclaimable pages. Endpoint anonymous RSS was much closer. All eight stopped databases grew by 22,431,744 bytes. No completed batch flush or compaction occurred inside a validation interval.

Batch open saved 5,049 requests relative to Ordered (6.25%) at a cost of 639.7 MB (31.61%), about 127 kB per request avoided. Its median CPU was 6.62% higher and elapsed time 8.84% longer. The individual time changes were +1.764 s and −0.206 s. This early penalty is large enough to reject unconditional widening for general use.

## Later restart and full scan

A stock clone first validated through 965,144, was stopped, reopened, fully hashed, then closed. It shares 99.67% of its source table bytes with the original. Each comparison then restarted on that same checkpoint, validated 637,198 transactions through 965,288 and requested a full `gettxoutsetinfo` hash on the active node. These are two reversed orders. They overlap the original block sequence and are a separate workload.

**Startup matters.** The logs record verification of the last six blocks and 25,537 transactions. Master began validation with about 30.6% of source pages resident. The other builds started with about 12.5%. The first three columns below are cumulative Linux process reads from launch. The last column includes the whole guest from just before launch through node stop.

| Build | Before validation GB | Through validation GB | Through scan GB | Scan s | Change in scan time | Guest requests through stop |
|---|---:|---:|---:|---:|---:|---:|
| Master | 3.495 | 11.412 | 11.412 | 83.154 | — | 4,258 |
| Precise | 1.423 | 3.175 | 11.413 | 88.924 | +6.94% | 413,170.5 |
| Ordered | 1.423 | 3.175 | 11.414 | 87.604 | +5.35% | 413,319.5 |
| Batch open | 1.426 | 3.177 | 11.415 | 86.405 | +3.91% | 413,526 |

All six selective scans missed the 2% regression target. The selective builds had about **183,000 gaps** in the resident page map. Their scans needed another 8.24 GB each. Master had 13 or 7 gaps. The process byte advantage disappeared by the end of a full pass. Validation and scan together took 112.57 s for master, 119.95 s for Precise, 117.96 s for Ordered and 115.64 s for Batch open. These sums exclude startup and stop. The timed validation interval alone would miss the scan cost.

Batch open issued 223,418.5 guest requests during validation versus 223,258.5 for Ordered, a difference of +0.07%. The 6.59% reduction at the original snapshot did not generalise. The [trace and smaller-window model](docs/windows.md) also predicts a larger relative byte cost for the fixed suffix on a narrower-window device. It cannot replace physical testing.

## Warm screening pass

All four runs started from the 965,000 fixture with the source tables warmed. Measured process reads were below half a megabyte per run. Each row is one observation, in the order shown.

| Build | Elapsed s | CPU s | Kernel s | Process read bytes | Guest requests |
|---|---:|---:|---:|---:|---:|
| Master | 60.317 | 147.19 | 5.56 | 466,944 | 42 |
| Batch open | 58.961 | 143.43 | 5.69 | 40,960 | 18 |
| Ordered | 59.149 | 143.09 | 5.42 | 69,632 | 17 |
| Precise | 57.159 | 139.56 | 5.07 | 94,208 | 25 |

The warm pass gives no convincing evidence of a performance gain from staging or widening. Its small storage counters can be affected by other guest activity. Additional randomised repetitions would be needed to quantify the cost of hot lookups.

## Why the request reduction disappeared

A separate [instrumented executable](patches/counters.patch) ran two full diagnostic passes with the suffix suppressed or enabled and one later restart with it enabled. The node’s timings from these passes are excluded. The [logical counters](results/logical.csv) distinguish requested data from bytes attributed to process storage reads.

| During validation | Exact control, 288 | Batch open, 288 | Batch open, later 144 |
|---|---:|---:|---:|
| Distinct original tables already mapped before validation | 1 | 1 | 332 |
| Chainstate key lookups | 721,013 | 721,013 | 382,500 |
| Data-block hints | 721,525 | 721,525 | 385,331 |
| Logical data-block GB including trailers | 2.983 | 2.983 | 1.592 |
| Additional suffix hints | 0 | 354 | 0 |
| Requested suffix GB before alignment | 0 | 2.202 | 0 |
| Mapped LevelDB read GB including metadata | 3.338 | 3.336 | 1.592 |
| Process GB per logical table GB | 1.505 | 1.636 | 1.100 |
| LevelDB append bytes in validation | 0 | 0 | 0 |

At 965,000 the additional requests cover data that overlap with ordinary footer reads and later point reads. Their summed hint lengths are much larger than the extra guest traffic. Multiple workers can miss the same table cache concurrently. The diagnostic counted opening calls, not distinct table files. Point hints can also outnumber successful key lookups because more than one candidate table can be searched. The two full diagnostic runs requested exactly the same key bytes, value bytes and data-block bytes. None reported an advice error.

At 965,144 the active node had mapped all 332 original tables by the pre-validation sample. It issued 42,115 point hints before timing began. **No new table mapping or suffix hint occurred during the 144 blocks.** The first-open policy had no opportunity to act. Small timing differences on this workload are not evidence of a faster opening strategy.

The counters cover chainstate DB keys and values, plus process-wide LevelDB random-file reads and file appends, with separate storage counters. Through shutdown the two full diagnostic runs each counted 124,965,847 LevelDB append bytes and 62,068,276 chainstate write-batch bytes. These counters overlap and should not be added. They exclude Core writes outside LevelDB. The ratio uses instrumented table bytes as the denominator. It is sensitive to what the page cache holds before measurement. It cannot establish physical amplification. Flush activity through stop is reported separately.

## Verification and recommendation

All **28 native replays and three instrumented controls** matched every submitted tip and the count, amount and full UTXO commitment on independent stock-reader restart. The eight additional live scans also matched. The [965,036 endpoint](../results/result-36.json) has 165,732,866 UTXOs. The [965,288 endpoint](../results/result-288.json) has 165,542,149. The 360-file and 362-file manifests were unchanged after all tests on mainnet data. Both [source refs](results/environment.log) were still current at the final remote check.

The [suite report](docs/checks.md) and [source ledger](results/builds.csv) detail 855 Core unit cases, 18 functional variants, five LevelDB suites, five malformed-coin regtests, 40 interrupted-write rounds on the new build, the two focused harnesses and the exact builds. The [reproduction guide](docs/reproduce.md) covers the offline audit, a new checkout, the two startup fixtures and independent reader checks. The original personal Library archive was inaccessible. All mainnet data used here were independently reconstructed in the earlier study and reused locally.

A full scan following validation erased the byte savings and missed the elapsed-time target on this guest. The next useful experiment is a separate scan study on partially resident tables. Compare exact point hints and unmodified master first. Measure the timing of the first iterator reads, missing runs, scans stopped early and complete scans on independently populated, narrow-window SSD and seek-limited storage. A change to scan scheduling should be rejected if it merely shifts work outside the timer, increases sparse-read traffic or affects correctness. Avoid further fixed-width tuning on this same trace.

The simple precise proposal remains the practical reference because it captures the pressure benefit with 34 production additions. The warning-clean Ordered patch reduces kernel CPU in the long cold comparisons, at the cost of a much larger API change. Its overall CPU and live scan results still miss the targets. Neither experimental branch is ready for upstream submission. No combined development, publication or remote push was performed.
