# What larger groups can save

## Scheduling work

The [input model](../src/claims.py) decodes all 288 source blocks, checks the raw SHA-256 digests, block hashes and transaction Merkle roots, and classifies inputs in original transaction order. It excludes coinbase inputs and removes spends of outputs created earlier in the same block as Core does. The remaining inputs form worker claims. The [per-block ledger](../results/claims.csv) reconciles with Core's logged input totals.

| Counts over 288 blocks | Group 32 | Gather 64 |
|---|---:|---:|
| Inputs after same-block filtering | 1,690,195 | 1,690,195 |
| Of which from before the checkpoint | 721,013 | 721,013 |
| Nonempty worker claims | 52,959 | 26,553 |
| Claims with no pre-checkpoint inputs | 9,573 | 3,476 |
| Claims with over 32 pre-checkpoint inputs | 0 | 9,376 |
| Estimated batches of up to 32 misses | 43,386 | 32,453 |

This gives 49.86% fewer nonempty claims and an estimated 25.20% fewer batches. The latter assumes all pre-checkpoint inputs miss in memory and all other inputs hit. Each claim contributes the ceiling of its pre-checkpoint input count divided by 32. Actual database calls also depend on cache residency, eviction, and which layer handles a request. The model cannot count kernel calls, CPU time, lock contention or physical reads. In particular, moving two batches into one worker claim can delay the consumer.

## Is it worth merging storage ranges?

The [window simulation](../src/windows.cc) replays the earlier [diagnostic trace](../../pointcost/docs/trace.md) of 721,525 mapped point hints. This is a separate process from the native trials. It includes 512 hints to one small transient file. Groups are consecutive hints from a concurrent trace within block boundaries. They need not match the real work assignment of any specific worker.

The simulation starts each table with up to 1,025 suffix pages resident. It keeps pages indefinitely, sorts missing pages by file and offset within each window, merges adjacent holes and optionally reads entirely missing gaps between demands. It never bridges a resident page. It charges for every additional page, including those later used. A gap of 1,024 pages allows up to 4 MiB between neighbouring demands. Each merged span counts once even when a real device would split it.

| Hints visible | Allowed gap in pages | Model GB | Missing runs | Reduction vs immediate |
|---|---:|---:|---:|---:|
| 1 | 0 | 5.028 | 488,656 | — |
| 32 | 0 | 5.028 | 488,460 | 0.04% |
| 64 | 0 | 5.028 | 488,415 | 0.05% |
| Whole block | 0 | 5.028 | 487,291 | 0.28% |
| 32 | 1,024 | 5.112 | 481,963 | 1.37% |
| 64 | 1,024 | 5.188 | 476,095 | 2.57% |
| 256 | 1,024 | 5.535 | 449,023 | 8.11% |

At a 32-hint horizon, exact merging removed just 196 missing runs across the replay. Sorting those small groups is unlikely to justify its complexity. In the [80 simulated combinations](../results/windows.csv), the strongest reduction under the illustrative 5.68 GB budget was 8.11% and cost another 507 MB. That budget approximates half the previous guest's unmodified process reads. These numbers assume perfect residency knowledge and cost-free sorting. Large allowed gaps can shift many requests to the start of the workload or increase cache pressure. No such widening is in the candidate. The native comparison measures the CPU effect of gathering more inputs using the same point ranges.

The [checks](../src/model_check.py) reconcile the immediate case with the prior model and the whole-block case with the original locality sweep at shared gap sizes. All no-gap windows give identical model bytes. The [grid summary](../results/windows.log) records the best simulated choice at each width within the stated budget.
