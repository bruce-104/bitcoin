# Storage and deferred work

The rep rows give medians over the five alternating quiet rounds. Other groups show individual checked measurements. The two initial pilots are in runs.csv only for this analysis. Through-stop counters begin after cache conditioning and include launch, sample collection, replay, diagnostics and clean shutdown. They exclude the restart hash. Device writeback can finish later. Blank measurements are unavailable. All display units below use decimal multiples.

## Application and table operations

Probes counted requests at specific LevelDB call sites. Key and value bytes cover successful and attempted snapshot DB lookups as defined in the measurement notes. Table and append bytes span LevelDB stores. Slice requests can include repeated metadata reads. The ratio divides process-attributed storage bytes by requested table bytes.

| Group | Build | Gets | Keys MB | Values MB | Batches | Batch MB | Mapped MB | pread MB | Append MB | Read ratio |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| limited | meter | 110,733 | 3.770 | 3.384 | 0 | 0.000 | 795.23 | 0.00 | 0.00 | 271.31× |
| limited | random | 110,733 | 3.770 | 3.384 | 0 | 0.000 | 813.35 | 0.00 | 0.00 | 1.29× |
| native | random | 110,733 | 3.770 | 3.384 | 0 | 0.000 | 818.39 | 0.00 | 0.00 | 1.28× |
| rep | meter | 110,733 | 3.770 | 3.384 | 0 | 0.000 | 794.22 | 0.00 | 0.00 | 14.30× |
| rep | random | 110,733 | 3.770 | 3.384 | 0 | 0.000 | 817.38 | 0.00 | 0.00 | 1.28× |
| reversepressure | random | 110,733 | 3.770 | 3.384 | 0 | 0.000 | 814.38 | 0.00 | 0.00 | 1.28× |
| stress | random | 110,733 | 3.770 | 3.384 | 0 | 0.000 | 817.39 | 0.00 | 0.00 | 1.28× |
| sustained | random | 993,781 | 33.819 | 30.255 | 4 | 79.858 | 3857.64 | 0.00 | 306.81 | 1.14× |

## Bytes attributed to the node and guest

