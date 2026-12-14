# Read-only mainnet checks

## Full UTXO scans

Each measured RPC hashed all 165,734,792 starting coins with gettxoutsetinfo hash_serialized_3. The scan timings exclude launch, cache conditioning and stop. The [procedure](method.md) uses a fresh, separately conditioned clone per trial. All six returned the same expected starting commitment. Full-hash scans executed by the post-validation verifiers are excluded.

| Order | Build | Time s | Change vs master | CPU s | Read GB | Guest requests |
|---|---|---:|---:|---:|---:|---:|
| Forward | Master | 81.293 | — | 79.04 | 11.361 | 4,069 |
| Forward | Precise | 81.995 | +0.86% | 78.92 | 11.370 | 3,930 |
| Forward | Delayed | 81.925 | +0.78% | 78.72 | 11.370 | 3,941 |
| Reverse | Delayed | 80.166 | −0.03% | 77.55 | 11.370 | 4,026 |
| Reverse | Precise | 81.817 | +2.03% | 79.74 | 11.370 | 3,989 |
| Reverse | Master | 80.190 | — | 77.53 | 11.365 | 3,946 |

The median time was 80.742 s for master, 81.906 s for precise and 81.046 s for delayed. Delayed added 0.304 s (+0.38%) and precise added 1.164 s (+1.44%) versus master. The delayed values stayed inside the 2% target in these comparisons. The sample cannot establish a general upper bound. No change to sequential reads was introduced.

The timer started with 3,073 original table pages resident for master and 1,027 for both point builds. That difference is 8,380,416 bytes, exactly the difference in process reads in the forward round. The reverse master run read 3,952,640 bytes beyond the initial nonresident estimate. The earlier [single-executable scan controls](../../followup/docs/scans.md) saw one point hint across a full scan. They also showed that run variability and executable layout could matter at this scale. This series used separate native executables.

## Genuine prevout lookups

Each trial asks for 16,384 genuine outpoints from the 965,000 snapshot using 128 batches of gettxout RPCs with the mempool excluded. Queries and answers matched the reference digests. Times include RPC and object handling. These are elapsed times for the whole workload.

| Condition | Build | Time s, first / second | Median s | Median CPU s | Read GB | Guest requests |
|---|---|---:|---:|---:|---:|---:|
| Cold | Master | 7.559 / 8.294 | 7.927 | 2.735 | 11.270 | 4,386 |
| Cold | Precise | 4.898 / 4.105 | 4.501 | 2.225 | 1.486 | 14,442 |
| Cold | Delayed | 4.650 / 4.070 | 4.360 | 2.110 | 1.486 | 14,423 |
| Cold | First 3 MiB | 4.790 / 5.350 | 5.070 | 2.520 | 2.343 | 13,085 |
| Warm | Master | 0.964 / 0.952 | 0.958 | 0.790 | 0 | 0 |
| Warm | Precise | 1.408 / 0.660 | 1.034 | 0.910 | 0 | 0 |
| Warm | Delayed | 0.632 / 0.987 | 0.809 | 0.725 | 0 | 0 |

Read counts are medians over two runs, rounded to whole requests. The two cold orders were master, precise, delayed, first-use and the reverse. Warm runs were delayed, precise, master and the reverse. The second set was added after observing the variability in the first. The delayed and precise runs all read exactly 1,486,123,008 bytes when cold. Immediate widening spent 856,522,752 bytes more. Delayed saved 3.57 seconds versus master (45.0%) and 0.142 s versus precise (3.15%) in cold medians. Only the large difference against master looks persuasive at this sample size. The warm ordering reversed with no guest reads. A warm speedup is unproven.
