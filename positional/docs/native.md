# Individual observations and matched changes

See the [run ledger](../results/runs.csv) for raw bytes, worker CPU, cache state, hashes, write counters, startup, shutdown and compaction. A guest request is a completed virtual device read. Process GB are decimal. CPU is summed across node threads. Peak RSS is the node high-water mark through each interval. The two phases of a live test use the same process. The repeat RPCs use a second timed pass on the same process. The warm and fresh scan runs have one observation per build.

## Validation from 965,000 through 965,288

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first | Master | 56.496 | 134.850 | 3.590 | 11.3612 | 4,624 | 11.3614 | 2,222 | 452,204 | 538.23 | 11,459.5 |
| first | Precise | 67.620 | 169.890 | 16.950 | 5.0244 | 489,394 | 5.0244 | 348 | 815,327 | 538.27 | 5,656.5 |
| first | Copy | 61.523 | 157.120 | 23.470 | 5.0240 | 489,459 | 5.0243 | 332 | 284,452 | 538.21 | 1,227.7 |
| first | Keep | 60.048 | 154.230 | 22.890 | 5.0247 | 489,406 | 5.0247 | 332 | 280,676 | 538.20 | 1,251.9 |
| second | Keep | 69.020 | 166.770 | 26.530 | 5.0240 | 489,445 | 5.0243 | 330 | 290,331 | 538.11 | 1,250.0 |
| second | Copy | 64.111 | 159.820 | 24.490 | 5.0240 | 489,370 | 5.0240 | 330 | 267,902 | 538.20 | 1,228.0 |
| second | Precise | 59.794 | 151.740 | 14.110 | 5.0240 | 489,371 | 5.0240 | 344 | 820,831 | 538.27 | 5,663.7 |
| second | Master | 59.345 | 139.210 | 4.710 | 11.3612 | 4,503 | 11.3612 | 2,221 | 425,555 | 538.21 | 11,467.7 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 57.920 | 63.707 | +5.787 | +9.99% | +0.449 to +11.124 |
| Master | Precise | CPU s | 137.030 | 160.815 | +23.785 | +17.36% | +12.530 to +35.040 |
| Master | Precise | Kernel s | 4.150 | 15.530 | +11.380 | +274.22% | +9.400 to +13.360 |
| Master | Precise | Process GB | 11.3612 | 5.0242 | -6.3370 | -55.78% | -6.3373 to -6.3368 |
| Master | Precise | Guest requests | 4,563.5 | 489,382.5 | +484,819.0 | +10623.84% | +484,770.0 to +484,868.0 |
| Master | Precise | Major | 2,221.5 | 346.0 | -1,875.5 | -84.42% | -1,877.0 to -1,874.0 |
| Master | Precise | Peak MiB | 11,463.6 | 5,660.1 | -5,803.5 | -50.63% | -5,804.0 to -5,803.0 |
| Master | Copy | Wall s | 57.920 | 62.817 | +4.897 | +8.45% | +4.766 to +5.027 |
| Master | Copy | CPU s | 137.030 | 158.470 | +21.440 | +15.65% | +20.610 to +22.270 |
| Master | Copy | Kernel s | 4.150 | 23.980 | +19.830 | +477.83% | +19.780 to +19.880 |
| Master | Copy | Process GB | 11.3612 | 5.0240 | -6.3373 | -55.78% | -6.3373 to -6.3372 |
| Master | Copy | Guest requests | 4,563.5 | 489,414.5 | +484,851.0 | +10624.54% | +484,835.0 to +484,867.0 |
| Master | Copy | Major | 2,221.5 | 331.0 | -1,890.5 | -85.10% | -1,891.0 to -1,890.0 |
| Master | Copy | Peak MiB | 11,463.6 | 1,227.9 | -10,235.8 | -89.29% | -10,239.8 to -10,231.8 |
| Precise | Copy | Wall s | 63.707 | 62.817 | -0.890 | -1.40% | -6.097 to +4.317 |
| Precise | Copy | CPU s | 160.815 | 158.470 | -2.345 | -1.46% | -12.770 to +8.080 |
| Precise | Copy | Kernel s | 15.530 | 23.980 | +8.450 | +54.41% | +6.520 to +10.380 |
| Precise | Copy | Process GB | 5.0242 | 5.0240 | -0.0002 | -0.00% | -0.0004 to -0.0000 |
| Precise | Copy | Guest requests | 489,382.5 | 489,414.5 | +32.0 | +0.01% | -1.0 to +65.0 |
| Precise | Copy | Major | 346.0 | 331.0 | -15.0 | -4.34% | -16.0 to -14.0 |
| Precise | Copy | Peak MiB | 5,660.1 | 1,227.9 | -4,432.3 | -78.31% | -4,435.7 to -4,428.8 |
| Master | Keep | Wall s | 57.920 | 64.534 | +6.614 | +11.42% | +3.552 to +9.676 |
| Master | Keep | CPU s | 137.030 | 160.500 | +23.470 | +17.13% | +19.380 to +27.560 |
| Master | Keep | Kernel s | 4.150 | 24.710 | +20.560 | +495.42% | +19.300 to +21.820 |
| Master | Keep | Process GB | 11.3612 | 5.0244 | -6.3369 | -55.78% | -6.3372 to -6.3365 |
| Master | Keep | Guest requests | 4,563.5 | 489,425.5 | +484,862.0 | +10624.78% | +484,782.0 to +484,942.0 |
| Master | Keep | Major | 2,221.5 | 331.0 | -1,890.5 | -85.10% | -1,891.0 to -1,890.0 |
| Master | Keep | Peak MiB | 11,463.6 | 1,250.9 | -10,212.7 | -89.09% | -10,217.7 to -10,207.6 |
| Precise | Keep | Wall s | 63.707 | 64.534 | +0.827 | +1.30% | -7.572 to +9.227 |
| Precise | Keep | CPU s | 160.815 | 160.500 | -0.315 | -0.20% | -15.660 to +15.030 |
| Precise | Keep | Kernel s | 15.530 | 24.710 | +9.180 | +59.11% | +5.940 to +12.420 |
| Precise | Keep | Process GB | 5.0242 | 5.0244 | +0.0002 | +0.00% | +0.0000 to +0.0003 |
| Precise | Keep | Guest requests | 489,382.5 | 489,425.5 | +43.0 | +0.01% | +12.0 to +74.0 |
| Precise | Keep | Major | 346.0 | 331.0 | -15.0 | -4.34% | -16.0 to -14.0 |
| Precise | Keep | Peak MiB | 5,660.1 | 1,250.9 | -4,409.2 | -77.90% | -4,413.7 to -4,404.7 |
| Copy | Keep | Wall s | 62.817 | 64.534 | +1.717 | +2.73% | -1.475 to +4.909 |
| Copy | Keep | CPU s | 158.470 | 160.500 | +2.030 | +1.28% | -2.890 to +6.950 |
| Copy | Keep | Kernel s | 23.980 | 24.710 | +0.730 | +3.04% | -0.580 to +2.040 |
| Copy | Keep | Process GB | 5.0240 | 5.0244 | +0.0004 | +0.01% | +0.0000 to +0.0007 |
| Copy | Keep | Guest requests | 489,414.5 | 489,425.5 | +11.0 | +0.00% | -53.0 to +75.0 |
| Copy | Keep | Major | 331.0 | 331.0 | +0.0 | +0.00% | +0.0 to +0.0 |
| Copy | Keep | Peak MiB | 1,227.9 | 1,250.9 | +23.1 | +1.88% | +22.0 to +24.1 |

