# Reproduce the evidence

## Offline

Extract the archive into a writable folder. From the directory containing `lab`, run the following with Bash, GNU utilities, Git and Python 3.12. The Node.js command exercises the viewer without a browser. Leave Python assertions enabled.

```sh
bash lab/stride/src/verify.sh
node lab/stride/src/test_viewer.cjs
git clone -b research/stride stride-lab.bundle restored-lab
```

The checks include the earlier studies and regenerate the aggregate tables. To rerun the range model with a C++20 compiler, use `python3 lab/stride/src/windows.py`. Recheck the manifest after generation with `(cd lab/stride && sha256sum --quiet -c SHA256SUMS)`.

## Rebuild

Keep the sealed copy apart from working results. Use a fresh checkout of Bitcoin Core that contains commit `8e69dc824e5c0a3e4ef88056c21e753454676cb2`. From the parent of the checkout run these commands.

```sh
git -C pages-core bundle verify ../lab/stride/patches/stride.bundle
git -C pages-core fetch ../lab/stride/patches/stride.bundle 'refs/heads/research/*:refs/heads/research/*'
git -C pages-core switch --detach 8e69dc824e5c0a3e4ef88056c21e753454676cb2
mkdir -p tmp home stride
source lab/fifo/src/env.sh
bash lab/stride/src/node.sh vmaster
for arm in vpoint vorder vgroup s64; do
    git -C pages-core switch "research/$arm"
    bash lab/stride/src/node.sh "$arm"
done
bash lab/stride/src/suites.sh s64
bash lab/stride/src/extra.sh s64
bash lab/stride/src/probe.sh
python3 lab/stride/src/frames.py
```

Redirect the node script's stdout and stderr to `lab/stride/results/build/ARM.log` for each ARM in an experimental copy. Use the same for `s64-extra.log` in the tests directory. The native source audit `builds.py` requires a clone `refs70` with the PR 70 object and a separate unmodified `stock/bin/bitcoind`. `restore_source.py` tests restoring all parent trees from a shallow checkout. For a simple code review the [cumulative patch](../patches/s64-master.patch) applies directly to the pinned master. The [two-line production change](../patches/s64-group.patch) applies to Group 32 only.

## Mainnet measurements

Use the [previous setup](../../validation/docs/reproduce.md) for dependencies, closed chainstate, raw blocks and QA assets. This study reuses the verified `data/steady` fixture. Recreating a UTXO commitment may yield different physical files. This archive contains digests and run records and omits the raw blockchain, chainstate, wallets and compiled programs. The pressure test requires an additional 8 GiB. The original environment used a 16 GiB quota and device `vda` with 4 KiB pages. Adapt environment checks for a different system and record any differences.

In a separate working copy with an empty `lab/stride/results/replays`, the same original data and sufficient space for three private clones, use the following from the parent of `lab`. Do not run other disk-intensive work alongside the measurements.

```sh
source lab/fifo/src/env.sh
study=lab/stride
python3 lab/src/manifest.py data/steady >"$study/results/fixture-before.log"
python3 "$study/src/claims.py"
python3 "$study/src/builds.py"
python3 "$study/src/restore_source.py" >"$study/results/build/restored.log"
bash "$study/src/series.sh" >stride/series.log 2>&1
for task in check summary periods density model_check tables viewer; do
    python3 "$study/src/$task.py"
done
```

Each group runs its nodes serially. The existing [stock reader](../../pages/src/run_batchcheck.py) restarts stopped private clones outside all clocks and checks the full serialized hash, tip, height, total amount and UTXO count. If interrupted, review `data/steady/pending` and the last saved state before resuming. Preserve all previous records separately. Timing, ordering and host load vary between runs.
