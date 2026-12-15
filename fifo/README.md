# Bitcoin Core LevelDB read-ahead · Ordered prevout reads

**Use precise prefetch as the simple reference. Keep the 12-input ordered batch for further research. Drop the 48-input claim and the fixed widening rule from the preferred design.** Ordered batches reduced CPU and elapsed time relative to immediate point prefetch. Only widening materially reduced the guest request count, and it used more bytes and memory. The two interventions solve different parts of the problem.

[Explore individual runs and pressure checkpoints offline](report.html) · [Read all paired differences and ranges](docs/ledger.md) · [Reproduce the tests](docs/reproduce.md) · [Inspect the source](patches)

## What was built

This fifth study builds on [the earlier scheduling study](../pipeline/README.md). The baseline is [master 9cbb313207efe4cb5a72134e82daa72c2477633a](https://github.com/bitcoin/bitcoin/commit/9cbb313207efe4cb5a72134e82daa72c2477633a), checked against the upstream HEAD. **Precise** imports the [LevelDB subtree PR 70](https://github.com/bitcoin-core/leveldb-subtree/pull/70) tree at `f1fa37152556c29802428942ad4c3ab240009844`. It hints the pages for the target block of a mapped point read after index and filter checks. Sequential iteration retains the kernel's ordinary policy.

**Ordered 12** lets a prevout worker claim up to twelve inputs. The first pass locates candidate blocks and issues their hints. The second reads them in order with the regular checksums and decoder. This replaces the earlier nested scheduling experiment with bounded, non-recursive work. The group publishes its results once all its lookups have completed. The [design](docs/design.md) details what is pinned and how false positives, missing keys and failures are handled. The delayed version also widens the 512th eligible hint on each mapping. Five [new local builds](results/builds.csv) cover these changes and controls.

## Cold validation of 288 real mainnet blocks

The paired comparison validates 1,216,665 transactions from heights 965,001 through 965,288. The two groups ran in opposite orders from identical closed starts with the default database cache and eight prevout workers. Each number is a median. CPU seconds include all threads. GB is decimal. I/O is process-attributed read volume and whole-guest virtual disk requests on one Linux VM. **Physical device counters were unavailable.**

| Measure | Master | Precise | Ordered 12 | Ordered + delay | Ordered 12 vs precise |
|---|---:|---:|---:|---:|---:|
| Elapsed s | 61.118 | 64.867 | 59.453 | 62.827 | −5.414 (−8.35%) |
| Total CPU s | 146.805 | 166.29 | 151.46 | 160.19 | −14.83 (−8.92%) |
| Kernel CPU s | 4.65 | 15.80 | 11.825 | 12.26 | −3.975 (−25.16%) |
| Process reads GB | 11.3612 | 5.0240 | 5.0240 | 5.5808 | Within 0.001 GB |
| Guest requests | 5,089 | 489,544 | 489,563.5 | 466,697 | +19.5 (+0.004%) |
| Peak RSS MiB | 11,466.7 | 5,668.7 | 5,680.2 | 6,148.4 | +11.6 (+0.20%) |
| Prevout voluntary switches | 8,813.5 | 494,300.5 | 110,502.5 | 106,155 | −383,798 (−77.64%) |

Compared with master, Ordered 12 read **6.337 GB less (55.78%)**, finished 1.665 s sooner (2.72%) and used 4.655 more CPU seconds (3.17%). Guest requests increased about **96-fold**. The two CPU changes were +0.86% and +5.68%. Across all cold eight-worker runs, including unmatched screening observations, the CPU difference from master grew to +9.77% and elapsed time rose 1.18%. The 5% CPU target remains unproven. This is a local validation experiment. It does not establish a full IBD speedup.

In a separate reversed comparison with the **previous nested build**, holding the delayed policy constant, the new ordered build saved 7.12 CPU seconds (4.38%) and 3.176 elapsed seconds (4.96%). Request count changed by only −0.056%. With just two workers, Ordered 12 saved 24.65 seconds against Precise but finished 2.88 seconds behind master. With warm tables it finished within 0.09 seconds of master. [Scheduling controls, run selection and warm results](docs/controls.md) explain the limits.

## When the read savings survive

* **Pressure.** On the 36-block, 64 MiB database-cache comparison with 8 GiB of external pressure, master took 71.33 s and read 215.53 GB. Ordered 12 took 8.79 s and read 2.024 GB. Guest requests fell 90.34%. Much of the benefit already existed with precise hints. Peak process RSS rose 95.71% while final anonymous RSS rose only 0.20%. The pressure result fails the peak-memory target. [Pressure controls](docs/pressure.md)
* **Widening.** At the cold medians it saved 4.67% of requests relative to Ordered 12 but used 11.08% more bytes and 5.76% more CPU. A separate long pressure experiment found **more** requests at 96 blocks, then fewer by the 108-block sample. The cost depends on the horizon. [Checkpoints](results/checkpoints.csv) · [Model and measured gaps](docs/transition.md)
* **Scan after validation.** Ordered 12 left about 308,554 uncached stretches in the original tables. A subsequent full hash issued about 309,382 additional guest requests. The combined workload read 11.372 GB versus 11.362 GB on master, eliminating the meaningful byte advantage. It issued 798,945 guest requests versus 5,219. The median scan itself took only 0.26% longer. [Same-process measurements](docs/transition.md)
* **Independent reads.** Cold prevout queries took 4.00 s with Ordered 12 versus 8.72 s on master. The median batch was slower despite the improvement in total time. These scalar RPCs do not exercise the grouped scheduler. [Standalone scans and sparse queries](docs/queries.md)

## Independent scan target

In separate cold full scans of the original 165,734,792 UTXOs, the median was **81.687 s on master and 82.283 s on Ordered 12 (+0.73%)**. Both orders stayed within the 2% research target. Each used a fresh node at 64 MiB dbcache. The live-scan medians above answer a different question, since those nodes had just processed blocks and also flushed the updated coin cache.

## Decision and verification

All **55 mainnet runs** passed the data audit. All 39 replays reopened with matching commitments. All eight standalone scans and all eight query passes matched the reference. The additional eight live scans also matched the full UTXO hash. The 360-file input manifest was unchanged. See the [run ledger](results/runs.csv), [matched results](results/matched.csv), [median and variability tables](results/medians.csv), [thread counters](results/roles.csv) and [measured build IDs](results/builds.csv).

The [preferred experimental patch](patches/fifo12-master.patch) is `research/fifo12`. The [compiler cleanup](patches/tidy.patch) applies to its database decoder and was tested on the delayed child, `research/fifo12tidy`. The [build manifest](results/builds.csv) distinguishes their digests. The ordered patch adds 351 production lines and removes 57 versus master, compared with 34 additions and one removal for Precise. It spans Core's coin views and database wrapper plus the bundled LevelDB public API and internals. The compiler warning, additional table pins, group publication delay and cross-platform test gaps count against direct upstream submission. **Do not propose this implementation upstream on these results.**

[Regression coverage](docs/tests.md) includes 852 unit cases, 18 functional variants and five LevelDB suites on each of three builds. It includes failed hints, status and checksum errors, snapshots, concurrent writes, cancellation, sanitizer probes and five deliberately malformed multi-input regtest cases. The warning-clean delayed build also passed [40 fresh rounds of crash recovery](results/tests/fifo12tidy-crash.log). The [method](docs/method.md) identifies the independently rebuilt fixture, measurement boundaries, logical I/O limitations and verification protocol. No consensus rule, on-disk format, write path, durability policy or system-wide setting was changed. No other optimisation was incorporated and nothing was pushed or published.

The next discriminating test is a second chainstate on physical SSD and seek-limited storage with ordinary device read-ahead, including a full scan after partial validation. Retest early termination around the measured request crossover. Compare the simple precise policy first. More work on bulk lookups is worthwhile only if the CPU savings generalise and the high request count is acceptable.
