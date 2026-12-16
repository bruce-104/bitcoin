// Counterfactual reuse model, no timing. Feed a prior recorded trace to the
// actual LevelDB sharded LRU. A null payload occupies its true block charge.
#include "leveldb/cache.h"
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <memory>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace leveldb;
struct Item {uint32_t file, offset, len, mask;};
static_assert(sizeof(Item)==16);
void discard(const Slice&,void*){}
struct Totals {
  uint64_t reads{},charge{},hits{},hit_bytes{},cold_hits{},cold{},hit_missing_pages{};
};
int main(){
  std::array<uint32_t,289> boundaries{};
  assert(std::fread(boundaries.data(),sizeof(uint32_t),boundaries.size(),stdin)==boundaries.size());
  assert(boundaries[0]==0 && boundaries[288]==721525);
  std::vector<Item> stream(721525);
  assert(std::fread(stream.data(),sizeof(Item),stream.size(),stdin)==stream.size());
  assert(std::getchar()==EOF);
  std::unordered_map<uint32_t,uint64_t> ids;
  std::unordered_set<uint64_t> unique;
  size_t bypass=0;
  for(auto r:stream){
    if(r.file==1726){assert(r.offset+r.len<=451);bypass++;continue;}
    assert(r.file>0 && r.len>5);
    if(!ids.count(r.file))ids.emplace(r.file,1+ids.size());
    unique.insert((uint64_t(r.file)<<32)+r.offset);
  }
  assert(bypass==512);
  std::cout<<"capacity_B,id_offset,publication_batch,eligible,unique,logical_charge_B,trace_cold,hits,hit_charge_B,hits_on_trace_miss,missing_pages_on_hit,end_charge_B\n";
  for(uint64_t budget:{0ULL,1ULL<<20,3984588ULL,4ULL<<20,8ULL<<20,16ULL<<20,32ULL<<20,64ULL<<20,
                       96ULL<<20,128ULL<<20,256ULL<<20,512ULL<<20,1024ULL<<20,2048ULL<<20,4096ULL<<20}){
    for(uint64_t salt:{0,63,246,1000})for(unsigned batch:{1,8,32,1000000}){
      std::unique_ptr<Cache> cache(NewLRUCache(budget));
      Totals t;
      struct Pending {std::array<uint64_t,2> key; size_t charge;};
      std::vector<Pending> pending;
      // Group requests only within a single submitted block. Duplicate misses
      // may overwrite the same key, as concurrent uncoordinated fills can.
      for(size_t j=1;j<boundaries.size();++j){
        for(unsigned begin=boundaries[j-1];begin<boundaries[j];begin+=batch){
          pending.clear();
          const unsigned end=std::min(begin+batch,boundaries[j]);
          for(unsigned i=begin;i<end;++i){
            const Item& r=stream[i];
            if(r.file==1726)continue;
            const size_t bytes=r.len-5;
            const unsigned pages=(r.offset%4096+r.len+4095)/4096;
            assert(pages>0 && pages<=32);
            unsigned missing=pages-__builtin_popcount(r.mask);
            assert(missing<=pages);
            t.cold+=missing>0;
            ++t.reads;
            t.charge+=bytes;
            // Native little endian matches the two fixed64 fields on this guest.
            std::array<uint64_t,2> pair={ids.at(r.file)+salt,r.offset};
            Slice key(reinterpret_cast<const char*>(pair.data()),16);
            auto* h=cache->Lookup(key);
            if(h){
              t.hits++;
              t.hit_bytes+=bytes;
              t.cold_hits+=missing>0;
              t.hit_missing_pages+=missing;
              cache->Release(h);
            }else{
              pending.push_back({pair,bytes});
            }
          }
          for(const auto& p:pending){
            Slice key(reinterpret_cast<const char*>(p.key.data()),16);
            cache->Release(cache->Insert(key,nullptr,p.charge,discard));
          }
        }
      }
      std::cout<<budget<<","<<salt<<","<<batch<<","<<t.reads<<","<<unique.size()<<","<<t.charge<<","<<t.cold<<","
        <<t.hits<<","<<t.hit_bytes<<","<<t.cold_hits<<","<<t.hit_missing_pages<<","<<cache->TotalCharge()<<"\n";
    }
  }
}
