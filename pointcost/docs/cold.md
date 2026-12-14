# The CPU and request tradeoff

All values come from this series on the [same mainnet inputs and guest](method.md). The first table includes all native cold default-cache replays with the default eight prevout workers. Trace instrumentation and worker controls are excluded. GB is decimal. CPU includes all node threads. The table uses medians across the stated number of runs. Use [the ledger](../results/runs.csv) for individual flags, counters and timing.

| Build | Runs | Wall s | User s | Kernel s | Process reads GB | Guest requests | Minor faults | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 2 | 59.28 | 132.90 | 4.35 | 11.391 | 5,857 | 441,851 | 11,454 |
| Precise | 3 | 64.83 | 151.78 | 16.22 | 5.024 | 489,766 | 835,471 | 5,652 |
| Delayed | 2 | 62.83 | 146.91 | 15.42 | 5.584 | 466,473 | 789,104 | 6,165 |
| First 2 MiB | 1 | 62.45 | 146.88 | 15.44 | 5.411 | 459,920 | 813,955 | 6,010 |
| First 3 MiB | 1 | 72.16 | 169.38 | 17.55 | 5.596 | 445,503 | 781,588 | 6,188 |
| Two-page alignment | 1 | 63.71 | 151.30 | 14.78 | 6.287 | 435,157 | 762,573 | 6,831 |
| Descriptor hint | 1 | 64.99 | 152.01 | 16.85 | 5.024 | 489,492 | 816,831 | 5,660 |
| Conventional pread | 1 | 65.88 | 144.78 | 26.78 | 6.147 | 579,376 | 387,848 | 1,105 |

The master timings ranged from 56.83 to 61.72 s and CPU from 133.12 to 141.37 s. Precise timings ranged from 63.57 to 66.36 s and CPU from 164.11 to 172.90 s. Delayed timings ranged from 62.51 to 63.14 s and CPU from 160.98 to 163.66 s. The single-pass rows cannot establish small speed differences. Each column is aggregated separately.

## Two comparisons in opposite orders

These use only the two tags with both precise and delayed prefetch. The extra precise run above is useful for the stock comparison and excluded from this subset. Differences are delayed minus precise.

| Metric | Precise median | Delayed median | Absolute change | Change | Defer first | Precise first |
|---|---:|---:|---:|---:|---:|---:|
| Time s | 64.962 | 62.826 | −2.136 | −3.29% | −1.66% | −4.85% |
| CPU s | 168.505 | 162.320 | −6.185 | −3.67% | −1.91% | −5.34% |
| Kernel CPU s | 16.145 | 15.415 | −0.730 | −4.52% | −2.06% | −6.81% |
| Process reads GB | 5.024 | 5.584 | +0.560 | +11.14% | +11.15% | +11.14% |
| Guest read requests | 489,615.5 | 466,473 | −23,142.5 | −4.73% | −4.75% | −4.71% |
| Minor faults | 824,044.5 | 789,103.5 | −34,941 | −4.24% | −2.56% | −5.87% |
| Peak RSS MiB | 5,662 | 6,165 | +503 | +8.89% | +8.72% | +9.05% |

Of the 6.185 CPU seconds saved, 5.455 were in user space. Only 0.730 were kernel time. The repeatable change was fewer small guest requests. The CPU difference is more uncertain. At the medians the extra 560 MB bought one fewer guest request per roughly 24 kB of additional reads. This is an aggregate tradeoff and includes guest activity from other processes. It is not the size of a single I/O.

## Why prefer the delayed experiment for pressure testing?

First use spends extra bytes on every eligible table even when it will see very few queries. The first 2 MiB variant looked attractive at 288 blocks, but the [model](trace.md) placed its first 36 blocks near 2.59 GB versus 2.03 GB for precise. We tested the stronger 3 MiB version under pressure to expose the cost of immediate expansion and chose the delayed version for repeated checks. Its activation point primarily separates the short and long test windows. There is no evidence that 512 is optimal or general.

