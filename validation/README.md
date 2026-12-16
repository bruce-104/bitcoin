# Reducing validation time and CPU in Bitcoin Core’s point reader

**Keep Group 32 as the lead candidate for validation testing. Keep Precise as the small upstream reference.** Over 288 mainnet blocks at the original settings, Group 32 reduced elapsed time by 7.36% and total CPU by 7.53% compared with Precise. Process reads stayed at 5.024 GB. Relative to unmodified master, the same build used 1.98% more CPU and cut process reads by 55.78%. Under low memory it reduced both time and CPU substantially against master.

[Explore the measurements offline](report.html) · [Individual observations, absolute changes and ranges](docs/tables.md) · [Method and design](docs/method.md) · [Reproduce](docs/reproduce.md) · [Source bundle](patches/validation.bundle)

## Implementation

The [previous experiment](../narrow/README.md) reduced bytes by narrowing the opening read but caused more requests. This experiment returns to the original point ranges and tries to do useful work while those reads are in flight. A worker stages up to 32 input lookups at once. It starts the corresponding reads, completes them in order and signals the consumer once for the whole group. The main thread waits on the first entry. The [incremental change](patches/vgroup-order.patch) adds 23 and removes 19 production lines relative to Ordered 12, plus a boundary and cancellation test. The design still requires an extensive grouped read API compared with the smaller point hint.

