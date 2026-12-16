# Bitcoin Core validation with larger groups of UTXO lookups

**Keep Group 32 as the primary grouped reader. Retain Gather 64 for two-worker tests only.** With two lookup workers the new code saved 0.810 seconds elapsed and 1.475 CPU seconds against Group 32 across 288 mainnet blocks at the medians. Both orders improved, though one CPU difference was just 0.16 seconds. With four workers the advantage reversed at the medians. Neither configuration resolved the CPU cost relative to unmodified Core, and both issued roughly 489,000 guest read requests.

[Interactive comparisons](report.html) · [Every native run and paired change](docs/tables.md) · [Method](docs/method.md) · [Input and range models](docs/model.md) · [Reproduction](docs/reproduce.md) · [Git bundle](patches/stride.bundle)

## What changed

A worker now gathers up to 64 inputs, checks the in-memory views and submits only the misses in batches of up to 32. It signals the consumer once per group. This [incremental patch](patches/s64-group.patch) adds two production lines and removes one, plus a test-line replacement. The LevelDB library is byte-identical to the one in [Group 32](../validation/README.md). Grouping more inputs can reduce scheduling and improve batch occupancy. It can also delay all 64 results behind two batches of misses.

| Native build | Production lines vs master | Test lines vs master |
|---|---:|---:|
| [Unmodified Core](https://github.com/bitcoin/bitcoin/commit/8e69dc824e5c0a3e4ef88056c21e753454676cb2) | 0 | 0 |
| [Group 32](patches/vgroup-master.patch) | +364 / −64 | +159 / −3 |
| [Gather 64](patches/s64-master.patch) | +365 / −64 | +159 / −3 |

The [build ledger](results/builds.csv) pins the exact trees and binary hashes. Both patches also [apply cleanly](results/apply.log) to the newer upstream tip observed in this session. Timings use the common parent above for direct comparison. This standalone experiment makes no changes to consensus, signature checks, disk format, durability policy, default options or system configuration. The other two projects remain separate. The original personal Library ZIP was unavailable. This work uses the project's independently populated and verified starting state.

## Validation time and CPU

Each row is the median of two fresh runs in reversed orders, with `-par=4`, `-assumevalid=0`, the default database cache and 1,216,665 transactions at heights 965,001 through 965,288. Elapsed includes local block submission. Connect is Core’s internal block connection timer. CPU sums the node’s threads. GB are decimal process-attributed reads. Requests cover the entire guest device and may include unrelated work. **Physical storage traffic is unknown.**

| Workers | Build | Elapsed s | Connect s | CPU s | Kernel s | Read GB | Requests | Peak RSS MiB |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | Master | 49.928 | 36.506 | 139.935 | 3.545 | 11.361 | 4,139 | 11,459 |
| 2 | Group 32 | 55.320 | 39.870 | 162.045 | 8.940 | 5.024 | 489,999.5 | 5,663 |
| 2 | Gather 64 | 54.510 | 39.254 | 160.570 | 8.695 | 5.024 | 489,351 | 5,659 |
| 4 | Master | 59.507 | 43.137 | 156.600 | 4.945 | 11.361 | 4,548 | 11,460 |
| 4 | Group 32 | 55.652 | 40.450 | 167.980 | 9.475 | 5.024 | 489,379 | 5,676 |
| 4 | Gather 64 | 56.457 | 41.033 | 170.165 | 9.945 | 5.024 | 489,473.5 | 5,663 |

**Two workers.** Gather 64 saved 1.175 and 0.445 seconds elapsed relative to Group 32 (median reduction 1.46%). It saved 2.79 and 0.16 CPU seconds (0.91%). Connection time fell by 0.616 seconds (1.55%). Relative to master, it took 4.581 seconds longer (9.18%) and used 20.635 more CPU seconds (14.75%), while reducing process reads by 6.337 GB (55.78%). The 649-request median difference against Group 32 is only 0.13%. The process read differences were three pages and one page.

**Four workers.** Gather 64 took 4.235 seconds longer than Group 32 in one order and saved 2.624 seconds in the other. It used 13.74 more CPU seconds and then 9.37 fewer. The median differences were +1.45% elapsed and +1.30% CPU. Against master, Gather 64 reduced elapsed time by 3.050 seconds (5.13%) at the medians but lost in one order and used more CPU in both (+8.66% at the medians). Master varied from 52.56 to 66.45 seconds. Cross-configuration comparisons are especially sensitive to time of day and guest load.

### Where the time went

The [input model](docs/model.md) predicts 49.86% fewer worker claims and 25.20% fewer batches from the actual transactions. With two workers, voluntary switches fell 27.67% and worker kernel CPU fell by 0.045 seconds, but total lookup-worker CPU **rose** by 0.195 seconds. Script workers used 1.33 fewer CPU seconds and the HTTP workers used 0.41 fewer. This is consistent with scheduling differences. It cannot establish a reduction in the cost of an individual lookup.

The [comparison by block](docs/density.md) checks whether waiting for a second batch explained the losses. With two workers, the 60 blocks most likely to need two batches actually saved 0.248 and 0.528 seconds of aggregate connection time. In the second order just 25 of 60 improved. With four workers the corresponding changes were +1.507 and −0.028 seconds. This does not justify switching group width on a block-by-block prediction.

The [range simulation](results/windows.csv) estimated only 196 fewer missing runs out of 488,656 when perfectly merging adjacent pages inside 32-hint windows. Larger gaps could reduce requests at the cost of additional data and knowledge of page residency. Neither native patch adds speculative widening.

## Sequential scan directly after validation

Each four-worker node computed the complete serialized UTXO hash after its validation timer stopped. The following medians include flush and hashing in the scan phase. The last two columns sum validation and scan.

| Build | Scan s | Scan CPU s | Scan GB | Scan requests | Combined s | Combined GB |
|---|---:|---:|---:|---:|---:|---:|
| Master | 67.850 | 68.195 | 0.0004 | 94.5 | 127.357 | 11.3616 |
| Group 32 | 68.668 | 66.530 | 6.3480 | 309,381 | 124.320 | 11.3720 |
| Gather 64 | 69.045 | 66.150 | 6.3498 | 309,404 | 125.502 | 11.3739 |

Group 32’s median scan time rose 0.818 seconds (1.21%) versus master. Gather 64’s rose 1.195 seconds (1.76%). The slower individual comparisons were +2.57% and +4.30%, respectively. Neither established the 2% scan target. The grouped readers left around 308,550 gaps in the resident table pages. A subsequent full walk fetched virtually all the bytes saved in validation. Systems that immediately compute a full hash should evaluate the combined cost.

## Memory pressure

The short test covered 171,454 transactions in 36 blocks with eight lookup workers, `-par=3`, a 64 MiB database cache and an extra 8 GiB held by the harness. The VM has a 16 GiB limit.

| Build | Elapsed s | Connect s | CPU s | Process GB | Requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|
| Master | 56.013 | 53.492 | 109.360 | 196.950 | 765,595.5 | 1,110 |
| Group 32 | 8.794 | 6.231 | 21.615 | 2.024 | 81,822 | 2,096 |
| Gather 64 | 8.565 | 6.336 | 21.240 | 2.024 | 82,165.5 | 2,095 |

Compared with master, Gather 64 saved 47.449 seconds elapsed (84.71%), 88.120 CPU seconds (80.58%), 194.926 GB of reads (98.97%) and 89.27% of guest read requests. Peak process RSS rose 88.84%. Group 32 already captured most of the gains. Gather 64’s elapsed and CPU improvements over Group 32 reversed in the second order and it issued more requests in both.

## Correctness and decision

* All 18 [replays](results/runs.csv) matched every ordered tip. Twelve ended at [965,288](../results/result-288.json) and six at [965,036](../results/result-36.json). All 18 independent stock restarts and all six live scans matched the full serialized UTXO hash, tip, height, count and total amount. The [final hash check](results/fixture-after.log) covered all 360 closed input files.
* Gather 64 passed [856 unit cases](results/tests/s64-unit.log), [ten functional cases](results/tests/s64-functional.log), [eight more functional cases](results/tests/s64-extra.log) and [five LevelDB suites](results/tests/s64-leveldb.log). Three [native grouped read probes](results/tests/probe.log) covered injected advice, read and checksum failures, snapshots, concurrent groups, compaction and restart. This extension did not repeat the earlier sanitizer and crash campaigns.
* Two reversed orders on a single Linux VM cannot establish a full IBD improvement, a general CPU bound or physical storage savings. The 5% CPU target versus stock was missed in both long configurations. The smaller [Precise patch](patches/vpoint-master.patch) remains easier to review upstream. The limited two-worker result does not justify a larger default group or a new upstream proposal.
* Prioritise reducing time in the Linux point-read path before increasing group size further. Profile page faults, advice and scheduling separately on storage with a smaller read-ahead setting, record independent per-device counters and rotate which build runs in the middle. Keep all development local and independent until the standalone result is convincing.

[All changes of medians](results/comparisons.csv) · [Within-order differences](results/paired.csv) · [Medians and ranges](results/medians.csv) · [Intervals](results/periods.csv) · [Block timings](results/blocks.csv) · [Completion log](results/completion.log)