## Full UTXO hash after that validation

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first | Master | 77.058 | 77.460 | 0.750 | 0.0005 | 180 | 0.0008 | 59 | 36,829 | 96.37 | 11,843.0 |
| first | Precise | 87.575 | 82.100 | 2.220 | 6.3454 | 309,362 | 6.3454 | 817 | 184,535 | 96.37 | 11,824.5 |
| first | Copy | 84.535 | 81.550 | 2.310 | 6.3533 | 309,682 | 6.3535 | 820 | 199,906 | 96.34 | 11,817.9 |
| first | Keep | 82.880 | 79.200 | 2.240 | 6.3804 | 308,963 | 6.3804 | 817 | 199,846 | 96.35 | 11,833.6 |
| second | Keep | 86.427 | 83.070 | 2.340 | 6.3459 | 309,376 | 6.3459 | 817 | 199,982 | 96.34 | 11,855.2 |
| second | Copy | 82.773 | 79.840 | 2.190 | 6.3684 | 309,204 | 6.3689 | 822 | 200,135 | 96.35 | 11,822.7 |
| second | Precise | 81.542 | 78.390 | 2.170 | 6.3457 | 309,368 | 6.3458 | 816 | 184,433 | 96.37 | 11,831.8 |
| second | Master | 76.995 | 77.270 | 0.290 | 0.0038 | 293 | 0.0039 | 63 | 37,183 | 96.36 | 11,850.4 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 77.026 | 84.558 | +7.532 | +9.78% | +4.546 to +10.517 |
| Master | Precise | CPU s | 77.365 | 80.245 | +2.880 | +3.72% | +1.120 to +4.640 |
| Master | Precise | Kernel s | 0.520 | 2.195 | +1.675 | +322.12% | +1.470 to +1.880 |
| Master | Precise | Process GB | 0.0022 | 6.3455 | +6.3434 | +292478.94% | +6.3419 to +6.3449 |
| Master | Precise | Guest requests | 236.5 | 309,365.0 | +309,128.5 | +130709.73% | +309,075.0 to +309,182.0 |
| Master | Precise | Major | 61.0 | 816.5 | +755.5 | +1238.52% | +753.0 to +758.0 |
| Master | Precise | Peak MiB | 11,846.7 | 11,828.2 | -18.5 | -0.16% | -18.6 to -18.5 |
| Master | Copy | Wall s | 77.026 | 83.654 | +6.628 | +8.60% | +5.778 to +7.477 |
| Master | Copy | CPU s | 77.365 | 80.695 | +3.330 | +4.30% | +2.570 to +4.090 |
| Master | Copy | Kernel s | 0.520 | 2.250 | +1.730 | +332.69% | +1.560 to +1.900 |
| Master | Copy | Process GB | 0.0022 | 6.3608 | +6.3587 | +293184.32% | +6.3528 to +6.3646 |
| Master | Copy | Guest requests | 236.5 | 309,443.0 | +309,206.5 | +130742.71% | +308,911.0 to +309,502.0 |
| Master | Copy | Major | 61.0 | 821.0 | +760.0 | +1245.90% | +759.0 to +761.0 |
| Master | Copy | Peak MiB | 11,846.7 | 11,820.3 | -26.4 | -0.22% | -27.7 to -25.1 |
| Precise | Copy | Wall s | 84.558 | 83.654 | -0.904 | -1.07% | -3.040 to +1.232 |
| Precise | Copy | CPU s | 80.245 | 80.695 | +0.450 | +0.56% | -0.550 to +1.450 |
| Precise | Copy | Kernel s | 2.195 | 2.250 | +0.055 | +2.51% | +0.020 to +0.090 |
| Precise | Copy | Process GB | 6.3455 | 6.3608 | +0.0153 | +0.24% | +0.0079 to +0.0227 |
| Precise | Copy | Guest requests | 309,365.0 | 309,443.0 | +78.0 | +0.03% | -164.0 to +320.0 |
| Precise | Copy | Major | 816.5 | 821.0 | +4.5 | +0.55% | +3.0 to +6.0 |
| Precise | Copy | Peak MiB | 11,828.2 | 11,820.3 | -7.9 | -0.07% | -9.1 to -6.6 |
| Master | Keep | Wall s | 77.026 | 84.653 | +7.627 | +9.90% | +5.822 to +9.432 |
| Master | Keep | CPU s | 77.365 | 81.135 | +3.770 | +4.87% | +1.740 to +5.800 |
| Master | Keep | Kernel s | 0.520 | 2.290 | +1.770 | +340.38% | +1.490 to +2.050 |
| Master | Keep | Process GB | 0.0022 | 6.3631 | +6.3610 | +293289.33% | +6.3420 to +6.3799 |
| Master | Keep | Guest requests | 236.5 | 309,169.5 | +308,933.0 | +130627.06% | +308,783.0 to +309,083.0 |
| Master | Keep | Major | 61.0 | 817.0 | +756.0 | +1239.34% | +754.0 to +758.0 |
| Master | Keep | Peak MiB | 11,846.7 | 11,844.4 | -2.3 | -0.02% | -9.4 to +4.7 |
| Precise | Keep | Wall s | 84.558 | 84.653 | +0.095 | +0.11% | -4.695 to +4.885 |
| Precise | Keep | CPU s | 80.245 | 81.135 | +0.890 | +1.11% | -2.900 to +4.680 |
| Precise | Keep | Kernel s | 2.195 | 2.290 | +0.095 | +4.33% | +0.020 to +0.170 |
| Precise | Keep | Process GB | 6.3455 | 6.3631 | +0.0176 | +0.28% | +0.0001 to +0.0350 |
| Precise | Keep | Guest requests | 309,365.0 | 309,169.5 | -195.5 | -0.06% | -399.0 to +8.0 |
| Precise | Keep | Major | 816.5 | 817.0 | +0.5 | +0.06% | +0.0 to +1.0 |
| Precise | Keep | Peak MiB | 11,828.2 | 11,844.4 | +16.2 | +0.14% | +9.1 to +23.3 |
| Copy | Keep | Wall s | 83.654 | 84.653 | +0.999 | +1.19% | -1.655 to +3.654 |
| Copy | Keep | CPU s | 80.695 | 81.135 | +0.440 | +0.55% | -2.350 to +3.230 |
| Copy | Keep | Kernel s | 2.250 | 2.290 | +0.040 | +1.78% | -0.070 to +0.150 |
| Copy | Keep | Process GB | 6.3608 | 6.3631 | +0.0023 | +0.04% | -0.0226 to +0.0271 |
| Copy | Keep | Guest requests | 309,443.0 | 309,169.5 | -273.5 | -0.09% | -719.0 to +172.0 |
| Copy | Keep | Major | 821.0 | 817.0 | -4.0 | -0.49% | -5.0 to -3.0 |
| Copy | Keep | Peak MiB | 11,820.3 | 11,844.4 | +24.1 | +0.20% | +15.7 to +32.5 |

