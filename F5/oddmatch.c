#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <assert.h>
static int size, im[50000], keys[50000];
static uint32_t state;
static int draw(int lim){state=state*1664525u+1013904223u;return ((uint64_t)state*lim)>>32;}
static int twice(int num){return num>=size?num-size:num;}
static int cost(int pos,int cap){
 int total=0;
 for(int off=1;off<size;off++){
   int oth=twice(pos+off),end=twice(oth+off);
   if(twice(im[pos]+im[end])==twice(im[oth]*2) && ++total>=cap)return total;
   if(2*off<size && twice(im[oth]+im[twice(pos+size-off)])==twice(im[pos]*2) && ++total>=cap)return total;
 }return total;
}
static int solve(void){
 state=size;
 for(int pos=1;pos<size;pos++){int pick=1+draw(pos);keys[pos]=keys[pick];keys[pick]=pos;}
 for(int pos=1;pos<size;pos+=2)im[keys[pos]]=keys[pos+1],im[keys[pos+1]]=keys[pos];
 for(int iter=0;iter<20000;iter++){
   int pos=draw(size),tried=0;
   while(!pos || !cost(pos,1)){
     if(++tried==size){if(cost(0,1))abort();return iter;}
     pos=twice(pos+1);
   }
   int mate=im[pos];
   for(int rep=0;rep<120;rep++){
     int pick=1+draw(size-1),other=im[pick];if(pick==pos || pick==mate)continue;
     int old=cost(pos,99)+cost(pick,99);
     im[pos]=other;im[other]=pos;im[pick]=mate;im[mate]=pick;
     int now=cost(pos,old+1)+cost(pick,old+1);
     if(now<old || (rep>20 && now==old) || rep==119)break;
     im[pos]=mate;im[mate]=pos;im[pick]=other;im[other]=pick;
   }
 }return -1;
}
int main(void){
 int count=0;long long tests=0;
 for(int prime=68;prime<=270;prime++){
  int divisor=2;while(divisor<prime && prime%divisor)divisor++;
  if(divisor!=prime)continue;
  for(int small=3;small<=7;small+=2){
   size=small*prime;assert(solve()>=0);int fixed=0;
   for(int left=0;left<size;left++){
    assert(im[left]>=0 && im[left]<size && im[im[left]]==left);
    fixed+=im[left]==left;
    for(int mid=0;mid<size;mid++)if(left!=mid){
     int right=(2*mid-left+size)%size;
     assert((im[left]+im[right]-2*im[mid])%size!=0);tests++;
    }
   }
   assert(fixed==1);count++;
  }
 }
 printf("%d %lld\n",count,tests);
}
