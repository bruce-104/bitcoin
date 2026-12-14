# Run-level results

Every row represents a checked, restarted database. Each cohort lists medians and ranges. Savings use (reference − comparison) / reference, so a negative value denotes an increase. Pairwise percentages use the median of matched per-round savings. Guest counters include other activity. GB and MB are decimal. RSS includes file-backed pages. The raw CSV and per-trial JSON preserve integer counters.

## grid1024cold · 288 blocks · dbcache 1024 · cold · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| grid1024cold-288-1024-cold-02-prefetch | 61.283 | 5.0240 | 5.0240 | 158.83 | 5667.6 | 349 | — | — | — |
| grid1024cold-288-1024-cold-02-stock | 61.099 | 11.3612 | 11.3626 | 148.31 | 11448.5 | 2,221 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 61.099 | 61.283 | -0.184 | -0.30% | -0.30% |
| Connect s | 47.952 | 46.281 | 1.671 | +3.48% | +3.48% |
| Process read GB | 11.361 | 5.024 | 6.337 | +55.78% | +55.78% |
| Guest read GB | 11.363 | 5.024 | 6.339 | +55.79% | +55.79% |
| Guest read requests | 6,012.0 | 489,383.0 | -483,371.0 | -8040.10% | -8040.10% |
| Process write MB | 538.2 | 538.1 | 0.090 | +0.02% | +0.02% |
| Guest write MB | 463.8 | 462.8 | 0.971 | +0.21% | +0.21% |
| CPU s | 148.3 | 158.8 | -10.520 | -7.09% | -7.09% |
| System CPU s | 3.820 | 15.060 | -11.240 | -294.24% | -294.24% |
| Peak RSS MiB | 11,448.5 | 5,667.6 | 5,780.9 | +50.49% | +50.49% |
| End anon MiB | 758.2 | 768.2 | -9.930 | -1.31% | -1.31% |
| Major faults | 2,221.0 | 349.0 | 1,872.0 | +84.29% | +84.29% |
| Minor faults | 448,168.0 | 830,872.0 | -382,704.0 | -85.39% | -85.39% |
| File refaults, cgroup | 401.0 | 16.000 | 385.0 | +96.01% | +96.01% |
| End resident % | 99.999 | 44.208 | 55.791 | +55.79% | +55.79% |
| Startup s | 8.166 | 6.836 | 1.331 | +16.30% | +16.30% |
| Stop s | 3.281 | 3.088 | 0.193 | +5.89% | +5.89% |
| DB growth MB | 91.299 | 91.299 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.377 | 5.028 | 6.349 | +55.80% | +55.80% |

## grid1024warm · 288 blocks · dbcache 1024 · warm · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| grid1024warm-288-1024-warm-02-prefetch | 57.385 | 0.0001 | 0.0008 | 139.43 | 11452.8 | 0 | — | — | — |
| grid1024warm-288-1024-warm-02-stock | 54.995 | 0.0001 | 0.0001 | 133.38 | 11454.3 | 7 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 54.995 | 57.385 | -2.390 | -4.35% | -4.35% |
| Connect s | 41.200 | 42.553 | -1.352 | -3.28% | -3.28% |
| Process read GB | 0.000 | 0.000 | -0.000 | -42.86% | -42.86% |
| Guest read GB | 0.000 | 0.001 | -0.001 | -1250.00% | -1250.00% |
| Guest read requests | 14.000 | 175.0 | -161.0 | -1150.00% | -1150.00% |
| Process write MB | 538.2 | 538.2 | -0.004 | -0.00% | -0.00% |
| Guest write MB | 464.8 | 463.0 | 1.794 | +0.39% | +0.39% |
| CPU s | 133.4 | 139.4 | -6.050 | -4.54% | -4.54% |
| System CPU s | 3.930 | 5.370 | -1.440 | -36.64% | -36.64% |
| Peak RSS MiB | 11,454.3 | 11,452.8 | 1.566 | +0.01% | +0.01% |
| End anon MiB | 760.4 | 762.1 | -1.695 | -0.22% | -0.22% |
| Major faults | 7.000 | 0.000 | 7.000 | +100.00% | +100.00% |
| Minor faults | 466,820.0 | 452,368.0 | 14,452.0 | +3.10% | +3.10% |
| File refaults, cgroup | 28.000 | 209.0 | -181.0 | -646.43% | -646.43% |
| End resident % | 99.999 | 99.998 | 0.002 | +0.00% | +0.00% |
| Startup s | 6.227 | 5.808 | 0.419 | +6.73% | +6.73% |
| Stop s | 2.623 | 2.678 | -0.055 | -2.09% | -2.09% |
| DB growth MB | 91.299 | 91.299 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 0.000 | 0.008 | -0.008 | -13114.29% | -13114.29% |

## grid2048cold · 288 blocks · dbcache 2048 · cold · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| grid2048cold-288-2048-cold-01-stock | 60.134 | 11.3613 | 11.3613 | 143.46 | 11449.9 | 2,225 | — | — | — |
| grid2048cold-288-2048-cold-01-prefetch | 65.221 | 5.0240 | 5.0240 | 170.56 | 5672.4 | 344 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 60.134 | 65.221 | -5.087 | -8.46% | -8.46% |
| Connect s | 45.987 | 48.971 | -2.984 | -6.49% | -6.49% |
| Process read GB | 11.361 | 5.024 | 6.337 | +55.78% | +55.78% |
| Guest read GB | 11.361 | 5.024 | 6.337 | +55.78% | +55.78% |
| Guest read requests | 4,816.0 | 489,473.0 | -484,657.0 | -10063.48% | -10063.48% |
| Process write MB | 538.1 | 538.2 | -0.078 | -0.01% | -0.01% |
| Guest write MB | 462.8 | 464.2 | -1.450 | -0.31% | -0.31% |
| CPU s | 143.5 | 170.6 | -27.100 | -18.89% | -18.89% |
| System CPU s | 5.170 | 16.070 | -10.900 | -210.83% | -210.83% |
| Peak RSS MiB | 11,449.9 | 5,672.4 | 5,777.5 | +50.46% | +50.46% |
| End anon MiB | 760.2 | 773.2 | -12.988 | -1.71% | -1.71% |
| Major faults | 2,225.0 | 344.0 | 1,881.0 | +84.54% | +84.54% |
| Minor faults | 444,702.0 | 823,549.0 | -378,847.0 | -85.19% | -85.19% |
| File refaults, cgroup | 14.000 | 11.000 | 3.000 | +21.43% | +21.43% |
| End resident % | 99.998 | 44.208 | 55.791 | +55.79% | +55.79% |
| Startup s | 7.515 | 6.649 | 0.865 | +11.52% | +11.52% |
| Stop s | 2.676 | 2.772 | -0.096 | -3.60% | -3.60% |
| DB growth MB | 91.299 | 91.299 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.374 | 5.028 | 6.346 | +55.79% | +55.79% |

## grid2048warm · 288 blocks · dbcache 2048 · warm · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| grid2048warm-288-2048-warm-01-stock | 55.696 | 0.0000 | 0.0000 | 134.55 | 11469.9 | 1 | — | — | — |
| grid2048warm-288-2048-warm-01-prefetch | 60.703 | 0.0000 | 0.0000 | 150.39 | 11463.0 | 1 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 55.696 | 60.703 | -5.006 | -8.99% | -8.99% |
| Connect s | 41.095 | 45.394 | -4.299 | -10.46% | -10.46% |
| Process read GB | 0.000 | 0.000 | -0.000 | -66.67% | -66.67% |
| Guest read GB | 0.000 | 0.000 | -0.000 | -66.67% | -66.67% |
| Guest read requests | 6.000 | 10.000 | -4.000 | -66.67% | -66.67% |
| Process write MB | 538.1 | 538.2 | -0.037 | -0.01% | -0.01% |
| Guest write MB | 463.2 | 463.2 | 0.090 | +0.02% | +0.02% |
| CPU s | 134.5 | 150.4 | -15.840 | -11.77% | -11.77% |
| System CPU s | 4.350 | 5.040 | -0.690 | -15.86% | -15.86% |
| Peak RSS MiB | 11,469.9 | 11,463.0 | 6.855 | +0.06% | +0.06% |
| End anon MiB | 774.4 | 766.3 | 8.062 | +1.04% | +1.04% |
| Major faults | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Minor faults | 438,280.0 | 447,934.0 | -9,654.0 | -2.20% | -2.20% |
| File refaults, cgroup | 16.000 | 14.000 | 2.000 | +12.50% | +12.50% |
| End resident % | 99.999 | 99.998 | 0.001 | +0.00% | +0.00% |
| Startup s | 6.340 | 6.086 | 0.254 | +4.01% | +4.01% |
| Stop s | 2.178 | 3.124 | -0.946 | -43.45% | -43.45% |
| DB growth MB | 91.299 | 91.299 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 0.000 | 0.000 | -0.000 | -10.71% | -10.71% |

## grid256cold · 288 blocks · dbcache 256 · cold · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| grid256cold-288-256-cold-02-prefetch | 61.872 | 5.0240 | 5.0240 | 160.09 | 5660.2 | 344 | — | — | — |
| grid256cold-288-256-cold-02-stock | 58.804 | 11.6485 | 11.6486 | 143.38 | 11281.2 | 3,140 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 58.804 | 61.872 | -3.067 | -5.22% | -5.22% |
| Connect s | 45.891 | 46.707 | -0.816 | -1.78% | -1.78% |
| Process read GB | 11.649 | 5.024 | 6.625 | +56.87% | +56.87% |
| Guest read GB | 11.649 | 5.024 | 6.625 | +56.87% | +56.87% |
| Guest read requests | 14,816.0 | 489,416.0 | -474,600.0 | -3203.29% | -3203.29% |
| Process write MB | 538.2 | 538.2 | -0.029 | -0.01% | -0.01% |
| Guest write MB | 462.8 | 463.8 | -1.036 | -0.22% | -0.22% |
| CPU s | 143.4 | 160.1 | -16.710 | -11.65% | -11.65% |
| System CPU s | 4.230 | 15.340 | -11.110 | -262.65% | -262.65% |
| Peak RSS MiB | 11,281.2 | 5,660.2 | 5,621.0 | +49.83% | +49.83% |
| End anon MiB | 759.7 | 761.3 | -1.633 | -0.21% | -0.21% |
| Major faults | 3,140.0 | 344.0 | 2,796.0 | +89.04% | +89.04% |
| Minor faults | 439,811.0 | 816,372.0 | -376,561.0 | -85.62% | -85.62% |
| File refaults, cgroup | 70,176.0 | 19.000 | 70,157.0 | +99.97% | +99.97% |
| End resident % | 99.822 | 44.208 | 55.614 | +55.71% | +55.71% |
| Startup s | 6.807 | 7.094 | -0.287 | -4.21% | -4.21% |
| Stop s | 2.924 | 2.878 | 0.047 | +1.60% | +1.60% |
| DB growth MB | 91.299 | 91.299 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.661 | 5.028 | 6.633 | +56.88% | +56.88% |

