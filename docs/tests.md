# Correctness and regression evidence

## Mainnet

The offline audit checks 35 completed 36-block replays and 27 completed 288-block replays, including five exploratory pilot runs. Every successful replay came from the settled closed fixture, accepted every submitted block and logged the exact expected best-block sequence. The clean shutdown was followed by an independent stock process that computed the full UTXO hash. Each endpoint matched across all arms, including the total amount. The only excluded trial stopped during startup checks on the original unsettled fixture, before the first timed block.

| Height | UTXOs | Chain tip | hash_serialized_3 |
|---:|---:|---|---|
| 965000 | 165,734,792 | `00000000000000000001595977e6000ce56129f5c9b4073e31ccc30b90b97da9` | `4a8d794337118c0c615b574f817c7306c687584a537184b8d233df42bf477ec2` |
| 965036 | 165,732,866 | `00000000000000000001d99759e89382c0541bbf97847d72adf1265e7276abf7` | `e2aaaeeabb54ed22db14e77648720c7e73113b8878fec49be83691eaf9563da3` |
| 965288 | 165,542,149 | `00000000000000000000091aa1717781c678617341250404a59a280fa168bc27` | `38db8b9eb1d22dd64d4aa512ac3d27239967696bf70d44ef3d86304305587907` |

Five isolated full-set scans reproduced the starting commitment. Eight read-only lookup runs returned the same set of answers for 16,384 genuine prevouts. After all measurements, a SHA-256 rehash of every one of the 360 files in the settled manifest matched the initial fixture, 11,774,103,093 bytes in aggregate.

## Upstream coverage

The baseline is an untouched master build. The point-only column refers to the retained branch with the unmodified subtree proposal. All functional tests use regtest. Source and build hashes are checked by src/verify-builds.sh and recorded in results/tests/build-check.log.

| Test or workload | Stock | Point only | Evidence under results/tests |
|---|---|---|---|
| Core unit cases | 850/850 | 850/850 | base-full.log, prefetch-unit.log |
| LevelDB db_test, table_test, env_posix_test | 3/3 | 3/3 | base-leveldb.log, prefetch-leveldb.log |
| LevelDB fault_injection_test and recovery_test | No separate run | 2/2 | prefetch-leveldb.log |
| feature_assumeutxo, feature_reindex, feature_utxo_set_hash, feature_utxo_abort_on_error, rpc_blockchain on two transports, rpc_dumptxoutset, rpc_scantxoutset | 8/8 after retry | 8/8 | base-functional.log, retry-base.log, prefetch-functional.log |
| rpc_invalidateblock | No separate run | Passed | prefetch-functional.log |
| feature_assumevalid, feature_reindex_init, feature_reindex_readonly, mempool_reorg, p2p_ibd_stalling on two transports, p2p_ibd_txrelay, p2p_ping_ibd | No separate run | 8/8 | prefetch-extra.log |
| feature_dbcrash, 40 rounds | Passed, 1,038 s | Passed, 638 s | base-functional.log, prefetch-dbcrash.log, prefetch-dbcrash-progress.log |

The point-only build passed 850 unit cases, five standalone LevelDB suites and 18 Core functional variants, including the separate crash test. The unmodified crash test ran four nodes. Three nodes had 4, 8 and 16 MiB caches and deliberately interrupted writes. The reference node used normal writes. The native run recorded 17, 6 and 2 restarts respectively, 15 crashes during recovery and three block invalidations. The test compared full UTXO hashes with the reference and finished successfully. Its PRNG seed was 4712510583798965244. The saved progress log contains selected test framework messages. There is no timing comparison between regression suites because the test seeds and concurrent work differed.

The baseline first ran a focused set of 91 unit cases. An early full pass reported a warning before the optional script validation assets were present. The final full pass used the checked QA file and passed all cases without that warning. The first baseline functional run skipped feature_utxo_abort_on_error for lack of plyvel. The separate retry with plyvel passed. Do not count a retry as an additional case.

feature_assumeutxo covers snapshot creation and loading, divergent chains, restart, reindex and completion of background validation. These checks exercise correctness on regtest. A genuine 965,000 mainnet snapshot was loaded under stock and opened under all builds. A new candidate mainnet snapshot was not written and full mainnet history was not validated from genesis. The 32 GiB filesystem cannot simultaneously hold the fixture, its raw source snapshot, builds, headers, replays and another complete snapshot. No production database was touched.

The extra metadata variant is intentionally outside the selected branch. Its checks consist of the 36-block mainnet recovery hash, cold and warm lookups and one full scan. It did not undergo the complete native regression suite. The instrumentation is test-only. The 180 synthetic controls check CRC and starting residency for each profile. Those checks are separate from validation of Bitcoin data.
