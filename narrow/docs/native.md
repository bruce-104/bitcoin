# Individual observations and matched changes

See the [run ledger](../results/runs.csv) for raw bytes, worker CPU, cache state, hashes, write counters, startup, shutdown and compaction. A guest request is a completed virtual device read. Process GB are decimal. CPU is summed across node threads. Peak RSS is the node high-water mark through each interval. The repeat RPCs use a second timed pass on the same process.

## Validation from 965,000 through 965,288

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first | Suffix | 64.100 | 165.330 | 16.950 | 4.3684 | 540,148 | 4.3684 | 10 | 849,901 | 538.22 | 5,075.4 |
| first | Master | 57.908 | 142.140 | 4.110 | 11.3903 | 6,542 | 11.3903 | 2,326 | 441,900 | 538.32 | 11,405.1 |
| first | Precise | 62.587 | 158.880 | 14.680 | 5.0240 | 489,609 | 5.0240 | 337 | 813,761 | 538.25 | 5,665.8 |
| second | Precise | 65.264 | 168.740 | 16.510 | 5.0240 | 489,549 | 5.0240 | 347 | 811,697 | 538.23 | 5,684.6 |
| second | Master | 55.066 | 133.320 | 3.490 | 11.3612 | 4,928 | 11.3612 | 2,218 | 453,542 | 538.21 | 11,451.7 |
| second | Suffix | 65.413 | 159.350 | 15.190 | 4.3684 | 539,973 | 4.3684 | 13 | 858,376 | 538.21 | 5,063.7 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 56.487 | 63.926 | +7.439 | +13.17% | +4.679 to +10.198 |
| Master | Precise | CPU s | 137.730 | 163.810 | +26.080 | +18.94% | +16.740 to +35.420 |
| Master | Precise | Kernel s | 3.800 | 15.595 | +11.795 | +310.39% | +10.570 to +13.020 |
| Master | Precise | Process GB | 11.3758 | 5.0240 | -6.3518 | -55.84% | -6.3663 to -6.3372 |
| Master | Precise | Guest requests | 5,735.0 | 489,579.0 | +483,844.0 | +8436.69% | +483,067.0 to +484,621.0 |
| Master | Precise | Major | 2,272.0 | 342.0 | -1,930.0 | -84.95% | -1,989.0 to -1,871.0 |
| Master | Precise | Peak MiB | 11,428.4 | 5,675.2 | -5,753.2 | -50.34% | -5,767.1 to -5,739.3 |
| Master | Suffix | Wall s | 56.487 | 64.757 | +8.270 | +14.64% | +6.192 to +10.347 |
| Master | Suffix | CPU s | 137.730 | 162.340 | +24.610 | +17.87% | +23.190 to +26.030 |
| Master | Suffix | Kernel s | 3.800 | 16.070 | +12.270 | +322.89% | +11.700 to +12.840 |
| Master | Suffix | Process GB | 11.3758 | 4.3684 | -7.0073 | -61.60% | -7.0219 to -6.9928 |
| Master | Suffix | Guest requests | 5,735.0 | 540,060.5 | +534,325.5 | +9316.92% | +533,606.0 to +535,045.0 |
| Master | Suffix | Major | 2,272.0 | 11.5 | -2,260.5 | -99.49% | -2,316.0 to -2,205.0 |
| Master | Suffix | Peak MiB | 11,428.4 | 5,069.5 | -6,358.8 | -55.64% | -6,388.0 to -6,329.7 |
| Precise | Suffix | Wall s | 63.926 | 64.757 | +0.831 | +1.30% | +0.149 to +1.513 |
| Precise | Suffix | CPU s | 163.810 | 162.340 | -1.470 | -0.90% | -9.390 to +6.450 |
| Precise | Suffix | Kernel s | 15.595 | 16.070 | +0.475 | +3.05% | -1.320 to +2.270 |
| Precise | Suffix | Process GB | 5.0240 | 4.3684 | -0.6556 | -13.05% | -0.6556 to -0.6555 |
| Precise | Suffix | Guest requests | 489,579.0 | 540,060.5 | +50,481.5 | +10.31% | +50,424.0 to +50,539.0 |
| Precise | Suffix | Major | 342.0 | 11.5 | -330.5 | -96.64% | -334.0 to -327.0 |
| Precise | Suffix | Peak MiB | 5,675.2 | 5,069.5 | -605.6 | -10.67% | -620.9 to -590.4 |

