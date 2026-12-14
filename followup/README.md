# Selective read-ahead on Bitcoin Core

**Keep the existing point-prefetch patch as the comparison branch. Leave default behaviour unchanged.** Both new controllers made already-hot mapped reads cheaper. Neither met the combined CPU, read-volume and scan goals. The most useful finding is how quickly a small number of missed hints can bring back the original read amplification.

This is a standalone continuation of the [earlier lab](../README.md). It uses the same verified, closed mainnet fixture at 965,000 with 165,734,792 UTXOs and a new master pinned at `9cbb313207efe4cb5a72134e82daa72c2477633a`. No other optimisation is included. No push, submission or external comment was made. The original personal Library archive was unavailable. The prior lab reconstructed the inputs independently and its measurements remain separate.

## What changed

The point build imports will's [bitcoin-core/leveldb-subtree PR 70](https://github.com/bitcoin-core/leveldb-subtree/pull/70) at `f1fa37152556c29802428942ad4c3ab240009844`. It issues a Linux WILLNEED hint for a specific mapped data block after a point lookup passes the filter. Sequential iterators retain normal read-ahead. There is no dependency on a preload library, link count, kernel tuning or new option.

| Local Bitcoin branch | Hypothesis | Production lines vs master | Tests in subtree |
|---|---|---:|---:|
| research/leveldb-point | Fetch the point block before the fault | +34 / −1 | +75 / −3 |
| research/leveldb-selective | Guard the hint with evidence of prior-page eviction | +58 / −1 | +75 / −3 |
| research/leveldb-resident | Back off after eight sampled target-page hits | +49 / −1 | +75 / −3 |

Guard and resident are independent experiments adding 24 and 15 production lines to point, respectively. The lab supplies the additional deterministic tests separately. None of the branches changes consensus, validation checks, stored data, the write path, durability or recovery logic. Source, object layout and full commit IDs are detailed in [the methods](docs/method.md). The original development branch remains intact.

## Cold mainnet validation

The default-cache replay covers 1,216,665 genuine transactions in blocks 965,001–965,288. Two rounds reversed the relative order of stock, point and guard. Backoff ran in the second round. The figures are medians for two runs except the last two rows, which isolate the matched backoff comparison. Percentage changes are medians of the individual paired deltas. GB is decimal. CPU is total process CPU.

| Build | Wall s | CPU s | Process read GB | Guest read requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|
| Stock | 58.11 | 141.18 | 11.361 | 5,007 | 11,455 |
| Point | 62.25 | 161.89 | 5.024 | 489,841 | 5,662 |
| Guard | 60.41 | 150.51 | 11.361 | 5,677 | 11,458 |
| Stock in round two | 58.79 | 140.61 | 11.361 | 5,069 | 11,451 |
| Backoff in round two | 66.05 | 166.10 | 11.368 | 655,737 | 8,496 |

* **Point** saved 6.34 GB (55.78%) but added 4.14 elapsed seconds (7.16%) and 20.71 CPU seconds (14.66%). The CPU penalties were 12.16% and 17.16%. The first 36 blocks gained 0.89 s and the following 252 lost 5.03 s. Lower byte volume came with about 98 times as many guest requests.
* **Guard** preserved roughly stock read volume. Its kernel CPU was close to stock, but total CPU was 6.59% higher across the two pairs. In the diagnostic run it read 10.36 GB by the end of block one, before it had enough evidence of eviction.
* **Backoff** added 7.27 elapsed seconds (12.36%) and 25.49 CPU seconds (18.13%) in its native pair. On the separate diagnostic replay it issued the same number of hints as point through block 120. At block 121 it had withheld 63 and read 289 MB more. By block 240 it had read 6.67 GB more. It still paid for 598,976 hints in 288 blocks.

![Cumulative reads on mainnet. Backoff converges to stock read volume over 288 blocks. Under pressure it shadows the point patch for 36 blocks.](results/read-paths.png)

