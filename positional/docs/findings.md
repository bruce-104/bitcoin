# Cost breakdown and trade-offs

All mainnet entries use the uninstrumented builds. Values are medians of two matched orders unless stated otherwise. A positive difference means an increase. Percentages compare unrounded medians. Process and whole-guest counters have different scopes. Guest requests count completed virtual device reads. GB and MB are decimal. The [full observation tables](native.md) and [pair ledger](../results/paired.csv) include individual outcomes.

## 288 blocks from 965,000

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 57.920 | 137.030 | 4.150 | 11.3612 | 4,563.5 | 11.3613 | 11,463.6 |
| Precise | 63.707 | 160.815 | 15.530 | 5.0242 | 489,382.5 | 5.0242 | 5,660.1 |
| Copy | 62.817 | 158.470 | 23.980 | 5.0240 | 489,414.5 | 5.0241 | 1,227.9 |
| Keep | 64.534 | 160.500 | 24.710 | 5.0244 | 489,425.5 | 5.0245 | 1,250.9 |

### Validation costs

| Reader | Reference | Metric | Reference median | Reader median | Difference | Change | Paired differences |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precise | Master | Wall s | 57.920 | 63.707 | +5.787 | +9.99% | +11.124, +0.449 |
| Precise | Master | CPU s | 137.030 | 160.815 | +23.785 | +17.36% | +35.040, +12.530 |
| Precise | Master | Kernel s | 4.150 | 15.530 | +11.380 | +274.22% | +13.360, +9.400 |
| Precise | Master | Process GB | 11.3612 | 5.0242 | -6.3370 | -55.78% | -6.3368, -6.3373 |
| Precise | Master | Guest requests | 4,563.5 | 489,382.5 | +484,819.0 | +10623.84% | +484,770.0, +484,868.0 |
| Precise | Master | Peak MiB | 11,463.6 | 5,660.1 | -5,803.5 | -50.63% | -5,803.0, -5,804.0 |
| Copy | Master | Wall s | 57.920 | 62.817 | +4.897 | +8.45% | +5.027, +4.766 |
| Copy | Master | CPU s | 137.030 | 158.470 | +21.440 | +15.65% | +22.270, +20.610 |
| Copy | Master | Kernel s | 4.150 | 23.980 | +19.830 | +477.83% | +19.880, +19.780 |
| Copy | Master | Process GB | 11.3612 | 5.0240 | -6.3373 | -55.78% | -6.3372, -6.3373 |
| Copy | Master | Guest requests | 4,563.5 | 489,414.5 | +484,851.0 | +10624.54% | +484,835.0, +484,867.0 |
| Copy | Master | Peak MiB | 11,463.6 | 1,227.9 | -10,235.8 | -89.29% | -10,231.8, -10,239.8 |
| Keep | Master | Wall s | 57.920 | 64.534 | +6.614 | +11.42% | +3.552, +9.676 |
| Keep | Master | CPU s | 137.030 | 160.500 | +23.470 | +17.13% | +19.380, +27.560 |
| Keep | Master | Kernel s | 4.150 | 24.710 | +20.560 | +495.42% | +19.300, +21.820 |
| Keep | Master | Process GB | 11.3612 | 5.0244 | -6.3369 | -55.78% | -6.3365, -6.3372 |
| Keep | Master | Guest requests | 4,563.5 | 489,425.5 | +484,862.0 | +10624.78% | +484,782.0, +484,942.0 |
| Keep | Master | Peak MiB | 11,463.6 | 1,250.9 | -10,212.7 | -89.09% | -10,207.6, -10,217.7 |
| Copy | Precise | Wall s | 63.707 | 62.817 | -0.890 | -1.40% | -6.097, +4.317 |
| Copy | Precise | CPU s | 160.815 | 158.470 | -2.345 | -1.46% | -12.770, +8.080 |
| Copy | Precise | Kernel s | 15.530 | 23.980 | +8.450 | +54.41% | +6.520, +10.380 |
| Copy | Precise | Process GB | 5.0242 | 5.0240 | -0.0002 | -0.00% | -0.0004, -0.0000 |
| Copy | Precise | Guest requests | 489,382.5 | 489,414.5 | +32.0 | +0.01% | +65.0, -1.0 |
| Copy | Precise | Peak MiB | 5,660.1 | 1,227.9 | -4,432.3 | -78.31% | -4,428.8, -4,435.7 |
| Keep | Precise | Wall s | 63.707 | 64.534 | +0.827 | +1.30% | -7.572, +9.227 |
| Keep | Precise | CPU s | 160.815 | 160.500 | -0.315 | -0.20% | -15.660, +15.030 |
| Keep | Precise | Kernel s | 15.530 | 24.710 | +9.180 | +59.11% | +5.940, +12.420 |
| Keep | Precise | Process GB | 5.0242 | 5.0244 | +0.0002 | +0.00% | +0.0003, +0.0000 |
| Keep | Precise | Guest requests | 489,382.5 | 489,425.5 | +43.0 | +0.01% | +12.0, +74.0 |
| Keep | Precise | Peak MiB | 5,660.1 | 1,250.9 | -4,409.2 | -77.90% | -4,404.7, -4,413.7 |
| Keep | Copy | Wall s | 62.817 | 64.534 | +1.717 | +2.73% | -1.475, +4.909 |
| Keep | Copy | CPU s | 158.470 | 160.500 | +2.030 | +1.28% | -2.890, +6.950 |
| Keep | Copy | Kernel s | 23.980 | 24.710 | +0.730 | +3.04% | -0.580, +2.040 |
| Keep | Copy | Process GB | 5.0240 | 5.0244 | +0.0004 | +0.01% | +0.0007, +0.0000 |
| Keep | Copy | Guest requests | 489,414.5 | 489,425.5 | +11.0 | +0.00% | -53.0, +75.0 |
| Keep | Copy | Peak MiB | 1,227.9 | 1,250.9 | +23.1 | +1.88% | +24.1, +22.0 |

