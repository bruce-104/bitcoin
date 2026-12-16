# Bitcoin Core LevelDB read-ahead · Exact reads for point lookups

**Keep [Precise](patches/ppoint-master.patch) as the reference. Reject both positional readers for general use.** They preserved the read savings on this Linux VM. Neither consistently improved both CPU and guest read requests over Precise. Both retained hundreds of extra file descriptors. The cache-enabled reader did improve first-pass RPC time in both orders. That narrower result merits further testing if point RPCs are the primary workload.

[Explore all 32 native runs offline](report.html) · [Cost breakdown and controls](docs/findings.md) · [Individual runs and matched changes](docs/native.md) · [Block intervals](docs/periods.md) · [Cache-size model](docs/capacity.md) · [Checks](docs/checks.md) · [Method](docs/method.md) · [Reproduce](docs/reproduce.md)

This independent study uses [Bitcoin Core f1a8c07a](https://github.com/bitcoin/bitcoin/commit/f1a8c07a0728a37819f29d5d2fd3d856e948f981) and the exact subtree of [will’s PR 70](https://github.com/bitcoin-core/leveldb-subtree/pull/70), checked at the start of this round. The original personal Library ZIP remained unavailable. These results use independently populated, verified mainnet states from the earlier work in this archive. No other optimisation project is included. All research branches are local. No changes have been submitted upstream.

## What changed

| Build | Point data block on a cache miss | Production diff vs master |
|---|---|---:|
| Master | Ordinary mapped read when mmap is available | 0 |
| [Precise](patches/ppoint-master.patch) | Hint only the selected range after the optional filter | +34 / −1 |
| [Copy](patches/rcopy-master.patch) | Exact positional read into LevelDB’s existing buffer, transient uncompressed copy | +110 / −14 |
| [Keep](patches/rkeep-master.patch) | Same positional read, allow the ordinary block cache to retain the copy | +110 / −14 |

The two new builds differ by [one cache decision](patches/rkeep.patch). Both retain the existing mapping for ordinary reads and walks. They ask for `POSIX_FADV_RANDOM` once per eligible open file description. If a descriptor slot or the advice is unavailable they fall back to the mapped point hint. [The source ledger](results/builds.csv) includes test-line counts, exact trees and binary hashes. The [small source bundle](patches/positional.bundle) requires the pinned master object. The new branches change the bundled reader interface. Consensus, disk format, serialization, flush, write and recovery logic are unchanged.

## Cold validation on a populated mainnet chainstate

Each node validated the same 1,216,665 transactions from height 965,000 to 965,288 with the default database cache. The values below are medians of two opposite orders. The clock covers local block submission through the final response. Times are seconds. Process reads are decimal GB. Requests are completed reads on the **whole guest virtual device**. They include other activity. Physical media traffic is unknown. The guest’s 8 MiB read-ahead setting is unusually large.

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|
| Master | 57.920 | 137.030 | 4.150 | 11.361 | 4,563.5 | 11,464 |
| Precise | 63.707 | 160.815 | 15.530 | 5.024 | 489,382.5 | 5,660 |
| Copy | 62.817 | 158.470 | 23.980 | 5.024 | 489,414.5 | 1,228 |
| Keep | 64.534 | 160.500 | 24.710 | 5.024 | 489,425.5 | 1,251 |

* **Against master**, Copy read 6.34 GB less (−55.78%). It took 4.90 seconds longer (+8.45%), consumed 21.44 more CPU seconds (+15.65%) and issued about 107 times as many guest read requests. All selective readers missed the 5% CPU target here.
* **Against Precise**, Copy saved 2.345 CPU seconds at the medians (−1.46%) while using 8.45 additional kernel seconds (+54.41%). The paired total CPU differences were −12.77 s and +8.08 s. Keep’s were −15.66 s and +15.03 s. Guest counts rose by 32 and 43 at the medians. Neither represents a useful reduction. The apparent winner changed with trial order even [after excluding the first block](docs/periods.md).
* **What the CPU counters show.** Copy reduced median minor faults from 818,079 to 276,177, while Linux read-call counts rose from 669 to 721,682. Prevout workers used 30.245 CPU seconds compared with 30.995 for Precise. The kernel component of that worker time rose from 10.495 to 19.405 seconds. The change moved costs between user and kernel time and left roughly half a million voluntary worker switches. There is no clear overall CPU win.
* **RSS needs context.** Copy’s validation peak was 78.3% below Precise’s. Both left 44.2% of original table pages resident. The kernel can hold pages without mapping them into the process. Once the live full hash finished, every reader’s peak approached 11.6 GiB. The new builds held 354 descriptors at validation end versus 20 for both controls. Lower process RSS does not resolve overall memory consumption or the descriptor risk.

## Low memory

This group covered the first 36 blocks with 171,454 transactions, `-dbcache=64` and an additional 8 GiB held outside Core on the 16 GiB guest. Each build has two observations.

| Build | Wall s | CPU s | Process GB | Guest requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|
| Master | 61.275 | 117.145 | 200.295 | 767,960 | 1,101 |
| Precise | 9.310 | 24.670 | 2.025 | 80,905 | 2,085 |
| Copy | 9.003 | 23.235 | 2.024 | 80,804 | 1,047 |
| Keep | 11.441 | 23.810 | 2.024 | 81,143.5 | 1,051 |

Copy cut 198.27 GB (98.99%), 687,156 requests (89.48%) and 52.27 seconds (85.31%) against master. Precise achieved nearly the same read savings. The 101-request advantage of Copy over Precise inside validation reverses when the window runs from launch through shutdown, at 81,310.5 versus 81,171.5. The cgroup recorded over 45 million file refaults on each master run. All pressure runs completed five batch flushes and one compaction through shutdown with identical 22,431,744-byte growth in the snapshot database. This pressure regime provides evidence of costly repeated eviction on this VM. It does not establish typical node behaviour.

## Scans, warm data and point queries

* After 288 blocks, the [same-node hash](docs/findings.md) took 77.03 s on master, 84.56 s on Precise, 83.65 s on Copy and 84.65 s on Keep. Copy’s 8.6% regression misses the 2% target. The combined validation and scan clocks were 134.95, 148.27, 146.47 and 149.19 s. The selective readers had left roughly 309,000 separate gaps in the original files. The scan read the missing data and largely erased the byte savings.
* Fresh, cold full scans on separate nodes at the starting checkpoint took 80.52 s on master, 83.88 s on Precise, 85.68 s on Copy and 80.91 s on Keep. All read approximately 11.37 GB. Only Keep was within 2% of master on that single pass (+0.48%). None met the target in the repeated live-scan comparison. The fresh and post-validation hashes cover different heights and pending flush work.
* On a warm 144-block restart from the later checkpoint, wall times were 27.18, 28.41, 28.87 and 27.22 s in the same build order. Copy and Keep still used 6.95 and 5.03 kernel CPU seconds versus 3.23 for Precise. One pass per build cannot establish a small effect. The two fixtures share 99.67% of the later table bytes.
* Over 16,384 distinct real outpoints, first-pass median wall times were 9.90, 5.36, 5.04 and 4.83 s. Keep was 9.84% faster than Precise at the medians with identical process reads of 1.486 GB. The paired wall differences were favourable in both orders. Guest request differences changed sign. All eight immediate repeat passes had zero guest read requests and no Linux read system calls in the node. Application-level caching can absorb the repeat.

## Why the guest request count barely moved

A separate [diagnostic executable](patches/counters.patch) emulated the four policies and counted work on another 288-block pass per policy. All four requested 721,525 data blocks totalling 2,982,501,845 bytes. Copy issued 721,013 positional reads and 512 mapped hints. Keep served 16,396 accesses from the block cache (2.27%) and still inserted 704,617 blocks, amounting to 2.91 GB of cumulative insertions. It issued 512 mapped hints as well. Each policy submitted 62,068,276 bytes of snapshot write batches through shutdown. The diagnostic clocks are excluded from the native comparison.

A file call avoided on a repeated key can save CPU even when no guest read would have occurred. The [earlier trace](../pointcost/docs/trace.md) predicted about 489,000 separate missing page ranges. Copy and Keep changed how the node consumes a selected block. They left the set of pages needed for cold validation nearly identical. The [logical ledger](results/logical.csv) gives the application, table and storage counters separately.

## How much could a larger cache help?

* **Rebuilt database.** A separate test used 10,408,446 genuine coin entries in a new 70-table layout. With an 8 MiB LevelDB cache Keep still issued 15,078 positional reads on the repeated 16,384-key pass. With 96 MiB that fell to zero, and the median repeat CPU cost fell from 99.75 ms to 43.87 ms. Both had zero guest reads on repeat. On the first pass with 8 MiB, master read 718.59 MB in 318 ms against Copy’s 350.71 MB in 1,532 ms. Reading fewer bytes did not guarantee a faster lookup workload. This is a [synthetic layout and access test](docs/findings.md#rebuilt-subset-separate-mechanism-test) outside the node.
* **Recorded mainnet trace.** In a separate [240-configuration replay](docs/capacity.md), raising the logical block-cache limit from 1 MiB to 4 GiB at a fixed admission delay added hits exclusively on ranges already fully resident in the earlier trace. All 4,871 repeated point requests with missing pages followed another access to the same block within 35 trace positions and the same Bitcoin block. Overlapping reads may already have been in flight. This model holds the old page masks fixed. It provides no hardware timings or predictions of reclaim under a larger cache.

## Decision and scope

The 20 native validation sessions reproduced every expected block tip. Each clean restart in the stock reader reproduced the count, amount and full UTXO commitment. There were 165,732,866 outputs at [965,036](../results/result-36.json) and 165,542,149 at [965,288](../results/result-288.json). All eight live and four fresh hashes matched. All 262,144 replies across first and repeated RPC batches matched the reference digests. Corrected builds each passed 853 Core unit cases, 18 functional variants and five LevelDB suites. The [Keep recovery test](results/tests/rkeep-crash.log) passed all 40 interrupted-write rounds, including 22 crashes during restart. A failed descriptor test in the initial design is preserved alongside the correction, 20 focused test runs and 10 POSIX fallback checks.

This is evidence about populated mainnet validation and queries on one virtual disk. Full IBD, new full-scale snapshot import/export, multi-day background validation, different kernels, low descriptor limits in production, non-Linux builds, and independent physical devices remain unverified. Regtest coverage of related paths cannot establish throughput on those workloads. The earlier [window model](../pages/results/windows.csv) illustrates why narrower read-ahead might change the result. No additional hardware or system tuning was used.

**Upstream assessment.** The positional branches have poor prospects given their extra descriptor budget, interface changes and inconsistent CPU benefit. Preserve the smaller existing PR as the comparison point. The next useful experiment is an independent mainnet chainstate on a host with a narrower default, ideally an SSD and a rotational device with per-device counters, repeated matched orders, a descriptor-constrained case and the same live hash. Keep real pressure and ordinary runs separate. There is no basis here to propose the new code upstream or to begin combined optimisation development.
