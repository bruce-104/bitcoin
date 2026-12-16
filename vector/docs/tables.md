# Native results by configuration

All times are seconds. Linux process read and write GB are decimal. Requests cover the entire virtual device. Each order uses a new node from the same file-verified mainnet state. Worker CPU comes from per-thread ticks. Connection and input verification timers come from Core’s benchmark log. Verification is nested within connection. Both are elapsed timers. The HTTP worker handles the RPC and validation work including some script checks.

See the [full ledger](../results/runs.csv), [medians and ranges](../results/medians.csv), [within-order comparisons](../results/paired.csv), [intervals](../results/periods.csv) and [individual blocks](../results/blocks.csv).

## 288 blocks · 4 lookup workers and -par=4 · three rotated orders

### Single live scan per build in the first order

| Order | Build | Scan s | Scan CPU | Scan GB | Scan requests | Missing spans | Joint s | Joint CPU | Joint GB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 77.727 | 78.080 | 0.0136 | 897 | 29 | 131.835 | 226.750 | 11.3749 |
| one | Group 32 | 84.562 | 80.170 | 6.3462 | 309,374 | 308,554 | 142.934 | 255.240 | 11.3702 |
| one | Group FD | 86.962 | 82.740 | 6.3458 | 309,381 | 308,551 | 143.675 | 250.570 | 11.3698 |

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 54.797 | 40.153 | 36.306 | 149.160 | 4.220 | 11.3612 | 5,073.0 | 11,460.6 |
| Group 32 | 56.908 | 41.180 | 36.844 | 169.710 | 9.950 | 5.0240 | 489,736.0 | 5,675.9 |
| Group FD | 56.713 | 41.242 | 36.202 | 167.830 | 9.690 | 5.0240 | 489,632.0 | 5,670.4 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 54.108 | 40.153 | 36.306 | 148.670 | 4.170 | 11.3612 | 5,150 | 11,467.4 |
| one | Group 32 | 58.372 | 42.674 | 38.150 | 175.070 | 10.190 | 5.0240 | 489,736 | 5,676.1 |
| one | Group FD | 56.713 | 41.242 | 36.202 | 167.830 | 9.690 | 5.0240 | 489,563 | 5,654.2 |
| two | Group 32 | 56.469 | 41.180 | 36.660 | 168.350 | 9.880 | 5.0240 | 489,846 | 5,675.9 |
| two | Group FD | 53.139 | 38.721 | 34.422 | 159.650 | 9.050 | 5.0240 | 489,850 | 5,679.8 |
| two | Master | 54.797 | 39.947 | 36.098 | 149.160 | 5.330 | 11.3613 | 5,073 | 11,460.6 |
| three | Group FD | 59.121 | 43.705 | 38.837 | 178.860 | 10.340 | 5.0240 | 489,632 | 5,670.4 |
| three | Master | 57.331 | 43.209 | 39.341 | 161.590 | 4.220 | 11.3612 | 4,870 | 11,450.5 |
| three | Group 32 | 56.908 | 40.904 | 36.844 | 169.710 | 9.950 | 5.0243 | 489,481 | 5,657.2 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % | FDs | Snapshot FDs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 15.390 | 1.800 | 90.000 | 42.830 | 3,987 | 2,209 | 440,965 | 100.00 | 20 | 0 |
| one | Group 32 | 24.800 | 6.200 | 103.640 | 46.150 | 51,401 | 330 | 812,722 | 44.21 | 20 | 0 |
| one | Group FD | 21.390 | 5.930 | 100.590 | 45.390 | 51,718 | 330 | 797,548 | 44.21 | 354 | 330 |
| two | Group 32 | 22.890 | 5.990 | 99.600 | 45.310 | 53,988 | 329 | 797,670 | 44.21 | 20 | 0 |
| two | Group FD | 19.980 | 5.390 | 96.520 | 42.690 | 53,012 | 329 | 806,648 | 44.21 | 354 | 330 |
| two | Master | 15.410 | 1.810 | 89.620 | 43.660 | 4,081 | 2,217 | 444,790 | 100.00 | 20 | 0 |
| three | Group FD | 25.730 | 6.630 | 105.480 | 47.040 | 51,663 | 329 | 816,330 | 44.21 | 354 | 330 |
| three | Master | 16.250 | 1.830 | 98.890 | 46.040 | 4,263 | 2,217 | 441,270 | 100.00 | 20 | 0 |
| three | Group 32 | 23.680 | 5.860 | 100.710 | 44.790 | 52,195 | 333 | 818,953 | 44.21 | 20 | 0 |

