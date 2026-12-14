# Sustained mainnet comparisons

Each row compares two independent 288-block replays from the same closed fixture. Order is chronological within the pair. Positive savings mean lower values with the candidate. Guest residency refers to the original table files at the start of the measured interval. A few KiB of reads can round to zero. Full integer counters and exact times are in runs.csv. These rows are single pairs. The first 36 blocks are included in the total.

| Cache MiB | State | Run order | Stock s | Test s | Saved s | Time saved | Process GB, stock → test | Read saved | CPU saved | RSS saved |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 64 | cold | stock → prefetch | 60.89 | 67.85 | -6.96 | -11.4% | 11.361 → 5.063 | +55.4% | -20.8% | +50.4% |
| 64 | cold | stock → prefetch | 63.68 | 64.02 | -0.33 | -0.5% | 11.361 → 5.063 | +55.4% | -9.0% | +49.6% |
| 64 | cold | stock → random | 63.68 | 77.75 | -14.07 | -22.1% | 11.361 → 4.404 | +61.2% | -27.2% | +55.6% |
| 64 | warm | prefetch → stock | 56.41 | 54.45 | +1.96 | +3.5% | 0.001 → 0.000 | low I/O | +0.3% | +0.3% |
| 256 | cold | prefetch → stock | 58.80 | 61.87 | -3.07 | -5.2% | 11.649 → 5.024 | +56.9% | -11.7% | +49.8% |
| 256 | warm | prefetch → stock | 57.01 | 62.37 | -5.36 | -9.4% | 0.000 → 0.000 | low I/O | -10.1% | -0.2% |
| 512 | cold | stock → prefetch | 68.89 | 72.95 | -4.06 | -5.9% | 11.467 → 5.024 | +56.2% | -12.4% | +50.7% |
| 512 | warm | stock → prefetch | 58.40 | 60.30 | -1.90 | -3.2% | 0.000 → 0.000 | low I/O | -7.2% | +0.0% |
| 1024 | cold | prefetch → stock | 61.10 | 61.28 | -0.18 | -0.3% | 11.361 → 5.024 | +55.8% | -7.1% | +50.5% |
| 1024 | warm | prefetch → stock | 54.99 | 57.38 | -2.39 | -4.3% | 0.000 → 0.000 | low I/O | -4.5% | +0.0% |
| default | cold | stock → prefetch | 55.67 | 64.69 | -9.02 | -16.2% | 11.361 → 5.027 | +55.8% | -21.5% | +50.7% |
| default | warm | prefetch → stock | 59.37 | 57.75 | +1.62 | +2.7% | 0.000 → 0.000 | low I/O | +4.2% | +0.0% |
| 2048 | cold | stock → prefetch | 60.13 | 65.22 | -5.09 | -8.5% | 11.361 → 5.024 | +55.8% | -18.9% | +50.5% |
| 2048 | warm | stock → prefetch | 55.70 | 60.70 | -5.01 | -9.0% | 0.000 → 0.000 | low I/O | -11.8% | +0.1% |

## Earlier versus later blocks

| Group | Cache | State | Test | First 36 s, stock → test | Remaining 252 s, stock → test | Timed compactions, stock → test | Timed batch flushes, stock → test |
|---|---:|---|---|---:|---:|---:|---:|
| grid64cold | 64 | cold | prefetch | 10.35 → 8.91 | 50.53 → 58.93 | 3 → 3 | 4 → 4 |
| sustained | 64 | cold | prefetch | 11.60 → 9.10 | 52.08 → 54.92 | 3 → 3 | 4 → 4 |
| sustained | 64 | cold | random | 11.60 → 13.18 | 52.08 → 64.57 | 3 → 3 | 4 → 4 |
| grid64warm | 64 | warm | prefetch | 6.44 → 6.23 | 49.97 → 48.22 | 3 → 3 | 4 → 4 |
| grid256cold | 256 | cold | prefetch | 9.90 → 8.99 | 48.90 → 52.88 | 0 → 0 | 0 → 0 |
| grid256warm | 256 | warm | prefetch | 6.88 → 7.38 | 50.13 → 54.99 | 0 → 0 | 0 → 0 |
| grid512cold | 512 | cold | prefetch | 12.15 → 9.95 | 56.74 → 63.00 | 0 → 0 | 0 → 0 |
| grid512warm | 512 | warm | prefetch | 7.31 → 9.40 | 51.08 → 50.90 | 0 → 0 | 0 → 0 |
| grid1024cold | 1024 | cold | prefetch | 10.56 → 8.75 | 50.54 → 52.53 | 0 → 0 | 0 → 0 |
| grid1024warm | 1024 | warm | prefetch | 7.95 → 7.29 | 47.05 → 50.10 | 0 → 0 | 0 → 0 |
| griddefaultcold | default | cold | prefetch | 9.79 → 9.50 | 45.88 → 55.19 | 0 → 0 | 0 → 0 |
| griddefaultwarm | default | warm | prefetch | 7.84 → 7.96 | 51.53 → 49.78 | 0 → 0 | 0 → 0 |
| grid2048cold | 2048 | cold | prefetch | 11.01 → 10.00 | 49.13 → 55.22 | 0 → 0 | 0 → 0 |
| grid2048warm | 2048 | warm | prefetch | 8.38 → 7.79 | 47.32 → 52.91 | 0 → 0 | 0 → 0 |
