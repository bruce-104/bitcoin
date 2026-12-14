# Linux controls

The harness ran 180 checksum-checked trials on this VM. Every profile matched its own byte count and CRC across nine methods in each of five rounds. See results/mechanism.jsonl for individual observations, results/mechanism.csv for medians and ranges and src/mechanism.py for the offset generator. These are synthetic file operations. Their times include Python and CRC overhead.

| Cold method | Sparse read KiB | Sparse ms | Entire 32 MiB scan ms |
|---|---:|---:|---:|
| mmap default | 32,768 | 14.33 | 45.05 |
| mmap MADV_RANDOM | 256 | 8.23 | 834.98 |
| mmap MADV_SEQUENTIAL | 30,520 | 11.92 | 23.60 |
| mmap POSIX_FADV_RANDOM on fd | 32,768 | 13.56 | 21.91 |
| mmap POSIX_FADV_SEQUENTIAL on fd | 32,768 | 10.92 | 26.56 |
| mmap WILLNEED per sparse range | 256 | 3.70 | 21.98 |
| pread default | 256 | 3.78 | 21.41 |
| pread POSIX_FADV_RANDOM | 256 | 3.58 | 824.02 |
| pread POSIX_FADV_SEQUENTIAL | 256 | 3.77 | 27.24 |

Sparse cold trials requested 32 unaligned 4,101-byte slices totalling 131,232 logical bytes. Process storage counters for default mapped reads covered the entire file. Both mapped random advice and per-range prefetch reduced that to about two 4 KiB pages per slice. POSIX_FADV_RANDOM applied to the file descriptor did little for mapped faults. Default pread already avoided broad read-ahead on this sparse trace. Switching storage paths in Core would also change copying, descriptor handling and block cache behaviour. This control alone does not justify that change.

The two extremes are informative. MADV_RANDOM incurred 8,192 major faults in the mapped cold scan and took about 18.5 times the default median. With pread, the corresponding file advice also turned a scan into thousands of separate reads. The exact-range control deliberately issues **no** hints on scans. Its 21.98 ms and the default's 45.05 ms are two timings of the same scan code. This variability precludes fine scan comparisons. In the warm sparse test, where the process read zero storage bytes, 16,384 lookups took 29.48 ms by default and 36.93 ms with range hints. An extra system call can be costly when all pages are resident.

## Why the mainnet effect can reverse

Under normal memory conditions 11.37 GB of tables fit comfortably within this guest's 16 GiB cgroup. The large window makes the first few lookups expensive, then subsequent requests often hit RAM. A hint can reduce the initial bytes while increasing the number of waits. Under memory pressure the ordinary approach repeatedly reclaims and brings back pages. In a separate quiet run with 8 GiB of competing anonymous memory, process reads exceeded the size of the original table set by a factor of 18.9. The file refault counter rose by about 49.6 million. Both observations fell sharply with random advice.

The paired intervention is evidence for cache churn on this configuration. It does not identify the storage hardware or establish the reason for the earlier lab's exact times. Only guest table residency was controlled. A host-side cache, compression, scheduling or other VM effects can alter latency. Read and request counts need to be considered together. This is one reason to leave shared mappings in their normal state and use the lookup path to signal a bounded range.
