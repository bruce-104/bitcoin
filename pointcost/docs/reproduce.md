# Verify and continue

Start with a writable copy of the lab. Keep the archived copy unchanged. The calculations and integrity checks need Python 3.11 or later, Bash and GNU sha256sum. From the directory containing lab, run the following.

```bash
bash lab/pointcost/src/verify.sh
```

This verifies the two earlier result sets and the new evidence. It checks checksums both before and after reconstructing the ledgers. It validates recorded file lengths, counters, timings, ordered block tips, full UTXO commitments, query digests, trace structure, test summaries, offset checksums and model/offset consistency. The checksums protect against accidental changes. Reproducing blockchain execution requires the original mainnet inputs and a fresh run.

The two page models also run without a node or blockchain files. A little-endian Linux host with a C++20 compiler is suitable. The trace records native-endian unsigned 32-bit fields. Use the directory containing lab as the working directory.

```bash
python3 lab/pointcost/src/model.py
python3 lab/pointcost/src/explore.py | cmp - lab/pointcost/results/distribution.log
bash lab/pointcost/src/verify.sh
```

## Working repositories

On the benchmark machine the two working trees are `/workspace/work/lab` and `/workspace/work/bitcoin`. Run commands from `/workspace/work`. Use `research/point-cost` in the lab. The baseline in Core is `research/leveldb-point`. The delayed experiment is `research/point-defer`. Each other variant is a sibling on its own branch. The previous research branches remain intact.

```bash
source lab/pointcost/src/env.sh
git -C bitcoin status -sb
git -C lab status -sb
git -C bitcoin diff research/leveldb-point research/point-defer
git -C bitcoin bundle verify "$project/patches/point-cost.bundle"
ls data/steady/pending
df -h .
bash "$project/src/check-builds.sh"
python3 lab/src/manifest.py data/steady
```

The local checker verifies the exact original builds, revisions, input manifests, current checkout and LevelDB tree against the separate refs70 checkout. It reconstructs the committed changes in temporary Git indexes, verifies the Bitcoin bundle and refreshes builds.csv. The manifest command reads all 360 starting files. Run these checks outside timing windows and only after any pending verification finishes.

For another independent comparison, use a separate copy of the lab and new result tags. For example, the following run preserves the exact point and delayed variants and reverses order on the same closed inputs.

```bash
source lab/pointcost/src/env.sh
python3 "$project/src/trials.py" next1 replay latest point defer
python3 "$project/src/trials.py" next2 replay defer point latest
```

On a stopped measurement with a complete state.json and a matching private clone under data/steady/pending, check that every node has exited. Use `python3 lab/src/batchcheck.py data/steady stock/bin/bitcoind PATH...` with the affected run directories to finish stock verification. An unfinished state is excluded from the audited results. Never start a node on the closed base. Keep unrelated datadirs separate.

## Fresh rebuild

The initial [build and data instructions](../../docs/reproduce.md) document acquisition, header and snapshot verification, settlement and clone preparation. Reuse checked inputs where available. The original stock verifier is 65800c81. The frozen upstream comparison is 9cbb3132. The archive contains no executables, blockchain database, wallet or RPC credentials. See the [method](method.md) for build choices.

To inspect the change without the lab environment, use a clean clone with the pinned parent and the supplied Git bundle. `defer-master.patch` applies directly on master. The smaller `defer.patch` applies only after the point import. Use either the bundle or the appropriate patch. Do not stack the independent alternatives.

```bash
git -C bitcoin cat-file -e '9cbb313207efe4cb5a72134e82daa72c2477633a^{commit}'
git -C bitcoin bundle verify ../lab/pointcost/patches/point-cost.bundle
git -C bitcoin fetch ../lab/pointcost/patches/point-cost.bundle 'refs/heads/research/*:refs/heads/research/*'
git -C bitcoin diff research/leveldb-point research/point-defer
```

For a full rebuild, use a new directory with the Bitcoin clone, relevant submodules, configured build/, QA asset, required tooling, checked data/steady and a working copy of lab. Keep all the historical manifests. The runner expects the archived pointcost/results directory to be moved aside in this disposable copy. Use a benchmark VM with sufficient disk space and RAM for private clones, the 11.4 GB tables and the pressure workload. The latter deliberately holds an extra 8 GiB. Use the original host configuration for direct comparisons. Keep system settings unchanged.

```bash
source lab/pointcost/src/env.sh
bash "$project/src/rebuild.sh"
bash "$project/src/rerun.sh"
```

The rebuild uses the supplied local branches. `variants.py` and `build.sh` are an alternative for generating new branches with different local commit IDs. The measurement runner uses fresh saved binaries. It reproduces the workload order and deliberately runs tests serially with the benchmarks. The research session did some building and testing during untimed stock verification. `verify.sh` is for the recorded cohort. A new run can vary in executable hashes, scheduler order, trace order, exact startup table numbers and timing. Compare independent results with the original endpoints and adapt the cohort-specific trace and test assertions to the new observations. Never replace original evidence with new runs.

The first delayed db_test suite happened to fail once and an independent counted process reproduced that assertion. The rerun script stops at a failed suite. Preserve the logs, including the failing database LOG, before any retry. The standalone observations in tests/hidden came from the earlier lab's unchanged stock and point db_test executables and the newly built ldb-base/db_test. See [the earlier build procedure](../../followup/docs/compaction.md) for the two comparison test executables. Run the focused controls separately in new temporary directories outside timed trials.

```bash
source lab/pointcost/src/env.sh
python3 "$project/src/hidden.py" 80 freshpanel
bash "$project/src/count-hidden.sh"
```

The counted link is diagnostic. Its exit status is nonzero on any reproduction. A repeat may pass all five times. The local cohort audit checks both the original failure and the successful rerun, as well as the counted failure. Do not require a new machine to exhibit identical test timing in order to report its own results.
