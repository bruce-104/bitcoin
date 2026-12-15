# What survived pressure?

## Short replays with 8 GiB of other memory in use

On the 16 GiB Linux VM, the harness held an additional 8 GiB allocation from before source-table cache preparation until after shutdown. Each fresh private clone used a 64 MiB database cache, `-maxmempool=8`, `-assumevalid=0` and `-par=3`. Both orders applied 171,454 genuine transactions across blocks 965,001 through 965,036. Each entry below is the median of two observations. See [both orders](ledger.md) and the [raw counters](../results/runs.csv).

| Measure | Master | Precise | Ordered 12 | Ordered + delay |
|---|---:|---:|---:|---:|
| Wall s | 71.327 | 9.803 | 8.791 | 9.356 |
| Total CPU s | 120.750 | 25.540 | 22.400 | 23.895 |
| Kernel CPU s | 88.21 | 3.62 | 2.58 | 2.91 |
| Read GB | 215.534 | 2.024 | 2.024 | 2.030 |
| Guest requests | 848,170 | 81,691 | 81,941.5 | 81,685.5 |
| Peak process RSS MiB | 1,071.1 | 2,093.4 | 2,096.3 | 2,096.9 |
| Final anonymous RSS MiB | 572.3 | 572.3 | 573.4 | 581.1 |
| Cgroup file refaults | 49,847,012 | 7.5 | 139 | 27.5 |

Ordered 12 saved 62.54 elapsed seconds (87.67%), 98.35 CPU seconds (81.45%), 213.51 GB of reads (99.06%) and 766,228.5 guest requests (90.34%) relative to this master comparison. Peak process RSS rose 1,025.2 MiB (95.71%). The under-5% additional memory target failed. Final anonymous memory changed by 1.1 MiB. RSS includes reclaimable file-backed pages and the anonymous sample is an endpoint. Neither describes the entire cgroup. The large difference in file refaults and kernel time is consistent with repeated cache eviction on master. Guest counters cannot establish physical disk traffic.

In the first order Ordered 12 took 8.910 s versus 11.079 s for Precise. In the second it took 8.672 s versus 8.527 s. CPU also crossed over. Kernel CPU was lower in both comparisons. The strong pressure benefit over master is already visible with immediate precise hints. Delayed widening bought no convincing request advantage in this short workload. Its median read volume was 5.88 MB higher than Ordered 12 and both of its times were slower.

## Lower concurrency

A separate cold 288-block comparison used the upstream default database cache and two workers per chainstate. It had no external ballast. The control ran once, so each cell is one observation.

| Measure | Master | Precise | Ordered 12 |
|---|---:|---:|---:|
| Wall s | 62.939 | 90.472 | 65.821 |
| CPU s | 151.48 | 175.90 | 160.24 |
| Kernel CPU s | 5.77 | 14.79 | 10.80 |
| Read GB | 11.361 | 5.024 | 5.024 |
| Guest requests | 4,347 | 489,386 | 489,653 |
| Prevout CPU s | 25.88 | 38.55 | 27.94 |
| Voluntary switches in prevout workers | 3,190 | 491,652 | 144,362 |

Compared with Precise, Ordered 12 saved 24.65 seconds (27.25%), 15.66 CPU seconds (8.90%) and 70.64% of voluntary switches in the prevout pools. It still used 5.78% more CPU and 4.58% more wall time than master. The improvement over immediate prefetch was larger here than at eight workers, consistent with hiding waits when fewer workers would otherwise be available. The result does not justify changing the worker default.

## The request cost changes sign during validation

The longer pressure group keeps 8 GiB of anonymous ballast, uses the upstream default cache and records counters after 19 intermediate blocks and at the end. These are four actual node replays and [80 observations](../results/checkpoints.csv), not 80 independent experiments. Open the [interactive chart](../report.html) to compare the cumulative differences. This series isolates the options for point reads. There was no sustained-pressure master run in this group.

| In execution order | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB | Cgroup file refaults |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precise | 66.189 | 168.45 | 15.89 | 5.0240 | 490,982 | 5,668 | 39 |
| Ordered 12 | 67.119 | 160.45 | 13.30 | 5.0240 | 490,429 | 5,670 | 59 |
| Ordered + delay | 63.037 | 155.59 | 12.80 | 5.5874 | 468,058 | 6,144 | 810 |
| Delay + cleanup | 60.672 | 147.77 | 11.40 | 5.5871 | 467,701 | 6,126 | 850 |

The [sampler](../src/checkpoints.py) takes each intermediate sample before the next submission. The measured sampling work totaled 15–26 ms per run, included in the overall time. This estimate excludes the small cost of dispatching the wrapper. No tuning or threshold change was made during the run. The last build differs from the third only by the optional-reset cleanup. It uses a byte-identical LevelDB archive. The two observations of the same hint policy help test its request pattern. They cannot establish a speedup from the compiler cleanup or control for time drift.

| Blocks processed | Exact GB | Delayed GB | Exact requests | Change with delay | Change with delay after cleanup |
|---|---:|---:|---:|---:|---:|
| 36 | 2.0239 | 2.0298 | 81,777 | +108 | −218 |
| 52 | 2.2781 | 2.4261 | 114,032 | +1,529 | +1,217 |
| 64 | 2.4698 | 3.2213 | 138,574 | +7,760 | +7,395 |
| 72 | 2.5796 | 3.3553 | 152,805 | +6,920 | +6,567 |
| 96 | 2.9006 | 3.6482 | 194,727 | +3,254 | +2,919 |
| 108 | 3.1985 | 3.9199 | 234,281 | −240 | −592 |
| 120 | 3.3655 | 4.0722 | 256,665 | −2,221 | −2,555 |
| 144 | 3.7886 | 4.4585 | 314,475 | −7,237 | −7,614 |
| 288 | 5.0240 | 5.5874 | 490,429 | −22,371 | −22,728 |

The comparator in the lower table is Ordered 12 throughout. At 64 blocks the delayed rule had added 5.6% to the guest request count and 30.4% to bytes. Both wider builds were behind at 96 blocks and ahead at 108. The exact moment is unresolved, and the 108-block differences are small compared with the difference between controls. The advantage grows subsequently. At 288 blocks widening reduced request count about 4.6%, at the cost of another 563 MB. The [model](transition.md) explains how the same action can create more requests now and fewer later. The crossover depends on access order, residency, table boundaries, device policy and subsequent demand. It is not a universal block threshold.

This matters for restart or short sync tests. A workload ending near 64–96 blocks could pay for a burst of wider reads without seeing any request savings. A 36-block test largely ends before the burst. Measuring just the two endpoints would have hidden the intervening penalty.
