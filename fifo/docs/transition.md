# After a sequence of point reads

## A full scan can reclaim the byte savings

The initial validation comparison favored precise reads on byte volume. A follow-up hash of the same node has to visit the rest of the database. When the node retains almost all of the pages master read, there is little more for it to fetch. Limiting the earlier reads leaves gaps. On this VM the elapsed time of the scan alone obscured the size of that difference.

These are medians of the two reversed orders. Each run submitted 288 blocks from the same cold mainnet start, captured residency and then requested `gettxoutsetinfo hash_serialized_3` on the still-running node. Every hash at height 965,288 matched both the earlier reference and the separate stock-reader check. [All eight transitions](../results/transitions.csv) include the log offsets, work counts in the linked raw records, process and whole-guest I/O, faults and cgroup counters. The [per-run ledger](ledger.md) gives the two orders.

| Measure | Master | Precise | Ordered 12 | Ordered + delay |
|---|---:|---:|---:|---:|
| Source pages resident before scan | 99.999% | 44.21% | 44.21% | 49.10% |
| Missing contiguous spans | 30 | 308,553.5 | 308,553.5 | 281,448.5 |
| Scan read GB | 0.00053 | 6.346 | 6.348 | 5.795 |
| Scan guest requests | 130 | 309,370.5 | 309,381.5 | 282,350.5 |
| Scan wall s | 87.728 | 89.230 | 87.960 | 89.253 |
| Scan CPU s | 88.11 | 86.21 | 84.85 | 86.07 |
| Combined read GB | 11.3618 | 11.3698 | 11.3724 | 11.3761 |
| Combined guest requests | 5,219 | 798,914.5 | 798,945 | 749,047.5 |
| Combined wall s | 148.845 | 154.097 | 147.413 | 152.080 |
| Combined CPU s | 234.915 | 252.495 | 236.310 | 246.260 |

Ordered 12 changed scan time by −0.38% and +0.98% in the two orders relative to master. With delayed widening the changes were −3.32% and +7.28%. Ordered 12 changed combined wall time by −0.96% at the medians. The same comparison for delayed widening was +2.17%. The combined request ratio for Ordered 12 was about 153 to one. The time and request comparisons measure different things. A disk with more expensive random I/O could behave very differently.

The [page masks](../src/islands.py) show that about 184,000 gaps were at most four pages long under Ordered 12. A guest request is not identical to a gap, but the scan's request count tracked the count of gaps closely. A wide read-ahead request over a partly resident file can still leave many small uncached extents for the guest to fetch. Scheduling point reads in a different order did little to change this pattern.

## Database work

No validation timer included a completed coin batch flush or compaction. In each of the eight live scans the RPC flushed 1,249,493 cached coins and LevelDB emitted a 34,205,927-byte table. The additional full hash did not cause additional block validation. From launch through stop each of these clones logged six completed coin cache batches including empty calls. Plain replay clones logged five. Both paths produced the same 62,781,109 bytes of logged Level-0 flushes and one completed compaction, including startup activity.

The stopped database size is sensitive to write-ahead log retention. A plain replay grew by 91,298,502 bytes. Each replay followed by a live scan grew by 62,778,866 bytes. The second path logged `Delete type=0 #1730`, a log-file deletion, while the ordinary runs retained that log through shutdown. Both produced the same two large tables. The difference is outside the timed validation interval. Treating it as a reduction in UTXO writes would be misleading.

## Independent trace calculation

The [model](../src/holes.cc) uses all 721,525 events from the [earlier traced point run](../../pointcost/docs/trace.md) and the recorded file sizes. On each table it assumes the last 1,025 pages are already cached, clipped to the file. This approximates the VM's wide footer read-ahead. It counts the initial page volume but omits the initial requests. Each point interval fills the previously absent stretches it touches. Each such stretch counts once. Separately it maintains the number of contiguous unfilled stretches remaining for a hypothetical complete scan. It counts neither device merges, splits, real evictions, concurrent submission, compression effects nor timing. The extra one-page launch table is included in the model. The live residency capture covers the original tables only.

| After blocks | Exact GB | Wider GB | Exact point spans | Wider point spans | Exact remaining spans | Wider remaining spans |
|---|---:|---:|---:|---:|---:|---:|
| 36 | 2.028 | 2.034 | 80,039 | 80,052 | 74,321 | 74,274 |
| 72 | 2.584 | 3.353 | 151,064 | 157,809 | 131,754 | 120,228 |
| 144 | 3.793 | 4.457 | 312,721 | 305,319 | 235,187 | 214,592 |
| 288 | 5.028 | 5.583 | 488,656 | 465,808 | 308,550 | 281,453 |

The wider case uses the implemented one-time 512th eligible hint. On this trace two files widened in 36 blocks, and 329 had widened by 72. The wider hint can cross many already cached pages. Relative to immediate precise reads, the model first charges extra missing spans for this work and later credits the additional resident runs. It predicts 308,550 remaining spans for exact hints and 281,453 for delayed hints after 288 blocks. Observed medians differed by 3.5 and 4.5 spans, respectively. These are closely related inputs from the same fixture. The agreement validates this explanation on this workload, without establishing generality or physical-device behavior.

The [full grid](../results/holes.csv) contains 120 threshold and size combinations plus the reference at four horizons. The best request count at 288 blocks among those within 1% of precise bytes at 36 and 5% at 288 was 479,876 modeled point spans. This is only 1.80% below precise. The gate was 448 calls and the width was 1 MiB. The post-hoc budget illustrates a tradeoff. It provides no justification for hard-coding these values into Bitcoin Core.
