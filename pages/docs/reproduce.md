# Reproduce this cohort

## Offline evidence check

Extract the archive into a writable directory. From the directory containing `lab/` run these commands. Python 3.11 or newer, Bash and sha256sum are needed. The C++20 and Node checks are separate from the ordinary offline audit.

```sh
bash lab/pages/src/verify.sh
python3 lab/pages/src/windows.py
node lab/pages/src/test_viewer.cjs
```

The first command checks the inherited cohorts, source and binary manifests, raw records, UTXO endpoints, per-block logs, task and device deltas, occupancy masks, restart checks, diagnostics and generated tables. It re-creates the CSVs and HTML and checks digests again. The page model reuses the saved trace and the recorded file metadata. The Node check exercises the controls with a minimal DOM. It does not measure browser rendering.

The top-level lab history bundle can be cloned locally. A fresh Git clone of the Bitcoin source with the exact master object is needed for the small source bundle. A cumulative [patch](../patches/pbulk-master.patch) on the pinned master is sufficient for the single candidate. See the [binary ledger](../results/builds.csv) for the exact trees, commits, line counts and executable digests. To inspect the original three research branches in a fresh local checkout, run the following from the common workspace.

```sh
git clone -b research/pages pages-lab.bundle restored-lab
git -C bitcoin bundle verify ../lab/pages/patches/pages.bundle
git -C bitcoin fetch ../lab/pages/patches/pages.bundle 'refs/heads/research/*:refs/heads/research/*'
git -C bitcoin diff --stat research/pordered research/pbulk
```

The diagnostic replay uses one separate executable with counters. The first control disables the opening intervention only in this executable. It does not change the timed builds. Use the unmodified timer for native comparisons.

## New measurements

Use a **separate copy** for measurements. Move its saved `lab/pages/results` tree aside first so input hashes and archived results cannot be confused with new runs. The script paths below assume a common parent containing `lab/`, `bitcoin/`, `refs70/`, `qa/`, `stock/`, and `data/steady/`. Follow the [original setup](../../README.md) and [ordered study](../../fifo/docs/reproduce.md) to provision dependencies, the unmodified reference reader at `65800c81b1aa85d1e5f4b0a9d515891d38cc1d15`, QA data and the original verified 965,000 starting fixture. The personal restart archive is not required. None of the mainnet files, binaries or user data is in the ZIP. The Git checkout used for building should be fresh, without the research branches fetched in the inspection example. Fetch the two specified immutable objects if necessary. Do not alter an active node's data directory.

```sh
mkdir -p home tmp lab/pages/results/{build,tests}
source lab/fifo/src/env.sh
git -C bitcoin fetch --no-tags --depth=1 origin f1a8c07a0728a37819f29d5d2fd3d856e948f981
git -C refs70 fetch --no-tags --depth=2 origin f1fa37152556c29802428942ad4c3ab240009844
git -C bitcoin worktree add --detach ../pages-core f1a8c07a0728a37819f29d5d2fd3d856e948f981
bash lab/pages/src/build.sh pmaster >lab/pages/results/build/pmaster.log 2>&1
bash lab/pages/src/variants.sh >lab/pages/results/build/variants.log 2>&1
python3 lab/pages/src/restore_source.py >lab/pages/results/build/restored.log
bash lab/pages/src/meter.sh
bash lab/pages/src/test.sh
bash lab/pages/src/recover.sh
python3 lab/pages/src/checkpoint.py >lab/pages/results/checkpoint.txt
python3 lab/pages/src/metadata.py
python3 lab/pages/src/windows.py --write
for d in steady pages; do python3 lab/src/manifest.py "data/$d" >"lab/pages/results/$d-before.log"; done
bash lab/pages/src/series.sh
python3 lab/pages/src/diagnostics.py
for d in steady pages; do python3 lab/src/manifest.py "data/$d" >"lab/pages/results/$d-after.log"; done
python3 lab/pages/src/check.py
python3 lab/pages/src/check_meter.py
python3 lab/pages/src/summary.py
python3 lab/pages/src/viewer.py
```

The build checks require the exact subtree commit and verify each cumulative patch and individual commit against Git trees. Regenerated commits can have new committer timestamps. The full environment, branch names, base and exact release options are recorded in the [build script](../src/build.sh) and [environment log](../results/environment.log). The actual run used a temporary staging directory for the first part of the setup before archiving this study under `lab/pages`. This can change paths printed in setup logs.

The archived manifest refers to a particular local database. A new snapshot load can have different SST numbers, byte lengths, log files, obfuscation keys and header or index state. The strict recorded-fixture checks in `checkpoint.py` and `check.py` intentionally fail on a different input. To study another fixture, validate its full UTXO commitment and block payloads independently, record new manifests, and adapt the **fixture-specific** checks and the source metadata model in a new cohort. Do not reuse the old offset trace against different SST contents. The archived timer expects a 4 KiB guest page, a cgroup v2 hierarchy and block counters at `/sys/block/vda/stat`. The measurement helper accepts `RA_DEVICE` to identify a different guest device. Record its settings and adjust the offline environment assertion for that cohort. The reader requires free disk space for up to four private clones and at least 3 GiB before starting each. The pressure schedule is sized for this 16 GiB limit. Running it on a smaller VM can exceed available memory.

A single group can be selected by passing its tag, for example `bash lab/pages/src/series.sh later`. Quiesce other work while the series is running. A completed group includes all independent stock hashes. If every timed run in a group stopped cleanly but the verification phase was interrupted, use `python3 lab/pages/src/run_batchcheck.py data/steady stock/bin/bitcoind lab/pages/results/replays/first-*` for that group, substituting `data/pages` for the later checkpoint. Only pass directories created by that group's deferred timer. After all references match, the verifier frees the pending private clones. It leaves raw results and the two closed fixtures in place. The optional `--partial` inventory in `check.py` summarizes only finalised records. A partial inventory cannot pass the full offline audit.
