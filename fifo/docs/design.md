# An ordered batch of prevout reads

## Why this test

The [previous twelve-input experiment](../../pipeline/docs/design.md) waited for nested lookups in reverse order. It reduced voluntary switches and kernel CPU on the test VM but crossed the Bitcoin and LevelDB boundary recursively. The question here is whether we can gain the same overlap while keeping the number of stack frames independent of the number of inputs and finishing the pending reads in submission order.

The reference is [Bitcoin Core master 9cbb3132](https://github.com/bitcoin/bitcoin/commit/9cbb313207efe4cb5a72134e82daa72c2477633a) with the exact subtree from [LevelDB PR 70](https://github.com/bitcoin-core/leveldb-subtree/pull/70) at `f1fa37152556c29802428942ad4c3ab240009844`. It provides precise Linux mmap hints for point reads that survive an index and optional filter test. A mapping's ordinary read-ahead policy remains in effect for iterators and compaction. An advisory call may succeed even when the pages are already resident. Its completion is no guarantee that the data is ready.

## One group from block to data

1. [Core's overlay](../patches/fifo12.patch) retains the original input list, including its exclusion of same-block spends, and the existing worker pool. On Linux a worker claims up to twelve consecutive inputs in one atomic operation. The final partial group uses the remaining length. Singletons use the scalar path. The width is one on other platforms.
2. `PeekCoins` walks the cache layers in order. A cache hit ends the search, including a spent marker. A miss copies a pointer pair to the front of the scratch span. The pointer to the final output follows the query. Default coin views can answer each item via their scalar method. No lookup inserts a record into the base cache.
3. The database view serializes ordinary `CoinEntry` keys. `ReadBatch` asks the bundled LevelDB for individual statuses and values. Missing, database failure and decode failure stay distinct. Values use the ordinary obfuscation key and Coin decoder. The error catcher routes failures to the existing abort handlers.
4. `DBImpl::GetMany` fixes the sequence number and references the current memtables and Version under the ordinary database mutex. It releases the mutex for lookups. It stages at most sixteen entries at once. Memtable hits and deletions resolve immediately. For a possible data hit, the first pass retains a positioned index iterator. Its cleanup releases the corresponding table cache handle. The mapped-file hint is the same one used by a scalar point read.
5. The second pass resumes pending reads in input order using the saved index. The ordinary block reader still decides how to read, check and decode the block. A failed hint never supplies a value or changes a result. If a filter false positive leaves the key unresolved, the same immutable table order is walked past the already-visited files and the remaining search proceeds normally. Earlier file indexes and filters are not queried again. The mutex is reacquired for seek statistics and reference release.
6. The worker publishes ready flags in input order **after the group has returned**, using the existing release/acquire protocol. Groups on different workers may finish out of order. It does not publish each coin as soon as its read completes. A slow item can delay an entire group. Stopping still waits for workers. This bounds the amount of outstanding work per worker, without a time bound on a blocking read.

The default public LevelDB method iterates scalar Gets. A caller needing a consistent view across arbitrary implementations should supply an explicit snapshot. Only the bundled override takes one implicit snapshot for the whole call. The experiment adds virtual methods and requires rebuilding dependents. No on-disk format is changed.

## Controls

| Build | Input claim | Maximum staged per LevelDB group | Hint |
|---|---:|---:|---|
| Precise | 1 | Immediate | Exact |
| Nested + delay | Up to 12 nested | 12 active lookups | Delayed |
| Grouped serial | 12 | Immediate | Exact |
| Ordered 12 | 12 | 12 in Core | Exact |
| Ordered 48 | 48 | 16 in Core | Exact |
| Ordered 12 + delay | 12 | 12 in Core | Delayed |
| Delay + cleanup | 12 | 12 in Core | Delayed |

The cleanup changes when an existing coin output is reset. Its LevelDB archive is identical to the delayed build. Grouped serial retains the cache batching, request arrays, snapshot and publication pattern. It passes a null pending pointer so that a hint is followed by its own read. Ordered 48 changes claim size and can fill all sixteen LevelDB slots, confounding these two effects. Eight workers can claim up to 96 inputs in Ordered 12 and 384 in Ordered 48. Actual reads are affected by cache hits, filters and multi-table lookups. These are upper bounds on application work. They do not describe device queue depth.

The [delayed rule](../patches/fifo12defer.patch) is identical to the [earlier policy](../../pointcost/patches/defer.patch). At the 512th eligible point hint on a mapped file a relaxed atomic counter allows one caller to request up to one eighth of the file, capped at 3 MiB and clipped to EOF. A longer underlying read remains covered. Earlier and later hints stay precise. No extra syscall is required for the wider range. Table reopening resets the count. The counter is neither an eviction sensor nor a memory-pressure signal. Other mapped LevelDB point workloads can also trigger it.

## Maintenance costs

The prototype introduces no callback into Core, no recursion and no thread-local scheduling state. It does introduce request buffers, more in-flight references, a second phase in a critical database path, compaction of a scratch query array, and a separate Core path for deserialization and errors. Direct scalar Gets share the split table code. Default width one outside Linux reduces the runtime scope but does not remove the shared source changes. A rebuild and testing on other platforms remain necessary. This is a research vehicle, with no new configuration flag, system setting, validation shortcut, data migration, write policy or production interposer.
