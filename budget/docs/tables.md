# Native results by configuration

All times are seconds. Linux process read and write GB are decimal. Requests cover the entire virtual device. Each order uses a new node from the same file-verified mainnet state. Worker CPU comes from per-thread ticks. Connection and input verification timers come from Core’s benchmark log. Verification is nested within connection. Both are elapsed timers. The HTTP worker handles the RPC and validation work including some script checks.

See the [full ledger](../results/runs.csv), [medians and ranges](../results/medians.csv), [within-order comparisons](../results/paired.csv), [intervals](../results/periods.csv) and [individual blocks](../results/blocks.csv).

## 288 blocks · 4 lookup workers and -par=4 · reversed orders

### Single live scan per build in the first order

| Order | Build | Scan s | Scan CPU | Scan GB | Scan requests | Missing spans | Joint s | Joint CPU | Joint GB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 70.921 | 71.230 | 0.0698 | 2,503 | 6 | 121.005 | 213.840 | 11.4310 |
| one | Bounded FD | 85.266 | 82.210 | 6.3457 | 309,367 | 308,559 | 140.061 | 248.820 | 11.3697 |
| one | Group 32 | 77.064 | 73.960 | 6.3458 | 309,370 | 308,551 | 131.770 | 238.580 | 11.3697 |
| one | Group FD | 77.744 | 74.880 | 6.3457 | 309,359 | 308,555 | 133.545 | 241.970 | 11.3697 |

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 49.488 | 37.041 | 33.485 | 140.705 | 2.705 | 11.3612 | 4,441.5 | 11,448.4 |
| Group 32 | 54.214 | 39.186 | 35.382 | 162.555 | 9.010 | 5.0240 | 489,407.0 | 5,671.3 |
| Group FD | 56.089 | 40.448 | 36.651 | 168.095 | 9.980 | 5.0243 | 489,383.5 | 5,661.0 |
| Bounded FD | 54.662 | 39.597 | 35.893 | 165.330 | 9.425 | 5.0240 | 489,376.0 | 5,663.5 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 50.084 | 37.435 | 33.928 | 142.610 | 2.680 | 11.3612 | 4,586 | 11,453.4 |
| one | Bounded FD | 54.795 | 39.910 | 36.191 | 166.610 | 9.650 | 5.0240 | 489,358 | 5,665.3 |
| one | Group 32 | 54.706 | 39.819 | 35.898 | 164.620 | 9.450 | 5.0240 | 489,463 | 5,666.1 |
| one | Group FD | 55.801 | 40.246 | 36.351 | 167.090 | 9.780 | 5.0240 | 489,383 | 5,659.2 |
| two | Group FD | 56.378 | 40.650 | 36.950 | 169.100 | 10.180 | 5.0246 | 489,384 | 5,662.7 |
| two | Group 32 | 53.723 | 38.552 | 34.866 | 160.490 | 8.570 | 5.0240 | 489,351 | 5,676.5 |
| two | Bounded FD | 54.528 | 39.283 | 35.595 | 164.050 | 9.200 | 5.0240 | 489,394 | 5,661.7 |
| two | Master | 48.892 | 36.646 | 33.042 | 138.800 | 2.730 | 11.3612 | 4,297 | 11,443.4 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % | FDs | Table FDs | Snapshot FDs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 10.500 | 1.820 | 89.630 | 42.060 | 4,220 | 2,215 | 430,309 | 100.00 | 20 | 0 | 0 |
| one | Bounded FD | 20.330 | 5.750 | 102.250 | 43.530 | 52,209 | 329 | 814,002 | 44.21 | 84 | 64 | 60 |
| one | Group 32 | 20.970 | 5.730 | 100.100 | 43.060 | 52,300 | 330 | 801,085 | 44.21 | 20 | 0 | 0 |
| one | Group FD | 21.010 | 5.810 | 101.910 | 43.690 | 51,518 | 330 | 806,518 | 44.21 | 354 | 334 | 330 |
| two | Group FD | 22.510 | 6.050 | 101.960 | 44.110 | 51,807 | 330 | 820,821 | 44.21 | 354 | 334 | 330 |
| two | Group 32 | 18.980 | 5.090 | 98.560 | 42.460 | 53,013 | 330 | 798,745 | 44.21 | 20 | 0 | 0 |
| two | Bounded FD | 20.290 | 5.690 | 100.130 | 43.170 | 52,480 | 332 | 799,048 | 44.21 | 84 | 64 | 60 |
| two | Master | 11.360 | 1.640 | 86.120 | 40.930 | 4,085 | 2,212 | 445,500 | 100.00 | 20 | 0 | 0 |

### Launch and deferred work

