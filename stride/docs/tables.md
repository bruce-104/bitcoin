# Native results by configuration

All times are seconds. Linux process read and write GB are decimal. Requests cover the entire virtual device. Each order uses a new node from the same file-verified mainnet state. Worker CPU comes from per-thread ticks. Connection and input verification timers come from Core’s benchmark log. Verification is nested within connection. Both are elapsed timers. The HTTP worker handles the RPC and validation work including some script checks.

See the [full ledger](../results/runs.csv), [medians and ranges](../results/medians.csv), [within-order comparisons](../results/paired.csv), [intervals](../results/periods.csv) and [individual blocks](../results/blocks.csv).

## 288 blocks · 4 lookup workers and -par=4, followed by a live scan

### Live scan medians

| Build | Scan s | Scan CPU | Scan GB | Scan requests | Missing spans | Joint s | Joint CPU | Joint GB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 67.850 | 68.195 | 0.0004 | 94.5 | 28.0 | 127.357 | 224.795 | 11.3616 |
| Group 32 | 68.668 | 66.530 | 6.3480 | 309,381.0 | 308,552.0 | 124.320 | 234.510 | 11.3720 |
| Gather 64 | 69.045 | 66.150 | 6.3498 | 309,404.0 | 308,547.0 | 125.502 | 236.315 | 11.3739 |

### Individual live scans

| Order | Build | Scan s | Scan CPU | Scan GB | Scan requests | Missing spans | Joint s | Joint CPU | Joint GB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 68.880 | 69.270 | 0.0005 | 113 | 34 | 135.330 | 233.860 | 11.3617 |
| one | Gather 64 | 68.394 | 66.120 | 6.3506 | 309,441 | 308,540 | 126.989 | 244.500 | 11.3749 |
| one | Group 32 | 68.799 | 66.550 | 6.3462 | 309,357 | 308,553 | 123.159 | 231.190 | 11.3702 |
| two | Group 32 | 68.537 | 66.510 | 6.3497 | 309,405 | 308,551 | 125.480 | 237.830 | 11.3737 |
| two | Gather 64 | 69.696 | 66.180 | 6.3490 | 309,367 | 308,554 | 124.015 | 228.130 | 11.3729 |
| two | Master | 66.820 | 67.120 | 0.0003 | 76 | 22 | 119.384 | 215.730 | 11.3615 |

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 59.507 | 43.137 | 38.992 | 156.600 | 4.945 | 11.3612 | 4,548.0 | 11,460.4 |
| Group 32 | 55.652 | 40.450 | 36.678 | 167.980 | 9.475 | 5.0240 | 489,379.0 | 5,675.9 |
| Gather 64 | 56.457 | 41.033 | 37.233 | 170.165 | 9.945 | 5.0241 | 489,473.5 | 5,662.6 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 66.450 | 48.024 | 43.518 | 164.590 | 5.530 | 11.3613 | 4,783 | 11,471.7 |
| one | Gather 64 | 58.595 | 42.936 | 38.985 | 178.380 | 11.370 | 5.0243 | 489,375 | 5,655.8 |
| one | Group 32 | 54.360 | 39.469 | 35.807 | 164.640 | 9.210 | 5.0240 | 489,385 | 5,678.4 |
| two | Group 32 | 56.943 | 41.432 | 37.549 | 171.320 | 9.740 | 5.0240 | 489,373 | 5,673.4 |
| two | Gather 64 | 54.319 | 39.130 | 35.481 | 161.950 | 8.520 | 5.0240 | 489,572 | 5,669.3 |
| two | Master | 52.564 | 38.250 | 34.465 | 148.610 | 4.360 | 11.3612 | 4,313 | 11,449.0 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 13.350 | 1.920 | 98.970 | 51.800 | 4,248 | 2,217 | 427,076 | 100.00 |
| one | Gather 64 | 28.490 | 7.530 | 103.920 | 45.490 | 36,653 | 331 | 819,468 | 44.21 |
| one | Group 32 | 21.190 | 5.690 | 100.070 | 42.920 | 51,488 | 331 | 816,289 | 44.21 |
| two | Group 32 | 19.440 | 5.570 | 106.150 | 45.300 | 52,421 | 329 | 833,503 | 44.21 |
| two | Gather 64 | 18.260 | 5.040 | 99.640 | 43.580 | 40,592 | 331 | 821,849 | 44.21 |
| two | Master | 10.950 | 1.500 | 92.060 | 45.190 | 4,322 | 2,209 | 442,889 | 100.00 |

