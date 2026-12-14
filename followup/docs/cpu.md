# Where the CPU cost appears

## The cold replay submits many small reads

These are two opposite-order 288-block comparisons on the newer pinned master, with the default cache and a cold start. The medians below include the original-order and reversed-order observations. Each comparison starts from the same closed mainnet database. Device volume and request counts cover all guest activity in the timer.

| Median over both rounds | Latest stock | Point prefetch | Eviction trigger |
|---|---:|---:|---:|
| First 36 blocks, s | 9.78 | 8.89 | 9.87 |
| Remaining 252 blocks, s | 48.33 | 53.36 | 50.54 |
| Total elapsed, s | 58.11 | 62.25 | 60.41 |
| Process user CPU, s | 137.13 | 146.29 | 146.75 |
| Process kernel CPU, s | 4.05 | 15.60 | 3.76 |
| Process total CPU, s | 141.18 | 161.89 | 150.51 |
| Process reads, GB | 11.361 | 5.024 | 11.361 |
| Virtual device reads, GB | 11.362 | 5.024 | 11.361 |
| Guest requests | 5,006.5 | 489,841 | 5,676.5 |
| Major faults | 2,222.5 | 345.5 | 2,221 |
| Minor faults | 433,432 | 824,736.5 | 435,893.5 |
| Peak RSS, MiB | 11,455 | 5,662 | 11,458 |
| Anonymous RSS at endpoint, MiB | 766 | 761 | 770 |

Point prefetch saved 6.337 GB but issued roughly 98 times as many guest read requests. Dividing guest bytes by request counts gives about 2.27 MB versus 10.3 kB per request. The change includes any downstream splitting and merging. A lower count of major faults can coexist with a much higher request count because the hint may initiate I/O before the subsequent page fault. The first 36 blocks gained 0.89 s. The following 252 lost 5.03 s. All three builds logged zero timed batch completions and zero timed completed compactions in these pairs. Through shutdown each recorded five batch completions and one completed compaction. Each chainstate grew by 91,298,502 bytes.

The CPU penalty is a mixture. An additional 11.55 s of kernel CPU accounts for just over half the 20.71 s increase. User CPU varied enough that even the eviction trigger, which largely suppresses the hints, had a 1.24% to 11.94% total CPU increase. This guest cannot assign those user-space differences to an individual instruction. CPU seconds accumulate across the node's threads and can exceed elapsed time.

## Switching the syscall within a single executable

[The wrapper](../src/count.cc) and the pointer to the same linked program are shared by both conditions. The two fresh processes requested the same 721,525 calls with exactly 4,456,304,053 bytes of aligned request lengths during the timer. The byte sum can include overlaps and alignment prefixes. It excludes metadata reads. Only the enabled process issued the calls.

| Ordinary 288 blocks, diagnostic builds | Suppressed | Issued | Change |
|---|---:|---:|---:|
| Wall s | 58.948 | 62.356 | +3.408 |
| User CPU s | 134.37 | 144.32 | +9.95 |
| Kernel CPU s | 5.28 | 15.80 | +10.52 |
| Total CPU s | 139.65 | 160.12 | +20.47 |
| Process read GB | 11.361 | 5.024 | −6.337 |
| Guest read requests | 4,865 | 489,890 | +485,025 |

At block 1, the suppressed control had read 10.36 GB and the enabled control 1.41 GB. By block 36 the totals were 11.36 GB and 2.02 GB. The diagnostic eviction trigger had also read 10.36 GB by the end of block 1. It detected just one nonresident prior page across 44,767 probes and issued 2,048 hints over the entire trace. That signal arrives too late to prevent the initial read burst.

With 8 GiB of added pressure, the eviction trigger saw 237 nonresident samples out of 6,599 and emitted 90,703 hints. It still read 13.85 GB in the first block, before emitting its first hint. Total reads reached 40.15 GB in that diagnostic round. The point and residency-backoff controls each issued all 110,815 hints and finished at 2.024 GB. The backoff control found 1,244 of 1,734 sampled target pages absent. Pressure and unpressured runs use different cache sizes and lengths. Use only within-group treatment effects.

