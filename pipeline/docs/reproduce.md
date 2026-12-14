# Verify, rerun or continue

The offline package includes the source changes, Git history and measurement records. It does not include executables, the blockchain, the snapshot or a wallet. The charts are self-contained. Open [report.html](../report.html) after extracting, or read the CSV files directly.

## Offline checks

In a writable extracted copy with Python 3.11 or newer, Bash and GNU coreutils, run the following from the parent of `lab/`.

```bash
bash lab/pipeline/src/verify.sh
```

This verifies the earlier cohorts as well. It checks SHA-256 before and after reconstructing the new tables and interactive report. It checks the node binary, input, arguments and cache conditions for each run against the recorded identities, recomputes process and guest deltas, verifies complete validation tip sequences and restart commitments, and requires the recorded test results. The digests protect against accidental change when the source of the package is trusted. They do not certify a storage device or reexecute the tests.

The optional selector test uses Node.js with a minimal DOM stub. The separate model requires a little-endian C++20 host and compiler. Both can run without any node binaries or chain data.

```bash
node lab/pipeline/src/test_explorer.cjs
python3 lab/pipeline/src/ranges.py
bash lab/pipeline/src/verify.sh
```

## Source and active lab

The attached working trees are `lab` and `bitcoin` beneath `/workspace/work`. Keep the source and the measured binaries distinct. The active lab branch is `research/point-pipeline`. The [small Bitcoin bundle](../patches/point-pipeline.bundle) requires master at commit 9cbb313207efe4cb5a72134e82daa72c2477633a. On a clean clone containing that parent use the following commands to inspect the branches.

```bash
git -C bitcoin bundle verify ../lab/pipeline/patches/point-pipeline.bundle
git -C bitcoin fetch ../lab/pipeline/patches/point-pipeline.bundle 'refs/heads/research/*:refs/heads/research/*'
git -C bitcoin diff research/leveldb-point research/pipeline12
git -C bitcoin diff research/pipeline12 research/pipeline12defer
git -C bitcoin diff research/leveldb-point research/tighttail
```

Individual patch and mbox files are relative to `research/leveldb-point`. The two patches with a `-master` suffix include the precise import. They are alternatives. The active research code should not be put on a production node. The original upstream implementation and test changes belong to [will's LevelDB proposal](https://github.com/bitcoin-core/leveldb-subtree/pull/70).

In the existing benchmark checkout with private data, use the following non-measuring checks while the node is stopped. The local checker uses the separate `refs70` checkout, saved executables and archives, the current build, temporary Git indexes and the pinned upstream source.

```bash
source lab/pipeline/src/env.sh
bash "$project/src/check-builds.sh"
python3 lab/src/manifest.py data/steady
```

## Independent reproduction

See [original data preparation](../../docs/reproduce.md) for the historical source and the verified fixture. Prepare the same directory layout, toolchain, submodules, release configuration in `build/`, QA asset and data in an independent workspace with enough disk and memory headroom. An AssumeUTXO snapshot is insufficient on its own. The baseline is the same settled, closed node and database file layout including block index data. The 8 GiB pressure allocation is for a disposable 16 GiB guest with sufficient headroom. Never point the harness at an operating node. No system-wide cache reset or read-ahead change is needed.

Use the source bundle in a fresh Bitcoin clone before creating any research refs or saved binaries. The rebuild script performs the fetch itself. Use a fresh results directory for a rerun, leaving the sealed archived cohort unchanged. The replay driver refuses to reuse a run identifier. The saved checksums and expected orders are for this exact cohort. Independent timings and build digests will differ.

```bash
source lab/pipeline/src/env.sh
bash "$project/src/rebuild.sh"
python3 "$project/src/test_window.py"
python3 "$project/src/test_tail.py"
for arm in pipeline4 pipeline12 pipeline12defer
do
    "$arm/bin/test_bitcoin" --run_test=coinsviewoverlay_tests --report_level=short --color_output=no
done
bash "$project/src/suites.sh" pipeline12
bash "$project/src/suites.sh" pipeline12defer
python3 "$project/src/frames.py"
bash "$project/src/replay-series.sh"
bash "$project/src/pressure.sh"
bash "$project/src/queries.sh"
bash "$project/src/compare-delay.sh"
bash "$project/src/crash.sh"
```

Retain the recorded QA checksum in the new results/tests directory. The suite scripts require the QA file identified by [qa.txt](../results/tests/qa.txt) and a standalone LevelDB test build with its dependencies. They compare saved binaries with the freshly linked variants. The regression script now places its framework cache in the private test directory. The original run used the default cache in the local test tree. The targeted aggregate unit tests are independent of the wrapper tests. The latter alone inject advice failures. `tails.py` and `join.py` can regenerate specific diffs from the recorded sources. The bundle preserves the exact commits.

For a shorter new study, run the following commands in a separate working copy from the common parent. Each group finishes the stock restart checks before returning. The driver uses the previous verified protocols and captures optional task counters at the two boundaries.

```bash
source lab/pipeline/src/env.sh
python3 "$project/src/trials.py" forward1 replay latest point pipeline12defer --threads
python3 "$project/src/trials.py" reverse1 replay pipeline12defer point latest --threads
```

If the interpreter is interrupted after clean shutdown but before the stock batch check completes, inspect `data/steady/pending` and the recorded state files. After confirming that no trial is running, use [batchcheck.py](../../src/batchcheck.py) with the data directory, stock binary and corresponding result directories. That verifier removes only verified, private trial clones. An incomplete timer, missing input or mismatched endpoint is not a successful measurement.
