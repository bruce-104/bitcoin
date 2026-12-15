# Where the validation time changed

The times below come from successive local block-submission replies. A range sum excludes work before the first call and after the final reply. The node and its caches stay live between blocks. Blocks are correlated observations. The two schedules remain the units of replication.

The [block ledger](../results/blocks.csv) contains the same heights side by side. The [period ledger](../results/periods.csv) also reports groups by hint count in the [earlier captured trace](../../pointcost/docs/trace.md). Those counts describe point demand in a different execution of the same chain. They do not establish this trial’s page hits, cache decisions or requests. All demand groups exclude the first block. This is a descriptive breakdown selected after seeing order variability.

## Initial order

| Build | Block 1 s | 2–36 s | 37–144 s | 145–288 s | Median ms | p95 ms | Faster than Precise, 2–288 | Change vs Precise, 2–288 s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 3.379 | 6.530 | 20.440 | 26.147 | 183.4 | 240.4 | 262 | -13.709 |
| Precise | 0.794 | 9.154 | 27.705 | 29.968 | 220.6 | 373.3 | — | — |
| Copy | 0.678 | 7.929 | 23.620 | 29.296 | 208.0 | 299.6 | 195 | -5.981 |
| Keep | 0.605 | 8.052 | 23.174 | 28.217 | 198.4 | 285.9 | 217 | -7.383 |

## Reverse order

| Build | Block 1 s | 2–36 s | 37–144 s | 145–288 s | Median ms | p95 ms | Faster than Precise, 2–288 | Change vs Precise, 2–288 s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 2.578 | 7.655 | 21.933 | 27.179 | 193.5 | 263.4 | 166 | -2.214 |
| Precise | 0.814 | 7.814 | 24.231 | 26.935 | 197.7 | 296.6 | — | — |
| Copy | 0.861 | 8.893 | 25.225 | 29.132 | 213.8 | 314.4 | 82 | +4.270 |
| Keep | 0.813 | 9.119 | 28.773 | 30.316 | 218.9 | 430.4 | 55 | +9.228 |

## Change from Precise by earlier point demand

| Hints per block | Blocks | Copy first s | Copy reverse s | Keep first s | Keep reverse s |
|---|---:|---:|---:|---:|---:|
| Below 1,000 | 48 | -0.134 | +0.534 | -0.346 | +0.648 |
| 1,000 to 3,999 | 196 | -3.196 | +2.164 | -3.958 | +5.818 |
| At least 4,000 | 43 | -2.651 | +1.572 | -3.080 | +2.762 |

A negative change is shorter elapsed time for the candidate. The per-block p95 uses the nearest rank. These are elapsed RPC intervals, with no per-block CPU claim.
