# Native results by configuration

All times are seconds. Linux process read and write GB are decimal. Requests cover the entire virtual device. Each order uses a new node from the same file-verified mainnet state. Worker CPU comes from per-thread ticks. Connection and input verification timers come from Core’s benchmark log. Verification is nested within connection. Both are elapsed timers. The HTTP worker handles the RPC and validation work including some script checks.

See the [full ledger](../results/runs.csv), [medians and ranges](../results/medians.csv), [within-order comparisons](../results/paired.csv), [intervals](../results/periods.csv) and [individual blocks](../results/blocks.csv).

## 288 blocks · 8 prevout workers and -par=3

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 60.801 | 47.067 | 43.267 | 145.470 | 3.210 | 11.3612 | 4,357.0 | 11,457.0 |
| Precise | 63.272 | 48.552 | 45.181 | 160.430 | 12.265 | 5.0241 | 489,547.0 | 5,661.9 |
| Ordered 12 | 58.832 | 44.012 | 40.560 | 149.425 | 9.290 | 5.0240 | 489,377.0 | 5,681.0 |
| Group 32 | 58.615 | 44.475 | 40.906 | 148.355 | 7.960 | 5.0240 | 489,478.5 | 5,680.7 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 62.667 | 47.507 | 43.703 | 147.350 | 3.210 | 11.3612 | 4,475 | 11,448.1 |
| one | Group 32 | 57.614 | 44.672 | 41.209 | 147.550 | 6.940 | 5.0240 | 489,403 | 5,678.8 |
| one | Precise | 62.362 | 48.240 | 44.971 | 157.370 | 11.470 | 5.0240 | 489,679 | 5,662.0 |
| one | Ordered 12 | 55.975 | 42.162 | 38.903 | 141.960 | 8.030 | 5.0240 | 489,372 | 5,680.4 |
| two | Ordered 12 | 61.689 | 45.863 | 42.217 | 156.890 | 10.550 | 5.0240 | 489,382 | 5,681.5 |
| two | Precise | 64.182 | 48.865 | 45.391 | 163.490 | 13.060 | 5.0242 | 489,415 | 5,661.9 |
| two | Group 32 | 59.615 | 44.278 | 40.603 | 149.160 | 8.980 | 5.0240 | 489,554 | 5,682.6 |
| two | Master | 58.936 | 46.627 | 42.831 | 143.590 | 3.210 | 11.3612 | 4,239 | 11,466.0 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 9.590 | 1.510 | 81.220 | 55.970 | 6,451 | 2,215 | 457,494 | 100.00 |
| one | Group 32 | 16.120 | 5.240 | 79.790 | 51.120 | 56,174 | 332 | 811,996 | 44.21 |
| one | Precise | 20.050 | 8.730 | 88.470 | 48.350 | 496,646 | 345 | 826,412 | 44.21 |
| one | Ordered 12 | 16.850 | 5.430 | 76.050 | 48.650 | 115,510 | 333 | 803,163 | 44.21 |
| two | Ordered 12 | 23.170 | 6.340 | 80.790 | 52.410 | 111,993 | 329 | 818,969 | 44.21 |
| two | Precise | 24.730 | 9.140 | 88.850 | 49.430 | 495,672 | 354 | 819,076 | 44.21 |
| two | Group 32 | 18.440 | 4.890 | 78.480 | 51.720 | 54,236 | 329 | 819,291 | 44.21 |
| two | Master | 10.950 | 1.730 | 79.100 | 53.020 | 6,826 | 2,214 | 435,762 | 100.00 |

### Launch and deferred work

