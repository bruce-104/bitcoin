#!/bin/bash
# Run on the saved fifo12 feature branch. One small independent delta per build.
source lab/fifo/src/env.sh
for name in "$@"; do
  test -z "$(git -C bitcoin status --porcelain)"
  test ! -e "$name/bin/bitcoind"
  git -C bitcoin switch -c "research/$name" "$(cat fifo12/commit)"
  case "$name" in
    fifo48)
      sed -i 's/constexpr uint32_t WIDTH{12}/constexpr uint32_t WIDTH{48}/' bitcoin/src/coins.cpp
      msg="research: let each worker claim up to 48 inputs, staging at most 16 disk reads" ;;
    fifo12defer)
      git -C bitcoin apply "$previous/patches/defer.patch"
      msg="research: apply the previous one-time 512th hint rule to grouped reads" ;;
    fifoserial)
      # No pending table seek. Keep the same grouping, queue, and DB snapshot.
      sed -i 's/^                                \&slot.pending);/                                nullptr);/' bitcoin/src/leveldb/db/db_impl.cc
      msg="control: retain grouped coins and a shared snapshot with serial data reads" ;;
    *) exit 2 ;;
  esac
  git -C bitcoin diff --check
  git -C bitcoin diff > "$project/patches/$name.patch"
  git -C bitcoin add src
  git -C bitcoin -c user.name='Read-ahead lab' -c user.email=lab@localhost commit -m "$msg"
  bash "$project/src/save.sh" "$name"
done
