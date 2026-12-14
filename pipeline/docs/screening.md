# Separating scheduling from read volume

## Overlap inside a single worker

These are the two complete 288-block cold groups with the same eight-worker default. Process reads rounded to 5.024 GB in all six. Each column is a separate median. Detailed [paired differences](../results/matched.csv) and [ranges](../results/cohort-medians.csv) keep the orders separate.

| Build | Wall s | CPU s | Kernel CPU s | Guest requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|
| Precise | 65.234 | 168.905 | 16.120 | 489,556.5 | 5,673 |
| Window 4 | 62.346 | 161.800 | 14.545 | 489,724.5 | 5,674 |
| Window 12 | 63.369 | 161.410 | 12.885 | 489,534.0 | 5,659 |

| Execution order | Wall s | CPU s | Kernel CPU s | Guest requests |
|---|---:|---:|---:|---:|
| First · Window 4 | 65.084 | 168.68 | 15.47 | 489,559 |
| First · Precise | 64.306 | 165.20 | 15.47 | 489,582 |
| First · Window 12 | 65.125 | 164.92 | 13.34 | 489,657 |
| Second · Window 12 | 61.613 | 157.90 | 12.43 | 489,411 |
| Second · Precise | 66.163 | 172.61 | 16.77 | 489,531 |
| Second · Window 4 | 59.608 | 154.92 | 13.62 | 489,890 |

Against precise, Window 12 saved 3.235 kernel CPU seconds at the median (20.1%) and 7.495 total CPU seconds (4.44%). Its elapsed changes were +0.819 and −4.549 seconds. The four-input variant saved 7.105 total CPU seconds at the median (4.21%), but the individual CPU changes were +3.48 and −17.69 seconds. Both windows finished the first 36 blocks faster than precise in each group. The remaining 252 blocks determined the sign of the first comparison. The twelve-input version went forward because of consistent kernel CPU reductions, with no claim that its elapsed time is optimal. Neither changed the small-request count materially.

### Where the time went

Only the second of those groups collected task-level data. The [role ledger](../results/roles.csv) covers both prevout pools, the two script-checking workers and the HTTP task group. The latter includes RPC handling and work on the submitting thread.

| Second order only | Prevout CPU s | Prevout kernel s | Voluntary switches | Involuntary switches | HTTP voluntary switches | Script worker CPU s |
|---|---:|---:|---:|---:|---:|---:|
| Precise | 38.20 | 11.65 | 494,532 | 66,497 | 147,808 | 84.81 |
| Window 4 | 29.27 | 8.96 | 216,202 | 34,018 | 70,151 | 76.75 |
| Window 12 | 29.38 | 7.65 | 96,118 | 17,229 | 39,059 | 76.90 |

The large fall in voluntary switches is consistent with having useful work to do while reads are outstanding. The counters do not identify what each thread was waiting for. About 7.9 seconds of the total CPU drop for Window 12 also appeared in the script worker group. The patch does not change script verification. Scheduling, contention and host activity can affect these totals. It would be unsafe to attribute the whole saving to faster I/O or to extrapolate these two pairs to physical SSDs.

## Varying the first read on a point open

One screening group compared three policies in the order shown. All used the same exact per-block hints, without the nested window.

| Build | Wall s | CPU s | Read GB | Guest requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|
| Small tail | 61.425 | 156.35 | 4.427 | 535,956 | 5,107 |
| Precise | 60.837 | 156.56 | 5.024 | 489,634 | 5,660 |
| Large tail | 61.733 | 158.26 | 5.568 | 447,554 | 6,152 |

The small tail saved 597 MB (11.9%) but required 46,322 more requests (9.46%). The large tail saved 42,080 requests (8.59%) while adding 544 MB (10.83%). Neither improved both CPU and request counts. The [model](../results/ranges.csv) predicted 4.424 GB and 535,231 missing runs at 320 pages, 5.028 GB and 488,656 runs at 1,025 pages, and 5.575 GB and 446,456 runs at 1,664 pages. Its close fit supports the explanation that surrounding pages filled by the first footer read replace many future small reads. The fit does not establish how a different kernel, file-size distribution or smaller device read-ahead would behave.

The small tail remains useful as a lower-read control. On a storage service priced per request it could be a bad choice. The large tail explicitly reads much more than the metadata for a sparse access pattern. Either policy would require tests on hosts with ordinary read-ahead settings before proposing a fixed width.

## Can extra lookups replace waiting workers?

This separate screening group uses the existing two-worker option for each chainstate. It is one observation per arm, with the same cold fixture and default database cache. No worker count changed in the earlier comparison.