## grid256warm · 288 blocks · dbcache 256 · warm · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| grid256warm-288-256-warm-02-prefetch | 62.367 | 0.0000 | 0.0002 | 151.23 | 11473.4 | 1 | — | — | — |
| grid256warm-288-256-warm-02-stock | 57.008 | 0.0000 | 0.0000 | 137.38 | 11452.9 | 7 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 57.008 | 62.367 | -5.358 | -9.40% | -9.40% |
| Connect s | 42.630 | 45.894 | -3.264 | -7.66% | -7.66% |
| Process read GB | 0.000 | 0.000 | 0.000 | +0.00% | +0.00% |
| Guest read GB | 0.000 | 0.000 | -0.000 | -455.56% | -455.56% |
| Guest read requests | 9.000 | 40.000 | -31.000 | -344.44% | -344.44% |
| Process write MB | 538.2 | 538.2 | 0.000 | +0.00% | +0.00% |
| Guest write MB | 463.1 | 463.8 | -0.729 | -0.16% | -0.16% |
| CPU s | 137.4 | 151.2 | -13.850 | -10.08% | -10.08% |
| System CPU s | 3.870 | 5.570 | -1.700 | -43.93% | -43.93% |
| Peak RSS MiB | 11,452.9 | 11,473.4 | -20.500 | -0.18% | -0.18% |
| End anon MiB | 761.1 | 781.7 | -20.594 | -2.71% | -2.71% |
| Major faults | 7.000 | 1.000 | 6.000 | +85.71% | +85.71% |
| Minor faults | 426,470.0 | 436,509.0 | -10,039.0 | -2.35% | -2.35% |
| File refaults, cgroup | 15.000 | 52.000 | -37.000 | -246.67% | -246.67% |
| End resident % | 99.999 | 99.999 | 0.000 | +0.00% | +0.00% |
| Startup s | 6.033 | 5.915 | 0.117 | +1.94% | +1.94% |
| Stop s | 3.133 | 3.488 | -0.355 | -11.33% | -11.33% |
| DB growth MB | 91.299 | 91.299 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 0.000 | 0.008 | -0.008 | -13978.57% | -13978.57% |

## grid512cold · 288 blocks · dbcache 512 · cold · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| grid512cold-288-512-cold-01-stock | 68.892 | 11.4671 | 11.4671 | 168.18 | 11457.8 | 2,408 | — | — | — |
| grid512cold-288-512-cold-01-prefetch | 72.948 | 5.0240 | 5.0240 | 188.98 | 5651.1 | 343 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 68.892 | 72.948 | -4.055 | -5.89% | -5.89% |
| Connect s | 52.216 | 55.349 | -3.132 | -6.00% | -6.00% |
| Process read GB | 11.467 | 5.024 | 6.443 | +56.19% | +56.19% |
| Guest read GB | 11.467 | 5.024 | 6.443 | +56.19% | +56.19% |
| Guest read requests | 8,683.0 | 489,547.0 | -480,864.0 | -5537.99% | -5537.99% |
| Process write MB | 538.2 | 538.2 | -0.016 | -0.00% | -0.00% |
| Guest write MB | 463.7 | 464.1 | -0.328 | -0.07% | -0.07% |
| CPU s | 168.2 | 189.0 | -20.800 | -12.37% | -12.37% |
| System CPU s | 5.650 | 17.520 | -11.870 | -210.09% | -210.09% |
| Peak RSS MiB | 11,457.8 | 5,651.1 | 5,806.7 | +50.68% | +50.68% |
| End anon MiB | 779.0 | 752.6 | 26.398 | +3.39% | +3.39% |
| Major faults | 2,408.0 | 343.0 | 2,065.0 | +85.76% | +85.76% |
| Minor faults | 433,303.0 | 820,166.0 | -386,863.0 | -89.28% | -89.28% |
| File refaults, cgroup | 25,869.0 | 5.000 | 25,864.0 | +99.98% | +99.98% |
| End resident % | 97.254 | 44.208 | 53.046 | +54.54% | +54.54% |
| Startup s | 8.722 | 7.865 | 0.858 | +9.83% | +9.83% |
| Stop s | 3.744 | 3.176 | 0.569 | +15.18% | +15.18% |
| DB growth MB | 91.299 | 91.299 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.480 | 5.032 | 6.448 | +56.17% | +56.17% |

## grid512warm · 288 blocks · dbcache 512 · warm · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| grid512warm-288-512-warm-01-stock | 58.398 | 0.0001 | 0.0001 | 139.57 | 11455.1 | 11 | — | — | — |
| grid512warm-288-512-warm-01-prefetch | 60.296 | 0.0000 | 0.0010 | 149.65 | 11455.0 | 0 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 58.398 | 60.296 | -1.898 | -3.25% | -3.25% |
| Connect s | 43.354 | 45.699 | -2.345 | -5.41% | -5.41% |
| Process read GB | 0.000 | 0.000 | 0.000 | +62.50% | +62.50% |
| Guest read GB | 0.000 | 0.001 | -0.001 | -1381.25% | -1381.25% |
| Guest read requests | 16.000 | 215.0 | -199.0 | -1243.75% | -1243.75% |
| Process write MB | 538.1 | 538.2 | -0.061 | -0.01% | -0.01% |
| Guest write MB | 463.1 | 463.2 | -0.070 | -0.02% | -0.02% |
| CPU s | 139.6 | 149.6 | -10.080 | -7.22% | -7.22% |
| System CPU s | 4.230 | 5.390 | -1.160 | -27.42% | -27.42% |
| Peak RSS MiB | 11,455.1 | 11,455.0 | 0.102 | +0.00% | +0.00% |
| End anon MiB | 765.3 | 759.2 | 6.113 | +0.80% | +0.80% |
| Major faults | 11.000 | 0.000 | 11.000 | +100.00% | +100.00% |
| Minor faults | 445,014.0 | 451,959.0 | -6,945.0 | -1.56% | -1.56% |
| File refaults, cgroup | 26.000 | 269.0 | -243.0 | -934.62% | -934.62% |
| End resident % | 99.999 | 99.999 | -0.000 | -0.00% | -0.00% |
| Startup s | 5.621 | 7.523 | -1.901 | -33.82% | -33.82% |
| Stop s | 2.478 | 2.878 | -0.401 | -16.17% | -16.17% |
| DB growth MB | 91.299 | 91.299 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 0.000 | 0.008 | -0.008 | -11252.94% | -11252.94% |

## grid64cold · 288 blocks · dbcache 64 · cold · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| grid64cold-288-64-cold-01-stock | 60.888 | 11.3613 | 11.3613 | 148.71 | 11436.6 | 2,231 | — | — | — |
| grid64cold-288-64-cold-01-prefetch | 67.846 | 5.0629 | 5.0629 | 179.65 | 5677.8 | 350 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 60.888 | 67.846 | -6.958 | -11.43% | -11.43% |
| Connect s | 45.608 | 50.175 | -4.567 | -10.01% | -10.01% |
| Process read GB | 11.361 | 5.063 | 6.298 | +55.44% | +55.44% |
| Guest read GB | 11.361 | 5.063 | 6.298 | +55.44% | +55.44% |
| Guest read requests | 4,730.0 | 490,900.0 | -486,170.0 | -10278.44% | -10278.44% |
| Process write MB | 845.1 | 845.3 | -0.229 | -0.03% | -0.03% |
| Guest write MB | 696.1 | 697.5 | -1.450 | -0.21% | -0.21% |
| CPU s | 148.7 | 179.7 | -30.940 | -20.81% | -20.81% |
| System CPU s | 5.300 | 16.650 | -11.350 | -214.15% | -214.15% |
| Peak RSS MiB | 11,436.6 | 5,677.8 | 5,758.8 | +50.35% | +50.35% |
| End anon MiB | 741.6 | 739.4 | 2.195 | +0.30% | +0.30% |
| Major faults | 2,231.0 | 350.0 | 1,881.0 | +84.31% | +84.31% |
| Minor faults | 361,430.0 | 741,388.0 | -379,958.0 | -105.13% | -105.13% |
| File refaults, cgroup | 23.000 | 19.000 | 4.000 | +17.39% | +17.39% |
| End resident % | 99.999 | 44.550 | 55.449 | +55.45% | +55.45% |
| Startup s | 7.410 | 6.544 | 0.866 | +11.69% | +11.69% |
| Stop s | 0.768 | 1.377 | -0.610 | -79.45% | -79.45% |
| DB growth MB | 95.261 | 91.237 | 4.024 | +4.22% | +4.22% |
| Compactions completed | 3.000 | 3.000 | 0.000 | +0.00% | +0.00% |
| Compactions through stop | 4.000 | 4.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.374 | 5.067 | 6.307 | +55.45% | +55.45% |