## Validation from 965,000 through 965,036 under pressure

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pressure | Precise | 8.665 | 21.880 | 3.160 | 2.0259 | 80,822 | 2.0259 | 338 | 187,769 | 65.10 | 2,092.7 |
| pressure | Master | 62.408 | 111.820 | 87.230 | 199.5496 | 757,863 | 199.5499 | 52,051 | 250,564 | 65.67 | 1,108.5 |
| pressure | Keep | 9.764 | 25.050 | 4.980 | 2.0239 | 80,919 | 2.0239 | 331 | 95,445 | 65.09 | 1,049.6 |
| pressure | Copy | 9.090 | 23.350 | 4.660 | 2.0239 | 80,800 | 2.0239 | 330 | 94,497 | 65.11 | 1,047.0 |
| reverse | Copy | 8.916 | 23.120 | 4.670 | 2.0239 | 80,808 | 2.0239 | 330 | 94,942 | 65.12 | 1,047.7 |
| reverse | Keep | 13.119 | 22.570 | 4.650 | 2.0239 | 81,368 | 2.0282 | 330 | 96,141 | 65.09 | 1,052.5 |
| reverse | Master | 60.141 | 122.470 | 94.810 | 201.0403 | 778,057 | 201.0406 | 52,984 | 252,475 | 65.64 | 1,093.0 |
| reverse | Precise | 9.956 | 27.460 | 3.570 | 2.0239 | 80,988 | 2.0239 | 338 | 187,798 | 65.10 | 2,076.4 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 61.275 | 9.310 | -51.964 | -84.81% | -53.743 to -50.186 |
| Master | Precise | CPU s | 117.145 | 24.670 | -92.475 | -78.94% | -95.010 to -89.940 |
| Master | Precise | Kernel s | 91.020 | 3.365 | -87.655 | -96.30% | -91.240 to -84.070 |
| Master | Precise | Process GB | 200.2950 | 2.0249 | -198.2701 | -98.99% | -199.0165 to -197.5238 |
| Master | Precise | Guest requests | 767,960.0 | 80,905.0 | -687,055.0 | -89.46% | -697,069.0 to -677,041.0 |
| Master | Precise | Major | 52,517.5 | 338.0 | -52,179.5 | -99.36% | -52,646.0 to -51,713.0 |
| Master | Precise | Peak MiB | 1,100.7 | 2,084.5 | +983.8 | +89.38% | +983.5 to +984.2 |
| Master | Copy | Wall s | 61.275 | 9.003 | -52.272 | -85.31% | -53.318 to -51.225 |
| Master | Copy | CPU s | 117.145 | 23.235 | -93.910 | -80.17% | -99.350 to -88.470 |
| Master | Copy | Kernel s | 91.020 | 4.665 | -86.355 | -94.87% | -90.140 to -82.570 |
| Master | Copy | Process GB | 200.2950 | 2.0239 | -198.2711 | -98.99% | -199.0164 to -197.5257 |
| Master | Copy | Guest requests | 767,960.0 | 80,804.0 | -687,156.0 | -89.48% | -697,249.0 to -677,063.0 |
| Master | Copy | Major | 52,517.5 | 330.0 | -52,187.5 | -99.37% | -52,654.0 to -51,721.0 |
| Master | Copy | Peak MiB | 1,100.7 | 1,047.3 | -53.4 | -4.85% | -61.5 to -45.3 |
| Precise | Copy | Wall s | 9.310 | 9.003 | -0.307 | -3.30% | -1.040 to +0.425 |
| Precise | Copy | CPU s | 24.670 | 23.235 | -1.435 | -5.82% | -4.340 to +1.470 |
| Precise | Copy | Kernel s | 3.365 | 4.665 | +1.300 | +38.63% | +1.100 to +1.500 |
| Precise | Copy | Process GB | 2.0249 | 2.0239 | -0.0010 | -0.05% | -0.0020 to +0.0000 |
| Precise | Copy | Guest requests | 80,905.0 | 80,804.0 | -101.0 | -0.12% | -180.0 to -22.0 |
| Precise | Copy | Major | 338.0 | 330.0 | -8.0 | -2.37% | -8.0 to -8.0 |
| Precise | Copy | Peak MiB | 2,084.5 | 1,047.3 | -1,037.2 | -49.76% | -1,045.7 to -1,028.8 |
| Master | Keep | Wall s | 61.275 | 11.441 | -49.833 | -81.33% | -52.644 to -47.022 |
| Master | Keep | CPU s | 117.145 | 23.810 | -93.335 | -79.67% | -99.900 to -86.770 |
| Master | Keep | Kernel s | 91.020 | 4.815 | -86.205 | -94.71% | -90.160 to -82.250 |
| Master | Keep | Process GB | 200.2950 | 2.0239 | -198.2711 | -98.99% | -199.0164 to -197.5258 |
| Master | Keep | Guest requests | 767,960.0 | 81,143.5 | -686,816.5 | -89.43% | -696,689.0 to -676,944.0 |
| Master | Keep | Major | 52,517.5 | 330.5 | -52,187.0 | -99.37% | -52,654.0 to -51,720.0 |
| Master | Keep | Peak MiB | 1,100.7 | 1,051.0 | -49.7 | -4.52% | -58.9 to -40.5 |
| Precise | Keep | Wall s | 9.310 | 11.441 | +2.131 | +22.89% | +1.099 to +3.164 |
| Precise | Keep | CPU s | 24.670 | 23.810 | -0.860 | -3.49% | -4.890 to +3.170 |
| Precise | Keep | Kernel s | 3.365 | 4.815 | +1.450 | +43.09% | +1.080 to +1.820 |
| Precise | Keep | Process GB | 2.0249 | 2.0239 | -0.0010 | -0.05% | -0.0020 to +0.0000 |
| Precise | Keep | Guest requests | 80,905.0 | 81,143.5 | +238.5 | +0.29% | +97.0 to +380.0 |
| Precise | Keep | Major | 338.0 | 330.5 | -7.5 | -2.22% | -8.0 to -7.0 |
| Precise | Keep | Peak MiB | 2,084.5 | 1,051.0 | -1,033.5 | -49.58% | -1,043.1 to -1,023.9 |
| Copy | Keep | Wall s | 9.003 | 11.441 | +2.439 | +27.09% | +0.674 to +4.204 |
| Copy | Keep | CPU s | 23.235 | 23.810 | +0.575 | +2.47% | -0.550 to +1.700 |
| Copy | Keep | Kernel s | 4.665 | 4.815 | +0.150 | +3.22% | -0.020 to +0.320 |
| Copy | Keep | Process GB | 2.0239 | 2.0239 | -0.0000 | -0.00% | -0.0000 to -0.0000 |
| Copy | Keep | Guest requests | 80,804.0 | 81,143.5 | +339.5 | +0.42% | +119.0 to +560.0 |
| Copy | Keep | Major | 330.0 | 330.5 | +0.5 | +0.15% | +0.0 to +1.0 |
| Copy | Keep | Peak MiB | 1,047.3 | 1,051.0 | +3.7 | +0.35% | +2.6 to +4.8 |

