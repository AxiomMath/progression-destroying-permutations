#include <assert.h>
#include <stdint.h>
#include <stdio.h>
enum {maxsites=3000000,maxprime=10000};
static int nlabels,modulus,total,reverse[maxsites],label[maxsites],offset[maxsites];
static int head[maxsites],nxt[maxsites],prev[maxsites],present[maxprime],pool[maxprime];
static uint32_t state;
static int pick(int size){
    state=1664525u*state+1013904223u;
    return ((uint64_t)state*size)>>32;
}
static int key(int arc){return nlabels*label[arc]+label[reverse[arc]];}
static void add(int arc){
    int rec=key(arc);
    prev[arc]=-1;nxt[arc]=head[rec];head[rec]=arc;
    if(nxt[arc]!=-1)prev[nxt[arc]]=arc;
}
static void drop(int arc){
    if(prev[arc]!=-1)nxt[prev[arc]]=nxt[arc];else head[key(arc)]=nxt[arc];
    if(nxt[arc]!=-1)prev[nxt[arc]]=prev[arc];
}
static int clash(int arc){
    for(int peer=head[key(arc)];peer!=-1;peer=nxt[peer])
        if(peer!=arc&&present[(offset[arc]+offset[peer])%modulus])return peer;
    return -1;
}
static void exchange(int left,int right){
    drop(left);drop(right);drop(reverse[left]);drop(reverse[right]);
    int tmp=label[left];label[left]=label[right];label[right]=tmp;
    add(left);add(right);add(reverse[left]);add(reverse[right]);
}
static int solve(int rounds){
    for(int idx=0;idx<nlabels*nlabels;idx++)head[idx]=-1;
    for(int idx=0;idx<modulus;idx++){present[idx]=0;pool[idx]=idx+1;}
    for(int idx=0;idx<nlabels/2;idx++){
        int chosen=idx+pick((modulus-1)/2-idx);
        int dist=pool[chosen];pool[chosen]=pool[idx];pool[idx]=dist;
        present[2*dist]=present[modulus-2*dist]=1;
    }
    for(int src=0;src<modulus;src++)for(int idx=0;idx<nlabels;idx++){
        int arc=src*nlabels+idx;
        int dist=pool[idx/2];if(idx%2)dist=modulus-dist;
        offset[arc]=dist;reverse[arc]=((src+dist)%modulus)*nlabels+(idx^1);
        int other=src*nlabels+pick(idx+1);
        label[arc]=label[other];label[other]=idx;
    }
    for(int arc=0;arc<total;arc++)add(arc);
    for(int sweep=0;sweep<rounds;sweep++){
        int clean=1;
        for(int arc=0;arc<total;arc+=2){
            int peer=clash(arc);
            if(peer<0)continue;
            clean=0;
            for(int attempt=0;attempt<50;attempt++){
                int left=pick(2)?arc:peer;
                if(pick(2))left=reverse[left];
                int right=left/nlabels*nlabels+pick(nlabels);
                if(left==right)continue;
                exchange(left,right);
                if((clash(left)<0&&clash(right)<0)||attempt==49)break;
                exchange(left,right);
            }
        }
        if(clean)return sweep+1;
    }
    return 0;
}
static void verify(void){
    for(int idx=0;idx<modulus;idx++)present[idx]=0;
    for(int idx=0;idx<nlabels*nlabels;idx++)head[idx]=-1;
    for(int idx=0;idx<nlabels;idx++){
        int dist=offset[idx];assert(dist>0&&dist<modulus&&!present[2*dist%modulus]);
        present[2*dist%modulus]=1;
    }
    for(int src=0;src<modulus;src++){
        for(int idx=0;idx<nlabels;idx++)pool[idx]=0;
        for(int idx=0;idx<nlabels;idx++){
            int arc=src*nlabels+idx;
            assert(label[arc]>=0&&label[arc]<nlabels&&!pool[label[arc]]++);
            assert(offset[arc]==offset[idx]&&reverse[arc]>=0&&reverse[arc]<total);
            assert(reverse[reverse[arc]]==arc&&reverse[arc]/nlabels==(src+offset[idx])%modulus);
            int rec=key(arc);
            for(int peer=head[rec];peer!=-1;peer=nxt[peer])
                assert(!present[(offset[arc]+offset[peer])%modulus]);
            nxt[arc]=head[rec];head[rec]=arc;
        }
    }
}
int main(void){
    int rank;
    while(scanf("%d%d",&rank,&modulus)==2){
        nlabels=1<<rank;total=nlabels*modulus;state=1;
        assert(total<maxsites&&modulus<maxprime&&nlabels<modulus);
        int got=0;
        for(int trial=0;trial<10&&!got;trial++)got=solve(200);
        if(got)verify();
        printf("%d %d %d\n",rank,modulus,got);fflush(stdout);
    }
}
