# Individual observations and matched changes

See the [run ledger](../results/runs.csv) for raw bytes, worker CPU, cache state, hashes, write counters, startup, shutdown and compaction. A guest request is a completed virtual device read. Process GB are decimal. CPU is summed across node threads. Peak RSS is the node high-water mark through each interval. The two phases of a live test use the same process. The follow-up is a separate, single-observation group.

## Validation from 965,144 through 965,288

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first | Master | 30.240 | 69.220 | 2.680 | 7.9164 | 2,896 | 7.9164 | 1,591 | 264,067 | 266.51 | 9,604.1 |
| first | Precise | 35.576 | 93.010 | 8.690 | 1.7511 | 223,327 | 1.7514 | 6 | 385,891 | 266.53 | 3,647.9 |
| first | Rolling | 30.547 | 78.630 | 7.570 | 1.7511 | 223,278 | 1.7512 | 2 | 380,962 | 266.53 | 3,668.1 |
| first | Lead | 30.031 | 76.290 | 7.150 | 1.7513 | 223,294 | 1.7513 | 5 | 384,924 | 266.55 | 3,661.8 |
| second | Lead | 30.225 | 75.960 | 7.130 | 1.7511 | 223,263 | 1.7512 | 12 | 377,821 | 266.48 | 3,672.2 |
| second | Rolling | 30.653 | 77.050 | 7.150 | 1.7511 | 223,262 | 1.7511 | 13 | 388,996 | 266.52 | 3,665.7 |
| second | Precise | 29.688 | 75.920 | 7.080 | 1.7511 | 223,271 | 1.7512 | 7 | 382,098 | 266.55 | 3,669.7 |
| second | Master | 30.970 | 67.000 | 3.430 | 7.9164 | 2,857 | 7.9164 | 1,590 | 262,550 | 266.56 | 9,604.4 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 30.605 | 32.632 | +2.026 | +6.62% | -1.283 to +5.336 |
| Master | Precise | CPU s | 68.110 | 84.465 | +16.355 | +24.01% | +8.920 to +23.790 |
| Master | Precise | Kernel s | 3.055 | 7.885 | +4.830 | +158.10% | +3.650 to +6.010 |
| Master | Precise | Process GB | 7.9164 | 1.7511 | -6.1652 | -77.88% | -6.1653 to -6.1652 |
| Master | Precise | Guest requests | 2,876.5 | 223,299.0 | +220,422.5 | +7662.87% | +220,414.0 to +220,431.0 |
| Master | Precise | Major | 1,590.5 | 6.5 | -1,584.0 | -99.59% | -1,585.0 to -1,583.0 |
| Master | Precise | Peak MiB | 9,604.2 | 3,658.8 | -5,945.4 | -61.90% | -5,956.2 to -5,934.7 |
| Master | Rolling | Wall s | 30.605 | 30.600 | -0.005 | -0.02% | -0.317 to +0.307 |
| Master | Rolling | CPU s | 68.110 | 77.840 | +9.730 | +14.29% | +9.410 to +10.050 |
| Master | Rolling | Kernel s | 3.055 | 7.360 | +4.305 | +140.92% | +3.720 to +4.890 |
| Master | Rolling | Process GB | 7.9164 | 1.7511 | -6.1653 | -77.88% | -6.1653 to -6.1652 |
| Master | Rolling | Guest requests | 2,876.5 | 223,270.0 | +220,393.5 | +7661.86% | +220,382.0 to +220,405.0 |
| Master | Rolling | Major | 1,590.5 | 7.5 | -1,583.0 | -99.53% | -1,589.0 to -1,577.0 |
| Master | Rolling | Peak MiB | 9,604.2 | 3,666.9 | -5,937.3 | -61.82% | -5,938.7 to -5,936.0 |
| Precise | Rolling | Wall s | 32.632 | 30.600 | -2.031 | -6.23% | -5.029 to +0.966 |
| Precise | Rolling | CPU s | 84.465 | 77.840 | -6.625 | -7.84% | -14.380 to +1.130 |
| Precise | Rolling | Kernel s | 7.885 | 7.360 | -0.525 | -6.66% | -1.120 to +0.070 |
| Precise | Rolling | Process GB | 1.7511 | 1.7511 | -0.0000 | -0.00% | -0.0000 to +0.0000 |
| Precise | Rolling | Guest requests | 223,299.0 | 223,270.0 | -29.0 | -0.01% | -49.0 to -9.0 |
| Precise | Rolling | Major | 6.5 | 7.5 | +1.0 | +15.38% | -4.0 to +6.0 |
| Precise | Rolling | Peak MiB | 3,658.8 | 3,666.9 | +8.1 | +0.22% | -4.1 to +20.3 |
| Master | Lead | Wall s | 30.605 | 30.128 | -0.477 | -1.56% | -0.746 to -0.209 |
| Master | Lead | CPU s | 68.110 | 76.125 | +8.015 | +11.77% | +7.070 to +8.960 |
| Master | Lead | Kernel s | 3.055 | 7.140 | +4.085 | +133.72% | +3.700 to +4.470 |
| Master | Lead | Process GB | 7.9164 | 1.7512 | -6.1652 | -77.88% | -6.1653 to -6.1651 |
| Master | Lead | Guest requests | 2,876.5 | 223,278.5 | +220,402.0 | +7662.16% | +220,398.0 to +220,406.0 |
| Master | Lead | Major | 1,590.5 | 8.5 | -1,582.0 | -99.47% | -1,586.0 to -1,578.0 |
| Master | Lead | Peak MiB | 9,604.2 | 3,667.0 | -5,937.3 | -61.82% | -5,942.3 to -5,932.2 |
| Precise | Lead | Wall s | 32.632 | 30.128 | -2.504 | -7.67% | -5.545 to +0.537 |
| Precise | Lead | CPU s | 84.465 | 76.125 | -8.340 | -9.87% | -16.720 to +0.040 |
| Precise | Lead | Kernel s | 7.885 | 7.140 | -0.745 | -9.45% | -1.540 to +0.050 |
| Precise | Lead | Process GB | 1.7511 | 1.7512 | +0.0001 | +0.00% | -0.0000 to +0.0001 |
| Precise | Lead | Guest requests | 223,299.0 | 223,278.5 | -20.5 | -0.01% | -33.0 to -8.0 |
| Precise | Lead | Major | 6.5 | 8.5 | +2.0 | +30.77% | -1.0 to +5.0 |
| Precise | Lead | Peak MiB | 3,658.8 | 3,667.0 | +8.2 | +0.22% | +2.4 to +13.9 |