| Order | Build | Launch | Stop | Measured sum | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| one | Master | 5.743 | 3.286 | 71.695 | 153.09 | 11.3738 | 4,487 | 91.299 | 1 | 5 |
| one | Group 32 | 6.294 | 2.322 | 66.230 | 153.83 | 5.1352 | 489,483 | 91.299 | 1 | 5 |
| one | Precise | 6.068 | 2.324 | 70.755 | 163.41 | 5.0282 | 489,703 | 91.299 | 1 | 5 |
| one | Ordered 12 | 5.997 | 2.125 | 64.097 | 147.94 | 5.0285 | 489,381 | 91.299 | 1 | 5 |
| two | Ordered 12 | 7.910 | 3.136 | 72.735 | 164.83 | 5.0282 | 489,386 | 91.299 | 1 | 5 |
| two | Precise | 6.588 | 2.677 | 73.447 | 170.07 | 5.0284 | 489,428 | 91.299 | 1 | 5 |
| two | Group 32 | 7.424 | 2.777 | 69.816 | 156.67 | 5.0282 | 489,567 | 91.299 | 1 | 5 |
| two | Master | 7.296 | 2.532 | 68.763 | 150.96 | 11.3738 | 4,245 | 91.299 | 1 | 5 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Precise | Wall | 60.801 | 63.272 | +2.471 | +4.06% | -0.305 to +5.247 |
| Master | Precise | Connect | 47.067 | 48.552 | +1.485 | +3.16% | +0.732 to +2.238 |
| Master | Precise | Input checks | 43.267 | 45.181 | +1.914 | +4.42% | +1.268 to +2.560 |
| Master | Precise | CPU | 145.470 | 160.430 | +14.960 | +10.28% | +10.020 to +19.900 |
| Master | Precise | Kernel | 3.210 | 12.265 | +9.055 | +282.09% | +8.260 to +9.850 |
| Master | Precise | Read GB | 11.3612 | 5.0241 | -6.3371 | -55.78% | -6.3372 to -6.3370 |
| Master | Precise | Requests | 4,357.0 | 489,547.0 | +485,190.0 | +11135.87% | +485,176.0 to +485,204.0 |
| Master | Precise | Peak MiB | 11,457.0 | 5,661.9 | -5,795.1 | -50.58% | -5,804.1 to -5,786.1 |
| Master | Precise | Prevout CPU | 10.270 | 22.390 | +12.120 | +118.01% | +10.460 to +13.780 |
| Master | Precise | Of which kernel | 1.620 | 8.935 | +7.315 | +451.54% | +7.220 to +7.410 |
| Master | Precise | Voluntary prevout switches | 6,638.5 | 496,159.0 | +489,520.5 | +7373.96% | +488,846.0 to +490,195.0 |
| Master | Precise | Measured sum | 70.229 | 72.101 | +1.872 | +2.66% | -0.941 to +4.684 |
| Master | Ordered 12 | Wall | 60.801 | 58.832 | -1.969 | -3.24% | -6.692 to +2.753 |
| Master | Ordered 12 | Connect | 47.067 | 44.012 | -3.055 | -6.49% | -5.345 to -0.764 |
| Master | Ordered 12 | Input checks | 43.267 | 40.560 | -2.707 | -6.26% | -4.800 to -0.614 |
| Master | Ordered 12 | CPU | 145.470 | 149.425 | +3.955 | +2.72% | -5.390 to +13.300 |
| Master | Ordered 12 | Kernel | 3.210 | 9.290 | +6.080 | +189.41% | +4.820 to +7.340 |
| Master | Ordered 12 | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3373 to -6.3372 |
| Master | Ordered 12 | Requests | 4,357.0 | 489,377.0 | +485,020.0 | +11131.97% | +484,897.0 to +485,143.0 |
| Master | Ordered 12 | Peak MiB | 11,457.0 | 5,681.0 | -5,776.0 | -50.41% | -5,784.5 to -5,767.6 |
| Master | Ordered 12 | Prevout CPU | 10.270 | 20.010 | +9.740 | +94.84% | +7.260 to +12.220 |
| Master | Ordered 12 | Of which kernel | 1.620 | 5.885 | +4.265 | +263.27% | +3.920 to +4.610 |
| Master | Ordered 12 | Voluntary prevout switches | 6,638.5 | 113,751.5 | +107,113.0 | +1613.51% | +105,167.0 to +109,059.0 |
| Master | Ordered 12 | Measured sum | 70.229 | 68.416 | -1.813 | -2.58% | -7.598 to +3.972 |
| Precise | Ordered 12 | Wall | 63.272 | 58.832 | -4.440 | -7.02% | -6.387 to -2.493 |
| Precise | Ordered 12 | Connect | 48.552 | 44.012 | -4.540 | -9.35% | -6.077 to -3.002 |
| Precise | Ordered 12 | Input checks | 45.181 | 40.560 | -4.621 | -10.23% | -6.069 to -3.173 |
| Precise | Ordered 12 | CPU | 160.430 | 149.425 | -11.005 | -6.86% | -15.410 to -6.600 |
| Precise | Ordered 12 | Kernel | 12.265 | 9.290 | -2.975 | -24.26% | -3.440 to -2.510 |
| Precise | Ordered 12 | Read GB | 5.0241 | 5.0240 | -0.0001 | -0.00% | -0.0002 to +0.0000 |
| Precise | Ordered 12 | Requests | 489,547.0 | 489,377.0 | -170.0 | -0.03% | -307.0 to -33.0 |
| Precise | Ordered 12 | Peak MiB | 5,661.9 | 5,681.0 | +19.1 | +0.34% | +18.5 to +19.7 |
| Precise | Ordered 12 | Prevout CPU | 22.390 | 20.010 | -2.380 | -10.63% | -3.200 to -1.560 |
| Precise | Ordered 12 | Of which kernel | 8.935 | 5.885 | -3.050 | -34.14% | -3.300 to -2.800 |
| Precise | Ordered 12 | Voluntary prevout switches | 496,159.0 | 113,751.5 | -382,407.5 | -77.07% | -383,679.0 to -381,136.0 |
| Precise | Ordered 12 | Measured sum | 72.101 | 68.416 | -3.685 | -5.11% | -6.658 to -0.712 |
| Master | Group 32 | Wall | 60.801 | 58.615 | -2.187 | -3.60% | -5.053 to +0.679 |
| Master | Group 32 | Connect | 47.067 | 44.475 | -2.592 | -5.51% | -2.835 to -2.349 |
| Master | Group 32 | Input checks | 43.267 | 40.906 | -2.361 | -5.46% | -2.494 to -2.227 |
| Master | Group 32 | CPU | 145.470 | 148.355 | +2.885 | +1.98% | +0.200 to +5.570 |
| Master | Group 32 | Kernel | 3.210 | 7.960 | +4.750 | +147.98% | +3.730 to +5.770 |
| Master | Group 32 | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3373 to -6.3372 |
| Master | Group 32 | Requests | 4,357.0 | 489,478.5 | +485,121.5 | +11134.30% | +484,928.0 to +485,315.0 |
| Master | Group 32 | Peak MiB | 11,457.0 | 5,680.7 | -5,776.4 | -50.42% | -5,783.5 to -5,769.3 |
| Master | Group 32 | Prevout CPU | 10.270 | 17.280 | +7.010 | +68.26% | +6.530 to +7.490 |
| Master | Group 32 | Of which kernel | 1.620 | 5.065 | +3.445 | +212.65% | +3.160 to +3.730 |
| Master | Group 32 | Voluntary prevout switches | 6,638.5 | 55,205.0 | +48,566.5 | +731.59% | +47,410.0 to +49,723.0 |
| Master | Group 32 | Measured sum | 70.229 | 68.023 | -2.206 | -3.14% | -5.465 to +1.053 |
| Precise | Group 32 | Wall | 63.272 | 58.615 | -4.658 | -7.36% | -4.748 to -4.567 |
| Precise | Group 32 | Connect | 48.552 | 44.475 | -4.077 | -8.40% | -4.587 to -3.567 |
| Precise | Group 32 | Input checks | 45.181 | 40.906 | -4.275 | -9.46% | -4.787 to -3.762 |
| Precise | Group 32 | CPU | 160.430 | 148.355 | -12.075 | -7.53% | -14.330 to -9.820 |
| Precise | Group 32 | Kernel | 12.265 | 7.960 | -4.305 | -35.10% | -4.530 to -4.080 |
| Precise | Group 32 | Read GB | 5.0241 | 5.0240 | -0.0001 | -0.00% | -0.0002 to +0.0000 |
| Precise | Group 32 | Requests | 489,547.0 | 489,478.5 | -68.5 | -0.01% | -276.0 to +139.0 |
| Precise | Group 32 | Peak MiB | 5,661.9 | 5,680.7 | +18.7 | +0.33% | +16.8 to +20.7 |
| Precise | Group 32 | Prevout CPU | 22.390 | 17.280 | -5.110 | -22.82% | -6.290 to -3.930 |
| Precise | Group 32 | Of which kernel | 8.935 | 5.065 | -3.870 | -43.31% | -4.250 to -3.490 |
| Precise | Group 32 | Voluntary prevout switches | 496,159.0 | 55,205.0 | -440,954.0 | -88.87% | -441,436.0 to -440,472.0 |
| Precise | Group 32 | Measured sum | 72.101 | 68.023 | -4.078 | -5.66% | -4.524 to -3.631 |
| Ordered 12 | Group 32 | Wall | 58.832 | 58.615 | -0.217 | -0.37% | -2.074 to +1.639 |
| Ordered 12 | Group 32 | Connect | 44.012 | 44.475 | +0.462 | +1.05% | -1.585 to +2.510 |
| Ordered 12 | Group 32 | Input checks | 40.560 | 40.906 | +0.346 | +0.85% | -1.614 to +2.306 |
| Ordered 12 | Group 32 | CPU | 149.425 | 148.355 | -1.070 | -0.72% | -7.730 to +5.590 |
| Ordered 12 | Group 32 | Kernel | 9.290 | 7.960 | -1.330 | -14.32% | -1.570 to -1.090 |
| Ordered 12 | Group 32 | Read GB | 5.0240 | 5.0240 | +0.0000 | +0.00% | -0.0000 to +0.0000 |
| Ordered 12 | Group 32 | Requests | 489,377.0 | 489,478.5 | +101.5 | +0.02% | +31.0 to +172.0 |
| Ordered 12 | Group 32 | Peak MiB | 5,681.0 | 5,680.7 | -0.3 | -0.01% | -1.7 to +1.0 |
| Ordered 12 | Group 32 | Prevout CPU | 20.010 | 17.280 | -2.730 | -13.64% | -4.730 to -0.730 |
| Ordered 12 | Group 32 | Of which kernel | 5.885 | 5.065 | -0.820 | -13.93% | -1.450 to -0.190 |
| Ordered 12 | Group 32 | Voluntary prevout switches | 113,751.5 | 55,205.0 | -58,546.5 | -51.47% | -59,336.0 to -57,757.0 |
| Ordered 12 | Group 32 | Measured sum | 68.416 | 68.023 | -0.393 | -0.57% | -2.919 to +2.133 |