### Launch and deferred work

| Order | Build | Launch | Stop | Start + validation | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 9.328 | 0.673 | 63.436 | 158.00 | 11.3939 | 7,236 | 91.299 | 1 | 6 |
| one | Group 32 | 12.323 | 0.774 | 70.695 | 187.69 | 5.0307 | 799,325 | 91.299 | 1 | 6 |
| one | Group FD | 10.622 | 0.823 | 67.335 | 178.70 | 5.0289 | 799,035 | 91.299 | 1 | 6 |
| two | Group 32 | 9.770 | 2.873 | 66.239 | 178.42 | 5.0282 | 489,852 | 91.299 | 1 | 5 |
| two | Group FD | 8.998 | 2.773 | 62.137 | 168.80 | 5.0282 | 489,858 | 91.299 | 1 | 5 |
| two | Master | 8.249 | 2.726 | 63.045 | 157.48 | 11.3739 | 5,094 | 91.299 | 1 | 5 |
| three | Group FD | 10.470 | 3.334 | 69.591 | 189.57 | 5.0282 | 489,658 | 91.299 | 1 | 5 |
| three | Master | 8.516 | 2.976 | 65.847 | 170.16 | 11.3738 | 4,895 | 91.299 | 1 | 5 |
| three | Group 32 | 9.088 | 2.823 | 65.996 | 178.89 | 5.0285 | 489,486 | 91.299 | 1 | 5 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Group 32 | Wall | 54.797 | 56.908 | +2.111 | +3.85% | -0.423 to +4.265 |
| Master | Group 32 | Connect | 40.153 | 41.180 | +1.027 | +2.56% | -2.305 to +2.521 |
| Master | Group 32 | Input checks | 36.306 | 36.844 | +0.537 | +1.48% | -2.497 to +1.844 |
| Master | Group 32 | CPU | 149.160 | 169.710 | +20.550 | +13.78% | +8.120 to +26.400 |
| Master | Group 32 | Kernel | 4.220 | 9.950 | +5.730 | +135.78% | +4.550 to +6.020 |
| Master | Group 32 | Read GB | 11.3612 | 5.0240 | -6.3373 | -55.78% | -6.3373 to -6.3369 |
| Master | Group 32 | Requests | 5,073.0 | 489,736.0 | +484,663.0 | +9553.77% | +484,586.0 to +484,773.0 |
| Master | Group 32 | Peak MiB | 11,460.6 | 5,675.9 | -5,784.7 | -50.47% | -5,793.3 to -5,784.7 |
| Master | Group 32 | Prevout CPU | 15.410 | 23.680 | +8.270 | +53.67% | +7.430 to +9.410 |
| Master | Group 32 | Of which kernel | 1.810 | 5.990 | +4.180 | +230.94% | +4.030 to +4.400 |
| Master | Group 32 | Script CPU | 90.000 | 100.710 | +10.710 | +11.90% | +1.820 to +13.640 |
| Master | Group 32 | HTTP CPU | 43.660 | 45.310 | +1.650 | +3.78% | -1.250 to +3.320 |
| Master | Group 32 | Voluntary prevout switches | 4,081.0 | 52,195.0 | +48,114.0 | +1178.98% | +47,414.0 to +49,907.0 |
| Master | Group 32 | FDs | 20.0 | 20.0 | +0.0 | +0.00% | +0.0 to +0.0 |
| Master | Group 32 | Snapshot FDs | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Group FD | Wall | 54.797 | 56.713 | +1.917 | +3.50% | -1.657 to +2.606 |
| Master | Group FD | Connect | 40.153 | 41.242 | +1.089 | +2.71% | -1.225 to +1.089 |
| Master | Group FD | Input checks | 36.306 | 36.202 | -0.105 | -0.29% | -1.676 to -0.105 |
| Master | Group FD | CPU | 149.160 | 167.830 | +18.670 | +12.52% | +10.490 to +19.160 |
| Master | Group FD | Kernel | 4.220 | 9.690 | +5.470 | +129.62% | +3.720 to +6.120 |
| Master | Group FD | Read GB | 11.3612 | 5.0240 | -6.3373 | -55.78% | -6.3373 to -6.3372 |
| Master | Group FD | Requests | 5,073.0 | 489,632.0 | +484,559.0 | +9551.72% | +484,413.0 to +484,777.0 |
| Master | Group FD | Peak MiB | 11,460.6 | 5,670.4 | -5,790.2 | -50.52% | -5,813.2 to -5,780.1 |
| Master | Group FD | Prevout CPU | 15.410 | 21.390 | +5.980 | +38.81% | +4.570 to +9.480 |
| Master | Group FD | Of which kernel | 1.810 | 5.930 | +4.120 | +227.62% | +3.580 to +4.800 |
| Master | Group FD | Script CPU | 90.000 | 100.590 | +10.590 | +11.77% | +6.590 to +10.590 |
| Master | Group FD | HTTP CPU | 43.660 | 45.390 | +1.730 | +3.96% | -0.970 to +2.560 |
| Master | Group FD | Voluntary prevout switches | 4,081.0 | 51,718.0 | +47,637.0 | +1167.29% | +47,400.0 to +48,931.0 |
| Master | Group FD | FDs | 20.0 | 354.0 | +334.0 | +1670.00% | +334.0 to +334.0 |
| Master | Group FD | Snapshot FDs | 0.0 | 330.0 | +330.0 | — | +330.0 to +330.0 |
| Group 32 | Group FD | Wall | 56.908 | 56.713 | -0.195 | -0.34% | -3.330 to +2.214 |
| Group 32 | Group FD | Connect | 41.180 | 41.242 | +0.062 | +0.15% | -2.459 to +2.801 |
| Group 32 | Group FD | Input checks | 36.844 | 36.202 | -0.642 | -1.74% | -2.239 to +1.993 |
| Group 32 | Group FD | CPU | 169.710 | 167.830 | -1.880 | -1.11% | -8.700 to +9.150 |
| Group 32 | Group FD | Kernel | 9.950 | 9.690 | -0.260 | -2.61% | -0.830 to +0.390 |
| Group 32 | Group FD | Read GB | 5.0240 | 5.0240 | +0.0000 | +0.00% | -0.0003 to +0.0000 |
| Group 32 | Group FD | Requests | 489,736.0 | 489,632.0 | -104.0 | -0.02% | -173.0 to +151.0 |
| Group 32 | Group FD | Peak MiB | 5,675.9 | 5,670.4 | -5.6 | -0.10% | -21.9 to +13.1 |
| Group 32 | Group FD | Prevout CPU | 23.680 | 21.390 | -2.290 | -9.67% | -3.410 to +2.050 |
| Group 32 | Group FD | Of which kernel | 5.990 | 5.930 | -0.060 | -1.00% | -0.600 to +0.770 |
| Group 32 | Group FD | Script CPU | 100.710 | 100.590 | -0.120 | -0.12% | -3.080 to +4.770 |
| Group 32 | Group FD | HTTP CPU | 45.310 | 45.390 | +0.080 | +0.18% | -2.620 to +2.250 |
| Group 32 | Group FD | Voluntary prevout switches | 52,195.0 | 51,718.0 | -477.0 | -0.91% | -976.0 to +317.0 |
| Group 32 | Group FD | FDs | 20.0 | 354.0 | +334.0 | +1670.00% | +334.0 to +334.0 |
| Group 32 | Group FD | Snapshot FDs | 0.0 | 330.0 | +330.0 | — | +330.0 to +330.0 |