## Live full hash after validation to 965,288

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| first | Suffix | 84.763 | 80.690 | 1.970 | 7.0080 | 341,184 | 7.0080 | 820 | 199,999 | 96.37 | 11,839.2 |
| first | Master | 75.639 | 75.710 | 0.700 | 0.1088 | 6,071 | 0.1092 | 516 | 41,379 | 96.39 | 11,825.4 |
| first | Precise | 85.786 | 82.200 | 1.940 | 6.3533 | 309,401 | 6.3534 | 821 | 184,960 | 96.36 | 11,828.9 |
| second | Precise | 90.441 | 87.210 | 2.120 | 6.3458 | 309,380 | 6.3458 | 816 | 184,898 | 96.37 | 11,854.5 |
| second | Master | 79.623 | 80.030 | 0.720 | 0.0003 | 70 | 0.0003 | 37 | 36,106 | 96.34 | 11,826.6 |
| second | Suffix | 86.165 | 81.910 | 2.280 | 7.0045 | 341,251 | 7.0045 | 817 | 200,639 | 96.34 | 11,832.9 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 77.631 | 88.113 | +10.483 | +13.50% | +10.147 to +10.818 |
| Master | Precise | CPU s | 77.870 | 84.705 | +6.835 | +8.78% | +6.490 to +7.180 |
| Master | Precise | Kernel s | 0.710 | 2.030 | +1.320 | +185.92% | +1.240 to +1.400 |
| Master | Precise | Process GB | 0.0545 | 6.3496 | +6.2951 | +11545.95% | +6.2446 to +6.3455 |
| Master | Precise | Guest requests | 3,070.5 | 309,390.5 | +306,320.0 | +9976.23% | +303,330.0 to +309,310.0 |
| Master | Precise | Major | 276.5 | 818.5 | +542.0 | +196.02% | +305.0 to +779.0 |
| Master | Precise | Peak MiB | 11,826.0 | 11,841.7 | +15.7 | +0.13% | +3.5 to +27.9 |
| Master | Suffix | Wall s | 77.631 | 85.464 | +7.834 | +10.09% | +6.543 to +9.124 |
| Master | Suffix | CPU s | 77.870 | 81.300 | +3.430 | +4.40% | +1.880 to +4.980 |
| Master | Suffix | Kernel s | 0.710 | 2.125 | +1.415 | +199.30% | +1.270 to +1.560 |
| Master | Suffix | Process GB | 0.0545 | 7.0062 | +6.9517 | +12750.32% | +6.8993 to +7.0042 |
| Master | Suffix | Guest requests | 3,070.5 | 341,217.5 | +338,147.0 | +11012.77% | +335,113.0 to +341,181.0 |
| Master | Suffix | Major | 276.5 | 818.5 | +542.0 | +196.02% | +304.0 to +780.0 |
| Master | Suffix | Peak MiB | 11,826.0 | 11,836.1 | +10.1 | +0.09% | +6.3 to +13.8 |
| Precise | Suffix | Wall s | 88.113 | 85.464 | -2.649 | -3.01% | -4.275 to -1.023 |
| Precise | Suffix | CPU s | 84.705 | 81.300 | -3.405 | -4.02% | -5.300 to -1.510 |
| Precise | Suffix | Kernel s | 2.030 | 2.125 | +0.095 | +4.68% | +0.030 to +0.160 |
| Precise | Suffix | Process GB | 6.3496 | 7.0062 | +0.6566 | +10.34% | +0.6547 to +0.6586 |
| Precise | Suffix | Guest requests | 309,390.5 | 341,217.5 | +31,827.0 | +10.29% | +31,783.0 to +31,871.0 |
| Precise | Suffix | Major | 818.5 | 818.5 | +0.0 | +0.00% | -1.0 to +1.0 |
| Precise | Suffix | Peak MiB | 11,841.7 | 11,836.1 | -5.6 | -0.05% | -21.6 to +10.3 |

