# How much locality is available?

## Recorded data

One diagnostic point build ran blocks 965,001–965,288 on the cold mainnet fixture with the default cache. It added a numbered trace record and a mincore probe just before each mapped point hint. The counter buffer was shared only with the benchmark harness. All advice and mincore calls reported success and there was no overflow. The native results in the main report exclude this process. Its elapsed time was 62.74 s, CPU time was 162.65 s, process reads were 5.024 GB and guest reads were 489,725 requests.

The [compressed trace](../results/replays/capture-288-default-cold-01-pointtrace/trace.bin.gz) consists of four little-endian uint32 values per request. In order they are snapshot file number, byte offset, block length including its five-byte trailer and a pre-hint residency mask starting with the lowest intersecting page. The [289 boundaries](../results/replays/capture-288-default-cold-01-pointtrace/boundaries.json) are cumulative counters. Subtract the first count of 11 to index the timed trace. Simultaneous readers can be observed out of order within a block. Block boundaries correspond to RPC responses. There were no hints in heights 965,038 and 965,128, both coinbase-only blocks. See [per-block data](../results/trace-blocks.csv) and the [probe source](../src/trace.inc).

| Counter | Value |
|---|---:|
| Timed point hints | 721,525 |
| Block and trailer bytes before page alignment | 2,982,501,845 |
| Hint length sum after rounding starts down | 4,456,304,053 |
| Intersecting page references | 1,449,240 |
| Hints intersecting exactly two pages | 714,314 |
| Hints with all pages resident | 227,970 |
| Unique file and offset pairs | 548,714 |
| Unique 4 KiB pages | 983,498 |
| Nonresident on their first recorded touch | 889,889 |
| Resident on their first recorded touch | 93,609 |

Only 31.6% of hints were fully resident. The 714,314 two-page hints comprised 99.0% of all hints. Almost all first-touch hits were near the end of a table, where a mapped footer, index and filter were read. Most of the remaining offsets were broadly distributed throughout each file. Of 331 accessed files, one 451-byte file appeared at launch. File 1726 accounted for 512 requests of 297 bytes. The [distribution](../results/distribution.log) includes calls with 0 to 4 missing pages. A later nonresident observation of a page already seen can reflect concurrent requests before completion. Treating it as proof of eviction would be unsafe.

The 2.983 GB of requested blocks include overlap. The 4.456 GB of hint lengths include alignment prefixes. Neither is actual demand miss volume. Counting unique pages first seen absent gives about 3.645 GB. The remainder of 5.024 GB is consistent with metadata and surrounding page fills. The trace does not observe every page read by the kernel. It cannot uniquely assign every extra byte.

## Simulation

The [first model](../src/model.cc) counts a missing run whenever a hint touches a contiguous stretch of currently uncovered pages. It starts each file with the last 1,025 pages or the whole file if smaller. This approximates the guest's unusually wide fault read-ahead around the footer. It retains every fetched page and omits metadata requests from the run count while including the initial pages in byte volume. Splitting, merging, concurrent submission, scheduling and eviction are absent. The same recorded trace was used for parameter choice and evaluation. Repeating the same 288 blocks tests timing variability, not out-of-sample generalisation.

| Policy | Model GB | Model missing runs | Observed GB | Guest requests |
|---|---:|---:|---:|---:|
| Exact point, diagnostic | 5.028 | 488,656 | 5.024 | 489,725 |
| Align to pairs | 6.291 | 434,232 | 6.287 | 435,157 |
| First 2 MiB | 5.410 | 459,379 | 5.411 | 459,920 |
| First 3 MiB | 5.590 | 445,437 | 5.596 | 445,503 |
| After 512, first test | 5.583 | 465,808 | 5.584 | 466,522 |

The model for `once` starts its fixed page count at a page boundary and uses a common 1/8 ceiling for the exploratory sweep. Native variants start their length at the requested byte, with the 2 MiB variant using 1/16. They can touch one extra page. The delayed simulation allows this partial page. Trace order can change which offset triggers a wider hint. All estimates refer only to this fixture and guest. The full [model grid](../results/model.csv) also tests prefix, periodic, minimum-width and conditional alignment rules. A three-page minimum predicted 6.279 GB and just a small request improvement. `narrow.patch` was screened out without a native benchmark.