## 288 blocks · 4 prevout workers and -par=4

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 49.352 | 36.680 | 33.169 | 138.825 | 3.180 | 11.3612 | 4,398.0 | 11,455.7 |
| Precise | 62.760 | 47.305 | 43.440 | 179.270 | 14.555 | 5.0240 | 489,408.5 | 5,680.2 |
| Ordered 12 | 52.149 | 37.459 | 34.033 | 156.530 | 9.625 | 5.0240 | 489,373.5 | 5,669.2 |
| Group 32 | 51.133 | 36.464 | 32.873 | 152.305 | 8.360 | 5.0240 | 489,447.5 | 5,669.3 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| three | Precise | 64.322 | 47.909 | 43.944 | 181.140 | 14.480 | 5.0240 | 489,420 | 5,675.8 |
| three | Master | 51.062 | 37.937 | 34.273 | 142.380 | 3.350 | 11.3612 | 4,348 | 11,450.3 |
| three | Ordered 12 | 51.226 | 36.535 | 33.200 | 152.900 | 9.670 | 5.0240 | 489,384 | 5,657.9 |
| three | Group 32 | 50.458 | 36.162 | 32.598 | 151.020 | 8.310 | 5.0240 | 489,449 | 5,653.7 |
| four | Group 32 | 51.809 | 36.766 | 33.148 | 153.590 | 8.410 | 5.0240 | 489,446 | 5,684.8 |
| four | Ordered 12 | 53.071 | 38.382 | 34.865 | 160.160 | 9.580 | 5.0240 | 489,363 | 5,680.6 |
| four | Master | 47.641 | 35.424 | 32.064 | 135.270 | 3.010 | 11.3612 | 4,448 | 11,461.1 |
| four | Precise | 61.198 | 46.701 | 42.936 | 177.400 | 14.630 | 5.0240 | 489,397 | 5,684.7 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| three | Precise | 27.600 | 9.320 | 115.380 | 37.660 | 493,420 | 336 | 822,809 | 44.21 |
| three | Master | 11.730 | 1.720 | 87.970 | 42.240 | 4,059 | 2,206 | 455,066 | 100.00 |
| three | Ordered 12 | 20.150 | 5.690 | 93.440 | 38.840 | 122,464 | 331 | 819,844 | 44.21 |
| three | Group 32 | 17.710 | 4.830 | 92.690 | 40.170 | 53,016 | 330 | 819,027 | 44.21 |
| four | Group 32 | 18.160 | 4.570 | 93.630 | 41.430 | 52,772 | 332 | 804,371 | 44.21 |
| four | Ordered 12 | 20.580 | 5.970 | 98.840 | 40.320 | 120,415 | 331 | 799,822 | 44.21 |
| four | Master | 9.710 | 1.640 | 84.870 | 40.250 | 4,110 | 2,215 | 419,787 | 100.00 |
| four | Precise | 29.420 | 9.980 | 111.670 | 35.820 | 492,902 | 339 | 813,632 | 44.21 |

### Launch and deferred work

