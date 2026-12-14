# All mainnet measurements

Each run starts from the same closed 965,000 snapshot. Rows within each section follow execution order. Group names and build labels match the [methods](../docs/method.md) and raw directories. GB is decimal. Guest requests are device-wide. RSS includes mapped data. Elapsed and CPU deltas below use variant minus reference. Negative values indicate a reduction. A dash indicates an unavailable metric or a zero denominator.

## Block validation

Normal, reversal, warm and repeatwarm use the default cache for 288 blocks. Limited and repeatlimit use 64 MiB and 8 GiB of added pressure over 36 blocks. Observe, backtrace and pressureobs are diagnostic controls with per-block counters.

| Group | Build | Wall s | CPU s | User s | Kernel s | Read GB | Guest requests | Peak MiB | Anon MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | latest | 57.438 | 141.74 | 138.60 | 3.14 | 11.36125 | 4,944 | 11,458 | 771 |
| normal | point | 63.649 | 166.06 | 150.18 | 15.88 | 5.02402 | 489,860 | 5,673 | 773 |
| normal | guard | 63.728 | 158.66 | 154.46 | 4.20 | 11.36126 | 6,215 | 11,466 | 778 |
| limited | guard | 17.646 | 39.58 | 24.46 | 15.12 | 47.32781 | 172,174 | 2,210 | 575 |
| limited | point | 9.240 | 23.71 | 20.56 | 3.15 | 2.02389 | 81,286 | 2,091 | 571 |
| limited | latest | 66.606 | 125.19 | 30.49 | 94.70 | 216.59673 | 833,341 | 1,070 | 572 |
| warm | point | 57.819 | 140.94 | 135.34 | 5.60 | 0.00005 | 90 | 11,444 | 755 |
| warm | guard | 61.604 | 152.81 | 147.47 | 5.34 | 0.00020 | 39 | 11,454 | 763 |
| warm | latest | 59.861 | 146.86 | 141.95 | 4.91 | 0.00009 | 21 | 11,455 | 768 |
| reversal | guard | 57.094 | 142.36 | 139.04 | 3.32 | 11.36125 | 5,138 | 11,450 | 762 |
| reversal | resident | 66.053 | 166.10 | 151.78 | 14.32 | 11.36801 | 655,737 | 8,496 | 761 |
| reversal | point | 60.854 | 157.71 | 142.40 | 15.31 | 5.02399 | 489,822 | 5,650 | 748 |
| reversal | latest | 58.787 | 140.61 | 135.66 | 4.95 | 11.36126 | 5,069 | 11,451 | 761 |
| observe | guardcount | 58.936 | 144.08 | 139.84 | 4.24 | 11.36123 | 5,055 | 11,462 | 773 |
| observe | hint | 62.356 | 160.12 | 144.32 | 15.80 | 5.02422 | 489,890 | 5,665 | 765 |
| observe | skip | 58.948 | 139.65 | 134.37 | 5.28 | 11.36126 | 4,865 | 11,448 | 758 |
| pressureobs | hint | 8.525 | 21.34 | 18.50 | 2.84 | 2.02388 | 80,728 | 2,092 | 574 |
| pressureobs | guardcount | 15.939 | 32.82 | 22.06 | 10.76 | 40.15320 | 140,620 | 2,662 | 577 |
| pressureobs | residentcount | 9.445 | 24.37 | 21.05 | 3.32 | 2.02389 | 80,746 | 2,092 | 571 |
| backtrace | residentcount | 64.975 | 165.42 | 150.83 | 14.59 | 11.36846 | 653,783 | 8,482 | 764 |
| backtrace | hint | 63.887 | 165.74 | 150.34 | 15.40 | 5.02450 | 489,697 | 5,685 | 784 |
| repeatlimit | latest | 60.991 | 116.27 | 31.07 | 85.20 | 212.49973 | 832,507 | 1,080 | 571 |
| repeatlimit | resident | 9.823 | 26.25 | 22.57 | 3.68 | 2.02390 | 82,091 | 2,077 | 557 |
| repeatlimit | point | 9.766 | 25.70 | 22.31 | 3.39 | 2.02390 | 81,911 | 2,095 | 572 |
| repeatwarm | resident | 57.469 | 144.84 | 141.23 | 3.61 | 0.00007 | 16 | 11,454 | 760 |
| repeatwarm | latest | 56.275 | 138.79 | 134.79 | 4.00 | 0.00023 | 23 | 11,452 | 761 |
| repeatwarm | point | 60.745 | 149.75 | 145.11 | 4.64 | 0.00007 | 33 | 11,456 | 761 |