## Full UTXO hash after that validation

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first | Master | 81.493 | 81.860 | 0.730 | 0.2051 | 949 | 0.2055 | 95 | 62,625 | 68.10 | 11,664.8 |
| first | Precise | 91.536 | 88.450 | 2.140 | 8.2446 | 183,630 | 8.2447 | 555 | 181,378 | 68.11 | 11,706.6 |
| first | Rolling | 86.410 | 83.910 | 2.270 | 8.2793 | 186,284 | 8.2793 | 373 | 181,969 | 68.11 | 11,748.5 |
| first | Lead | 86.105 | 85.270 | 3.260 | 8.2381 | 197,317 | 8.2384 | 0 | 182,741 | 68.11 | 11,753.5 |
| second | Lead | 85.476 | 83.690 | 2.680 | 8.2375 | 197,254 | 8.2375 | 1 | 181,687 | 68.10 | 11,764.2 |
| second | Rolling | 87.246 | 84.270 | 2.550 | 8.2375 | 186,935 | 8.2375 | 328 | 182,743 | 68.10 | 11,757.7 |
| second | Precise | 84.520 | 79.550 | 1.900 | 8.2376 | 184,065 | 8.2380 | 551 | 182,890 | 68.10 | 11,763.8 |
| second | Master | 77.044 | 77.400 | 0.870 | 0.0006 | 251 | 0.0017 | 29 | 59,597 | 68.10 | 11,757.0 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 79.269 | 88.028 | +8.759 | +11.05% | +7.475 to +10.043 |
| Master | Precise | CPU s | 79.630 | 84.000 | +4.370 | +5.49% | +2.150 to +6.590 |
| Master | Precise | Kernel s | 0.800 | 2.020 | +1.220 | +152.50% | +1.030 to +1.410 |
| Master | Precise | Process GB | 0.1029 | 8.2411 | +8.1382 | +7911.87% | +8.0395 to +8.2370 |
| Master | Precise | Guest requests | 600.0 | 183,847.5 | +183,247.5 | +30541.25% | +182,681.0 to +183,814.0 |
| Master | Precise | Major | 62.0 | 553.0 | +491.0 | +791.94% | +460.0 to +522.0 |
| Master | Precise | Peak MiB | 11,710.9 | 11,735.2 | +24.3 | +0.21% | +6.8 to +41.8 |
| Master | Rolling | Wall s | 79.269 | 86.828 | +7.559 | +9.54% | +4.917 to +10.202 |
| Master | Rolling | CPU s | 79.630 | 84.090 | +4.460 | +5.60% | +2.050 to +6.870 |
| Master | Rolling | Kernel s | 0.800 | 2.410 | +1.610 | +201.25% | +1.540 to +1.680 |
| Master | Rolling | Process GB | 0.1029 | 8.2584 | +8.1555 | +7928.70% | +8.0741 to +8.2369 |
| Master | Rolling | Guest requests | 600.0 | 186,609.5 | +186,009.5 | +31001.58% | +185,335.0 to +186,684.0 |
| Master | Rolling | Major | 62.0 | 350.5 | +288.5 | +465.32% | +278.0 to +299.0 |
| Master | Rolling | Peak MiB | 11,710.9 | 11,753.1 | +42.2 | +0.36% | +0.6 to +83.7 |
| Precise | Rolling | Wall s | 88.028 | 86.828 | -1.200 | -1.36% | -5.126 to +2.726 |
| Precise | Rolling | CPU s | 84.000 | 84.090 | +0.090 | +0.11% | -4.540 to +4.720 |
| Precise | Rolling | Kernel s | 2.020 | 2.410 | +0.390 | +19.31% | +0.130 to +0.650 |
| Precise | Rolling | Process GB | 8.2411 | 8.2584 | +0.0173 | +0.21% | -0.0000 to +0.0347 |
| Precise | Rolling | Guest requests | 183,847.5 | 186,609.5 | +2,762.0 | +1.50% | +2,654.0 to +2,870.0 |
| Precise | Rolling | Major | 553.0 | 350.5 | -202.5 | -36.62% | -223.0 to -182.0 |
| Precise | Rolling | Peak MiB | 11,735.2 | 11,753.1 | +17.9 | +0.15% | -6.1 to +41.9 |
| Master | Lead | Wall s | 79.269 | 85.790 | +6.521 | +8.23% | +4.611 to +8.431 |
| Master | Lead | CPU s | 79.630 | 84.480 | +4.850 | +6.09% | +3.410 to +6.290 |
| Master | Lead | Kernel s | 0.800 | 2.970 | +2.170 | +271.25% | +1.810 to +2.530 |
| Master | Lead | Process GB | 0.1029 | 8.2378 | +8.1349 | +7908.65% | +8.0329 to +8.2369 |
| Master | Lead | Guest requests | 600.0 | 197,285.5 | +196,685.5 | +32780.92% | +196,368.0 to +197,003.0 |
| Master | Lead | Major | 62.0 | 0.5 | -61.5 | -99.19% | -95.0 to -28.0 |
| Master | Lead | Peak MiB | 11,710.9 | 11,758.8 | +47.9 | +0.41% | +7.1 to +88.7 |
| Precise | Lead | Wall s | 88.028 | 85.790 | -2.238 | -2.54% | -5.432 to +0.956 |
| Precise | Lead | CPU s | 84.000 | 84.480 | +0.480 | +0.57% | -3.180 to +4.140 |
| Precise | Lead | Kernel s | 2.020 | 2.970 | +0.950 | +47.03% | +0.780 to +1.120 |
| Precise | Lead | Process GB | 8.2411 | 8.2378 | -0.0033 | -0.04% | -0.0065 to -0.0001 |
| Precise | Lead | Guest requests | 183,847.5 | 197,285.5 | +13,438.0 | +7.31% | +13,189.0 to +13,687.0 |
| Precise | Lead | Major | 553.0 | 0.5 | -552.5 | -99.91% | -555.0 to -550.0 |
| Precise | Lead | Peak MiB | 11,735.2 | 11,758.8 | +23.6 | +0.20% | +0.4 to +46.9 |