| Order | Build | Launch | Stop | Measured sum | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| three | Precise | 7.670 | 3.480 | 75.472 | 188.99 | 5.0284 | 489,433 | 91.299 | 1 | 5 |
| three | Master | 7.202 | 2.326 | 60.590 | 149.61 | 11.3751 | 4,356 | 91.299 | 1 | 5 |
| three | Ordered 12 | 6.171 | 2.729 | 60.126 | 159.11 | 5.0282 | 489,391 | 91.299 | 1 | 5 |
| three | Group 32 | 5.665 | 2.623 | 58.746 | 156.71 | 5.0285 | 489,465 | 91.299 | 1 | 5 |
| four | Group 32 | 7.030 | 2.523 | 61.361 | 160.71 | 5.0288 | 489,471 | 91.299 | 1 | 5 |
| four | Ordered 12 | 6.020 | 3.761 | 62.852 | 166.19 | 5.0282 | 489,367 | 91.299 | 1 | 5 |
| four | Master | 6.609 | 2.484 | 56.734 | 141.91 | 11.3759 | 4,495 | 91.299 | 1 | 5 |
| four | Precise | 6.327 | 3.027 | 70.553 | 183.72 | 5.0282 | 489,400 | 91.299 | 1 | 5 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Precise | Wall | 49.352 | 62.760 | +13.408 | +27.17% | +13.260 to +13.557 |
| Master | Precise | Connect | 36.680 | 47.305 | +10.625 | +28.97% | +9.972 to +11.278 |
| Master | Precise | Input checks | 33.169 | 43.440 | +10.271 | +30.97% | +9.671 to +10.872 |
| Master | Precise | CPU | 138.825 | 179.270 | +40.445 | +29.13% | +38.760 to +42.130 |
| Master | Precise | Kernel | 3.180 | 14.555 | +11.375 | +357.70% | +11.130 to +11.620 |
| Master | Precise | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3373 to -6.3372 |
| Master | Precise | Requests | 4,398.0 | 489,408.5 | +485,010.5 | +11027.98% | +484,949.0 to +485,072.0 |
| Master | Precise | Peak MiB | 11,455.7 | 5,680.2 | -5,775.5 | -50.42% | -5,776.5 to -5,774.4 |
| Master | Precise | Prevout CPU | 10.720 | 28.510 | +17.790 | +165.95% | +15.870 to +19.710 |
| Master | Precise | Of which kernel | 1.680 | 9.650 | +7.970 | +474.40% | +7.600 to +8.340 |
| Master | Precise | Voluntary prevout switches | 4,084.5 | 493,161.0 | +489,076.5 | +11973.96% | +488,792.0 to +489,361.0 |
| Master | Precise | Measured sum | 58.662 | 73.012 | +14.350 | +24.46% | +13.819 to +14.882 |
| Master | Ordered 12 | Wall | 49.352 | 52.149 | +2.797 | +5.67% | +0.164 to +5.430 |
| Master | Ordered 12 | Connect | 36.680 | 37.459 | +0.778 | +2.12% | -1.402 to +2.959 |
| Master | Ordered 12 | Input checks | 33.169 | 34.033 | +0.864 | +2.60% | -1.073 to +2.801 |
| Master | Ordered 12 | CPU | 138.825 | 156.530 | +17.705 | +12.75% | +10.520 to +24.890 |
| Master | Ordered 12 | Kernel | 3.180 | 9.625 | +6.445 | +202.67% | +6.320 to +6.570 |
| Master | Ordered 12 | Read GB | 11.3612 | 5.0240 | -6.3373 | -55.78% | -6.3373 to -6.3373 |
| Master | Ordered 12 | Requests | 4,398.0 | 489,373.5 | +484,975.5 | +11027.18% | +484,915.0 to +485,036.0 |
| Master | Ordered 12 | Peak MiB | 11,455.7 | 5,669.2 | -5,786.5 | -50.51% | -5,792.3 to -5,780.6 |
| Master | Ordered 12 | Prevout CPU | 10.720 | 20.365 | +9.645 | +89.97% | +8.420 to +10.870 |
| Master | Ordered 12 | Of which kernel | 1.680 | 5.830 | +4.150 | +247.02% | +3.970 to +4.330 |
| Master | Ordered 12 | Voluntary prevout switches | 4,084.5 | 121,439.5 | +117,355.0 | +2873.18% | +116,305.0 to +118,405.0 |
| Master | Ordered 12 | Measured sum | 58.662 | 61.489 | +2.827 | +4.82% | -0.464 to +6.119 |
| Precise | Ordered 12 | Wall | 62.760 | 52.149 | -10.612 | -16.91% | -13.096 to -8.127 |
| Precise | Ordered 12 | Connect | 47.305 | 37.459 | -9.847 | -20.82% | -11.375 to -8.319 |
| Precise | Ordered 12 | Input checks | 43.440 | 34.033 | -9.407 | -21.66% | -10.744 to -8.071 |
| Precise | Ordered 12 | CPU | 179.270 | 156.530 | -22.740 | -12.68% | -28.240 to -17.240 |
| Precise | Ordered 12 | Kernel | 14.555 | 9.625 | -4.930 | -33.87% | -5.050 to -4.810 |
| Precise | Ordered 12 | Read GB | 5.0240 | 5.0240 | -0.0000 | -0.00% | -0.0000 to -0.0000 |
| Precise | Ordered 12 | Requests | 489,408.5 | 489,373.5 | -35.0 | -0.01% | -36.0 to -34.0 |
| Precise | Ordered 12 | Peak MiB | 5,680.2 | 5,669.2 | -11.0 | -0.19% | -17.9 to -4.1 |
| Precise | Ordered 12 | Prevout CPU | 28.510 | 20.365 | -8.145 | -28.57% | -8.840 to -7.450 |
| Precise | Ordered 12 | Of which kernel | 9.650 | 5.830 | -3.820 | -39.59% | -4.010 to -3.630 |
| Precise | Ordered 12 | Voluntary prevout switches | 493,161.0 | 121,439.5 | -371,721.5 | -75.38% | -372,487.0 to -370,956.0 |
| Precise | Ordered 12 | Measured sum | 73.012 | 61.489 | -11.523 | -15.78% | -15.346 to -7.700 |
| Master | Group 32 | Wall | 49.352 | 51.133 | +1.782 | +3.61% | -0.604 to +4.168 |
| Master | Group 32 | Connect | 36.680 | 36.464 | -0.217 | -0.59% | -1.775 to +1.342 |
| Master | Group 32 | Input checks | 33.169 | 32.873 | -0.295 | -0.89% | -1.675 to +1.084 |
| Master | Group 32 | CPU | 138.825 | 152.305 | +13.480 | +9.71% | +8.640 to +18.320 |
| Master | Group 32 | Kernel | 3.180 | 8.360 | +5.180 | +162.89% | +4.960 to +5.400 |
| Master | Group 32 | Read GB | 11.3612 | 5.0240 | -6.3373 | -55.78% | -6.3373 to -6.3373 |
| Master | Group 32 | Requests | 4,398.0 | 489,447.5 | +485,049.5 | +11028.87% | +484,998.0 to +485,101.0 |
| Master | Group 32 | Peak MiB | 11,455.7 | 5,669.3 | -5,786.4 | -50.51% | -5,796.5 to -5,776.4 |
| Master | Group 32 | Prevout CPU | 10.720 | 17.935 | +7.215 | +67.30% | +5.980 to +8.450 |
| Master | Group 32 | Of which kernel | 1.680 | 4.700 | +3.020 | +179.76% | +2.930 to +3.110 |
| Master | Group 32 | Voluntary prevout switches | 4,084.5 | 52,894.0 | +48,809.5 | +1194.99% | +48,662.0 to +48,957.0 |
| Master | Group 32 | Measured sum | 58.662 | 60.054 | +1.392 | +2.37% | -1.844 to +4.628 |
| Precise | Group 32 | Wall | 62.760 | 51.133 | -11.627 | -18.53% | -13.864 to -9.389 |
| Precise | Group 32 | Connect | 47.305 | 36.464 | -10.842 | -22.92% | -11.748 to -9.936 |
| Precise | Group 32 | Input checks | 43.440 | 32.873 | -10.566 | -24.32% | -11.345 to -9.787 |
| Precise | Group 32 | CPU | 179.270 | 152.305 | -26.965 | -15.04% | -30.120 to -23.810 |
| Precise | Group 32 | Kernel | 14.555 | 8.360 | -6.195 | -42.56% | -6.220 to -6.170 |
| Precise | Group 32 | Read GB | 5.0240 | 5.0240 | -0.0000 | -0.00% | -0.0000 to +0.0000 |
| Precise | Group 32 | Requests | 489,408.5 | 489,447.5 | +39.0 | +0.01% | +29.0 to +49.0 |
| Precise | Group 32 | Peak MiB | 5,680.2 | 5,669.3 | -11.0 | -0.19% | -22.1 to +0.1 |
| Precise | Group 32 | Prevout CPU | 28.510 | 17.935 | -10.575 | -37.09% | -11.260 to -9.890 |
| Precise | Group 32 | Of which kernel | 9.650 | 4.700 | -4.950 | -51.30% | -5.410 to -4.490 |
| Precise | Group 32 | Voluntary prevout switches | 493,161.0 | 52,894.0 | -440,267.0 | -89.27% | -440,404.0 to -440,130.0 |
| Precise | Group 32 | Measured sum | 73.012 | 60.054 | -12.959 | -17.75% | -16.726 to -9.191 |
| Ordered 12 | Group 32 | Wall | 52.149 | 51.133 | -1.015 | -1.95% | -1.262 to -0.768 |
| Ordered 12 | Group 32 | Connect | 37.459 | 36.464 | -0.995 | -2.66% | -1.617 to -0.373 |
| Ordered 12 | Group 32 | Input checks | 34.033 | 32.873 | -1.159 | -3.41% | -1.717 to -0.602 |
| Ordered 12 | Group 32 | CPU | 156.530 | 152.305 | -4.225 | -2.70% | -6.570 to -1.880 |
| Ordered 12 | Group 32 | Kernel | 9.625 | 8.360 | -1.265 | -13.14% | -1.360 to -1.170 |
| Ordered 12 | Group 32 | Read GB | 5.0240 | 5.0240 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Ordered 12 | Group 32 | Requests | 489,373.5 | 489,447.5 | +74.0 | +0.02% | +65.0 to +83.0 |
| Ordered 12 | Group 32 | Peak MiB | 5,669.2 | 5,669.3 | +0.0 | +0.00% | -4.2 to +4.2 |
| Ordered 12 | Group 32 | Prevout CPU | 20.365 | 17.935 | -2.430 | -11.93% | -2.440 to -2.420 |
| Ordered 12 | Group 32 | Of which kernel | 5.830 | 4.700 | -1.130 | -19.38% | -1.400 to -0.860 |
| Ordered 12 | Group 32 | Voluntary prevout switches | 121,439.5 | 52,894.0 | -68,545.5 | -56.44% | -69,448.0 to -67,643.0 |
| Ordered 12 | Group 32 | Measured sum | 61.489 | 60.054 | -1.435 | -2.33% | -1.491 to -1.380 |