## grid64warm · 288 blocks · dbcache 64 · warm · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| grid64warm-288-64-warm-02-prefetch | 54.447 | 0.0000 | 0.0000 | 139.53 | 11507.0 | 0 | — | — | — |
| grid64warm-288-64-warm-02-stock | 56.407 | 0.0009 | 0.0009 | 139.99 | 11541.0 | 18 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 56.407 | 54.447 | 1.960 | +3.47% | +3.47% |
| Connect s | 41.609 | 41.559 | 0.050 | +0.12% | +0.12% |
| Process read GB | 0.001 | 0.000 | 0.001 | +97.75% | +97.75% |
| Guest read GB | 0.001 | 0.000 | 0.001 | +97.75% | +97.75% |
| Guest read requests | 27.000 | 5.000 | 22.000 | +81.48% | +81.48% |
| Process write MB | 845.1 | 845.2 | -0.086 | -0.01% | -0.01% |
| Guest write MB | 696.4 | 697.1 | -0.709 | -0.10% | -0.10% |
| CPU s | 140.0 | 139.5 | 0.460 | +0.33% | +0.33% |
| System CPU s | 3.550 | 2.640 | 0.910 | +25.63% | +25.63% |
| Peak RSS MiB | 11,541.0 | 11,507.0 | 34.051 | +0.30% | +0.30% |
| End anon MiB | 773.8 | 739.4 | 34.379 | +4.44% | +4.44% |
| Major faults | 18.000 | 0.000 | 18.000 | +100.00% | +100.00% |
| Minor faults | 321,961.0 | 326,181.0 | -4,220.0 | -1.31% | -1.31% |
| File refaults, cgroup | 249.0 | 16.000 | 233.0 | +93.57% | +93.57% |
| End resident % | 99.992 | 100.000 | -0.008 | -0.01% | -0.01% |
| Startup s | 5.614 | 5.205 | 0.409 | +7.28% | +7.28% |
| Stop s | 0.773 | 0.668 | 0.105 | +13.59% | +13.59% |
| DB growth MB | 91.204 | 93.648 | -2.444 | -2.68% | -2.68% |
| Compactions completed | 3.000 | 3.000 | 0.000 | +0.00% | +0.00% |
| Compactions through stop | 4.000 | 4.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 0.001 | 0.000 | 0.001 | +97.80% | +97.80% |

## griddefaultcold · 288 blocks · dbcache default · cold · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| griddefaultcold-288-default-cold-01-stock | 55.669 | 11.3612 | 11.3613 | 138.46 | 11449.7 | 2,227 | — | — | — |
| griddefaultcold-288-default-cold-01-prefetch | 64.692 | 5.0268 | 5.0268 | 168.23 | 5647.1 | 352 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 55.669 | 64.692 | -9.023 | -16.21% | -16.21% |
| Connect s | 44.377 | 47.609 | -3.232 | -7.28% | -7.28% |
| Process read GB | 11.361 | 5.027 | 6.334 | +55.76% | +55.76% |
| Guest read GB | 11.361 | 5.027 | 6.334 | +55.76% | +55.76% |
| Guest read requests | 4,826.0 | 489,709.0 | -484,883.0 | -10047.31% | -10047.31% |
| Process write MB | 538.2 | 538.2 | -0.029 | -0.01% | -0.01% |
| Guest write MB | 464.1 | 463.2 | 0.922 | +0.20% | +0.20% |
| CPU s | 138.5 | 168.2 | -29.770 | -21.50% | -21.50% |
| System CPU s | 2.900 | 16.190 | -13.290 | -458.28% | -458.28% |
| Peak RSS MiB | 11,449.7 | 5,647.1 | 5,802.6 | +50.68% | +50.68% |
| End anon MiB | 761.8 | 762.0 | -0.211 | -0.03% | -0.03% |
| Major faults | 2,227.0 | 352.0 | 1,875.0 | +84.19% | +84.19% |
| Minor faults | 433,661.0 | 808,051.0 | -374,390.0 | -86.33% | -86.33% |
| File refaults, cgroup | 29.000 | 563.0 | -534.0 | -1841.38% | -1841.38% |
| End resident % | 99.998 | 44.108 | 55.890 | +55.89% | +55.89% |
| Startup s | 7.507 | 6.921 | 0.587 | +7.81% | +7.81% |
| Stop s | 2.381 | 3.239 | -0.858 | -36.04% | -36.04% |
| DB growth MB | 91.299 | 91.299 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.374 | 5.031 | 6.343 | +55.77% | +55.77% |

## griddefaultwarm · 288 blocks · dbcache default · warm · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| griddefaultwarm-288-default-warm-02-prefetch | 57.749 | 0.0000 | 0.0001 | 140.40 | 11448.7 | 0 | — | — | — |
| griddefaultwarm-288-default-warm-02-stock | 59.371 | 0.0000 | 0.0000 | 146.62 | 11450.8 | 6 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 59.371 | 57.749 | 1.621 | +2.73% | +2.73% |
| Connect s | 44.202 | 42.218 | 1.984 | +4.49% | +4.49% |
| Process read GB | 0.000 | 0.000 | 0.000 | +11.11% | +11.11% |
| Guest read GB | 0.000 | 0.000 | -0.000 | -133.33% | -133.33% |
| Guest read requests | 9.000 | 20.000 | -11.000 | -122.22% | -122.22% |
| Process write MB | 538.2 | 538.2 | 0.041 | +0.01% | +0.01% |
| Guest write MB | 464.2 | 462.8 | 1.376 | +0.30% | +0.30% |
| CPU s | 146.6 | 140.4 | 6.220 | +4.24% | +4.24% |
| System CPU s | 4.050 | 5.250 | -1.200 | -29.63% | -29.63% |
| Peak RSS MiB | 11,450.8 | 11,448.7 | 2.047 | +0.02% | +0.02% |
| End anon MiB | 760.6 | 755.0 | 5.621 | +0.74% | +0.74% |
| Major faults | 6.000 | 0.000 | 6.000 | +100.00% | +100.00% |
| Minor faults | 448,015.0 | 452,546.0 | -4,531.0 | -1.01% | -1.01% |
| File refaults, cgroup | 12.000 | 23.000 | -11.000 | -91.67% | -91.67% |
| End resident % | 99.998 | 99.999 | -0.000 | -0.00% | -0.00% |
| Startup s | 6.018 | 5.942 | 0.075 | +1.25% | +1.25% |
| Stop s | 3.138 | 2.528 | 0.610 | +19.45% | +19.45% |
| DB growth MB | 91.299 | 91.299 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 0.000 | 0.000 | -0.000 | -290.91% | -290.91% |

## limited · 36 blocks · dbcache 64 · cold · 8192 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| limited-36-64-cold-02-random | 14.364 | 1.0460 | 1.0460 | 36.21 | 1718.6 | 255,927 | 110733 | 813.4 | 1.286× |
| limited-36-64-cold-02-meter | 60.931 | 215.7549 | 215.7566 | 118.00 | 1071.7 | 55,410 | 110733 | 795.2 | 271.3× |
| limited-36-64-cold-02-stock | 62.485 | 214.4893 | 214.4903 | 120.92 | 1076.0 | 54,578 | — | — | — |

| Metric | stock | meter | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 62.485 | 60.931 | 1.554 | +2.49% | +2.49% |
| Connect s | 59.714 | 58.205 | 1.509 | +2.53% | +2.53% |
| Process read GB | 214.5 | 215.8 | -1.266 | -0.59% | -0.59% |
| Guest read GB | 214.5 | 215.8 | -1.266 | -0.59% | -0.59% |
| Guest read requests | 825,004.0 | 829,479.0 | -4,475.0 | -0.54% | -0.54% |
| Process write MB | 65.651 | 65.819 | -0.168 | -0.26% | -0.26% |
| Guest write MB | 78.782 | 79.020 | -0.238 | -0.30% | -0.30% |
| CPU s | 120.9 | 118.0 | 2.920 | +2.41% | +2.41% |
| System CPU s | 92.520 | 89.630 | 2.890 | +3.12% | +3.12% |
| Peak RSS MiB | 1,076.0 | 1,071.7 | 4.281 | +0.40% | +0.40% |
| End anon MiB | 587.1 | 587.6 | -0.426 | -0.07% | -0.07% |
| Major faults | 54,578.0 | 55,410.0 | -832.0 | -1.52% | -1.52% |
| Minor faults | 250,627.0 | 253,649.0 | -3,022.0 | -1.21% | -1.21% |
| File refaults, cgroup | 49,592,172.0 | 49,901,443.0 | -309,271.0 | -0.62% | -0.62% |
| End resident % | 65.305 | 65.288 | 0.017 | +0.03% | +0.03% |
| Startup s | 9.903 | 6.391 | 3.512 | +35.47% | +35.47% |
| Stop s | 1.634 | 1.172 | 0.462 | +28.26% | +28.26% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 214.6 | 215.8 | -1.138 | -0.53% | -0.53% |

| Metric | stock | random | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 62.485 | 14.364 | 48.121 | +77.01% | +77.01% |
| Connect s | 59.714 | 11.278 | 48.436 | +81.11% | +81.11% |
| Process read GB | 214.5 | 1.046 | 213.4 | +99.51% | +99.51% |
| Guest read GB | 214.5 | 1.046 | 213.4 | +99.51% | +99.51% |
| Guest read requests | 825,004.0 | 255,365.0 | 569,639.0 | +69.05% | +69.05% |
| Process write MB | 65.651 | 65.135 | 0.516 | +0.79% | +0.79% |
| Guest write MB | 78.782 | 0.000 | 78.782 | +100.00% | +100.00% |
| CPU s | 120.9 | 36.210 | 84.710 | +70.05% | +70.05% |
| System CPU s | 92.520 | 6.600 | 85.920 | +92.87% | +92.87% |
| Peak RSS MiB | 1,076.0 | 1,718.6 | -642.6 | -59.73% | -59.73% |
| End anon MiB | 587.1 | 573.3 | 13.820 | +2.35% | +2.35% |
| Major faults | 54,578.0 | 255,927.0 | -201,349.0 | -368.92% | -368.92% |
| Minor faults | 250,627.0 | 94,357.0 | 156,270.0 | +62.35% | +62.35% |
| File refaults, cgroup | 49,592,172.0 | 1.000 | 49,592,171.0 | +100.00% | +100.00% |
| End resident % | 65.305 | 9.205 | 56.100 | +85.90% | +85.90% |
| Startup s | 9.903 | 8.765 | 1.137 | +11.48% | +11.48% |
| Stop s | 1.634 | 1.328 | 0.306 | +18.74% | +18.74% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 214.6 | 1.192 | 213.4 | +99.44% | +99.44% |