## Warm validation from 965,144 through 965,288

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| hot | Copy | 28.868 | 70.310 | 6.950 | 0.0000 | 2 | 0.0000 | 0 | 127,973 | 266.49 | 1,163.3 |
| hot | Precise | 28.415 | 68.700 | 3.230 | 0.0000 | 8 | 0.0000 | 0 | 268,924 | 266.57 | 9,607.9 |
| hot | Master | 27.176 | 66.020 | 2.890 | 0.0000 | 12 | 0.0000 | 2 | 261,446 | 266.52 | 9,611.7 |
| hot | Keep | 27.221 | 66.270 | 5.030 | 0.0003 | 68 | 0.0003 | 0 | 126,550 | 266.62 | 1,190.0 |

### Differences between single observations

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 27.176 | 28.415 | +1.239 | +4.56% | — |
| Master | Precise | CPU s | 66.020 | 68.700 | +2.680 | +4.06% | — |
| Master | Precise | Kernel s | 2.890 | 3.230 | +0.340 | +11.76% | — |
| Master | Precise | Process GB | 0.0000 | 0.0000 | -0.0000 | -27.27% | — |
| Master | Precise | Guest requests | 12.0 | 8.0 | -4.0 | -33.33% | — |
| Master | Precise | Major | 2.0 | 0.0 | -2.0 | -100.00% | — |
| Master | Precise | Peak MiB | 9,611.7 | 9,607.9 | -3.8 | -0.04% | — |
| Master | Copy | Wall s | 27.176 | 28.868 | +1.692 | +6.23% | — |
| Master | Copy | CPU s | 66.020 | 70.310 | +4.290 | +6.50% | — |
| Master | Copy | Kernel s | 2.890 | 6.950 | +4.060 | +140.48% | — |
| Master | Copy | Process GB | 0.0000 | 0.0000 | -0.0000 | -81.82% | — |
| Master | Copy | Guest requests | 12.0 | 2.0 | -10.0 | -83.33% | — |
| Master | Copy | Major | 2.0 | 0.0 | -2.0 | -100.00% | — |
| Master | Copy | Peak MiB | 9,611.7 | 1,163.3 | -8,448.4 | -87.90% | — |
| Precise | Copy | Wall s | 28.415 | 28.868 | +0.453 | +1.60% | — |
| Precise | Copy | CPU s | 68.700 | 70.310 | +1.610 | +2.34% | — |
| Precise | Copy | Kernel s | 3.230 | 6.950 | +3.720 | +115.17% | — |
| Precise | Copy | Process GB | 0.0000 | 0.0000 | -0.0000 | -75.00% | — |
| Precise | Copy | Guest requests | 8.0 | 2.0 | -6.0 | -75.00% | — |
| Precise | Copy | Major | 0.0 | 0.0 | +0.0 | — | — |
| Precise | Copy | Peak MiB | 9,607.9 | 1,163.3 | -8,444.5 | -87.89% | — |
| Master | Keep | Wall s | 27.176 | 27.221 | +0.045 | +0.17% | — |
| Master | Keep | CPU s | 66.020 | 66.270 | +0.250 | +0.38% | — |
| Master | Keep | Kernel s | 2.890 | 5.030 | +2.140 | +74.05% | — |
| Master | Keep | Process GB | 0.0000 | 0.0003 | +0.0002 | +518.18% | — |
| Master | Keep | Guest requests | 12.0 | 68.0 | +56.0 | +466.67% | — |
| Master | Keep | Major | 2.0 | 0.0 | -2.0 | -100.00% | — |
| Master | Keep | Peak MiB | 9,611.7 | 1,190.0 | -8,421.7 | -87.62% | — |
| Precise | Keep | Wall s | 28.415 | 27.221 | -1.194 | -4.20% | — |
| Precise | Keep | CPU s | 68.700 | 66.270 | -2.430 | -3.54% | — |
| Precise | Keep | Kernel s | 3.230 | 5.030 | +1.800 | +55.73% | — |
| Precise | Keep | Process GB | 0.0000 | 0.0003 | +0.0002 | +750.00% | — |
| Precise | Keep | Guest requests | 8.0 | 68.0 | +60.0 | +750.00% | — |
| Precise | Keep | Major | 0.0 | 0.0 | +0.0 | — | — |
| Precise | Keep | Peak MiB | 9,607.9 | 1,190.0 | -8,417.9 | -87.61% | — |
| Copy | Keep | Wall s | 28.868 | 27.221 | -1.647 | -5.71% | — |
| Copy | Keep | CPU s | 70.310 | 66.270 | -4.040 | -5.75% | — |
| Copy | Keep | Kernel s | 6.950 | 5.030 | -1.920 | -27.63% | — |
| Copy | Keep | Process GB | 0.0000 | 0.0003 | +0.0003 | +3300.00% | — |
| Copy | Keep | Guest requests | 2.0 | 68.0 | +66.0 | +3300.00% | — |
| Copy | Keep | Major | 0.0 | 0.0 | +0.0 | — | — |
| Copy | Keep | Peak MiB | 1,163.3 | 1,190.0 | +26.6 | +2.29% | — |