| Order | Build | Launch | Stop | Start + validation | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 7.807 | 0.879 | 57.890 | 150.48 | 11.3739 | 7,149 | 91.299 | 1 | 6 |
| one | Bounded FD | 7.356 | 1.028 | 62.151 | 173.94 | 5.0502 | 799,586 | 91.299 | 1 | 6 |
| one | Group 32 | 6.605 | 0.667 | 61.311 | 171.23 | 5.0282 | 798,839 | 91.299 | 1 | 6 |
| one | Group FD | 7.560 | 0.768 | 63.361 | 174.67 | 5.0282 | 798,749 | 91.299 | 1 | 6 |
| two | Group FD | 7.086 | 2.785 | 63.463 | 176.21 | 5.0289 | 489,388 | 91.299 | 1 | 5 |
| two | Group 32 | 6.486 | 2.626 | 60.209 | 166.94 | 5.0283 | 489,366 | 91.299 | 1 | 5 |
| two | Bounded FD | 6.967 | 2.622 | 61.495 | 171.04 | 5.0282 | 489,399 | 91.299 | 1 | 5 |
| two | Master | 6.862 | 2.728 | 55.754 | 145.68 | 11.3738 | 4,302 | 91.299 | 1 | 5 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Group 32 | Wall | 49.488 | 54.214 | +4.727 | +9.55% | +4.622 to +4.831 |
| Master | Group 32 | Connect | 37.041 | 39.186 | +2.145 | +5.79% | +1.906 to +2.384 |
| Master | Group 32 | Input checks | 33.485 | 35.382 | +1.896 | +5.66% | +1.824 to +1.969 |
| Master | Group 32 | CPU | 140.705 | 162.555 | +21.850 | +15.53% | +21.690 to +22.010 |
| Master | Group 32 | Kernel | 2.705 | 9.010 | +6.305 | +233.09% | +5.840 to +6.770 |
| Master | Group 32 | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3372 to -6.3372 |
| Master | Group 32 | Requests | 4,441.5 | 489,407.0 | +484,965.5 | +10918.96% | +484,877.0 to +485,054.0 |
| Master | Group 32 | Peak MiB | 11,448.4 | 5,671.3 | -5,777.1 | -50.46% | -5,787.3 to -5,766.9 |
| Master | Group 32 | Prevout CPU | 10.930 | 19.975 | +9.045 | +82.75% | +7.620 to +10.470 |
| Master | Group 32 | Of which kernel | 1.730 | 5.410 | +3.680 | +212.72% | +3.450 to +3.910 |
| Master | Group 32 | Script CPU | 87.875 | 99.330 | +11.455 | +13.04% | +10.470 to +12.440 |
| Master | Group 32 | HTTP CPU | 41.495 | 42.760 | +1.265 | +3.05% | +1.000 to +1.530 |
| Master | Group 32 | Voluntary prevout switches | 4,152.5 | 52,656.5 | +48,504.0 | +1168.07% | +48,080.0 to +48,928.0 |
| Master | Group 32 | FDs | 20.0 | 20.0 | +0.0 | +0.00% | +0.0 to +0.0 |
| Master | Group 32 | Table FDs | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Group 32 | Snapshot FDs | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Group FD | Wall | 49.488 | 56.089 | +6.602 | +13.34% | +5.717 to +7.486 |
| Master | Group FD | Connect | 37.041 | 40.448 | +3.407 | +9.20% | +2.811 to +4.004 |
| Master | Group FD | Input checks | 33.485 | 36.651 | +3.165 | +9.45% | +2.423 to +3.908 |
| Master | Group FD | CPU | 140.705 | 168.095 | +27.390 | +19.47% | +24.480 to +30.300 |
| Master | Group FD | Kernel | 2.705 | 9.980 | +7.275 | +268.95% | +7.100 to +7.450 |
| Master | Group FD | Read GB | 11.3612 | 5.0243 | -6.3369 | -55.78% | -6.3373 to -6.3366 |
| Master | Group FD | Requests | 4,441.5 | 489,383.5 | +484,942.0 | +10918.43% | +484,797.0 to +485,087.0 |
| Master | Group FD | Peak MiB | 11,448.4 | 5,661.0 | -5,787.4 | -50.55% | -5,794.2 to -5,780.6 |
| Master | Group FD | Prevout CPU | 10.930 | 21.760 | +10.830 | +99.09% | +10.510 to +11.150 |
| Master | Group FD | Of which kernel | 1.730 | 5.930 | +4.200 | +242.77% | +3.990 to +4.410 |
| Master | Group FD | Script CPU | 87.875 | 101.935 | +14.060 | +16.00% | +12.280 to +15.840 |
| Master | Group FD | HTTP CPU | 41.495 | 43.900 | +2.405 | +5.80% | +1.630 to +3.180 |
| Master | Group FD | Voluntary prevout switches | 4,152.5 | 51,662.5 | +47,510.0 | +1144.13% | +47,298.0 to +47,722.0 |
| Master | Group FD | FDs | 20.0 | 354.0 | +334.0 | +1670.00% | +334.0 to +334.0 |
| Master | Group FD | Table FDs | 0.0 | 334.0 | +334.0 | — | +334.0 to +334.0 |
| Master | Group FD | Snapshot FDs | 0.0 | 330.0 | +330.0 | — | +330.0 to +330.0 |
| Group 32 | Group FD | Wall | 54.214 | 56.089 | +1.875 | +3.46% | +1.095 to +2.655 |
| Group 32 | Group FD | Connect | 39.186 | 40.448 | +1.263 | +3.22% | +0.427 to +2.098 |
| Group 32 | Group FD | Input checks | 35.382 | 36.651 | +1.269 | +3.59% | +0.453 to +2.084 |
| Group 32 | Group FD | CPU | 162.555 | 168.095 | +5.540 | +3.41% | +2.470 to +8.610 |
| Group 32 | Group FD | Kernel | 9.010 | 9.980 | +0.970 | +10.77% | +0.330 to +1.610 |
| Group 32 | Group FD | Read GB | 5.0240 | 5.0243 | +0.0003 | +0.01% | -0.0000 to +0.0006 |
| Group 32 | Group FD | Requests | 489,407.0 | 489,383.5 | -23.5 | -0.00% | -80.0 to +33.0 |
| Group 32 | Group FD | Peak MiB | 5,671.3 | 5,661.0 | -10.3 | -0.18% | -13.7 to -6.9 |
| Group 32 | Group FD | Prevout CPU | 19.975 | 21.760 | +1.785 | +8.94% | +0.040 to +3.530 |
| Group 32 | Group FD | Of which kernel | 5.410 | 5.930 | +0.520 | +9.61% | +0.080 to +0.960 |
| Group 32 | Group FD | Script CPU | 99.330 | 101.935 | +2.605 | +2.62% | +1.810 to +3.400 |
| Group 32 | Group FD | HTTP CPU | 42.760 | 43.900 | +1.140 | +2.67% | +0.630 to +1.650 |
| Group 32 | Group FD | Voluntary prevout switches | 52,656.5 | 51,662.5 | -994.0 | -1.89% | -1,206.0 to -782.0 |
| Group 32 | Group FD | FDs | 20.0 | 354.0 | +334.0 | +1670.00% | +334.0 to +334.0 |
| Group 32 | Group FD | Table FDs | 0.0 | 334.0 | +334.0 | — | +334.0 to +334.0 |
| Group 32 | Group FD | Snapshot FDs | 0.0 | 330.0 | +330.0 | — | +330.0 to +330.0 |
| Master | Bounded FD | Wall | 49.488 | 54.662 | +5.174 | +10.46% | +4.712 to +5.636 |
| Master | Bounded FD | Connect | 37.041 | 39.597 | +2.556 | +6.90% | +2.475 to +2.637 |
| Master | Bounded FD | Input checks | 33.485 | 35.893 | +2.408 | +7.19% | +2.263 to +2.553 |
| Master | Bounded FD | CPU | 140.705 | 165.330 | +24.625 | +17.50% | +24.000 to +25.250 |
| Master | Bounded FD | Kernel | 2.705 | 9.425 | +6.720 | +248.43% | +6.470 to +6.970 |
| Master | Bounded FD | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3372 to -6.3372 |
| Master | Bounded FD | Requests | 4,441.5 | 489,376.0 | +484,934.5 | +10918.26% | +484,772.0 to +485,097.0 |
| Master | Bounded FD | Peak MiB | 11,448.4 | 5,663.5 | -5,784.9 | -50.53% | -5,788.2 to -5,781.7 |
| Master | Bounded FD | Prevout CPU | 10.930 | 20.310 | +9.380 | +85.82% | +8.930 to +9.830 |
| Master | Bounded FD | Of which kernel | 1.730 | 5.720 | +3.990 | +230.64% | +3.930 to +4.050 |
| Master | Bounded FD | Script CPU | 87.875 | 101.190 | +13.315 | +15.15% | +12.620 to +14.010 |
| Master | Bounded FD | HTTP CPU | 41.495 | 43.350 | +1.855 | +4.47% | +1.470 to +2.240 |
| Master | Bounded FD | Voluntary prevout switches | 4,152.5 | 52,344.5 | +48,192.0 | +1160.55% | +47,989.0 to +48,395.0 |
| Master | Bounded FD | FDs | 20.0 | 84.0 | +64.0 | +320.00% | +64.0 to +64.0 |
| Master | Bounded FD | Table FDs | 0.0 | 64.0 | +64.0 | — | +64.0 to +64.0 |
| Master | Bounded FD | Snapshot FDs | 0.0 | 60.0 | +60.0 | — | +60.0 to +60.0 |
| Group 32 | Bounded FD | Wall | 54.214 | 54.662 | +0.447 | +0.83% | +0.090 to +0.805 |
| Group 32 | Bounded FD | Connect | 39.186 | 39.597 | +0.411 | +1.05% | +0.091 to +0.732 |
| Group 32 | Bounded FD | Input checks | 35.382 | 35.893 | +0.511 | +1.45% | +0.294 to +0.729 |
| Group 32 | Bounded FD | CPU | 162.555 | 165.330 | +2.775 | +1.71% | +1.990 to +3.560 |
| Group 32 | Bounded FD | Kernel | 9.010 | 9.425 | +0.415 | +4.61% | +0.200 to +0.630 |
| Group 32 | Bounded FD | Read GB | 5.0240 | 5.0240 | -0.0000 | -0.00% | -0.0000 to -0.0000 |
| Group 32 | Bounded FD | Requests | 489,407.0 | 489,376.0 | -31.0 | -0.01% | -105.0 to +43.0 |
| Group 32 | Bounded FD | Peak MiB | 5,671.3 | 5,663.5 | -7.8 | -0.14% | -14.8 to -0.8 |
| Group 32 | Bounded FD | Prevout CPU | 19.975 | 20.310 | +0.335 | +1.68% | -0.640 to +1.310 |
| Group 32 | Bounded FD | Of which kernel | 5.410 | 5.720 | +0.310 | +5.73% | +0.020 to +0.600 |
| Group 32 | Bounded FD | Script CPU | 99.330 | 101.190 | +1.860 | +1.87% | +1.570 to +2.150 |
| Group 32 | Bounded FD | HTTP CPU | 42.760 | 43.350 | +0.590 | +1.38% | +0.470 to +0.710 |
| Group 32 | Bounded FD | Voluntary prevout switches | 52,656.5 | 52,344.5 | -312.0 | -0.59% | -533.0 to -91.0 |
| Group 32 | Bounded FD | FDs | 20.0 | 84.0 | +64.0 | +320.00% | +64.0 to +64.0 |
| Group 32 | Bounded FD | Table FDs | 0.0 | 64.0 | +64.0 | — | +64.0 to +64.0 |
| Group 32 | Bounded FD | Snapshot FDs | 0.0 | 60.0 | +60.0 | — | +60.0 to +60.0 |
| Group FD | Bounded FD | Wall | 56.089 | 54.662 | -1.428 | -2.55% | -1.850 to -1.006 |
| Group FD | Bounded FD | Connect | 40.448 | 39.597 | -0.851 | -2.10% | -1.367 to -0.336 |
| Group FD | Bounded FD | Input checks | 36.651 | 35.893 | -0.757 | -2.07% | -1.355 to -0.160 |
| Group FD | Bounded FD | CPU | 168.095 | 165.330 | -2.765 | -1.64% | -5.050 to -0.480 |
| Group FD | Bounded FD | Kernel | 9.980 | 9.425 | -0.555 | -5.56% | -0.980 to -0.130 |
| Group FD | Bounded FD | Read GB | 5.0243 | 5.0240 | -0.0003 | -0.01% | -0.0006 to +0.0000 |
| Group FD | Bounded FD | Requests | 489,383.5 | 489,376.0 | -7.5 | -0.00% | -25.0 to +10.0 |
| Group FD | Bounded FD | Peak MiB | 5,661.0 | 5,663.5 | +2.5 | +0.04% | -1.0 to +6.0 |
| Group FD | Bounded FD | Prevout CPU | 21.760 | 20.310 | -1.450 | -6.66% | -2.220 to -0.680 |
| Group FD | Bounded FD | Of which kernel | 5.930 | 5.720 | -0.210 | -3.54% | -0.360 to -0.060 |
| Group FD | Bounded FD | Script CPU | 101.935 | 101.190 | -0.745 | -0.73% | -1.830 to +0.340 |
| Group FD | Bounded FD | HTTP CPU | 43.900 | 43.350 | -0.550 | -1.25% | -0.940 to -0.160 |
| Group FD | Bounded FD | Voluntary prevout switches | 51,662.5 | 52,344.5 | +682.0 | +1.32% | +673.0 to +691.0 |
| Group FD | Bounded FD | FDs | 354.0 | 84.0 | -270.0 | -76.27% | -270.0 to -270.0 |
| Group FD | Bounded FD | Table FDs | 334.0 | 64.0 | -270.0 | -80.84% | -270.0 to -270.0 |
| Group FD | Bounded FD | Snapshot FDs | 330.0 | 60.0 | -270.0 | -81.82% | -270.0 to -270.0 |

