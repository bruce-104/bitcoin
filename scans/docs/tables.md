# Which scans benefit from hints?

**Small initial ranges help short walks on this virtual device. The benefits disappear once the iterator has to consume all the missing pages.** These are controlled LevelDB tests. The table files and the partial-residency pattern are real. The order of visits, stopping points and seek targets are synthetic.

[300 table runs](../results/fragment/runs.csv) · [Table medians, ranges and MAD](../results/fragment/summary.csv) · [100 seek runs](../results/seeks/runs.csv) · [Seek medians, ranges and MAD](../results/seeks/summary.csv) · [Procedure](method.md)

Each cell below is the median of five independent processes. The 24 selected tables have 202,526 pages. The saved mask kept 55,958 pages resident and left 13,374 gaps containing 600,342,528 bytes. Logical bytes count requested LevelDB blocks, including trailers. Read MB count process-attributed guest reads. The guest-request column includes a 50 ms drain sample. All comparisons at the same stopping point returned the same total key and value bytes and the same order-sensitive CRC. The full walks consumed 12,082,936 physical table entries each, without a chainstate merge.

## Stopping early

Read MB for an equal number of entries per table, starting at the beginning of each file, illustrate the crossover.

| Entries per file | Logical MB | Precise | Rolling | Lead | Grow |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.099 | 131.248 | 131.248 | 1.253 | 1.253 |
| 128 | 0.285 | 165.863 | 165.863 | 1.253 | 1.253 |
| 512 | 0.877 | 165.863 | 165.863 | 11.706 | 11.706 |
| 4,096 | 6.571 | 165.863 | 165.863 | 11.706 | 11.706 |
| 8,192 | 13.206 | 165.863 | 165.863 | 21.975 | 32.596 |
| 32,768 | 52.550 | 165.863 | 165.863 | 53.166 | 73.941 |
| 65,536 | 104.965 | 165.863 | 165.863 | 94.654 | 156.721 |
| Entire table | 805.364 | 600.343 | 600.343 | 600.343 | 600.343 |

For one entry per table, the median of the per-process median first-position times fell from 1,943 µs with Precise to 141 µs with Lead. Total wall time fell from 43.41 ms to 3.13 ms. Guest requests fell from 2,931 to 47. A natural first fault can bring in much of an 8 MiB guest window before Rolling detects forward access. The first 64 KiB of Lead or Grow can avoid that fault. Even 1.253 MB exceeds the 0.099 MB actually requested at this stop.

Grow reduces hint calls for sustained walks by extending the distance between refills. At 65,536 entries per file it issued 120 hints versus Lead’s 240. It read **62.07 MB more** and caused **1,312 more guest requests**. A caller stopping mid-window can pay for pages it never uses.

## Full walks through the same gaps

| Variant | Wall ms | CPU ms | Hint calls | Major faults | Guest requests |
|---|---:|---:|---:|---:|---:|
| Precise | 994.07 | 884.09 | 0 | 44 | 13,452 |
| Lead | 1,139.95 | 931.99 | 1,584 | 0 | 14,405 |
| Grow | 1,167.04 | 1,008.39 | 288 | 0 | 13,573 |

Growing the window cut the number of explicit hints by 81.8% versus Lead. Completed guest requests fell by 832, or 5.8%, with no reduction in bytes. Both eliminated the recorded major faults. Neither improved median time or CPU over Precise. The 13,374 initially missing spans explain why it is hard to combine far more requests without a different way of reading across resident pages.

The cold-data control retained only the final 256 pages per file. Whole walks read 804.381 MB across all five builds, with 592 median settled requests for Precise, 1,683 for Lead and 704 for Grow. The entirely warm control read zero storage bytes. Lead and Grow still made 1,584 and 288 hint calls respectively. The [raw observations](../results/fragment/runs.csv) separate completed requests at the stop from those counted after the short drain.

## Positioning with a target

These additional controls ask whether a single-block hint would be safer for sparse seeks. The reader visits eight nonmonotone index separators per file. **First** hints one exact block per seek. **Each** hints every exact block read inside the positioning call. Neither makes further hints when the caller advances. They are file-wrapper probes on the Precise library. Lead uses its ordinary 64 KiB initial range.

| Entries per seek | Policy | Logical block reads | Hints | Process MB | Guest requests | Wall ms |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Master | 306 | 0 | 586.752 | 13,126 | 228.30 |
| 1 | Precise | 306 | 0 | 586.752 | 13,126 | 208.53 |
| 1 | First | 306 | 192 | 390.119 | 8,902 | 166.32 |
| 1 | Each | 306 | 306 | 1.524 | 237 | 31.51 |
| 1 | Lead | 306 | 192 | 9.593 | 332 | 27.42 |
| 128 | Precise | 723 | 0 | 590.082 | 13,217 | 232.62 |
| 128 | First | 723 | 192 | 551.223 | 12,497 | 217.76 |
| 128 | Each | 723 | 306 | 541.958 | 12,333 | 226.69 |
| 128 | Lead | 723 | 192 | 9.593 | 332 | 32.07 |

The separator may direct the first probe into a block whose last key is below the target. The 192 requested positions needed 306 reads to resolve. Hinting every positioning block cuts the single-entry byte count dramatically, but continuing by even a few blocks can still trigger ordinary read-ahead. At 512 entries per seek, Each read 576.00 MB versus 82.53 MB for Lead. On cold data for a single entry, Each saved bytes relative to Lead at the cost of **306 versus 192** median requests.

These tests do not justify changing point Gets. A LevelDB iterator seek and an indexed Get have different paths. Before considering a specialised policy, count real short iterator walks by caller and how often they cross a block after seeking. The much smaller one-entry results alone would be a poor reason to enable iterator hints globally.
