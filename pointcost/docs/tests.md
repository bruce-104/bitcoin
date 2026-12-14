# Correctness and compaction checks

The candidate is the native delayed build at `849b7e24fd0cbacc675098cbe825034d129f63d5`. The test driver compares the active bitcoind and test_bitcoin binaries byte-for-byte with the saved binaries. It verifies the script asset checksum. The LevelDB standalone tests use that same source checkout. The semantic tests link the LevelDB archives used in the individual Core builds.

| Group | Observed result |
|---|---|
| [Bitcoin Core unit tests](../results/tests/defer-unit.log) | 850/850 cases, 27,014,149 assertions passed |
| [Core functional tests](../results/tests/defer-functional.log) | 9/9 variants passed, including assumeutxo, dump, reindex, hash, abort on error, invalidate, scan and blockchain RPCs |
| [Additional functional tests](../results/tests/defer-extra.log) | 8/8 variants passed, including IBD, reorganisation, assumevalid and reindex |
| [First LevelDB run](../results/tests/defer-leveldb.log) | 4 of 5 suites passed. The failing db_test assertion is described below |
| [Complete LevelDB rerun](../results/tests/defer-leveldb-retry.log) | All 5 passed, covering db, environment, tables, fault injection and recovery |
| [Focused tests](../results/tests/hidden/matched.csv) | All 240 passed, 80 per binary with rotating order |
| [Separate counted test](../results/tests/hidden/observed.log) | Four passed with four hints each. The fifth failed with three total hints |

## Investigating the failure

The first db_test failure occurred in `DBTest.HiddenValuesAreRemoved`. Its [database log](../results/tests/defer-first-db.log) shows an automatic merge of six L0 files and one L1 file, followed by level counts of 0, 1, 1, 0, 0, 0, 0. A later manual L0 compaction had no input. The test expected the obsolete version to have been removed from an internal enumeration. It still saw the old value after the current tiny value. That check differs from an ordinary point lookup of the current version. The [earlier study](../../followup/docs/compaction.md) reproduced this same assertion on unmodified master, with the same logged sequence. The timing of snapshot release relative to the background work remains inferred.

We kept the first failure intact and reran the five unmodified suites. The rotating [focused runner](../src/hidden.py) then exercised the identical filtered assertion in separate processes with private scratch directories. It reused the pinned master and point test binaries from the previous investigation. [Executable hashes](../results/tests/hidden/binaries.txt) identify all three builds. The observations under concurrent, off-timer verification do not bound the failure rate precisely.

The separate [counted link](../src/count-hidden.sh) reuses the same delayed test objects and forwards each real posix_madvise call through a counting wrapper. Because the assertion reproduced in this link, we have a direct bound on the number of hints in one failing process. That process exited after three hints across all mappings. It could not have reached the 512th-call trigger on any mapping. The [database log](../results/tests/hidden/counted-db.log) again shows the same merge and empty L0. The diagnostic changes code layout and it did not count the first failing process. There is no evidence for blaming the speculative read. Small timing effects from the code change cannot be excluded. No assertions or compaction rules were changed.

## Advice semantics

[Range tests](../src/test.cc) deliberately return EINVAL from every hint and verify that the mapped reader still returns the original data. They check EOF, out-of-range and oversized requests, unaligned reads, clipping, small and normal files, threshold placement, reopening and eight simultaneous readers. Each of once, once3, pairs and defer passed five repetitions on each of two sizes. In concurrent one-time tests exactly one hint widened. [Descriptor checks](../src/fdtest.cc) verified a one-descriptor limit, zero length, EOF, failed hint fallback, data access and descriptor reuse over 100 cycles in each of five repetitions. [The driver](../src/mechanism.py) also runs the original warmed-file CPU experiment.

The mainnet tests check actual blocks and stored UTXO commitments. The functional tests are regtest scenarios. No live mainnet peer, system crash, cross-platform runtime or full genesis-to-tip IBD was exercised in this series.
