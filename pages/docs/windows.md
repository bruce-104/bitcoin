# How the opening read changes the request count

This is a page model of a **previous** [721,525-event diagnostic trace](../../pointcost/docs/trace.md). It does not measure a second device. Its purpose is to predict whether the additional suffix will trade an acceptable number of extra bytes for fewer requests and whether an ordinary smaller read-ahead window might change that trade.

## What the files actually contain

The [metadata reader](../src/metadata.py) decodes the LevelDB footer, validates the table magic, locates the metaindex and index, parses the single filter record and checks the contiguous offsets including trailers. Across the 331 original chainstate tables it found **331,160,157 bytes** from filter start through EOF. The median suffix is 1,006,441 bytes and the maximum is 1,016,230 bytes. [The file ledger](../results/metadata.csv) records sizes and offsets only. The pre-existing 451-byte launch table is represented by one extra page in the model.

A demand fault at EOF can already make a wide range resident on this guest. One additional, deliberately wider opening hint can replace that first range before the file fills with scattered point reads. This avoids the early increase in missing intervals seen with [delayed widening](../../fifo/docs/transition.md). It spends memory and I/O even if there are no subsequent useful reads. The coded 6 MiB cap is a research setting inside the previous 6.5 MiB experiment. It is not an inferred optimal size.

## Fixed-trace predictions

The [simulator](../src/windows.cc) treats a page as present once fetched. It counts all metadata pages as resident after opening, along with the backwards half of the illustrative fault window for ordinary opens. It charges all tables at the outset. These simplifying assumptions matter especially for the first block. The batch case replaces the opening fault with the actual byte-aligned suffix rule, assuming all tables are opened by the batch path. Later point reads fetch only the missing pages of each block and its trailer. A separate centred-window model fetches additional pages on each cold data fault. The number of *contiguous runs of missing pages per point request* is counted. Opening request counts are excluded. Holes left after each horizon describe a possible future full pass. Neither device request splitting and merging, kernel adaptation, concurrent faults, other reads, evictions nor timing are modeled.

| Assumed read-ahead | Blocks | Precise GB | Batch GB | Extra bytes | Precise point spans | Batch point spans | Fewer spans |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 MiB | 36 | 2.028 | 2.672 | 31.74% | 80,039 | 74,494 | 6.93% |
| 8 MiB | 288 | 5.028 | 5.465 | 8.69% | 488,656 | 454,938 | 6.90% |
| 128 KiB | 36 | 1.047 | 2.672 | 155.18% | 88,696 | 74,494 | 16.01% |
| 128 KiB | 288 | 4.361 | 5.465 | 25.33% | 540,106 | 454,938 | 15.77% |

The [75 rows](../results/windows.csv) use five window sizes and five stopping points. All use the original default-cache offset sequence. The 36-block projection does not model pressure. The 144-block projection uses the **first** half of the original validation sequence. The new live-scan experiment uses the **second** half after restart. They should not be treated as matched samples.

A smaller window shifts the relative price of speculation upward. A fixed large opening hint carries substantially more risk on a narrow-window system, even if the same threshold looked reasonable on this VM. The original 8 MiB observations cannot be extrapolated to physical seek-limited media.