## 288 blocks · 8 prevout workers and -par=4

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 52.735 | 38.921 | 34.944 | 144.630 | 3.810 | 11.3612 | 4,723.5 | 11,447.8 |
| Precise | 58.317 | 42.719 | 39.026 | 175.710 | 14.315 | 5.0240 | 489,433.0 | 5,674.6 |
| Ordered 12 | 51.729 | 37.059 | 33.467 | 155.760 | 10.240 | 5.0240 | 489,604.0 | 5,663.7 |
| Group 32 | 52.910 | 37.957 | 34.147 | 156.590 | 8.935 | 5.0240 | 489,404.5 | 5,658.1 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| seven | Ordered 12 | 52.636 | 37.872 | 34.077 | 158.360 | 10.210 | 5.0240 | 489,641 | 5,662.7 |
| seven | Group 32 | 52.633 | 37.548 | 33.828 | 155.450 | 8.480 | 5.0240 | 489,468 | 5,654.2 |
| seven | Master | 49.898 | 36.159 | 32.331 | 137.320 | 4.020 | 11.3612 | 4,883 | 11,445.2 |
| seven | Precise | 57.089 | 41.796 | 38.060 | 172.090 | 13.690 | 5.0240 | 489,402 | 5,676.4 |
| eight | Precise | 59.545 | 43.642 | 39.991 | 179.330 | 14.940 | 5.0240 | 489,464 | 5,672.9 |
| eight | Master | 55.572 | 41.682 | 37.556 | 151.940 | 3.600 | 11.3612 | 4,564 | 11,450.5 |
| eight | Group 32 | 53.188 | 38.366 | 34.466 | 157.730 | 9.390 | 5.0240 | 489,341 | 5,662.1 |
| eight | Ordered 12 | 50.822 | 36.247 | 32.857 | 153.160 | 10.270 | 5.0240 | 489,567 | 5,664.6 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| seven | Ordered 12 | 20.070 | 5.790 | 94.230 | 43.550 | 113,476 | 330 | 833,069 | 44.21 |
| seven | Group 32 | 18.760 | 4.950 | 92.960 | 43.220 | 53,195 | 329 | 814,521 | 44.21 |
| seven | Master | 12.760 | 1.560 | 82.890 | 41.220 | 6,129 | 2,227 | 445,081 | 100.00 |
| seven | Precise | 26.910 | 9.410 | 104.430 | 40.220 | 494,264 | 342 | 814,934 | 44.21 |
| eight | Precise | 28.980 | 10.290 | 107.750 | 42.040 | 494,746 | 357 | 820,860 | 44.21 |
| eight | Master | 16.080 | 1.910 | 90.910 | 44.430 | 6,155 | 2,217 | 445,930 | 100.00 |
| eight | Group 32 | 21.540 | 5.600 | 91.710 | 43.960 | 53,087 | 331 | 807,523 | 44.21 |
| eight | Ordered 12 | 20.180 | 6.140 | 91.060 | 41.430 | 111,767 | 330 | 825,127 | 44.21 |

### Launch and deferred work