| Group | Comparison | Δ wall s | Δ % | Δ CPU s | Δ % | Δ read GB | Δ % | Δ MiB | Δ % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| backtrace | hint → residentcount | 1.089 | 1.70 | -0.32 | -0.19 | 6.34396 | 126.26 | 2,797.6 | 49.21 |
| limited | latest → point | -57.366 | -86.13 | -101.48 | -81.06 | -214.57284 | -99.07 | 1,021.5 | 95.50 |
| limited | latest → guard | -48.960 | -73.51 | -85.61 | -68.38 | -169.26892 | -78.15 | 1,140.8 | 106.66 |
| limited | point → guard | 8.406 | 90.97 | 15.87 | 66.93 | 45.30392 | 2,238.46 | 119.3 | 5.71 |
| normal | latest → point | 6.211 | 10.81 | 24.32 | 17.16 | -6.33723 | -55.78 | -5,784.5 | -50.48 |
| normal | latest → guard | 6.291 | 10.95 | 16.92 | 11.94 | 0.00000 | 0.00 | 8.3 | 0.07 |
| normal | point → guard | 0.079 | 0.12 | -7.40 | -4.46 | 6.33724 | 126.14 | 5,792.8 | 102.11 |
| observe | skip → hint | 3.409 | 5.78 | 20.47 | 14.66 | -6.33704 | -55.78 | -5,782.5 | -50.51 |
| observe | hint → guardcount | -3.420 | -5.48 | -16.04 | -10.02 | 6.33701 | 126.13 | 5,796.6 | 102.32 |
| pressureobs | hint → residentcount | 0.920 | 10.79 | 3.03 | 14.20 | 0.00000 | 0.00 | -0.9 | -0.04 |
| pressureobs | hint → guardcount | 7.413 | 86.96 | 11.48 | 53.80 | 38.12932 | 1,883.97 | 569.1 | 27.20 |
| repeatlimit | latest → point | -51.225 | -83.99 | -90.57 | -77.90 | -210.47582 | -99.05 | 1,015.1 | 94.00 |
| repeatlimit | latest → resident | -51.169 | -83.90 | -90.02 | -77.42 | -210.47583 | -99.05 | 997.1 | 92.33 |
| repeatlimit | point → resident | 0.056 | 0.58 | 0.55 | 2.14 | -0.00000 | -0.00 | -18.1 | -0.86 |
| repeatwarm | latest → point | 4.470 | 7.94 | 10.96 | 7.90 | -0.00015 | -67.27 | 3.9 | 0.03 |
| repeatwarm | latest → resident | 1.194 | 2.12 | 6.05 | 4.36 | -0.00016 | -70.91 | 2.2 | 0.02 |
| repeatwarm | point → resident | -3.275 | -5.39 | -4.91 | -3.28 | -0.00001 | -11.11 | -1.7 | -0.01 |
| reversal | latest → point | 2.067 | 3.52 | 17.10 | 12.16 | -6.33727 | -55.78 | -5,801.0 | -50.66 |
| reversal | latest → guard | -1.693 | -2.88 | 1.75 | 1.24 | -0.00001 | -0.00 | -1.4 | -0.01 |
| reversal | point → guard | -3.760 | -6.18 | -15.35 | -9.73 | 6.33726 | 126.14 | 5,799.6 | 102.64 |
| reversal | latest → resident | 7.265 | 12.36 | 25.49 | 18.13 | 0.00675 | 0.06 | -2,955.2 | -25.81 |
| reversal | point → resident | 5.198 | 8.54 | 8.39 | 5.32 | 6.34402 | 126.27 | 2,845.8 | 50.36 |
| reversal | guard → resident | 8.959 | 15.69 | 23.74 | 16.68 | 0.00676 | 0.06 | -2,953.8 | -25.80 |
| warm | latest → point | -2.042 | -3.41 | -5.92 | -4.03 | -0.00004 | -43.48 | -11.7 | -0.10 |
| warm | latest → guard | 1.743 | 2.91 | 5.95 | 4.05 | 0.00011 | 113.04 | -1.7 | -0.01 |
| warm | point → guard | 3.786 | 6.55 | 11.87 | 8.42 | 0.00015 | 276.92 | 10.0 | 0.09 |