## Validation from 965,000 through 965,036 under pressure

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pressure | Precise | 8.931 | 23.350 | 3.150 | 2.0239 | 80,758 | 2.0239 | 337 | 187,626 | 65.10 | 2,079.4 |
| pressure | Master | 90.585 | 110.980 | 83.550 | 198.0523 | 739,188 | 198.0528 | 51,148 | 250,616 | 65.64 | 1,108.6 |
| pressure | Lead | 9.231 | 23.920 | 3.340 | 2.0239 | 80,930 | 2.0239 | 340 | 187,843 | 65.11 | 2,095.0 |
| pressure | Rolling | 8.528 | 21.830 | 2.920 | 2.0239 | 80,799 | 2.0239 | 332 | 188,500 | 65.09 | 2,095.1 |
| reverse | Rolling | 8.284 | 20.490 | 2.880 | 2.0239 | 80,871 | 2.0242 | 335 | 187,814 | 65.12 | 2,092.8 |
| reverse | Lead | 9.064 | 23.030 | 3.260 | 2.0239 | 80,774 | 2.0239 | 338 | 188,760 | 65.08 | 2,114.2 |
| reverse | Master | 73.596 | 123.390 | 89.850 | 198.7170 | 705,243 | 198.7173 | 50,632 | 251,001 | 65.64 | 1,097.1 |
| reverse | Precise | 11.765 | 28.980 | 3.920 | 2.0238 | 81,025 | 2.0238 | 333 | 188,576 | 65.10 | 2,096.0 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 82.090 | 10.348 | -71.743 | -87.39% | -81.654 to -61.831 |
| Master | Precise | CPU s | 117.185 | 26.165 | -91.020 | -77.67% | -94.410 to -87.630 |
| Master | Precise | Kernel s | 86.700 | 3.535 | -83.165 | -95.92% | -85.930 to -80.400 |
| Master | Precise | Process GB | 198.3846 | 2.0239 | -196.3607 | -98.98% | -196.6931 to -196.0284 |
| Master | Precise | Guest requests | 722,215.5 | 80,891.5 | -641,324.0 | -88.80% | -658,430.0 to -624,218.0 |
| Master | Precise | Major | 50,890.0 | 335.0 | -50,555.0 | -99.34% | -50,811.0 to -50,299.0 |
| Master | Precise | Peak MiB | 1,102.9 | 2,087.7 | +984.8 | +89.29% | +970.8 to +998.8 |
| Master | Rolling | Wall s | 82.090 | 8.406 | -73.684 | -89.76% | -82.057 to -65.312 |
| Master | Rolling | CPU s | 117.185 | 21.160 | -96.025 | -81.94% | -102.900 to -89.150 |
| Master | Rolling | Kernel s | 86.700 | 2.900 | -83.800 | -96.66% | -86.970 to -80.630 |
| Master | Rolling | Process GB | 198.3846 | 2.0239 | -196.3607 | -98.98% | -196.6931 to -196.0284 |
| Master | Rolling | Guest requests | 722,215.5 | 80,835.0 | -641,380.5 | -88.81% | -658,389.0 to -624,372.0 |
| Master | Rolling | Major | 50,890.0 | 333.5 | -50,556.5 | -99.34% | -50,816.0 to -50,297.0 |
| Master | Rolling | Peak MiB | 1,102.9 | 2,094.0 | +991.1 | +89.86% | +986.5 to +995.7 |
| Precise | Rolling | Wall s | 10.348 | 8.406 | -1.942 | -18.77% | -3.481 to -0.403 |
| Precise | Rolling | CPU s | 26.165 | 21.160 | -5.005 | -19.13% | -8.490 to -1.520 |
| Precise | Rolling | Kernel s | 3.535 | 2.900 | -0.635 | -17.96% | -1.040 to -0.230 |
| Precise | Rolling | Process GB | 2.0239 | 2.0239 | +0.0000 | +0.00% | -0.0000 to +0.0001 |
| Precise | Rolling | Guest requests | 80,891.5 | 80,835.0 | -56.5 | -0.07% | -154.0 to +41.0 |
| Precise | Rolling | Major | 335.0 | 333.5 | -1.5 | -0.45% | -5.0 to +2.0 |
| Precise | Rolling | Peak MiB | 2,087.7 | 2,094.0 | +6.3 | +0.30% | -3.2 to +15.7 |
| Master | Lead | Wall s | 82.090 | 9.147 | -72.943 | -88.86% | -81.354 to -64.532 |
| Master | Lead | CPU s | 117.185 | 23.475 | -93.710 | -79.97% | -100.360 to -87.060 |
| Master | Lead | Kernel s | 86.700 | 3.300 | -83.400 | -96.19% | -86.590 to -80.210 |
| Master | Lead | Process GB | 198.3846 | 2.0239 | -196.3607 | -98.98% | -196.6931 to -196.0284 |
| Master | Lead | Guest requests | 722,215.5 | 80,852.0 | -641,363.5 | -88.81% | -658,258.0 to -624,469.0 |
| Master | Lead | Major | 50,890.0 | 339.0 | -50,551.0 | -99.33% | -50,808.0 to -50,294.0 |
| Master | Lead | Peak MiB | 1,102.9 | 2,104.6 | +1,001.7 | +90.83% | +986.4 to +1,017.0 |
| Precise | Lead | Wall s | 10.348 | 9.147 | -1.201 | -11.60% | -2.701 to +0.300 |
| Precise | Lead | CPU s | 26.165 | 23.475 | -2.690 | -10.28% | -5.950 to +0.570 |
| Precise | Lead | Kernel s | 3.535 | 3.300 | -0.235 | -6.65% | -0.660 to +0.190 |
| Precise | Lead | Process GB | 2.0239 | 2.0239 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Precise | Lead | Guest requests | 80,891.5 | 80,852.0 | -39.5 | -0.05% | -251.0 to +172.0 |
| Precise | Lead | Major | 335.0 | 339.0 | +4.0 | +1.19% | +3.0 to +5.0 |
| Precise | Lead | Peak MiB | 2,087.7 | 2,104.6 | +16.9 | +0.81% | +15.6 to +18.2 |

