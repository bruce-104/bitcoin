# Low memory and sparse point lookups

These are full-node results on the native Linux VM with an 8 MiB read-ahead setting. Medians cover both orders. Seconds measure elapsed time or CPU summed across node threads. Read GB are process-attributed decimal GB. Requests cover the whole virtual device. Residency measures how many pages of the original snapshot tables remained cached at the end of the timed phase. See [each observation](native.md) and [differences within each order](../results/paired.csv).

## 36 blocks with a 64 MiB database cache and 8 GiB held outside Core

| Build | Wall s | CPU s | Kernel s | Read GB | Requests | Peak RSS MiB | Resident |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 66.531 | 112.615 | 88.290 | 198.606 | 759,813 | 1,093 | 67.33% |
| Precise | 8.753 | 21.970 | 2.905 | 2.024 | 81,070 | 2,092 | 17.83% |
| Suffix | 9.096 | 23.230 | 3.395 | 1.059 | 89,285.5 | 1,727 | 9.32% |

Suffix saved 197.55 GB (99.47%), 57.44 seconds (86.33%) and 670,528 requests (88.25%) relative to master across 171,454 genuine transactions. Each master run had more than 45 million cgroup file refaults during validation. Each selective run recorded at most six. All six nodes completed five logged batch flushes and one compaction through shutdown. Snapshot growth was 22,431,744 bytes in every case. Both stock-reader verification groups agreed with the [height 965,036 reference](../../results/result-36.json).

Against Precise, Suffix saved another 965 MB (47.69%) and about 366 MiB of peak RSS (17.48%) with 8,216 additional requests (10.13%). The wall differences were −0.880 and +1.565 seconds. CPU differences were −2.160 and +4.680 seconds. The median CPU increase was 5.74%. Neither elapsed time nor CPU improved consistently. Peak RSS was still 58% above master’s under pressure, even though far fewer pages remained cached. RSS alone does not measure eviction or total memory pressure.

## 16,384 first-pass lookups at height 965,000

| Build | Wall s | CPU s | Kernel s | Read GB | Requests | Peak RSS MiB | Resident |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 7.821 | 2.215 | 0.920 | 11.270 | 4,108 | 1,646 | 99.20% |
| Precise | 4.600 | 1.920 | 0.465 | 1.486 | 14,071.5 | 920 | 13.10% |
| Suffix | 3.870 | 1.770 | 0.500 | 0.464 | 15,073 | 841 | 4.09% |

The clearest use case is a short, sparse query workload. Suffix reduced reads by 10.806 GB (95.88%) and cut 3.95 seconds (50.52%) relative to master. Both comparisons against Precise also improved. Elapsed time fell by 1.227 and 0.233 seconds. Node CPU fell by 0.21 and 0.09 seconds. The median improvements were 15.87% and 7.81% respectively. Kernel time increased by 35 ms at the medians. Major faults fell from 329 to zero in both orders. Requests increased by 826 and 1,177.

Both selective builds already had a substantial advantage over master. The incremental 1.022 GB saving over Precise corresponds closely to avoiding about 3 MiB per large table across 329 files, less pages subsequently needed by the selected lookups. This interpretation depends on the large native read-ahead setting. The emulated 128 KiB runs did not reproduce that large opening penalty.

All six same-process repeats recorded zero guest read requests. Their response digests matched the same earlier reference. Suffix repeats took 0.457 and 0.521 seconds, compared with 0.410 and 0.388 seconds for Precise. The first-pass speedup did not extend to these short repeats. The harness cannot separate a small database effect from client, RPC, cache and scheduling variation on those timings.
