# Replication at height 965,036

## Provenance

| Earlier 36-block results provided by the user | Time s | Approximate guest GB |
|---|---:|---:|
| Original master | 322.93 | 498.43 |
| Earlier preload experiment | 35.97 | 1.34 |
| Earlier preload repeat | 37.57 | Unavailable |
| Reported first-run reduction | 286.96 s (88.86%) | 497.09 GB (99.73%) |

These are historical observations only. Their denominators included staging or unrelated I/O, and the single original control does not establish variance. The earlier five 288-block comparisons all used advice. None was used as a baseline here.

The repeated personal Library URL resolved to an HTML page in this environment. The archive was absent from the available files. The prior restart8 README, advice.py, meter.c, mainnet.py, offline audit and original databases were unavailable. The implementation, audit and mainnet fixture in this repository are an independent reconstruction. They reproduce the described policy and inputs at the same Core commit. Differences from the earlier implementation, OS, table layout or instrumentation remain possible.

The fresh snapshot's raw SHA-256 was `89351f7106051c0685880f9c64026e993335308de63ae6980e94ba3fafdc7dda`. Stock Core accepted the 965,000 snapshot with 165,734,792 coins. The starting hash_serialized_3 is `4a8d794337118c0c615b574f817c7306c687584a537184b8d233df42bf477ec2`. Core received 966,144 linked headers including genesis. A first attempt found startup compactions on the original fixture. It stopped before submitting any timed blocks. The benchmarks use a single closed fixture after a stock reopen, compaction drain and shutdown.

The SHA-256 of the 360-file settled manifest is `fd914dcfdb11e04d9339bd72348dcfcb9aea72b91faf235559e09d0917ba8816`. All arms started from private clones with the same 331 original chainstate tables. The 36-block trace contained 171,454 transactions. Every successful replay shut down, reopened under stock Core and produced 165,732,866 UTXOs. The tip is `00000000000000000001d99759e89382c0541bbf97847d72adf1265e7276abf7`. The final hash_serialized_3 is `e2aaaeeabb54ed22db14e77648720c7e73113b8878fec49be83691eaf9563da3`.

## Five quiet cold rounds

Settings were dbcache=64, maxmempool=8, par=3, assumevalid=0. The stop and restart hashes were timed separately. The first two pilots ran while an independent regression test was active and have separate names, preflight and squeeze. Quiet rounds had no concurrent lab tests or downloads. A change to the shell wrapper interrupted the launch of verification after round three had already shut down. The three preserved clones were checked with the same stock verifier before round four. Their measured intervals did not restart.

| Round | First → last | Stock s | Meter s | Random s |
|---:|---|---:|---:|---:|
| 1 | Stock → random | 10.57 | 8.75 | 12.71 |
| 2 | Random → stock | 10.07 | 11.64 | 12.38 |
| 3 | Stock → random | 10.36 | 10.52 | 11.68 |
| 4 | Random → stock | 9.54 | 11.50 | 11.85 |
| 5 | Stock → random | 10.35 | 9.12 | 11.67 |
| Median | | 10.35 | 10.52 | 11.85 |

| Median per run | Stock | Meter only | Meter and MADV_RANDOM |
|---|---:|---:|---:|
| Process storage read GB | 11.3593 | 11.3593 | 1.0460 |
| Guest device read GB | 11.3593 | 11.3594 | 1.0460 |
| Guest read requests | 4,890 | 4,814 | 255,368 |
| CPU s | 20.87 | 20.10 | 27.32 |
| Peak RSS MiB | 5,561.5 | 5,559.8 | 1,717.9 |
| Major faults | 2,206 | 2,205 | 256,087 |
| Minor faults | 165,400 | 165,525 | 94,804 |
| Requested mapped slices MB | — | 794.22 | 817.38 |
| Process reads / requested slices | — | 14.30× | 1.28× |

The difference of medians is 1.50 s slower (+14.48%) with random advice. The median of the five paired time changes is +20.21%. They answer different questions. Process and guest reads fell about 10.31 GB (90.79%) while process CPU increased 6.45 s (30.91%). Instrumentation alone changed the wall median by +1.70% with considerable noise and essentially identical read bytes. The random build lost to both controls in all five rounds. These five observations share a machine and fixture.