## 36 blocks under memory pressure · 8 lookup workers and -par=3

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 58.619 | 56.204 | 55.678 | 111.895 | 81.830 | 197.1867 | 776,722.0 | 1,115.3 |
| Group 32 | 9.187 | 6.781 | 6.256 | 23.215 | 2.120 | 2.0239 | 81,791.0 | 2,095.3 |
| Group FD | 9.450 | 6.855 | 6.191 | 23.260 | 2.330 | 2.0239 | 81,378.5 | 2,094.1 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| four | Master | 55.785 | 53.626 | 53.202 | 104.550 | 76.250 | 196.3362 | 795,957 | 1,119.0 |
| four | Group FD | 10.132 | 7.362 | 6.412 | 24.730 | 2.650 | 2.0239 | 81,697 | 2,093.1 |
| four | Group 32 | 8.507 | 5.947 | 5.574 | 20.870 | 2.140 | 2.0239 | 81,533 | 2,096.8 |
| five | Group 32 | 9.866 | 7.616 | 6.938 | 25.560 | 2.100 | 2.0239 | 82,049 | 2,093.7 |
| five | Group FD | 8.767 | 6.349 | 5.970 | 21.790 | 2.010 | 2.0239 | 81,060 | 2,095.0 |
| five | Master | 61.452 | 58.782 | 58.155 | 119.240 | 87.410 | 198.0371 | 757,487 | 1,111.6 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % | FDs | Snapshot FDs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| four | Master | 83.320 | 74.970 | 15.740 | 5.200 | 58,049 | 51,569 | 242,756 | 67.33 | 20 | 0 |
| four | Group FD | 6.040 | 1.520 | 10.470 | 7.990 | 6,972 | 333 | 186,533 | 17.83 | 354 | 330 |
| four | Group 32 | 3.820 | 1.000 | 10.040 | 6.780 | 7,353 | 329 | 187,406 | 17.83 | 20 | 0 |
| five | Group 32 | 5.860 | 1.520 | 11.250 | 8.160 | 7,677 | 331 | 186,642 | 17.83 | 20 | 0 |
| five | Group FD | 3.760 | 0.890 | 10.700 | 7.100 | 7,216 | 333 | 186,605 | 17.83 | 354 | 330 |
| five | Master | 96.310 | 85.550 | 16.650 | 5.980 | 57,673 | 52,481 | 251,382 | 67.36 | 20 | 0 |

