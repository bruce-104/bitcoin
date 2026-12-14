# Memory pressure and warm tables

## Pressure

Two opposite orders used a 64 MiB database cache and 8 GiB of ballast in a separate process. The first comparison ran master, precise and the twelve-input window with delayed widening. The other reversed that order. An exploratory group between them evaluated both table-opening alternatives and Window 12 without widening. These are 36-block mainnet replays, with the same 171,454 genuine transactions and same starting state.

| In execution order | Wall s | CPU s | Kernel s | Process GB | Guest reads | Peak RSS MiB | Final anonymous MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 62.289 | 124.46 | 94.65 | 214.909 | 848,387 | 1,077 | 572 |
| Precise | 9.572 | 24.93 | 3.33 | 2.024 | 81,454 | 2,100 | 576 |
| Window 12 + delay | 7.993 | 19.83 | 2.38 | 2.030 | 81,510 | 2,094 | 573 |
| Small tail | 9.356 | 24.40 | 3.49 | 1.140 | 88,372 | 1,759 | 573 |
| Window 12 | 9.397 | 24.37 | 2.89 | 2.024 | 81,342 | 2,096 | 587 |
| Large tail | 9.385 | 23.88 | 3.43 | 2.826 | 74,717 | 2,400 | 589 |
| Window 12 + delay | 8.962 | 22.17 | 2.57 | 2.030 | 80,940 | 2,091 | 571 |
| Precise | 8.240 | 21.48 | 2.96 | 2.024 | 80,855 | 2,092 | 587 |
| Master | 61.712 | 126.18 | 96.09 | 218.893 | 829,039 | 1,068 | 572 |

Compared with master at the medians, Window 12 + delay saved 53.52 elapsed seconds (86.33%), 104.32 CPU seconds (83.24%), 214.87 GB of process reads (99.06%) and 757,488 guest requests (90.32%). Cgroup file refaults fell from about 50 million to single digits per replay. All nine pressure runs finished with no recorded cgroup OOM kill. This is strong evidence of reduced guest page-cache churn on this machine. It does not establish a universal threshold for memory pressure.

Compared with precise at the medians, the combined build read 5.87 MB more (+0.29%) and had 70.5 more guest requests (+0.087%). It used 2.205 fewer CPU seconds (9.50%) and 0.428 fewer wall seconds (4.81%). The first order saved 1.579 wall seconds and the second lost 0.722. The large advantage over master is already present without the window. There is no demonstrated additional pressure benefit attributable to the window.

Peak RSS rose from 1,072 MiB on master to 2,092 MiB for the combined build (+95.1%). Final anonymous memory was 572 MiB for each, rounded. Mapped file pages contribute substantially to RSS and may be reclaimed. A high-water mark and an endpoint sample measure different quantities. Counting only anonymous memory would hide this regression. The target of under 5% extra peak memory remains unmet here.

The small table-opening hint consumed 884 MB fewer process reads than the single plain-window check, while issuing 7,030 more requests. The large hint moved both metrics the other way. The three elapsed times differed by under 0.05 seconds. This is a single screen per alternative.

## Fully warmed table cache in the guest

One group preloaded the table files after cloning and before node launch. At the timer, between zero and nine of the 2,776,806 sampled table pages were absent. Startup, input staging and warming were outside the interval. Each run validated the full 288 blocks at the default cache size.

| Build | Elapsed s | CPU s | Kernel s | Process read bytes | Guest reads | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|
| Master | 57.987 | 141.34 | 5.09 | 487,424 | 32 | 11,437 |
| Window 12 + delay | 57.963 | 141.13 | 5.62 | 151,552 | 37 | 11,446 |
| Precise | 60.120 | 150.01 | 6.03 | 159,744 | 31 | 11,467 |

Master and the combined build differed by only 24 milliseconds and 0.21 CPU seconds. Small read counts make percentage comparisons of I/O misleading here. There is no meaningful speedup over warm master in these observations. The CPU difference between precise and the combined policy in one order needs independent repetition.