## 288 blocks · same settings with a 256 descriptor limit

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 51.323 | 38.989 | 35.468 | 147.955 | 2.795 | 11.3612 | 4,487.0 | 11,457.5 |
| Group 32 | 58.635 | 42.502 | 38.537 | 175.335 | 9.960 | 5.0240 | 489,425.0 | 5,671.1 |
| Group FD | 56.626 | 41.156 | 37.425 | 171.610 | 9.655 | 5.0240 | 489,345.0 | 5,673.2 |
| Bounded FD | 54.534 | 39.709 | 36.071 | 165.210 | 9.425 | 5.0240 | 489,551.5 | 5,668.6 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| three | Group 32 | 58.327 | 42.294 | 38.558 | 175.370 | 9.920 | 5.0240 | 489,388 | 5,665.6 |
| three | Master | 50.883 | 38.892 | 35.442 | 146.690 | 2.710 | 11.3612 | 4,622 | 11,450.4 |
| three | Group FD | 56.617 | 40.925 | 37.117 | 170.290 | 9.460 | 5.0240 | 489,351 | 5,662.3 |
| three | Bounded FD | 53.795 | 39.051 | 35.527 | 163.320 | 9.600 | 5.0240 | 489,477 | 5,667.0 |
| four | Bounded FD | 55.274 | 40.368 | 36.615 | 167.100 | 9.250 | 5.0240 | 489,626 | 5,670.2 |
| four | Group FD | 56.636 | 41.388 | 37.734 | 172.930 | 9.850 | 5.0240 | 489,339 | 5,684.1 |
| four | Master | 51.762 | 39.087 | 35.494 | 149.220 | 2.880 | 11.3612 | 4,352 | 11,464.6 |
| four | Group 32 | 58.943 | 42.710 | 38.515 | 175.300 | 10.000 | 5.0240 | 489,462 | 5,676.5 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % | FDs | Table FDs | Snapshot FDs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| three | Group 32 | 21.640 | 5.890 | 107.430 | 45.790 | 52,010 | 329 | 820,674 | 44.21 | 20 | 0 | 0 |
| three | Master | 11.980 | 1.700 | 92.220 | 42.020 | 4,041 | 2,215 | 438,536 | 100.00 | 20 | 0 | 0 |
| three | Group FD | 21.230 | 5.800 | 104.440 | 44.120 | 51,934 | 329 | 814,794 | 44.21 | 71 | 51 | 47 |
| three | Bounded FD | 19.720 | 5.770 | 100.410 | 42.740 | 51,583 | 330 | 819,508 | 44.21 | 32 | 12 | 8 |
| four | Bounded FD | 20.670 | 5.470 | 102.570 | 43.380 | 52,194 | 330 | 828,264 | 44.21 | 32 | 12 | 8 |
| four | Group FD | 20.780 | 6.160 | 106.870 | 44.750 | 52,071 | 330 | 801,095 | 44.21 | 71 | 51 | 47 |
| four | Master | 11.630 | 1.810 | 93.590 | 43.560 | 4,195 | 2,223 | 444,807 | 100.00 | 20 | 0 | 0 |
| four | Group 32 | 23.330 | 6.100 | 106.560 | 44.930 | 50,171 | 329 | 806,953 | 44.21 | 20 | 0 | 0 |