## Where CPU time went during validation

| Build | User s | Kernel s | Prevout CPU s | Prevout kernel s | Script CPU s | Prevout voluntary switches | Read calls | Minor faults | Major faults |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 132.880 | 4.150 | 18.450 | 1.910 | 69.660 | 9,325.5 | 669.0 | 438,879.5 | 2,221.5 |
| Precise | 145.285 | 15.530 | 30.995 | 10.495 | 82.935 | 495,110.5 | 669.0 | 818,079.0 | 346.0 |
| Copy | 134.490 | 23.980 | 30.245 | 19.405 | 81.725 | 498,498.5 | 721,682.0 | 276,177.0 | 331.0 |
| Keep | 135.790 | 24.710 | 32.280 | 20.045 | 82.025 | 503,361.0 | 705,168.5 | 285,503.5 | 331.0 |

Prevout and script thread totals are sampled CPU counters, with user and kernel components included. Only part of a change in total node CPU can be attributed to the reader. Read calls include other system calls counted in Linux syscr. The two matched orders are too few to resolve small differences.

## Memory at the end of validation

| Build | Peak MiB | File RSS MiB | Anon RSS MiB | Source pages resident % | Source pages MiB | All FDs | Snapshot FDs | Missing spans |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 11,463.6 | 10,685.9 | 777.7 | 99.999 | 10,846.7 | 20.0 | 0.0 | 39.5 |
| Precise | 5,660.1 | 4,898.9 | 761.3 | 44.210 | 4,795.4 | 20.0 | 0.0 | 308,546.0 |
| Copy | 1,227.9 | 459.4 | 755.5 | 44.208 | 4,795.2 | 354.0 | 330.0 | 308,556.0 |
| Keep | 1,250.9 | 459.1 | 780.6 | 44.211 | 4,795.5 | 354.0 | 330.0 | 308,550.5 |

The process can have few file-backed pages in its resident set while the kernel still holds gigabytes of the same files. Peak RSS and final anonymous RSS are different quantities. Descriptor counts exclude transient opens between samples.

## Live full hash after the 288 blocks

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 77.026 | 77.365 | 0.520 | 0.0022 | 236.5 | 0.0023 | 11,846.7 |
| Precise | 84.558 | 80.245 | 2.195 | 6.3455 | 309,365.0 | 6.3456 | 11,828.2 |
| Copy | 83.654 | 80.695 | 2.250 | 6.3608 | 309,443.0 | 6.3612 | 11,820.3 |
| Keep | 84.653 | 81.135 | 2.290 | 6.3631 | 309,169.5 | 6.3631 | 11,844.4 |

## Paired validation plus scan

