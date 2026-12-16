// Read-only Linux harness linked separately to each pinned LevelDB archive.
#include "db/dbformat.h"
#include "leveldb/env.h"
#include "leveldb/table.h"
#include "leveldb/filter_policy.h"
#include "table/block.h"
#include "table/format.h"
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <map>
#include <memory>
#include <string>
#include <vector>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/resource.h>
#include <sys/stat.h>
#include <unistd.h>
using namespace leveldb;
namespace {
struct Query {uint32_t cohort,i,file,offset,len,keylen;uint64_t hash;char key[64];};
struct State {
 std::string name;
 size_t bytes=0;
 std::unique_ptr<RandomAccessFile> file;
 std::unique_ptr<Table> table;
};
std::map<unsigned,State> files;
std::vector<Query> q;
std::unique_ptr<const FilterPolicy> bloom(NewBloomFilterPolicy(10));
InternalKeyComparator cmp(BytewiseComparator());
InternalFilterPolicy filter(bloom.get());
Options opts;
ReadOptions ro;
uint64_t calls=0,hinted=0,errors=0,count=0,bytes=0,checksum=0;
uint64_t digest(Slice v){
 uint64_t h=14695981039346656037ULL;
 for(size_t i=0;i<v.size();i++) h=(h^uint8_t(v[i]))*1099511628211ULL;
 return h;
}
void verify(void* arg,const Slice& k,const Slice& v){
 auto& r=*static_cast<const Query*>(arg);
 assert(k==Slice(r.key,r.keylen) && digest(v)==r.hash);
 ++count;bytes+=r.len;checksum=checksum*131+r.hash;
}
void setup(){
 for(auto& [n,f]:files){
   RandomAccessFile* raw=nullptr;Table* t=nullptr;
   assert(Env::Default()->NewRandomAccessFile(f.name,&raw).ok());f.file.reset(raw);
   assert(Table::Open(opts,raw,f.bytes,&t).ok());f.table.reset(t);
 }
}
uint64_t resident(bool drop=false){
 uint64_t seen=0;
 for(auto& [n,f]:files){
  int fd=open(f.name.c_str(),O_RDONLY);assert(fd>=0);
  if(drop)assert(!posix_fadvise(fd,0,0,POSIX_FADV_DONTNEED));
  void* p=mmap(nullptr,f.bytes,PROT_READ,MAP_SHARED,fd,0);assert(p!=MAP_FAILED);
  std::vector<unsigned char> vec((f.bytes+4095)/4096);
  assert(mincore(p,f.bytes,vec.data())==0);
  for(auto v:vec)seen+=(v&1);
  assert(!munmap(p,f.bytes)&&!close(fd));
 }
 return seen;
}
uint64_t micros(timeval v){return v.tv_sec*1000000ULL+v.tv_usec;}
void report(const char* phase){
 rusage r{};assert(getrusage(RUSAGE_SELF,&r)==0);
 uint64_t cr,merged,sectors,ms,cw;
 for(int j=0;;j++){
   std::ifstream stat("/sys/block/vda/stat");
   uint64_t v=0;assert(stat>>cr>>merged>>sectors>>ms>>cw>>v>>v>>v>>v);
   if(!v)break;
   assert(j<10000);usleep(1000);
 }
 uint64_t read=0;std::string field;uint64_t val;
 std::ifstream proc("/proc/self/io");while(proc>>field>>val)if(field=="read_bytes:")read=val;
 timespec t{};clock_gettime(CLOCK_MONOTONIC,&t);
 auto now=t.tv_sec*1000000ULL+t.tv_nsec/1000;
 std::cout<<"STEP "<<phase<<" "<<count<<" "<<bytes<<" "<<checksum<<" "<<calls<<" "<<hinted<<" "<<errors<<" "
   <<read<<" "<<cr<<" "<<sectors<<" "<<cw<<" "<<r.ru_minflt<<" "<<r.ru_majflt<<" "<<r.ru_maxrss<<" "
   <<micros(r.ru_utime)<<" "<<micros(r.ru_stime)<<" "<<now<<" "<<resident()<<std::endl;
 assert(!cw&&!errors);
}
void walk(){
 count=bytes=checksum=0;ro.fill_cache=false;
 for(auto& [n,f]:files){
   std::unique_ptr<Iterator> it(f.table->NewIterator(ro));
   for(it->SeekToFirst();it->Valid();it->Next()){
     Slice key=it->key(),val=it->value();
     assert(!key.empty());count++;bytes+=key.size()+val.size();
     checksum=checksum*131+uint8_t(key[0])+key.size()*257+val.size();
   }
   assert(it->status().ok());
 }
}
}
extern "C" int __real_posix_madvise(void*,size_t,int);
extern "C" int __wrap_posix_madvise(void* addr,size_t n,int how){
 assert(how==POSIX_MADV_WILLNEED);calls++;hinted+=n;
 int e=__real_posix_madvise(addr,n,how);errors+=e!=0;return e;
}
int main(int argc,char** argv){
 assert(argc==4 && sysconf(_SC_PAGESIZE)==4096);
 const bool prep=std::string(argv[1])=="prepare";
 unsigned group=std::stoul(argv[2]);assert(group<=1);
 opts.comparator=&cmp;opts.filter_policy=&filter;opts.paranoid_checks=true;ro.verify_checksums=true;
 Query r{};
 if(prep){
   while(std::cin>>r.cohort>>r.i>>r.file>>r.offset>>r.len)if(r.cohort==group)q.push_back(r);
 }else{
   std::ifstream input("/queries",std::ios::binary);
   while(input.read(reinterpret_cast<char*>(&r),sizeof r))if(r.cohort==group)q.push_back(r);
   assert(input.eof()&&input.gcount()==0);
 }
 for(auto& z:q){
   auto& f=files[z.file];if(f.bytes)continue;
   f.name=std::string(argv[3])+"/"+std::to_string(z.file);
   struct stat st{};assert(stat(f.name.c_str(),&st)==0);f.bytes=st.st_size;
 }
 assert(files.size()==8);
 if(prep){
   setup();
   for(auto& z:q){
     auto& f=files.at(z.file);
     BlockHandle h;h.set_offset(z.offset);h.set_size(z.len-5);
     BlockContents data;assert(ReadBlock(f.file.get(),ro,h,&data).ok());
     Block b(data);std::unique_ptr<Iterator> it(b.NewIterator(&cmp));it->SeekToFirst();
     assert(it->Valid()&&it->status().ok());
     auto key=it->key();assert(key.size()<=sizeof z.key);
     z.keylen=key.size();memcpy(z.key,key.data(),z.keylen);z.hash=digest(it->value());
     assert(f.table->ApproximateOffsetOf(key)==z.offset);
     std::cout.write(reinterpret_cast<char*>(&z),sizeof z);
   }
   walk();std::cerr<<"REFERENCE "<<group<<" "<<q.size()<<" "<<count<<" "<<bytes<<" "<<checksum<<"\n";return 0;
 }
 std::cout<<"RUN "<<argv[1]<<" "<<group<<" "<<q.size()<<std::endl;
 assert(resident(true)==0);report("cold");setup();report("opened");
 auto get=[](const Query& z){
   auto& f=files.at(z.file);
   assert(f.table->InternalGet(ro,Slice(z.key,z.keylen),const_cast<Query*>(&z),verify).ok());
 };
 size_t pos=0;
 for(auto [limit,name]:std::array<std::pair<unsigned,const char*>,5>{{{5161,"one"},{110815,"early"},{215310,"quarter"},{443951,"half"},{721525,"all"}}}){
   while(pos<q.size()&&q[pos].i<limit)get(q[pos++]);
   assert(count==pos);report(name);
 }
 assert(pos==q.size());
 for(auto& z:q)get(z);
 assert(count==2*q.size());report("repeat");
 walk();report("scan");
 files.clear();
}