| Metric | meter | random | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 60.931 | 14.364 | 46.567 | +76.43% | +76.43% |
| Connect s | 58.205 | 11.278 | 46.927 | +80.62% | +80.62% |
| Process read GB | 215.8 | 1.046 | 214.7 | +99.52% | +99.52% |
| Guest read GB | 215.8 | 1.046 | 214.7 | +99.52% | +99.52% |
| Guest read requests | 829,479.0 | 255,365.0 | 574,114.0 | +69.21% | +69.21% |
| Process write MB | 65.819 | 65.135 | 0.684 | +1.04% | +1.04% |
| Guest write MB | 79.020 | 0.000 | 79.020 | +100.00% | +100.00% |
| CPU s | 118.0 | 36.210 | 81.790 | +69.31% | +69.31% |
| System CPU s | 89.630 | 6.600 | 83.030 | +92.64% | +92.64% |
| Peak RSS MiB | 1,071.7 | 1,718.6 | -646.9 | -60.36% | -60.36% |
| End anon MiB | 587.6 | 573.3 | 14.246 | +2.42% | +2.42% |
| Major faults | 55,410.0 | 255,927.0 | -200,517.0 | -361.88% | -361.88% |
| Minor faults | 253,649.0 | 94,357.0 | 159,292.0 | +62.80% | +62.80% |
| File refaults, cgroup | 49,901,443.0 | 1.000 | 49,901,442.0 | +100.00% | +100.00% |
| End resident % | 65.288 | 9.205 | 56.082 | +85.90% | +85.90% |
| Startup s | 6.391 | 8.765 | -2.375 | -37.16% | -37.16% |
| Stop s | 1.172 | 1.328 | -0.156 | -13.28% | -13.28% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 215.8 | 1.192 | 214.6 | +99.45% | +99.45% |

## native · 36 blocks · dbcache 64 · cold · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| native-36-64-cold-01-stock | 10.447 | 11.3593 | 11.3593 | 20.24 | 5544.3 | 2,199 | — | — | — |
| native-36-64-cold-01-random | 11.729 | 1.0460 | 1.0460 | 27.38 | 1718.1 | 256,133 | 110733 | 818.4 | 1.278× |
| native-36-64-cold-01-prefetch | 9.076 | 2.0239 | 2.0239 | 23.15 | 2096.9 | 334 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 10.447 | 9.076 | 1.371 | +13.13% | +13.13% |
| Connect s | 8.658 | 6.613 | 2.045 | +23.62% | +23.62% |
| Process read GB | 11.359 | 2.024 | 9.335 | +82.18% | +82.18% |
| Guest read GB | 11.359 | 2.024 | 9.335 | +82.18% | +82.18% |
| Guest read requests | 4,421.0 | 80,918.0 | -76,497.0 | -1730.31% | -1730.31% |
| Process write MB | 65.098 | 65.085 | 0.012 | +0.02% | +0.02% |
| Guest write MB | 0.020 | 0.000 | 0.020 | +100.00% | +100.00% |
| CPU s | 20.240 | 23.150 | -2.910 | -14.38% | -14.38% |
| System CPU s | 1.570 | 3.090 | -1.520 | -96.82% | -96.82% |
| Peak RSS MiB | 5,544.3 | 2,096.9 | 3,447.4 | +62.18% | +62.18% |
| End anon MiB | 573.0 | 575.1 | -2.105 | -0.37% | -0.37% |
| Major faults | 2,199.0 | 334.0 | 1,865.0 | +84.81% | +84.81% |
| Minor faults | 165,498.0 | 188,676.0 | -23,178.0 | -14.01% | -14.01% |
| File refaults, cgroup | 0.000 | 3.000 | -3.000 | — | — |
| End resident % | 99.984 | 17.831 | 82.152 | +82.17% | +82.17% |
| Startup s | 6.980 | 5.642 | 1.338 | +19.16% | +19.16% |
| Stop s | 0.620 | 0.921 | -0.301 | -48.59% | -48.59% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.372 | 2.028 | 9.344 | +82.17% | +82.17% |

| Metric | stock | random | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 10.447 | 11.729 | -1.282 | -12.27% | -12.27% |
| Connect s | 8.658 | 9.409 | -0.751 | -8.67% | -8.67% |
| Process read GB | 11.359 | 1.046 | 10.313 | +90.79% | +90.79% |
| Guest read GB | 11.359 | 1.046 | 10.313 | +90.79% | +90.79% |
| Guest read requests | 4,421.0 | 255,370.0 | -250,949.0 | -5676.29% | -5676.29% |
| Process write MB | 65.098 | 65.126 | -0.029 | -0.04% | -0.04% |
| Guest write MB | 0.020 | 0.070 | -0.049 | -240.00% | -240.00% |
| CPU s | 20.240 | 27.380 | -7.140 | -35.28% | -35.28% |
| System CPU s | 1.570 | 4.550 | -2.980 | -189.81% | -189.81% |
| Peak RSS MiB | 5,544.3 | 1,718.1 | 3,826.2 | +69.01% | +69.01% |
| End anon MiB | 573.0 | 572.5 | 0.500 | +0.09% | +0.09% |
| Major faults | 2,199.0 | 256,133.0 | -253,934.0 | -11547.70% | -11547.70% |
| Minor faults | 165,498.0 | 95,003.0 | 70,495.0 | +42.60% | +42.60% |
| File refaults, cgroup | 0.000 | 9.000 | -9.000 | — | — |
| End resident % | 99.984 | 9.205 | 90.778 | +90.79% | +90.79% |
| Startup s | 6.980 | 6.001 | 0.979 | +14.02% | +14.02% |
| Stop s | 0.620 | 0.877 | -0.257 | -41.45% | -41.45% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.372 | 1.047 | 10.325 | +90.79% | +90.79% |

| Metric | random | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 11.729 | 9.076 | 2.653 | +22.62% | +22.62% |
| Connect s | 9.409 | 6.613 | 2.796 | +29.71% | +29.71% |
| Process read GB | 1.046 | 2.024 | -0.978 | -93.49% | -93.49% |
| Guest read GB | 1.046 | 2.024 | -0.978 | -93.49% | -93.49% |
| Guest read requests | 255,370.0 | 80,918.0 | 174,452.0 | +68.31% | +68.31% |
| Process write MB | 65.126 | 65.085 | 0.041 | +0.06% | +0.06% |
| Guest write MB | 0.070 | 0.000 | 0.070 | +100.00% | +100.00% |
| CPU s | 27.380 | 23.150 | 4.230 | +15.45% | +15.45% |
| System CPU s | 4.550 | 3.090 | 1.460 | +32.09% | +32.09% |
| Peak RSS MiB | 1,718.1 | 2,096.9 | -378.8 | -22.05% | -22.05% |
| End anon MiB | 572.5 | 575.1 | -2.605 | -0.46% | -0.46% |
| Major faults | 256,133.0 | 334.0 | 255,799.0 | +99.87% | +99.87% |
| Minor faults | 95,003.0 | 188,676.0 | -93,673.0 | -98.60% | -98.60% |
| File refaults, cgroup | 9.000 | 3.000 | 6.000 | +66.67% | +66.67% |
| End resident % | 9.205 | 17.831 | -8.626 | -93.70% | -93.70% |
| Startup s | 6.001 | 5.642 | 0.359 | +5.98% | +5.98% |
| Stop s | 0.877 | 0.921 | -0.044 | -5.05% | -5.05% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 1.047 | 2.028 | -0.981 | -93.70% | -93.70% |

## preflight · 36 blocks · dbcache 64 · cold · 0 MiB ballast

Pilot only. An independent Core regression test was active. Excluded from the quiet series.

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| preflight-36-64-cold-01-stock | 9.105 | 11.3593 | 11.3593 | 19.19 | 5556.7 | 2,203 | — | — | — |
| preflight-36-64-cold-01-meter | 8.561 | 11.3593 | 11.3593 | 18.46 | 5573.7 | 2,204 | 110733 | 794.2 | 14.302× |
| preflight-36-64-cold-01-random | 11.793 | 1.0460 | 1.0460 | 25.58 | 1715.1 | 255,985 | 110733 | 817.4 | 1.280× |

| Metric | stock | meter | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 9.105 | 8.561 | 0.544 | +5.98% | +5.98% |
| Connect s | 7.297 | 6.643 | 0.654 | +8.96% | +8.96% |
| Process read GB | 11.359 | 11.359 | 0.000 | +0.00% | +0.00% |
| Guest read GB | 11.359 | 11.359 | 0.000 | +0.00% | +0.00% |
| Guest read requests | 4,861.0 | 5,276.0 | -415.0 | -8.54% | -8.54% |
| Process write MB | 65.081 | 65.147 | -0.066 | -0.10% | -0.10% |
| Guest write MB | 0.000 | 0.000 | 0.000 | — | — |
| CPU s | 19.190 | 18.460 | 0.730 | +3.80% | +3.80% |
| System CPU s | 1.810 | 1.930 | -0.120 | -6.63% | -6.63% |
| Peak RSS MiB | 5,556.7 | 5,573.7 | -16.930 | -0.30% | -0.30% |
| End anon MiB | 575.0 | 574.9 | 0.098 | +0.02% | +0.02% |
| Major faults | 2,203.0 | 2,204.0 | -1.000 | -0.05% | -0.05% |
| Minor faults | 165,955.0 | 166,168.0 | -213.0 | -0.13% | -0.13% |
| File refaults, cgroup | 0.000 | 0.000 | 0.000 | — | — |
| End resident % | 99.984 | 99.984 | 0.000 | +0.00% | +0.00% |
| Startup s | 7.634 | 6.857 | 0.777 | +10.18% | +10.18% |
| Stop s | 0.667 | 0.667 | 0.000 | +0.00% | +0.00% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.372 | 11.373 | -0.001 | -0.01% | -0.01% |