### Launch and deferred work

| Order | Build | Launch | Stop | Measured sum | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 7.051 | 0.930 | 143.312 | 171.66 | 11.3806 | 4,984 | 91.299 | 1 | 6 |
| one | Gather 64 | 7.556 | 0.817 | 135.362 | 185.94 | 5.0291 | 798,827 | 91.299 | 1 | 6 |
| one | Group 32 | 7.087 | 0.720 | 130.966 | 171.71 | 5.0297 | 798,763 | 91.299 | 1 | 6 |
| two | Group 32 | 6.888 | 0.789 | 133.158 | 178.26 | 5.0282 | 798,782 | 91.299 | 1 | 6 |
| two | Gather 64 | 7.675 | 0.770 | 132.460 | 169.65 | 5.0314 | 798,991 | 91.299 | 1 | 6 |
| two | Master | 7.093 | 0.671 | 127.149 | 155.75 | 11.3828 | 4,475 | 91.299 | 1 | 6 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Group 32 | Wall | 59.507 | 55.652 | -3.855 | -6.48% | -12.090 to +4.379 |
| Master | Group 32 | Connect | 43.137 | 40.450 | -2.687 | -6.23% | -8.555 to +3.182 |
| Master | Group 32 | Input checks | 38.992 | 36.678 | -2.314 | -5.93% | -7.711 to +3.084 |
| Master | Group 32 | CPU | 156.600 | 167.980 | +11.380 | +7.27% | +0.050 to +22.710 |
| Master | Group 32 | Kernel | 4.945 | 9.475 | +4.530 | +91.61% | +3.680 to +5.380 |
| Master | Group 32 | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3373 to -6.3372 |
| Master | Group 32 | Requests | 4,548.0 | 489,379.0 | +484,831.0 | +10660.31% | +484,602.0 to +485,060.0 |
| Master | Group 32 | Peak MiB | 11,460.4 | 5,675.9 | -5,784.5 | -50.47% | -5,793.2 to -5,775.7 |
| Master | Group 32 | Scan s | 67.850 | 68.668 | +0.818 | +1.21% | -0.081 to +1.717 |
| Master | Group 32 | Scan CPU | 68.195 | 66.530 | -1.665 | -2.44% | -2.720 to -0.610 |
| Master | Group 32 | Scan GB | 0.0004 | 6.3480 | +6.3476 | +1648621.28% | +6.3458 to +6.3494 |
| Master | Group 32 | Scan requests | 94.5 | 309,381.0 | +309,286.5 | +327287.30% | +309,244.0 to +309,329.0 |
| Master | Group 32 | Missing spans | 28.0 | 308,552.0 | +308,524.0 | +1101871.43% | +308,519.0 to +308,529.0 |
| Master | Group 32 | Joint s | 127.357 | 124.320 | -3.038 | -2.39% | -12.171 to +6.096 |
| Master | Group 32 | Joint CPU | 224.795 | 234.510 | +9.715 | +4.32% | -2.670 to +22.100 |
| Master | Group 32 | Joint GB | 11.3616 | 11.3720 | +0.0103 | +0.09% | +0.0085 to +0.0122 |
| Master | Group 32 | Prevout CPU | 12.150 | 20.315 | +8.165 | +67.20% | +7.840 to +8.490 |
| Master | Group 32 | Of which kernel | 1.710 | 5.630 | +3.920 | +229.24% | +3.770 to +4.070 |
| Master | Group 32 | Voluntary prevout switches | 4,285.0 | 51,954.5 | +47,669.5 | +1112.47% | +47,240.0 to +48,099.0 |
| Master | Group 32 | Measured sum | 135.230 | 132.062 | -3.168 | -2.34% | -12.346 to +6.009 |
| Master | Gather 64 | Wall | 59.507 | 56.457 | -3.050 | -5.13% | -7.855 to +1.755 |
| Master | Gather 64 | Connect | 43.137 | 41.033 | -2.104 | -4.88% | -5.088 to +0.881 |
| Master | Gather 64 | Input checks | 38.992 | 37.233 | -1.758 | -4.51% | -4.532 to +1.016 |
| Master | Gather 64 | CPU | 156.600 | 170.165 | +13.565 | +8.66% | +13.340 to +13.790 |
| Master | Gather 64 | Kernel | 4.945 | 9.945 | +5.000 | +101.11% | +4.160 to +5.840 |
| Master | Gather 64 | Read GB | 11.3612 | 5.0241 | -6.3371 | -55.78% | -6.3372 to -6.3369 |
| Master | Gather 64 | Requests | 4,548.0 | 489,473.5 | +484,925.5 | +10662.39% | +484,592.0 to +485,259.0 |
| Master | Gather 64 | Peak MiB | 11,460.4 | 5,662.6 | -5,797.8 | -50.59% | -5,815.9 to -5,779.7 |
| Master | Gather 64 | Scan s | 67.850 | 69.045 | +1.195 | +1.76% | -0.486 to +2.876 |
| Master | Gather 64 | Scan CPU | 68.195 | 66.150 | -2.045 | -3.00% | -3.150 to -0.940 |
| Master | Gather 64 | Scan GB | 0.0004 | 6.3498 | +6.3494 | +1649097.34% | +6.3487 to +6.3502 |
| Master | Gather 64 | Scan requests | 94.5 | 309,404.0 | +309,309.5 | +327311.64% | +309,291.0 to +309,328.0 |
| Master | Gather 64 | Missing spans | 28.0 | 308,547.0 | +308,519.0 | +1101853.57% | +308,506.0 to +308,532.0 |
| Master | Gather 64 | Joint s | 127.357 | 125.502 | -1.855 | -1.46% | -8.341 to +4.631 |
| Master | Gather 64 | Joint CPU | 224.795 | 236.315 | +11.520 | +5.12% | +10.640 to +12.400 |
| Master | Gather 64 | Joint GB | 11.3616 | 11.3739 | +0.0123 | +0.11% | +0.0114 to +0.0132 |
| Master | Gather 64 | Prevout CPU | 12.150 | 23.375 | +11.225 | +92.39% | +7.310 to +15.140 |
| Master | Gather 64 | Of which kernel | 1.710 | 6.285 | +4.575 | +267.54% | +3.540 to +5.610 |
| Master | Gather 64 | Voluntary prevout switches | 4,285.0 | 38,622.5 | +34,337.5 | +801.34% | +32,405.0 to +36,270.0 |
| Master | Gather 64 | Measured sum | 135.230 | 133.911 | -1.319 | -0.98% | -7.949 to +5.312 |
| Group 32 | Gather 64 | Wall | 55.652 | 56.457 | +0.805 | +1.45% | -2.624 to +4.235 |
| Group 32 | Gather 64 | Connect | 40.450 | 41.033 | +0.583 | +1.44% | -2.301 to +3.467 |
| Group 32 | Gather 64 | Input checks | 36.678 | 37.233 | +0.555 | +1.51% | -2.068 to +3.179 |
| Group 32 | Gather 64 | CPU | 167.980 | 170.165 | +2.185 | +1.30% | -9.370 to +13.740 |
| Group 32 | Gather 64 | Kernel | 9.475 | 9.945 | +0.470 | +4.96% | -1.220 to +2.160 |
| Group 32 | Gather 64 | Read GB | 5.0240 | 5.0241 | +0.0002 | +0.00% | -0.0000 to +0.0003 |
| Group 32 | Gather 64 | Requests | 489,379.0 | 489,473.5 | +94.5 | +0.02% | -10.0 to +199.0 |
| Group 32 | Gather 64 | Peak MiB | 5,675.9 | 5,662.6 | -13.4 | -0.24% | -22.7 to -4.0 |
| Group 32 | Gather 64 | Scan s | 68.668 | 69.045 | +0.377 | +0.55% | -0.405 to +1.159 |
| Group 32 | Gather 64 | Scan CPU | 66.530 | 66.150 | -0.380 | -0.57% | -0.430 to -0.330 |
| Group 32 | Gather 64 | Scan GB | 6.3480 | 6.3498 | +0.0018 | +0.03% | -0.0007 to +0.0044 |
| Group 32 | Gather 64 | Scan requests | 309,381.0 | 309,404.0 | +23.0 | +0.01% | -38.0 to +84.0 |
| Group 32 | Gather 64 | Missing spans | 308,552.0 | 308,547.0 | -5.0 | -0.00% | -13.0 to +3.0 |
| Group 32 | Gather 64 | Joint s | 124.320 | 125.502 | +1.183 | +0.95% | -1.465 to +3.830 |
| Group 32 | Gather 64 | Joint CPU | 234.510 | 236.315 | +1.805 | +0.77% | -9.700 to +13.310 |
| Group 32 | Gather 64 | Joint GB | 11.3720 | 11.3739 | +0.0020 | +0.02% | -0.0008 to +0.0047 |
| Group 32 | Gather 64 | Prevout CPU | 20.315 | 23.375 | +3.060 | +15.06% | -1.180 to +7.300 |
| Group 32 | Gather 64 | Of which kernel | 5.630 | 6.285 | +0.655 | +11.63% | -0.530 to +1.840 |
| Group 32 | Gather 64 | Voluntary prevout switches | 51,954.5 | 38,622.5 | -13,332.0 | -25.66% | -14,835.0 to -11,829.0 |
| Group 32 | Gather 64 | Measured sum | 132.062 | 133.911 | +1.850 | +1.40% | -0.697 to +4.397 |