| Order | Build | Launch | Stop | Measured sum | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| seven | Ordered 12 | 8.425 | 2.880 | 63.941 | 166.89 | 5.0282 | 489,719 | 91.299 | 1 | 5 |
| seven | Group 32 | 7.260 | 2.526 | 62.419 | 162.72 | 5.0282 | 489,474 | 91.299 | 1 | 5 |
| seven | Master | 7.437 | 2.726 | 60.061 | 144.82 | 11.3738 | 4,895 | 91.299 | 1 | 5 |
| seven | Precise | 7.446 | 2.873 | 67.409 | 179.57 | 5.0282 | 489,413 | 91.299 | 1 | 5 |
| eight | Precise | 9.535 | 2.573 | 71.653 | 189.03 | 5.0282 | 489,467 | 91.299 | 1 | 5 |
| eight | Master | 6.880 | 2.885 | 65.336 | 158.82 | 11.3738 | 4,581 | 91.299 | 1 | 5 |
| eight | Group 32 | 7.400 | 2.824 | 63.411 | 165.16 | 5.0282 | 489,345 | 91.299 | 1 | 5 |
| eight | Ordered 12 | 6.720 | 2.673 | 60.215 | 159.91 | 5.0282 | 489,578 | 91.299 | 1 | 5 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Precise | Wall | 52.735 | 58.317 | +5.582 | +10.59% | +3.973 to +7.191 |
| Master | Precise | Connect | 38.921 | 42.719 | +3.798 | +9.76% | +1.959 to +5.638 |
| Master | Precise | Input checks | 34.944 | 39.026 | +4.082 | +11.68% | +2.435 to +5.730 |
| Master | Precise | CPU | 144.630 | 175.710 | +31.080 | +21.49% | +27.390 to +34.770 |
| Master | Precise | Kernel | 3.810 | 14.315 | +10.505 | +275.72% | +9.670 to +11.340 |
| Master | Precise | Read GB | 11.3612 | 5.0240 | -6.3373 | -55.78% | -6.3373 to -6.3373 |
| Master | Precise | Requests | 4,723.5 | 489,433.0 | +484,709.5 | +10261.66% | +484,519.0 to +484,900.0 |
| Master | Precise | Peak MiB | 11,447.8 | 5,674.6 | -5,773.2 | -50.43% | -5,777.6 to -5,768.8 |
| Master | Precise | Prevout CPU | 14.420 | 27.945 | +13.525 | +93.79% | +12.900 to +14.150 |
| Master | Precise | Of which kernel | 1.735 | 9.850 | +8.115 | +467.72% | +7.850 to +8.380 |
| Master | Precise | Voluntary prevout switches | 6,142.0 | 494,505.0 | +488,363.0 | +7951.20% | +488,135.0 to +488,591.0 |
| Master | Precise | Measured sum | 62.699 | 69.531 | +6.832 | +10.90% | +6.317 to +7.348 |
| Master | Ordered 12 | Wall | 52.735 | 51.729 | -1.006 | -1.91% | -4.750 to +2.738 |
| Master | Ordered 12 | Connect | 38.921 | 37.059 | -1.861 | -4.78% | -5.436 to +1.713 |
| Master | Ordered 12 | Input checks | 34.944 | 33.467 | -1.477 | -4.23% | -4.700 to +1.746 |
| Master | Ordered 12 | CPU | 144.630 | 155.760 | +11.130 | +7.70% | +1.220 to +21.040 |
| Master | Ordered 12 | Kernel | 3.810 | 10.240 | +6.430 | +168.77% | +6.190 to +6.670 |
| Master | Ordered 12 | Read GB | 11.3612 | 5.0240 | -6.3372 | -55.78% | -6.3373 to -6.3372 |
| Master | Ordered 12 | Requests | 4,723.5 | 489,604.0 | +484,880.5 | +10265.28% | +484,758.0 to +485,003.0 |
| Master | Ordered 12 | Peak MiB | 11,447.8 | 5,663.7 | -5,784.2 | -50.53% | -5,785.9 to -5,782.4 |
| Master | Ordered 12 | Prevout CPU | 14.420 | 20.125 | +5.705 | +39.56% | +4.100 to +7.310 |
| Master | Ordered 12 | Of which kernel | 1.735 | 5.965 | +4.230 | +243.80% | +4.230 to +4.230 |
| Master | Ordered 12 | Voluntary prevout switches | 6,142.0 | 112,621.5 | +106,479.5 | +1733.63% | +105,612.0 to +107,347.0 |
| Master | Ordered 12 | Measured sum | 62.699 | 62.078 | -0.621 | -0.99% | -5.121 to +3.880 |
| Precise | Ordered 12 | Wall | 58.317 | 51.729 | -6.588 | -11.30% | -8.723 to -4.453 |
| Precise | Ordered 12 | Connect | 42.719 | 37.059 | -5.660 | -13.25% | -7.395 to -3.924 |
| Precise | Ordered 12 | Input checks | 39.026 | 33.467 | -5.559 | -14.24% | -7.134 to -3.984 |
| Precise | Ordered 12 | CPU | 175.710 | 155.760 | -19.950 | -11.35% | -26.170 to -13.730 |
| Precise | Ordered 12 | Kernel | 14.315 | 10.240 | -4.075 | -28.47% | -4.670 to -3.480 |
| Precise | Ordered 12 | Read GB | 5.0240 | 5.0240 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Precise | Ordered 12 | Requests | 489,433.0 | 489,604.0 | +171.0 | +0.03% | +103.0 to +239.0 |
| Precise | Ordered 12 | Peak MiB | 5,674.6 | 5,663.7 | -11.0 | -0.19% | -13.6 to -8.3 |
| Precise | Ordered 12 | Prevout CPU | 27.945 | 20.125 | -7.820 | -27.98% | -8.800 to -6.840 |
| Precise | Ordered 12 | Of which kernel | 9.850 | 5.965 | -3.885 | -39.44% | -4.150 to -3.620 |
| Precise | Ordered 12 | Voluntary prevout switches | 494,505.0 | 112,621.5 | -381,883.5 | -77.23% | -382,979.0 to -380,788.0 |
| Precise | Ordered 12 | Measured sum | 69.531 | 62.078 | -7.453 | -10.72% | -11.438 to -3.468 |
| Master | Group 32 | Wall | 52.735 | 52.910 | +0.175 | +0.33% | -2.384 to +2.735 |
| Master | Group 32 | Connect | 38.921 | 37.957 | -0.964 | -2.48% | -3.316 to +1.389 |
| Master | Group 32 | Input checks | 34.944 | 34.147 | -0.796 | -2.28% | -3.090 to +1.498 |
| Master | Group 32 | CPU | 144.630 | 156.590 | +11.960 | +8.27% | +5.790 to +18.130 |
| Master | Group 32 | Kernel | 3.810 | 8.935 | +5.125 | +134.51% | +4.460 to +5.790 |
| Master | Group 32 | Read GB | 11.3612 | 5.0240 | -6.3373 | -55.78% | -6.3373 to -6.3372 |
| Master | Group 32 | Requests | 4,723.5 | 489,404.5 | +484,681.0 | +10261.06% | +484,585.0 to +484,777.0 |
| Master | Group 32 | Peak MiB | 11,447.8 | 5,658.1 | -5,789.7 | -50.57% | -5,791.0 to -5,788.4 |
| Master | Group 32 | Prevout CPU | 14.420 | 20.150 | +5.730 | +39.74% | +5.460 to +6.000 |
| Master | Group 32 | Of which kernel | 1.735 | 5.275 | +3.540 | +204.03% | +3.390 to +3.690 |
| Master | Group 32 | Voluntary prevout switches | 6,142.0 | 53,141.0 | +46,999.0 | +765.21% | +46,932.0 to +47,066.0 |
| Master | Group 32 | Measured sum | 62.699 | 62.915 | +0.217 | +0.35% | -1.925 to +2.358 |
| Precise | Group 32 | Wall | 58.317 | 52.910 | -5.407 | -9.27% | -6.357 to -4.457 |
| Precise | Group 32 | Connect | 42.719 | 37.957 | -4.762 | -11.15% | -5.275 to -4.249 |
| Precise | Group 32 | Input checks | 39.026 | 34.147 | -4.879 | -12.50% | -5.525 to -4.232 |
| Precise | Group 32 | CPU | 175.710 | 156.590 | -19.120 | -10.88% | -21.600 to -16.640 |
| Precise | Group 32 | Kernel | 14.315 | 8.935 | -5.380 | -37.58% | -5.550 to -5.210 |
| Precise | Group 32 | Read GB | 5.0240 | 5.0240 | +0.0000 | +0.00% | -0.0000 to +0.0000 |
| Precise | Group 32 | Requests | 489,433.0 | 489,404.5 | -28.5 | -0.01% | -123.0 to +66.0 |
| Precise | Group 32 | Peak MiB | 5,674.6 | 5,658.1 | -16.5 | -0.29% | -22.2 to -10.8 |
| Precise | Group 32 | Prevout CPU | 27.945 | 20.150 | -7.795 | -27.89% | -8.150 to -7.440 |
| Precise | Group 32 | Of which kernel | 9.850 | 5.275 | -4.575 | -46.45% | -4.690 to -4.460 |
| Precise | Group 32 | Voluntary prevout switches | 494,505.0 | 53,141.0 | -441,364.0 | -89.25% | -441,659.0 to -441,069.0 |
| Precise | Group 32 | Measured sum | 69.531 | 62.915 | -6.616 | -9.51% | -8.242 to -4.990 |
| Ordered 12 | Group 32 | Wall | 51.729 | 52.910 | +1.181 | +2.28% | -0.003 to +2.366 |
| Ordered 12 | Group 32 | Connect | 37.059 | 37.957 | +0.898 | +2.42% | -0.325 to +2.120 |
| Ordered 12 | Group 32 | Input checks | 33.467 | 34.147 | +0.680 | +2.03% | -0.248 to +1.609 |
| Ordered 12 | Group 32 | CPU | 155.760 | 156.590 | +0.830 | +0.53% | -2.910 to +4.570 |
| Ordered 12 | Group 32 | Kernel | 10.240 | 8.935 | -1.305 | -12.74% | -1.730 to -0.880 |
| Ordered 12 | Group 32 | Read GB | 5.0240 | 5.0240 | -0.0000 | -0.00% | -0.0000 to +0.0000 |
| Ordered 12 | Group 32 | Requests | 489,604.0 | 489,404.5 | -199.5 | -0.04% | -226.0 to -173.0 |
| Ordered 12 | Group 32 | Peak MiB | 5,663.7 | 5,658.1 | -5.5 | -0.10% | -8.6 to -2.5 |
| Ordered 12 | Group 32 | Prevout CPU | 20.125 | 20.150 | +0.025 | +0.12% | -1.310 to +1.360 |
| Ordered 12 | Group 32 | Of which kernel | 5.965 | 5.275 | -0.690 | -11.57% | -0.840 to -0.540 |
| Ordered 12 | Group 32 | Voluntary prevout switches | 112,621.5 | 53,141.0 | -59,480.5 | -52.81% | -60,281.0 to -58,680.0 |
| Ordered 12 | Group 32 | Measured sum | 62.078 | 62.915 | +0.837 | +1.35% | -1.521 to +3.196 |

## 36 blocks under memory pressure · 8 prevout workers and -par=3

### Medians

| Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | 57.333 | 54.962 | 54.469 | 114.550 | 83.915 | 198.3519 | 767,879.0 | 1,107.9 |
| Precise | 9.811 | 6.964 | 6.504 | 24.475 | 3.110 | 2.0239 | 81,551.5 | 2,094.2 |
| Ordered 12 | 8.810 | 6.417 | 6.044 | 22.680 | 2.470 | 2.0239 | 81,435.0 | 2,093.2 |
| Group 32 | 8.754 | 6.356 | 5.784 | 21.310 | 1.955 | 2.0239 | 81,564.5 | 2,087.1 |

### Every observation in order

| Order | Build | Wall | Connect | Input checks | CPU | Kernel | Read GB | Requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| five | Master | 54.267 | 52.070 | 51.637 | 107.070 | 79.390 | 195.5315 | 773,642 | 1,118.4 |
| five | Precise | 10.768 | 7.382 | 6.827 | 26.470 | 3.390 | 2.0239 | 82,046 | 2,092.7 |
| five | Ordered 12 | 8.387 | 5.998 | 5.646 | 21.360 | 2.320 | 2.0239 | 81,653 | 2,096.1 |
| five | Group 32 | 8.468 | 5.906 | 5.520 | 20.660 | 2.200 | 2.0239 | 81,635 | 2,094.9 |
| six | Group 32 | 9.040 | 6.805 | 6.047 | 21.960 | 1.710 | 2.0239 | 81,494 | 2,079.4 |
| six | Ordered 12 | 9.234 | 6.837 | 6.442 | 24.000 | 2.620 | 2.0239 | 81,217 | 2,090.4 |
| six | Precise | 8.855 | 6.547 | 6.181 | 22.480 | 2.830 | 2.0239 | 81,057 | 2,095.6 |
| six | Master | 60.399 | 57.855 | 57.301 | 122.030 | 88.440 | 201.1724 | 762,116 | 1,097.3 |

### Thread groups and cache

| Order | Build | Prevout CPU | Of which kernel | Script CPU | HTTP CPU | Voluntary prevout switches | Major | Minor | File cache % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| five | Master | 85.060 | 78.060 | 16.630 | 5.080 | 57,271 | 50,901 | 247,027 | 67.34 |
| five | Precise | 6.110 | 1.860 | 12.250 | 7.790 | 82,191 | 336 | 187,850 | 17.83 |
| five | Ordered 12 | 4.160 | 1.190 | 10.290 | 6.650 | 15,826 | 333 | 186,972 | 17.83 |
| five | Group 32 | 3.840 | 0.980 | 9.740 | 6.820 | 7,467 | 329 | 186,591 | 17.83 |
| six | Group 32 | 3.370 | 1.130 | 10.680 | 7.680 | 7,632 | 330 | 185,970 | 17.83 |
| six | Ordered 12 | 5.340 | 1.510 | 11.220 | 7.230 | 15,793 | 331 | 185,665 | 17.83 |
| six | Precise | 4.470 | 1.610 | 11.410 | 6.340 | 82,277 | 335 | 188,437 | 17.83 |
| six | Master | 98.260 | 87.010 | 17.110 | 6.310 | 57,674 | 52,538 | 253,727 | 67.09 |

### Launch and deferred work

| Order | Build | Launch | Stop | Measured sum | CPU through validation | GB through validation | Requests through stop | DB Δ MB | Compactions | Batch flushes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| five | Master | 9.491 | 1.029 | 64.788 | 117.02 | 195.6887 | 774,066 | 22.432 | 1 | 5 |
| five | Precise | 10.013 | 0.671 | 21.452 | 36.61 | 2.1566 | 82,249 | 22.432 | 1 | 5 |
| five | Ordered 12 | 9.466 | 0.666 | 18.519 | 30.87 | 2.0281 | 81,662 | 22.432 | 1 | 5 |
| five | Group 32 | 7.581 | 0.668 | 16.717 | 28.30 | 2.0281 | 81,649 | 22.432 | 1 | 5 |
| six | Group 32 | 11.084 | 0.870 | 20.993 | 33.31 | 2.1664 | 81,753 | 22.432 | 1 | 5 |
| six | Ordered 12 | 14.244 | 1.036 | 24.514 | 38.61 | 2.0281 | 81,226 | 22.432 | 1 | 5 |
| six | Precise | 8.504 | 0.774 | 18.132 | 31.02 | 2.0281 | 81,066 | 22.432 | 1 | 5 |
| six | Master | 7.612 | 1.278 | 69.289 | 129.67 | 201.1850 | 762,197 | 22.432 | 1 | 5 |

### Changes relative to each earlier build

Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.

