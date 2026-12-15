"""Create the native experimental deltas in the shared worktree, one at a time."""
from pathlib import Path
import sys
tree=Path('pages-core/src/leveldb/table')
def edit(file,a,b):
    path=tree/file
    s=path.read_text()
    assert s.count(a)==1,(file,a)
    path.write_text(s.replace(a,b))
head='two_level_iterator.h'
impl='two_level_iterator.cc'
if sys.argv[1]=='sroll':
    edit(head,'#include "leveldb/iterator.h"', '''#include <stdint.h>

#include "leveldb/iterator.h"''')
    edit(head,'struct ReadOptions;', '''class RandomAccessFile;
struct ReadOptions;

// Non-owning. Only a table index describes physical block offsets.
struct ScanRange {
  RandomAccessFile* file;
  uint64_t limit;
};''')
    edit(head,'    void* arg, const ReadOptions& options);','    void* arg, const ReadOptions& options, ScanRange scan = {});')
    edit('table.cc','  return NewTwoLevelIterator(','''  ScanRange scan{};
#if defined(__linux__)
  if (!options.fill_cache) {
    scan = {rep_->file, rep_->metaindex_handle.offset()};
  }
#endif
  return NewTwoLevelIterator(''')
    edit('table.cc','const_cast<Table*>(this), options);','const_cast<Table*>(this), options, scan);')
    edit(impl,'#include "leveldb/table.h"','''#include <algorithm>

#include "leveldb/env.h"
#include "leveldb/table.h"''')
    edit(impl,'                   void* arg, const ReadOptions& options);','                   void* arg, const ReadOptions& options, ScanRange scan);')
    edit(impl,'  void SkipEmptyDataBlocksForward();','''  void SkipEmptyDataBlocksForward(bool advancing = false);
  void ResetScan() {
    remaining_ = 4;
    end_ = 0;
  }
  void ReadAhead(size_t bytes);''')
    edit(impl,'  const ReadOptions options_;','''  const ReadOptions options_;
  const ScanRange scan_;
  unsigned remaining_ = 4;
  uint64_t end_ = 0;''')
    edit(impl,'                                   const ReadOptions& options)','                                   const ReadOptions& options, ScanRange scan)')
    edit(impl,'      options_(options),','      options_(options),\n      scan_(scan),')
    for call in ['index_iter_.Seek(target);','index_iter_.SeekToFirst();','index_iter_.SeekToLast();','data_iter_.Prev();']:
        edit(impl,'  '+call,'  ResetScan();\n  '+call)
    edit(impl,'  data_iter_.Next();\n  SkipEmptyDataBlocksForward();','  data_iter_.Next();\n  SkipEmptyDataBlocksForward(true);')
    edit(impl,'void TwoLevelIterator::SkipEmptyDataBlocksForward() {','''// Keep one bounded window ahead of a forward, non-cache-filling walk.
// A failed hint or invalid handle leaves the normal block reader in charge.
void TwoLevelIterator::ReadAhead(size_t bytes) {
  Slice value = index_iter_.value();
  BlockHandle block;
  if (!block.DecodeFrom(&value).ok()) return;
  if (end_ > block.offset() && end_ - block.offset() > (128U << 10)) return;
  const uint64_t start = std::max(end_, block.offset());
  if (start >= scan_.limit) return;
  bytes = static_cast<size_t>(std::min<uint64_t>(bytes, scan_.limit - start));
  scan_.file->Prefetch(start, bytes);
  end_ = start + bytes;
}

void TwoLevelIterator::SkipEmptyDataBlocksForward(bool advancing) {''')
    edit(impl,'    index_iter_.Next();\n    InitDataBlock();','''    index_iter_.Next();
    if (advancing && scan_.file && index_iter_.Valid() &&
        (remaining_ == 0 || --remaining_ == 0)) {
      ReadAhead(512U << 10);
    }
    InitDataBlock();''')
    edit(impl,'                              const ReadOptions& options) {','                              const ReadOptions& options, ScanRange scan) {')
    edit(impl,'block_function, arg, options);','block_function, arg, options, scan);')
elif sys.argv[1]=='slead':
    for seek in ['Seek(target)','SeekToFirst()']:
        edit(impl,'  index_iter_.'+seek+';', '  index_iter_.'+seek+';\n  if (scan_.file && index_iter_.Valid()) ReadAhead(64U << 10);')
elif sys.argv[1]=='sgrow':
    edit(impl,'    remaining_ = 4;', '    remaining_ = 4;\n    window_ = 512U << 10;')
    edit(impl,'  unsigned remaining_ = 4;', '  unsigned remaining_ = 4;\n  unsigned window_ = 512U << 10;')
    edit(impl,'  end_ = start + bytes;', '  end_ = start + bytes;\n  if (bytes == window_) window_ = std::min(2 * window_, 4U << 20);')
    edit(impl,'      ReadAhead(512U << 10);','      ReadAhead(window_);')
    edit('table.cc','        // reads the device\'s whole readahead window. Iterators do not\n        // prefetch, so scans keep that readahead.',
         '        // can read a much larger window. Table walks hint separately.')
else:raise ValueError(sys.argv[1])
