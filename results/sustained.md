# Sustained mainnet comparisons

Each row compares two independent 288-block replays from the same closed fixture. Order is chronological within the pair. Positive savings mean lower values with the candidate. Guest residency refers to the original table files at the start of the measured interval. A few KiB of reads can round to zero. Full integer counters and exact times are in runs.csv. These rows are single pairs. The first 36 blocks are included in the total.

| Cache MiB | State | Control → candidate, in run order | Stock s | Test s | Saved s | Time saved | Process GB, stock → test | Read saved | CPU saved | RSS saved |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 64 | cold | stock → prefetch | 63.68 | 64.02 | -0.33 | -0.5% | 11.361 → 5.063 | +55.4% | -9.0% | +49.6% |
| 64 | cold | stock → random | 63.68 | 77.75 | -14.07 | -22.1% | 11.361 → 4.404 | +61.2% | -27.2% | +55.6% |

## Earlier versus later blocks

| Group | Cache | State | Test | First 36 s, stock → test | Remaining 252 s, stock → test | Timed compactions, stock → test | Timed batch flushes, stock → test |
|---|---:|---|---|---:|---:|---:|---:|
| sustained | 64 | cold | prefetch | 11.60 → 9.10 | 52.08 → 54.92 | 3 → 3 | 4 → 4 |
| sustained | 64 | cold | random | 11.60 → 13.18 | 52.08 → 64.57 | 3 → 3 | 4 → 4 |
