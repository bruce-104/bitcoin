# Independent cold scans and prevout queries

These runs use untouched clones at height 965,000 with `-dbcache=64`. All eight full scans and eight query passes start cold. Each arm ran once in each of two opposite orders. The first group ran Master, Precise, Ordered 12 and Ordered + delay. The other group ran in reverse. See [all observations](ledger.md), [per-run counters](../results/runs.csv) and [matched changes](../results/matched.csv).

## Full UTXO hashes

| Measure | Master | Precise | Ordered 12 | Ordered + delay |
|---|---:|---:|---:|---:|
| First order s | 81.933 | 81.769 | 81.952 | 82.658 |
| Reverse order s | 81.440 | 82.131 | 82.615 | 82.129 |
| Median elapsed s | 81.687 | 81.950 | 82.283 | 82.394 |
| Median CPU s | 79.675 | 79.585 | 80.090 | 79.955 |
| Median process reads GB | 11.3612 | 11.3696 | 11.3696 | 11.3696 |
| Median guest requests | 4,957 | 4,950 | 5,002.5 | 4,764.5 |
| Median peak RSS MiB | 11,233.1 | 11,232.5 | 11,230.4 | 11,233.3 |

Ordered 12 changed elapsed time by +0.02% and +1.44%, or +0.597 s (+0.73%) at the medians. The delayed candidate changed the median by +0.707 s (+0.87%). No single standalone candidate scan exceeded a 2% regression against the master scan in its own group. This is encouraging on this VM. Two observations per build cannot establish a worst-case guarantee. The [same-node scans](transition.md) found a very different request pattern after block validation.

All eight responses matched the reference tip, 165,734,792 UTXOs, amounts, counts and full hash `4a8d794337118c0c615b574f817c7306c687584a537184b8d233df42bf477ec2`. The roughly 8.38 MB extra measured reads for the three point builds are comparable with the difference in residency after startup. The raw rows include nonresident source bytes at timer start.

## Sparse point queries

The [harness](../../src/readonly.py) sends 16,384 genuine mainnet prevouts through 128 local `gettxout` RPC batches. All answer digests matched `4ffce40be7e03cb4512dbc9057d979699476f9d168fd0fde94e4c3a0028d00fe`. The last two rows below are medians of each pass's within-pass statistic. The p95 is the 122nd of 128 sorted batch durations. Amortised microseconds per query include RPC effects and do not estimate single-request latency.

| Measure | Master | Precise | Ordered 12 | Ordered + delay |
|---|---:|---:|---:|---:|
| Median elapsed s | 8.719 | 4.196 | 3.998 | 4.352 |
| Median CPU s | 2.605 | 2.095 | 1.910 | 2.150 |
| Median process reads GB | 11.2699 | 1.4861 | 1.4861 | 1.4861 |
| Median guest requests | 4,970.5 | 14,615 | 14,905 | 14,837 |
| Amortised µs per query | 532.2 | 256.1 | 244.0 | 265.6 |
| Within-pass median batch ms | 16.22 | 21.73 | 20.94 | 22.95 |
| Within-pass p95 batch ms | 296.64 | 82.01 | 68.91 | 74.56 |

Ordered 12 cut the end-to-end time by 4.722 s (54.15%) versus master. It read 86.81% fewer bytes while roughly tripling guest requests. The median batch took longer on every point build. The upper tail improved enough that the total was still smaller. These probes run through ordinary scalar point reads. They provide no evidence that the grouped queue itself speeds up RPC requests. All three prefetch builds read exactly the same 1,486,123,008 bytes per pass.