## Lookup RPCs at 965,000

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sparse | Rolling | 7.727 | 2.560 | 0.640 | 1.4861 | 14,154 | 1.4861 | 329 | 24,069 | 0.00 | 920.4 |
| sparse | Master | 7.479 | 2.440 | 0.860 | 11.2699 | 4,279 | 11.2699 | 2,075 | 21,640 | 0.00 | 1,645.2 |
| sparse | Lead | 4.597 | 2.180 | 0.580 | 1.4861 | 14,287 | 1.4861 | 329 | 24,119 | 0.00 | 921.0 |
| sparse | Precise | 5.624 | 2.080 | 0.500 | 1.4861 | 14,250 | 1.4861 | 329 | 24,171 | 0.00 | 921.0 |
| back | Precise | 4.368 | 1.970 | 0.590 | 1.4861 | 14,256 | 1.4861 | 329 | 24,176 | 0.00 | 921.0 |
| back | Lead | 4.771 | 2.010 | 0.560 | 1.4861 | 14,215 | 1.4861 | 329 | 24,153 | 0.00 | 920.8 |
| back | Master | 7.670 | 2.210 | 0.940 | 11.2699 | 4,293 | 11.2699 | 2,075 | 21,639 | 0.00 | 1,645.2 |
| back | Rolling | 4.470 | 1.940 | 0.520 | 1.4861 | 14,060 | 1.4861 | 329 | 24,140 | 0.00 | 920.9 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 7.574 | 4.996 | -2.579 | -34.04% | -3.302 to -1.855 |
| Master | Precise | CPU s | 2.325 | 2.025 | -0.300 | -12.90% | -0.360 to -0.240 |
| Master | Precise | Kernel s | 0.900 | 0.545 | -0.355 | -39.44% | -0.360 to -0.350 |
| Master | Precise | Process GB | 11.2699 | 1.4861 | -9.7837 | -86.81% | -9.7837 to -9.7837 |
| Master | Precise | Guest requests | 4,286.0 | 14,253.0 | +9,967.0 | +232.55% | +9,963.0 to +9,971.0 |
| Master | Precise | Major | 2,075.0 | 329.0 | -1,746.0 | -84.14% | -1,746.0 to -1,746.0 |
| Master | Precise | Peak MiB | 1,645.2 | 921.0 | -724.2 | -44.02% | -724.3 to -724.2 |
| Master | Rolling | Wall s | 7.574 | 6.098 | -1.476 | -19.49% | -3.200 to +0.248 |
| Master | Rolling | CPU s | 2.325 | 2.250 | -0.075 | -3.23% | -0.270 to +0.120 |
| Master | Rolling | Kernel s | 0.900 | 0.580 | -0.320 | -35.56% | -0.420 to -0.220 |
| Master | Rolling | Process GB | 11.2699 | 1.4861 | -9.7837 | -86.81% | -9.7837 to -9.7837 |
| Master | Rolling | Guest requests | 4,286.0 | 14,107.0 | +9,821.0 | +229.14% | +9,767.0 to +9,875.0 |
| Master | Rolling | Major | 2,075.0 | 329.0 | -1,746.0 | -84.14% | -1,746.0 to -1,746.0 |
| Master | Rolling | Peak MiB | 1,645.2 | 920.6 | -724.6 | -44.04% | -724.8 to -724.4 |
| Precise | Rolling | Wall s | 4.996 | 6.098 | +1.103 | +22.07% | +0.102 to +2.103 |
| Precise | Rolling | CPU s | 2.025 | 2.250 | +0.225 | +11.11% | -0.030 to +0.480 |
| Precise | Rolling | Kernel s | 0.545 | 0.580 | +0.035 | +6.42% | -0.070 to +0.140 |
| Precise | Rolling | Process GB | 1.4861 | 1.4861 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Precise | Rolling | Guest requests | 14,253.0 | 14,107.0 | -146.0 | -1.02% | -196.0 to -96.0 |
| Precise | Rolling | Major | 329.0 | 329.0 | +0.0 | +0.00% | +0.0 to +0.0 |
| Precise | Rolling | Peak MiB | 921.0 | 920.6 | -0.3 | -0.03% | -0.5 to -0.1 |
| Master | Lead | Wall s | 7.574 | 4.684 | -2.890 | -38.16% | -2.899 to -2.881 |
| Master | Lead | CPU s | 2.325 | 2.095 | -0.230 | -9.89% | -0.260 to -0.200 |
| Master | Lead | Kernel s | 0.900 | 0.570 | -0.330 | -36.67% | -0.380 to -0.280 |
| Master | Lead | Process GB | 11.2699 | 1.4861 | -9.7837 | -86.81% | -9.7837 to -9.7837 |
| Master | Lead | Guest requests | 4,286.0 | 14,251.0 | +9,965.0 | +232.50% | +9,922.0 to +10,008.0 |
| Master | Lead | Major | 2,075.0 | 329.0 | -1,746.0 | -84.14% | -1,746.0 to -1,746.0 |
| Master | Lead | Peak MiB | 1,645.2 | 920.9 | -724.3 | -44.02% | -724.4 to -724.1 |
| Precise | Lead | Wall s | 4.996 | 4.684 | -0.312 | -6.24% | -1.027 to +0.403 |
| Precise | Lead | CPU s | 2.025 | 2.095 | +0.070 | +3.46% | +0.040 to +0.100 |
| Precise | Lead | Kernel s | 0.545 | 0.570 | +0.025 | +4.59% | -0.030 to +0.080 |
| Precise | Lead | Process GB | 1.4861 | 1.4861 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Precise | Lead | Guest requests | 14,253.0 | 14,251.0 | -2.0 | -0.01% | -41.0 to +37.0 |
| Precise | Lead | Major | 329.0 | 329.0 | +0.0 | +0.00% | +0.0 to +0.0 |
| Precise | Lead | Peak MiB | 921.0 | 920.9 | -0.0 | -0.00% | -0.1 to +0.1 |

