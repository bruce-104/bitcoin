// Trace replay in a persistent page cache. Model units are 4 KiB pages and
// disjoint missing spans, not physical requests. No Bitcoin execution here.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <vector>
#include <string>
struct Item {uint32_t file, off, length, resident;};
using std::vector;
struct Table {
  vector<unsigned char> pages;
  size_t lookups=0;
};
struct Counts { long requested=0, runs=0, misses=0, hot=0, pages=0; };
void span(Table& t, int a, int b, Counts& c) {
  b=std::min(b,int(t.pages.size()));
  bool fetching=false, missing=false;
  c.requested+=b-a;
  for(int j=a;j<b;++j){
    if(!t.pages[j]){
      if(!fetching) ++c.runs;
      ++c.pages;
      missing=fetching=true;
      t.pages[j]=1;
    }else fetching=false;
  }
  if(missing)++c.misses;else ++c.hot;
}
int main() {
  int files,n36,n;
  if(scanf("%d %d %d",&files,&n36,&n)!=3)return 1;
  vector<Table> orig(65536);
  long base=0;
  for(int j=0;j<files;j++){
    int f,len;
    if(scanf("%d %d",&f,&len)!=2)return 2;
    orig.at(f).pages.resize(len);
    int tail=std::min(len,1025);
    std::fill(orig[f].pages.end()-tail,orig[f].pages.end(),1);
    base+=tail;
  }
  int delim=getchar(); assert(delim=='\n');
  vector<Item> trace(n);
  if(int(fread(trace.data(),sizeof(Item),n,stdin))!=n)return 3;
  printf("model,parameter,blocks,initial_pages,requested_pages,added_pages,bytes,first_miss_calls,missing_runs,covered_calls\n");
  auto simulate=[&](std::string name,int param) {
    auto tables=orig;
    Counts c;
    for(int i=0;i<n;++i){
      auto x=trace[i];
      Table& t=tables.at(x.file);
      const int len=t.pages.size();
      int a=x.off/4096, b=(x.off+x.length+4095)/4096;
      assert(b<=len);
      ++t.lookups;
      if(name=="align") {a=a/param*param; b=(b+param-1)/param*param;}
      if(name=="minimum")b=std::max(b,a+param);
      if(name=="once" && t.lookups==1) {
        const int extra=std::min(param,len/8);
        b=std::max(b,a+extra);
      }
      if(name=="prefix" && a<param){a=0;b=std::max(b,param);}
      if(name=="periodic" && t.lookups%param==1)b=std::max(b,a+32);
      if(name=="delayed" && t.lookups==size_t(param))b=std::max(b,a+512);
      if(name=="defer" && t.lookups==size_t(param))b=std::max(b,(int(x.off%4096)+4095+4096*std::min(768,len/8))/4096+a);
      if(name=="bucket"){
        const int width=param;
        if(b-a<width && a/width==(b-1)/width){a=a/width*width;b=a+width;}
      }
      if(name=="floor" && a%param==0)b=std::max(b,a+param);
      span(t,a,b,c);
      if(i+1==n36||i+1==n)
        printf("%s,%d,%d,%ld,%ld,%ld,%ld,%ld,%ld,%ld\n",name.c_str(),param,i+1==n?288:36,
          base,c.requested,c.pages,4096L*(c.pages+base),c.misses,c.runs,c.hot);
    }
  };
  simulate("point",0);
  simulate("defer",512);
  for(int p:{2,3,4,8,16,32}) {simulate("align",p);simulate("bucket",p);simulate("minimum",p);}
  for(int p:{64,128,256,512,640,768,1024,2048}){simulate("once",p);simulate("periodic",p);simulate("delayed",p);simulate("prefix",p);}
}
