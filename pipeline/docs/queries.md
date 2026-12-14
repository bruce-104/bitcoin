# Sparse prevouts and sequential scans

## 16,384 cold RPC lookups

The order was master, small tail, precise, large tail and Window 12 + delay, then exactly reversed. Each run comprised the same 128 batches of 128 real outpoints with the same input and response digests. Values in the last four columns are independent two-run medians. GB is decimal. The actual [run ledger](../results/runs.csv) includes batch statistics, faults, peak RSS, reads and writes.

| Build | First s | Reversed s | Median s | CPU s | Process GB | Guest reads |
|---|---:|---:|---:|---:|---:|---:|
| Master | 7.493 | 8.184 | 7.839 | 2.645 | 11.270 | 4,474 |
| Precise | 4.583 | 3.926 | 4.254 | 2.075 | 1.486 | 14,438 |
| Small tail | 4.234 | 3.889 | 4.061 | 1.910 | 0.551 | 15,064 |
| Large tail | 5.517 | 4.937 | 5.227 | 2.120 | 2.335 | 13,786.5 |
| Window 12 + delay | 4.514 | 3.825 | 4.170 | 1.795 | 1.486 | 14,657.5 |

A single smaller hint on a point-opened table saved 935.6 MB (62.96%) over precise. It also saved 0.193 seconds (4.54%) and 72.3 MiB of peak RSS (7.85%) while issuing 626 additional guest reads (4.34%). The individual elapsed wins were 0.349 and 0.037 seconds. The large hint lowered requests by 4.51% at the cost of 57.1% more bytes and 22.9% more elapsed time. One early read of the wrong size can dominate the cost of sparse accesses.

The nested window activates in the block prevout loop. These RPCs bypass that loop. Combined and precise reported identical process bytes, so their timing differences cannot be credited to in-worker lookahead. Master had far fewer requests while reading nearly the whole database. A small request count alone is an unsafe optimisation target on this VM.

## Cold full scans

Each run opened the same closed 165,734,792-coin snapshot. The timer covers a complete gettxoutsetinfo with hash_serialized_3. Data-block iterator reads retain the ordinary kernel policy. Initial point lookups at startup can still affect how much data is resident just before the scan. The pre-timer fraction ranged from 0.0116% to 0.1107%. The ledger includes the difference between read bytes and initially absent table-page bytes.

| Execution order | Wall s | CPU s | Process GB | Guest reads |
|---|---:|---:|---:|---:|
| First · Master | 81.695 | 79.34 | 11.361 | 4,620 |
| First · Precise | 81.860 | 79.73 | 11.370 | 4,183 |
| First · Window 12 + delay | 82.212 | 80.01 | 11.371 | 4,383 |
| Screen · Small tail | 80.231 | 78.11 | 11.372 | 4,181 |
| Screen · Large tail | 82.619 | 80.45 | 11.367 | 4,135 |
| Reversed · Window 12 + delay | 83.620 | 81.47 | 11.370 | 4,113 |
| Reversed · Precise | 83.055 | 80.21 | 11.370 | 4,177 |
| Reversed · Master | 84.927 | 82.66 | 11.361 | 4,185 |

The matched median for Window 12 + delay was 82.916 seconds, 0.395 seconds faster than master (−0.47%) and 0.459 seconds slower than precise (+0.56%). Its individual differences versus master were +0.63% and −1.54%. The precise policy itself differed from master by +0.20% and −2.20%. The two tail variants received only one full scan each. No result here establishes a less-than-2% upper bound on regressions. In particular, these scans include hashing and deserialization. An I/O-only sequential read could expose a different effect.

All eight scans matched the starting tip, amount, transaction and output counts, bogosize and full commitment. The read-only benchmark includes no writes to the original input tables.