| Two workers | Time s | CPU s | Kernel CPU s | Prevout CPU s | Prevout voluntary switches | Read GB | Guest reads |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 58.561 | 143.43 | 4.92 | 24.41 | 3,193 | 11.361 | 4,395 |
| Precise | 88.751 | 171.28 | 14.64 | 36.80 | 491,879 | 5.024 | 489,531 |
| Window 12 | 65.128 | 157.74 | 11.19 | 28.35 | 93,723 | 5.024 | 489,380 |

Window 12 saved 23.623 elapsed seconds (26.6%) and 13.54 CPU seconds (7.91%) relative to precise. The worker group used 8.45 fewer CPU seconds. Kernel CPU across all threads fell by 3.45 seconds. The guest request difference was only 151 (0.03%). Versus master it still took 6.567 seconds longer (+11.2%) and spent 14.31 more CPU seconds (+10.0%). This provides evidence that the original parallel queue was already hiding some latency at eight workers. It does not establish that changing the default worker count would improve performance.

## Isolating overlap on the previous best request policy

The earlier delay-only build and the new twelve-input window with delay use exactly the same widening threshold and length rule. The first matched pair ran delay-only first. The second reversed the order. Both are cold 288-block groups with the default cache and worker count.

| Execution order | Wall s | CPU s | Kernel CPU s | Process GB | Guest reads | Prevout voluntary switches |
|---|---:|---:|---:|---:|---:|---:|
| First · Earlier delay | 61.107 | 160.07 | 14.75 | 5.5842 | 466,588 | 461,450 |
| First · Window 12 + delay | 59.050 | 152.21 | 12.01 | 5.5844 | 466,427 | 95,080 |
| Second · Window 12 + delay | 60.212 | 155.31 | 11.57 | 5.5810 | 466,486 | 95,253 |
| Second · Earlier delay | 68.421 | 175.95 | 17.32 | 5.5837 | 466,924 | 460,644 |

The earlier delay medians were 64.764 seconds elapsed, 168.01 seconds total CPU and 16.035 seconds kernel CPU. The corresponding medians with overlap were 59.631, 153.76 and 11.79 seconds. Differences were −5.133 seconds elapsed (−7.93%), −14.25 CPU seconds (−8.48%) and −4.245 kernel CPU seconds (−26.47%). Both pairs favored overlap on these three measures. Process reads differed by 0.022% and guest requests by 0.064% at the medians. The policy does not select the same triggering offset every time, since the 512th call depends on scheduling. The few hundred requests of difference provide little evidence of a separate request-count win.

Prevout CPU fell from 36.46 seconds to 27.815 seconds (−23.71%) and voluntary switches fell 79.36%. Script worker CPU fell from 80.77 to 75.23 seconds in the first order and from 84.74 to 76.60 in the second. Treat the observed change in elapsed and total CPU as provisional. These two comparisons do not share a simultaneous master or precise control. Their own medians should only be compared within the group.

## All cold default-worker observations

This broader table includes all 22 runs at eight workers and the default cache, including extra controls run at different times. It helps quantify run-to-run variation. Use the controlled pairs above and the [main comparison](../README.md) for direct conclusions.

| Build | N | Elapsed median s | CPU median s | Kernel s | Read GB | Guest reads | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 3 | 60.097 | 138.08 | 3.61 | 11.361 | 4,926 | 11,453 |
| Precise | 6 | 62.571 | 160.88 | 15.12 | 5.024 | 489,718.5 | 5,659 |
| Earlier delay | 3 | 61.107 | 160.07 | 14.75 | 5.584 | 466,924 | 6,155 |
| Window 4 | 2 | 62.346 | 161.80 | 14.55 | 5.024 | 489,724.5 | 5,674 |
| Window 12 | 2 | 63.369 | 161.41 | 12.89 | 5.024 | 489,534 | 5,659 |
| Small tail | 1 | 61.425 | 156.35 | 15.27 | 4.427 | 535,956 | 5,107 |
| Large tail | 1 | 61.733 | 158.26 | 14.56 | 5.568 | 447,554 | 6,152 |
| Window 12 + delay | 4 | 60.356 | 154.75 | 11.95 | 5.583 | 466,456.5 | 6,155 |

Here the combined median used 12.07% more total CPU than master and 3.81% less than precise. Its near tie in elapsed time versus the broader master median (+0.43%) looks better than its matched comparison (+4.40%). This is one reason to retain the ordered results and avoid selecting favorable runs.