The single-executable pair is useful because its binary layout is identical. The additional diagnostic calls, counters and block checkpoints perturb timing. The result estimates the whole I/O policy change, including its effect on subsequent faults and cache state. The sampled 7.82 µs average submission time in the enabled cold run includes elapsed waits. It cannot be added to CPU time or used to infer storage completion latency.

## How a hot streak can undo read suppression

The backtrace diagnostic group pairs the new target-residency counter build with the original point control. These two builds have different code layouts. Their shared mainnet inputs and the exact request-count match through block 120 provide a way to locate the divergence. The independent native replay reached the same high final read volume.

| Blocks replayed | Hints withheld relative to point | Point reads GB | Backoff reads GB | Extra GB |
|---:|---:|---:|---:|---:|
| 120 | 0 | 3.366 | 3.366 | <0.001 |
| 121 | 63 | 3.374 | 3.663 | 0.289 |
| 147 | 256 | 3.846 | 4.685 | 0.839 |
| 200 | 1,024 | 4.351 | 7.147 | 2.796 |
| 240 | 16,872 | 4.554 | 11.224 | 6.670 |
| 288 | 122,549 | 5.024 | 11.368 | 6.344 |

At 965,121 the first skipped requests coincided with an extra 289 MB. Only 16,872 hints had been withheld by block 240, yet almost the whole table set had been read. A plausible explanation is feedback. An unhinted miss can pull in neighbouring pages. More resident pages make subsequent samples look hotter, encouraging further omissions. These request-boundary samples cannot attribute a particular kernel read to an individual call. The practical result is clear. The policy paid for 598,976 submissions and still gave up the read savings. The final native test also used 655,737 guest requests, above even the unmodified point patch in that round.

## Synthetic hot-file control

The native library does the same mapped reads with and without the Prefetch call. Each reported value is the paired difference in thread CPU time per operation. A negative result would be retained. The alternating order, all [60 raw passes](../results/hot.csv) and [30 differences](../results/hot-pairs.csv) can be checked directly.

| Library | Pairs | Minimum ns | Median ns | Maximum ns |
|---|---:|---:|---:|---:|
| Point prefetch | 10 | 244.27 | 263.59 | 284.17 |
| Eviction trigger | 10 | 24.50 | 37.45 | 41.38 |
| Residency backoff | 10 | 7.96 | 18.61 | 24.46 |

All passes returned the same checksum, zero block inputs and zero major faults. As a scale check only, 721,525 hot operations at the measured point median would add about 0.19 CPU seconds. The cold mainnet pair added over 20 seconds. Optimising the cost of an already-hot request alone is unlikely to resolve the cold replay penalty. The cold and hot workloads are different. This calculation is a sanity check and cannot decompose the cold cost precisely.

## Real prevout queries

| Build | Cold elapsed s | Cold CPU s | Cold read GB | Warm elapsed s | Warm CPU s |
|---|---:|---:|---:|---:|---:|
| Latest stock | 7.865 | 2.80 | 11.270 | 0.941 | 0.83 |
| Point | 4.401 | 2.16 | 1.486 | 0.822 | 0.72 |
| Eviction trigger | 8.505 | 2.84 | 11.270 | 1.004 | 0.89 |
| Residency backoff | 4.396 | 2.18 | 1.486 | 0.842 | 0.72 |

One native batch per condition. The earliest diagnostic warm pair went from 0.841 s suppressed to 1.418 s enabled. The reversed pair went from 0.802 to 0.651 s. Storage reads were zero in all four. Warm lookup RPC latency is too variable for a directional claim here. Even with every sampled page resident, the diagnostic backoff process still issued 7,168 hints over the warm query trace, consistent with 448 initial calls on each of 16 active workers. The worker count is inferred from the pattern. The eviction trigger issued zero during both timed query batches.

The most promising next experiment would bound the number of I/O submissions on genuinely sparse point streams. A fixed hot streak can suppress calls just as read-ahead begins to load the entire table set. Waiting for evidence of eviction lets the first wide read burst happen. A future candidate needs to address both behaviours without putting another expensive syscall on every lookup. Test it on storage with a smaller default read-ahead window before tuning any threshold here.
