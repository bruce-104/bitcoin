# Reproduce or resume

## Offline audit

Start in a writable extracted copy at the parent of `lab/`. The archive contains results, patches, two kinds of Git bundle and the programs that produced the evidence. It excludes the blockchain, snapshot, wallets and executables. Bash, GNU coreutils and Python 3.11 or newer on Linux are sufficient for the evidence audit.

```bash
bash lab/fifo/src/verify.sh
```

The script checks SHA-256 at the beginning and end. It includes the previous studies, verifies the new run order and build identities, checks all counter deltas, tips, query digests, UTXO commitments, work logs and per-file page masks, and regenerates the ledgers, comparison tables and offline viewer. Those checks cannot establish properties of the unseen storage hardware. The interactive report needs no network. These optional commands test its selectors with Node.js and rebuild the trace simulation with a C++20 compiler on a little-endian machine.

```bash
node lab/fifo/src/test_explorer.cjs
python3 lab/fifo/src/holes.py
bash lab/fifo/src/verify.sh
```

`fifo-lab.bundle` in the ZIP contains the entire lab history. Use `git clone -b research/fifo fifo-lab.bundle restored-lab` to inspect it. The working directories on the research VM are `/workspace/work/lab` and `/workspace/work/bitcoin`.

## Source

The [Bitcoin Git bundle](../patches/fifo.bundle) needs the [pinned parent](https://github.com/bitcoin/bitcoin/commit/9cbb313207efe4cb5a72134e82daa72c2477633a) and its history. It contains the exact PR 70 import, two earlier scheduling branches, the delayed control and the five new builds. Inspect it in a clean local Bitcoin clone.

```bash
git -C bitcoin bundle verify ../lab/fifo/patches/fifo.bundle
git -C bitcoin fetch ../lab/fifo/patches/fifo.bundle 'refs/heads/research/*:refs/heads/research/*'
git -C bitcoin diff research/leveldb-point research/fifo12
git -C bitcoin diff research/fifo12 research/fifo12defer
git -C bitcoin diff research/fifo12defer research/fifo12tidy
```

Each `-master.patch` is standalone against the pinned parent, including [will's precise prefetch and tests](https://github.com/bitcoin-core/leveldb-subtree/pull/70). Pick one. Shorter patches and mailboxes are relative to the listed [parent](../results/builds.csv). `fifo12` is based on `point`. The serial, 48-input and delayed variants are children of `fifo12`. The warning fix follows the delayed branch. `tidy.patch` is also used to reproduce the compiler diagnostic. No change has been published. Treat these as experiments for disposable data.

## Repeat the experiment

[Original setup](../../docs/reproduce.md) describes the source tree, toolchain, submodules, QA dependencies, block files and snapshot. Reconstruct or reuse the same settled and closed fixture, including block index state. An identical logical UTXO set can have a different table layout. The [manifest](../../results/steady-fixture.json) and hashes identify the layout actually measured. Use a disposable host with room for the base, four private clones, builds, tests and logs. The 8 GiB pressure condition needs adequate headroom on a guest like the 16 GiB VM used here. Never point the lab at an operating node.

Use a separate working copy with fresh result paths. The archived IDs are reserved by existing records. Preserve `results/tests/qa.txt` and supply the matching unit test asset. Prepare a configured release build at `build/` and create `tmp/` and `home/`. On a fresh Bitcoin clone with no saved binaries or earlier fetch of the branches, the rebuild driver fetches the bundled refs itself. Commands run from the parent of `lab` and `bitcoin`.

```bash
source lab/fifo/src/env.sh
bash "$project/src/rebuild.sh"
python3 lab/src/manifest.py data/steady
python3 "$project/src/probe.py" fifo12 fifoserial fifo48 fifo12defer fifo12tidy
bash "$project/src/suites.sh" fifo12
bash "$project/src/suites.sh" fifo12defer
python3 "$project/src/check_reset.py"
bash "$project/src/diagnostics.sh"
bash "$project/src/suites.sh" fifo12tidy
python3 "$project/src/bad_coin.py"
bash "$project/src/crash.sh"
bash "$project/src/series.sh"
python3 lab/src/manifest.py data/steady
```

The [series](../src/series.sh) records the actual timed order. Each tag can be run separately, for example `bash lab/fifo/src/series.sh sustained`. The diagnostic sanitizer build uses GCC, ASan, UBSan and libzstd. `bad_coin.py` and `crash.sh` use only fresh, isolated regtest directories. The local [build audit](../src/check-builds.sh) additionally needs the `refs70` checkout, matching saved binaries and archives. It applies each patch to a temporary Git index and checks the resulting tree. Independent runs can have different source paths, executable digests, log identifiers and guest counters. The sealed checksums apply to the archived observations.

For an extra matched pair on the existing research host, use new tags in a separate copy. The following example collects validation and a subsequent full scan on each live process.

```bash
source lab/fifo/src/env.sh
python3 "$project/src/trials.py" fresh1 replay latest point fifo12 fifo12defer --threads --scan-after yes
python3 "$project/src/trials.py" fresh2 replay fifo12defer fifo12 point latest --threads --scan-after yes
```

Only one experiment group should use the fixture at once. The harness locks it, prepares the source pages per file and finishes the stock checks for each group. If a stopped group is interrupted before its stock check, inspect `data/steady/pending` and the saved `state.json` files. When no timer or node is active, [batchcheck.py](../../src/batchcheck.py) accepts the data root, stock daemon and corresponding result directories. It removes only verified private clones. A missing endpoint or incomplete timer provides no usable comparison.