## Lookup RPCs at 965,000

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sparse | Copy | 4.855 | 2.150 | 0.690 | 1.4861 | 13,907 | 1.4861 | 329 | 8,737 | 0.00 | 728.7 |
| sparse | Master | 12.679 | 2.660 | 1.010 | 11.2699 | 4,904 | 11.2702 | 2,075 | 21,629 | 0.00 | 1,645.0 |
| sparse | Keep | 5.195 | 2.030 | 0.920 | 1.4861 | 14,003 | 1.4861 | 329 | 10,672 | 0.00 | 736.1 |
| sparse | Precise | 5.843 | 2.050 | 0.870 | 1.4861 | 14,308 | 1.4861 | 329 | 24,160 | 0.00 | 920.7 |
| back | Precise | 4.868 | 2.290 | 0.730 | 1.4861 | 14,055 | 1.4861 | 329 | 24,151 | 0.00 | 920.3 |
| back | Keep | 4.461 | 1.720 | 0.780 | 1.4861 | 14,400 | 1.4861 | 329 | 10,678 | 0.00 | 736.2 |
| back | Master | 7.128 | 2.200 | 0.890 | 11.2699 | 4,400 | 11.2699 | 2,075 | 21,645 | 0.00 | 1,645.1 |
| back | Copy | 5.232 | 2.180 | 0.790 | 1.4861 | 14,284 | 1.4861 | 329 | 8,728 | 0.00 | 728.6 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 9.904 | 5.355 | -4.548 | -45.92% | -6.836 to -2.261 |
| Master | Precise | CPU s | 2.430 | 2.170 | -0.260 | -10.70% | -0.610 to +0.090 |
| Master | Precise | Kernel s | 0.950 | 0.800 | -0.150 | -15.79% | -0.160 to -0.140 |
| Master | Precise | Process GB | 11.2699 | 1.4861 | -9.7837 | -86.81% | -9.7837 to -9.7837 |
| Master | Precise | Guest requests | 4,652.0 | 14,181.5 | +9,529.5 | +204.85% | +9,404.0 to +9,655.0 |
| Master | Precise | Major | 2,075.0 | 329.0 | -1,746.0 | -84.14% | -1,746.0 to -1,746.0 |
| Master | Precise | Peak MiB | 1,645.0 | 920.5 | -724.5 | -44.04% | -724.8 to -724.3 |
| Master | Copy | Wall s | 9.904 | 5.043 | -4.861 | -49.08% | -7.825 to -1.897 |
| Master | Copy | CPU s | 2.430 | 2.165 | -0.265 | -10.91% | -0.510 to -0.020 |
| Master | Copy | Kernel s | 0.950 | 0.740 | -0.210 | -22.11% | -0.320 to -0.100 |
| Master | Copy | Process GB | 11.2699 | 1.4861 | -9.7837 | -86.81% | -9.7837 to -9.7837 |
| Master | Copy | Guest requests | 4,652.0 | 14,095.5 | +9,443.5 | +203.00% | +9,003.0 to +9,884.0 |
| Master | Copy | Major | 2,075.0 | 329.0 | -1,746.0 | -84.14% | -1,746.0 to -1,746.0 |
| Master | Copy | Peak MiB | 1,645.0 | 728.7 | -916.3 | -55.70% | -916.4 to -916.3 |
| Precise | Copy | Wall s | 5.355 | 5.043 | -0.312 | -5.83% | -0.989 to +0.364 |
| Precise | Copy | CPU s | 2.170 | 2.165 | -0.005 | -0.23% | -0.110 to +0.100 |
| Precise | Copy | Kernel s | 0.800 | 0.740 | -0.060 | -7.50% | -0.180 to +0.060 |
| Precise | Copy | Process GB | 1.4861 | 1.4861 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Precise | Copy | Guest requests | 14,181.5 | 14,095.5 | -86.0 | -0.61% | -401.0 to +229.0 |
| Precise | Copy | Major | 329.0 | 329.0 | +0.0 | +0.00% | +0.0 to +0.0 |
| Precise | Copy | Peak MiB | 920.5 | 728.7 | -191.8 | -20.84% | -192.0 to -191.7 |
| Master | Keep | Wall s | 9.904 | 4.828 | -5.075 | -51.25% | -7.484 to -2.667 |
| Master | Keep | CPU s | 2.430 | 1.875 | -0.555 | -22.84% | -0.630 to -0.480 |
| Master | Keep | Kernel s | 0.950 | 0.850 | -0.100 | -10.53% | -0.110 to -0.090 |
| Master | Keep | Process GB | 11.2699 | 1.4861 | -9.7837 | -86.81% | -9.7837 to -9.7837 |
| Master | Keep | Guest requests | 4,652.0 | 14,201.5 | +9,549.5 | +205.28% | +9,099.0 to +10,000.0 |
| Master | Keep | Major | 2,075.0 | 329.0 | -1,746.0 | -84.14% | -1,746.0 to -1,746.0 |
| Master | Keep | Peak MiB | 1,645.0 | 736.1 | -908.9 | -55.25% | -908.9 to -908.9 |
| Precise | Keep | Wall s | 5.355 | 4.828 | -0.527 | -9.84% | -0.648 to -0.406 |
| Precise | Keep | CPU s | 2.170 | 1.875 | -0.295 | -13.59% | -0.570 to -0.020 |
| Precise | Keep | Kernel s | 0.800 | 0.850 | +0.050 | +6.25% | +0.050 to +0.050 |
| Precise | Keep | Process GB | 1.4861 | 1.4861 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Precise | Keep | Guest requests | 14,181.5 | 14,201.5 | +20.0 | +0.14% | -305.0 to +345.0 |
| Precise | Keep | Major | 329.0 | 329.0 | +0.0 | +0.00% | +0.0 to +0.0 |
| Precise | Keep | Peak MiB | 920.5 | 736.1 | -184.4 | -20.03% | -184.6 to -184.1 |
| Copy | Keep | Wall s | 5.043 | 4.828 | -0.215 | -4.26% | -0.770 to +0.341 |
| Copy | Keep | CPU s | 2.165 | 1.875 | -0.290 | -13.39% | -0.460 to -0.120 |
| Copy | Keep | Kernel s | 0.740 | 0.850 | +0.110 | +14.86% | -0.010 to +0.230 |
| Copy | Keep | Process GB | 1.4861 | 1.4861 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Copy | Keep | Guest requests | 14,095.5 | 14,201.5 | +106.0 | +0.75% | +96.0 to +116.0 |
| Copy | Keep | Major | 329.0 | 329.0 | +0.0 | +0.00% | +0.0 to +0.0 |
| Copy | Keep | Peak MiB | 728.7 | 736.1 | +7.5 | +1.02% | +7.4 to +7.5 |