Two-page alignment removed the most requests at the cost of missing the 50% read-savings target. Switching to conventional reads harmed both request count and CPU. The low RSS for that variant comes partly from leaving page-cache data outside the process mappings. Endpoint anonymous RSS grew to 1,083 MiB versus 753 MiB for precise. The fd-based hint changed the syscall but kept the same mapped demand. Its 489,492 requests versus 489,465 for the paired precise run and 16.85 versus 16.74 kernel seconds provide no reason to retain extra descriptors.

## Four-worker check

The default is eight workers on this four-CPU guest. A separate run changed only the existing prevout option on the three binaries. Comparing across worker counts is exploratory because time and host load differ.

| Four prevout workers | Wall s | Process CPU s | Kernel s | Reads GB | Guest requests |
|---|---:|---:|---:|---:|---:|
| Master | 61.04 | 144.90 | 4.89 | 11.361 | 4,587 |
| Precise | 69.67 | 170.53 | 15.45 | 5.024 | 489,568 |
| Delayed | 70.54 | 174.21 | 14.79 | 5.584 | 466,488 |

The request reduction persisted at 4.71%. The delayed version now used 3.68 more CPU seconds and took 0.87 s longer. Kernel time still fell by 0.66 s. Neither policy approached the 5% CPU target. This check weakens the claim that the default-worker total CPU savings will transfer to other nodes.

## Earlier study

On the same host and pinned master the [previous two native rounds](../../followup/README.md) measured 58.11 s and 141.18 CPU seconds for master, versus 62.25 s and 161.89 CPU seconds for precise. Its 11.361 versus 5.024 GB and 5,007 versus 489,841 requests are close to this series. Their timings demonstrate why cross-session speed comparisons should not be used to select a patch.

## Warm validation check

One warm replay per build started with all 2,776,806 snapshot pages resident before launch. At the timer boundary the counts missing were 0, 5 and 15 in run order. These are screen results. Small read counts and a single comparison make relative byte changes uninformative.

| Run order | Elapsed s | CPU s | Kernel s | Process read bytes | Guest requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|
| Master | 52.43 | 133.02 | 2.18 | 286,720 | 28 | 11,468 |
| Delayed | 55.72 | 143.75 | 4.25 | 53,248 | 13 | 11,470 |
| Precise | 54.07 | 134.96 | 4.71 | 6,049,792 | 861 | 11,408 |

Delayed was 6.27% slower and used 8.07% more CPU than master in this check. Precise was 3.13% slower and used 1.46% more CPU than master. The precise run also recorded 1,533 cgroup file refaults versus 30 for delayed and 103 for master. Warming before launch does not lock pages. Host scheduling and post-launch cache conditions may matter. One trial gives no reliable estimate of a small warm regression.

## Sixteen-worker follow-up

The scheduling tests on recorded offsets made a deeper worker queue worth checking. A further cold 288-block group used the upstream maximum of sixteen prevout threads. Each cell is a single run. All other replay options remained fixed.

| Build | Wall s | CPU s | Kernel s | Read GB | Guest read requests |
|---|---:|---:|---:|---:|---:|
| Master | 54.73 | 135.15 | 2.94 | 11.361 | 5,013 |
| Delayed | 59.76 | 156.97 | 15.17 | 5.582 | 466,536 |
| Precise | 64.13 | 162.34 | 16.63 | 5.024 | 490,210 |

Delayed saved 4.37 s elapsed (6.82%), 5.37 CPU seconds (3.31%) and 23,674 guest requests (4.83%) versus precise. Compared with master it still took 5.03 s longer (+9.20%) and used 21.82 more CPU seconds (+16.15%). The process read reduction versus master was 50.87%. More worker threads and a single thread with multiple outstanding hints have different scheduling and synchronization costs. This experiment cannot justify changing the worker default.

Across four, eight and sixteen workers the delayed request reduction against precise ranged from 4.71% to 4.83%, and kernel time fell in all four comparisons. Total CPU and wall time reversed direction in the four-worker control. The worker groups were performed at different times. Use same-worker comparisons, and avoid ranking the thread counts from these runs alone.
