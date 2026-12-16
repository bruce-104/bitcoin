# Bitcoin Core validation with a bounded file descriptor budget

**Use Bounded FD for further descriptor experiments. Keep Group 32 as the simpler grouped baseline and leave Core defaults alone.** Limiting the descriptors used for point hints preserved the read savings and protected ordinary readers. It also beat the previous Group FD build on elapsed and CPU time in all four 288-block comparisons. But master was faster and used less CPU in all four. Most of the pressure benefit was already present with mapped hints.

[Interactive comparison](report.html) · [Every native run and delta](docs/tables.md) · [Methods](docs/method.md) · [Reproduce or audit offline](docs/reproduce.md) · [Git bundle](patches/budget.bundle)

## What changed

I chose a maximum of 64 advisory descriptors, further limited to one quarter of LevelDB’s read-only allowance. The cap is experimental. On this Linux VM it allowed 64 at a normal process limit of 16,384 and 12 at a process limit of 256. A successful reservation keeps the already open descriptor and uses file advice. Under contention, or if advice fails, the reader uses the same mapped hint as Group 32. All three grouped builds stage the same point ranges in groups of up to 32. The allocation is first come, first served across databases. It costs no extra syscall per hint.

| Build | Production lines vs master | Test lines vs master |
|---|---:|---:|
| [Master at 8e69dc82](https://github.com/bitcoin/bitcoin/commit/8e69dc824e5c0a3e4ef88056c21e753454676cb2) | 0 | 0 |
| [Group 32](patches/vgroup-master.patch) | +364 / −64 | +159 / −3 |
| [Group FD](patches/vfile-master.patch) | +401 / −70 | +159 / −3 |
| [Bounded FD](patches/bcap-master.patch) | +416 / −70 | +159 / −3 |

The [increment over Group FD](patches/bcap-file.patch) adds 19 lines and removes four in LevelDB’s POSIX environment. It changes no consensus rules, verification settings, database format, writes or recovery code. The local branch is `research/bcap` at `65d7faa9b8ae7128300f56569d9ebf04e2aea128`. All builds share the earlier [pinned parent](results/builds.csv). The patches [also applied](results/apply.log) to the newer observed upstream tip `4832a03363ca1b796589556ec9ffce155dcddda3`. That tip was not benchmarked. The prior personal Library archive remained unavailable, so the series used the independently verified mainnet fixture. No changes were pushed or combined with the disk I/O or UTXO write projects.

## Cold validation over 288 blocks

The same 1,216,665 transactions start at height 965,000 in each run. The node runs with the default database cache, four previous-output lookup workers, `-par=4` and `-assumevalid=0`. Each cell is the median of two runs in reverse build orders. Wall time includes local block submission. Connect is Core’s internal elapsed timer within that interval. CPU sums execution across all daemon threads. Read GB are decimal process-attributed bytes. Requests are completed reads on the entire guest device. Physical storage traffic is unknown.

| Process limit | Build | Wall s | Connect s | CPU s | Read GB | Requests | Peak RSS MiB | Table FDs |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 16,384 | Master | 49.488 | 37.041 | 140.705 | 11.361 | 4,441.5 | 11,448 | 0 |
| 16,384 | Group 32 | 54.214 | 39.186 | 162.555 | 5.024 | 489,407 | 5,671 | 0 |
| 16,384 | Group FD | 56.089 | 40.448 | 168.095 | 5.024 | 489,383.5 | 5,661 | 334 |
| 16,384 | Bounded FD | 54.662 | 39.597 | 165.330 | 5.024 | 489,376 | 5,663 | 64 |
| 256 | Master | 51.323 | 38.989 | 147.955 | 11.361 | 4,487 | 11,457 | 0 |
| 256 | Group 32 | 58.635 | 42.502 | 175.335 | 5.024 | 489,425 | 5,671 | 0 |
| 256 | Group FD | 56.626 | 41.156 | 171.610 | 5.024 | 489,345 | 5,673 | 51 |
| 256 | Bounded FD | 54.534 | 39.709 | 165.210 | 5.024 | 489,551.5 | 5,669 | 12 |

At the normal limit, Bounded FD saved **1.428 seconds elapsed (2.55%) and 2.765 CPU seconds (1.64%)** over [Group FD](../vector/README.md). It used 270 fewer table descriptors. Against Group 32 it took 0.447 seconds longer and used 2.775 more CPU seconds. Against master, process reads dropped 6.337 GB (55.78%) and peak RSS fell 50.53%. But elapsed rose 5.174 seconds (10.46%), Connect rose 2.556 seconds (6.90%) and CPU rose 24.625 seconds (17.50%). The request count was about 110 times master’s. The change from Group FD was only 7.5 fewer requests at the medians. One order had 25 fewer and the other had 10 more.

At 256 the cap saved 2.092 seconds (3.69%) and 6.400 CPU seconds (3.73%) over Group FD. It also beat Group 32 by 4.101 seconds (6.99%) and 10.125 CPU seconds (5.78%). Against master it still took 6.26% longer and used 11.66% more CPU. Core lowered its connection allowance automatically for every constrained build. The nodes were offline. Only child process limits changed.

### Where the CPU difference came from

| Limit | Reference | Bounded minus reference CPU s | Lookup workers s | Script workers s | HTTP workers s |
|---:|---|---:|---:|---:|---:|
| 16,384 | Master | +24.625 | +9.380 | +13.315 | +1.855 |
| 256 | Master | +17.255 | +8.390 | +8.585 | +0.270 |
| 256 | Group FD | −6.400 | −0.810 | −4.165 | −1.375 |
| 256 | Group 32 | −10.125 | −2.290 | −5.505 | −2.300 |

The table uses sampled thread ticks. Other threads and rounding account for small residuals. The script code is identical across builds. Changes in scheduling, work distribution and host speed are plausible contributors. The worker measurements do not support attributing the entire speedup to faster file advice. Four of the capped table descriptors were outside the snapshot in every long run. The snapshot itself got 60 or eight. See [timing sensitivity after excluding early blocks](results/sensitivity.csv) and [all block windows](results/blocks.csv).

## Memory pressure over 36 blocks

The short workload covered 171,454 transactions with a 64 MiB database cache, eight lookup workers, `-par=3` and an external 8 GiB allocation on a 16 GiB VM. The table compares medians within that workload. It cannot isolate the effect of changing memory alone.

| Build | Wall s | Connect s | CPU s | Kernel s | Read GB | Requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 60.955 | 58.523 | 117.170 | 87.225 | 196.944 | 767,174.5 | 1,109 |
| Group 32 | 11.004 | 8.185 | 29.115 | 3.080 | 2.024 | 80,976 | 2,093 |
| Group FD | 10.547 | 8.072 | 27.980 | 2.820 | 2.024 | 81,459.5 | 2,094 |
| Bounded FD | 9.599 | 7.234 | 24.395 | 2.245 | 2.024 | 81,059.5 | 2,093 |

Against master the capped reader cut elapsed time by **51.356 seconds (84.25%)**, CPU by **92.775 seconds (79.18%)**, process reads by 194.920 GB (98.97%) and guest requests by 686,115 (89.43%). Its two times were 10.027 and 9.171 seconds. Both beat Group FD, by 0.948 seconds elapsed and 3.585 CPU seconds at the medians. The comparison with Group 32 flipped between orders. It went from 0.818 seconds slower to 3.628 seconds faster. The three grouped builds read the same number of bytes at the medians.

There was much less memory churn. The median cgroup count of pages scanned for reclaim dropped from 59.85 million to zero. File refaults dropped from 45.31 million to 11.5 and daemon major faults from 51,435 to 330. Cgroup counts include other activity. At the same time the capped node’s peak RSS **rose 983 MiB (88.65%)**. Its end-of-validation anonymous RSS was 581 MiB versus 582 MiB on master. The extra residency largely consisted of mapped file pages. This workload retained the pressure *performance* benefit but missed the 5% memory target when judged by peak RSS.

## What a full scan costs after validation

One live UTXO hash followed the first normal-limit validation for each build. The scan results matched. These figures use the same single run for both phases.

| Build | Scan s | Scan CPU s | Scan GB | Validation + scan s | Validation + scan GB |
|---|---:|---:|---:|---:|---:|
| Master | 70.921 | 71.230 | 0.070 | 121.005 | 11.431 |
| Group 32 | 77.064 | 73.960 | 6.346 | 131.770 | 11.370 |
| Group FD | 77.744 | 74.880 | 6.346 | 133.545 | 11.370 |
| Bounded FD | 85.266 | 82.210 | 6.346 | 140.061 | 11.370 |

The capped scan took 14.344 seconds longer than master (+20.23%). It found 308,559 gaps in cached table pages, versus six for master. Running both phases immediately back to back erased almost all the byte savings (−0.54%) and added 19.056 seconds (+15.75%). The three grouped scans issued almost identical numbers of guest requests. About 7.27 of the 7.52 extra seconds against Group FD coincided with higher user CPU. That one comparison cannot establish a cap-specific scan penalty. The observed regression against master exceeds the 2% target.

## Why a bounded budget helps ordinary readers

The [mixed reader](src/mixed.cc) opens 128 mapped files first, then 64 positional readers. It times 128,000 warm positional reads. Each row below gives medians from six orders. The reopening counts were identical in every order. These are file open calls on cached data. The test deliberately creates contention and does not resemble the full-node directory layout.

| Open-file limit | Measure | Group 32 | Group FD | Bounded FD |
|---:|---|---:|---:|---:|
| 64 | Reopens | 104,000 | 128,000 | 110,000 |
| 64 | CPU ms | 225.9 | 282.2 | 247.6 |
| 256 | Reopens | 26,000 | 128,000 | 50,000 |
| 256 | CPU ms | 77.1 | 282.0 | 125.8 |
| 16,384 | Reopens | 0 | 0 | 0 |
| 16,384 | CPU ms | 33.3 | 29.5 | 30.8 |

At 256 the capped build left 39 permanent slots for ordinary files. Compared with Group FD this removed 78,000 opens (60.94%) and saved 156.2 ms of CPU (55.39%). Keeping 12 slots for hints still cost 24,000 extra opens versus Group 32. At the normal limit all ordinary readers kept their descriptors.

[54 mixed-reader runs](results/mixed.csv) · [Medians and ranges](results/mixed-medians.csv)

## Does a different cap speed up the file reader?

The [isolated replay](src/trace.cc) uses four workers, 721,013 recorded point offsets and 2.982 GB of logical LevelDB block ranges per pass. Each setting ran six times. A common suffix load precedes the timed intervals. Cold storage reads were 3.645 GB at the medians, about 1.22 bytes per logical byte including repeat references. That ratio describes just this replay. All 90 phases returned the same sampled data checksum. Resident runs issued no process-attributed storage reads.

| Table descriptors | Share of offsets eligible for file hints | Cold wall s | Cold CPU s | Kernel s | Guest requests | Resident CPU s | Resident CPU s without hints |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0% | 5.505 | 4.185 | 3.320 | 488,681.5 | 0.585 | 0.110 |
| 12 | 3.74% | 5.677 | 5.350 | 3.530 | 488,681 | 0.595 | 0.130 |
| 32 | 9.85% | 5.477 | 4.580 | 3.360 | 488,680 | 0.555 | 0.115 |
| 64 | 19.82% | 5.674 | 5.685 | 3.260 | 488,680.5 | 0.565 | 0.135 |
| 330 | 100% | 5.574 | 5.000 | 3.260 | 488,681 | 0.465 | 0.115 |

The [first two passes](results/trace-initial.csv) suggested a 1.960 CPU-second advantage for 32 descriptors over mapped hints. After [four more passes](results/trace-repeat.csv), the aggregate median comparison reversed to a 0.395 CPU-second disadvantage. The 32-descriptor setting finished faster in four of six pairs, with only 0.028 seconds between elapsed medians. The 64 setting reduced CPU in three of six pairs. No setting showed a reliable optimum. Every policy requested the same logical ranges. The difference between the largest and smallest median request counts was just 1.5.

The 64-descriptor resident run used 0.430 CPU seconds more at the medians with hints enabled. Even removing that entire cost would be small beside the 24.625 CPU-second full-node gap to master. A resident-only control cannot predict the penalty for skipping useful hints on cold data.

[All file phases](results/trace.csv) · [Medians](results/trace-medians.csv) · [Paired changes vs mapped hints](results/trace-paired.csv)

## Checks, limitations and next experiment

* All 24 independent stock-node restarts matched the expected tip and UTXO result. The four live hashes also matched. The [audit](src/check.py) reconciled 4,896 ordered block submissions across repeated windows, with two observations per build and condition. The [360-file manifest](results/fixture-before.log) matched [after validation](results/fixture-after.log) and [after isolated replay](results/fixture-final.log).
* The candidate passed [856 Core unit cases](results/tests/bcap-unit.log), [10 functional tests](results/tests/bcap-functional.log), [eight additional functional tests](results/tests/bcap-extra.log) and [five LevelDB suites](results/tests/bcap-leveldb.log), including fault injection and recovery. [Ordered probes](results/tests/probe.log) exercised failures, snapshots, compaction and reopen. [Lifetime checks](results/tests/lifetime.log) exercised one-page exclusion, failed advice and descriptor reuse. [Concurrent checks](results/tests/race.log) covered 24,000 opens and 480 forced failed shared reservations at three limits. No new sanitizer run, crash campaign or non-Linux build was performed in this round.
* Read volume on this VM met the 50% research threshold for process-attributed reads. The underlying physical read target and full IBD time remain unmeasured. The 8 MiB guest read-ahead setting is unusually high. Repeated local replays on this machine cannot establish performance on HDD, SATA SSD or NVMe. Two validation observations per condition and one scan per build give limited timing precision.
* I would keep [Precise](patches/vpoint-master.patch) as the small upstream reference. The grouped patch is much larger and still exceeds the CPU and scan targets. I would not propose it as a default. The next useful CPU test is to vary lookup worker count while holding script parallelism constant on identical runs, including an already resident control. Track script CPU as well as lookup CPU. For the remaining request problem, compare against a conventional read-ahead device before spending more complexity on descriptor selection. Include the follow-on UTXO scan in that comparison.

[Individual measurements](results/runs.csv) · [Medians and ranges](results/medians.csv) · [Within-order changes](results/paired.csv) · [Differences of medians](results/comparisons.csv) · [Block intervals](results/periods.csv) · [Completion log](results/completion.log)
