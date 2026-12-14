// Instrumentation only. No pathname, user data or virtual address is saved.
struct PointTrace {
  struct Entry {
    uint32_t file, offset, bytes, resident;
  };
  uint64_t calls, errors, overflow, advice_errors;
  Entry data[1000000];
};
static PointTrace* Trace() {
  const char* path = std::getenv("POINT_TRACE");
  if (!path) std::abort();
  int fd = ::open(path, O_RDWR);
  if (fd < 0) std::abort();
  auto ptr = ::mmap(nullptr, sizeof(PointTrace), PROT_READ|PROT_WRITE, MAP_SHARED, fd, 0);
  ::close(fd);
  if (ptr == MAP_FAILED) std::abort();
  return static_cast<PointTrace*>(ptr);
}
static void RecordPrefetch(char* base, size_t start, size_t off, size_t end,
                           const std::string& name, size_t page_size) {
  static PointTrace* const trace = Trace();
  uint64_t seq = __atomic_fetch_add(&trace->calls, 1, __ATOMIC_RELAXED);
  unsigned char v[32]{};
  size_t pages = (end-start+page_size-1)/page_size;
  if (seq >= 1000000 || pages>32 || end>UINT32_MAX || page_size!=4096) {
    __atomic_fetch_add(&trace->overflow,1,__ATOMIC_RELAXED);
  } else {
    const bool target = name.find("/chainstate_snapshot/") != std::string::npos;
    const char* p = std::strrchr(name.c_str(),'/');
    const auto file = target && p ? static_cast<uint32_t>(std::strtoul(p+1,nullptr,10)) : 0U;
    if (::mincore(base+start,end-start,v)!=0) __atomic_fetch_add(&trace->errors,1,__ATOMIC_RELAXED);
    uint32_t mask = 0;
    for (size_t i=0;i<pages;i++) mask|=static_cast<uint32_t>(v[i]&1)<<i;
    trace->data[seq] = {file, static_cast<uint32_t>(off),static_cast<uint32_t>(end-off),mask};
  }
  if (::posix_madvise(base+start,end-start,POSIX_MADV_WILLNEED)!=0)
    __atomic_fetch_add(&trace->advice_errors,1,__ATOMIC_RELAXED);
}
