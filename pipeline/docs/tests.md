# Correctness checks and remaining uncertainty

## Mainnet, offline

The [fixture manifest](../../results/steady-fixture.json) covers 360 files and 11,774,103,093 bytes. The lab checks it before and after the cohort and verifies all submitted block-file digests. Each run starts from the same closed database. The primary node can be stopped cleanly, a separate unmodified Bitcoin Core 65800c81 reader reopens its private database, and a full hash is calculated and compared with the earlier stored reference. The offline checker also inspects the compressed debug logs for the sequence of accepted block hashes and chainstate work.

| State | Checks | Coins | hash_serialized_3 |
|---|---:|---:|---|
| 965,000 | 8 scans | 165,734,792 | `4a8d794337118c0c615b574f817c7306c687584a537184b8d233df42bf477ec2` |
| 965,036 | 9 restarts | 165,732,866 | `e2aaaeeabb54ed22db14e77648720c7e73113b8878fec49be83691eaf9563da3` |
| 965,288 | 28 restarts | 165,542,149 | `38db8b9eb1d22dd64d4aa512ac3d27239967696bf70d44ef3d86304305587907` |

The ten additional query passes check the request and answer digests against the prior stock reference. Nothing depends on a wallet or a live peer. The hash comparisons test the measured chainstate contents. They cannot prove correctness for other inputs, all corruption scenarios or every thread interleaving.

Each block replay logged zero completed batch flushes and zero started or completed compactions within the timed interval. Through shutdown each showed five batch completions and one completed compaction. The chainstate grew by 22,431,744 bytes in each short replay and by 91,298,502 bytes in each longer replay. Equal counts and final size reduce the risk of attributing deferred work to the optimisation. They do not test performance during sustained concurrent compaction.

## New regression evidence

Both Window 12 and Window 12 + delay passed the following unmodified upstream suites. The full-suite checks are for those two builds only.

| Coverage per build | Window 12 | Window 12 + delay |
|---|---|---|
| Core, 850 unit cases | [Passed](../results/tests/pipeline12-unit.log) | [Passed](../results/tests/pipeline12defer-unit.log) |
| Block validation, snapshot, corruption, RPC, reindex and chainstate, 10 functional variants | [Passed](../results/tests/pipeline12-functional.log) | [Passed](../results/tests/pipeline12defer-functional.log) |
| Reorganisation, IBD behavior, assumevalid and reindex, 8 functional variants | [Passed](../results/tests/pipeline12-extra.log) | [Passed](../results/tests/pipeline12defer-extra.log) |
| LevelDB db, POSIX env, table, fault injection and recovery | [Passed](../results/tests/pipeline12-leveldb.log) | [Passed](../results/tests/pipeline12defer-leveldb.log) |

The earlier [intermittent compaction assertion](../../followup/docs/compaction.md) also occurred on unmodified master in the earlier lab. Neither fresh five-suite pass hit it. That does not show that the underlying issue was fixed.

The three window builds passed seven targeted overlay unit cases and five repeated eight-reader checks per variant using their own compiled archive. The latter tested successful nested Gets, data verification, callback isolation, failures, exhaustion and scope restoration. The combined build additionally passed five threshold tests with two file sizes, boundary clipping, errors, reopening and a race between eight readers. The two point-opening alternatives tested three table sizes apiece, with failed advice and a fresh iterator. The [full logs](../results/tests/) identify each build. These checks use synthetic files and remain separate from all performance measurements.

## Recovery under injected interruptions

The combined build separately passed [feature_dbcrash.py](../results/tests/pipeline12defer-crash.log) using [the unmodified upstream test](https://github.com/bitcoin/bitcoin/blob/9cbb313207efe4cb5a72134e82daa72c2477633a/test/functional/feature_dbcrash.py) and the [recorded driver](../src/crash.sh). The 40 rounds each generated 2,500 transactions on regtest, with random invalidation, write interruptions and comparisons against a reference node. The three affected nodes restarted 13, 7 and 1 times. The test reported 10 crashes on restart and passed the final UTXO hash checks. Its prescribed random seed was 4712510583798965244. This is a functional stress test outside the mainnet timers.

## Remaining limitations

The tests do not measure full mainnet IBD, AssumeUTXO loading, creation of a snapshot, reorganisation latency or background synchronization throughput. The functional variants exercise these paths on small regtest fixtures. The crash and fault injection checks do not certify power-loss behavior on real drives. The Linux builds were tested with the code and lock order recorded here. A scoped callback, bounded reentry and retention of the original read path reduce specific risks. They cannot establish that custom environments, future lock changes, small thread stacks or sustained cache pressure are safe. No operating-system portability or physical device matrix was available.