| Group | Build | Process read GB | Guest read GB | Process write MB | Guest write MB | Guest read GB through stop | Guest write MB through stop | DB growth MB | Compactions in replay / through stop |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| grid1024cold | prefetch | 5.0240 | 5.0240 | 538.137 | 462.815 | 5.028 | 618.28 | 91.30 | 0 / 1 |
| grid1024cold | stock | 11.3612 | 11.3626 | 538.227 | 463.786 | 11.377 | 619.24 | 91.30 | 0 / 1 |
| grid1024warm | prefetch | 0.0001 | 0.0008 | 538.239 | 463.012 | 0.008 | 618.50 | 91.30 | 0 / 1 |
| grid1024warm | stock | 0.0001 | 0.0001 | 538.235 | 464.806 | 0.000 | 620.31 | 91.30 | 0 / 1 |
| grid2048cold | prefetch | 5.0240 | 5.0240 | 538.194 | 464.237 | 5.028 | 619.69 | 91.30 | 0 / 1 |
| grid2048cold | stock | 11.3613 | 11.3613 | 538.116 | 462.787 | 11.374 | 618.27 | 91.30 | 0 / 1 |
| grid2048warm | prefetch | 0.0000 | 0.0000 | 538.182 | 463.159 | 0.000 | 618.63 | 91.30 | 0 / 1 |
| grid2048warm | stock | 0.0000 | 0.0000 | 538.145 | 463.249 | 0.000 | 618.76 | 91.30 | 0 / 1 |
| grid256cold | prefetch | 5.0240 | 5.0240 | 538.214 | 463.835 | 5.028 | 619.30 | 91.30 | 0 / 1 |
| grid256cold | stock | 11.6485 | 11.6486 | 538.186 | 462.799 | 11.661 | 618.76 | 91.30 | 0 / 1 |
| grid256warm | prefetch | 0.0000 | 0.0002 | 538.173 | 463.831 | 0.008 | 619.31 | 91.30 | 0 / 1 |
| grid256warm | stock | 0.0000 | 0.0000 | 538.173 | 463.102 | 0.000 | 618.65 | 91.30 | 0 / 1 |
| grid512cold | prefetch | 5.0240 | 5.0240 | 538.235 | 464.060 | 5.032 | 619.57 | 91.30 | 0 / 1 |
| grid512cold | stock | 11.4671 | 11.4671 | 538.218 | 463.733 | 11.480 | 619.20 | 91.30 | 0 / 1 |
| grid512warm | prefetch | 0.0000 | 0.0010 | 538.194 | 463.155 | 0.008 | 619.62 | 91.30 | 0 / 1 |
| grid512warm | stock | 0.0001 | 0.0001 | 538.132 | 463.086 | 0.000 | 618.59 | 91.30 | 0 / 1 |
| grid64cold | prefetch | 5.0629 | 5.0629 | 845.300 | 697.537 | 5.067 | 814.80 | 91.24 | 3 / 4 |
| grid64cold | stock | 11.3613 | 11.3613 | 845.070 | 696.087 | 11.374 | 813.36 | 95.26 | 3 / 4 |
| grid64warm | prefetch | 0.0000 | 0.0000 | 845.234 | 697.139 | 0.000 | 814.43 | 93.65 | 3 / 4 |
| grid64warm | stock | 0.0009 | 0.0009 | 845.148 | 696.431 | 0.001 | 813.74 | 91.20 | 3 / 4 |
| griddefaultcold | prefetch | 5.0268 | 5.0268 | 538.214 | 463.167 | 5.031 | 618.64 | 91.30 | 0 / 1 |
| griddefaultcold | stock | 11.3612 | 11.3613 | 538.186 | 464.089 | 11.374 | 619.54 | 91.30 | 0 / 1 |
| griddefaultwarm | prefetch | 0.0000 | 0.0001 | 538.190 | 462.848 | 0.000 | 618.33 | 91.30 | 0 / 1 |
| griddefaultwarm | stock | 0.0000 | 0.0000 | 538.231 | 464.224 | 0.000 | 619.70 | 91.30 | 0 / 1 |
| limited | meter | 215.7549 | 215.7566 | 65.819 | 79.020 | 215.773 | 107.84 | 22.43 | 0 / 1 |
| limited | random | 1.0460 | 1.0460 | 65.135 | 0.000 | 1.192 | 76.81 | 22.43 | 0 / 1 |
| limited | stock | 214.4893 | 214.4903 | 65.651 | 78.782 | 214.635 | 107.59 | 22.43 | 0 / 1 |
| native | prefetch | 2.0239 | 2.0239 | 65.085 | 0.000 | 2.028 | 93.58 | 22.43 | 0 / 1 |
| native | random | 1.0460 | 1.0460 | 65.126 | 0.070 | 1.047 | 93.67 | 22.43 | 0 / 1 |
| native | stock | 11.3593 | 11.3593 | 65.098 | 0.020 | 11.372 | 95.06 | 22.43 | 0 / 1 |
| refine | metadata | 1.0460 | 1.0460 | 65.098 | 0.000 | 1.056 | 98.34 | 22.43 | 0 / 1 |
| refine | prefetch | 2.0239 | 2.0239 | 65.085 | 0.000 | 2.028 | 93.63 | 22.43 | 0 / 1 |
| refine | stock | 11.3593 | 11.3593 | 65.090 | 0.000 | 11.372 | 93.60 | 22.43 | 0 / 1 |
| rep | meter | 11.3593 | 11.3594 | 65.118 | 0.000 | 11.372 | 93.62 | 22.43 | 0 / 1 |
| rep | random | 1.0460 | 1.0460 | 65.118 | 0.041 | 1.047 | 94.30 | 22.43 | 0 / 1 |
| rep | stock | 11.3593 | 11.3593 | 65.085 | 0.016 | 11.372 | 93.62 | 22.43 | 0 / 1 |
| reversepressure | prefetch | 2.0239 | 2.0239 | 65.094 | 0.000 | 2.028 | 93.59 | 22.43 | 0 / 1 |
| reversepressure | random | 1.0460 | 1.0460 | 65.122 | 0.000 | 1.175 | 93.61 | 22.43 | 0 / 1 |
| reversepressure | stock | 212.0491 | 212.0522 | 65.585 | 67.953 | 212.069 | 96.77 | 22.43 | 0 / 1 |
| stress | prefetch | 2.0239 | 2.0239 | 65.098 | 0.000 | 2.173 | 76.84 | 22.43 | 0 / 1 |
| stress | random | 1.0460 | 1.0460 | 65.114 | 0.000 | 1.047 | 93.60 | 22.43 | 0 / 1 |
| stress | stock | 216.0087 | 216.0105 | 65.565 | 90.431 | 216.027 | 119.26 | 22.43 | 0 / 1 |
| sustained | prefetch | 5.0629 | 5.0629 | 845.136 | 717.181 | 5.067 | 834.47 | 91.50 | 3 / 4 |
| sustained | random | 4.4039 | 4.4039 | 845.316 | 697.356 | 4.405 | 814.64 | 97.83 | 3 / 4 |
| sustained | stock | 11.3611 | 11.3611 | 845.251 | 697.074 | 11.374 | 814.40 | 99.95 | 3 / 4 |