## Same lookup RPCs on the same process

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sparse | Copy | 0.369 | 0.220 | 0.000 | 0.0000 | 0 | 0.0000 | 0 | 5 | 0.00 | 728.7 |
| sparse | Master | 0.329 | 0.230 | 0.000 | 0.0000 | 0 | 0.0000 | 0 | 8 | 0.00 | 1,645.0 |
| sparse | Keep | 0.683 | 0.240 | 0.000 | 0.0000 | 0 | 0.0000 | 0 | 16 | 0.00 | 736.2 |
| sparse | Precise | 0.692 | 0.230 | 0.010 | 0.0000 | 0 | 0.0000 | 0 | 10 | 0.00 | 920.7 |
| back | Precise | 0.577 | 0.280 | 0.020 | 0.0000 | 0 | 0.0000 | 0 | 14 | 0.00 | 920.4 |
| back | Keep | 0.727 | 0.240 | 0.010 | 0.0000 | 0 | 0.0000 | 0 | 11 | 0.00 | 736.2 |
| back | Master | 0.556 | 0.260 | 0.010 | 0.0000 | 0 | 0.0000 | 0 | 8 | 0.00 | 1,645.1 |
| back | Copy | 0.411 | 0.220 | 0.000 | 0.0000 | 0 | 0.0000 | 0 | 9 | 0.00 | 728.7 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 0.442 | 0.634 | +0.192 | +43.39% | +0.021 to +0.363 |
| Master | Precise | CPU s | 0.245 | 0.255 | +0.010 | +4.08% | -0.000 to +0.020 |
| Master | Precise | Kernel s | 0.005 | 0.015 | +0.010 | +200.00% | +0.010 to +0.010 |
| Master | Precise | Process GB | 0.0000 | 0.0000 | +0.0000 | — | +0.0000 to +0.0000 |
| Master | Precise | Guest requests | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Precise | Major | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Precise | Peak MiB | 1,645.1 | 920.5 | -724.5 | -44.04% | -724.7 to -724.3 |
| Master | Copy | Wall s | 0.442 | 0.390 | -0.052 | -11.80% | -0.144 to +0.040 |
| Master | Copy | CPU s | 0.245 | 0.220 | -0.025 | -10.20% | -0.040 to -0.010 |
| Master | Copy | Kernel s | 0.005 | 0.000 | -0.005 | -100.00% | -0.010 to +0.000 |
| Master | Copy | Process GB | 0.0000 | 0.0000 | +0.0000 | — | +0.0000 to +0.0000 |
| Master | Copy | Guest requests | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Copy | Major | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Copy | Peak MiB | 1,645.1 | 728.7 | -916.3 | -55.70% | -916.4 to -916.3 |
| Precise | Copy | Wall s | 0.634 | 0.390 | -0.244 | -38.49% | -0.323 to -0.165 |
| Precise | Copy | CPU s | 0.255 | 0.220 | -0.035 | -13.73% | -0.060 to -0.010 |
| Precise | Copy | Kernel s | 0.015 | 0.000 | -0.015 | -100.00% | -0.020 to -0.010 |
| Precise | Copy | Process GB | 0.0000 | 0.0000 | +0.0000 | — | +0.0000 to +0.0000 |
| Precise | Copy | Guest requests | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Precise | Copy | Major | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Precise | Copy | Peak MiB | 920.5 | 728.7 | -191.8 | -20.84% | -192.0 to -191.7 |
| Master | Keep | Wall s | 0.442 | 0.705 | +0.263 | +59.50% | +0.172 to +0.354 |
| Master | Keep | CPU s | 0.245 | 0.240 | -0.005 | -2.04% | -0.020 to +0.010 |
| Master | Keep | Kernel s | 0.005 | 0.005 | +0.000 | +0.00% | +0.000 to +0.000 |
| Master | Keep | Process GB | 0.0000 | 0.0000 | +0.0000 | — | +0.0000 to +0.0000 |
| Master | Keep | Guest requests | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Keep | Major | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Keep | Peak MiB | 1,645.1 | 736.2 | -908.9 | -55.25% | -908.9 to -908.8 |
| Precise | Keep | Wall s | 0.634 | 0.705 | +0.071 | +11.24% | -0.008 to +0.151 |
| Precise | Keep | CPU s | 0.255 | 0.240 | -0.015 | -5.88% | -0.040 to +0.010 |
| Precise | Keep | Kernel s | 0.015 | 0.005 | -0.010 | -66.67% | -0.010 to -0.010 |
| Precise | Keep | Process GB | 0.0000 | 0.0000 | +0.0000 | — | +0.0000 to +0.0000 |
| Precise | Keep | Guest requests | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Precise | Keep | Major | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Precise | Keep | Peak MiB | 920.5 | 736.2 | -184.4 | -20.03% | -184.6 to -184.1 |
| Copy | Keep | Wall s | 0.390 | 0.705 | +0.315 | +80.84% | +0.315 to +0.316 |
| Copy | Keep | CPU s | 0.220 | 0.240 | +0.020 | +9.09% | +0.020 to +0.020 |
| Copy | Keep | Kernel s | 0.000 | 0.005 | +0.005 | — | +0.000 to +0.010 |
| Copy | Keep | Process GB | 0.0000 | 0.0000 | +0.0000 | — | +0.0000 to +0.0000 |
| Copy | Keep | Guest requests | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Copy | Keep | Major | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Copy | Keep | Peak MiB | 728.7 | 736.2 | +7.5 | +1.03% | +7.4 to +7.6 |