| Build | Change | Production lines vs master | Test lines vs master |
|---|---|---:|---:|
| [Master](https://github.com/bitcoin/bitcoin/commit/8e69dc824e5c0a3e4ef88056c21e753454676cb2) | Upstream at build time | 0 | 0 |
| [Precise](patches/vpoint-master.patch) | Exact [LevelDB subtree PR 70](https://github.com/bitcoin-core/leveldb-subtree/pull/70) | +34 / −1 | +75 / −3 |
| [Ordered 12](patches/vorder-master.patch) | Earlier grouped reader with decoder cleanup | +353 / −57 | +130 / −3 |
| [Group 32](patches/vgroup-master.patch) | Larger group with one completion signal | +364 / −64 | +159 / −3 |

The [local build ledger](results/builds.csv) pins the Git trees and binary digests. No changes to consensus checks, signature verification, file format, write policy or system settings were made. All branches remain local. This study uses the project’s independently populated and verified mainnet fixture. The original personal Library archive was unavailable. No work from the separate disk I/O or UTXO write projects was incorporated.

## Validation at the original settings

The node processed 1,216,665 transactions from 965,001 to 965,288 with the default database cache, eight lookup workers per chainstate, `-par=3` and `-assumevalid=0`. Each row is the median of two reversed orders. Elapsed measures local block submission to receipt of the last response. Connect is the sum of Core’s internal block connection timers. CPU sums all node threads. Process GB are decimal. Requests are completed reads across the entire guest virtual device. **Physical media traffic is unknown.**

| Build | Elapsed s | Connect s | CPU s | Kernel s | Process GB | Requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 60.801 | 47.067 | 145.470 | 3.210 | 11.361 | 4,357 | 11,457 |
| Precise | 63.272 | 48.552 | 160.430 | 12.265 | 5.024 | 489,547 | 5,662 |
| Ordered 12 | 58.832 | 44.012 | 149.425 | 9.290 | 5.024 | 489,377 | 5,681 |
| Group 32 | 58.615 | 44.475 | 148.355 | 7.960 | 5.024 | 489,478.5 | 5,681 |

* **Against Precise**, Group 32 saved 4.658 seconds elapsed and 12.075 CPU seconds at the medians. The paired elapsed savings were 4.748 and 4.567 seconds. The CPU savings were 9.82 and 14.33 seconds. Core’s own connection time fell 8.40%. Even [excluding the first 36 blocks](results/sensitivity.csv), the two elapsed savings were 3.11 and 3.94 seconds. The gain extends beyond the opening reads.
* **Against master**, Group 32 cut 2.592 seconds from connection (5.51%), with a decrease in both orders. The elapsed difference changed sign, from 5.053 seconds faster to 0.679 seconds slower. CPU rose by 0.20 and 5.57 seconds. The measured CPU increases were inside the 5% research target at these settings. That result does not establish a general bound.
* **Against Ordered 12**, Group 32 saved only 0.217 seconds elapsed and 1.070 CPU seconds at the medians. Both differences changed sign. Ordered 12 had a slightly lower median connection time. Much of the benefit was already present in the earlier grouped implementation.
* **Why it helped**. The prevout workers recorded 55,205 voluntary context switches versus 496,159 for Precise (−88.87%). Their CPU fell from 22.39 to 17.28 seconds, including 3.87 fewer kernel seconds. Total node kernel time fell 35.10%. Some of the remaining change was in other threads. These timings do not isolate the cost of any one instruction. The roughly 489,000 read requests remain a major limitation on storage with high per-request cost.

## Memory pressure

The short comparison used 171,454 transactions in 36 mainnet blocks, a 64 MiB database cache, eight lookup workers, `-par=3` and an additional 8 GiB held by the harness on a 16 GiB VM.

| Build | Elapsed s | Connect s | CPU s | Process GB | Requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|
| Master | 57.333 | 54.962 | 114.550 | 198.352 | 767,879 | 1,108 |
| Precise | 9.811 | 6.964 | 24.475 | 2.024 | 81,551.5 | 2,094 |
| Ordered 12 | 8.810 | 6.417 | 22.680 | 2.024 | 81,435 | 2,093 |
| Group 32 | 8.754 | 6.356 | 21.310 | 2.024 | 81,564.5 | 2,087 |

Against master, Group 32 cut 48.58 seconds elapsed (84.73%), 93.24 CPU seconds (81.40%), 98.98% of reads and 89.38% of requests. Most of the read savings came from the underlying precise hint. Peak RSS was 88.39% higher than master during pressure. Retaining more mapped pages in the process can coexist with fewer cache refaults. Against Precise, Group 32 saved 12.93% CPU at the medians and reduced CPU in both orders. Elapsed time fell by 2.300 seconds in one order and increased by 0.185 seconds in the other.

## Choosing worker counts

Both additional configurations used the same 288 blocks and default database cache. Each comparison below holds both thread settings fixed. The eight-worker control isolates the change in script parallelism from the change in lookup workers, subject to run-to-run variation. The VM had a four-CPU quota.

| Lookup workers | Build with `-par=4` | Elapsed s | Connect s | CPU s | Kernel s | Process GB | Requests |
|---:|---|---:|---:|---:|---:|---:|---:|
| 4 | Master | 49.352 | 36.680 | 138.825 | 3.180 | 11.361 | 4,398 |
| 4 | Precise | 62.760 | 47.305 | 179.270 | 14.555 | 5.024 | 489,408.5 |
| 4 | Ordered 12 | 52.149 | 37.459 | 156.530 | 9.625 | 5.024 | 489,373.5 |
| 4 | Group 32 | 51.133 | 36.464 | 152.305 | 8.360 | 5.024 | 489,447.5 |
| 8 | Master | 52.735 | 38.921 | 144.630 | 3.810 | 11.361 | 4,723.5 |
| 8 | Precise | 58.317 | 42.719 | 175.710 | 14.315 | 5.024 | 489,433 |
| 8 | Ordered 12 | 51.729 | 37.059 | 155.760 | 10.240 | 5.024 | 489,604 |
| 8 | Group 32 | 52.910 | 37.957 | 156.590 | 8.935 | 5.024 | 489,404.5 |

**For the shortest elapsed time with selective reads**, test Group 32 with `-prevoutfetchthreads=4 -par=4`. It saved 11.627 seconds elapsed (18.53%), 10.842 seconds in Connect (22.92%) and 26.965 CPU seconds (15.04%) versus Precise. Against Ordered 12, savings narrowed to 1.015 seconds elapsed (1.95%) and 4.225 CPU seconds (2.70%). Both orders improved on both measures against both readers. Master still used 13.480 fewer CPU seconds and finished 1.782 seconds earlier at the medians. The slight Connect advantage over master reversed between orders.

**For the lowest CPU use with selective reads**, keep eight lookup workers and `-par=3` on this VM. Relative to that Group 32 configuration, moving to four workers and `-par=4` saved 7.482 seconds elapsed but cost 3.950 CPU seconds. With eight workers and `-par=4`, Group 32 still beat Precise by 5.407 seconds elapsed (9.27%) and 19.120 CPU seconds (10.88%). Ordered 12 was slightly better than Group 32 at those settings, by 1.181 seconds elapsed and 0.830 CPU seconds. Neither margin held in both orders. Thread counts were experimental settings only. The code leaves defaults unchanged.

## Correctness and evidence

All 32 independent stock restarts matched the reference height, tip, UTXO count, total and full serialized UTXO hash. Twenty-four replays ended at [965,288](../results/result-288.json) and eight at [965,036](../results/result-36.json). The [closing manifest check](results/fixture-final.log) matched all 360 starting files. The [run checker](src/check.py) reconciled 7,200 ordered block records. All replays started from the closed state at 965,000.

Group 32 passed [856 Core unit cases](results/tests/vgroup-unit.log), [ten functional tests](results/tests/vgroup-functional.log), [eight additional functional tests](results/tests/vgroup-extra.log) and [five LevelDB suites](results/tests/vgroup-leveldb.log). The grouped reader probe passed three times [natively](results/tests/probe.log) and three times [under ASan and UBSan](results/tests/sanitized.log) with vptr checks excluded. Each execution covered injected failures, snapshots, 800 concurrent groups, compaction and reopening. The compiler estimated a 9,456-byte GetMany stack frame, up from 4,848 in the earlier study. The single-consumer requirement and larger stack frame merit review before integration.

[Run ledger](results/runs.csv) · [Medians and variability](results/medians.csv) · [Paired differences](results/paired.csv) · [Median changes](results/comparisons.csv) · [Intervals](results/periods.csv) · [Per-block timings](results/blocks.csv) · [Completion log](results/completion.log)

## Decision and remaining risks

Group 32 reduced both elapsed and CPU time versus Precise in all six matched long comparisons. It used more CPU than master in every one. The normal-cache request count is still around 489,000 versus roughly 4,400 for master. Fewer worker wakeups did little to change that. For a CPU-first installation with ample memory and this storage behaviour, unmodified Core remains the stronger baseline. Under pressure the cost of repeated reads dominated and selective reads earned back their CPU overhead.

Keep Group 32 local for performance work. Precise remains the simpler upstream candidate. Its smaller patch avoids a new cross-layer API and the group publication invariant. Before proposing the larger change, separate batch width from notification frequency, profile the remaining kernel CPU and compare request latency on target storage. Repeat the matched runs with more orders and time live sequential scans alongside validation. The earlier scan results cannot establish a sub-2% regression for this build.

Each configuration has only two runs per build on one Linux VM with an 8 MiB guest read-ahead setting. These are post-restart validation measurements. They cannot establish a full IBD speedup or physical storage savings. No new crash campaign, cross-platform qualification or combined project test was performed.
