# What changed CPU use?

## Grouping is not the same as overlap

Each screening build uses the same precise data hints and the new grouped coin path. The serial control shares one database view but reads each candidate block immediately. Ordered 12 separates the two stages. Ordered 48 makes a larger claim and still processes the resulting database work in groups of at most 16. The order shown is the execution order. These are single observations.

| Build | Wall s | CPU s | Kernel s | Prevout CPU s | Voluntary worker switches | Guest requests |
|---|---:|---:|---:|---:|---:|---:|
| Ordered 12 | 64.075 | 163.44 | 12.76 | 31.68 | 105,979 | 490,058 |
| Grouped serial | 65.264 | 164.24 | 15.60 | 34.44 | 489,053 | 490,479 |
| Ordered 48 | 67.246 | 168.05 | 13.56 | 35.13 | 59,090 | 489,857 |

Each read 5.024 GB. Against the serial control, the twelve-input option saved 2.84 kernel seconds, but only 0.80 total CPU seconds. The 48-input version reduced the switch count further and still finished slowest. A smaller switch count alone is insufficient for selecting an implementation. One factor could be a worker delaying publication of a large group until its last item has completed. These counters cannot establish that cause. Further tests retained the 12-input group.

The first three baseline runs were master at 54.841 s and 136.46 CPU s, Precise at 63.966 s and 159.79 CPU s, then Nested + delay at 57.415 s and 147.80 CPU s. Their times were recorded before this screen. They are useful controls for variation across time. They are not its matched counterparts.

## Changing the scheduler while retaining delayed hints

Each table shows a different matched group. In `joint` and `back` the earlier [nested scheduler](../../pipeline/README.md) and the new [ordered one](design.md) both widen one eligible hint per busy mapping using the same rule.

| Two-run medians | Master | Nested + delay | Ordered + delay |
|---|---:|---:|---:|
| Wall s | 61.651 | 64.021 | 60.845 |
| CPU s | 143.83 | 162.47 | 155.35 |
| Kernel CPU s | 4.51 | 13.05 | 12.255 |
| Prevout CPU s | 23.60 | 31.435 | 29.25 |
| Voluntary worker switches | 8,596 | 94,428.5 | 105,565 |
| Read GB | 11.3612 | 5.5829 | 5.5831 |
| Guest requests | 5,232.5 | 466,948 | 466,686.5 |

The new path was faster in both orders compared with the earlier experimental implementation. It saved 3.176 s (4.96%) and 7.12 CPU s (4.38%) at the medians, while issuing 261.5 fewer guest requests (0.056%) and reading about 186 kB more. The worker group saved 2.185 CPU seconds. The change to total CPU was larger. Variation in the script and submitting threads matters. The new path also changes input claiming, publication and database locking, so this cannot isolate the effect of completion order alone.

Compared with master the same candidate used 8.01% more CPU. Its elapsed difference was −3.84 s in the first order and +2.23 s in the second. The wider build read 50.86% fewer bytes than master. It does not address the large request-count difference with master.

## Scheduling without widening

In `depth` and `depthrev`, Ordered 12 and Precise both read 5.024 GB. Scheduled lookups saved 14.83 CPU seconds (8.92%), including 3.975 kernel seconds (25.16%). The prevout pools used 27.14 CPU seconds versus 35.14. Worker voluntary switches fell from 494,300.5 to 110,502.5 (77.64%). That improvement was present in both orders. The whole process also spends CPU on work outside the prevout pools. The 19.5 additional guest requests at the medians are just 0.004% of the precise count.

| Observed order | Master s | Precise s | Ordered 12 s | Ordered + delay s |
|---|---:|---:|---:|---:|
| Left to right | 63.483 | 66.146 | 60.515 | 64.338 |
| Right to left | 58.752 | 63.587 | 58.391 | 61.316 |

Ordered 12 narrowly beat master on elapsed time in both orders. Its CPU increased by 0.86% and 5.68%, respectively. The median increase of 3.17% against master does not establish a limit below 5%. Widening reduced median request count 4.67% versus Ordered 12 but increased CPU 5.76% and read volume 11.08%. Both cold orders had the same direction on all three measures.

## How sensitive is this to run selection?

Pooling all 20 cold, default-cache, eight-worker observations without external pressure gives the following broader comparison. It includes unmatched time periods. These rows are a sensitivity check, not a randomized experiment.

| Build | Runs | Wall median s | CPU median s | Kernel median s | Guest requests |
|---|---:|---:|---:|---:|---:|
| Master | 5 | 59.809 | 140.60 | 4.48 | 5,239 |
| Precise | 3 | 63.966 | 163.62 | 15.18 | 489,574 |
| Nested + delay | 3 | 63.823 | 162.45 | 12.99 | 466,605 |
| Grouped serial | 1 | 65.264 | 164.24 | 15.60 | 490,479 |
| Ordered 12 | 3 | 60.515 | 154.33 | 12.16 | 489,613 |
| Ordered 48 | 1 | 67.246 | 168.05 | 13.56 | 489,857 |
| Ordered + delay | 4 | 61.675 | 156.91 | 12.26 | 466,686.5 |

Ordered 12 still beats Precise on CPU by 5.68%. Its difference from master rises to +9.77% CPU and +1.18% elapsed. The exact percentage therefore depends on comparison windows. These results support a CPU reduction relative to immediate point prefetch and leave the 5% target against master unresolved.

## Warm state

The separate fully warmed replay ran in this order. Every build read at most 106,496 process-attributed bytes. With storage traffic that small, guest-wide read counts can be dominated by background activity.

| Build | Wall s | CPU s | Kernel s | Peak RSS MiB |
|---|---:|---:|---:|---:|
| Master | 58.124 | 138.04 | 4.86 | 11,445 |
| Ordered + delay | 55.943 | 132.93 | 5.13 | 11,456 |
| Ordered 12 | 58.213 | 139.48 | 5.67 | 11,459 |
| Precise | 57.490 | 139.05 | 5.47 | 11,460 |

Ordered 12 differed from master by +0.089 s and +1.44 CPU s. None of the warm timings was replicated. No warm-cache gain is established.