## Validation from 965,000 through 965,036 under pressure

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pressure | Precise | 8.709 | 22.000 | 2.870 | 2.0239 | 80,782 | 2.0239 | 332 | 187,771 | 65.09 | 2,092.6 |
| pressure | Suffix | 7.830 | 19.840 | 2.580 | 1.0588 | 89,061 | 1.0588 | 8 | 190,490 | 65.09 | 1,727.1 |
| pressure | Master | 75.306 | 110.370 | 87.920 | 200.2398 | 733,938 | 200.2415 | 52,020 | 253,717 | 65.61 | 1,041.9 |
| reverse | Master | 57.757 | 114.860 | 88.660 | 196.9719 | 785,688 | 196.9798 | 52,051 | 247,831 | 65.54 | 1,143.6 |
| reverse | Suffix | 10.363 | 26.620 | 4.210 | 1.0588 | 89,510 | 1.0588 | 3 | 190,153 | 65.09 | 1,726.0 |
| reverse | Precise | 8.797 | 21.940 | 2.940 | 2.0239 | 81,358 | 2.0239 | 338 | 187,805 | 65.09 | 2,091.9 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 66.531 | 8.753 | -57.778 | -86.84% | -66.596 to -48.959 |
| Master | Precise | CPU s | 112.615 | 21.970 | -90.645 | -80.49% | -92.920 to -88.370 |
| Master | Precise | Kernel s | 88.290 | 2.905 | -85.385 | -96.71% | -85.720 to -85.050 |
| Master | Precise | Process GB | 198.6059 | 2.0239 | -196.5820 | -98.98% | -198.2159 to -194.9480 |
| Master | Precise | Guest requests | 759,813.0 | 81,070.0 | -678,743.0 | -89.33% | -704,330.0 to -653,156.0 |
| Master | Precise | Major | 52,035.5 | 335.0 | -51,700.5 | -99.36% | -51,713.0 to -51,688.0 |
| Master | Precise | Peak MiB | 1,092.8 | 2,092.2 | +999.5 | +91.46% | +948.3 to +1,050.6 |
| Master | Suffix | Wall s | 66.531 | 9.096 | -57.435 | -86.33% | -67.476 to -47.394 |
| Master | Suffix | CPU s | 112.615 | 23.230 | -89.385 | -79.37% | -90.530 to -88.240 |
| Master | Suffix | Kernel s | 88.290 | 3.395 | -84.895 | -96.15% | -85.340 to -84.450 |
| Master | Suffix | Process GB | 198.6059 | 1.0588 | -197.5471 | -99.47% | -199.1810 to -195.9131 |
| Master | Suffix | Guest requests | 759,813.0 | 89,285.5 | -670,527.5 | -88.25% | -696,178.0 to -644,877.0 |
| Master | Suffix | Major | 52,035.5 | 5.5 | -52,030.0 | -99.99% | -52,048.0 to -52,012.0 |
| Master | Suffix | Peak MiB | 1,092.8 | 1,726.5 | +633.8 | +58.00% | +582.3 to +685.2 |
| Precise | Suffix | Wall s | 8.753 | 9.096 | +0.343 | +3.92% | -0.880 to +1.565 |
| Precise | Suffix | CPU s | 21.970 | 23.230 | +1.260 | +5.74% | -2.160 to +4.680 |
| Precise | Suffix | Kernel s | 2.905 | 3.395 | +0.490 | +16.87% | -0.290 to +1.270 |
| Precise | Suffix | Process GB | 2.0239 | 1.0588 | -0.9651 | -47.69% | -0.9651 to -0.9651 |
| Precise | Suffix | Guest requests | 81,070.0 | 89,285.5 | +8,215.5 | +10.13% | +8,152.0 to +8,279.0 |
| Precise | Suffix | Major | 335.0 | 5.5 | -329.5 | -98.36% | -335.0 to -324.0 |
| Precise | Suffix | Peak MiB | 2,092.2 | 1,726.5 | -365.7 | -17.48% | -365.9 to -365.4 |