## Full scans with hash

Repeat is the earlier source pair. Isolate and swap use the same binary. Fresh and backscan are native. Links changes the link order.

| Group | Build | Wall s | CPU s | User s | Kernel s | Read GB | Guest requests | Peak MiB | Anon MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| repeat | prefetch | 79.724 | 77.87 | 76.59 | 1.28 | 11.36959 | 3,993 | 11,234 | 256 |
| repeat | stock | 76.746 | 74.27 | 73.22 | 1.05 | 11.36121 | 3,909 | 11,230 | 256 |
| isolate | skip | 76.549 | 74.57 | 73.63 | 0.94 | 11.36121 | 3,882 | 11,232 | 256 |
| isolate | hint | 75.519 | 73.46 | 72.41 | 1.05 | 11.36959 | 3,869 | 11,234 | 256 |
| fresh | latest | 84.722 | 82.31 | 81.02 | 1.29 | 11.36120 | 4,431 | 11,231 | 256 |
| fresh | guard | 84.660 | 82.32 | 81.09 | 1.23 | 11.36081 | 4,557 | 11,178 | 256 |
| fresh | point | 86.732 | 83.11 | 81.79 | 1.32 | 11.36959 | 4,427 | 11,234 | 256 |
| links | layoutpoint | 81.662 | 79.35 | 78.08 | 1.27 | 11.36959 | 4,156 | 11,234 | 256 |
| links | layoutguard | 84.732 | 82.30 | 81.15 | 1.15 | 11.36121 | 4,099 | 11,235 | 256 |
| links | layoutlatest | 82.894 | 80.81 | 79.62 | 1.19 | 11.36121 | 3,991 | 11,235 | 256 |
| swap | hint | 83.093 | 80.95 | 79.89 | 1.06 | 11.36959 | 3,996 | 11,234 | 256 |
| swap | skip | 81.948 | 79.61 | 78.45 | 1.16 | 11.36121 | 3,895 | 11,232 | 256 |
| backscan | resident | 81.730 | 79.57 | 78.51 | 1.06 | 11.36959 | 3,976 | 11,233 | 256 |
| backscan | point | 82.210 | 79.96 | 78.74 | 1.22 | 11.36959 | 3,879 | 11,234 | 256 |
| backscan | latest | 82.015 | 79.78 | 78.80 | 0.98 | 11.36121 | 4,247 | 11,234 | 256 |