| Build | Wall s | CPU s | Process GB | Guest requests | Launch s | Stop s | Four clocks s | Guest GB through stop |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 134.947 | 214.395 | 11.3634 | 4,800.0 | 5.952 | 1.171 | 142.069 | 11.3894 |
| Precise | 148.265 | 241.060 | 11.3697 | 798,747.5 | 6.326 | 1.356 | 155.947 | 11.3755 |
| Copy | 146.471 | 239.165 | 11.3848 | 798,857.5 | 6.206 | 1.460 | 154.137 | 11.3896 |
| Keep | 149.187 | 241.635 | 11.3875 | 798,595.0 | 6.922 | 1.328 | 157.438 | 11.3932 |

Combined costs are summed inside each trial and then aggregated. Launch and shutdown are added only in the four-clock column. Independent stock restarts and harness gaps are outside those clocks.

## 36 blocks with pressure and a 64 MiB database cache

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 61.275 | 117.145 | 91.020 | 200.2950 | 767,960.0 | 200.2952 | 1,100.7 |
| Precise | 9.310 | 24.670 | 3.365 | 2.0249 | 80,905.0 | 2.0249 | 2,084.5 |
| Copy | 9.003 | 23.235 | 4.665 | 2.0239 | 80,804.0 | 2.0239 | 1,047.3 |
| Keep | 11.441 | 23.810 | 4.815 | 2.0239 | 81,143.5 | 2.0260 | 1,051.0 |

### Under pressure

| Reader | Reference | Metric | Reference median | Reader median | Difference | Change | Paired differences |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precise | Master | Wall s | 61.275 | 9.310 | -51.964 | -84.81% | -53.743, -50.186 |
| Precise | Master | CPU s | 117.145 | 24.670 | -92.475 | -78.94% | -89.940, -95.010 |
| Precise | Master | Kernel s | 91.020 | 3.365 | -87.655 | -96.30% | -84.070, -91.240 |
| Precise | Master | Process GB | 200.2950 | 2.0249 | -198.2701 | -98.99% | -197.5238, -199.0165 |
| Precise | Master | Guest requests | 767,960.0 | 80,905.0 | -687,055.0 | -89.46% | -677,041.0, -697,069.0 |
| Precise | Master | Peak MiB | 1,100.7 | 2,084.5 | +983.8 | +89.38% | +984.2, +983.5 |
| Copy | Master | Wall s | 61.275 | 9.003 | -52.272 | -85.31% | -53.318, -51.225 |
| Copy | Master | CPU s | 117.145 | 23.235 | -93.910 | -80.17% | -88.470, -99.350 |
| Copy | Master | Kernel s | 91.020 | 4.665 | -86.355 | -94.87% | -82.570, -90.140 |
| Copy | Master | Process GB | 200.2950 | 2.0239 | -198.2711 | -98.99% | -197.5257, -199.0164 |
| Copy | Master | Guest requests | 767,960.0 | 80,804.0 | -687,156.0 | -89.48% | -677,063.0, -697,249.0 |
| Copy | Master | Peak MiB | 1,100.7 | 1,047.3 | -53.4 | -4.85% | -61.5, -45.3 |
| Keep | Master | Wall s | 61.275 | 11.441 | -49.833 | -81.33% | -52.644, -47.022 |
| Keep | Master | CPU s | 117.145 | 23.810 | -93.335 | -79.67% | -86.770, -99.900 |
| Keep | Master | Kernel s | 91.020 | 4.815 | -86.205 | -94.71% | -82.250, -90.160 |
| Keep | Master | Process GB | 200.2950 | 2.0239 | -198.2711 | -98.99% | -197.5258, -199.0164 |
| Keep | Master | Guest requests | 767,960.0 | 81,143.5 | -686,816.5 | -89.43% | -676,944.0, -696,689.0 |
| Keep | Master | Peak MiB | 1,100.7 | 1,051.0 | -49.7 | -4.52% | -58.9, -40.5 |
| Copy | Precise | Wall s | 9.310 | 9.003 | -0.307 | -3.30% | +0.425, -1.040 |
| Copy | Precise | CPU s | 24.670 | 23.235 | -1.435 | -5.82% | +1.470, -4.340 |
| Copy | Precise | Kernel s | 3.365 | 4.665 | +1.300 | +38.63% | +1.500, +1.100 |
| Copy | Precise | Process GB | 2.0249 | 2.0239 | -0.0010 | -0.05% | -0.0020, +0.0000 |
| Copy | Precise | Guest requests | 80,905.0 | 80,804.0 | -101.0 | -0.12% | -22.0, -180.0 |
| Copy | Precise | Peak MiB | 2,084.5 | 1,047.3 | -1,037.2 | -49.76% | -1,045.7, -1,028.8 |
| Keep | Precise | Wall s | 9.310 | 11.441 | +2.131 | +22.89% | +1.099, +3.164 |
| Keep | Precise | CPU s | 24.670 | 23.810 | -0.860 | -3.49% | +3.170, -4.890 |
| Keep | Precise | Kernel s | 3.365 | 4.815 | +1.450 | +43.09% | +1.820, +1.080 |
| Keep | Precise | Process GB | 2.0249 | 2.0239 | -0.0010 | -0.05% | -0.0020, +0.0000 |
| Keep | Precise | Guest requests | 80,905.0 | 81,143.5 | +238.5 | +0.29% | +97.0, +380.0 |
| Keep | Precise | Peak MiB | 2,084.5 | 1,051.0 | -1,033.5 | -49.58% | -1,043.1, -1,023.9 |
| Keep | Copy | Wall s | 9.003 | 11.441 | +2.439 | +27.09% | +0.674, +4.204 |
| Keep | Copy | CPU s | 23.235 | 23.810 | +0.575 | +2.47% | +1.700, -0.550 |
| Keep | Copy | Kernel s | 4.665 | 4.815 | +0.150 | +3.22% | +0.320, -0.020 |
| Keep | Copy | Process GB | 2.0239 | 2.0239 | -0.0000 | -0.00% | -0.0000, -0.0000 |
| Keep | Copy | Guest requests | 80,804.0 | 81,143.5 | +339.5 | +0.42% | +119.0, +560.0 |
| Keep | Copy | Peak MiB | 1,047.3 | 1,051.0 | +3.7 | +0.35% | +2.6, +4.8 |

