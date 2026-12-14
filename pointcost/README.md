# Bitcoin Core LevelDB point-prefetch costs

**Keep precise prefetch as the reference implementation. Retain delayed widening for research only.** The delayed build reduced CPU and request count in both of the matched default-worker cold comparisons. It gave up 560 MB of read savings, used more memory than precise prefetch and did worse under pressure. It still exceeded the CPU target against master. The scheduling experiments show a different way to reduce CPU, with an important dependency on how far ahead the application can know which data blocks it will need.

This is a standalone continuation of [the selective study](../followup/README.md) and [the independent replication](../README.md). It adds six native alternatives, a diagnostic build, two page models and an actual offset replay on the original files. It contains no changes from the other optimisation projects. No upstream submission, push or comment was made.

## Native results

Each validation starts from the same closed, verified mainnet database at height 965,000. The long workload validates 1,216,665 transactions across 288 blocks with a cold start, default database cache and eight prevout workers. All timings are seconds. GB is decimal. These are process read bytes and whole-guest read requests on one Linux VM. **Physical storage I/O was unavailable.**

| Median | Master, 2 runs | Precise, 3 runs | Delayed, 2 runs | Delayed vs master |
|---|---:|---:|---:|---:|
| Validation time | 59.28 | 64.83 | 62.83 | +3.55 (+5.99%) |
| Total CPU | 137.25 | 168.00 | 162.32 | +25.08 (+18.27%) |
| Kernel CPU | 4.35 | 16.22 | 15.42 | +11.07 (+254%) |
| Process reads GB | 11.391 | 5.024 | 5.584 | −5.807 (−50.98%) |
| Guest requests | 5,857 | 489,766 | 466,473 | +460,616 (79.6× as many) |
| Peak RSS MiB | 11,454 | 5,652 | 6,165 | −5,289 (−46.18%) |

