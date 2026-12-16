# Bitcoin Core LevelDB read-ahead research

**Research paused. Experimental results only.** In a Linux VM under memory pressure, selective prefetching cut block replay time by 84%. With a larger cache and no added pressure, the same build took 10% longer than unmodified Bitcoin Core. These results do not justify a change to Bitcoin Core defaults.

[Latest study](budget/README.md) · [Individual runs](budget/docs/tables.md) · [Method](budget/docs/method.md) · [Reproduction guide](budget/docs/reproduce.md) · [Experimental patches](budget/patches)

## What was tested

When Bitcoin Core looks up an unspent transaction output, the kernel may read much more of the LevelDB table than that lookup needs. This project tested whether requesting specific data blocks could keep useful pages in memory and reduce repeated reads. The experiments also measured the cost of many smaller storage requests, additional CPU work and slower sequential scans.

The final comparison replayed mainnet blocks from a verified height 965,000 starting state. The experimental build grouped up to 32 previous-output lookups and retained at most 64 file descriptors for prefetch hints. The [comparison build](https://github.com/bitcoin/bitcoin/commit/8e69dc824e5c0a3e4ef88056c21e753454676cb2) used unmodified upstream code.

| Workload | Build | Elapsed s | CPU s | Process reads GB | Guest read requests | Peak RSS MiB |
|---|---|---:|---:|---:|---:|---:|
| 288 blocks, default database cache | Upstream | 49.49 | 140.71 | 11.361 | 4,442 | 11,448 |
| 288 blocks, default database cache | Bounded FD | 54.66 | 165.33 | 5.024 | 489,376 | 5,663 |
| 36 blocks, 64 MiB cache, 8 GiB added pressure | Upstream | 60.95 | 117.17 | 196.944 | 767,175 | 1,109 |
| 36 blocks, 64 MiB cache, 8 GiB added pressure | Bounded FD | 9.60 | 24.40 | 2.024 | 81,060 | 2,093 |

Each row reports the median of two runs with the build order reversed. Compare builds within a workload. The workloads also differ in block count, cache size and worker settings. The large gains under pressure were already present with mapped hints. The descriptor cap mainly limited competition for open files.

**What the headline misses**

- With the default cache, process reads fell 55.8% but CPU rose 17.5% and guest requests increased about 110-fold. A subsequent full UTXO scan took 20.2% longer in one observation and erased nearly all the byte savings.
- Under pressure, CPU fell 79.2% and process reads fell 99.0%. Peak process RSS rose 88.7% as more mapped pages stayed resident.
- The guest used unusually wide 8 MiB read-ahead. Physical media traffic and full initial block download time remain unknown. Results may differ substantially on other systems.
- All 24 final full-node replays matched the expected tip and UTXO result after independent restarts. The [test records](budget/results/tests) include 856 Core unit cases, 18 functional cases and five LevelDB suites. The experimental code has not been adopted by Bitcoin Core.

## Inspect the evidence

The repository contains the research history, patches, test harnesses, recorded measurements and offline reports. The chainstate, raw block files, wallets and compiled programs are excluded. Bitcoin Core and LevelDB notices are preserved in [CORE-COPYING](patches/CORE-COPYING) and [LEVELDB-LICENSE](patches/LEVELDB-LICENSE).

From the repository root in a writable checkout, run the following to check the saved evidence offline. Use Bash, GNU utilities and Python 3.12 with assertions enabled. The second command optionally checks the interactive report with Node.js.

```sh
bash budget/src/verify.sh
node budget/src/test_viewer.cjs
```

To compare the measurements interactively, open [budget/report.html](budget/report.html) from a local checkout. The [run ledger](budget/results/runs.csv), [paired differences](budget/results/paired.csv) and [raw replay records](budget/results/replays) are also available separately.

| Research question | Studies |
|---|---|
| When should Linux read ahead? | [Original replication](docs/replication.md), [selective suppression](followup/README.md), [point costs](pointcost/README.md) |
| Can the work overlap? | [Pipeline](pipeline/README.md), [ordered reads](fifo/README.md), [grouped validation](validation/README.md), [larger groups](stride/README.md) |
| Where do extra reads come from? | [First table reads](pages/README.md), [mapping sizes](narrow/README.md), [positional reads](positional/README.md), [scan behaviour](scans/README.md) |
| Is file advice worth keeping descriptors open? | [File descriptor hints](vector/README.md), [bounded descriptors](budget/README.md) |

## Original replication report

The following report records the first phase, with different builds and repeat counts. Its figures are separate from the final comparison above.

**Keep the native point-lookup build as a research candidate. Do not recommend a default change yet.** Linux mapped-file read-ahead can multiply guest storage traffic dramatically on this VM. Saving those bytes helps the most when reclaim is continually evicting pages. With enough memory for the tables, avoiding read-ahead can increase the number of waits and the CPU cost. A shorter replay does not imply a shorter full initial block download.

[Assessment, cache comparisons and scan checks](docs/assessment.md) cover the evidence behind this decision.

The measured benefit is conditional. The old 322.93 s default, 35.97 s modified and 37.57 s repeat are user-supplied observations only. The original archive was unavailable for independent audit. The replication uses public mainnet inputs and an independent offline audit. The old measurements are excluded from all new statistics.

## Mainnet evidence

All rows use the same settled 965,000 AssumeUTXO fixture, starting with 165,734,792 coins. The 36-block trace has 171,454 transactions. The 288-block trace has 1,216,665. The guest is Linux 6.18.64 on KVM with 4 CPU equivalents, 16 GiB of cgroup memory, no swap, an overlay filesystem and 8 MiB queue read-ahead. Its 11.37 GB of original snapshot tables normally fit. The pressure test held another 8 GiB of anonymous memory in the controller. No system-wide settings changed.

| Workload | Build | Seconds | Process reads GB | CPU s | Peak RSS MiB |
|---|---|---:|---:|---:|---:|
| 36 cold, five-round median | Stock | 10.349 | 11.359 | 20.87 | 5,562 |
| Same | Meter only | 10.524 | 11.359 | 20.10 | 5,560 |
| Same | Meter with MADV_RANDOM | 11.847 | 1.046 | 27.32 | 1,718 |
| 36 cold, matched native round | Stock | 10.447 | 11.359 | 20.24 | 5,544 |
| Same | Meter with MADV_RANDOM | 11.729 | 1.046 | 27.38 | 1,718 |
| Same | Native point prefetch | 9.076 | 2.024 | 23.15 | 2,097 |
| 36 cold, pressure, two native rounds, median | Stock | 69.893 | 214.029 | 118.16 | 1,043 |
| Same | Meter with MADV_RANDOM | 12.317 | 1.046 | 30.07 | 1,717 |
| Same | Native point prefetch | 9.085 | 2.024 | 22.92 | 2,095 |
| 288 cold, first 64 MiB round | Stock | 63.681 | 11.361 | 156.21 | 11,438 |
| Same | Meter with MADV_RANDOM | 77.754 | 4.404 | 198.72 | 5,073 |
| Same | Native point prefetch | 64.016 | 5.063 | 170.34 | 5,768 |

GB is decimal. The process counter is Linux read_bytes for bitcoind. The separately recorded guest device counters generally agree. Neither reveals physical disk traffic. Times cover the local submitblock loop only, including validation and any contemporaneous compactions. Startup, staging, shutdown and verification are separate. Single trials are observations. Repeated medians, ranges, matched changes and full per-run counters are in the files below.

* **Cold replication.** MADV_RANDOM saved 10.31 GB (90.79%) and cost 1.50 s (14.48%) comparing medians. It was slower in all five alternating rounds. Major faults rose from about 2,200 to 256,000. The meter alone left read volume essentially unchanged. No advice error or off-target random mapping was observed.
* **Memory pressure.** A separate quiet triplet reproduced severe amplification, at 214.49 GB and 62.48 s for stock versus 1.05 GB and 14.36 s for random. Across two native rounds in opposite order, point prefetch saved 212.005 GB (99.05%) and 60.81 s (87.00%) comparing medians. File refaults across the cgroup fell from 49–50 million to 4–7. Native peak RSS doubled under pressure, mainly from file-backed pages. Median endpoint anonymous RSS differed by under 2 MiB. This sensitivity can explain a large speedup on a constrained guest. The original environment remains unknown.
* **Sustained replay.** In the first 64 MiB cold comparison, point prefetch saved 6.30 GB (55.4%). It gained 2.50 s on the first 36 blocks and lost 2.84 s on the next 252. CPU rose 14.13 s (9.0%). All three builds logged three completed compactions and four batch completions within the timed loop. Shutdown work and final database sizes are separate in the records. Across the first cold pair at each of six cache settings, the median paired changes were 55.8% fewer process bytes read, 5.6% longer elapsed time and 12.0% more CPU. See [the cache matrix](results/sustained.md) for the other 288-block pairs, including explicit and automatically selected cache sizes.
* **Point lookups.** With 16,384 genuine previously unspent outputs, a cold batch of RPC queries fell from 6.87 to 4.63 s with point prefetch. The experimental additional metadata hints further reduced reads to 0.45 GB in this test. Those extra hints increased CPU and elapsed time over the smaller patch during block validation. [Lookup details](docs/lookup.md) separate batched RPC cost from native DB latency.
* **Sequential access.** The point-only patch took 3.41% and 3.25% longer than stock to hash the full mainnet UTXO set in opposite orders. Both missed the 2% threshold. Whole-mapping random advice slowed the synthetic cold scan by about 18.5×. Ordinary pread already limited reads for the sparse synthetic trace. Advice on the file descriptor had little effect on mapped sparse reads. The [Linux controls](docs/mechanisms.md) are synthetic. Full 165.7-million-coin scans are separately identified by mode in [the read-only results](results/readonly.csv).

## Findings against the research targets

| Target | Outcome on this host |
|---|---|
| 50% fewer physical storage reads | Unknown. The initial cold 288-block pairs cut process reads 55.4–56.9%. No physical device counters were available. |
| 20% faster IBD | Unestablished. The short pressure win did not extend to ordinary 288-block timing. The replays exclude network download and earlier history. |
| Less than 5% extra memory | Missed for peak RSS under pressure. Median anonymous memory at the endpoint rose by 0.3%. Ordinary cold peak RSS fell substantially. |
| Less than 5% extra CPU | Missed in all six primary cold sustained comparisons. CPU improved substantially in the pressure condition. |
| Less than 2% scan regression | Missed in both orders. The full-scan median rose from 84.59 to 87.40 s. |
| Matching validation outcomes | 62 of 62 restarted replay databases matched the expected endpoint. Five scans matched the starting commitment. Eight query runs agreed. |
| Format and consensus unchanged | No changes to consensus, serialization, writes, sync or recovery code in the retained diff. |

The native branch passed 850 Core unit cases, 18 functional test variants and five LevelDB suites, including interrupted writes and recovery. [Test details](docs/tests.md) include the exact UTXO hashes, retries, coverage limits and the 25 node restarts and 15 further crashes during recovery. The offline audit checks 180 additional synthetic file trials separately.

## What is in the local branch

Both the requested SHA and master at the start of production work resolved to `65800c81b1aa85d1e5f4b0a9d515891d38cc1d15`. The Bitcoin checkout has an unchanged master and local branch `research/leveldb-readahead` at `e629b12820bcf8a4820773abc65c5c0b062c6fb8`. The independent lab has its own local Git history. Nothing was pushed, published, submitted or commented on. The other optimisation projects were not accessed or combined.

The branch applies will's existing [bitcoin-core/leveldb-subtree #70](https://github.com/bitcoin-core/leveldb-subtree/pull/70) exactly at `f1fa37152556c29802428942ad4c3ab240009844`. It asks Linux to fetch only the page range of a selected point-read data block with POSIX_MADV_WILLNEED. The ordinary read and checksum checks still run. Iterators keep normal read-ahead. Production changes are +34/−1 lines and tests are +75/−3. No new option, preload dependency, hard-link heuristic, consensus rule, data format, write, sync or recovery change was added. The separate 12-line local metadata extension remains an experiment outside this branch.

A duplicate upstream submission would have little value. The strongest useful contribution is independent evidence for the existing review, especially the pressure, default-cache and scan results. The new virtual method, hot syscall overhead, effects on other LevelDB users and the lack of physical-device and cross-platform measurements need review. The native patch remains a candidate for further testing, with no recommendation to ship it or combine it with A or B.

## Evidence and continuation

| File | Contents |
|---|---|
| [Replication](docs/replication.md) | Individual alternating runs, mapping audit, pressure controls and full checkpoint identities |
| [Measurement boundaries](docs/measurement.md) | Conditioning, staging, timers, faults, read amplification, compactions and memory accounting |
| [Upstream research](docs/upstream.md) · [Implementation](docs/implementation.md) | Source links, historical work, native patch provenance, local experiment and alternatives |
| [Before and after](results/comparisons.md) · [Comparison CSV](results/comparisons.csv) | Individual timings, absolute and percentage changes, medians, ranges and paired savings |
| [Logical and storage I/O](results/io.md) · [I/O CSV](results/io.csv) | Table requests, attributed reads and writes, guest counters and work through shutdown |
| [All replay counters](results/runs.csv) · [Raw trials](results/trials) | Process, guest, logical and mapped I/O, startup, stop, table changes, per-block elapsed arrays, logs and hashes |
| [Sustained CSV](results/sustained.csv) · [Read-only runs](results/readonly) | First 36 versus later 252, cache split, scans and query timings |
| [Tests and hashes](docs/tests.md) · [Logs](results/tests) · [Patches](patches) | Raw test logs, upstream mboxes and measurement and metadata patches |
| [Reproduce or resume](docs/reproduce.md) · [Source](src) | Input sources, verification, build, experiment and audit commands |

The portable results need Python 3.11 or later and sha256sum. From the lab's parent directory run

```bash
bash lab/src/verify-results.sh
```

This verifies the distributed checksums and rebuilds the tables from the saved evidence. It needs no network or mainnet data. The audit rejects pending replay states. To analyse a new cohort, keep the original lab intact and give the new run its own results and checksums. On this machine the closed fixture, original snapshot, headers, raw blocks and binaries remain separate under the lab's parent. Use `bash lab/src/verify-builds.sh` for the local source and executable checks before resuming.