| Metric | stock | random | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 9.105 | 11.793 | -2.687 | -29.51% | -29.51% |
| Connect s | 7.297 | 9.332 | -2.035 | -27.89% | -27.89% |
| Process read GB | 11.359 | 1.046 | 10.313 | +90.79% | +90.79% |
| Guest read GB | 11.359 | 1.046 | 10.313 | +90.79% | +90.79% |
| Guest read requests | 4,861.0 | 255,365.0 | -250,504.0 | -5153.34% | -5153.34% |
| Process write MB | 65.081 | 65.130 | -0.049 | -0.08% | -0.08% |
| Guest write MB | 0.000 | 0.000 | 0.000 | — | — |
| CPU s | 19.190 | 25.580 | -6.390 | -33.30% | -33.30% |
| System CPU s | 1.810 | 4.460 | -2.650 | -146.41% | -146.41% |
| Peak RSS MiB | 5,556.7 | 1,715.1 | 3,841.6 | +69.13% | +69.13% |
| End anon MiB | 575.0 | 569.8 | 5.145 | +0.89% | +0.89% |
| Major faults | 2,203.0 | 255,985.0 | -253,782.0 | -11519.84% | -11519.84% |
| Minor faults | 165,955.0 | 94,448.0 | 71,507.0 | +43.09% | +43.09% |
| File refaults, cgroup | 0.000 | 0.000 | 0.000 | — | — |
| End resident % | 99.984 | 9.205 | 90.778 | +90.79% | +90.79% |
| Startup s | 7.634 | 6.168 | 1.466 | +19.20% | +19.20% |
| Stop s | 0.667 | 0.724 | -0.057 | -8.57% | -8.57% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.372 | 1.047 | 10.325 | +90.79% | +90.79% |

| Metric | meter | random | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 8.561 | 11.793 | -3.232 | -37.75% | -37.75% |
| Connect s | 6.643 | 9.332 | -2.689 | -40.48% | -40.48% |
| Process read GB | 11.359 | 1.046 | 10.313 | +90.79% | +90.79% |
| Guest read GB | 11.359 | 1.046 | 10.313 | +90.79% | +90.79% |
| Guest read requests | 5,276.0 | 255,365.0 | -250,089.0 | -4740.13% | -4740.13% |
| Process write MB | 65.147 | 65.130 | 0.016 | +0.03% | +0.03% |
| Guest write MB | 0.000 | 0.000 | 0.000 | — | — |
| CPU s | 18.460 | 25.580 | -7.120 | -38.57% | -38.57% |
| System CPU s | 1.930 | 4.460 | -2.530 | -131.09% | -131.09% |
| Peak RSS MiB | 5,573.7 | 1,715.1 | 3,858.5 | +69.23% | +69.23% |
| End anon MiB | 574.9 | 569.8 | 5.047 | +0.88% | +0.88% |
| Major faults | 2,204.0 | 255,985.0 | -253,781.0 | -11514.56% | -11514.56% |
| Minor faults | 166,168.0 | 94,448.0 | 71,720.0 | +43.16% | +43.16% |
| File refaults, cgroup | 0.000 | 0.000 | 0.000 | — | — |
| End resident % | 99.984 | 9.205 | 90.778 | +90.79% | +90.79% |
| Startup s | 6.857 | 6.168 | 0.689 | +10.04% | +10.04% |
| Stop s | 0.667 | 0.724 | -0.057 | -8.58% | -8.58% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.373 | 1.047 | 10.326 | +90.79% | +90.79% |

## refine · 36 blocks · dbcache 64 · cold · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| refine-36-64-cold-02-metadata | 10.310 | 1.0460 | 1.0460 | 27.81 | 1717.2 | 5 | — | — | — |
| refine-36-64-cold-02-prefetch | 9.001 | 2.0239 | 2.0239 | 22.97 | 2094.8 | 336 | — | — | — |
| refine-36-64-cold-02-stock | 11.972 | 11.3593 | 11.3593 | 22.04 | 5564.7 | 2,214 | — | — | — |

| Metric | stock | metadata | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 11.972 | 10.310 | 1.661 | +13.88% | +13.88% |
| Connect s | 9.717 | 7.499 | 2.218 | +22.83% | +22.83% |
| Process read GB | 11.359 | 1.046 | 10.313 | +90.79% | +90.79% |
| Guest read GB | 11.359 | 1.046 | 10.313 | +90.79% | +90.79% |
| Guest read requests | 5,262.0 | 89,786.0 | -84,524.0 | -1606.31% | -1606.31% |
| Process write MB | 65.090 | 65.098 | -0.008 | -0.01% | -0.01% |
| Guest write MB | 0.000 | 0.000 | 0.000 | — | — |
| CPU s | 22.040 | 27.810 | -5.770 | -26.18% | -26.18% |
| System CPU s | 2.060 | 3.810 | -1.750 | -84.95% | -84.95% |
| Peak RSS MiB | 5,564.7 | 1,717.2 | 3,847.5 | +69.14% | +69.14% |
| End anon MiB | 572.1 | 571.5 | 0.547 | +0.10% | +0.10% |
| Major faults | 2,214.0 | 5.000 | 2,209.0 | +99.77% | +99.77% |
| Minor faults | 165,424.0 | 191,183.0 | -25,759.0 | -15.57% | -15.57% |
| File refaults, cgroup | 0.000 | 0.000 | 0.000 | — | — |
| End resident % | 99.984 | 9.205 | 90.778 | +90.79% | +90.79% |
| Startup s | 6.017 | 6.730 | -0.713 | -11.84% | -11.84% |
| Stop s | 1.030 | 1.436 | -0.407 | -39.49% | -39.49% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.372 | 1.056 | 10.316 | +90.71% | +90.71% |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 11.972 | 9.001 | 2.971 | +24.81% | +24.81% |
| Connect s | 9.717 | 6.663 | 3.054 | +31.43% | +31.43% |
| Process read GB | 11.359 | 2.024 | 9.335 | +82.18% | +82.18% |
| Guest read GB | 11.359 | 2.024 | 9.335 | +82.18% | +82.18% |
| Guest read requests | 5,262.0 | 80,869.0 | -75,607.0 | -1436.85% | -1436.85% |
| Process write MB | 65.090 | 65.085 | 0.004 | +0.01% | +0.01% |
| Guest write MB | 0.000 | 0.000 | 0.000 | — | — |
| CPU s | 22.040 | 22.970 | -0.930 | -4.22% | -4.22% |
| System CPU s | 2.060 | 3.190 | -1.130 | -54.85% | -54.85% |
| Peak RSS MiB | 5,564.7 | 2,094.8 | 3,469.9 | +62.36% | +62.36% |
| End anon MiB | 572.1 | 574.9 | -2.848 | -0.50% | -0.50% |
| Major faults | 2,214.0 | 336.0 | 1,878.0 | +84.82% | +84.82% |
| Minor faults | 165,424.0 | 188,553.0 | -23,129.0 | -13.98% | -13.98% |
| File refaults, cgroup | 0.000 | 0.000 | 0.000 | — | — |
| End resident % | 99.984 | 17.831 | 82.152 | +82.17% | +82.17% |
| Startup s | 6.017 | 6.707 | -0.690 | -11.47% | -11.47% |
| Stop s | 1.030 | 0.769 | 0.261 | +25.35% | +25.35% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.372 | 2.028 | 9.344 | +82.17% | +82.17% |

| Metric | prefetch | metadata | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 9.001 | 10.310 | -1.309 | -14.55% | -14.55% |
| Connect s | 6.663 | 7.499 | -0.835 | -12.54% | -12.54% |
| Process read GB | 2.024 | 1.046 | 0.978 | +48.32% | +48.32% |
| Guest read GB | 2.024 | 1.046 | 0.978 | +48.32% | +48.32% |
| Guest read requests | 80,869.0 | 89,786.0 | -8,917.0 | -11.03% | -11.03% |
| Process write MB | 65.085 | 65.098 | -0.012 | -0.02% | -0.02% |
| Guest write MB | 0.000 | 0.000 | 0.000 | — | — |
| CPU s | 22.970 | 27.810 | -4.840 | -21.07% | -21.07% |
| System CPU s | 3.190 | 3.810 | -0.620 | -19.44% | -19.44% |
| Peak RSS MiB | 2,094.8 | 1,717.2 | 377.6 | +18.02% | +18.02% |
| End anon MiB | 574.9 | 571.5 | 3.395 | +0.59% | +0.59% |
| Major faults | 336.0 | 5.000 | 331.0 | +98.51% | +98.51% |
| Minor faults | 188,553.0 | 191,183.0 | -2,630.0 | -1.39% | -1.39% |
| File refaults, cgroup | 0.000 | 0.000 | 0.000 | — | — |
| End resident % | 17.831 | 9.205 | 8.626 | +48.38% | +48.38% |
| Startup s | 6.707 | 6.730 | -0.023 | -0.34% | -0.34% |
| Stop s | 0.769 | 1.436 | -0.668 | -86.85% | -86.85% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 2.028 | 1.056 | 0.972 | +47.93% | +47.93% |

## rep · 36 blocks · dbcache 64 · cold · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| rep1-36-64-cold-01-stock | 10.571 | 11.3593 | 11.3593 | 21.05 | 5565.1 | 2,206 | — | — | — |
| rep1-36-64-cold-01-meter | 8.755 | 11.3593 | 11.3619 | 18.82 | 5557.4 | 2,210 | 110733 | 794.2 | 14.302× |
| rep1-36-64-cold-01-random | 12.707 | 1.0460 | 1.0461 | 30.77 | 1717.7 | 255,919 | 110733 | 815.4 | 1.283× |
| rep2-36-64-cold-02-random | 12.380 | 1.0459 | 1.0459 | 29.80 | 1718.2 | 256,093 | 110733 | 817.4 | 1.280× |
| rep2-36-64-cold-02-meter | 11.638 | 11.3593 | 11.3593 | 20.10 | 5559.8 | 2,205 | 110733 | 793.2 | 14.321× |
| rep2-36-64-cold-02-stock | 10.069 | 11.3593 | 11.3593 | 21.04 | 5561.5 | 2,199 | — | — | — |
| rep3-36-64-cold-03-stock | 10.362 | 11.3593 | 11.3594 | 19.86 | 5554.2 | 2,208 | — | — | — |
| rep3-36-64-cold-03-meter | 10.524 | 11.3593 | 11.3594 | 23.01 | 5555.6 | 2,200 | 110733 | 794.2 | 14.302× |
| rep3-36-64-cold-03-random | 11.677 | 1.0460 | 1.0460 | 27.29 | 1717.9 | 256,212 | 110733 | 819.4 | 1.277× |
| rep4-36-64-cold-04-random | 11.847 | 1.0460 | 1.0462 | 27.22 | 1717.6 | 256,087 | 110733 | 816.4 | 1.281× |
| rep4-36-64-cold-04-meter | 11.499 | 11.3593 | 11.3593 | 20.77 | 5563.4 | 2,209 | 110733 | 795.2 | 14.284× |
| rep4-36-64-cold-04-stock | 9.538 | 11.3594 | 11.3594 | 20.87 | 5562.7 | 2,202 | — | — | — |
| rep5-36-64-cold-05-stock | 10.349 | 11.3593 | 11.3593 | 20.54 | 5555.4 | 2,210 | — | — | — |
| rep5-36-64-cold-05-meter | 9.122 | 11.3594 | 11.3594 | 20.05 | 5571.2 | 2,202 | 110733 | 795.2 | 14.284× |
| rep5-36-64-cold-05-random | 11.671 | 1.0460 | 1.0460 | 27.32 | 1719.9 | 255,952 | 110733 | 817.4 | 1.280× |