| Group | Comparison | Δ wall s | Δ % | Δ CPU s | Δ % | Δ read GB | Δ % | Δ MiB | Δ % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| backscan | latest → point | 0.195 | 0.24 | 0.18 | 0.23 | 0.00838 | 0.07 | 0.1 | 0.00 |
| backscan | latest → resident | -0.285 | -0.35 | -0.21 | -0.26 | 0.00838 | 0.07 | -0.8 | -0.01 |
| backscan | point → resident | -0.480 | -0.58 | -0.39 | -0.49 | 0.00000 | 0.00 | -0.9 | -0.01 |
| fresh | latest → point | 2.010 | 2.37 | 0.80 | 0.97 | 0.00839 | 0.07 | 3.2 | 0.03 |
| fresh | latest → guard | -0.062 | -0.07 | 0.01 | 0.01 | -0.00039 | -0.00 | -53.0 | -0.47 |
| fresh | point → guard | -2.072 | -2.39 | -0.79 | -0.95 | -0.00877 | -0.08 | -56.2 | -0.50 |
| isolate | skip → hint | -1.030 | -1.35 | -1.11 | -1.49 | 0.00838 | 0.07 | 2.2 | 0.02 |
| links | layoutlatest → layoutpoint | -1.232 | -1.49 | -1.46 | -1.81 | 0.00838 | 0.07 | -0.3 | -0.00 |
| links | layoutlatest → layoutguard | 1.839 | 2.22 | 1.49 | 1.84 | 0.00000 | 0.00 | 0.7 | 0.01 |
| repeat | stock → prefetch | 2.978 | 3.88 | 3.60 | 4.85 | 0.00838 | 0.07 | 3.4 | 0.03 |
| swap | skip → hint | 1.145 | 1.40 | 1.34 | 1.68 | 0.00838 | 0.07 | 2.2 | 0.02 |

## Full scans without hash

These runs compute UTXO statistics without an index. They do not produce a hash.

| Group | Build | Wall s | CPU s | User s | Kernel s | Read GB | Guest requests | Peak MiB | Anon MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| stats | point | 69.973 | 67.16 | 65.87 | 1.29 | 11.36959 | 4,261 | 11,233 | 256 |
| stats | guard | 69.035 | 66.74 | 65.70 | 1.04 | 11.36209 | 4,255 | 11,164 | 256 |
| stats | resident | 70.261 | 68.13 | 66.89 | 1.24 | 11.36959 | 3,955 | 11,233 | 256 |
| stats | latest | 69.750 | 67.59 | 66.47 | 1.12 | 11.36121 | 3,919 | 11,233 | 256 |

| Group | Comparison | Δ wall s | Δ % | Δ CPU s | Δ % | Δ read GB | Δ % | Δ MiB | Δ % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| stats | latest → point | 0.223 | 0.32 | -0.43 | -0.64 | 0.00838 | 0.07 | -0.3 | -0.00 |
| stats | latest → guard | -0.715 | -1.02 | -0.85 | -1.26 | 0.00088 | 0.01 | -69.3 | -0.62 |
| stats | point → guard | -0.938 | -1.34 | -0.42 | -0.63 | -0.00750 | -0.07 | -69.0 | -0.61 |
| stats | latest → resident | 0.511 | 0.73 | 0.54 | 0.80 | 0.00838 | 0.07 | 0.2 | 0.00 |
| stats | point → resident | 0.288 | 0.41 | 0.97 | 1.44 | 0.00000 | 0.00 | 0.5 | 0.00 |
| stats | guard → resident | 1.226 | 1.78 | 1.39 | 2.08 | 0.00750 | 0.07 | 69.5 | 0.62 |

## Batched RPC lookups

All 16,384 previous outputs are checked in every run. Cold and warm refer to table residency before launch.

