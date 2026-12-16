# Bitcoin Core grouped point reads through file descriptors

**Keep Group 32 as the grouped-reader reference. Do not switch to descriptor hints by default.** Across three rotated 288-block orders, Group FD saved 0.195 seconds elapsed and 1.880 CPU seconds at the medians relative to Group 32. Both improvements reversed when Group FD ran first. It retained 334 more file descriptors. It left storage request counts effectively unchanged.

[Compare the measurements offline](report.html) · [Every run and comparison](docs/tables.md) · [Design and methods](docs/method.md) · [Reproduce](docs/reproduce.md) · [Source history](patches/vector.bundle)

## Implementation

The [previous study](../stride/README.md) found little benefit from larger lookup groups. This extension tests an [earlier scalar idea](../pointcost/README.md) in the parallel Group 32 reader. On Linux the new reader asks for the selected LevelDB block through `posix_fadvise` when a descriptor is available. It keeps the mapping for the actual read. When the descriptor limit is reached or advice fails it uses the original mapped hint. Retaining a descriptor gives the kernel a file and byte range directly. This experiment cannot measure kernel lock contention directly.

| Build | Production diff vs master | Test diff vs master |
|---|---:|---:|
| [Unmodified master](https://github.com/bitcoin/bitcoin/commit/8e69dc824e5c0a3e4ef88056c21e753454676cb2) | 0 | 0 |
| [Group 32](patches/vgroup-master.patch) | +364 / −64 | +159 / −3 |
| [Group FD](patches/vfile-master.patch) | +401 / −70 | +159 / −3 |

The [incremental change](patches/vfile-group.patch) adds 37 lines and removes six. Only the POSIX file implementation differs from Group 32. This keeps the group size, read ranges, validation rules, serialization, writes, recovery and command-line defaults fixed. All binaries use the previous pinned parent for comparison. The [patch check](results/apply.log) also passed on the newer upstream tip observed in this session. No changes were published or combined with the other optimisation projects. The original personal Library archive remained unavailable. These tests use the independently populated and verified mainnet fixture.

## Full-node validation

Each build validated the same 1,216,665 transactions in 288 mainnet blocks from height 965,000 with the default database cache, `-prevoutfetchthreads=4 -par=4 -assumevalid=0`. Each occupied the first, middle and last position once. Median elapsed covers local block submission. Connect is Core's internal block connection timer. Total CPU covers all node threads including kernel work. Read GB are decimal process-attributed storage reads. Requests are whole-guest virtual device reads. **Physical storage traffic is unknown.**

| Build | Elapsed s | Connect s | CPU s | Kernel s | Read GB | Requests | Peak RSS MiB | Open descriptors at end |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Master | 54.797 | 40.153 | 149.160 | 4.220 | 11.361 | 5,073 | 11,461 | 20 |
| Group 32 | 56.908 | 41.180 | 169.710 | 9.950 | 5.024 | 489,736 | 5,676 | 20 |
| Group FD | 56.713 | 41.242 | 167.830 | 9.690 | 5.024 | 489,632 | 5,670 | 354 |

Against master, Group FD reduced process reads by 6.337 GB (55.78%). Elapsed time increased 1.917 seconds (3.50%) and CPU increased 18.670 seconds (12.52%). CPU rose in every order. The 5% CPU target was missed. The median difference of 104 requests between the grouped builds was 0.02%, with changes from 173 fewer to 151 more. The same point policy drives both.

### How consistent was the timing change?

Differences below are Group FD minus Group 32. Negative means lower cost. The last line subtracts the medians of the three observations for each build. That calculation differs from taking the median of paired differences.

| Order | Elapsed s | Total CPU s | Kernel s | Lookup CPU s | Script CPU s | HTTP CPU s |
|---|---:|---:|---:|---:|---:|---:|
| Master, Group 32, Group FD | −1.659 | −7.240 | −0.500 | −3.410 | −3.050 | −0.760 |
| Group 32, Group FD, Master | −3.330 | −8.700 | −0.830 | −2.910 | −3.080 | −2.620 |
| Group FD, Master, Group 32 | +2.214 | +9.150 | +0.390 | +2.050 | +4.770 | +2.250 |
| Difference of medians | −0.195 | −1.880 | −0.260 | −2.290 | −0.120 | +0.080 |

The 0.34% elapsed reduction and 1.11% total CPU reduction are small relative to the variation. Median Connect time rose 0.062 seconds (0.15%). The kernel component of the lookup workers fell just 0.060 seconds (1.00%) at the medians. Variation in script and HTTP worker time contributed substantially to total CPU. CPU columns overlap and must not be added. The [paired ledger](results/paired.csv) gives all individual changes.

## Following validation with a full scan

The first order timed a complete serialized UTXO hash on each active node. Master took 77.727 seconds, Group 32 took 84.562 seconds and Group FD took 86.962 seconds. Group FD took 2.400 seconds longer than Group 32 and 9.235 seconds longer than master. The latter difference is 11.88%, above the 2% research target. One observation per build cannot establish a stable regression. The operation includes flushing and hashing.

The scan read another 6.346 GB with either grouped build, consuming essentially all the validation read savings. Validation plus scan took 131.835 seconds on master, 142.934 on Group 32 and 143.675 on Group FD. Independent restart verification remained outside all reported performance intervals.

## Memory pressure

The short comparison used 171,454 transactions in 36 blocks, eight lookup workers, `-par=3`, a 64 MiB database cache and an external 8 GiB allocation on a 16 GiB VM. Rows are medians of two reversed orders.

| Build | Elapsed s | Connect s | CPU s | Kernel s | Read GB | Requests | Peak RSS MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master | 58.619 | 56.204 | 111.895 | 81.830 | 197.187 | 776,722 | 1,115 |
| Group 32 | 9.187 | 6.781 | 23.215 | 2.120 | 2.024 | 81,791 | 2,095 |
| Group FD | 9.450 | 6.855 | 23.260 | 2.330 | 2.024 | 81,378.5 | 2,094 |

Group 32 saved 49.432 seconds elapsed (84.33%), 88.680 CPU seconds (79.25%), 195.163 GB (98.97%) and 89.47% of guest requests against master. Peak process RSS rose 87.86%. Group FD retained nearly all the same benefits, but its differences against Group 32 changed sign. It took 1.625 seconds longer in one order and saved 1.099 seconds in the other. CPU changed by +3.86 and −3.77 seconds. Group FD occupied the middle position in both orders.

## Correctness and test history

* The 15 independently restarted nodes matched the reference height, best block, UTXO count, total and serialized UTXO hash. Nine ended at [965,288](../results/result-288.json) and six at [965,036](../results/result-36.json). The three live full scans also matched. The [block ledger](results/blocks.csv) reconciles 2,808 sequential tip updates.
* The [initial reader](results/initial/vfd-group.patch) retained descriptors even on single-page files and [failed a close-on-exec test](results/initial/vfd-leveldb.log) because four mappings consumed the four file slots during setup. The final reader skips those files. Reading their footer already touches the only page. The original five [LevelDB suites](results/tests/vfile-leveldb.log) passed unchanged. The initial implementation was excluded from performance runs.
* Group FD passed [856 Core unit cases](results/tests/vfile-unit.log), [ten functional cases](results/tests/vfile-functional.log) and [eight further functional cases](results/tests/vfile-extra.log). Running the functional suites concurrently at first caused [four RPC bind failures](results/tests/overlap.log) across the [first runner](results/tests/vfile-functional-overlap.log) and [second runner](results/tests/vfile-extra-overlap.log). Both suites passed when run sequentially.
* The [descriptor test](results/tests/lifetime.log) checked the one-page exclusion, close-on-exec flag, descriptor exhaustion, failed hint fallback, release and reuse through 100 cycles. The [grouped probe](results/tests/probe.log) passed three times, including forced advice failures, read and checksum failures, snapshots, concurrent groups, compaction and reopening. Only test programs wrapped advice. This round did not repeat the earlier sanitizer or crash campaigns or test non-Linux platforms.

## Isolated file-reader experiment

The [trace driver](src/trace.cc) used each build's LevelDB file implementation and 721,013 recorded mainnet table offsets. It read sampled bytes in groups of up to 32 after the same suffix preparation procedure. The test excludes validation, block decoding, file opening and suffix preparation. Each cold demand pass was followed by two resident passes with and without advice. All 48 phase checksums matched. All resident passes recorded zero process read bytes.

| Workers | Condition | Pairs | Group 32 elapsed s | Group FD elapsed s | Group 32 CPU s | Group FD CPU s | Group 32 kernel s | Group FD kernel s |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Cold | 2 | 15.327 | 17.404 | 7.905 | 8.420 | 3.775 | 3.765 |
| 4 | Cold | 6 | 6.551 | 6.043 | 8.055 | 6.800 | 4.005 | 3.400 |
| 4 | Resident | 6 | 0.170 | 0.133 | 0.630 | 0.490 | 0.475 | 0.300 |
| 4 | Resident, hints disabled | 6 | 0.034 | 0.040 | 0.115 | 0.130 | 0.005 | 0.000 |

The first two four-worker comparisons suggested a 28% CPU reduction. Four additional pairs moderated that estimate. Over all six cold pairs Group FD saved 0.509 seconds elapsed (7.77%), 1.255 CPU seconds (15.58%) and 0.605 kernel seconds (15.11%) at the medians. Elapsed and total CPU fell in all six pairs. Kernel time fell in five. The single-worker medians went the other way, with elapsed up 13.55% and CPU up 6.51%. The four-worker result shows an advantage in this isolated workload. The full node also spends time on other work, and the benefit was much smaller and inconsistent there.

The cold phases read 3.645 GB at the medians and issued about 488,682 guest requests. A check requiring identical read counts in bytes flagged one exception. In [round three](results/trace/3-4-vgroup.json), Group 32 began with 51 of 2,776,806 pages still resident (0.00184%, inside the 0.01% limit). After the suffix load, 47 extra pages were resident and the process read 18 fewer pages than usual. The audit checks page alignment and bounds the shortfall by the measured preexisting pages. Excluding the entire pair reduced the four-worker CPU advantage to 7.83%, kernel advantage to 9.63% and elapsed advantage to 6.56%. Both analyses retain the same direction. All 360 fixture files matched their [starting hashes](results/fixture-before.log) at [completion](results/fixture-final.log).

[Individual file-reader measurements](results/trace.csv) · [File-reader medians](results/trace-medians.csv) · [Paired changes](results/trace-paired.csv)

## Decision

Group FD’s new resource cost is clear. All nine long validations ended with 20 open descriptors for either control and 354 for Group FD, including 330 on the starting snapshot. The limiter protects a shared budget and may leave fewer slots for other readers. The full-node evidence does not justify paying this cost or proposing the larger patch upstream. Keep [Group 32](patches/vgroup-master.patch) for local research and [Precise](patches/vpoint-master.patch) as the small upstream reference. Unmodified Core used less CPU on every normal-cache comparison. Both grouped builds retained the pressure benefit.

The next useful experiment is a bounded descriptor budget with a genuine constrained-descriptor workload, including time spent opening files after the budget runs out. Recheck on physical storage with a conventional read-ahead setting and more paired orders before changing defaults. These runs on one virtual machine cannot establish physical I/O savings, a complete IBD speedup or a scan regression bound.

[Native ledger](results/runs.csv) · [Medians and variability](results/medians.csv) · [Paired changes](results/paired.csv) · [Differences of medians](results/comparisons.csv) · [Block intervals](results/periods.csv) · [Completion log](results/completion.log)
