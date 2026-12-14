# Why full-scan times differ

**The repeated slowdown on the original binaries was real in this lab. A per-coin hint is ruled out.** The full hash benchmark remains sensitive to the build and run. There is insufficient evidence to promise a regression below 2%.

## Full UTXO commitment

These are individual calls to gettxoutsetinfo with hash_serialized_3, each on an independently staged copy of the same 165,734,792-coin mainnet database. Each timed scan includes the RPC's ordinary flush. The original first two rows come from the [earlier cohort](../../results/readonly.csv). The rest come from [this continuation](../results/measurements.md). The deltas compare elapsed seconds against the reference in that row. No restart-verification times are used.

| Group | Comparison | Reference s | Variant s | Δ s | Δ % |
|---|---|---:|---:|---:|---:|
| Original single | Stock → point patch | 83.324 | 86.162 | +2.838 | +3.41 |
| Original reverse | Stock → point patch | 85.849 | 88.639 | +2.789 | +3.25 |
| Original repeat | Stock → point patch | 76.746 | 79.724 | +2.978 | +3.88 |
| Newer fresh | Latest → point | 84.722 | 86.732 | +2.010 | +2.37 |
| Newer fresh | Latest → guard | 84.722 | 84.660 | −0.062 | −0.07 |
| Newer reverse | Latest → point | 82.015 | 82.210 | +0.195 | +0.24 |
| Newer reverse | Latest → resident | 82.015 | 81.730 | −0.285 | −0.35 |
| Same executable, skip first | Suppressed → issued | 76.549 | 75.519 | −1.030 | −1.35 |
| Same executable, hint first | Suppressed → issued | 81.948 | 83.093 | +1.145 | +1.40 |
| Common iterator order | Relinked latest → point | 82.894 | 81.662 | −1.232 | −1.49 |
| Common iterator order | Relinked latest → guard | 82.894 | 84.732 | +1.839 | +2.22 |

The median original paired increase is 3.41% across three comparisons. The newer native median is 1.31% across two comparisons. The same-executable median is +0.026% across two orders. These small samples cannot establish equivalence. Each native guard has only one production scan here. Reusing one stock observation for two variants in a group does not give two independent stock observations.

## What the controls distinguish

1. **Where the hint is called.** All four same-executable scans reached the wrapper once during the timed interval, with a requested range of 297 bytes. Each logged 11 additional requests before the timer. The enabled arm issued the calls with zero errors. The suppressed arm issued none. The scan loop enters the ordinary iterator path and never applies MADV_RANDOM. This result excludes a WILLNEED syscall for every iterated block or coin. The wrapper observes the entire timed RPC and does not identify the exact caller of its single point request.
2. **How much data is read.** In the fresh comparison, launch had left 3,075 original table pages resident for stock and 1,027 for point. The 2,048-page gap at 4,096 bytes per page equals the 8,388,608-byte gap in timer reads. The difference between attributed read bytes and the bytes in initially nonresident pages was −4,096 for both builds. The ledger gives each value, including a larger residual in one statistics-only control. This comparison is an accounting check. It does not show that every byte came from a specific table.
3. **Where the instructions are linked.** Five iterator object files had identical SHA-256 hashes across latest, point and guard. Before relinking, TwoLevelIterator::Next moved by 64 bytes and Block::Iter::Next by 256 bytes between latest and point. After relinking, the selected seven functions have matching image offsets and sizes. The point gap reversed sign. The guard gap crossed 2% in the other direction. Link layout, run order and host variability remain plausible contributors. This does not isolate a particular instruction, processor event or compiler issue. No linker ordering change is proposed for Bitcoin Core.
4. **What happens without the UTXO hash.** With the index disabled, gettxoutsetinfo none still decoded and grouped the full UTXO set. The report below compares the same statistics computation in all four native builds. One round per variant is insufficient to infer that the hash function itself causes the slowdown.

| Statistics without hash | Wall s | CPU s | Wall Δ % |
|---|---:|---:|---:|
| Latest | 69.750 | 67.59 | — |
| Point | 69.973 | 67.16 | +0.32 |
| Guard | 69.035 | 66.74 | −1.02 |
| Resident | 70.261 | 68.13 | +0.73 |

Every full commitment agreed with `4a8d794337118c0c615b574f817c7306c687584a537184b8d233df42bf477ec2`. All four statistics-only calls agreed on the best block, amount, 165,734,792 outputs, 114,686,949 transactions and 12,980,812,534 bogosize. They did not calculate a hash.

A useful independent replication would randomize pairs on a quiet physical host, retain the same-executable control and repeat across compiler builds. Treat the 2% criterion as an equivalence question. An interval that still admits a larger regression cannot establish success even if the sample median is small.