## 288 blocks · 2 lookup workers and -par=4

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 49.928 | 36.506 | 33.148 | 139.935 | 3.545 | 11.3612 | 4,139.0 | 11,458.8 |
| Group 32 | 55.320 | 39.870 | 35.867 | 162.045 | 8.940 | 5.0240 | 489,999.5 | 5,662.6 |
| Gather 64 | 54.510 | 39.254 | 35.528 | 160.570 | 8.695 | 5.0240 | 489,351.0 | 5,658.7 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| three | Group 32 | 55.413 | 39.993 | 36.080 | 162.530 | 9.000 | 5.0240 | 489,729 | 5,669.7 |
| three | Gather 64 | 54.238 | 39.196 | 35.430 | 159.740 | 8.370 | 5.0240 | 489,352 | 5,656.6 |
| three | Master | 50.109 | 36.288 | 32.852 | 139.640 | 4.360 | 11.3612 | 4,152 | 11,466.6 |
| four | Master | 49.747 | 36.725 | 33.444 | 140.230 | 2.730 | 11.3612 | 4,126 | 11,451.1 |
| four | Gather 64 | 54.781 | 39.312 | 35.627 | 161.400 | 9.020 | 5.0240 | 489,350 | 5,660.7 |
| four | Group 32 | 55.226 | 39.747 | 35.654 | 161.560 | 8.880 | 5.0240 | 490,270 | 5,655.5 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| three | Group 32 | 19.070 | 5.030 | 102.480 | 40.560 | 61,288 | 329 | 806,961 | 44.21 |
| three | Gather 64 | 19.080 | 4.950 | 99.950 | 40.200 | 44,531 | 330 | 809,970 | 44.21 |
| three | Master | 9.950 | 1.690 | 87.750 | 41.540 | 3,078 | 2,207 | 441,897 | 100.00 |
| four | Master | 9.660 | 1.670 | 89.830 | 40.330 | 3,068 | 2,204 | 435,360 | 100.00 |
| four | Gather 64 | 19.430 | 5.090 | 101.080 | 40.420 | 43,723 | 329 | 822,777 | 44.21 |
| four | Group 32 | 19.050 | 5.100 | 101.210 | 40.880 | 60,728 | 329 | 805,335 | 44.21 |

