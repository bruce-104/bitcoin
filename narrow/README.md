# Bitcoin Core LevelDB read-ahead · Limiting the first mapped read

**Keep [Precise](patches/npoint-master.patch) as the reference. Retain [Suffix](patches/ntail-point.patch) for sparse cold lookups and further testing only.** An extra eight lines cut a further 69% of point RPC read bytes and 48% of short validation reads under memory pressure on this VM. Both workloads issued more requests than Precise. Across 288 real blocks, Suffix saved another 656 MB but added about 50,500 requests. The subsequent full UTXO scan consumed nearly all the saved bytes. Changing only the opening range is unlikely to solve both costs.

[Compare the trials offline](report.html) · [Native observations and paired changes](docs/native.md) · [Low memory and RPC](docs/short.md) · [Emulated table trials](docs/guest.md) · [Method](docs/method.md) · [Reproduce and audit](docs/reproduce.md)

## What changed

The previous [positional readers](../positional/README.md) did little to change how many cold ranges the kernel needed. This experiment changes which pages are present **before** point reads. On the native VM a normal mapped footer read often brings in about 4 MiB near the end of a large table. Most of that data is unnecessary for sparse lookups. Suffix asks Linux to fetch a smaller contiguous range before touching the footer. It also gives up some useful read-ahead for later point requests.