| Group | Build | Wall s | CPU s | User s | Kernel s | Read GB | Guest requests | Peak MiB | Anon MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| costs cold | hint | 4.419 | 2.22 | 1.64 | 0.58 | 1.48612 | 14,040 | 920 | 268 |
| costs cold | skip | 6.519 | 2.36 | 1.37 | 0.99 | 11.26986 | 4,680 | 1,645 | 269 |
| costs warm | skip | 0.841 | 0.56 | 0.44 | 0.12 | 0.00000 | 0 | 1,643 | 268 |
| costs warm | hint | 1.418 | 1.10 | 0.90 | 0.20 | 0.00000 | 0 | 1,644 | 269 |
| real cold | latest | 7.865 | 2.80 | 1.96 | 0.84 | 11.26986 | 4,361 | 1,646 | 268 |
| real cold | point | 4.401 | 2.16 | 1.63 | 0.53 | 1.48612 | 14,234 | 921 | 269 |
| real cold | resident | 4.396 | 2.18 | 1.62 | 0.56 | 1.48612 | 14,579 | 921 | 269 |
| real cold | guard | 8.505 | 2.84 | 1.82 | 1.02 | 11.26986 | 4,587 | 1,646 | 268 |
| real cold | guardcount | 5.670 | 2.34 | 1.62 | 0.72 | 11.26986 | 4,522 | 1,643 | 269 |
| real cold | residentcount | 4.002 | 1.97 | 1.46 | 0.51 | 1.48612 | 14,254 | 921 | 269 |
| real warm | residentcount | 1.553 | 1.41 | 1.21 | 0.20 | 0.00000 | 0 | 1,666 | 269 |
| real warm | guardcount | 1.049 | 0.86 | 0.74 | 0.12 | 0.00000 | 0 | 1,661 | 269 |
| real warm | guard | 1.004 | 0.89 | 0.71 | 0.18 | 0.00000 | 0 | 1,666 | 269 |
| real warm | resident | 0.842 | 0.72 | 0.56 | 0.16 | 0.00000 | 0 | 1,666 | 268 |
| real warm | point | 0.822 | 0.72 | 0.56 | 0.16 | 0.00000 | 0 | 1,666 | 268 |
| real warm | latest | 0.941 | 0.83 | 0.68 | 0.15 | 0.00000 | 0 | 1,660 | 268 |
| costs2 warm | hint | 0.651 | 0.56 | 0.37 | 0.19 | 0.00000 | 0 | 1,666 | 269 |
| costs2 warm | skip | 0.802 | 0.57 | 0.40 | 0.17 | 0.00000 | 0 | 1,666 | 269 |

| Group | Comparison | Δ wall s | Δ % | Δ CPU s | Δ % | Δ read GB | Δ % | Δ MiB | Δ % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| costs cold | skip → hint | -2.100 | -32.21 | -0.14 | -5.93 | -9.78373 | -86.81 | -725.4 | -44.09 |
| costs warm | skip → hint | 0.576 | 68.48 | 0.54 | 96.43 | 0.00000 | — | 0.6 | 0.04 |
| costs2 warm | skip → hint | -0.152 | -18.91 | -0.01 | -1.75 | 0.00000 | — | 0.5 | 0.03 |
| real cold | latest → point | -3.465 | -44.05 | -0.64 | -22.86 | -9.78373 | -86.81 | -725.3 | -44.06 |
| real cold | latest → guard | 0.640 | 8.14 | 0.04 | 1.43 | 0.00000 | 0.00 | -0.4 | -0.03 |
| real cold | point → guard | 4.105 | 93.27 | 0.68 | 31.48 | 9.78373 | 658.34 | 724.8 | 78.72 |
| real cold | latest → resident | -3.469 | -44.11 | -0.62 | -22.14 | -9.78373 | -86.81 | -725.3 | -44.06 |
| real cold | point → resident | -0.005 | -0.10 | 0.02 | 0.93 | 0.00000 | 0.00 | -0.0 | -0.00 |
| real cold | guard → resident | -4.109 | -48.31 | -0.66 | -23.24 | -9.78373 | -86.81 | -724.9 | -44.05 |
| real warm | latest → point | -0.119 | -12.60 | -0.11 | -13.25 | 0.00000 | — | 5.2 | 0.31 |
| real warm | latest → guard | 0.063 | 6.66 | 0.06 | 7.23 | 0.00000 | — | 5.7 | 0.34 |
| real warm | point → guard | 0.181 | 22.03 | 0.17 | 23.61 | 0.00000 | — | 0.5 | 0.03 |
| real warm | latest → resident | -0.099 | -10.47 | -0.11 | -13.25 | 0.00000 | — | 5.5 | 0.33 |
| real warm | point → resident | 0.020 | 2.43 | 0.00 | 0.00 | 0.00000 | — | 0.3 | 0.02 |
| real warm | guard → resident | -0.161 | -16.06 | -0.17 | -19.10 | 0.00000 | — | -0.2 | -0.01 |