## Lookup RPCs at 965,000

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sparse | Master | 7.966 | 2.340 | 0.910 | 11.2699 | 3,897 | 11.2699 | 2,075 | 21,617 | 0.00 | 1,645.7 |
| sparse | Precise | 5.145 | 2.060 | 0.490 | 1.4861 | 14,287 | 1.4861 | 329 | 24,117 | 0.00 | 919.5 |
| sparse | Suffix | 3.918 | 1.850 | 0.530 | 0.4642 | 15,113 | 0.4642 | 0 | 24,562 | 0.00 | 840.8 |
| back | Suffix | 3.822 | 1.690 | 0.470 | 0.4642 | 15,033 | 0.4642 | 0 | 24,462 | 0.00 | 841.1 |
| back | Precise | 4.055 | 1.780 | 0.440 | 1.4861 | 13,856 | 1.4861 | 329 | 24,115 | 0.00 | 920.2 |
| back | Master | 7.677 | 2.090 | 0.930 | 11.2699 | 4,319 | 11.2699 | 2,075 | 21,646 | 0.00 | 1,645.6 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 7.821 | 4.600 | -3.221 | -41.19% | -3.622 to -2.821 |
| Master | Precise | CPU s | 2.215 | 1.920 | -0.295 | -13.32% | -0.310 to -0.280 |
| Master | Precise | Kernel s | 0.920 | 0.465 | -0.455 | -49.46% | -0.490 to -0.420 |
| Master | Precise | Process GB | 11.2699 | 1.4861 | -9.7837 | -86.81% | -9.7837 to -9.7837 |
| Master | Precise | Guest requests | 4,108.0 | 14,071.5 | +9,963.5 | +242.54% | +9,537.0 to +10,390.0 |
| Master | Precise | Major | 2,075.0 | 329.0 | -1,746.0 | -84.14% | -1,746.0 to -1,746.0 |
| Master | Precise | Peak MiB | 1,645.7 | 919.8 | -725.8 | -44.11% | -726.2 to -725.4 |
| Master | Suffix | Wall s | 7.821 | 3.870 | -3.951 | -50.52% | -4.048 to -3.855 |
| Master | Suffix | CPU s | 2.215 | 1.770 | -0.445 | -20.09% | -0.490 to -0.400 |
| Master | Suffix | Kernel s | 0.920 | 0.500 | -0.420 | -45.65% | -0.460 to -0.380 |
| Master | Suffix | Process GB | 11.2699 | 0.4642 | -10.8057 | -95.88% | -10.8057 to -10.8057 |
| Master | Suffix | Guest requests | 4,108.0 | 15,073.0 | +10,965.0 | +266.92% | +10,714.0 to +11,216.0 |
| Master | Suffix | Major | 2,075.0 | 0.0 | -2,075.0 | -100.00% | -2,075.0 to -2,075.0 |
| Master | Suffix | Peak MiB | 1,645.7 | 841.0 | -804.7 | -48.90% | -804.8 to -804.5 |
| Precise | Suffix | Wall s | 4.600 | 3.870 | -0.730 | -15.87% | -1.227 to -0.233 |
| Precise | Suffix | CPU s | 1.920 | 1.770 | -0.150 | -7.81% | -0.210 to -0.090 |
| Precise | Suffix | Kernel s | 0.465 | 0.500 | +0.035 | +7.53% | +0.030 to +0.040 |
| Precise | Suffix | Process GB | 1.4861 | 0.4642 | -1.0220 | -68.77% | -1.0220 to -1.0220 |
| Precise | Suffix | Guest requests | 14,071.5 | 15,073.0 | +1,001.5 | +7.12% | +826.0 to +1,177.0 |
| Precise | Suffix | Major | 329.0 | 0.0 | -329.0 | -100.00% | -329.0 to -329.0 |
| Precise | Suffix | Peak MiB | 919.8 | 841.0 | -78.9 | -8.57% | -79.1 to -78.6 |

