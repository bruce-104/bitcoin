# Reproduction and continuation

Use a Linux host, an empty working directory and a dedicated, disposable lab datadir. Keep this repository in a child named `lab`. Commands below run in its parent. The Cloud machine uses `/workspace/work` as that parent. Never pass a live node, wallet or unrelated project to these scripts. The benchmark does not need private keys. No system settings, direct peer connections or external submissions are required.

## Resume on this machine

Run `source env.sh`, then `export PYTHONPATH="$PWD/deps/python" HOME="$PWD/home" TMPDIR="$PWD/tmp"`. These paths hold local build tools and test dependencies. Inspect `git -C lab log --oneline`, `git -C bitcoin status -sb`, `ls data/steady/pending` and `df -h .`. The snapshot, block files and closed data directories live in `data/`, outside git. Reuse them when present. Reopening the base itself changes the manifest. Use clones only.

Run `python3 lab/src/audit.py` for the offline consistency check of this project. It needs Python 3.11+ and no mainnet files. It rebuilds `lab/results/runs.csv` from completed trials, checks block order, flags and hash equality, and fails on unfinished state files. It does not validate the unavailable earlier project's archive. Use `python3 lab/src/manifest.py data/steady` with no benchmark active to rehash all starting files. This warms the guest cache. Each trial explicitly conditions it again.

If the instance is lost, the compact project contains the commands, primary input checksums, patches, tests, measured data and source history. The roughly 9.47 GB source snapshot and 11.37 GB of immutable tables are deliberately outside the portable package.

## Fresh build

The tested build used GCC 14.2, Boost 1.83 headers, libevent development files, CMake 3.31.6, Ninja, Python 3.12 and Linux x86-64. Provide the usual upstream build dependencies including pkg-config. Python dependencies were DuckDB 2.0.1 for header assembly and plyvel 1.5.1 for the abort-on-error test. The machine needed under 32 GiB for this initial set. Allow 45 GiB or more for extra builds and deferred checks. Allow at least 16 GiB memory to reproduce the normal-cache cohort. Choose the actual guest block device for counters. The audit of the supplied data explicitly checks this guest's vda and 8192 KiB. For other machines keep results separate and adapt that host check.

```bash
mkdir -p data tmp home qa
export HOME="$PWD/home" TMPDIR="$PWD/tmp" RA_DEVICE=vda
bash lab/src/build.sh
bash lab/src/host.sh
curl -fLSs https://raw.githubusercontent.com/bitcoin-core/qa-assets/eb41c85cca75ac77eebf558bcd4ee0a63c68d4b6/unit_test_data/script_assets_test.json -o qa/script_assets_test.json
sha256sum -c lab/results/tests/qa.txt
DIR_UNIT_TEST_DATA="$PWD/qa" build/bin/test_bitcoin --report_level=short
bash lab/src/functional.sh build
```

The measurement build reuses Ninja's exact object and link flags. Two transformed LevelDB translation units go into a private copy of the static library. The probe is a Linux experiment and requires environment variables supplied by replay.py. Never run it as a personal node. The patch and probe header belong together. No runtime interposer is used. All three arms have the same log flags, loopback transport and validator settings. The meter and random arms use the same binary. Stock comes from an untouched checkout.

## Provision only missing data

```bash
python3 lab/src/headers.py data
python3 lab/src/blocks.py data 288
python3 lab/src/snapshot.py data/utxo.dat
python3 lab/src/prepare.py data build/bin/bitcoind
python3 lab/src/manifest.py data
python3 lab/src/settle.py data build/bin/bitcoind
python3 lab/src/manifest.py data/steady
```