### Launch and deferred work

| Order | Build | Launch | Stop | Start + validation | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| three | Group 32 | 7.074 | 2.723 | 65.401 | 182.45 | 5.0283 | 489,413 | 91.299 | 1 | 5 |
| three | Master | 6.606 | 2.572 | 57.489 | 153.26 | 11.3816 | 4,807 | 91.299 | 1 | 5 |
| three | Group FD | 6.215 | 2.873 | 62.833 | 176.53 | 5.0282 | 489,355 | 91.299 | 1 | 5 |
| three | Bounded FD | 6.696 | 3.126 | 60.491 | 169.99 | 5.0283 | 489,482 | 91.299 | 1 | 5 |
| four | Bounded FD | 7.701 | 3.074 | 62.975 | 174.84 | 5.0282 | 489,658 | 91.299 | 1 | 5 |
| four | Group FD | 6.936 | 3.030 | 63.572 | 179.92 | 5.0284 | 489,358 | 91.299 | 1 | 5 |
| four | Master | 7.606 | 2.324 | 59.368 | 156.83 | 11.3738 | 4,358 | 91.299 | 1 | 5 |
| four | Group 32 | 8.091 | 2.973 | 67.034 | 183.39 | 5.0282 | 489,465 | 91.299 | 1 | 5 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Group 32 | Wall | 51.323 | 58.635 | +7.313 | +14.25% | +7.181 to +7.444 |
| Master | Group 32 | Connect | 38.989 | 42.502 | +3.513 | +9.01% | +3.402 to +3.624 |
| Master | Group 32 | Input checks | 35.468 | 38.537 | +3.069 | +8.65% | +3.021 to +3.116 |
| Master | Group 32 | CPU | 147.955 | 175.335 | +27.380 | +18.51% | +26.080 to +28.680 |
| Master | Group 32 | Kernel | 2.795 | 9.960 | +7.165 | +256.35% | +7.120 to +7.210 |
| Master | Group 32 | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3373 to -6.3372 |
| Master | Group 32 | Requests | 4,487.0 | 489,425.0 | +484,938.0 | +10807.62% | +484,766.0 to +485,110.0 |
| Master | Group 32 | Peak MiB | 11,457.5 | 5,671.1 | -5,786.4 | -50.50% | -5,788.1 to -5,784.7 |
| Master | Group 32 | Prevout CPU | 11.805 | 22.485 | +10.680 | +90.47% | +9.660 to +11.700 |
| Master | Group 32 | Of which kernel | 1.755 | 5.995 | +4.240 | +241.60% | +4.190 to +4.290 |
| Master | Group 32 | Script CPU | 92.905 | 106.995 | +14.090 | +15.17% | +12.970 to +15.210 |
| Master | Group 32 | HTTP CPU | 42.790 | 45.360 | +2.570 | +6.01% | +1.370 to +3.770 |
| Master | Group 32 | Voluntary prevout switches | 4,118.0 | 51,090.5 | +46,972.5 | +1140.66% | +45,976.0 to +47,969.0 |
| Master | Group 32 | FDs | 20.0 | 20.0 | +0.0 | +0.00% | +0.0 to +0.0 |
| Master | Group 32 | Table FDs | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Group 32 | Snapshot FDs | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Group FD | Wall | 51.323 | 56.626 | +5.304 | +10.33% | +4.874 to +5.734 |
| Master | Group FD | Connect | 38.989 | 41.156 | +2.167 | +5.56% | +2.033 to +2.301 |
| Master | Group FD | Input checks | 35.468 | 37.425 | +1.957 | +5.52% | +1.675 to +2.240 |
| Master | Group FD | CPU | 147.955 | 171.610 | +23.655 | +15.99% | +23.600 to +23.710 |
| Master | Group FD | Kernel | 2.795 | 9.655 | +6.860 | +245.44% | +6.750 to +6.970 |
| Master | Group FD | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3373 to -6.3372 |
| Master | Group FD | Requests | 4,487.0 | 489,345.0 | +484,858.0 | +10805.84% | +484,729.0 to +484,987.0 |
| Master | Group FD | Peak MiB | 11,457.5 | 5,673.2 | -5,784.3 | -50.48% | -5,788.1 to -5,780.5 |
| Master | Group FD | Prevout CPU | 11.805 | 21.005 | +9.200 | +77.93% | +9.150 to +9.250 |
| Master | Group FD | Of which kernel | 1.755 | 5.980 | +4.225 | +240.74% | +4.100 to +4.350 |
| Master | Group FD | Script CPU | 92.905 | 105.655 | +12.750 | +13.72% | +12.220 to +13.280 |
| Master | Group FD | HTTP CPU | 42.790 | 44.435 | +1.645 | +3.84% | +1.190 to +2.100 |
| Master | Group FD | Voluntary prevout switches | 4,118.0 | 52,002.5 | +47,884.5 | +1162.81% | +47,876.0 to +47,893.0 |
| Master | Group FD | FDs | 20.0 | 71.0 | +51.0 | +255.00% | +51.0 to +51.0 |
| Master | Group FD | Table FDs | 0.0 | 51.0 | +51.0 | — | +51.0 to +51.0 |
| Master | Group FD | Snapshot FDs | 0.0 | 47.0 | +47.0 | — | +47.0 to +47.0 |
| Group 32 | Group FD | Wall | 58.635 | 56.626 | -2.009 | -3.43% | -2.307 to -1.710 |
| Group 32 | Group FD | Connect | 42.502 | 41.156 | -1.346 | -3.17% | -1.369 to -1.322 |
| Group 32 | Group FD | Input checks | 38.537 | 37.425 | -1.111 | -2.88% | -1.442 to -0.781 |
| Group 32 | Group FD | CPU | 175.335 | 171.610 | -3.725 | -2.12% | -5.080 to -2.370 |
| Group 32 | Group FD | Kernel | 9.960 | 9.655 | -0.305 | -3.06% | -0.460 to -0.150 |
| Group 32 | Group FD | Read GB | 5.0240 | 5.0240 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Group 32 | Group FD | Requests | 489,425.0 | 489,345.0 | -80.0 | -0.02% | -123.0 to -37.0 |
| Group 32 | Group FD | Peak MiB | 5,671.1 | 5,673.2 | +2.1 | +0.04% | -3.3 to +7.6 |
| Group 32 | Group FD | Prevout CPU | 22.485 | 21.005 | -1.480 | -6.58% | -2.550 to -0.410 |
| Group 32 | Group FD | Of which kernel | 5.995 | 5.980 | -0.015 | -0.25% | -0.090 to +0.060 |
| Group 32 | Group FD | Script CPU | 106.995 | 105.655 | -1.340 | -1.25% | -2.990 to +0.310 |
| Group 32 | Group FD | HTTP CPU | 45.360 | 44.435 | -0.925 | -2.04% | -1.670 to -0.180 |
| Group 32 | Group FD | Voluntary prevout switches | 51,090.5 | 52,002.5 | +912.0 | +1.79% | -76.0 to +1,900.0 |
| Group 32 | Group FD | FDs | 20.0 | 71.0 | +51.0 | +255.00% | +51.0 to +51.0 |
| Group 32 | Group FD | Table FDs | 0.0 | 51.0 | +51.0 | — | +51.0 to +51.0 |
| Group 32 | Group FD | Snapshot FDs | 0.0 | 47.0 | +47.0 | — | +47.0 to +47.0 |
| Master | Bounded FD | Wall | 51.323 | 54.534 | +3.212 | +6.26% | +2.912 to +3.512 |
| Master | Bounded FD | Connect | 38.989 | 39.709 | +0.720 | +1.85% | +0.158 to +1.281 |
| Master | Bounded FD | Input checks | 35.468 | 36.071 | +0.602 | +1.70% | +0.085 to +1.120 |
| Master | Bounded FD | CPU | 147.955 | 165.210 | +17.255 | +11.66% | +16.630 to +17.880 |
| Master | Bounded FD | Kernel | 2.795 | 9.425 | +6.630 | +237.21% | +6.370 to +6.890 |
| Master | Bounded FD | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3373 to -6.3372 |
| Master | Bounded FD | Requests | 4,487.0 | 489,551.5 | +485,064.5 | +10810.44% | +484,855.0 to +485,274.0 |
| Master | Bounded FD | Peak MiB | 11,457.5 | 5,668.6 | -5,788.9 | -50.52% | -5,794.4 to -5,783.4 |
| Master | Bounded FD | Prevout CPU | 11.805 | 20.195 | +8.390 | +71.07% | +7.740 to +9.040 |
| Master | Bounded FD | Of which kernel | 1.755 | 5.620 | +3.865 | +220.23% | +3.660 to +4.070 |
| Master | Bounded FD | Script CPU | 92.905 | 101.490 | +8.585 | +9.24% | +8.190 to +8.980 |
| Master | Bounded FD | HTTP CPU | 42.790 | 43.060 | +0.270 | +0.63% | -0.180 to +0.720 |
| Master | Bounded FD | Voluntary prevout switches | 4,118.0 | 51,888.5 | +47,770.5 | +1160.04% | +47,542.0 to +47,999.0 |
| Master | Bounded FD | FDs | 20.0 | 32.0 | +12.0 | +60.00% | +12.0 to +12.0 |
| Master | Bounded FD | Table FDs | 0.0 | 12.0 | +12.0 | — | +12.0 to +12.0 |
| Master | Bounded FD | Snapshot FDs | 0.0 | 8.0 | +8.0 | — | +8.0 to +8.0 |
| Group 32 | Bounded FD | Wall | 58.635 | 54.534 | -4.101 | -6.99% | -4.533 to -3.669 |
| Group 32 | Bounded FD | Connect | 42.502 | 39.709 | -2.793 | -6.57% | -3.244 to -2.342 |
| Group 32 | Bounded FD | Input checks | 38.537 | 36.071 | -2.466 | -6.40% | -3.032 to -1.901 |
| Group 32 | Bounded FD | CPU | 175.335 | 165.210 | -10.125 | -5.77% | -12.050 to -8.200 |
| Group 32 | Bounded FD | Kernel | 9.960 | 9.425 | -0.535 | -5.37% | -0.750 to -0.320 |
| Group 32 | Bounded FD | Read GB | 5.0240 | 5.0240 | +0.0000 | +0.00% | -0.0000 to +0.0000 |
| Group 32 | Bounded FD | Requests | 489,425.0 | 489,551.5 | +126.5 | +0.03% | +89.0 to +164.0 |
| Group 32 | Bounded FD | Peak MiB | 5,671.1 | 5,668.6 | -2.5 | -0.04% | -6.3 to +1.4 |
| Group 32 | Bounded FD | Prevout CPU | 22.485 | 20.195 | -2.290 | -10.18% | -2.660 to -1.920 |
| Group 32 | Bounded FD | Of which kernel | 5.995 | 5.620 | -0.375 | -6.26% | -0.630 to -0.120 |
| Group 32 | Bounded FD | Script CPU | 106.995 | 101.490 | -5.505 | -5.15% | -7.020 to -3.990 |
| Group 32 | Bounded FD | HTTP CPU | 45.360 | 43.060 | -2.300 | -5.07% | -3.050 to -1.550 |
| Group 32 | Bounded FD | Voluntary prevout switches | 51,090.5 | 51,888.5 | +798.0 | +1.56% | -427.0 to +2,023.0 |
| Group 32 | Bounded FD | FDs | 20.0 | 32.0 | +12.0 | +60.00% | +12.0 to +12.0 |
| Group 32 | Bounded FD | Table FDs | 0.0 | 12.0 | +12.0 | — | +12.0 to +12.0 |
| Group 32 | Bounded FD | Snapshot FDs | 0.0 | 8.0 | +8.0 | — | +8.0 to +8.0 |
| Group FD | Bounded FD | Wall | 56.626 | 54.534 | -2.092 | -3.69% | -2.823 to -1.362 |
| Group FD | Bounded FD | Connect | 41.156 | 39.709 | -1.447 | -3.52% | -1.874 to -1.020 |
| Group FD | Bounded FD | Input checks | 37.425 | 36.071 | -1.355 | -3.62% | -1.590 to -1.119 |
| Group FD | Bounded FD | CPU | 171.610 | 165.210 | -6.400 | -3.73% | -6.970 to -5.830 |
| Group FD | Bounded FD | Kernel | 9.655 | 9.425 | -0.230 | -2.38% | -0.600 to +0.140 |
| Group FD | Bounded FD | Read GB | 5.0240 | 5.0240 | +0.0000 | +0.00% | -0.0000 to +0.0000 |
| Group FD | Bounded FD | Requests | 489,345.0 | 489,551.5 | +206.5 | +0.04% | +126.0 to +287.0 |
| Group FD | Bounded FD | Peak MiB | 5,673.2 | 5,668.6 | -4.6 | -0.08% | -13.9 to +4.7 |
| Group FD | Bounded FD | Prevout CPU | 21.005 | 20.195 | -0.810 | -3.86% | -1.510 to -0.110 |
| Group FD | Bounded FD | Of which kernel | 5.980 | 5.620 | -0.360 | -6.02% | -0.690 to -0.030 |
| Group FD | Bounded FD | Script CPU | 105.655 | 101.490 | -4.165 | -3.94% | -4.300 to -4.030 |
| Group FD | Bounded FD | HTTP CPU | 44.435 | 43.060 | -1.375 | -3.09% | -1.380 to -1.370 |
| Group FD | Bounded FD | Voluntary prevout switches | 52,002.5 | 51,888.5 | -114.0 | -0.22% | -351.0 to +123.0 |
| Group FD | Bounded FD | FDs | 71.0 | 32.0 | -39.0 | -54.93% | -39.0 to -39.0 |
| Group FD | Bounded FD | Table FDs | 51.0 | 12.0 | -39.0 | -76.47% | -39.0 to -39.0 |
| Group FD | Bounded FD | Snapshot FDs | 47.0 | 8.0 | -39.0 | -82.98% | -39.0 to -39.0 |