## Full UTXO hash from a fresh node at 965,000

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| cold | Master | 83.773 | 81.190 | 1.060 | 11.3612 | 4,682 | 11.3617 | 658 | 157,938 | 0.01 | 11,232.7 |
| cold | Precise | 83.127 | 80.930 | 1.300 | 11.3696 | 3,907 | 11.3696 | 658 | 157,951 | 0.01 | 11,235.0 |
| cold | Rolling | 82.333 | 79.750 | 1.230 | 11.3696 | 4,002 | 11.3696 | 658 | 157,954 | 0.01 | 11,232.7 |
| cold | Lead | 83.171 | 81.260 | 2.110 | 11.3696 | 20,204 | 11.3696 | 329 | 174,728 | 0.01 | 11,235.6 |
| reversed | Lead | 85.310 | 81.900 | 2.320 | 11.3696 | 20,231 | 11.3696 | 329 | 174,992 | 0.01 | 11,235.7 |
| reversed | Rolling | 83.218 | 77.450 | 1.310 | 11.3696 | 3,812 | 11.3696 | 658 | 157,948 | 0.01 | 11,235.0 |
| reversed | Precise | 84.617 | 82.090 | 1.320 | 11.3699 | 3,906 | 11.3699 | 663 | 157,946 | 0.01 | 11,218.2 |
| reversed | Master | 82.331 | 79.290 | 1.190 | 11.3612 | 3,783 | 11.3612 | 657 | 157,936 | 0.01 | 11,234.1 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 83.052 | 83.872 | +0.820 | +0.99% | -0.646 to +2.287 |
| Master | Precise | CPU s | 80.240 | 81.510 | +1.270 | +1.58% | -0.260 to +2.800 |
| Master | Precise | Kernel s | 1.125 | 1.310 | +0.185 | +16.44% | +0.130 to +0.240 |
| Master | Precise | Process GB | 11.3612 | 11.3698 | +0.0086 | +0.08% | +0.0084 to +0.0087 |
| Master | Precise | Guest requests | 4,232.5 | 3,906.5 | -326.0 | -7.70% | -775.0 to +123.0 |
| Master | Precise | Major | 657.5 | 660.5 | +3.0 | +0.46% | +0.0 to +6.0 |
| Master | Precise | Peak MiB | 11,233.4 | 11,226.6 | -6.8 | -0.06% | -15.9 to +2.4 |
| Master | Rolling | Wall s | 83.052 | 82.776 | -0.276 | -0.33% | -1.440 to +0.888 |
| Master | Rolling | CPU s | 80.240 | 78.600 | -1.640 | -2.04% | -1.840 to -1.440 |
| Master | Rolling | Kernel s | 1.125 | 1.270 | +0.145 | +12.89% | +0.120 to +0.170 |
| Master | Rolling | Process GB | 11.3612 | 11.3696 | +0.0084 | +0.07% | +0.0084 to +0.0084 |
| Master | Rolling | Guest requests | 4,232.5 | 3,907.0 | -325.5 | -7.69% | -680.0 to +29.0 |
| Master | Rolling | Major | 657.5 | 658.0 | +0.5 | +0.08% | +0.0 to +1.0 |
| Master | Rolling | Peak MiB | 11,233.4 | 11,233.9 | +0.5 | +0.00% | +0.1 to +0.9 |
| Precise | Rolling | Wall s | 83.872 | 82.776 | -1.096 | -1.31% | -1.399 to -0.794 |
| Precise | Rolling | CPU s | 81.510 | 78.600 | -2.910 | -3.57% | -4.640 to -1.180 |
| Precise | Rolling | Kernel s | 1.310 | 1.270 | -0.040 | -3.05% | -0.070 to -0.010 |
| Precise | Rolling | Process GB | 11.3698 | 11.3696 | -0.0002 | -0.00% | -0.0004 to +0.0000 |
| Precise | Rolling | Guest requests | 3,906.5 | 3,907.0 | +0.5 | +0.01% | -94.0 to +95.0 |
| Precise | Rolling | Major | 660.5 | 658.0 | -2.5 | -0.38% | -5.0 to +0.0 |
| Precise | Rolling | Peak MiB | 11,226.6 | 11,233.9 | +7.3 | +0.06% | -2.3 to +16.8 |
| Master | Lead | Wall s | 83.052 | 84.240 | +1.188 | +1.43% | -0.603 to +2.980 |
| Master | Lead | CPU s | 80.240 | 81.580 | +1.340 | +1.67% | +0.070 to +2.610 |
| Master | Lead | Kernel s | 1.125 | 2.215 | +1.090 | +96.89% | +1.050 to +1.130 |
| Master | Lead | Process GB | 11.3612 | 11.3696 | +0.0084 | +0.07% | +0.0084 to +0.0084 |
| Master | Lead | Guest requests | 4,232.5 | 20,217.5 | +15,985.0 | +377.67% | +15,522.0 to +16,448.0 |
| Master | Lead | Major | 657.5 | 329.0 | -328.5 | -49.96% | -329.0 to -328.0 |
| Master | Lead | Peak MiB | 11,233.4 | 11,235.6 | +2.3 | +0.02% | +1.6 to +2.9 |
| Precise | Lead | Wall s | 83.872 | 84.240 | +0.368 | +0.44% | +0.044 to +0.693 |
| Precise | Lead | CPU s | 81.510 | 81.580 | +0.070 | +0.09% | -0.190 to +0.330 |
| Precise | Lead | Kernel s | 1.310 | 2.215 | +0.905 | +69.08% | +0.810 to +1.000 |
| Precise | Lead | Process GB | 11.3698 | 11.3696 | -0.0002 | -0.00% | -0.0004 to +0.0000 |
| Precise | Lead | Guest requests | 3,906.5 | 20,217.5 | +16,311.0 | +417.53% | +16,297.0 to +16,325.0 |
| Precise | Lead | Major | 660.5 | 329.0 | -331.5 | -50.19% | -334.0 to -329.0 |
| Precise | Lead | Peak MiB | 11,226.6 | 11,235.6 | +9.0 | +0.08% | +0.5 to +17.5 |