## Repeated measurements

Each cell shows the median paired percent change and the range in parentheses. The last row groups the three comparisons on the original base. The native results on the newer master and the single-binary controls are kept separate.

| Groups | Comparison | Pairs | Wall % | CPU % | Process read % | RSS % |
|---|---|---:|---:|---:|---:|---:|
| backscan fresh | latest → point | 2 | 1.31 (0.24 to 2.37) | 0.60 (0.23 to 0.97) | 0.07 (0.07 to 0.07) | 0.01 (0.00 to 0.03) |
| costs costs2 | skip → hint | 2 | 24.79 (-18.91 to 68.48) | 47.34 (-1.75 to 96.43) | — | 0.04 (0.03 to 0.04) |
| isolate swap | skip → hint | 2 | 0.03 (-1.35 to 1.40) | 0.10 (-1.49 to 1.68) | 0.07 (0.07 to 0.07) | 0.02 (0.02 to 0.02) |
| limited repeatlimit | latest → point | 2 | -85.06 (-86.13 to -83.99) | -79.48 (-81.06 to -77.90) | -99.06 (-99.07 to -99.05) | 94.75 (94.00 to 95.50) |
| normal reversal | latest → point | 2 | 7.16 (3.52 to 10.81) | 14.66 (12.16 to 17.16) | -55.78 (-55.78 to -55.78) | -50.57 (-50.66 to -50.48) |
| normal reversal | latest → guard | 2 | 4.04 (-2.88 to 10.95) | 6.59 (1.24 to 11.94) | -0.00 (-0.00 to 0.00) | 0.03 (-0.01 to 0.07) |
| normal reversal | point → guard | 2 | -3.03 (-6.18 to 0.12) | -7.09 (-9.73 to -4.46) | 126.14 (126.14 to 126.14) | 102.37 (102.11 to 102.64) |
| repeatwarm warm | latest → point | 2 | 2.27 (-3.41 to 7.94) | 1.93 (-4.03 to 7.90) | -55.38 (-67.27 to -43.48) | -0.03 (-0.10 to 0.03) |
| repeat reverse single | stock → prefetch | 3 | 3.41 (3.25 to 3.88) | 3.20 (3.01 to 4.85) | 0.07 (0.07 to 0.07) | 0.01 (0.00 to 0.03) |

## Requests and probes in diagnostic builds

Sampled time covers submission latency only. Absent means a nonresident sample. For guardcount the probe checks an earlier offset and for residentcount it checks the current first page. Proposed and issued lengths count overlapping ranges.

