# Reproducing the grouped descriptor experiment

## Offline

Extract the archive into a writable folder. Use Bash, GNU utilities, Git and Python 3.12 with assertions enabled. Node.js is optional for testing the interactive viewer. From the directory containing `lab`, run the following.

```sh
bash lab/vector/src/verify.sh
node lab/vector/src/test_viewer.cjs
git clone -b research/vector vector-lab.bundle restored-lab
```

The offline audit includes earlier studies, recalculates all measured deltas, rebuilds summaries and checks the manifest again. It uses only saved records. The recorded test assertions and Linux counters belong to the published run. The raw blockchain, chainstate, wallets, QA data and compiled programs are excluded.

## Rebuild from the Bitcoin Core bundle

Use a fresh working copy of the lab with a separate Git checkout `pages-core` containing [8e69dc82](https://github.com/bitcoin/bitcoin/commit/8e69dc824e5c0a3e4ef88056c21e753454676cb2). See the [prior build guide](../../validation/docs/reproduce.md) for the C++20 toolchain, CMake, Ninja, Core dependencies, functional test environment, QA and mainnet data requirements. The source check also uses `refs70` with the subtree PR revision. Preserve the original sealed results separately. Keep the output directories for the individual binaries empty.

```sh
git -C pages-core bundle verify ../lab/vector/patches/vector.bundle
git -C pages-core fetch ../lab/vector/patches/vector.bundle 'refs/heads/research/*:refs/heads/research/*'
git -C pages-core switch --detach 8e69dc824e5c0a3e4ef88056c21e753454676cb2
mkdir -p tmp home vector
source lab/fifo/src/env.sh
study=lab/vector
bash "$study/src/node.sh" vmaster >"$study/results/build/vmaster.log" 2>&1
for arm in vpoint vorder vgroup vfile; do
    git -C pages-core switch "research/$arm"
    bash "$study/src/node.sh" "$arm" >"$study/results/build/$arm.log" 2>&1
done
bash "$study/src/suites.sh" vfile
bash "$study/src/extra.sh" vfile >"$study/results/tests/vfile-extra.log" 2>&1
bash "$study/src/probe.sh"
python3 "$study/src/builds.py"
python3 "$study/src/restore_source.py" >"$study/results/build/restored.log"
```

Run the two functional suites sequentially because independent runners can select the same RPC port. The [rerun script](../src/repeat.sh) does this for the functional tests alone. A new unit run can produce a different assertion count. Check the test outcomes directly. The saved [test-record audit](../src/test_records.py) intentionally checks the exact counts in this archive. The [cumulative patch](../patches/vfile-master.patch) applies to the pinned upstream parent. The [incremental patch](../patches/vfile-group.patch) requires Group 32. The separate [initial bundle](../results/initial/initial.bundle) contains the discarded first implementation and its [test failure](../results/initial/vfd-leveldb.log).

## Rerun measurements

Use a closed, verified `data/steady` with raw blocks and an independent `stock/bin/bitcoind`. The earlier [fixture recipe](../../README.md) and [previous instructions](../../validation/docs/reproduce.md) describe setup. The original fixture file layout affects readings even with an identical commitment. Report any changes. This runner assumes a 4 KiB page size, guest device `vda` and 8 MiB guest read-ahead. Record the actual settings on a different host and adapt the checks for it. Do not change system settings to match this VM. Leave space for three private nodes at a time. The last two groups use an external 8 GiB allocation on a 16 GiB VM.

Move earlier results to a separate copy first. Use empty `lab/vector/results/trace` and `lab/vector/results/replays` directories. Run these commands serially with no other benchmarking underway.

```sh
source lab/fifo/src/env.sh
study=lab/vector
python3 lab/src/manifest.py data/steady >"$study/results/fixture-before.log"
python3 "$study/src/trace.py" >vector/trace.log
bash "$study/src/series.sh" >vector/series.log 2>&1
python3 "$study/src/trace.py" --repeat >vector/repeat.log
python3 lab/src/manifest.py data/steady >"$study/results/fixture-final.log"
cmp "$study/results/fixture-before.log" "$study/results/fixture-final.log"
for step in check summary periods trace_check tables viewer; do
    python3 "$study/src/$step.py"
done
```

The file reader does not open a database. It links the saved native archive, reads the existing [offset trace](../../pointcost/docs/trace.md) and maps the immutable source tables. The full node runner creates private clones and saves logs, counters, page masks and result JSON. The [stock restart reader](../../pages/src/run_batchcheck.py) checks each clone outside the timed intervals. Inspect any interrupted clone and its saved state before resuming. The original closed state remains separate.