The median table received 2,178 point hints through 288 blocks. The first 36 blocks contained 110,815 calls across 331 files, about 335 per file on average. A 512th-call threshold was selected to test a busy table while mostly leaving this shorter interval alone. It is a workload-dependent tuning choice. Neither the counter nor the fixed width measures actual memory pressure.

## Coalescing with advance knowledge

[The second model](../src/locality.cc) has perfect knowledge of which pages will be requested within each group. It subtracts pages already considered covered, sorts by file and page, then merges adjacent holes and optionally reads short intervening gaps. It never bridges a resident page. A 64-page gap permits up to 256 KiB of extra pages between consecutive demanded runs. The combined run can be longer. [The full grid](../results/locality.csv) includes deliberately impractical cases.

| Blocks available at once | Maximum gap in pages | Model GB | Missing runs | Change from immediate point |
|---:|---:|---:|---:|---:|
| 1 | 0 | 5.028 | 487,291 | −0.28% |
| 1 | 64 | 5.467 | 450,540 | −7.80% |
| 16 | 8 | 5.409 | 425,274 | −12.97% |
| 72 | 4 | 5.567 | 344,468 | −29.51% |
| 288 | 0 | 5.028 | 308,434 | −36.88% |

Only 1,365 missing runs disappear from perfect adjacent merging inside a single block. Greater savings require either extra bytes or longer horizons. In particular the multi-block approach assumes actual future LevelDB offsets are known before validating intervening blocks. The live node knows neither those outcomes nor which lookups later hit its caches. A reorganisation, invalid block, table replacement or eviction can invalidate predictions. The model estimates locality. Measuring IBD acceleration would require a separate end-to-end experiment.

## Reading the recorded offsets on this VM

[The offset driver](../src/offsets.cc) separately opens the 331 original SSTables read-only, maps them and reads the scheduled ranges. [The harness](../src/offsets.py) checks the original fixture manifest, evicts only those table pages, verifies residency, samples the child process and guest, and runs each policy twice in opposite orders. It excludes the launch-only file, leaving 721,013 genuine point intervals. The timed work loads and samples the same 1,025-page suffixes as the model, then executes the chosen policy. It includes sorting, coverage tracking, hinting, memory touches and a checksum. The checksum consumes sampled bytes in original demand order. It is not an integrity check of every byte. The fixture rehash is separate.

* `exact` advises each requested range then consumes it immediately. `lead` issues up to 128 consecutive hints in the recorded order before consuming that group. Both respect block boundaries.
* `adjacent` and `local` sort within a block, with a maximum gap of 0 and 64 pages respectively. `window` uses 16 blocks and 8 pages. `future` uses 72 blocks and 4 pages. Sorted policies issue up to 128 merged hints, touch the first page of each run and consume the original ordered stream once the group has been scheduled. Those extra first-page touches and the different schedule can change CPU and page faults. These are whole-policy comparisons.
* A one-byte-per-page coverage map assumes a persistent cache throughout a pass. It is an experimental aid. A wrong coverage prediction still falls back to a normal mapped read. The offset driver lacks the node's multiple validation threads, index/filter work, coin decoding, signature checks, live cache churn, writes and consensus validation. Its results belong only to this single-threaded mechanism experiment.

The follow-up byte-for-byte scheduling control uses the same point offsets with up to 8, 16 and 128 hints before consumption. The ordered version at depth 128 sorts the exact hints by file and offset within each block, touches one requested byte per hint as each group completes, then consumes the samples in original order. It uses no coverage model or gap filling and does not eliminate hot hints. The extra first touches can affect timing. It still assumes that all handles in a block are available without first performing LevelDB's lookups. The depth controls were selected after the first offset replay. They have their own repeated 128-hint control and a separate executable compiled with ORDER_STUDY. The original driver before that conditional extension is preserved at lab commit e25fbe6.
