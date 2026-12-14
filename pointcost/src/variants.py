"""Create independent patch alternatives from the pinned source."""
from pathlib import Path
import difflib,subprocess as sp
patches=Path(__file__).resolve().parents[1]/'patches'
env='src/leveldb/util/env_posix.cc'
def original(file=env,arm='point'):
    return sp.check_output(['git','-C','bitcoin','show',Path(arm,'commit').read_text().strip()+':'+file],text=True)
def edit(name,description,file,src,edits):
    s=src
    for a,b in edits:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    patch=''.join(difflib.unified_diff(src.splitlines(True),s.splitlines(True),'a/'+file,'b/'+file))
    assert patch
    (patches/(name+'.patch')).write_text(patch)
    (patches/(name+'.description')).write_text('leveldb: '+description+'\n')
s=original()
begin='    const size_t off = static_cast<size_t>(offset);'
span='    const size_t start = off - off % page_size;\n    const size_t end = off + std::min(n, length_ - off);'
note='''    // The kernel reads these pages and nothing around them. The page fault
    // that follows finds them in the page cache, so it reads nothing more.'''
field='  const size_t length_;\n  Limiter* const mmap_limiter_;'
old=original(arm='latest')
edit('plainread','compare the ordinary positional reader on Linux',env,old,[
('int g_mmap_limit = kDefaultMmapLimit;', '''#if defined(__linux__)
int g_mmap_limit = 0;
#else
int g_mmap_limit = kDefaultMmapLimit;
#endif''')])
edit('once','bound one wider read to the first point access per mapping',env,s,[
(begin,begin+'''
    // Only one point read per mapping can widen its request. This limits
    // speculative I/O even if different readers use the same table.
    if (!started_.load(std::memory_order_relaxed) &&
        !started_.exchange(true, std::memory_order_relaxed)) {
      n = std::max(n, std::min(length_ / 16, size_t{2} << 20));
    }'''),
(note,'    // All subsequent hints retain the exact point interval.'),
(field,'''  const size_t length_;
#if defined(__linux__)
  mutable std::atomic<bool> started_{false};
#endif
  Limiter* const mmap_limiter_;''')])
edit('narrow','request at least three pages on a mapped point lookup',env,s,[
(span,'''    const size_t start = off - off % page_size;
    const size_t end = std::max(off + std::min(n, length_ - off),
                                start + std::min(3 * page_size, length_ - start));'''),
(note,'    // Allow a small amount of spatial locality with a bounded hint.')])
edit('pairs','round mapped point hints out to two-page boundaries',env,s,[
(span,'''    const size_t unit = 2 * page_size;
    const size_t start = off - off % unit;
    const size_t end = off + std::min(n, length_ - off);
    const size_t extra = (unit - end % unit) % unit;
    const size_t stop = end + std::min(extra, length_ - end);'''),
(note,'    // One aligned extent for neighbours that share these pages.'),
('start, end - start, POSIX_MADV_WILLNEED','start, stop - start, POSIX_MADV_WILLNEED')])
edit('defer','widen one hint after 512 point lookups on a mapping',env,s,[
(begin,begin+'''
    // Keep sparse lookups precise. Only one hint per busy mapping can
    // widen its request, even with concurrent readers.
    static constexpr unsigned kWarmup = 512;
    if (points_.load(std::memory_order_relaxed) < kWarmup &&
        points_.fetch_add(1, std::memory_order_relaxed) == kWarmup - 1) {
      n = std::max(n, std::min(length_ / 8, size_t{3} << 20));
    }'''),
(note,'    // All hints are clipped to the mapping.'),
(field,'''  const size_t length_;
#if defined(__linux__)
  mutable std::atomic<unsigned> points_{0};
#endif
  Limiter* const mmap_limiter_;''')])
edit('once3','bound a single 3 MiB hint to first use of a point reader',env,s,[
(begin,begin+'''
    // Only one point read per mapping can widen its request. This limits
    // speculative I/O even if different readers use the same table.
    if (!started_.load(std::memory_order_relaxed) &&
        !started_.exchange(true, std::memory_order_relaxed)) {
      n = std::max(n, std::min(length_ / 8, size_t{3} << 20));
    }'''),
(note,'    // All subsequent hints retain the exact point interval.'),
(field,'''  const size_t length_;
#if defined(__linux__)
  mutable std::atomic<bool> started_{false};
#endif
  Limiter* const mmap_limiter_;''')])
# Control for the VMA lookup and mmap_lock portion of madvise(). Keep ordinary
# mapped reads and use the pre-existing LevelDB descriptor budget.
edit('fdhint','compare fd-based WILLNEED on the mapped point path',env,s,[
('''                        Limiter* mmap_limiter)
      : mmap_base_(mmap_base),''','''                        Limiter* mmap_limiter, int fd, Limiter* fd_limiter)
      : mmap_base_(mmap_base),'''),
('''        mmap_limiter_(mmap_limiter),
        filename_(std::move(filename)) {}''','''        mmap_limiter_(mmap_limiter),
        filename_(std::move(filename)) {
#if defined(__linux__)
    if (fd_limiter->Acquire()) {
      fd_ = fd;
      fd_limiter_ = fd_limiter;
      return;
    }
#else
    (void)fd_limiter;
#endif
    ::close(fd);
  }'''),
('''    mmap_limiter_->Release();
  }''','''    mmap_limiter_->Release();
#if defined(__linux__)
    if (fd_ >= 0) {
      ::close(fd_);
      fd_limiter_->Release();
    }
#endif
  }'''),
('''    static const size_t page_size =''','''    if (n == 0) return;
    if (fd_ >= 0 && ::posix_fadvise(fd_, static_cast<off_t>(offset),
          static_cast<off_t>(std::min(n, length_ - static_cast<size_t>(offset))),
          POSIX_FADV_WILLNEED) == 0) {
      return;
    }
    // No available descriptor or a failed hint. Use the mapped range instead.
    static const size_t page_size ='''),
(field,field+'''
#if defined(__linux__)
  int fd_ = -1;
  Limiter* fd_limiter_ = nullptr;
#endif'''),
('''                                            file_size, &mmap_limiter_);''','''                                            file_size, &mmap_limiter_, fd,
                                            &fd_limiter_);
        return Status::OK();  // The mapping has taken ownership of fd.'''),
('''    ::close(fd);
    if (!status.ok()) {
      mmap_limiter_.Release();
    }
    return status;''','''    ::close(fd);
    mmap_limiter_.Release();
    return status;''')])