| Metric | stock | meter | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 10.349 [9.538–10.571] | 10.524 [8.755–11.638] | -0.176 | -1.70% | -1.57% |
| Connect s | 8.111 [7.569–8.937] | 7.765 [7.166–9.353] | 0.346 | +4.26% | +4.26% |
| Process read GB | 11.359 [11.359–11.359] | 11.359 [11.359–11.359] | 0.000 | +0.00% | +0.00% |
| Guest read GB | 11.359 [11.359–11.359] | 11.359 [11.359–11.362] | -0.000 | -0.00% | -0.00% |
| Guest read requests | 4,890.0 [4,695.0–5,586.0] | 4,814.0 [4,764.0–5,936.0] | 76.000 | +1.55% | -2.53% |
| Process write MB | 65.085 [65.081–65.090] | 65.118 [65.114–65.135] | -0.033 | -0.05% | -0.05% |
| Guest write MB | 0.016 [0.000–0.033] | 0.000 [0.000–0.029] | 0.016 | +100.00% | — |
| CPU s | 20.870 [19.860–21.050] | 20.100 [18.820–23.010] | 0.770 | +3.69% | +2.39% |
| System CPU s | 2.110 [1.680–2.190] | 2.060 [1.500–2.570] | 0.050 | +2.37% | +0.49% |
| Peak RSS MiB | 5,561.5 [5,554.2–5,565.1] | 5,559.8 [5,555.6–5,571.2] | 1.719 | +0.03% | -0.01% |
| End anon MiB | 587.3 [572.2–590.5] | 587.6 [572.9–592.1] | -0.352 | -0.06% | +0.01% |
| Major faults | 2,206.0 [2,199.0–2,210.0] | 2,205.0 [2,200.0–2,210.0] | 1.000 | +0.05% | -0.18% |
| Minor faults | 165,400.0 [164,740.0–166,231.0] | 165,525.0 [165,360.0–166,536.0] | -125.0 | -0.08% | +0.02% |
| File refaults, cgroup | 1.000 [0.000–6.000] | 6.000 [0.000–631.0] | -5.000 | -500.00% | — |
| End resident % | 99.984 [99.984–99.984] | 99.984 [99.984–99.984] | 0.000 | +0.00% | +0.00% |
| Startup s | 7.364 [6.136–7.461] | 6.488 [5.777–6.641] | 0.875 | +11.89% | +10.09% |
| Stop s | 0.817 [0.616–1.020] | 0.766 [0.617–1.121] | 0.050 | +6.17% | +7.34% |
| DB growth MB | 22.432 [22.432–22.432] | 22.432 [22.432–22.432] | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 [0.000–0.000] | 0.000 [0.000–0.000] | 0.000 | — | — |
| Compactions through stop | 1.000 [1.000–1.000] | 1.000 [1.000–1.000] | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.372 [11.372–11.377] | 11.372 [11.372–11.375] | -0.000 | -0.00% | +0.00% |

| Metric | stock | random | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 10.349 [9.538–10.571] | 11.847 [11.671–12.707] | -1.499 | -14.48% | -20.21% |
| Connect s | 8.111 [7.569–8.937] | 9.228 [9.173–10.026] | -1.118 | -13.78% | -13.75% |
| Process read GB | 11.359 [11.359–11.359] | 1.046 [1.046–1.046] | 10.313 | +90.79% | +90.79% |
| Guest read GB | 11.359 [11.359–11.359] | 1.046 [1.046–1.046] | 10.313 | +90.79% | +90.79% |
| Guest read requests | 4,890.0 [4,695.0–5,586.0] | 255,368.0 [255,358.0–255,389.0] | -250,478.0 | -5122.25% | -5122.04% |
| Process write MB | 65.085 [65.081–65.090] | 65.118 [65.114–65.143] | -0.033 | -0.05% | -0.05% |
| Guest write MB | 0.016 [0.000–0.033] | 0.041 [0.000–2.597] | -0.025 | -150.00% | — |
| CPU s | 20.870 [19.860–21.050] | 27.320 [27.220–30.770] | -6.450 | -30.91% | -37.41% |
| System CPU s | 2.110 [1.680–2.190] | 4.830 [4.640–5.870] | -2.720 | -128.91% | -134.47% |
| Peak RSS MiB | 5,561.5 [5,554.2–5,565.1] | 1,717.9 [1,717.6–1,719.9] | 3,843.7 | +69.11% | +69.11% |
| End anon MiB | 587.3 [572.2–590.5] | 571.9 [571.7–574.3] | 15.348 | +2.61% | +2.61% |
| Major faults | 2,206.0 [2,199.0–2,210.0] | 256,087.0 [255,919.0–256,212.0] | -253,881.0 | -11508.66% | -11503.80% |
| Minor faults | 165,400.0 [164,740.0–166,231.0] | 94,804.0 [94,434.0–96,015.0] | 70,596.0 | +42.68% | +42.68% |
| File refaults, cgroup | 1.000 [0.000–6.000] | 18.000 [0.000–56.000] | -17.000 | -1700.00% | — |
| End resident % | 99.984 [99.984–99.984] | 9.205 [9.205–9.207] | 90.778 | +90.79% | +90.79% |
| Startup s | 7.364 [6.136–7.461] | 6.875 [6.100–8.790] | 0.489 | +6.64% | +2.19% |
| Stop s | 0.817 [0.616–1.020] | 0.974 [0.669–1.381] | -0.157 | -19.23% | -10.75% |
| DB growth MB | 22.432 [22.432–22.432] | 22.432 [22.432–22.432] | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 [0.000–0.000] | 0.000 [0.000–0.000] | 0.000 | — | — |
| Compactions through stop | 1.000 [1.000–1.000] | 1.000 [1.000–1.000] | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.372 [11.372–11.377] | 1.047 [1.047–1.048] | 10.325 | +90.79% | +90.79% |

| Metric | meter | random | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 10.524 [8.755–11.638] | 11.847 [11.671–12.707] | -1.323 | -12.57% | -10.95% |
| Connect s | 7.765 [7.166–9.353] | 9.228 [9.173–10.026] | -1.463 | -18.84% | -18.82% |
| Process read GB | 11.359 [11.359–11.359] | 1.046 [1.046–1.046] | 10.313 | +90.79% | +90.79% |
| Guest read GB | 11.359 [11.359–11.362] | 1.046 [1.046–1.046] | 10.313 | +90.79% | +90.79% |
| Guest read requests | 4,814.0 [4,764.0–5,936.0] | 255,368.0 [255,358.0–255,389.0] | -250,554.0 | -5204.69% | -5205.13% |
| Process write MB | 65.118 [65.114–65.135] | 65.118 [65.114–65.143] | 0.000 | +0.00% | -0.01% |
| Guest write MB | 0.000 [0.000–0.029] | 0.041 [0.000–2.597] | -0.041 | — | — |
| CPU s | 20.100 [18.820–23.010] | 27.320 [27.220–30.770] | -7.220 | -35.92% | -36.26% |
| System CPU s | 2.060 [1.500–2.570] | 4.830 [4.640–5.870] | -2.770 | -134.47% | -125.24% |
| Peak RSS MiB | 5,559.8 [5,555.6–5,571.2] | 1,717.9 [1,717.6–1,719.9] | 3,842.0 | +69.10% | +69.10% |
| End anon MiB | 587.6 [572.9–592.1] | 571.9 [571.7–574.3] | 15.699 | +2.67% | +2.58% |
| Major faults | 2,205.0 [2,200.0–2,210.0] | 256,087.0 [255,919.0–256,212.0] | -253,882.0 | -11513.92% | -11514.20% |
| Minor faults | 165,525.0 [165,360.0–166,536.0] | 94,804.0 [94,434.0–96,015.0] | 70,721.0 | +42.73% | +42.81% |
| File refaults, cgroup | 6.000 [0.000–631.0] | 18.000 [0.000–56.000] | -12.000 | -200.00% | — |
| End resident % | 99.984 [99.984–99.984] | 9.205 [9.205–9.207] | 90.778 | +90.79% | +90.79% |
| Startup s | 6.488 [5.777–6.641] | 6.875 [6.100–8.790] | -0.387 | -5.96% | -8.78% |
| Stop s | 0.766 [0.617–1.121] | 0.974 [0.669–1.381] | -0.207 | -27.07% | -27.07% |
| DB growth MB | 22.432 [22.432–22.432] | 22.432 [22.432–22.432] | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 [0.000–0.000] | 0.000 [0.000–0.000] | 0.000 | — | — |
| Compactions through stop | 1.000 [1.000–1.000] | 1.000 [1.000–1.000] | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.372 [11.372–11.375] | 1.047 [1.047–1.048] | 10.325 | +90.79% | +90.79% |

