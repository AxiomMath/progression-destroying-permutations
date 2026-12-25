#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef long long Int;
static Int prime, odd, unit;
static int order;
static Int mod(Int val){ val%=prime; return val<0?val+prime:val; }
static Int power(Int base, Int exp){
 Int acc=1; base=mod(base);
 while(exp){if(exp&1)acc=acc*base%prime; base=base*base%prime; exp>>=1;}
 return acc;
}
static Int inv(Int val){assert(mod(val));return power(val,prime-2);}
static int neg(Int val){return power(val,(prime-1)/2)==prime-1;}
static void setup(void){
 odd=prime-1; order=0;
 while(!(odd&1)){order++;odd>>=1;}
 Int trial=2;while(!neg(trial))trial++;
 unit=power(trial,odd);
}
static Int root(Int val){
 val=mod(val); if(!val)return 0;
 Int ans=power(val,(odd+1)/2), test=power(val,odd), mult=unit;
 int left=order;
 while(test!=1){
  Int now=test; int idx=0;
  while(now!=1 && idx<left){now=now*now%prime;idx++;}
  if(idx>=left)return -1;
  Int fac=power(mult,1LL<<(left-idx-1));
  ans=ans*fac%prime; mult=fac*fac%prime; test=test*mult%prime; left=idx;
 }
 return ans;
}
typedef struct {Int mul,site[256];int len;} Row;
static Row mainrow,aux;
static int indexof(Row *row,Int pos){
 for(int idx=0;idx<row->len;idx++)if(row->site[idx]==pos)return idx;
 return -1;
}
static void add(Row *row,Int pos,Int mate){
 assert(row->len<=254);row->site[row->len++]=pos;row->site[row->len++]=mate;
}
static void seed(Row *row,Int scale){
 row->len=0;row->mul=mod(scale*scale);add(row,0,scale);
}
static int contains(Row *row,Int pos,Int img){
 int idx=indexof(row,pos);
 return idx<0 ? mod(pos*img)==row->mul : row->site[idx^1]==img;
}
static Int half(Int val){val=mod(val);return (val+(val&1)*prime)/2;}
static int paircheck(Row *first,Row *second,Row *third,int start,int same){
 for(int idx=start;idx<first->len;idx+=2)for(int jdx=0;jdx<second->len;jdx++){
  if(same && idx==jdx)continue;
  Int pos=first->site[idx],img=first->site[idx+1];
  Int src=second->site[jdx],dst=second->site[jdx^1];
  if(contains(third,half(pos+src),half(img+dst)) ||
     contains(third,mod(2*pos-src),mod(2*img-dst)) ||
     contains(third,mod(2*src-pos),mod(2*dst-img)))return 0;
 }
 return 1;
}
static int signok(Int prod,Int mul){return neg(prod*(prod-mul)) && neg((prod-mul)*(prod-9*mul));}
static Int need[128];static int count;
static int gather(void){
 count=0;
 need[count++]=half(3*mainrow.site[1]);
 for(int idx=0;idx<aux.len;idx+=2){
  Int pos=aux.site[idx],img=aux.site[idx+1];
  for(int role=0;role<3;role++){
   Int anchor=role==0?-2:1, other=role==1?-2:1, last=role==2?-2:1;
   Int lead=anchor*other*img,lin=anchor*anchor*pos%prime*img+other*other*mainrow.mul-last*last;
   Int cons=anchor*other*mainrow.mul*pos;
   Int delta=root(mod(lin)*mod(lin)-4*lead*mod(cons));if(delta<0)continue;
   Int den=inv(2*lead);
   for(int side=-1;side<=1;side+=2){
    Int val=mod(mod(-lin+side*delta)*den);if(!val)continue;
    Int rest=mod(-anchor*pos-other*val);rest=last==1?rest:half(-rest);
    if(!rest || indexof(&aux,rest)>=0 || indexof(&mainrow,val)>=0)continue;
    if(val==prime-mainrow.site[1])return 0;
    need[count++]=val;
   }
  }
 }
 return 1;
}
static int construct(void){
 setup(); Int pivot=half(3),pair=inv(pivot);
 for(Int choice=2;choice<prime && choice<3000;choice++){
  if(choice==pivot || choice==pair || choice==prime-1)continue;
  Int flip=inv(choice);
  if(!signok(mod(pivot*flip),1)||!signok(mod(pair*choice),1))continue;
  seed(&aux,1);add(&aux,pivot,flip);add(&aux,pair,choice);
  if(!paircheck(&aux,&aux,&aux,0,1))continue;
  for(int opt=0;opt<4;opt++){
   Int scale=mod(3*(opt&1?flip:choice));if(opt&2)scale=half(scale);
   seed(&mainrow,scale); Int mul=mainrow.mul;
   if(!neg(mul*(mul-1)) || !neg((mul-1)*(mul-9)))continue;
   if(!paircheck(&aux,&aux,&mainrow,0,0) || !paircheck(&mainrow,&aux,&aux,0,0) || !gather())continue;
   Int tags[256],opps[256],scan=2; int num=0,ok=1;
   for(int step=0;step<count && ok;step++){
    Int val=need[step];if(indexof(&mainrow,val)>=0)continue;
    Int mate=mod(mul*inv(val));if(val==mate){ok=0;break;}
    ok=0;
    for(int idx=0;idx<256;idx++){
     if(idx==num){
      while(scan<prime && scan<=16000){
       Int tag=scan++,prod=mod(mul*tag);
       if(!signok(prod,mul)||!signok(prod,1))continue;
       Int opp=inv(tag);prod=mod(mul*opp);
       if(!signok(prod,mul)||!signok(prod,1))continue;
       tags[num]=tag;opps[num++]=opp;break;
      }
      if(idx==num)break;
     }
     Int src=mod(val*tags[idx]),dst=mod(mate*opps[idx]);
     if(src==dst || src==val || src==mate || indexof(&mainrow,src)>=0 || indexof(&mainrow,dst)>=0)continue;
     int start=mainrow.len;add(&mainrow,val,dst);add(&mainrow,mate,src);
     if(paircheck(&mainrow,&mainrow,&mainrow,start,1) && paircheck(&mainrow,&aux,&aux,start,0)){
      ok=1;break;
     }
     mainrow.len=start;
    }
   }
   if(ok)return 1;
  }
 }
 return 0;
}
static void dump(Row *row){
 printf(" %lld %d",row->mul,row->len);
 for(int idx=0;idx<row->len;idx++)printf(" %lld",row->site[idx]);
}
int main(int argc,char**argv){
 int total=0,fail=0;
 for(prime=atoll(argv[1]);prime<=atoll(argv[2]);prime++){
  Int divisor=2;while(divisor*divisor<=prime && prime%divisor)divisor++;
  if(divisor*divisor<=prime)continue;
  total++;
  if(!construct()){fprintf(stderr," %lld",prime);fail++;continue;}
  printf("%lld",prime);dump(&mainrow);dump(&aux);puts("");
 }
 fprintf(stderr,"\ntotal %d fail %d\n",total,fail);
}