| Group | Build | Before timer | Proposed | Issued | Bytes | Probes | Absent | Timed samples | Mean µs |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| isolate | skip | 11 | 1 | 0 | 297 | — | — | 0 | — |
| isolate | hint | 11 | 1 | 1 | 297 | — | — | 0 | — |
| costs cold | hint | 11 | 16,397 | 16,397 | 101,563,997 | — | — | 256 | 16.428 |
| costs cold | skip | 11 | 16,397 | 0 | 101,563,997 | — | — | 0 | — |
| costs warm | skip | 11 | 16,397 | 0 | 101,563,997 | — | — | 0 | — |
| costs warm | hint | 11 | 16,397 | 16,397 | 101,563,997 | — | — | 256 | 1.659 |
| observe | guardcount | 0 | 2,048 | 2,048 | 12,765,645 | 44,767 | 1 | 32 | 1.876 |
| observe | hint | 11 | 721,525 | 721,525 | 4,456,304,053 | — | — | 11,273 | 7.817 |
| observe | skip | 11 | 721,525 | 0 | 4,456,304,053 | — | — | 0 | — |
| pressureobs | hint | 11 | 110,815 | 110,815 | 686,089,940 | — | — | 1,731 | 7.859 |
| pressureobs | guardcount | 0 | 90,703 | 90,703 | 561,621,272 | 6,599 | 237 | 1,418 | 7.049 |
| pressureobs | residentcount | 11 | 110,815 | 110,815 | 686,089,940 | 1,734 | 1,244 | 1,731 | 8.225 |
| real cold | guardcount | 0 | 0 | 0 | 0 | 719 | 0 | 0 | — |
| real cold | residentcount | 11 | 16,397 | 16,397 | 101,563,997 | 265 | 214 | 256 | 23.095 |
| real warm | residentcount | 11 | 7,168 | 7,168 | 44,439,823 | 266 | 0 | 112 | 1.441 |
| real warm | guardcount | 0 | 0 | 0 | 0 | 720 | 0 | 0 | — |
| costs2 warm | hint | 11 | 16,397 | 16,397 | 101,563,997 | — | — | 256 | 1.230 |
| costs2 warm | skip | 11 | 16,397 | 0 | 101,563,997 | — | — | 0 | — |
| swap | hint | 11 | 1 | 1 | 297 | — | — | 0 | — |
| swap | skip | 11 | 1 | 0 | 297 | — | — | 0 | — |
| backtrace | residentcount | 11 | 598,976 | 598,976 | 3,700,896,057 | 11,278 | 5,649 | 9,359 | 14.398 |
| backtrace | hint | 11 | 721,525 | 721,525 | 4,456,304,053 | — | — | 11,273 | 9.278 |

## Startup and sequential reads

Cold conditioning runs before launch. The last column subtracts the bytes in initially nonresident table pages at RPC start from process reads during that RPC. It checks whether startup residency is enough to account for apparent read differences. It does not assign individual disk sectors.

| Group | Build | Resident pages at start | Read B | Major faults | Minor faults | Residual B |
|---|---|---:|---:|---:|---:|---:|
| repeat | prefetch | 1,027 | 11,369,586,688 | 658 | 157,922 | -4,096 |
| repeat | stock | 3,073 | 11,361,206,272 | 657 | 157,961 | -4,096 |
| isolate | skip | 3,073 | 11,361,206,272 | 657 | 157,955 | -4,096 |
| isolate | hint | 1,027 | 11,369,586,688 | 658 | 157,944 | -4,096 |
| fresh | latest | 3,075 | 11,361,198,080 | 657 | 157,946 | -4,096 |
| fresh | guard | 3,169 | 11,360,813,056 | 657 | 157,973 | -4,096 |
| fresh | point | 1,027 | 11,369,586,688 | 658 | 157,946 | -4,096 |
| links | layoutpoint | 1,027 | 11,369,590,784 | 659 | 157,954 | 0 |
| links | layoutguard | 3,073 | 11,361,206,272 | 657 | 157,907 | -4,096 |
| links | layoutlatest | 3,073 | 11,361,206,272 | 657 | 157,942 | -4,096 |
| stats | point | 1,027 | 11,369,586,688 | 658 | 157,909 | -4,096 |
| stats | guard | 3,073 | 11,362,086,912 | 660 | 157,953 | 876,544 |
| stats | resident | 1,027 | 11,369,586,688 | 658 | 157,940 | -4,096 |
| stats | latest | 3,073 | 11,361,206,272 | 657 | 157,938 | -4,096 |
| swap | hint | 1,027 | 11,369,590,784 | 659 | 157,958 | 0 |
| swap | skip | 3,073 | 11,361,206,272 | 657 | 157,932 | -4,096 |
| backscan | resident | 1,027 | 11,369,586,688 | 658 | 157,932 | -4,096 |
| backscan | point | 1,027 | 11,369,586,688 | 658 | 157,933 | -4,096 |
| backscan | latest | 3,073 | 11,361,206,272 | 657 | 157,934 | -4,096 |