Each timed instrumented run in the five rounds had 110,733 successful snapshot DB Gets, 3,769,762 key bytes and 3,384,412 value bytes. There were zero timed snapshot WriteBatches, zero instrumented LevelDB append bytes and zero pread bytes. Flat block and undo files contribute to process writes. The number of requested mmap bytes varies with metadata and repeated opens. Only the instrumented rows measure these counters directly.

Each random run logged 358–362 targeted mmap calls through shutdown, covering the same 330 distinct original tables. The unused table was `chainstate_snapshot/001718.ldb` (207 bytes). All targeted calls returned success. Other mapped files, including new tables, received no advice. The live mapping list independently showed 330 matching random flags and no unexpected random flag. Individual paths and every repeated mapping are retained per trial. End-of-interval file identities remained intact. Prelaunch cold trials can have residual pages below 0.01%. Startup warmed about 0.11% of original pages for stock and 0.009% for random advice. Including startup through shutdown leaves the order of magnitude of the read reduction intact.

No measured 36-block loop in the five rounds completed a compaction. Each through-stop record included one completed compaction, five logged batch completions and 22,431,744 bytes of net snapshot DB growth. Device writes can lag the clock. A fresh-process full hash independently checks the stopped state.

## Pressure as a separate variable

The first quiet stress triplet used 8 GiB of competing anonymous memory in the controller, which ran outside the node. The guest had no swap. The additional usage remained resident for the complete measured run. The same setting was used for two quiet comparisons with native prefetch, once with stock last and once with stock first.

| Comparison | Build | Elapsed s | Process GB | Guest GB | CPU s | Peak RSS MiB |
|---|---|---:|---:|---:|---:|---:|
| First | Stock | 62.48 | 214.489 | 214.490 | 120.92 | 1,076 |
| First | Meter only | 60.93 | 215.755 | 215.757 | 118.00 | 1,072 |
| First | Random | 14.36 | 1.046 | 1.046 | 36.21 | 1,719 |
| Second | Stock | 65.73 | 216.009 | 216.010 | 117.26 | 1,068 |
| Second | Random | 11.72 | 1.046 | 1.046 | 27.65 | 1,717 |
| Second | Native point prefetch | 8.74 | 2.024 | 2.024 | 21.68 | 2,093 |
| Reversed | Stock | 74.06 | 212.049 | 212.052 | 119.06 | 1,017 |
| Reversed | Random | 12.91 | 1.046 | 1.046 | 32.49 | 1,718 |
| Reversed | Native point prefetch | 9.43 | 2.024 | 2.024 | 24.16 | 2,097 |

The first meter saw 795.23 MB of mapped requests, a 271.31× process read ratio. Random advice saw 813.35 MB at 1.29×. In the second triplet native prefetch reduced process reads by 213.98 GB (99.06%) and elapsed time by 56.98 s (86.70%) against its control. Peak RSS increased by about 1,025 MiB, mainly file-backed memory. Endpoint anonymous memory went from 571.3 to 572.3 MiB. The RSS target fails under this condition. Stock ran last in the first two quiet triplets and ran first in the final pressure comparison. The earlier noisy pilot also ran random before stock. It remains excluded from the quiet results.

Comparing just the two opposite-order native triplets, median time was 69.893 s for stock, 12.317 s for random and 9.085 s for point prefetch. Comparing the native and stock medians gives a 60.81 s reduction (87.00%). Median process storage reads were 214.029, 1.046 and 2.024 GB respectively, for a native saving of 212.005 GB (99.05%). CPU fell from 118.16 to 22.92 s. Peak RSS rose from 1,043 to 2,095 MiB. Endpoint anonymous RSS increased from 572.1 to 573.8 MiB. Median cgroup file refaults went from 49,480,292 to 5.5. Two pairs support the sign of the effect under this pressure condition. More replicates are needed for a precise estimate.

The evidence supports substantial amplification and a pressure-dependent time effect. It does not reproduce 322.93 s as an ordinary 36-block baseline or imply an 89% IBD gain. See measurement.md for counter definitions, mechanisms.md for controls and results/comparisons.md for every absolute, relative and paired comparison.