The figure uses the per-block **diagnostic** controls. Skip and point share one executable. Guard probes previously sampled pages. Backoff probes the target page. The pressure panel has no skip run. See [individual block observations](results/progress.csv) and the [CPU investigation](docs/cpu.md) for the controls and their limits.

## When the point patch helps

Under 8 GiB of added anonymous pressure, each 64 MiB database-cache replay processed 171,454 transactions in 36 blocks. Two matched stock/point rounds gave the following results.

| Median | Stock | Point | Absolute Δ | Paired Δ |
|---|---:|---:|---:|---:|
| Elapsed s | 63.80 | 9.50 | −54.30 | −85.06% |
| CPU s | 120.73 | 24.71 | −96.03 | −79.48% |
| Process reads GB | 214.548 | 2.024 | −212.524 | −99.06% |
| Peak RSS MiB | 1,075 | 2,093 | +1,018 | +94.75% |
| Endpoint anonymous RSS MiB | 571.47 | 571.38 | −0.09 | −0.02% |

The guard took 17.65 s and read 47.33 GB in the first round. Backoff took 9.82 s and read 2.02 GB in the second round, alongside 9.77 s and 2.02 GB for point. Preserving the pressure benefit did not require the new controller. The two builds' file-backed mappings contributed to a higher process RSS under pressure. The endpoint anonymous measure cannot establish peak private memory.

For 16,384 real cold prevout queries, point took 4.40 s versus 7.87 s for stock and read 1.49 versus 11.27 GB. Warm RPC comparisons reversed direction between two orders. A synthetic hot-file test isolated the extra CPU per mapped lookup at 263.59 ns for point, 37.45 ns for guard and 18.61 ns for backoff. Each used ten alternating pairs. Avoiding that overhead has value on hot pages, but cold submission and subsequent fault behaviour dominate the observed validation penalty.

## Warm validation

For two 288-block warm pairs, the point patch moved from 3.41% faster to 7.94% slower. Total CPU went from 4.03% lower to 7.90% higher. Kernel CPU increased in both rounds, by 0.69 and 0.64 s. The variation in user CPU was larger. Stock used 142.83 CPU seconds at the median versus 145.35 for point. Guard used 4.05% more CPU than its paired stock run and backoff used 4.36% more. No warm native run read more than 0.23 MB during validation. A consistent warm benefit is unproven.

## Sequential scans

The three old-build full-hash comparisons were 3.25% to 3.88% slower, with a median 3.41% regression. The two new native comparisons were 2.37% and 0.24% slower. One of the two exceeded the 2% target. A few controls help separate causes.

* **Same executable.** All four scans saw one 297-byte request inside the timer. Enabling it changed elapsed time by −1.35% and +1.40% in opposite orders. There was no per-coin advice. Different page residency after startup accounted for the roughly 8 MB read gap.
* **Common link order.** Five iterator object files were byte-identical. Relinking with seven selected functions at the same image offsets changed the point comparison to −1.49% and guard to +2.22%. Code placement and run variability remain plausible contributors. These observations cannot separate their effects.
* **No hash or index.** Full statistics scans ranged from −1.02% to +0.73% versus stock. All four matched the same coin statistics. A single round does not establish equivalence or prove the hash algorithm responsible.

[All scan comparisons](docs/scans.md) include exact timings, orders and controls. There is insufficient evidence to guarantee a regression below 2%.

## Validation

The follow-up includes 64 completed mainnet workloads. All 27 replay clones restarted with the original unmodified reader. Every submitted block matched its expected hash in order. Every endpoint matched the tip, amount, UTXO count and full hash. All 15 full scans agreed on the starting commitment. Four separate no-hash scans matched the expected statistics. All 18 lookup runs matched the same query and reply digests. Counted controls reported no unexpected advice or probe errors. A final [rehash of all 360 starting files](results/rehash.log) matched the original manifest.

| Endpoint | Restarted clones | UTXOs | hash_serialized_3 |
|---|---:|---:|---|
| 965,036 | 9 | 165,732,866 | `e2aaaeeabb54ed22db14e77648720c7e73113b8878fec49be83691eaf9563da3` |
| 965,288 | 18 | 165,542,149 | `38db8b9eb1d22dd64d4aa512ac3d27239967696bf70d44ef3d86304305587907` |