## Pressure and reclaim

| Build | Anon MiB | File MiB | Source pages resident % | File refaults | Pages scanned | Batch flushes | Compactions | Written MB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 579.6 | 414.0 | 67.142 | 46,126,766.5 | 62,136,132.5 | 5.0 | 1.0 | 65.65 |
| Precise | 564.1 | 1,506.1 | 17.832 | 249.0 | 0.0 | 5.0 | 1.0 | 65.10 |
| Copy | 572.8 | 459.5 | 17.831 | 26.5 | 0.0 | 5.0 | 1.0 | 65.11 |
| Keep | 576.9 | 459.8 | 17.832 | 553.5 | 0.0 | 5.0 | 1.0 | 65.09 |

## Including launch and shutdown under pressure

| Build | Startup s | Stop s | Clock sum s | Pre-validation MB | Process GB before stop | Guest GB through stop | Requests through stop |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 6.885 | 0.969 | 69.129 | 12.59 | 200.3076 | 200.3118 | 768,049.0 |
| Precise | 6.630 | 0.999 | 16.939 | 137.24 | 2.1621 | 2.1621 | 81,171.5 |
| Copy | 7.295 | 0.873 | 17.170 | 68.34 | 2.0922 | 2.0923 | 81,310.5 |
| Keep | 7.379 | 0.722 | 19.543 | 68.32 | 2.0922 | 2.0944 | 81,228.0 |

The pressure-limited processes can incur different amounts of I/O before the timed interval. Whole-device read counts through shutdown account for additional activity and are more sensitive to other guest tasks.

## Warm validation from 965,144, single runs

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 27.176 | 66.020 | 2.890 | 0.0000 | 12.0 | 0.0000 | 9,611.7 |
| Precise | 28.415 | 68.700 | 3.230 | 0.0000 | 8.0 | 0.0000 | 9,607.9 |
| Copy | 28.868 | 70.310 | 6.950 | 0.0000 | 2.0 | 0.0000 | 1,163.3 |
| Keep | 27.221 | 66.270 | 5.030 | 0.0003 | 68.0 | 0.0003 | 1,190.0 |

## First 16,384 outpoints

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Peak MiB | Mean µs | Batch p95 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 9.904 | 2.430 | 0.950 | 11.2699 | 4,652.0 | 11.2700 | 1,645.0 | 604.5 | 363.58 |
| Precise | 5.355 | 2.170 | 0.800 | 1.4861 | 14,181.5 | 1.4861 | 920.5 | 326.9 | 89.07 |
| Copy | 5.043 | 2.165 | 0.740 | 1.4861 | 14,095.5 | 1.4861 | 728.7 | 307.8 | 84.73 |
| Keep | 4.828 | 1.875 | 0.850 | 1.4861 | 14,201.5 | 1.4861 | 736.1 | 294.7 | 87.11 |

