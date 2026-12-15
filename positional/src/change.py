"""Recreate the two sequential research commits starting at the exact PR 70 tree."""
from pathlib import Path
import sys
base=Path('pages-core/src/leveldb')
def edit(file,old,new,n=1):
    path=base/file
    s=path.read_text()
    assert s.count(old)==n,(file,s.count(old),old)
    path.write_text(s.replace(old,new))
def insert(file,needle,body):
    edit(file,needle,body+needle)
env='util/env_posix.cc'
if sys.argv[1]=='rcopy':
    api='include/leveldb/env.h'
    needle='  virtual void Prefetch(uint64_t /*offset*/, size_t /*n*/) const {}'
    edit(api,needle,needle+'''

  // Read a point data block on a block-cache miss. Implementations that
  // copy a mapped block may decline a second, uncompressed cache entry.
  virtual Status ReadPoint(uint64_t offset, size_t n, Slice* result,
                           char* scratch, bool* /*allow_cache*/) const {
    Prefetch(offset, n);
    return Read(offset, n, result, scratch);
  }''')
    edit('table/format.h','const BlockHandle& handle, BlockContents* result);',
        'const BlockHandle& handle, BlockContents* result,\n                 bool point = false);')
    edit('table/format.cc','const BlockHandle& handle, BlockContents* result) {',
        'const BlockHandle& handle, BlockContents* result, bool point) {')
    edit('table/format.cc','  Status s = file->Read(handle.offset(), n + kBlockTrailerSize, &contents, buf);','''  bool allow_cache = true;
  const size_t bytes = n + kBlockTrailerSize;
  Status s = point ? file->ReadPoint(handle.offset(), bytes, &contents, buf,
                                     &allow_cache)
                   : file->Read(handle.offset(), bytes, &contents, buf);''')
    edit('table/format.cc','''        result->heap_allocated = true;
        result->cachable = true;''','''        result->heap_allocated = true;
        result->cachable = allow_cache;''')
    needle='  static Iterator* BlockReader(void*, const ReadOptions&, const Slice&);'
    edit('include/leveldb/table.h',needle,needle+'''
  static Iterator* DataBlock(void*, const ReadOptions&, const Slice&, bool);''')
    src='table/table.cc'
    insert(src,'  Table* table = reinterpret_cast<Table*>(arg);','''  return DataBlock(arg, options, index_value, false);
}

Iterator* Table::DataBlock(void* arg, const ReadOptions& options,
                           const Slice& index_value, bool point) {
''')
    edit(src,'ReadBlock(table->rep_->file, options, handle, &contents);',
             'ReadBlock(table->rep_->file, options, handle, &contents, point);',2)
    s=(base/src).read_text()
    a=s.index('      if (decoded) {',s.index('Status Table::InternalGet'))
    b=s.index('      block_iter->Seek(k);',a)
    edit(src,s[a:b],'''      Iterator* block_iter = DataBlock(this, options, iiter->value(), true);
''')
    edit(env,'                        Limiter* mmap_limiter)\n      : mmap_base_', '''                        Limiter* mmap_limiter, int fd, Limiter* fd_limiter)
      : mmap_base_''')
    edit(env,'''        filename_(std::move(filename)) {}

  ~PosixMmapReadableFile() override {''','''        filename_(std::move(filename)) {
#if defined(__linux__)
    // Keep only a budgeted descriptor. If advice is unavailable, use the
    // mapped point hint. Never reopen an SST by name.
    // Reading the footer of a single-page table already faults its data.
    static const long page_size = ::sysconf(_SC_PAGESIZE);
    if (page_size > 0 && length_ > static_cast<size_t>(page_size) &&
        fd_limiter->Acquire()) {
      if (::posix_fadvise(fd, 0, 0, POSIX_FADV_RANDOM) == 0) {
        fd_ = fd;
        fd_limiter_ = fd_limiter;
        return;
      }
      fd_limiter->Release();
    }
#else
    (void)fd_limiter;
#endif
    ::close(fd);
  }

  ~PosixMmapReadableFile() override {
#if defined(__linux__)
    if (fd_ >= 0) {
      ::close(fd_);
      fd_limiter_->Release();
    }
#endif''')
    insert(env,'  void Prefetch(uint64_t offset, size_t n) const override {','''  Status ReadPoint(uint64_t offset, size_t n, Slice* result, char* scratch,
                   bool* allow_cache) const override {
    if (offset > length_ || n > length_ - offset) {
      *result = Slice();
      return PosixError(filename_, EINVAL);
    }
    if (fd_ < 0) {
      return RandomAccessFile::ReadPoint(offset, n, result, scratch, allow_cache);
    }
    ssize_t count;
    do {
      count = ::pread(fd_, scratch, n, static_cast<off_t>(offset));
    } while (count < 0 && errno == EINTR);
    if (count < 0) {
      const int error = errno;
      *result = Slice();
      return PosixError(filename_, error);
    }
    *result = Slice(scratch, static_cast<size_t>(count));
    *allow_cache = false;
    return Status::OK();
  }

''')
    edit(env,'  Limiter* const mmap_limiter_;','''  Limiter* const mmap_limiter_;
#if defined(__linux__)
  int fd_ = -1;
  Limiter* fd_limiter_ = nullptr;
#endif''')
    edit(env,'                                            file_size, &mmap_limiter_);','''                                            file_size, &mmap_limiter_, fd,
                                            &fd_limiter_);
        return Status::OK();  // The mapped reader took ownership of fd.''')
    edit(env,'''    ::close(fd);
    if (!status.ok()) {
      mmap_limiter_.Release();
    }
    return status;''','''    ::close(fd);
    mmap_limiter_.Release();
    return status;''')
elif sys.argv[1]=='rkeep':
    edit(env,'    *allow_cache = false;','    *allow_cache = true;')
else:
    raise ValueError(sys.argv[1])