## Same lookup RPCs on the same process

| Order | Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Guest GB | Major | Minor | Written MB | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sparse | Master | 0.363 | 0.230 | 0.000 | 0.0000 | 0 | 0.0000 | 0 | 9 | 0.00 | 1,645.7 |
| sparse | Precise | 0.410 | 0.220 | 0.010 | 0.0000 | 0 | 0.0000 | 0 | 13 | 0.00 | 919.5 |
| sparse | Suffix | 0.457 | 0.220 | 0.010 | 0.0000 | 0 | 0.0000 | 0 | 24 | 0.00 | 840.9 |
| back | Suffix | 0.521 | 0.240 | 0.020 | 0.0000 | 0 | 0.0000 | 0 | 13 | 0.00 | 841.1 |
| back | Precise | 0.388 | 0.240 | 0.010 | 0.0000 | 0 | 0.0000 | 0 | 13 | 0.00 | 920.2 |
| back | Master | 0.840 | 0.240 | 0.000 | 0.0000 | 0 | 0.0000 | 0 | 11 | 0.00 | 1,645.7 |

### Differences between medians

Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.

| Reference | Build | Measure | Baseline | Result | Difference | Change | Paired range |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | Precise | Wall s | 0.601 | 0.399 | -0.202 | -33.61% | -0.452 to +0.048 |
| Master | Precise | CPU s | 0.235 | 0.230 | -0.005 | -2.13% | -0.010 to -0.000 |
| Master | Precise | Kernel s | 0.000 | 0.010 | +0.010 | — | +0.010 to +0.010 |
| Master | Precise | Process GB | 0.0000 | 0.0000 | +0.0000 | — | +0.0000 to +0.0000 |
| Master | Precise | Guest requests | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Precise | Major | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Precise | Peak MiB | 1,645.7 | 919.9 | -725.8 | -44.10% | -726.2 to -725.4 |
| Master | Suffix | Wall s | 0.601 | 0.489 | -0.112 | -18.67% | -0.319 to +0.094 |
| Master | Suffix | CPU s | 0.235 | 0.230 | -0.005 | -2.13% | -0.010 to -0.000 |
| Master | Suffix | Kernel s | 0.000 | 0.015 | +0.015 | — | +0.010 to +0.020 |
| Master | Suffix | Process GB | 0.0000 | 0.0000 | +0.0000 | — | +0.0000 to +0.0000 |
| Master | Suffix | Guest requests | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Suffix | Major | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Master | Suffix | Peak MiB | 1,645.7 | 841.0 | -804.7 | -48.89% | -804.8 to -804.5 |
| Precise | Suffix | Wall s | 0.399 | 0.489 | +0.090 | +22.50% | +0.046 to +0.133 |
| Precise | Suffix | CPU s | 0.230 | 0.230 | +0.000 | +0.00% | +0.000 to +0.000 |
| Precise | Suffix | Kernel s | 0.010 | 0.015 | +0.005 | +50.00% | +0.000 to +0.010 |
| Precise | Suffix | Process GB | 0.0000 | 0.0000 | +0.0000 | — | +0.0000 to +0.0000 |
| Precise | Suffix | Guest requests | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Precise | Suffix | Major | 0.0 | 0.0 | +0.0 | — | +0.0 to +0.0 |
| Precise | Suffix | Peak MiB | 919.9 | 841.0 | -78.8 | -8.57% | -79.1 to -78.6 |

## End-to-end accounting for both replay lengths

Read and CPU counters cover launch through the final pre-shutdown sample. The guest counts also include shutdown. The sum of launch, validation, any live scan and shutdown times excludes setup, harness gaps and external verification. Each order includes a separate stock-reader restart outside the clocks.