| Build | Behaviour | Production lines vs master | Test lines |
|---|---|---:|---:|
| Master | [Bitcoin Core 7089f549](https://github.com/bitcoin/bitcoin/commit/7089f549fc8a2d5cecc37e69ce5777e4dabf061a) | 0 | 0 |
| Precise | Exact [LevelDB subtree PR 70](https://github.com/bitcoin-core/leveldb-subtree/pull/70) by will, hinting the selected data block | +34 / −1 | +75 / −3 |
| [Suffix](patches/ntail-master.patch) | Also hint the last 1/32 of a table on open, capped at 1 MiB, for tables at least 1 MiB with a filter policy | +42 / −1 | +75 / −3 |

The [Git bundle](patches/narrow.bundle) requires the pinned upstream parent. [Commits and binary hashes](results/builds.csv) are recorded. Changes are confined to bundled LevelDB. No new node option, descriptor retention, database format, consensus, durability or write-path changes. The existing advice implementation is Linux-only with a no-op default on other backends. I did not build other operating systems in this round. The original personal Library archive remained unavailable. This separate project uses its own verified mainnet fixture. No code from the other optimisation projects was incorporated. All changes remain local.

## Cold mainnet validation

The 288 blocks contain 1,216,665 transactions through height 965,288. Each build ran twice in reversed group order from the same closed database, with the default database cache. The numbers are medians. Wall clocks measure local submission and response. CPU includes all node threads. GB are decimal process-attributed reads. Requests count completed reads across the whole guest virtual device. **Physical media traffic is unknown.** The native Linux VM has 16 GiB of RAM and an unusually wide 8 MiB read-ahead setting.

| Build | Wall s | CPU s | Kernel s | Reads GB | Requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|
| Master | 56.487 | 137.730 | 3.800 | 11.376 | 5,735 | 11,428 |
| Precise | 63.926 | 163.810 | 15.595 | 5.024 | 489,579 | 5,675 |
| Suffix | 64.757 | 162.340 | 16.070 | 4.368 | 540,060.5 | 5,070 |

Suffix cut reads by 61.6% against master but took 14.6% longer, consumed 17.9% more CPU and made about 94 times as many virtual read requests. Against Precise the CPU differences were +6.45 and −9.39 seconds. The lower median therefore does not establish a CPU win. Elapsed time increased in both orders. Major faults fell from 342 to 11.5 at the medians while minor faults increased from 812,729 to 854,139. A reduction in major faults can accompany more storage operations when the application explicitly initiates reads before the first fault.

## Following validation with a full scan

Each live scan runs `gettxoutsetinfo hash_serialized_3` on the same node immediately after recording the state of the original table pages. The combined columns sum the two timed phases, excluding startup, instrumentation gaps, shutdown and independent verification.

| Build | Gaps before scan | Scan s | Scan CPU s | Scan GB | Scan requests | Combined s | Combined GB | Combined requests |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 2,902.5 | 77.631 | 77.870 | 0.055 | 3,070.5 | 134.118 | 11.430 | 8,805.5 |
| Precise | 308,553 | 88.113 | 84.705 | 6.350 | 309,390.5 | 152.039 | 11.374 | 798,969.5 |
| Suffix | 340,444 | 85.464 | 81.300 | 7.006 | 341,217.5 | 150.221 | 11.375 | 881,278 |

Suffix improved the scan by 2.65 seconds against Precise (3.0%) but regressed by 7.83 seconds against master (10.1%), missing the 2% target. Suffix lost 0.49 seconds against Precise over both phases in the first order and gained 4.13 seconds in the second. The combined median remained 12.0% slower than master. Master scan requests varied from 70 to 6,071 with the amount of data still cached. Differences in scan timing cannot be inferred from request counts alone.

The [file-by-file masks](results/regions-by-table.csv) explain why. Suffix left about 659 MB fewer original pages resident than Precise. In each order over 99.9% of the pages found only in Precise’s cache were in the 3 MiB immediately preceding the last 1 MiB of each table. [Region totals](results/regions.csv) show virtually no difference farther from the end. Almost all the saved reads returned when the node traversed the missing pages. A small suffix changes when those reads happen and splits the work into more operations.

**Shutdown and restart also matter.** Each long run recorded one completed compaction and six batch flushes through shutdown. All live scans included one batch flush with 34,205,927 logged bytes. Snapshot directories grew by 91,298,632 bytes on master and 62,778,866 bytes with either selective build. In both orders, the [restart records](results/shutdown.csv) show master left log 1730 for the stock verifier to recover and remove. Both selective builds had removed it before shutdown. The observed 28.52 MB difference is consistent with deferred cleanup. It is not evidence of permanent write or space savings. These timings cannot guarantee identical background work at every boundary.

## Where Suffix helps

In [two low-memory runs per build](docs/short.md), Suffix cut process reads from 198.606 GB on master and 2.024 GB on Precise to 1.059 GB. It reduced the proportion of original pages cached at validation end from 17.83% on Precise to 9.32%. Against Precise the median request count rose 10.13% and the CPU difference changed sign. The broad protection from repeated eviction under pressure was already present in Precise.

For 16,384 real outpoints on a fresh node, Suffix improved both cold RPC orders. It cut 1.022 GB (68.77%), 0.73 seconds (15.87%) and 0.15 CPU seconds (7.81%) against Precise at the medians. The cost was 1,001.5 extra guest read requests (7.12%). Both same-node repeats were slower than Precise despite zero guest read requests. This does not support a general CPU saving.

## Sensitivity to disk geometry

**Separate emulation using real SST data.** A Linux guest ran two disjoint eight-file groups with reversed build orders using actual LevelDB binaries. It replayed selected offsets from the previous mainnet trace with representative keys and then walked the tables. Figures below are medians per group, including open through the last point. The disk geometry also influences maximum transfer size. The [method](docs/method.md) explains these limits, the interrupted boot and its clean rerun.

| Read-ahead KiB | Master MB | Precise MB | Suffix MB | Master requests | Precise requests | Suffix requests |
|---:|---:|---:|---:|---:|---:|---:|
| 128 | 271.94 | 104.91 | 104.79 | 2,882.5 | 12,965 | 12,903 |
| 512 | 276.19 | 105.97 | 104.79 | 775 | 12,849.5 | 12,905 |
| 2,048 | 276.50 | 104.79 | 104.79 | 313.5 | 12,903 | 12,903 |
| 8,192 | 276.52 | 120.83 | 104.79 | 94 | 11,685.5 | 12,903 |

At 128 KiB, Precise still saved 61.4% of point bytes against master. The request multiplier was about 4.5×, far below the 124× in the 8 MiB table experiment. Suffix reduced opening requests from 80 to 8 at 128 KiB, yet saved only 62 (0.48%) by the end of the point workload. At 2 MiB it made no difference to read volume or requests. On all four configurations a subsequent complete walk equalised read bytes in the [emulated trials](docs/guest.md).

A [page model](results/model.csv) for 329 large original tables predicted 658 MB fewer reads, 50,667 more point requests and 31,834 more scan gaps when switching from a 4 MiB to a 1 MiB suffix. The native differences were 656 MB, 50,482 requests and 31,891 gaps. Intermediate widths only traded one cost for the other in this model. The [subset checks](results/model-check.csv) are on the same trace and do not constitute independent generalisation.

## Checks and recommendation

* Six lookup sessions and their repeats matched the earlier query and reply digests. All 12 mainnet replays matched the full ordered block lists. All stock-reader restarts and six live scans matched the expected UTXO counts, amounts, tips and full hashes at [965,036](../results/result-36.json) or [965,288](../results/result-288.json). The before and after fixture manifests agree.
* On Suffix, [853 Core unit cases](results/tests/ntail-unit.log), [10 functional invocations](results/tests/ntail-functional.log), [8 additional functional invocations](results/tests/ntail-extra.log), [five LevelDB suites](results/tests/ntail-leveldb.log) and [20 targeted boundary and error cases](src/bounds.cc) passed. These include snapshot, reindex, reorganisation, IBD behaviour, recovery and fault injection tests. This round did not time a complete IBD, background mainnet validation, snapshot generation or a physical power loss. It did not repeat the separate crash campaign from earlier work.
* [Raw runs](results/runs.csv), [medians and variability](results/medians.csv), [paired changes](results/paired.csv) and [comparisons](results/comparisons.csv) include process and device I/O, faults, worker CPU, peak memory, phase timing and logged database work. Two runs per build are insufficient for small effect claims. The middle build stayed in the middle of each reversed order.
* **Upstream prospects are weak for the added hint.** The benefit depends on disk geometry and the file layout. The fixed threshold can also cover unrelated iterator and compaction opens. The smaller existing PR is the better basis for more testing. Neither build met the ordinary validation CPU and post-validation scan targets. Avoid a new submission based on these results.
* Next, test a full node on a second native Linux volume with an ordinary read-ahead window and per-device request and latency measurements. Prioritise the short cold lookup and low-memory cases where this VM showed a benefit. For request reduction, the existing [locality analysis](../pointcost/docs/trace.md) suggests limited opportunity inside one block. Test any further scheduling change against an explicit byte budget and include the same-node scan. No other optimisation projects should be combined on this evidence.
