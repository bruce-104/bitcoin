"""Regenerate two point-open alternatives from the same exact point reference."""
import subprocess as sp,difflib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
base=Path('point/commit').read_text().strip()
def add(name,desc,expr):
    patch=''
    for ext in ('h','cc'):
        file='src/leveldb/db/table_cache.'+ext
        s=sp.check_output(['git','-C','bitcoin','show',base+':'+file],text=True)
        if ext=='h':
            out=s.replace('file_size, Cache::Handle**);','''file_size,
                   Cache::Handle**, bool for_point);''')
        else:
            out=s.replace('#include "db/filename.h"','#include <algorithm>\n\n#include "db/filename.h"')
            out=out.replace('Cache::Handle** handle) {','Cache::Handle** handle, bool for_point) {')
            for flag in ('false','true'):
                out=out.replace('FindTable(file_number, file_size, &handle);',
                     'FindTable(file_number, file_size, &handle, /*for_point=*/'+flag+');',1)
            code='''      // Opening a table touches its footer first. Limit the initial
      // window on point opens only. Iterators retain the normal policy.
      if (for_point) {
        const size_t tail = static_cast<size_t>(
            REPLACE);
        if (tail) file->Prefetch(file_size - tail, tail);
      }
'''
            out=out.replace('      s = Table::Open(',code.replace('REPLACE',expr)+'      s = Table::Open(')
            assert out.count('for_point')==4
        patch+=''.join(difflib.unified_diff(s.splitlines(True),out.splitlines(True),'a/'+file,'b/'+file))
    (root/f'patches/{name}.patch').write_text(patch)
    (root/f'patches/{name}.description').write_text('leveldb: '+desc+' on opens for Get\n')
add('tighttail','test a 1.25 MiB metadata window','std::min<uint64_t>(file_size, 1280U << 10)')
add('widetail','test a larger tail bounded by one fifth of the table','std::min<uint64_t>(file_size / 5, 6656U << 10)')
