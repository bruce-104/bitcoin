# Where CPU time could be saved

## Hot calls

The [warmed-file control](../../followup/src/hot.cc) links each native LevelDB library. Ten pairs per policy alternate between explicitly calling Prefetch and omitting it, and rotate build order. A pass reads the ends of 262,144 unaligned 4,101-byte slices on a 32 MiB file. Every pass matches the checksum with zero major faults and zero block inputs. The difference measures incremental thread CPU time with hot pages. [Individual passes](../results/hot.csv) and the [paired summary](../results/hot-summary.csv) are supplied.

| Mapped reader | Min ns | Median ns | Max ns |
|---|---:|---:|---:|
| Precise | 259.8 | 283.4 | 411.2 |
| Delayed | 250.0 | 278.4 | 316.3 |
| First 2 MiB | 253.6 | 274.5 | 309.6 |
| First 3 MiB | 243.2 | 267.5 | 298.7 |
| Round to pairs | 285.5 | 292.6 | 339.1 |
| Descriptor hint | 194.2 | 215.9 | 260.3 |

The hot-file median fell by 67.5 ns using a file descriptor. For scale, even 721,525 calls at that difference amount to about 0.049 seconds. This arithmetic applies only to the measured hot path. The descriptor control in full cold validation did not reduce kernel CPU. Cold page fills and scheduling costs deserve more attention than the hot syscall overhead alone.

## Real files, recorded offsets, no Bitcoin execution

The [method and model](trace.md) explain the coverage assumption, the launch-only file exclusion and page touches. Timings include the initial suffix reads. Each of two sweeps ran in opposite policy order. The order, data samples and checksums come from one diagnostic trace. A group size in blocks refers to perfect knowledge of the LevelDB handles in advance. The guest request count covers all device activity. The CPU figure is for the single replay process.

| Scheduling policy | Wall s, first / second | Median CPU s | Process GB | Guest read requests |
|---|---:|---:|---:|---:|
| Immediate demand | 87.38 / 77.65 | 22.65 | 5.028 | 490,458 |
| Up to 128 hints in original order | 17.64 / 8.46 | 8.58 | 5.028 | 490,045 |
| Sort within block, merge adjacent holes | 8.23 / 9.69 | 5.02 | 5.028 | 488,602 |
| Within block, allow gaps of 64 pages | 10.21 / 10.65 | 6.58 | 5.467 | 451,891 |
| 16 blocks, gaps of 8 pages | 11.51 / 11.97 | 6.76 | 5.409 | 426,591 |
| 72 blocks, gaps of 4 pages | 12.21 / 10.92 | 6.39 | 5.567 | 345,761 |

Overlapping submission and demand helped most versus a deliberately serial dependency on the previous hint. In this comparison the number of requests barely moved. Scheduling can change elapsed time and guest CPU even when it hardly affects byte volume or the number of storage requests. The variability of the 128-hint runs is large. This single-threaded comparison cannot quantify the improvement available over Bitcoin's existing parallel lookup queue.

The sorted one-block algorithm assumes a persistent cache, sorts page numbers and keeps a coverage map. It cut the number of calls including suffixes from 721,344 to 487,622. The actual guest request count fell by just 0.38% relative to immediate demand. Many eliminated calls already targeted hot data. The result also includes different ordering and touch patterns. It does not estimate the effect of any one change in isolation.

A one-block 64-page gap saved 7.86% of guest requests at 8.73% more bytes than immediate demand. The longer schedules approached larger request savings while staying near 5.5 GB. Knowing 72 blocks of future table offsets is a strong assumption. None of the gap policies beat the adjacent-only scheduler on the median time of these two passes. Minimizing request count alone would pick a slower schedule on this guest.
