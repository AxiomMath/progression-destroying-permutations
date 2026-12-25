#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
enum {limit=387072};
static int prime,order,labels,power[limit],logs[limit],roots[limit];
static int usedA[limit],usedB[limit],stamp,shift[1100],beta[512];
static uint32_t state;
static int pick(int size){
    state=1664525u*state+1013904223u;
    return ((uint64_t)size*state)>>32;
}
static int product(int left,int right){return (int64_t)left*right%prime;}
static int raise(int base,int expnt){
    int ans=1;
    for(;expnt;expnt/=2,base=product(base,base))if(expnt%2)ans=product(ans,base);
    return ans;
}
static void prepare(void){
    order=prime-1;
    int factors[25],count=0,rest=order;
    for(int num=2;num*num<=rest;num++)if(rest%num==0){
        factors[count++]=num;
        do rest/=num;while(rest%num==0);
    }
    if(rest>1)factors[count++]=rest;
    int gen=2;
    for(;gen<prime;gen++){
        int good=1;
        for(int idx=0;idx<count;idx++)if(raise(gen,order/factors[idx])==1)good=0;
        if(good)break;
    }
    assert(gen<prime);
    int val=1;
    for(int idx=0;idx<order;idx++){
        assert(idx==0||val!=1);
        power[idx]=val;logs[val]=idx;val=product(val,gen);
    }
    assert(val==1);
    memset(roots,0,prime*sizeof(int));
    for(int idx=1;idx<=order/2;idx++)roots[product(idx,idx)]=idx;
}
static int wrap(int val){return val<0?val+order:val>=order?val-order:val;}
static int color(int val){return val*labels/order;}
static void ban(int *marks,int val){
    int off=logs[prime-2];
    marks[val]=marks[wrap(val+off)]=marks[wrap(val-off)]=stamp;
}
static int verify(int step,int scale){
    int mult[512],site[512],shade[512];
    for(int idx=0;idx<labels;idx++){
        mult[idx]=power[idx*step%order];
        site[idx]=product(mult[idx],raise(beta[idx],prime-2));
        shade[idx]=color((int64_t)scale*logs[beta[idx]]%order);
        assert(shade[idx]!=0&&product(site[idx],beta[idx])==mult[idx]);
        for(int prev=0;prev<idx;prev++){
            assert(mult[prev]!=mult[idx]&&site[prev]!=site[idx]&&beta[prev]!=beta[idx]);
            assert((site[idx]+2*site[prev])%prime&&(site[prev]+2*site[idx])%prime);
            assert((beta[idx]+2*beta[prev])%prime&&(beta[prev]+2*beta[idx])%prime);
        }
    }
    for(int diff=1-labels;diff<labels;diff++){
        int ratio=power[wrap(diff*step%order)];
        int sol=roots[(prime+1-ratio)%prime];
        if(sol){
            assert(sol>1);
            int quotient=product(1+sol,raise(prime+1-sol,prime-2));
            int gap=(int64_t)logs[quotient]*scale%order;
            assert(gap*labels>=order&&(order-gap)*labels>=order);
        }
        int factor=(4*ratio-1)%prime;
        if(!factor)continue;
        int inv=raise(factor,prime-2);
        int movement=(int64_t)scale*logs[factor]%order;
        assert(product(factor,inv)==1);
        for(int idx=diff<0?-diff:0;idx<labels&&idx+diff<labels;idx++){
            int pos=(int64_t)scale*logs[beta[idx]]%order;
            assert(color(wrap(pos-movement))!=shade[idx]);
            assert(color(wrap(pos+movement))!=0);
        }
    }
    return 1;
}
static int run(void){
    for(int trial=1;trial<=10000;trial++){
        int step=1+pick(order-1);
        int scale=1+pick(order-1);
        int ok=1;
        for(int idx=1;idx<labels;idx++)if(idx*step%order==0)ok=0;
        if(!ok)continue;
        for(int key=0;key<2*labels-1;key++){
            int diff=(key%2?1:-1)*((key+1)/2);
            int ratio=power[wrap(diff*step%order)];
            int sol=roots[(prime+1-ratio)%prime];
            if(sol){
                int dist=wrap(logs[1+sol]-logs[prime+1-sol]);
                int gap=(int64_t)dist*scale%order;
                if(gap*labels<order||(order-gap)*labels<order){ok=0;break;}
            }
            int factor=(4*ratio-1)%prime;
            shift[labels+diff]=factor?(int)((int64_t)logs[factor]*scale%order):-1;
        }
        if(!ok)continue;
        stamp++;
        for(int idx=0;idx<labels;idx++){
            int found=0;
            for(int attempt=0;attempt<120;attempt++){
                int expB=pick(order),expA=wrap(idx*step%order-expB);
                int pos=(int64_t)expB*scale%order;
                if(!color(pos)||usedA[expA]==stamp||usedB[expB]==stamp)continue;
                int mid=0;
                for(;mid<labels;mid++){
                    int off=shift[labels+mid-idx];
                    if(off>=0&&(color(wrap(pos-off))==color(pos)||!color(wrap(pos+off))))break;
                }
                if(mid<labels)continue;
                ban(usedA,expA);ban(usedB,expB);beta[idx]=power[expB];found=1;break;
            }
            if(!found){ok=0;break;}
        }
        if(ok){verify(step,scale);return trial;}
    }
    return 0;
}
int main(void){
    int counts[10][2]={{0}},maximum=0,total=0;
    for(prime=23;prime<limit;prime+=2){
        int isprime=1;
        for(int div=3;div*div<=prime;div+=2)if(prime%div==0){isprime=0;break;}
        if(!isprime)continue;
        int ready=0;
        for(int rank=2;rank<=9;rank++){
            labels=1<<rank;
            if(prime<=labels*labels||prime>=756*(labels<74?74:labels))continue;
            if(!ready){prepare();ready=1;}
            state=997u*prime+labels;
            int trial=run();
            assert(trial>0);
            if(trial>maximum)maximum=trial;
            counts[rank][prime%4==3]++;total++;
        }
    }
    for(int rank=2;rank<=9;rank++)printf("%d %d %d\n",1<<rank,counts[rank][0],counts[rank][1]);
    printf("%d %d\n",total,maximum);
}