### Launch and deferred work

| Order | Build | Launch | Stop | Measured sum | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| three | Group 32 | 7.169 | 2.973 | 65.555 | 169.78 | 5.0283 | 489,738 | 91.299 | 1 | 5 |
| three | Gather 64 | 6.608 | 2.221 | 63.067 | 166.34 | 5.0282 | 489,357 | 91.299 | 1 | 5 |
| three | Master | 7.018 | 2.171 | 59.299 | 146.66 | 11.3739 | 4,165 | 91.299 | 1 | 5 |
| four | Master | 6.248 | 2.727 | 58.723 | 146.50 | 11.3738 | 4,131 | 91.299 | 1 | 5 |
| four | Gather 64 | 7.128 | 2.828 | 64.737 | 168.56 | 5.0282 | 489,354 | 91.299 | 1 | 5 |
| four | Group 32 | 8.716 | 2.523 | 66.465 | 170.46 | 5.0282 | 490,282 | 91.299 | 1 | 5 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Group 32 | Wall | 49.928 | 55.320 | +5.391 | +10.80% | +5.304 to +5.479 |
| Master | Group 32 | Connect | 36.506 | 39.870 | +3.364 | +9.21% | +3.023 to +3.705 |
| Master | Group 32 | Input checks | 33.148 | 35.867 | +2.719 | +8.20% | +2.210 to +3.228 |
| Master | Group 32 | CPU | 139.935 | 162.045 | +22.110 | +15.80% | +21.330 to +22.890 |
| Master | Group 32 | Kernel | 3.545 | 8.940 | +5.395 | +152.19% | +4.640 to +6.150 |
| Master | Group 32 | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3372 to -6.3372 |
| Master | Group 32 | Requests | 4,139.0 | 489,999.5 | +485,860.5 | +11738.60% | +485,577.0 to +486,144.0 |
| Master | Group 32 | Peak MiB | 11,458.8 | 5,662.6 | -5,796.3 | -50.58% | -5,797.0 to -5,795.6 |
| Master | Group 32 | Prevout CPU | 9.805 | 19.060 | +9.255 | +94.39% | +9.120 to +9.390 |
| Master | Group 32 | Of which kernel | 1.680 | 5.065 | +3.385 | +201.49% | +3.340 to +3.430 |
| Master | Group 32 | Voluntary prevout switches | 3,073.0 | 61,008.0 | +57,935.0 | +1885.29% | +57,660.0 to +58,210.0 |
| Master | Group 32 | Measured sum | 59.011 | 66.010 | +6.999 | +11.86% | +6.256 to +7.742 |
| Master | Gather 64 | Wall | 49.928 | 54.510 | +4.581 | +9.18% | +4.129 to +5.034 |
| Master | Gather 64 | Connect | 36.506 | 39.254 | +2.748 | +7.53% | +2.587 to +2.908 |
| Master | Gather 64 | Input checks | 33.148 | 35.528 | +2.380 | +7.18% | +2.183 to +2.578 |
| Master | Gather 64 | CPU | 139.935 | 160.570 | +20.635 | +14.75% | +20.100 to +21.170 |
| Master | Gather 64 | Kernel | 3.545 | 8.695 | +5.150 | +145.28% | +4.010 to +6.290 |
| Master | Gather 64 | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3372 to -6.3372 |
| Master | Gather 64 | Requests | 4,139.0 | 489,351.0 | +485,212.0 | +11722.93% | +485,200.0 to +485,224.0 |
| Master | Gather 64 | Peak MiB | 11,458.8 | 5,658.7 | -5,800.2 | -50.62% | -5,810.0 to -5,790.4 |
| Master | Gather 64 | Prevout CPU | 9.805 | 19.255 | +9.450 | +96.38% | +9.130 to +9.770 |
| Master | Gather 64 | Of which kernel | 1.680 | 5.020 | +3.340 | +198.81% | +3.260 to +3.420 |
| Master | Gather 64 | Voluntary prevout switches | 3,073.0 | 44,127.0 | +41,054.0 | +1335.96% | +40,655.0 to +41,453.0 |
| Master | Gather 64 | Measured sum | 59.011 | 63.902 | +4.891 | +8.29% | +3.768 to +6.014 |
| Group 32 | Gather 64 | Wall | 55.320 | 54.510 | -0.810 | -1.46% | -1.175 to -0.445 |
| Group 32 | Gather 64 | Connect | 39.870 | 39.254 | -0.616 | -1.55% | -0.797 to -0.435 |
| Group 32 | Gather 64 | Input checks | 35.867 | 35.528 | -0.339 | -0.95% | -0.651 to -0.027 |
| Group 32 | Gather 64 | CPU | 162.045 | 160.570 | -1.475 | -0.91% | -2.790 to -0.160 |
| Group 32 | Gather 64 | Kernel | 8.940 | 8.695 | -0.245 | -2.74% | -0.630 to +0.140 |
| Group 32 | Gather 64 | Read GB | 5.0240 | 5.0240 | -0.0000 | -0.00% | -0.0000 to -0.0000 |
| Group 32 | Gather 64 | Requests | 489,999.5 | 489,351.0 | -648.5 | -0.13% | -920.0 to -377.0 |
| Group 32 | Gather 64 | Peak MiB | 5,662.6 | 5,658.7 | -3.9 | -0.07% | -13.0 to +5.3 |
| Group 32 | Gather 64 | Prevout CPU | 19.060 | 19.255 | +0.195 | +1.02% | +0.010 to +0.380 |
| Group 32 | Gather 64 | Of which kernel | 5.065 | 5.020 | -0.045 | -0.89% | -0.080 to -0.010 |
| Group 32 | Gather 64 | Voluntary prevout switches | 61,008.0 | 44,127.0 | -16,881.0 | -27.67% | -17,005.0 to -16,757.0 |
| Group 32 | Gather 64 | Measured sum | 66.010 | 63.902 | -2.108 | -3.19% | -2.488 to -1.728 |

