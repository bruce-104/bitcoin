# Reproduce or resume

## Offline checks

Use a writable extracted copy. From the directory containing `lab/` run the following. The main audit uses Bash, GNU coreutils and Python 3.11 or newer. The second check uses Node and a small in-memory document model.

```sh
bash lab/scans/src/verify.sh
node lab/scans/src/test_viewer.cjs
```

The audit checks all previous studies in the archive first. It verifies fixture paths, digests, per-block tips, stock restart results, RPC reply digests, logs, counters, residency masks, test records, pairings, the isolated harness schedule and the generated tables. It rebuilds the HTML and checks the sealed files again. The controls test exercises each workload, measurement and reference setting in the portable report. The printed-table check compares rounded values to the archived native, controlled and instrumented observations. If generating a new cohort, refresh the research narrative for those new observations before using that check. These checks cannot replay missing original blocks from the ZIP.

The ZIP includes two separate Git bundles. The self-contained lab history includes the earlier studies. The small Bitcoin source bundle requires an existing copy of the pinned master commit. To restore them in a clean workspace, use a fresh local Bitcoin clone with no conflicting research branches.

```sh
git clone -b research/scans scans-lab.bundle restored-lab
git -C bitcoin bundle verify ../lab/scans/patches/scans.bundle
git -C bitcoin fetch ../lab/scans/patches/scans.bundle 'refs/heads/research/*:refs/heads/research/*'
git -C bitcoin diff --stat research/ppoint research/slead
```

For source review alone the cumulative [Grow](../patches/sgrow-master.patch), [Rolling](../patches/sroll-master.patch) and [Lead](../patches/slead-master.patch) patches each start at master. The [two-line change](../patches/slead.patch) requires Rolling. The [source verifier](../src/restore_source.py) fetches the four branch tips into an isolated repository with only the upstream commit present. The [build checker](../src/builds.py) also applies the cumulative and incremental patches to temporary Git indexes and checks the resulting tree IDs. The probe and counters code is separate.

## Rerunning on a lab machine

Do this in a new measurement workspace. Preserve all older cohorts, especially `lab/pages/results`. Save the archived `lab/scans/results` separately before generating new records. The scripts intentionally refuse to reuse live output directories. The archive contains no node executable, chainstate, raw blocks or wallets. Use the [initial provisioning notes](../../README.md), [ordered study](../../fifo/docs/reproduce.md) and [checkpoint setup](../../pages/docs/reproduce.md) to obtain and verify inputs. The `stock` restart reader, `qa` assets, the original Bitcoin test framework in `bitcoin/` and the PR 70 tree in `refs70/` are needed. Do not regenerate a database over the closed fixtures.

The validation scripts require byte-identical closed inputs under `data/steady` and `data/pages`. A fresh independent snapshot import can generate different table files. In that case, make new manifests for the new cohort and record a matched Precise page mask there before running the diagnostic. File numbers alone do not establish equivalence. The [saved mask](../../pages/results/replays/later-144-default-cold-01-ppoint/pre-scan.bin.gz) only applies to the [exact manifest](../../pages/results/fixture.json). The original archive link is unnecessary for this independent path.

The live commands below assume the restored Git refs in `bitcoin/`, Linux, Python 3.12, GNU C++20, CMake and Ninja, and empty build and arm directories. Allow room for the build, four temporary clones and at least 3 GiB free before starting each validation. The guest used `/sys/block/vda/stat`, 4 KiB pages, 8 MiB read-ahead, cgroup v2, 16 GiB of memory and a four-CPU quota. The 8 GiB ballast is specific to this host. A different device or memory limit needs its own provenance, checks and schedule. Leave system settings unchanged.

```sh
mkdir -p home tmp lab/scans/results/{build,tests}
source lab/fifo/src/env.sh
git -C bitcoin worktree add --detach ../pages-core f1a8c07a0728a37819f29d5d2fd3d856e948f981
bash lab/scans/src/build.sh pmaster >lab/scans/results/build/pmaster.log 2>&1
for arm in ppoint sroll slead sgrow; do
    git -C pages-core switch "research/$arm"
    bash lab/scans/src/build.sh "$arm" >"lab/scans/results/build/$arm.log" 2>&1
done
bash lab/scans/src/regression.sh slead sroll sgrow
for d in steady pages; do
    python3 lab/src/manifest.py "data/$d" >"lab/scans/results/$d-before.log"
done
bash lab/scans/src/series.sh
RESTORED_GROW=1 bash lab/scans/src/post.sh
python3 lab/scans/src/check.py
python3 lab/scans/src/summary.py
python3 lab/scans/src/tables.py
python3 lab/scans/src/test_records.py
python3 lab/scans/src/viewer.py
node lab/scans/src/test_viewer.cjs
```

The restored bundle already contains the Grow commit. Setting RESTORED_GROW skips its creation in post.sh. The original incremental build used [variants.sh](../src/variants.sh) to create the experimental commits from the checked-out Precise tree. Restoring the bundle instead preserves exact IDs. Executable hashes can depend on compiler, build paths and generated version strings. Keep any new cohort's build ledger and environment separate. The original digests and archived test logs describe the original run only.

Native timers are serial. Turn off any other workloads you control during the series. `bash lab/scans/src/series.sh second` selects just one named group. If all four stopped states of a validation group exist but hashing was interrupted, the inherited [batch verifier](../../pages/src/run_batchcheck.py) can resume the stopped private clones. For example, from the common directory with the environment sourced, run `python3 lab/pages/src/run_batchcheck.py data/pages stock/bin/bitcoind lab/scans/results/replays/first-*` for the first group alone. The pressure groups use `data/steady`. The verifier frees the temporary clones after checking their endpoints. It never modifies the closed bases. The independent read-only RPC groups have no pending clones. `python3 lab/scans/src/check.py --partial` checks completed records during a series. A partial inventory cannot pass the final audit.

`post.sh` runs the focused correctness checks, builds the diagnostic executable, runs the controlled table walks and isolated seek probes, runs a new four-arm 144-block group, replays the instrumented sessions, rehashes both fixtures and runs interrupted-write recovery on throwaway regtest nodes. The standalone tests should be rerun only in a separate measurement directory or with distinct output paths. The full [archive builder](../src/package.sh) requires a clean committed lab and a sealed `SHA256SUMS` file. It verifies the extracted results and clones the embedded lab bundle before creating an external checksum.
