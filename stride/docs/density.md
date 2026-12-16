# Does waiting for a second batch matter?

These are exploratory comparisons of matching block heights from the same worker configuration. The [input model](model.md) estimates how often a 64-input group would need two batches. Low means less than 25% of the groups, middle means 25% to below 50% and high means at least 50%. The opening block and two blocks without queued inputs are separate. The thresholds were chosen after examining the claim distribution.

Connect measures elapsed time within Core. Positive differences mean Gather 64 was slower. The final column counts blocks with a shorter connection time. The [ledger](../results/density.csv) also gives submission time and the nested input check clock. These observations share a process and cache. They cannot isolate blocking time or measure per-block CPU.

| Workers | Order | Estimated two-batch share | Blocks | Group 32 s | Gather 64 s | Change s | Change % | Median Δ ms | Faster blocks |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | one | opening | 1 | 0.788 | 0.819 | +0.031 | +3.95% | +31.08 | 0 |
| 4 | one | low | 133 | 16.455 | 16.478 | +0.023 | +0.14% | +1.43 | 61 |
| 4 | one | middle | 92 | 12.285 | 14.190 | +1.905 | +15.51% | +8.20 | 35 |
| 4 | one | high | 60 | 9.941 | 11.448 | +1.507 | +15.16% | +0.53 | 29 |
| 4 | one | empty | 2 | 0.000 | 0.001 | +0.000 | +166.67% | +0.20 | 0 |
| 4 | two | opening | 1 | 0.536 | 0.473 | -0.063 | -11.73% | -62.87 | 1 |
| 4 | two | low | 133 | 17.422 | 16.017 | -1.405 | -8.06% | -10.30 | 98 |
| 4 | two | middle | 92 | 13.324 | 12.518 | -0.806 | -6.05% | -5.10 | 57 |
| 4 | two | high | 60 | 10.150 | 10.122 | -0.028 | -0.27% | -0.00 | 30 |
| 4 | two | empty | 2 | 0.000 | 0.000 | +0.000 | +37.50% | +0.05 | 0 |
| 2 | three | opening | 1 | 0.851 | 0.602 | -0.249 | -29.21% | -248.58 | 1 |
| 2 | three | low | 133 | 16.730 | 16.590 | -0.140 | -0.84% | +0.85 | 64 |
| 2 | three | middle | 92 | 12.538 | 12.376 | -0.162 | -1.29% | -0.67 | 49 |
| 2 | three | high | 60 | 9.874 | 9.626 | -0.248 | -2.52% | -4.92 | 33 |
| 2 | three | empty | 2 | 0.000 | 0.002 | +0.002 | +666.67% | +0.80 | 0 |
| 2 | four | opening | 1 | 0.605 | 0.625 | +0.020 | +3.31% | +20.04 | 0 |
| 2 | four | low | 133 | 16.126 | 16.142 | +0.016 | +0.10% | -1.09 | 72 |
| 2 | four | middle | 92 | 12.764 | 12.821 | +0.057 | +0.45% | +0.26 | 44 |
| 2 | four | high | 60 | 10.251 | 9.723 | -0.528 | -5.15% | +7.25 | 25 |
| 2 | four | empty | 2 | 0.000 | 0.000 | +0.000 | +4.55% | +0.01 | 0 |