* Header 0 through 927359 comes from the NIP-333 raw header archive. AWS Public Blockchain BTC block partitions supply the remainder. Reconstructed 80-byte headers must link from genesis to the exact 965000 and 966143 block hashes. The file's SHA-256 is in `results/headers.log`. Core independently accepts the headers through `submitheader`. Blocks from Blockstream and mempool.space must match the linked headers. Per-height byte digests, block IDs and transaction counts are in the block manifests. Core validates transactions and scripts on replay with assumevalid disabled.
* The two snapshot mirrors are named in `results/snapshot-sha256.txt`. The downloader rechecks completed ranges on resume. The raw file SHA-256 and the UTXO commitment are distinct. Require a successful stock `loadtxoutset`, which computes the full commitment and compares against `4a8d794337118c0c615b574f817c7306c687584a537184b8d233df42bf477ec2` in chainparams. The trust model is AssumeUTXO. Background validation of the pre-snapshot chain remains incomplete by design.
* In the first session, header submission finished before the snapshot download. An idle RPC connection expired. Core shut down cleanly, then loaded the saved header index on the next launch. Preparation now explicitly closes idle connections. The saved starting fixture was reopened on stock Core to drain pending compactions, shut down, and hashed. The fresh-run LevelDB filenames, metadata, obfuscation and compaction boundaries may vary. Use the same new fixture across all arms and compare its logical commitments. Save its new manifest alongside results for any new cohort.
* Check `data/steady/fixture.json` and the saved raw checksums before comparing. A newly rebuilt fixture must have its own results directory. Do not overwrite the distributed measurements. The default runner refuses to reuse a trial ID.

## Trials

Run only one series at a time. An advisory lock protects the supplied replay and verification routines. Give the system time to finish other I/O. The helper scripts assume the provided layout and no running tests. Repeated experiments need unique tags.

```bash
bash lab/src/series.sh new1 --first 1
bash lab/src/series.sh new2 --first 2
bash lab/src/series.sh newpressure --ballast 8192 --first 2
bash lab/src/series.sh newwarm --conditions warm --variants stock random
bash lab/src/series.sh newlong --blocks 288 --dbs 64 --variants stock random
python3 lab/src/mechanism.py data synthetic-new.jsonl
```

The optional 8192 MiB allocation is touched anonymous memory in the controller before conditioning. Its cost is excluded. No kernel setting changes. Only use it with ample headroom and no unrelated workload. The allocation approximates external memory contention. Other machines may swap, so measure swap and report it. A hot run reads all original table files before launch. A cold run uses per-file `POSIX_FADV_DONTNEED` on closed, synced tables. Both count pages through `mincore` before launch and again after startup. No statement about host cache temperature follows from guest residency.

`--defer` holds only the private replay clones until their full hashes are checked. A stopped trial with a complete state file and an intact directory in `data/steady/pending` can be checked with `python3 lab/src/batchcheck.py data/steady stock/bin/bitcoind lab/results/trials/TRIAL_ID`. Before the native build, replace stock/bin with build/bin. It starts a separate stock process per clone, reads the full UTXO set, compares count, tip, amount and hash and disposes of those private clones only on success. It never deletes the base. At most three verifiers run together. Their scan timings include resource contention and cannot establish a sequential regression bound.

## Native builds and workloads

Avoid Python optimisation flags. These scripts use assertions to reject invalid results. Use a separate checkout for the lab and keep earlier results read-only or archived before a fresh build. The public upstream patch has its original author and commit message. Its subtree commit, the Bitcoin commit built from it, and the stock commit have separate IDs. The application script checks exact tree identities both before and after application.

Run once on the fresh topic branch after the stock and meter builds. The script takes a copy of the pristine binaries into stock/bin **before** performing an incremental rebuild. From this point on, build/bin refers to the candidate. The series runner explicitly prefers the archived stock binaries, including for all restart hashes. Avoid rerunning this step on the already patched checkout.

```bash
bash lab/src/native-pr70.sh
sha256sum stock/bin/bitcoind prefetch/bin/bitcoind prefetch/bin/test_bitcoin > lab/results/native.sha256
bash lab/src/native-tests.sh prefetch
bash lab/src/series.sh compare1 --variants stock random prefetch --native prefetch/bin/bitcoind
bash lab/src/series.sh pressure1 --first 2 --ballast 8192 --variants stock random prefetch --native prefetch/bin/bitcoind
bash lab/src/series.sh extended1 --blocks 288 --variants stock random prefetch --native prefetch/bin/bitcoind
bash lab/src/sustained.sh anothergrid 2 288 prefetch
```

