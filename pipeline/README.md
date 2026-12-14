# Bitcoin Core LevelDB · Can lookups share the wait?

**Keep precise point prefetch as the reference. Retain bounded overlap as an experiment.** Allowing a worker to start another lookup after issuing a hint reduced waits and kernel CPU. On its own it barely moved the number of guest storage requests. Widening one hint on a busy mapping made a separate trade, saving requests at the cost of more bytes. Master still beat the combined build in both ordinary cold comparisons. The results do not support an upstream submission of this implementation.

Open the [offline results viewer](report.html) to change baselines, view ranges and inspect raw records. The [run ledger](results/runs.csv), [per-thread-group counters](results/roles.csv) and [paired differences](results/matched.csv) preserve the individual observations. This fourth study extends the [earlier point-cost work](../pointcost/README.md). The disk I/O and UTXO write projects remain separate. No changes were published.

## 288 real mainnet blocks

The controls start at [Bitcoin Core master 9cbb3132](https://github.com/bitcoin/bitcoin/commit/9cbb313207efe4cb5a72134e82daa72c2477633a). Precise imports [will's LevelDB subtree PR 70](https://github.com/bitcoin-core/leveldb-subtree/pull/70) exactly. The new scheduling prototype tests at most four or twelve active lookups per prevout worker, without repeating the index or filter search. The combined variant uses the twelve-input window and the prior 512th-lookup widening rule. [Design and limits](docs/design.md) describe the code and the risks of reentering the read path. The existing queue, block decoder, checksums and validation order remain in place.

These two comparisons ran in opposite orders with the default cache, eight workers per chainstate, cold guest tables and 1,216,665 transactions. Each column is a separate median. CPU seconds include all threads. GB means 10⁹ bytes. The virtual disk counts cover the entire guest. **No physical hardware counters were available.**

| Median of two | Master | Precise | Window 12 + delay | Change vs precise | Change vs master |
|---|---:|---:|---:|---:|---:|
| Elapsed s | 58.95 | 63.84 | 61.55 | −2.29 (−3.59%) | +2.59 (+4.40%) |
| Total CPU s | 142.35 | 164.49 | 157.17 | −7.32 (−4.45%) | +14.82 (+10.41%) |
| Kernel CPU s | 4.30 | 16.01 | 12.23 | −3.78 (−23.62%) | +7.93 (+184.63%) |
| Process read GB | 11.394 | 5.024 | 5.584 | +0.559 (+11.14%) | −5.811 (−51.00%) |
| Guest requests | 6,402.5 | 490,017 | 466,404.5 | −23,612.5 (−4.82%) | +460,002 (72.85× total) |
| Peak RSS MiB | 11,434 | 5,657 | 6,155 | +498 (+8.81%) | −5,279 (−46.17%) |

The request reduction and kernel CPU saving appeared in both pairs. **The total CPU and elapsed improvements reversed with order.** In the first comparison the combined build used 15.31 fewer CPU seconds than precise. In the second it used 0.67 more. The median CPU result for one build should not be treated as an upper bound on its overhead. VM scheduling and host load are plausible sources of noise. The master run in the second order also recorded 16,202 cgroup file refaults versus 38 in the first. Both master runs remain in the table.

| Ordered run | Elapsed s | CPU s | Kernel s | Read GB | Guest requests | Voluntary switches, prevout workers |
|---|---:|---:|---:|---:|---:|---:|
| First · Master | 60.097 | 146.62 | 3.50 | 11.361 | 4,926 | 8,824 |
| First · Precise | 67.780 | 175.45 | 17.60 | 5.024 | 490,119 | 493,980 |
| First · Window 12 + delay | 62.593 | 160.14 | 12.56 | 5.588 | 466,233 | 94,842 |
| Second · Window 12 + delay | 60.499 | 154.19 | 11.89 | 5.579 | 466,576 | 96,972 |
| Second · Precise | 59.896 | 153.52 | 14.41 | 5.024 | 489,915 | 495,724 |
| Second · Master | 57.812 | 138.08 | 5.09 | 11.428 | 7,879 | 8,804 |

Voluntary worker switches fell 80.62% at the medians versus precise. CPU in that worker group fell from 34.83 to 29.66 seconds. Linux task counters cannot identify the reason for every switch. Non-worker CPU also varied substantially. Use the [matched cohort summaries](results/cohort-medians.csv) for the headline comparisons. The [full cohort](results/medians.csv) includes additional controls at different times.

## Which part helped?

* **Overlap alone.** In two more reversed comparisons, Window 12 lowered kernel CPU by 20.1% relative to precise. Request counts differed by less than 0.03% in either comparison. At two workers it brought elapsed time down from 88.75 to 65.13 seconds in one run. The matched master still took only 58.56 seconds. [Window and worker controls](docs/screening.md) include both depths.
* **Earlier delayed policy.** With the same widening rule on both sides, [two separate comparisons](docs/screening.md) found that adding the window reduced median CPU from 168.01 to 153.76 seconds (−8.48%) and elapsed time from 64.76 to 59.63 seconds (−7.93%). Both orders favored overlap. The request difference was only 0.064%. The wider hint accounts for the meaningful request reduction, while overlap reduced waiting.
* **Table openings.** Only the first read on a point-opened table changed. A smaller hint reduced process reads by 597 MB over 288 blocks but raised guest requests 9.46%. A larger hint reduced requests 8.59% while adding 544 MB and slightly increasing CPU. In [two sparse query passes](docs/queries.md) the small hint read 0.551 GB versus 1.486 GB for precise, saving 63% while issuing 4.34% more requests. This is worthwhile as a low-volume control. It is a poor general solution to the request-count problem.

## Pressure, warm state and scans

Two reversed 36-block comparisons used 171,454 mainnet transactions, 64 MiB dbcache and 8 GiB external memory pressure. [Individual results](docs/pressure.md) include CPU, storage, refault and anonymous memory details.

| Median | Master | Precise | Window 12 + delay | Change vs master |
|---|---:|---:|---:|---:|
| Elapsed s | 62.00 | 8.91 | 8.48 | −86.3% |
| Total CPU s | 125.32 | 23.21 | 21.00 | −83.2% |
| Process read GB | 216.901 | 2.024 | 2.030 | −99.1% |
| Guest requests | 838,713 | 81,154.5 | 81,225 | −90.3% |
| Peak RSS MiB | 1,072 | 2,096 | 2,092 | +95.1% |

Most of the pressure benefit is present with precise prefetch. The two builds exchanged places on speed and differed by just 0.29% on reads. The increase in peak RSS matters. The final anonymous footprints of master and the combined build were both about 572 MiB. Much of the resident difference is file-backed. The memory target remains unmet under pressure. A separate fully warmed 288-block run gave 57.99 seconds on master versus 57.96 on the combined build. It establishes no warm-cache gain.

Eight [full scans](docs/queries.md) matched the starting state. In two reversed orders the combined median was 82.92 seconds versus 83.31 for master (−0.47%). The individual changes were +0.63% and −1.54%. This is encouraging for the 2% scan target but does not prove an upper bound.

## Verification and handoff

All **55 new mainnet runs** passed the audit. Every one of the 37 replays matched the expected tip sequence and reopened on an unmodified reader with matching UTXO count, total amount and full hash. All ten lookup passes and eight scans matched their reference answers. The 360-file input hash was unchanged. Both twelve-input variants passed 850 Core unit cases, 18 functional variants and five LevelDB suites per build. The combined build also passed a separate 40-round recovery test, including 10 crashes during restart. See [test coverage and limitations](docs/tests.md).

The [measurement protocol](docs/method.md) explains the counters and exclusions. [Builds and line counts](results/builds.csv) include exact revisions, executable digests, archives and separate upstream-test counts. Production changes against master were +34/−1 for precise, +43/−1 for the earlier delay, +104/−1 for either window, +113/−1 for the combined policy and +48/−5 for either tail. The common tests add 75 lines and remove 3. No variant changes consensus, validation requirements, the stored format or the write path. None requires an interposer, hard-link checks, a new user setting or a kernel change.

The [full experimental patch](patches/pipeline12defer-master.patch), [window-only patch](patches/pipeline12-master.patch), [source bundle](patches/point-pipeline.bundle) and [reproduction guide](docs/reproduce.md) preserve the work. Run `bash lab/pipeline/src/verify.sh` from the directory containing `lab`. The original Library archive was inaccessible. The input was the verified, independently reconstructed fixture from the earlier study.

**Next decision.** On this 4-CPU, 16 GiB Linux guest with an unusually wide 8 MiB read-ahead window, spending roughly 559 MB of extra data bought about 23,613 fewer requests against precise. That is a tradeoff, with about 73 times as many requests as master still remaining. Test the simpler precise policy and the small-tail control on a second chainstate and physical SSD and HDD systems before investing in a non-recursive staged lookup API. The extra coupling, reverse completion order and per-mapping threshold make upstream acceptance of the current prototype unlikely. Full IBD performance, physical storage, long-term eviction, non-Linux builds and broader hardware behavior remain unverified.
