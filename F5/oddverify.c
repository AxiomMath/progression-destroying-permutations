#include <assert.h>
#include <stdio.h>
typedef long long Int;
static Int prime;
static Int rem(Int val){return (val%prime+prime)%prime;}
static Int power(Int val,Int expo){
 if(!expo)return 1;
 Int tmp=power(val,expo/2);
 return rem(rem(tmp*tmp)*(expo%2?val:1));
}
static Int divby(Int num,Int den){assert(rem(den));return rem(rem(num)*power(rem(den),prime-2));}
static int ns(Int val){return power(rem(val),(prime-1)/2)==prime-1;}
typedef struct {Int mul,sites[256];int len;} Data;
static int marked(Data *row,Int arg){
 for(int idx=0;idx<row->len;idx++)if(row->sites[idx]==arg)return 1;
 return 0;
}
static void readrow(Data *row){
 assert(scanf("%lld%d",&row->mul,&row->len)==2);
 assert(row->mul>0 && row->mul<prime && row->len>=2 && row->len<=256 && row->len%2==0);
 for(int idx=0;idx<row->len;idx++){
  assert(scanf("%lld",row->sites+idx)==1);
  Int val=row->sites[idx];assert(val>=0 && val<prime);
  for(int prev=0;prev<idx;prev++)assert(row->sites[prev]!=val);
 }
 assert(marked(row,0) && !ns(row->mul));int fixed=0;
 for(int idx=0;idx<row->len;idx++){
  Int val=row->sites[idx];if(!val)continue;
  assert(marked(row,divby(row->mul,val)));
  fixed+=rem(val*val)==row->mul;
 }
 assert(fixed==1);
}
static void one(Data *first,Data *second,Data *third,Int aa,Int bb,Int cc){
 for(int idx=0;idx<first->len;idx++){
  Int pos=first->sites[idx],img=first->sites[idx^1];if(!img)continue;
  Int lead=rem(aa*bb*img),mid=rem(aa*aa*pos*img+bb*bb*second->mul-cc*cc*third->mul);
  Int end=rem(aa*bb*second->mul*pos);
  if(ns(mid*mid-4*lead*end))continue;
  Int found=-1;
  for(int loc=0;loc<second->len+third->len;loc++){
   Int val=loc<second->len?second->sites[loc]:divby(-aa*pos-cc*third->sites[loc-second->len],bb);
   if(rem(rem(lead*val+mid)*val+end)==0){found=val;break;}
  }
  assert(found>=0);
  Int other=rem(divby(-mid,lead)-found);
  assert(marked(second,other)||marked(third,divby(-aa*pos-bb*other,cc)));
 }
}
static void two(Data *first,Data *second,Data *third,Int aa,Int bb,Int cc){
 Int fac=cc==1?-1:(prime+1)/2;
 for(int idx=0;idx<first->len;idx++)for(int jdx=0;jdx<second->len;jdx++){
  if(first==second && second==third && idx==jdx)continue;
  Int val=rem(fac*(aa*first->sites[idx]+bb*second->sites[jdx]));
  Int img=rem(fac*(aa*first->sites[idx^1]+bb*second->sites[jdx^1]));
  if(marked(third,val)){
   for(int loc=0;loc<third->len;loc++)assert(third->sites[loc]!=val || third->sites[loc^1]!=img);
  }else assert(rem(val*img)!=third->mul);
 }
}
static void pattern(Data *left,Data *mid,Data *right){
 one(left,mid,right,1,-2,1);one(mid,right,left,-2,1,1);one(right,left,mid,1,1,-2);
 two(left,mid,right,1,-2,1);two(mid,right,left,-2,1,1);two(right,left,mid,1,1,-2);
}
enum {limit=3000000};static char composite[limit+1];
int main(void){
 int total=0,maximum=0;Int sum=0;
 for(int idx=2;idx*idx<=limit;idx++)for(int val=idx*idx;val<=limit;val+=idx)composite[val]=1;
 for(prime=271;prime<=limit;prime++)if(!composite[prime]){
  Int label;assert(scanf("%lld",&label)==1 && label==prime);
  Data mainrow,aux;readrow(&mainrow);readrow(&aux);
  Int diff=mainrow.mul-aux.mul;
  assert(ns(mainrow.mul*diff) && ns(diff*(mainrow.mul-9*aux.mul)));
  pattern(&mainrow,&mainrow,&mainrow);pattern(&aux,&aux,&aux);
  pattern(&aux,&mainrow,&aux);pattern(&mainrow,&aux,&aux);
  total++;sum+=mainrow.len+aux.len;if(mainrow.len>maximum)maximum=mainrow.len;
 }
 char extra;assert(scanf(" %c",&extra)==EOF);printf("%d %lld %d\n",total,sum,maximum);
}
