# Bitcoin Core LevelDB read-ahead · Can the scan recover the cost of point reads?

**Keep [Precise](patches/ppoint-master.patch) as the reference. Do not add any of the three scan policies to the default build.** The strongest result remains the 99.0% reduction in process read bytes during the memory-pressure replay. That benefit was already present in Precise. The scan extensions did not reliably recover the time needed to read a fragmented cache. The new growing window removed most of the *additional* requests caused by a fixed window, but a scan still cost more than Precise in the direct follow-up.

[Explore the runs offline](report.html) · [All native observations and differences](docs/native.md) · [Short scans and seeks](docs/tables.md) · [Method](docs/method.md) · [Reproduction and offline audit](docs/reproduce.md)

This independent project uses [Bitcoin Core master f1a8c07a0728a37819f29d5d2fd3d856e948f981](https://github.com/bitcoin/bitcoin/commit/f1a8c07a0728a37819f29d5d2fd3d856e948f981) and [will’s LevelDB subtree PR 70](https://github.com/bitcoin-core/leveldb-subtree/pull/70), checked at the start of the study. Precise is the exact PR subtree. The original personal Library ZIP was unavailable. This round reuses the independently populated and verified mainnet fixtures from this project. The two other optimisation projects remain separate. This study does not include the earlier Ordered API or Batch open changes. All branches and commits are local.

## What was implemented

| Build | Change on top of the preceding row | Production diff from master |
|---|---|---:|
| Master | Stock code | 0 |
| [Precise](patches/ppoint-master.patch) | Hint only the selected block on a point Get after the optional filter | +34 / −1 |
| [Rolling](patches/sroll-master.patch) | After four forward block crossings, hint 512 KiB at a time and refill with 128 KiB left | +92 / −10 |
| [Lead](patches/slead-master.patch) | Also hint up to 64 KiB when positioning the iterator | +94 / −10 |
| [Grow](patches/sgrow-master.patch) | Double full extensions from 512 KiB to a maximum of 4 MiB | +96 / −10 |

The iterator changes are scoped to non-cache-filling table walks on Linux. They also apply to compaction. A seek or reversal resets progress. The point lookup, length checks, checksums and write paths remain intact. The [ledger](results/builds.csv) includes test-line counts, Git trees and binary digests. The [small source bundle](patches/scans.bundle) contains all four modified branch tips and requires the pinned master object.

**Reading the measurements.** Times are seconds. GB and MB are decimal Linux process I/O. Requests are completed read operations on the whole guest virtual device. RSS is peak node memory in MiB. The VM has an 8 MiB read-ahead setting. These counters cannot establish physical media traffic. The primary results are medians of two opposite orders. With two observations, ranges and direction changes are more informative than small differences in medians.

## Mainnet validation followed by a full hash

Each fresh node starts from height 965,144 with cold source tables and the default database cache. All 637,198 transactions through 965,288 are validated. The same node then runs `gettxoutsetinfo hash_serialized_3`. Startup and shutdown have separate clocks. Each phase has its own counters.

| Build | Validation s | CPU s | Kernel s | Read GB | Requests | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|
| Master | 30.605 | 68.110 | 3.055 | 7.916 | 2,877 | 9,604 |
| Precise | 32.632 | 84.465 | 7.885 | 1.751 | 223,299 | 3,659 |
| Rolling | 30.600 | 77.840 | 7.360 | 1.751 | 223,270 | 3,667 |
| Lead | 30.128 | 76.125 | 7.140 | 1.751 | 223,279 | 3,667 |

Precise saved 6.165 GB (77.9%) but used 16.355 more CPU seconds (24.0%) than master. The three hinted versions execute the same point-read logic. Their validation read counts are almost identical. The first Precise validation took 35.58 seconds and the second took 29.69. The differences in this phase offer little evidence of a CPU improvement from scan code.

| Build | Scan s, first / reverse | Median s | vs master | CPU s | Major faults | Read GB | Requests |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 81.49 / 77.04 | 79.269 | — | 79.63 | 62 | 0.103 | 600 |
| Precise | 91.54 / 84.52 | 88.028 | +11.05% | 84.00 | 553 | 8.241 | 183,848 |
| Rolling | 86.41 / 87.25 | 86.828 | +9.54% | 84.09 | 350.5 | 8.258 | 186,610 |
| Lead | 86.10 / 85.48 | 85.790 | +8.23% | 84.48 | 0.5 | 8.238 | 197,286 |

The scan extensions were faster than Precise in the first order and slower in the second. Lead nearly eliminated major faults. Its kernel CPU rose from 2.02 to 2.97 seconds relative to Precise and it completed 13,438 more guest requests. A page can arrive before it faults while still costing CPU, device service and memory bandwidth.

**The earlier savings largely disappear once all UTXOs must be read.** At the end of validation, master had almost all source pages resident. Precise held 27.8% in cache with roughly 183,000 gaps. Master’s first scan also saw about 50,000 file refaults, despite starting with only 89 missing pages. Initial cache state alone cannot determine traffic.

| Build | Before validation GB | Through live hash GB | Measured phases s | Peak through scan MiB |
|---|---:|---:|---:|---:|
| Master | 3.512 | 11.531 | 120.419 | 11,711 |
| Precise | 1.423 | 11.416 | 132.628 | 11,735 |
| Rolling | 1.423 | 11.433 | 128.953 | 11,753 |
| Lead | 1.425 | 11.414 | 126.883 | 11,759 |

The four measured phases are launch, validation, live hash and shutdown. The absolute process read counter stops just before shutdown. All later clones had the same 34,498,368-byte database growth and 33,454,686 bytes of logged Level-0 flushes through stop. The live RPC includes a database flush. [Full phase accounting](docs/native.md) also reports write traffic, faults and guest totals.

## Follow-up on the growing window

The fixed windows appeared to cut through contiguous runs of missing pages. Grow changes only the later extensions and resets the size on a seek. This experiment was designed after the first two orders. A new four-node group tested it once against master, Lead and Precise. Its results stay separate from the medians.

| Build | Validation s | Validation CPU s | Scan s | Scan CPU s | Scan GB | Scan requests | Major faults |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 29.985 | 67.89 | 80.426 | 80.72 | 0.065 | 1,501 | 84 |
| Precise | 29.740 | 76.54 | 83.649 | 80.84 | 8.237 | 183,962 | 552 |
| Lead | 29.031 | 75.17 | 84.144 | 82.33 | 8.238 | 197,256 | 0 |
| Grow | 29.472 | 75.12 | 86.344 | 84.18 | 8.244 | 185,292 | 0 |

Grow saved **11,964 requests (6.07%)** relative to Lead. Compared with Precise it issued **1,330 more requests (0.72%)**, took **2.695 s longer (3.22%)** and used **3.34 s more CPU (4.13%)**. It was 7.36% slower than master on the scan. A single group cannot establish a stable ranking. The mechanism is promising for reducing explicit hint calls, but the additional code lacks a demonstrated net benefit.

## Pressure, sparse lookups and a fresh full scan

| Workload | Build | Wall s | CPU s | Read GB | Requests | Peak MiB |
|---|---|---:|---:|---:|---:|---:|
| 36 blocks under pressure | Master | 82.090 | 117.185 | 198.385 | 722,216 | 1,103 |
| | Precise | 10.348 | 26.165 | 2.024 | 80,892 | 2,088 |
| | Rolling | 8.406 | 21.160 | 2.024 | 80,835 | 2,094 |
| | Lead | 9.147 | 23.475 | 2.024 | 80,852 | 2,105 |
| 16,384 lookup RPCs | Master | 7.574 | 2.325 | 11.270 | 4,286 | 1,645 |
| | Precise | 4.996 | 2.025 | 1.486 | 14,253 | 921 |
| | Rolling | 6.098 | 2.250 | 1.486 | 14,107 | 921 |
| | Lead | 4.684 | 2.095 | 1.486 | 14,251 | 921 |
| Fresh full hash | Master | 83.052 | 80.240 | 11.361 | 4,233 | 11,233 |
| | Precise | 83.872 | 81.510 | 11.370 | 3,907 | 11,227 |
| | Rolling | 82.776 | 78.600 | 11.370 | 3,907 | 11,234 |
| | Lead | 84.240 | 81.580 | 11.370 | 20,218 | 11,236 |

All start at the verified 965,000 checkpoint with a 64 MiB database cache. Grow was tested separately on the later live workload and on controlled tables. The pressure test holds 8 GiB of anonymous memory outside the node and validates 171,454 real transactions.

* **Pressure.** Precise saved 71.742 seconds (87.4%), 196.361 GB (99.0%) and 88.8% of guest requests. Source residency fell from 67.1% to 17.8%. Cgroup file refaults fell from 45.7 million to a median of 8.5. Peak node RSS rose by about 985 MiB (89.3%), chiefly file-backed memory. Anonymous RSS at the end was 566 versus 583 MiB. Better behaviour under reclaim and lower process RSS are distinct goals.
* **Point RPCs.** Precise saved 2.578 seconds (34.0%) and 9.784 GB (86.8%), but guest requests increased by 9,967 (232.5%). All six hinted runs read exactly 1,486,123,008 bytes. Rolling’s two wall times ranged from 4.47 to 7.73 seconds. The iterator experiments do not address the high request count of ordinary Gets.
* **Fresh full hash.** All four median times fell within 2% of master. Lead still required 5.18 times as many requests as Precise. A fresh sequential hash alone misses the regression after a random-access validation phase.

## Short walks and early termination

Across [300 controlled walks](results/fragment/runs.csv) all five builds started with identical verified page maps in each case. On 24 partially cached files, returning one entry per file required 131.25 MB with Precise versus 1.25 MB with Lead or Grow. At 65,536 entries per file, Grow read 62.07 MB more than Lead. Complete walks consumed identical bytes. A separate [100 seek probes](results/seeks/runs.csv) found that hinting every block required to position the iterator cut 192 single-entry seeks from 586.75 MB to 1.52 MB. Continuing for 128 entries drove that back to 541.96 MB.

These are synthetic access patterns on genuine table bytes. The [detailed results](docs/tables.md) explain why short seeks and scans diverge. One warm setup in an initial pilot lost a page before timing. The full pilot was excluded and retained. The accepted series restarted from run one. Every accepted trial passed the exact page check.

## Why fewer hints did not fix the full scan

The [four counter-only replays](docs/evidence.md) all recorded 382,500 successful snapshot Gets, 385,331 point hints, 1.592 GB of logical table reads and zero iterator hints during the 144-block validation. Each subsequent hash requested the same 11.080 GB of logical table reads. These instrumented records are separate from all native timing tables.

Lead issued 21,794 iterator hints during the hash. Grow issued 3,969, an 81.8% reduction. Of their recorded window ends, 14,319 and 2,504 respectively divided runs of pages that were missing before the scan. That accounts closely for the difference in completed requests between the two counter runs. The same model overpredicted Rolling by 10,018 requests. It is a useful explanation for this pair, with limited predictive power when the first kernel fault occurs before the iterator starts making requests.

The [scope check](results/scope.csv) found pre-validation iterator hints in the **block index**. The non-filling iterator flag alone does not identify a UTXO scan. Adding this much policy to a shared LevelDB path would need a stronger benefit.

## Verification and decision

* **Correctness.** All 20 native block replays and four instrumented controls matched every ordered block tip, count, amount and full UTXO commitment on independent stock restart. The 16 same-node hashes and eight additional fresh-node hashes matched. All eight point RPC batches of 16,384 queries matched the reference digests. The [965,036](../results/result-36.json) and [965,288](../results/result-288.json) endpoints have 165,732,866 and 165,542,149 UTXOs respectively.
* **Regression tests.** Rolling, Lead and Grow each passed 853 Bitcoin Core unit cases, 18 functional variants and five LevelDB suites. The suites cover snapshot creation and loading, IBD behaviour on regtest, invalidation and reorganisations, reindexing, UTXO errors, recovery and fault injection. Twenty focused iterator runs exercised range limits, seeks, dropped advice, direction changes, concurrent readers, checksum failures and I/O failures. The [test logs](results/tests) and [test auditor](src/test_records.py) record the details.
* **Interrupted writes.** On the Grow build, [40 fresh regtest rounds](results/tests/sgrow-crash.log) generated 2,500 transactions per round. The harness recorded 14, 8 and 2 restarts across the three nodes, plus 29 crashes during restart. All final UTXO hashes matched.
* **Integrity.** The 360-entry and 362-entry source manifests each matched before and after testing. The [build checker](src/builds.py) applied each patch to a temporary Git index and verified the expected source tree. A separate [restore](results/build/restored.log) recovered all four modified revisions from the small bundle and master alone. No system-wide tuning, disk format, durability or consensus change was made.

**Upstream assessment.** The existing Precise proposal is the smallest reference and captures the pressure benefit. The ordinary validation CPU and request overhead remain serious objections to broad adoption. The additional iterator code has a low case for upstream inclusion on this evidence. Neither the 5% CPU and memory goals across workloads nor the 2% live scan goal was established. Physical read savings, 20% faster IBD and performance on independent storage remain unmeasured. Regtest coverage does not measure mainnet IBD or complete background validation.

**Next useful experiment.** Record distributions of keys consumed per seek for actual short-range callers and compare the same fixed binaries on an independently populated machine with a narrower default read-ahead window. Separate genuine point Gets from iterator positioning. If short-range calls are material, test an explicit hint at that caller and stop at the end of its range. Keep the ordinary scan and compaction path unchanged. For point CPU, compare the [earlier Ordered scheduling result](../pages/README.md) against Precise on that machine before adding another prefetch policy. No combined development, remote push or publication was performed.

## Detailed evidence

[Raw run table](results/runs.csv) · [Medians, ranges and MAD](results/medians.csv) · [Individual paired changes](results/paired.csv) · [Differences between medians](results/comparisons.csv) · [Test logs](results/tests) · [Previous table-opening study](../pages/README.md) · [Initial independent replication](../README.md)