The grid covers six cache settings with a cold and a warm launch. Each pair has its own tag. It skips a complete pair on resume and stops at a partial pair. Use a new prefix and alternate the second argument between 1 and 2 to reverse the order. Only run the grid when all other tests have finished. The full restart hashes cost at least a minute per group on the initial VM. Do not conflate that time with replay.

The read-only script derives real prevouts from subsequent blocks using the upstream functional test parser. It excludes outputs created after the snapshot and chooses a reproducible sample without replacement. It submits 128 batches of 128 gettxout queries with mempool lookup disabled. It verifies the lookup tip, the presence of every coin and equality of the resulting JSON digests. The elapsed time includes the loopback calls, encoding and parsing. The reported microseconds per operation are an amortised cost. Use a fresh clone for each full gettxoutsetinfo scan and compare the recomputed hash with Core's checkpoint.

```bash
python3 lab/src/readonly.py --tag read1 --mode lookup --variants stock random prefetch
python3 lab/src/readonly.py --tag read1 --mode lookup --condition warm --variants prefetch random stock
python3 lab/src/readonly.py --tag check1 --mode scan --variants stock prefetch
python3 lab/src/readonly.py --tag check2 --mode scan --variants prefetch stock
python3 lab/src/audit.py
python3 lab/src/summarize.py
```

For a new independent recreation, initialise a fresh results directory with the new fixture, per-block manifests, activation log and actual binary digests. The saved audit ties each row to the exact starting manifest, the binary list and this VM's queue. Keep the earlier results directory separate. Use the fixed runs.csv for analysis and comparisons.md for differences. A failed hash or a missing verification is a hard stop for using the associated result. A new test on another host needs a separate host record and audit expectations.

## Run sequence for this evidence

The measurement results are preserved under the original tags. For a rerun, use a fresh lab copy and discard none of the saved evidence. The matrix script uses the original tags and requires an empty trial directory. Substituting different tags in the individual series calls is sufficient for a new set on the same fixture.

1. After creating a settled fixture, run `bash lab/src/matrix.sh`. This runs five alternating triplets plus the limited pressure control. The optional pressure control needs the documented 16 GiB guest with suitable headroom. The first exploratory preflight and squeeze pilots are excluded from those primary statistics.
2. Import and build the pinned point-only candidate, preserve its SHA-256 and run the three native comparison commands above. Their saved tags are native, stress and sustained. Use `python3 lab/src/metadata-experiment.py` and `bash lab/src/refine.sh refine 2` for the isolated experiment.
3. For the four-way lookup use `python3 lab/src/readonly.py --tag real --mode lookup --variants stock prefetch metadata random`. Repeat with `--condition warm --variants random metadata prefetch stock` in place of the cold variant list. The first scan used `python3 lab/src/readonly.py --tag single --mode scan --variants stock prefetch metadata`.
4. After the initial tests and `bash lab/src/extra-tests.sh`, the exact sustained matrix command was `bash lab/src/sustained.sh grid 2 288 prefetch`. Its final pair repeats cold 64 MiB. The grid can skip already checked runs. See the instructions above for partial recovery.
5. Once the grid is complete, `bash lab/src/recheck.sh reverse` runs point-only and stock full scans in reverse order and a stock-first 8 GiB pressure triplet. It rehashes the closed starting fixture. A subsequent independent native crash test uses `python3 build/test/functional/test_runner.py -j1 --timeout-factor=4 --tmpdirprefix="$TMPDIR" feature_dbcrash.py`. Do not overlap it with a measured pair.
6. `bash lab/src/verify-builds.sh` checks the two Git trees, patch application, binaries and local input manifests. `bash lab/src/verify-results.sh` checks the portable package and regenerates the tables. For an independent new set of measurements generate a separate checksum file in the new lab. The original package's checksums intentionally identify only its original contents.

To regenerate the tables directly, run each of `src/audit.py`, `src/summarize.py`, `src/overview.py` and `src/io_summary.py` using python3. The scripts use their own location to find results. A SHA-256 list provides an integrity check against inadvertent changes. It is not an external signature. The original node's activation trace and the restart hashes document logical validation. A new reader can independently validate the public sources by recreating the snapshot and mainnet replay.