![Cold validation results for all eight native policies. The delayed policy remains just inside half of master's read volume.](results/costs.png)

The two directly matched comparisons ran in opposite orders. Their precise control medians were 64.96 s, 168.51 CPU seconds and 489,616 requests. Delayed prefetch saved **2.14 seconds elapsed (3.29%), 6.19 CPU seconds (3.67%) and 23,143 requests (4.73%)**. It read 11.14% more bytes and raised peak RSS by 8.89% versus that precise control. Most CPU savings occurred in user space. In both pairs the kernel CPU reduction was smaller, with a median of 0.73 s. At four workers the request reduction continued but total CPU increased. At sixteen workers the reduction versus precise was 3.31% for CPU and 4.83% for requests, still 16.15% more CPU than the corresponding master run.

The precise implementation imports [will's bitcoin-core/leveldb-subtree PR 70](https://github.com/bitcoin-core/leveldb-subtree/pull/70). The [delayed change](patches/defer.patch) adds nine net production lines to that implementation. On Linux, it widens a single mapped point hint on the 512th use of a mapping, up to 3 MiB or one eighth of the file. Other point reads keep exact hints and the sequential iterator keeps its ordinary policy. There is no new user option. The threshold was chosen on this same trace. It does not detect memory pressure directly.

[The full cold comparison](docs/cold.md) explains why the one-time 2 and 3 MiB hints, two-page alignment, fd-based hints, conventional positional reads and lower worker count were not selected. Several alternatives have only one screening run. The 288-block warm check gave 52.43 s for master, 54.07 s for precise and 55.72 s for delayed. A production warm speedup remains unproven.

## Pressure and sequential access

Two reverse-order comparisons used 64 MiB dbcache, an external 8 GiB anonymous allocation, and 171,454 transactions in 36 blocks.

| Pressure medians | Master | Precise | Delayed | Delayed vs master |
|---|---:|---:|---:|---:|
| Elapsed s | 59.82 | 8.54 | 9.03 | −84.91% |
| CPU s | 118.75 | 21.85 | 23.40 | −80.29% |
| Process reads GB | 216.558 | 2.024 | 2.030 | −99.06% |
| Guest requests | 820,385 | 80,920 | 81,019 | −90.12% |
| Peak RSS MiB | 1,071 | 2,095 | 2,098 | +95.94% |

The pressure benefit largely survived. Precise was faster in both comparisons. Delayed took 0.49 s longer (+5.75%) and consumed 1.55 more CPU seconds (+7.09%) than precise. Master recorded roughly 50 million cgroup file refaults per replay, versus at most four with either point policy. Peak process RSS increased under pressure, mostly in mapped pages. Endpoint anonymous RSS was similar. The 5% memory target is not established. [Individual runs and memory details](docs/pressure.md) include the larger first-use control.

In [six full UTXO scans](docs/queries.md), the delayed median was 81.05 s versus 80.74 s for master (+0.38%). Its individual comparisons were +0.78% and −0.03%. Precise took 81.91 s (+1.44%), including one +2.03% result. Two pairs cannot guarantee a regression below 2%.

For 16,384 genuine cold prevout queries, delayed and precise prefetch both read 1.486 GB versus 11.270 GB for master. Their median elapsed times were 4.36 and 4.50 s versus 7.93 s. The warm comparison reversed with order.

## Where further work could help

A diagnostic build observed 721,525 hints spanning 2.983 GB of logical data blocks with trailers. Of these, 714,314 touched exactly two pages. The [trace model](docs/trace.md) predicted 488,656 missing page runs versus 489,725 guest requests in the measured run. Merging adjacent holes with perfect knowledge of one block saved only 0.28% in the model.

In a separate [read-only replay on the real table files](docs/scheduling.md), a single thread with 8, 16 and 128 outstanding precise hints took 34.27, 20.79 and 15.54 seconds respectively at the medians. It read the same 5.028 GB and issued roughly 490,000 guest requests each time. This isolates scheduling. It gives no estimate of the speedup over the node's parallel lookup queue. A 16-block scheduler reduced guest requests to 426,591 at 5.409 GB in the separate first sweep, but required knowledge of future table offsets. Sorting without extra reads did not give a consistent improvement in both directions.

The hot-file test found a lower per-call cost for descriptor advice, about 216 ns versus 283 ns for mapped advice. The full-node fd variant still spent 16.85 s in kernel CPU versus 16.74 s for precise. Avoiding hot syscall overhead alone is unlikely to solve the cold validation cost.

## Validation and handoff

All 29 fresh block replays were checked through shutdown and restarted using an unmodified Core reader. All tips matched in order. Counts, amounts and full commitments agreed with the independent reference endpoints. Six additional full scans matched the 165,734,792-coin starting state. Fourteen RPC lookup passes matched identical query and answer digests. The starting fixture rehash covered all 360 files. The study used no live peer or wallet.

| Endpoint | Restarts | UTXOs | hash_serialized_3 |
|---|---:|---:|---|
| 965,036 | 7 | 165,732,866 | `e2aaaeeabb54ed22db14e77648720c7e73113b8878fec49be83691eaf9563da3` |
| 965,288 | 22 | 165,542,149 | `38db8b9eb1d22dd64d4aa512ac3d27239967696bf70d44ef3d86304305587907` |

The delayed candidate passed 850 Core unit cases and 17 functional variants. The first LevelDB run failed `HiddenValuesAreRemoved`. All five suites passed on rerun and all 240 focused repetitions passed. A separate counted reproduction failed after three hints, far below 512. The same assertion was previously observed on stock. [Failure logs and analysis](docs/tests.md) are preserved. No test expectation or validation rule changed.

## Recommendation

There is no case for changing upstream defaults or opening another PR on these results. The delayed patch keeps about 91% of the bytes saved by precise prefetch in the cold 288-block comparisons and nearly all of the shorter pressure savings. Its fixed threshold adds workload-specific policy without clearing the CPU target. The full 288-block validation is a local mainnet replay. No full IBD speedup has been established.

A future prototype could issue a bounded group of hints for the current block, then read the results through the normal path. It should handle eviction without relying on past page residency. It must avoid repeating the index and Bloom lookup, compete against the actual parallel worker queue and retain prompt cancellation. Before that, test the two reference builds on a second dataset and real SSD and HDD systems with smaller read-ahead windows. The scheduling opportunity may shrink on those devices. Keep the separate disk I/O and UTXO write projects isolated.

The lab branch is `research/point-cost`. The tested candidate is left at `research/point-defer` in the Bitcoin tree. The unchanged comparison remains at `research/leveldb-point`. Run `bash lab/pointcost/src/verify.sh` from the directory containing the lab.

| Resource | Contents |
|---|---|
| [Method](docs/method.md) · [Builds](results/builds.csv) | Protocol, exact revisions, executable digests and source line counts |
| [Individual runs](results/runs.csv) · [Medians and range](results/medians.csv) | Raw counters, file-backed and anonymous memory, startup, shutdown, database growth, flushes and compactions |
| [Matched differences](results/matched.csv) · [Group comparisons](results/comparisons.csv) | Absolute and percentage changes by comparator and cohort |
| [Trace](docs/trace.md) · [Scheduling](docs/scheduling.md) | Simulations, original-table offset replays and hot-call tests |
| [Reproduction](docs/reproduce.md) · [Patches](patches) · [Audit](src/verify.sh) | Local branches, Git bundle, offline verification and fresh runs |