## Repeated 16,384 outpoints

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Peak MiB | Mean µs | Batch p95 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 0.442 | 0.245 | 0.005 | 0.0000 | 0.0 | 0.0000 | 1,645.1 | 27.0 | 3.86 |
| Precise | 0.634 | 0.255 | 0.015 | 0.0000 | 0.0 | 0.0000 | 920.5 | 38.7 | 29.55 |
| Copy | 0.390 | 0.220 | 0.000 | 0.0000 | 0.0 | 0.0000 | 728.7 | 23.8 | 3.05 |
| Keep | 0.705 | 0.240 | 0.005 | 0.0000 | 0.0 | 0.0000 | 736.2 | 43.0 | 52.63 |

## Fresh full hash at 965,000, single runs

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 80.521 | 78.450 | 1.230 | 11.3612 | 3,894.0 | 11.3612 | 11,232.4 |
| Precise | 83.883 | 81.730 | 1.220 | 11.3696 | 4,018.0 | 11.3697 | 11,231.9 |
| Copy | 85.681 | 82.970 | 1.250 | 11.3696 | 4,011.0 | 11.3696 | 11,234.6 |
| Keep | 80.911 | 78.980 | 1.180 | 11.3696 | 4,358.0 | 11.3696 | 11,235.3 |

## Logical controls on the 288-block workload

One diagnostic executable emulates the four read policies under counter instrumentation. The point demand column counts filtered blocks before the block cache. Mapped and positional bytes include all file-read requests across LevelDB instances. The amplification ratio divides process read bytes by those requested file bytes. Storage requests and logical calls are different measurements.

| Policy | DB Gets | Point demand | LRU hits | Hints | Point preads | Inserts | Mapped GB | Positional GB | Read GB | Amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 721,013 | 721,525 | 0 | 0 | 0 | 0 | 3.3187 | 0.0000 | 11.3612 | 3.423× |
| Precise | 721,013 | 721,525 | 0 | 721,525 | 0 | 0 | 3.3227 | 0.0000 | 5.0240 | 1.512× |
| Copy | 721,013 | 721,525 | 0 | 512 | 721,013 | 0 | 0.3394 | 2.9823 | 5.0240 | 1.512× |
| Keep | 721,013 | 721,525 | 16,396 | 512 | 704,617 | 704,617 | 0.3424 | 2.9146 | 5.0240 | 1.543× |

| Policy | Key MB | Returned MB | Table appends MB | DB batch MB through stop | Appended MB through stop | Process writes MB |
|---|---:|---:|---:|---:|---:|---:|
| Master | 24.535 | 22.023 | 0.000 | 62.068 | 124.966 | 538.284 |
| Precise | 24.535 | 22.023 | 0.000 | 62.068 | 124.966 | 538.235 |
| Copy | 24.535 | 22.023 | 0.000 | 62.068 | 124.966 | 538.223 |
| Keep | 24.535 | 22.023 | 0.000 | 62.068 | 124.966 | 538.231 |

## Rebuilt subset, separate mechanism test

The regenerated layout holds 10,408,446 entries in 70 tables. Each cache size and reader has two opposite-order trials. Each lookup pass performs 16,384 Gets. The hot pass cycles the first 1,024 keys sixteen times. The scan verifies all entries. CPU includes SHA-256 and diagnostic counting. [Individual results](../results/layout/runs.csv) and [ranges](../results/layout/medians.csv) are separate from the node measurements.

### 8 MiB block cache