## Startup, shutdown, compaction and guest I/O

Each row covers a full validation replay. The guest read and write columns cover only the timer. Through-stop counts include startup and shutdown. Database growth is measured after stopping. The [ledger](runs.csv) includes through-stop I/O, execution hashes, tips, per-process writes and file refault counts.

| Group | Build | Start s | Stop s | Restart s | Guest read GB | Guest write GB | Process write GB | Compactions timed / all | Flushes timed / all | DB Δ MB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | latest | 6.58 | 2.97 | 14.85 | 11.362 | 0.463 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| normal | point | 6.48 | 3.39 | 18.08 | 5.024 | 0.572 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| normal | guard | 6.61 | 4.14 | 14.85 | 11.361 | 0.493 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| limited | guard | 7.91 | 1.02 | 7.84 | 47.328 | 0.062 | 0.065 | 0 / 1 | 0 / 5 | 22.43 |
| limited | point | 7.52 | 0.88 | 7.84 | 2.024 | 0.000 | 0.065 | 0 / 1 | 0 / 5 | 22.43 |
| limited | latest | 7.74 | 1.12 | 7.84 | 216.601 | 0.091 | 0.066 | 0 / 1 | 0 / 5 | 22.43 |
| warm | point | 5.89 | 3.55 | 9.34 | 0.000 | 0.463 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| warm | guard | 6.25 | 3.48 | 8.27 | 0.000 | 0.465 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| warm | latest | 6.15 | 3.34 | 8.22 | 0.000 | 0.464 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| reversal | guard | 6.49 | 3.08 | 12.23 | 11.361 | 0.463 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| reversal | resident | 7.04 | 3.43 | 12.82 | 11.368 | 0.464 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| reversal | point | 6.34 | 2.77 | 12.17 | 5.024 | 0.493 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| reversal | latest | 6.70 | 2.88 | 8.67 | 11.361 | 0.491 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| observe | guardcount | 7.56 | 3.03 | 9.80 | 11.367 | 0.465 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| observe | hint | 7.53 | 3.38 | 8.75 | 5.024 | 0.465 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| observe | skip | 6.58 | 2.82 | 10.06 | 11.361 | 0.493 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| pressureobs | hint | 8.23 | 0.57 | 8.13 | 2.024 | 0.000 | 0.065 | 0 / 1 | 0 / 5 | 22.43 |
| pressureobs | guardcount | 6.79 | 0.87 | 8.14 | 40.153 | 0.078 | 0.065 | 0 / 1 | 0 / 5 | 22.43 |
| pressureobs | residentcount | 7.05 | 0.92 | 8.13 | 2.024 | 0.000 | 0.065 | 0 / 1 | 0 / 5 | 22.43 |
| backtrace | residentcount | 6.41 | 2.47 | 9.19 | 11.369 | 0.463 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| backtrace | hint | 6.66 | 3.43 | 9.23 | 5.025 | 0.464 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| repeatlimit | latest | 7.42 | 1.23 | 10.49 | 212.503 | 0.068 | 0.066 | 0 / 1 | 0 / 5 | 22.43 |
| repeatlimit | resident | 8.44 | 0.67 | 10.50 | 2.024 | 0.000 | 0.065 | 0 / 1 | 0 / 5 | 22.43 |
| repeatlimit | point | 7.87 | 1.07 | 10.49 | 2.025 | 0.000 | 0.065 | 0 / 1 | 0 / 5 | 22.43 |
| repeatwarm | resident | 7.06 | 2.73 | 7.72 | 0.000 | 0.464 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| repeatwarm | latest | 6.09 | 2.62 | 8.10 | 0.000 | 0.463 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |
| repeatwarm | point | 6.48 | 2.77 | 7.60 | 0.000 | 0.492 | 0.538 | 0 / 1 | 0 / 5 | 91.30 |

