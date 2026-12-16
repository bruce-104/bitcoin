# Would a larger block cache reduce storage requests?

The full-node Keep diagnostic served 16,396 of 721,525 point-block accesses from LevelDB’s LRU. The [native trials](native.md) produced effectively the same number of guest requests as Precise. A separate replay asks how many *additional logical hits* would be possible with a larger cache, and whether they would have avoided a recorded miss in the kernel cache.

## Inputs and assumptions

The [prior mainnet trace](../../pointcost/docs/trace.md) supplies file numbers, byte offsets, block lengths and page-residency masks immediately before each selective hint. The workload and logical byte count agree with this study. The replay omits 512 accesses to a 451-byte file that would use the mapped fallback, leaving 721,013 accesses, 548,713 distinct file and offset pairs and 172,300 repeats. The recorded masks come from an earlier Precise-style run. They are held fixed across counterfactual cache sizes.

The [C++ replay](../src/capacity.cc) uses the actual sharded LevelDB LRU from Keep. Each entry is charged the uncompressed block length without its five-byte trailer. It stores no payload. Stable file IDs begin in first-touch order. Four offsets for those IDs vary the shard assignments. Reopening a real table can give it a new ID. There is no table churn, thread timing, duplicate in-flight suppression, simulated reclaim or competition for actual page-cache memory.

The snapshot received 7.6 MiB of coins database cache after startup rebalance. Core assigns half to the LevelDB block cache. The 3.8 MiB row approximates that allocation. The other sizes are sensitivity tests. The database cache option also controls other memory pools. Changing it does not directly select the LRU sizes in this table.

For each recorded Bitcoin block the replay groups consecutive lookups. It delays all missing entries until the end of each group. Repeated misses may replace an entry. A group of one represents immediate visibility. The full-block column waits for the next block. These are approximate schedules, including one with the default worker count as its group size. They are unrelated to the native code and carry no timing information.

## Logical hits by admission delay

Cells report medians across four shard assignments. The [raw grid](../results/capacity.csv) contains all 240 configurations. The last column divides the eight-at-a-time median by the 721,013 eligible accesses.

| Budget MiB | Immediate | Every 8 | Every 32 | After block | Every 8 hit rate |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.00% |
| 1 | 20,058.5 | 13,806.0 | 9,656.0 | 764.0 | 1.91% |
| 3.8 | 22,488.0 | 16,329.0 | 12,265.0 | 2,510.5 | 2.26% |
| 4 | 22,604.0 | 16,451.5 | 12,391.0 | 2,623.0 | 2.28% |
| 8 | 24,706.0 | 18,658.0 | 14,696.5 | 4,699.0 | 2.59% |
| 16 | 28,192.0 | 22,284.5 | 18,468.0 | 8,611.5 | 3.09% |
| 32 | 34,595.0 | 28,875.5 | 25,224.0 | 15,974.0 | 4.00% |
| 64 | 45,127.0 | 39,633.0 | 36,244.0 | 28,313.0 | 5.50% |
| 96 | 53,563.5 | 48,246.0 | 45,042.0 | 37,025.5 | 6.69% |
| 128 | 60,121.0 | 54,897.0 | 51,768.0 | 44,110.5 | 7.61% |
| 256 | 80,799.5 | 75,862.5 | 72,884.0 | 65,650.0 | 10.52% |
| 512 | 109,064.0 | 104,529.5 | 101,811.5 | 95,072.0 | 14.50% |
| 1,024 | 143,233.0 | 139,034.5 | 136,561.5 | 129,999.5 | 19.28% |
| 2,048 | 172,017.0 | 168,059.0 | 165,729.0 | 159,609.0 | 23.31% |
| 4,096 | 172,300.0 | 168,343.0 | 166,013.0 | 159,874.0 | 23.35% |

## Where the added hits land

Exactly 4,871 repeats touched at least one page recorded as absent. All followed an earlier lookup of that block within the same Bitcoin block and at most 35 trace positions later. Of these, 3,730 were consecutive. The recorded trace spans concurrent readers. A page may already have an outstanding read when a second worker observes it missing. A repeated observation of a missing page cannot identify another dispatched device request.

| Admission | Min–max hits at 3.8 MiB | Hits on prior nonresident pages at any tested positive capacity |
|---|---:|---:|
| Immediate | 22,468–22,509 | 4,871 |
| Every 8 | 16,312–16,366 | 1,485 |
| Every 32 | 12,244–12,308 | 379 |
| After block | 2,499–2,532 | 0 |

At a fixed schedule, increasing capacity from 1 MiB through 4 GiB adds hits exclusively on point ranges that were already fully resident in the earlier trace. A larger application cache could still reduce system calls, copies and decoding. These data give little reason to expect fewer cold device requests from that change alone. The approximate eight-at-a-time prediction is close to the measured Keep hit count. It is a sensitivity check chosen after observing the node. The model does not predict the effects of greater memory pressure.

The offline audit independently reconstructs the fully retained case from the trace at all four delays, checks the no-cache limit and count bounds, and checks the constant overlap with recorded missing pages at every nonzero capacity. Replay with Bash from the workspace root using `bash lab/positional/src/capacity.sh` after building the Keep library.
