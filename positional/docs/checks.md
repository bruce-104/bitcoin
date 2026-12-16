# Correctness and resource checks

## Before benchmarking

The initial prototype kept a descriptor for every successful mapping while LevelDB's limiter allowed it. The unmodified [POSIX test log](../results/pilot/tests/pkeep-leveldb.log) shows a failure in the setup for `TestCloseOnExecRandomAccessFile`. It observed four additional descriptors when it expected one. That test exhausts the mapping slots with tiny files to check an ordinary descriptor-backed file. The extra descriptors changed which code path the test exercised. This is evidence of resource use. It did not demonstrate a descriptor leaking to an executed child.

The corrected versions avoid retaining a descriptor for a mapping no longer than one system page. For a small SST, a footer read already brings its data page in. Larger files still incur extra open descriptors. Both the rejected [construction script](../results/pilot/change.py) and the [replacement](../src/change.py) are included. Neither alters the upstream test expectation. The pilot produced no performance results.

| Corrected build | Core unit | Core functional | More functional | LevelDB suites |
|---|---:|---:|---:|---:|
| Copy | [853/853](../results/tests/rcopy-unit.log) | [10/10](../results/tests/rcopy-functional.log) | [8/8](../results/tests/rcopy-extra.log) | [5/5](../results/tests/rcopy-leveldb.log) |
| Keep | [853/853](../results/tests/rkeep-unit.log) | [10/10](../results/tests/rkeep-functional.log) | [8/8](../results/tests/rkeep-extra.log) | [5/5](../results/tests/rkeep-leveldb.log) |

The [functional selection](../src/suites.sh) covers block validation, invalidation, snapshot handling, reindex, UTXO queries, scans, database errors and hash checks. [Additional cases](../src/extra.sh) cover IBD behaviour, reorganisation, assumevalid and reindex paths. They are upstream regtests. They cannot measure full mainnet IBD, a full snapshot import or the cost of long-running background validation. The five LevelDB suites cover database operations, tables, the POSIX environment, recovery and fault injection.

## Targeted checks

The [focused executable](../src/faults.cc) links each corrected archive separately. Link-time wrappers are confined to its test process. There are five fresh processes per build per mapped/unmapped configuration. [All 20 cases](../results/tests/faults.log) passed. They include the following checks.

* Exactly one system page uses no retained descriptor. A multi-page table retains a close-on-exec descriptor with a one-token read-only file limit. Another mapping must use the ordinary mapped fallback. Disabling mmap exercises the ordinary positional implementation.
* Unsupported descriptor advice releases its token. Rejected mapped advice still allows a read. Truncated lengths, explicit I/O errors and deliberately changed bytes in a checksummed block produce the expected errors. Interrupted reads retry.
* Forward and reverse iterators traverse 4,096 known entries without point hints or data preads. Eight simultaneous readers compare 1,000 exact reads each against the mapping in each mapped run, for 80,000 comparisons overall.
* File removal during the lifetime of a mapping leaves both the retained descriptor and the mapped fallback usable. Destroying all handles returns the test process to its original descriptor count.

For live records [check.py](../src/check.py) verifies ordered tips, snapshots, phase deltas, cache state, block clocks, source artifacts, full hashes, and independent restart outcomes. [The RPC verifier](../src/readonly_check.py) checks both answer digests and complete UTXO commitments. [The subset verifier](../src/check_layout.py) verifies counter deltas and identical full digests on the separate rebuilt dataset. These are checks of the archived evidence. They cannot independently measure a different host.

## POSIX branch exercise

A [separate build](../src/portable.sh) compiles only the POSIX environment object with the Linux reader guards disabled, on the same Linux host. It checks for the absence of references to the two advice functions, substitutes the object in a private copy of Keep’s library and [runs the reader checks](../results/tests/portable.log) five times each with and without mapping. The mapped test verifies the ordinary read, a complete checksummed walk, no retained descriptor and zero advice calls. The unmapped test verifies that positional reads still work. These ten branch checks do not replace native CI on other operating systems. Both original Linux configurations also passed the expanded harness again.

## Interrupted writes and restart

On Keep the upstream [feature_dbcrash test](../src/recover.sh) generated 2,500 transactions in each of 40 regtest iterations. The three entries in its [restart summary](../results/tests/rkeep-crash.log) were 15, 6 and 4. It also recorded 22 crashes during restart. All nodes agreed on the final UTXO hash. The upstream five-suite LevelDB runs include fault injection and recovery on both corrected builds. A separate 40-round Core crash run was performed only on Keep. It cannot establish behaviour under every kind of physical power loss.

All four native builds were independently restarted on the populated chainstate. The four extra counter runs were also rechecked by stock readers. The [steady](../results/steady-after.log) and [later](../results/pages-after.log) fixture manifests are verified after the study. No working clone is used as an input to a later trial.