| Order | Build | Launch s | Stop s | Sum s | Through last phase GB | Through last phase CPU s | Guest requests through stop | Before validation MB | File refaults through stop |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pressure | Precise | 6.069 | 0.870 | 15.648 | 2.028 | 28.070 | 80,789 | 4.22 | 7 |
| pressure | Suffix | 5.859 | 0.666 | 14.354 | 1.060 | 25.640 | 89,067 | 1.06 | 12 |
| pressure | Master | 5.925 | 1.127 | 82.357 | 200.252 | 116.280 | 734,077 | 12.59 | 46,115,381 |
| reverse | Master | 10.042 | 1.069 | 68.868 | 197.023 | 124.540 | 786,805 | 51.50 | 45,327,752 |
| reverse | Suffix | 9.869 | 1.302 | 21.534 | 1.188 | 36.590 | 89,669 | 129.28 | 31,312 |
| reverse | Precise | 7.467 | 0.819 | 17.083 | 2.028 | 29.480 | 81,372 | 4.27 | 19 |
| first | Suffix | 7.578 | 2.300 | 158.741 | 11.378 | 253.630 | 881,359 | 1.13 | 999 |
| first | Master | 9.894 | 0.870 | 144.311 | 11.516 | 227.880 | 13,011 | 16.54 | 34,687 |
| first | Precise | 7.189 | 1.172 | 156.734 | 11.388 | 248.260 | 799,203 | 10.78 | 3,543 |
| second | Precise | 7.272 | 1.325 | 164.303 | 11.374 | 263.200 | 798,936 | 4.24 | 61 |
| second | Master | 6.570 | 1.074 | 142.333 | 11.374 | 219.900 | 5,387 | 12.88 | 592 |
| second | Suffix | 9.263 | 1.283 | 162.124 | 11.378 | 250.600 | 881,363 | 5.10 | 1,047 |

## Open descriptors and file cache

The descriptors are counted at phase boundaries. Cache residency refers to the original snapshot files. Each RPC lookup row ends at the first pass.

| Order | Build | FDs before | FDs after | Table FDs | Snapshot FDs | Resident before | Resident after | Anonymous MiB | File MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sparse | Master | 20 | 20 | 0 | 0 | 0.11% | 99.20% | 268.5 | 1,377.2 |
| sparse | Precise | 20 | 20 | 0 | 0 | 0.04% | 13.10% | 268.6 | 650.9 |
| sparse | Suffix | 20 | 20 | 0 | 0 | 0.01% | 4.09% | 268.6 | 572.3 |
| back | Suffix | 20 | 20 | 0 | 0 | 0.01% | 4.09% | 268.5 | 572.5 |
| back | Precise | 20 | 20 | 0 | 0 | 0.04% | 13.10% | 268.5 | 651.6 |
| back | Master | 20 | 20 | 0 | 0 | 0.11% | 99.20% | 268.6 | 1,377.1 |
| pressure | Precise | 20 | 20 | 0 | 0 | 0.04% | 17.83% | 572.0 | 1,506.2 |
| pressure | Suffix | 20 | 20 | 0 | 0 | 0.01% | 9.32% | 571.9 | 1,141.0 |
| pressure | Master | 20 | 20 | 0 | 0 | 0.11% | 67.31% | 588.2 | 391.5 |
| reverse | Master | 20 | 20 | 0 | 0 | 0.11% | 67.36% | 571.8 | 399.5 |
| reverse | Suffix | 20 | 20 | 0 | 0 | 0.01% | 9.32% | 570.6 | 1,141.2 |
| reverse | Precise | 20 | 20 | 0 | 0 | 0.04% | 17.83% | 571.9 | 1,505.8 |
| first | Suffix | 20 | 20 | 0 | 0 | 0.01% | 38.42% | 774.9 | 4,300.5 |
| first | Master | 20 | 20 | 0 | 0 | 0.11% | 99.05% | 760.6 | 10,562.2 |
| first | Precise | 20 | 20 | 0 | 0 | 0.04% | 44.21% | 766.2 | 4,899.6 |
| second | Precise | 20 | 20 | 0 | 0 | 0.04% | 44.21% | 785.6 | 4,899.0 |
| second | Master | 20 | 20 | 0 | 0 | 0.11% | 100.00% | 760.1 | 10,691.5 |
| second | Suffix | 20 | 20 | 0 | 0 | 0.01% | 38.42% | 764.1 | 4,299.6 |
