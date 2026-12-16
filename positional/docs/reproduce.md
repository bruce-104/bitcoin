# Reproduce or resume

## Offline audit

Extract into a writable directory and work from the parent of `lab/`. The evidence checks use Bash, Python 3.11 or later and GNU coreutils. Node.js is only needed for the optional script test of the offline viewer.

```sh
bash lab/positional/src/verify.sh
node lab/positional/src/test_viewer.cjs
```

This verifies the source and result manifest, audits the earlier studies, and rederives the summaries and report from the saved records. The raw JSON, compressed logs and snapshot commitments are included. Replaying the chain and computing new UTXO hashes requires local block data. An offline check cannot authenticate the origin of an archive on its own. Compare the outer checksum separately.

## Source history

The ZIP includes a standalone lab Git bundle. The small [Bitcoin source bundle](../patches/positional.bundle) depends on the upstream object named below. Use a fresh clone of Bitcoin Core with the required object available and no conflicting local research branches.

```sh
git clone -b research/positional positional-lab.bundle restored-lab
git -C bitcoin bundle verify ../lab/positional/patches/positional.bundle
git -C bitcoin fetch ../lab/positional/patches/positional.bundle 'refs/heads/research/*:refs/heads/research/*'
git -C bitcoin diff --stat research/ppoint research/rcopy
git -C bitcoin diff research/rcopy research/rkeep
```

The [Precise](../patches/ppoint-master.patch), [Copy](../patches/rcopy-master.patch) and [Keep](../patches/rkeep-master.patch) cumulative diffs each apply directly to the pinned master. The two `-precise.patch` files apply directly on top of the PR tree. The [one-line diff](../patches/rkeep.patch) requires Copy. The [build checks](../src/builds.py) apply each patch in a temporary Git index and compare the resulting tree. The [restoration test](../src/restore_source.py) fetches the three branch tips with only the pinned upstream commit available locally. The rejected pilot and its own small Git bundle are retained under [results/pilot](../results/pilot).

## Rerun in a new workspace

Preserve the archived checksums and existing evidence in a separate local copy. Use a clean output location for `lab/positional/results`. Keep all earlier studies intact. The scripts refuse to reuse existing trial directories. The ZIP omits executables, wallets, chainstates and raw blocks.

Use the [initial provisioning notes](../../README.md), [ordered study](../../fifo/docs/reproduce.md) and [later checkpoint setup](../../pages/docs/reproduce.md) for the two fixtures in `data/steady` and `data/pages`. Also prepare the independent `stock` restart reader, `qa` test data, the original Bitcoin functional framework in `bitcoin/` and the pinned PR 70 tree in `refs70/`. None of this needs the prior personal Library archive. The record checks are specific to these fixtures, Linux with 4 KiB pages, the guest device and the recorded settings. A new import may have the same UTXO hash and a different layout. Record its own manifest, page masks and matched comparisons. Never overwrite the closed states.

The following commands assume the restored Bitcoin refs, a new worktree, clean build directories, GNU C++20, OpenSSL development files for the optional subset test, Python 3.12, CMake, Ninja, the upstream Core dependencies and enough space for mutable clones. Both source fixtures must be idle. Use a dedicated host for timed trials. Verify memory headroom before the anonymous pressure test. Do not change the host kernel or storage settings to match this guest.

```sh
mkdir -p home tmp lab/positional/results/{build,tests}
source lab/fifo/src/env.sh
study="$PWD/lab/positional"
git -C bitcoin worktree add --detach ../pages-core f1a8c07a0728a37819f29d5d2fd3d856e948f981
bash "$study/src/build.sh" pmaster >"$study/results/build/pmaster.log" 2>&1
for arm in ppoint rcopy rkeep; do
    git -C pages-core switch "research/$arm"
    bash "$study/src/build.sh" "$arm" >"$study/results/build/$arm.log" 2>&1
done
bash "$study/src/regression.sh" rkeep rcopy
bash "$study/src/faults.sh" >"$study/results/tests/faults.log"
bash "$study/src/portable.sh" >"$study/results/tests/portable.log"
for d in steady pages; do
    python3 lab/src/manifest.py "data/$d" >"$study/results/$d-before.log"
done
bash "$study/src/series.sh"
bash "$study/src/post.sh"
bash "$study/src/capacity.sh"
python3 "$study/src/check_capacity.py"
python3 "$study/src/check.py"
python3 "$study/src/summary.py"
python3 "$study/src/tables.py"
python3 "$study/src/phases.py"
python3 "$study/src/findings.py"
python3 "$study/src/viewer.py"
node "$study/src/test_viewer.cjs"
```

The original study reused the previously verified master and Precise builds. It rebuilt Precise and compared the binary before creating the two children with [variants.sh](../src/variants.sh). The bundle route preserves the exact Git IDs. Build digests may depend on compiler and environment. Only the [archive audit](../src/verify.sh) expects the historical pilot failure. The [suite verifier](../src/test_records.py) checks the corrected builds. The failed pilot is not a runtime dependency.

`series.sh` accepts a group such as `first` or `reverse` to select one cohort. If a run is interrupted, preserve all logs and private states. [run_batchcheck.py](../../pages/src/run_batchcheck.py) accepts the fixture directory, the stock reader and the directories of completed validations with pending state files. It removes private working copies only after the required hashes agree. Never include a source fixture as a result directory. New or incomplete cohorts need new names and their own evidence. [post.sh](../src/post.sh) also accepts `logical`, `layout`, `crash` or `manifest` separately. Its controls and tests run outside the native clocks. The packaged numerical checks and viewer target this archived schedule and exact source trees.