| Reference | Candidate | Measure | Before | After | Δ | Δ % | Paired range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Master | Precise | Wall | 57.333 | 9.811 | -47.522 | -82.89% | -51.545 to -43.500 |
| Master | Precise | Connect | 54.962 | 6.964 | -47.998 | -87.33% | -51.308 to -44.688 |
| Master | Precise | Input checks | 54.469 | 6.504 | -47.965 | -88.06% | -51.120 to -44.810 |
| Master | Precise | CPU | 114.550 | 24.475 | -90.075 | -78.63% | -99.550 to -80.600 |
| Master | Precise | Kernel | 83.915 | 3.110 | -80.805 | -96.29% | -85.610 to -76.000 |
| Master | Precise | Read GB | 198.3519 | 2.0239 | -196.3281 | -98.98% | -199.1485 to -193.5076 |
| Master | Precise | Requests | 767,879.0 | 81,551.5 | -686,327.5 | -89.38% | -691,596.0 to -681,059.0 |
| Master | Precise | Peak MiB | 1,107.9 | 2,094.2 | +986.3 | +89.03% | +974.2 to +998.3 |
| Master | Precise | Prevout CPU | 91.660 | 5.290 | -86.370 | -94.23% | -93.790 to -78.950 |
| Master | Precise | Of which kernel | 82.535 | 1.735 | -80.800 | -97.90% | -85.400 to -76.200 |
| Master | Precise | Voluntary prevout switches | 57,472.5 | 82,234.0 | +24,761.5 | +43.08% | +24,603.0 to +24,920.0 |
| Master | Precise | Measured sum | 67.038 | 19.792 | -47.246 | -70.48% | -51.157 to -43.336 |
| Master | Ordered 12 | Wall | 57.333 | 8.810 | -48.523 | -84.63% | -51.165 to -45.881 |
| Master | Ordered 12 | Connect | 54.962 | 6.417 | -48.545 | -88.32% | -51.018 to -46.072 |
| Master | Ordered 12 | Input checks | 54.469 | 6.044 | -48.425 | -88.90% | -50.859 to -45.991 |
| Master | Ordered 12 | CPU | 114.550 | 22.680 | -91.870 | -80.20% | -98.030 to -85.710 |
| Master | Ordered 12 | Kernel | 83.915 | 2.470 | -81.445 | -97.06% | -85.820 to -77.070 |
| Master | Ordered 12 | Read GB | 198.3519 | 2.0239 | -196.3281 | -98.98% | -199.1485 to -193.5076 |
| Master | Ordered 12 | Requests | 767,879.0 | 81,435.0 | -686,444.0 | -89.39% | -691,989.0 to -680,899.0 |
| Master | Ordered 12 | Peak MiB | 1,107.9 | 2,093.2 | +985.4 | +88.94% | +977.7 to +993.1 |
| Master | Ordered 12 | Prevout CPU | 91.660 | 4.750 | -86.910 | -94.82% | -92.920 to -80.900 |
| Master | Ordered 12 | Of which kernel | 82.535 | 1.350 | -81.185 | -98.36% | -85.500 to -76.870 |
| Master | Ordered 12 | Voluntary prevout switches | 57,472.5 | 15,809.5 | -41,663.0 | -72.49% | -41,881.0 to -41,445.0 |
| Master | Ordered 12 | Measured sum | 67.038 | 21.517 | -45.522 | -67.90% | -46.269 to -44.774 |
| Precise | Ordered 12 | Wall | 9.811 | 8.810 | -1.001 | -10.20% | -2.381 to +0.380 |
| Precise | Ordered 12 | Connect | 6.964 | 6.417 | -0.547 | -7.85% | -1.384 to +0.290 |
| Precise | Ordered 12 | Input checks | 6.504 | 6.044 | -0.460 | -7.07% | -1.180 to +0.261 |
| Precise | Ordered 12 | CPU | 24.475 | 22.680 | -1.795 | -7.33% | -5.110 to +1.520 |
| Precise | Ordered 12 | Kernel | 3.110 | 2.470 | -0.640 | -20.58% | -1.070 to -0.210 |
| Precise | Ordered 12 | Read GB | 2.0239 | 2.0239 | +0.0000 | +0.00% | +0.0000 to +0.0000 |
| Precise | Ordered 12 | Requests | 81,551.5 | 81,435.0 | -116.5 | -0.14% | -393.0 to +160.0 |
| Precise | Ordered 12 | Peak MiB | 2,094.2 | 2,093.2 | -0.9 | -0.04% | -5.2 to +3.4 |
| Precise | Ordered 12 | Prevout CPU | 5.290 | 4.750 | -0.540 | -10.21% | -1.950 to +0.870 |
| Precise | Ordered 12 | Of which kernel | 1.735 | 1.350 | -0.385 | -22.19% | -0.670 to -0.100 |
| Precise | Ordered 12 | Voluntary prevout switches | 82,234.0 | 15,809.5 | -66,424.5 | -80.77% | -66,484.0 to -66,365.0 |
| Precise | Ordered 12 | Measured sum | 19.792 | 21.517 | +1.725 | +8.71% | -2.933 to +6.382 |
| Master | Group 32 | Wall | 57.333 | 8.754 | -48.580 | -84.73% | -51.360 to -45.799 |
| Master | Group 32 | Connect | 54.962 | 6.356 | -48.607 | -88.44% | -51.049 to -46.164 |
| Master | Group 32 | Input checks | 54.469 | 5.784 | -48.685 | -89.38% | -51.253 to -46.117 |
| Master | Group 32 | CPU | 114.550 | 21.310 | -93.240 | -81.40% | -100.070 to -86.410 |
| Master | Group 32 | Kernel | 83.915 | 1.955 | -81.960 | -97.67% | -86.730 to -77.190 |
| Master | Group 32 | Read GB | 198.3519 | 2.0239 | -196.3281 | -98.98% | -199.1485 to -193.5076 |
| Master | Group 32 | Requests | 767,879.0 | 81,564.5 | -686,314.5 | -89.38% | -692,007.0 to -680,622.0 |
| Master | Group 32 | Peak MiB | 1,107.9 | 2,087.1 | +979.3 | +88.39% | +976.5 to +982.1 |
| Master | Group 32 | Prevout CPU | 91.660 | 3.605 | -88.055 | -96.07% | -94.890 to -81.220 |
| Master | Group 32 | Of which kernel | 82.535 | 1.055 | -81.480 | -98.72% | -85.880 to -77.080 |
| Master | Group 32 | Voluntary prevout switches | 57,472.5 | 7,549.5 | -49,923.0 | -86.86% | -50,042.0 to -49,804.0 |
| Master | Group 32 | Measured sum | 67.038 | 18.855 | -48.183 | -71.87% | -48.295 to -48.071 |
| Precise | Group 32 | Wall | 9.811 | 8.754 | -1.057 | -10.78% | -2.300 to +0.185 |
| Precise | Group 32 | Connect | 6.964 | 6.356 | -0.609 | -8.74% | -1.476 to +0.259 |
| Precise | Group 32 | Input checks | 6.504 | 5.784 | -0.720 | -11.07% | -1.307 to -0.134 |
| Precise | Group 32 | CPU | 24.475 | 21.310 | -3.165 | -12.93% | -5.810 to -0.520 |
| Precise | Group 32 | Kernel | 3.110 | 1.955 | -1.155 | -37.14% | -1.190 to -1.120 |
| Precise | Group 32 | Read GB | 2.0239 | 2.0239 | +0.0000 | +0.00% | -0.0000 to +0.0000 |
| Precise | Group 32 | Requests | 81,551.5 | 81,564.5 | +13.0 | +0.02% | -411.0 to +437.0 |
| Precise | Group 32 | Peak MiB | 2,094.2 | 2,087.1 | -7.0 | -0.33% | -16.2 to +2.2 |
| Precise | Group 32 | Prevout CPU | 5.290 | 3.605 | -1.685 | -31.85% | -2.270 to -1.100 |
| Precise | Group 32 | Of which kernel | 1.735 | 1.055 | -0.680 | -39.19% | -0.880 to -0.480 |
| Precise | Group 32 | Voluntary prevout switches | 82,234.0 | 7,549.5 | -74,684.5 | -90.82% | -74,724.0 to -74,645.0 |
| Precise | Group 32 | Measured sum | 19.792 | 18.855 | -0.937 | -4.73% | -4.735 to +2.861 |
| Ordered 12 | Group 32 | Wall | 8.810 | 8.754 | -0.057 | -0.64% | -0.195 to +0.082 |
| Ordered 12 | Group 32 | Connect | 6.417 | 6.356 | -0.062 | -0.96% | -0.092 to -0.031 |
| Ordered 12 | Group 32 | Input checks | 6.044 | 5.784 | -0.260 | -4.31% | -0.394 to -0.126 |
| Ordered 12 | Group 32 | CPU | 22.680 | 21.310 | -1.370 | -6.04% | -2.040 to -0.700 |
| Ordered 12 | Group 32 | Kernel | 2.470 | 1.955 | -0.515 | -20.85% | -0.910 to -0.120 |
| Ordered 12 | Group 32 | Read GB | 2.0239 | 2.0239 | -0.0000 | -0.00% | -0.0000 to -0.0000 |
| Ordered 12 | Group 32 | Requests | 81,435.0 | 81,564.5 | +129.5 | +0.16% | -18.0 to +277.0 |
| Ordered 12 | Group 32 | Peak MiB | 2,093.2 | 2,087.1 | -6.1 | -0.29% | -11.0 to -1.2 |
| Ordered 12 | Group 32 | Prevout CPU | 4.750 | 3.605 | -1.145 | -24.11% | -1.970 to -0.320 |
| Ordered 12 | Group 32 | Of which kernel | 1.350 | 1.055 | -0.295 | -21.85% | -0.380 to -0.210 |
| Ordered 12 | Group 32 | Voluntary prevout switches | 15,809.5 | 7,549.5 | -8,260.0 | -52.25% | -8,359.0 to -8,161.0 |
| Ordered 12 | Group 32 | Measured sum | 21.517 | 18.855 | -2.661 | -12.37% | -3.521 to -1.802 |