## 36 blocks under memory pressure · 8 lookup workers and -par=3

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 56.013 | 53.492 | 53.008 | 109.360 | 80.835 | 196.9500 | 765,595.5 | 1,109.6 |
| Group 32 | 8.794 | 6.231 | 5.770 | 21.615 | 2.170 | 2.0239 | 81,822.0 | 2,095.6 |
| Gather 64 | 8.565 | 6.336 | 5.784 | 21.240 | 2.040 | 2.0239 | 82,165.5 | 2,095.4 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| five | Master | 55.791 | 53.349 | 52.882 | 106.110 | 79.150 | 195.3251 | 783,802 | 1,117.7 |
| five | Group 32 | 8.961 | 6.344 | 5.828 | 21.590 | 2.010 | 2.0239 | 82,120 | 2,097.7 |
| five | Gather 64 | 8.095 | 5.961 | 5.605 | 20.560 | 2.230 | 2.0239 | 82,590 | 2,096.0 |
| six | Gather 64 | 9.034 | 6.710 | 5.963 | 21.920 | 1.850 | 2.0239 | 81,741 | 2,094.8 |
| six | Group 32 | 8.627 | 6.118 | 5.713 | 21.640 | 2.330 | 2.0239 | 81,524 | 2,093.4 |
| six | Master | 56.236 | 53.634 | 53.134 | 112.610 | 82.520 | 198.5749 | 747,389 | 1,101.5 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| five | Master | 84.660 | 77.370 | 15.850 | 5.250 | 57,958 | 51,310 | 245,810 | 67.39 |
| five | Group 32 | 4.550 | 1.210 | 9.580 | 7.210 | 7,098 | 330 | 187,190 | 17.83 |
| five | Gather 64 | 4.270 | 1.190 | 9.580 | 6.490 | 6,484 | 333 | 186,688 | 17.83 |
| six | Gather 64 | 4.340 | 1.200 | 10.000 | 7.390 | 6,721 | 330 | 186,704 | 17.83 |
| six | Group 32 | 4.730 | 1.160 | 9.800 | 6.870 | 6,979 | 331 | 186,673 | 17.83 |
| six | Master | 90.440 | 81.070 | 15.890 | 5.970 | 56,554 | 51,585 | 250,647 | 67.30 |

