// Temporary Linux lab counters. Not part of a proposed production change.
#pragma once
#include <atomic>
#include <cstdlib>
#include <fcntl.h>
#include <fstream>
#include <set>
#include <string>
#include <sys/mman.h>
#include <unistd.h>
namespace ra_lab {
struct Probe {
  unsigned long long *data;
  const char* db = getenv("RA_DB");
  std::string mode = getenv("RA_MODE");
  std::set<std::string> old;
  int log;
  Probe() {
    int fd = open(getenv("RA_COUNTERS"), O_RDWR|O_CREAT|O_EXCL,0600);
    if (fd<0 || ftruncate(fd,4096)) abort();
    data=static_cast<unsigned long long*>(mmap(nullptr,4096,PROT_READ|PROT_WRITE,MAP_SHARED,fd,0));
    if (data==MAP_FAILED) abort();
    close(fd);
    log=open(getenv("RA_EVENTS"),O_WRONLY|O_CREAT|O_APPEND|O_EXCL,0600);
    if (log<0) abort();
    std::ifstream f(getenv("RA_FILES"));
    for(std::string name;std::getline(f,name);) old.insert(name);
    if(!f.eof()) abort();
  }
  void add(unsigned index, size_t n=1) {
    __atomic_fetch_add(data+index,static_cast<unsigned long long>(n),__ATOMIC_RELAXED);
  }
  void map(const std::string& file,void* base,size_t len,int error=0) {
    int saved=errno;
    bool target=old.count(file);
    int advice=target && mode=="random" ? MADV_RANDOM : target && mode=="sequential" ? MADV_SEQUENTIAL : -1;
    if(!error && advice!=-1 && madvise(base,len,advice)) error=errno;
    add(10); add(11,len); if(target) add(12);
    if(advice!=-1) add(13);
    if(error) add(14);
    if(dprintf(log,"%s\t%zu\t%d\t%d\t%d\n",file.c_str(),len,target,advice,error)<0) abort();
    errno=saved;
  }
};
inline Probe& probe() {
  static auto* p=new Probe;
  return *p;
}
} // namespace ra_lab
