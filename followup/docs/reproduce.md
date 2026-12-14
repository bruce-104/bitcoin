# Audit and resume

## Offline evidence

From the directory containing lab/, run the following with Python 3.11 or newer, Bash and sha256sum. This checks both cohorts, including the complete old audit. It rebuilds the tables deterministically in place. Use a writable copy of the distributed files. No network, node, large data files or wallet are needed.

```bash
bash lab/followup/src/verify.sh
```

The two SHA256SUMS files cover their respective cohorts. They guard against accidental edits. This checks internal consistency and evidence of completed runs. It cannot independently validate a blockchain from log files. The unavailable private restart archive is outside both cohorts.

## Continue on the benchmark machine

Work in `/workspace/work`. The two repositories are `lab` and `bitcoin`. The lab branch is `research/selective-followup`. The pinned comparison branches are `research/leveldb-point`, `research/leveldb-selective` (guard) and `research/leveldb-resident`. The original pinned comparison on the earlier master remains at `research/leveldb-readahead`. No master branch was modified. On this host, use the follow-up build checker for the new comparison branches. The historical build checker expects the old checkout.

```bash
source lab/followup/src/env.sh
git -C bitcoin status -sb
git -C lab status -sb
git -C bitcoin bundle verify ../lab/followup/patches/selective-native.bundle
bash lab/followup/src/verify-builds.sh
ls data/steady/pending
df -h .
python3 lab/src/manifest.py data/steady
```

Rehash only when no measurements are running. The final command reads the entire fixture. The original snapshot and immutable starting database remain outside Git. Never start a node directly on the closed starting fixture. Each trial conditions its own clone. Do not point the scripts at a live datadir or unrelated files.

For additional work create a separate experiment directory or copy of the lab, use fresh tags and regenerate checksums only for that cohort. The commands below illustrate separate, freshly named comparisons. The runner refuses to reuse a trial directory. The pressure protocol intentionally allocates 8 GiB. Use it only on a suitable isolated system.

```bash
source lab/followup/src/env.sh
python3 "$lab2/src/trial.py" next01 replay latest point resident guard --blocks 288 --dbcache default
python3 "$lab2/src/trial.py" next02 replay guard resident point latest --blocks 288 --dbcache default
python3 "$lab2/src/trial.py" next03 scan latest point resident guard
python3 "$lab2/src/scan_nohash.py" next04 guard resident point latest
```

Each replay writes state.json and retains its private clone until batchcheck succeeds. If verification stopped, inspect the results and pending directory, ensure all nodes have exited and run `python3 lab/src/batchcheck.py data/steady stock/bin/bitcoind PATH...` on the affected trial directories with complete states and corresponding stopped clones. Incomplete timings must never be counted as verified results. Never discard the immutable base when cleaning up a failed run.

## Rebuild from public sources

Use a **new disposable directory**. Keep a separate read-only copy of the evidence. The build scripts record hashes and patches in the copy used for testing. The [initial setup](../../docs/reproduce.md) describes dependencies, acquisition, validation, settling and the original instrumentation. Reuse previously checked input data first. This cohort used Linux x86-64, GCC 14.2, CMake 3.31.6, Ninja, Boost 1.83, a release build with -O2 -g0, no wallet, no IPC, no GUI and no ZMQ. Compiler, commit metadata, object layout, storage and VM variability can affect results. Use the supplied branch bundle to recover the exact recorded commits.

For quick source inspection in a clean Bitcoin checkout with the pinned parent already fetched, use the following commands. The small bundle depends on that parent. Fetching these local refs has no effect on remote branches. The patches are an alternative for a checkout without the local refs.

```bash
git -C bitcoin cat-file -e '9cbb313207efe4cb5a72134e82daa72c2477633a^{commit}'
git -C bitcoin bundle verify ../lab/followup/patches/selective-native.bundle
git -C bitcoin fetch ../lab/followup/patches/selective-native.bundle 'refs/heads/research/*:refs/heads/research/*'
git -C bitcoin diff research/leveldb-point research/leveldb-selective
git -C bitcoin diff research/leveldb-point research/leveldb-resident
```

For an independent rebuild with newly generated commit IDs, use a separate clone without those local branch names. After the original build, input preparation and QA asset checks, use the following sequence. The original stock binary is preserved by native-pr70.sh. The first relink must run while build/ still holds prefetch. No preload library is needed.

```bash
source lab/followup/src/env.sh
bash lab/src/native-pr70.sh
python3 "$lab2/src/link_control.py"
bash "$lab2/src/build-native.sh"
python3 "$lab2/src/link_guard.py"
python3 "$lab2/src/layout.py"
bash "$lab2/src/build-resident.sh"
bash "$lab2/src/verify-builds.sh"
```

The two small patches guard.patch and resident.patch are alternatives applied separately after core-pr70.mbox. Each combined patch applies directly to the pinned upstream commit. The links are diagnostic only. For a fresh cohort use empty output subdirectories for scans and replays. Never overwrite the distributed evidence. Copy the QA checksum file and keep the original mainnet manifests for validation. The experiment order is recorded by UTC timestamps. Independent preparation in idle gaps can instead run serially.

```bash
source lab/followup/src/env.sh
bash "$lab2/src/reference-runs.sh"
bash "$lab2/src/production-runs.sh"
bash "$lab2/src/controlled-runs.sh"
bash "$lab2/src/additional-runs.sh"
bash "$lab2/src/test-variants.sh"
python3 lab/src/manifest.py data/steady
python3 "$lab2/src/report.py"
```

On other hosts adapt the guest device name, checks for this VM's read-ahead and the saved reference manifest as needed. A newly built fixture can have different table boundaries and byte hashes even at the same UTXO commitment. Establish within-cohort identity before comparing. Do not pool hosts or claim physical traffic from VM counters. No request here involves remotely publishing code or changing system-wide settings.
