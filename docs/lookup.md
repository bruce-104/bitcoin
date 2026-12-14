# UTXO lookup latency and the additional metadata experiment

All tests used the same 965,000 mainnet database with a 64 MiB dbcache. The test-only mapping policy is labelled random. The native point-only patch is prefetch. The local variant adds four prefetch sites for table metadata. All 16,384 prevouts in the sample exist at the snapshot and were subsequently spent. The eight responses, each comprising 128 batches, had the same digest after sorting by request ID. Every coin references the expected tip. The probe counted 16,384 snapshot Gets in each random run.

| Start | Build | All s | Mean µs per request | Median ms per batch | p95 ms per batch | CPU s | Process GB |
|---|---|---:|---:|---:|---:|---:|---:|
| Cold | Stock | 6.869 | 419.3 | 16.22 | 267.36 | 2.62 | 11.270 |
| Cold | Point prefetch | 4.630 | 282.6 | 23.45 | 64.05 | 2.31 | 1.486 |
| Cold | Plus metadata | 4.459 | 272.1 | 25.01 | 86.05 | 2.20 | 0.451 |
| Cold | Random | 14.157 | 864.1 | 38.64 | 297.25 | 3.49 | 0.451 |
| Warm | Stock | 1.060 | 64.7 | 4.79 | 12.85 | 0.93 | 0 |
| Warm | Point prefetch | 0.845 | 51.6 | 3.99 | 8.83 | 0.71 | 0 |
| Warm | Plus metadata | 0.934 | 57.0 | 4.45 | 9.58 | 0.82 | 0 |
| Warm | Random | 0.838 | 51.1 | 4.24 | 14.89 | 0.56 | 0 |

The mean divides full elapsed time by 16,384. It includes loopback RPC and parsing. The batch p95 is the 122nd smallest of 128 durations. These are not individual native lookup percentiles. Cold point prefetch saved 2.239 s (32.6%) and 9.784 GB (86.8%) relative to stock. Its typical batch was slower while its most expensive batches were much cheaper. A single shuffled trace cannot predict a production workload's latency distribution. The warm runs all started with 100% table residency and read zero storage bytes. The sub-second differences have little weight in isolation.

## Does opening the table explain the residual traffic?

Keeping the point prefetch code fixed and adding 12 lines of metadata hints reduced the cold 36-block result from 2.024 GB to 1.046 GB, matching the random mapping control to rounding. The native point-only build recorded 336 major faults. The extended build recorded five. For the cold query trace the corresponding change was from 1.486 GB to 0.451 GB. The difference is consistent with substantial read-ahead at table open.

| Same reversed 36-block round | Wall s | Process GB | CPU s | Peak RSS MiB |
|---|---:|---:|---:|---:|
| Stock | 11.972 | 11.359 | 22.04 | 5,564.7 |
| Point prefetch | 9.001 | 2.024 | 22.97 | 2,094.8 |
| Plus metadata | 10.310 | 1.046 | 27.81 | 1,717.2 |

Compared to the smaller patch, the extension saved another 0.978 GB (48.3%) but cost 1.309 s (+14.5%) and 4.84 CPU s (+21.1%). Reducing prefetch can also remove useful pages. The extra code runs on table open, including for iterators. The extension was excluded from the main development branch. The isolated experiment and raw measurements are retained for reproducibility. Neither this 36-block comparison nor the single query trace is a reason to merge it.