## reversepressure · 36 blocks · dbcache 64 · cold · 8192 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| reversepressure-36-64-cold-01-stock | 74.060 | 212.0491 | 212.0522 | 119.06 | 1016.9 | 55,011 | — | — | — |
| reversepressure-36-64-cold-01-random | 12.913 | 1.0460 | 1.0460 | 32.49 | 1717.7 | 256,026 | 110733 | 814.4 | 1.284× |
| reversepressure-36-64-cold-01-prefetch | 9.427 | 2.0239 | 2.0239 | 24.16 | 2096.9 | 335 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 74.060 | 9.427 | 64.633 | +87.27% | +87.27% |
| Connect s | 71.454 | 7.002 | 64.452 | +90.20% | +90.20% |
| Process read GB | 212.0 | 2.024 | 210.0 | +99.05% | +99.05% |
| Guest read GB | 212.1 | 2.024 | 210.0 | +99.05% | +99.05% |
| Guest read requests | 815,474.0 | 81,160.0 | 734,314.0 | +90.05% | +90.05% |
| Process write MB | 65.585 | 65.094 | 0.492 | +0.75% | +0.75% |
| Guest write MB | 67.953 | 0.000 | 67.953 | +100.00% | +100.00% |
| CPU s | 119.1 | 24.160 | 94.900 | +79.71% | +79.71% |
| System CPU s | 84.060 | 3.270 | 80.790 | +96.11% | +96.11% |
| Peak RSS MiB | 1,016.9 | 2,096.9 | -1,080.0 | -106.20% | -106.20% |
| End anon MiB | 572.9 | 575.4 | -2.434 | -0.42% | -0.42% |
| Major faults | 55,011.0 | 335.0 | 54,676.0 | +99.39% | +99.39% |
| Minor faults | 252,870.0 | 188,742.0 | 64,128.0 | +25.36% | +25.36% |
| File refaults, cgroup | 48,997,096.0 | 7.000 | 48,997,089.0 | +100.00% | +100.00% |
| End resident % | 65.384 | 17.831 | 47.553 | +72.73% | +72.73% |
| Startup s | 6.560 | 6.501 | 0.059 | +0.89% | +0.89% |
| Stop s | 1.029 | 0.717 | 0.312 | +30.33% | +30.33% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 212.1 | 2.028 | 210.0 | +99.04% | +99.04% |

| Metric | stock | random | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 74.060 | 12.913 | 61.147 | +82.56% | +82.56% |
| Connect s | 71.454 | 10.221 | 61.233 | +85.70% | +85.70% |
| Process read GB | 212.0 | 1.046 | 211.0 | +99.51% | +99.51% |
| Guest read GB | 212.1 | 1.046 | 211.0 | +99.51% | +99.51% |
| Guest read requests | 815,474.0 | 255,366.0 | 560,108.0 | +68.68% | +68.68% |
| Process write MB | 65.585 | 65.122 | 0.463 | +0.71% | +0.71% |
| Guest write MB | 67.953 | 0.000 | 67.953 | +100.00% | +100.00% |
| CPU s | 119.1 | 32.490 | 86.570 | +72.71% | +72.71% |
| System CPU s | 84.060 | 5.480 | 78.580 | +93.48% | +93.48% |
| Peak RSS MiB | 1,016.9 | 1,717.7 | -700.8 | -68.92% | -68.92% |
| End anon MiB | 572.9 | 571.8 | 1.109 | +0.19% | +0.19% |
| Major faults | 55,011.0 | 256,026.0 | -201,015.0 | -365.41% | -365.41% |
| Minor faults | 252,870.0 | 94,559.0 | 158,311.0 | +62.61% | +62.61% |
| File refaults, cgroup | 48,997,096.0 | 3.000 | 48,997,093.0 | +100.00% | +100.00% |
| End resident % | 65.384 | 9.205 | 56.179 | +85.92% | +85.92% |
| Startup s | 6.560 | 9.955 | -3.395 | -51.76% | -51.76% |
| Stop s | 1.029 | 0.969 | 0.061 | +5.91% | +5.91% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 212.1 | 1.175 | 210.9 | +99.45% | +99.45% |

| Metric | random | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 12.913 | 9.427 | 3.486 | +26.99% | +26.99% |
| Connect s | 10.221 | 7.002 | 3.219 | +31.49% | +31.49% |
| Process read GB | 1.046 | 2.024 | -0.978 | -93.49% | -93.49% |
| Guest read GB | 1.046 | 2.024 | -0.978 | -93.49% | -93.49% |
| Guest read requests | 255,366.0 | 81,160.0 | 174,206.0 | +68.22% | +68.22% |
| Process write MB | 65.122 | 65.094 | 0.029 | +0.04% | +0.04% |
| Guest write MB | 0.000 | 0.000 | 0.000 | — | — |
| CPU s | 32.490 | 24.160 | 8.330 | +25.64% | +25.64% |
| System CPU s | 5.480 | 3.270 | 2.210 | +40.33% | +40.33% |
| Peak RSS MiB | 1,717.7 | 2,096.9 | -379.2 | -22.07% | -22.07% |
| End anon MiB | 571.8 | 575.4 | -3.543 | -0.62% | -0.62% |
| Major faults | 256,026.0 | 335.0 | 255,691.0 | +99.87% | +99.87% |
| Minor faults | 94,559.0 | 188,742.0 | -94,183.0 | -99.60% | -99.60% |
| File refaults, cgroup | 3.000 | 7.000 | -4.000 | -133.33% | -133.33% |
| End resident % | 9.205 | 17.831 | -8.626 | -93.70% | -93.70% |
| Startup s | 9.955 | 6.501 | 3.454 | +34.69% | +34.69% |
| Stop s | 0.969 | 0.717 | 0.251 | +25.95% | +25.95% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 1.175 | 2.028 | -0.853 | -72.56% | -72.56% |

## squeeze · 36 blocks · dbcache 64 · cold · 8192 MiB ballast

Pilot only. An independent Core regression test was active. Excluded from the quiet series.

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| squeeze-36-64-cold-01-random | 14.192 | 1.0460 | 1.0696 | 31.52 | 1720.5 | 255,829 | 110733 | 813.4 | 1.286× |
| squeeze-36-64-cold-01-stock | 87.857 | 294.1669 | 294.6053 | 142.65 | 966.2 | 69,991 | — | — | — |

| Metric | stock | random | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 87.857 | 14.192 | 73.665 | +83.85% | +83.85% |
| Connect s | 85.015 | 11.188 | 73.828 | +86.84% | +86.84% |
| Process read GB | 294.2 | 1.046 | 293.1 | +99.64% | +99.64% |
| Guest read GB | 294.6 | 1.070 | 293.5 | +99.64% | +99.64% |
| Guest read requests | 1,096,818.0 | 255,570.0 | 841,248.0 | +76.70% | +76.70% |
| Process write MB | 65.565 | 65.151 | 0.414 | +0.63% | +0.63% |
| Guest write MB | 147.0 | 9.957 | 137.0 | +93.23% | +93.23% |
| CPU s | 142.7 | 31.520 | 111.1 | +77.90% | +77.90% |
| System CPU s | 117.4 | 5.650 | 111.7 | +95.19% | +95.19% |
| Peak RSS MiB | 966.2 | 1,720.5 | -754.3 | -78.06% | -78.06% |
| End anon MiB | 589.6 | 589.5 | 0.086 | +0.01% | +0.01% |
| Major faults | 69,991.0 | 255,829.0 | -185,838.0 | -265.52% | -265.52% |
| Minor faults | 264,584.0 | 95,224.0 | 169,360.0 | +64.01% | +64.01% |
| File refaults, cgroup | 69,152,139.0 | 5,768.0 | 69,146,371.0 | +99.99% | +99.99% |
| End resident % | 56.532 | 9.205 | 47.327 | +83.72% | +83.72% |
| Startup s | 8.031 | 7.244 | 0.787 | +9.80% | +9.80% |
| Stop s | 1.277 | 1.636 | -0.359 | -28.14% | -28.14% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 294.6 | 1.216 | 293.4 | +99.59% | +99.59% |

## stress · 36 blocks · dbcache 64 · cold · 8192 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| stress-36-64-cold-02-prefetch | 8.742 | 2.0239 | 2.0239 | 21.68 | 2092.8 | 337 | — | — | — |
| stress-36-64-cold-02-random | 11.721 | 1.0460 | 1.0460 | 27.65 | 1717.0 | 255,971 | 110733 | 817.4 | 1.280× |
| stress-36-64-cold-02-stock | 65.726 | 216.0087 | 216.0105 | 117.26 | 1068.3 | 55,128 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 65.726 | 8.742 | 56.984 | +86.70% | +86.70% |
| Connect s | 63.184 | 6.381 | 56.802 | +89.90% | +89.90% |
| Process read GB | 216.0 | 2.024 | 214.0 | +99.06% | +99.06% |
| Guest read GB | 216.0 | 2.024 | 214.0 | +99.06% | +99.06% |
| Guest read requests | 808,433.0 | 80,814.0 | 727,619.0 | +90.00% | +90.00% |
| Process write MB | 65.565 | 65.098 | 0.467 | +0.71% | +0.71% |
| Guest write MB | 90.431 | 0.000 | 90.431 | +100.00% | +100.00% |
| CPU s | 117.3 | 21.680 | 95.580 | +81.51% | +81.51% |
| System CPU s | 88.900 | 3.130 | 85.770 | +96.48% | +96.48% |
| Peak RSS MiB | 1,068.3 | 2,092.8 | -1,024.5 | -95.90% | -95.90% |
| End anon MiB | 571.3 | 572.3 | -0.918 | -0.16% | -0.16% |
| Major faults | 55,128.0 | 337.0 | 54,791.0 | +99.39% | +99.39% |
| Minor faults | 254,886.0 | 187,783.0 | 67,103.0 | +26.33% | +26.33% |
| File refaults, cgroup | 49,963,488.0 | 4.000 | 49,963,484.0 | +100.00% | +100.00% |
| End resident % | 65.158 | 17.831 | 47.326 | +72.63% | +72.63% |
| Startup s | 6.780 | 8.955 | -2.176 | -32.09% | -32.09% |
| Stop s | 0.924 | 0.666 | 0.257 | +27.86% | +27.86% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 216.0 | 2.173 | 213.9 | +98.99% | +98.99% |

