#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
enum {capacity=100000,range=5000};
static int degree,mod,volume,partner[capacity],chain[capacity],first[capacity],orderlist[capacity];
static int bad[range*range],used[range*range];
static uint32_t seed;
static int randomindex(int size){
    seed=1664525u*seed+1013904223u;
    return ((uint64_t)seed*size)>>32;
}
static int midpoint(int left,int right){
    int sum=left/degree+right/degree;
    return (sum+(sum%2)*mod)/2%mod;
}
static int mean(int left,int right){return midpoint(left,right)*mod+midpoint(partner[left],partner[right]);}
static int cell(int left){return left/degree*mod+partner[left]/degree;}
static int record(int left){return left%degree*degree+partner[left]%degree;}
static void erase(int left){
    int *link=&first[record(left)];
    while(*link!=left)link=&chain[*link];
    *link=chain[left];
    for(int peer=first[record(left)];peer!=-1;peer=chain[peer])bad[mean(left,peer)]--;
    used[cell(left)]=0;
}
static int place(int left){
    int bucket=record(left);
    if(used[cell(left)]||bad[cell(left)])return 0;
    for(int peer=first[bucket];peer!=-1;peer=chain[peer])if(used[mean(left,peer)])return 0;
    for(int peer=first[bucket];peer!=-1;peer=chain[peer])bad[mean(left,peer)]++;
    used[cell(left)]=1;chain[left]=first[bucket];first[bucket]=left;
    return 1;
}
static int pairup(int left,int right){
    partner[left]=right;partner[right]=left;
    if(!place(left))return 0;
    if(place(right))return 1;
    erase(left);return 0;
}
static int search(void){
    for(int idx=0;idx<degree*degree;idx++)first[idx]=-1;
    memset(used,0,mod*mod*sizeof(int));memset(bad,0,mod*mod*sizeof(int));
    for(int idx=0;idx<volume;idx++){
        int other=randomindex(idx+1);
        orderlist[idx]=orderlist[other];orderlist[other]=idx;
    }
    for(int idx=0;idx<volume;idx+=2){
        int done=0,left=orderlist[idx];
        for(int trial=0;trial<10000&&!done;trial++){
            int chosen=idx+1+randomindex(volume-idx-1),right=orderlist[chosen];
            if(trial<100||idx==0)done=pairup(left,right);
            else{
                int old=orderlist[randomindex(idx)],mate=partner[old];
                erase(old);erase(mate);
                if(pairup(old,left)){
                    if(pairup(mate,right))done=1;
                    else{erase(old);erase(left);}
                }
                if(!done)assert(pairup(old,mate));
            }
            if(done){orderlist[chosen]=orderlist[idx+1];orderlist[idx+1]=right;}
        }
        if(!done)return 0;
    }
    return 1;
}
static void verify(void){
    memset(used,0,mod*mod*sizeof(int));
    for(int idx=0;idx<degree*degree;idx++)first[idx]=-1;
    for(int idx=0;idx<volume;idx++){
        assert(partner[idx]>=0&&partner[idx]<volume&&partner[partner[idx]]==idx&&partner[idx]!=idx);
        assert(!used[cell(idx)]++);
    }
    for(int idx=0;idx<volume;idx++){
        int bucket=record(idx);
        for(int peer=first[bucket];peer!=-1;peer=chain[peer])assert(!used[mean(idx,peer)]);
        chain[idx]=first[bucket];first[bucket]=idx;
    }
}
int main(void){
    int rank;
    while(scanf("%d%d",&rank,&mod)==2){
        degree=1<<rank;volume=degree*mod;seed=1;
        assert(volume<capacity&&mod<range&&degree<mod);
        int ok=0;
        for(int trial=0;trial<5&&!ok;trial++)ok=search();
        if(ok)verify();
        printf("%d %d %d\n",rank,mod,ok);fflush(stdout);
    }
}
