# What remained under memory pressure?

These are 36-block replays under 8 GiB of additional anonymous pressure with a 64 MiB database cache. The block range 965,001–965,036 contains 171,454 genuine transactions. Network activity was disabled and checks were left enabled. The default cache and length differ from the 288-block replay. Conclusions here are from within the pressure protocol.

| Order | Build | Wall s | CPU s | Kernel s | Read GB | Guest read requests | Peak RSS MiB |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Master | 58.17 | 111.13 | 85.11 | 214.917 | 844,993 | 1,075 |
| 1 | First 3 MiB | 11.05 | 28.54 | 3.77 | 2.865 | 73,745 | 2,419 |
| 1 | Precise | 8.29 | 21.09 | 2.63 | 2.024 | 80,877 | 2,097 |
| 1 | Delayed | 8.83 | 22.84 | 3.08 | 2.030 | 81,137 | 2,095 |
| 2 | Delayed | 9.23 | 23.96 | 3.11 | 2.030 | 80,901 | 2,101 |
| 2 | Precise | 8.78 | 22.61 | 3.21 | 2.024 | 80,963 | 2,093 |
| 2 | Master | 61.46 | 126.37 | 95.43 | 218.199 | 795,776 | 1,067 |

| Median | Master | Precise | Delayed | Delayed vs master | Delayed vs precise |
|---|---:|---:|---:|---:|---:|
| Wall s | 59.815 | 8.538 | 9.029 | −50.786 (−84.91%) | +0.491 (+5.75%) |
| Total CPU s | 118.75 | 21.85 | 23.40 | −95.35 (−80.29%) | +1.55 (+7.09%) |
| Process reads GB | 216.558 | 2.024 | 2.030 | −214.528 (−99.06%) | +0.006 (+0.29%) |
| Guest read requests | 820,384.5 | 80,920 | 81,019 | −739,365.5 (−90.12%) | +99 (+0.12%) |
| Peak RSS MiB | 1,071 | 2,095 | 2,098 | +1,027 (+95.94%) | +3 (+0.13%) |
| Endpoint anonymous MiB | 575.35 | 573.43 | 574.30 | −1.05 (−0.18%) | +0.88 (+0.15%) |

Guest file-page refaults were 49,696,391 and 50,498,420 for master. Counts were 0 and 3 for precise, 3 and 4 for delayed. This measure covers the whole cgroup. Device and process read bytes moved together. The combination of high read volume, refaults and kernel time fits repeated eviction and rereading under pressure. For the mapped builds far more file-backed data remained mapped at the endpoint. Lower page-cache churn and higher peak process RSS can occur together. The separate pressure allocation is outside the node's RSS. Endpoint anonymous measurements cannot establish peak private allocation.

The 512th-call trigger avoided about 835 MB of the 841 MB excess from immediate widening in the first round. The delayed candidate did not lower requests or CPU relative to precise in the pressure medians. With only two comparisons and a small absolute time difference, we cannot reliably assign the elapsed penalty to the wider request itself. One first-use trial is insufficient to estimate its timing variance.

All seven runs grew their snapshot database by 22,431,744 bytes and recorded the same five batch completions and one completed compaction through stop. None logged a batch completion or compaction during the timed interval. Every submitted tip and the complete restarted coin commitment matched. See [the ledger](../results/runs.csv) and [paired differences](../results/matched.csv).