## 36 blocks under memory pressure · 8 lookup workers and -par=3

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 60.955 | 58.523 | 58.026 | 117.170 | 87.225 | 196.9444 | 767,174.5 | 1,109.2 |
| Group 32 | 11.004 | 8.185 | 7.674 | 29.115 | 3.080 | 2.0239 | 80,976.0 | 2,093.5 |
| Group FD | 10.547 | 8.072 | 7.450 | 27.980 | 2.820 | 2.0239 | 81,459.5 | 2,094.3 |
| Bounded FD | 9.599 | 7.234 | 6.733 | 24.395 | 2.245 | 2.0239 | 81,059.5 | 2,092.5 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| five | Master | 59.743 | 57.358 | 56.846 | 111.460 | 81.120 | 196.0816 | 781,484 | 1,116.4 |
| five | Group FD | 11.589 | 8.995 | 8.235 | 32.010 | 3.610 | 2.0239 | 81,898 | 2,094.9 |
| five | Bounded FD | 10.027 | 7.626 | 7.014 | 25.190 | 2.230 | 2.0239 | 81,280 | 2,092.5 |
| five | Group 32 | 9.209 | 6.606 | 6.223 | 23.340 | 2.370 | 2.0239 | 81,043 | 2,092.6 |
| six | Group 32 | 12.799 | 9.763 | 9.124 | 34.890 | 3.790 | 2.0239 | 80,909 | 2,094.4 |
| six | Bounded FD | 9.171 | 6.841 | 6.452 | 23.600 | 2.260 | 2.0239 | 80,839 | 2,092.5 |
| six | Group FD | 9.505 | 7.149 | 6.665 | 23.950 | 2.030 | 2.0239 | 81,021 | 2,093.7 |
| six | Master | 62.166 | 59.688 | 59.206 | 122.880 | 93.330 | 197.8072 | 752,865 | 1,102.0 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % | FDs | Table FDs | Snapshot FDs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| five | Master | 88.250 | 79.890 | 17.240 | 5.630 | 58,201 | 51,328 | 245,355 | 67.43 | 20 | 0 | 0 |
| five | Group FD | 11.050 | 2.500 | 11.900 | 8.740 | 6,949 | 329 | 187,263 | 17.83 | 354 | 334 | 330 |
| five | Bounded FD | 4.500 | 1.330 | 12.120 | 8.310 | 7,532 | 330 | 186,596 | 17.83 | 84 | 64 | 60 |
| five | Group 32 | 4.930 | 1.170 | 10.840 | 7.290 | 7,151 | 330 | 185,866 | 17.83 | 20 | 0 | 0 |
| six | Group 32 | 10.990 | 2.670 | 13.560 | 10.000 | 6,271 | 330 | 186,523 | 17.83 | 20 | 0 | 0 |
| six | Bounded FD | 4.460 | 1.210 | 11.490 | 7.390 | 7,116 | 330 | 186,744 | 17.83 | 84 | 64 | 60 |
| six | Group FD | 4.970 | 1.350 | 11.080 | 7.590 | 7,526 | 329 | 186,669 | 17.83 | 354 | 334 | 330 |
| six | Master | 100.820 | 92.080 | 16.770 | 4.950 | 56,778 | 51,542 | 252,517 | 67.30 | 20 | 0 | 0 |

