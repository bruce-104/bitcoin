# What was verified

## Source and probe boundaries

All four executables use the same fresh master. The [source checks](../src/builds.py) apply each cumulative patch and commit in a temporary Git index and compare the resulting tree object with the branch. A [fresh local repository](../src/restore_source.py) with only the upstream base available [restored all three refs](../results/build/restored.log) with identical commit and tree IDs. The exact subtree for Precise matches the pinned public proposal. The previous ordered lookup patch and decoder correction were applied together on this base. GCC 14 compiled all four release builds without a warning in their build logs. [Build logs](../results/build)

| Scope | Master | Precise | Ordered | Batch open |
|---|---:|---:|---:|---:|
| Production additions / removals relative to master | 0 / 0 | 34 / 1 | 353 / 57 | 366 / 59 |
| In-tree test additions / removals | 0 / 0 | 75 / 3 | 130 / 3 | 130 / 3 |
| Difference from Ordered | — | — | 0 / 0 | 14 / 3 |

The last line is a separate Git diff. The change touches only `db/table_cache.h` and `db/table_cache.cc` in the bundled LevelDB. Line counts across successive patches are not necessarily additive. Neither the standalone probes nor the counters are part of those production counts. The larger grouped API spans the coin views, wrapper and LevelDB implementation. It adds bounded temporary storage, retains table handles while requests are pending and can delay a caller until its group is published. It would be a substantial change to maintain upstream.

## Focused tests

* **Table opens.** The [new recording environment](../src/open_test.cc) writes 1,024 and 34,000 keys in temporary uncompressed LevelDB tables. It tests both the one-fifth and 6 MiB limits. It asserts the opening hint precedes the footer read, exercises cache hits and explicit eviction, reads the same value through scalar and grouped calls, and traverses every key by iterator. A second pass silently drops all hints. Five repetitions per build yielded 20 passing size and delivery combinations on [Ordered](../results/tests/pordered-open.log) and 20 on [Batch open](../results/tests/pbulk-open.log). The tests confirm intent and data correctness. They do not assert kernel completion of the reads.
* **Staged lookups.** The [linked LevelDB probe](../../fifo/src/stage_test.cc) passed five times on [Ordered](../results/tests/pordered-stage.log) and [Batch open](../results/tests/pbulk-stage.log). It checks ordering across a 35-request group, deliberately failed advice, read and checksum failures, false positives in overlapping levels, snapshots, deletes, concurrent groups with a writer, compaction and reopen. These verifier executables wrap the advice call. The timed daemons do not.
* **Coin views and wrapper.** Both builds passed 23 focused cases, including cancellation and the no-worker path. They are a subset of the full Core suite. The [probe runner](../src/probes.py) uses each branch's private table cache declaration.

## Full suite on Batch open

| Check | Passed |
|---|---:|
| [Core unit tests](../results/tests/pbulk-unit.log) | 855 / 855 |
| [Functional variants](../results/tests/pbulk-functional.log) | 10 / 10 |
| [Extra variants](../results/tests/pbulk-extra.log) | 8 / 8 |
| [LevelDB suites](../results/tests/pbulk-leveldb.log) | 5 / 5 |
| [Malformed-coin regtest](../src/bad_coin.py) | 5 / 5 |

The functional variants include validation, AssumeUTXO, snapshot creation, reindexing, full UTXO hashes, scans, invalidation, mempool reorganisation and IBD-related regtest behaviour. Repeated transports count as variants. The LevelDB targets include `db_test`, `table_test`, `env_posix_test`, `fault_injection_test` and `recovery_test`. The malformed-coin cases at input positions [0](../results/tests/bad-coin-0.log), [11](../results/tests/bad-coin-11.log), [12](../results/tests/bad-coin-12.log), [23](../results/tests/bad-coin-23.log) and [34](../results/tests/bad-coin-34.log) require the intended read error, an abort, correct acceptance after repair and equal UTXO hashes. Only temporary regtest databases were changed.

The [new interrupted-write test](../results/tests/pbulk-crash.log) also passed on the exact Batch open build. All 40 rounds of [feature_dbcrash.py](../src/recover.sh) ran to completion, with 2,500 transactions requested per round. The three test nodes restarted 8, 9 and 5 times, and 20 crashes occurred during recovery. The test verified the UTXO hashes across all nodes. Only temporary regtest databases were involved.

The [previous delayed build](../../fifo/docs/tests.md) separately passed a full 40-round interrupted-write test after the earlier session ended during iteration 34. The incomplete log is preserved and excluded. The patch, seed and build identity for that exercise are separate from the tests in this cohort.

## Limits

The probes do not cover every possible read interleaving or verify every platform. No consensus, durability or write-path change was intended. These runs test observed outcomes on the Linux guest. Production cross-platform and storage qualification, a genuine independent chainstate layout, full genesis IBD, concurrent background mainnet validation and real power cuts remain outstanding.
