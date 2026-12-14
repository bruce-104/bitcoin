# A compaction test failed and also failed on stock

The first guard build passed the Core unit and functional suites. Its initial five-suite LevelDB run failed one assertion. The [complete CTest log](../results/tests/hidden/first-ctest.log) and [database log](../results/tests/hidden/first-db.log) are retained. The suite was running during out-of-timer post-replay verification. A subsequent green run cannot erase the initial failure.

## What LevelDB was checking

In [DBTest.HiddenValuesAreRemoved](https://github.com/bitcoin/bitcoin/blob/9cbb313207efe4cb5a72134e82daa72c2477633a/src/leveldb/db/db_test.cc#L1329-L1357) the test fills levels, writes a large value, takes a snapshot, then overwrites the key with “tiny”. The snapshot still needs the older value. After the snapshot is released, the test forces a compaction of level 0 and expects only “tiny” in an internal enumeration of **all versions**. The failed comparison saw both versions. It did not show an obsolete value being returned to a normal reader, or a Bitcoin UTXO disagreement.

In each saved failure the LevelDB log records a background merge of six L0 files plus one L1 file. The resulting level counts are 0, 1, 1, 0, 0, 0, 0. A manual level-0 compaction follows and has no input. In [DoCompactionWork](https://github.com/bitcoin/bitcoin/blob/9cbb313207efe4cb5a72134e82daa72c2477633a/src/leveldb/db/db_impl.cc#L897-L965) the oldest snapshot is captured when compaction begins. An automatic merge that starts while the snapshot is live must retain its older version. If the output has already moved to L1, a later L0 request will not revisit it. This sequence is consistent with a timing-dependent assertion. The logs do not timestamp the snapshot release itself, so the precise interleaving is inferred.

## Reproduction

No test source or implementation was modified for this control. The focused runner sets the upstream test-name filter and uses a clean temporary directory for each process. It rotates the four executables and saves the binary hash, result, elapsed time and output hash of each invocation. Failure output and LevelDB logs are preserved in full. The guard probe uses the same test executable that first failed. The stock build uses the untouched LevelDB subtree from the pinned master. The external work during the repetitions included only the offline replay verifiers.

| Test cohort | Stock | Point | Guard | Resident |
|---|---:|---:|---:|---:|
| Rotating group, failures / attempts | 0 / 80 | 0 / 80 | 0 / 80 | 1 / 80 |
| Extra stock-only diagnostic | 1 / 256 | — | — | — |

The matched failure occurred in [round 42](../results/tests/hidden/matched-042-resident.db.log). A further stock-only series reproduced it in [round 175](../results/tests/hidden/baseline-175-latest.db.log). The line numbers differ by nine because the upstream point patch adds earlier test lines. The failed assertion and the observed compaction order are the same. See [rotating trials](../results/tests/hidden/matched.csv), [stock-only trials](../results/tests/hidden/baseline.csv) and the [build log](../results/tests/hidden/build.log).

The failure demonstrably exists without the optimisation. There are too few failures to bound any change in probability. The stock-only follow-up was selected after seeing the first results. It is diagnostic and must be kept separate from the matched comparison. No production compaction code or test expectations were changed. A deterministic future test could synchronize with background compaction, or inspect the level that actually holds the versions once the snapshot is released.

The commands below are for a new investigation with the first guard suite built in ldb-base and the guard branch checked out. Choose unused cohort tags to retain every observation.

```bash
source lab/followup/src/env.sh
bash "$lab2/src/build-probes.sh"
python3 "$lab2/src/hidden.py" 80 rotatedagain
python3 "$lab2/src/hidden.py" 256 stockagain latest
```