### Launch and deferred work

| Order | Build | Launch | Stop | Start + validation | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| five | Master | 10.100 | 0.717 | 69.844 | 121.83 | 196.2385 | 782,103 | 22.432 | 1 | 5 |
| five | Group FD | 11.892 | 0.727 | 23.480 | 44.26 | 2.1567 | 82,107 | 22.432 | 1 | 5 |
| five | Bounded FD | 15.733 | 1.621 | 25.759 | 41.97 | 2.0826 | 84,245 | 22.432 | 1 | 5 |
| five | Group 32 | 9.003 | 0.817 | 18.212 | 32.42 | 2.0281 | 81,048 | 22.432 | 1 | 5 |
| six | Group 32 | 12.145 | 1.763 | 24.944 | 47.79 | 2.1635 | 81,540 | 22.432 | 1 | 5 |
| six | Bounded FD | 7.349 | 1.180 | 16.520 | 30.96 | 2.0281 | 80,853 | 22.432 | 1 | 5 |
| six | Group FD | 11.840 | 0.718 | 21.345 | 36.51 | 2.1684 | 81,852 | 22.432 | 1 | 5 |
| six | Master | 8.776 | 0.566 | 70.943 | 131.75 | 197.8198 | 752,938 | 22.432 | 1 | 5 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Group 32 | Wall | 60.955 | 11.004 | -49.951 | -81.95% | -50.534 to -49.367 |
| Master | Group 32 | Connect | 58.523 | 8.185 | -50.338 | -86.01% | -50.752 to -49.925 |
| Master | Group 32 | Input checks | 58.026 | 7.674 | -50.352 | -86.78% | -50.623 to -50.082 |
| Master | Group 32 | CPU | 117.170 | 29.115 | -88.055 | -75.15% | -88.120 to -87.990 |
| Master | Group 32 | Kernel | 87.225 | 3.080 | -84.145 | -96.47% | -89.540 to -78.750 |
| Master | Group 32 | Read GB | 196.9444 | 2.0239 | -194.9205 | -98.97% | -195.7833 to -194.0577 |
| Master | Group 32 | Requests | 767,174.5 | 80,976.0 | -686,198.5 | -89.44% | -700,441.0 to -671,956.0 |
| Master | Group 32 | Peak MiB | 1,109.2 | 2,093.5 | +984.3 | +88.74% | +976.1 to +992.4 |
| Master | Group 32 | Prevout CPU | 94.535 | 7.960 | -86.575 | -91.58% | -89.830 to -83.320 |
| Master | Group 32 | Of which kernel | 85.985 | 1.920 | -84.065 | -97.77% | -89.410 to -78.720 |
| Master | Group 32 | Script CPU | 17.005 | 12.200 | -4.805 | -28.26% | -6.400 to -3.210 |
| Master | Group 32 | HTTP CPU | 5.290 | 8.645 | +3.355 | +63.42% | +1.660 to +5.050 |
| Master | Group 32 | Voluntary prevout switches | 57,489.5 | 6,711.0 | -50,778.5 | -88.33% | -51,050.0 to -50,507.0 |
| Master | Group 32 | FDs | 20.0 | 20.0 | +0.0 | +0.00% | +0.0 to +0.0 |
| Master | Group 32 | Table FDs | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Group 32 | Snapshot FDs | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Group FD | Wall | 60.955 | 10.547 | -50.408 | -82.70% | -52.661 to -48.154 |
| Master | Group FD | Connect | 58.523 | 8.072 | -50.451 | -86.21% | -52.538 to -48.363 |
| Master | Group FD | Input checks | 58.026 | 7.450 | -50.576 | -87.16% | -52.541 to -48.611 |
| Master | Group FD | CPU | 117.170 | 27.980 | -89.190 | -76.12% | -98.930 to -79.450 |
| Master | Group FD | Kernel | 87.225 | 2.820 | -84.405 | -96.77% | -91.300 to -77.510 |
| Master | Group FD | Read GB | 196.9444 | 2.0239 | -194.9205 | -98.97% | -195.7833 to -194.0577 |
| Master | Group FD | Requests | 767,174.5 | 81,459.5 | -685,715.0 | -89.38% | -699,586.0 to -671,844.0 |
| Master | Group FD | Peak MiB | 1,109.2 | 2,094.3 | +985.1 | +88.82% | +978.5 to +991.8 |
| Master | Group FD | Prevout CPU | 94.535 | 8.010 | -86.525 | -91.53% | -95.850 to -77.200 |
| Master | Group FD | Of which kernel | 85.985 | 1.925 | -84.060 | -97.76% | -90.730 to -77.390 |
| Master | Group FD | Script CPU | 17.005 | 11.490 | -5.515 | -32.43% | -5.690 to -5.340 |
| Master | Group FD | HTTP CPU | 5.290 | 8.165 | +2.875 | +54.35% | +2.640 to +3.110 |
| Master | Group FD | Voluntary prevout switches | 57,489.5 | 7,237.5 | -50,252.0 | -87.41% | -51,252.0 to -49,252.0 |
| Master | Group FD | FDs | 20.0 | 354.0 | +334.0 | +1670.00% | +334.0 to +334.0 |
| Master | Group FD | Table FDs | 0.0 | 334.0 | +334.0 | — | +334.0 to +334.0 |
| Master | Group FD | Snapshot FDs | 0.0 | 330.0 | +330.0 | — | +330.0 to +330.0 |
| Group 32 | Group FD | Wall | 11.004 | 10.547 | -0.457 | -4.16% | -3.294 to +2.379 |
| Group 32 | Group FD | Connect | 8.185 | 8.072 | -0.112 | -1.37% | -2.614 to +2.389 |
| Group 32 | Group FD | Input checks | 7.674 | 7.450 | -0.224 | -2.91% | -2.460 to +2.012 |
| Group 32 | Group FD | CPU | 29.115 | 27.980 | -1.135 | -3.90% | -10.940 to +8.670 |
| Group 32 | Group FD | Kernel | 3.080 | 2.820 | -0.260 | -8.44% | -1.760 to +1.240 |
| Group 32 | Group FD | Read GB | 2.0239 | 2.0239 | -0.0000 | -0.00% | -0.0000 to +0.0000 |
| Group 32 | Group FD | Requests | 80,976.0 | 81,459.5 | +483.5 | +0.60% | +112.0 to +855.0 |
| Group 32 | Group FD | Peak MiB | 2,093.5 | 2,094.3 | +0.8 | +0.04% | -0.7 to +2.4 |
| Group 32 | Group FD | Prevout CPU | 7.960 | 8.010 | +0.050 | +0.63% | -6.020 to +6.120 |
| Group 32 | Group FD | Of which kernel | 1.920 | 1.925 | +0.005 | +0.26% | -1.320 to +1.330 |
| Group 32 | Group FD | Script CPU | 12.200 | 11.490 | -0.710 | -5.82% | -2.480 to +1.060 |
| Group 32 | Group FD | HTTP CPU | 8.645 | 8.165 | -0.480 | -5.55% | -2.410 to +1.450 |
| Group 32 | Group FD | Voluntary prevout switches | 6,711.0 | 7,237.5 | +526.5 | +7.85% | -202.0 to +1,255.0 |
| Group 32 | Group FD | FDs | 20.0 | 354.0 | +334.0 | +1670.00% | +334.0 to +334.0 |
| Group 32 | Group FD | Table FDs | 0.0 | 334.0 | +334.0 | — | +334.0 to +334.0 |
| Group 32 | Group FD | Snapshot FDs | 0.0 | 330.0 | +330.0 | — | +330.0 to +330.0 |
| Master | Bounded FD | Wall | 60.955 | 9.599 | -51.356 | -84.25% | -52.995 to -49.716 |
| Master | Bounded FD | Connect | 58.523 | 7.234 | -51.289 | -87.64% | -52.846 to -49.732 |
| Master | Bounded FD | Input checks | 58.026 | 6.733 | -51.293 | -88.40% | -52.754 to -49.832 |
| Master | Bounded FD | CPU | 117.170 | 24.395 | -92.775 | -79.18% | -99.280 to -86.270 |
| Master | Bounded FD | Kernel | 87.225 | 2.245 | -84.980 | -97.43% | -91.070 to -78.890 |
| Master | Bounded FD | Read GB | 196.9444 | 2.0239 | -194.9205 | -98.97% | -195.7833 to -194.0577 |
| Master | Bounded FD | Requests | 767,174.5 | 81,059.5 | -686,115.0 | -89.43% | -700,204.0 to -672,026.0 |
| Master | Bounded FD | Peak MiB | 1,109.2 | 2,092.5 | +983.3 | +88.65% | +976.1 to +990.6 |
| Master | Bounded FD | Prevout CPU | 94.535 | 4.480 | -90.055 | -95.26% | -96.360 to -83.750 |
| Master | Bounded FD | Of which kernel | 85.985 | 1.270 | -84.715 | -98.52% | -90.870 to -78.560 |
| Master | Bounded FD | Script CPU | 17.005 | 11.805 | -5.200 | -30.58% | -5.280 to -5.120 |
| Master | Bounded FD | HTTP CPU | 5.290 | 7.850 | +2.560 | +48.39% | +2.440 to +2.680 |
| Master | Bounded FD | Voluntary prevout switches | 57,489.5 | 7,324.0 | -50,165.5 | -87.26% | -50,669.0 to -49,662.0 |
| Master | Bounded FD | FDs | 20.0 | 84.0 | +64.0 | +320.00% | +64.0 to +64.0 |
| Master | Bounded FD | Table FDs | 0.0 | 64.0 | +64.0 | — | +64.0 to +64.0 |
| Master | Bounded FD | Snapshot FDs | 0.0 | 60.0 | +60.0 | — | +60.0 to +60.0 |
| Group 32 | Bounded FD | Wall | 11.004 | 9.599 | -1.405 | -12.77% | -3.628 to +0.818 |
| Group 32 | Bounded FD | Connect | 8.185 | 7.234 | -0.951 | -11.62% | -2.922 to +1.020 |
| Group 32 | Bounded FD | Input checks | 7.674 | 6.733 | -0.941 | -12.26% | -2.673 to +0.791 |
| Group 32 | Bounded FD | CPU | 29.115 | 24.395 | -4.720 | -16.21% | -11.290 to +1.850 |
| Group 32 | Bounded FD | Kernel | 3.080 | 2.245 | -0.835 | -27.11% | -1.530 to -0.140 |
| Group 32 | Bounded FD | Read GB | 2.0239 | 2.0239 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Group 32 | Bounded FD | Requests | 80,976.0 | 81,059.5 | +83.5 | +0.10% | -70.0 to +237.0 |
| Group 32 | Bounded FD | Peak MiB | 2,093.5 | 2,092.5 | -1.0 | -0.05% | -1.9 to -0.1 |
| Group 32 | Bounded FD | Prevout CPU | 7.960 | 4.480 | -3.480 | -43.72% | -6.530 to -0.430 |
| Group 32 | Bounded FD | Of which kernel | 1.920 | 1.270 | -0.650 | -33.85% | -1.460 to +0.160 |
| Group 32 | Bounded FD | Script CPU | 12.200 | 11.805 | -0.395 | -3.24% | -2.070 to +1.280 |
| Group 32 | Bounded FD | HTTP CPU | 8.645 | 7.850 | -0.795 | -9.20% | -2.610 to +1.020 |
| Group 32 | Bounded FD | Voluntary prevout switches | 6,711.0 | 7,324.0 | +613.0 | +9.13% | +381.0 to +845.0 |
| Group 32 | Bounded FD | FDs | 20.0 | 84.0 | +64.0 | +320.00% | +64.0 to +64.0 |
| Group 32 | Bounded FD | Table FDs | 0.0 | 64.0 | +64.0 | — | +64.0 to +64.0 |
| Group 32 | Bounded FD | Snapshot FDs | 0.0 | 60.0 | +60.0 | — | +60.0 to +60.0 |
| Group FD | Bounded FD | Wall | 10.547 | 9.599 | -0.948 | -8.99% | -1.562 to -0.334 |
| Group FD | Bounded FD | Connect | 8.072 | 7.234 | -0.839 | -10.39% | -1.369 to -0.308 |
| Group FD | Bounded FD | Input checks | 7.450 | 6.733 | -0.717 | -9.63% | -1.221 to -0.213 |
| Group FD | Bounded FD | CPU | 27.980 | 24.395 | -3.585 | -12.81% | -6.820 to -0.350 |
| Group FD | Bounded FD | Kernel | 2.820 | 2.245 | -0.575 | -20.39% | -1.380 to +0.230 |
| Group FD | Bounded FD | Read GB | 2.0239 | 2.0239 | +0.0000 | +0.00% | -0.0000 to +0.0000 |
| Group FD | Bounded FD | Requests | 81,459.5 | 81,059.5 | -400.0 | -0.49% | -618.0 to -182.0 |
| Group FD | Bounded FD | Peak MiB | 2,094.3 | 2,092.5 | -1.8 | -0.09% | -2.5 to -1.2 |
| Group FD | Bounded FD | Prevout CPU | 8.010 | 4.480 | -3.530 | -44.07% | -6.550 to -0.510 |
| Group FD | Bounded FD | Of which kernel | 1.925 | 1.270 | -0.655 | -34.03% | -1.170 to -0.140 |
| Group FD | Bounded FD | Script CPU | 11.490 | 11.805 | +0.315 | +2.74% | +0.220 to +0.410 |
| Group FD | Bounded FD | HTTP CPU | 8.165 | 7.850 | -0.315 | -3.86% | -0.430 to -0.200 |
| Group FD | Bounded FD | Voluntary prevout switches | 7,237.5 | 7,324.0 | +86.5 | +1.20% | -410.0 to +583.0 |
| Group FD | Bounded FD | FDs | 354.0 | 84.0 | -270.0 | -76.27% | -270.0 to -270.0 |
| Group FD | Bounded FD | Table FDs | 334.0 | 64.0 | -270.0 | -80.84% | -270.0 to -270.0 |
| Group FD | Bounded FD | Snapshot FDs | 330.0 | 60.0 | -270.0 | -81.82% | -270.0 to -270.0 |