Point, guard and backoff each passed 850 Bitcoin Core unit cases, 17 functional variants and the five selected LevelDB suites, including fault injection and recovery. Guard needed a repeat of the LevelDB suites. The two new controllers each passed five deterministic runs of failure handling, boundary and eight-reader concurrency tests. Original full interrupted-write crash testing belongs to the earlier point branch. The 40-cycle crash experiment was not repeated for these new branches. The current functional tests exercise reorganisation, snapshot operations, validation, reindex and IBD-related behaviour on regtest. This is not a performance measurement of complete IBD, snapshot creation or background validation on mainnet. Non-Linux builds and physical hosts remain untested.

**One LevelDB assertion failed in the first guard run.** HiddenValuesAreRemoved observed an old internal version after automatic compaction had emptied level 0 before a manual pass. The unchanged test also failed on the pinned, unmodified master and once on backoff. The guard suite subsequently passed. This establishes that the problem occurs on stock. It cannot tell us whether either patch affects its probability. [The compaction investigation](docs/compaction.md) retains the failure, the stock control, all 576 focused invocations and the exact logs. No assertion or compaction behaviour was relaxed.

## Research decision

| Objective | Assessment |
|---|---|
| Halve physical reads | Physical media were inaccessible. Point saved 55.78% of process reads in the ordinary cold 288-block pairs. No actual disk or SSD claim follows. |
| Improve IBD by 20% | Unestablished. These local mainnet validation replays exclude network download and earlier history. |
| Add under 5% CPU | Point missed in both cold 288-block pairs. Backoff missed in its matched pair. Guard was variable and saved no meaningful cold bytes. |
| Add under 5% memory | Peak RSS missed under pressure. Endpoint anonymous RSS was close to stock. |
| Stay below 2% scan cost | No reliable bound. Earlier builds consistently missed. One of two new native point pairs missed. |
| Preserve correctness | All mainnet endpoints matched. A separate intermittent compaction-test failure also reproduced on stock. No consensus, data-format or write-path changes. |

Neither new gate should replace the simpler point patch. Do not enable it by default, combine it with the other projects or propose a duplicate upstream change. The useful upstream contribution would be the independent workload evidence for the existing review. General acceptance looks unlikely until the cold CPU and scan costs are bounded on ordinary storage. The KVM guest's 8 MiB read-ahead is unusual. The next test should repeat the same-executable and source-pair experiments on real NVMe, SATA SSD and HDD hosts with their ordinary settings. Compare cold request counts and reclaim as well as bytes. Avoid tuning a gate to the single guest's window.

## Reproduction and records

| Record | Purpose |
|---|---|
| [All measurements](results/measurements.md) | Every individual mainnet result, paired absolute and percentage changes, medians, ranges, syscall counters, startup and shutdown |
| [Raw ledger](results/runs.csv) · [Pairs](results/pairs.csv) · [Repeated](results/repeated.csv) · [Original scans](results/original-scans.csv) | Per-process and guest I/O, faults, memory, hashes and comparison statistics |
| [Replays](results/replays) · [Scans and queries](results/scans) · [Block traces](results/progress.csv) | Raw counters, compressed daemon logs, per-block timings, mapping checks and controls |
| [CPU and lookups](docs/cpu.md) · [Scans](docs/scans.md) · [Compaction](docs/compaction.md) | Which hypotheses the data support and where they remain inconclusive |
| [Methods](docs/method.md) · [Resume or rebuild](docs/reproduce.md) · [Test logs](results/tests) | Source pins, measurement boundaries, validation, limitations and commands |
| [Native bundle](patches/selective-native.bundle) · [Patches](patches) · [Existing upstream patch](../patches/core-pr70.mbox) · [Harness](src) | Exact local branches relative to the pinned parent, alternative diffs and experiment sources |

For the network-free audit, run the following from the parent of lab/.

```bash
bash lab/followup/src/verify.sh
```
