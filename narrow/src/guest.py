"""Boot a networkless, unprivileged TCG guest. Disk is a read-only, local regular file."""
from pathlib import Path
import subprocess as sp, os,lzma,gzip,sys,stat,hashlib
d=Path('narrow').resolve()
out=Path('lab/narrow/results')
def initrd(commands,bins):
 b=bytearray()
 def align():b.extend(bytes(-len(b)%4))
 def entry(name,content=b'',mode=stat.S_IFREG|0o755):
    path=name.encode()+b'\0'
    b.extend(('070701'+''.join('%08x'%i for i in [len(b)+1,mode,0,0,1,1,len(content),0,0,0,0,len(path),0])).encode())
    b.extend(path);align();b.extend(content);align()
 for sub in ['bin','sys','proc','dev','db','tmp']:entry(sub,mode=stat.S_IFDIR|0o755)
 entry('bin/busybox',(d/'usr/bin/busybox').read_bytes())
 entry('driver.ko',lzma.decompress(next((d/'usr/lib/modules').rglob('virtio_blk.ko.xz')).read_bytes()))
 for name,p in bins.items():entry(name,p.read_bytes())
 init="""#!/bin/busybox sh
export PATH=/bin
busybox mount -t proc proc /proc
busybox mount -t sysfs sysfs /sys
busybox mount -t devtmpfs devtmpfs /dev
busybox insmod /driver.ko
busybox sleep 0.2
busybox mount -t ext4 -o ro,noload /dev/vda /db || exit 1
echo SYSTEM $(busybox uname -r)
echo SETTINGS $(busybox cat /sys/block/vda/queue/read_ahead_kb) $(busybox cat /sys/block/vda/queue/optimal_io_size) $(busybox cat /sys/block/vda/queue/max_sectors_kb)
echo INITIAL $(busybox cat /sys/block/vda/stat)
busybox ls /db
"""+commands+"""
echo FINISHED
busybox poweroff -f
"""
 entry('init',init.encode())
 entry('TRAILER!!!',mode=0)
 (d/'root.gz').write_bytes(gzip.compress(bytes(b),1,mtime=0))
def boot(opt,log,timeout=150):
 env=dict(os.environ,LD_LIBRARY_PATH=str(d/'usr/lib/x86_64-linux-gnu'))
 args=[d/'usr/bin/qemu-system-x86_64','-accel','tcg','-cpu','max','-smp','1','-m','1152','-nodefaults','-nographic','-no-reboot','-nic','none','-serial','stdio','-monitor','none','-L',d/'usr/share/qemu','-bios',d/'usr/share/seabios/bios-256k.bin','-kernel',next((d/'boot').glob('vmlinuz-*')),'-initrd',d/'root.gz','-append','console=ttyS0 quiet panic=1 random.trust_cpu=on','-drive','if=none,format=raw,readonly=on,file='+str(d/'tables.img')+',id=data','-device','virtio-blk-pci,drive=data'+(',opt_io_size='+str(opt) if opt else '')]
 with log.open('wb') as f:sp.run(args,stdout=f,stderr=sp.STDOUT,check=True,env=env,timeout=timeout)
 s=log.read_text()
 assert 'FINISHED' in s and 'SETTINGS ' in s and 'FAILED' not in s,s[-500:]
 print(log,next(z for z in s.splitlines() if z.startswith('SETTINGS')),flush=True)
if __name__=='__main__':
 initrd('',{})
 for n in [0,4194304]:boot(n,out/f'probe-{n}.log',60)
