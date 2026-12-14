# Native candidates

## Source identity

Bitcoin Core master and the requested historical commit both resolved to `65800c81b1aa85d1e5f4b0a9d515891d38cc1d15`. The independent local topic branch is `research/leveldb-readahead` in the Bitcoin checkout. The lab is a separate repository. Neither of the other two optimisation projects is part of this work. No network publication or contribution has been made.

The first candidate applies will's [bitcoin-core/leveldb-subtree #70](https://github.com/bitcoin-core/leveldb-subtree/pull/70), pinned at `f1fa37152556c29802428942ad4c3ab240009844`. The commit's parent and the starting bundled subtree have identical trees. The build script verifies the new tree after importing the patch into src/leveldb. Git preserves the author's name and original message. The local import is `e629b12820bcf8a4820773abc65c5c0b062c6fb8`. Its committer date is local. A fresh import can produce a different Git ID with the same tree.

| Change relative to master | Production additions | Production deletions | Test additions | Test deletions |
|---|---:|---:|---:|---:|
| Point prefetch from #70 | 34 | 1 | 75 | 3 |
| Point prefetch plus local metadata experiment | 46 | 1 | 75 | 3 |

The exact upstream mbox is in patches/upstream-70.mbox. The same change with Bitcoin paths is in patches/core-pr70.mbox. Only one copy should be applied. The latter can be applied with git am in a fresh checkout of the pinned Core commit. The independent Linux instrumentation is generated separately by src/instrument.py. Its patch and src/probe.h are for the original stock source only.

## Point prefetch

After a table index seek and any Bloom rejection, a decodable block handle supplies the offset and the compressed length plus trailer. A best-effort Prefetch call precedes the usual BlockReader path. On Linux a mapped file aligns the start down to the OS page size and clamps the requested range to the end of the file. It issues POSIX_MADV_WILLNEED. The operating system decides how to act. The default implementation is a no-op for pread, Windows, non-Linux POSIX and other RandomAccessFile implementations.

Iterators skip the data-block hint. The patch does not switch the mapping's read-ahead state. A scan and a point lookup can share a file. There is no link-count dependency, preload library, new option or database path special case. This patch affects mapped LevelDB point reads in other Core stores too. The virtual function changes the C++ interface and vtable. Core builds a bundled library, but standalone binary compatibility would need review. Non-Linux implementations can still pay a dispatch or decoding cost.

The hint does not supply data or successful validation. Reads, checksum verification, block filtering, writes, file sync and recovery stay on the established code path. Errors in the advisory call do not change a read result and are ignored in this candidate. We did not instrument its individual syscall results. The audit of individual mapping targets and return codes applies to the separate MADV_RANDOM experiment. Unit tests supplied by #70 cover point lookup calls, iterator exclusion and mapped-file boundaries.

## Local extension

In the first cold mainnet comparison the point-only build read 2.024 GB while the random mapping control read 1.046 GB. Full-range reading around the first footer, index or filter fault on a table was a plausible explanation. The extension requests the known footer before its read and uses the decoded sizes for the index, metaindex and filter block including their trailers. Data scans still use the ordinary iterator. Opens for scans and compaction can now also pay for metadata hints. This increases the scope of the change.

Run `python3 lab/src/metadata-experiment.py` on the built point-only checkout. This creates a replacement table.cc object with the existing compiler command, a private library and metadata/bin/bitcoind. It verifies the starting tree and does not write to the Bitcoin checkout. The delta is patches/metadata-experiment.patch, to be applied on top of #70 only. Use `bash lab/src/refine.sh another 2` to compare both builds to stock in reverse order. The test executable's version string alone is insufficient to distinguish the extra object. Record the binary digests.

## Adaptive alternatives

A lookup-specific hint already distinguishes point reads from iterator data reads. The next question is whether to skip the syscall when a page is likely hot. Per-lookup mincore adds another syscall and a race with replacement. Changing the mapping's advice when an iterator arrives requires coordination with other shared users. A second mapping for scans consumes additional address space and mapping quota. An adaptive heuristic based on the guest's rotational flag would misidentify some VMs. Trial data on other media and a profile of hot hint cost are needed before adding state or a heuristic. No production patch changes system read-ahead settings.