### Launch and deferred work

| Order | Build | Launch | Stop | Measured sum | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| five | Master | 11.768 | 0.721 | 68.279 | 118.33 | 195.4828 | 784,286 | 22.432 | 1 | 5 |
| five | Group 32 | 11.998 | 0.723 | 21.682 | 33.76 | 2.1566 | 82,333 | 22.432 | 1 | 5 |
| five | Gather 64 | 8.647 | 0.673 | 17.414 | 29.28 | 2.0281 | 82,604 | 22.432 | 1 | 5 |
| six | Gather 64 | 11.149 | 0.616 | 20.800 | 33.34 | 2.1567 | 82,922 | 22.432 | 1 | 5 |
| six | Group 32 | 8.415 | 0.666 | 17.708 | 30.16 | 2.0281 | 81,533 | 22.432 | 1 | 5 |
| six | Master | 9.105 | 0.676 | 66.016 | 121.81 | 198.5875 | 747,495 | 22.432 | 1 | 5 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Group 32 | Wall | 56.013 | 8.794 | -47.219 | -84.30% | -47.609 to -46.829 |
| Master | Group 32 | Connect | 53.492 | 6.231 | -47.261 | -88.35% | -47.517 to -47.005 |
| Master | Group 32 | Input checks | 53.008 | 5.770 | -47.238 | -89.11% | -47.421 to -47.054 |
| Master | Group 32 | CPU | 109.360 | 21.615 | -87.745 | -80.24% | -90.970 to -84.520 |
| Master | Group 32 | Kernel | 80.835 | 2.170 | -78.665 | -97.32% | -80.190 to -77.140 |
| Master | Group 32 | Read GB | 196.9500 | 2.0239 | -194.9261 | -98.97% | -196.5510 to -193.3012 |
| Master | Group 32 | Requests | 765,595.5 | 81,822.0 | -683,773.5 | -89.31% | -701,682.0 to -665,865.0 |
| Master | Group 32 | Peak MiB | 1,109.6 | 2,095.6 | +986.0 | +88.86% | +980.0 to +991.9 |
| Master | Group 32 | Prevout CPU | 87.550 | 4.640 | -82.910 | -94.70% | -85.710 to -80.110 |
| Master | Group 32 | Of which kernel | 79.220 | 1.185 | -78.035 | -98.50% | -79.910 to -76.160 |
| Master | Group 32 | Voluntary prevout switches | 57,256.0 | 7,038.5 | -50,217.5 | -87.71% | -50,860.0 to -49,575.0 |
| Master | Group 32 | Measured sum | 67.148 | 19.695 | -47.453 | -70.67% | -48.308 to -46.598 |
| Master | Gather 64 | Wall | 56.013 | 8.565 | -47.449 | -84.71% | -47.696 to -47.201 |
| Master | Gather 64 | Connect | 53.492 | 6.336 | -47.156 | -88.16% | -47.388 to -46.924 |
| Master | Gather 64 | Input checks | 53.008 | 5.784 | -47.223 | -89.09% | -47.277 to -47.170 |
| Master | Gather 64 | CPU | 109.360 | 21.240 | -88.120 | -80.58% | -90.690 to -85.550 |
| Master | Gather 64 | Kernel | 80.835 | 2.040 | -78.795 | -97.48% | -80.670 to -76.920 |
| Master | Gather 64 | Read GB | 196.9500 | 2.0239 | -194.9261 | -98.97% | -196.5510 to -193.3012 |
| Master | Gather 64 | Requests | 765,595.5 | 82,165.5 | -683,430.0 | -89.27% | -701,212.0 to -665,648.0 |
| Master | Gather 64 | Peak MiB | 1,109.6 | 2,095.4 | +985.8 | +88.84% | +978.3 to +993.2 |
| Master | Gather 64 | Prevout CPU | 87.550 | 4.305 | -83.245 | -95.08% | -86.100 to -80.390 |
| Master | Gather 64 | Of which kernel | 79.220 | 1.195 | -78.025 | -98.49% | -79.870 to -76.180 |
| Master | Gather 64 | Voluntary prevout switches | 57,256.0 | 6,602.5 | -50,653.5 | -88.47% | -51,474.0 to -49,833.0 |
| Master | Gather 64 | Measured sum | 67.148 | 19.107 | -48.041 | -71.54% | -50.865 to -45.216 |
| Group 32 | Gather 64 | Wall | 8.794 | 8.565 | -0.230 | -2.61% | -0.867 to +0.408 |
| Group 32 | Gather 64 | Connect | 6.231 | 6.336 | +0.105 | +1.68% | -0.383 to +0.592 |
| Group 32 | Gather 64 | Input checks | 5.770 | 5.784 | +0.014 | +0.24% | -0.222 to +0.251 |
| Group 32 | Gather 64 | CPU | 21.615 | 21.240 | -0.375 | -1.73% | -1.030 to +0.280 |
| Group 32 | Gather 64 | Kernel | 2.170 | 2.040 | -0.130 | -5.99% | -0.480 to +0.220 |
| Group 32 | Gather 64 | Read GB | 2.0239 | 2.0239 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Group 32 | Gather 64 | Requests | 81,822.0 | 82,165.5 | +343.5 | +0.42% | +217.0 to +470.0 |
| Group 32 | Gather 64 | Peak MiB | 2,095.6 | 2,095.4 | -0.2 | -0.01% | -1.8 to +1.3 |
| Group 32 | Gather 64 | Prevout CPU | 4.640 | 4.305 | -0.335 | -7.22% | -0.390 to -0.280 |
| Group 32 | Gather 64 | Of which kernel | 1.185 | 1.195 | +0.010 | +0.84% | -0.020 to +0.040 |
| Group 32 | Gather 64 | Voluntary prevout switches | 7,038.5 | 6,602.5 | -436.0 | -6.19% | -614.0 to -258.0 |
| Group 32 | Gather 64 | Measured sum | 19.695 | 19.107 | -0.588 | -2.98% | -4.267 to +3.092 |
