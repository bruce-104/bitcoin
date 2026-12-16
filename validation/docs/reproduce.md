# Restore and rerun

## Check the archived evidence

Use a writable copy of the extracted ZIP. The offline check requires Bash, GNU tools, Git and Python 3.12 with assertions enabled. Node is only needed for exercising the interactive controls. No node, data download or blockchain files are required for these commands.

```sh
bash lab/validation/src/verify.sh
node lab/validation/src/test_viewer.cjs
git clone -b research/validation validation-lab.bundle restored-lab
```

This rechecks the earlier studies, verifies digests, recomputes phase deltas and ordered tip lists from saved records, checks reference UTXO commitments, reconstructs the statistical summaries, re-renders the report and checks local links. An offline audit verifies consistency of the archived observations. It cannot independently establish their origin or recompute chainstate hashes from the original UTXOs. Compare the outer SHA-256 separately.

## Restore Core sources

In the parent of `lab`, use a clean Bitcoin Core clone named `bitcoin` containing master object `8e69dc824e5c0a3e4ef88056c21e753454676cb2` and no conflicting local branches.

```sh
git -C bitcoin bundle verify ../lab/validation/patches/validation.bundle
git -C bitcoin fetch ../lab/validation/patches/validation.bundle 'refs/heads/research/*:refs/heads/research/*'
git -C bitcoin diff --stat research/vorder research/vgroup
git -C bitcoin diff --check 8e69dc824e5c0a3e4ef88056c21e753454676cb2 research/vgroup
```

The [small source bundle](../patches/validation.bundle) contains all three research tips. For a single build, the cumulative [Precise](../patches/vpoint-master.patch), [Ordered 12](../patches/vorder-master.patch) or [Group 32](../patches/vgroup-master.patch) diff applies to that exact master. [The incremental patch](../patches/vgroup-order.patch) instead applies to Ordered 12. The original [baseline script](../src/baseline.sh) and [group script](../src/group.sh) record how the local commits were created. Use restored refs to keep the original commit IDs.

## Prepare a new series

Preserve the sealed results separately. Use a new workspace with a matching closed `data/steady` mainnet fixture, raw blocks, `stock/bin/bitcoind` as an independent restart reader, a clone `refs70` containing LevelDB subtree PR 70 at `f1fa37152556c29802428942ad4c3ab240009844`, and the QA assets checked by [the original QA ledger](../../fifo/results/tests/qa.txt). The [first study](../../README.md) and [previous setup](../../fifo/docs/reproduce.md) document the data import. The ZIP omits raw chainstate, mainnet blocks, wallet files and compiled programs. A new import can have a different on-disk file layout despite an identical chainstate commitment. Compare on a common closed state and update fixture checks explicitly for a different layout.

Use a dedicated Linux machine with C++20, CMake, Ninja, Core’s dependencies, zstd development files for the standalone probe, Python and the functional-test packages. The current checker expects 4 KiB pages, device vda and the original queue and fixture measurements. Record new settings and adapt the comparison if the machine differs. No host storage tuning is required. The pressure group allocates 8 GiB outside Core and checks the remaining memory limit. Allow space for all builds plus four private clones. Keep the input directory idle. From the parent of `lab`, in a fresh working copy with the branches restored, run the following.

```sh
mkdir -p home tmp validation
source lab/fifo/src/env.sh
study="$PWD/lab/validation"
mv "$study/results" "$study/original-results"
mkdir -p "$study/results"/{build,tests}
git -C bitcoin worktree add --detach ../pages-core 8e69dc824e5c0a3e4ef88056c21e753454676cb2
for name in vmaster vpoint vorder vgroup; do
    if [ "$name" != vmaster ]; then
        git -C pages-core switch "research/$name"
    fi
    bash "$study/src/node.sh" "$name" >"$study/results/build/$name.log" 2>&1
done
python3 "$study/src/frames.py" >"$study/results/build/frames.log"
bash "$study/src/suites.sh" vgroup
bash "$study/src/extra.sh" vgroup >"$study/results/tests/vgroup-extra.log" 2>&1
bash "$study/src/probe.sh"
bash "$study/src/sanitized.sh" >"$study/results/tests/sanitized.log" 2>&1
python3 lab/src/manifest.py data/steady >"$study/results/fixture-before.log"
cmp "$study/results/fixture-before.log" "$study/original-results/fixture-before.log"
bash "$study/src/start.sh" >validation/series.log 2>&1
bash "$study/src/script_threads.sh" >>validation/series.log 2>&1
for name in check summary periods tables viewer; do
    python3 "$study/src/$name.py"
done
node "$study/src/test_viewer.cjs"
```

The [main series](../src/series.sh) stages a fresh clone for each trial, then reopens all four endpoints using the stock binary between groups. The [last two groups](../src/script_threads.sh) hold the original eight lookup workers fixed with the higher script setting. The driver refuses to start over pending clones. On an interrupted run preserve those states and their logs for verification. Do not run two schedules concurrently. The new measurements need their own environment record, test totals and checksum manifest.
