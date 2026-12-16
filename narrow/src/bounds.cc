// Link to the production LevelDB archive. The test never touches a real file.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <memory>
#include "leveldb/env.h"
#include "leveldb/filter_policy.h"
#include "leveldb/table.h"
#include "table/format.h"

namespace {
using namespace leveldb;

class Probe final : public RandomAccessFile {
 public:
  mutable int hints = 0;
  mutable int reads = 0;
  uint64_t size = 0;
  size_t wanted = 0;

  void Prefetch(uint64_t offset, size_t n) const override {
    assert(!reads && !hints && n == wanted && n && offset == size - n);
    ++hints;
  }

  Status Read(uint64_t offset, size_t n, Slice*, char*) const override {
    assert(!reads && n == Footer::kEncodedLength && offset == size - n);
    assert(hints == int(wanted != 0));
    ++reads;
    return Status::IOError("footer failure");
  }

  std::string GetName() const override { return "probe"; }
};
}  // namespace

int main() {
  constexpr uint64_t M = 1U << 20;
  std::unique_ptr<const FilterPolicy> policy(NewBloomFilterPolicy(10));
  int tested = 0;
  for (bool enabled : {false, true}) {
    Options options;
    if (enabled) options.filter_policy = policy.get();
    auto check = [&](uint64_t size, size_t wanted) {
      Probe file;
      file.size = size;
      file.wanted = enabled ? wanted : 0;
      Table* table = nullptr;
      auto status = Table::Open(options, &file, size, &table);
      assert(!table && file.hints == int(file.wanted != 0));
      if (size < Footer::kEncodedLength) {
        assert(!file.reads && status.IsCorruption());
      } else {
        assert(file.reads == 1 && status.IsIOError());
      }
      ++tested;
    };
    check(0, 0);
    check(Footer::kEncodedLength - 1, 0);
    check(Footer::kEncodedLength, 0);
    check(M - 1, 0);
    check(M, 32768);
    check(M + 33, 32769);
    check(32 * M - 1, M - 1);
    check(32 * M, M);
    check(32 * M + 1, M);
    check(UINT64_MAX, M);
  }
  std::cout << "Checked " << tested << " suffix boundaries and footer failures.\n";
}