| Metric | stock | random | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 65.726 | 11.721 | 54.005 | +82.17% | +82.17% |
| Connect s | 63.184 | 9.298 | 53.886 | +85.28% | +85.28% |
| Process read GB | 216.0 | 1.046 | 215.0 | +99.52% | +99.52% |
| Guest read GB | 216.0 | 1.046 | 215.0 | +99.52% | +99.52% |
| Guest read requests | 808,433.0 | 255,365.0 | 553,068.0 | +68.41% | +68.41% |
| Process write MB | 65.565 | 65.114 | 0.451 | +0.69% | +0.69% |
| Guest write MB | 90.431 | 0.000 | 90.431 | +100.00% | +100.00% |
| CPU s | 117.3 | 27.650 | 89.610 | +76.42% | +76.42% |
| System CPU s | 88.900 | 4.640 | 84.260 | +94.78% | +94.78% |
| Peak RSS MiB | 1,068.3 | 1,717.0 | -648.7 | -60.73% | -60.73% |
| End anon MiB | 571.3 | 585.4 | -14.090 | -2.47% | -2.47% |
| Major faults | 55,128.0 | 255,971.0 | -200,843.0 | -364.32% | -364.32% |
| Minor faults | 254,886.0 | 94,035.0 | 160,851.0 | +63.11% | +63.11% |
| File refaults, cgroup | 49,963,488.0 | 0.000 | 49,963,488.0 | +100.00% | +100.00% |
| End resident % | 65.158 | 9.205 | 55.952 | +85.87% | +85.87% |
| Startup s | 6.780 | 8.220 | -1.440 | -21.24% | -21.24% |
| Stop s | 0.924 | 0.868 | 0.056 | +6.05% | +6.05% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 216.0 | 1.047 | 215.0 | +99.52% | +99.52% |

| Metric | random | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 11.721 | 8.742 | 2.979 | +25.41% | +25.41% |
| Connect s | 9.298 | 6.381 | 2.917 | +31.37% | +31.37% |
| Process read GB | 1.046 | 2.024 | -0.978 | -93.49% | -93.49% |
| Guest read GB | 1.046 | 2.024 | -0.978 | -93.49% | -93.49% |
| Guest read requests | 255,365.0 | 80,814.0 | 174,551.0 | +68.35% | +68.35% |
| Process write MB | 65.114 | 65.098 | 0.016 | +0.03% | +0.03% |
| Guest write MB | 0.000 | 0.000 | 0.000 | — | — |
| CPU s | 27.650 | 21.680 | 5.970 | +21.59% | +21.59% |
| System CPU s | 4.640 | 3.130 | 1.510 | +32.54% | +32.54% |
| Peak RSS MiB | 1,717.0 | 2,092.8 | -375.8 | -21.88% | -21.88% |
| End anon MiB | 585.4 | 572.3 | 13.172 | +2.25% | +2.25% |
| Major faults | 255,971.0 | 337.0 | 255,634.0 | +99.87% | +99.87% |
| Minor faults | 94,035.0 | 187,783.0 | -93,748.0 | -99.69% | -99.69% |
| File refaults, cgroup | 0.000 | 4.000 | -4.000 | — | — |
| End resident % | 9.205 | 17.831 | -8.626 | -93.70% | -93.70% |
| Startup s | 8.220 | 8.955 | -0.736 | -8.95% | -8.95% |
| Stop s | 0.868 | 0.666 | 0.201 | +23.22% | +23.22% |
| DB growth MB | 22.432 | 22.432 | 0.000 | +0.00% | +0.00% |
| Compactions completed | 0.000 | 0.000 | 0.000 | — | — |
| Compactions through stop | 1.000 | 1.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 1.047 | 2.173 | -1.126 | -107.58% | -107.58% |

## sustained · 288 blocks · dbcache 64 · cold · 0 MiB ballast

| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sustained-288-64-cold-01-stock | 63.681 | 11.3611 | 11.3611 | 156.21 | 11437.8 | 2,224 | — | — | — |
| sustained-288-64-cold-01-random | 77.754 | 4.4039 | 4.4039 | 198.72 | 5073.5 | 1,076,312 | 993781 | 3,857.6 | 1.142× |
| sustained-288-64-cold-01-prefetch | 64.016 | 5.0629 | 5.0629 | 170.34 | 5768.3 | 351 | — | — | — |

| Metric | stock | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 63.681 | 64.016 | -0.335 | -0.53% | -0.53% |
| Connect s | 47.930 | 47.364 | 0.567 | +1.18% | +1.18% |
| Process read GB | 11.361 | 5.063 | 6.298 | +55.44% | +55.44% |
| Guest read GB | 11.361 | 5.063 | 6.298 | +55.44% | +55.44% |
| Guest read requests | 5,200.0 | 490,996.0 | -485,796.0 | -9342.23% | -9342.23% |
| Process write MB | 845.3 | 845.1 | 0.115 | +0.01% | +0.01% |
| Guest write MB | 697.1 | 717.2 | -20.107 | -2.88% | -2.88% |
| CPU s | 156.2 | 170.3 | -14.130 | -9.05% | -9.05% |
| System CPU s | 5.050 | 16.560 | -11.510 | -227.92% | -227.92% |
| Peak RSS MiB | 11,437.8 | 5,768.3 | 5,669.4 | +49.57% | +49.57% |
| End anon MiB | 739.4 | 744.0 | -4.555 | -0.62% | -0.62% |
| Major faults | 2,224.0 | 351.0 | 1,873.0 | +84.22% | +84.22% |
| Minor faults | 373,395.0 | 733,667.0 | -360,272.0 | -96.49% | -96.49% |
| File refaults, cgroup | 48.000 | 33.000 | 15.000 | +31.25% | +31.25% |
| End resident % | 99.998 | 44.550 | 55.448 | +55.45% | +55.45% |
| Startup s | 8.210 | 7.263 | 0.948 | +11.54% | +11.54% |
| Stop s | 1.223 | 1.075 | 0.147 | +12.04% | +12.04% |
| DB growth MB | 99.953 | 91.501 | 8.452 | +8.46% | +8.46% |
| Compactions completed | 3.000 | 3.000 | 0.000 | +0.00% | +0.00% |
| Compactions through stop | 4.000 | 4.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.374 | 5.067 | 6.307 | +55.45% | +55.45% |

| Metric | stock | random | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 63.681 | 77.754 | -14.073 | -22.10% | -22.10% |
| Connect s | 47.930 | 58.869 | -10.939 | -22.82% | -22.82% |
| Process read GB | 11.361 | 4.404 | 6.957 | +61.24% | +61.24% |
| Guest read GB | 11.361 | 4.404 | 6.957 | +61.24% | +61.24% |
| Guest read requests | 5,200.0 | 1,075,166.0 | -1,069,966.0 | -20576.27% | -20576.27% |
| Process write MB | 845.3 | 845.3 | -0.066 | -0.01% | -0.01% |
| Guest write MB | 697.1 | 697.4 | -0.283 | -0.04% | -0.04% |
| CPU s | 156.2 | 198.7 | -42.510 | -27.21% | -27.21% |
| System CPU s | 5.050 | 22.990 | -17.940 | -355.25% | -355.25% |
| Peak RSS MiB | 11,437.8 | 5,073.5 | 6,364.3 | +55.64% | +55.64% |
| End anon MiB | 739.4 | 739.1 | 0.375 | +0.05% | +0.05% |
| Major faults | 2,224.0 | 1,076,312.0 | -1,074,088.0 | -48295.32% | -48295.32% |
| Minor faults | 373,395.0 | 199,156.0 | 174,239.0 | +46.66% | +46.66% |
| File refaults, cgroup | 48.000 | 45.000 | 3.000 | +6.25% | +6.25% |
| End resident % | 99.998 | 38.727 | 61.271 | +61.27% | +61.27% |
| Startup s | 8.210 | 9.467 | -1.256 | -15.30% | -15.30% |
| Stop s | 1.223 | 1.274 | -0.051 | -4.19% | -4.19% |
| DB growth MB | 99.953 | 97.832 | 2.121 | +2.12% | +2.12% |
| Compactions completed | 3.000 | 3.000 | 0.000 | +0.00% | +0.00% |
| Compactions through stop | 4.000 | 4.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 11.374 | 4.405 | 6.969 | +61.27% | +61.27% |

| Metric | random | prefetch | Saved | Savings | Paired savings |
|---|---:|---:|---:|---:|---:|
| Wall s | 77.754 | 64.016 | 13.738 | +17.67% | +17.67% |
| Connect s | 58.869 | 47.364 | 11.506 | +19.54% | +19.54% |
| Process read GB | 4.404 | 5.063 | -0.659 | -14.96% | -14.96% |
| Guest read GB | 4.404 | 5.063 | -0.659 | -14.96% | -14.96% |
| Guest read requests | 1,075,166.0 | 490,996.0 | 584,170.0 | +54.33% | +54.33% |
| Process write MB | 845.3 | 845.1 | 0.180 | +0.02% | +0.02% |
| Guest write MB | 697.4 | 717.2 | -19.825 | -2.84% | -2.84% |
| CPU s | 198.7 | 170.3 | 28.380 | +14.28% | +14.28% |
| System CPU s | 22.990 | 16.560 | 6.430 | +27.97% | +27.97% |
| Peak RSS MiB | 5,073.5 | 5,768.3 | -694.9 | -13.70% | -13.70% |
| End anon MiB | 739.1 | 744.0 | -4.930 | -0.67% | -0.67% |
| Major faults | 1,076,312.0 | 351.0 | 1,075,961.0 | +99.97% | +99.97% |
| Minor faults | 199,156.0 | 733,667.0 | -534,511.0 | -268.39% | -268.39% |
| File refaults, cgroup | 45.000 | 33.000 | 12.000 | +26.67% | +26.67% |
| End resident % | 38.727 | 44.550 | -5.823 | -15.04% | -15.04% |
| Startup s | 9.467 | 7.263 | 2.204 | +23.28% | +23.28% |
| Stop s | 1.274 | 1.075 | 0.198 | +15.58% | +15.58% |
| DB growth MB | 97.832 | 91.501 | 6.330 | +6.47% | +6.47% |
| Compactions completed | 3.000 | 3.000 | 0.000 | +0.00% | +0.00% |
| Compactions through stop | 4.000 | 4.000 | 0.000 | +0.00% | +0.00% |
| Full-lifetime guest GB read | 4.405 | 5.067 | -0.662 | -15.03% | -15.03% |