## Growing window follow-up, validation

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| growth | Master | 29.985 | 67.890 | 2.220 | 7.9164 | 2,851 | 7.9164 | 1,594 | 259,245 | 266.52 | 9,607.8 |
| growth | Grow | 29.472 | 75.120 | 6.860 | 1.7512 | 223,273 | 1.7512 | 5 | 384,182 | 266.56 | 3,658.7 |
| growth | Lead | 29.031 | 75.170 | 6.530 | 1.7511 | 223,265 | 1.7512 | 6 | 376,847 | 266.52 | 3,674.3 |
| growth | Precise | 29.740 | 76.540 | 6.870 | 1.7514 | 223,339 | 1.7514 | 11 | 372,152 | 266.56 | 3,667.9 |

### Differences between single observations

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 29.985 | 29.740 | -0.245 | -0.82% | — |
| Master | Precise | CPU s | 67.890 | 76.540 | +8.650 | +12.74% | — |
| Master | Precise | Kernel s | 2.220 | 6.870 | +4.650 | +209.46% | — |
| Master | Precise | Process GB | 7.9164 | 1.7514 | -6.1650 | -77.88% | — |
| Master | Precise | Guest requests | 2,851.0 | 223,339.0 | +220,488.0 | +7733.71% | — |
| Master | Precise | Major | 1,594.0 | 11.0 | -1,583.0 | -99.31% | — |
| Master | Precise | Peak MiB | 9,607.8 | 3,667.9 | -5,939.9 | -61.82% | — |
| Master | Lead | Wall s | 29.985 | 29.031 | -0.954 | -3.18% | — |
| Master | Lead | CPU s | 67.890 | 75.170 | +7.280 | +10.72% | — |
| Master | Lead | Kernel s | 2.220 | 6.530 | +4.310 | +194.14% | — |
| Master | Lead | Process GB | 7.9164 | 1.7511 | -6.1653 | -77.88% | — |
| Master | Lead | Guest requests | 2,851.0 | 223,265.0 | +220,414.0 | +7731.11% | — |
| Master | Lead | Major | 1,594.0 | 6.0 | -1,588.0 | -99.62% | — |
| Master | Lead | Peak MiB | 9,607.8 | 3,674.3 | -5,933.5 | -61.76% | — |
| Precise | Lead | Wall s | 29.740 | 29.031 | -0.709 | -2.38% | — |
| Precise | Lead | CPU s | 76.540 | 75.170 | -1.370 | -1.79% | — |
| Precise | Lead | Kernel s | 6.870 | 6.530 | -0.340 | -4.95% | — |
| Precise | Lead | Process GB | 1.7514 | 1.7511 | -0.0002 | -0.01% | — |
| Precise | Lead | Guest requests | 223,339.0 | 223,265.0 | -74.0 | -0.03% | — |
| Precise | Lead | Major | 11.0 | 6.0 | -5.0 | -45.45% | — |
| Precise | Lead | Peak MiB | 3,667.9 | 3,674.3 | +6.5 | +0.18% | — |
| Master | Grow | Wall s | 29.985 | 29.472 | -0.513 | -1.71% | — |
| Master | Grow | CPU s | 67.890 | 75.120 | +7.230 | +10.65% | — |
| Master | Grow | Kernel s | 2.220 | 6.860 | +4.640 | +209.01% | — |
| Master | Grow | Process GB | 7.9164 | 1.7512 | -6.1653 | -77.88% | — |
| Master | Grow | Guest requests | 2,851.0 | 223,273.0 | +220,422.0 | +7731.39% | — |
| Master | Grow | Major | 1,594.0 | 5.0 | -1,589.0 | -99.69% | — |
| Master | Grow | Peak MiB | 9,607.8 | 3,658.7 | -5,949.1 | -61.92% | — |
| Precise | Grow | Wall s | 29.740 | 29.472 | -0.268 | -0.90% | — |
| Precise | Grow | CPU s | 76.540 | 75.120 | -1.420 | -1.86% | — |
| Precise | Grow | Kernel s | 6.870 | 6.860 | -0.010 | -0.15% | — |
| Precise | Grow | Process GB | 1.7514 | 1.7512 | -0.0002 | -0.01% | — |
| Precise | Grow | Guest requests | 223,339.0 | 223,273.0 | -66.0 | -0.03% | — |
| Precise | Grow | Major | 11.0 | 5.0 | -6.0 | -54.55% | — |
| Precise | Grow | Peak MiB | 3,667.9 | 3,658.7 | -9.1 | -0.25% | — |
| Lead | Grow | Wall s | 29.031 | 29.472 | +0.441 | +1.52% | — |
| Lead | Grow | CPU s | 75.170 | 75.120 | -0.050 | -0.07% | — |
| Lead | Grow | Kernel s | 6.530 | 6.860 | +0.330 | +5.05% | — |
| Lead | Grow | Process GB | 1.7511 | 1.7512 | +0.0000 | +0.00% | — |
| Lead | Grow | Guest requests | 223,265.0 | 223,273.0 | +8.0 | +0.00% | — |
| Lead | Grow | Major | 6.0 | 5.0 | -1.0 | -16.67% | — |
| Lead | Grow | Peak MiB | 3,674.3 | 3,658.7 | -15.6 | -0.42% | — |

