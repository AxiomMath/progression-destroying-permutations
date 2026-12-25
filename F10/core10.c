#include <stdio.h>
#include <assert.h>
#include <stdlib.h>
enum {period=12096};
int crt[64][7][27],image[period],span[period],delta[period];
void flows(int trials){
    int first[]={0,0,1,0,1,1,4,6,6,3,5,3,5,2,2,4};
    int second[]={0,0,1,0,1,1,2}, third[]={0,0,1,1};
    int last[]={22,12,5,1,18,23,13,6,20,19,3,26,16,9,14,7,21,11,4,0,17,10,24,2,25,15,8};
    for(int num=0;num<period;num++)crt[num%64][num%7][num%27]=num;
    for(int num=0;num<period;num++)
        image[num]=crt[(9*num+16*second[num%7])%64][(num+first[num%16])%7][(last[num%27]+third[num%64/16])%27];
    for(int rem=1;rem<period;rem++)if(rem%2&&rem%3&&rem%7){
        int best=period;
        for(int trial=0;trial<trials;trial++){
            int coeff=3+4*trial;
            int unit=trial%2?rem:1;
            for(int idx=0;idx<period;idx++)delta[idx]=(idx<rem);
            for(int idx=0;idx<period;idx++)if(unit*idx%period<rem)
                delta[(unit*image[idx]+coeff*rem)%period]--;
            int sum=0,low=0,high=0;
            for(int idx=0,pos=0;idx<period;idx++,pos=(pos+rem)%period){
                sum+=delta[pos];
                if(sum<low)low=sum;
                if(sum>high)high=sum;
            }
            assert(!sum);
            if(high-low<best)best=high-low;
        }
        span[rem]=best;
    }
}
#include <stdio.h>
#include <assert.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
enum {limit=10000000};
static int prime,mark[limit],tag,generator,forbid[limit],blocked[limit];
static unsigned char composite[limit];
static int prod(int left,int right){return (int64_t)left*right%prime;}
static int power(int val,int exp){
    int ans=1;
    for(;exp;val=prod(val,val),exp/=2)if(exp%2)ans=prod(ans,val);
    return ans;
}
static int primitive(void){
    int factors[25],size=0,rest=prime-1;
    for(int div=2;div*div<=rest;div++)if(rest%div==0){
        factors[size++]=div;
        while(rest%div==0)rest/=div;
    }
    if(rest>1)factors[size++]=rest;
    for(int gen=2;gen<prime;gen++){
        int good=1;
        for(int idx=0;idx<size;idx++)if(power(gen,(prime-1)/factors[idx])==1)good=0;
        if(good)return gen;
    }
    abort();
}
static int test(int half){
    int order=(prime-1)/2,colors=half-1;
    int size=(order-1)/colors;
    int step=prod(generator,generator),back=power(step,prime-2);
    for(int outer=1;outer<=30;outer++){
        int left=1,right=1;
        tag++;
        for(int idx=1;idx<=size;idx++){
            left=prod(left,step);right=prod(right,back);
            mark[(left+right+2)%prime]=tag;
        }
        int count=0;
        left=right=4;
        int span=half==4?2048:half==8?512:half<=32?32*half:outer==1?8*half:32*half;
        int width=order<span?order:span;
        for(int idx=1;idx<width;idx++){
            left=prod(left,step);right=prod(right,back);
            if(mark[left]==tag||mark[right]==tag)forbid[count++]=idx;
        }
        int got=0;
        for(int idx=0;idx<width;idx++)if(blocked[idx]!=tag){
            if(++got==2*half)return outer;
            for(int key=0;key<count;key++)blocked[idx+forbid[key]]=tag;
        }
        int choice=outer+1;
        for(;;choice++){
            int num=choice,rest=order;
            while(rest){int tmp=rest;rest=num%rest;num=tmp;}
            if(num==1)break;
        }
        step=power(step,choice);back=power(back,choice);
    }
    return 0;
}
static int covered(int half){
    for(int block=64,low=81;block<=half;block*=2,low*=3){
        int need=low*(8*(half/block)+1);
        if(prime/112>=need&&(prime+111)/112<=block*half/8)return 1;
    }
    if(prime<=5*half && 5*((half+5)/6)<=half && (prime-1)/2>=35*((half+17)/18)+34)return 1;
    for(int size=8,span=33;size<=half;size*=2,span*=3)
        if(prime<=size*half && (prime-1)/2>=span*((half+2*size-1)/(2*size))+span-1)return 1;
    return 0;
}
int higher(int argc,char**argv){
    int failed[15]={0},last[15]={0},count[15]={0},maxtrial[15]={0};
    flows(16);
    for(int div=2;div*div<limit;div++)if(!composite[div])
        for(int num=div*div;num<limit;num+=div)composite[num]=1;
    for(prime=43;prime<atoi(argv[1]);prime+=2)if(!composite[prime]){
        generator=primitive();
        for(int rank=atoi(argv[2]);rank<=atoi(argv[3]);rank++){
            int half=1<<(rank-1);
            if(prime<=4*half||prime>=period*(half>400?half:400)||covered(half))continue;
            if(prime/period>=half&&prime/period>=2*span[prime%period])continue;
            int trial=test(half);
            count[rank]++;
            if(!trial){failed[rank]++;last[rank]=prime;printf("%d %d\n",rank,prime);}
            if(trial>maxtrial[rank])maxtrial[rank]=trial;
        }
    }
    for(int rank=3;rank<=14;rank++)fprintf(stderr,"%d %d %d %d %d\n",rank,count[rank],failed[rank],last[rank],maxtrial[rank]);
    return 0;
}
static int baby[limit],seen[limit],width,giant,order,base;
static int logval(int val){
    for(int idx=0;idx<width;idx++){
        if(seen[val]==prime)return (idx*width+baby[val])%order;
        val=prod(val,giant);
    }
    abort();
}
static int color(int val,int scale){
    if(power(val,order)!=1)val=prod(val,power(generator,prime-2));
    int pos=(int64_t)scale*logval(val)%order;
    return 3*pos/order;
}
static int mult[4],site[4];
static int axischeck(int val,int scale){
    for(int idx=0;idx<2;idx++){
        int left=prod(mult[idx]+prime-mult[idx+2],power(2*val,prime-2));
        int right=prime-left;
        if(power(left,order)==1)left=prod(mult[idx],power(left,prime-2));
        else right=prod(mult[idx+2],power(right,prime-2));
        if(color(left,scale)==2&&color(right,scale)==2)return 0;
    }
    return 1;
}
static int cuts(int scale,int trial){
    for(int row=0;row<4;row+=2){
        int good=0;
        int start[4][4],slope[4][4];
        for(int idx=row;idx<=row+1;idx++)for(int mid=0;mid<4;mid++){
            int num=(4*mult[mid]+prime-mult[idx])%prime;
            slope[idx][mid]=0;
            if(!num)continue;
            int anchor=idx==row?power(base,row*trial):generator;
            int left=prod(num,power(anchor,prime-2));
            slope[idx][mid]=idx==row?1:-1;
            if(power(left,order)==1){left=prod(mult[idx],power(left,prime-2));slope[idx][mid]*=-1;}
            start[idx][mid]=logval(prod(left,power(generator,prime-2)));
        }
        for(int next=0;next<256&&next<order;next++){
            int shift=((uint64_t)(2654435761u*next)*order)>>32;
            if(3*((int64_t)scale*shift%order)/order!=1)continue;
            good=1;
            for(int idx=row;idx<=row+1;idx++)for(int mid=0;mid<4;mid++)if(slope[idx][mid]){
                int pos=start[idx][mid]+slope[idx][mid]*shift+order;
                if(3*((int64_t)scale*pos%order)<order)good=0;
            }
            if(!good)continue;
            int val=prod(generator,power(base,shift));
            assert(color(val,scale)==1);
            site[row]=prod(mult[row],power(val,prime-2));site[row+1]=val;
            good=1;
            for(int idx=row;idx<=row+1&&good;idx++){
                for(int peer=0;peer<=row+1;peer++)
                    if((peer!=idx&&site[peer]==site[idx])||
                       prod(2*site[idx],site[peer])==prime-mult[idx]||prod(2*site[idx],site[peer])==prime-mult[peer])good=0;
                if(good&&!axischeck(site[idx],scale))good=0;
                for(int mid=0;mid<4&&good;mid++){
                    int num=(4*mult[mid]+prime-mult[idx])%prime;
                    if(!num)continue;
                    int left=prod(num,power(site[idx],prime-2));
                    int right=prod(mult[idx],power(left,prime-2));
                    assert(color(power(left,order)==1?right:left,scale));
                }
            }
            if(good)break;
        }
        if(!good)return 0;
    }
    return 1;
}
static int ranktwo(void){
    order=(prime-1)/2; base=prod(generator,generator);
    if(prime%4==3){
        width=1;while(width*width<order)width++;
        giant=power(base,order-width);
        for(int idx=0,val=1;idx<width;idx++,val=prod(val,base)){
            baby[val]=idx;seen[val]=prime;
        }
    }
    for(int trial=1,ratio=1;trial<order&&trial<=5000;trial++){
        ratio=prod(ratio,base);
        mult[0]=generator;
        int good=1;
        for(int idx=1;idx<4;idx++){
            mult[idx]=prod(mult[idx-1],ratio);
            if(mult[idx]==mult[0])good=0;
        }
        if(!good)continue;
        if(prime%4==1){
            for(int idx=1;idx<4;idx++)if(power((1+prime-power(ratio,idx))%prime,order)!=prime-1)good=0;
            if(good)return trial;
            continue;
        }
        for(int idx=0;idx<2&&good;idx++)for(int mid=0;mid<4&&good;mid++){
            int sum=(mult[idx]+mult[idx+2]+4*prime-4*mult[mid])%prime;
            int disc=(prod(sum,sum)+4*prime-4*prod(mult[idx],mult[idx+2]))%prime;
            if(power(disc,order)!=prime-1)good=0;
        }
        if(!good)continue;
        int gap[6],size=0;
        for(int diff=-3;diff<=3;diff++)if(diff){
            int target=(prime+1-power(ratio,order+diff))%prime;
            int root=power(target,(prime+1)/4);
            if(prod(root,root)==target){
                int shift=prod(1+root,power(prime+1-root,prime-2));
                gap[size++]=logval(shift);
            }
        }
        for(int scale=1;scale<order&&scale<=80;scale++){
            good=1;
            for(int idx=0;idx<size;idx++){
                int pos=(int64_t)scale*gap[idx]%order;
                if(3*pos<order||3*pos>2*order)good=0;
            }
            if(good&&cuts(scale,trial))return trial;
        }
    }
    return 0;
}
int main(int argc,char**argv){
    if(argc==4)return higher(argc,argv);
    int total=0,fail=0,worst=0;
    flows(16);
    for(int div=2;div*div<limit;div++)if(!composite[div])
        for(int num=div*div;num<limit;num+=div)composite[num]=1;
    for(prime=43;prime<atoi(argv[1]);prime+=2)if(!composite[prime]){
        int val=prime-32*21;
        if(prime%4==1&&val>0&&(int64_t)val*val>25600LL*prime)continue;
        if(prime/period>=2&&prime/period>=2*span[prime%period])continue;
        generator=primitive();
        int trial=ranktwo();total++;
        if(!trial){printf("2 %d\n",prime);fail++;}
        if(trial>worst)worst=trial;
    }
    fprintf(stderr,"%d %d %d\n",total,fail,worst);
}
