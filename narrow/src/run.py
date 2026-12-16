"""One boot per device per pair. Portable offline guest. No hardware acceleration."""
from guest import initrd,boot,out,d
import sys,datetime
def run(name,opt,jobs):
 log=out/(name+'.log')
 assert not log.exists()
 bins={arm:d/arm for arm,g in jobs}
 cmds=''.join(f'/{arm} {arm} {g} /db || {{ echo FAILED; exit 1; }}\n' for arm,g in jobs)
 initrd(cmds,dict(queries=d/'queries',**bins))
 print(datetime.datetime.now(datetime.UTC),name,flush=True)
 boot(opt,log)
if __name__=='__main__':
 tag=sys.argv[1]
 arms=sys.argv[2:]
 assert arms and all(s.isalnum() for s in arms)
 schedule=[(0,0),(0,4194304),(1,4194304),(1,0)]
 if tag=='width':schedule=[(0,262144),(0,1048576),(1,1048576),(1,262144)]
 for g,opt in schedule:
    jobs=[(arm,g) for arm in (arms if not g else reversed(arms))]
    run(f'{tag}-{g}-{opt//512 if opt else 128}',opt,jobs)