## Growing window follow-up, subsequent full hash

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| growth | Master | 80.426 | 80.720 | 0.820 | 0.0646 | 1,501 | 0.0648 | 84 | 60,144 | 68.10 | 11,756.5 |
| growth | Grow | 86.344 | 84.180 | 2.380 | 8.2442 | 185,292 | 8.2443 | 0 | 184,234 | 68.10 | 11,750.7 |
| growth | Lead | 84.144 | 82.330 | 3.000 | 8.2375 | 197,256 | 8.2375 | 0 | 182,079 | 68.11 | 11,761.5 |
| growth | Precise | 83.649 | 80.840 | 2.010 | 8.2375 | 183,962 | 8.2375 | 552 | 182,083 | 68.11 | 11,757.5 |

### Differences between single observations

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 80.426 | 83.649 | +3.223 | +4.01% | — |
| Master | Precise | CPU s | 80.720 | 80.840 | +0.120 | +0.15% | — |
| Master | Precise | Kernel s | 0.820 | 2.010 | +1.190 | +145.12% | — |
| Master | Precise | Process GB | 0.0646 | 8.2375 | +8.1729 | +12660.81% | — |
| Master | Precise | Guest requests | 1,501.0 | 183,962.0 | +182,461.0 | +12155.96% | — |
| Master | Precise | Major | 84.0 | 552.0 | +468.0 | +557.14% | — |
| Master | Precise | Peak MiB | 11,756.5 | 11,757.5 | +1.0 | +0.01% | — |
| Master | Lead | Wall s | 80.426 | 84.144 | +3.718 | +4.62% | — |
| Master | Lead | CPU s | 80.720 | 82.330 | +1.610 | +1.99% | — |
| Master | Lead | Kernel s | 0.820 | 3.000 | +2.180 | +265.85% | — |
| Master | Lead | Process GB | 0.0646 | 8.2375 | +8.1730 | +12660.86% | — |
| Master | Lead | Guest requests | 1,501.0 | 197,256.0 | +195,755.0 | +13041.64% | — |
| Master | Lead | Major | 84.0 | 0.0 | -84.0 | -100.00% | — |
| Master | Lead | Peak MiB | 11,756.5 | 11,761.5 | +4.9 | +0.04% | — |
| Precise | Lead | Wall s | 83.649 | 84.144 | +0.495 | +0.59% | — |
| Precise | Lead | CPU s | 80.840 | 82.330 | +1.490 | +1.84% | — |
| Precise | Lead | Kernel s | 2.010 | 3.000 | +0.990 | +49.25% | — |
| Precise | Lead | Process GB | 8.2375 | 8.2375 | +0.0000 | +0.00% | — |
| Precise | Lead | Guest requests | 183,962.0 | 197,256.0 | +13,294.0 | +7.23% | — |
| Precise | Lead | Major | 552.0 | 0.0 | -552.0 | -100.00% | — |
| Precise | Lead | Peak MiB | 11,757.5 | 11,761.5 | +3.9 | +0.03% | — |
| Master | Grow | Wall s | 80.426 | 86.344 | +5.918 | +7.36% | — |
| Master | Grow | CPU s | 80.720 | 84.180 | +3.460 | +4.29% | — |
| Master | Grow | Kernel s | 0.820 | 2.380 | +1.560 | +190.24% | — |
| Master | Grow | Process GB | 0.0646 | 8.2442 | +8.1797 | +12671.26% | — |
| Master | Grow | Guest requests | 1,501.0 | 185,292.0 | +183,791.0 | +12244.57% | — |
| Master | Grow | Major | 84.0 | 0.0 | -84.0 | -100.00% | — |
| Master | Grow | Peak MiB | 11,756.5 | 11,750.7 | -5.9 | -0.05% | — |
| Precise | Grow | Wall s | 83.649 | 86.344 | +2.695 | +3.22% | — |
| Precise | Grow | CPU s | 80.840 | 84.180 | +3.340 | +4.13% | — |
| Precise | Grow | Kernel s | 2.010 | 2.380 | +0.370 | +18.41% | — |
| Precise | Grow | Process GB | 8.2375 | 8.2442 | +0.0067 | +0.08% | — |
| Precise | Grow | Guest requests | 183,962.0 | 185,292.0 | +1,330.0 | +0.72% | — |
| Precise | Grow | Major | 552.0 | 0.0 | -552.0 | -100.00% | — |
| Precise | Grow | Peak MiB | 11,757.5 | 11,750.7 | -6.9 | -0.06% | — |
| Lead | Grow | Wall s | 84.144 | 86.344 | +2.200 | +2.61% | — |
| Lead | Grow | CPU s | 82.330 | 84.180 | +1.850 | +2.25% | — |
| Lead | Grow | Kernel s | 3.000 | 2.380 | -0.620 | -20.67% | — |
| Lead | Grow | Process GB | 8.2375 | 8.2442 | +0.0067 | +0.08% | — |
| Lead | Grow | Guest requests | 197,256.0 | 185,292.0 | -11,964.0 | -6.07% | — |
| Lead | Grow | Major | 0.0 | 0.0 | +0.0 | — | — |
| Lead | Grow | Peak MiB | 11,761.5 | 11,750.7 | -10.8 | -0.09% | — |

