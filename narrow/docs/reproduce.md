# Reproduce the investigation

## Audit without a running node

Start from the extracted archive in a writable directory. Compare its outer SHA-256 separately. Use Bash, GNU utilities, Git and Python 3.12 or newer with assertions enabled. The optional JavaScript check also requires Node. No network, emulation, chainstate or node binary is required for the audit.

```sh
bash lab/narrow/src/verify.sh
node lab/narrow/src/test_viewer.cjs
git clone -b research/narrow narrow-lab.bundle restored-lab
```

The audit checks sealed files, verifies earlier studies recursively, checks test summaries and trial completeness, and regenerates the tables, model, cache analysis, comparisons and offline viewer. It compares saved UTXO commitments. Computing them again requires the block data and closed state. Hashes detect inconsistencies relative to the supplied records. They cannot independently authenticate their origin.

## Recover the local Bitcoin branches

Use a local Core clone containing the pinned master object with no conflicting branch names. The standalone [Precise](../patches/npoint-master.patch) and [Suffix](../patches/ntail-master.patch) diffs apply to that master. The [incremental patch](../patches/ntail-point.patch) applies to Precise. The small source bundle restores the two exact commits.

```sh
git -C bitcoin bundle verify ../lab/narrow/patches/narrow.bundle
git -C bitcoin fetch ../lab/narrow/patches/narrow.bundle 'refs/heads/research/*:refs/heads/research/*'
git -C bitcoin diff --check research/npoint research/ntail
git -C bitcoin diff research/npoint research/ntail
```

## New measurements

Use a fresh copy of the archive and keep the sealed results elsewhere. The scripts refuse reused output directories. Commands assume the parent of `lab`, a Core clone `bitcoin` with the restored refs, a LevelDB subtree clone `refs70` containing the pinned PR commit and an idle verified `data/steady` fixture. The private worktree and build directories must be new. The original [provisioning guide](../../README.md) and [ordered study setup](../../fifo/docs/reproduce.md) describe the separate `stock` restart reader, QA data, Python dependencies and mainnet checkpoint. A fresh snapshot import may be semantically identical with different SST bytes or offsets. The archived trace can only be used on the matching file layout. A different layout needs a new manifest, capture, selection and reference products. No wallet data, raw mainnet tables, downloaded executables or raw blocks are packaged.

The native tests use Linux with 4 KiB pages, a 16 GiB cgroup, one vda device, a four-core CPU allocation and the recorded unmodified 8 MiB queue setting. Verify free memory and disk headroom first. The pressure group holds an extra 8 GiB. The harness checks its limit. Keep all other benchmarks and scans idle. The strict offline audit is specific to this configuration. On a different machine record the actual device and adapt checks for that machine rather than changing its system settings.

```sh
mkdir -p home tmp narrow/{repo,pkgs}
source lab/fifo/src/env.sh
study="$PWD/lab/narrow"
mv "$study/results" "$study/archived-results"
mkdir -p "$study/results"/{build,tests}
cp "$study/archived-results/debian.json" "$study/results/"
git -C bitcoin worktree add --detach ../pages-core 7089f549fc8a2d5cecc37e69ce5777e4dabf061a
for name in nmaster npoint ntail; do
    if [ "$name" != nmaster ]; then
        git -C pages-core switch "research/$name"
    fi
    bash "$study/src/node.sh" "$name" >"$study/results/build/$name.log" 2>&1
done
python3 "$study/src/builds.py"
python3 "$study/src/restore_source.py" >"$study/results/build/restored.log"
bash "$study/src/suites.sh" ntail
bash "$study/src/extra.sh" ntail >"$study/results/tests/ntail-extra.log" 2>&1
bash "$study/src/bounds.sh"
python3 lab/src/manifest.py data/steady >"$study/results/fixture-before.log"
cmp "$study/results/fixture-before.log" "$study/archived-results/fixture-before.log"
```

The original [branch creation script](../src/variants.sh) records how the patches were authored locally. For a rerun use the pinned bundle as above to retain the original commit IDs. No Git push is needed.

## Table sensitivity runs

The [package extractor](../src/get.py) expects Debian’s archive keyring, sqv, dpkg-deb, curl and the signed trixie package index. The [package ledger](../results/debian.json) pins versions, paths and SHA-256 hashes. Use the matching archived signed index if the current mirror has changed. The [environment log](../results/environment.log) has the two index hashes. The extractor verifies the signed release and package checksums before local extraction. It does not install system packages. The comparison also requires GNU C++20 static linking, the built Core libraries and Linux user-mode access to ordinary files. No root or KVM is needed.

```sh
(
    cd narrow
    curl -fSL https://deb.debian.org/debian/dists/trixie/InRelease -o repo/InRelease
    curl -fSL https://deb.debian.org/debian/dists/trixie/main/binary-amd64/Packages.xz -o repo/Packages.xz
    python3 ../lab/narrow/src/get.py
)
python3 "$study/src/image.py"
bash "$study/src/build.sh" nmaster npoint ntail
ln -s nmaster pmaster
ln -s npoint ppoint
bash "$study/src/build.sh" pmaster ppoint
python3 "$study/src/guest.py"
python3 "$study/src/run.py" base pmaster ppoint
bash "$study/src/execute.sh"
```

The last two control names are aliases for the byte-identical libraries in a fresh workspace. The original pilot used the previous build artifacts. Omit the symlinks when those artifacts and their commits are already present. Building a new ext4 image changes filesystem metadata and its SHA-256. Each run records and verifies its own image and query file. The script consumes only its verified temporary copied files and image after successful table checks. Guest boot timeout was reduced to 150 seconds after the interrupted trial. A slower host may need a longer timeout. Preserve incomplete logs separately before rerunning a whole boot.

The final command also runs [the serial native schedule](../src/series.sh) and checks the fixture again. To run only the native measurements on a prepared fixture, call `bash lab/narrow/src/series.sh` in place of the table steps, then repeat the manifest command into `fixture-after.log` and compare with the before file. In either case use `python3 lab/narrow/src/check.py`, `python3 lab/narrow/src/summary.py` and `python3 lab/narrow/src/tables.py` to rebuild the native records. The complete offline seal applies only to the shipped evidence.

For the additional shutdown audit, run `bash lab/narrow/src/restart.sh first` and later `bash lab/narrow/src/restart.sh second` in another shell during each matching independent stock hash, about 25 seconds after the last CPU line of the respective long group. The script captures the LevelDB log prefix while the private clones still exist. It was added after the first group showed unequal database growth. The excerpts capture restart work observed up to sampling, which may omit later compactions. The offline audit separates the verifier portion by checking its prefix against the original compressed log.