### Launch and deferred work

| Order | Build | Launch | Stop | Start + validation | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| four | Master | 13.005 | 0.717 | 68.790 | 118.20 | 196.4942 | 796,522 | 22.432 | 1 | 5 |
| four | Group FD | 12.567 | 1.388 | 22.699 | 37.50 | 2.1566 | 81,898 | 22.432 | 1 | 5 |
| four | Group 32 | 9.354 | 0.667 | 17.861 | 30.29 | 2.0281 | 81,538 | 22.432 | 1 | 5 |
| five | Group 32 | 12.405 | 1.627 | 22.272 | 38.54 | 2.1516 | 83,537 | 22.432 | 1 | 5 |
| five | Group FD | 10.477 | 0.720 | 19.244 | 32.50 | 2.0281 | 81,068 | 22.432 | 1 | 5 |
| five | Master | 8.564 | 0.719 | 70.016 | 127.88 | 198.0497 | 757,570 | 22.432 | 1 | 5 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Group 32 | Wall | 58.619 | 9.187 | -49.432 | -84.33% | -51.586 to -47.278 |
| Master | Group 32 | Connect | 56.204 | 6.781 | -49.423 | -87.93% | -51.166 to -47.679 |
| Master | Group 32 | Input checks | 55.678 | 6.256 | -49.422 | -88.76% | -51.217 to -47.628 |
| Master | Group 32 | CPU | 111.895 | 23.215 | -88.680 | -79.25% | -93.680 to -83.680 |
| Master | Group 32 | Kernel | 81.830 | 2.120 | -79.710 | -97.41% | -85.310 to -74.110 |
| Master | Group 32 | Read GB | 197.1867 | 2.0239 | -195.1628 | -98.97% | -196.0133 to -194.3123 |
| Master | Group 32 | Requests | 776,722.0 | 81,791.0 | -694,931.0 | -89.47% | -714,424.0 to -675,438.0 |
| Master | Group 32 | Peak MiB | 1,115.3 | 2,095.3 | +980.0 | +87.86% | +977.8 to +982.1 |
| Master | Group 32 | Prevout CPU | 89.815 | 4.840 | -84.975 | -94.61% | -90.450 to -79.500 |
| Master | Group 32 | Of which kernel | 80.260 | 1.260 | -79.000 | -98.43% | -84.030 to -73.970 |
| Master | Group 32 | Script CPU | 16.195 | 10.645 | -5.550 | -34.27% | -5.700 to -5.400 |
| Master | Group 32 | HTTP CPU | 5.590 | 7.470 | +1.880 | +33.63% | +1.580 to +2.180 |
| Master | Group 32 | Voluntary prevout switches | 57,861.0 | 7,515.0 | -50,346.0 | -87.01% | -50,696.0 to -49,996.0 |
| Master | Group 32 | FDs | 20.0 | 20.0 | +0.0 | +0.00% | +0.0 to +0.0 |
| Master | Group 32 | Snapshot FDs | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Group FD | Wall | 58.619 | 9.450 | -49.169 | -83.88% | -52.685 to -45.653 |
| Master | Group FD | Connect | 56.204 | 6.855 | -49.349 | -87.80% | -52.433 to -46.264 |
| Master | Group FD | Input checks | 55.678 | 6.191 | -49.487 | -88.88% | -52.185 to -46.790 |
| Master | Group FD | CPU | 111.895 | 23.260 | -88.635 | -79.21% | -97.450 to -79.820 |
| Master | Group FD | Kernel | 81.830 | 2.330 | -79.500 | -97.15% | -85.400 to -73.600 |
| Master | Group FD | Read GB | 197.1867 | 2.0239 | -195.1628 | -98.97% | -196.0133 to -194.3123 |
| Master | Group FD | Requests | 776,722.0 | 81,378.5 | -695,343.5 | -89.52% | -714,260.0 to -676,427.0 |
| Master | Group FD | Peak MiB | 1,115.3 | 2,094.1 | +978.7 | +87.76% | +974.1 to +983.4 |
| Master | Group FD | Prevout CPU | 89.815 | 4.900 | -84.915 | -94.54% | -92.550 to -77.280 |
| Master | Group FD | Of which kernel | 80.260 | 1.205 | -79.055 | -98.50% | -84.660 to -73.450 |
| Master | Group FD | Script CPU | 16.195 | 10.585 | -5.610 | -34.64% | -5.950 to -5.270 |
| Master | Group FD | HTTP CPU | 5.590 | 7.545 | +1.955 | +34.97% | +1.120 to +2.790 |
| Master | Group FD | Voluntary prevout switches | 57,861.0 | 7,094.0 | -50,767.0 | -87.74% | -51,077.0 to -50,457.0 |
| Master | Group FD | FDs | 20.0 | 354.0 | +334.0 | +1670.00% | +334.0 to +334.0 |
| Master | Group FD | Snapshot FDs | 0.0 | 330.0 | +330.0 | — | +330.0 to +330.0 |
| Group 32 | Group FD | Wall | 9.187 | 9.450 | +0.263 | +2.86% | -1.099 to +1.625 |
| Group 32 | Group FD | Connect | 6.781 | 6.855 | +0.074 | +1.09% | -1.267 to +1.415 |
| Group 32 | Group FD | Input checks | 6.256 | 6.191 | -0.065 | -1.04% | -0.968 to +0.838 |
| Group 32 | Group FD | CPU | 23.215 | 23.260 | +0.045 | +0.19% | -3.770 to +3.860 |
| Group 32 | Group FD | Kernel | 2.120 | 2.330 | +0.210 | +9.91% | -0.090 to +0.510 |
| Group 32 | Group FD | Read GB | 2.0239 | 2.0239 | +0.0000 | +0.00% | -0.0000 to +0.0000 |
| Group 32 | Group FD | Requests | 81,791.0 | 81,378.5 | -412.5 | -0.50% | -989.0 to +164.0 |
| Group 32 | Group FD | Peak MiB | 2,095.3 | 2,094.1 | -1.2 | -0.06% | -3.7 to +1.3 |
| Group 32 | Group FD | Prevout CPU | 4.840 | 4.900 | +0.060 | +1.24% | -2.100 to +2.220 |
| Group 32 | Group FD | Of which kernel | 1.260 | 1.205 | -0.055 | -4.37% | -0.630 to +0.520 |
| Group 32 | Group FD | Script CPU | 10.645 | 10.585 | -0.060 | -0.56% | -0.550 to +0.430 |
| Group 32 | Group FD | HTTP CPU | 7.470 | 7.545 | +0.075 | +1.00% | -1.060 to +1.210 |
| Group 32 | Group FD | Voluntary prevout switches | 7,515.0 | 7,094.0 | -421.0 | -5.60% | -461.0 to -381.0 |
| Group 32 | Group FD | FDs | 20.0 | 354.0 | +334.0 | +1670.00% | +334.0 to +334.0 |
| Group 32 | Group FD | Snapshot FDs | 0.0 | 330.0 | +330.0 | — | +330.0 to +330.0 |
