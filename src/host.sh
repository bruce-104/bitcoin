#!/bin/bash
set -eu
dev=${RA_DEVICE:-vda}
date -u
uname -srmo
getconf PAGE_SIZE
lscpu | grep -E 'Architecture|CPU.s.:|Vendor ID|Model name|Thread.s.|Core.s.|Hypervisor|Virtualization'
df -T .
for file in /sys/fs/cgroup/{memory.max,memory.high,memory.swap.max,cpu.max} /sys/block/"$dev"/queue/{logical_block_size,physical_block_size,read_ahead_kb,rotational,scheduler,max_sectors_kb}; do
  if test -f "$file"; then printf '%s ' "$file";cat "$file"; fi
done
grep -E 'MemTotal|SwapTotal' /proc/meminfo
ulimit -n
git -C bitcoin show -s --format='%H %ci %s'
git -C bitcoin rev-parse HEAD:src/leveldb
git -C bitcoin status --short --branch
python3 --version
g++ --version | head -1
cmake --version | head -1
ninja --version
sha256sum build/bin/bitcoind instruments/bitcoind-meter