## Full UTXO hash from a fresh node at 965,000

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| cold | Keep | 80.911 | 78.980 | 1.180 | 11.3696 | 4,358 | 11.3696 | 658 | 157,950 | 0.01 | 11,235.3 |
| cold | Precise | 83.883 | 81.730 | 1.220 | 11.3696 | 4,018 | 11.3697 | 659 | 157,936 | 0.01 | 11,231.9 |
| cold | Copy | 85.681 | 82.970 | 1.250 | 11.3696 | 4,011 | 11.3696 | 658 | 157,956 | 0.01 | 11,234.6 |
| cold | Master | 80.521 | 78.450 | 1.230 | 11.3612 | 3,894 | 11.3612 | 658 | 157,940 | 0.01 | 11,232.4 |

### Differences between single observations

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 80.521 | 83.883 | +3.362 | +4.17% | — |
| Master | Precise | CPU s | 78.450 | 81.730 | +3.280 | +4.18% | — |
| Master | Precise | Kernel s | 1.230 | 1.220 | -0.010 | -0.81% | — |
| Master | Precise | Process GB | 11.3612 | 11.3696 | +0.0084 | +0.07% | — |
| Master | Precise | Guest requests | 3,894.0 | 4,018.0 | +124.0 | +3.18% | — |
| Master | Precise | Major | 658.0 | 659.0 | +1.0 | +0.15% | — |
| Master | Precise | Peak MiB | 11,232.4 | 11,231.9 | -0.5 | -0.00% | — |
| Master | Copy | Wall s | 80.521 | 85.681 | +5.159 | +6.41% | — |
| Master | Copy | CPU s | 78.450 | 82.970 | +4.520 | +5.76% | — |
| Master | Copy | Kernel s | 1.230 | 1.250 | +0.020 | +1.63% | — |
| Master | Copy | Process GB | 11.3612 | 11.3696 | +0.0084 | +0.07% | — |
| Master | Copy | Guest requests | 3,894.0 | 4,011.0 | +117.0 | +3.00% | — |
| Master | Copy | Major | 658.0 | 658.0 | +0.0 | +0.00% | — |
| Master | Copy | Peak MiB | 11,232.4 | 11,234.6 | +2.2 | +0.02% | — |
| Precise | Copy | Wall s | 83.883 | 85.681 | +1.798 | +2.14% | — |
| Precise | Copy | CPU s | 81.730 | 82.970 | +1.240 | +1.52% | — |
| Precise | Copy | Kernel s | 1.220 | 1.250 | +0.030 | +2.46% | — |
| Precise | Copy | Process GB | 11.3696 | 11.3696 | -0.0000 | -0.00% | — |
| Precise | Copy | Guest requests | 4,018.0 | 4,011.0 | -7.0 | -0.17% | — |
| Precise | Copy | Major | 659.0 | 658.0 | -1.0 | -0.15% | — |
| Precise | Copy | Peak MiB | 11,231.9 | 11,234.6 | +2.7 | +0.02% | — |
| Master | Keep | Wall s | 80.521 | 80.911 | +0.390 | +0.48% | — |
| Master | Keep | CPU s | 78.450 | 78.980 | +0.530 | +0.68% | — |
| Master | Keep | Kernel s | 1.230 | 1.180 | -0.050 | -4.07% | — |
| Master | Keep | Process GB | 11.3612 | 11.3696 | +0.0084 | +0.07% | — |
| Master | Keep | Guest requests | 3,894.0 | 4,358.0 | +464.0 | +11.92% | — |
| Master | Keep | Major | 658.0 | 658.0 | +0.0 | +0.00% | — |
| Master | Keep | Peak MiB | 11,232.4 | 11,235.3 | +2.8 | +0.03% | — |
| Precise | Keep | Wall s | 83.883 | 80.911 | -2.972 | -3.54% | — |
| Precise | Keep | CPU s | 81.730 | 78.980 | -2.750 | -3.36% | — |
| Precise | Keep | Kernel s | 1.220 | 1.180 | -0.040 | -3.28% | — |
| Precise | Keep | Process GB | 11.3696 | 11.3696 | +0.0000 | +0.00% | — |
| Precise | Keep | Guest requests | 4,018.0 | 4,358.0 | +340.0 | +8.46% | — |
| Precise | Keep | Major | 659.0 | 658.0 | -1.0 | -0.15% | — |
| Precise | Keep | Peak MiB | 11,231.9 | 11,235.3 | +3.4 | +0.03% | — |
| Copy | Keep | Wall s | 85.681 | 80.911 | -4.770 | -5.57% | — |
| Copy | Keep | CPU s | 82.970 | 78.980 | -3.990 | -4.81% | — |
| Copy | Keep | Kernel s | 1.250 | 1.180 | -0.070 | -5.60% | — |
| Copy | Keep | Process GB | 11.3696 | 11.3696 | +0.0000 | +0.00% | — |
| Copy | Keep | Guest requests | 4,011.0 | 4,358.0 | +347.0 | +8.65% | — |
| Copy | Keep | Major | 658.0 | 658.0 | +0.0 | +0.00% | — |
| Copy | Keep | Peak MiB | 11,234.6 | 11,235.3 | +0.7 | +0.01% | — |