## End-to-end accounting for the later checkpoint

Read and CPU counters cover launch through the final pre-shutdown sample. The guest counts also include shutdown. The sum of the four clocks excludes setup, harness gaps and external verification. Each order includes a separate stock-reader restart outside the clocks.

| Order | Build | Launch s | Stop s | Sum s | Through scan GB | Through scan CPU s | Guest requests through stop | Missing spans | File refaults in scan |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first | Master | 9.270 | 1.071 | 122.075 | 11.647 | 158.940 | 6,247 | 11 | 50,093 |
| first | Precise | 9.684 | 1.079 | 137.875 | 11.419 | 190.110 | 412,966 | 182,843 | 1,772 |
| first | Rolling | 10.467 | 1.378 | 128.803 | 11.454 | 172.030 | 415,574 | 182,842 | 10,224 |
| first | Lead | 9.642 | 1.134 | 126.911 | 11.416 | 170.010 | 426,879 | 182,842 | 229 |
| second | Lead | 10.082 | 1.072 | 126.854 | 11.412 | 168.270 | 426,571 | 182,844 | 12 |
| second | Rolling | 9.770 | 1.433 | 129.103 | 11.412 | 169.940 | 416,173 | 182,842 | 22 |
| second | Precise | 12.150 | 1.024 | 127.382 | 11.412 | 164.170 | 413,363 | 182,845 | 140 |
| second | Master | 9.627 | 1.122 | 118.764 | 11.415 | 152.810 | 4,720 | 15 | 304 |
| growth | Master | 8.645 | 1.071 | 120.127 | 11.547 | 155.880 | 8,820 | 10 | 15,714 |
| growth | Grow | 9.050 | 1.289 | 126.156 | 11.422 | 167.150 | 414,779 | 182,842 | 1,660 |
| growth | Lead | 8.448 | 1.074 | 122.698 | 11.416 | 164.780 | 426,869 | 182,842 | 22 |
| growth | Precise | 8.534 | 1.125 | 123.049 | 11.418 | 164.880 | 413,687 | 182,842 | 13 |