| Pass | Build | Wall ms | CPU ms | Process MB | Guest requests | pread calls | Hint calls | Cache MiB | File pages MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first | Master | 318.16 | 151.57 | 718.59 | 667.0 | 0.0 | 0.0 | 0.00 | 685.30 |
| first | Precise | 1,902.95 | 441.74 | 350.71 | 8,929.0 | 0.0 | 16,384.0 | 0.00 | 334.46 |
| first | Copy | 1,531.56 | 256.36 | 350.71 | 8,921.0 | 16,384.0 | 0.0 | 0.00 | 334.46 |
| first | Keep | 2,167.99 | 414.68 | 350.71 | 8,914.5 | 15,137.0 | 0.0 | 7.95 | 334.46 |
| repeat | Master | 43.30 | 43.30 | 0.00 | 0.0 | 0.0 | 0.0 | 0.00 | 685.30 |
| repeat | Precise | 79.20 | 79.19 | 0.00 | 0.0 | 0.0 | 16,384.0 | 0.00 | 334.46 |
| repeat | Copy | 64.14 | 64.14 | 0.00 | 0.0 | 16,384.0 | 0.0 | 0.00 | 334.46 |
| repeat | Keep | 99.77 | 99.75 | 0.00 | 0.0 | 15,078.0 | 0.0 | 7.95 | 334.46 |
| hot | Master | 70.15 | 69.71 | 0.00 | 0.0 | 0.0 | 0.0 | 0.00 | 685.30 |
| hot | Precise | 33.51 | 33.51 | 0.00 | 0.0 | 0.0 | 16,384.0 | 0.00 | 334.46 |
| hot | Copy | 38.34 | 38.34 | 0.00 | 0.0 | 16,384.0 | 0.0 | 0.00 | 334.46 |
| hot | Keep | 25.81 | 25.81 | 0.00 | 0.0 | 938.0 | 0.0 | 7.95 | 334.46 |
| scan | Master | 1,808.93 | 1,806.11 | 0.02 | 1.0 | 0.0 | 0.0 | 0.00 | 685.32 |
| scan | Precise | 3,228.48 | 1,806.27 | 367.90 | 7,122.0 | 0.0 | 0.0 | 0.00 | 685.32 |
| scan | Copy | 2,105.59 | 1,866.54 | 367.90 | 7,122.0 | 0.0 | 0.0 | 0.00 | 685.32 |
| scan | Keep | 1,839.89 | 1,753.03 | 367.90 | 7,122.0 | 0.0 | 0.0 | 7.95 | 685.32 |

### 96 MiB block cache

| Pass | Build | Wall ms | CPU ms | Process MB | Guest requests | pread calls | Hint calls | Cache MiB | File pages MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first | Master | 320.86 | 147.19 | 718.59 | 722.5 | 0.0 | 0.0 | 0.00 | 685.30 |
| first | Precise | 2,538.51 | 494.42 | 350.71 | 8,985.0 | 0.0 | 16,384.0 | 0.00 | 334.46 |
| first | Copy | 1,896.80 | 286.96 | 350.71 | 9,010.0 | 16,384.0 | 0.0 | 0.00 | 334.46 |
| first | Keep | 1,657.47 | 415.64 | 350.71 | 8,956.0 | 13,837.0 | 0.0 | 54.52 | 334.46 |
| repeat | Master | 41.36 | 41.36 | 0.00 | 0.0 | 0.0 | 0.0 | 0.00 | 685.30 |
| repeat | Precise | 66.18 | 66.18 | 0.00 | 0.0 | 0.0 | 16,384.0 | 0.00 | 334.46 |
| repeat | Copy | 61.26 | 61.26 | 0.00 | 0.0 | 16,384.0 | 0.0 | 0.00 | 334.46 |
| repeat | Keep | 43.87 | 43.87 | 0.00 | 0.0 | 0.0 | 0.0 | 54.52 | 334.46 |
| hot | Master | 25.73 | 25.73 | 0.00 | 0.0 | 0.0 | 0.0 | 0.00 | 685.30 |
| hot | Precise | 31.40 | 31.39 | 0.00 | 0.0 | 0.0 | 16,384.0 | 0.00 | 334.46 |
| hot | Copy | 40.24 | 40.24 | 0.00 | 0.0 | 16,384.0 | 0.0 | 0.00 | 334.46 |
| hot | Keep | 21.24 | 21.24 | 0.00 | 0.0 | 0.0 | 0.0 | 54.52 | 334.46 |
| scan | Master | 1,627.13 | 1,622.09 | 0.02 | 1.0 | 0.0 | 0.0 | 0.00 | 685.32 |
| scan | Precise | 1,795.84 | 1,713.26 | 367.90 | 7,122.0 | 0.0 | 0.0 | 0.00 | 685.32 |
| scan | Copy | 1,843.97 | 1,759.38 | 367.90 | 7,122.0 | 0.0 | 0.0 | 0.00 | 685.32 |
| scan | Keep | 3,575.11 | 1,988.22 | 367.90 | 7,122.0 | 0.0 | 0.0 | 54.52 | 685.32 |