## End-to-end accounting for the 288-block sessions

Read and CPU counters cover launch through the final pre-shutdown sample. The guest counts also include shutdown. The sum of the four clocks excludes setup, harness gaps and external verification. Each order includes a separate stock-reader restart outside the clocks.

| Order | Build | Launch s | Stop s | Sum s | Through scan GB | Through scan CPU s | Guest requests through stop | Missing spans | File refaults in scan |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first | Master | 5.626 | 1.070 | 140.250 | 11.401 | 217.910 | 6,390 | 48 | 173 |
| first | Precise | 6.442 | 1.232 | 162.868 | 11.374 | 258.430 | 798,764 | 308,539 | 66 |
| first | Copy | 6.308 | 1.537 | 153.902 | 11.381 | 244.960 | 799,148 | 308,552 | 1,928 |
| first | Keep | 6.398 | 1.276 | 150.601 | 11.412 | 239.760 | 798,593 | 308,534 | 8,684 |
| second | Keep | 7.446 | 1.381 | 164.274 | 11.374 | 257.340 | 798,838 | 308,567 | 56 |
| second | Copy | 6.104 | 1.383 | 154.372 | 11.397 | 245.760 | 798,585 | 308,560 | 5,585 |
| second | Precise | 6.210 | 1.481 | 149.026 | 11.377 | 236.370 | 798,957 | 308,553 | 40 |
| second | Master | 6.277 | 1.271 | 143.888 | 11.378 | 222.770 | 4,836 | 31 | 956 |

## Open descriptors and file cache

The descriptors are counted at phase boundaries. Cache residency refers to the original snapshot files. Each RPC lookup row ends at the first pass.

| Order | Build | FDs before | FDs after | Table FDs | Snapshot FDs | Resident before | Resident after | Anonymous MiB | File MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first | Master | 20 | 20 | 0 | 0 | 0.11% | 100.00% | 774.2 | 10,685.3 |
| first | Precise | 20 | 20 | 0 | 0 | 0.04% | 44.21% | 757.3 | 4,899.2 |
| first | Copy | 25 | 354 | 334 | 330 | 0.04% | 44.21% | 753.1 | 459.6 |
| first | Keep | 25 | 354 | 334 | 330 | 0.04% | 44.21% | 773.1 | 458.9 |
| second | Keep | 25 | 354 | 334 | 330 | 0.04% | 44.21% | 788.2 | 459.3 |
| second | Copy | 25 | 354 | 334 | 330 | 0.04% | 44.21% | 757.9 | 459.3 |
| second | Precise | 20 | 20 | 0 | 0 | 0.04% | 44.21% | 765.2 | 4,898.5 |
| second | Master | 20 | 20 | 0 | 0 | 0.11% | 100.00% | 781.2 | 10,686.6 |
| pressure | Precise | 20 | 20 | 0 | 0 | 0.04% | 17.83% | 571.6 | 1,506.7 |
| pressure | Master | 20 | 20 | 0 | 0 | 0.11% | 67.10% | 589.1 | 411.5 |
| pressure | Keep | 25 | 354 | 334 | 330 | 0.04% | 17.83% | 575.5 | 459.9 |
| pressure | Copy | 25 | 354 | 334 | 330 | 0.04% | 17.83% | 571.9 | 459.5 |
| reverse | Copy | 25 | 354 | 334 | 330 | 0.04% | 17.83% | 573.7 | 459.6 |
| reverse | Keep | 25 | 354 | 334 | 330 | 0.04% | 17.83% | 578.4 | 459.7 |
| reverse | Master | 20 | 20 | 0 | 0 | 0.11% | 67.19% | 570.2 | 416.5 |
| reverse | Precise | 20 | 20 | 0 | 0 | 0.04% | 17.83% | 556.7 | 1,505.6 |
| hot | Copy | 357 | 357 | 337 | 332 | 100.00% | 100.00% | 701.6 | 461.7 |
| hot | Precise | 20 | 20 | 0 | 0 | 100.00% | 100.00% | 704.6 | 8,903.2 |
| hot | Master | 20 | 20 | 0 | 0 | 100.00% | 100.00% | 709.2 | 8,902.4 |
| hot | Keep | 357 | 357 | 337 | 332 | 100.00% | 100.00% | 728.4 | 461.6 |
| sparse | Copy | 25 | 354 | 334 | 330 | 0.04% | 13.10% | 268.6 | 460.1 |
| sparse | Master | 20 | 20 | 0 | 0 | 0.11% | 99.20% | 268.6 | 1,376.4 |
| sparse | Keep | 25 | 354 | 334 | 330 | 0.04% | 13.10% | 276.2 | 459.9 |
| sparse | Precise | 20 | 20 | 0 | 0 | 0.04% | 13.10% | 268.6 | 652.1 |
| back | Precise | 20 | 20 | 0 | 0 | 0.04% | 13.10% | 268.6 | 651.8 |
| back | Keep | 25 | 354 | 334 | 330 | 0.04% | 13.10% | 276.2 | 460.0 |
| back | Master | 20 | 20 | 0 | 0 | 0.11% | 99.20% | 268.6 | 1,376.5 |
| back | Copy | 25 | 354 | 334 | 330 | 0.04% | 13.10% | 268.6 | 460.0 |
| cold | Keep | 25 | 354 | 334 | 330 | 0.04% | 100.00% | 255.6 | 10,979.6 |
| cold | Precise | 20 | 20 | 0 | 0 | 0.04% | 99.97% | 255.6 | 10,976.3 |
| cold | Copy | 25 | 354 | 334 | 330 | 0.04% | 99.99% | 255.6 | 10,979.0 |
| cold | Master | 20 | 20 | 0 | 0 | 0.11% | 99.98% | 255.6 | 10,976.8 |
